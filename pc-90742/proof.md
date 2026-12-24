# Every subextremal Kerr-de Sitter black hole with a != 0 has a scalar mode with -kappa_-/2 < Im sigma < 0

## 0. Setting and results

**Notation.** Lambda > 0, m > 0, a != 0, and mu(r) = (r^2+a^2)(1 - Lambda r^2/3) - 2mr has four distinct real roots
r^- < 0 < rC < re < rc. We write alpha = Lambda a^2/3 and b = 1 + alpha. For the polar angle theta put y = cos(theta), q = 1 - y^2 and
c = 1 + alpha y^2 = b - alpha q. J(r) = 2(r-re)/(rc-re) - 1, so J(re) = -1 and J(rc) = 1. The star coordinates are t_* = t - T(r) and
phi_* = phi - Phi(r) with T' = (r^2+a^2) b J/mu and Phi' = a b J/mu. A number sigma is a quasinormal mode if Box_g(e^{-i sigma t_*} u) = 0 for some
nonzero u(r, theta, phi_*) that is smooth on [re-eps, rc+eps] x S^2 for some eps > 0 with re - eps > rC. The surface gravity of the Cauchy horizon is
kappa_- = |mu'(rC)|/(2b(rC^2+a^2)).

The reflection (a, phi) -> (-a, -phi) is an isometry which maps modes to modes and leaves kappa_- unchanged. So we assume **a > 0**.

mu has no r^3 term, so its roots have sum zero, and the second elementary symmetric function of the roots is -(1/2)(sum of squares) < 0. This
function equals -(1-alpha)·3/Lambda. Hence **0 < alpha < 1**.

**Theorem 1 (equatorial orbit).** There are r0 in (re, rc) and l > 0 such that, with L = l + a, A = 1 + Lambda l^2/3 and X(r) = r^2 - a l,

    F(r) := X(r)^2 - l^2 mu(r) = A r (r + 2 r0)(r - r0)^2.                                          (0.1)

Moreover X(rC) < 0, X(re) > 0, X(r0) > 0, X(rc) > 0. The quantity

    lambda = sqrt(3A) (r0^2 - a l)/(b r0 l L)                                                         (0.2)

is positive. (It is the Lyapunov exponent of the co-rotating equatorial photon orbit, formula (4.40) of Dias, Eperon, Reall and Santos, arXiv:1801.09694, who also have the factorisation (0.1) as their (4.36).)

**Theorem 2 (inequality).** lambda < kappa_- for every subextremal triple with a != 0.

**Theorem 3 (transport theorem).** This is a statement on a class of singularly perturbed transport operators. See Section 3.

**Theorem 4 (exact modes).** Fix a subextremal triple with a > 0 and integers j, j' >= 0. There are k0 and C such that for every integer k >= k0 there is
a quasinormal mode sigma_k with azimuthal number k and

    | sigma_k - k/L - lambda ( (j' + 1/2) - i (j + 1/2) ) | <= C/k.

**Theorem 5 (answer to the question).** For every subextremal triple (Lambda, m, a) with Lambda > 0, m > 0, a != 0 there are infinitely many quasinormal modes sigma
with -kappa_-/2 < Im sigma < 0.

*Proof of Theorem 5 from Theorems 2 and 4.* Take j = j' = 0. Then Im sigma_k -> -lambda/2 as k -> infinity, and -kappa_-/2 < -lambda/2 < 0. So
sigma_k lies in the open strip for all large k. The real parts tend to infinity because L > 0, so infinitely many of these modes are distinct. []

The parameters are fixed throughout. The constants k0 and C depend on them, and no uniformity near extremality is claimed or needed.

## 1. The equatorial orbit (proof of Theorem 1) and two monotonicity lemmas

**Existence.** On [re, rc] let l(r) = r^2/(a + sqrt(mu(r))). Near re and rc the function sqrt(mu) behaves like a positive constant times the square
root of the distance to the end. So l'(r) -> -infinity as r -> re and l'(r) -> +infinity as r -> rc. Hence the minimum of l over [re, rc] is attained at an
interior point r0. Put l = l(r0) > 0. Then

    X - l sqrt(mu) = r^2 - l (a + sqrt(mu)) = (a + sqrt(mu)) (l(r) - l) >= 0 on [re, rc], with equality at r0.

So X(r0) = l sqrt(mu(r0)) > 0, and X - l sqrt(mu), which is smooth near r0, has a zero of order at least 2 at r0. The other factor X + l sqrt(mu) is positive at r0.
Hence F has a zero of order at least 2 at r0.

**Factorisation.** F is a quartic with leading coefficient A = 1 + Lambda l^2/3 and without r^3 term, and F(0) = a^2 l^2 - l^2 a^2 = 0. Its roots are 0, r0, r0
and a fourth root, and their sum is 0. So the fourth root is -2 r0. This is (0.1). Comparing the coefficients of r^2 gives

    3 A r0^2 = 2 a l + (1 - alpha) l^2.                                                                (1.1)

**Signs.** F > 0 on (0, infinity) except at r0. At a positive zero of X we have l^2 mu = -F <= 0. The only positive zero of X is sqrt(a l), and
X(r0) > 0 gives sqrt(a l) < r0 < rc. So F(sqrt(al)) > 0 and mu(sqrt(al)) < 0. The set where mu < 0 in (0, rc) is (rC, re). Hence rC < sqrt(a l) < re < r0.
X is increasing on (0, infinity), so X(rC) < 0 and X > 0 on [re, infinity). In particular lambda > 0. Theorem 1 is proved. []

**Lemma 1.1.** On (re, r0) the function F/mu has negative derivative, and on (r0, rc) it has positive derivative.

*Proof.* F/mu >= 0 on (re, rc), it vanishes only at r0, and it tends to +infinity at both ends, since F(re), F(rc) > 0. Suppose (F/mu)'(r1) = 0 with r1 != r0 and let
kap = F(r1)/mu(r1) > 0. The quartic F_1 = F - kap mu has a zero of order at least 2 at r1. It is positive at re and rc, and F_1(r0) = -kap mu(r0) < 0. So the
number of its zeros with multiplicity is odd in (re, r0) and odd in (r0, rc). One of these intervals contains r1, so it contains at least 3 zeros. In total F_1 has at least 4 zeros in
(re, rc), all positive. F_1 has leading coefficient A + kap Lambda/3 > 0, so it is a quartic with exactly these zeros. It has no r^3 term, so the zeros have sum 0. This is a contradiction. So (F/mu)' has no zero in (re, rc)
other than r0, and the signs follow from the behaviour at the ends. []

**Lemma 1.2.** For all q,

    (L - a q)^2 - l^2 q (b - alpha q) = (1 - q)(L^2 - (a^2 + alpha l^2) q),                            (1.2)

one has L^2 - a^2 - alpha l^2 = 3 A r0^2 > 0, and (L - a q)^2/(q (b - alpha q)) has negative derivative on (0, 1].

*Proof.* Both sides of (1.2) are polynomials in q. The constant terms are L^2, the coefficients of q^2 are a^2 + alpha l^2, and both sides vanish at q = 1 because
L - a = l and b - alpha = 1. So they agree. Next, L^2 - a^2 - alpha l^2 = 2 a l + (1-alpha) l^2, which is 3 A r0^2 by (1.1). The logarithmic derivative of the last function is
-2a/(L - a q) - 1/q + alpha/(b - alpha q). On (0,1] we have L - a q >= l > 0, b - alpha q >= 1 and alpha < 1 <= 1/q, so it is negative. []

## 2. The inequality lambda < kappa_- (proof of Theorem 2)

**Reduction to two variables.** Under r -> r/r0 with a, m, l scaled in the same way and Lambda r0^2 fixed, lambda and kappa_- scale by the same factor. So let r0 = 1. Put

    x = rC in (0,1),   qq = sqrt(A) > 1,   s = sqrt(x(x+2)),   g = (1-x) s,   Y = a l.

By (0.1), F(x) = A g^2, and X(x) = x^2 - Y < 0, so X(x) = -qq g and Y = x^2 + qq g. By Theorem 1, sqrt(Y) < re < 1, so x^2 < Y < 1.
Differentiate l^2 mu = X^2 - F at x. With g g' = (1-x)(1 - 2x - 2x^2) this gives l^2 mu'(x) = 2 X(x) 2x - 2 A g g' = -2 qq g (2x + qq g'). Since mu'(rC) < 0,

    b kappa_- = qq g (2x + qq g')/(l^2 (x^2 + a^2)),    b lambda = sqrt3 qq (1 - Y)/(l L).

Multiply lambda < kappa_- by the positive number a b l^2 (x^2+a^2) L/qq and use a l = Y and a L = a^2 + Y. The claim is equivalent to

    sqrt3 (1-Y) Y (x^2 + a^2) < (a^2 + Y) W,    W = 2xg + qq (1-x)(1 - 2x - 2x^2),

that is, to a^2 [W - sqrt3 (1-Y) Y] + Y [W - sqrt3 (1-Y) x^2] > 0. Since 0 < x^2 < Y < 1, the second bracket is at least the first. So it is enough to show

    W > sqrt3 (1-Y) Y.                                                                                  (2.1)

**New variables.** Let c = 1 + x in (1,2), so s = sqrt(c^2-1), and D = 2 - c = 1 - x in (0,1). Put v = c - qq s. Then Y = x^2 + D(c - v) = 1 - D v, because x^2 + (1-x)(1+x) = 1.
From Y < 1 we get v > 0, and from qq > 1 we get v < w := c - s. The number w = 1/(c+s) decreases from 1 to 2 - sqrt3 as c goes from 1 to 2. So w is in (2 - sqrt3, 1), and
c = (w + 1/w)/2, s = (1/w - w)/2. Substituting qq = (c-v)/s gives the identity

    (s/D) (W - sqrt3 (1-Y) Y) = G(v) := D + v (2c^2 - 2c - 1) - sqrt3 s v (1 - D v).

Indeed (s/D) W = 2x s^2 + (c-v)(1 + 2c - 2c^2), and 2(c-1)(c^2-1) + c(1 + 2c - 2c^2) = 2 - c = D. The identity is also checked symbolically by the program.
We show G(v) > 0 for 0 <= v <= w in two steps.

**Step (a): G' < 0 on [0, w].** G'(v) = 2c^2 - 2c - 1 - sqrt3 s (1 - 2Dv) is increasing in v. So it is enough that E := -G'(w) > 0. In terms of w,

    2 w^2 E = A1 + sqrt3 B1,   A1 = -w^4 + 2w^3 + 2w - 1,   B1 = -w(w-1)(w+1)(w^2 - 4w + 2),
    A1^2 - 3 B1^2 = -(w^2 - 4w + 1) P8,
    P8 = 3w^8 - 12w^7 + 2w^6 + 24w^5 - 15w^4 - 8w^3 + 9w^2 - 1.

On (2 - sqrt3, 1) the factor -(w^2 - 4w + 1) is positive, since its roots are 2 +- sqrt3. Exact Sturm counts on [0.267, 1] (a larger interval) give the following.
A1 has exactly one root w1 there, it lies in (0.43, 0.44), and A1 < 0 before and A1 > 0 after it. P8 has exactly one root w2 there, it lies in (0.49, 0.50), and P8 < 0 before and P8 > 0
after it. The sign of B1 on (0,1) is the sign of w^2 - 4w + 2, which is positive for w < 2 - sqrt2 = 0.5857.. and negative for 2 - sqrt2 < w < 1.
- If w < w1, then A1 < 0, B1 > 0 and P8 < 0, so 3 B1^2 > A1^2. Hence sqrt3 B1 > |A1| and E > 0.
- If w1 <= w <= 2 - sqrt2, then A1 >= 0 and B1 >= 0. They do not vanish together, since w1 < 0.44 < 2 - sqrt2. Hence E > 0.
- If 2 - sqrt2 < w < 1, then A1 > 0 and P8 > 0, so A1^2 > 3 B1^2. Hence A1 > sqrt3 |B1| and E > 0.

**Step (b): G(w) > 0.** One has 4 G(w) = A2 + sqrt3 B2 with A2 = 2(w-2)(w-1)(w+1) > 0, B2 = (w-3)(w-1)^2(w+1) < 0 and

    A2^2 - 3 B2^2 = -(w-1)^2 (w+1)^2 (w^2 - 4w + 1)(3w^2 - 12w + 11).

The last factor is decreasing for w < 2 and equals 2 at w = 1, so it is positive on (0,1). So A2^2 > 3 B2^2 and G(w) > 0.

By (a) and (b), G(v) > G(w) > 0 for 0 < v < w. This proves (2.1) and Theorem 2. []

## 3. The transport theorem

**Hypotheses.** Let I = [z_-, z_+] with z_- < 0 < z_+, and let U be a complex neighbourhood of I.
- w is holomorphic in U, real on U ∩ R, positive on (z_-, z_+), with w(z_±) = 0, w'(z_-) > 0 > w'(z_+).
- **(C)** 2w - z w' > 0 on I.
- Omega is a compact set in some C^d (the parameters), and e: Omega -> C is continuous.
- B and G are continuous on U x Omega x [0,1] and holomorphic in z. They depend on (z, x, h).
- zeta is 1 or i. If zeta = 1, assume in addition Im B = w beta on I with a bounded function beta.

For x in Omega and h in (0,1] let

    T v = z v' + e v + h ( -(zeta/2) w v'' + B v' + G v ).

Let Pol_n be the space of polynomials in z of degree less than n, with the norm |p| given by the coefficients.

**Theorem 3.** For every integer n0 there are n >= n0, h0 > 0 and C such that for all h in (0, h0] and x in Omega the following holds.
1. For each p in Pol_n there is exactly one pair (v, Q) with v analytic in a neighbourhood of I, Q in Pol_n, T v = Q, and v - p = O(z^n) at z = 0.
2. The map M = M(x, h): Pol_n -> Pol_n, p -> Q, is linear. For fixed h it is continuous in x. In the basis 1, z, ..., z^{n-1} it satisfies |M - diag(e + i)_{0 <= i < n}| <= C h.
3. If det M(x, h) = 0, there is an analytic v != 0 on a neighbourhood of I with T v = 0.

*Remark.* The limit operator z d/dz + e has the eigenfunctions z^i. The second order term is a singular perturbation. The idea is to apply n derivatives. They remove z^0, ..., z^{n-1} and
turn the horizon weight into an integrable one. After this the operator is coercive.

**Proof.** *Order of the choices.* The constants are chosen in this order.
1. The set Omega is given first, with the data w, e, B, G. This fixes sup |B|, sup |B'|, sup |e|, sup |beta| over I x Omega x [0,1], the number c0 = min_I (2w - z w') > 0, and a number c1 > 0 with |w'| >= c1 near both ends.
2. Then a bound h1 for h is fixed (Step 3). It depends only on the data of item 1.
3. Then n >= n0 is fixed, large compared with the data of item 1 (Steps 2, 3 and 4). It does not depend on h in (0, h1] or on x in Omega.
4. Then h0 <= h1 is fixed (Steps 5 and 6). It may depend on n.

C, C1, ... denote constants independent of h and x. They may depend on n. The constant C' in Step 3 is independent of n as well.

*Step 1. The differentiated equation.* Let v be analytic near I and y = v^{(n)}. By the Leibniz rule (z v')^{(n)} = z y' + n y, (w v'')^{(n)} = w y'' + n w' y' + (derivatives of v of order <= n),
(B v')^{(n)} = B y' + (order <= n), (G v)^{(n)} = (order <= n). So if T v = Q in Pol_n, then

    0 = (z + hB) y' + (n + e) y - (zeta h/2)(w y'' + n w' y') + h sum_{i=0}^{n} g_i v^{(i)},   |g_i| <= C on I.       (3.1)

*Step 2. The weight.* On (z_-, z_+) let rho = w^{n-1} exp(-2 int_0^z Im B/w) if zeta = i, and rho = w^{n-1} if zeta = 1. The function Im B/w has at most simple poles at z_±, so near z_± the weight rho is
|z - z_±|^{n-1-nu} times a continuous positive function, with nu = 2 Im B(z_±)/w'(z_±) in the case zeta = i and nu = 0 in the case zeta = 1. The numbers nu are bounded uniformly. We take n so large that all exponents
are at least 2. If zeta = i, then (rho w)'/rho = n w' - 2 Im B, so

    -(ih/2)(w y'' + n w' y') + i h (Im B) y' = -(ih/2) rho^{-1} (rho w y')'.                                (3.2)

If zeta = 1, then -(h/2)(w y'' + n w' y') = -(h/2) rho^{-1}(rho w y')'.

*Step 3. The energy identity.* Multiply (3.1) by rho times the complex conjugate of y, integrate over I and take real parts. All boundary terms vanish, since rho and rho w vanish at z_± and y is analytic there.
Put B^ = z + h Re B. The first order term gives -(1/2) int (rho B^)' |y|^2. The term (3.2) gives Re( (ih/2) int rho w |y'|^2 ) = 0. In the case zeta = 1 the second order term gives
+(h/2) int rho w |y'|^2, and the remaining term is h Re int rho i (Im B) y' y*, which is at most (h/2) int rho w |y'|^2 + (h/2) int rho w beta^2 |y|^2 in absolute value. So in both cases

    int K rho |y|^2 <= h C ||y|| sum_{i=0}^{n} ||v^{(i)}||,    ||f||^2 := int_I rho |f|^2,                   (3.3)

    K = n + Re e - B^'/2 - B^ rho'/(2 rho) - (h/2) w beta^2 [zeta = 1]
      = (n-1)(2w - B^ w')/(2w) + 1/2 + Re e - h Re B'/2 + ( B^ Im B/w [zeta = i], or -(h/2) w beta^2 [zeta = 1] ).

Here we used rho'/rho = ((n-1) w' - 2 Im B)/w for zeta = i and (n-1) w'/w for zeta = 1. Let c0 > 0 be the minimum of 2w - z w' on I. For h <= h1, with h1 independent of n, 2w - B^ w' >= c0/2. Since w is bounded above,
all terms after the first are at least -C'/w with C' independent of n. So K >= ((n-1) c0/4 - C')/w. We fix n >= n0 so large that K >= 1 on (z_-, z_+), and that the condition of Step 2 and the one of Step 4 hold.

*Step 4. A weighted Hardy bound.* Let (S f)(z) = int_0^z f. We claim ||S f|| <= C ||f||. Near z_+ we have w' <= -c1 < 0. If (n-1) c1 > 2 sup |Im B|, then rho'/rho < 0 there, and in the same way rho'/rho > 0 near z_-. On the
remaining compact part of (z_-, z_+), rho'/rho is bounded. So rho(z) <= C rho(t) whenever t lies between 0 and z. By Cauchy-Schwarz

    rho(z) |S f(z)|^2 <= |z| | int_0^z rho(z) |f(t)|^2 dt | <= C |z| int_I rho |f|^2,

and integration in z gives the claim. The same bound rho(z) <= C rho(0) shows ||p|| <= C |p| for polynomials p.

*Step 5. A priori bound.* Let v be analytic near I with T v = Q in Pol_n and Taylor polynomial p in Pol_n at 0. Then v^{(i)} = p^{(i)} + S^{n-i} y for 0 <= i <= n. So (3.3) and Step 4 give ||y||^2 <= h C (||y|| + |p|) ||y||. For h <= h0 this gives

    ||v^{(n)}|| <= C2 h |p|.                                                                                 (3.4)

In particular p = 0 implies y = 0, hence v = 0 and Q = 0.

*Step 6. Local solutions at the ends.* We show: for every Q in Pol_n and v_0 in C there is exactly one analytic v near z_+ with T v = Q and v(z_+) = v_0, and v converges in a disc whose radius is independent of x, and it depends continuously on x. The same
holds at z_-. Put t = z - z_+, v = sum v_i t^i. The coefficient of t^i in T v = Q reads

    (i+1) a_i v_{i+1} = Q_i - R_i(v_0, ..., v_i),    a_i = z_+ + h B(z_+) - (zeta h/2) w'(z_+) i,

where R_i is linear. With w = sum_{s>=1} w_s t^s, z + hB = sum b_s t^s and e + hG = sum e_s t^s, it is

    R_i = -(zeta h/2) sum_{s>=2} w_s (i+2-s)(i+1-s) v_{i+2-s} + sum_{s>=1} b_s (i+1-s) v_{i+1-s} + sum_{s>=0} e_s v_{i-s}.

Since -w'(z_+) > 0, the real part of a_i is at least z_+ - h sup|B| >= z_+/2 for both values of zeta if h0 is small. So a_i != 0 and the v_i are determined uniquely. For fixed h we also have |a_i| >= c (1+i) with c > 0 independent of i and x, because
|a_i| >= z_+/2 for all i and |a_i| grows linearly in i. The coefficients satisfy |w_s|, |b_s|, |e_s| <= C r^{-s} for some r > 0. Suppose |v_u| <= N H^u for u <= i with H >= 2/r. Then
|R_i| <= C N [ i^2 r^{-2} H^{i} + i r^{-1} H^{i} + H^i ] with a new constant C, and dividing by (i+1)|a_i| >= c (1+i)^2 gives |R_i|/((i+1)|a_i|) <= C3 N H^i. For H >= 2 C3 this is at most N H^{i+1}/2. The term Q_i is nonzero only for i < n, and it is at most
c(1+i)^2 N H^{i+1}/2 if N is at least a constant times |v_0| + |Q|. So |v_i| <= N H^i for all i. The series converges for |t| < 1/H, uniformly in x on smaller discs, and each v_i is continuous in x. At z_- the argument is the same after z -> -z, because z_- < 0 < w'(z_-).

*Step 7. Dimension count.* Let V be the space of pairs (v, Q) with Q in Pol_n and v analytic on (z_-, z_+) with T v = Q. The coefficient of v'' does not vanish there, so dim V = n + 2. Let V_± be the subspace of pairs for which v extends analytically to a neighbourhood
of z_±. By Step 6, dim V_± = n + 1. So dim(V_+ ∩ V_-) >= 2(n+1) - (n+2) = n. By Step 5 the map V_+ ∩ V_- -> Pol_n, (v, Q) -> p, is injective. So it is bijective and dim(V_+ ∩ V_-) = n. This proves part 1 and shows that M is well defined and linear.
Part 3 follows: if M p = 0 with p != 0, then the solution v has T v = 0 and v != 0.

*Step 8. Continuity.* Fix h. A pair in V is determined by (v(0), v'(0), Q) in C^{n+2}, through an ordinary differential equation with coefficients continuous in x and with nonvanishing leading coefficient near 0. For (v_0, Q) let E_±(v_0, Q) in C^{n+2} be the data at 0 of the solution of
Step 6 at z_±. By Step 6 and by continuous dependence for ordinary differential equations on compact subintervals of (z_-, z_+), E_± is continuous in x. The map (f, f') -> E_+ f - E_- f' from C^{2n+2} to C^{n+2} has kernel isomorphic to V_+ ∩ V_-, of dimension n. So it is onto for every x in Omega, and its kernel has a basis that is locally
continuous in x (Cramer's rule). The Taylor polynomial p at the ordinary point 0 is a continuous function of these data and of x. So both (v,Q) -> p and (v,Q) -> Q are given by matrices continuous in x, the first one is invertible, and M is continuous.

*Step 9. The size of M.* Choose real functions chi_0, ..., chi_{n-1} in C_c^infinity((z_-, z_+)) with int chi_i z^u dz = 1 if i = u and 0 otherwise (u < n). They exist because 1, z, ..., z^{n-1} are linearly independent on any interval. The coefficient of z^i in Q is int chi_i Q = int chi_i T v. Write v = p + f with f = S^n y. On the
union of the supports of the chi_i the weight rho is bounded below, so Step 4 and (3.4) give an L^2 norm of f there of at most C h |p|. Now T v = (z d/dz + e) p + (z d/dz + e) f + h(-(zeta/2) w d^2/dz^2 + B d/dz + G)(p + f). We integrate against chi_i and move all derivatives of f to chi_i and to the coefficients. The f terms and the h terms contribute at most C h |p|. The first term is the polynomial
(z d/dz + e) p, whose i-th coefficient is (i + e) p_i. This proves part 2. []

## 4. Separation and reduction to the transport theorem

**Separation.** For psi = e^{-i omega t + i k phi} R(r) S(y) a direct computation with the metric gives

    Sigma Box_g psi/psi = [ (mu R')' + b^2 P^2 R/mu ]/R + [ (c q S')' - b^2 (k - a omega q)^2 S/(c q) ]/S,   P = (r^2+a^2) omega - a k,

with Sigma = r^2 + a^2 y^2, where the primes are derivatives in r and y. (The program checks the inverse metric, the determinant and the potentials symbolically.) So Box_g psi = 0 on (re, rc) x S^2 if for some constant K

    (mu R')' + (b^2 P^2/mu - K) R = 0,                                                                (4.1)
    (c q S')' - b^2 (k - a omega q)^2 S/(c q) + K S = 0.                                              (4.2)

**Scaling.** Let k >= 1 be an integer, h = 1/k, and let x = (delta, tau) in C^2 be the unknowns, with

    omega = k/L + delta,    K = k^2 b^2 l^2/L^2 + k tau.                                              (4.3)

Let V(r) = (b/L)(r - r0) sqrt(A r (r + 2 r0)). This is analytic for r > 0, and V^2 = (b/L)^2 F. Let V_a(y) = (b/L) y sqrt(L^2 - (a^2 + alpha l^2) q). By Lemma 1.2 it is analytic near [-1,1], and by (1.2)
V_a^2 = (b/L)^2 [ (L - a q)^2 - l^2 q c ]. The derivatives at r0 and at y = 0 are equal, by Lemma 1.2:

    V'(r0) = V_a'(0) = lambda_0 := (b/L) sqrt(3A) r0.                                                 (4.4)

**Radial equation.** Let V_1 = b delta (r^2+a^2) J and put R = exp( i int_{r0}^r (kV + V_1)/mu ) v. Then (4.1) becomes

    (mu v')' + 2i (kV + V_1) v' + [ i (kV + V_1)' + (b^2 P^2 - (kV+V_1)^2)/mu - K ] v = 0.

We have P = (k/L) X + delta (r^2+a^2) and b^2 (k/L)^2 (X^2 - F)/mu = k^2 b^2 l^2/L^2, which cancels the leading part of K. After division by 2ik the equation reads

    V v' + E v + h ( -(i/2)(mu v')' + V_1 v' + G_0 v ) = 0,                                           (4.5)
    E = V'/2 - i b^2 delta (r^2+a^2) (X - (L/b) V J)/(L mu) + i tau/2,
    G_0 = V_1'/2 - (i/2) b^2 delta^2 (r^2+a^2)^2 (1 - J^2)/mu.

E and G_0 are analytic near [re, rc]. Indeed (L/b) V = sqrt(F) = |X| = X at rc and (L/b) V = -sqrt(F) = -X at re, because mu = 0 there and X > 0. So X - (L/b) V J vanishes at both horizons, and 1 - J^2 does too, while mu has simple zeros.

**Angular equation.** Put S = exp( -k int_0^y V_a/(c q) ) v. Then (4.2) becomes (c q v')' - 2k V_a v' + [ -k V_a' + k^2 V_a^2/(c q) - b^2 (k - a omega q)^2/(c q) + K ] v = 0. Since k - a omega q = (k/L)(L - a q) - a delta q, the terms of order k^2 cancel.
After division by -2k the equation reads

    V_a v' + E_a v + h ( -(1/2)(c q v')' + G_a v ) = 0,                                               (4.6)
    E_a = V_a'/2 - b^2 a delta (1 - a q/L)/c - tau/2,    G_a = b^2 a^2 delta^2 q/(2c).

**Linearising coordinates.** For r near [re, rc] let z(r) = (r - r0) exp int_{r0}^r ( lambda_0/V(s) - 1/(s - r0) ) ds. The integrand is analytic, z is analytic and real, and V dz/dr = lambda_0 z. Since V/(r - r0) > 0 and z/(r - r0) > 0, dz/dr > 0. So z is an analytic coordinate near
[re, rc], it maps this interval onto some [z_-, z_+] with z_- < 0 < z_+, and V d/dr = lambda_0 z d/dz. In the same way V_a gives a coordinate z near [-1, 1].

We divide (4.5) and (4.6) by lambda_0 and use z. The second order terms become

    w v_zz + w~ v_z   with   w = mu (dz/dr)^2/lambda_0   (radial),   w = c q (dz/dy)^2/lambda_0   (angular),

and with real analytic functions w~. Here w > 0 inside and w has simple zeros at the ends with the required signs, since mu'(re) > 0 > mu'(rc), and c q = c (1 - y^2) has the same property.

*Condition (C).* In the radial case w/z^2 = lambda_0 mu/V^2 = lambda_0 (L/b)^2 mu/F for z != 0. We have 2w - z w' = -z^3 d(w/z^2)/dz. By Lemma 1.1 the derivative of mu/F has the sign opposite to that of r - r0, hence to that of z. So 2w - z w' > 0 at interior points z != 0. At z = 0 its value is 2w(0) > 0, and
at the ends it is -z_± w'(z_±) > 0. In the angular case w/z^2 = lambda_0 c q/V_a^2, and V_a^2/(c q) = (b/L)^2 [ (L - a q)^2/(q c) - l^2 ]. By Lemma 1.2 this has negative derivative in q. Since dq/dy = -2y, V_a^2/(cq) has a y-derivative with the sign of y for 0 < |y| < 1. So (C) holds in the same way.

*Constant zeroth order term.* Let E^ be E/lambda_0 or E_a/lambda_0 as a function of z, and e = E^(0). Put v = v_0 f with v_0(z) = exp( - int_0^z (E^(s) - E^(0))/s ds ). This is analytic without zeros near the interval, and continuous in (delta, tau). Then z v' + E^ v = v_0 (z f' + e f), and
w v'' + w~ v' = v_0 [ w f'' + (w~ + 2w v_0'/v_0) f' + (w v_0''/v_0 + w~ v_0'/v_0) f ]. So after division by v_0 both equations have the form T f = 0 of Section 3, with

    radial:   zeta = i,  B = -(i/2)(w~ + 2w v_0'/v_0) + V_1 (dz/dr)/lambda_0,
    angular:  zeta = 1,  B = -(1/2)(w~ + 2w v_0'/v_0),  so Im B = -w Im(v_0'/v_0).

The functions G are analytic in z and polynomial or exponential expressions in (delta, tau), so they are continuous. All hypotheses of Theorem 3 hold for (delta, tau) in any compact set Omega.

**The symbols.** Let e_r and e_a be the constants e of the two problems. Write Y0 = (r0^2+a^2) l^2/X(r0). At r0 we have V = 0 and X(r0)/mu(r0) = l^2/X(r0). At y = 0 we have q = c = 1 and 1 - a/L = l/L. So

    e_r = 1/2 - i b^2 Y0 delta/(lambda_0 L) + i tau/(2 lambda_0),
    e_a = 1/2 - b^2 a l delta/(lambda_0 L) - tau/(2 lambda_0).                                        (4.7)

**Lemma 4.1.** The map (delta, tau) -> (e_r, e_a) is an affine bijection of C^2. The equations e_r = -j, e_a = -j' have the unique solution with

    delta = lambda ( (j' + 1/2) - i (j + 1/2) ).

*Proof.* The determinant of the linear part is i b^2 (Y0 + a l)/(2 lambda_0^2 L), which is not zero because Y0, a, l > 0. From e_a = -j' we get tau = lambda_0 (2j'+1) - 2 b^2 a l delta/L. Inserting this into e_r = -j gives
i b^2 (Y0 + a l) delta/(lambda_0 L) = (j + 1/2) + i (j' + 1/2), so delta = (lambda_0 L/(b^2 (Y0 + a l))) ( (j' + 1/2) - i (j + 1/2) ). Moreover

    (Y0 + a l) X(r0) = (r0^2 + a^2) l^2 + a l (r0^2 - a l) = l r0^2 (l + a) = l r0^2 L,

so lambda_0 L/(b^2 (Y0 + a l)) = sqrt(3A) r0 X(r0)/(b l r0^2 L) = lambda by (0.2). []

## 5. Exact modes (proof of Theorem 4)

Fix j, j' >= 0. Let x0 = (delta_0, tau_0) be the solution of Lemma 4.1. Let Omega be a closed ball around x0 so small that |e_r + j| <= 1/2 and |e_a + j'| <= 1/2 on Omega. Apply Theorem 3 to the radial and to the angular problem with this Omega and with n > max(j, j') (n may differ in the two problems). Let M_r and M_a be the two matrices. By part 2

    det M_r = prod_{i<n} (e_r + i) + O(h),    det M_a = prod_{i<n} (e_a + i) + O(h),   uniformly on Omega,

and both are continuous on Omega for fixed h. On Omega we have |e_r + i| >= 1/2 for i != j and |e_a + i| >= 1/2 for i != j'. So

    D_r := det M_r/prod_{i != j}(e_r + i) = (e_r + j) + s_r,    D_a := det M_a/prod_{i != j'}(e_a + i) = (e_a + j') + s_a,

with continuous functions s_r, s_a on Omega bounded by C h. Let Z be the linear part of the affine map (4.7), so (e_r + j, e_a + j') = Z (x - x0). The equations D_r = D_a = 0 are equivalent to x = x0 - Z^{-1}(s_r(x), s_a(x)). For h small the right side is a continuous map of the closed ball of radius C4 h around x0, contained in Omega, into itself. By
Brouwer's fixed point theorem there is a solution x_k = (delta_k, tau_k) with |x_k - x0| <= C4/k. This holds for every integer k >= k0.

At x_k both determinants vanish. By part 3 of Theorem 3 there are nonzero solutions f_r and f_a, analytic near the closed intervals. So with omega = k/L + delta_k and K = k^2 b^2 l^2/L^2 + k tau_k we get nonzero solutions R of (4.1) on (re, rc) and S of (4.2) on (-1,1) of the form

    R = exp( i int_{r0}^r (kV + V_1)/mu ) v_r,    S = exp( -k int_0^y V_a/(c q) ) v_a,

with v_r analytic near [re, rc] and v_a analytic near [-1,1].

**Regularity on the sphere.** At y = ±1 we have q = 0, V_a = ±b and c = b, so V_a/c = y there. Hence V_a/(c q) - y/(1-y^2) is analytic near [-1,1], and S = (1-y^2)^{k/2} S_1(y) with S_1 analytic near [-1,1]. So S e^{ik phi} = (sin(theta) e^{i phi})^k S_1(cos(theta)) is a smooth function on S^2.

**Regularity at the horizons.** On (re, rc) we have t = t_* + T and phi = phi_* + Phi, so e^{-i omega t + i k phi} R = e^{-i omega t_*} e^{i k phi_*} u_1(r) with u_1 = exp( -i omega T + i k Phi ) R. Since omega T' - k Phi' = b J P/mu,

    u_1 = const · exp( i int_{r0}^r (kV + V_1 - b J P)/mu ) v_r,    kV + V_1 - b J P = (k b/L) ( (L/b) V - J X ).

The last bracket vanishes at re and rc, as shown after (4.5). So the integrand is analytic near [re, rc], and u_1 extends to a nonzero analytic function on [re - eps, rc + eps] for some eps > 0 with re - eps > rC.

**Conclusion.** Let u(r, theta, phi_*) = u_1(r) S(cos(theta)) e^{i k phi_*}. It is nonzero and smooth on [re - eps, rc + eps] x S^2. In the coordinates (t_*, r, theta, phi_*) the metric is analytic across the horizons, so Box_g( e^{-i omega t_*} u ) is analytic in r on [re - eps, rc + eps] for each fixed theta in (0, pi). It vanishes for r in (re, rc), hence for all r, and by continuity
also at the poles. So sigma_k = omega is a quasinormal mode in the sense of Section 0, and |sigma_k - k/L - delta_0| <= C4/k. This is Theorem 4. []

## 6. Remarks

1. **What is used.** Theorem 5 needs only j = j' = 0. No numerical computation enters the proof except the two exact Sturm counts in Section 2, step (a), which use integer arithmetic. No result from the literature is used except Brouwer's theorem and textbook facts on linear ordinary differential equations.
2. **Consequence for beta.** With beta = inf{ -Im sigma/kappa_- : sigma a quasinormal mode, Im sigma < 0 }, Theorems 2 and 4 give beta <= lambda/(2 kappa_-) < 1/2 for every subextremal triple with a != 0.
3. **Known heuristics.** Dias, Eperon, Reall and Santos (arXiv:1801.09694, Section IV.2) gave the formula for lambda, the WKB frequencies, a plot which shows lambda/(2 kappa_-) <= 1/2, and the remark that corrections are small for large azimuthal number at fixed parameters. The idea to fix the background and let k tend to infinity is theirs. The proofs of
the inequality and of the existence of exact modes are what is new here.
4. **Classical theorems of the same type.** Theorem 4 has the form known for Schroedinger operators -h^2 Delta + V(x) near a nondegenerate critical point of V. There the resonances form a lattice E_0 - ih sum_j lambda_j (1/2 + alpha_j) up to o(h). According to the introduction of Bony, Fujiie, Ramond and Zerzeri (arXiv:1610.06384), this was proved for globally analytic
V by Sjoestrand for a general nondegenerate critical point and by Briet, Combes and Duclos under a virial condition, and it was extended to larger discs by Kaidi and Kerdelhue. We know these older papers only through that description. These theorems do not apply directly here, for three reasons. They concern operators on R^n whose
resonances are defined by analytic distortion at infinity, while here the ends are horizons and the condition is smoothness across them. Their spectral parameter enters linearly, while omega enters (4.1) and (4.2) quadratically and through k. The problem here consists of two equations coupled by the separation constant K. Theorem 3 is a self-contained replacement.
5. **Relation to rigorous work on black holes.** Dyatlov (arXiv:1101.1260) proved a quantisation condition for small a. He names as an obstacle for large a that the values omega_± in his Proposition 4.2 must be nonzero. For the equatorial modes used here Theorem 1 shows X(re), X(rc) > 0, which gives P != 0 at both horizons. Dyatlov (arXiv:1305.1723) proved a Weyl law under a pinching condition, which fails near extremality for small Lambda.
6. **What stays open.** Uniformity near extremality, gravitational perturbations, and generic blow-up in H^1_loc at the Cauchy horizon for nonlinear or linear waves are not treated.
