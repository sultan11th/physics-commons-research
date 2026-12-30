# Permutation descents do not count the critical couplings of a gyroscopic chain

## 0. Statement

Let n = 2m, let a_1,...,a_n > 0 with product 1, and define for u in [0,inf)^(n-1)

    p_0 = 1,  p_1 = t + a_1,  p_j = (t + a_j) p_(j-1) - t u_(j-1) p_(j-2)   (2 <= j <= n).

A profile u is *critical* if p_n = (t-1)^n. F_a(u) lists the coefficients of t,...,t^(n-1) of p_n. The order a is *admissible* if a_1...a_(2i) is not 1 for 1 <= i < m. For an admissible order, S is the set of i < m with a_1...a_(2i) > 1, and A_m(S) is the number of permutations of 1..m with descent set S. The question is whether every admissible order has exactly A_m(S) critical profiles u > 0, all with det DF_a(u) not 0.

**Answer: no.** Both parts of the claim fail, and they fail for every m >= 4.

For 1 <= i < m let N(m,i) be the number of i-element subsets B of {1,...,m} with

    sum over j in B of cos((2j-1) pi / (2m))  <  0.

**Theorem 1 (splitting).** Let k = 2i and l = n-k with 1 <= i < m. Let L° = (a_1,...,a_k) and R° = (a_(k+1),...,a_n) be positive with product 1 each. Let L° have a critical profile u_L° > 0 and R° a critical profile u_R° > 0, both with nonsingular Jacobian. For P > 0 let a(P) be the order (L°,R°) with a_k replaced by P a_k and a_(k+1) replaced by a_(k+1)/P. Then there is eps > 0 such that for every P in (1-eps,1) and for every P in (1,1+eps) the order a(P) has at least N(m,i) different critical profiles u > 0 with det DF_(a(P))(u) not 0.

**Theorem 2 (the count fails for every m >= 4).** Let m >= 2 and 1 <= i < m. There is a nonempty open set of admissible orders (open in {a > 0, product 1}) with S empty, so A_m(S) = 1, that have at least N(m,i) critical profiles u > 0 with nonsingular Jacobian. Moreover N(m,1) = floor(m/2), which is at least 2 for m >= 4, and N(m,i) >= C(m-2,i-1)/2. Hence for i = floor(m/2) the number of profiles is at least 2^(m-2)/(2(m-1)), while the claimed number is 1. This last bound shows the exponential growth for large m. It is below 2 for m <= 6, where N(m,1) = floor(m/2) and the exact values N(4,2) = 2, N(5,2) = 4, N(6,3) = 9 are the useful ones.

**Theorem 3 (regularity fails for every m >= 4).** For every m >= 4 there is an admissible order with S empty that has a critical profile u > 0 with det DF_a(u) = 0.

**Theorem 4 (explicit counterexamples, by exact computation).**
(a) n = 8, a = (2,4,1/4,1,2,2,1/4,1/2): S = {1,2,3}, A_4(S) = 1, at least three critical profiles u > 0, with Jacobian signs +, +, -.
(b) Some admissible order with n = 8 and S = {1,2,3} has a critical profile u > 0 with singular Jacobian.
(c) n = 10, a = (1/2,1/2,1/2,198/25,25/792,2,2,2,2,2): S empty, A_5(S) = 1, at least 4 critical profiles.
(d) n = 12, a = (1/2,1/2,1/2,1/2,1/2,3996/125,125/3996,2,2,2,2,2): S empty, A_6(S) = 1, at least 9 critical profiles.
All profiles in (a), (c), (d) have nonsingular Jacobian.

Theorem 4(a) alone answers the question. Theorems 1 to 3 do not use a computer, and they do not use the degree theorem of the proposal note.

## 1. Preliminaries

**1.1 Subchains.** For a block of consecutive coordinates with its inner links, the polynomial defined by the recursion is the determinant of the tridiagonal matrix with diagonal t + a_j and products t u_j of opposite off-diagonal entries. It is therefore unchanged when the block is reversed. Write r_j for the polynomial of the block j,...,n, with r_(n+1) = 1. Expanding the determinant along the link k gives, for 1 <= k < n,

    p_n = p_k r_(k+1) - t u_k p_(k-1) r_(k+2).                                    (1)

Hence dp_n/du_k = -t p_(k-1) r_(k+2). The constant coefficient of p_n is the product of all a_j, and p_n is monic of degree n.

**1.2 Inversion.** Put a'_j = 1/a_j and u'_j = u_j/(a_j a_(j+1)), and let p'_j be the polynomials for (a',u'). Then p'_j(t) = t^j p_j(1/t)/(a_1...a_j). This is clear for j = 0, 1. If it holds up to j-1, then t^j p_j(1/t)/(a_1...a_j) = ((1 + a_j t)/a_j) p'_(j-1) - t u_(j-1)/(a_(j-1) a_j) p'_(j-2) = (t + a'_j) p'_(j-1) - t u'_(j-1) p'_(j-2), which is p'_j. For even n and product 1, (t-1)^n is invariant under p -> t^n p(1/t). So inversion maps critical profiles of a bijectively to critical profiles of 1/a. The map u -> u' is linear and invertible, and the coefficient list is reversed, so nonsingular Jacobians stay nonsingular. The same holds for reversal of the order.

**1.3 Lemma A (positivity at t = 1).** Let k be even, a_1...a_k = 1, and let u > 0 be critical for this block. Then p_(k-1)(1) > 0 and r_2(1) > 0.

*Proof.* Let H(w) be the Hermitian tridiagonal k x k matrix with diagonal w^2 + a_j and entries -i w sqrt(u_j) at (j,j+1) and i w sqrt(u_j) at (j+1,j), for real w. The product of the two opposite entries is w^2 u_j, so the leading j x j minor of H(w) is p_j(w^2). In particular det H(w) = (w^2-1)^k, which is not 0 for 0 <= w < 1. H(0) = diag(a_j) is positive definite. The eigenvalues of H(w) are real and continuous in w and none vanishes on [0,1), so H(w) is positive definite there, and H(1) is positive semidefinite. Let B be the leading (k-1) x (k-1) block of H(1). It is positive semidefinite. Suppose By = 0 with y not 0, and put z = (y,0). Then z*H(1)z = y*By = 0, and since H(1) is positive semidefinite, H(1)z = 0. The last entry of z is 0. The k-th equation of H(1)z = 0 then gives z_(k-1) = 0 because the off-diagonal entry is not 0. The equations k-1, k-2, ..., 2 give z_(k-2) = 0, ..., z_1 = 0 in turn. So z = 0, a contradiction. (For k = 2 the k-th equation already gives z_1 = 0.) Hence B is positive definite and p_(k-1)(1) = det B > 0. The statement for r_2 follows by reversal. QED

**1.4 Lemma B (one solvable block).** Let k >= 2 be even and b > 1. The order (b,...,b,b^(1-k)) has exactly one critical profile v* > 0, and its Jacobian is nonsingular.

*Proof.* Put rho = 1/b, d = 1 - rho^k > 0, v_j = u_j/b, t = b s^2, x = s + 1/s. Define q_0 = 1, q_1 = x and q_j = x q_(j-1) - v_(j-1) q_(j-2) for 2 <= j <= k. Then q_j is monic in x of degree j with the parity of j.

For j <= k-1 we have p_j(b s^2) = b^j s^j q_j(x). Indeed t + b = b s x, and t u_(j-1) = b^2 s^2 v_(j-1), so both recursions agree. For the last coordinate t + b^(1-k) = b(s^2 + rho^k) = b s (x - d/s). Therefore p_k(b s^2) = b^k s^k (q_k(x) - (d/s) q_(k-1)(x)). Since (b s^2 - 1)^k = b^k s^k (s - rho/s)^k, the profile is critical if and only if

    q_k(x) - (d/s) q_(k-1)(x) = Q(s)^k   with   Q(s) = s - rho/s,                 (2)

as Laurent polynomials in s.

*The pair is determined.* Let s = e^(i th) with 0 < th < pi, so x = 2 cos th is real. Let E be the difference of the two sides of (2). For real q_k and q_(k-1), E = 0 is equivalent to Im E = 0 and Im(sE) = 0, because s is not real. These two conditions read

    q_(k-1)(2 cos th) = Im(Q^k)/(d sin th),    q_k(2 cos th) = Im(s Q^k)/sin th.   (3)

An identity on the arc is an identity of Laurent polynomials. So (2) holds if and only if (3) holds on the arc.
The right sides of (3) are polynomials in x of the required form. Expand Q^k as the sum over r of C(k,r)(-rho)^r s^(k-2r). The function sin(j th)/sin th is a monic polynomial of degree j-1 in 2 cos th with the parity of j-1, for j >= 1. In the first formula the frequencies k and -k give the coefficient (1 - rho^k)/d = 1 of sin(k th)/sin th, and all other frequencies are smaller in absolute value and even. In the second formula only frequency k+1 has absolute value k+1, its coefficient is 1, and all frequencies are odd. So (3) defines a monic polynomial R of degree k-1 with odd parity and a monic polynomial T of degree k with even parity.

*Signs.* On the arc Q = (1-rho) cos th + i (1+rho) sin th. This runs along a half ellipse from the positive to the negative real axis. Its argument phi increases strictly from 0 to pi, since d(phi)/d(th) = Re((s + rho/s)/(s - rho/s)) = (1 - rho^2)/|Q|^2 > 0. So R has zeros at the points x_j = 2 cos th_j with k phi(th_j) = j pi, 1 <= j <= k-1. These are k-1 different points x_1 > x_2 > ... > x_(k-1), hence all zeros of R, and they are simple. At th_j we have Q^k = (-1)^j |Q|^k, so T(x_j) = (-1)^j |Q|^k and has the sign (-1)^j. Hence:

(I) R is monic of degree k-1 with simple real zeros x_1 > ... > x_(k-1), and T(x_j) has the sign (-1)^j.

*Reconstruction.* Let (T,R) be a monic pair of degrees (h,h-1), h >= 2, with the parities of their degrees, that satisfies (I) with h in place of k. The recursion T = xR - v W with W monic of degree h-2 determines v and W uniquely from (T,R), if they exist: v is the coefficient of x^(h-2) in xR - T. Partial fractions and parity give T/R = x - sum over j of c_j/(x - x_j) with -c_j = T(x_j)/R'(x_j). The sign of R'(x_j) is (-1)^(j-1), so c_j > 0. Hence v = sum c_j > 0, and W = (1/v) R sum c_j/(x - x_j) is monic of degree h-2 with the right parity. We have W(x_j) = (c_j/v) R'(x_j), with sign (-1)^(j-1). So W has a zero y_j in (x_(j+1),x_j) for 1 <= j <= h-2. These are all its zeros, they are simple, and R(y_j) has the sign (-1)^j. So (R,W) satisfies (I) with h-1. By induction down to the pair (x,1) all links are positive and uniquely determined. This proves existence and uniqueness.

*Regularity.* We show that the derivative of the map from v in (0,inf)^(k-1) to the k-1 coefficients of t^1,...,t^(k-1) of p_k is injective. It is a square matrix, so it is then nonsingular. The map is a composition v -> (q_k,q_(k-1)) -> p_k. The first map has a left inverse near its image, given by the successive formulas for v and W above. These are rational with denominators v_j, which are not 0, hence smooth. So its derivative is injective. The second map is affine by the formula before (2). A tangent vector (T',R') of the first map keeps the leading coefficients and the parities, so T' is even and R' is odd in x. If T' - (d/s) R' = 0, then s T'(x) = d R'(x). The right side is invariant under s -> 1/s, so (s - 1/s) T'(x) = 0, thus T' = 0 and R' = 0. So the second derivative is injective too. The constant and the leading coefficient of p_k are fixed (they are 1), so an injective derivative into all coefficients is an injective derivative into the coefficients of t^1,...,t^(k-1). Altogether DF is nonsingular at every v > 0 for this order. QED

By 1.2, exactly one critical profile, with nonsingular Jacobian, also belongs to the following orders. For b < 1 to (b,...,b,b^(1-k)) (inversion of the order with 1/b), and for c > 1 to (c^(1-k),c,...,c) (reversal).

## 2. Proof of Theorem 1

**2.1 Local charts.** For a monic polynomial f of degree k near (t-1)^k put P = f(0), and let L(P) be L° with a_k replaced by P a_k. The polynomial p_k of the chain (L(P),u_L) has constant coefficient P. At P = 1, u_L = u_L° its other coefficients have a nonsingular derivative in u_L. By the analytic implicit function theorem there is an analytic map f -> U_L(f) near (t-1)^k with U_L((t-1)^k) = u_L°, such that u_L = U_L(f) is the only profile near u_L° for which the chain (L(f(0)),u_L) has polynomial f. In the same way, for monic f of degree l near (t-1)^l let R[f] be R° with its first entry multiplied by f(0), and let U_R(f) be the profile near u_R° for which (R[f],U_R(f)) has polynomial f. Let L'_f(t) be the polynomial of (L(f(0)),U_L(f)) without its last coordinate, and R'_f(t) the polynomial of (R[f],U_R(f)) without its first coordinate. They are monic of degrees k-1 and l-1, and their coefficients are analytic in f. By Lemma A

    kappa = L'_f(1) R'_h(1) > 0   at f = (t-1)^k, h = (t-1)^l.                    (4)

**2.2 Scaled equation.** Let g and h be monic polynomials in w of degrees k and l, with coefficients g_j (j < k) and h_j (j < l), and let e be a real number near 0. Put

    f_L(t) = sum over j <= k of g_j e^(k-j) (t-1)^j,   f_R(t) = sum over j <= l of h_j e^(l-j) (t-1)^j,   g_k = h_l = 1.

They are polynomial in (e,g,h), equal (t-1)^k and (t-1)^l at e = 0, and f_L(1 + e w) = e^k g(w), f_R(1 + e w) = e^l h(w). For g, h in a bounded set and small e they lie in the domains of the charts. Define

    E(e,g,h)(w) = g(w) h(w) - w^n - (1 + e w) L'_(f_L)(1 + e w) R'_(f_R)(1 + e w).

The last term has degree at most 1 + (k-1) + (l-1) = n-1 in w, and gh is monic of degree n. So E is a polynomial of degree at most n-1 in w, with n coefficients that are analytic in (e,g,h). There are n unknown coefficients in (g,h).

**2.3 What a zero of E means.** Let e > 0 and E(e,g,h) = 0. Multiply by e^n and write t = 1 + e w. Then

    f_L(t) f_R(t) - e^n t L'_(f_L)(t) R'_(f_R)(t) = (t-1)^n.                       (5)

At t = 0 this gives f_L(0) f_R(0) = 1. With P = f_L(0) we get L(P) = L° with a_k multiplied by P, and R[f_R] = R° with first entry divided by P. So the joined order is a(P). By (1) and (5) the profile

    u = (U_L(f_L), e^n, U_R(f_R))                                                 (6)

is critical for a(P). For small e it is positive, since u_L° and u_R° are positive and e^n > 0.

**2.4 Solutions.** At e = 0 the equation E = 0 is g h = w^n + kappa. Since kappa > 0 and n = 2m, the zeros of w^n + kappa are simple and not real. They are K exp(+-i(2j-1)pi/n), 1 <= j <= m, with K = kappa^(1/n). For an i-element subset B of {1,...,m} let g_B be the monic polynomial with zeros K exp(+-i(2j-1)pi/n), j in B, and h_B the one with the remaining zeros. They are real, of degrees k and l, and g_B h_B = w^n + kappa. The derivative of E in (g,h) at (0,g_B,h_B) is (g',h') -> g' h_B + g_B h' with deg g' < k, deg h' < l. (At e = 0 the last term of E is the constant kappa for all g, h.) If the image is 0 then g_B divides g' h_B. As g_B and h_B have no common zero, g_B divides g', so g' = 0 and then h' = 0. So the derivative is bijective. The implicit function theorem gives an analytic curve (g_B(e),h_B(e)) with E = 0 for |e| < e_0, equal to (g_B,h_B) at e = 0. There are finitely many B, so e_0 can be chosen for all of them.

**2.5 The prefix product along a branch.** Let P_B(e) = f_L(0) on the branch B. Since k is even,

    P_B(e) = sum over j <= k of g_j e^(k-j) (-1)^j = 1 - e g_(k-1) + O(e^2) = 1 + s_B e + O(e^2),
    s_B = sum of the zeros of g_B = 2K sum over j in B of cos((2j-1)pi/n).

There are N(m,i) subsets with s_B < 0. The map j -> m+1-j changes the sign of cos((2j-1)pi/(2m)), so there are also N(m,i) subsets with s_B > 0. After decreasing e_0, P_B'(e) is not 0 on [0,e_0] whenever s_B is not 0. For s_B < 0 the function P_B maps (0,e_0) onto an interval (1-eps_B,1). Let eps be the smallest eps_B. For each P in (1-eps,1) and each B with s_B < 0 there is one e in (0,e_0) with P_B(e) = P, and (6) gives a positive critical profile of a(P). For P > 1 use the subsets with s_B > 0.

**2.6 The profiles are different.** Let the profiles of B and B' for the same P be equal. Their k-th links agree, so the values of e agree. The first k-1 links and the order agree, so f_L agrees, and then g_B(e) = g_(B')(e) since e > 0. The polynomials g_B and g_(B') at e = 0 are different for different B and B'. By continuity g_B(e) and g_(B')(e) are different for all e in [0,e_0] after decreasing e_0. So B = B'.

**2.7 The profiles are regular.** Fix a branch B with s_B not 0, a value e in (0,e_0), P = P_B(e), and let u be the profile (6). Let u' be a vector with DF_(a(P))(u) u' = 0. We show u' = 0. Near u, for the fixed order a(P), the coordinates (u_L,u_k,u_R) correspond smoothly and with smooth inverse to triples (f_L,e,f_R) with f_L(0) = P and f_R(0) = 1/P, by the charts and u_k = e^n, e > 0. For e > 0 these correspond in the same way to triples (g,e,h) with f_L(0) = P and f_R(0) = 1/P. Let (g',e',h') be the image of u'. By (1) the polynomial of the chain satisfies p_n(1 + e w) - (e w)^n = e^n E(e,g,h)(w) on this set. The left side has derivative 0 in the direction u' at fixed t = 1 + ew. Since E = 0 at the point, the derivative of E in the direction (g',e',h') is 0. The derivative of E in (g,h) is invertible along the branch for small e, by continuity. So (g',h') = e' (dg_B/de, dh_B/de). Hence the derivative of f_L(0) in this direction is e' P_B'(e). It is 0, because f_L(0) = P is fixed. Since P_B'(e) is not 0, e' = 0. Then g' = 0 and h' = 0, so u' = 0. This proves Theorem 1. QED

In the step "derivative 0 at fixed t" we used that the polynomial identity in w can be written as an identity in t, namely p_n(t) - (t-1)^n = e^n E(e,g,h)((t-1)/e). Differentiating the right side where E = 0 as a polynomial leaves e^n times the derivative of E.

## 3. Proof of Theorem 2

Take 0 < b < 1 < c, k = 2i, l = n-k and

    L° = (b,...,b,b^(1-k)),    R° = (c^(1-l),c,...,c).

By Lemma B and the remark after it, both have a positive critical profile with nonsingular Jacobian. So Theorem 1 applies. For P < 1 the even prefix products of a(P) are b^(2j) < 1 for 2j < k, then P < 1 at k, and P (c^(1-l)/P) c^(2j-1) = c^(2j-l) < 1 at k + 2j with 0 < 2j < l. So a(P) is admissible with S empty. Only the identity has no descent, so A_m(S) = 1. By Theorem 1 the order a(P) has at least N(m,i) regular positive critical profiles for P in (1-eps,1). By the implicit function theorem each of these finitely many different regular profiles moves continuously with the order, so the same lower bound holds for all orders of product 1 in a neighborhood of a(P). S stays empty nearby. This gives the open set.

*The numbers N(m,i).* Put c_j = cos((2j-1)pi/(2m)). For i = 1, c_j < 0 holds exactly for 2j-1 > m, that is for floor(m/2) indices. For the general bound consider the i-subsets that contain exactly one of the indices 1 and m. They form C(m-2,i-1) pairs, where the two members of a pair differ by exchanging 1 and m. The two sums differ by c_1 - c_m = 2c_1 > 0, so at most one of them is 0. Hence at least C(m-2,i-1) of the i-subsets have a nonzero sum. By the symmetry j -> m+1-j exactly half of all i-subsets with nonzero sum have a negative sum. So N(m,i) >= C(m-2,i-1)/2. For i = floor(m/2), C(m-2,i-1) is the largest of the m-1 binomial coefficients C(m-2,.), whose sum is 2^(m-2). Therefore C(m-2,i-1) >= 2^(m-2)/(m-1). QED

## 4. Proof of Theorem 3

Let m >= 4 and let D be the set of admissible orders with S empty. In the coordinates log a_j it is given by one linear equation and m-1 strict linear inequalities. So it is convex and connected. Let X be the set of pairs (a,u) with a in D and u > 0 critical for a, and let pr: X -> D be the projection.

*pr is proper.* Let (a^(r),u^(r)) be in X with a^(r) -> a in D. The coefficient of t^(n-1) in p_n is sum a_j - sum u_j = -n. So the u^(r) are bounded, and a subsequence converges to some u >= 0 that is critical for a. Suppose u_k = 0 for some k. By (1) (t-1)^n = p_k r_(k+1), so p_k = (t-1)^k. Its constant coefficient a_1...a_k is positive, so k is even, and it equals 1. This contradicts a in D. So u > 0 and the limit is in X.

Suppose that all critical profiles u > 0 of all orders in D are regular. Then pr is a local homeomorphism by the implicit function theorem. A proper local homeomorphism between these locally compact spaces has finite fibers, and the number of points in the fibers is locally constant. Since D is connected, the number is constant on D. The order (c^(1-n),c,...,c) with c > 1 has even prefix products c^(2j-n) < 1 for 2j < n, so it is in D, and by Lemma B it has exactly one critical profile. The orders of Theorem 2 with i = 1 are in D and have at least floor(m/2) >= 2. This is a contradiction. QED

## 5. Theorem 4: exact certificates

The centres are stored with 200 digits in `certificate.json`. The checker does not repeat the search.

*Certified profiles.* For a centre c > 0 write u_j = c_j(1 + x_j) with |x_j| <= R = 10^(-60). Let G(x) = F_a(u(x)) - F*, where F* is the coefficient list of (t-1)^n. Let Y be a fixed rational matrix and T(x) = x - Y G(x). If q is an upper bound of the maximal absolute row sum of I - Y DG(x) over the box, q < 1, and |Y G(0)| + q R < R in the maximum norm, then T maps the box into itself and is a contraction by the mean value inequality on the convex box. So T has exactly one fixed point in the box. Y is invertible, because I - Y DG has norm below 1 and thus Y DG is invertible. The fixed point is therefore the only zero of G in the box. DG = DF_a diag(c) is nonsingular on the whole box, and u > 0 there since R < 1. The checker bounds q and Y G(0) by interval arithmetic on integers scaled by 10^420, with each division rounded outward. The entries of DF_a come from dp_n/du_k = -t p_(k-1) r_(k+2). The sign of det DF_a is constant on the box because it does not vanish there. It is computed exactly at the centre. Two boxes are disjoint if |c_j - d_j| > 2R(c_j + d_j) for some j.

This proves (a), (c) and (d). The descent sets and the numbers A_m(S) are found by exact products and by listing all permutations.

*Singular profile (b).* The recursion (1.1) can be inverted. From p_n = (t-1)^n and a monic p_(n-1) with p_(n-1)(0) not 0 one gets a_n = p_n(0)/p_(n-1)(0), and u_(n-1) p_(n-2) = ((t + a_n) p_(n-1) - p_n)/t, where u_(n-1) is the leading coefficient of the right side. Repeating this gives a and u as rational functions of the coefficients of p_(n-1). Take the two rational polynomials p_7 listed in `verify.py` (claim 2) and the segment between them with parameter y in [0,1]. All a_j, u_j and the three numbers a_1...a_(2i) - 1 are rational functions of y with rational coefficients. The checker counts real roots exactly and finds no zero of any numerator or denominator in [0,1]. The checker proves the same statement a second time without sympy. It uses its own arithmetic for rational functions of y and shows that the Bernstein coefficients of each numerator and denominator have one sign on every piece of a subdivision of [0,1]. A polynomial on an interval is a convex combination of its Bernstein coefficients, so it has that sign there. So all a_j and u_j stay positive, as they are at y = 0 and y = 1, and S = {1,2,3} is constant. The function det DF_(a(y))(u(y)) is continuous. It is positive at y = 0 and negative at y = 1, by exact evaluation. So it vanishes for some y in (0,1), and there the order is admissible and the profile is critical, positive and singular. QED

## 6. Relation to the proposal note, and what stays open

The proposal note (DelicateNorman, commit 88fe475, proof.md, not refereed) proves that the Brouwer degree is (-1)^(1+|S|) A_m(S), and that the claim holds for m = 1, 2. It poses the question answered here. The note warns that profiles of opposite sign could cancel. Theorem 4(a) shows that this does happen. The solvable block of Lemma B is the family of section 5 of the note. The proof is repeated here in our notation so that this text is complete. The splitting at a zero link is also in the note (section 6), where only the signed count is computed, for targets with simple roots. New here are the count of branches at the critical target itself, the failure for every m >= 4, the exponential lower bound, the singular profiles, and the certified examples.

*Remark.* This remark depends on the degree theorem of the note, which is not refereed. No theorem above uses it. All certified near-wall profiles in Theorem 4(c),(d) have the sign -1 of the degree, and the degree is -1. So the other critical profiles of these orders have total local degree +3 and +8.

*Open.* The case m = 3 (n = 6) is not decided here. Theorem 1 gives only N(3,1) = N(3,2) = 1 there, which is no contradiction. In numerical searches (listed in `log.md`) no singular positive critical profile with n = 6 was found. This is evidence, not a proof. For m >= 4 the exact number of critical profiles as a function of the order is also open.
