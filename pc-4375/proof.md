# The isolated-rho kink of the large-N pion form factor bootstrap sits at sqrt(2/3)

## 0. Setting and statement

Units: m_rho = M = 1. A state has mass squared x and spin J. Put Z = J(J+1) and y = Z/x. L(x) = -log(1-x) in sections 5 and 6.

**Spectral data.** The rho has x = 1, J = 1. All other states ("heavy states") have x >= X0 := M'^2 > 1 and J >= 0.
A state enters M(s,u) through the weight w >= 0, normalised so that its s-channel pole is w x^2 P_J(1+2u/x)/(x-s).
For spin one w = g^2/(2x), where g is the coupling to two pions. The rho has weight c = g_rho^2/2. The heavy weights may be any positive measure. Sums below stand for integrals.

Put C(J,q) = prod_{i<q}(Z - i(i+1))/(q!)^2. Then P_J(1+2X) = sum_q C(J,q) X^q. In particular C(J,0) = 1 and C(J,1) = Z.

The sum rules of arXiv:2606.19420, eqs (20)-(22) and (46)-(50), read

- g_{1,0} = sum w,
- a_1 = int dA, b_1 = int dB, b_2 = int dB/x over the spin-one states, with a positive measure dA. For a single meson A = f^2/x^2 and B = g f/x^{3/2}.
- The positive semidefinite spin-one matrix says |dB| <= (2 dA dw)^{1/2}. (0.1)

**Null constraints.** For a >= 1 the fixed-u relation gives the coefficient of s^a u^b in M as m_ab = sum w C(J,b) x^{1-a-b}. Symmetry defines m_{0b} := m_{b0} for b >= 1. The constraints of order n are

- (su) m_ab = m_ba for a,b >= 1, a+b = n,
- (st) for k = 1,...,n the coefficient of s^k t^{n-k} in sum m_ab s^a (-s-t)^b equals the one in sum w x^2 (-1)^J P_J(1+2t/x) [1/(x-s) + 1/(x+s+t)].

These are the constraints X_{n,l} and Y_{n,k} of arXiv:2203.11950, eqs (33) and (38). That paper keeps k <= n/2 because the other values of k are dependent. We impose all k, which changes nothing: section 2 uses only constraints that belong to both lists, and the spectra of section 3 satisfy all k.
A spectrum is feasible at order n_max if all sums that occur converge absolutely and all constraints of order 2,...,n_max hold.
States with J = 0 have zero entries in every constraint.

Let V(n_max, M') be the supremum of b2~ = b_2/sqrt(a_1 g_{1,0}) over feasible data. It does not increase with M' or with n_max, because the feasible sets shrink. Let V(n_max) = lim_{M' -> inf} V(n_max, M').

**The numbers lambda_N.** Let nu be the law of a product of two independent standard exponential variables. Its density is 2K_0(2 sqrt y) on y > 0, and its moments are int y^q dnu = (q!)^2 for q >= 0. Let

lambda_N = min { int p(y)^2 dnu : deg p <= N, p(0) = 1 } = 1/(H^{-1})_{00}, H_ij = ((i+j)!)^2, 0 <= i,j <= N.

lambda_0 = 1, lambda_1 = 3/4, lambda_2 = 41/63. Always lambda_N > 0.

**Theorem 1.** Let n_max >= 2 and N = floor((n_max-1)/2).
(a) For every feasible spectrum, b2~^2 <= 2/(1 + 2(1-lambda_N)/(1+K_N/M'^2)) + 2/M'^4, with a finite constant K_N (K_0 = 0).
(b) For every M' > 1, V(n_max, M') >= sqrt(2/(3-2 lambda_N)). The data that show this have b1~ = b2~.
(c) Hence V(n_max) = sqrt(2/(3-2 lambda_N)).

**Theorem 2.** lambda_N <= (pi^{5/2}/8) / sum_{k=0}^N 1/(2k+1). Hence V(n_max) does not increase with n_max and tends to sqrt(2/3) as n_max -> inf. (It is constant on each pair n_max = 2N+1, 2N+2.)

**Theorem 3.** Put V_N = sqrt(2/(3-2 lambda_N)). If a feasible spectrum has 2c/g_{1,0} <= Vup^2 and b2~ >= Vup - eta with 0 <= eta, then |b1~ - b2~| <= 2 sqrt((eta + sqrt2/M'^2)/Vup). Hence for every maximising sequence (M' -> inf at fixed n_max) b1~ tends to V_N, and V_N -> sqrt(2/3). The map F -> -F gives the lower kink at (-V_N, -V_N), with limit (-sqrt(2/3), -sqrt(2/3)).

**Theorem 4 (all orders at once).** There are constants C1 and M1 such that for every M' >= M1 there is a meromorphic, s-u symmetric amplitude with these properties. Its only state below M'^2 is the spin-one rho. All its partial-wave weights are nonnegative. M/s -> 0 at fixed u and at fixed t near 0, along circles that avoid the poles. With one-pole Pi and F it gives b1~ = b2~ >= sqrt(2/(3 + C1/M'^2)). Consequently, if V(inf, M') denotes the supremum with the constraints of all orders, lim_{M' -> inf} V(inf, M') = sqrt(2/3) as well. The two limits commute.

Theorems 1 to 3 answer the question as stated. Theorem 4 shows that the value is also reached by complete amplitudes with an exact gap.

**Relation to earlier work.** The reduction to moments (n!)^2 and the value 1/3 for the rho share of g_{1,0} are in arXiv:2211.12488, section 3.1 and appendix B, for the pion amplitude alone. The ratio of determinants in its eq. (44), derived there at infinite gap, equals lambda_N (with moments normalised to (n!)^2), so the finite-order values of the heavy share are implicit in that paper. Its appendix B controls the approximating polynomials only on a bounded interval, and it calls the moment problem indeterminate. That last remark is not correct. The sequence (n!)^2 satisfies Carleman's condition sum (n!)^{-1/n} = inf. The function named there as an example, e^{-sqrt x}(1 + w cos sqrt x), changes the first moment by -3w and the third by 630w. The limiting amplitude and the expected value sqrt(2/3) are in arXiv:2606.19420, eqs (62)-(65). At finite auxiliary mass that amplitude has all spins at m_rho, so it does not have the exact gap. Physics Commons issue 7131 (PC-10339, posted 2026-12-25), Theorem 4.2(c) of its proof, bounds the rho share of g_{1,0} at every finite gap in closed form when the constraints of all orders are imposed. That bound tends to 1/3. Together with (2.1) below it implies limsup V(inf, M') <= sqrt(2/3). It does not treat fixed n_max, attainability or the form factor kink. We found it after this proof was finished, and nothing below uses it. New here are the proof that b2~ has the exact limit sqrt(2/(3-2 lambda_N)) at each n_max, a bound at every finite gap for each n_max, the rate in Theorem 2, attainability with an exact gap, the b1 statement, and Theorem 4.

## 1. The null constraints in a convenient form

Fix n >= 2. Given the su constraints of order n, one may replace m_ab in the st constraints by
mu_ab = sum w C(J, min(a,b)) x^{1-n}, a+b = n. (1.1)
(For a >= 1 and b <= a this is m_ab. For 1 <= a < b it is m_ba. For a = 0 it is the definition m_{0n} = m_{n0}.)

*Right side of (st).* Expanding, the coefficient of s^k t^{n-k} contributed by one state is
w (-1)^J x^{1-n} [ C(J,n-k) + sum_{i=0}^{n-k} (-1)^{n-i} binom(n-i,k) C(J,i) ]. (1.2)
For k = 1 the term i = n-1 is -C(J,n-1), and it cancels the first term. So only C(J,q) with q <= n-2 occur when k = 1. When k >= 2 they satisfy q <= n-k <= n-2.

*Size of the entries.* C(J,q) <= Z^q/(q!)^2, so for x >= 1 and q <= n-2
C(J,q) x^{1-n} <= y^q x^{q+1-n} <= (1+y^{n-2})/x. (1.3)

Consider one heavy state of unit weight and n >= 3. In (1.1) min(a,b) <= floor(n/2) <= n-2. So by (1.2) and (1.3) every st entry of order n is O((1+y^{n-2})/x). An su entry with 2 <= a < b has b <= n-2 and is also O((1+y^{n-2})/x). The su entry with a = 1, b = n-1 is
[C(J,n-1) - Z] x^{1-n} = y^{n-1}/((n-1)!)^2 + O((1+y^{n-2})/x). (1.4)
The implied constants depend on n only. For n = 2 the st entries with k = 1 and k = 2 are both, by (1.1) and (1.2), -[Z - 2(1-(-1)^J)]/x.

*The rho.* It has x = 1 and C(1,0) = 1, C(1,1) = 2, C(1,q) = 0 for q >= 2. Its su entry with a = 1, b = n-1 >= 2 is -2c. Its su entries with a,b >= 2 vanish. For the st entries take c = 1. The generating function of (1.1) without constant term is
(1+2u)/(1-s) + (1+2s)/(1-u) - 2s - 2u - 2su - 2,
because the coefficient of s^a u^b is 1 if ab = 0 (a+b >= 1), 2 if min(a,b) = 1, and 0 if min(a,b) >= 2. At u = -s-t the two fractions equal 2 - (1+2t)/(1-s) and 2 - (1+2t)/(1+s+t). The right side of (st) for the rho is -(1+2t)[1/(1-s)+1/(1+s+t)]. So left minus right is 2 + 2t + 2s(s+t). For k >= 1 only the terms 2s^2 and 2st survive. Hence the rho has zero st entries for n >= 3 and the entry 2c for n = 2, k = 1,2.

Therefore the constraint of order 2 is
sum_heavy w [Z - 2(1-(-1)^J)]/x = 2c, (1.5)
and the su constraint with a = 1, b = q, for 2 <= q <= n_max - 1, is
sum_heavy w [C(J,q) - Z] x^{-q} = 2c. (1.6)

## 2. Upper bound at every finite gap: Theorem 1(a)

**Step 1.** By (0.1) and Cauchy-Schwarz, b_2^2 <= int dA int 2dw/x^2 <= 2a_1(c + G/X0^2), where G is the total heavy weight with J >= 1. Since g_{1,0} >= c + G,
b2~^2 <= 2c/g_{1,0} + 2/X0^2. (2.1)
For N = 0 this gives the claim. Let N >= 1.

**Step 2 (dual functional).** Let pi be the minimiser in the definition of lambda_N and R = 1 - pi^2 = sum_{q=1}^{2N} r_q y^q. Then R <= 1 and
sum_q r_q (q!)^2 = int R dnu = 1 - lambda_N. (2.2)
Since 2N <= n_max - 1, all of (1.5) and (1.6) with q <= 2N are available. For heavy states with J >= 1 define
Phi(x,J) = 1 - r_1 [Z - 2(1-(-1)^J)]/x - sum_{q=2}^{2N} r_q (q!)^2 [C(J,q) - Z] x^{-q}.
Summing with the weights and using (1.5), (1.6), (2.2),
G - 2c(1-lambda_N) = sum_{heavy, J>=1} w Phi(x,J). (2.3)

**Lemma 2.1.** For x >= 1, J >= 1 and q >= 2: 0 <= y^q - (q!)^2 C(J,q) x^{-q} <= (q^3-q)/(3x) y^{q-1}.
*Proof.* If J <= q-1 then C(J,q) = 0 and y^q = y^{q-1} Z/x with Z <= q(q-1) <= (q^3-q)/3. If J >= q, then (q!)^2 C(J,q) = Z^q prod_{i<q}(1-a_i) with a_i = i(i+1)/Z in [0,1]. So 0 <= 1 - prod(1-a_i) <= sum a_i = (q^3-q)/(3Z). Multiply by y^q = y^{q-1} Z/x. QED

Also Z x^{-q} = y x^{1-q} <= y/x for q >= 2, and 0 <= 2(1-(-1)^J)/x <= 4/x. Hence
Phi(x,J) >= 1 - R(y) - E(y)/x = pi(y)^2 - E(y)/x, E(y) = 4|r_1| + sum_{q=2}^{2N} |r_q| [ (q^3-q)/3 y^{q-1} + (q!)^2 y ]. (2.4)
The minimiser pi has degree exactly N (section 3, step 1). So pi^2 has degree 2N and E has degree 2N-1, and K_N := max(0, max_{y>=0}(E(y) - pi(y)^2)) is finite. For x >= 1 we have pi^2 >= pi^2/x, so
Phi(x,J) >= -K_N/x >= -K_N/X0. (2.5)

**Step 3.** From (2.3) and (2.5), G(1+K_N/X0) >= 2c(1-lambda_N). So c/g_{1,0} <= c/(c+G) <= 1/(1+2(1-lambda_N)/(1+K_N/X0)). Insert this in (2.1). QED

Letting M' -> inf gives V(n_max) <= sqrt(2/(3-2 lambda_N)).

## 3. Attainability with an exact gap at every n_max: Theorem 1(b)

**Step 1 (Gauss nodes).** Let N >= 1 and dsigma = y dnu. Minimality of pi gives int pi y h dnu = 0 for every polynomial h of degree <= N-1. So pi is orthogonal in L^2(sigma) to all polynomials of degree < N. As pi is not zero, it is a multiple of the orthogonal polynomial of degree N of sigma. (If deg pi were below N, then pi would be orthogonal to itself.) Its zeros y_1,...,y_N are simple and positive. The Gauss rule int f dsigma = sum omega_i f(y_i), omega_i > 0, is exact for degree <= 2N-1. Put nu_i = omega_i/y_i. Then
sum nu_i y_i^q = (q!)^2 for q = 1,...,2N. (3.1)
As pi(y_i) = 0, sum nu_i = sum nu_i R(y_i) = int R dnu = 1 - lambda_N. (3.2)
If n_max is even, then n_max - 1 = 2N+1. The Gauss error for y^{2N} is d := ((2N+1)!)^2 - sum nu_i y_i^{2N+1} = kappa^{-2} int pi^2 dsigma > 0, with kappa the leading coefficient of pi.
For N = 0 there are no nodes. For n_max = 2 put d = 1.

**Step 2 (approximate spectrum).** Take c = 1. For an integer j -> inf use the heavy states
- J = j, x = j(j+1)/y_i, weight 2 nu_i, for i = 1,...,N,
- if n_max is even, also J = j, x = j(j+1)/Y, weight 2d/Y^{2N+1}, where Y = Y(j) -> inf and Y^{n_max}/j -> 0.
All x tend to infinity, and y takes exactly the values y_i and Y. The sum of w(1+y^{n_max-2})/x tends to 0. For 1 <= q <= n_max - 1 the sum of w y^q tends to 2(q!)^2, by (3.1), by the choice of d, and because Y^{q-2N-1} -> 0 for q <= 2N. So by section 1 every entry of the total constraint vector v_j (rho plus these states) tends to 0. The total heavy weight tends to 2(1-lambda_N).

**Step 3 (repair lemma).** Let n(x,J) in R^D be the vector of all constraint entries of order <= n_max for a state of unit weight.

**Lemma 3.1.** Let S = {n(x,J) : x >= X0, J >= 1}. The set cone(S) of finite nonnegative combinations is a linear space, and it contains n(1,1).
*Proof.* Fix x >= X0. Expand 2/(3-z) = sum_J 2(2J+1)Q_J(3) P_J(z). The numbers w_J = 2(2J+1)Q_J(3)/x are positive and decay exponentially in J. They are the weights of the poles of A(s,u) = x^2/((x-s)(x-u)), since x/(x-u) = 2/(3-z) at z = 1+2u/x. The spectrum {w_J at mass x, J >= 0} obeys all null constraints. Indeed sum_J w_J P_J(1+2X) = (1/x)/(1-X), so sum_J w_J C(J,b) = 1/x for all b, which gives (su). Moreover sum_J w_J (-1)^J P_J(1+2t/x) = (1/x)/(2+t/x), and
x^2 (1/x)/(2+t/x) [1/(x-s)+1/(x+s+t)] = x^2/((x-s)(x+s+t)) = A(s,-s-t),
which gives (st). As J = 0 has zero entries, sum_{J>=1} w_J n(x,J) = 0 with all w_J > 0. The series converges absolutely, since the entries are polynomial in J up to sign.
Let K_x be the cone of finite nonnegative combinations of {n(x,J) : J >= 1}. If K_x were not a linear space, then 0 would not be a relative interior point of the convex cone K_x. A supporting hyperplane at 0 gives a linear form phi >= 0 on K_x that is not identically zero on K_x. So phi(n(x,J)) >= 0 for all J >= 1, with strict inequality for some J. This contradicts sum w_J phi(n(x,J)) = 0. So K_x is a linear space, and cone(S) = sum_x K_x is one too.
If n(1,1) were not in cone(S), some linear form phi would vanish on cone(S) with phi(n(1,1)) != 0. Every entry of order n of n(x,1) is a constant times x^{1-n}. So phi(n(x,1)) is a polynomial in 1/x that vanishes for all x >= X0. It vanishes identically, also at x = 1. This is a contradiction. QED

**Step 4.** Let W = cone(S). Choose a basis e_1,...,e_r of W and write each +e_i and -e_i as a finite nonnegative combination of elements of S. So every v in W is a finite nonnegative combination of elements of S with total weight at most C|v|, where C depends only on X0 and n_max. The vector v_j lies in W, because its heavy states lie in S for large j and n(1,1) is in W. Hence -v_j is such a combination, with total weight at most C|v_j| -> 0. Add these states. The spectrum now satisfies all constraints of order <= n_max exactly, has x >= X0 for all heavy states, and has g_{1,0} = 1 + 2(1-lambda_N) + o(1).

Give the rho any f != 0, and set f = 0 for all heavy spin-one states. This obeys (0.1). It gives Pi and F with a single pole, so F = O(1/s). Then b_1 = b_2 = sqrt2 f and a_1 = f^2, so b1~ = b2~ = sqrt(2/g_{1,0}) -> sqrt(2/(3-2 lambda_N)). This proves (b), and (c) follows with section 2. QED

## 4. The limit n_max -> inf: Theorem 2, and the b1 coordinate: Theorem 3

**Step 1 (a weight with explicit polynomials).** Let W(x) = pi x/sinh(pi x) on the real line. From int sinh(sx)/sinh(pi x) dx = tan(s/2), |s| < pi, differentiation in s gives
int e^{2xt} W(x) dx = (pi/2)/cos^2 t, |t| < pi/2. (4.1)
Define polynomials P_n (degree n) by the generating function
sum_n P_n(x) v^n = e^{2x arctan v}/(1+v^2).
Replacing (x,v) by (-x,-v) shows P_n(-x) = (-1)^n P_n(x). At x = 0 we read off P_{2k}(0) = (-1)^k. By (4.1) and cos^2(arctan v + arctan w) = (1-vw)^2/((1+v^2)(1+w^2)),
int (sum P_n v^n)(sum P_m w^m) W dx = (pi/2)/(1-vw)^2 = (pi/2) sum (n+1)(vw)^n.
So int P_n P_m W dx = (pi/2)(n+1) delta_nm. Let S_N = sum_{k=0}^N 1/(2k+1) and
p(x) = S_N^{-1} sum_{k=0}^N (-1)^k P_{2k}(x)/(2k+1).
Then p is even, has degree 2N, p(0) = 1, and int p^2 W dx = (pi/2)/S_N. (4.2)

**Step 2 (comparison).** For t > 0, cosh(theta) >= 1 + theta^2/2 gives K_0(t) = int_0^inf e^{-t cosh(theta)} dtheta <= sqrt(pi/(2t)) e^{-t}. So K_0(t) sinh t <= sqrt(pi/(2t)) (1-e^{-2t})/2 <= sqrt(pi)/2, because 1-e^{-2t} <= min(2t,1) <= sqrt(2t). (4.3)

**Step 3.** Put q(y) = p(2 sqrt(y)/pi). It is a polynomial of degree N in y with q(0) = 1. With y = t^2 and then t = pi x/2, (4.3) gives
lambda_N <= int q^2 dnu = int_0^inf p(2t/pi)^2 4t K_0(2t) dt <= 2 sqrt(pi) int_0^inf p(2t/pi)^2 t/sinh(2t) dt = (pi^{3/2}/2) int_0^inf p^2 W dx = (pi^{3/2}/4)(pi/2)/S_N = pi^{5/2}/(8 S_N).
S_N diverges like (1/2) log N, so lambda_N -> 0. The sequence lambda_N does not increase by definition. So V(n_max) does not increase with n_max and tends to sqrt(2/3). As lambda_N > 0, V(n_max) > sqrt(2/3) for every finite n_max. QED

The bound decays like 1/log n_max. It is an upper bound on lambda_N only. No lower bound of this kind is proved here, so it does not by itself explain the slow numerical convergence reported in arXiv:2606.19420.

*Remark (the limit without a rate).* That lambda_N -> 0 also follows from a classical theorem. If a measure mu on the real line is determinate and K_n is the kernel of its orthonormal polynomials, then 1/K_n(a,a) -> mu({a}) for every real a (M. Perez Riera and J. L. Varona, J. Comput. Appl. Math. 58 (1995) 225-231, eq. (4), where Shohat and Tamarkin, The Problem of Moments, p. 45, corollary 2.6, is given as the source). Apply it to the symmetric law mu of the variable +-sqrt(y), each sign with probability 1/2, with y distributed by nu. Its odd moments vanish and its moment of order 2n is (n!)^2. As (n!)^{-1/n} >= 1/n, Carleman's condition for the real line holds (arXiv:2008.12698, Theorem 5.1), so mu is determinate. A polynomial p of degree <= 2N with p(0) = 1 has an even part q(x^2) with deg q <= N and q(0) = 1, and dropping the odd part does not increase int p^2 dmu. So 1/K_{2N}(0,0) = lambda_N, and the limit is mu({0}) = 0. The proof above does not use this theorem. It gives the limit directly, with a rate.

**Proof of Theorem 3.** Let rho be the share of the rho in a_1, and let G_1 be the heavy spin-one weight. By (0.1) and Cauchy-Schwarz the heavy part of b_1 is at most sqrt((1-rho)a_1 2G_1), and the heavy part of b_2 is at most 1/X0 times that. As the rho contributes equally to b_1 and b_2 and 0 <= 1-1/x <= 1,
|b1~ - b2~| <= sqrt(2(1-rho)). (4.4)
Also b2~ <= sqrt(rho) sqrt(2c/g_{1,0}) + sqrt2/X0 <= sqrt(rho) Vup + sqrt2/X0. With b2~ >= Vup - eta this gives sqrt(rho) >= 1 - delta, delta = (eta+sqrt2/X0)/Vup. If delta <= 1 then 1-rho <= 2 delta. If delta > 1 then 1-rho <= 1 < 2 delta. Insert this in (4.4) to get |b1~-b2~| <= 2 sqrt(delta).
For a maximising sequence take Vup^2 = 2/(1+2(1-lambda_N)/(1+K_N/X0)). By section 2 it bounds 2c/g_{1,0}, and it tends to V_N^2. So eta -> 0 and X0 -> inf, and b1~ - b2~ -> 0. The replacement f -> -f for all states changes the sign of F and of all b_k, and it leaves Pi and M unchanged. QED

## 5. A crossing-symmetric amplitude with an exact gap

Sections 5 and 6 prove Theorem 4. It is an addition to the answer. Theorems 1 to 3 do not use it.

Let 0 < eps <= 1/200, alpha(s) = 1 + eps(s-1), and
M_eps(s,u) = eps (2(s+u)-1) Gamma(1-alpha(s)) Gamma(1-alpha(u)) / Gamma(2-alpha(s)-alpha(u)).
It is symmetric. Its poles in s are at s_n = 1 + n/eps, n = 0,1,2,.... With N = n + eps (from here on N has this meaning) we have s_n = N/eps. Near s = s_n, M_eps ~ R_n/(s_n - s) with
R_n = (2(s_n+u)-1) (alpha(u))_n / n!. (5.1)
For n = 0, R_0 = 1+2u = P_1(1+2u). So the state at mass 1 has spin one only, with c = 1. All other states have x >= s_1 = 1 + 1/eps.

*High energy.* Let X = alpha(s) and let |s| run through circles with X crossing the positive axis at half-integers. For fixed u, Gamma(1-X)/Gamma(2-alpha(u)-X) = Gamma(X+alpha(u)-1) sin(pi(X+alpha(u)-1)) / (Gamma(X) sin(pi X)). By Stirling's formula this is O(|X|^{alpha(u)-1}) for Re X >= 0. The left form gives the same for Re X <= 0. So M_eps = O(|s|^{alpha(u)}) = o(s) for real u < 1. For fixed t, alpha(s)+alpha(u) = A := 2 - 2eps - eps t is constant and s+u = -t. Then Gamma(1-X)Gamma(1-A+X) = (pi/sin(pi X)) Gamma(X+1-A)/Gamma(X), which is O(|X|^{1-A}) for Re X >= 0 on these circles. The substitution X -> A-X covers Re X <= 0. As 1-A = -1+2eps+eps t < 1 for t near 0, M_eps = o(s).

*Normalisation.* M_eps(s,0) = (2s-1) Gamma(1+eps) Gamma(eps(1-s))/Gamma(eps(2-s)). So the coefficient of s is
g(eps) = [Gamma(1+eps)Gamma(eps)/Gamma(2eps)] [2 + eps(psi(eps)-psi(2eps))] = 3 + O(eps^2), (5.2)
because the first factor is 2Gamma(1+eps)^2/Gamma(1+2eps) = 2+O(eps^2) and eps(psi(eps)-psi(2eps)) = -1/2 + eps(psi(1+eps)-psi(1+2eps)).

**Proposition 5.1.** There is a constant C such that for all 0 < eps <= 1/200, n >= 1 and J >= 0 the Legendre coefficient R_{n,J} of R_n in z = 1+2u/s_n satisfies
R_{n,J} >= -(C/eps) n^{-1/4} (2J+1) Q_J(zeta_n), zeta_n = 1 + 2s_1/s_n = 1 + 2(1+eps)/N.

The proof is in section 6. (In exact arithmetic all R_{n,J} are nonnegative for n <= 40 and the values of eps in the checker. We do not need or claim this for all n.)

**Proof of Theorem 4.** Put kappa_n = (C/(2eps)) s_n n^{-1/4} and
Mhat = M_eps + sum_{n>=1} kappa_n [ s/(s_n(s_n-s)(s_1-u)) + u/(s_n(s_n-u)(s_1-s)) ] + Lam [1/(s_1-s) + 1/(s_1-u)], Lam = s_1 T, T = sum_n kappa_n/s_n^2.
Here T = (C/2) sum n^{-1/4}/(n+eps) <= C' uniformly in eps. The sums converge locally uniformly away from the poles, and Mhat is symmetric.

*Positivity.* The pole at s = 1 is unchanged. For u = s_n(z-1)/2,
1/(s_1-u) = (2/s_n)/(zeta_n - z) = (2/s_n) sum_J (2J+1)Q_J(zeta_n)P_J(z). (5.3)
The added residue at s = s_n contains kappa_n/(s_1-u), whose coefficients (C/eps)n^{-1/4}(2J+1)Q_J(zeta_n) compensate the bound of Proposition 5.1. For n >= 2 this is all. At s = s_1 there are also the terms sum_n kappa_n [1/(s_n-u) - 1/s_n] + Lam. By (5.3) with s_n in place of s_1 the coefficients with J >= 1 are nonnegative. For -s_1 <= u <= 0 we have |u/(s_n(s_n-u))| <= s_1/s_n^2, so the J = 0 coefficient of the sum is at least -s_1 T = -Lam. So all partial-wave weights of Mhat are nonnegative.

*High energy.* On the circles used above, |s| = s_m + 1/(2eps), one has |s_n - s| >= |n-m-1/2|/eps. Therefore sum_n kappa_n/(s_n|s_n-s|) <= (C/2) sum_n n^{-1/4}/|n-m-1/2| = O(m^{-1/4} log m) -> 0. So the first added sum is o(s) at fixed u. The second is O(1/s). At fixed t near 0 the same estimates hold with u = -s-t, since | |s+t| - s_n | >= (|n-m-1/2|/eps) - |t|. Hence Mhat = o(s) in both cases.

*Constraints.* Contour integrals of Mhat/s^{k+1}, k >= 1, over these circles vanish in the limit at fixed u and at fixed t. This gives the su and st sum rules of all orders. The partial-wave expansions converge for |u| < s_1 at each heavy pole, and for 0 <= u < 1 the su sums have nonnegative terms, so all sums in section 0 converge absolutely.

*Normalisation.* The coefficient of s in Mhat at u = 0 is g(eps) + sum kappa_n/(s_n^2 s_1) + Lam/s_1^2 = g(eps) + 2T/s_1 <= 3 + C1/s_1, since eps <= 2/s_1. With c = 1, one-pole Pi and F, and f = 0 for heavy states, b1~ = b2~ = sqrt(2/g_{1,0}) >= sqrt(2/(3+C1/s_1)).

Given M'^2 >= 201 take eps = 1/(M'^2-1). Then s_1 = M'^2 exactly. So liminf V(inf,M') >= sqrt(2/3). On the other hand V(inf,M') <= V(n_max,M') for every n_max, so limsup V(inf,M') <= V(n_max) for every n_max, and this tends to sqrt(2/3) by Theorem 2. QED

## 6. Proof of Proposition 5.1

C denotes constants that do not depend on n, J or eps in (0,1/200]. Put tau = (1-z)/2. Then alpha(u) = 1 - eps - N tau =: a. Write [x^m] for a coefficient of a Laurent series in x.

**Step 1 (two end parts).** Let Lambda_J(p) = sum_{k=0}^J (-1)^k (J+k)!/((J-k)! k!) p^{-k-1}. For Re p > 0 it equals int_0^inf P_J(1-2tau)e^{-p tau} dtau. Splitting off tau > 1 and using P_J(-1-2v) = (-1)^J P_J(1+2v) gives, for all p != 0,
int_0^1 P_J(1-2tau) e^{-p tau} dtau = Lambda_J(p) + (-1)^J e^{-p} Lambda_J(-p). (6.1)
Let T' = (a)_{n-1}/(n-1)! = [x^{n-1}] (1-x)^{-1+eps} e^{-p tau} at p = N L(x). Since a+n-1 = N(1+z)/2 - 2eps,
R_n = q T', q = (2/(eps n)) (a+n-1)(a+n-1+3eps/2) = (N^2/(2 eps n)) (1+z-4eps/N)(1+z-eps/N). (6.2)
Multiplication of e^{-p tau} by tau is -d/dp. So R_{n,J}/(2J+1) = int_0^1 P_J(1-2tau) R_n dtau is obtained by applying the corresponding differential operator to (6.1), setting p = N L(x), multiplying by (1-x)^{-1+eps} and taking [x^{n-1}]. The two terms of (6.1) give two parts.

*First part.* For T' alone it is U_J = [x^{n-1}] (1-x)^{-1+eps} Lambda_J(N L(x)). For R_n it follows from the U_K by the three-term recurrence that expresses multiplication by z. That recurrence holds for Lambda_J because it holds under the integral for Re p > 0. So for J <= n-3 the first part times 2J+1 is the P_J coefficient of q(z) sum_{K<=n-1} (2K+1)U_K P_K(z).

*Second part.* With p = -p', the operator turns e^{-p}Lambda_J(-p) into e^{p'} times qhat(-d/dp')Lambda_J(p'), where qhat(v) = q at tau = 1-v, so qhat(v) = (2/(eps n))(N v - 2eps)(N v - eps/2). Substitute x = -xi/(1-xi). Then L(x) = -L(xi), dx = -dxi/(1-xi)^2, x^{-n} = (-1)^n xi^{-n}(1-xi)^n and (1-x)^{N-1+eps} = (1-xi)^{1-eps-N}. The second part becomes -(-1)^{n-J} V_J with
V_J = [xi^{n-1}] (1-xi)^{-1-2eps} (2/(eps n)) ((N d/dp + 2eps)(N d/dp + eps/2) Lambda_J)(N L(xi)).
For phi(xi) = h(N L(xi)) we have N h'(N L) = (1-xi) dphi/dxi, and (1-xi)^{-1-2eps}((1-xi)d/dxi + 2eps)psi = d/dxi[(1-xi)^{-2eps} psi]. As [xi^{n-1}] d/dxi = n [xi^n],
V_J = (2/eps) [xi^n] (1-xi)^{-2eps} (N Lambda_J' + (eps/2) Lambda_J)(N L(xi)). (6.3)
In sum, for J <= n-3,
R_{n,J} = (coefficient of P_J in q sum_{K<=n-1}(2K+1)U_K P_K) - (-1)^{n-J}(2J+1)V_J. (6.4)

**Step 2 (the first part is nonnegative).** The method follows the double-contour argument of arXiv:2201.11575, section 4.1, for superstring residues. Here the two weights differ.

By direct expansion of the residue, Lambda_J(p) = J! p^J Res_{k=0} e^k/(k^{J+1}(k+p)^{J+1}). Put p = N L(x) and k = N b. Then substitute b = L(i) and x = (o-i)/(1-i), so that L(x) = L(o)-L(i), db = di/(1-i) and dx = do/(1-i) at fixed i. The circle |x| = const with b much smaller becomes a contour with |i| < |o|. Collecting powers of 1-i gives
U_J = J! N^{-J-1} Res_{i=0} Res_{o} (1-o)^{-1+eps}(1-i)^{-1-2eps} / (L(o)L(i)) * (o-i)^{-(n-J)} D^J, D = (1/L(i) - 1/L(o))/(o-i), (6.5)
that is, the coefficient of i^{-1}o^{-1} in the expansion for |i| < |o|. Each factor has nonnegative coefficients for J <= n-1:
- x/L(x) = int_0^1 (1-x)^s ds. So 1/L(x) = 1/x - f(x) with x f(x) = int_0^1 (1-(1-x)^s) ds, and (1-x)^s has coefficients -s(1-s)...(m-1-s)/m! <= 0 for m >= 1. So f = sum f_m x^m with f_m >= 0. Hence D = 1/(io) + sum_{m>=1} f_m (o^m - i^m)/(o-i) has nonnegative coefficients.
- (o-i)^{-(n-J)} with n-J >= 1 has nonnegative coefficients in the region |i| < |o|.
- x(1-x)^{-1-2eps}/L(x) = int_0^1 (1-x)^{s-1-2eps} ds. The exponents are negative, so all coefficients are nonnegative.
- x(1-x)^{-1+eps}/L(x) = int (1-x)^{-b} db over b in (-eps, 1-eps). Its x^m coefficient is int (b)_m db/m!. For 0 < b < eps the sum (b)_m + (-b)_m = b[(1+b)_{m-1} - (1-b)_{m-1}] is nonnegative, and (b)_m >= 0 for b >= 0. As eps <= 1/2 the integral is nonnegative.

So U_K >= 0 for K <= n-1. Multiplication by 1+z-c with 0 <= c <= 1 maps nonnegative Legendre coefficients to nonnegative ones, since z P_J = ((J+1)P_{J+1}+J P_{J-1})/(2J+1). As 4eps/N < 1, the first part in (6.4) is nonnegative. Hence
R_{n,J} >= -(2J+1)|V_J| for 0 <= J <= n-3. (6.6)

**Step 3 (a bound for Lambda_J).**
**Lemma 6.1.** For J >= 0 and complex p with |p| >= 4(J+1): |Lambda_J(p)| <= 3 sqrt(J+1) |p|^{-1} exp(-Z Re(1/p) + 2(J+1)^3/|p|^2).
*Proof.* J = 0 is clear. For J >= 1 take the circle |k| = J in the residue formula. Then |Lambda_J| <= J! J^{-J} |p|^{-1} max exp(Re k - (J+1) Re log(1+k/p)). As |k/p| <= 1/4, |log(1+k/p) - k/p| <= (2/3)|k/p|^2. So the exponent is at most J|1-(J+1)/p| + (2/3)(J+1)J^2/|p|^2. Use |1-v| <= 1 - Re v + |v|^2/2. The exponent is at most J - Z Re(1/p) + J(J+1)^2/(2|p|^2) + (2/3)(J+1)J^2/|p|^2 <= J - Z Re(1/p) + 2(J+1)^3/|p|^2. Finally J! <= e sqrt(J) (J/e)^J. QED

**Step 4 (J <= J* := 3 sqrt(N) log N).** Let n >= n0, with n0 an absolute constant that is enlarged when needed. In particular J* <= n-3. In (6.3) deform the contour to the cut [1,inf). This is allowed because L(xi) vanishes only at xi = 0 on the principal sheet, the integrand decays at infinity, and the singularity at xi = 1 is integrable. With xi = 1+r and r = e^{-l},
|V_J| <= (2/(pi eps)) int_0^inf (1+r)^{-n-1} r^{-2eps} |N Lambda_J'(p) + (eps/2) Lambda_J(p)| dr, p = N(l + i pi). (6.7)
Here |p| >= pi N. Cauchy's estimate for Lambda_J' on the disc of radius |p|^2/(2(Z+|p|)) <= |p|/2 around p, in which |1/p'-1/p| <= 1/(Z+|p|), together with Lemma 6.1 and J^3/N^2 = O(1), Z/N <= C log^2 N, gives
|N Lambda_J' + (eps/2)Lambda_J| <= C sqrt(J+1) N^{-1} log^2 N exp(-Z l/(N(l^2+pi^2))). (6.8)

*Part r > 1.* There l < 0, and the last exponential is at most e^{Z/(2 pi N)} <= e^{C log^2 N}. As int_1^inf (1+r)^{-n-1} dr = 2^{-n}/n, this part of the integral is at most e^{-n/2} for n >= n0.
*Part l in (0,1).* (1+r)^{-n-1} <= (1+1/e)^{-n} <= e^{-0.3 n}.
*Part l >= 1.* Put delta = 1/200, gam^2 = 1-2eps-delta and X = l + pi^2/l. Then Z l/(N(l^2+pi^2)) = Z/(N X), and gam^2 l >= gam^2 X - pi^2. So
(1-2eps) l + Z/(N X) >= delta l + gam^2 X + Z/(N X) - pi^2 >= delta l + 2 gam sqrt(Z/N) - pi^2.
Hence int_1^inf e^{-(1-2eps)l - Z/(NX)} dl <= (e^{pi^2}/delta) e^{-2 gam sqrt(Z/N)}.
As sqrt Z >= J, altogether
|V_J| <= (C/eps) sqrt(J+1) N^{-1} log^2 N [ e^{-2 gam J/sqrt N} + e^{-n/4} ]. (6.9)

*Comparison with Q_J.* For xi > 0, Q_J(cosh xi) = sum_{k>=0} c_k e^{-(J+1+2k)xi} with c_k > 0 and c_0 = sqrt(pi) Gamma(J+1)/Gamma(J+3/2) (the classical expansion sqrt(pi) Gamma(J+1)/Gamma(J+3/2) e^{-(J+1)xi} 2F1(1/2, J+1, J+3/2, e^{-2xi})). (6.10)
Since Gamma(J+3/2)/Gamma(J+1) <= sqrt(J+1), Q_J(cosh xi) >= e^{-(J+1)xi}/sqrt(J+1). Let cosh th_n = zeta_n. Then sinh(th_n/2) = sqrt((1+eps)/N) and th_n <= 2 sqrt((1+eps)/N). Hence
|V_J|/Q_J(zeta_n) <= (C/eps) (J+1) N^{-1} log^2 N [ exp(2J(sqrt(1+eps)-gam)/sqrt N) + e^{-n/5} ].
For eps <= 1/200, sqrt(1+eps) - gam <= 1.0025 - 0.9924 = 0.0101. With J <= 3 sqrt N log N the exponential is at most N^{0.061}. So the ratio is at most (C/eps) N^{-1/2+0.061} log^3 N <= (C/eps) n^{-1/4}. With (6.6) this proves the proposition for J <= J*, n >= n0.

**Step 5 (J > J*, n >= n0).** Let E be the ellipse z = cosh(2th_n + i phi). Neumann's formula gives R_{n,J} = ((2J+1)/(2 pi i)) int_E R_n(z)Q_J(z) dz. By (6.10) |Q_J(z)| <= Q_J(cosh 2th_n) <= e^{-(J+1)th_n} Q_J(zeta_n) on E. As th_n/2 = arsinh(sqrt((1+eps)/N)) >= N^{-1/2}(1-1/(6N)), J th_n >= 5.9 log N for J > J*. So
|R_{n,J}| <= C (2J+1) N^{-5.9} Q_J(zeta_n) max_E |R_n|. (6.11)
*Claim:* max_E |R_n| <= (C/eps) N^{5.1}.
For the right half of E write z = cosh(2th_n+2i psi), |psi| <= pi/4. Then a = b0 + N sinh^2(th_n+i psi) with b0 = 1-eps. For the left half use a' = 1-n-a, for which (a)_n = (-1)^n (a')_n and a' = b0 + N sinh^2(th_n + i psi) with b0 = 2eps. In both cases |R_n| <= (C N/eps) |(a)_n|/n!, with a' for a on the left half. Write a = xr + i yi. Then xr = b0 + N(sinh^2 th_n cos^2 psi - cosh^2 th_n sin^2 psi) and yi = 2N sinh th_n cosh th_n sin psi cos psi. Since N sinh^2 th_n = 4(1+eps)(1+(1+eps)/N) <= 4.03 for n >= n0, xr <= 5.03. Also xr >= -0.52 N, and with m = -xr we have N cosh^2 th_n sin^2 psi <= m + 6 and |yi| <= 2 sqrt(4.03(m+6)).
We use |Gamma(n+a)| <= Gamma(n+xr).
- If xr >= 1/2, then a lies in a fixed compact set, 1/|Gamma(a)| <= C, and Gamma(n+xr)/n! <= C n^{xr-1} <= C n^{4.03}.
- If xr < 1/2, then 1/|Gamma(a)| = |Gamma(1-a) sin(pi a)|/pi <= Gamma(1+m) e^{pi|yi|}. So |(a)_n|/n! <= B(m) e^{pi |yi|} with B(m) = Gamma(1+m)Gamma(n-m)/Gamma(n+1) and -1/2 < m <= 0.52 n + 1. B is log-convex in m, B(-1/2) <= C, and B(0.6 n) <= C n e^{-0.67 n} by Stirling's formula. By convexity log B(m) <= C + log n * (m+1/2)/(0.6n) - m <= C - 0.9 m. (For n >= n0 the logarithmic term is below 0.1 m + 1.) So the product is at most C exp(-0.9 m + 2 pi sqrt(4.03(m+6))) <= C.
This proves the claim. Then (6.11) gives |R_{n,J}| <= (C/eps) N^{-0.8}(2J+1)Q_J(zeta_n), which is stronger than needed.

**Step 6 (n < n0).** R_n vanishes for J > n+1. For J <= n+1, |R_{n,J}| <= (2J+1) max_{[-1,1]}|R_n| <= (C/eps)(2J+1), because eps R_n is bounded for bounded n. As zeta_n <= 3 and J <= n0+1, Q_J(zeta_n) >= Q_{n0+1}(3) > 0. So the bound holds with a suitable C. This completes the proof of Proposition 5.1. QED

## 7. What is used and what stays open

Used: the sum rules and positivity conditions of section 0, and nothing about the scalar sector. Lemma 3.1 uses that all heavy masses x >= X0 are allowed.
The constants C1 and M1 in Theorem 4 are not computed. It is not claimed that M_eps itself has nonnegative partial waves at all levels. The rate in Theorem 2 is an upper bound, and no matching lower bound is claimed.
