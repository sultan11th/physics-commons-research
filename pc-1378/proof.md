# A leakage bound for the revival fidelity of the period-three PXP orbit

All indices j of angles, tensors and densities are taken modulo 3. We write c_j = cos theta_j, s_j = sin theta_j, S_j = s_j^2.
Constants in the theorem are rounded outward. The computer-assisted steps are done by `verify.py` with error bounds, and Section 7 lists exactly what is computed.

## 1. Statement

H_L is the PXP Hamiltonian on a ring of L = 3n sites. psi_L(theta) is the normalized period-three matrix product state of the problem on the slice phi = 0.
F_L(T) = |<psi_L(0)|exp(-i H_L T)|psi_L(0)>|^2.

**Theorem.** 
1. The projected (TDVP) flow has a periodic orbit through x0 = (theta_1, 0, theta_3) with
   theta_3 = 0.604150450096365735 (error below 1e-18), theta_1 = pi - arctan(sin theta_3).
   In units of pi this is (0.8355593941, 0, 0.1923070610), the point (0.8356, 0, 0.1923) of the problem.
   The state returns for the first time at P = 3.552903116536988 (error below 1e-14). The angles return modulo 2 pi at 2P.
2. Let psi_L(0) be the state at x0. For T = P and for T = 2P the limit f_T = lim -(1/L) log F_L(T) exists, and

| T | certified range of f_T | certified lower bound of (int_0^T gamma dt)^2 |
|---|---|---|
| P | 0.001247 <= f_P <= 0.004561 | 0.037072 |
| 2P | 0 <= f_2P <= 0.014772 | 0.148289 |

Hence f_T <= (int_0^T gamma dt)^2 holds for this orbit, with T the period of the state and also with T the period of the angles.
The theorem is about the initial state at the crossing theta_2 = 0, the point that the problem names. It does not cover other starting points on the orbit.

## 2. The projected flow and the leakage in closed form

**Conventions.** Site i of type j has the tensor with angle theta_j. Up is 1 and down is 0. The matrix element of A_j between s_(j-1) and s_j is the weight
w_j(0,0) = c_j, w_j(1,0) = s_j, w_j(0,1) = i exp(-i phi_j), w_j(1,1) = 0. So psi(s) is a product of nearest-neighbour weights around the ring.
For each value of s_j we have sum over s_(j-1) of |w_j(s_(j-1), s_j)|^2 = 1. Hence, read from right to left, |psi|^2 is a Markov chain:
given s_j = 0, the site j-1 is up with probability S_j, and given s_j = 1 it is down. On a ring the corrections are of relative order (S_1 S_2 S_3)^(L/3),
because the product of the three transition matrices has eigenvalues 1 and -S_1 S_2 S_3. All limits per site below are therefore the values for the stationary chain, when S_1 S_2 S_3 < 1.

**Densities.** Let n_j be the probability that a site of type j is up and d_j = 1 - n_j. Stationarity gives n_(j-1) = d_j S_j. Solving the three equations,

d_j = m_j / (1 + S_1 S_2 S_3), m_j = c_(j+1)^2 + S_(j+1) S_(j+2).

Let pL_j = P(s_(j-1) = 0 | s_j = 0) = c_j^2 and pR_j = P(s_(j+1) = 0 | s_j = 0) = c_(j+1)^2 d_(j+1)/d_j. Then 1 - pL_j = n_(j-1)/d_j and 1 - pR_j = n_(j+1)/d_j.

**Lemma 1.** On the slice phi = 0 the projected flow on the full angle manifold keeps phi = 0, and

 theta_j' = -[ c_(j-1) + s_j s_(j+1) c_(j+1) m_(j+1)/m_j ],

 gamma^2 = (1/3) n_1 n_2 n_3 (1/d_1^2 + 1/d_2^2 + 1/d_3^2).

*Proof.* Assume first that no c_j or s_j vanishes. Put t_j = s_(j+1)/(c_j c_(j+1)). Changing s_j from 0 to 1, with both neighbours down, multiplies psi by
w_j(0,1) w_(j+1)(1,0) / (w_j(0,0) w_(j+1)(0,0)) = i t_j. So (-i H psi)/psi = sum over sites of r_j, where r_j = 0 unless both neighbours are down, and then
r_j = -i (i t_j) = t_j if s_j = 0, and r_j = -i/(i t_j) = -1/t_j if s_j = 1. This function is real.
The derivative of psi in theta_j, divided by psi, is the sum over sites of type j of D_j, where D_j = 0 if s_j = 1 and, for s_j = 0, D_j = c_j/s_j if s_(j-1) = 1 and D_j = -s_j/c_j if s_(j-1) = 0.
The derivative in phi_j, divided by psi, is -i times the number of up sites of type j, which is imaginary.

The flow minimizes || sum x_a' d_a psi + i H psi || over real velocities x_a'. In the real inner product with weight |psi|^2, real and imaginary functions are orthogonal.
So the phi velocities vanish. Also <i H> is imaginary and is the mean of a real function, so it is 0, and no phase term appears.

It remains to project the real additive function f = sum r_j on the functions D_j. Let F_j be the information of all sites k >= j. By the Markov property
E[D_j | F_j] = 0 and E[D_j^2 | F_j] = 1 if s_j = 0 (S_j c_j^2/S_j + c_j^2 S_j/c_j^2 = 1), and D_j = 0 if s_j = 1. Write f - E f = sum over j of (E[f | F_(j-1)] - E[f | F_j]). Given F_j, only the two-valued s_(j-1) is new, and it is random only when s_j = 0.
So each difference equals a_j D_j with a_j a function of F_j. Different terms are orthogonal, and so are different D_j. Per site, the projection on the span of the three type sums of D_j replaces a_j by its mean v_j given s_j = 0, and the
squared norm of the remainder is (1/3) sum_j d_j Var(a_j | s_j = 0). By definition theta_j' = v_j.

*Fluctuation of a_j.* Only r_j couples s_(j-1) with s_(j+1). Given s_j = 0 it equals t_j 1{s_(j-1) = 0} 1{s_(j+1) = 0}, and E[1{s_(j-1) = 0} D_j | s_j = 0] = -s_j c_j.
So a_j = const - s_j c_j t_j 1{s_(j+1) = 0} = const - (s_j s_(j+1)/c_(j+1)) 1{s_(j+1) = 0}. The variance is (S_j S_(j+1)/c_(j+1)^2) pR_j (1 - pR_j). With d_j S_j = n_(j-1), d_(j+1) S_(j+1) = n_j, pR_j = c_(j+1)^2 d_(j+1)/d_j and 1 - pR_j = n_(j+1)/d_j,
d_j Var(a_j | s_j = 0) = S_j S_(j+1) d_(j+1) n_(j+1)/d_j = n_(j-1) n_j n_(j+1)/d_j^2. This is the formula for gamma^2.

*Mean of a_j.* Let U_j(s) be the conditional expectation of sum_(k <= j) r_k given s_j = s and s_(j+1) = 0. The mean of r_k is 0, because the terms of a flip pair cancel, so the sums converge exponentially fast. Let Delta_j = U_j(1) - U_j(0).
Conditioning on s_(j-1): U_j(0) = c_j^2 t_j + U_(j-1)(0) + S_j Delta_(j-1). If s_j = 1, then s_(j-1) = 0 and the term r_(j-1) is absent, so U_j(1) = -1/t_j + U_(j-1)(0) - c_(j-1)^2 t_(j-1). Hence

 Delta_j = -1/t_j - c_(j-1)^2 t_(j-1) - c_j^2 t_j - S_j Delta_(j-1).

This cyclic linear system has a unique solution since S_1 S_2 S_3 < 1. It is Delta_j = -c_j/(s_(j+1) c_(j+1)): the right side becomes
-c_j c_(j+1)/s_(j+1) - c_(j-1) s_j/c_j - c_j s_(j+1)/c_(j+1) + s_j c_(j-1)/c_j = -c_j (c_(j+1)^2 + S_(j+1))/(s_(j+1) c_(j+1)).
Finally v_j = E[(U_(j-1)(s_(j-1)) + r_j) D_j | s_j = 0] = s_j c_j Delta_(j-1) - s_j c_j t_j pR_j = -c_(j-1) - s_j s_(j+1) c_(j+1) d_(j+1)/d_j.

Both formulas are real analytic in theta wherever m_1 m_2 m_3 != 0. The Gram matrix of the tangent vectors is diagonal with entries d_j per cell, and it is invertible there. So the formulas extend to zeros of c_j and s_j by continuity. QED

`verify.py` tests both formulas against a direct projection built from the tensors on an 18-site ring (part 1).

## 3. Symmetries and the periodic orbit

**State symmetries.** The map g_j: theta_j -> theta_j + pi, theta_(j+1) -> -theta_(j+1) changes psi only by a global sign, because it flips the sign of c_j and leaves all t_k unchanged.
By Lemma 1 the flow commutes with g_j. (theta_j' and theta_(j-1)' keep their values and theta_(j+1)' changes sign.) The maps g_1, g_2, g_3 commute and are involutions modulo 2 pi. When all c_j != 0, two angle triples with the same ring states (up to sign) differ by an element of the group they generate modulo 2 pi:
the state fixes all t_j, hence all c_j^2, the three signs of c_j are free, and then s_(j+1) = t_j c_j c_(j+1) is fixed.

**Reversors.** The velocity in Lemma 1 is even in theta. So if theta(t) is a solution, then -theta(-t) is one. On states, theta -> -theta multiplies the amplitude by (-1)^(number of up sites). We call this map D.
Combined with g_1 we get the reversor R1: (theta_1, theta_2, theta_3) -> (pi - theta_1, theta_2, -theta_3), up to 2 pi. It acts on states as D (up to sign) and fixes the points (pi/2, b, 0).

**Second reversor.** Where all c_j != 0, Lemma 1 gives, with t_j' = t_j s_j theta_j'/c_j + theta_(j+1)'/(c_j c_(j+1)^2),

 t_j' = -1 - t_j^2 [1 - (1 - pL_j)(1 - pR_j)] - t_j (t_(j-1) pL_(j-1) + t_(j+1) pR_(j+1)).

Here we used s_j c_(j-1)/c_j = t_(j-1) c_(j-1)^2, s_(j+1)/c_j = t_j c_(j+1), 1/c_(j+1)^2 = 1 + t_j^2 c_j^2, and s_(j+1) s_(j+2) c_(j+2)/(c_j c_(j+1)^2) = t_j t_(j+1) c_(j+2)^2.
The weights |psi|^2 are proportional to the product of t_j^2 over up sites, with the blockade. So pL and pR are functions of (t_1^2, t_2^2, t_3^2), and the reflection sigma of the ring about a site of type 1, which exchanges t_2 and t_3, exchanges pL and pR.
The system is therefore even in t and commutes with sigma. If t(tau) is a solution, so is -sigma t(-tau). On states this reversor is D sigma. It fixes the points with t_1 = 0 and t_3 = -t_2. For theta_2 = 0 we have t_1 = 0, t_2 = tan theta_3, t_3 = tan theta_1 / cos theta_3, so the condition is tan theta_1 = -sin theta_3.

**Lemma 2 (shooting).** Let x0 = (pi - arctan(sin c), 0, c) with 0 < c < pi/2, and suppose that the solution from x0 reaches (pi/2, b, 0) at time tau > 0, with m_j > 0 on the way and theta_2 in (0, pi) on (0, tau].
Then the orbit of the state is periodic with least period P = 4 tau. The angles return modulo 2 pi after 2P. Moreover
int_0^P gamma dt = 4 int_0^tau gamma dt and int_0^(2P) gamma dt = 8 int_0^tau gamma dt.

*Proof.* Let rho(t) be the ray of the ring state. By R1, theta(tau + s) = R1 theta(tau - s) for 0 <= s <= tau, so theta is defined on [0, 2 tau], theta(2 tau) = R1 x0 and rho(2 tau) = D rho(0).
Near t = 0 all c_j != 0, and the t-coordinates satisfy the system above. Its solution is unique, x0 is fixed by the second reversor, so rho(-t) = D sigma rho(t) for small t. Define rho(-t) = D sigma rho(t) for 0 <= t <= 2 tau.
This is a trajectory of the projected flow on [-2 tau, 2 tau]. At the ends, rho(-2 tau) = D sigma D rho(0) = sigma rho(0) and rho(0) = D sigma rho(0), so rho(-2 tau) = D rho(0) = rho(2 tau). By uniqueness the trajectory continues with period 4 tau.
In angles, the solution theta(t) for t > 2 tau and the reflected trajectory give the same rays near 2 tau, where all c_j != 0. Both are real analytic in t, so they agree as long as theta(t) exists. There the d_j are those of the reflected trajectory, with the types 2 and 3 exchanged, so the m_j stay bounded away from 0 and theta(t) exists up to 4 tau, and then for all times.
A site of type 1 has zero probability to be up exactly when theta_2 is a multiple of pi. On (0, 2 tau) this does not happen by assumption and by R1, and on (-2 tau, 0) it does not happen because D sigma keeps sites of type 1. So it happens only at multiples of 2 tau.
A period maps this set to itself, so the least period is 2 tau or 4 tau. It is not 2 tau, because rho(2 tau) = D rho(0) and the amplitudes of rho(0) with one up site and with no up site are both nonzero.
In angles, theta(4 tau) = g theta(0) with g in the group above. The flow commutes with g and g^2 is the identity modulo 2 pi, so theta(8 tau) = theta(0) modulo 2 pi.
The formula for gamma^2 is invariant under theta -> -theta, under g_j, and under the exchange of the types 2 and 3 (it is symmetric in the n_j). So gamma takes equal values at times related by both reversors. QED

**Certified solution.** `verify.py` integrates the flow and its derivative in c with interval arithmetic (integers scaled by 2^200, Taylor order 42 with a remainder over an a-priori enclosure of each step, 20 steps).
An interval Newton step for the two equations theta_1(tau) = pi/2, theta_3(tau) = 0 in the unknowns (c, tau) maps the box of radius 1e-22 around the stored centre into itself. The box therefore holds exactly one solution. The divisions prove m_j > 0.
The enclosures of theta_2 (and of theta_2' on the first step) prove 0 < theta_2 < pi on (0, tau]. They also prove S_1 S_2 S_3 < 1/4 on [0, tau] (both checks include the last interval of length 2e-22 around the stored tau), and by the symmetries on the whole orbit, as needed for Lemma 1. A lower Riemann sum of interval enclosures of gamma, valid for every start in the box, gives (4 int_0^tau gamma)^2 >= 0.037072 and (8 int_0^tau gamma)^2 >= 0.148289.
(Floating point gives 0.039241 and 0.156963.) This proves part 1 of the theorem and the last column of the table.

## 4. A transfer operator on site histories

**Real form.** Write psi(s) = i^(number of up sites) chi(s). Then chi(0) is real, and exp(-iHt) acts on chi as exp(tG) with a real G: a site with both neighbours down obeys chi(up)' = -chi(down), chi(down)' = chi(up). (-i times i^(-1) is -1 and -i times i is 1.)

At x0, w_2(1,0) = 0, so all sites of type 1 are down. For a cell, the amplitude in (s_2, s_3) is
alpha(0,0) = p = cos theta_3 cos theta_1, alpha(1,0) = sin theta_3 cos theta_1, alpha(0,1) = sin theta_1, alpha(1,1) = 0, and p^2 + alpha(1,0)^2 + alpha(0,1)^2 = 1. So psi_L(0) is exactly normalized.
The condition tan theta_1 = -sin theta_3 says **alpha(1,0) = -alpha(0,1)**.

**Histories.** Fix T > 0. A history is a piecewise constant map y: [0,T] -> {0,1} with finitely many flips. The measure is Lebesgue measure on the ordered flip times, summed over the number of flips and the starting value. Its total mass is 2 e^T.
Let u(y) and d(y) be the numbers of up and down flips. C(y,y') = 1 if y and y' are never both up, and 0 otherwise. Up to measure zero, C = 1 along the ring says exactly that every flip happens while both neighbours are down and that the blockade holds.
Let Omega be the set of histories that are down at 0 and at T, with measure mu of mass cosh T. It has an atom of mass 1 at the trivial history. Let H = L^2(Omega, mu), real, and s(x) = (-1)^(u(x)).

Define k(x,x') as the integral over histories y1, y2 of C(x,y1) C(y1,y2) C(y2,x') (-1)^(u(y1)+u(y2)) alpha(y1(0),y2(0)) alpha(y1(T),y2(T)), and K(x,x') = s(x) k(x,x').
Then |k| <= 4 e^(2T), so K is a Hilbert-Schmidt operator on H.

**Lemma 3.** <psi_L(0)|exp(-i H_L T)|psi_L(0)> = Tr K^n for L = 3n, n >= 2. In particular it is real.

*Proof.* Expand exp(TG) in the Dyson series of single flips. The series converges absolutely, since there are finitely many sites. Each term is a choice of flip times on every site. A flip up has the factor -1, a flip down has the factor +1, and the constraint is C between neighbours.
The initial and final amplitudes are products of alpha over cells and force the type 1 sites to be in Omega. Integrate over the histories of types 2 and 3 first. What remains is the cyclic integral of K(x_1,x_2)...K(x_n,x_1), which is Tr K^n for a Hilbert-Schmidt kernel and n >= 2. QED

**Lemma 4 (mirror symmetry).** Let (Jx)(t) = x(T - t) and U = sJ, that is (Ux)(y) = s(y) x(Jy) on functions. Then U is orthogonal, U = U^T = U^(-1), and K^T = U K U. Hence K^m U is symmetric for every m >= 1.

*Proof.* J preserves mu and Omega. On Omega, u = d, so s is invariant under J and U^2 = 1. In k(x',x), rename y1 = z2, y2 = z1. The constraints become C(x,z1) C(z1,z2) C(z2,x'). By alpha(1,0) = -alpha(0,1), alpha(z2,z1) = (-1)^(z1+z2) alpha(z1,z2) at both times.
Since u(z) - d(z) = z(T) - z(0), the total sign becomes (-1)^(d(z1)+d(z2)). On the other hand, reversing time in the integration variables shows that k(Jx,Jx') is the same integral, because J exchanges up and down flips and the two end times. So k^T = J k J.
Then K^T = k^T s = J k J s = J k s J = J s (s k) s J = U K U. Finally (K^m U)^T = U (K^T)^m = U U K^m U = K^m U. QED

**Trial functions.** Let phi_(-1) be the indicator of the trivial history (a unit vector). For n >= 0 and a rate r in (0,1], let phi_(n,r)(x) be s(x) times the integral over histories of n more sites to the right of x, of types 2, 3, 1, 2, 3, 1, ..., with the same constraints, signs and amplitudes,
where the site after the last one is down for all times, and where every flip of the last site has the extra factor r. (r = 1 for n = 0. A cell cut by the end contributes alpha(.,0).) By construction K^j phi_(n,r) = phi_(n+3j,r) and K^j phi_(-1) = phi_(3j-1,1).

**Matrix elements.** Every quantity below is a number x0^T exp(TG_w) x0 for a finite chain or ring w of at most 30 sites. In the word w the letters 0, 1, 2 stand for sites of type 1, 2, 3 with the rotation rule above, and F stands for a site of type 1 whose two flips both have rate +1. Two factors s(x) at one history cancel, which turns 0 into F.
Let [n] = 1 2 0 1 2 0 ... and [n]' = 2 1 0 2 1 0 ... (n letters each), let A_m = 1 2 (0 1 2)^(m-1), and let "rev" reverse a word. By Lemma 4, U phi_(n,r) is the same integral without s and with the sites on the left, so its word is [n]'. Then
- (phi_(a) | phi_(b)) has the word rev[a] F [b],
- (phi_(a) | U phi_(b)) has the word rev[a]' 0 [b],
- (phi_(a) | K^m U phi_(b)) has the word rev[a] F A_m F [b]',
- ||K^m||_HS^2 has the ring word F A_m F rev(A_m).

If a = -1 the letter F or 0 next to it is removed, since that site stays down.

## 5. One dominant eigenvalue from a rank-one trial operator

**Lemma 5.** Let A be a real Hilbert-Schmidt operator, u, v in H, c > 0, E = A - c u v^T, eps >= ||E||, mu = c (v|u), e1 = (v|E u), a >= ||E u||, b >= ||E^T v||. For r > eps put
eta(r) = c ( |e1|/r + a b/(r (r - eps)) ).
If mu > 0 and r + eta(r) < mu for some r > eps, then A has exactly one eigenvalue lambda with |lambda| > r, it is real and algebraically simple, and |lambda - mu| <= eta(r).

*Proof.* For |z| > eps let g(z) = 1 - c (v|(z - E)^(-1) u). When g(z) != 0, the resolvents satisfy (z - A)^(-1) - (z - E)^(-1) = (c/g(z)) (z - E)^(-1) u v^T (z - E)^(-1). Its trace is c (v|(z - E)^(-2) u)/g(z) = g'(z)/g(z).
Integrating around a small circle in |z| > eps, where E has no spectrum, shows that the algebraic multiplicity of an eigenvalue of A equals the order of the zero of g. (If g(z) != 0, z is in the resolvent set.)
From (z - E)^(-1) = 1/z + E/z^2 + E (z - E)^(-1) E/z^2 we get z g(z) = z - mu - w(z), w(z) = c e1/z + (c/z) (E^T v|(z - E)^(-1) E u), and |w(z)| <= eta(|z|), because ||(z - E)^(-1)|| <= 1/(|z| - eps).
eta is decreasing. On |z| = r we have |z - mu| >= mu - r > eta(r) >= |w|, and the same inequality |z - mu| > |w| holds on large circles. By Rouche's theorem z g(z) and z - mu have the same number of zeros in |z| > r, namely one. At this zero |lambda - mu| = |w(lambda)| <= eta(r).
A is real, so the conjugate of lambda is also an eigenvalue outside the disc, and lambda is real. QED

**Lemma 6.** Let A = K^m satisfy Lemma 5 with an eigenvalue lambda. Then f_T exists and f_T = -(2/(3m)) log lambda. In particular
-(2/(3m)) log(mu + eta(r)) <= f_T <= -(2/(3m)) log(mu - eta(r)).

*Proof.* The eigenvalues of K^m are the m-th powers of the eigenvalues kappa_i of K, with multiplicity. So exactly one kappa_1 has |kappa_1|^m > r, it is simple, |kappa_1|^m = |lambda|, and |kappa_i| <= r^(1/m) for the others. lambda > 0 because lambda >= mu - eta(r) > r.
For n >= 2, |Tr K^n - kappa_1^n| <= sum_(i >= 2) |kappa_i|^n <= r^((n-2)/m) ||K||_HS^2, using sum |kappa_i|^2 <= ||K||_HS^2. Hence Tr K^n/kappa_1^n -> 1, and by Lemma 3
-(1/(3n)) log |Tr K^n|^2 -> -(2/3) log |kappa_1| = -(2/(3m)) log lambda. QED

**Choice of the operator.** Take u = sum a_i phi_i, a finite combination of trial functions, v = U u and c > 0. With G_ij = (phi_i|phi_j) and C_ij = (phi_i|K^m U phi_j),

 ||E||_HS^2 = ||K^m||_HS^2 - 2 c a^T C a + c^2 (a^T G a)^2 =: eps^2.

By Lemma 4, E^T = U E U, so ||E^T v|| = ||U E u|| = ||E u|| and one bound serves for a and b.

**Two bounds for ||E u||.** The trivial one is eps ||u||. For the second one let m = 5, let kap be a real number, and put rho_j = K^j u - kap^j u. Since E u = K^5 u - mu u,

 E u = K^3 rho_2 + kap^2 rho_3 + (kap^5 - mu) u.

||rho_2|| and ||rho_3|| are explicit, since K^j u is again a combination of trial functions. For any matrix M let S = K^3 - sum M_ij phi_i (U phi_j)^T. Then

 ||S||_HS^2 = ||K^3||_HS^2 - 2 sum M_ij (phi_i|K^3 U phi_j) + sum_(ij) (G M)_ij (M G)_ij,
 ||K^3 rho_2|| <= ||S||_HS ||rho_2|| + || sum_i phi_i (M z)_i ||, z_j = (U phi_j|rho_2).

## 6. End of the proof

**T = P.** Take m = 3 and the six trial functions phi_(-1), phi_(n,1) with 0 <= n <= 4. The longest chain has 18 sites. The checker finds
eps^2 <= 0.001277, c ||u||^2 = 4.18466, mu = 0.987044 and, with the trivial bound for ||E u||, 0.979688 <= lambda <= 0.994400. So 0.001247 <= f_P <= 0.004561 < 0.037072 <= (int_0^P gamma)^2.

**T = 2P.** Take m = 5 and the sixteen trial functions phi_(-1), phi_(0,1), phi_(1,0.6), phi_(1,0.8) and phi_(n,r) with 2 <= n <= 5, r in {0.6, 0.8, 1}. The longest chain has 29 sites and the ring for ||K^5||^2 has 30 sites. The checker finds
eps^2 <= 0.280954, mu = 0.962120, ||S||_HS <= 1.4563, ||rho_2|| <= 0.00764 ||u||, ||rho_3|| <= 0.00765 ||u||, ||E u|| <= 0.02270 ||u|| (with kap = 0.9915) and c ||u||^2 = 40.1349.
Lemma 5 applies for example at r = 0.72 with margin 0.086, and it gives 0.895126 <= lambda <= 1.029113.
So f_2P <= 0.014772 < 0.148289 <= (int_0^(2P) gamma)^2. This proves part 2 of the theorem. QED

## 7. Error control in the matrix elements

**Rigor model.** The orbit and the leakage integral (Section 3) use interval arithmetic with outward rounding. The matrix elements use IEEE double precision, round to nearest, without directed rounding. Their errors are bounded a priori by the analysis below. The final inequalities use exact rational arithmetic with these bounds as radii.
The largest error bound of an element is below 1e-5 (at T = 2P). The criterion of Lemma 5 holds with margins 0.63 at P and 0.08 at 2P, so these errors are far from critical.
The claims on Lemmas 3 and 4 rest on the proofs in Section 4. The checker only tests them numerically on small instances (Claim 3).

Let G_w be the generator of a word with L sites, f letters F and end rates at most 1. The end rates are the extra factors r of the first and of the last site. If L = 1 the two rates multiply, because the single site is both ends. All statements are for the Euclidean norm.

1. *Norm of exp.* The rotation part of G_w is antisymmetric. Each letter F adds a symmetric operator of norm at most 1. So ||exp(t G_w)|| <= exp(f t).
2. *Norm of |G_w|.* For two neighbouring sites the entrywise absolute value of the two flips acts, for fixed other sites, on the states 00, 10, 01 as (part of) a star graph with two edges, whose norm is sqrt(2). Hence || |G_w| || <= R := sqrt(2) ceil(L/2).
3. *Halving.* Let D be the sign (-1)^(number of up sites with letters 0, 1, 2). Then G_w^T = D G_w D. So x0^T exp(T G_w) x0 = (D y')^T y with y = exp(T G_w/2) x0 and y' = exp(T G_w/2) D x0. Only the time T/2 is integrated, and the error growth is exp(f T/2).
4. *One step of length h.* Terms t_q = (h/q) G_w t_(q-1). If e_q bounds the error of the computed term, then e_q <= (h R/q)(e_(q-1) + g ||t_(q-1)||), where g = (row length + 12) 2^(-53) 1.01 covers the rounding of the sparse product and of the scaling. Each addition to the partial sum adds at most 2 * 2^(-53) times its norm.
   The omitted terms are bounded by a geometric series with ratio h R/(q + 1) < 0.7. The error of the state obeys err -> exp(f h) err + (local error).
5. *Data.* The stored doubles of p, alpha and T differ from the certified values by less than 1e-15 per cell and 4e-15 (8e-15 for 2P). The initial error is at most (number of cells) times (1e-15 + rounding). A time error dt changes the state by at most (exp(R dt) - 1) times its norm.
6. *Result.* The value and its bound, |y'| err + |y| err' + err err' + rounding of the scalar product, enter the formulas of Section 5 as balls with rational centre and radius. From there on the arithmetic is exact, and square roots are rounded up. The bounds in items 4 to 6 are evaluated in double precision with a factor 1 + 1e-9 per operation group, which exceeds their own rounding errors.

The trial coefficients a, the numbers c and kap and the matrix M come from floating-point linear algebra. They need no certificate, because Section 5 holds for every choice.

## 8. Relation to earlier work and what stays open

- Michailidis, Turner, Papic, Abanin, Serbyn (arXiv:1905.08564) state the bound as Eq. (12) and write that "its extension to the thermodynamic limit is non-trivial and at present it remains a conjecture". Their Appendix C.2 proves the finite-size bound sqrt(F) >= 1 - I_T^2/2, which is empty for large L because I_T^2 grows like L. Fig. 6(a) of that paper already shows by exact diagonalization that the leakage bounds f_T from above for this orbit and its deformations (parameter mu_3, with the PXP model at mu_3 = 0), and that f_T does not depend on the system size for mu_3 in [-0.6, 0.4]. So the inequality was known as a numerical fact at finite size. The proof and the existence of the limit are new.
- Return rates from the leading eigenvalue of a transfer matrix along the space direction are known as a numerical method (Andraschko and Sirker, arXiv:1312.4165). New here: a Hilbert-Schmidt operator on site histories, its mirror symmetry, and a certified isolated leading eigenvalue at a real revival time.
- The convergent expansion of the echo in arXiv:2210.11490 (Theorem 10) covers product states and much shorter times.
- Open: the same inequality for other initial points on this orbit (their conjecture allows any starting point on a trajectory, the result here uses the state at the crossing theta_2 = 0, as in the problem), for all other periodic orbits, and an argument without a computer.
