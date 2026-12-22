# Lower side of PC-90594: binding of the Pekar-Tomasevich bipolaron at U/alpha = 2.3354

## 1. Setting and result

Notation. D(f,g) is the double integral of f(x) g(y)/|x-y| over R^3 x R^3. For normalized psi in H^1(R^6),

P_nu[psi] = int(|grad_1 psi|^2 + |grad_2 psi|^2) + nu int |psi|^2/|x1-x2| - D(rho,rho),

where rho is the total one-particle density of psi (its integral is 2). f(nu) = inf P_nu. The one-polaron energy is
e_P = inf { T(phi) - D(phi^2,phi^2) : ||phi|| = 1 } with T(phi) = ||grad phi||^2. The conventions are those of
Frank, Lieb, Seiringer and Thomas (arXiv:1004.4892, eqs. (1.9) to (1.12)). nu_PT is the supremum of all nu with f(nu) < 2 e_P.

**Theorem.**
1. The rescaled Pekar ground state (Section 2) has shooting parameter s* with
   1.088637079429044995767 < s* <= 1.088637079429044995773.
2. -0.108512805228097327 <= e_P <= -0.108512805228097326.
3. f(2.3354) <= -0.217027940894.
4. f(2.3354) < 2 e_P. Hence f(nu) < 2 e_P for all nu <= 2.3354, nu_PT > 2.3354 and C* >= 1.1677.
5. 2 e_P - f(2.3) >= 0.0054 and 2 e_P - f(2.33) >= 0.00082.

The numbers are certified by `verify.py` in ball arithmetic on integers. The analytic steps are below.

## 2. The Pekar minimizer as a shooting problem

**Lemma 1 (minimizer).** e_P is finite, negative and attained by a function phi > 0 that is radial and nonincreasing in |x|,
of class C^2. It satisfies -Delta phi = W phi with W = lambda + 2 phi^2 * |x|^-1, lambda = 3 e_P, and T(phi) = -e_P.

This is due to Lieb (1977). A proof is included so that the result can be checked from this file.
*Proof.* By Cauchy-Schwarz and Hardy's inequality, sup_x int phi^2(y)/|x-y| dy <= 2 ||phi|| ||grad phi||. So for ||phi|| = 1,
T - D >= T - 2 sqrt(T) >= -1, and T is bounded along minimizing sequences. Replacing phi(x) by t^{3/2} phi(t x) gives t^2 T - t D,
which is negative for small t, so e_P < 0. Take a minimizing sequence. The symmetric decreasing rearrangement does not increase T
and does not decrease D (Riesz), so the sequence can be taken radial, nonnegative and nonincreasing. It is bounded in H^1. A subsequence
converges weakly in H^1 to some phi, and strongly in L^{12/5} by the compact embedding of radial H^1 functions (Strauss). D(phi^2,phi^2)
is continuous on L^{12/5} by the Hardy-Littlewood-Sobolev inequality, and T is weakly lower semicontinuous. So T(phi) - D(phi^2,phi^2) <= e_P < 0,
hence phi is not 0. Let theta = ||phi||^2, which lies in (0,1]. The scaling phi(x) = theta^2 g(theta x) with ||g|| = 1 gives
T - D = theta^3 (T(g) - D(g^2,g^2)) >= theta^3 e_P. If theta < 1 this is larger than e_P, a contradiction. So theta = 1 and phi is a minimizer.
The Euler-Lagrange equation is -Delta phi - 2 (phi^2 * |x|^-1) phi = lambda phi with lambda = T - 2D. Minimality of t^2 T - t D at t = 1 gives
2T = D, so e_P = T - D = -T and lambda = -3T = 3 e_P. 

Regularity, step by step. (i) W is bounded, by the Hardy bound above. (ii) So Delta phi = -W phi is in L^2, and phi is in H^2(R^3). By the Sobolev embedding of
H^2(R^3), phi is bounded and Hoelder continuous with exponent 1/2. (iii) phi^2 is then bounded, integrable and Hoelder continuous. Its Newton potential phi^2 * |x|^-1 is
therefore C^2, satisfies -Delta(phi^2 * |x|^-1) = 4 pi phi^2 pointwise, and tends to 0 at infinity. So W is C^2 and W -> lambda at infinity. (iv) W phi is locally
Hoelder continuous, so phi is C^2 by interior Schauder estimates, and the equation holds pointwise.

Positivity. If phi(r0) = 0 for a smallest r0 > 0, then phi = 0
for r >= r0 by monotonicity, so phi'(r0) = 0. The function r phi solves the linear equation (r phi)'' = -W (r phi) with zero value and zero derivative at r0,
so phi = 0 everywhere, a contradiction.
The case r0 = 0 is excluded because phi is nonincreasing and not 0. QED

**Scaling.** W is radial and continuous, and by Newton's theorem it is nonincreasing in r. Since int W phi^2 = T > 0, W(0) = W0 > 0.
Define u*, V* by W(x) = W0 V*(sqrt(W0) |x|) and phi(x) = c u*(sqrt(W0) |x|) with c = W0/sqrt(8 pi). From -Delta W = 8 pi phi^2 one gets

(S)  -Delta u = V u,  -Delta V = u^2,  V(0) = 1,  u'(0) = V'(0) = 0,  u(0) = s,

in radial variables, with s = s* := u*(0) > 0. For s > 0 write (u_s, V_s) for the solution of (S), and
m_s(r) = int_0^r u_s^2 t^2 dt = -r^2 V_s'(r). Put M = m_*(infinity) and V_inf = lim V*(r) = lambda/W0 < 0.
The condition ||phi|| = 1 reads c^2 W0^{-3/2} 4 pi M = 1, that is W0 = 4/M^2. With lambda = 3 e_P this gives

(E)  e_P = (4/3) V_inf / M^2.

Integration by parts gives V_s(r) = 1 - int_0^r u_s^2 t dt + m_s(r)/r. With q = r V this says q' = V + r V' = V - m/r, so

(Q)  q_s'(r) = 1 - int_0^r u_s^2 t dt,  m_s(r) = q_s(r) - r q_s'(r),  V_inf = 1 - int_0^infinity u*^2 t dt.

## 3. Comparison in the shooting parameter

**Lemma 2.** Let s1 > s2 > 0 and let both solutions exist on [0,rho] with u_{s2} > 0 on [0,rho]. Then on (0,rho]: u_{s1} > u_{s2},
m_{s1} > m_{s2}, V_{s1} < V_{s2}, and (u_{s1}/u_{s2})' > 0.
*Proof.* Suppose u_{s1} > u_{s2} on [0,rho') with rho' <= rho. On (0,rho') we have m_{s1} > m_{s2}, so V_{s1}' < V_{s2}' and V_{s1} < V_{s2}.
Let w = r^2 (u_{s1}' u_{s2} - u_{s1} u_{s2}'). Then w(0) = 0 and w' = r^2 (V_{s2} - V_{s1}) u_{s1} u_{s2} > 0, so w > 0 and u_{s1}/u_{s2} is strictly
increasing on (0,rho'). At rho' the ratio is therefore larger than s1/s2 > 1. So there is no first point in [0,rho] where
u_{s1} = u_{s2}, and the statements hold on all of (0,rho]. QED

**Lemma 3 (two tests).** (a) If u_s has a zero, then s < s*. (b) If u_s > 0 on [0,R] and u_s'(R) >= 0 for some R > 0, then s >= s*.
*Proof.* Recall u* > 0 and u*' <= 0 everywhere. (a) s = s* is impossible because u* > 0. If s > s*, Lemma 2 with u_{s2} = u* gives u_s > u* > 0
wherever u_s exists, a contradiction. (b) Suppose s < s*. By Lemma 2, u*/u_s is strictly increasing on (0,R], and in the proof w > 0 at R, so
u_s'(R)/u_s(R) < u*'(R)/u*(R) <= 0, a contradiction. QED

Uniqueness of the minimizer is not needed: the enclosure below holds for any one minimizer as in Lemma 1, and e_P is one number.

*Remark.* If s1* > s2* both came from minimizers, then w would be increasing and positive, while both functions and their derivatives decay
exponentially, so w tends to 0, a contradiction. This is the known uniqueness statement (Lieb 1977, and Choquard, Stubbe, Vuffray, arXiv:0712.3103).

**Lemma 4 (enclosure of e_P).** Let s1 < s* <= s2. Let u_{s1} > 0 on [0,R1], u_{s2} > 0 on [0,R2], R1 <= R2, V_{s1}(R1) < 0, and let
0 < kappa <= sqrt(-V_{s1}(R1)). Put p2 = R2 u_{s2}(R2). Then

- m_{s1}(R1) <= M <= m_{s2}(R2) + p2^2/(2 kappa),
- q_{s2}'(R2) - p2^2/(2 kappa R2) <= V_inf <= q_{s1}'(R1).

*Proof.* Lemma 2 for the pair (s*, s1) gives u_{s1} <= u* and V* <= V_{s1} on [0,R1]. Lemma 2 for (s2, s*) gives u* <= u_{s2} on [0,R2]
(with equality if s2 = s*). The lower bound for M and the upper bound for V_inf follow from (Q) by dropping the integrals over r > R1.
For the other two, V* is nonincreasing, so V*(r) <= V*(R1) <= V_{s1}(R1) <= -kappa^2 for r >= R2 >= R1. The function p = r u* satisfies p'' = -V* p >= kappa^2 p
for r >= R2. It tends to 0, because u* is nonincreasing and square integrable, so r^3 u*(r)^2 <= 3 M. Let g(r) = p(R2) e^{-kappa (r-R2)}. Then z = p - g satisfies
z'' >= kappa^2 z, z(R2) = 0 and z -> 0. A positive maximum of z would give z'' > 0 there, which is impossible, so p <= g.
Hence int_{R2}^infinity u*^2 t^2 dt = int p^2 dt <= p(R2)^2/(2 kappa), and int_{R2}^infinity u*^2 t dt = int p^2/t dt <= p(R2)^2/(2 kappa R2), with p(R2) <= p2. QED

By (E), with V_inf < 0, a lower bound of V_inf and a lower bound of M give a lower bound of e_P, and upper bounds of both give an upper bound.

## 4. Validated integration

With p = r u and q = r V the system (S) is r p'' = -p q and r q'' = -p^2. `verify.py` encloses (p, p', q, q').

**Start at 0.** Let u = sum a_k r^{2k} and V = sum b_k r^{2k}, with a_0 = s, b_0 = 1 and
(2k+2)(2k+3) a_{k+1} = -sum_{i<=k} a_i b_{k-i}, (2k+2)(2k+3) b_{k+1} = -sum_{i<=k} a_i a_{k-i}.
Let A = max(1,s). Then |a_k|, |b_k| <= A (A/6)^k. This holds for k = 0. If it holds up to k, the next coefficient is at most
(k+1) A^2 (A/6)^k/((2k+2)(2k+3)) = A^2 (A/6)^k/(2(2k+3)) <= A (A/6)^{k+1}, since 2(2k+3) >= 6. With x = A r^2/6 < 1 the tail from index N is at most
A r x^N/(1-x) for p and q, and A x^N ((2N+1)/(1-x) + 2x/(1-x)^2) for p' and q'. The program uses r = 3/2 and N = 90. It also checks
s - A x/(1-x) > 0, which gives u > 0 on [0,3/2].

**Step from r0 to r0+h.** Let p = sum p_k t^k and q = sum q_k t^k with t = r - r0. The equations give
r0 (k+2)(k+1) p_{k+2} = -(k+1) k p_{k+1} - sum_{i<=k} p_i q_{k-i}, and the same with q_{k+2}, q_{k+1} and p_i p_{k-i}.
Choose B >= |p_0|, |q_0| and theta > 0 with B theta >= |p_1|, |q_1| and 1/(r0 theta) + B/(2 r0 theta^2) <= 1. Then |p_k|, |q_k| <= B theta^k for all k.
Induction: |p_{k+2}| <= (k/(k+2)) B theta^{k+1}/r0 + B^2 theta^k/((k+2) r0) = B theta^{k+2} (k/((k+2) r0 theta) + B/((k+2) r0 theta^2)) <= B theta^{k+2}, and the same
for q. With y = theta h <= 1/2 the tails from index N = 70 are at most B y^N/(1-y) for p, q and B theta y^{N-1} (N/(1-y) + y/(1-y)^2) for p', q'.
In particular the series converge on [0,h] and represent the solution, which therefore exists there.

**Positivity.** On each of 8 subintervals of a step, p is at least its value at the midpoint, minus half the length times a bound of the derivative of the Taylor
polynomial, minus the tail. A radius is accepted for R1 or R2 only if all these lower bounds up to it are positive.

**Rounding.** A ball (m,e) of integers stands for [(m-e) 2^-220, (m+e) 2^-220]. Every operation rounds the radius up by enough units to cover the rounding of the center.

**Outcome.** For s1 = 1.088637079429044995767 the program certifies p < 0 at some radius below 40, so u_{s1} has a zero and s1 < s* (Lemma 3a).
For s2 = 1.088637079429044995773 it certifies p > 0 up to R2 = 29.87109375 and r p' - p = r^2 u' >= 0 there, so s2 >= s* (Lemma 3b). This is Claim 1.
Lemma 4 with R1 = 29.3203125 gives M in [3.6187012378236568, 3.6187012378236569] and V_inf in [-1.0657312783654511, -1.0657312783654510], and (E) gives Claim 2.

## 5. The upper bound on f

**Lemma 5 (linearization).** Let sigma be a finite real combination of Gaussians. For every normalized psi,
P_nu[psi] <= int(|grad_1 psi|^2 + |grad_2 psi|^2) + nu int |psi|^2/|x1-x2| - 2 D(rho,sigma) + D(sigma,sigma).
*Proof.* D(rho-sigma, rho-sigma) >= 0, because the Fourier transform of 1/|x| is positive. Expand. QED

(The same inequality used for e_P would bound e_P from above, not from below. That is why Sections 2 to 4 are needed.)

**Trial function.** psi = sum_{i=1}^{106} c_i (g_i(x1,x2) + g_i(x2,x1)), g_i = exp(-a_i x1^2 - 2 b_i x1.x2 - d_i x2^2), with A_i = [[a_i,b_i],[b_i,d_i]] positive definite
(checked exactly). sigma = sum_k w_k (beta_k/pi)^{3/2} exp(-beta_k x^2), 16 terms. All numbers are integers times 10^-9 in `certificate.json`, and the c_i are integers.
A common factor of the c_i has no effect.

**Matrix elements.** Let A, B be two such matrices, C = A + B, and let g_A g_B = exp(-x^T C x). With S = int g_A g_B = (pi^2/det C)^{3/2} and < > the average for the
probability density g_A g_B/S, which is Gaussian with covariance C^{-1}/2 in each of the three directions:

- int grad g_A . grad g_B = 4 S < x^T A B x > = 6 S tr(A C^{-1} B).
- For a centered isotropic Gaussian vector y in R^3 with variance v per component, <1/|y|> = sqrt(2/(pi v)).
- x1 - x2 has variance (C^{-1}_{11} + C^{-1}_{22} - 2 C^{-1}_{12})/2. So <1/|x1-x2|> = (2/sqrt(pi)) (det C/(C_11 + C_22 + 2 C_12))^{1/2}.
- If y is independent of x_j with density (beta/pi)^{3/2} exp(-beta y^2), then <1/|x_j - y|> = (2/sqrt(pi)) (C^{-1}_{jj} + 1/beta)^{-1/2}.
- D of the normalized Gaussians with exponents beta and beta' is (2/sqrt(pi)) (1/beta + 1/beta')^{-1/2}.

By the exchange symmetry the sums over both symmetrized factors reduce to twice the sums over (g_i, g_j) and (g_i, g_j swapped), and the factor 2 cancels in the
quotients. The program evaluates these sums. It returns enclosures of K and R such that P_nu[psi/||psi||] <= K + nu R for all nu, with R the repulsion integral.

**Outcome.** K + 2.3354 R <= -0.217027940894 (Claim 3), while 2 e_P >= -0.217025610456194654. So f(2.3354) < 2 e_P with a margin of at least 0.0000023304. The same K and R at
nu = 2.3 and nu = 2.33 give Claim 5.

## 6. Consequences (Claim 4)

f is nondecreasing in nu because the repulsion term is nonnegative. So f(nu) < 2 e_P for all nu <= 2.3354. The bound f(nu) <= K + nu R is continuous in nu, so
the strict inequality holds slightly beyond 2.3354, and nu_PT > 2.3354.

Let U = 2.3354 alpha. The two-polaron energy satisfies E^(2)_U(alpha) <= alpha^2 f(U/alpha) (arXiv:1004.4892, eq. (1.12)). Lieb and Thomas proved
E^(1)(alpha) >= e_P alpha^2 - O(alpha^{9/5}) (arXiv:cond-mat/9512112, eq. (31) and the erratum).
Their conventions are the ones used here. The kinetic energy in their eq. (1) is p^2 and the field energy is sum a*a. Their coupling (4 pi alpha/V)^{1/2} sum_k |k|^-1 (...)
becomes, for V to infinity, sqrt(alpha) (4 pi)^{1/2} (2 pi)^{-3/2} int dk |k|^-1 (...), and (4 pi)^{1/2} (2 pi)^{-3/2} = 1/(sqrt(2) pi) is the constant in the field phi(x) of the problem.
The sign of the coupling is removed by a -> -a. Their Pekar functional, eq. (2), is alpha^2 times ours after scaling. No conversion factor is needed. So
2 E^(1)(alpha) - E^(2)_U(alpha) >= (2 e_P - f(2.3354)) alpha^2 - O(alpha^{9/5}) > 0 for all large alpha. There is binding at U = 2.3354 alpha for all large alpha, so
U_c(alpha) > 2.3354 alpha for these alpha, and C* >= 2.3354/2 = 1.1677.

## 7. What is not proved

- No statement is made that 2.3354 is optimal. The 106-term trial function was the best found in a short search. In that search the energies at nu = 2.3355 stayed above
  2 e_P by about 0.000013. This is floating-point evidence for this family only.
- All trial functions used are invariant under simultaneous rotations. Whether symmetry breaking lowers the energy near the threshold is open (stated as open in arXiv:1201.3954).
  A small floating-point test with 8 axially deformed Gaussians was inconclusive (`runs/aniso.log`).
- This is an answer to the lower side of the task only. Nothing is proved about the upper side.
- The step to C* uses binding for large alpha only. No explicit alpha is given beyond which binding holds, and nothing is claimed for small or moderate alpha.
