# Three heavy fermions and one light particle: stability for m >= 0.08, instability for m <= 0.0744

## 1. Setting and results

Notation follows Moser and Seiringer, arXiv:1609.08342, Eqs. (2.2)-(2.7) with N = 3. Write

- a = 1/(m+1), lambda = 2a, A = 1/(m+2) = a/(1+a), d = 1 - a^2 = m(m+2)/(m+1)^2, C = (1-a)(1+A) = (m/(m+1))(1+A).
- D(s,t,q) = s^2+t^2+q^2 + 2a(s.t+s.q+t.q) + mu and G = 1/D, for s, t, q in R^3.
- L(s,q) = 2 pi^2 ( d(s^2+q^2) + 2a(1-a) s.q + mu )^(1/2).
- xi is antisymmetric, T_diag(xi) = int |xi(s,q)|^2 L ds dq, T_off(xi) = 2 int xi*(s,q) xi(t,q) G ds dt dq, T = T_diag + T_off.
- F_alpha(u) = <w|H+mu|w> - mu|u|^2 + 3( alpha|xi|^2 + T(xi) ) for u = w + G xi, where <w|H+mu|w> >= 0.

F_alpha does not depend on mu > 0. A subscript a or mu on T, L is used when the dependence matters. The system is *stable at m* if F_alpha is bounded below for every real alpha.

**Theorem 1.** Let m = 2/25. For all mu > 0 and all antisymmetric xi in H^(1/2)(R^6): T_off(xi) >= -(499/500) T_diag(xi).

**Theorem 2.** For every m >= 2/25 (mass ratio at most 12.5) and every real alpha, F_alpha is closed and bounded below. F_alpha >= 0 for alpha >= 0, and F_alpha(u) >= -(250 alpha/pi^2)^2 |u|^2 for alpha < 0.

**Theorem 3.** For every m <= 93/1250 = 0.0744 (mass ratio at least 13.4409) and every real alpha, F_alpha is unbounded below.

**Corollary 4.** Let m_c(3+1) be the infimum of the masses at which the 3+1 system is stable. The system is stable for every m > m_c(3+1) and 0.0744 <= m_c(3+1) <= 0.08. The 2+1 critical mass satisfies 0.0734 < m_c(2+1) < 0.0735. So m_c(3+1) > m_c(2+1), and for every m in (m_c(2+1), 0.0744] the 2+1 system is stable and the 3+1 system is not.

Theorem 1 rests on a finite computation (Sections 3-5, claims 1 and 2 of `verify.py`). Theorem 3 rests on another (Section 6, claim 4). All other steps are proved by hand here.

## 2. Concavity in a, and the proof of Theorem 2 from Theorem 1

**Lemma 1.** Fix mu > 0 and a bounded antisymmetric xi with compact support. Then a -> T_a(xi) is concave on [0,1), and T_0(xi) >= T_diag,0(xi) >= 2 pi^2 sqrt(mu) |xi|^2.

*Proof.* Write D = P + aB with P = s^2+t^2+q^2+mu and B = 2(s.t+s.q+t.q). Since B = |s+t+q|^2 - (s^2+t^2+q^2), D >= (1-a)(s^2+t^2+q^2) + mu > 0. As a function of t, D = |t+a(s+q)|^2 + k^2 with k = L/(2 pi^2). Hence 2 pi^2 k = lim_K int_{|t|<K} (|t|^(-2) - 1/D) dt. Indeed the shift by a(s+q) changes the integral by O(1/K), and int (|t|^(-2) - (|t|^2+k^2)^(-1)) dt = 4 pi k^2 int_0^inf dr/(r^2+k^2) = 2 pi^2 k. The truncated integral is smooth in a, with second derivative -int_{|t|<K} 2B^2/D^3 dt. The integrand is O(|t|^(-4)), uniformly for a in compact subsets of [0,1) and (s,q) in compact sets. So the second derivatives converge uniformly and L'' = -int W dt with W = 2B^2/D^3. Also (1/D)'' = W. Therefore

T_a'' = - int |xi(s,q)|^2 W ds dt dq + 2 int xi*(s,q) xi(t,q) W ds dt dq.

Put X(s,t,q) = xi(s,q) + xi(q,t) + xi(t,s). W is symmetric under permutations of s, t, q. The three squares in |X|^2 contribute equally. The three cross terms are related by cyclic relabelling, so they contribute equally too, and xi(q,t) = -xi(t,q). Hence int |X|^2 W = 3 int |xi(s,q)|^2 W - 6 Re int xi*(s,q) xi(t,q) W = -3 T_a''. So T_a'' = -(1/3) int |X|^2 W <= 0.

At a = 0, T_off = 2 int_0^inf dr int dq e^(-r(q^2+mu)) |int e^(-r s^2) xi(s,q) ds|^2 >= 0, and L_0 = 2 pi^2 (s^2+q^2+mu)^(1/2) >= 2 pi^2 sqrt(mu). QED

*Proof of Theorem 2.* Let a0 = 25/27 be the value at m = 2/25. For m >= 2/25, a = x a0 with x in (0,1]. By concavity and Theorem 1,

T_a(xi) >= x T_{a0}(xi) + (1-x) T_0(xi) >= (1/500) ( x T_diag,a0(xi) + (1-x) T_diag,0(xi) ).

The quadratic form under the root in L_a has the eigenvalues (1-a)(1+2a) and 1-a on symmetric and antisymmetric combinations of (s,q). So L_a >= 2 pi^2 ((1-a)(s^2+q^2)+mu)^(1/2) and L_a <= 2 pi^2 ((9/8)(s^2+q^2)+mu)^(1/2). It follows that T_a(xi) >= c |xi|^2_{H^(1/2)} with c > 0 depending on mu, and T_a(xi) >= (2 pi^2/500) sqrt(mu) |xi|^2. Both sides are continuous in H^(1/2) (arXiv:1609.08342, Section 3, for T_off), so the bounds extend from bounded compactly supported xi to all xi.

Thus F_alpha(u) >= -mu|u|^2 + 3(alpha + (pi^2/250) sqrt(mu)) |xi|^2. For alpha >= 0 let mu -> 0. For alpha < 0 take sqrt(mu) = 250|alpha|/pi^2. For closedness take mu larger than this value. Then F_alpha(u) + mu|u|^2 >= <w|H+mu|w> + c'|xi|^2_{H^(1/2)} with c' > 0, because a small part of the H^(1/2) bound can be kept. Let u_n = w_n + G xi_n converge in L^2 and be Cauchy for F_alpha. Then w_n converges in H^1 and xi_n in H^(1/2), so G xi_n converges in L^2 (|G xi|^2 <= const |xi|^2/sqrt(mu)), and F_alpha(u_n - u) -> 0. QED

## 3. Reduction of Theorem 1 to two positive kernels

From here to Section 5, m = 2/25, a = 25/27, A = 25/52, alpha0 = 3/50 (a parameter of the proof, not the coupling), nu = 499/500.

**Partition.** For s, q != 0 let tau = (|s|-|q|)/(|s|+|q|), u = s.q/(|s||q|),

Y = tau (0.98 - 1.31u + 1.87u^2) + tau^3 (1.75 + 1.75u - 0.49u^2), eta = (1 + Y/sqrt(1+Y^2))/2.

Y changes sign under s <-> q, so eta(s,q) + eta(q,s) = 1. By antisymmetry |xi(s,q)| = |xi(q,s)|, and L is symmetric. Hence T_diag(xi) = 2 int |xi|^2 L eta ds dq. It suffices to prove, for almost every fixed q, that int int phi*(s) phi(t) G(s,t,q) ds dt >= -nu int f(s)|phi(s)|^2 ds with f = L_{mu=0} eta, for all phi. (L_mu >= L_0.) By scaling take |q| = 1, so mu is replaced by mu/|q|^2. Let q = e_z.

**Shift.** With s' = s + Aq and t' = t + Aq (primes dropped below), D = s^2+t^2+lambda s.t + C + mu and L_0 = 2 pi^2 (d s^2 + C)^(1/2). Write s = (s_perp, z), R = |s_perp|, r = |s|, and theta for the angle to q.

Define Q_G(s,t) = s^2+t^2+lambda s.t+C and Q_P(s,t) = Q_G - lambda (z-alpha0)(z'-alpha0). Then (claim 1 checks these identities in exact arithmetic)

- (3.1) Q_G = |t+as|^2 + d s^2 + C.
- (3.2) Q_P = |t + v|^2 + k^2(s), v = a(s_perp, alpha0), k^2(s) >= d s^2 + C_P, C_P = C - alpha0^2 (1+a)^2 > 0.
- (3.3) Q_P = E(s)+E(t)+lambda s_perp.t_perp, E(s) = s^2 + C/2 + lambda alpha0 z - a alpha0^2 >= C/2 - a alpha0^2 - a^2 alpha0^2 > 0.

Put w(r) = (d r^2 + C_P)^(1/2). By (3.1), (3.2) and symmetry in s and t, both Q_G and Q_P are at least w(|s|)^2 and at least w(|t|)^2.

**Sectors.** Expand phi in e^(ik phi). The kernel of G in sector k is G_k(s,t) = int_0^(2pi) cos(k phi)/(X + mu + B cos phi) d phi = (2 pi/rho)(-B/(X+mu+rho))^|k|, with X = s^2+t^2+C+lambda z z', B = lambda R R', rho = ((X+mu)^2-B^2)^(1/2). So |G_k| <= |G_1| for |k| >= 1.

*Sectors |k| >= 1.* |G_1(s,t)| = R R' K_1, and integration by parts in phi gives K_1 = int lambda sin^2 phi/(X+mu+B cos phi)^2 d phi. This decreases in mu, so we may put mu = 0. Then K_1 = 2 pi lambda/(rho(X+rho)).

*Sector k = 0.* Let P be the kernel 1/(Q_P+mu). By (3.3) its azimuthal mean is int_0^inf e^(-x mu) e^(-xE(s)) e^(-xE(t)) 2 pi I_0(x lambda R R') dx. I_0 has a power series in (R R')^2 with positive coefficients, so P_0 is positive semidefinite. Therefore -G_0 <= -G_0 + P_0 as quadratic forms, and -1/(Q_G+mu) + 1/(Q_P+mu) = lambda (z-alpha0)(z'-alpha0)/((Q_G+mu)(Q_P+mu)). So -G_0+P_0 = (z-alpha0)(z'-alpha0) K_0 with K_0 = int lambda/((Q_G+mu)(Q_P+mu)) d phi > 0. Again K_0 decreases in mu and we put mu = 0. Then K_0 = 2 pi lambda (X+Y_P)/(rho_P rho (rho_P+rho)), Y_P = X - lambda(z-alpha0)(z'-alpha0), rho_P = (Y_P^2-B^2)^(1/2).

**Lemma 2 (Schur test).** Let K(s,t) >= 0 be symmetric, f, chi > 0, and int K(s,t) chi(t) dt <= nu f(s) chi(s) almost everywhere. Then int int K|phi(s)||phi(t)| <= nu int f|phi|^2.
*Proof.* |phi(s)phi(t)| <= (chi(t)/chi(s)|phi(s)|^2 + chi(s)/chi(t)|phi(t)|^2)/2. Integrate and use symmetry. QED

For bounded phi with compact support all forms in this section are finite, and Theorem 1 extends to H^(1/2) by continuity. Apply Lemma 2 with K = |z-alpha0||z'-alpha0|K_0, chi = |z-alpha0| g_0/f and with K = R R' K_1, chi = R g_1/f. Let w_0(t) = (z'-alpha0)^2 and w_1(t) = R'^2. Theorem 1 follows from the existence of positive functions g_0, g_1 of (r,theta) with

(3.4)  (T_k g_k)(s) := int K_k(s,t) w_k(t) g_k(t)/f(t) r'^2 sin(theta') dr' dtheta' <= nu g_k(s), for all s, k = 0, 1.

## 4. The certificate and how (3.4) is checked for |s| <= 400

**Form of g.** `cert_stability.json` gives g_k. The half plane (r,theta) is cut into cells. On cells with r < 25, g_k is the polynomial of degree 9 in each variable through given values at 10 x 10 Chebyshev nodes. For r >= 25, g_k = gamma_k(theta)(r/25)^(-11/5), where gamma_k is a polynomial of degree 9 on each of 18 equal angular cells. g_k may jump between cells, which is allowed. Positivity is read off the Chebyshev coefficients (c_00 exceeds the sum of the other moduli).

**Majorant of 1/f.** The cells are refined, and on each refined cell c a polynomial F_c of degree 5 in each variable is fixed with F_c f >= 1 on c. This is proved with interval arithmetic: on each small box the mean value form is used, value at the centre minus half widths times interval bounds of the partial derivatives of F_c f. On the few cells that touch the point s = 0 of the unshifted variable (r = A, theta = 0), where f is not smooth, F_c is a constant and f >= 2 pi^2 (d r_0^2+C)^(1/2) (1 - S/sqrt(1+S^2))/2 is used, with r_0 the lower radius and S the sum of the moduli of the coefficients of Y. Replacing 1/f by F_c only increases T_k g_k.

**Lemma 3 (complex displacement).** Let Q be Q_G or Q_P, let s be real, t real with w = w(|t|), and x, y in R^3 with |x| < w. Then |Q(s, t+x+iy)| >= Q(s,t) ((1-|x|/w)^2 - (|y|/w)^2) whenever the bracket is positive.
*Proof.* By (3.1), (3.2), Q(s,t+x+iy) = |t+v+x|^2 - |y|^2 + k^2 + 2i y.(t+v+x). The number |t+v|^2+k^2 = Q(s,t) is the square of the length of (t+v,k) in R^4, so |t+v+x|^2+k^2 >= (sqrt(Q)-|x|)^2. Hence Re Q(s,t+x+iy) >= Q((1-|x|/sqrt(Q))^2 - |y|^2/Q), and the bracket increases with Q >= w^2. QED

By symmetry the same holds for displacements of s. K_0 and K_1 are integrals over phi of nonnegative multiples of 1/(QQ'). So if one polar coordinate of t becomes complex, K_k is analytic there and |K_k| <= M K_k(s,t_ref) with M = ((1-|x|/w)^2-(|y|/w)^2)^(-2). The displacements are as follows. Moving r by x+iy changes t by a vector with real part |x| and imaginary part |y|. Moving theta by x+iy at radius r gives r(cosh y n(theta+x) + i sinh y n'(theta+x)), with n(theta) = (sin theta, cos theta). The real displacement is at most r(|x|+cosh y-1) and the imaginary one is r|sinh y|. The program covers the ellipse by 24 arcs and takes the worst corner of each arc.

**Lemma 4 (approximation).** Let h be analytic on the ellipse E_rho with foci -1, 1 and half axes (rho+1/rho)/2, (rho-1/rho)/2, continuous up to the boundary, |h| <= M there. (i) There is a polynomial p of degree n with |h-p| <= 2M rho^(-n)/(rho-1) on [-1,1]. (ii) The n point Gauss rule has error at most 8M rho^(-(2n-1))/(rho-1). (iii) Interpolation in n Chebyshev nodes has error at most (1+Lambda_n) 2M rho^(-(n-1))/(rho-1), with Lambda_n <= 1+(2/pi)log n.
*Proof.* (i) The Chebyshev coefficients satisfy |c_j| <= 2M rho^(-j). Sum over j > n. (ii) The rule is exact in degree 2n-1 and has positive weights of sum 2, so the error is at most 4 times the best error. (iii) Interpolation reproduces polynomials of degree n-1 and has norm Lambda_n, for which the stated bound is classical. QED

**Quadrature in t.** On each refined cell with r < R2 (R2 is about 40000) the integral of K_k w_k g_k F_c r^2 sin(theta) is replaced by the tensor Gauss rule with 8 x 8 nodes. The error is split as (I_r - Q_r)I_theta + Q_r(I_theta - Q_theta), so only one coordinate is complex at a time. Lemma 4(ii) bounds each part by h_r h_theta 16 M' rho^(-15)/(rho-1). Here M' is the bound M of Lemma 3 relative to the cell centre (the real displacement in the other coordinate is added) times bounds for the entire factors: Chebyshev coefficients for g_k and F_c, and elementary bounds for w_k, r^2, sin(theta), r^(-11/5). The best rho from a fixed list is used. This gives numbers e_c with |error| <= sum_c e_c K_k(s, centre of c). The integrand is nonnegative, since F_c > 0 (from F_c f >= 1) and g_k > 0.

**The part r' > R2.** For |s| <= S_max, both Q_G and Q_P are at least (r'-a(S_max+alpha0))^2 >= beta^2 r'^2, beta = 1-a(S_max+alpha0)/R2. With 1/f <= 1/(2 pi^2 sqrt(d) r' eta_low) the integral is bounded explicitly. Here eta_low comes from Y >= sum_j c_j u^j - (2/(|s|+1)) sum_i (2i+1) sum_j |c_ij|, with c_j = sum_i c_ij, because 0 <= 1-tau <= 2/(|s|+1) and 1-tau^(2i+1) <= (2i+1)(1-tau).

**All s in a cell.** Let U be the quadrature-exact integral over r' < R2. On a cell S of the s variable put H_i for the computed sums at the nodes and e_i for their error bounds. By Lemma 3 (now for s) and Lemma 4(iii), applied in r and then in theta, |U - I_n U| <= eps sup_S U, with eps computed for each cell. Also sup_S U <= (|I_n H|_coef + Lambda^2 max e_i)/(1-eps), where |.|_coef is the sum of the moduli of the Chebyshev coefficients. g_k is a polynomial on S for r < 25. For r >= 25 its interpolation error in r is bounded by Lemma 4 as well. So on S, T_k g_k - nu g_k is at most

c_00 + sum' |c_ij| + Lambda^2 max e_i + eps sup_S U + (part r' > R2) + (interpolation error of nu g_k),

where c_ij are the Chebyshev coefficients of the node values H_i - nu g_k and sum' omits c_00. The program checks that this is negative on every cell with inner radius below 400. The node ratios H_i/g_k are at most 0.99465 for k = 0 and 0.99324 for k = 1.

## 5. The range |s| >= 400

Let |s| = sigma >= 400, b = 11/5, n = s/sigma. Let K_k^0 be the kernels with C = 0 and alpha0 = 0. They are homogeneous of degree -4. Since C > 0, Q_G >= Q_G^0 := s^2+t^2+lambda s.t, so K_1 <= K_1^0. With Q_P^0 := s^2+t^2+lambda s_perp.t_perp >= (1-a)(sigma^2+r'^2), and C-lambda alpha0^2 > 0,

Q_P >= Q_P^0 - lambda alpha0 (sigma+r') >= Q_P^0 (1-delta), delta = 1.2072 lambda alpha0/((1-a) 400),

because (sigma+r')/(sigma^2+r'^2) <= (1+sqrt 2)/(2 sigma). So K_0 <= K_0^0/(1-delta).

The density w_k g_k F is bounded above by Gamma_k(theta') r'^(1-b) 25^b for r' >= 150, with Gamma_k constant on 540 angular intervals. The program finds Gamma_k from polynomial values plus derivative bounds on sub-boxes, and from the explicit bound beyond R2. For the cells with smaller r' the excess over this profile is integrated separately. Its contribution relative to (sigma/25)^(-b) is at most fac * sigma^(b-4) (1-a r_e/sigma)^(-4) int (excess) r'^(3-b) sin(theta') dr' dtheta', with fac = 2 pi lambda for k = 0 and pi lambda for k = 1, where r_e is the largest radius of these cells. This decreases in sigma, so sigma = 400 is the worst case.

By homogeneity the main part is (sigma/25)^(-b) int Gamma_k(theta') sin(theta') int_0^inf K_k^0(n, x n') x^(3-b) dx dtheta'. So (3.4) for all sigma >= 400 follows from one inequality in theta. The program checks it as in Section 4: Gauss rule on cells in (x,theta') for e^(-5) <= x <= about e^5, explicit bounds for the two ends (with sqrt(Q) >= 1-ax and sqrt(Q) >= x-a), and interpolation in theta. This completes the proof of (3.4) and of Theorem 1.

## 6. Instability

**Trial charges.** Let e be a unit vector and xi(s,q) = e.(s x q) phi(|s|,|q|,u) with phi real and symmetric in |s|, |q|. Then xi is antisymmetric. Average over rotations. The mean of (e.x)(e.y) is x.y/3, and (s x q).(t x q) = |q|^2 s_perp.t_perp. With mu = 0 and phi homogeneous of degree -11/2,

phi(s,q) = (|s||q|)^(-11/4) h(x,theta), x = log(|s|/|q|), h(x,theta) = h(-x,theta), h = 0 for |x| > 12,

put, at |q| = 1, N = 2 int int phi(s) phi(t) R^2 R'^2 K_1(s,t) (measures r^2 sin(theta) dr dtheta, K_1 in the shifted variables) and D_h = int L_0 phi^2 R^2 r^2 sin(theta) dr dtheta.

**Lemma 5.** If N > D_h at mass m, there is a bounded antisymmetric xi, supported in a compact set away from s = 0 and q = 0, with T_diag + T_off < 0 at mu = 0.
*Proof.* Let xi_n be xi times the indicator of |log(|s||q|)| <= n. In T_diag the angular integrals give a constant c > 0 times the integral over log|q| of D_h restricted to the window. By homogeneity T_diag(xi_n) = c n D_h, since for fixed x the variable log|q| runs over an interval of length n. In -T_off the integrand is the same constant times the density of N, restricted to |log(|s||q|)| <= n and |log(|t||q|)| <= n. On the support |x|, |x'| <= 12, so for fixed (x,x') the variable log|q| runs over an interval of length between n-12 and n. So |T_off(xi_n) + c n N| <= 12 c N', where N' is the integral of the modulus of the density of N, which is finite. Hence T(xi_n) <= c n (D_h - N) + 12 c N', which is negative for large n. QED

**Computation.** `cert_instability.json` contains h at m1 = 93/1250: on each of 24 intervals of x in [0,12] a combination of T_i(x) cos(j theta), i <= 5, j <= 8. N is a fourfold integral. It is evaluated with tensor Gauss rules (6 nodes per variable), with errors bounded as in Section 4. In the variable x a displacement x0+iy multiplies s by e^(x0+iy), so the real displacement is at most |s|(e^|x0|-1+1-cos y) and the imaginary one at most |s| e^|x0| sin y. If e_c are the cell error constants, the total error of N/2 is at most 2 sum_c e_c Q(c) + sum_{c,c'} e_c e_c' K_1(c,c'), where Q(c) is the Gauss sum of K_1(centre of c, .) against the density. (First replace the t integral for each real s. The error is at most the integral over s of |density(s)| sum_c' e_c' K_1(s,c'). Then replace the s integral, in this bound and in the main term. This uses that the density is nonnegative, so that its modulus is analytic on each cell and Q(c) is its Gauss sum.) The density is nonnegative because h > 0 on the whole support. The program proves this from the values of h at the centres of 16 x 400 boxes on each interval, minus bounds for the derivatives: |T_i'| <= i^2 and |d cos(j theta)/d theta| <= j. D_h is treated the same way. Its integrand is analytic where 2d cosh x + 2a(1-a) cos(theta) has positive real part, and this is checked. The result is N/D_h >= 1.0028.

*Proof of Theorem 3.* Let xi be as in Lemma 5 for m1, with a1 = 1/(m1+1). For mu -> 0, T_a(xi) at mu converges to its value at mu = 0 by dominated convergence, since xi is bounded with compact support away from the origin. So a -> T_a(xi) at mu = 0 is concave by Lemma 1, is >= 0 at a = 0 and is < 0 at a1. If it were >= 0 at some a > a1, concavity would make it >= 0 at a1. So it is negative for all a in [a1,1), that is for all m <= m1. Fix such m, any alpha and mu = 1. Put xi_l(p) = l^(-3) xi(p/l) for l >= 1 and u_l = G xi_l, so w = 0. Then |xi_l| = |xi|, T_mu(xi_l) = l T_{mu/l^2}(xi), and |u_l|^2 <= const |xi|^2. Hence F_alpha(u_l) = -|u_l|^2 + 3 alpha |xi|^2 + 3 l T_{1/l^2}(xi) -> -infinity while |u_l| stays bounded and u_l != 0. QED

**The 2+1 system.** For N = 2, L = 2 pi^2 (d s^2+mu)^(1/2) and T_off = int xi*(s) xi(t) G(s,t), G = 1/(s^2+t^2+lambda s.t+mu). This threshold is known (arXiv:1201.5740, Theorems 2.2 and 2.3 with Eq. (2.16) at N = 2, which is the function Lambda_2 below). A short derivation follows, to keep the corollary self-contained. As in Section 3, -G is at most its odd part T^-(s,t) = lambda s.t/((s^2+t^2+mu)^2-(lambda s.t)^2), because the even powers in the expansion in s.t are positive semidefinite. Let mu = 0. T^- commutes with rotations, so in each angular momentum its bound can be computed on axially symmetric functions. These are odd in z, and the azimuthal mean of T^-, doubled, acts on the half space z > 0 with a positive kernel. To see positivity, expand in odd powers of s.t = zz' + RR' cos(phi): the azimuthal mean of each odd power is nonnegative when zz' >= 0. Apply Lemma 2 with chi = cos(theta)|t|^(-2). Since chi has angular momentum 1, int T^-(s,t) chi(t) dt = kappa |s| chi(s) with kappa = -2 pi int_{-1}^1 u int_0^inf dx/(1+x^2+2aux) du. With int_0^inf dx/(1+x^2+2x cos psi) = psi/sin psi this gives kappa = 4 pi int_0^1 u arcsin(au)(1-a^2u^2)^(-1/2) du = (4 pi/a^2)(a - sqrt(1-a^2) arcsin a). So T_off >= -Lambda_2 T_diag with

Lambda_2(m) = kappa/(2 pi^2 sqrt d) = (2/(pi a^2)) ( a/sqrt(1-a^2) - arcsin a ).

For mu > 0 the positive kernel decreases and L increases, so the bound persists. If Lambda_2 < 1 the 2+1 system is stable, as in Theorem 2. If Lambda_2 > 1, truncating chi to |log|t|| <= n and rescaling as above gives instability. Lambda_2 increases with a, since Lambda_2 = (2/pi) sum over odd powers of a with positive coefficients (the series of a/sqrt(1-a^2) dominates that of arcsin a term by term, and both start with a). The program finds Lambda_2(0.0735) < 1 - 10^(-5), Lambda_2(0.0734) > 1 + 10^(-5) and Lambda_2(0.0744) < 0.992. With Theorems 2 and 3 this proves Corollary 4. That the stable masses form a half line is the concavity argument: if T_a >= 0 for all xi at one a, then T_{a'} >= 0 at every a' < a, and T_{a'} >= (1-a'/a) 2 pi^2 sqrt(mu)|xi|^2, so F_alpha is bounded below there for every alpha. If F_0 is bounded below at a, then T_a >= 0 for every mu > 0 by Lemma 6. QED

**Lemma 6.** If F_0 is bounded below at mass m then T_mu(xi) >= 0 for every mu > 0.
*Proof.* F_0 is homogeneous of degree 2 under scaling, so bounded below means F_0 >= 0. Let xi be bounded with compact support and w = 0 for the splitting at mu. Then 0 <= F_0(G xi) = -mu|G xi|^2 + 3T_mu(xi). QED

## 7. Rounding and a map of the error bounds

**Interval steps.** The majorant step F_c f >= 1 uses interval arithmetic with outward rounding.

**Large sums with directed rounding.** The sums H_i and their error sums, the sums of Section 5, and N are computed with the processor in the mode "round towards plus infinity". In this mode every +, *, / and square root returns an upper bound of the exact result. An expression built from increasing operations therefore gives an upper bound. A lower bound of x is obtained as minus an upper bound of -x.
- For H_i the program needs upper bounds of K_0 and K_1. It forms upper bounds of the numerator and of minus the denominator. X^2-B^2 and Y^2-B^2 are bounded below in this way, with Y = X - lambda(z-alpha0)(z'-alpha0) expanded so that it has no product of differences. A lower bound of sqrt(v) is v/(upper bound of sqrt(v)). The sums have nonnegative weights, so rounding up in the matrix products gives upper bounds.
- For N the program needs a lower bound. It sums upper bounds of -K_1 against nonnegative weights.
- The mode belongs to one thread, so the program uses one thread. It first compares sums, products, quotients, roots and matrix products in this mode with exact rational values. If the mode is not available it stops with an error.

**Weights.** The weights (Gauss weight, g_k, F_c, w_k and the volume factor) are short products. They are computed twice: in double precision, and in extended precision with other formulas (Gauss nodes refined by Newton steps, Chebyshev recurrences in place of the arccos form). The two agree to 4*10^(-13) of the size of the terms for claim 2, and the program stops if the difference exceeds 10^(-12) (10^(-11) for claim 4). It then uses the larger value plus 10^(-12) of the size of the terms for claim 2, and the smaller value reduced by 10^(-11) for claim 4. D_h is summed in extended precision.

**Short scalar computations.** The bounds e_c, the constants a, A, C, lambda, the nodes s and the final sums of at most 100 coefficients per cell are computed in double precision. They have fewer than 10^3 operations each and condition numbers below 10^3, so their relative errors are below 10^(-10). They are covered by factors 1+10^(-9) and 1-10^(-9). The smallest relative margin in any inequality is above 0.001. This last step is an estimate by hand and not an interval computation.

**Map of the error bounds.** Every line of the code for these bounds was compared with its derivation.

| Function in `verify.py` | Bound | Justification |
|---|---|---|
| `Mfac`, `Mfac_x` | growth of K at complex points | Lemma 3, worst corner of each of 24 arcs |
| `quad_err` | cell constants e_c | Lemma 4(ii), factor 16 = 8 times 2 (length of the other interval) |
| `interp_eps`, `leb` | interpolation in s | Lemma 4(iii) |
| `far` in `supersolution` | part r' > R2 | Section 4, "The part r' > R2" |
| `Sup`, `eg` in `supersolution` | sup of U, interpolation of r^(-11/5) | Section 4, "All s in a cell" |
| `Ylow`, `etaf` | lower bound of eta for large radius | Section 4, 1-tau <= 2/(|s|+1) |
| `scaling_tail` | profile, excess and ends | Section 5 |
| `b_`, `eN`, `eD` in `trial_value` | errors of N and D_h | Section 6, "Computation" |

The program `src/audit.py` compares these bounds with true errors, which it finds from finer rules. It checks single cells, random points s and random complex points. All bounds hold in every test (`runs/audit_stability.txt`, `runs/audit_trial.txt`). This is a test of the code and not a part of the proof.

## 8. What is new, and what stays open

- Closest earlier results: public issue #5338 on this problem (posted the same day, before this work) claims stability for m >= 1/10. arXiv:1201.5740, Theorem 2.2, gives m > m*(3) at N = 3, where m*(3) is the root of 2 Lambda_2(m) = 1 (its Eq. (2.16)). The program recomputes this root as 0.1890. Issues #3286 and #3324 on PC-4071 give m >= 5/18 and m >= 2/9 for all N.
- Priority for the stated task m = 0.1 belongs to #5338. New here: stability for 0.08 <= m < 0.1, instability for 0.0735 < m <= 0.0744 (a proof that the 3+1 critical mass lies strictly above the 2+1 one), and the two sided bound 0.0744 <= m_c(3+1) <= 0.08.
- Numerical work (arXiv:1006.4720) puts the threshold at mass ratio 13.384, m = 0.0747, in the sector of angular momentum 1 and even parity. This is inside the proved interval.
- Shared ingredients: a partition of the diagonal by antisymmetry (arXiv:1609.08342, #3286, #3324, #5338) and concavity in a (also used in #5338, proved independently in Lemma 1).
- arXiv:1201.5740 states after Theorem 2.3: "When N>2 the problem remains open: no rigorous result is available for m*(2)<m<m*(N)." A later sentence in J. Phys. A 49 (2016) 105301 (seen only in search and page summaries) says that the 3+1 system is rigorously known to be stable at least for the mass ratios of the 2+1 system. Taken literally this contradicts Theorem 3 between mass ratios 13.4409 and about 13.607, and also the numerical threshold 13.384. An open copy of the preprint exists in the SISSA repository, but its server certificate had expired and the text was not read. No proof here uses this sentence. The theorems of arXiv:1201.5740 do not support it.
- Open: the interval 0.0744 < m < 0.08. A partition shared by all sectors stops working near m = 0.079 in floating point tests, so a sharper bound needs a partition that depends on the angular momentum.
