# Constant width and a circle of 3-periodic billiard orbits do not force a disk

## 0. Statement

**Theorem 1.** Let n >= 5 be an integer coprime to 6 (n = 5, 7, 11, 13, ...). There are e_* > 0 and a set E in (0, e_*), of positive
measure and with density 1 at 0, such that for every eps in E there is an even, 2 pi/n-periodic function h_eps in C^infinity(R) with

    h_eps(q) = 1 + eps cos(nq) + O(eps^3)        (in every C^r norm, with constants that depend on r and n)

for which the plane domain with support function h_eps

1. has a smooth boundary with positive curvature, so it is strictly convex,
2. has constant width 2,
3. is not a disk,
4. has a billiard map that preserves a smooth simple closed curve which winds once around the phase annulus, and every point of this
   curve returns after exactly three collisions, not earlier.

Moreover E meets every interval [eps, eps + eps^3] with 0 < eps < e_*/2.

So the answer to the question "must the table be a disk?" is **no**. The tables converge to the unit disk in C^infinity as eps -> 0.
A public seminar abstract of 2022 announces the opposite for nearly circular domains, without a published proof that we could find. Section 9.2 states this conflict.
The theorem gives C^infinity tables. It does not claim analytic ones.

**Conventions.** m denotes n or -n, with the sign chosen such that m = 1 mod 6. So m = -5, 7, -11, 13, ... and |m| >= 5. Note that
cos(mq) = cos(nq). R_a is the translation q -> q + a. S_s = {|Im q| < s}. |f|_s is the supremum of |f| on S_s, and
|f|_s^(2) = max(|f|_s, |f'|_s, |f''|_s). "Real" functions are real on the real axis. <f> is the mean over a period. All circle maps are
used through lifts to R (or to strips) which commute with R_{2 pi}. Indices i of angles are read with phi_{i+3} = phi_i + 2 pi.

**Plan.** Section 1 turns both conditions into the statement "a function Lambda_h is constant". Section 2 gives an exact formula which
inverts the linearised problem by one cohomological equation over a single circle map gamma. Sections 3 and 4 give formal solutions to
all orders and the twist of gamma. Section 5 collects estimates. Section 6 is the Newton step, Section 7 the convergence, Section 8 the end
of the proof. Section 9 compares the result with published and announced statements.

## 1. Reduction to one scalar equation

Let h be a 2 pi-periodic C^2 function close to 1 in C^2, and let n(q) = (cos q, sin q), t(q) = n(q + pi/2). The domain with support
function h has the boundary point G(q) = h(q) n(q) + h'(q) t(q) with outer normal n(q), and radius of curvature h + h'' > 0. Its width in
direction q is h(q) + h(q + pi). We only use h with

    h(q) + h(q + pi) = 2 .                                                                   (W)

**Lines.** The oriented line with normal angle phi has direction n(phi + pi/2) = t(phi). A trajectory which arrives along the line phi_0 at
G(q) and leaves along the line phi_1 obeys the reflection law iff phi_0 + phi_1 = 2q (mod 2 pi), because the tangent direction is q + pi/2.
Put q = (phi_0 + phi_1)/2, d = (phi_1 - phi_0)/2 and

    S(phi_0, phi_1) = 2 h(q) sin d .

Then S_1 = dS/dphi_0 = h'(q) sin d - h(q) cos d and S_2 = dS/dphi_1 = h'(q) sin d + h(q) cos d. The line with normal angle phi_1 = q + d
through G(q) has support number G(q).n(q + d) = h cos d + h' sin d = S_2. The line with normal angle phi_0 = q - d through G(q) has support
number h cos d - h' sin d = -S_1.

**Lemma 1.1.** Let phi_0 < phi_1 < phi_2 < phi_3 = phi_0 + 2 pi be close to equally spaced, L = sum_{i=0}^{2} S(phi_i, phi_{i+1}) and
q_i = (phi_i + phi_{i+1})/2. If all G_i := dL/dphi_i vanish, then G(q_0), G(q_1), G(q_2) is a 3-periodic billiard orbit.

*Proof.* G_i = S_2(phi_{i-1}, phi_i) + S_1(phi_i, phi_{i+1}). It vanishes iff the line with normal angle phi_i through G(q_{i-1}) is the line
with normal angle phi_i through G(q_i). So the chord from G(q_{i-1}) to G(q_i) lies on the line phi_i. For h near 1 it has the direction
+t(phi_i). At G(q_i) the lines phi_i and phi_{i+1} satisfy the reflection law, since 2 q_i = phi_i + phi_{i+1}. QED

**The function Lambda.** For theta in R put phi_i = theta + 2 pi i/3 + x_i with x in V = {x_0 + x_1 + x_2 = 0}. For h = 1 the function L
is sum 2 sin(pi/3 + (x_{i+1} - x_i)/2), and on V

    L = 3 sqrt3 - (3 sqrt3/8)|x|^2 + O(|x|^3),                                               (1.1)

because sum_i (x_{i+1} - x_i)^2 = 3|x|^2 on V. So for h close to 1 in C^2 there is a unique critical point x = x(theta, h) in V near 0
(Lemma 5.1 gives the details). Define

    Lambda_h(theta) = critical value,  Psi_h(theta) = q_0(theta),  c_h(theta) = 2 sin((phi_1 - phi_0)/2).

By uniqueness phi_i(theta + 2 pi/3) = phi_{i+1}(theta). Hence q_i(theta) = Psi_h(theta_i) and 2 sin d_i = c_h(theta_i) with
theta_i = theta + 2 pi i/3, and Lambda_h has period 2 pi/3.

**Lemma 1.2.** If Lambda_h is constant, then for every theta the angles phi_i(theta) give a 3-periodic billiard orbit, and these orbits
form an invariant circle as in item 4 of Theorem 1.

*Proof.* At the critical point G_0 = G_1 = G_2 =: G(theta), since the gradient is orthogonal to V. As sum_i dphi_i/dtheta = 3,
dLambda_h/dtheta = 3 G(theta). So G = 0 and Lemma 1.1 applies. The collision state at G(q_0) is the point Psi_h(theta) with the outgoing
line phi_1(theta). Psi_h is a diffeomorphism of the circle, because it is C^1-close to R_{pi/3}. So the curve
theta -> (Psi_h(theta), phi_1(theta)) is a graph over the boundary. It is a smooth simple closed curve that winds once. The billiard map sends the
state with parameter theta to the state with parameter theta + 2 pi/3. So the curve is invariant, and each point returns after three
steps and not after one or two. QED

**Symmetries.** Let I(q) = -q and sigma = R_pi. By uniqueness of the critical point:

* (a) Lambda_{h o R_a}(theta) = Lambda_h(theta + a), Psi_{h o R_a} = R_a^{-1} Psi_h R_a.
* (b) Reflection. If (phi_i) belongs to h and theta, then (-phi_1, -phi_0, -phi_2 + 2 pi) belongs to h o I and to -theta - 2 pi/3
  (the sum of the three angles is -(3 theta + 2 pi) + 2 pi). It has the same value of L, the same d_0, and q_0 changes sign. So
  Lambda_{h o I}(theta) = Lambda_h(-theta - 2 pi/3) = Lambda_h(-theta). For even h, Psi_h(-theta - 2 pi/3) = -Psi_h(theta) and
  c_h(-theta - 2 pi/3) = c_h(theta).

We call a real function h **admissible** if it is even, 2 pi/|m|-periodic and satisfies (W). A function eta is a **tangent direction** if it is even,
2 pi/|m|-periodic and eta o sigma = -eta. For admissible h, Lambda_h is even and has the periods 2 pi/3 and 2 pi/|m|.

## 2. The linearised problem

For fixed h put c^ = c_h o Psi_h^{-1} (a function of q), and

    g = Psi_h R_{2 pi/3} Psi_h^{-1},   gamma = sigma o g,   rho = (c^ o sigma)/c^ .

g^3 = R_{2 pi}, so g has order 3 on the circle. q_{i+1} = g(q_i).

**Lemma 2.1 (envelope formula).** D Lambda_h[eta](theta) = sum_{i=0}^{2} c^(q_i) eta(q_i), q_i = Psi_h(theta_i).

*Proof.* Lambda_h = L(phi(theta, h), h). The derivative of phi in the direction eta lies in V, and the gradient of L is orthogonal to V there. Only the
explicit derivative sum 2 eta(q_i) sin d_i remains. QED

**Lemma 2.2 (exact reduction to one map).** Let p be any 2 pi-periodic function and eta = p/c^ - (p/c^) o sigma. Then eta o sigma = -eta and

    D Lambda_h[eta](theta) = sum_{i=0}^{2} [ p - (rho p) o gamma ](q_i) .                     (2.1)

*Proof.* The first claim is clear. c^ eta = p - F with F = (c^/(c^ o sigma)) (p o sigma). Since g permutes q_0, q_1, q_2 cyclically
(mod 2 pi), sum F(q_i) = sum F(g(q_i)). And F o g = ((c^ o g)/(c^ o gamma)) (p o gamma), while
rho o gamma = (c^ o sigma o sigma o g)/(c^ o gamma) = (c^ o g)/(c^ o gamma). So F o g = (rho p) o gamma. QED

**Lemma 2.3 (reversibility).** Let h be even and J(q) = pi - q. Then J gamma J = gamma^{-1} and rho o J = 1/rho.

*Proof.* By symmetry (b), Psi_h(-theta - 2 pi/3) = -Psi_h(theta), that is, Psi_h^{-1} o I = I o R_{2 pi/3} o Psi_h^{-1}. Therefore
I g I = I Psi_h R_{2 pi/3} I R_{2 pi/3} Psi_h^{-1} = I Psi_h I Psi_h^{-1}, using R_a I R_a = I. The same relation gives
I Psi_h = Psi_h I R_{2 pi/3}, so I g I = Psi_h I R_{2 pi/3} I Psi_h^{-1} = Psi_h R_{2 pi/3}^{-1} Psi_h^{-1} = g^{-1}. Now J = sigma I = I sigma^{-1}. Hence
J gamma J = (I sigma^{-1})(sigma g)(sigma I) = I g sigma I = (I g I) sigma^{-1} = g^{-1} sigma^{-1} = gamma^{-1}, where sigma I = I sigma^{-1} was used. Also c^ is
even, by the two relations in (b). So rho(J q) = c^(2 pi - q)/c^(pi - q) = c^(q)/c^(q - pi) = c^(q)/c^(q + pi) = 1/rho(q). QED

So log rho is odd with respect to J. This is why no mean value obstruction from the weight appears below.

## 3. Second order at the disk

Let u be real with Fourier modes = +-1 mod 6 only. There is a unique complex v with modes in 6Z such that u(q) = Re(e^{iq} v(q)),
namely v = 2 sum_{k = 1 mod 6} u_k e^{i(k-1)q}. For u = cos(mq), v = e^{i(m-1)q}.

**Lemma 3.1.** Put q_0 = theta + pi/3. For h = 1 + eps u with u as above,

    Lambda_h(theta) = 3 sqrt3 + eps^2 (sqrt3/4) |v'(q_0)|^2 + O(eps^3),                       (3.1)
    Psi_h(theta) = q_0 + (eps/3) Re(e^{i q_0} v'(q_0)) + O(eps^2).                            (3.2)

For general u the first order term of Lambda is Lambda^(1)[u] = sqrt3 sum_i u(q_0 + 2 pi i/3) = 3 sqrt3 sum_{3 | j} u_j e^{ij q_0}.

*Proof.* Let u_i = u(q_0 + 2 pi i/3), and similarly u'_i. In L the terms of order eps are 2 u(q_i) sin d_i with q_i = q_0 + 2 pi i/3 + y_i,
d_i = pi/3 + delta_i, y_i = (x_i + x_{i+1})/2 = -x_{i+2}/2, delta_i = (x_{i+1} - x_i)/2. So this part is
sqrt3 sum u_i + l.x + O(|x|^2) with l.x = sum_i [u_i delta_i + sqrt3 u'_i y_i], that is

    l_j = (u_{j-1} - u_j)/2 - (sqrt3/2) u'_{j+1} .

The first term gives Lambda^(1), which is 0 if u has no modes in 3Z. Let z = e^{2 pi i/3}. As v has period 2 pi/3 (indeed pi/3),
u_j = Re(e^{i q_0} z^j v) and u'_j = Re(e^{i q_0} z^j (iv + v')) with v, v' taken at q_0. So

    l_j = Re( e^{i q_0} z^j [ v (z^{-1} - 1)/2 - (sqrt3/2) z (i v + v') ] ).

Here z^{-1} - 1 = -sqrt3 e^{i pi/6} and i z = e^{i 7 pi/6} = -e^{i pi/6}. The two terms with v cancel. So
l_j = -(sqrt3/2) Re(e^{i q_0} z^{j+1} v'). This has zero sum over j, so l lies in V, and |l|^2 = (3/4)(3/2)|v'|^2 = (9/8)|v'|^2.
By (1.1) the critical point of eps l.x - (3 sqrt3/8)|x|^2 is x = (4/(3 sqrt3)) eps l, up to O(eps^2), with value eps^2 (2/(3 sqrt3)) |l|^2 = eps^2 (sqrt3/4)|v'|^2, up to O(eps^3).
Finally y_0 = -x_2/2 = -(1/2)(4/(3 sqrt3)) eps l_2 = (eps/3) Re(e^{i q_0} v'), since z^3 = 1. QED

For u = cos(mq) the function |v'|^2 = (m-1)^2 is constant. This is the reason why a counterexample is possible. By polarisation, if
u, w~ have modes = +-1 mod 6 and belong to v, w, the part of the second order term that is bilinear in (u, w~) is

    (sqrt3/2) Re( conj(v') w' )(q_0) .                                                        (3.3)

## 4. Formal solutions and the twist

**Proposition 4.1.** For every odd N there is a polynomial in eps, h_eps = 1 + sum_{k odd, k <= N} eps^k h_k, with h_1 = cos(mq) and with h_k real
even trigonometric polynomials whose modes are odd multiples of m, such that Lambda_{h_eps}(theta) = <Lambda_{h_eps}> + O(eps^{N+2}).

Every such h_eps is admissible for real eps. The coefficient of eps^k in Lambda_{h_eps}, called Lambda_k, is a trigonometric polynomial, because the
equation for x can be solved order by order.

*Proof.* Since the modes of all h_k are odd, h_{-eps} = h_eps o sigma. By symmetry (a), Lambda_k(theta + pi) = (-1)^k Lambda_k(theta). Also Lambda_k
is even with periods 2 pi/3 and 2 pi/|m|. As m is coprime to 6: for k odd the modes of Lambda_k are odd multiples of 3m, and for
k even they are multiples of 6m.

*Base case N = 1.* Here h_eps = 1 + eps cos(mq). The modes +-m are not in 3Z, so Lambda_1 = 0. By (3.1) with v = e^{i(m-1)q}, Lambda_2 = (sqrt3/4)|v'|^2 = (sqrt3/4)(m-1)^2 is constant. So Lambda_{h_eps} is constant up to O(eps^3), which is the claim for N = 1.

*Induction step.* The step from N = k - 2 to N = k determines h_k. Let k >= 3 be odd, and let h_1, h_3, ..., h_{k-2} be found, such that Lambda_j is constant
for j <= k - 1. Set h_k = a_k + b_k, where a_k has modes in 3Z and b_k has modes = +-1 mod 6.

*Order k.* h_k enters Lambda_k only through Lambda^(1)[h_k] = Lambda^(1)[a_k]. By Lemma 3.1, choose a_k with modes in odd multiples of 3m
such that Lambda_k = 0. This a_k is real and even.

*Order k + 1.* h_k enters Lambda_{k+1} only through the bilinear term with h_1, as k >= 3 and h_{k+1} = 0. By (3.3) the contribution of b_k = Re(e^{iq} w)
is (sqrt3/2) Re(conj(v_1') w'), with v_1' = i(m-1) e^{i(m-1)q}. Let f(q_0) be the rest of Lambda_{k+1} without its mean. As a function of
q_0 = theta + pi/3 it is again real and even with modes in 6mZ, because shifts by pi/3 are periods. Take

    w' = -(2/sqrt3) (m-1)^{-2} f v_1' .

Then the sum of f and the new contribution is 0. The modes of w' are m - 1 + 6mj. None of them is 0, since m does not divide m - 1. So w' has a
periodic primitive w. The modes of e^{iq} w are m + 6mj. They are odd multiples of m and are = 1 mod 6. The coefficients are real because the f_j are real. So b_k is real,
even, with modes odd multiples of m. QED

**Proposition 4.2.** Let N be odd and h_eps as in Proposition 4.1, gamma_eps = gamma_{h_eps}. There are a real polynomial

    omega(eps) = 5 pi/3 + a_2 eps^2 + O(eps^3),   a_2 = sqrt3 m (m-1)^2/9 ,

and maps H_eps(t) = t + pi/2 + chi_eps(t), holomorphic in (eps, t) for |eps| < eps_N and t in S_{3/2}, with chi_0 = 0, chi_eps real for real eps, odd and
2 pi/|m|-periodic in t, such that gamma_eps o H_eps - H_eps o R_{omega(eps)} = O(eps^{N+1}) uniformly on S_{3/2}.

*Proof.* All maps below are holomorphic in (eps, t) for small complex eps and t in a fixed strip (Lemma 5.1 with s = 2, h_0 = 1 and k = h_eps - 1, which is a polynomial in eps with
trigonometric polynomial coefficients). All O-terms are uniform there. The coefficients of their expansions in eps are trigonometric polynomials with modes in mZ. At eps = 0, gamma = R_{pi + 2 pi/3} = R_{5 pi/3}.
We construct H^(j), j = 0, ..., N, with H^(j)(-t) = pi - H^(j)(t), such that K_j = (H^(j))^{-1} gamma_eps H^(j) has the form

    K_j(t) = t + omega_j(eps) + eps^{j+1} u_j(t) + O(eps^{j+2}),  omega_j a real polynomial of degree <= j.

Start with H^(0) = R_{pi/2}, omega_0 = 5 pi/3. The symmetry H(-t) = J H(t) and Lemma 2.3 give I K_j I = K_j^{-1}. Comparing the order
j + 1 gives u_j(-t) = u_j(t - 5 pi/3). For the Fourier coefficients of u = u_j this means u_{-k} = u_k e^{-5 pi i k/3}.

Step j -> j + 1. Put H^(j+1) = H^(j) o (id + phi), phi = eps^{j+1} v + eps^{j-1} w, with w = 0 for j = 0, 1. Then K_j o (id + phi) = (id + phi) o K_{j+1}.
Write K_{j+1} = t + omega_j + kappa. Then

    kappa = phi(t) - phi(t + omega_j + kappa) + eps^{j+1} u_j(t + phi) + O(eps^{j+2}) .

Suppose j >= 2 and omega_j = 5 pi/3 + a_2 eps^2 + O(eps^3), and let w have modes in 6Z. Then w has period pi/3 and
w(t) - w(t + omega_j) = -a_2 eps^2 w'(t) + O(eps^3). So kappa = O(eps^{j+1}). Replacing t + omega_j + kappa by t + omega_j in phi costs O(eps^{j-1} eps^{j+1}) = O(eps^{j+2}).
Replacing u_j(t + phi) by u_j(t) costs O(eps^{2j}) = O(eps^{j+2}). For j = 0, 1 both errors are O(eps^{2j+2}) = O(eps^{j+2}). So

    kappa = eps^{j+1} [ u_j + v - v o R_{5 pi/3} - a_2 w' ] + O(eps^{j+2}).

Choose v_k = -u_k/(1 - e^{5 pi i k/3}) for k not in 6Z, and w_k = u_k/(i k a_2) for k in 6Z, k != 0. What remains is eps^{j+1} <u_j>, which goes
into omega_{j+1}. From the relation for u_{-k}: v_{-k} = -v_k and w_{-k} = -w_k. So phi is odd, and H^(j+1)(-t) = pi - H^(j+1)(t).
u_j is real, so v and w are real.

This works if (i) for j = 1 the function u_1 has no nonzero modes in 6Z, and (ii) the constant <u_1> is the a_2 stated above, which is not 0.

*Computation of u_0 and u_1.* By (3.2) with v_1' = i(m-1)e^{i(m-1)q}: Psi(theta) = q_0 + eps psi_1(q_0) + eps^2 psi_2(q_0) + ... with
psi_1(q) = K sin(mq), K = -(m-1)/3. Put beta = 2 pi/3. Solving Psi(theta) = q gives theta + pi/3 = q - eps psi_1(q) + eps^2 (psi_1 psi_1' - psi_2)(q) + O(eps^3). Therefore

    g(q) = q + beta + eps [psi_1(q + beta) - psi_1(q)]
           + eps^2 [psi_1 psi_1'(q) - psi_1(q) psi_1'(q + beta) + psi_2(q + beta) - psi_2(q)] + O(eps^3).

Call the coefficients gamma_1, gamma_2. gamma = sigma g has the same ones. gamma_1 has only the modes +-m, which are not in 6Z. So for j = 0 we have <u_0> = 0, and
v solves v(q + 5 pi/3) - v(q) = gamma_1(q) (in the coordinate q = t + pi/2). Then u_1 = gamma_2 + gamma_1' v in this coordinate, because kappa = O(eps^2) in this step. h_2 = 0, so psi_2, gamma_2 and gamma_1' v are quadratic in h_1 = cos(mq).
By covariance under translations (symmetry (a), used for the family cos(m(q + a))) their modes are 0 and +-2m. As m is coprime to 3, 2m is not in 6Z. This is (i).

For (ii), m = 1 mod 3 gives sin(m beta) = sqrt3/2, and e^{im beta} = z := e^{2 pi i/3}.

    <gamma_2> = -<psi_1 psi_1'(. + beta)> = -K^2 m <sin(mq) cos(mq + m beta)> = K^2 m sin(m beta)/2 = (sqrt3/4) m K^2 .

Since m is odd, e^{im 5 pi/3} = -z. With gamma_1 = Im(K (z - 1) e^{imq}) we get v = Im(K e^{imq} (z - 1)/(-z - 1)). Here -z - 1 = z^2 and
(z - 1)/z^2 = z^2 - z = -i sqrt3. So v = -sqrt3 K cos(mq). With gamma_1' = Re(m K (z - 1) e^{imq}) and Re(z - 1) = -3/2,

    <gamma_1' v> = (1/2) m K (-3/2)(-sqrt3 K) = (3 sqrt3/4) m K^2 .

The sum is sqrt3 m K^2 = sqrt3 m (m-1)^2/9. For m = -5 it is -20 sqrt3, for m = 7 it is 28 sqrt3.

After step j = N - 1 we have K_N = t + omega_N(eps) + O(eps^{N+1}), and the claim holds with H = H^(N), omega = omega_N. QED

## 5. Estimates

**Conventions.** tau = 1/100 is the relative loss of strip width in one operation. For a given width s in (0, 2] write

    S^l = S_{(1 - l tau)s},  |f|_l = sup over S^l of |f|,  |f|_l^(2) = max(|f|_l, |f'|_l, |f''|_l),   l = 0, 1, ..., 30 .

"f has level l" means that f is holomorphic and bounded on S^l. The number r in (0, 1) is an absolute constant, fixed in Lemma 5.1 and (5.1). C >= 1 denotes constants that may depend on n and, from Section 6 on, on the
bound K introduced there. They never depend on eps, s, the level, the step of the iteration, or the functions. C may change from line to line. There are finitely many lines, so one C serves for all.

**Three rules.**

* **(R1) Cauchy.** |f^(j)|_{l+1} <= j! (tau s)^{-j} |f|_l.
* **(R2) Composition.** A *near translation* of level k is a map phi = R_a + u on S^k with a real, u real holomorphic 2 pi-periodic, |u'|_k <= tau/2. Since u is real on R, |Im phi(t)| <= (1 + tau/2)|Im t|. As
  (1 + tau/2)(1 - (l+1)tau) + tau/2 <= 1 - l tau, we have for l + 1 >= k

      phi(S^{l+1}) is contained in S^l, also after adding a complex displacement of size <= tau s/2 .

  So if f has level l, then f o phi has level l + 1, with the same bound.
* **(R3) Small divisors.** Let 0 < kappa <= 1 and |1 - e^{ik omega}| >= kappa k^{-2} for all integers k != 0. Let f be real, 2 pi-periodic, of level l, <f> = 0. Then u - u o R_omega = f has a unique solution with <u> = 0. It is real, has level l + 1, and
  |u|_{l+1} <= C kappa^{-1} s^{-3} |f|_l. *Proof.* u_k = f_k/(1 - e^{ik omega}) and |f_k| <= |f|_l e^{-|k|(1 - l tau)s}. On S^{l+1} the series is bounded by |f|_l kappa^{-1} sum_{k != 0} k^2 e^{-|k| tau s} <= C kappa^{-1} s^{-3} |f|_l. QED

If a statement is applied with a base strip S^L instead of S^0, its level l means the width (1 - l tau)(1 - L tau)s >= (1 - (l + L) tau)s. So the result holds on S^{L+l}. The constants change by a bounded factor, as (1 - L tau)s >= 0.7 s.

**Lemma 5.1.** If r is small enough, the following holds. Let 0 < s <= 2. Let h_0 be real, holomorphic and 2 pi-periodic on S_s with |h_0 - 1|_0^(2) <= r. Let k be holomorphic, complex valued and 2 pi-periodic on S_s with |k|_0^(2) <= r s. Put h = h_0 + k. For theta in S^1 the critical point
equation has a unique solution x(theta, h) in X = {x in V (complexified) : |x| <= C_1 r, |Im x| <= tau s/8}. It is holomorphic in theta, and holomorphic in z if k depends holomorphically on a parameter z. On S^1

    |x| <= C|h - 1|_0^(2),   |dx/dtheta| <= C|h - 1|_0^(2),   |x(., h) - x(., h_0)| <= C|k|_0^(2) .

If h and theta are real, x is real.

*Proof.* Let P be the orthogonal projection of C^3 to V, G = (G_0, G_1, G_2) as in Section 1, and T(x) = T(x, theta, h) = x + (4/(3 sqrt3)) P G. Fixed points of T are the critical points. G_j is a finite sum of products of sin d_i or cos d_i with h(q_i) or h'(q_i), where
q_i = theta + pi/3 + 2 pi i/3 + (x_i + x_{i+1})/2 and d_i = pi/3 + (x_{i+1} - x_i)/2. For h = 1, T does not depend on theta, T(0) = 0, and D_xT(0) = 0, because by (1.1) the derivative of P G at 0 on V is -(3 sqrt3/4) Id. D_xT and d_theta T contain h, h', h'' and are affine in h. So for |x| <= 1, as long as all q_i lie in S_s,

    |T(0)| <= C|h - 1|^(2),  |D_x T| <= C(|x| + |h - 1|^(2)),  |d_theta T| <= C|h - 1|^(2),  |T_h - T_{h_0}| <= C|k|^(2).

For x in X and theta in S^1, |Im q_i| <= (1 - tau)s + tau s/8 < s. Choose C_1 large, then r small. Then T has Lipschitz constant <= 1/2 on X, and |T(x)| <= |T(0)| + |x|/2 <= C_1 r. For the imaginary part, T_{h_0}(Re x, Re theta) is real. The segment from (Re x, Re theta) to (x, theta) stays in the domain, so
|Im T_{h_0}(x, theta)| <= C r (|Im x| + |Im theta|) <= C r s, and |T_h - T_{h_0}| <= C r s. For r small the sum is <= tau s/8. So T maps X to itself and is a contraction. The fixed point is the uniform limit of iterates that are holomorphic in theta and z. The bounds follow from
|x| <= 2|T(0)|, dx/dtheta = (1 - D_xT)^{-1} d_theta T, and |x(h) - x(h_0)| <= 2 sup|T_h - T_{h_0}|. For real data the iterates starting at 0 are real. QED

For real h and theta in R only the C^2 norm on R matters. The same contraction then gives a unique small x(theta, h), which depends continuously on h in C^2(R), and smoothly on theta if h is C^infinity.

**Levels of the basic objects.** Let h be real with |h - 1|_0^(2) <= r, and H = R_{pi/2} + chi with chi real, |chi'|_0 <= r. By Lemma 5.1, Lambda_h, c_h and Psi_h have level 1, and Psi_h - R_{pi/3} has derivative O(r) on S^1. For q in S^2 the map
theta -> q - pi/3 - (Psi_h(theta) - theta - pi/3) is a contraction of S^1 into itself. So Psi_h^{-1} maps S^2 into S^1. It has level 2, and its derivative is 1 + O(r) there. Hence g = Psi_h R_{2 pi/3} Psi_h^{-1}, gamma, their inverses, c^ and rho have level 2, and
the derivatives of g, gamma and their inverses are 1 + O(r) on S^2. In the same way H^{-1} has level 1. We take r so small that

    Psi_h, Psi_h^{-1}, g^{+-1}, gamma^{+-1}, H, H^{-1} are near translations of levels 1, 2, 2, 2, 0, 1, and |rho - 1| <= 1/2 .        (5.1)

**Lemma 5.2 (dependence on h).** Let h be as above. Let delta, zeta be real holomorphic 2 pi-periodic functions on S_s, |delta|_0^(2) <= r s/8. Let F_h be Lambda_h, c_h or Psi_h - R_{pi/3} with l = 1, or one of Psi_h^{-1} - R_{-pi/3}, c^_h, rho_h, gamma_h - R_{5 pi/3} with l = 2. Then

    |D F_h[delta]|_l <= C s^{-1} |delta|_0^(2),                                                          (5.2)
    |F_{h+delta} - F_h|_l <= C s^{-1} |delta|_0^(2),  |F_{h+delta} - F_h - D F_h[delta]|_l <= C s^{-2} (|delta|_0^(2))^2,   (5.3)
    |D F_{h+delta}[zeta] - D F_h[zeta]|_l <= C s^{-2} |delta|_0^(2) |zeta|_0^(2) .                         (5.4)

Let also H be as above and let chi~ have level 4, |chi~|_4 <= tau s/16. Then

    | gamma_{h+delta} o (H + chi~) - gamma_h o H - D gamma_h[delta] o H - (gamma_h' o H) chi~ |_4 <= C s^{-2} (|delta|_0^(2) + |chi~|_4)^2 .   (5.5)

*Proof.* Let z be complex with |z| |delta|_0^(2) <= r s. Lemma 5.1 applies to h + z delta with h_0 = h and k = z delta. So Lambda, c and Psi for h + z delta are holomorphic in z and bounded by C on S^1. Write Psi_{h+z delta} = R_{pi/3} + u_0 + u_1, where u_0 belongs to h and |u_1|_1 <= C r s <= tau s/2 for r small.
Also |(u_0 + u_1)'|_1 <= C r <= 1/2. For q in S^2 and theta in S^1, |Im(q - u_0(theta) - u_1(theta))| <= (1 - 2 tau)s + (tau/2)s + (tau/2)s = (1 - tau)s. So theta -> q - pi/3 - u_0 - u_1 is a contraction of the closure of S^1 (first on slightly smaller closed strips, then in the limit), and Psi_{h+z delta}^{-1} is defined on S^2 with values in S^1,
holomorphic in z. Then c^, g = Psi R_{2 pi/3} Psi^{-1}, gamma and rho are defined on S^2, holomorphic in z and, up to the translations, bounded by C.

If F(z) is holomorphic with |F| <= M in |z| < R and R >= 2, then |F'(0)| <= M/R, |F(1) - F(0)| <= 2M/R and |F(1) - F(0) - F'(0)| <= sum_{j >= 2} M R^{-j} <= 2M/R^2. With R = r s/|delta|_0^(2) >= 8 this gives (5.2) and (5.3). (If delta = 0 there is nothing to prove. In (5.2) the size of delta does not matter, by linearity.)
For (5.4) use h + z_1 delta + z_2 zeta with |z_1| < R_1 = r s/(2|delta|_0^(2)) and |z_2| < R_2 = r s/(2|zeta|_0^(2)). The derivative in z_2 at z_2 = 0 is holomorphic in z_1 and bounded by M/R_2. As R_1 >= 4, its change from z_1 = 0 to z_1 = 1 is at most 2M/(R_1 R_2).

For (5.5) let R = min(r s/|delta|_0^(2), tau s/(2|chi~|_4)) >= 8 and |z| < R. For t in S^4, H(t) lies in S^3, and H(t) + z chi~(t) lies in S^2 since |z chi~| <= tau s/2. So D(z) = gamma_{h + z delta}(H + z chi~) - (H + z chi~) - 5 pi/3 is holomorphic in z and |D| <= C. The subtracted term is affine in z, so it does not change the second order
Taylor remainder at z = 0. By the chain rule the derivative of gamma_{h+z delta}(H + z chi~) at z = 0 is D gamma_h[delta] o H + (gamma_h' o H) chi~. The remainder at z = 1 is at most 2C/R^2. QED

## 6. The Newton step

From now on eps in (0, 1), 0 < s <= 1, kappa = eps^3, and omega is a real number that satisfies the hypothesis of (R3). So each use of (R3) costs the factor C eps^{-3} s^{-3} and one level.

**States.** A state on S_s is a triple (h, H, zeta) of real holomorphic data on S_s: h admissible, H = R_{pi/2} + chi with chi odd and 2 pi/|m|-periodic, zeta a tangent direction. Put

    E_1 = Lambda_h - <Lambda_h>,   E_2 = gamma_h o H - H o R_omega,   E_3 = D Lambda_h[zeta] - <D Lambda_h[zeta]> .

By Section 5 they have the levels 1, 3 and 1 (Lemma 2.1 for E_3). Let e be a bound for |E_1|_3, |E_2|_3, |E_3|_3. To a state belong further:

* b = log(rho_h o H), of level 3 and bounded by 1. By H(-t) = J H(t) and Lemma 2.3, b is odd. So <b> = 0 **exactly**, also when E_2 is not 0.
* B, the solution of B - B o R_omega = b o R_omega with <B> = 0, of level 4, given by (R3).
* the number T = < (D gamma_h[zeta] o H)/(H' o R_omega) >, a mean over the real axis.

Fix K >= 1. The pair (h, H) satisfies the **weak bounds** if

    |h - 1|_0^(2) <= r,   |chi|_0 <= 1,   |chi'|_0 <= r,   |B|_4 <= K + 1 .                                   (6.1)

The state is **good** if

    |h - 1|_0^(2) <= r/2,   |chi|_0 <= 1/2,   |chi'|_0 <= r/2,   |B|_4 <= K,   |zeta|_0^(2) <= K,   |T| >= eps .   (6.2)

**Lemma 6.1 (approximate right inverse).** Let (h, H) satisfy the weak bounds and |E_2|_3 <= tau s/2. Let f be real, even, with periods 2 pi/3 and 2 pi/|m|, of level 3. There are a tangent direction eta = A_{h,H}[f], a constant a' and a function Y with

    D Lambda_h[eta] = f + a' + Y,   |eta|_8^(2) <= C eps^{-3} s^{-5} |f|_3,   |Y|_12 <= C eps^{-3} s^{-4} |E_2|_3 |f|_3 .

*Proof.* *Construction.* F = (1/3) f o Psi_h^{-1} has level 4 (Psi_h^{-1} maps S^4 into S^3), and F o H has level 5. Both are bounded by |f|_3. Let a be the real number with <e^{-B}(F o H + a)> = 0. B is real on R, so e^{-B} > 0 there and |a| <= |f|_3. The function e^{-B}(F o H + a) has level 5 and the bound 2 e^{K+1}|f|_3.
Let Q solve Q - Q o R_omega = e^{-B}(F o H + a), <Q> = 0. By (R3) Q has level 6 and |Q|_6 <= C eps^{-3} s^{-3} |f|_3. Put P = e^B Q, of level 6 with the same kind of bound. The equation for B says B(t) = (b + B)(t + omega), so e^{B(t)} = rho_h(H(t + omega)) e^{B(t + omega)} and

    P(t) - (rho_h(H) P)(t + omega) = e^{B(t)} [Q(t) - Q(t + omega)] = F(H(t)) + a .            (6.3)

Put p = P o H^{-1}. It has level 7 and |p|_7 <= C eps^{-3} s^{-3} |f|_3. The function eta_1 = p/c^ - (p/c^) o sigma has level 7 with the same kind of bound, since c^ has level 2 and is close to sqrt3. Let eta = (eta_1 + eta_1 o I)/2. By (R1), |eta|_8^(2) <= C s^{-2} |eta_1|_7 <= C eps^{-3} s^{-5} |f|_3.

*Class.* All objects commute with R_{2 pi/m}, as the solutions in (R3) are unique. So eta_1 has period 2 pi/|m|. eta is even, and eta o sigma = -eta because eta_1 has this property and I sigma = sigma^{-1} I. So eta is a tangent direction.

*Error.* Define X = p - (rho p) o gamma_h - F - a. For q = H(t) we have gamma_h(q) = H(t + omega) + E_2(t), and (6.3) gives

    X(H(t)) = (rho p)(H(t + omega)) - (rho p)(H(t + omega) + E_2(t)) .

Let t be in S^10. Then H(t + omega) is in S^9, and the segment to H(t + omega) + E_2(t) stays in S^8. There |(rho p)'|_8 <= C s^{-1} |rho p|_7 <= C eps^{-3} s^{-4} |f|_3. So |X o H|_10 <= C eps^{-3} s^{-4} |E_2|_3 |f|_3. As H^{-1} maps S^11 into S^10 and Psi_h maps S^12 into S^11, X o Psi_h has the same bound on S^12.
By (2.1) and since f has period 2 pi/3,

    D Lambda_h[eta_1](theta) = sum_i (F + a + X)(Psi_h(theta_i)) = f(theta) + 3a + Y_1(theta),   Y_1(theta) = sum_i X(Psi_h(theta_i)) .

By symmetry (b) and since h is even, D Lambda_h[eta_1 o I](theta) = D Lambda_h[eta_1](-theta). As f is even, the claim holds with a' = 3a and Y(theta) = (Y_1(theta) + Y_1(-theta))/2. QED

**Proposition 6.2 (Newton step).** There are C >= 1 and c > 0, which depend only on n and K, with the following property. Let (h, H, zeta) be a good state on S_s with

    e <= c (eps s)^22 .                                                                        (6.4)

Then there is a triple (h+, H+, zeta+) of the same type on S^22, which contains S_{s/2}, with the functions E_j+, B+ and the number T+ belonging to it, such that on S^26, which also contains S_{s/2},

    |E_1+|, |E_2+|, |E_3+| <= C (eps s)^{-22} e^2,                                              (6.5)
    |h+ - h|^(2), |H+ - H|, |H+' - H'|, |zeta+ - zeta|^(2), |B+ - B|, |T+ - T| <= C (eps s)^{-14} e .     (6.6)

*Proof.* We write the exponents of eps and s separately. By (6.4) every quantity of the form C eps^{-i} s^{-j} e with i, j <= 21 is at most C c eps s. So with c small it is as small as we like in comparison with eps s, r s and tau s. This is what allows us to use Lemmas 5.2 and 6.1 below, and it will not be repeated.

**Step 1, correction of h.** Let delta_1 = A_{h,H}[-E_1]. E_1 is even with periods 2 pi/3 and 2 pi/|m|. By Lemma 6.1,

    |delta_1|_8^(2) <= C eps^{-3} s^{-5} e,   D Lambda_h[delta_1] = -E_1 + const + Y,   |Y|_12 <= C eps^{-3} s^{-4} e^2 .

By (5.2) with base strip S^8, |D gamma_h[delta_1]|_10 <= C eps^{-3} s^{-6} e. On R, H' >= 1/2. Put delta = delta_1 + a zeta with

    a = -(1/T) < (E_2 + D gamma_h[delta_1] o H)/(H' o R_omega) >,   |a| <= C eps^{-4} s^{-6} e,   |delta|_8^(2) <= C eps^{-4} s^{-6} e .     (6.7)

Let h+ = h + delta. It is admissible, of level 8. By (5.3) with base strip S^8, on S^12

    Lambda_{h+} = Lambda_h + D Lambda_h[delta_1] + a D Lambda_h[zeta] + (remainder) = const + Y + a E_3 + (remainder),   |remainder| <= C s^{-2} (eps^{-4} s^{-6} e)^2 .

|a E_3|_3 <= C eps^{-4} s^{-6} e^2. So |E_1+|_12 <= C eps^{-8} s^{-14} e^2.

**Step 2, correction of H.** Let G = D gamma_h[delta] and R = (E_2 + G o H)/(H' o R_omega). By (6.7) and (5.2), |G|_10 <= C eps^{-4} s^{-7} e, so |R|_11 <= C eps^{-4} s^{-7} e. By the choice of a and linearity, <R> = 0. Let xi^ solve xi^ - xi^ o R_omega = -R, <xi^> = 0, and let xi(t) = (xi^(t) - xi^(-t))/2. By (R3)

    |xi|_12 <= C eps^{-7} s^{-10} e,    xi(t) - xi(t + omega) = -(R(t) + R(-t - omega))/2 .          (6.8)

The second formula follows from the equation for xi^ at t and at -t - omega.

*Claim.* |R(-t - omega) - R(t)| <= C eps^{-4} s^{-9} e^2 for t in S^13.

*Part A, the term with E_2.* By H(-t - omega) = J H(t + omega), H(-t) = J H(t) and J gamma_h J = gamma_h^{-1},

    E_2(-t - omega) = J gamma_h^{-1}(H(t + omega)) - J H(t) = H(t) - gamma_h^{-1}( gamma_h(H(t)) - E_2(t) ) .

For t in S^5 the points gamma_h(H(t)) and H(t + omega) lie in S^3. On S^3 the second derivative of gamma_h^{-1} is at most C s^{-2}. So E_2(-t - omega) = E_2(t)/gamma_h'(H(t)) + O(s^{-2} e^2) on S^5. Differentiating the definition of E_2,

    (gamma_h' o H) H' = H' o R_omega + E_2',   |E_2'|_4 <= C s^{-1} e .                                (6.9)

So 1/gamma_h'(H(t)) = H'(t)/H'(t + omega) + O(s^{-1} e). H' is even because chi is odd. Division by H'(-t) = H'(t) gives E_2(-t - omega)/H'(-t) = E_2(t)/H'(t + omega) + O(s^{-2} e^2) on S^5.

*Part B, the term with G.* For real z near 0, h + z delta is even, so J gamma_{h+z delta} J gamma_{h + z delta} = id. The derivative at z = 0 is, since J' = -1,

    G(J gamma_h(q)) = gamma_h'(J gamma_h(q)) G(q) .

Take q = H(t), t in S^13. Then J gamma_h(H(t)) = J(H(t + omega) + E_2(t)) = q* - E_2(t) with q* = H(-t - omega) in S^12, and the segment from q* to q* - E_2(t) lies in S^11. There |G'|_11 <= C eps^{-4} s^{-8} e and |gamma_h''| <= C s^{-2}. Therefore

    G(q*) = gamma_h'(q*) G(H(t)) + O(eps^{-4} s^{-8} e^2) + O(s^{-2} e  eps^{-4} s^{-7} e) .

By (6.9) at -t - omega, gamma_h'(q*) = H'(-t)/H'(-t - omega) + O(s^{-1} e) = H'(t)/H'(t + omega) + O(s^{-1} e). Division by H'(-t) = H'(t) gives G(q*)/H'(-t) = G(H(t))/H'(t + omega) + O(eps^{-4} s^{-9} e^2). Parts A and B prove the claim.

So xi - xi o R_omega = -R + O(eps^{-4} s^{-9} e^2) on S^13. Put chi~ = H' xi and H+ = H + chi~. chi~ is odd, real, 2 pi/|m|-periodic, and

    |chi~|_12 <= C eps^{-7} s^{-10} e,   |chi~'|_13 <= C eps^{-7} s^{-11} e .                              (6.10)

By (6.9), (gamma_h' o H) H' xi - (H' xi) o R_omega = (H' o R_omega)(xi - xi o R_omega) + E_2' xi. By (5.5) with base strip S^12, on S^16

    E_2+ = gamma_{h+} o H+ - H+ o R_omega = E_2 + G o H + (gamma_h' o H) chi~ - chi~ o R_omega + (remainder)
         = E_2 + G o H + (H' o R_omega)(xi - xi o R_omega) + E_2' xi + (remainder)
         = O(eps^{-4} s^{-9} e^2) + O(s^{-1} e  eps^{-7} s^{-10} e) + O( s^{-2} (eps^{-4} s^{-6} e + eps^{-7} s^{-10} e)^2 ) .

So |E_2+|_16 <= C eps^{-14} s^{-22} e^2.

**Step 3, the new B.** For t in S^13, H(t) is in S^12 and H+(t) is in S^11. By (5.3) with base strip S^8, |rho_{h+} - rho_h|_10 <= C s^{-1} eps^{-4} s^{-6} e, and |rho_{h+}'|_11 <= C s^{-1}. So b+ = log(rho_{h+} o H+) satisfies |b+ - b|_13 <= C s^{-1}(eps^{-4} s^{-6} + eps^{-7} s^{-10}) e <= C eps^{-7} s^{-11} e. B+ - B solves the equation in (R3) with
right side (b+ - b) o R_omega, which has mean 0. So

    |B+ - B|_14 <= C eps^{-10} s^{-14} e .                                                          (6.11)

**Step 4, correction of zeta.** Use the base strip S^14, that is s_1 = (1 - 14 tau)s. By (6.7), (6.10), (6.11) and (6.4), (h+, H+) satisfies the weak bounds there. (Level 4 with respect to s_1 has width (1 - 18 tau + 56 tau^2)s <= (1 - 15 tau)s, so it is covered by (6.11).) Level 3 with respect to s_1 has width (1 - 17 tau + 42 tau^2)s <= (1 - 16 tau)s,
so it is contained in S^16, where E_2+ is bounded. Let f = D Lambda_{h+}[zeta] - < . >. It is even with periods 2 pi/3 and 2 pi/|m|. By (5.4), |f| <= 2|E_3| + C s^{-2} eps^{-4} s^{-6} e <= C eps^{-4} s^{-8} e at level 3 with respect to s_1. Put zeta+ = zeta + A_{h+,H+}[-f]. By Lemma 6.1

    |zeta+ - zeta|_22^(2) <= C eps^{-3} s^{-5} eps^{-4} s^{-8} e = C eps^{-7} s^{-13} e,
    |E_3+|_26 <= C eps^{-3} s^{-4} (eps^{-14} s^{-22} e^2)(eps^{-4} s^{-8} e) = C eps^{-21} s^{-34} e^3 <= C c eps s^{-12} e^2 ,

where the last step uses (6.4).

**Step 5, the change of T.** T is a mean over R. By (5.4) and (5.2), the change of h alters D gamma_h[zeta] by at most C s^{-2} eps^{-4} s^{-6} e, and the change of zeta alters D gamma_{h+}[zeta] by at most C s^{-1} eps^{-7} s^{-13} e. D gamma_h[zeta] is bounded by C s^{-1} and its derivative by C s^{-2}, so the change of H contributes at most C s^{-2} eps^{-7} s^{-10} e and the change of H' at most C s^{-1} eps^{-7} s^{-11} e.
Together |T+ - T| <= C eps^{-7} s^{-14} e.

**Conclusion.** All levels used are at most 26, and 1 - 26 tau = 0.74 > 1/2. The largest exponents are 22 for the errors and 14 for the changes. Since eps, s <= 1, (6.5) and (6.6) follow. QED

The exponents and levels of this proof are also recomputed by a small program from the rules (R1) to (R3) and Lemma 5.2 (claim 6 of the checker). That is a check of the bookkeeping only.

## 7. Convergence

Let nu = 22 and N = 27, so N is odd and N >= nu + 4. The exponent nu was found before K was chosen, and it does not depend on K. Since N is fixed now, constants that depend on N depend only on n.

**Initial state.** Take h_eps, H_eps, omega(eps) from Propositions 4.1 and 4.2 with N = 27, and zeta_eps = d h_eps/d eps, for real eps > 0. For small eps they define a triple as in Section 6 on S_1, with omega = omega(eps).

* *Errors.* E_1(eps, theta) = Lambda_{h_eps} - < . > is holomorphic in eps near 0, uniformly bounded for theta in S_{3/2}, and vanishes to order N + 2. As D Lambda_{h_eps}[zeta_eps] = d Lambda_{h_eps}/d eps, we have E_3 = d E_1/d eps, which vanishes to order N + 1. E_2 vanishes to order N + 1. So |E_1|, |E_2|, |E_3| <= C eps^N on S_1.
* *Twist.* Differentiate gamma_{h_eps} o H_eps - H_eps o R_{omega(eps)} = E_2 in eps, write dH_eps/d eps = H' xi, and use gamma'(H) H' = H' o R_omega + E_2'. After division by H' o R_omega,

      (D gamma_h[zeta] o H)/(H' o R_omega) = omega'(eps) + xi o R_omega - xi + O(eps^N) .

  The mean is T = omega'(eps) + O(eps^N) = 2 a_2 eps + O(eps^2). Since |a_2| >= 20 sqrt3, |T| >= 2 eps for small eps.
* *Diophantine condition.* We take eps in E_0 = {eps in (0, e_0) : |k alpha(eps) - l| >= eps^3 k^{-2} for all integers k >= 1 and l}, alpha = omega(eps)/(2 pi). Then
  |1 - e^{ik omega}| = 2|sin(pi k alpha)| >= 4 eps^3 k^{-2}, so (R3) holds with kappa = eps^3.
* *Bound for B.* b_eps = log(rho o H_eps) is holomorphic in eps, b_0 = 0, and its first order coefficient is linear in h_1, so by translation covariance it has only the modes +-m, which are not in 6Z. So on S_{3/2} the Fourier coefficients satisfy
  |b_k| <= C eps e^{-3|k|/2} for all k, and |b_k| <= C eps^2 e^{-3|k|/2} for k in 6Z. Write omega = 5 pi/3 + w. For small eps, eps^2 <= |w| <= C eps^2.
  If |k w| <= 1/2 and k is not in 6Z, then k omega has distance >= pi/3 - 1/2 > 1/2 from 2 pi Z, so |1 - e^{ik omega}| >= 2 sin(1/4) > 0.4.
  If 0 < |k w| <= 1/2 and k in 6Z, then |1 - e^{ik omega}| = 2|sin(kw/2)| >= |k w|/2 >= eps^2/2. If |k w| > 1/2, then |k| >= c/eps^2 and |1 - e^{ik omega}| >= 4 eps^3 k^{-2}. The sum over the three groups on S_1 is bounded by
  C + C + C eps^{-2} sum_{|k| >= c/eps^2} k^2 e^{-|k|/2} <= C. So |B| <= C on S_1.

Hence there is K, depending only on n, such that for small eps in E_0 the initial state satisfies on S_1

    |h - 1|^(2) <= r/4,  |chi| <= 1/4,  |chi'| <= r/4,  |B| <= K/2,  |zeta|^(2) <= K/2,  |T| >= 2 eps .        (7.1)

With this K, fix C and c of Proposition 6.2.

**The set E_0.** alpha(eps) = 5/6 + (a_2/2 pi) eps^2 + O(eps^3), and |alpha'(eps)| is between c eps and C eps. Let D be small and let Q in (D, 2D) be an interval. Suppose eps in Q violates the condition with (k, l). Then |alpha - l/k| < 8 D^3 k^{-3}. If l/k = 5/6 this
contradicts |alpha - 5/6| >= c D^2. Otherwise |l/k - 5/6| >= 1/(6k), and |alpha - 5/6| <= C D^2, so k >= c/D^2. For given k at most C k D|Q| + 2 values of l occur, and each excludes a set of eps of measure at most C D^3 k^{-3}/D. So the excluded measure in Q is at most

    sum_{k >= c/D^2} C (k D|Q| + 2) D^2 k^{-3} <= C (D^5 |Q| + D^6).

For Q = (D, 2D) this is o(D). So E_0 has density 1 at 0. For |Q| >= D^3/2 it is less than |Q| if D is small. So E_0 meets every interval [eps, eps + eps^3] with small eps > 0.
(Such an interval contains an interval Q of the above kind with D = 2 eps/3 and |Q| = eps^3 >= D^3.)

**Iteration.** Fix eps in E_0, small. Let s_j = 2^{-j}, j >= 0. Apply Proposition 6.2 again and again, with s = s_j in step j. This gives states (h_j, H_j, zeta_j) on S_{s_j} with errors e_j and e_0 <= C eps^N, as long as the states are good and (6.4) holds. Put

    f_j = C 2^nu (eps s_j)^{-nu} e_j = C eps^{-nu} 2^{nu(j+1)} e_j .

By (6.5),

    f_{j+1} = C eps^{-nu} 2^{nu(j+2)} e_{j+1} <= C eps^{-nu} 2^{nu(j+2)} C eps^{-nu} 2^{nu j} e_j^2 = (C eps^{-nu} 2^{nu(j+1)} e_j)^2 = f_j^2 .

As f_0 = C 2^nu eps^{-nu} e_0 <= C' eps^{N-nu} = C' eps^5 <= eps^3 for small eps, induction gives

    f_j <= (eps^3)^{2^j},   e_j <= (eps s_j)^nu f_j/C,   sum_j f_j <= 2 eps^3 .

So (6.4) holds in every step if eps is small. By (6.6) every quantity in (6.2) changes in step j by at most C (eps s_j)^{-14} e_j <= f_j. The total change is at most 2 eps^3. This is smaller than the margins between (7.1) and (6.2), which are r/4, 1/4, K/2 and eps. So all states are good, and the iteration never stops.

**Limit.** On S_{s_{j+1}}, |h_{j+1} - h_j| <= f_j. By Cauchy's estimate on the real axis, the derivative of order l of h_{j+1} - h_j is at most l! 2^{(j+1)l} (eps^3)^{2^j}. The sum over j converges and is at most C_l eps^3. So h_j converges in C^infinity(R) to a
function h_* that is real, even, 2 pi/n-periodic, satisfies (W), and |h_* - h_eps|_{C^l} <= C_l eps^3 for every l. The critical value Lambda_h depends continuously on h in C^2(R), and |Lambda_{h_j} - <Lambda_{h_j}>| <= e_j -> 0. Hence

    Lambda_{h_*} is constant.

## 8. End of the proof of Theorem 1

Take E = E_0 intersected with (0, e_*) for a small e_*, and call the limit h_eps (it replaces the polynomial of Proposition 4.1). Then h_eps = 1 + eps cos(nq) + O(eps^3) in every C^l, because the polynomial has no term in eps^2.
(1) h_eps + h_eps'' = 1 + O(eps) > 0, so the boundary is a smooth curve of positive curvature. (2) holds by (W). (4) follows from Lemma 1.2. (3) The support function of a disk has only the Fourier modes 0 and +-1. The coefficient of cos(nq) in h_eps is eps + O(eps^3), which is not 0, and n >= 5. QED

**Remarks.**
1. The parameter eps is restricted to a Cantor-like set because the rotation number of gamma has to be Diophantine. Nothing is claimed for the other eps.
2. The strips shrink to zero. In this scheme they have to, because sigma, g and the rotation in the t coordinate do not preserve common complex strips. So the construction gives C^infinity but not analyticity. Whether an analytic example exists is left open.
3. The tables have n-fold symmetry and a circle of 3-periodic orbits, with n coprime to 3. This agrees with arXiv 2106.06956, Theorem 1 (a k-fold symmetric table with a circle of k-periodic orbits is a disk).

## 9. Relation to published and announced statements

**9.1. What holds without Theorem 1.** The following facts use only Sections 1 to 4.

* The second order condition for the 1/3 circle, for tables 1 + eps u + O(eps^3) of constant width, is |v'| = const. It does not force u to be trivial. By Proposition 4.1 there are, for every order N, non-circular tables of exactly constant width, polynomial in eps, whose
  function Lambda_h is constant up to O(eps^{N+2}). So no argument that uses finitely many orders in eps can prove rigidity along deformations of the disk.
* V. Kaloshin and C. E. Koudjinan, arXiv 2107.03499, Lemma 11, states: if f is analytic on the circle and sum_k f_k conj(f_{k-j}) = 0 for all j != 0, then f is constant. This is false for f(x) = e^{ix}, since the hypothesis says exactly that |f|^2 is constant. The proof of Theorem 9 there uses the lemma with f_k = k p_{1,6k+1}, where p_1 is the first order
  term of the support function. For p_1 = cos 5t only f_{-1} is nonzero, so the hypothesis holds and the conclusion fails.
* J. Zhang, arXiv 1711.10541, uses in the proof of Corollary 2.7 the relation (31): n_{6p+1} n_{6q-1} = 0 for all p, q, for an even trigonometric polynomial n(t) with n(0) = n'(0) = 0 and mean 0. In terms of the support function, Lemma 3.1 gives the second order term

      -sqrt3 sum_{k = 1 mod 6, l = -1 mod 6} (k - 1)(l + 1) u_k u_l e^{i(k+l) q_0} .             (9.1)

  The factors k - 1 and l + 1 vanish at the modes +-1, as they must, because these modes are translations. So (31) does not follow for k = 1 or l = -1. The function n = cos 5t - cos t satisfies the normalisations up to a scaling of eps, it violates (31) (n_1 n_5 = -1/4), and it passes the second order test, since it differs from cos 5t by a translation.

The rest of this section depends on Theorem 1.

**9.2. A public announcement of the opposite.** The abstract of a seminar talk by E. Koudjinan (joint work with V. Kaloshin and K. Zhang, ISTA, 23 May 2022, https://ista.ac.at/en/news-events/event/?eid=3784) says: "There are no nearly circular domains with two coexisting rational caustics of period two and three." The same sentence is in the abstract
of a talk in Heidelberg in December 2021 (https://www.mathi.uni-heidelberg.de/~geometry-seminar/SSlist.html). **This contradicts Theorem 1.** The tables of Theorem 1 are nearly circular, in every C^l norm, and have both families. Both statements cannot be true. We found no paper with a proof of the announcement, so we cannot compare arguments. The paper arXiv 2503.07488 of 2025, with
Koudjinan as an author, lists the pair 1/2 and 1/q in its Section 6.1 as a problem to study. Note that by 9.1 a proof of the announcement could not rest on finitely many orders in eps.
Two of the three authors of the announcement wrote arXiv 2107.03499, whose Lemma 11 is false. The second order condition (21) of that paper, sum_k k(k - j) p_{1,6k+1} p_{1,6(j-k)-1} = 0 for all j != 0, is already satisfied by p_1 = cos 5t, because the only nonzero term has k = -1 and j = 0. We do not know whether the announcement used that lemma.

**9.3. The local conjecture.** arXiv 2107.03499 states as Conjecture 3 (attributed there to S. Tabachnikov) that in a small C^l neighbourhood of the circle, l = 2, ..., infinity, w, there is no other domain of constant width that preserves the 1/3 caustic. Theorem 1 disproves this for every l = 2, 3, ..., infinity. The analytic case l = w is not decided here.

**9.4. Theorem 9 of arXiv 2107.03499.** It says that a deformation p_eps = 1 + eps p_1 + O(eps^2) with p_1 analytic, all of whose members with eps in [0, eps_0) have a 1/2 and a 1/(2l+1) caustic, consists of disks. The published proof is incomplete, because it uses the false Lemma 11 (see 9.1). Whether the statement is true depends on what "deformation" means.
If Theorem 1 holds and families that are discontinuous in eps are allowed, then the statement fails for l = 1. For eps in (0, e_*/2) choose e(eps) in E with eps <= e(eps) <= eps + eps^3 and put p_eps = h_{e(eps)}, p_0 = 1. Then p_eps = 1 + eps cos(nq) + O(eps^3), and every member with eps > 0 has both caustics and is not a disk. This family is not continuous in eps.
The word "deformation" suggests a continuous family, although the definition of the class in that paper does not mention continuity. For continuous or smooth families we do not decide the statement.

**9.5. Corollary 2.7 of arXiv 1711.10541.** It says that a normalised even trigonometric polynomial n cannot be the first order term of a deformation r = 1 + eps n + eps^2 m + O(eps^3) that has 1/2 and 1/3 caustics for small eps. The translated tables h_eps - eps cos q, eps in E, have both caustics and the first order term cos 5t - cos t. The hypotheses in that paper also ask for smooth
dependence on the deformation parameter. We only have the parameters in E, so our family is not literally a member of the class considered there.

**9.6. Tables with one circle of 3-periodic orbits.** N. Innami, Convex curves whose points are vertices of billiard triangles, Kodai Math. J. 11 (1988), 17-24, constructs C^infinity convex curves other than ellipses all points of which are vertices of billiard triangles. In his examples all these triangles are isosceles, and they are equilateral along a subarc. He mentions curves of constant width
as the analogous case of period two, but he does not claim that his examples have constant width. So that paper gives one of the two properties and not both. There is no conflict with Theorem 1 and no overlap with it.
