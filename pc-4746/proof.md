# One-body potentials make every discrete level of interacting fermions simple

## 0. Statement and conventions

Fix `d, N >= 1`, an open set `Omega` in `R^d`, and an even real `w` in `(L^p+L^inf)(R^d)`, with `p = 1` for `d = 1`, `p > 1` for `d = 2`, `p = d/2` for `d >= 3`.
Put `V = (L^p+L^inf)(Omega, R)` with the usual norm `||u||_V = inf{ ||a||_p + ||b||_inf : u = a + b }`. For `v` in `V`,

    H_N(v) = T + sum_i v(x_i) + W,   T = -sum_i Laplacian_i,   W = sum_{i<j} w(x_i - x_j)

acts on antisymmetric functions in `L^2(Omega^N)` with form domain `Q_0 = H^1_0(Omega^N)` (antisymmetric part). `E_0(v) <= E_1(v) <= ...` are the min-max values.
`Sigma(v) = sup_j E_j(v)` is the bottom of the essential spectrum (`+inf` if there is none).

**Theorem 1.** Let `k >= 0` and let `v` in `V` satisfy `E_k(v) < Sigma(v)`. For every `delta > 0` there is a real `b` in `L^inf(Omega)` with `||b||_inf < delta` such that
`E_k(v+b)` is a simple eigenvalue and `E_k(v+b) < Sigma(v+b)`.

Since `||b||_V <= ||b||_inf`, this gives the density asked for, for all `d, N, k, w` and `Omega` in the question. The hypotheses `w >= 0`, `Omega` connected and
`Omega` Lipschitz are not used. Only one-body potentials are changed. The pair potential `w` stays fixed.

**Idea.** If density fails, some level is exactly `m`-fold, `m >= 2`, for all potentials in an open ball. A bounded, rapidly oscillating one-body potential changes the effective
mass of the particles, from kinetic energy `T` to `tau T` with `tau < 1`. So the level is also exactly `m`-fold for `tau T + v + W` on an open set of `(v, tau)`.
Dividing by `tau` makes the coupling of `W` a free parameter. Analytic continuation in that parameter reaches coupling zero and produces an `m`-fold level
of a non-interacting operator with a potential of our choice. For a good choice all levels of that operator are simple. This is a contradiction.

**Conventions.** All functions are real (the operators are real, so multiplicities do not change). `D = Nd`, `X = (X_a)`, `a = 1..D`, are the coordinates of `R^D`. Functions on `Omega^N` are extended by 0.
`||f||_{H1}^2 = ||grad f||^2 + ||f||^2`. An inequality that contains `E_{-1}` is dropped. `C` denotes constants that may change.

## 1. Preliminaries

**Lemma 1 (form bounds).** Let `U(X) = sum_i v(x_i) + W(X)` with `v` in `V`.
(a) `int |sum_i u(x_i)| f^2 <= C ||u||_V ||f||_{H1}^2` for `u` in `V`, `f` in `Q_0`, with `C = C(d,p,N)`.
(b) For every `eta > 0` there is `C_eta` with `int |U| f^2 <= eta ||grad f||^2 + C_eta ||f||^2` for `f` in `Q_0`.
(c) If `f_n -> f` weakly in `H^1` and strongly in `L^2`, with `f_n` in `Q_0`, and if `P_n` are measurable with `0 <= P_n <= M` and `P_n -> 1` weakly-* in `L^inf(R^D)`, then `int P_n U f_n^2 -> int U f^2`.

*Proof.* (a) By the Sobolev inequality in `R^d`, `H^1(R^d)` embeds in `L^{2p'}(R^d)`, `1/p + 1/p' = 1` (for `d = 1`: `L^inf`, for `d = 2`: `2p' < inf`, for `d >= 3`: `2p' = 2d/(d-2)`).
Hölder gives `int |u| h^2 <= C ||u||_V ||h||_{H1}^2` on `R^d`. Apply this in the variable `x_i` with the others fixed and integrate. The same bound holds for `w(x_i - x_j)`, with `x_j` fixed,
by translation invariance, with `||w||` in place of `||u||_V`.
(b) Let `v^n = v 1_{|v| <= n}`, `w^n = w 1_{|w| <= n}`. Write `v = a + b`, `a` in `L^p`, `b` in `L^inf`. For `n > 2||b||_inf` we have `|v| <= 2|a|` on `{|v| > n}`, so `v - v^n -> 0` in `L^p` by dominated convergence.
The same holds for `w`. Let `U_n` be built from `v^n, w^n`. By (a), `int |U - U_n| f^2 <= eta_n ||f||_{H1}^2` with `eta_n -> 0`, and `U_n` is bounded. This is (b).
(c) `f_n` is bounded in `H^1`, so replacing `U` by `U_l` costs at most `C M eta_l`, uniformly in `n`, and at most `C eta_l` in the limit. For bounded `U_l`, `U_l f_n^2 -> U_l f^2` in `L^1`, and `int P_n U_l f^2 -> int U_l f^2`. QED

**Confining functions.** For `R > 0` let `g_R(x) = h(|x|^2 - R^2)` with `h(t) = 0` for `t <= 0` and `h(t) = t e^{-1/t}` for `t > 0`. Then `g_R` is smooth, `>= 0`, radially nondecreasing, zero for `|x| <= R`, and tends to infinity at infinity.
For fixed `g = g_R` let `Q_g = { f in Q_0 : int sum_i g(x_i) f^2 < inf }`. The antisymmetric functions in `C_c^inf(Omega^N)` are a form core both for `Q_0` and for `Q_g` (with norm `||f||_{H1}^2 + int sum g f^2`):
a cutoff `zeta(X/n) f` approximates `f`, and a function in `Q_0` with bounded support is an `H^1` limit of `C_c^inf(Omega^N)` functions supported in one fixed ball. Antisymmetrization keeps all this. For `theta > 0`, `tau > 0` put

    A(v, theta, tau) = tau T + sum_i (v + theta g)(x_i) + W   with form domain Q_g,

and write `E_j(v, theta, tau)` for its min-max values, `E_j(v + theta g) = E_j(v, theta, 1)`. By Lemma 1(b) these forms are closed and bounded below.

**Compactness (C).** A sequence bounded in `H^1` with `int sum_i min(g(x_i), n) f_n^2 <= C` is precompact in `L^2`. Indeed the mass in `{|x_i| > r}` is at most `C / min(g(r), n)`, where `g(r)` is the value of `g` at `|x| = r`,
and on bounded sets Rellich's theorem applies to the extensions by zero. In particular `A(v,theta,tau)` has compact resolvent.

**Lemma 2 (continuity).** (a) `E_j` and `Sigma` are continuous on `V`. (b) `E_j(v,theta,tau)` is continuous on `V x (0,inf) x (0,inf)`.

*Proof.* Let `a_0` be the form at a given point. By Lemma 1(b), `c(||grad f||^2 + ||f||^2 + int sum g f^2) <= a_0(f) + K||f||^2` with some `c, K > 0` (without the `g` term in case (a)). By Lemma 1(a) the form `a` at a nearby point satisfies
`|a(f) - a_0(f)| <= kappa (a_0(f) + K||f||^2)`, where `kappa -> 0` as the point tends to the given one. Hence `(1-kappa)(E_j^0 + K) <= E_j + K <= (1+kappa)(E_j^0 + K)` for all `j` at once. Taking the supremum over `j` gives the claim for `Sigma`. QED

**Lemma 3 (exact degeneracy persists in an isolated cluster).** Let `A` be self-adjoint and bounded below, `s -> B(s)`, `s` in `[0,s_1]`, a real analytic family of bounded self-adjoint operators, and `E_j(s)` the min-max values of `A + B(s)`.
Let `l >= 0`, `m >= 1` and suppose `E_{l-1}(s) < E_l(s)` and `E_{l+m-1}(s) < E_{l+m}(s)` for all `s` in `[0,s_1]`. If `E_l(s) = E_{l+m-1}(s)` for all small `s >= 0`, then this holds for all `s` in `[0,s_1]`.

*Proof.* The levels `E_l(s), ..., E_{l+m-1}(s)` lie strictly below `E_{l+m}(s)`, so below the essential spectrum. They are `m` eigenvalues, separated from the rest of the spectrum. All `E_j` are continuous in `s`. Near each `s_*` the spectral projection `P(s)` of this group is given by a Riesz
integral over a fixed contour, so `P(s)` and `(A+B(s))P(s)` are real analytic. Let `mu = m^{-1} Tr (A+B)P`. Then `F(s) = Tr[(A+B(s)-mu(s))^2 P(s)] = sum_{j=l}^{l+m-1} (E_j(s)-mu(s))^2` is real analytic on `[0,s_1]` and vanishes for small `s`. So `F = 0`. QED

**Lemma 4 (removing the truncation of g).** Let `g^n = min(g,n)`, `v` in `V`, `theta > 0`. Then `E_j(v + theta g^n) -> E_j(v + theta g)` as `n -> inf`, for every `j`.

*Proof.* The left side is nondecreasing in `n` and at most the right side. Let `a_n`, `a` be the two forms. Choose `f_n^0..f_n^j` in `Q_0`, orthonormal, with `a_n(f) <= E_j(v+theta g^n) + 1/n` for all unit vectors `f` in their span.
By Lemma 1(b) they are bounded in `H^1` and `int sum g^n (f_n^i)^2` is bounded. By (C) a subsequence converges, `f_n^i -> f^i`, strongly in `L^2` and weakly in `H^1`. The `f^i` are orthonormal and antisymmetric and lie in `H^1_0`.
Let `c` be a unit vector in `R^{j+1}`, `f_n = sum c_i f_n^i`, `f = sum c_i f^i`. The gradient term is weakly lower semicontinuous. For `n >= n'`, `int g^n(x_i) f_n^2 >= int g^{n'}(x_i) f_n^2 -> int g^{n'}(x_i) f^2`, and then `n' -> inf`.
The terms with `v` and `W` converge by Lemma 1(c) with `P_n = 1`. So `a(f) <= liminf a_n(f_n) <= lim E_j(v+theta g^n)`, in particular `f` is in `Q_g`. The span of the `f^i` has dimension `j+1`, so `E_j(v+theta g) <= lim E_j(v+theta g^n)`. QED

## 2. The effective kinetic energy

For `lambda` in `[0,1)` and `y` in `R` let

    phi(y) = phi_lambda(y) = (1 + lambda cos 2 pi y) / (1 + lambda^2/2)^{1/2},   q_lambda = phi''/phi = -4 pi^2 lambda cos(2 pi y) / (1 + lambda cos 2 pi y),
    tau(lambda) = (1-lambda^2)^{3/2} / (1 + lambda^2/2),
    u_{eps,lambda}(x) = eps^{-2} sum_{l=1}^d q_lambda(x_l/eps),   x in Omega.

`phi` is smooth, 1-periodic and positive, with mean of `phi^2` equal to 1. The mean of `(1+lambda cos 2 pi y)^{-2}` is `(1-lambda^2)^{-3/2}` (a classical integral), so the mean of `phi^{-2}` is `1/tau(lambda)`.
`tau` is continuous and strictly decreasing from 1 to 0 on `[0,1)`, since it is a product of two positive decreasing factors, one of them strictly decreasing. For fixed `eps` the function `u_{eps,lambda}` is bounded, and `lambda -> u_{eps,lambda}` is real analytic from `[0,1)` to `L^inf`, with value 0 at `lambda = 0`.

**Lemma 5.** Let `v` in `V`, `theta > 0`, `eps_n -> 0`, `lambda_n -> lambda` in `[0,1)`. Then `E_j(v + u_{eps_n,lambda_n}, theta, 1) -> E_j(v, theta, tau(lambda))` for every `j`.

*Proof.* Write `tau = tau(lambda)`, `phi_n = phi_{lambda_n}`, `tau_n = tau(lambda_n)`, `Phi_n(X) = prod_a phi_n(X_a/eps_n)`, `P_n = Phi_n^2`, `U = sum_i (v+theta g)(x_i) + W`. The `phi_n` converge uniformly to `phi_lambda` and lie between two positive constants. So `0 < c <= P_n <= M`.

*Substitution.* `Phi_n` is symmetric under particle exchange, smooth, with bounded derivatives (for fixed `n`), and so is `1/Phi_n`. Hence `f -> Phi_n f` is a bijection of `Q_g`. For `f` in `C_c^inf(Omega^N)`,
`|grad(Phi f)|^2 = Phi^2 |grad f|^2 + div(f^2 Phi grad Phi) - f^2 Phi Laplacian Phi`, and `Laplacian Phi_n / Phi_n = sum_i u_{eps_n,lambda_n}(x_i)`. So

    ||grad(Phi_n f)||^2 + int sum_i u_{eps_n,lambda_n}(x_i) (Phi_n f)^2 = int P_n |grad f|^2,

first for `C_c^inf`, then on `Q_g` by density. Therefore `E_j(n) := E_j(v+u_{eps_n,lambda_n},theta,1)` are the min-max values of the quotient
`e_n(f) / int P_n f^2`, `e_n(f) = int P_n (|grad f|^2 + U f^2)`, over `Q_g`.

*Averages.* If `F_{a,n} -> F_a` uniformly are 1-periodic continuous functions on `R`, then `prod_a F_{a,n}(X_a/eps_n)` converges weakly-* in `L^inf(R^D)` to the product of the means of the `F_a`. In particular `P_n -> 1` weakly-*.

*Upper bound.* Let `chi_n` be the 1-periodic function with mean zero and `1 + chi_n' = tau_n/phi_n^2`. It exists because the mean of `tau_n/phi_n^2` is 1. Given `eta > 0` take a `(j+1)`-dimensional space `L` of antisymmetric functions in `C_c^inf(Omega^N)` on which the form of `A(v,theta,tau)` is at most `(E_j(v,theta,tau)+eta) ||f||^2`.
For `f` in `L` put `f_n = f + eps_n sum_a chi_n(X_a/eps_n) d_a f`. This is antisymmetric (the operator `sum_a chi_n(X_a/eps_n) d_a` commutes with permutations of the particles) and lies in `C_c^inf(Omega^N)`. We have `f_n -> f` uniformly with supports in a fixed compact set, and `d_b f_n = tau_n phi_n(X_b/eps_n)^{-2} d_b f + O(eps_n)`.
The function `P_n tau_n^2 phi_n(X_b/eps_n)^{-4}` has weak-* limit `tau^2 * mean(phi^{-2}) = tau`. Hence `int P_n |d_b f_n|^2 -> tau int |d_b f|^2`. Since `U` is locally integrable on `R^D`, `int P_n U f_n^2 -> int U f^2`, and `int P_n f_n^2 -> int f^2`.
These are quadratic forms on the finite-dimensional space `L`, so the convergence is uniform on its unit sphere, and `f -> f_n` is injective on `L` for large `n`. So `limsup E_j(n) <= E_j(v,theta,tau) + eta`.

*Lower bound.* Choose `f_n^0..f_n^j` in `Q_g` with `int P_n f_n^i f_n^{i'} = delta_{ii'}` and `e_n(f) <= E_j(n) + 1/n` for all `f = sum c_i f_n^i`, `|c| = 1`. By the upper bound the right side is bounded. By Lemma 1(b) and `c <= P_n <= M` the `f_n^i` are bounded in `H^1` with bounded `int sum g (f_n^i)^2`.
By (C) a subsequence converges to `f^i`, strongly in `L^2` and weakly in `H^1`. Then `int f^i f^{i'} = lim int P_n f_n^i f_n^{i'} = delta_{ii'}`. Fix `c`, `f_n = sum c_i f_n^i`, `f = sum c_i f^i`.
The terms with `v` and `W` converge by Lemma 1(c). For the term with `g`, truncate at height `n'`, pass to the limit, and let `n' -> inf`. This gives `liminf int P_n g(x_i) f_n^2 >= int g(x_i) f^2`.
For the gradient let `kappa_n(X) = tau_n phi_n(X_b/eps_n)^{-2}` for a fixed `b`, and let `G` in `C_c^inf(R^D)`. Since `(d_b f_n - kappa_n G)^2 >= 0`,

    int P_n (d_b f_n)^2 >= 2 int P_n kappa_n G d_b f_n - int P_n kappa_n^2 G^2.

The function `P_n kappa_n = tau_n prod_{a != b} phi_n(X_a/eps_n)^2` does not depend on `X_b`. So the first integral on the right equals `- int P_n kappa_n (d_b G) f_n`, and it tends to `-tau int (d_b G) f = tau int G d_b f`, because `P_n kappa_n -> tau` weakly-* and `(d_b G) f_n -> (d_b G) f` in `L^1`.
The last integral tends to `tau int G^2`, as in the upper bound. So `liminf int P_n (d_b f_n)^2 >= tau (2 int G d_b f - int G^2)`. The supremum over `G` is `tau int (d_b f)^2`.
Together, `tau ||grad f||^2 + int U f^2 <= liminf E_j(n)` for every unit vector `c`. The `f^i` span a space of dimension `j+1` in `Q_g`, so `E_j(v,theta,tau) <= liminf E_j(n)` along the subsequence. Every subsequence has such a further subsequence. QED

## 3. A non-interacting operator with simple spectrum

Let `g = g_R` be fixed. Let `Y` be the space of smooth real functions on `R^d` with all derivatives bounded, a Fréchet space (so Baire's theorem holds). For `u` in `Y` let `h_u = -Laplacian + u + g` on `L^2(Omega)` with Dirichlet conditions, form domain `{f in H^1_0(Omega) : int g f^2 < inf}`.
It has compact resolvent. Let `lambda_0(u) <= lambda_1(u) <= ...` be its eigenvalues. They are continuous in `u` for the sup norm. Eigenfunctions are smooth in `Omega`, since `u + g` is smooth.

**Lemma 6.** For `u` in a residual subset of `Y`, all `lambda_i(u)` are simple and the numbers `sum_{i in I} lambda_i(u)`, `I` a subset of `{0,1,2,...}` with `N` elements, are pairwise different. Consequently every eigenvalue of `T + sum_i (u+g)(x_i)` on antisymmetric functions is simple.

*Proof.* *Consequence.* The normalized Slater determinants of the eigenfunctions of `h_u` are an orthonormal basis of the antisymmetric subspace. They are eigenfunctions with eigenvalues `sum_{i in I} lambda_i`. So the multiplicity of an eigenvalue is the number of sets `I` with that sum.

*Simplicity.* The set of `u` with `lambda_j(u)` simple is open. Suppose it is not dense. Then `lambda_j` is multiple on a nonempty open set. Choose a point `u` there with minimal multiplicity `m >= 2`. As the neighbouring levels stay separated, the whole group of `m` levels coincides in a neighbourhood of `u`.
Let `f_1, f_2` be orthonormal eigenfunctions at `u`. For `b` in `C_c^inf(Omega)` the levels of `h_{u+sb}` in the group coincide for small `s`, so the first-order matrix `int b f_a f_c` is a multiple of the identity. As `b` is arbitrary, `f_1 f_2 = 0` and `f_1^2 = f_2^2` in `Omega`. So `f_1^4 = 0`, a contradiction.

*Sums.* Let `I != I'` be two sets with `N` elements. The set `{u : sum_I lambda_i != sum_{I'} lambda_i}` is open. Suppose it is not dense. By the first part there is a nonempty open set `O` in `Y` on which the two sums agree and all `lambda_i`, `i <= max(I u I')`, are simple. Let `c_i = 1_I(i) - 1_{I'}(i)` and `F = {i : c_i != 0}`, a nonempty finite set. So

    sum_{i in F} c_i lambda_i(u) = 0   for all u in O.                                     (3.1)

Let `f_i` be the real normalized eigenfunction of `lambda_i(u)`. *Claim:* for all `n >= 0`,

    sum_{i in F} c_i lambda_i^n f_i^2 = 0   in Omega, for all u in O.                       (3.2)

Given the claim, fix `u` in `O` and `x` in `Omega`. The numbers `lambda_i`, `i in F`, are distinct, so the Vandermonde matrix is invertible and `c_i f_i(x)^2 = 0` for all `i in F`. As `x` is arbitrary, `f_i = 0`, a contradiction.

*Proof of the claim.* Along `u + sb`, `b` in `C_c^inf(Omega)`, simple perturbation theory gives at `s = 0`

    d/ds lambda_i = int b f_i^2,   d/ds f_i = -R_i(b f_i),   R_i = the inverse of h_u - lambda_i on the orthogonal complement of f_i, and R_i f_i = 0.

Differentiating (3.1) gives (3.2) for `n = 0`. Suppose (3.2) holds for some `n`. Multiply it by `b`, integrate, and differentiate along `u + sb` (which stays in `O` for small `s`):

    sum_F c_i [ n lambda_i^{n-1} (int b f_i^2)^2 - 2 lambda_i^n Q_i(b) ] = 0,   Q_i(b) = <b f_i, R_i(b f_i)>,        (3.3)

where the first term is absent for `n = 0`. Take `b(x) = chi(x) cos(xi.x)` with real `chi` in `C_c^inf(Omega)`, `xi = |xi| omega`, `|omega| = 1`, `|xi| -> inf`. Put `beta_i = chi f_i`, a function in `C_c^inf(Omega)`. Then `int b f_i^2 = O(|xi|^{-K})` for all `K`. We show

    Q_i(b) = (1/2)|xi|^{-2} int beta_i^2 + (1/2)|xi|^{-4} [ 4 int (omega.grad beta_i)^2 - int |grad chi|^2 f_i^2 ] + O(|xi|^{-5}).     (3.4)

Set `b_0 = beta_i`, `b_1 = 2i omega.grad b_0`, `b_k = 2i omega.grad b_{k-1} - (h_u - lambda_i) b_{k-2}` for `k = 2,3,4`, and `B = sum_{k=0}^4 |xi|^{-2-k} b_k`. These functions are in `C_c^inf(Omega)`. Since
`e^{-i xi.x}(h_u-lambda_i)(e^{i xi.x}B) = |xi|^2 B - 2i |xi| omega.grad B + (h_u-lambda_i)B`, we get `(h_u-lambda_i)(e^{i xi.x}B) = e^{i xi.x}(beta_i + r)` with `||r|| = O(|xi|^{-5})`. Apply `R_i`:

    R_i(e^{i xi.x} beta_i) = e^{i xi.x}B - f_i int f_i e^{i xi.x}B - R_i(e^{i xi.x} r).

The second term is `O(|xi|^{-K})` for all `K`, and the third is `O(|xi|^{-5})` because `R_i` is bounded. `R_i` is real and `b f_i = Re(e^{i xi.x} beta_i)`. So
`Q_i(b) = int beta_i cos(xi.x) Re(e^{i xi.x}B) + O(|xi|^{-5}) = (1/2) Re int beta_i B + (1/2) Re int beta_i e^{2i xi.x} B + O(|xi|^{-5})`. The second integral is `O(|xi|^{-K})`. The functions `b_1, b_3` are purely imaginary, and `b_4` enters with `|xi|^{-6}`.
Finally `int beta_i b_2 = 4 int (omega.grad beta_i)^2 - int beta_i (h_u-lambda_i) beta_i`, and `int beta_i (h_u-lambda_i)beta_i = int |grad chi|^2 f_i^2` because `(h_u-lambda_i) f_i = 0`. This proves (3.4).

Insert (3.4) in (3.3). By (3.2) for `n`, the terms `sum_F c_i lambda_i^n int chi^2 f_i^2` and `sum_F c_i lambda_i^n int |grad chi|^2 f_i^2` vanish. Multiply by `|xi|^4` and let `|xi| -> inf`: `sum_F c_i lambda_i^n int (omega.grad(chi f_i))^2 = 0`. Expand

    (omega.grad(chi f_i))^2 = chi^2 (omega.grad f_i)^2 + chi (omega.grad chi) omega.grad(f_i^2) + (omega.grad chi)^2 f_i^2.

The last two terms drop out of the sum, by (3.2) for `n` and its gradient. So `int chi^2 sum_F c_i lambda_i^n (omega.grad f_i)^2 = 0` for all `chi` and `omega`. Taking `omega` along the coordinate axes gives `sum_F c_i lambda_i^n |grad f_i|^2 = 0` in `Omega`.
Now `(1/2) Laplacian(f_i^2) = |grad f_i|^2 + (u + g - lambda_i) f_i^2`. Multiply by `c_i lambda_i^n` and sum. The left side, the gradient term and the term with `u + g` vanish. What remains is `sum_F c_i lambda_i^{n+1} f_i^2 = 0`, which is (3.2) for `n+1`.

There are countably many levels and pairs `(I, I')`. By Baire's theorem the intersection of these open dense sets is residual, in particular nonempty. QED

## 4. An open set of exact degeneracy

Assume Theorem 1 fails for `k`, `v_*` and `delta`. By Lemma 2(a), after decreasing `delta`, `E_k < Sigma` on `S = { v_* + b : ||b||_inf < delta }`, and `E_k(v)` is not simple for any `v` in `S`. All balls below are balls for the sup norm inside `v_* + L^inf`.

**Step 1.** Choose `v_0` in `S` for which the multiplicity `m` of the eigenvalue `E_k(v_0)` is minimal. So `m >= 2`. Let `l` be the first index with `E_l(v_0) = E_k(v_0)`. Then `E_{l-1}(v_0) < E_l(v_0) = E_{l+m-1}(v_0) < E_{l+m}(v_0)`, where `E_{l+m}(v_0)` may equal `Sigma(v_0)`.
By continuity `E_{l-1} < E_l` and `E_{l+m-1} < E_{l+m}` in a ball `S_1` in `S` around `v_0`. For `v` in `S_1` only the indices `l, ..., l+m-1` can carry the value `E_k(v)`, and by minimality at least `m` indices do. So

    E_l(v) = E_{l+m-1}(v)   for all v in S_1.                                             (4.1)

**Step 2 (confinement).** `E_j(v_0 + 2 g_R) -> E_j(v_0)` as `R -> inf`: the left side is at least the right side, and a trial space in `C_c^inf(Omega^N)` does not see `g_R` for large `R`. So we can fix `R`, and `g = g_R`, with

    E_{l-1}(v + 2g) < E_l(v),   E_{l+m-1}(v + 2g) < E_{l+m}(v)                             (4.2)

for `v = v_0`. By Lemma 2 this holds for all `v` in a ball `S_2` in `S_1` around `v_0`. Let `v` in `S_2`, `n >= 1`, `theta` in `[0,2]`. Since `0 <= theta g^n <= 2g`, (4.2) gives
`E_{l-1}(v+theta g^n) < E_l(v+theta g^n)` and `E_{l+m-1}(v+theta g^n) < E_{l+m}(v+theta g^n)`. For small `theta` the potential `v + theta g^n` is in `S_1` and (4.1) applies. Lemma 3 gives `E_l = E_{l+m-1}` at `v + theta g^n` for all `theta` in `[0,2]`. Let `n -> inf` and use Lemma 4:

    E_l(v,theta,1) = E_{l+m-1}(v,theta,1)   for all v in S_2, theta in (0,2].              (4.3)

By (4.2) and monotonicity, `E_{l-1}(v,theta,1) < E_l(v,theta,1)` and `E_{l+m-1}(v,theta,1) < E_{l+m}(v,theta,1)` for these `v, theta`.

**Step 3 (effective mass).** By Lemma 2(b) there is `rho` in `(0,1/2)` such that the ball of radius `rho` around `v_0` lies in `S_2` and `E_{l-1} < E_l`, `E_{l+m-1} < E_{l+m}` hold at all points of

    M = { (v,theta,tau) : ||v - v_0||_inf < rho, |theta - 1| < rho, 1 - rho < tau <= 1 }.

*Claim:* `E_l = E_{l+m-1}` on `M`. Let `(v,theta,tau_*)` in `M` and let `lambda_*` in `[0,1)` satisfy `tau(lambda_*) = tau_*`. Then `(v,theta,tau(lambda))` is in `M` for all `lambda` in `[0,lambda_*]`. There is `eps_0 > 0` such that for `0 < eps < eps_0` and all `lambda` in `[0,lambda_*]`

    E_{l-1} < E_l and E_{l+m-1} < E_{l+m}   at (v + u_{eps,lambda}, theta, 1).              (4.4)

Otherwise there are `eps_n -> 0` and `lambda_n` in `[0,lambda_*]` where one of the two inequalities fails, the same one for all `n`, and `lambda_n -> lambda`. By Lemma 5 it fails at `(v,theta,tau(lambda))`, a point of `M`. This is a contradiction.
Fix `eps < eps_0`. For small `lambda` we have `v + u_{eps,lambda}` in `S_2`, and (4.3) gives `E_l = E_{l+m-1}` there. By (4.4) and Lemma 3 (with `A = A(v,theta,1)` and `B(lambda) = sum_i u_{eps,lambda}(x_i)`), `E_l = E_{l+m-1}` at `(v+u_{eps,lambda},theta,1)` for all `lambda` in `[0,lambda_*]`.
Take `lambda = lambda_*` and `eps -> 0`. Lemma 5 gives `E_l = E_{l+m-1}` at `(v,theta,tau_*)`. This proves the claim.

## 5. Switching the interaction off

Take `u_1` in `Y` from Lemma 6, for the function `g` fixed in Step 2. Fix `tau_*` in `(1-rho,1)`, `s_0 = 1/tau_* > 1`, and let

    A_t = T + (1-t) s_0 [ sum_i (v_0+g)(x_i) + W ] + t sum_i (u_1+g)(x_i),   form domain Q_g.

For small `t >= 0` put `s_t = (1-t)s_0`. Then `A_t = s_t A(v_0 + (t/s_t) u_1, 1 + t/s_t, 1/s_t)`, and the argument is a point of `M` when `t` is small. So for `t` in some interval `[0,t_0)` the operator `A_t` has an eigenvalue of multiplicity exactly `m`, namely its `l`-th level.

The coefficient of `g` in `A_t` is `(1-t)s_0 + t`, which is positive on an open interval `J` containing `[0,1]`. By Lemma 1(b) the forms `a_t` of `A_t`, `t` in `J`, are closed on the fixed domain `Q_g`, bounded below, and affine in `t`. All `A_t` have compact resolvent by (C).

**Lemma 7 (continuation through crossings).** In this situation `A_1` has an eigenvalue of multiplicity at least `m`.

*Proof.* *(i) Local matrices.* Let `t_*` in `J` and let `e_1 < e_2` be real numbers outside the spectrum of `A_{t_*}`. Choose `K` with `A_{t_*} + K >= 1` and put `G = (A_{t_*}+K)^{-1/2}`. Since `a_t = a_{t_*} + (t-t_*) a'` with a form `a'` that is bounded relative to `a_{t_*} + K`,
there is a bounded self-adjoint `Z` with `a'(G f) = <f, Z f>`. So `(A_t - z)^{-1} = G [1 + (t-t_*)Z - (z+K)G^2]^{-1} G` for `t` near `t_*` and `z` near any point outside the spectrum of `A_{t_*}`. This is real analytic in `t` and analytic in `z`. For `|t-t_*| < eta` the points `e_1, e_2` stay outside the spectrum of `A_t`,
and the spectral projection `P(t)` of `A_t` for `(e_1,e_2)` is a Riesz integral, so it is real analytic in `t`, of constant finite rank `r`. Applying `P(t)` to an orthonormal basis of the range of `P(t_*)` and orthonormalizing with the inverse square root of the Gram matrix gives an orthonormal basis `h_1(t), ..., h_r(t)` of the range of `P(t)`, real analytic in `t`.
The symmetric `r x r` matrix `<h_a(t), (A_t+K)^{-1} h_c(t)>` is real analytic (decrease `eta` so that `A_t + K >= 1/2`). By Rellich's theorem for analytic symmetric matrices its eigenvalues are given by `r` real analytic functions. They are positive. So there are real analytic `nu_1, ..., nu_r` on `(t_*-eta, t_*+eta)` that list the eigenvalues of `A_t` in `(e_1,e_2)` with multiplicity.

*(ii) Growth.* There are constants `K, c_1 > 0` with `|a_t(f) - a_s(f)| <= c_1 |t-s| (a_s(f) + K||f||^2)` and `a_s + K >= 1` for all `s, t` in `[0,1]`, by Lemma 1. So every min-max value satisfies `E_j(A_t) + K <= (1 + c_1|t-s|)(E_j(A_s) + K)`, and `e^{-c_1 t}(E_j(A_t)+K)` is nonincreasing in `t`.
Let `mu` be real analytic on `[0,T)`, `T <= 1`, with `mu(t)` an eigenvalue of `A_t` for all `t`. By (i), on every compact part of `[0,T)` the function `mu` has a constant index `j` (first index with `E_j(A_t) = mu(t)`) apart from finitely many `t`. As `mu` is continuous, `e^{-c_1 t}(mu(t)+K)` is nonincreasing on `[0,T)`. So `mu` is bounded on `[0,T)`.

*(iii) Continuation.* For `t` in `[0,t_0)` the `l`-th level `mu(t)` of `A_t` is an isolated group of exactly `m` equal levels. It is the trace of an analytic `m x m` matrix function divided by `m`, as in Lemma 3 and (i), so it is real analytic. Consider all `T` in `(0,1]` such that `mu` has a real analytic extension to `[0,T)` for which `mu(t)` is an eigenvalue of `A_t` of multiplicity at least `m` for every `t` in `[0,T)`.
Extensions are unique, so there is one on `[0,T_*)`, where `T_*` is the supremum of these `T`. By (ii) `mu` is bounded, so there are `t_n -> T_*` from below with `mu(t_n) -> e`. Apply (i) at `t_* = T_*` with `e_1 < e < e_2`. For large `n`, `t_n > T_* - eta` and `mu(t_n)` is in `(e_1,e_2)`. As `mu` is continuous and never meets `e_1, e_2` on `(T_*-eta, T_*)`, it stays in `(e_1,e_2)` on `[t_n,T_*)`.
For each `t` there at least `m` of the numbers `nu_1(t), ..., nu_r(t)` equal `mu(t)`. There are finitely many index sets, so one set `Z_0` of `m` indices works for infinitely many `t` in a compact subinterval of `(t_n,T_*)`. By analyticity `nu_i = mu` on `[t_n,T_*)` for all `i` in `Z_0`, and the `nu_i`, `i` in `Z_0`, coincide on `(T_*-eta,T_*+eta)`.
So `mu` extends analytically beyond `T_*` as an eigenvalue of multiplicity at least `m`. If `T_* < 1`, this contradicts the choice of `T_*`. So `T_* = 1`, and `A_1` has the eigenvalue `nu_i(1)`, `i` in `Z_0`, with multiplicity at least `m`. QED

At `t = 1` we have `A_1 = T + sum_i (u_1+g)(x_i)`. By Lemma 7 it has an eigenvalue of multiplicity at least `m >= 2`. This contradicts Lemma 6.

## 6. Conclusion

So Theorem 1 holds. For the problem as stated: given `v` with `E_k(v) < Sigma(v)` and `delta > 0`, the potential `v + b` is within `delta` of `v` in the `L^p + L^inf` norm, and its `k`-th energy is a simple eigenvalue strictly below the essential spectrum. The answer to the question is yes, for every `d, N >= 1`, every `k >= 0`, every admissible `Omega` and `w`. QED

## 7. Corollaries and remarks

**Corollary 2.** The set of `v` in `V` for which every eigenvalue of `H_N(v)` below `Sigma(v)` is simple is residual (so dense) in `V`.

*Proof.* `V` is a Banach space. Let `G_k = {E_k < Sigma}`, open by Lemma 2(a), and `Z_k = {v in G_k : E_k(v) is not simple}`. Simplicity is an open condition in `G_k`, so `Z_k` is relatively closed in `G_k`. By Theorem 1 it has empty interior. Hence `Z_k` is nowhere dense, and the exceptional set is the countable union of the `Z_k`. QED

**Corollary 3 (every degeneracy is broken at a finite order).** Let `E_k(v) < Sigma(v)` have multiplicity `m >= 2`. There is an open dense set of directions `u` in `V` such that the `m` real analytic eigenvalue branches of `H_N(v+tu)` that start at `E_k(v)` at `t = 0` are pairwise different.
So for these `u` the Taylor series at `t = 0` separate all `m` levels at some finite order.

*Proof.* Let `l, ..., l+m-1` be the indices of `E_k(v)`. Let `S` be a ball around `v` in `V` on which these `m` levels stay separated from the others and below `Sigma`. Let `S'` be the set of points of `S` where the `m` levels are pairwise different. It is open, and dense in `S` by Corollary 2. Let `D` be the union over `t > 0` of `(S' - v)/t`. It is open.
It is dense: given `u_0`, take `t > 0` with `v + t u_0` in `S` and points of `S'` close to `v + t u_0`. Let `u` in `D`, `v + tu` in `S'`. The segment from `v` to `v + tu` lies in `S`. Along it the `m` levels are the eigenvalues of a real analytic family of symmetric `m x m` matrices (as in part (i) of the proof of Lemma 7, which applies to any isolated finite group of levels below the essential spectrum), so by Rellich's theorem they are given by `m` real analytic branches.
These are pairwise different at the end point. So they are pairwise different functions, and so are their Taylor series at 0. QED

**Corollary 4 (perturbations that vanish far away).** In Theorem 1 one can choose `b` bounded, with `||b||_inf < delta`, and zero outside a bounded set. Consequently the density statement also holds inside the smaller space `V_0 = (L^p + L^inf_eps)(Omega)` of arXiv:2012.04054, Section 1.1
(functions whose `L^inf` part can be taken arbitrarily small): potentials in `V_0` with `E_k` simple and below `Sigma` are dense in the potentials in `V_0` with `E_k < Sigma`, in the `L^p+L^inf` norm.

*Proof.* The second statement follows from the first, since a bounded function that vanishes outside a bounded set is in `L^p`, so `v + b` stays in `V_0`. For the first, let `E_k(v) < Sigma(v)`. We may decrease `delta` so that `E_k(v) + 2N delta < Sigma(v)`. Take `b` from Theorem 1 for `v` and `delta`.
Put `b_R = b 1_{|x|<R}`, `A = H_N(v+b)`, `A_R = H_N(v+b_R)` and `s = Sigma(v) - N delta` (any number above `E_k(v) + N delta` if `Sigma(v) = inf`). Then `E_k(A) <= E_k(v) + N delta < s`, and `Sigma(A), Sigma(A_R) >= s`. Trial spaces in `C_c^inf(Omega^N)` give `limsup E_j(A_R) <= E_j(A)` for every `j`, as `R -> inf`.

Let `R_n -> inf` be a sequence for which `E_j(A_{R_n}) -> e_j` for all `j <= k+1`. Let `j <= k+1` with `e_j < s`. For large `n` there are orthonormal eigenfunctions `f_n^0, ..., f_n^j` of `A_{R_n}` for the levels `0, ..., j`. They are bounded in `H^1`. Pass to a subsequence with `f_n^i -> f^i` weakly in `H^1`, and put `r_n = f_n^i - f^i`.
Since `b_{R_n} f^i -> b f^i` in `L^2`, the weak eigenvalue equation passes to the limit, `A f^i = e_i f^i`, and the cross terms in the form tend to 0. So `e_i = lim <f_n^i, A_{R_n} f_n^i> = e_i ||f^i||^2 + lim <r_n, A_{R_n} r_n>`, where `lim ||r_n||^2 = 1 - ||f^i||^2`.
Moreover `<r, A_{R_n} r> >= <r, H_N(v) r> - N delta ||r||^2`, and `liminf <r_n, H_N(v) r_n> >= Sigma(v) lim ||r_n||^2` because `r_n -> 0` weakly in `H^1` and `H_N(v)` has only finitely many eigenvalues below any number smaller than `Sigma(v)`. So `(e_i - s) lim ||r_n||^2 >= 0`, and `e_i < s` gives `r_n -> 0` in `L^2`.
(If `Sigma(v) = inf`, the same holds with any number in place of `Sigma(v)`.) So `f^0, ..., f^j` are orthonormal eigenfunctions of `A` with eigenvalues at most `e_j`, hence `E_j(A) <= e_j`, and therefore `e_j = E_j(A)`.

For `j <= k` we have `e_j <= E_j(A) < s`, so `e_j = E_j(A)`. For `j = k+1` either `e_{k+1} < s` and `e_{k+1} = E_{k+1}(A) > E_k(A)`, or `e_{k+1} >= s > E_k(A)`. Also `e_{k-1} = E_{k-1}(A) < E_k(A)`. So for large `n` the level `E_k(A_{R_n})` is separated from `E_{k-1}(A_{R_n})` and `E_{k+1}(A_{R_n})` and lies below `s <= Sigma(A_{R_n})`. It is simple, and `b_{R_n}` has the required properties. QED

**Remark 5 (general symmetric interactions).** The proof uses three properties of `W`: it is a real multiplication operator, it is symmetric under permutations of the particles, and for every `eta > 0` it can be written as a bounded function plus a function `W'` with `int |W'| f^2 <= eta ||f||_{H1}^2` for `f` in `H^1(R^D)`.
That it is a sum of pair terms is never used. So Theorem 1 and Corollaries 2 to 4 hold for every such `W`, for example with three-body terms of the same class. Only one-body potentials are changed in this case too.

## 8. What is used from the literature, and what is new

- Used as textbook facts: min-max, Sobolev and Rellich embedding, Riesz projections, Baire's theorem, elliptic regularity, and Rellich's theorem that the eigenvalues of a real analytic family of symmetric matrices are given by real analytic functions (the finite-dimensional, real analytic case of arXiv:1111.4475, Theorem 1.1, part A, which that paper attributes to Rellich in the self-adjoint case).
- Lemma 7 is a consequence of the Kato-Rellich theorem for selfadjoint holomorphic families with compact resolvent. The direct reference is Kato, Perturbation Theory for Linear Operators, Theorem VII.3.9, quoted for type (A) families in arXiv:1406.7847, Theorem 46. The family here has a fixed form domain (type (B)). The book was not opened. For this reason Lemma 7 is proved here from the matrix theorem, and the argument does not depend on the book.
- Known ingredient: factorization by the periodic ground state and homogenization of `-Laplacian + eps^{-2} V(x/eps)` (arXiv:2301.05907, Section 1). Lemma 5 is proved here directly, since it is needed for min-max values with singular `w`, on a general `Omega`, and uniformly in `lambda`.
- Known relative of Lemma 6: Proposition 3.2 of arXiv:0911.5650 (generic rational independence of one-body eigenvalues). Lemma 6 is proved here by a different argument, because the class of domains and the confining term differ.
- The question is the last sentence of Section 1.4 of arXiv:2012.04054: "We think that the ground degeneracies are generically broken at some order and even that V_N^(k) is dense in V_{N,partial}^(k)" (set names transcribed). Theorem 1 proves the second part for all `k`. Corollary 3 gives a precise form of the first part. That paper takes the space of potentials to be `L^p+L^inf` or `L^p+L^inf_eps`, depending on the situation. Theorem 1 covers the first space and Corollary 4 the second.
- Closest earlier results: arXiv:2611.15832, Theorem 3 (generic simplicity for a confined Coulomb gas, but under general symmetric N-body perturbations, not one-body potentials) and arXiv:2503.18440, Theorem 2.1 (`d = 1`, `k = 0`, always non-degenerate).
- New here, as far as the searches show: density under one-body potentials for interacting fermions, and the use of oscillating potentials to make the interaction strength a free parameter.
- First-order splitting is not claimed. Public issue #7882 (not reviewed when read) reports levels in high dimension that no one-body potential splits at first order. This does not conflict with Theorem 1, which concerns splitting at any order.
