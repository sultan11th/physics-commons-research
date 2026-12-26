# Nonelliptic billiard tables with a 1/2 caustic and a p/q caustic

## 0. Statement

**Theorem 1.** Let p/q be any reduced fraction in (0, 1/2), and put mu = pi p/q. Let n >= 3 be odd, coprime to q, and suppose

    (N)   tan(l mu) is not equal to l tan(mu), for every odd multiple l of n with l = +-n mod q.

There are e_* > 0 and a set E in (0, e_*), of positive measure and with density 1 at 0, such that for every eps in E there is an even,
2 pi/n-periodic function h_eps in C^infinity(R) with

    h_eps(t) = 1 + eps cos(nt) + O(eps^3)        (in every C^r norm, with constants that depend on r, n and p/q)

for which the plane domain Omega_eps with support function h_eps

1. has a C^infinity boundary with positive curvature, so it is strictly convex,
2. is not an ellipse (and not a disk),
3. has a 1/2 caustic: Omega_eps has constant width 2, every chord normal to the boundary is a 2-periodic orbit, and the caustic is the envelope of these chords. It lies inside the table and has exactly n cusps,
4. has a p/q caustic: a C^infinity strictly convex closed curve C_eps strictly inside the table, such that every chord tangent to C_eps stays tangent to C_eps after every reflection,
   and every trajectory tangent to C_eps closes after exactly q reflections, having wound p times around.

**Lemma 0.1.** (N) holds whenever n tan(mu) > |tan(n mu)|. In particular it holds for every odd n >= 3 with n = +-1 mod q. So for every p/q in (0, 1/2) there are infinitely many admissible n.

*Proof.* If l = +-n mod q then l mu = +-n mu mod pi, so |tan(l mu)| = |tan(n mu)|. (These numbers are finite. If cos(l mu) = 0 then 2 l p/q is an odd integer, so q divides 2l, so q divides 2, as l is coprime to q. But q >= 3.)
An odd multiple l of n has |l| >= n. So |l tan(mu)| >= n tan(mu) > |tan(n mu)| = |tan(l mu)|. If n = +-1 mod q, then |tan(n mu)| = tan(mu) < n tan(mu). The numbers n = 1 + 2qj are odd and = 1 mod q. QED

Examples: n = 5 for p/q = 1/3, n = 3 for 1/4, n = 9 for 1/5 and 2/5, n = 5 for 1/6. A theorem of Cyr, as quoted in arXiv 2503.07488, Example 4, says that tan(l mu) = l tan(mu) has no solution with p/q in (0, 1/2) rational and l an integer other than -1, 0, 1.
With it (N) holds for every n in the theorem. We do not need this.

**Answer to the question.** Are there tables other than ellipses with rational caustics of two different rotation numbers? **Yes.** The rotation number 1/2 can be combined with every other rational rotation number in (0, 1/2).
The tables converge to the unit disk in C^infinity as eps -> 0. The theorem gives C^infinity tables. It does not claim analytic ones.
A public seminar abstract of 2022 announces the opposite for the pair 1/2 and 1/3 near the disk, without a published proof that we could find. Section 10.2 states this conflict.

**Relation to our other solution.** For p/q = 1/3 the existence of tables of constant width with an invariant circle of 3-periodic points is our own solution of problem PC-8380, posted at the same time. The convergence proof (Sections 5 to 7) is the same scheme. New here are
the extension from 1/3 to every p/q in (0, 1/2), with closed formulas for the second order term and the twist (Sections 3 and 4), and the statements on the caustics as curves (Section 8). This text is self-contained.

**Conventions.** The letters p and q are used only in Sections 0, 9 and 10 for the rotation number. In Sections 1 to 8 the rotation number is written P/Q, and q is an angle. So mu = pi P/Q, gcd(P, Q) = 1, Q >= 3, 0 < mu < pi/2. The integer n is as in Theorem 1.
R_a is the translation q -> q + a. S_s = {|Im q| < s}. |f|_s is the supremum of |f| on S_s, and |f|_s^(2) = max(|f|_s, |f'|_s, |f''|_s). "Real" functions are real on the real axis. <f> is the mean over a period. All circle maps are
used through lifts to R (or to strips) which commute with R_{2 pi}. Indices i of angles run over Z with phi_{i+Q} = phi_i + 2 pi P. A sum over i without limits is over i = 0, ..., Q-1. Further

    omega_0 = pi + 2 mu,    ord = the order of e^{i omega_0} in the unit circle.

**Lemma 0.2.** ord >= 3, and neither n nor 2n is a multiple of ord.

*Proof.* e^{i omega_0} = e^{2 pi i (Q + 2P)/(2Q)}. If n or 2n is a multiple of ord, then 2n is, so 2n(Q + 2P)/(2Q) = n + 2nP/Q is an integer. So Q divides 2nP, hence Q divides 2, which is false. If ord <= 2, then 2n is a multiple of ord. QED

**Plan.** Section 1 turns the existence of the two caustics into the statement "a function Lambda_h is constant". Section 2 gives an exact formula which reduces the linearised problem to one cohomological equation over one circle map gamma. Section 3 computes the second order at the disk. Section 4 constructs
formal solutions to all orders and shows that the rotation number of gamma moves with eps. Sections 5 to 7 contain a Newton scheme. Section 8 treats the caustics as curves and ends the proof.

## 1. Reduction to one scalar equation

Let h be a 2 pi-periodic C^2 function close to 1 in C^2. Let n_q = (cos q, sin q) and t_q = n_{q + pi/2} = (-sin q, cos q). The domain with support function h has the boundary point G(q) = h(q) n_q + h'(q) t_q with outer normal n_q, and radius of curvature h + h'' > 0. Its width in
direction q is h(q) + h(q + pi). We only use h with

    h(q) + h(q + pi) = 2 .                                                                   (W)

**Lines.** The oriented line with normal angle phi has direction t_phi. A trajectory which arrives along the line phi_0 at G(q) and leaves along the line phi_1 obeys the reflection law iff phi_0 + phi_1 = 2q (mod 2 pi), because the tangent direction at G(q) is q + pi/2.
Put q = (phi_0 + phi_1)/2, d = (phi_1 - phi_0)/2 and

    S(phi_0, phi_1) = 2 h(q) sin d .

Then S_1 = dS/dphi_0 = h'(q) sin d - h(q) cos d and S_2 = dS/dphi_1 = h'(q) sin d + h(q) cos d. The line with normal angle phi_1 = q + d through G(q) has support number G(q).n_{q+d} = h cos d + h' sin d = S_2. The line with normal angle phi_0 = q - d through G(q) has support
number h cos d - h' sin d = -S_1.

**Lemma 1.1.** Let phi_i be close to theta + 2 mu i, with phi_{i+Q} = phi_i + 2 pi P. Put L = sum_i S(phi_i, phi_{i+1}) and q_i = (phi_i + phi_{i+1})/2. If all G_i := dL/dphi_i vanish, then G(q_0), G(q_1), ... is a billiard trajectory. It closes after exactly Q reflections and winds P times around.

*Proof.* G_i = S_2(phi_{i-1}, phi_i) + S_1(phi_i, phi_{i+1}). It vanishes iff the line with normal angle phi_i through G(q_{i-1}) is the line with normal angle phi_i through G(q_i). So the chord from G(q_{i-1}) to G(q_i) lies on the line phi_i. For h = 1 the difference G(q_i) - G(q_{i-1}) is 2 sin(mu) t_{phi_i}. So for h near 1 the chord has the
direction +t_{phi_i}. At G(q_i) the lines phi_i and phi_{i+1} satisfy the reflection law, since 2 q_i = phi_i + phi_{i+1}. As q_{i+Q} = q_i + 2 pi P, the trajectory closes after Q reflections and winds P times. The numbers q_0, ..., q_{Q-1} are close to theta + mu + 2 pi P i/Q. These are Q different points mod 2 pi, so it does not close earlier. QED

**The function Lambda.** For theta in R put phi_i = theta + 2 mu i + x_i with x_{i+Q} = x_i and x in V = {sum_i x_i = 0}. For h = 1 the function L is sum_i 2 sin(mu + (x_{i+1} - x_i)/2), and

    L = 2 Q sin(mu) - (sin(mu)/4) sum_i (x_{i+1} - x_i)^2 + O(|x|^3).                          (1.1)

The quadratic form is negative definite on V, because x_{i+1} = x_i for all i and sum x_i = 0 force x = 0. So for h close to 1 in C^2 there is a unique critical point x = x(theta, h) of L on V near 0 (Lemma 5.1 gives the details). Define

    Lambda_h(theta) = critical value,  Psi_h(theta) = q_0(theta),  c_h(theta) = 2 sin((phi_1 - phi_0)/2).

By uniqueness phi_i(theta + 2 mu) = phi_{i+1}(theta). Hence q_i(theta) = Psi_h(theta_i) and 2 sin d_i = c_h(theta_i) with theta_i = theta + 2 mu i. So Lambda_h has the periods 2 mu = 2 pi P/Q and 2 pi. As gcd(P, Q) = 1, it has the period 2 pi/Q.

**Lemma 1.2.** If Lambda_h is constant, then for every theta the angles phi_i(theta) give a billiard trajectory as in Lemma 1.1. The states of these trajectories form a simple closed curve in the phase annulus, which is a graph over the boundary and is invariant under the billiard map. If h is C^infinity, the curve is C^infinity.

*Proof.* At the critical point all G_i are equal to one number G(theta), since the gradient is orthogonal to V. As sum_i dphi_i/dtheta = Q, dLambda_h/dtheta = Q G(theta). So G = 0 and Lemma 1.1 applies. The state at G(q_0) with the outgoing line phi_1 is the point (Psi_h(theta), phi_1(theta)). Psi_h is a diffeomorphism of the circle, because it is C^1-close to R_mu
(the estimate of dx/dtheta in Lemma 5.1 holds on the real axis for h close to 1 in C^2). So the curve is a graph. The billiard map sends the state with parameter theta to the state with parameter theta + 2 mu. So the curve is invariant. Smoothness follows from the implicit function theorem. QED

**Symmetries.** Let I(q) = -q and sigma = R_pi. By uniqueness of the critical point:

* (a) Lambda_{h o R_a}(theta) = Lambda_h(theta + a), Psi_{h o R_a} = R_a^{-1} Psi_h R_a.
* (b) Reflection. If (phi_i) belongs to h and theta, then phi~_i = -phi_{1-i} belongs to h o I and to theta~ = -theta - 2 mu, because phi~_i = -theta - 2 mu + 2 mu i - x_{1-i}. It has the same value of L. Further phi~_0 + phi~_1 = -(phi_0 + phi_1) and phi~_1 - phi~_0 = phi_1 - phi_0. So
  Lambda_{h o I}(theta) = Lambda_h(-theta - 2 mu) = Lambda_h(-theta). For even h, Psi_h(-theta - 2 mu) = -Psi_h(theta) and c_h(-theta - 2 mu) = c_h(theta).

We call a real function h **admissible** if it is even, 2 pi/n-periodic and satisfies (W). A function eta is a **tangent direction** if it is even, 2 pi/n-periodic and eta o sigma = -eta. For admissible h, Lambda_h is even and has the periods 2 pi/Q and 2 pi/n.

## 2. The linearised problem

For fixed h put c^ = c_h o Psi_h^{-1} (a function of q), and

    g = Psi_h R_{2 mu} Psi_h^{-1},   gamma = sigma o g,   rho = (c^ o sigma)/c^ .

g^Q = R_{2 pi P}, so g has order Q on the circle. q_{i+1} = g(q_i).

**Lemma 2.1 (envelope formula).** D Lambda_h[eta](theta) = sum_i c^(q_i) eta(q_i), q_i = Psi_h(theta_i).

*Proof.* Lambda_h = L(phi(theta, h), h). The derivative of phi in the direction eta lies in V, and the gradient of L is orthogonal to V there. Only the explicit derivative sum_i 2 eta(q_i) sin d_i remains. QED

**Lemma 2.2 (exact reduction to one map).** Let f be any 2 pi-periodic function and eta = f/c^ - (f/c^) o sigma. Then eta o sigma = -eta and

    D Lambda_h[eta](theta) = sum_i [ f - (rho f) o gamma ](q_i) .                     (2.1)

*Proof.* The first claim is clear. c^ eta = f - F with F = (c^/(c^ o sigma)) (f o sigma). Since g permutes q_0, ..., q_{Q-1} cyclically (mod 2 pi), sum_i F(q_i) = sum_i F(g(q_i)). And F o g = ((c^ o g)/(c^ o gamma)) (f o gamma), while
rho o gamma = (c^ o sigma o sigma o g)/(c^ o gamma) = (c^ o g)/(c^ o gamma). So F o g = (rho f) o gamma. QED

**Lemma 2.3 (reversibility).** Let h be even and J(q) = pi - q. Then J gamma J = gamma^{-1} and rho o J = 1/rho.

*Proof.* By symmetry (b), Psi_h(-theta - 2 mu) = -Psi_h(theta), that is, I Psi_h = Psi_h I R_{2 mu}, and so Psi_h^{-1} I = I R_{2 mu} Psi_h^{-1} (invert both sides and use (I R_{2 mu})^{-1} = R_{2 mu}^{-1} I = I R_{2 mu}). Therefore
I g I = I Psi_h R_{2 mu} I R_{2 mu} Psi_h^{-1} = I Psi_h I Psi_h^{-1}, using R_a I R_a = I. By the first relation I Psi_h I = Psi_h I R_{2 mu} I = Psi_h R_{2 mu}^{-1}. So I g I = Psi_h R_{2 mu}^{-1} Psi_h^{-1} = g^{-1}. Now J = sigma I = I sigma^{-1}. Hence
J gamma J = (I sigma^{-1})(sigma g)(sigma I) = I g sigma I = (I g I) sigma^{-1} = g^{-1} sigma^{-1} = gamma^{-1}, where sigma I = I sigma^{-1} was used. Also c^ is even, by the two relations in (b). So rho(J q) = c^(2 pi - q)/c^(pi - q) = c^(q)/c^(q - pi) = c^(q)/c^(q + pi) = 1/rho(q). QED

So log rho is odd with respect to J. This is why no mean value obstruction from the weight appears below.

## 3. Second order at the disk

For an integer k that is not a multiple of Q put

    D_k = k cot(k mu) - cot(mu) .

Then D_{-k} = D_k and D_1 = 0. (The modes +-1 are translations.) If k is coprime to Q, then sin(k mu) and cos(k mu) are not 0 (see the proof of Lemma 0.1), and D_k = 0 iff tan(k mu) = k tan(mu). So (N) says that D_l is not 0 for every odd multiple l of n with l = +-n mod Q.

**Lemma 3.1.** Put q_0 = theta + mu. Let u = sum_k u_k e^{ikq} be a real trigonometric polynomial with u_k = 0 for all k in QZ. For h = 1 + eps u,

    Lambda_h(theta) = 2 Q sin(mu) + eps^2 Q sin(mu) sum_{k + l in QZ} D_k D_l u_k u_l e^{i(k+l) q_0} + O(eps^3),        (3.1)
    Psi_h(theta) = q_0 + eps sum_k i D_k cot(k mu) u_k e^{ik q_0} + O(eps^2).                                           (3.2)

For general u the first order term of Lambda is Lambda^(1)[u] = 2 sin(mu) sum_i u(q_0 + 2 mu i) = 2 Q sin(mu) sum_{k in QZ} u_k e^{ik q_0}.

*Proof.* Let u_(i) = u(q_0 + 2 mu i), and similarly u'_(i). In L the terms of order eps are 2 u(q_i) sin d_i with q_i = q_0 + 2 mu i + y_i, d_i = mu + delta_i, y_i = (x_i + x_{i+1})/2, delta_i = (x_{i+1} - x_i)/2. So this part is
2 sin(mu) sum_i u_(i) + l.x + O(|x|^2) with l.x = sum_i [2 cos(mu) u_(i) delta_i + 2 sin(mu) u'_(i) y_i], that is

    l_j = cos(mu) (u_(j-1) - u_(j)) + sin(mu) (u'_(j-1) + u'_(j)) .

The first term gives Lambda^(1). For u = e^{ikq} we have u_(j-1) - u_(j) = -2i sin(k mu) e^{-ik mu} E_j and u'_(j-1) + u'_(j) = 2ik cos(k mu) e^{-ik mu} E_j with E_j = e^{ik(q_0 + 2 mu j)}. So

    l_j = 2i e^{-ik mu} [k sin(mu) cos(k mu) - cos(mu) sin(k mu)] E_j = 2i e^{-ik mu} sin(mu) sin(k mu) D_k E_j .

As k is not in QZ, sum_j E_j = 0, so l lies in V. By (1.1) the critical point solves -(sin(mu)/2)(2x_j - x_{j-1} - x_{j+1}) + eps l_j = 0 up to O(eps^2). On E_j the second difference acts as 2 - 2 cos(2k mu) = 4 sin^2(k mu). So

    x_j = eps i e^{-ik mu} (D_k/sin(k mu)) E_j + O(eps^2) .                                      (3.3)

Everything is linear in u, so for general u these terms are added with the weights u_k. The critical value of a quadratic function is half of its linear part at the critical point. So the term of order eps^2 is (1/2) sum_j l_j x_j/eps, which is

    (1/2) sum_{k,l} u_k u_l (2i)(i) e^{-i(k+l) mu} sin(mu) (sin(k mu)/sin(l mu)) D_k D_l e^{i(k+l)q_0} sum_j e^{2ij(k+l) mu} .

The last sum is Q if k + l is in QZ and 0 otherwise. If k + l = Qt, then sin(k mu) = sin(pi P t - l mu) = -(-1)^{Pt} sin(l mu) and e^{-i(k+l) mu} = (-1)^{Pt}. This gives (3.1). Finally y_0 = (x_0 + x_1)/2, and (1 + e^{2ik mu}) e^{-ik mu}/2 = cos(k mu), so (3.3) gives (3.2). QED

For u = cos(nq) only the pairs (n, -n) and (-n, n) have a sum in QZ, because Q does not divide 2n. So the second order term is the **constant** (Q sin(mu)/2) D_n^2. This is the reason why nontrivial examples are possible. By polarisation, the part of the second order term that is bilinear in (u, w) is

    2 Q sin(mu) sum_{k + l in QZ} D_k D_l u_k w_l e^{i(k+l) q_0} .                              (3.4)

The condition behind (3.1), that a certain square has no resonant harmonics in QZ apart from the mean, is known. It is the second order condition of arXiv 2503.07488 (quoted in Section 6.1 there).

## 4. Formal solutions and the twist

**Proposition 4.1.** For every odd N there is a polynomial in eps, h_eps = 1 + sum_{k odd, k <= N} eps^k h_k, with h_1 = cos(nq) and with h_k real even trigonometric polynomials whose modes are odd multiples of n, such that Lambda_{h_eps}(theta) = <Lambda_{h_eps}> + O(eps^{N+2}).

Every such h_eps is admissible for real eps. The coefficient of eps^k in Lambda_{h_eps}, called Lambda_k, is a trigonometric polynomial, because the equation for x can be solved order by order.

*Proof.* Since the modes of all h_k are odd, h_{-eps} = h_eps o sigma. By symmetry (a), Lambda_k(theta + pi) = (-1)^k Lambda_k(theta). Also Lambda_k is even with periods 2 pi/Q and 2 pi/n, and n is coprime to Q. So for k odd the modes of Lambda_k are odd multiples of Qn (if Q is even there are none, so Lambda_k = 0), and for
k even they are even numbers in nZ and in QZ. As a function of q_0 = theta + mu, a mode j in QZ gets the factor e^{-ij mu} = +-1, which is the same for j and -j. So Lambda_k is also real and even as a function of q_0.

*Base case N = 1.* The modes +-n are not in QZ, so Lambda_1 = 0. By (3.1) Lambda_2 = (Q sin(mu)/2) D_n^2 is constant.

*Induction step.* Let k >= 3 be odd, and let h_1, h_3, ..., h_{k-2} be found, such that Lambda_j is constant for j <= k - 1. Set h_k = a_k + b_k, where a_k has modes in QZ and b_k has no modes in QZ.

*Order k.* h_k enters Lambda_k only through Lambda^(1)[h_k] = Lambda^(1)[a_k]. By Lemma 3.1, there is an a_k with modes in odd multiples of Qn such that Lambda_k = 0. It is real and even. If Q is even, a_k = 0.

*Order k + 1.* h_k enters Lambda_{k+1} only through the bilinear term with h_1, as k >= 3 and h_{k+1} = 0. The contribution of a_k is independent of b_k. Let f(q_0) = sum_{j != 0} f_j e^{ijq_0} be Lambda_{k+1} without its mean, computed with b_k = 0. Its coefficients are real, f_{-j} = f_j, and j runs over even common multiples of n and Q. Take

    (b_k)_{j-n} = (b_k)_{n-j} = - f_j / (2 Q sin(mu) D_n D_{j-n})     for all j != 0 with f_j != 0 .                      (4.1)

The number l = j - n is an odd multiple of n with l = -n mod Q, and l is not -n. So D_l is not 0 by (N), and D_n is not 0. The modes j - n are = -n mod Q, and the modes n - j are = n mod Q. These two classes are different, since Q does not divide 2n. So (4.1) defines a real even trigonometric polynomial with modes in odd multiples of n and
not in QZ. In (3.4) with u = h_1 the pairs with sum j are (n, j - n) and (-n, j + n). As D is even and (b_k)_{j+n} = (b_k)_{n-(-j)} = -f_{-j}/(2 Q sin(mu) D_n D_{-j-n}), the contribution of b_k to the coefficient of e^{ijq_0} is

    2 Q sin(mu) (1/2) [ D_n D_{j-n} (b_k)_{j-n} + D_n D_{j+n} (b_k)_{j+n} ] = -(f_j + f_{-j})/2 = -f_j .

For j = 0 the contribution is a constant (in fact 0). So Lambda_{k+1} is constant. QED

**Proposition 4.2.** Let N be odd and h_eps as in Proposition 4.1, gamma_eps = gamma_{h_eps}. There are a real polynomial

    omega(eps) = omega_0 + a_2 eps^2 + O(eps^3),   a_2 = n cot(n mu) D_n^2 = n cot(n mu) (n cot(n mu) - cot(mu))^2 ,

and maps H_eps(t) = t + pi/2 + chi_eps(t), holomorphic in (eps, t) for |eps| < eps_N and t in S_{3/2}, with chi_0 = 0, chi_eps real for real eps, odd and 2 pi/n-periodic in t, such that gamma_eps o H_eps - H_eps o R_{omega(eps)} = O(eps^{N+1}) uniformly on S_{3/2}. The number a_2 is not 0.

*Proof.* a_2 is not 0 because cos(n mu) and D_n are not 0. All maps below are holomorphic in (eps, t) for small complex eps and t in a fixed strip (Lemma 5.1 with s = 2, h_0 = 1 and k = h_eps - 1, which is a polynomial in eps with trigonometric polynomial coefficients). All O-terms are uniform there. The coefficients of their expansions in eps are
trigonometric polynomials with modes in nZ. At eps = 0, gamma = R_{omega_0}. We construct H^(j), j = 0, ..., N, with H^(j)(-t) = pi - H^(j)(t), such that K_j = (H^(j))^{-1} gamma_eps H^(j) has the form

    K_j(t) = t + omega_j(eps) + eps^{j+1} u_j(t) + O(eps^{j+2}),  omega_j a real polynomial of degree <= j.

(Here omega_j(eps) with j = 0 is the constant omega_0.) Start with H^(0) = R_{pi/2}. The symmetry H(-t) = J H(t) and Lemma 2.3 give I K_j I = K_j^{-1}. Comparing the order j + 1 gives u_j(-t) = u_j(t - omega_0). For the Fourier coefficients of u = u_j this means u_{-k} = u_k e^{-ik omega_0}.

Step j -> j + 1. Put H^(j+1) = H^(j) o (id + phi), phi = eps^{j+1} v + eps^{j-1} w, with w = 0 for j = 0, 1. Then K_j o (id + phi) = (id + phi) o K_{j+1}. Write K_{j+1} = t + omega_j(eps) + kappa. Then

    kappa = phi(t) - phi(t + omega_j + kappa) + eps^{j+1} u_j(t + phi) + O(eps^{j+2}) .

Suppose j >= 2 and omega_j(eps) = omega_0 + a_2 eps^2 + O(eps^3), and let w have modes in ord Z. Then w has period 2 pi/ord, which divides omega_0 modulo 2 pi, and w(t) - w(t + omega_j) = -a_2 eps^2 w'(t) + O(eps^3). So kappa = O(eps^{j+1}). Replacing t + omega_j + kappa by t + omega_j in phi costs O(eps^{j-1} eps^{j+1}) = O(eps^{j+2}).
Replacing u_j(t + phi) by u_j(t) costs O(eps^{2j}) = O(eps^{j+2}). For j = 0, 1 both errors are O(eps^{2j+2}) = O(eps^{j+2}). So

    kappa = eps^{j+1} [ u_j + v - v o R_{omega_0} - a_2 w' ] + O(eps^{j+2}).

Choose v_k = -u_k/(1 - e^{ik omega_0}) for k not in ord Z, and w_k = u_k/(i k a_2) for k in ord Z, k != 0. What remains is eps^{j+1} <u_j>, which goes into omega_{j+1}. From the relation for u_{-k}: v_{-k} = -v_k and w_{-k} = -w_k. So phi is odd, and H^(j+1)(-t) = pi - H^(j+1)(t).
u_j is real, so v and w are real.

This works if (i) for j = 1 the function u_1 has no nonzero modes in ord Z, (ii) <u_0> = 0, u_0 has no modes in ord Z, and the constant <u_1> is the a_2 stated above.

*Computation of u_0 and u_1.* By (3.2), Psi(theta) = q_0 + eps psi_1(q_0) + eps^2 psi_2(q_0) + ... with psi_1(q) = K sin(nq), K = -D_n cot(n mu). Put beta = 2 mu. Solving Psi(theta) = q gives theta + mu = q - eps psi_1(q) + eps^2 (psi_1 psi_1' - psi_2)(q) + O(eps^3). Therefore

    g(q) = q + beta + eps [psi_1(q + beta) - psi_1(q)]
           + eps^2 [psi_1 psi_1'(q) - psi_1(q) psi_1'(q + beta) + psi_2(q + beta) - psi_2(q)] + O(eps^3).

Call the coefficients gamma_1, gamma_2. gamma = sigma g has the same ones. gamma_1 has only the modes +-n, which are not in ord Z by Lemma 0.2. So for j = 0 we have <u_0> = 0, and v solves v(q + omega_0) - v(q) = gamma_1(q) (in the coordinate q = t + pi/2). Then u_1 = gamma_2 + gamma_1' v in this coordinate, because kappa = O(eps^2) in this step.
h_2 = 0, so psi_2, gamma_2 and gamma_1' v are quadratic in h_1 = cos(nq). By covariance under translations (symmetry (a), used for the family cos(n(q + a))) their modes are 0 and +-2n. By Lemma 0.2, 2n is not in ord Z. This is (i) and the first part of (ii).

Let z = e^{in beta} = e^{2in mu}. Then

    <gamma_2> = -<psi_1 psi_1'(. + beta)> = -K^2 n <sin(nq) cos(nq + n beta)> = (n K^2/2) sin(2n mu) = n K^2 sin(n mu) cos(n mu) .

Since n is odd, e^{in omega_0} = -z. With gamma_1 = Im(K (z - 1) e^{inq}) we get v = Im(K e^{inq} (z - 1)/(-z - 1)). Here (z - 1)/(z + 1) = i tan(n mu), so v = -K tan(n mu) cos(nq). With gamma_1' = Re(n K (z - 1) e^{inq}) and Re(z - 1) = -2 sin^2(n mu),

    <gamma_1' v> = (1/2) (n K)(-2 sin^2(n mu)) (-K tan(n mu)) = n K^2 sin^2(n mu) tan(n mu) .

The sum is n K^2 tan(n mu) (cos^2(n mu) + sin^2(n mu)) = n K^2 tan(n mu) = n cot(n mu) D_n^2 = a_2.

After step j = N - 1 we have K_N = t + omega_N(eps) + O(eps^{N+1}), and the claim holds with H = H^(N), omega = omega_N. QED

For P/Q = 1/3 this gives a_2 = -20 sqrt3 for n = 5 and 28 sqrt3 for n = 7. For P/Q = 1/4 and n = 3 it gives a_2 = -48.

## 5. Estimates

**Conventions.** tau = 1/100 is the relative loss of strip width in one operation. For a given width s in (0, 2] write

    S^l = S_{(1 - l tau)s},  |f|_l = sup over S^l of |f|,  |f|_l^(2) = max(|f|_l, |f'|_l, |f''|_l),   l = 0, 1, ..., 30 .

"f has level l" means that f is holomorphic and bounded on S^l. The number r in (0, 1) depends only on n, P and Q. It is fixed in Lemma 5.1 and (5.1). C >= 1 denotes constants that may depend on n, P, Q and, from Section 6 on, on the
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

*Proof.* Let Pi be the orthogonal projection of C^Q to V (complexified), G = (G_0, ..., G_{Q-1}) as in Section 1. For h = 1 the derivative of Pi G in x at x = 0 on V is the map -A with (A x)_j = (sin(mu)/2)(2x_j - x_{j-1} - x_{j+1}), by (1.1). It does not depend on theta, and A is positive definite on V. Put T(x) = T(x, theta, h) = x + A^{-1} Pi G. Fixed points of T are the critical points. G_j is a finite sum of products of sin d_i or cos d_i with h(q_i) or h'(q_i), where
q_i = theta + mu + 2 mu i + (x_i + x_{i+1})/2 and d_i = mu + (x_{i+1} - x_i)/2. For h = 1, T does not depend on theta, T(0) = 0, and D_xT(0) = 0, by the choice of A. D_xT and d_theta T contain h, h', h'' and are affine in h. So for |x| <= 1, as long as all q_i lie in S_s,

    |T(0)| <= C|h - 1|^(2),  |D_x T| <= C(|x| + |h - 1|^(2)),  |d_theta T| <= C|h - 1|^(2),  |T_h - T_{h_0}| <= C|k|^(2).

For x in X and theta in S^1, |Im q_i| <= (1 - tau)s + tau s/8 < s. Choose C_1 large, then r small. Then T has Lipschitz constant <= 1/2 on X, and |T(x)| <= |T(0)| + |x|/2 <= C_1 r. For the imaginary part, T_{h_0}(Re x, Re theta) is real. The segment from (Re x, Re theta) to (x, theta) stays in the domain, so
|Im T_{h_0}(x, theta)| <= C r (|Im x| + |Im theta|) <= C r s, and |T_h - T_{h_0}| <= C r s. For r small the sum is <= tau s/8. So T maps X to itself and is a contraction. The fixed point is the uniform limit of iterates that are holomorphic in theta and z. The bounds follow from
|x| <= 2|T(0)|, dx/dtheta = (1 - D_xT)^{-1} d_theta T, and |x(h) - x(h_0)| <= 2 sup|T_h - T_{h_0}|. For real data the iterates starting at 0 are real. QED

For real h and theta in R only the C^2 norm on R matters. The same contraction then gives a unique small x(theta, h), which depends continuously on h in C^2(R), and smoothly on theta if h is C^infinity.

**Levels of the basic objects.** Let h be real with |h - 1|_0^(2) <= r, and H = R_{pi/2} + chi with chi real, |chi'|_0 <= r. By Lemma 5.1, Lambda_h, c_h and Psi_h have level 1, and Psi_h - R_mu has derivative O(r) on S^1. For q in S^2 the map
theta -> q - mu - (Psi_h(theta) - theta - mu) is a contraction of S^1 into itself. So Psi_h^{-1} maps S^2 into S^1. It has level 2, and its derivative is 1 + O(r) there. Hence g = Psi_h R_{2 mu} Psi_h^{-1}, gamma, their inverses, c^ and rho have level 2, and
the derivatives of g, gamma and their inverses are 1 + O(r) on S^2. In the same way H^{-1} has level 1. We take r so small that

    Psi_h, Psi_h^{-1}, g^{+-1}, gamma^{+-1}, H, H^{-1} are near translations of levels 1, 2, 2, 2, 0, 1, and |rho - 1| <= 1/2 .        (5.1)

**Lemma 5.2 (dependence on h).** Let h be as above. Let delta, zeta be real holomorphic 2 pi-periodic functions on S_s, |delta|_0^(2) <= r s/8. Let F_h be Lambda_h, c_h or Psi_h - R_mu with l = 1, or one of Psi_h^{-1} - R_{-mu}, c^_h, rho_h, gamma_h - R_{omega_0} with l = 2. Then

    |D F_h[delta]|_l <= C s^{-1} |delta|_0^(2),                                                          (5.2)
    |F_{h+delta} - F_h|_l <= C s^{-1} |delta|_0^(2),  |F_{h+delta} - F_h - D F_h[delta]|_l <= C s^{-2} (|delta|_0^(2))^2,   (5.3)
    |D F_{h+delta}[zeta] - D F_h[zeta]|_l <= C s^{-2} |delta|_0^(2) |zeta|_0^(2) .                         (5.4)

Let also H be as above and let chi~ have level 4, |chi~|_4 <= tau s/16. Then

    | gamma_{h+delta} o (H + chi~) - gamma_h o H - D gamma_h[delta] o H - (gamma_h' o H) chi~ |_4 <= C s^{-2} (|delta|_0^(2) + |chi~|_4)^2 .   (5.5)

*Proof.* Let z be complex with |z| |delta|_0^(2) <= r s. Lemma 5.1 applies to h + z delta with h_0 = h and k = z delta. So Lambda, c and Psi for h + z delta are holomorphic in z and bounded by C on S^1. Write Psi_{h+z delta} = R_mu + u_0 + u_1, where u_0 belongs to h and |u_1|_1 <= C r s <= tau s/2 for r small.
Also |(u_0 + u_1)'|_1 <= C r <= 1/2. For q in S^2 and theta in S^1, |Im(q - u_0(theta) - u_1(theta))| <= (1 - 2 tau)s + (tau/2)s + (tau/2)s = (1 - tau)s. So theta -> q - mu - u_0 - u_1 is a contraction of the closure of S^1 (first on slightly smaller closed strips, then in the limit), and Psi_{h+z delta}^{-1} is defined on S^2 with values in S^1,
holomorphic in z. Then c^, g = Psi R_{2 mu} Psi^{-1}, gamma and rho are defined on S^2, holomorphic in z and, up to the translations, bounded by C.

If F(z) is holomorphic with |F| <= M in |z| < R and R >= 2, then |F'(0)| <= M/R, |F(1) - F(0)| <= 2M/R and |F(1) - F(0) - F'(0)| <= sum_{j >= 2} M R^{-j} <= 2M/R^2. With R = r s/|delta|_0^(2) >= 8 this gives (5.2) and (5.3). (If delta = 0 there is nothing to prove. In (5.2) the size of delta does not matter, by linearity.)
For (5.4) use h + z_1 delta + z_2 zeta with |z_1| < R_1 = r s/(2|delta|_0^(2)) and |z_2| < R_2 = r s/(2|zeta|_0^(2)). The derivative in z_2 at z_2 = 0 is holomorphic in z_1 and bounded by M/R_2. As R_1 >= 4, its change from z_1 = 0 to z_1 = 1 is at most 2M/(R_1 R_2).

For (5.5) let R = min(r s/|delta|_0^(2), tau s/(2|chi~|_4)) >= 8 and |z| < R. For t in S^4, H(t) lies in S^3, and H(t) + z chi~(t) lies in S^2 since |z chi~| <= tau s/2. So D(z) = gamma_{h + z delta}(H + z chi~) - (H + z chi~) - omega_0 is holomorphic in z and |D| <= C. The subtracted term is affine in z, so it does not change the second order
Taylor remainder at z = 0. By the chain rule the derivative of gamma_{h+z delta}(H + z chi~) at z = 0 is D gamma_h[delta] o H + (gamma_h' o H) chi~. The remainder at z = 1 is at most 2C/R^2. QED

## 6. The Newton step

From now on eps in (0, 1), 0 < s <= 1, kappa = eps^3, and omega is a real number that satisfies the hypothesis of (R3). So each use of (R3) costs the factor C eps^{-3} s^{-3} and one level.

**States.** A state on S_s is a triple (h, H, zeta) of real holomorphic data on S_s: h admissible, H = R_{pi/2} + chi with chi odd and 2 pi/n-periodic, zeta a tangent direction. Put

    E_1 = Lambda_h - <Lambda_h>,   E_2 = gamma_h o H - H o R_omega,   E_3 = D Lambda_h[zeta] - <D Lambda_h[zeta]> .

By Section 5 they have the levels 1, 3 and 1 (Lemma 2.1 for E_3). Let e be a bound for |E_1|_3, |E_2|_3, |E_3|_3. To a state belong further:

* b = log(rho_h o H), of level 3 and bounded by 1. By H(-t) = J H(t) and Lemma 2.3, b is odd. So <b> = 0 **exactly**, also when E_2 is not 0.
* B, the solution of B - B o R_omega = b o R_omega with <B> = 0, of level 4, given by (R3).
* the number T = < (D gamma_h[zeta] o H)/(H' o R_omega) >, a mean over the real axis.

Let a_2 be the number in Proposition 4.2, which is not 0. Fix K >= 1. The pair (h, H) satisfies the **weak bounds** if

    |h - 1|_0^(2) <= r,   |chi|_0 <= 1,   |chi'|_0 <= r,   |B|_4 <= K + 1 .                                   (6.1)

The state is **good** if

    |h - 1|_0^(2) <= r/2,   |chi|_0 <= 1/2,   |chi'|_0 <= r/2,   |B|_4 <= K,   |zeta|_0^(2) <= K,   |T| >= |a_2| eps .   (6.2)

**Lemma 6.1 (approximate right inverse).** Let (h, H) satisfy the weak bounds and |E_2|_3 <= tau s/2. Let f be real, even, with periods 2 pi/Q and 2 pi/n, of level 3. There are a tangent direction eta = A_{h,H}[f], a constant a' and a function Y with

    D Lambda_h[eta] = f + a' + Y,   |eta|_8^(2) <= C eps^{-3} s^{-5} |f|_3,   |Y|_12 <= C eps^{-3} s^{-4} |E_2|_3 |f|_3 .

*Proof.* *Construction.* F = (1/Q) f o Psi_h^{-1} has level 4 (Psi_h^{-1} maps S^4 into S^3), and F o H has level 5. Both are bounded by |f|_3. Let a be the real number with <e^{-B}(F o H + a)> = 0. B is real on R, so e^{-B} > 0 there and |a| <= |f|_3. The function e^{-B}(F o H + a) has level 5 and the bound 2 e^{K+1}|f|_3.
Let U solve U - U o R_omega = e^{-B}(F o H + a), <U> = 0. By (R3) U has level 6 and |U|_6 <= C eps^{-3} s^{-3} |f|_3. Put W = e^B U, of level 6 with the same kind of bound. The equation for B says B(t) = (b + B)(t + omega), so e^{B(t)} = rho_h(H(t + omega)) e^{B(t + omega)} and

    W(t) - (rho_h(H) W)(t + omega) = e^{B(t)} [U(t) - U(t + omega)] = F(H(t)) + a .            (6.3)

Put f_1 = W o H^{-1}. It has level 7 and |f_1|_7 <= C eps^{-3} s^{-3} |f|_3. The function eta_1 = f_1/c^ - (f_1/c^) o sigma has level 7 with the same kind of bound, since c^ has level 2 and is close to 2 sin mu. Let eta = (eta_1 + eta_1 o I)/2. By (R1), |eta|_8^(2) <= C s^{-2} |eta_1|_7 <= C eps^{-3} s^{-5} |f|_3.

*Class.* All objects commute with R_{2 pi/n}, as the solutions in (R3) are unique. So eta_1 has period 2 pi/n. eta is even, and eta o sigma = -eta because eta_1 has this property and I sigma = sigma^{-1} I. So eta is a tangent direction.

*Error.* Define X = f_1 - (rho f_1) o gamma_h - F - a. For q = H(t) we have gamma_h(q) = H(t + omega) + E_2(t), and (6.3) gives

    X(H(t)) = (rho f_1)(H(t + omega)) - (rho f_1)(H(t + omega) + E_2(t)) .

Let t be in S^10. Then H(t + omega) is in S^9, and the segment to H(t + omega) + E_2(t) stays in S^8. There |(rho f_1)'|_8 <= C s^{-1} |rho f_1|_7 <= C eps^{-3} s^{-4} |f|_3. So |X o H|_10 <= C eps^{-3} s^{-4} |E_2|_3 |f|_3. As H^{-1} maps S^11 into S^10 and Psi_h maps S^12 into S^11, X o Psi_h has the same bound on S^12.
By (2.1) and since f has period 2 pi/Q,

    D Lambda_h[eta_1](theta) = sum_i (F + a + X)(Psi_h(theta_i)) = f(theta) + Q a + Y_1(theta),   Y_1(theta) = sum_i X(Psi_h(theta_i)) .

By symmetry (b) and since h is even, D Lambda_h[eta_1 o I](theta) = D Lambda_h[eta_1](-theta). As f is even, the claim holds with a' = Q a and Y(theta) = (Y_1(theta) + Y_1(-theta))/2. QED

**Proposition 6.2 (Newton step).** There are C >= 1 and c > 0, which depend only on n, P, Q and K, with the following property. Let (h, H, zeta) be a good state on S_s with

    e <= c (eps s)^22 .                                                                        (6.4)

Then there is a triple (h+, H+, zeta+) of the same type on S^22, which contains S_{s/2}, with the functions E_j+, B+ and the number T+ belonging to it, such that on S^26, which also contains S_{s/2},

    |E_1+|, |E_2+|, |E_3+| <= C (eps s)^{-22} e^2,                                              (6.5)
    |h+ - h|^(2), |H+ - H|, |H+' - H'|, |zeta+ - zeta|^(2), |B+ - B|, |T+ - T| <= C (eps s)^{-14} e .     (6.6)

*Proof.* We write the exponents of eps and s separately. By (6.4) every quantity of the form C eps^{-i} s^{-j} e with i, j <= 21 is at most C c eps s. So with c small it is as small as we like in comparison with eps s, r s and tau s. This is what allows us to use Lemmas 5.2 and 6.1 below, and it will not be repeated.

**Step 1, correction of h.** Let delta_1 = A_{h,H}[-E_1]. E_1 is even with periods 2 pi/Q and 2 pi/n. By Lemma 6.1,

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

So xi - xi o R_omega = -R + O(eps^{-4} s^{-9} e^2) on S^13. Put chi~ = H' xi and H+ = H + chi~. chi~ is odd, real, 2 pi/n-periodic, and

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
so it is contained in S^16, where E_2+ is bounded. Let f = D Lambda_{h+}[zeta] - < . >. It is even with periods 2 pi/Q and 2 pi/n. By (5.4), |f| <= 2|E_3| + C s^{-2} eps^{-4} s^{-6} e <= C eps^{-4} s^{-8} e at level 3 with respect to s_1. Put zeta+ = zeta + A_{h+,H+}[-f]. By Lemma 6.1

    |zeta+ - zeta|_22^(2) <= C eps^{-3} s^{-5} eps^{-4} s^{-8} e = C eps^{-7} s^{-13} e,
    |E_3+|_26 <= C eps^{-3} s^{-4} (eps^{-14} s^{-22} e^2)(eps^{-4} s^{-8} e) = C eps^{-21} s^{-34} e^3 <= C c eps s^{-12} e^2 ,

where the last step uses (6.4).

**Step 5, the change of T.** T is a mean over R. By (5.4) and (5.2), the change of h alters D gamma_h[zeta] by at most C s^{-2} eps^{-4} s^{-6} e, and the change of zeta alters D gamma_{h+}[zeta] by at most C s^{-1} eps^{-7} s^{-13} e. D gamma_h[zeta] is bounded by C s^{-1} and its derivative by C s^{-2}, so the change of H contributes at most C s^{-2} eps^{-7} s^{-10} e and the change of H' at most C s^{-1} eps^{-7} s^{-11} e.
Together |T+ - T| <= C eps^{-7} s^{-14} e.

**Conclusion.** All levels used are at most 26, and 1 - 26 tau = 0.74 > 1/2. The largest exponents are 22 for the errors and 14 for the changes. Since eps, s <= 1, (6.5) and (6.6) follow. QED

The exponents and levels of this proof are also recomputed by a small program from the rules (R1) to (R3) and Lemma 5.2 (claim 6 of the checker). That is a check of the bookkeeping only.

## 7. Convergence

Let nu = 22 and N = 27, so N is odd and N >= nu + 4. The exponent nu was found before K was chosen, and it does not depend on K. Since N is fixed now, constants that depend on N depend only on n, P and Q.

**Initial state.** Take h_eps, H_eps, omega(eps) from Propositions 4.1 and 4.2 with N = 27, and zeta_eps = d h_eps/d eps, for real eps > 0. For small eps they define a triple as in Section 6 on S_1, with omega = omega(eps).

* *Errors.* E_1(eps, theta) = Lambda_{h_eps} - < . > is holomorphic in eps near 0, uniformly bounded for theta in S_{3/2}, and vanishes to order N + 2. As D Lambda_{h_eps}[zeta_eps] = d Lambda_{h_eps}/d eps, we have E_3 = d E_1/d eps, which vanishes to order N + 1. E_2 vanishes to order N + 1. So |E_1|, |E_2|, |E_3| <= C eps^N on S_1.
* *Twist.* Differentiate gamma_{h_eps} o H_eps - H_eps o R_{omega(eps)} = E_2 in eps, write dH_eps/d eps = H' xi, and use gamma'(H) H' = H' o R_omega + E_2'. After division by H' o R_omega,

      (D gamma_h[zeta] o H)/(H' o R_omega) = omega'(eps) + xi o R_omega - xi + O(eps^N) .

  The mean is T = omega'(eps) + O(eps^N) = 2 a_2 eps + O(eps^2). So |T| >= (3/2)|a_2| eps for small eps.
* *Diophantine condition.* We take eps in E_0 = {eps in (0, e_0) : |k alpha(eps) - l| >= eps^3 k^{-2} for all integers k >= 1 and l}, alpha = omega(eps)/(2 pi). Then
  |1 - e^{ik omega}| = 2|sin(pi k alpha)| >= 4 eps^3 k^{-2}, so (R3) holds with kappa = eps^3.
* *Bound for B.* b_eps = log(rho o H_eps) is holomorphic in eps, b_0 = 0, and its first order coefficient is linear in h_1, so by translation covariance it has only the modes +-n, which are not in ord Z (Lemma 0.2). So on S_{3/2} the Fourier coefficients satisfy
  |b_k| <= C eps e^{-3|k|/2} for all k, and |b_k| <= C eps^2 e^{-3|k|/2} for k in ord Z. Write omega = omega_0 + w. For small eps, c eps^2 <= |w| <= C eps^2.
  If |k w| <= pi/ord and k is not in ord Z, then k omega_0 has distance >= 2 pi/ord from 2 pi Z, so k omega has distance >= pi/ord, and |1 - e^{ik omega}| >= 2 sin(pi/(2 ord)).
  If 0 < |k w| <= pi/ord and k in ord Z, then |1 - e^{ik omega}| = 2|sin(kw/2)| >= |k w|/2 >= c eps^2. If |k w| > pi/ord, then |k| >= c/eps^2 and |1 - e^{ik omega}| >= 4 eps^3 k^{-2}. The sum over the three groups on S_1 is bounded by
  C + C + C eps^{-2} sum_{|k| >= c/eps^2} k^2 e^{-|k|/2} <= C. So |B| <= C on S_1.

Hence there is K, depending only on n, P and Q, such that for small eps in E_0 the initial state satisfies on S_1

    |h - 1|^(2) <= r/4,  |chi| <= 1/4,  |chi'| <= r/4,  |B| <= K/2,  |zeta|^(2) <= K/2,  |T| >= (3/2)|a_2| eps .        (7.1)

With this K, fix C and c of Proposition 6.2.

**The set E_0.** alpha(eps) = alpha_0 + (a_2/2 pi) eps^2 + O(eps^3) with the rational number alpha_0 = omega_0/(2 pi), whose reduced denominator is ord, and |alpha'(eps)| is between c eps and C eps. Let D be small and let Delta in (D, 2D) be an interval. Suppose eps in Delta violates the condition with (k, l). Then |alpha - l/k| < 8 D^3 k^{-3}. If l/k = alpha_0 this
contradicts |alpha - alpha_0| >= c D^2. Otherwise |l/k - alpha_0| >= 1/(ord k), and |alpha - alpha_0| <= C D^2, so k >= c/D^2. For given k at most C k D|Delta| + 2 values of l occur, and each excludes a set of eps of measure at most C D^3 k^{-3}/D. So the excluded measure in Delta is at most

    sum_{k >= c/D^2} C (k D|Delta| + 2) D^2 k^{-3} <= C (D^5 |Delta| + D^6).

For Delta = (D, 2D) this is o(D). So E_0 has density 1 at 0. For |Delta| >= D^3/2 it is less than |Delta| if D is small. So E_0 meets every interval [eps, eps + eps^3] with small eps > 0.
(Such an interval contains an interval Delta of the above kind with D = 2 eps/3 and |Delta| = eps^3 >= D^3.)

**Iteration.** Fix eps in E_0, small. Let s_j = 2^{-j}, j >= 0. Apply Proposition 6.2 again and again, with s = s_j in step j. This gives states (h_j, H_j, zeta_j) on S_{s_j} with errors e_j and e_0 <= C eps^N, as long as the states are good and (6.4) holds. Put

    f_j = C 2^nu (eps s_j)^{-nu} e_j = C eps^{-nu} 2^{nu(j+1)} e_j .

By (6.5),

    f_{j+1} = C eps^{-nu} 2^{nu(j+2)} e_{j+1} <= C eps^{-nu} 2^{nu(j+2)} C eps^{-nu} 2^{nu j} e_j^2 = (C eps^{-nu} 2^{nu(j+1)} e_j)^2 = f_j^2 .

As f_0 = C 2^nu eps^{-nu} e_0 <= C' eps^{N-nu} = C' eps^5 <= eps^3 for small eps, induction gives

    f_j <= (eps^3)^{2^j},   e_j <= (eps s_j)^nu f_j/C,   sum_j f_j <= 2 eps^3 .

So (6.4) holds in every step if eps is small. By (6.6) every quantity in (6.2) changes in step j by at most C (eps s_j)^{-14} e_j <= f_j. The total change is at most 2 eps^3. For small eps this is smaller than the margins between (7.1) and (6.2), which are r/4, 1/4, K/2 and |a_2| eps/2. So all states are good, and the iteration never stops.

**Limit.** On S_{s_{j+1}}, |h_{j+1} - h_j| <= f_j. By Cauchy's estimate on the real axis, the derivative of order l of h_{j+1} - h_j is at most l! 2^{(j+1)l} (eps^3)^{2^j}. The sum over j converges and is at most C_l eps^3. So h_j converges in C^infinity(R) to a
function h_* that is real, even, 2 pi/n-periodic, satisfies (W), and |h_* - h_eps|_{C^l} <= C_l eps^3 for every l. The critical value Lambda_h depends continuously on h in C^2(R), and |Lambda_{h_j} - <Lambda_{h_j}>| <= e_j -> 0. Hence

    Lambda_{h_*} is constant.

### 7.1. Where the rotation number enters Sections 5 to 7

For P/Q = 1/3 this scheme is the one of our PC-8380 solution. A comparison of the two texts, line by line, shows that the rotation number and n enter Sections 5 to 7 only through the following facts. Each is proved above for every P/Q in (0, 1/2) and every n as in Theorem 1.

1. *The matrix A in Lemma 5.1 is positive definite on V.* Its eigenvalues are 2 sin(mu) sin^2(pi r/Q), r = 1, ..., Q-1, by (1.1). They are positive because 0 < mu < pi/2. So A^{-1} is bounded by a constant that depends on P and Q.
2. *The factor c^ is close to 2 sin(mu), which is not 0.* So division by c^ is allowed, and rho is close to 1.
3. *g permutes the Q points q_i cyclically, and the functions f in Lemma 6.1 have period 2 pi/Q.* So sum_i f(theta_i) = Q f(theta). This gives the factor 1/Q in F and the constant a' = Q a.
4. *a_2 is not 0* (Proposition 4.2). This is used for |T| >= |a_2| eps, for the bound c eps^2 <= |omega - omega_0| <= C eps^2, and for |alpha'(eps)| >= c eps.
5. *alpha_0 = omega_0/(2 pi) is rational with reduced denominator ord, and n is not a multiple of ord* (Lemma 0.2). This is used in the bound for B and in the measure estimate for E_0.
6. *The initial state* comes from Propositions 4.1 and 4.2, which hold for every such P/Q and n.

The strip levels, the exponents 22 and 14, the choice N = 27 and the recursion for f_j do not depend on P, Q or n. Only the constants C, c, K, r and the bound for eps do. This list is our own comparison. It does not replace an independent check of Sections 5 to 7.

## 8. The caustics as curves

In this section h is a C^infinity function on the circle that is even, 2 pi/n-periodic, satisfies (W), and has Lambda_h constant. Put [h]_k = max_{0 <= j <= k} sup_R |(h - 1)^(j)|. Constants C_k depend only on k, n, P and Q. The letters X, Y, w have a new meaning here.

**Lemma 8.1.** If [h]_2 is small enough and [h]_{k+2} <= 1, then the functions x_i(., h) satisfy sup_R |x_i^(j)| <= C_k [h]_{k+2} for 0 <= j <= k.

*Proof.* Let T(x, theta) = T(x, theta, h) be the map in the proof of Lemma 5.1, for real arguments. It has |D_xT| <= 1/2 near the fixed point, and x(theta) = T(x(theta), theta). The case j = 0 is contained in Lemma 5.1. For j >= 1 differentiate the equation j times. This gives

    (1 - D_xT) x^(j) = a sum of products of partial derivatives of T of order <= j at (x(theta), theta) and derivatives x^(i) with 1 <= i < j,

where every product contains either a factor x^(i) with 1 <= i < j or a partial derivative of T with at least one derivative in theta (or both). T is affine in h, contains h and h' at the points q_i, and for h = 1 it does not depend on theta. So each partial derivative of T of order <= j is bounded by C_j, and it is bounded by C_j [h]_{j+2} if it contains a derivative in theta.
By induction the right side is at most C_j [h]_{j+2}. As |(1 - D_xT)^{-1}| <= 2, the claim follows. QED

**Proposition 8.2 (the P/Q caustic).** If [h]_4 is small enough, there is a C^infinity function w on the circle with |w - cos(mu)|, |w'|, |w''| <= C [h]_4 such that the following holds. Let Y(phi) = w(phi) n_phi + w'(phi) t_phi.

1. Y is a C^infinity strictly convex simple closed curve with positive curvature and support function w. It lies strictly inside the table.
2. The lines phi_i(theta), theta in R, i in Z, of Section 1 are exactly the tangent lines of Y.
3. A chord of the table that lies on a tangent line of Y is reflected, at either end, to a chord on a tangent line of Y.
4. Every trajectory tangent to Y closes after exactly Q reflections and winds P times around (P times in the negative sense if it is followed clockwise).

*Proof.* phi_1(theta) = theta + 2 mu + x_1(theta). By Lemma 8.1 with k = 2 it is C^2-close to R_{2 mu}, so it is a diffeomorphism of R that commutes with R_{2 pi}. It is C^infinity. Define w by

    w(phi_1(theta)) = S_2(phi_0(theta), phi_1(theta)) = h(q_0) cos d_0 + h'(q_0) sin d_0 .

By Lemma 8.1 and since h' occurs, w is C^2-close to cos(mu), with the bound stated. So w > 0 and w + w'' >= cos(mu) - C[h]_4 > 0. A C^infinity function w with w + w'' > 0 is the support function of a strictly convex curve Y with radius of curvature w + w''. Its tangent line at Y(phi) is {z : z.n_phi = w(phi)}.
Further |Y| <= |w| + |w'| <= cos(mu) + C[h]_4, and the table contains the disk of radius min h >= 1 - [h]_4 around 0, because h >= min h. As cos(mu) < 1, Y lies strictly inside the table. This is 1.

By Section 1 the line phi_1(theta) through G(q_0) has normal angle phi_1 and support number S_2(phi_0, phi_1) = w(phi_1). So it is the tangent line of Y at Y(phi_1(theta)). As phi_i(theta) = phi_1(theta + 2 mu (i - 1)), all lines phi_i(theta) are tangent lines of Y. As phi_1 is onto, every tangent line occurs. This is 2.

For 3 let a chord lie on the tangent line of Y with normal angle phi. Choose theta with phi_1(theta) = phi. Since Lambda_h is constant, all G_i vanish (proof of Lemma 1.2). So the line contains G(q_0) and G(q_1). These points are different, and a line meets a strictly convex curve in at most two points. So the chord is the segment from G(q_0) to G(q_1). If it is followed from G(q_0) to G(q_1), then by
Lemma 1.1 the next chord lies on the line phi_2(theta). If it is followed in the other direction, the reflection law at G(q_0) gives the chord from G(q_0) to G(q_{-1}) on the line phi_0(theta), since the reflection law is symmetric in time. Both are tangent lines of Y by 2. Lemma 1.1 gives 4. QED

**Proposition 8.3 (the 1/2 caustic).** Let h satisfy (W), h + h'' > 0. For every q the chord from G(q) to G(q + pi) has length 2 and is normal to the boundary at both ends. It is a 2-periodic orbit that winds once around. The states (G(q), -n_q) form an invariant circle of the billiard map. The envelope of these chords is the curve

    X(q) = h'(q) t_q - h''(q) n_q,   X(q + pi) = X(q),   X'(q) = -(h'(q) + h'''(q)) n_q ,

and at each point with X' not 0 its tangent line is the normal of the boundary at G(q). So every chord tangent to X stays tangent to X after every reflection. If h = 1 + eps cos(nq) + O(eps^3) in C^4, h even and 2 pi/n-periodic, n >= 3, and eps > 0 is small, then X lies strictly inside the table, and as a curve on [0, pi) it has exactly n singular points.
They are the points q = pi k/n, k = 0, ..., n-1, and all of them are semicubical cusps, where the tangent line is again the normal of the boundary.

*Proof.* By (W), h'(q + pi) = -h'(q). With n_{q+pi} = -n_q and t_{q+pi} = -t_q this gives G(q + pi) = -(2 - h(q)) n_q + h'(q) t_q. So G(q) - G(q + pi) = 2 n_q. The chord is parallel to the normal n_q at G(q) and to the normal -n_q at G(q + pi). So it is reflected into itself at both ends. Two steps move q to q + 2 pi.
The states are a graph over the boundary, and the billiard map sends the state of q to the state of q + pi.

The normal at G(q) is the line {z : z.t_q = h'(q)}. The envelope is given by this equation and its derivative -z.n_q = h''(q). This gives X. The formula for X' follows from n_q' = t_q and t_q' = -n_q. By (W), h' and h'' change sign under q -> q + pi, so X(q + pi) = X(q). A line tangent to X is a normal of the boundary, and the chord on it is reflected into itself.

Now let h be as in the last part. |X| <= |h'| + |h''| = O(eps), while the table contains the disk of radius 1 - O(eps). So X lies strictly inside. Let k(q) = h' + h''' = eps (n^3 - n) sin(nq) + O(eps^3) in C^1. As h is even and 2 pi/n-periodic, it is even about each point pi k/n, so k vanishes there. For small eps, k has no other zeros and all zeros are simple.
At such a zero q_*, X'' = -k'(q_*) n_q and X''' = -k''(q_*) n_q - 2 k'(q_*) t_q are linearly independent. So the singular point is a semicubical cusp, whose tangent direction is n_q. QED

In accordance with arXiv 2503.07488, Example 3, this caustic is not convex and has cusps. The problem asks for a convex caustic only for p/q < 1/2.

**Lemma 8.4 (not an ellipse).** If h satisfies (W) and has a Fourier coefficient different from 0 at some mode k with |k| >= 2, then the table is not an ellipse.

*Proof.* An ellipse with semi-axes a >= b has the widths 2a and 2b in the directions of its axes. Constant width gives a = b. So an ellipse of constant width is a disk. The support function of a disk with centre (c_1, c_2) and radius R is R + c_1 cos q + c_2 sin q. It has only the modes 0 and +-1. QED

## 9. End of the proof of Theorem 1

Take E = E_0 intersected with (0, e_*) for a small e_*, and call the limit h_eps (it replaces the polynomial of Proposition 4.1). Then h_eps = 1 + eps cos(nq) + O(eps^3) in every C^l, because the polynomial has no term in eps^2. E has density 1 at 0 and positive measure in every interval (0, D) by Section 7.

Item 1: h_eps + h_eps'' = 1 + O(eps) > 0, so the boundary is a C^infinity curve of positive curvature. Item 2: the coefficient of cos(nq) in h_eps is eps + O(eps^3), which is not 0, and n >= 3. So Lemma 8.4 applies. Item 3 is Proposition 8.3. Item 4 is Proposition 8.2, since Lambda_{h_eps} is constant and [h_eps]_4 = O(eps) in the notation of Section 8. QED

**Remarks.**
1. The parameter eps is restricted to a Cantor-like set because the rotation number of gamma has to be Diophantine. Nothing is claimed for the other eps.
2. The strips shrink to zero. In this scheme they have to, because sigma, g and the rotation in the t coordinate do not preserve common complex strips. So the construction gives C^infinity but not analyticity. Whether an analytic example exists is left open.
3. The constants C, c, K, r and e_* are not computed. So no explicit eps is certified.
4. Smallness of eps is needed for the convexity of the p/q caustic. For p/q = 1/3, n = 5 and the approximate table with eps = 0.01 in the checker, the envelope of the triangles is not convex yet. At eps = 0.002 it is convex.
5. The theorem combines 1/2 with one other rotation number. It says nothing on two rotation numbers below 1/2, and nothing on three caustics.

## 10. Relation to published and announced statements

**10.1. What holds without the convergence proof.** The following facts use only Sections 1 to 4.

* By Proposition 4.1 there are, for every order N, non-circular tables of exactly constant width, polynomial in eps, whose function Lambda_h for the rotation number p/q is constant up to O(eps^{N+2}). So no argument that uses finitely many orders in eps can prove rigidity of the pair 1/2, p/q along deformations of the disk.
* V. Kaloshin and C. E. Koudjinan, arXiv 2107.03499, Lemma 11, states: if f is analytic on the circle and sum_k f_k conj(f_{k-j}) = 0 for all j != 0, then f is constant. As printed, this fails for f(x) = e^{ix}, since the hypothesis says exactly that |f|^2 is constant. The proof of Theorem 9 there uses the lemma for the pair 1/2, 1/3 with f_k = k p_{1,6k+1}, where p_1 is the first order
  term of the support function. For p_1 = cos 5t only f_{-1} is nonzero, so the hypothesis holds and the conclusion fails. For the pairs 1/2, 1/(2l+1) that paper derives the second order condition (22) and argues in the same way. Its coefficients agree with (3.1). The function p_1 = cos(nt) satisfies (22) for every odd n coprime to 2l+1, since no two of its modes +-n have a sum that is a nonzero multiple of 2(2l+1).
* J. Zhang, arXiv 1711.10541, uses in the proof of Corollary 2.7 the relation (31): n_{6p+1} n_{6q-1} = 0 for all p, q, for an even trigonometric polynomial n(t) with n(0) = n'(0) = 0 and mean 0. In terms of the support function and for P/Q = 1/3, (3.1) reads

      -sqrt3 sum_{k = 1 mod 6, l = -1 mod 6} (k - 1)(l + 1) u_k u_l e^{i(k+l) q_0}          (u with odd modes only).             (10.1)

  The factors k - 1 and l + 1 vanish at the modes +-1, as they must, because these modes are translations. So (31) does not follow for k = 1 or l = -1. The function cos 5t - cos t satisfies the normalisations up to a scaling of eps, it violates (31), and it passes the second order test, since it differs from cos 5t by a translation.

The rest of this section depends on Theorem 1.

**10.2. A public announcement of the opposite.** The abstract of a seminar talk by E. Koudjinan (joint work with V. Kaloshin and K. Zhang, ISTA, 23 May 2022, https://ista.ac.at/en/news-events/event/?eid=3784) says: "There are no nearly circular domains with two coexisting rational caustics of period two and three." **This contradicts Theorem 1** for p/q = 1/3.
The tables of Theorem 1 are nearly circular, in every C^l norm, and have both caustics. Both statements cannot be true. We found no paper with a proof of the announcement, so we cannot compare arguments. The paper arXiv 2503.07488 of 2025, with Koudjinan as an author, lists the pair 1/2 and 1/q in its Section 6.1 as a problem to study.
By 10.1 a proof of the announcement could not rest on finitely many orders in eps. Lemma 11 of arXiv 2107.03499 fails as printed for f = e^{ix} (see 10.1). We do not know which argument the announcement used.

**10.3. The local conjecture.** arXiv 2107.03499 states as Conjecture 3 (attributed there to S. Tabachnikov) that in a small C^r neighbourhood of the circle, r = 2, ..., infinity, w, there is no other domain of constant width that preserves the 1/3 caustic. Theorem 1 disproves this for every r = 2, 3, ..., infinity. The analytic case r = w is not decided here.

**10.4. Theorem 9 of arXiv 2107.03499.** It says that a deformation p_eps = 1 + eps p_1 + O(eps^2) with p_1 analytic, all of whose members with eps in [0, eps_0) have a 1/2 and a 1/(2l+1) caustic, consists of disks. The published proof uses Lemma 11, which fails as printed for f = e^{ix} (see 10.1). So that proof is incomplete as it stands. Whether the statement is true depends on what "deformation" means.
If families that are discontinuous in eps are allowed, then the statement fails for every l >= 1. For eps in (0, e_*/2) choose e(eps) in E with eps <= e(eps) <= eps + eps^3 (Section 7) and put p_eps = h_{e(eps)}, p_0 = 1. Then p_eps = 1 + eps cos(nq) + O(eps^3), and every member with eps > 0 has both caustics and is not a disk. This family is not continuous in eps.
The word "deformation" suggests a continuous family, although the definition of the class in that paper does not mention continuity. For continuous or smooth families we do not decide the statement.

**10.5. Corollary 2.7 of arXiv 1711.10541.** It says that a normalised even trigonometric polynomial n cannot be the first order term of a deformation of the circle that has 1/2 and 1/3 caustics for small eps. The translated tables h_eps - eps cos q, eps in E, have both caustics and the first order term cos 5t - cos t. The hypotheses in that paper also ask for smooth
dependence on the deformation parameter. We only have the parameters in E, so our family is not literally a member of the class considered there.

**10.6. Nearby results without conflict.**

* The Gutkin tables with radius of curvature a_0 + a_5 cos 5 phi have constant width and a second invariant curve on which the angle of incidence is constant (M. Bialy, arXiv 1710.02919, introduction). That second curve is not a rational caustic. By arXiv 2503.07488, Example 4, only circles have a p/q caustic with p/q < 1/2 and constant angle. Our tables start with the same mode cos 5q for 1/3, but they are different: here the angle varies along the caustic.
* N. Innami, Convex curves whose points are vertices of billiard triangles, Kodai Math. J. 11 (1988), 17-24, constructs C^infinity convex curves other than ellipses all points of which are vertices of billiard triangles. Constant width is not claimed for them.
* M. Bialy and D. Tsodikovich, arXiv 2106.06956, Theorem 1: a k-fold symmetric table with an invariant curve of k-periodic orbits is a disk. Our tables are n-fold symmetric with n coprime to q, so there is no conflict.
* Interior caustics and rigidity near noncircular ellipses, arXiv 2610.24848, abstract and Theorem 1.2: a table near a fixed noncircular ellipse is an ellipse if it has an integrable rational caustic at every rational rotation number in an open interval (or at a suitable infinite set of them). Our tables are near a disk, and we establish two rational caustics on each. So there is no conflict.
* The public post on this problem in the Physics Commons (issue 8418) gives tables near an ellipse for which the reflection law of a triangle family and a quadrilateral family holds up to O(eps^{N+1}). It states that it does not give exact caustics. Theorem 1 gives exact caustics, for other pairs of rotation numbers.
