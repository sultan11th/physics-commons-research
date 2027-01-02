# The backbone three-point constant on the critical Potts branch: statement and derivation

Plain text notation. `[x^j] f` is the coefficient of `x^j`. `Res f dx = [x^-1] f` for series in `1/x`. `Res_{z=a}` is the usual residue at a finite point. `theta = zeta d/dzeta`.

## 0. Result

Let `1/2 < g < 1`, `sqrt(Q) = -2 cos(pi g)`. Define the following.

* `omega` is the solution of `sin(2 pi omega) = (omega/g) sin(2 pi g)` in `(1/2,1)` other than `omega = g`. It is unique (Lemma 10). At the single point `tan(2 pi g) = 2 pi g` the two solutions merge and `omega = g`.
* `J = f.p. int_0^oo cosh(t) sinh(omega t)^3 / ( sinh(g t) sinh(t)^2 ) dt`, where f.p. is the finite part, explicitly

  `J = int_0^oo { f(t) - e^{p t}/2 - e^{q t}/2 } dt - 1/(2p) - 1/(2q)`, with `p = 3 omega - 1 - g`, `q = 3 omega - 1 - 3g` and `f` the integrand. This integral converges absolutely for all `1/2 < g < 1`.
* `C_im` is the imaginary DOZZ constant `C(g, alpha)` of eqs. (35) to (39) in arXiv:2511.10393 at `alpha = (sqrt(g) - 1/sqrt(g))/2 + omega/(2 sqrt(g))`. With `b = sqrt(g)` and Zamolodchikov's function `Y = Upsilon_b`,

  `C_im = Y((g+1-omega)/(2b))^3 Y((g+1-3 omega)/(2b)) Y(2b-1/b)^{1/2} / ( [ Y((1-omega)/b) Y((g-omega)/b) Y(b) ]^{3/2} )`.

**Result.**

    R_BB(g) = sqrt(2) |C_im| | sin^3(pi omega) - (2 sin^2(pi g) cos(pi g)/(pi g)) J | / | cos(2 pi omega) - sin(2 pi omega)/(2 pi omega) |^{3/2}

At the isolated points where a factor `0 * infinity` occurs, the value is the limit (Lemma 14). At `g = 1` the formula tends to `2^(1/4)`.

| Q | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 |
|---|---|---|---|---|---|---|---|
| R_BB | 1.277148 | 1.240902 | 1.219379 | 1.205180 | 1.195452 | 1.189093 | 1.189207 (limit) |

The digits are rounded to nearest, not enclosures.

**What is proved and what is assumed.** The result is conditional. It is not a theorem about the lattice model.

* Proved: the exact identity for planar maps (Theorem 1). The exact solution and the scaling form of the FK-decorated map at its critical point (Theorem 2). The scaling solutions of the backbone response equation and all cubic and quadratic terms (Section 4). The factorization of sphere sums into a plane constant and the Liouville constant, for conformally covariant measures (Lemma 15).
* Hypothesis (H1), on the map: up to contributions that give no more singular nonanalytic term, the backbone response `W_d` near the critical point is a combination of the translation leg `w = g` and the leg with the exponent `omega`, and the amplitude of the `omega` leg is not zero. The amplitude of the `omega` leg cancels in the result. The translation leg is the larger one for `omega > g` (`Q` below about 1.57, which includes `Q = 1`), but it drops out by Lemma 12(c) and (e). Section 4.5 tests this numerically on the map.
* Hypothesis (H2), on the continuum limit: the limit in the question exists and is conformally covariant, and the two-point and three-point sums over blocks of the critical decorated map have as leading singular parts the corresponding sums for a quantum sphere decorated with the plane limit (stated in Section 5). This is the standard coupling to two-dimensional gravity (Knizhnik, Polyakov, Zamolodchikov, David, Distler, Kawai). For whole FK clusters the constant obtained in this way is a theorem for CLE (arXiv:2107.01788, Theorem 1.4). For the backbone (H2) is open.

Under the same hypothesis the same calculation gives the known FK constant `sqrt(2) C_im(omega = 1/2)`, including the factor `sqrt(2)`, without any adjusted number (Section 5).

## 1. Exact identity for planar maps

### 1.1 Objects

Maps are planar and may have loops and multiple edges. A rooted map has a marked corner. Sums over unrooted maps carry the weight `1/|Aut|`.

*General maps.* Weight `u` per vertex, `g_k` per face of degree `k >= 1`. `W_k` is the sum over rooted maps whose root face has degree `k` and no weight, with `W_0 = u`. Put `W(x) = sum_k W_k x^{-k-1}`, `G(x) = sum_k g_k x^k/k`, `V(x) = x^2/2 - G(x)`. `F_gen(u,g)` is the sum over unrooted maps with at least one edge, all faces weighted.

*Bridge-free maps.* The same with vertex weight `u`, face weights `gh_k`, and only maps without bridges. The sums are `H_k` (`H_0 = u`), `H(y) = sum_k H_k y^{-k-1}`, and `F_br(u,gh)`.

All identities are between formal power series. Give `g_k` and `gh_k` the degree `k` in a counting variable `tau`, so that each order in `tau` is a finite sum.

*The quantity of interest.* Let `C` be a map (an FK cluster) and `B` a component of `C` after deletion of all bridges of `C`. Every vertex of `C` lies in exactly one `B`. As in the question only bridges are deleted, so `B` may contain parts joined at a single vertex. Let

`Phi(u) = sum over pairs (C,B) of (face weights of C) * 1^{#vertices outside B} * u^{#vertices of B}`.

Then `Phi'''(1)` is the weighted sum of `|B|(|B|-1)(|B|-2)`, which is the number of ordered triples of distinct sites in one bridge-free component, and `Phi''(1)` counts the pairs. Components with one vertex contribute a term linear in `u` and drop out of both.

### 1.2 Substitution

**Lemma 1.** Let `y(x) = x - W(x)`. Then `W(x) = H(y(x))` if the face weights of the bridge-free maps are `gh_k = Res G'(x) y(x)^{-k} dx`, `k >= 1`.

*Proof.* Let `B` be the bridge-free component of the root vertex. The map is obtained from `B` by placing, in every corner of `B`, a finite sequence of bridges, each leading to a rooted map. A bridge with its map of boundary length `l` adds `l+2` to the face degree, so one of them contributes `sum_l W_l x^{-l-2} = W/x` and a sequence contributes `1/(1 - W/x) = x/y`. A face of `B` of degree `k >= 1` has `k` corners and `k` edge sides. If it is not the root face, it becomes a face of degree `m` with weight `g_m`, and the total is `sum_m g_m [x^{-m}] x^{-k}(x/y)^k = Res G'(x) y^{-k} dx`. If it is the root face, the root splits its corner into two corners, each with its own sequence. Together with the factor `x^{-1}` in the definition of `W` this gives `x^{-1} x^{-k} (x/y)^{k+1} = y^{-k-1}`. If `B` is a single vertex the root face has one corner, and the contribution is `u x^{-1}(x/y) = u/y`. QED

Because a pair `(C,B)` with `B` of at least one edge is the same as a bridge-free map `B` with filled faces (root both at an edge side of `B` and divide by the number of edge sides of `B`), `Phi(u) = const * u + F_br(u, gh)` with `gh` computed at vertex weight 1 and then held fixed.

Put `k(y) = sum_k gh_k y^{k-1}`, `Gh(y) = sum_k gh_k y^k/k`, `Kh(y) = sum_k gh_k y^{k+1}/(k(k+1))`. So `Kh'' = k` and `Gh' = k`.

**Lemma 2.** The part of `k(y(x)) y'(x)` with nonnegative powers of `x` is `G'(x)`. The part of `Gh(y(x))` with nonnegative powers is `G(x) + e` with a constant `e`.

*Proof.* `gh_k = Res G'(x) y^{-k} dx` for all `k >= 1` says that the form `G'(x) dx - k(y) dy`, written in `y`, has no term `y^{j} dy` with `j >= 0`. Since `y = x + O(1/x)` the same holds in `x`. The second statement follows by integration, because the derivative of a negative power is a negative power. QED

### 1.3 Variational form

`dF_gen/dg_k = W_k/k` and `dF_br/dgh_k = H_k/k`, since marking a face of degree `k` and one of its `k` corners gives a rooted map.

**Lemma 3.** With `gh` and `g` related as in Lemma 1 at the same `u`,

`F_br(u,gh) = F_gen(u,g) - sum_k g_k W_k/k - Res Kh(x - W(x)) dx`.

Moreover the right side, as a function of independent variables `(g_k, W_k)_{k>=1}` with `W_0 = u`, is stationary at the actual values.

*Proof.* The relation `g -> gh` is triangular, since `y^{-k} = x^{-k}(1 + O(x^{-2}))`, so it can be inverted order by order in `tau`. First, `H_k = Res H(y) y^k dy = Res (x-y) y^k y' dx = Res x y^k y' dx = -(1/(k+1)) Res y^{k+1} dx`, so `-Res Kh(y) dx = sum_k gh_k H_k/k`. Stationarity in `g_k` is `W_k/k = dF_gen/dg_k`. Under a change `dW` at fixed `gh` the last term changes by `Res Gh(y) dW dx = sum_{k>=1} g_k dW_k/k + e dW_0` by Lemma 2. This proves stationarity in `W_k`, `k >= 1`. By stationarity the derivative of the right side with respect to `gh_k` is `H_k/k`. At `gh = 0` both sides vanish. So the two sides agree. QED

**Lemma 4.** Let `E(c) = S(X(c),c)` with `S_X(X(c),c) = 0` for all `c`. Then `E''` and `E'''` are the second and third derivative at `eps = 0` of `eps -> S(X + eps X', c + eps)`.

*Proof.* Write `X(c+eps) = X + eps X' + eps^2 Z(eps)`. Expand `S` at the point `(X + eps X', c+eps)` in the displacement `eps^2 Z`. The linear term is `eps^2 S_X(X + eps X', c+eps) Z`. Here `S_X(X,c) = 0`, and the coefficient of `eps` is `S_XX X' + S_Xc = d/dc S_X(X(c),c) = 0`. So the linear term is `O(eps^4)`. The quadratic term is `O(eps^4)`. QED

### 1.4 One-cut solution and its derivatives

**Lemma 5.** There are unique series `a`, `R = rho^2` with `R = u + O(tau)` such that for `x(zeta) = a + rho(zeta + 1/zeta)` one has `[zeta^0] V'(x(zeta)) = 0` and `[zeta^-1] V'(x(zeta)) = u/rho`. Then `W(x(zeta))` is the part of `V'(x(zeta))` with negative powers of `zeta`, and `W(zeta) + W(1/zeta) = V'(x(zeta))`.

*Proof.* Existence and uniqueness follow by iteration in `tau`. Call the stated negative part `w`. It satisfies `w(zeta) + w(1/zeta) = V'(x(zeta))` because `V'(x(zeta))` is symmetric and has no constant term. So `w (V' - w) = w(zeta) w(1/zeta)` is a symmetric Laurent polynomial at each order, hence a polynomial in `x`. Also `w = u/x + O(x^-2)`. Deleting the root edge of a rooted map gives Tutte's equation `x W - u = W^2 + (part of G' W with negative powers of x)`, which says exactly that `V' W - W^2` is a polynomial in `x`. Tutte's equation with `W_0 = u` determines all `W_k` recursively in the number of edges, so `w = W`. QED

Let a variation `i` change `u` by `u_i` and `G` by `G_i(x)`. Write `W_i` for the change of `W` at fixed `x`, `x_i` for the change of `x(zeta)` at fixed `zeta`, `D_i = G_i'(x(zeta))`, `A_i(zeta) = W_i theta x` and `B_i(zeta) = A_i(1/zeta)`. The form `d eta_i = W_i dx = A_i dzeta/zeta` is called the leg of `i`.

**Lemma 6.** (a) If `G_i(x(zeta)) = e_0 + sum_{n>=1} e_n (zeta^n + zeta^-n)`, then `A_i = u_i + sum_{n>=1} n e_n zeta^-n`. (b) `A_i - B_i = - D_i theta x`. (c) At `zeta = 1` and `zeta = -1`, `A_i = - x_i theta W`.

*Proof.* Varying `W(zeta) + W(1/zeta) = V'(x)` at fixed `x` gives `W_i(zeta) + W_i(1/zeta) = -G_i'(x)`. Multiplication with `theta x`, which is odd under `zeta -> 1/zeta`, gives (b), and the right side of (b) is `-theta G_i(x(zeta)) = - sum n e_n (zeta^n - zeta^-n)`. Since `W_i = u_i/x + O(x^-2)`, `A_i` has no positive powers and constant term `u_i`. This gives (a). For (c) let `W_i^zeta` be the change of `W` at fixed `zeta`. Then `W_i = W_i^zeta - (theta W/theta x) x_i`, so `A_i = W_i^zeta theta x - x_i theta W`, and `theta x = 0` at both points. QED

**Lemma 7.** Define `T_ijk = - sum_{zeta = 1,-1} Res A_i A_j A_k / (theta x theta W) dzeta/zeta`, that is `- sum_{dx=0} Res (d eta_i d eta_j d eta_k)/(dx dW)`. Then

`T_ijk = u_j u_k (d_i R)/R + [zeta^0] x_i (A_j D_k + A_k D_j)`.

*Proof.* `theta x = rho (zeta - 1/zeta)` has simple zeros at the two points, so by Lemma 6(c) `T_ijk` is the sum of the residues of `f dzeta/zeta` with `f = x_i A_j A_k/theta x`. This `f` has no other singularities for `0 < |zeta| < oo`. The sum is the constant term of `f` expanded for `|zeta| > 1` minus that for `|zeta| < 1`. Substituting `zeta -> 1/zeta` in the second one and using that `x_i` is even and `theta x` odd, the sum is the constant term for `|zeta| > 1` of `x_i (A_j A_k + B_j B_k)/theta x`. By Lemma 6(b) `A_j A_k + B_j B_k = 2 A_j A_k + (A_j D_k + A_k D_j) theta x + D_j D_k (theta x)^2`. The first term gives `2 u_j u_k lim_{zeta -> oo} x_i/theta x = 2 u_j u_k rho_i/rho = u_j u_k R_i/R`. The second gives the stated term. The third gives the constant term of an odd function, which is zero. QED

**Lemma 8.** The second derivative of `F_gen` in the direction `(1, Gd)` with `Gd(x(zeta)) = e_0 + sum e_n(zeta^n + zeta^-n)` is `J2 = log(R/u) + 2 e_0 + sum_{n>=1} n e_n^2`. The third derivative in this direction is `J3 = T(d,d,d) - 1/u`, where `d` is the leg of the direction.

*Proof.* For a pure `G` variation `sum_k (gd_k/k) dW_k = Res Gd W_i dx = [zeta^0] Gd(x(zeta)) A_i`. By Lemma 6(a) this is `e_0 u_i + sum n e_n e_n^{(i)}`. This gives the mixed part `2 e_0` and the quadratic part. For the pure `u` part use Lemma 7 twice. With `i = g_k` and `j = k = u`, where `A_u = 1` and `D_u = 0`, one gets `T = d log R/dg_k`. With `i = u` and the pair `(u, g_k)` one gets `T = [zeta^0] x^{k-1} dx/du = d/du [zeta^0] x^k/k`. By the mixed part just found `[zeta^0] x^k/k = d^2F_gen/(du dg_k)`, so this `T` is `d/dg_k` of `d^2F_gen/du^2`. `T` is symmetric in its indices, so `d/dg_k (d^2F_gen/du^2 - log R) = 0` for all `k`. At `g = 0` we have `R = u` and `F_gen = 0`, so `d^2F_gen/du^2 = log(R/u)`. For the third derivative differentiate `J2` with `Gd` frozen. The change of `e_n` comes only from `x(zeta)`, so `sum e_n' (zeta^n + zeta^-n) + e_0' = D x'`, where the prime is the derivative along the direction. Hence `J3 = R'/R - 1/u + 2(e_0' + sum n e_n e_n')`, and `2 (e_0' + sum n e_n e_n') = [zeta^0] 2 x' A D` by Lemma 6(a). Lemma 7 gives the claim. QED

### 1.5 The identity

**Theorem 1.** Let `u` vary with `gh` fixed, let `W_d = dW/du` at fixed `x`, and `d eta = W_d dx`. Then

(a) `k(y(x)) W_d + Gd(x) + const` has only negative powers of `x`, where `Gd = dG/du`,

(b) `F_br''' = T(d,d,d) + Res k'(y(x)) W_d(x)^3 dx - 1/u`.

(c) If the face weights `g` depend on a further parameter `c`, then `d/dc F_br'' = T(d,d,c) - Res (dk/dc)|_x W_d^2 dx`, where the leg of `c` and `dk/dc = d/dc [k_c(y_c(x))]` are total derivatives at fixed `x`.

(d) Formulas (b) and (c) do not change if `x` is replaced by a shifted variable `x - s(c)`.

*Proof.* (a) is the derivative of Lemma 2, `Gh(y(x)) = G + e + negative powers`, at fixed `gh`, with `dy/du = -W_d`. (b) and (c) are Lemma 4 applied to Lemma 3. Along a straight line `F_gen(u + eps, g + eps gd)` contributes `J3`. The term `sum g_k W_k/k` is quadratic in `eps` and contributes nothing. The last term contributes `-Res Kh'''(y)(-W_d)^3 dx = Res k'(y) W_d^3 dx`. This is (b). For (c) take the mixed third derivative of the same function. The last term gives `-Res { (d_c k)(y) W_d^2 - k'(y) W_c W_d^2 } dx`, and the bracket is `(dk/dc)|_x W_d^2`. For (d) the change of the `c` leg is a multiple of the translation leg `W'(x) dx`, for which `A = theta W`. So `T(d,d,transl) = - sum Res A^2/theta x dzeta/zeta`, and as in Lemma 7 this is `-2 [zeta^0] A D = -2 Res Gd'(x) W_d dx`, because `A^2/theta x` has no constant term at infinity. On the other hand `Res (dk/dx) W_d^2 dx = -2 Res k W_d W_d' dx = 2 Res Gd W_d' dx = -2 Res Gd' W_d dx` by (a). The two changes cancel in (c). Statement (b) contains no parameter derivative and is unchanged by a constant shift. QED

`verify.py` confirms (b) with arbitrary rational face weights against the list of all 24057 rooted maps with 6 edges and all smaller ones. Without the contour term the identity fails.

The first term in (b) is the whole-cluster vertex. The second term subtracts the configurations in which marked sites are connected only through bridges.

## 2. FK-decorated maps and the sphere sum

Take all pairs (planar map `M`, edge subset), with weight `sqrt(Q)` per loop, `h` per triangle (two triangles per edge of `M`) and `u` per vertex and per face of `M`. This is the symmetric fully packed loop model of arXiv:1207.4878 (Sections 2, 3 and 5.5 there, bending weight 1). Put `n = sqrt(Q)`.

A cluster `C` is a general map. Each face of `C` of degree `k` contains a dual cluster whose facing side has some length `m`, and the loop between them crosses `k + m` triangles in an arbitrary cyclic order. There are `binom(k+m-1, m)` orders when the root is on the `C` side. So the effective face weights are

`G_k = n sum_{m>=0} h^{k+m} binom(k+m-1,m) W_m`, which gives `G'(x) = n W(1/h - x)` and `V'(x) = x - n W(1/h - x)`.

The loop equation on the cut is `W(x+i0) + W(x-i0) + n W(1/h - x) = x`.

*Sphere sum.* Clusters, dual clusters and loops form a tree, so (number of clusters) + (number of dual clusters) - (number of loops) = 1. Hence `F_tot = 2 F_gen + (single-vertex clusters) - I`, where `I = n sum' h^{k+m} ((k+m-1)!/(k! m!)) W_k W_m` is the sum with a marked loop, with `(k,m) = (0,0)` left out. Formally `I = -n int int rho(x) rho(x') log(1 - h(x + x'))` in terms of the moments `W_k = int rho x^k`. As in Lemma 3, `F_tot` is the stationary value of

`S = Qh[W^(1)] + Qh[W^(2)] + I[W^(1),W^(2)]`, with `Qh[W] = stat_g ( F_gen(u,g) - sum g_k W_k/k )`.

Use the centred variable `X = x - s`, `s = 1/(2h)`. Then `1 - h(x+x') = -h(X + X')`, so `I` depends on `s` only through the constant `-n u^2 log h`. The only other explicit dependence on `s` is the Gaussian potential `-(X+s)^2/2`, linear in `W`. Along a straight line its third derivative is proportional to `u' = 0`. `I` is quadratic in `W`. So Lemma 4 and Lemma 8 give

(2.1) `d^3 F_tot/ds^3 = 2 T(D,D,D) + (explicit smooth function of s)`, with the leg `D = (dW/ds)|_X dX`.

## 3. Exact solution near the critical point

Put `a = 1 - g`, `S = cos(pi g/2)`, `C = sin(pi g/2)`. Then `n = 2 cos(pi a)`, `2 - n = 4 S^2`, `2 + n = 4 C^2`. In the centred variable `X = x - s` with `s = 1/(2h)` the loop equation on the cut reads

(3.0) `W(X+i0) + W(X-i0) + n W(-X) = X + s`.

For `T > 0` put `t_m = t - (2m+1) T` and, with sums over all integers `m`,

`X(t) = L_0 sum_m 1/cosh(t_m)`, `w(t) = sum_m cosh(a t_m)/cosh(t_m)`.

Both sums converge geometrically, since `a < 1`. Both functions are even and have the period `2T`. `X` is the elliptic function `M/dn`. It maps the rectangle `0 < Re t < T`, `-pi < Im t < pi`, with the sides `Im t = +-pi` as the two sides of the cut, to the plane without the cut `[-L,-M]`, where `M = X(0)`, `L = X(T)`. On the cut `t = r +- i pi`, and `-X` is the point `t = r`. The point `X = oo` is `t_0 = T + i pi/2`.

**Lemma 8a.** For every `T > 0` and `u > 0` there is exactly one choice of `L_0 > 0`, `c`, `s` such that

`W = X/(2-n) + s/(2+n) - c w(t)`

solves (3.0) and `W = u/X + O(X^-2)` at infinity. It is

`c = L_0/(4 S^2 C)`, `s = C L_0 B_T/S`, `L_0^2 = 4 S^2 u/D_T`, with

`B_T = a + 2 sum_{m>=1} sinh(2 a m T)/sinh(2 m T)`, `D_T = sum_{m in Z} H'(2 m T)`, `H(v) = (cosh(a v) - 1)/sinh(v)`, and `D_T > 0`.

*Proof.* Equation (3.0). `w(r+i pi) + w(r-i pi) = -2 cos(pi a) w(r) = -n w(r)`, so the `w` part cancels. The linear part gives `-2X(r)/(2-n) + n X(r)/(2-n) = -X(r)`, which is `X` on the cut. The constant gives `s`. Expansion at infinity. Put `t = t_0 + v`, `v_m = v - 2mT`. Then `1/cosh(t_m) = 1/(i sinh v_m)` and `cosh(a t_m) = C cosh(a v_m) + i S sinh(a v_m)`, because `cos(pi a/2) = C` and `sin(pi a/2) = S`. So `w = C X/L_0 + S sum sinh(a v_m)/sinh(v_m) - i C sum H(v_m)`. The second sum is `B_T + O(v^2)`. `H` is odd, so the third sum is `D_T v + O(v^3)`. Since `X = L_0/(i v) + O(v)`, `v = -i L_0/X + O(X^-3)`. So `w = C X/L_0 + S B_T - C D_T L_0/X + O(X^-2)`. The three conditions are `c C/L_0 = 1/(2-n)`, `c S B_T = s/(2+n)`, `c C D_T L_0 = u`, which give the formulas. Positivity. By Poisson summation `D_T = (1/(2T)) sum_j E(pi j/T)`, with `E(k) = int H'(v) e^{-ikv} dv = 2k int_0^oo H(v) sin(kv) dv = pi k { sinh(pi k)/(cosh(pi k) + cos(pi a)) - sinh(pi k)/(cosh(pi k) + 1) }`. This is positive for `k != 0` and zero for `k = 0`. The integral used is `int_0^oo cosh(a v) sin(k v)/sinh(v) dv = (pi/2) sinh(pi k)/(cosh(pi k) + cos(pi a))`, `|a| < 1`. QED

**Lemma 8b (no homogeneous solution).** Let `D` be analytic outside `[-L,-M]` with at most inverse square root singularities at the ends, `D = O(X^-2)` at infinity, and `D(X+i0) + D(X-i0) + n D(-X) = 0` on the cut. Then `D = 0`.

*Proof.* `D(X) = int delta(Y) dY/(X-Y)` with a density of total mass zero. The equation is the derivative of `int delta(Y) ( 2 log|X-Y| - n log|X+Y| ) dY = const` on the cut. Multiply by `delta(X)` and integrate. With `I(f,g) = -int int log|X-Y| f g` and the reflected density `delta'`, this is `2 I(delta,delta) - n I(delta,delta') = 0`. On densities of mass zero and finite energy `I` is a positive definite form, and `I(delta',delta') = I(delta,delta)`, so `I(delta,delta') <= I(delta,delta)`. Since `n < 2`, `I(delta,delta) = 0` and `delta = 0`. QED

**Lemma 8c (the ends of the cut are square root points).** In the solution of Lemma 8a the coefficient of `(X+M)^{1/2}` at `X = -M` and the coefficient of `(X+L)^{1/2}` at `X = -L` are not zero, for every `T > 0`.

*Proof.* The jump of `W` across the cut is `-c (w(r+i pi) - w(r-i pi)) = 2 i c sin(pi a) sum_m f(r - (2m+1)T)`, `f(v) = sinh(a v)/cosh(v)`. `X(t)` is even about `t = i pi` and about `t = T + i pi` with nonzero second derivative. So the coefficients are nonzero multiples of `sum_m f'((2m+1)T)` and `sum_m f'(2mT)`.

Second sum. By Poisson summation it is `(1/2T) sum_j E_f(pi j/T)` with `E_f(k) = 2k int_0^oo f sin(kv) dv`, and `int_0^oo sinh(a v) sin(k v)/cosh(v) dv = pi sin(pi a/2) sinh(pi k/2)/(cosh(pi k) + cos(pi a))`. All terms are positive except `j = 0`, which is zero.

First sum. Expand `f'` in exponentials and sum over `m`. With `beta(b) = b/sinh(b T)` it equals `-sum_{l>=0} (-1)^l { beta(2l+1-a) - beta(2l+1+a) } = -int_0^a h(v) dv`, where `h(v) = -(d/dv) sum_{l in Z} (-1)^l beta(2l+1+v)`. The Fourier transform of `beta` is `(pi^2/(2T^2)) sech^2(pi k/(2T))`. Poisson summation gives

`int_0^a h dv = (pi^2/(2T^2)) sum_{j>=0} (-1)^j sech^2((2j+1) y) sin((2j+1) pi a/2)`, `y = pi^2/(4T)`, which is `(pi^2/(2T^2)) sum_{j>=0} sech^2((2j+1)y) cos((2j+1) z)` with `z = (pi/2)(1-a) = pi g/2` in `(0, pi/2)`.

The function `e(z) = sum_{j>=0} sech((2j+1)y) cos((2j+1)z)` is a positive multiple of the Jacobi function `cn`. It is even, positive and decreasing on `[0,pi/2)`, and odd about `pi/2`. The last sum is `(1/pi) int_{-pi}^{pi} e(z') e(z-z') dz' = (2/pi) int_{-pi/2}^{pi/2} e(z') e(z'-z) dz'`. Put `q(v) = e(pi/2 - v)` for `0 <= v <= pi`, positive inside, symmetric about `pi/2` and increasing on `[0,pi/2]`. With `z' = v - pi/2` the integral is `int_z^pi q(v) q(v-z) dv - int_0^z q(v) q(z-v) dv`. In the first integral put `v -> v + z` and keep only `0 < v < z`, which is allowed since `z < pi - z`. Then the difference is larger than `int_0^z q(v) { q(z+v) - q(z-v) } dv`. This is not negative, because `|z + v - pi/2| <= |z - v - pi/2|` for `z <= pi/2`. So the sum is strictly positive. QED

**Theorem 2.** Let `W(x,h)` be the generating function of Section 2, with fixed `u > 0`.

(a) It is analytic in `h` for `0 <= h < h_c`, `h_c = 1/(2 s_c)`, `s_c^2 = (4 + 2n) u`. For each `0 < h < h_c` it is the function of Lemma 8a for one value of `T`, and `T -> oo` as `h -> h_c`.

(b) As `T -> oo`, `M = 4 L_0 e^{-T} (1+o(1))`, and uniformly for `|Im t| <= pi`, `|Re t| <= T/2`,

(3.1) `X = M cosh(t) (1 + O(e^{-2(T-|Re t|)}))`, `W = X/(2-n) + s/(2+n) - K M^g cosh(g t) (1 + O(e^{-2(1-g)(T-|Re t|)}))`, `K = 2c/(4 L_0)^g > 0`,

where the relative error refers to sums with `cosh` replaced by its largest exponential.

(c) (3.3) `(s - s_c)/M^{2g}` tends to the constant `c/( c_1 (4 L_0)^{2g} )`, `c_1 = a/(8 S C^2)`, with `c`, `L_0` at `T = oo`. So the distance `mu` from the critical coupling is proportional to `M^{2g}`.

*Proof.* (a) For fixed `u` the quantities `s, L, M` and `W` are real analytic in `T`. As `T -> 0`, `M/L -> 1` and `s -> oo`, that is `h -> 0`. As `T -> oo`, `B_T -> a` and `D_T -> a^2/2`, so `L_0^2 -> 8 S^2 u/a^2` and `s^2 -> 8 C^2 u = (4+2n) u`.

`ds/dT` has no zero. Suppose `ds/dT = 0` at some `T`. Then `D = (dW/dT)|_X` satisfies the hypotheses of Lemma 8b, since the coefficient `u` of `1/X` is fixed. So `D = 0`. By Lemma 8c the derivative of `W` has an inverse square root at `-M` with a nonzero multiple of `dM/dT` as coefficient, and the same at `-L`. So `dM/dT = dL/dT = 0`. This contradicts `d(M/L)/dT != 0`, which holds because `M/L` is the complementary elliptic modulus and `T` is `pi/2` times a quotient of periods, strictly monotone in it. So `s` is strictly decreasing in `T`, and `h` increases from `0` to `h_c`.

For small `h` the function of Lemma 8a is the generating function. Indeed the number of decorated maps grows at most exponentially, so the series converge for small `h` and `V'(x)` is an arbitrarily small analytic perturbation of `x` on a neighbourhood of `[-3 sqrt(u), 3 sqrt(u)]`. By the standard one-cut theorem `W(x,h)` is then the transform of a positive density on one interval near `[-2 sqrt(u), 2 sqrt(u)]` which satisfies (3.0). The function of Lemma 8a has the same property for small `T`. By Poisson summation `X(r) = L_0 (pi/(2T)) { 1 - 4 e^{-pi^2/(2T)} cos(pi r/T) + ... }` for real `r`, and `D_T = (4 pi^2 S^2/T^2) e^{-pi^2/T}(1+...)`, so `L_0 = (sqrt(u) T/pi) e^{pi^2/(2T)}(1+...)`, and `B_T = (pi/(2T)) (S/C)(1+...)`. So `s -> oo`, the cut is centred at `X = -s` up to a vanishing error and has the half length `2 sqrt(u)(1+...)`, and the density is proportional to `sin(pi r/T)` up to a vanishing relative error, which is the semicircle. Both densities satisfy (3.0) and the strict inequality outside the cut, so both are the minimizer of the energy `-int int log|x-y| rho rho + (n/2) int int log(1-h(x+y)) rho rho + int (x^2/2) rho`. This is strictly convex on densities of mass `u` by the argument of Lemma 8b, so they agree. Both sides are analytic along the curve, so they agree for all `h < h_c`.

(b) In both sums the terms `m = 0` and `m = -1` dominate. `1/cosh(t-T) + 1/cosh(t+T) = 4 e^{-T} cosh(t) (1+...)`, and `cosh(a v)/cosh(v) = e^{-g|v|}(1 + O(e^{-2a|v|}))` gives `w = 2 e^{-gT} cosh(g t)(1+...)`. Insert `e^{-T} = M/(4L_0)`.

(c) Let `D = (dW/ds)|_X`. From (3.0), `D(X+i0) + D(X-i0) + n D(-X) = 1`, and `D = O(X^-2)` at infinity. By Lemma 8b there is only one such function. It is

`D = 1/(2+n) - { c_1 P_{1+g}(t) + c_2 P_{1-g}(t) }/P_1(t)`, `P_l(t) = sum_m sinh(l t_m)/cosh^2(t_m)`.

`P_1` is `-X'(t)/L_0`. The equation holds since `P_l(t+i pi) + P_l(t-i pi) = 2 cos(pi l) P_l(t) = n P_l(t)` for `l = 1 +- g` and `P_1(t +- i pi) = -P_1(t)`. The constants are fixed by the two conditions at infinity. For `T = oo` only one term of each sum is left and the conditions are `(c_1 + c_2) S = 1/(4 C^2)` and `(1+g) c_1 = (1-g) c_2`. The solution is `c_1 = a/(8 S C^2)`, as stated, and for finite `T` the coefficients change by terms that tend to zero. For `t` of order one, `P_{1+g}(t) = -4 e^{-aT} sinh(a t)(1+...)`, `P_1(t) = -4 e^{-T} sinh(t)(1+...)`, and `P_{1-g}` is smaller. So `D = -c_1 e^{gT} sinh(a t)/sinh(t) (1 + o(1))`. On the other hand (3.1) at fixed `X` gives

(3.2) `dW/dM|_X = -K g M^{g-1} sinh((1-g)t)/sinh t`,

because `dt/dM|_X = -cosh t/(M sinh t)` and `cosh(gt) sinh t - sinh(gt) cosh t = sinh((1-g)t)`. Hence `dM/ds = c_1 e^{gT} M^{1-g}/(K g) = c_1 (4L_0)^g M^{1-2g}/(K g)`. Integrate from `M = 0`. QED

So the scaling form (3.1) and the law (3.3) are proved and contain no free assumption. Two checks. At `Q = 1`, `h_c^2 = 1/(24 u)`. There every edge has the weight `2 h^2`, for the two states of the edge, so `2 h_c^2 = 1/12`, which is the known growth rate `12` of rooted planar maps. And `verify.py` compares the function of Lemma 8a with a direct solution of the recursion of the decorated maps.

**Lemma 9.** Put `X = M cosh t`. A solution of the scaled equation on the cut `(-oo,-1)` that is bounded at the edge and grows at most like `X^g` is a multiple of `cosh(g t)`.

*Proof.* `F(t) = W_h(cosh t)` is even and analytic in `|Im t| < pi`, and for real `u` the equation reads `F(u + i pi) + F(u - i pi) + n F(u) = 0`. This continues `F` to an entire even function with `F(t + 2 pi i) + n F(t + i pi) + F(t) = 0`. The characteristic numbers are `e^{i pi lambda}` with `2 cos(pi lambda) = -n = 2 cos(pi g)`, so `F(t) = e^{g t} p(t) + e^{-g t} p(-t)` with `p` entire and `i pi` periodic, a Laurent series in `e^{2t}`. The growth bound `|F| <= const e^{g |Re t|}` in the strip, and then in every horizontal strip by the recursion, leaves only exponents with `|g + 2j| <= g`. Since `g < 1` this is `j = 0`. QED

This is the uniqueness of the scaling function. It is not needed for Theorem 2.

## 4. Backbone response in the scaling region

### 4.1 The function k

Put `X = M cosh t`, `y = y_c + K M^g cosh(g t) + O(M)`, and use `v = g t`. The two sides of the cut are `t = r + i pi` and `t = r - i pi` with `r > 0`. From Section 2, `G'(x) = n W(1/h - x)`, whose singular part on the cut is `-n K M^g cosh(g r)`.

By Lemma 2, `k(y) y'(x) - G'(x)` is analytic in `x` outside the cut, and `k` is analytic in `y` inside the image of the cut. The inside contains `y = 0`, and in the scaling region it is the part `pi g < |Im v| <= pi` of the `v` plane, where the two lines `Im v = pi` and `Im v = -pi` are glued by `cosh v`.

**Lemma 10.** (a) The singular part of `k` is `M kappa`, with

`kappa = (c'/sin(pi/g)) cosh(t - i pi/g)` on the upper side, `kappa = (c'/sin(pi/g)) cosh(t + i pi/g)` on the lower side, `c' = sin(2 pi g)/g`.

It is unique up to adding `a_0 + a_1 (y - y_c)`, and such terms do not contribute to Theorem 1.

(b) For `1/2 < g < 1` the equation `sin(2 pi w) = (w/g) sin(2 pi g)` has exactly two solutions in `(0,1)`, both in `(1/2,1)`, counted with multiplicity. One is `w = g`.

*Proof.* (a) In the variable `v` the upper branch is `cosh((v - i pi)/g)`. It is even about `v = i pi`, so it is a function of `cosh v` that is regular there, and it is analytic in the inside region. The lower branch is its mirror image. On the two sides

`kappa = c' ( cot(pi/g) cosh t -+ i sinh t )`, with the upper sign on the upper side.

Since `dy/dX = K M^{g-1} g sinh(g t)/sinh t`, the product `k dy/dX` is `K M^g` times `c' g cot(pi/g) cosh t sinh(gt)/sinh t -+ i c' g sinh(g t)`. At `t = r +- i pi`, `sinh(g t) = sinh(g r) cos(pi g) +- i cosh(g r) sin(pi g)`. So

`-+ i c' g sinh(g t) = c' g sin(pi g) cosh(g r) -+ i c' g cos(pi g) sinh(g r)`.

Compare with `-c' g cot(pi g) cosh(g t) = -c' g cot(pi g) ( cosh(g r) cos(pi g) +- i sinh(g r) sin(pi g) )`, which is even and analytic in the strip. The difference is `c' g cosh(g r) ( sin(pi g) + cos^2(pi g)/sin(pi g) ) = c' g cosh(g r)/sin(pi g) = 2 cos(pi g) cosh(g r) = -n cosh(g r)`. This is the scaled `G'`. So `k y' - G'` is even and analytic in the strip, as required. If two solutions have a difference `d(y)`, then `d(y) y'` is analytic both inside and outside, so `d` is an entire function of `y`. Since `|kappa| = O(|Y|^{1/g})` with `Y = cosh(g t)` and `1/g < 2`, `d = a_0 + a_1 Y`. Constant and linear terms in `k` drop out, because with `y = x - W` and `W_d = O(1/x)` one has: `k = 1` and `k = y` give in Theorem 1(a) only a constant and negative powers, and give in (b) `Res W_d^3 dx = 0`, and in (c) `Res W_d^2 dx = 0` and `Res (dy/dc) W_d^2 dx = 0`. A quadratic term `(y - y_c)^2` has relative size `M^{2g - 1}`, which tends to zero because `g > 1/2`.

(b) On `(0,1/2]` the left side is nonnegative and the right side is negative. On `(1/2,1)` put `phi(w) = sin(2 pi w)/w`. It is negative inside and zero at both ends. `phi' = 0` means `tan(z) = z` with `z = 2 pi w` in `(pi, 2 pi)`. This has exactly one solution, in `(pi, 3 pi/2)`, since `tan z - z` is increasing there from `-pi` to `+oo`, and `tan z <= 0 < z` in `(3 pi/2, 2 pi)`. So `phi` decreases and then increases and takes each value between its minimum and zero twice. QED

### 4.2 The leg

**Lemma 11.** Let `eta = A cosh(w t)`, so that `W_d = A w sinh(w t)/(M sinh t)`. It satisfies Theorem 1(a) with the singular `k` of Lemma 10 if and only if `sin(2 pi w) = (w/g) sin(2 pi g)`, for `w` not an integer multiple of `1/2`.

*Proof.* From Lemma 6(b), `eta(r + i pi) + eta(r - i pi) = -Gd + const` on the cut. So Theorem 1(a) says that `k W_d - (eta(r + i pi) + eta(r - i pi))` is the boundary value on both sides of one even function analytic in the strip. With `k W_d = kappa A w sinh(w t)/sinh t` and the decomposition of `kappa`, the part with `cot(pi/g)` is already of this type. What remains, divided by `A`, is `-+ i c' w sinh(w t) - 2 cosh(w r) cos(pi w)` at `t = r +- i pi`. The even solutions with the exponent `w` are `a cosh(w t)`. Comparison of `sinh(w r)` gives `a = -c' w cot(pi w)`. Comparison of `cosh(w r)` gives `c' w sin(pi w) - 2 cos(pi w) = a cos(pi w)`, that is `c' w = 2 sin(pi w) cos(pi w) = sin(2 pi w)`. QED

With `w = g s` this is `sin(2 pi g s) = s sin(2 pi g)`. By (3.3) and the Liouville relation in Section 5 the scaling dimension is `x = (g/2)( (w/g)^2 - (1 - 1/g)^2 )`. This is the equation for the backbone exponent of arXiv:2410.06419 (Section 4) and the work cited there. At `Q = 1` it gives `x = 0.356667`, rounded to nearest.

*Which solution.* `w = 0` gives no leg. `w = g` is the translation leg, `W_d` proportional to `W'(x)`. For `omega > g` it is larger than the `omega` leg at small `X`. It still gives no nonanalytic contribution. Every cubic term with a translation leg vanishes, by Lemma 12(c). In the two-point sum there are two terms with it. The mixed term of the translation leg and the `omega` leg would be of order `M^{g + omega}`, which for `omega > g` is more singular than the term `M^{2 omega}` used below. It vanishes by Lemma 12(e). The term with two translation legs is proportional to `M^{2g}`, that is to `mu`, which is analytic in the coupling and has no effect at a fixed large number of edges. Solutions with `w > 1` have larger dimensions. So the leading nonanalytic terms come from the other solution `omega` of Lemma 10(b) alone, provided its amplitude is not zero and corrections to the legs give no more singular nonanalytic term. This is hypothesis (H1). The condition on the corrections is a real one for small `Q`. By counting powers, a relative correction `M^{2g-1}` to the two translation legs would give `M^{4g-1}`, which is more singular than `M^{2 omega}` for `g` below about 0.645, and a relative correction `M^{1-g}` would give `M^{1+g}`, which is more singular for `g` below about 0.626. At `Q = 1` neither is. The fits in Section 4.5 show no such terms at `g = 0.6`.

*Amplitude.* For `M << X << 1` the leg is the solution at the critical point, `W_d = a_0 w X^{w-1}` with `a_0` independent of `M`. Since `cosh(w t)` is asymptotic to `(2X/M)^w/2`, `A = 2 a_0 (M/2)^w`.

### 4.3 Cubic and quadratic terms

**Lemma 12.** Let `w_1,w_2,w_3` be legs with amplitudes `A_i`. Put `P = prod A_i w_i/(K M^{1+g})`.

(a) `T = P prod sin(pi w_i)/(g sin(pi g))`.

(b) `Res k'(y) W_1 W_2 W_3 dx = -P (sin(2 pi g)/(pi g^2)) J(w_1,w_2,w_3)`, `J = f.p. int_0^oo cosh t prod sinh(w_i t)/(sinh(g t) sinh^2 t) dt`.

(c) If `w_1 = g` (translation leg) and `w_2 = a`, `w_3 = b` are any two solutions of the equation of Lemma 11, equal or not, `w = g` allowed, then (a) + (b) = 0.

(d) `d/dM F_br'' = (A^2 w^2/M) ( cos(2 pi w) - sin(2 pi w)/(2 pi w) )`. For the whole cluster (`k = 0`, `w = 1/2`) it is `-A^2/(4M)`.

(e) If `a` and `b` are two different solutions of the equation of Lemma 11 in `(0,1)`, the mixed term of the legs `a` and `b` in `d/dM F_br''` is zero.

*Proof.* (a) Near the scaling region the only zero of `dx` is `t = i pi`, where `X = -M`. Here `d eta_i = A_i w_i sinh(w_i t) dt`, `dx = M sinh t dt`, `dW = -K M^g g sinh(g t) dt`. At `t = i pi` the function `sinh t` has the derivative `-1`. So `T = -prod(A_i w_i i sin(pi w_i)) / ( M (-1)(-K M^g g) i sin(pi g) )`. With `i^3/i = -1` this is the claim. The points `t = i pi` and `t = -i pi` are the same point of the curve.

(b) The residue at infinity is the integral over a counterclockwise contour around the cut, divided by `2 pi i`. It runs from `oo - i th` to `-i th` on the lower side and from `i th` to `oo + i th` on the upper side, `0 < th < pi`. The points `i th` and `-i th` have the same `X`. With `k' = (dk/dt)/(dy/dt)` the integrand on the upper side is `P (c'/(g sin(pi/g))) sinh(t - i pi/g) prod sinh(w_i t)/( sinh(g t) sinh^2 t ) dt`. On the lower side `i pi/g` changes sign. The substitution `t -> -t` maps the lower integral to the integral of the upper integrand from `-oo + i th` to `i th`. So the sum is one integral over the line `Im t = th`. The integrand is regular at `t = 0`, because the numerator has a zero of order three there, so the line can be moved to the real axis. There `sinh(t - i pi/g) = sinh t cos(pi/g) - i cosh t sin(pi/g)`. The first part gives an odd integrand and no contribution. The second gives `(1/(2 pi i)) (-i) P (c'/g) 2 J = -P c' J/(pi g)`. This is (b) if the integral converges. Otherwise see 4.4.

(c) With `w_1 = g` the factor `sinh(g t)` cancels. Integration by parts with `cosh t/sinh^2 t = -d(1/sinh t)/dt` and `int_0^oo sinh(z t)/sinh t dt = (pi/2) tan(pi z/2)` give, by continuation in `a` and `b`,

`J(g,a,b) = (pi/4) { (a+b) tan(pi(a+b)/2) - (a-b) tan(pi(a-b)/2) }`.

Put `L = sin(2 pi g)/g`, so `L a = sin(2 pi a)` and `L b = sin(2 pi b)`. With `S = pi(a+b)` and `D = pi(a-b)` one has `L(a+b) = 2 sin S cos D` and `L(a-b) = 2 cos S sin D`. So `(L/pi) J(g,a,b) = sin^2(S/2) cos D - sin^2(D/2) cos S = ( (1 - cos S) cos D - (1 - cos D) cos S )/2 = (cos D - cos S)/2 = sin(pi a) sin(pi b)`. The sum of (a) and (b) is `(P/g)( sin(pi a) sin(pi b) - (L/pi) J(g,a,b) ) = 0`.

(d) Use Theorem 1(c) and (d) with `c = M` in the variable `X`. By (3.2) the leg of `M` is `-K g M^g sinh((1-g)t) dt`, which at `t = i pi` has the coefficient `-K g M^g i sin(pi g)`. The square of `A w sinh(w t)` there is `-A^2 w^2 sin^2(pi w)`. The denominator is the same as in (a), `dx dW = (t - i pi) M K M^g g i sin(pi g) dt^2` to leading order. So `T(d,d,M) = -A^2 w^2 sin^2(pi w)/M`.

For the second term, `k = M kappa`. On the upper side `dk/dM|_X = (c'/sin(pi/g)) { cosh(t - i pi/g) - sinh(t - i pi/g) cosh t/sinh t } = i c'/sinh t`. On the lower side it is `-i c'/sinh t`. As in (b) the two sides combine to one line integral, and

`-Res (dk/dM)|_X W_d^2 dx = -(1/(2 pi i)) (i c' A^2 w^2/M) 2 int_0^oo sinh^2(w t)/sinh^2 t dt = -(c' A^2 w^2/(2 pi M)) (1 - pi w cot(pi w))`,

with `int_0^oo sinh^2(w t)/sinh^2 t dt = (1 - pi w cot(pi w))/2` for `0 < w < 1`. The additive terms of Lemma 10(a) do not contribute. Insert `c' = sin(2 pi g)/g = sin(2 pi w)/w`. The sum is

`-(A^2 w^2/M) { sin^2(pi w) + sin(2 pi w)/(2 pi w) - cos^2(pi w) } = (A^2 w^2/M) { cos(2 pi w) - sin(2 pi w)/(2 pi w) }`.

For the whole cluster only `T` is present, and the pure `u` leg is `W_d = 1/sqrt((x-x_-)(x-x_+))`, which is proportional to `1/cosh(t/2)` near the right end, so `w = 1/2` and the value is `-A^2/(4M)`. QED

*Proof of (e).* The right side of Theorem 1(c) is a quadratic form in `W_d`. Take its bilinear form at the legs `W_a`, `W_b` with amplitudes `A_a`, `A_b`. The two steps in the proof of (d) give

`T(a,b,M) - Res (dk/dM)|_X W_a W_b dx = -(A_a A_b a b/M) { sin(pi a) sin(pi b) + (L/pi) I(a,b) }`, `L = sin(2 pi g)/g`, `I(a,b) = int_0^oo sinh(a t) sinh(b t)/sinh^2 t dt`.

The integral in (d) with `z = 2w` reads `int_0^oo (cosh(z t) - 1)/sinh^2 t dt = 1 - (pi z/2) cot(pi z/2)` for `|z| < 2`. With `2 sinh(a t) sinh(b t) = cosh((a+b)t) - cosh((a-b)t)` it gives

`I(a,b) = (pi/4) { (a-b) cot(pi(a-b)/2) - (a+b) cot(pi(a+b)/2) }`.

Put `S = pi(a+b)`, `D = pi(a-b)`. As in (c), `L(a+b) = 2 sin S cos D` and `L(a-b) = 2 cos S sin D`. Since `sin(S) cot(S/2) = 1 + cos S`, `(L/pi) I = (1/2) { cos S (1 + cos D) - cos D (1 + cos S) } = (cos S - cos D)/2 = -sin(pi a) sin(pi b)`. So the braces vanish. QED

### 4.4 The finite part

For `p = 3 omega - 1 - g < 0` the integral `J` converges. This is the region of larger `g` (`Q` above about 2.98). For `p >= 0` the contour integral in Theorem 1(b) is not dominated by the scaling region. The integral up to a fixed small `X = X_0` is then expanded for `X >> M`. With `A = 2 a_0 (M/2)^omega` the integrand is

`const * a_0^3 X^{3 omega - 2 - g} { 1 + c_1 (M/X)^{2g} + c_2 (M/X)^{2 omega} + c_3 (M/X)^2 + ... } dX`.

The terms that grow with `X_0/M` are only the first one, which is independent of `M`, and, if `q = 3 omega - 1 - 3g >= 0`, the second one, which is `M^{2g}` times a constant and so proportional to `mu`. The exponents of the other terms, `omega - 1 - g`, `3 omega - 3 - g`, `3 omega - 1 - 5g` and below, are negative because `omega < 1` and `g > 1/2`. Terms of order `mu^0` and `mu^1` are analytic in the coupling. They do not affect the coefficient at a fixed large number `N` of edges beyond what the nonanalytic term gives. The nonanalytic term is `M^{3 omega - 1 - g}` times the finite part, which is the formula for `J` in Section 0. So with `P = A^3 omega^3/(K M^{1+g})`

(4.1) `F_br''' |_sing = P { sin^3(pi omega)/(g sin(pi g)) - (sin(2 pi g)/(pi g^2)) J }`.

### 4.5 A numerical test of (H1) on the decorated map

This test is not part of the proof. At a fixed coupling `h < h_c` the function `W` is known exactly (Theorem 2). Theorem 1(a) is then a linear system for the coefficients `e_n` of the response, without any scaling assumption. `src/response.py` solves it and gives `Phi''(1)` and `Phi'''(1)` of the decorated map. The whole response is used, including the translation leg. At small `h` the results agree with a hand count (one 2-cycle and one triangle). Near `h_c` the data are fitted by a polynomial in `1 - (h/h_c)^2` plus `b_2 M^{2 omega}(1 + ...)` or `b_3 M^{3 omega - 1 - g}(1 + ...)`. The amplitude `a_0` cancels in `b_3/|b_2|^{3/2}`, and Section 4 predicts

`b_3/|b_2|^{3/2} = +- (omega^3/K) { sin^3(pi omega)/(g sin(pi g)) - (sin(2 pi g)/(pi g^2)) J } / |omega (cos(2 pi omega) - sin(2 pi omega)/(2 pi omega))/2|^{3/2}`,

with `K` from Theorem 2 and the sign of `a_0`. The fitted ratio divided by this number is `-0.99` at `Q = 1` and `+1.00` at `Q = 2`. The fit was chosen after a scan. Over 192 (`Q = 1`) and 182 (`Q = 2`) choices of the window and of the numbers of terms, those with relative residuals below `1e-8` for both sums (63 and 87 fits) have the medians `-0.993` and `+1.002`. Half of them lie in `[-0.997, -0.990]` and `[0.998, 1.011]`. The extremes are `-1.005` and `-0.985` at `Q = 1`, and `0.745` and `1.371` at `Q = 2`, where fits with many terms are unstable.

A third point, `g = 0.6` (`Q = 0.382`), lies where the corrections discussed in 4.2 could matter most. There the same fit gives `-0.961`, which is 4 percent off. Over 192 choices, the 99 fits with residuals below `1e-8` have the median `-0.998`, and half of them lie in `[-1.013, -0.984]`. The extremes are `-1.230` and `-0.800`. This point supports the formula less sharply than the other two.

The terms that should be absent were also left free. With a free term `M^{g + omega}` in the pair sum, the fits with residuals below `1e-10` (out of 108 choices) give for its amplitude the median `-0.0004` at `g = 0.6` and `-0.006` at `Q = 1`, against leading amplitudes of about `0.22` and `0.43`. A free term `M^{4g-1}` in the pair sum at `g = 0.6` has the median `-0.0003`, and a free term `M^{4g-2}` in the triple sum has the median `0.000003` against `-0.157`. Free terms `M^{1+g}` in the pair sum and `M^g` in the triple sum at `g = 0.6` have the medians `-0.005` and `0.00003`. So no term more singular than those of the `omega` leg is seen. This is numerical evidence and not a proof.

*The same test in quadruple precision.* The fits above are limited by double precision. `src/response_quad.cpp` repeats the calculation with about 33 digits at 51 couplings for each of the three values of `g`, and `src/response_fit.py` fits these data with 100 digit arithmetic. Family A is the one used above, with more terms. For all 42 points with `M < 0.6` the fitted ratio over the closed form is

| polynomial + powers of `M` | 3+8 | 4+12 | 5+16 | 6+20 | 7+24 | 8+28 |
|---|---|---|---|---|---|---|
| `Q = 1` | -0.9773 | -0.9883 | -0.9934 | -0.9970 | -0.9980 | -0.9985 |
| `Q = 2` | 1.1148 | 0.9973 | 0.9981 | 1.0000 | 1.0001 | 1.0001 |
| `g = 0.6` | -0.7849 | -0.9834 | -0.9906 | -0.9962 | -0.9954 | -0.9964 |

The largest relative residual falls from about `1e-7` in the first column to `2e-25` at `Q = 1` and below `1e-27` at the other two points. In the windows `M < 0.1` and `M < 0.25` the fits with the most terms lie within 0.7 percent of `+-1`. All fits are listed in `runs/response_quad_fits_Q1.txt`, `runs/response_quad_fits_Q2.txt` and `runs/response_quad_fits_g0.6.txt`. At `g = 0.6` the 4 percent difference seen above shrinks to 0.4 percent, so most of it came from the short fit and the limited precision. Terms that should be absent were again left free in family A. The amplitude of `M^{g + omega}` over `b_2` is `-0.012`, `-0.0055`, `-0.0029` at `Q = 1` for 5+16, 6+20 and 7+24 terms, and `0.02`, `-0.0003`, `-0.00007` at `g = 0.6`. That of `M^{4g-1}` at `g = 0.6` is `0.01`, `-0.0002`, `-0.00004`. They shrink as terms are added.

*Limit of this test.* The result depends on the assumed exponents. The exponent equation also has complex roots, the first at `1.726 + 0.232 i` for `Q = 1`. Their legs are less singular and can be present. When they are added with their own series (family B), the fits are badly conditioned. Their residuals are as small as those of family A, but the amplitudes do not settle. At `Q = 1` the fitted `b_2` then lies between `0.29` and `0.81` instead of near `0.414`, and the ratios scatter widely, with both signs. At `Q = 2` and `g = 0.6` the scatter is larger still. So the data agree closely with the predicted exponents and amplitudes, but they do not determine the amplitudes without that input. This supports (H1) and does not establish it.

In family A both amplitudes `b_2`, `b_3` are clearly different from zero, so the data support (H1) at these values of `Q`. Without the contour term the prediction is wrong by a factor larger than ten. The signs are explained by the crossing of the roots. For `omega > g` the translation leg `X^{g-1}` is the larger one at small `X` and carries the positivity of `W_d`, and `a_0` is negative. At `omega = g` the sign of `a_0` and the sign of the braces change together.

## 5. From the random map to the plane

Let `gamma = 2 sqrt(g)` and `Q_L = gamma/2 + 2/gamma`, so that `gamma^2 = 4g`, that is `kappa = 4/g` in `(4,8)`. To a field with leg exponent `w` belongs the charge `alpha_L = Q_L - w/sqrt(g)`. The rule to be used is

(5.1) `Z_ijk = N n_i n_j n_k c_ijk C_L(alpha_i, alpha_j, alpha_k)`,

where `Z_ijk` is the coefficient of the singular part of a sphere three-point sum, `c_ijk` is the plane three-point coefficient with respect to the sphere normalized by `<1> = 1`, `C_L` is the Liouville (DOZZ) constant, `n_i` depends only on the field and `N` only on `g`. Derivatives with respect to the coupling insert the identity, with `alpha_L = gamma`.

**Lemma 15 (factorization).** Let `Gamma` be a random conformally invariant configuration on the sphere with law `P`, independent of the Liouville field. Let `b` run over a countable family of components of `Gamma`. Let each `b` carry random measures `M_{b,i}` on the sphere, depending on `Gamma` and the field `phi`, and let `alpha_i < Q_L`, such that for all `i,j,k`

(5.0) `LF(d phi) P(d Gamma) sum_b M_{b,i}(dz_1) M_{b,j}(dz_2) M_{b,k}(dz_3)`, integrated over `Gamma`, equals `LF^{(alpha_i,z_1),(alpha_j,z_2),(alpha_k,z_3)}(d phi) G_ijk(z_1,z_2,z_3) dz_1 dz_2 dz_3`

with continuous functions `G_ijk`, and such that `M_{b,i}(C)` does not change under conformal maps of the quantum surface. Here `LF` is the Liouville field on the plane. Let `QS` be the quantum sphere with parameter `gamma`, let `A` be its area and suppose the extended Seiberg bounds of arXiv:2107.01788, eq. (2.1). Then under `QS x P` the measure of `A` weighted by `sum_b M_{b,i}(C) M_{b,j}(C) M_{b,k}(C)` has the density

`N_0 G_ijk(u_1,u_2,u_3) C_L(alpha_i,alpha_j,alpha_k) A^{q-1}/Gamma(q)`, `q = (alpha_i + alpha_j + alpha_k - 2 Q_L)/gamma`,

where `u_1,u_2,u_3 = 0, 1, e^{i pi/3}` and `N_0` depends only on `gamma`.

*Proof.* By Theorem 1.2 of arXiv:2104.09477 the image of `QS` under an independent conformal map drawn from the Haar measure `m` of the Moebius group is a constant times `LF`. `Gamma` is conformally invariant, so the same is true for the pair. Apply this to the sum with three marked points. On the left the marked points `z_1,z_2,z_3` are the images of the three marked points of the surface. For a fixed surface their distribution under `m` is a constant times `|z_12 z_13 z_23|^{-2} dz_1 dz_2 dz_3`, because the group acts simply transitively on triples of distinct points and this is the invariant measure. So the left side is this measure times the wanted weighted law of `A`. On the right use (5.0) and compare the densities at `(u_1,u_2,u_3)`, where all distances are 1. This gives a constant times `G_ijk(u_1,u_2,u_3)` times the law of the area under `LF` with the three insertions at the `u_i`. By Proposition 2.3 of arXiv:2107.01788 that law is `C_L A^{q-1}/(2 Gamma(q)) dA`. QED

*Comments.* (i) For the area measure, (5.0) holds with `alpha = gamma` and no dependence on `z` (Lemma 2.4 of arXiv:2107.01788). For a Gaussian multiplicative chaos over a measure `sigma_b` that depends only on `Gamma` it holds with `G` the correlation function of the `sigma_b` (Lemma 2.5 there). For the natural measure on a CLE cluster see Lemma 5.3 there. (ii) If `sigma_b` is conformally covariant with scaling dimension `x`, invariance of the total mass requires `alpha Q_L - alpha^2/2 = 2 - x`. With `alpha = Q_L - w/sqrt(g)` this is `x = (w^2 - (1-g)^2)/(2g)`, the dimension in Section 4.2. (iii) The bounds needed hold on the whole branch. For `(B,B,B)`, `-q = (3 omega - 1 - g)/(2g)` has to be below `min(1/g, omega/g)`, which is `3 omega < 3 + g` and `omega < 1 + g`. For `(B,B,1)`, `-q = (omega - g)/g` has to be below `min(1, omega, 1-g)/g`, which is `omega < 1`. For `(1,1,1)`, `-q = (1-2g)/g < 0`. (iv) If `q > 0` the Laplace transform in the area is `C_L mu^{-q}`. If `q < 0` is not an integer, `C_L mu^{-q}` is its nonanalytic part. This is the finite part of 4.4.

**Hypothesis (H2).** The configuration of bridge-free components has a conformally invariant limit `Gamma` with block measures whose three-point and two-point functions are the limits in the question up to normalization of the marks. And the leading singular parts at the critical coupling of the sums `F_br'''`, `d/ds F_br''` and `d^3 F_tot/ds^3` of the decorated maps are, up to one factor for each marked block site, one factor for each derivative `d/ds` and one common factor, the Laplace transforms of Lemma 15 with `w = omega` for a block site and the area measure for `d/ds`.

Under (H2), Lemma 15 is the rule (5.1).

*Consistency of exponents.* `C_L` scales as `mu^{(2 Q_L - sum alpha_i)/gamma}`. For three equal legs this exponent is `(3w - 1 - g)/(2g)`. With `mu ~ M^{2g}` this is `M^{3w-1-g}`, the power in (4.1). For `(w, w, identity)` it gives `M^{2w - 2g}` for the derivative with respect to `mu`, in agreement with Lemma 12(d). The identity leg has `w = 1 - g`, which is the exponent in (3.2). The condition `p < 0` is the Seiberg bound `sum alpha_i > 2 Q_L`. Beyond it `C_L` is defined by the same continuation as the finite part, or by fixing the area. The KPZ relation for `alpha_L` is the dimension formula in Section 4.2.

*Elimination of `C_L`.* By eq. (1.3) of arXiv:2107.01788 (due to Zamolodchikov and to Kostov and Petkova), `C_L(1,2,3) C_L(gamma,gamma,gamma)^{1/2} prod_i C_L(i,i,gamma)^{-1/2} C_im(1,2,3) = 1`, with `C_im` at the charges `alpha_L/2 - sqrt(g) = -(1/2)(sqrt(g) - 1/sqrt(g) + w/sqrt(g))`. So for the backbone field `B`

`Z_BBB |Z_111|^{1/2} / |Z_BB1|^{3/2} = ( c_BBB/c_BB1^{3/2} ) / C_im`, and `c_BBB/c_BB1^{3/2} = R_BB`,

since `c_BB1` is the two-point coefficient. All of `N`, `n_B`, `n_1` cancel. So

(5.2) `R_BB = |C_im| |Z_BBB| |Z_111|^{1/2} |Z_BB1|^{-3/2}`.

*Insertion.* `Z_BBB` is (4.1). `Z_BB1` is Lemma 12(d) times `dM/ds`. `Z_111` is (2.1) with Theorem 2. With (3.2), as in Lemma 12(a), `T(M,M,M) = -K^2 g^2 M^{2g-1} sin^2(pi g)`. So `|Z_111| = 2 K^2 g^2 sin^2(pi g) M^{2g-1} |dM/ds|^3`. In (5.2) the amplitude `A`, the constant `K`, the scale `M` and `dM/ds` cancel, and

`R_BB = |C_im| sqrt(2) | sin^3(pi omega) - (sin(pi g) sin(2 pi g)/(pi g)) J | / | cos(2 pi omega) - sin(2 pi omega)/(2 pi omega) |^{3/2}`.

With `sin(2 pi g) = 2 sin(pi g) cos(pi g)` this is the Result.

*Calibration.* For a whole cluster `k` is absent, `w = 1/2`, and the same steps give `R_FK = sqrt(2) C_im(w = 1/2)`. This is the formula of Delfino and Viti. It is proved for the CLE clusters in arXiv:2107.01788. The factor `sqrt(2)` arises here from the factor 2 in (2.1), the two kinds of clusters, in agreement with the explanation given there.

## 6. Edge cases

**Lemma 13.** The integral for `J` in Section 0 converges absolutely for `1/2 < g < 1`, except that the explicit terms have a pole where `p = 0` or `q = 0`. There `C_im` has a simple zero.

*Proof.* As `t -> 0` the integrand `f` tends to zero and the subtractions are bounded. As `t -> oo`, `f = (e^{pt}/2)(1 - e^{-2 omega t})^3 (1 + e^{-2t}) / ((1 - e^{-2gt})(1 - e^{-2t})^2)`, and after the two subtractions the remaining exponents are at most the maximum of `omega - 1 - g`, `3 omega - 3 - g`, `3 omega - 1 - 5g`, all below `-1/2`. `C_im` contains `Y((g+1-3 omega)/(2b))`. The argument is `0` for `p = 0` and `-b` for `q = 0`, and `Upsilon_b` has simple zeros there. QED

**Lemma 14.** At the point `g_*` with `tan(2 pi g) = 2 pi g`, `g_* = 0.71515` (rounded), the formula has a finite limit.

*Proof.* Let `delta = omega - g`. Near `g_*`, `|C_im|` behaves as `|delta|^{-3/2}` because of `Y((g-omega)/b)`. With `L = sin(2 pi g)/g`, `cos(2 pi omega) - sin(2 pi omega)/(2 pi omega)` is `1/(2 pi)` times the derivative at `omega` of `sin(2 pi w) - L w`, whose zeros `g` and `omega` merge to a double zero, so it is of order `delta`. It remains to show that the vertex `v(p_1,p_2,p_3)`, the braces of (4.1) with general legs `w_i = g + p_i`, is `O(delta^3)` at `p_i = delta`. `v` is symmetric and analytic near zero. Write its Taylor polynomial as `A_1 sum p_i + A_2 sum p_i^2 + A_3 sum_{i<j} p_i p_j + O(3)`. There is no constant term by Lemma 12(c) for `(g,g,g)`. Lemma 12(c) for `(g,g,omega)` gives `A_1 + A_2 delta = O(delta^2)`. For `(g,omega,omega)` it gives `2 A_1 + 2 A_2 delta + A_3 delta = O(delta^2)`, so `A_3 = O(delta)`. At `p_i = delta` the sum is `3 delta (A_1 + A_2 delta) + 3 A_3 delta^2 + O(delta^3) = O(delta^3)`. QED

*The end `g -> 1`.* `omega -> 1/2`, `J` stays bounded since `p -> -1/2`, and its prefactor `2 sin^2(pi g) cos(pi g)/(pi g)` vanishes. So `R_BB -> sqrt(2) C(1, 1/4) = 2^(1/4)`, the value of the FK constant at `Q = 4`. This limit is automatic: the bridge term drops out and the formula reduces to the FK constant. So it is no test of the bridge term. That `R_BB(Q=4) = 2^(1/4)` was already public (issue 3773, with arXiv:2612.35178 for the FK value).

*The end `g -> 1/2`.* Numerically `R_BB Q^{1/4}` is 0.7253, 0.6682 and 0.6621 at `g - 1/2 = 0.01, 0.001, 0.0001`, so `R_BB` grows like about `0.66 Q^{-1/4}`. The power agrees with a heuristic count. For `Q -> 0` the clusters become trees, and one extra cycle costs a factor `sqrt(Q)`. A large bridge-free component then has a probability of order `sqrt(Q)`, which enters `P_3` once and the denominator with the power `3/2`. The count exchanges the limits of large distance and small `Q`, so it is a consistency check and not a proof.

## 7. Comparison

This section is not part of the derivation. All numbers in brackets are statistical errors of the last digits.

*Published simulation* (arXiv:2511.10393, Table 1).

| Q | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 |
|---|---|---|---|---|---|---|---|
| formula | 1.27715 | 1.24090 | 1.21938 | 1.20518 | 1.19545 | 1.18909 | 1.18921 (limit) |
| simulation | 1.2771(4) | 1.2401(1) | 1.2188(6) | 1.2063(2) | 1.199(2) | 1.194(2) | 1.19(2) |

The value at `Q = 1`, the one given in the question, agrees. The differences (formula minus published value) at the other points are `+0.0008` at `Q = 1.5` (8 quoted errors), `+0.0006` at `Q = 2` (1.0), `-0.0011` at `Q = 2.5` (5.6), `-0.0035` at `Q = 3` (1.8) and `-0.0049` at `Q = 3.5` (2.5). If the quoted errors are read as standard deviations, the sum of squares over the six points below `Q = 4` is about 106.

**What this means.** If the published errors at `Q = 1.5` and `Q = 2.5` are right, the formula is refuted there, and then (H1) or (H2) fails. We cannot decide this.

*Against the formula.* The authors write that their final error "also accounts for the observed variation of R_j when L_min and/or y' are varied, providing a conservative (though subjective) estimate of uncertainty". The same simulation reproduces the exactly known FK constants at the same `Q` within one quoted error: 1.03638(8) against 1.03639 at `Q = 1.5`, and 1.0707(1) against 1.07071 at `Q = 2.5`. So an error that is too small by a factor of 6 to 8 is not seen in their FK data.

*For the formula.* The backbone corrections are slower than those of the FK clusters. The published backbone errors at `Q = 1.5` and `2.5` (0.0001 and 0.0002) are smaller than at `Q = 1`, `2` and `3` (0.0004, 0.0006, 0.002). The paper shows its fits on this branch only for `Q = 1, 2, 3` among the values below 4, so the fits at `Q = 1.5` and `2.5` cannot be inspected. The data are taken at distances `sqrt(L/2)`. None of this explains the differences.

*Own simulation* (`src/mc.c`, square torus, `L` up to 4096 at `Q = 1` and 2048 at `Q = 1.5` and `2.5`). It supports the formula only at `Q = 1`, where the fit gives 1.27653(33) with a free and 1.27710(7) with a fixed correction exponent. It did not meet the rule fixed before the final data (agreement within 3 standard errors): at `Q = 1.5` the backbone fit 1.23824(71) is 3.75 standard errors below the formula, the exactly known FK constants are missed by 2.6 and 2.7 errors at `Q = 1.5` and `2.5`, and other forms of the fit, tried afterwards, move the backbone value by more than its error. So it adds nothing to the question at `Q = 1.5` and `2.5`. `verify.py` prints all fits.
