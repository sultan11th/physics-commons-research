# Weak contracted Bianchi identity for static Einstein-BLTP point charges

## 1. Setting

Units: c = kappa = 1 (lengths are measured in units of 1/kappa). Put g = G Q^2 kappa^2/c^4 > 0 and h = kappa G |M_bare|/c^2 >= 0.
Amorim's spacetimes (arXiv:2508.06270, Theorem 4.1) have the metric

    ds^2 = -(e^(2 alpha)/beta) dt^2 + beta dr^2 + r^2 dOmega^2,   r > 0,   beta > 0,

where alpha, beta and the electric deviation chi solve the reduced system (his (3.30))

    (1)  alpha' = -g chi'^2/r^3
    (2)  beta'  = beta(1-beta)/r + g [beta^2 (1-chi^2) - beta chi'^2]/r^3
    (3)  (e^alpha chi'/(r^2 beta))' = chi e^alpha/r^2.

Boundary data: alpha(inf) = 0, chi(inf) = 0, and m(r) := (r/2)(1 - 1/beta(r)) tends to -h as r -> 0. His Lemma 3.3 gives chi(0) = 1,
0 < chi < 1 and chi' < 0 on (0, inf). Equation (2) is equivalent to

    (2')  m' = (g/2) [(1-chi^2) - chi'^2/beta]/r^2.

A **solution** below means functions with all the properties of this section. All functions are smooth for r > 0, because (1) to (3) is
a regular system there.

**Einstein tensor** (checked exactly by `verify.py`, claim 1). It is diagonal, G^phi_phi = G^theta_theta, and

    (4)  r^2 G^r_r         = -g [(1-chi^2) + chi'^2/beta]/r^2
         r^2 G^t_t         = -g [(1-chi^2) - chi'^2/beta]/r^2
         r^2 G^theta_theta = +g [(1-chi^2) - chi'^2/beta]/r^2.

The metric volume is e^alpha r^2 dt dr domega, with domega the area element of the unit sphere. Put F(r) := e^alpha r^2 G^r_r. Then F < 0.

**Pairing.** Let X = X^t d_t + X^r d_r + X^S, with X^S tangent to the spheres. For r > 0 the classical identity nabla_mu G^mu_nu = 0
gives, for the density D(X) of G^mu_nu nabla_mu X^nu with respect to dt dr domega,

    (5)  D(X) = d_r(F X^r) + e^alpha r^2 (G^t_t d_t X^t + G^theta_theta div_S X^S).

Here div_S is the divergence on the unit sphere. If X has compact support, integration over {r > eps} gives

    (6)  int_{r>eps} D(X) dt dr domega = -Phi_X(eps),   Phi_X(eps) := F(eps) int int X^r(t,eps,omega) dt domega.

The t-derivative and the sphere divergence integrate to zero. Phi_X(eps) is the flux through the tube r = eps.

The radial component of nabla_mu G^mu_nu = 0 reads, with Gamma^t_{tr} = alpha' - beta'/(2 beta), Gamma^r_{rr} = beta'/(2 beta) and
Gamma^theta_{theta r} = Gamma^phi_{phi r} = 1/r,

    (7)  F' = e^alpha r^2 [ (alpha' - beta'/(2 beta)) G^t_t + (beta'/(2 beta)) G^r_r + (2/r) G^theta_theta ].

**Isotropic radius.** Let rho(r) > 0 solve d rho/rho = sqrt(beta) dr/r. In (t, rho, omega) the spatial metric is conformally flat.
These are the coordinates of Definition 2.1 of arXiv:1901.00813. Let rho_0 = lim rho(r) as r -> 0.

**Test fields.** All have compact support. Smoothness at the center can be read in two ways, and both are treated, with s = r or s = rho.

- E_s (excision). The components X^t, X^s and the tangential part X^S are smooth functions on R x [s_0, inf) x S^2 up to the boundary
  s = s_0 (s_0 = 0 for s = r, and s_0 = rho_0 for s = rho). This is the formulation of the question. Write a(t,omega) = X^s(t,s_0,omega).
  The value a may be nonzero. This is the published convention: in Theorem 1.1 of arXiv:1901.00813 the flux contains the boundary value of the radial component, and its footnote 7 says that taking the
  boundary value independent of the angles is a restriction that is not necessary.
- C_s (filled-in center). X is a smooth vector field on R x R^3 with Cartesian coordinates y = s omega. Its spatial part at y = 0 is
  v(t) in R^3. For s = rho this is used only when rho_0 = 0.

The weak identity in the sense of Definition 2.1 of arXiv:1901.00813 says: for every test field D(X) is integrable, and its integral
equals the limit of the flux term, and both are 0.

## 2. Results

Existence of solutions is known only for g < g_0(h) (arXiv:2508.06270, Theorem 4.1). For larger g the theorems below are statements about any solution that exists.

**Theorem A (negative bare mass).** Let h > 0 and let g > 0 be arbitrary. For every solution and every X in E_r, E_rho or C_r the density D(X) is
bounded or O(sqrt r) near r = 0, hence absolutely integrable. The flux Phi_X(eps) is O(eps), and the integral is 0. The weak identity
holds. Moreover F(r)/r tends to -5 g e^(alpha(0))/(6 h), with alpha(0) finite.

**Theorem B (zero bare mass, any coupling).** Let h = 0, let g > 0 be arbitrary, and let beta be bounded near r = 0. Then alpha(r) -> +inf and
F(r) -> -inf as r -> 0. Also rho_0 = 0 and F(r) r/(rho sqrt(beta)) -> -inf. If X is in E_r or in E_rho and the integral of a over R x S^2 is not zero, then |Phi_X(eps)| -> inf and D(X) is not integrable.
The weak identity fails.

**Theorem C (zero bare mass, sharp form).** Let h = 0, 0 < g <= 1/7, and beta <= 2 near r = 0. Let delta be the unique number in (0,1) with

    g = delta (1+delta)^2/(1+delta^2)^2,   and put   b = 1 + delta^2,   x = (1+delta^2)/(1+delta).

Then delta < g, delta < 0.21, and as r -> 0:

    beta -> b,   -chi'/r -> x,   (1-chi)/r^2 -> x/2,   e^alpha = r^(-delta+o(1)),
    r^2 G^r_r -> -delta(2+delta)/b,   r^2 G^t_t -> -delta^2/b,   r^2 G^theta_theta -> delta^2/b,   rho = r^(sqrt b + o(1)).

For s = r and for s = rho (where rho_0 = 0):

1. X in E_s. D(X) is absolutely integrable if and only if a = 0 identically. The flux has a finite limit if and only if the integral of a over
   R x S^2 is 0, and the limit is then 0. Otherwise |Phi_X(eps)| = eps^(-delta_s+o(1)) with delta_r = delta and
   delta_rho = delta + sqrt(b) - 1 (eps is the value of r on the tube).
2. X in C_s. The flux always tends to 0. D(X) is absolutely integrable if and only if v = 0 identically, and then its integral is 0. If v is not
   identically 0, the integral over {r > eps} still tends to 0, but only as a conditionally convergent limit.

**Corollary (answer for Amorim's family).** For M_bare < 0 the weak contracted Bianchi identity holds. For M_bare = 0 it fails: there are test
fields smooth up to the boundary, for example X = f(t,r) d_r (or f(t,rho) d_rho) with f(t,0) >= 0 not identically 0, for which the pairing is
not integrable and the tube flux diverges. This negative answer refers to the excision formulation of the question. For test fields smooth through a filled-in center at zero bare mass, the flux and the
integral over {r > eps} do tend to 0, but the pairing is absolutely integrable only if the spatial part of the field vanishes at the center.

*Proof of the corollary from the theorems.* For h > 0 Theorem A needs no smallness. For h = 0 we check the hypotheses of Theorem C. Amorim's
bound (4.102) with h = 0 reads |m(r)| <= g w_1 r/(2(1+2r)). So |1/beta - 1| = 2|m|/r <= g w_1. His proof imposes g_0 <= Z_1/w_1 with
Z_1 <= 1/2 ((4.107), (4.113)), so 1/beta >= 1/2 and beta <= 2 for all r. With his explicit h = 0 values g_0 = 2*10^-4 and w_1 = 24.3 one has g < 1/7
at once. Any other threshold allowed by his proof is also below 1/7. To see this, note that his constants obey the following.
Inequality (4.49) in his Lemma 4.4 is int_0^r s p^(-1) q^(-2) ds <= K_3 r^2 p^(-1) q^(-1) with p = 4h+2s and q = 1+4h+2s (at s = r on the right). At h = 0 it reads
r/(2(1+2r)) <= K_3 r/(2(1+2r)), so K_3 >= 1.
(1+r) <= X_1 (1+2r) as r -> 0 gives X_1 >= 1. 1-(1+r)e^(-r) <= X_3 r^2/(2(1+2r)^2) as r -> inf gives X_3 >= 8. The value at r = 1/2 gives
Y >= 2 e^(-1/2) > 1.21. By (4.108) W_1 >= 1 + X_1 Y > 2.21 and W_2 >= X_3 >= 8. By (4.109) w_1 >= K_3 W_1 W_2/2 > 8.8.
So g_0 <= 1/(2 w_1) < 1/17. QED

**Remark (integrability of G is not enough).** In Theorem C each function e^alpha r^2 G^mu_mu (no sum) is O(r^(-delta+o(1))) with delta < 1. So every mixed component of G
is locally integrable in the metric volume up to the center. The weak identity fails all the same.

## 3. A bound that holds for every solution

Put V = -chi'/r > 0, D = (1-chi)/r^2 > 0, y = 1/beta, u = V/beta = V y > 0. In these variables (1), (2') and chi(0) = 1 read

    (8)  r alpha' = -g V^2,   m' = (g/2)[(1+chi) D - u V],   D(r) = r^(-2) int_0^r t V(t) dt,

and (4) reads r^2 G^r_r = -g[(1+chi)D + uV], r^2 G^t_t = -g[(1+chi)D - uV], r^2 G^theta_theta = g[(1+chi)D - uV].

**Lemma 1.** For 0 < r < r_2,

    (9)  u(r) = r e^(-alpha(r)) K(r_2) + r int_r^{r_2} chi(t) e^(alpha(t)-alpha(r)) t^(-2) dt,   K(r_2) := -e^(alpha(r_2)) chi'(r_2)/(r_2^2 beta(r_2)) > 0.

In particular u(r) <= 1 + C r on (0,1), with C = |chi'(1)|/beta(1).

*Proof.* Let P = e^alpha chi'/(r^2 beta). Then -P(r) = e^alpha u/r. By (3), -P(r) = -P(r_2) + int_r^{r_2} chi e^alpha t^(-2) dt. Multiply by
r e^(-alpha(r)). For the bound take r_2 = 1. By (1) alpha is nonincreasing, so e^(alpha(t)-alpha(r)) <= 1 for t >= r. With chi <= 1 the second term is at most
r(1/r - 1) <= 1, and the first is at most r K(1) e^(-alpha(1)) = C r. QED

## 4. Proof of Theorem A

Let h > 0. Since m -> -h, beta = r/(r-2m) satisfies beta/r -> 1/(2h). By Lemma 1, -chi' = r u beta = O(r^2). So alpha' = -g chi'^2/r^3 = O(r), and
alpha has a finite limit alpha(0). In (9) the first term tends to 0. In the second, chi(t) e^(alpha(t)-alpha(r)) is within any given eta of 1 for
0 < r <= t <= r_2 if r_2 is small, and r int_r^{r_2} t^(-2) dt -> 1. Hence u -> 1. Therefore

    -chi' = r^2/(2h) (1+o(1)),   1 - chi = r^3/(6h) (1+o(1)).

So (1-chi^2)/r^2 = r/(3h) (1+o(1)) and chi'^2/(beta r^2) = r/(2h) (1+o(1)). By (4), r^2 G^r_r = -(5g/(6h)) r (1+o(1)), and all components G^mu_mu are O(1/r).
This gives F(r)/r -> -5 g e^(alpha(0))/(6h).

By (2), beta'/beta = (1-beta)/r + g[beta(1-chi^2) - chi'^2]/r^3 = O(1/r) + O(r). With alpha' = O(r) and G^mu_mu = O(1/r), (7) gives F' = O(1).

*Fields in E_r.* In (5), d_r(F X^r) = F' X^r + F d_r X^r = O(1), and the other terms are O(r). So D(X) is bounded near r = 0. It has compact support, so it is
integrable. By (6), Phi_X(eps) = O(F(eps)) = O(eps).

*Fields in E_rho.* Since sqrt(beta)/r = O(r^(-1/2)), the integral of d rho/rho converges at r = 0 and rho_0 > 0. We have X^r = w X^rho with
w = dr/d rho = r/(rho sqrt(beta)) = O(r^(1/2)), and w' = w [1/r - sqrt(beta)/r - beta'/(2 beta)] = O(r^(-1/2)). So
d_r(F w X^rho) = F' w X^rho + F w' X^rho + F d_rho X^rho = O(r^(1/2)), because w d rho/dr = 1. The other terms of (5) are O(r).
So D(X) is integrable and Phi_X(eps) = O(eps^(3/2)).

*Fields in C_r.* X^r = omega.X is bounded, with d_r X^r bounded. X^S is 1/r times the tangential part of the bounded Cartesian field, so div_S X^S = O(1/r). Since
r^2 G^theta_theta = O(r), the last term of (5) is O(1). So D(X) is bounded and Phi_X(eps) = O(eps).

In each case D(X) is integrable, so its integral is the limit of (6) as eps -> 0, which is 0. QED

## 5. Proof of Theorem B

Let h = 0 and beta <= B on (0, r_0], with r_0 <= 1. By Lemma 1, V = u beta <= M := B(1+C) there. By (8), D <= M/2. So m' is bounded, and m(0) = 0 gives
m(r) = int_0^r m' and

    (10)  y(r) = 1 - (1/r) int_0^r g[(1+chi)D - uV] dt <= Y_1 < inf.

So beta >= 1/Y_1. By (8), alpha(r) - alpha(t) <= g M^2 ln(t/r) for r <= t <= r_2 := r_0. Drop the first term of (9) and use chi(t) >= chi(r_2):

    u(r) >= chi(r_2) r int_r^{r_2} (r/t)^(g M^2) t^(-2) dt = chi(r_2)/(1+g M^2) [1 - (r/r_2)^(1+g M^2)].

The right side is at least a constant u_0 > 0 for small r. So V = u beta >= c := u_0/Y_1 > 0. Then r alpha' <= -g c^2, so
alpha(r) >= g c^2 ln(1/r) - const -> +inf. Also r^2 G^r_r <= -g u V <= -g u_0 c. So F -> -inf.

For X in E_r, int int X^r(t,eps,omega) = int int a + O(eps). If int int a is not 0, then |Phi_X(eps)| -> inf. If D(X) were integrable, the left side of (6)
would have a finite limit. This is a contradiction.

*Fields in E_rho.* Since beta >= 1/Y_1, the integral of sqrt(beta)/r diverges at 0, so rho -> 0 and rho_0 = 0. Let F_rho = F r/(rho sqrt(beta)), so that F X^r = F_rho X^rho. We show F_rho -> -inf.
Put A = 1 - y and W = g[(1+chi)D - uV]. By (10), r A(r) = int_0^r W dt, so t A' = W - A. By (8), t D' = V - 2D. Also (1+chi)D = 2D - t^2 D^2, because chi = 1 - t^2 D. Integrate the two differential
equations against dt/t over (r, r_2). Since A and D are bounded, with O(1) uniform in r,

    int_r^{r_2} A dt/t = int_r^{r_2} W dt/t + O(1),   int_r^{r_2} 2D dt/t = int_r^{r_2} V dt/t + O(1).

The term with t^2 D^2 contributes O(1). Hence int_r^{r_2} A dt/t = g int_r^{r_2} V(1-u) dt/t + O(1). By Lemma 1, V(1-u) >= -M C t, so the right side is bounded below. The function (1-A)^(-1/2) is convex in A < 1,
so sqrt(beta) - 1 = (1-A)^(-1/2) - 1 >= A/2. Therefore

    ln(r/rho(r)) = int_r^{r_2} (sqrt(beta) - 1) dt/t + const >= (1/2) int_r^{r_2} A dt/t + const >= -const.

So r/rho is bounded below by a positive constant. With F -> -inf and beta <= B this gives F_rho -> -inf. The flux is Phi_X(eps) = F_rho (int int a + O(rho)), taken at r = eps, and it diverges if int int a is not 0.
As before, D(X) is then not integrable. QED

## 6. Proof of Theorem C, part 1: convergence

Let h = 0, g <= 1/7 and beta <= 2 near 0. Theorem B applies, so V, D, y, u stay in compact subsets of (0, inf). For a function f write f^ and f_ for its limsup and
liminf at r -> 0, and o_f = f^ - f_.

*Bounds on u.* Let 0 < eta < V_. For small r_2 and r <= t <= r_2, (8) gives g(V_-eta)^2 ln(t/r) <= alpha(r)-alpha(t) <= g(V^+eta)^2 ln(t/r). Insert this into (9).
The first term of (9) is O(r), because e^(-alpha(r)) <= e^(-alpha(r_2)). Use chi(r_2) <= chi <= 1, let r -> 0, then r_2 -> 0, then eta -> 0:

    (11)  1/(1+g V^^2) <= u_ <= u^ <= 1/(1+g V_^2) <= 1.

(Here V^^2 is the square of V^.)

*Bounds on y.* By D(r) = r^(-2) int_0^r tV dt, V_/2 <= D_ <= D^ <= V^/2. Since chi -> 1, (1+chi)D has limits in [V_, V^]. Put q = uV = u^2/y. By (10), 1 - y is the mean over (0,r)
of g[(1+chi)D - q]. A mean over (0,r) has its limits between the liminf and the limsup of the integrand. So

    (12)  1 - g V^ + g q_ <= y_ <= y^ <= 1 - g V_ + g q^.

From V = u/y and u^ <= 1, V^ <= 1/y_. So y_ >= 1 - g/y_, that is y_(1-y_) <= g <= 1/7. The hypothesis gives y_ >= 1/2. On [1/2, 1] the function
y(1-y) decreases, and at 1/1.209 it exceeds 1/7 (exact check in `verify.py`). Hence y_ >= 1/k with k = 1.209, and V^ <= k.

*Contraction.* Since u_ <= 1 and 1/y_ - 1/y^ = o_y/(y_ y^) <= k^2 o_y,

    o_V <= u^/y_ - u_/y^ = (u^-u_)/y_ + u_(1/y_ - 1/y^) <= k o_u + k^2 o_y,
    o_q <= (u^)^2/y_ - (u_)^2/y^ <= 2k o_u + k^2 o_y.

By (11), o_u <= g((V^)^2 - (V_)^2) <= 2gk o_V <= g(2k^2 o_u + 2k^3 o_y). By (12), o_y <= g(o_V + o_q) <= g(3k o_u + 2k^2 o_y). Add:

    o_u + o_y <= g (2k^2+3k) o_u + g (2k^3+2k^2) o_y <= (6.56/7)(o_u + o_y).

Here 2k^2+3k < 6.56 and 2k^3+2k^2 < 6.56 (exact check in `verify.py`). So o_u = o_y = 0, and then o_V = 0. All four functions converge.

*The limits.* Let y -> 1/b, u -> u_0, V -> x, so D -> x/2. All are positive. Set delta = g x^2. By (11), u_0 = 1/(1+delta). From V = u beta, x = b/(1+delta). By (12),
1/b = 1 - g x + g u_0 x = 1 - g x delta/(1+delta) = 1 - delta^2/(x(1+delta)) = 1 - delta^2/b. So b = 1 + delta^2, x = (1+delta^2)/(1+delta) and
g = delta/x^2 = delta(1+delta)^2/(1+delta^2)^2. Next, delta = g x^2 <= k^2/7 < 0.21. On (0,1) the logarithmic derivative of the right side as a function of delta is
(1-delta)(1+4 delta+delta^2)/(delta(1+delta)(1+delta^2)) > 0, so delta is the unique root in (0,1). Since (1+delta)^2 > (1+delta^2)^2 for 0 < delta < 1, delta < g.

*Consequences.* r alpha' = -g V^2 -> -delta gives e^alpha = r^(-delta+o(1)). By (8), r^2 G^r_r -> -g x(1+u_0) = -g x (2+delta)/(1+delta). With g x = delta/x = delta(1+delta)/b this is
-delta(2+delta)/b. In the same way r^2 G^theta_theta -> g x(1-u_0) = delta^2/b and r^2 G^t_t -> -delta^2/b. From d ln rho/d ln r = sqrt(beta) -> sqrt(b) we get
rho = r^(sqrt b+o(1)) -> 0, so rho_0 = 0. By (2), r beta' = beta(1-beta) + g beta^2 [(1+chi)D - uV] -> b(1-b) + b^2 (g x - g u_0 x) = b(1-b) + b^2(1-1/b) = 0.

## 7. Proof of Theorem C, part 2: test fields

Let s = r or s = rho, s' = ds/dr, and F_s = F/s'. So F_r = F and F_rho = F r/(rho sqrt(beta)). Then F X^r = F_s X^s, and (5) becomes

    (13)  D(X) = F_s' X^s + F d_s X^s + e^alpha r^2 (G^t_t d_t X^t + G^theta_theta div_S X^S),   F_s' = dF_s/dr.

**Lemma 2.** As r -> 0:
(i) e^alpha is integrable in r near 0, and F = O(e^alpha).
(ii) r e^(-alpha) F_r' -> delta^2(2+delta)/b and rho e^(-alpha) F_rho' -> delta(2+delta)(delta+sqrt(b)-1)/(b sqrt(b)).
(iii) F_s s = O(r e^alpha) -> 0, and F_s -> -inf.

*Proof.* (i) follows from delta < 1 and the limit of r^2 G^r_r. For (ii) use (7). Multiply by r e^(-alpha) and use r alpha' -> -delta and r beta' -> 0. The limit is
(-delta)(-delta^2/b) + 2 delta^2/b = delta^2(2+delta)/b. For rho, with w = r/(rho sqrt(beta)), rho w' = (1/sqrt(beta))(1 - sqrt(beta) - r beta'/(2 beta)) -> (1-sqrt b)/sqrt b, and
rho e^(-alpha) F_rho' = rho w e^(-alpha) F' + e^(-alpha) F rho w', where rho w = r/sqrt(beta). The limit is
delta^2(2+delta)/(b sqrt b) + delta(2+delta)(sqrt b - 1)/(b sqrt b). (iii) F_r r = rF and F_rho rho = rF/sqrt(beta) are O(r e^alpha) = r^(1-delta+o(1)).
F_r = F -> -inf by Theorem B. The derivative of ln(r/rho) with respect to ln r is 1 - sqrt(beta) -> 1 - sqrt(b) < 0, so r/rho -> inf and F_rho -> -inf. QED

**Fields in E_s.** Write X^s = a(t,omega) + s A(t,s,omega) near the center, with A smooth. By Lemma 2 (ii), F_s' s A = O(e^alpha). In (13) all other terms are O(e^alpha), because r^2 G^mu_mu
is bounded. So D(X) = F_s'(r) a(t,omega) + O(e^alpha), and the remainder is integrable by (i). If a = 0 identically, D(X) is integrable. If not, the integral of |F_s' a| over {eps < r < r_1} is at least
(|F_s(eps)| - |F_s(r_1)|) times the integral of |a|, which tends to infinity by (iii). So D(X) is not absolutely integrable.
The flux is Phi_X(eps) = F_s(eps) int int a + O(F_s s). By (iii) the last term tends to 0. So the flux tends to 0 if int int a = 0. Otherwise it diverges with the rate of F_s,
which is r^(-delta+o(1)) for s = r and r^(-delta+1-sqrt(b)+o(1)) for s = rho. If a = 0, (6) and integrability give integral 0. This proves part 1.

**Fields in C_s.** Near the center write the spatial part as v(t) + Z(t,y), with Z smooth and Z(t,0) = 0. Then Z^s = omega.Z = O(s), d_s Z^s = O(1), and the tangential part Z^S is 1/s times the tangential
projection of Z. Since Z(t,s omega)/s is smooth in (t,s,omega), div_S Z^S = O(1). By (13) and Lemma 2, Z and X^t contribute O(e^alpha), which is integrable. The constant part has X^s = v.omega, d_s X^s = 0 and
X^S = (tangential projection of v)/s, whose sphere divergence is -2 v.omega/s. So

    D(X) = (v(t).omega) H_s(r) + O(e^alpha),   H_s = F_s' - 2 e^alpha r^2 G^theta_theta/s.

By Lemma 2, r e^(-alpha) H_r -> delta^3/b > 0. For s = rho,

    rho e^(-alpha) H_rho -> delta(2+delta)(delta+sqrt(b)-1)/(b sqrt b) - 2 delta^2/b = delta [delta^2 + (sqrt(b)-1)(2-delta)]/b^(3/2) > 0,

by b = 1+delta^2 and 0 < delta < 1. Near 0, rho <= r up to a constant factor, because r/rho -> inf, and e^alpha >= 1. So the integral of |H_s| near 0 is at least a constant times the integral of dr/r, which is infinite.
Hence D(X) is absolutely integrable if and only if v = 0 identically.
The flux is F_s(eps) int int (v.omega + O(s)) dt domega. The mean of v.omega over the sphere is 0, so the flux is O(F_s s) and tends to 0. By (6) the integral over {r > eps} tends to 0 in all cases. This proves part 2. QED

## 8. Relation to earlier results

**Negative bare mass.** Theorem 1.1 of arXiv:1901.00813 gives sufficient conditions for the weak identity in isotropic coordinates with rho_0 > 0. The estimates of arXiv:2508.06270 bring the case M_bare < 0 within its scope.
So this half is a corollary of published results. Theorem A adds a direct proof without smallness of g, several test classes, and the exact leading flux.

**Zero bare mass.** The closest earlier results are in Amorim's thesis, in arXiv:2508.06270 and in Example 4.1 of arXiv:1901.00813.

- É. Amorim, Two Problems in Mathematical Physics, PhD thesis, Rutgers University, 2021, https://doi.org/10.7282/t3-czsg-4t42, Section 1.5. It uses the units Q = kappa = c = 1 and the variables psi = e^alpha, zeta = beta, w = chi, epsilon = g
  (its (1.1.8), and the system (1.1.13) is (1) to (3) here). For 0 <= epsilon < 1/60 its Theorem 1.5.1 gives a one-parameter family of solutions near r = 0, on the unstable manifold of a critical point (X, Y, Z, 0). There zeta -> X, w'/r -> Y and (w-1)/r^2 -> Z = Y/2
  (zeta has a finite positive limit, so m(r) -> 0 and the bare mass is zero), with

      X = (1 - epsilon Y^2)/(1 + epsilon Y),   epsilon^2 Y^4 + epsilon Y^3 + Y + 1 = 0      (its (1.5.22)),

  and r^(epsilon Y^2) psi has a finite positive limit C (its (1.5.2) and (1.5.172)). Put Y = -(1+delta^2)/(1+delta) = -x and epsilon = g(delta) = delta/x^2. Then epsilon Y^2 = delta, epsilon Y = -delta/x = -delta(1+delta)/(1+delta^2),
  the quartic becomes delta^2 + delta Y + Y + 1 = 1 + delta^2 + (1+delta) Y = 0, and X = 1 + delta^2 = b (checked exactly by `verify.py`, claim 4). So the exponent and the limits of beta, chi'/r and (1-chi)/r^2 in Theorem C are the ones of the thesis.
- For the solutions of the thesis the divergence of the flux follows directly from this and from (4) and (6): F(r) = -g e^alpha [(1-chi^2) + chi'^2/beta]/r^2, so r^delta F(r) -> -C delta(2+delta)/(1+delta^2) < 0, because g x = delta(1+delta)/b and g x^2/b = delta/b.
  This is sharper than the form r^(-delta+o(1)) of Theorem C. The thesis does not discuss the weak identity for this spacetime. Its introduction names this as a next step.
- arXiv:2508.06270. The comments after Theorem 4.1 say that e^alpha "diverges at r=0 in the zero-bare-mass case", that beta(0) is approximately 1 and that e^(alpha(0)) is infinite (formulas transcribed to plain text).
- Example 4.1 of arXiv:1901.00813 tests a conical center (rho_0 = 0) by the limit of eps^2 G^r_r e^(alpha+beta) in its notation, for a perfect fluid, where the limit is 0 and the identity holds. For the solutions of the thesis the same quantity tends to minus infinity.
  So for them the bare failure at zero bare mass is a short consequence of published asymptotics and a published criterion. We did not find this consequence stated in any public source.

**What Theorems B and C add for zero bare mass.**

- The explicit answer to the question on the weak identity.
- The exact classes of test fields for which the pairing is integrable and for which the flux tends to 0.
- Convergence to the limits above for every solution with g <= 1/7 and beta <= 2 near the center. The thesis proves them for the solutions that it builds by power series on the unstable manifold, for g < 1/60.
- Theorem B: failure for every g > 0 if beta is bounded near the center, for both radial coordinates.

The exponent delta(g) and the limits themselves are not new.

**Other related work.**

- Kriebel (Zenodo 23320817, 2026, unrefereed) gives a negative-mass metric without a matter model whose tube flux has a finite nonzero limit. It does not treat BLTP or zero bare mass.
- Section 1 of arXiv:2508.06270 calls the earlier work on the weak identity "not directly applicable" to its spacetimes and says that "more work in this topic will be needed".

## 9. Scope

- Solutions are known to exist only for g < g_0(h). All statements for larger g are conditional on existence.
- Theorem B assumes that beta is bounded near the center. Theorem C assumes beta <= 2 near the center and g <= 1/7. Amorim's solutions satisfy both. Solutions of the reduced system with zero bare mass outside these conditions are not
  classified here.
- The result concerns one static charge. Nothing is claimed about moving charges or several charges.
