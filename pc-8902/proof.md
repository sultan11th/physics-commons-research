# The two-state private code is optimal for every dephrasure channel

## 1. Statement

Dephrasure channel: N_{p,q}(rho) = (1-q)((1-p) rho + p Z rho Z) + q tr(rho)|e><e|, with 0 <= p <= 1 and 0 <= q <= 1. The complementary output is
E = q rho (+) (1-q) sum_x <x|rho|x> |phi_x><phi_x| with phi_x = sqrt(1-p)|0> + (-1)^x sqrt(p)|1> (Leditzky, Leung, Smith, arXiv:1806.08327, Eqs. 8 and 9).
I_p(N) is the maximum of I(X:B) - I(X:E) over all (finite) ensembles of qubit density matrices. H(s) = h((1+s)/2) is the entropy in bits of a qubit with Bloch length s.

**Theorem.** For all p and q in [0,1], with a = |1-2p|,

    I_p(N_{p,q}) = max_{0<=s<=1} { (1-q)[1 - H(a s)] - q[1 - H(s)] },

and the maximum over all ensembles is attained by two equally likely states with Bloch vectors (s,0,0) and (-s,0,0), that is by
rho_1 = lambda|+><+| + (1-lambda)|-><-| and the swapped state rho_2, with lambda = (1+s)/2 and s a maximiser of the formula.
The value is positive exactly when q < a^2/(1+a^2).

The case q = 3p, 0 <= p <= 1/6, answers the question: **yes**, for each p some lambda attains the maximum over all input ensembles. Together with the ranges that were already public
(next paragraph) this completes the proof of the conjecture in Section VII of arXiv:1806.08327.

What was known: the range q <= j(p) (public issue #2794, Theorem 1) and I_p = 0 for q >= g(p) = a^2/(1+a^2) (public issue #1753). On q = 3p these are
p <= 0.10819225 and p >= 0.12145073. The strip between them, and the region j(p) < q < g(p) for general p, are new here. The proof below is self-contained and covers all ranges.

The proof is analytic up to three inequalities on compact parameter sets. These are proved by interval arithmetic in `verify.py` (claims 2, 3 and 4).

## 2. Notation and elementary facts

p and 1-p give the same function below, so only alpha = (1-2p)^2 in [0,1] matters. Put beta = 1-alpha and, for q < 1, tau = q/(1-q) >= 0. For q = 1 the
difference is -I(X:E) <= 0 and s = 0 is optimal, so let q < 1.
For a Bloch vector (x,y,z) put r^2 = x^2+y^2, R = r^2, w = z^2, S = R+w (squared length), P = w + alpha R, T = alpha + beta w, and x = 1-w from now on (the first
Bloch component is not used again).

    k(u) = artanh(sqrt u)/sqrt u = sum_{n>=0} u^n/(2n+1),     K(u) = int_u^1 k.

K(u) is 2 ln 2 times the entropy in bits of a qubit with squared Bloch length u. The dephased state has squared length P. The state
sum_x <x|rho|x> phi_x has squared length T, since the phi_x have Bloch vectors (+-2 sqrt(p(1-p)), 0, 1-2p). The terms h(q) cancel, so

    S(B) - S(E) = (1-q)/(2 ln 2) * F,     F = K(P) - tau K(S) - K(T).          (1)

For an ensemble with average rho_0, I(X:B) - I(X:E) = (1-q)/(2 ln 2) * J with J = F(rho_0) - sum_x p_x F(rho_x). F vanishes on pure states, because then S = 1 and P = T.
With rho_0 = 0 and the states (+-s,0,0) one gets J = F(0) - F(s,0,0) = K(0) - K(alpha s^2) - tau (K(0) - K(s^2)), which is the formula of the theorem. So it is enough to prove

    J <= D_0 := max_{0<=s<=1} [F(0) - F(s,0,0)]   for every ensemble.              (2)

Further functions:

    kappa(u) = (k(u)-1)/u = sum u^n/(2n+3),   h(u) = (1-u)k'(u) = sum u^m d_m,  d_m = 1/((2m+1)(2m+3)),   B(u) = k'(u)/k(u).

Facts.

- (F1) k, kappa, k', h, h' have nonnegative Taylor coefficients, so they are increasing and convex on [0,1). For h: k' = sum b_m u^m with b_m = (m+1)/(2m+3) and b_m - b_{m-1} = d_m.
- (F2) 2u k'(u) = 1/(1-u) - k(u), since 2n/(2n+1) = 1 - 1/(2n+1).
- (F3) B is strictly increasing. Indeed k(u) = int_0^1 dt/(1-u t^2) is a mixture of log-convex functions and is strictly log-convex by Cauchy-Schwarz.
- (F4) 1/k is concave. Write 1/k = 1 - sum_{n>=1} c_n u^n and a_n = 1/(2n+1). Then a_n = sum_{j=1}^n c_j a_{n-j}. The ratios a_{m+1}/a_m increase with m, because
  (2m+1)^2 >= (2m-1)(2m+3). If c_1,...,c_n >= 0, then sum_{j=1}^n c_j a_{n+1-j} <= (a_{n+1}/a_n) sum_{j=1}^n c_j a_{n-j} = a_{n+1}, so c_{n+1} >= 0. Start: c_1 = 1/3.
- (F5) (1-u)kappa(u) = 1/3 - sum_{m>=1} (1/(2m+1) - 1/(2m+3)) u^m and (1-u)k(u) = 1 - sum_{m>=1} (1/(2m-1) - 1/(2m+1)) u^m are strictly decreasing. The first tends to 0 at u = 1.

Subscripts mean arguments: k_S = k(S), k'_P = k'(P), and so on.

## 3. The case tau >= alpha

**Lemma 1.** G = K(P) - alpha K(S) - K(T) is convex on the Bloch ball for every alpha in [0,1].

*Proof.* Fix an ensemble and let J_G(alpha) be its value of G(rho_0) - sum p_x G(rho_x). For fixed rho, with K'' = -k',

    d^2 G/d alpha^2 = -R^2 k'(P) + (1-w)^2 k'(T).

First, k'(u) = int_0^1 t^2 (1-u t^2)^{-2} dt gives R^2 k'(P) = int_0^1 t^2 [ r^2/(1 - t^2 z^2 - alpha t^2 r^2) ]^2 dt. For t < 1 the function r^2/y is jointly convex in (r,y), decreasing in y > 0,
and y = 1 - t^2 z^2 - alpha t^2 r^2 is concave in rho. So the bracket is convex and nonnegative, and its square is convex. Hence R^2 k'(P) is convex in rho.
Second, 1-T = beta(1-w), so (1-w)^2 k'(T) = n(T)/beta^2 with n(u) = (1-u)^2 k'(u) = (1-u)h(u) = 1/3 - sum_{m>=1} (d_{m-1}-d_m) u^m. Since d_m decreases, n is decreasing and concave.
T is convex in z, so n(T) is concave in z. Therefore d^2G/d alpha^2 is concave in rho, which gives J_G'' >= 0 on (0,1).

*The poles.* An ensemble may contain the states z = +-1, where P = T = 1 and k' is infinite. There r = 0 and w = 1, so G = 0 for every alpha and d^2G/d alpha^2 = 0. Both concave terms above keep the value 0 at these points:
in the integral the bracket is 0 for r = 0 and every t < 1, and n(T) = n(1) = 0 because h(u) is bounded by sum d_m = 1/2 and n = (1-u)h. For every other state and 0 < alpha < 1 one has P < 1 and T < 1, since 1-P >= beta(1-w) and
1-T = beta(1-w). For t < 1 the function y is positive on the closed ball, so the bracket is convex on the closed ball, and n is continuous on [0,1]. So d^2G/d alpha^2 is finite and concave on the closed ball, poles included, and J_G is twice differentiable on (0,1).
At alpha = 0, G = K(w) - K(w) = 0. At alpha = 1, G = K(S) - K(S) - K(1) = 0. J_G is continuous on [0,1], convex, and zero at both ends. So J_G <= 0. This holds for all ensembles, which is convexity of G. QED

If tau >= alpha then F = G + (tau-alpha)(-K(S)), and -K(S) is convex because the entropy is concave. So F is convex, J <= 0, and s = 0 attains it. This proves the theorem for q >= g(p).
If alpha = 1 and tau < 1, then F = (1-tau)K(S) and J <= (1-tau)K(0), attained at s = 1. From now on 0 < alpha < 1 and 0 <= tau < alpha. Put

    eps = alpha - tau,    eta = eps/(alpha beta),   so  tau/alpha = 1 - beta eta,    F = G + eps K(S).        (3)

## 4. The shape of F in r and the function D

Put q(R) = (k_S - k_P)/beta for fixed w, and E = q(R) - eta k_S = ((1-beta eta)k_S - k_P)/beta. Then dF/dR = tau k_S - alpha k_P = alpha beta E = alpha k_S (psi - beta eta) with psi = 1 - k_P/k_S.

**Lemma 2.** psi is 0 at R = 0, strictly increasing in R, tends to 1 as R -> 1-w, and is nondecreasing in w. If tau > 0 there is a unique R*(w) in (0,1-w) with E = 0, E < 0 before it and E > 0
after it. R* is nonincreasing in w and alpha and nondecreasing in eta (alpha and eta as independent variables).

*Proof.* d/dR ln(k_S/k_P) = B(S) - alpha B(P) > 0 and d/dw ln(k_S/k_P) = B(S) - B(P) >= 0 by (F3). As R -> 1-w, k_S -> infinity and P stays below 1. The level beta eta = eps/alpha lies in (0,1).
E >= 0 means q(R) >= eta k_S. q(R)/R is the slope of a chord of the convex function k over [P,S], and P increases with alpha, so q is nondecreasing in alpha. This gives the other monotonicities. QED

For tau = 0 put R* = 1-w. Let ftilde(r,z) = F(max(r, r*(z)), z) with r* = sqrt(R*), m(z) = F(r*(z),z) = min_r F(r,z), ic(z) = F(0,z), and D(w) = ic(z) - m(z) >= 0. So D_0 = D(0) by definition (2).

**Lemma 3.** D is nonincreasing in w.

*Proof.* D(w) = max_R [K(w) - K(w+alpha R) - tau(K(w) - K(w+R))]. At R* (tau > 0) the envelope theorem gives dD/dw = -(1-tau)k_w + k_P - tau k_S = -(1-tau)k_w + beta k_P, using tau k_S = alpha k_P. Since P = beta w + alpha S,
(F4) gives 1/k_P >= beta/k_w + alpha/k_S. Multiply by k_P: 1 >= beta k_P/k_w + tau. So dD/dw <= 0. (For tau = 0, D(w) = K(w) - K(w + alpha(1-w)) and dD/dw = -k_w + beta k_T <= 0 by (F5).) QED

**Lemma 4.** ic''(z) = 2 alpha beta [kappa(T) - eta/(1-w)].

*Proof.* ic = (1-tau)K(w) - K(T), so ic''/2 = -(1-tau)(k_w + 2w k'_w) + beta(k_T + 2 beta w k'_T). By (F2), k_w + 2w k'_w = 1/(1-w) and

    k_T + 2 w beta k'_T = alpha kappa(T) + 1/(1-w).                         (4)

For (4): 2w beta k'_T = (w/T)(1/(1-w) - beta k_T) as 1-T = beta(1-w), and T - beta w = alpha, alpha(1-w) + w = T. With 1-tau = beta + alpha beta eta the claim follows. QED

By (F5) the function (1-w)kappa(T) = (1-T)kappa(T)/beta decreases strictly from kappa(alpha) to 0 in w.

## 5. The case eta >= kappa(alpha), which is q <= j(p)

By Lemma 4, ic'' <= 0, and ic'(0) = 0, so ic is nonincreasing in |z|, and ic(0) >= ic(1) = 0. For fixed z, F decreases and then increases in r and is 0 on the sphere, so F <= max(ic(z),0) <= F(0).
For fixed S, F = K(alpha S + beta w) - tau K(S) - K(alpha + beta w) has w-derivative beta(k(alpha + beta w) - k(alpha S + beta w)) >= 0, so min F is attained at w = 0.
Hence J <= max F - min F = F(0) - min_s F(s,0,0) = D_0. QED for this case.

## 6. The case 0 < eta < kappa(alpha): two certificates

Here tau > 1 - beta k(alpha) > 0 by (F5). Put Delta(w) = D(w)/(alpha beta) and Delta_0 = Delta(0). From (3) and dF/dR = alpha beta E,

    Delta(w) = max_R int_0^R [eta k(w+t) - q(t)] dt = eta(K(w) - K(S*)) - int_0^{R*} q(t) dt,      S* = w + R*(w).      (5)

Let z_i in (0,1) be the unique zero of ic'' on (0,1), that is (1-z_i^2) kappa(T(z_i)) = eta.

### 6a. Averages with r_0 <= r*(z_0)

Let phi(z) = ic(z) - D_0 for |z| <= z_i, continued beyond by its tangent lines at +-z_i. phi is even and convex, and phi >= ic - D_0 since ic is concave beyond z_i.
Suppose phi <= m on [-1,1]. (*) Then sum p_x F(rho_x) >= sum p_x m(z_x) >= sum p_x phi(z_x) >= phi(z_0) >= ic(z_0) - D_0 >= F(rho_0) - D_0, because F decreases in r up to r*(z_0). So J <= D_0.

**Lemma 5.** (*) holds if there is w' in (0,1) such that

- (O1) w' <= z_i^2, or (k(P*) - k(w))/alpha <= eta for all w in [0,w'], where P* = w + alpha R*(w), and
- (O2) Delta_0 - Delta(w') >= u_1 := 2 eta ln(2/(1+z_i)) - 2 int_{z_i}^1 (1-t) kappa(T(t)) dt.

*Proof.* For |z| <= z_i, phi = ic - D_0 <= ic - D(w) = m. For z in [z_i,1] let u = (tangent line - ic)/(alpha beta) and V = Delta_0 - Delta(z^2). The claim is u <= V. V is nondecreasing and V >= 0 by Lemma 3. u(z_i) = u'(z_i) = 0
and u'' = -ic''/(alpha beta) = 2[eta/(1-z^2) - kappa(T)] >= 0, so u is nondecreasing, and u(1) = int_{z_i}^1 (1-t)u''(t)dt = u_1. So u(z) <= u_1 <= V(sqrt w') <= V(z) if z >= sqrt w'. This finishes the case w' <= z_i^2.
In the other case let z_i <= z <= sqrt w'. From the proof of Lemma 3, dV/dw = [(1-tau)k_w - beta k_P]/(alpha beta) = eta k_w - (k_P - k_w)/alpha at R*. With z k(z^2) = artanh z,

    V'(z) - u'(z) = 2[ eta artanh z_i + int_{z_i}^z kappa(T(t)) dt - z (k_P - k_w)/alpha ].

Here kappa(T(t)) >= kappa(T(z_i)) >= eta and artanh z_i >= z_i, so V' - u' >= 2z[eta - (k_P - k_w)/alpha] >= 0. As V - u >= 0 at z_i, u <= V on [z_i, sqrt w']. QED

Also u_1 = max_{0<=c<=1} g(c) with g(c) = 2 eta ln(2/(1+c)) - 2 int_c^1 (1-t)kappa(T(t))dt, because g'(c) = (2/(1+c))[(1-c^2)kappa(T(c)) - eta].

### 6b. Averages with r_0 >= r*(z_0)

Let psi_c = max(G, ftilde - D_0) on the ball. G <= F because eps K(S) >= 0, and ftilde <= F. So psi_c <= F. At rho_0, psi_c >= F(rho_0) - D_0. If psi_c is convex, then J <= F(rho_0) - sum p_x psi_c(rho_x) <= F(rho_0) - psi_c(rho_0) <= D_0.

**Lemma 6.** psi_c is convex if the Hessian of F is positive semidefinite in a neighbourhood of each point of the following two sets.

- (C) R >= R*(w) and eta K(S) >= Delta_0.
- (C*) R = R*(w) and eta K(w) >= Delta_0 + Delta(w).

In (C*) only the points and m'' >= 0 for nearby z are needed.

*Proof.* psi_c is continuous, so it is enough that it is locally convex in the open ball. Near a point with ftilde - D_0 < G it equals G (Lemma 1). Near other points it is a maximum of two functions, and ftilde must be locally convex there.
If r > r*, or r = r*, then ftilde - D_0 >= G reads eps K(S) >= D_0, which is (C).
If r = r*, the inequality m'' >= 0 for nearby z is needed too. It is available because such a point also lies in (C*): by (5), eta K(w) = Delta(w) + eta K(S*) + int_0^{R*} q >= Delta(w) + eta K(S*) >= Delta(w) + Delta_0.
If r < r*, then G is nondecreasing in R (dG/dR = alpha(k_S - k_P) >= 0), so m(z) - D_0 >= G(r,z) >= G(0,z) = ic(z) - eps K(w), which is eta K(w) >= Delta_0 + Delta(w).
There ftilde = m(z), and m'' = F_zz - F_rz^2/F_rr at r*, where F_rr = 4R(tau k'_S - alpha^2 k'_P) = 4R alpha k_P (B(S) - alpha B(P)) > 0. So m'' >= 0 follows from positivity of the Hessian at (r*,z), which is (C*).
In three dimensions the Hessian for r > r* has the extra eigenvalue F_r/r >= 0. ftilde is C^1 across the surface r = r*(z), since F_r = 0 there. The surface is real analytic, so a line lies in it or meets it in a discrete set.
Along a line the derivative of ftilde is continuous and nondecreasing on each piece, so ftilde is convex along it. QED

**Lemma 7.** Let R >= R*(w), R > 0, S < 1. Put sigma = R/x, delta = 1 - sigma, eta_r = eta - (1 - h_P/h_S)/beta, c = delta eta_r/(1 - beta eta), e = alpha c. If e < 1 and

    U := (1-e)(kappa_T + E) - sigma kappa_P - c (1/x - k_P) > 0,                      (6)

then the Hessian of F is positive semidefinite at the point. U does not increase if eta_r is replaced by a larger number (as long as e < 1 still holds).

*Proof.* Let (rho', zeta') be a direction in the (r,z) plane, X = 2r rho', Y = 2z zeta'. The second derivative of F is X^2 F_R/(2R) + 2 zeta'^2 F_w + F_RR X^2 + 2F_Rw XY + F_ww Y^2, and F_R >= 0 is dropped.
Put A = tau k'_S and b = k'_P. Then F_RR = A - alpha^2 b, F_Rw = A - alpha b, F_ww = A - b + beta^2 k'_T, F_w = tau k_S - k_P + beta k_T. With C = beta^2 k'_T + F_w/(2w) for w > 0 the remaining form has matrix
((A - alpha^2 b, A - alpha b),(A - alpha b, A - b + C)) with determinant C(A - alpha^2 b) - beta^2 A b. So it is positive semidefinite if A > alpha^2 b and

    2wC >= 2w beta^2 b/(1 - alpha^2 b/A).                                            (7)

For w = 0, Y = 0, and F_w = 2wC >= 0 is what is needed, which is again (7). By (4) and alpha E = (tau k_S - alpha k_P)/beta,

    2wC/beta = alpha kappa_T + 1/x + alpha E - k_P.                                   (8)

With k' = h/(1-u), 1-S = x delta, 1-P = x pi, pi = beta + alpha delta, and alpha/tau = 1/(1 - beta eta), one gets alpha^2 b/A = alpha delta (h_P/h_S)/((1-beta eta) pi) and 1 - alpha^2 b/A = beta(1-e)/pi. So A > alpha^2 b is e < 1.
By (F2), 2w k'_P = (w/P)(1/(x pi) - k_P). So (7) becomes (1-e)(alpha kappa_T + alpha E + 1/x - k_P) >= (w/P)(1/x - pi k_P). Now 1 - w/P = alpha sigma x/P and 1 - pi w/P = alpha sigma/P (use pi = 1 - alpha sigma and x + w = 1), so

    (1/x)(1 - w/P) - k_P(1 - pi w/P) = (alpha sigma/P)(1 - k_P) = -alpha sigma kappa_P.

Dividing by alpha gives exactly U >= 0. (At P = 0, that is w = 0 and R = 0, nothing is claimed.)
For the last statement, dU/d eta_r = -(delta/(1-beta eta)) Y_0 with Y_0 = alpha(kappa_T + E) + 1/x - k_P. Since E >= 0, k_P = 1 + P kappa_P, 1/x - 1 = w/x, kappa_T >= kappa_P and alpha - P = alpha x delta - beta w,
Y_0 >= (alpha - P)kappa_P + w/x >= w(1/x - beta kappa_P). As 1-P >= 1-T = beta x and (1-P)kappa_P <= 1/3 by (F5), beta x kappa_P <= 1/3. So Y_0 >= 0. QED

U is strictly positive in all checks below and is continuous, so the Hessian is positive semidefinite near each checked point as well (near R = R* from outside, and m'' >= 0 for nearby z).
In place of eta_r the checks use max(0, eta - R h'(P)/h(S)), which is larger than or equal to eta_r, because (h_S - h_P)/beta >= R h'(P) by convexity of h.

So the theorem is proved once (O1), (O2), (C), (C*) are established for all 0 < alpha < 1 and 0 < eta < kappa(alpha). This is done for eta <= 0.002 in Section 7, for eta >= 4 in Section 8, and for 0.002 <= eta <= 4 in Section 9.

## 7. Small eta (0 < eta <= 0.002)

**Lower bound for Delta_0.** Put R = 3 eta and w = 0 in (5). With j(R) = K(0) - K(R) = sum_{n>=1} R^n/(n(2n-1)) and [m] = 1 + alpha + ... + alpha^{m-1},

    int_0^R [eta k - q] = eta j(R) - M(alpha,R),     M(alpha,R) = sum_{n>=2} [n-1] R^n/(n(2n-1)).               (9)

j(R) >= R + R^2/6. The n = 2 term of M is R^2/6. For n >= 3, [n-1] <= n-1 and (n-1)/(n(2n-1)) <= 2/15. So Delta_0 >= eta^2 [1.5 + 1.5 eta - 3.6 eta/(1-3 eta)]. The bracket decreases in eta, so Delta_0 >= 1.495 eta^2.

**One inequality.** Claim (S): if eta K(w) >= Delta_0 then (1-w)kappa(w) > eta. Let m = 1 - sqrt w and l = ln(2/m). Then x = 1-w = m(2-m) and
K(w) = (2-m)ln(2/(2-m)) + m l <= m(1+l). Also kappa(w) >= k(w) - 1 >= l/2 - 1 + (1/2)ln(1-m/2). For m <= m_0 = 0.0003 this gives K(w) < 1.495 x kappa(w), because (1+l)/(2-m_0) < 1.495(l/2 - 1 + (1/2)ln(1-m_0/2)) holds at m_0
and the right side grows faster in l. At m_0, x kappa >= 0.002. Let w_1 solve (1-w_1)kappa(w_1) = eta. As x kappa(w) decreases in w and eta <= 0.002, w_1 is at least the value at m_0. So eta K(w_1) < 1.495 eta^2 <= Delta_0.
K decreases, so eta K(w) >= Delta_0 forces w < w_1, which is the claim. The numbers are checked in claim 5.

**Off the axis.** On (C) and (C*), eta K(w) >= Delta_0. So (S) gives kappa_w > eta/x. Since (1-w)kappa_w <= 1/3, k_w = 1 + w kappa_w >= kappa_w, so kappa_w(1-eta) > eta(1/x - k_w). As T >= w and P >= w, kappa_T(1-eta) > eta(1/x - k_P).
In (6) replace eta_r by eta, use E >= 0 and kappa_P <= kappa_T. With e = alpha delta eta/(1-beta eta) < 1,
U >= delta kappa_T - e kappa_T - (delta eta/(1-beta eta))(1/x - k_P) = (delta/(1-beta eta)) [kappa_T(1-eta) - eta(1/x - k_P)] > 0,
as delta > 0 on both sets. So (7) holds strictly at each point of the two sets, and hence in a neighbourhood.

**On the axis.** Here replace phi of 6a by phi(z) = max(G(0,z), ic(z) - D_0). G(0,z) <= G(r,z) <= F(r,z) gives G(0,z) <= m(z), and ic - D_0 <= m by Lemma 3. So phi <= m and phi >= ic - D_0. ic - D_0 >= G(0,z) means eta K(w) >= Delta_0, and there
ic'' >= 0 by Lemma 4 and (S), as kappa_T >= kappa_w. So phi is convex and 6a applies.

## 8. Large eta (4 <= eta < kappa(alpha))

kappa(0.9995) < 4, so beta < 0.0005, and beta eta < beta kappa(alpha) <= 0.002 by (F5). From (9) with R = 0.9 and [n-1] <= n-1, Delta_0/eta >= 0.98.

**R* is close to the pole.** q(R) <= R k'_S <= S k'_S = (1/(1-S) - k_S)/2. At R*, q = eta k_S >= 4k_S, so (1-S)k_S <= 1/9. By (F5) and the value at 0.94, S* >= 0.94. K(0.94) <= 0.16.

**(C) is empty.** R >= R* gives S >= 0.94 and K(S) <= 0.16 < 0.98.

**(C*) is empty.** By (5), eta K(w) >= Delta_0 + Delta(w) means eta K(S*) + int_0^{R*} q >= Delta_0, so int q >= 0.82 eta. Since q(t) <= t k'(w+t), int_0^R q <= R k_S - int_w^S k <= R(k_S - 1). Write k = k_{S*}. Then k >= 1 + 0.82 eta >= 4.28 and
R* >= 0.82 eta/(k-1) >= 3.28/k. Also eta k = q(R*) >= R* k'(P) >= R*/(3(1-P)) and 1-P = d + beta R* with d = 1-S*. So d + beta >= R*/(3 eta k) >= 0.273/k^2, and d >= 0.136/k^2 or beta >= 0.136/k^2.
If d >= 0.136/k^2: k = ln((1+sqrt S)^2/d)/(2 sqrt S) gives d <= 4exp(-1.93k), but 4k^2 exp(-1.93k) decreases for k >= 4.28 and is below 0.136 at 4.28. Contradiction.
If beta >= 0.136/k^2: k >= (0.136/0.0005)^{1/2} > 16.49, and 1-P >= beta R* >= 0.446/k^3, so k_P <= ln(9k^3)/(2 sqrt P) with P >= 0.9395. As k_P = (1-beta eta)k, k <= 0.55 ln(9k^3). This is false at k = 16.49 and for all larger k, as 1.65/k < 1. Contradiction.

**On the axis** take w' = 0.75 in Lemma 5. Let S_1 solve k(S_1) = 1 + alpha eta >= 4.998. Then S_1 > 0.999. Also k(alpha) = 1 + alpha kappa(alpha) > k(S_1), so beta < d := 1 - S_1. For w <= 0.75 put R_1 = S_1 - w >= 0.249.
Then q(R_1) >= R_1 k'(P) >= 0.249/(3(d+beta)) >= 0.249/(6d) and d <= 4exp(-2 sqrt(S_1)(1+alpha eta)) <= 4exp(-1.998(1+eta)). So q(R_1) >= (0.249/24)exp(1.998 + 1.998 eta) > eta(1+eta) >= eta k(S_1): at eta = 4 the two sides are above 220 and 20,
and the left side has the larger logarithmic derivative. So R* <= R_1 and k(P*) <= k(S*) <= k(S_1) = 1 + alpha eta. As k(w) >= 1, (O1) holds.
For (O2): kappa(T) >= kappa(alpha) > eta gives g(c) <= eta[2 ln(2/(1+c)) - (1-c)^2], which decreases in c, so u_1 <= eta(2 ln 2 - 1). By (5), Delta(w') <= eta K(w'). So Delta_0 - Delta(w') >= eta(0.98 - K(0.75)) >= eta(2 ln 2 - 1).
The numbers are checked in claim 5.

## 9. The compact range 0.002 <= eta <= 4: interval arithmetic

All enclosures are outward rounded. alpha runs over [0,1], which contains every value needed. Boxes on which eta > kappa(alpha) are skipped.

**Lower bound t for Delta_0/eta.** By (9), Delta_0/eta >= j(R) - M(alpha,R)/eta for each R. This is decreasing in alpha and increasing in eta, so on a box it is evaluated at (alpha_max, eta_min) and maximised over about 100 fixed values of R.

**Claim 2, condition (C).** Boxes in (alpha, eta, x, sigma) with x in [0.0001,1] and sigma in [0,1]. A box is discarded if E < 0 on it (by Lemma 2 it is enough to test sigma_max) or K(S) < t on it. On each remaining box U > 0 and e < 1. For x < 0.0001, K(S) <= K(w) < t.
The program evaluates k only for 1-S >= 1e-300 and 1-P >= 1e-300. The layer 1-S < 1e-300 is discarded explicitly: there K(S) <= K(1 - 1e-300) < t, which the program tests on each box, so the layer does not meet (C). Outside it 1-P >= 1-S >= 1e-300.
In claims 3 and 4 nothing is discarded in this way. If a lower end of 1-S or 1-P is below 1e-300, the upper bounds of k, kappa and k' are set to infinity and the lower bound of K to 0, so such a box can pass only by a valid bound.
A box is accepted only if the lower end of 1 - beta eta is at least 1e-9.

**Claim 3, condition (C*).** Same boxes. A box is discarded if E < 0 at sigma_max or E > 0 at sigma_min. By (5), (C*) means K(S*) + (1/eta) int_0^{R*} q >= Delta_0/eta. q is convex with q(0) = 0 and q(R*) = eta k_S, so int q <= R* eta k_S/2.
Also int q <= R*k_S - int_w^S k <= R*(k_S - k(w + R*/2)). And (C*) implies K(w) >= Delta_0/eta. A box is discarded if one of these upper bounds is below t. On each remaining box U > 0 and e < 1. q is convex because
q'' = (k''(w+t) - alpha^2 k''(w+alpha t))/beta >= 0.

**Claim 4, conditions (O1) and (O2).** Boxes in (alpha, eta), with corners a_0 <= a_1 and e_0 <= e_1. All quantities are monotone, so each is evaluated at one corner.

- u_1 = max_c g(c), and g is decreasing in alpha and increasing in eta. So u_1 is bounded by its value at (a_0,e_1). There the maximiser is bracketed by the sign of (1-c^2)kappa(T) - e_1. The integral is bounded below by Jensen's inequality on 32 pieces, as kappa(T(t)) is convex in t.
- (O1), first form: (1-w')kappa(T(w')) >= e_1 at a_0 gives w' <= z_i^2 on the box.
- (O1), second form, on cells [w_0,w_1]: a number R_1 with q(R_1) >= e_1 k(w_0+R_1) at (w_0,a_0) satisfies R*(w) <= R_1 for the whole cell and box (Lemma 2). (k(w+alpha R)-k(w))/alpha is nondecreasing in w, alpha and R, so it is enough that it is at most e_0 at (w_1,a_1,R_1).
- Delta(w')/eta = max_R [K(w') - K(w'+R) - (1/eta) int_0^R q] is decreasing in alpha and increasing in eta, so it is bounded at (a_0,e_1), where R* is bracketed by the sign of E. V(sqrt w') >= e_0 (t - bound) is compared with the bound for u_1.
- Chord slopes q(R)/R of k are bounded below by k' at the midpoint and above by the mean of k' at the end points (convexity of k'), or computed directly.

The three covers close: every box is discarded or verified. This completes the proof of the theorem. QED

## 10. Remarks

- For 0 < q < a^2/(1+a^2) and 0 < a < 1 the optimal s is the unique root in (0,1) of (1-q) a artanh(a s) = q artanh(s) (this is E = 0 at w = 0).
- In the strip j(p) < q < g(p) the coherent information of one use is maximal away from the maximally mixed state, so max F - min F is larger than D_0. This is why the argument for q <= j(p) stops there and an envelope argument is needed.
- The theorem concerns one channel use. It says nothing about the regularised private capacity.
