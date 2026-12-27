# The beta-function pattern at the two-flavor O(4) fixed point is exact decoupling, at every derivative order

## 0. Setting and answer

Fields: L = (sigma, pi) and H = (eta, -a), two real four-component fields. Write x = L^2/2, y = H^2/2, s = L.H.
Flow: the Wetterich equation with t = ln k,

  d_t Gamma = (1/2) Tr [ d_t R (Gamma^(2) + R)^(-1) ].   (1)

The regulator is block diagonal, R = diag(R_L, R_H), as in the source (there R is proportional to the identity, with or without a uniform factor Z).
The potential is V = m^2 I1 + a D + g1 I1^2 + g2 I2 + a2 D^2 + b1 I1 D + l1 I1^3 + l2 I1 I2 + a3 D^3 + b2 I1^2 D + b3 I1 D^2 + b4 I2 D.
Its quadratic part is (m^2+a) x + (m^2-a) y. P denotes the dimensionless heavy mass m^2-a.
The limit P -> infinity is taken with m^2+a and all other couplings fixed.

**The question** (arXiv:2404.00554, Sec. IV.2). At this fixed point the local potential approximation (LPA) gives beta_g1 = beta_a2 != beta_b1 and
beta_l1 = beta_a3 != beta_b2 = beta_b3. The source expected all of them to be equal in each group and writes
"It is not clear whether such a discrepancy is due to the LPA approximation."

**Answer.** The mismatches persist at every order of the derivative expansion, with field renormalization included. They have the exact values

  g1 : g2 : a2 : b1 = 1 : 0 : 1 : 2,   l1 : l2 : a3 : b2 : b3 : b4 = 1 : 0 : 1 : 3 : 3 : 0.   (2)

These are the coefficients of x^2 = (I1+D)^2/4 and x^3 = (I1+D)^3/8. They express that the light potential depends on L^2 only.
The sums g1+a2+b1 and l1+a3+b2+b3 flow exactly as the quartic and sextic couplings of the separate O(4) model.
The expected equality is not a consequence of decoupling. In the sextic sector it contradicts decoupling (Lemma 1d).

**What "beta" means here.** At an exact fixed point every full beta function is zero, so an inequality between them needs a reading.
There are three natural readings: (i) the loop parts of the beta functions, (ii) the full beta functions on the decoupled subspace away from the fixed point, (iii) the fixed-point
values of the couplings. The ratios (2) hold in all three. Reading (iii) needs one extra remark on the coupling of y^3 (Theorem 3c).

## 1. Dictionary

**Lemma 1.**
(a) I1 = x+y, D = x-y, I2 = 2xy - s^2/2.
(b) The coefficient of x^2 in V is g1+a2+b1. The coefficient of x^3 is l1+a3+b2+b3.
(c) V4 = q x^2 if and only if (g1,g2,a2,b1) = q (1,0,1,2)/4. V6 = u x^3 if and only if (l1,l2,a3,b2,b3,b4) = u (1,0,1,3,3,0)/8.
(d) Equal couplings g1=a2=b1=n, g2=0 mean V4 = n(3x^2+y^2). Equal couplings l1=a3=b2=b3=n, l2=b4=0 mean V6 = n(4x^3+4xy^2).
(e) Let g2=l2=b4=0. Then g1=a2 if and only if V4 has no xy term. And l1=a3 together with b2=b3 holds if and only if V6 has no x^2y term and no y^3 term.

*Proof.* Set A = M^dag M. Direct multiplication gives tr A = (sigma^2+eta^2+a^2+pi^2)/2 = x+y, and det M + det M^dag = Re[(sigma+i eta)^2 - (a+i pi)^2]/2 = (sigma^2-eta^2-a^2+pi^2)/2 = x-y.
For a Hermitian 2x2 matrix, tr[(A-(tr A/2)1)^2] = (tr A)^2/2 - 2 det A. Also det A = |det M|^2, where 4 det M = (sigma+i eta)^2-(a+i pi)^2 has real part
sigma^2-eta^2-a^2+pi^2 = 2(x-y) and imaginary part 2(sigma eta - a.pi) = 2s. So det A = [(x-y)^2+s^2]/4 and I2 = (x+y)^2/2-(x-y)^2/2-s^2/2 = 2xy-s^2/2.
This is (a). Insert (a) in V and collect monomials. The quartic part is
x^2 (g1+a2+b1) + xy (2g1-2a2+2g2) + y^2 (g1+a2-b1) - (g2/2) s^2. The sextic part has
x^3: l1+a3+b2+b3, x^2y: 3(l1-a3)+(b2-b3)+2(l2+b4), xy^2: 3(l1+a3)-(b2+b3)+2(l2-b4), y^3: (l1-a3)-(b2-b3), s^2x: -(l2+b4)/2, s^2y: -(l2-b4)/2.
This is (b). Both linear maps are invertible (their determinants are nonzero, checked exactly in claim 1), so (c) is the unique preimage, and x^2=(I1+D)^2/4, x^3=(I1+D)^3/8 give the values.
Substitution gives (d). For (e), the xy coefficient is 2(g1-a2). The x^2y and y^3 coefficients are 3u+w and u-w with u=l1-a3 and w=b2-b3. Both vanish if and only if u=w=0. QED

So the part of the pattern that looked regular (g1=a2, l1=a3, b2=b3) says that light-heavy terms are absent. The part that looked like a mismatch (b1 != g1, b2 != l1) is the
binomial factor of x^2 and x^3. Equal sextic couplings would contain the light-heavy interaction 4 n x y^2.

## 2. The flow at every order

**Theorem 1 (exact invariant subspace, any heavy mass).** Let Gamma = Gamma_1[L] + Gamma_2[H] at one scale, and let R be block diagonal. Then the right-hand side of (1) is
F_1[L] + F_2[H], where F_1 is the right-hand side of (1) for the theory of L alone with regulator R_L. So the form Gamma_1+Gamma_2 is preserved by the flow, Gamma_1 obeys the flow equation of the separate
O(4) model, and no truncation is needed.

*Proof.* The mixed second derivatives of Gamma vanish, so Gamma^(2)+R is block diagonal, its inverse is block diagonal, and the trace splits. The first block contains only Gamma_1 and R_L. QED

**Corollary 1.** Let Gamma_1 be O(4) invariant. This includes a field renormalization Z_L, field-dependent Z and Y functions, and terms with any number of derivatives.
At constant background, for every truncation,

  loop part of d_t V = F(x) + G(y),  F(x) = (1/2) int_q d_t R_L(q) [ 3/(A+R_L) + 1/(A+2xB+R_L) ],   (3)

with functions A(q^2,x) and B(q^2,x) defined by Gamma_1^(2)(q) = A 1 + B L L^T. The contributions of F to (g1,g2,a2,b1) and to (l1,l2,a3,b2,b3,b4) have the ratios (2).
If Gamma_2 is quadratic, then G is constant and the loop parts have the ratios (2) at every heavy mass. If Gamma_2 has self-interactions, then G contributes only to y^2 and y^3,
and this contribution vanishes as P -> infinity (Theorem 2).

*Proof.* For constant L the matrix Gamma_1^(2)(q) is symmetric, depends on q through q^2 by rotation invariance, and commutes with the O(3) that fixes L.
Such a matrix has the form A 1 + B L L^T. Its eigenvalues are A (three times) and A+2xB (once), which gives F(x). The chiral group SU(2)xSU(2) acts on L as SO(4), and parity adds a reflection, so the light symmetry
is O(4). The rest is Lemma 1c. For quadratic Gamma_2 the heavy block does not depend on fields. QED

**Field renormalization.** Let L_R = Z_L^(1/2) L k^(-1/2), and the same for H with a factor Z_H. For a uniform renormalization of M, Z_L = Z_H = Z. Put eta = -d_t ln Z_L.
A coupling of L^n in the potential has the full beta function -(3 - n(1+eta)/2) c + loop. So all four quartic couplings get the same linear coefficient -(1-2eta) and all six sextic
ones the same coefficient 3 eta. On the decoupled subspace the full beta functions therefore keep the ratios (2), and
d_t(g1+a2+b1) and d_t(l1+a3+b2+b3) are the O(4) beta functions with the same Z_L, eta and R_L. This is the matched field normalization of the question. If Z_H differs from Z_L, nothing changes,
because Z_H multiplies y only.

*Example (the source's regulator with uniform Z).* R = Z k^2 (1-q^2/k^2) theta(1-q^2/k^2) and field-independent Z. Then d_t R = Z k^2 [2 - eta(1-q^2/k^2)] theta, and every loop is the LPA loop times
int_0^1 q^2 [2-eta(1-q^2)] dq / int_0^1 2q^2 dq = 1 - eta/5. With p = 1+m^2+a, q = g1+a2+b1, u = l1+a3+b2+b3 and c = 1/(6 pi^2),

  beta_q = -(1-2eta) q + 24 c (1-eta/5)(2q^2/p - u)/p^2,   beta_u = 3 eta u - 24 c (1-eta/5) q (10 q^2/p - 9u)/p^3,
  beta_g1 = beta_a2 = beta_q/4, beta_b1 = beta_q/2, beta_l1 = beta_a3 = beta_u/8, beta_b2 = beta_b3 = 3 beta_u/8, others 0.   (4)

This holds for every value of eta. It is the calculation named as the entry point of the problem.

## 3. Generic light-heavy couplings at infinite heavy mass

Theorem 1 assumes the decoupled form. Now allow every chirally symmetric coupling between L and H.

**Hypotheses for Theorem 2.** Gamma = Gamma' + (P/2) int H^2. Gamma' is a truncation of finite derivative order, polynomial in the fields, with P-independent coefficients, invariant under the chiral group and parity.
At zero field there is a gap: Gamma_LL(q)+R_L(q) >= mu > 0 and Gamma'_HH(q)+R_H(q) >= -c_0 for all q. The integrals int_q |d_t R| (1+q^2)^n are finite for all n. For the flow of a derivative coupling of order 2j we also
assume that R is smooth enough for the expansion in the external momentum to that order. (The regulator of the source satisfies the integrability condition. It is known to be non-smooth at q=k, so for high derivative couplings a smooth regulator is needed. The potential flow does not need this.)

**Theorem 2.**
(a) The flow of every coupling of the truncation has a limit as P -> infinity, with an error at most C/P. The limit is the expansion in fields of
  (1/2) Tr [ d_t R_L (Gamma_LL[L,H] + R_L)^(-1) ],   (5)
where H is an external field.
(b) At H=0 this is the flow of the separate O(4) model with Gamma_1[L] = Gamma[L,0]. So Z_L, eta, m^2+a, g1+a2+b1, l1+a3+b2+b3 and all light derivative couplings flow as in the O(4) model, for arbitrary
light-heavy couplings. For the sums in the potential the error is at most C/P^2.
(c) If Gamma_LL does not depend on H, then (5) depends on L only and the loop parts have the ratios (2).

*Proof.* (a) At zero field Gamma^(2)+R is block diagonal. Indeed a term L_i H_i f(d^2) is odd under parity, which acts as L -> TL, H -> -TH with T = diag(1,-1,-1,-1), and the chiral SO(4) allows no other bilinear.
Let G_L and G_H be the two propagators at zero field. Then |G_L| <= 1/mu, and |G_H| <= 1/(P-c_0) for P > c_0. Write Gamma^(2)+R = G^(-1)+W with W the field-dependent part. The part of the right-hand side of (1)
with N fields is a finite sum of traces (1/2)(-1)^m Tr[d_t R G W G ... W G] with m <= N. Each W is polynomial in the momenta with P-independent coefficients. A term that contains at least one G_H is bounded by
(1/(P-c_0)) times a finite integral, which does not depend on P. Derivatives with respect to external momenta act on G by dG = -G d(G^(-1)) G, and G_H^(-1) = P + (P-independent), so each derivative keeps at least one factor
G_H and the same bound holds. The terms without G_H are the expansion of (5).
(b) At H=0 the operator Gamma_LL[L,0] is the second derivative of Gamma[L,0], which is an O(4)-invariant functional of L, so (5) is the O(4) flow. The restriction of V to H=0 is (m^2+a)x+(g1+a2+b1)x^2+(l1+a3+b2+b3)x^3 by Lemma 1b.
For the error in the potential take L constant and H=0, and let T_ij(L) be the mixed block. Take a reflection O of R^4 with O L = L. Invariance under L -> OL, H -> -OH gives O T O^T = -T.
Let n be the unit vector along L and e, f unit vectors orthogonal to L and to each other. The reflection along a third orthogonal direction fixes n, e and f and gives T_ef = 0, T_ne = 0, T_en = 0, T_nn = 0 and T_ee = 0. So the mixed block vanishes and the heavy part of the trace is
(1/2) int d_t R_H tr (P + Gamma'_HH + R_H)^(-1). Its field-dependent terms contain at least two factors G_H, so they are at most C/P^2.
(c) By hypothesis (5) is a functional of L only. It is O(4) invariant, so its potential is F(x). Use Lemma 1c. QED

**Remark (terms with one field H).** The internal parity map used here also allows terms with one H, three L and derivatives that are contracted with an internal epsilon tensor, for example with three derivatives and a second, spatial epsilon tensor.
They do not change the proof. Their mixed second derivative contains two further factors dL, so it vanishes at constant L. In Theorem 3b they are the couplings h_1.

**Remark (why the condition in (c) is needed).** For generic light-heavy couplings the sums are still exact but the ratios are not. For example in LPA with only the xy coupling h added, the loop part of the xy coefficient is
24 h q/p^3 in units of c, so beta_g1 - beta_a2 = 12 h q/p^3. The next section shows that such couplings are zero at the fixed point.

## 4. The fixed point

Let h_n denote all couplings with n fields H, for a truncation with finitely many couplings.

**Theorem 3.** Let Gamma_1* be a fixed point of the O(4) model in the truncation.
(a) *Existence.* Gamma_1*[L] plus the mass term of H is a fixed point at P = infinity. There g1:g2:a2:b1 and l1:l2:a3:b2:b3:b4 have the ratios (2), and the sums are the O(4) fixed-point couplings.
(b) *Uniqueness.* At P = infinity the beta functions are graded: beta(h_n) contains only products whose numbers of H fields add up to n. Suppose a fixed point has light part Gamma_1*. Let M_n be the matrix d beta(h_n)/d h_n at Gamma_1* with all h_j=0, j>=1.
If det M_n != 0 for all n >= 1, then all h_n vanish. (The mass P is not counted in h_2, because it is infinite.)
(c) *A pure-H coupling may be marginal.* Pure-H terms do not enter (5). So their value never changes the loop parts, and the ratios for the loop parts hold even if some M_n is singular only in the pure-H direction.
In LPA the coupling of y^3 is of this kind. Beyond LPA, Z_H is of this kind when H has its canonical dimension. With a uniform field renormalization its eigenvalue is 3 eta, so for eta > 0 it must be zero.

*Proof.* (a) Theorem 1 and Theorem 2c give the loop part F(x), which balances the scaling part because Gamma_1* is a fixed point. All other couplings have zero loop part and are zero.
(b) Expression (5) contains H only through Gamma_LL, so the number of H fields is additive in each product. This is the grading. Suppose h_1=...=h_(n-1)=0. Then the terms of (5) with n fields H are linear in h_n,
namely -(1/2) Tr[d_t R_L G Gamma_LL^(n) G] with G the full light propagator at Gamma_1*. So beta(h_n) = M_n h_n, and the fixed-point condition gives h_n=0. Induction on n finishes the proof.
(c) A pure-H term has no second L derivative. The scaling part of a coupling of H^6 without derivatives is -(3-6(1+eta)/2) = 3 eta. QED

**The sextic LPA of the source, exactly.** Measure V in units c = 1/(6 pi^2). The light equations at P = infinity are (4) with eta=0 and beta(m^2+a) = -2(p-1) - 12 q/p^2. If q != 0, beta_u=0 gives u = 10q^2/(9p), then beta_q=0 gives
q = 3p^3/64, and then p - 1 = -9p/32. So the only nontrivial solution is

  p = 32/41, m^2+a = -9/41, q = 3p^3/64, u = 10q^2/(9p).   (6)

In original units g1=a2=0.3299..., b1=0.6598..., l1=a3=0.3099..., b2=b3=0.9298.... The light-heavy blocks have det M_2 = 6669/1024 and det M_4 = -27/64, exact rational numbers. M_6 = 0 is the marginal y^3 direction of part (c).
So every light-heavy coupling vanishes at a fixed point with light part (6), and the fixed point is unique up to the free coefficient d of y^3. This gives a line of fixed points, on which l1-a3 = d/4 and b2-b3 = -3d/4 by Lemma 1.
The fixed-point values (reading iii) therefore have the ratios 1:1:3:3 at d = 0 only, which is the point with the pattern reported in the source. The quartic ratios, both sums and the loop parts (reading i) do not depend on d.

*Comparison with the printed beta functions of the source.* For a=a2=b1=a3=b2=b3=b4=0 the flow derived here equals Eqs. (17a)-(17e) of arXiv:2404.00554 at N_f=2, term by term, for m^2, g1, g2, l1 and l2 (claim 2, exact).

**Order d^2, solved (numerical).** The truncation has the potential up to six fields, Z_L, Z_H and all eleven invariants with four fields and two derivatives (2 light, 2 heavy, 7 mixed). The O(4) fixed point was solved for the regulator R = alpha q^2/(exp(q^2/k^2)-1).
For alpha=2 it has eta = 0.0437 and for alpha=1 eta = 0.0501. The loop parts have the ratios (2) to 1e-10. The sums agree with a separate O(4) program that shares no code. The matrices M_2 (11 couplings, without the pure-H coupling Z_H) and M_4 (5 couplings) are nonsingular, with
smallest eigenvalue modulus above 0.38, both for the canonical dimension of H and for a uniform Z.

**Beyond truncations (remark, uses exponents from the literature).** In the exact theory an eigenvalue of M_n is Delta - 3 + n(1+eta_H)/2 + m. Here Delta is the dimension of an operator of the O(4) fixed point and m the number of derivatives on H. A zero needs Delta = 3-m-n(1+eta_H)/2.
For n=2, m=0 this is 2-eta_H. The lowest O(4) operators that can couple to H_iH_j are the singlet with Delta = 3-1/nu = 1.663 (nu = 0.74817(20), arXiv:2112.03783) and the spin-2 operator with
Delta = 3-1.8145(5) = 1.186 (arXiv:1108.0491). Neither equals 2 or 2-eta = 1.964. For n=4, m=0 the value is 1-2eta_H, which is below both. For larger n or m it is at most 0 when eta_H >= 0, and there only the identity (a pure-H term) is left.
Other operators were not examined one by one, so this paragraph is evidence and not a proof.

## 5. Generic trajectories, and the negative eigenvalues in the literature

At P = infinity and with canonical dimension for H, several light-heavy couplings are relevant. The eigenvalues are -1, -0.83334, -0.5 in arXiv:1307.2184 (Eq. 37) and -eps, -5eps/6, -eps/2 in arXiv:1412.8026 (Eqs. 22-24).
In arXiv:1307.2184 they are called spurious and are removed by hand. The following normalization removes them without a choice.

**Unit-mass normalization.** Let H' be the dimensionless field H_phys M k^(-3/2) with a fixed mass M, so that P = M^2/k^2 and the mass term is H'^2/2. H' has dimension 3/2. In LPA, and in LPA with a uniform field-independent Z (often called LPA'), the function v(L,H') obeys

  d_t v = -3v + ((1+eta)/2) L.dv/dL + (3/2) H'.dv/dH' + (1/2) int_q { d_t R tr[...]^(-1)_LL + (d_t R/P) tr[...]^(-1)_HH },   (7)

where L is the renormalized light field, eta = 0 in LPA, d_t R includes the term -eta R for uniform Z, and [...] has the blocks q^2+R+v_LL, v_LH', v_H'H'+(q^2+R)/P. Its limit P -> infinity exists and 1/P itself scales with eigenvalue 2. The decoupled fixed point is v*(L)+H'^2/2.
Changing from H to H' adds n to the eigenvalue of a coupling with n fields H, because H'^n = P^(n/2) H^n up to a constant and P scales as k^(-2). The values above become 3, 1.16666, 1.5 and 4-eps, 2-5eps/6, 2-eps/2. All are positive.
The next theorem shows that this is general in LPA.

**Theorem 4 (LPA and LPA' with the full potential, any regulator).** Let eta > -1 be the anomalous dimension, defined from the light field at H=0 (eta = 0 in LPA). Let v* be a C^4 solution of the O(4) fixed-point equation on R^4 with q^2+R(q)+v*''(L) >= mu > 0 as matrices for all q and L. Let d_t R >= 0 be integrable and positive on a set of positive measure.
Consider a perturbation of v*(L)+H'^2/2 of the form f(L) times a homogeneous polynomial of degree n >= 2 in H', where f is C^2 and polynomially bounded. More generally take a finite sum of such terms with fixed n. If it is an eigenperturbation, d_t = lambda, then
Re lambda >= 3(n/2-1), with strict inequality unless all functions f are constant. So all light-heavy couplings are irrelevant at the decoupled fixed point. The only non-irrelevant direction with H' fields is the rescaling of the mass term H'^2. (Degree n=1 is excluded by parity, as in the proof of Theorem 2b.)

*Proof.* Linearize (7) at P = infinity. The mixed block v_LH' is first order in the perturbation and enters the light trace only through v_LH' (v_H'H')^(-1) v_H'L, which is second order. The heavy trace carries the factor 1/P. By Theorem 2b the perturbation does not change eta. So the linear equation is

  lambda f = 3(n/2-1) f + Q f,  Q f = ((1+eta)/2) L.grad f - tr(A(L) Hess f),  A(L) = (1/2) int_q d_t R (q^2+R+v*'')^(-2).   (8)

It holds for each component f separately, because Q acts on L only. A(L) is continuous, bounded and positive definite for every L. It remains to prove:

*Lemma 2.* If Q f = kappa f with f in C^2, polynomially bounded, possibly complex, and Re kappa <= 0, then f is constant (and kappa=0 or f=0).

Let w = |f|^2. Then Q w = 2 Re(kappa) w - 2 grad f* . A grad f, so Q w <= 0. Choose m so large that w/(1+|L|^2)^m -> 0 at infinity and put g = (1+|L|^2)^m. Then ((1+eta)/2) L.grad g = (1+eta) m |L|^2 (1+|L|^2)^(m-1), and |tr(A Hess g)| <= C (1+|L|^2)^(m-1) because A is bounded.
So Q g > 0 outside some ball B. For delta > 0 the function w - delta g has Q(w - delta g) < 0 outside B and tends to minus infinity. At a maximum in the open exterior of B the gradient would vanish and the Hessian would be negative semidefinite, so Q(w - delta g) >= 0 there, a contradiction.
Hence w - delta g <= max over the boundary of B of w. Let delta -> 0. Then w is bounded by its maximum over the closed ball B, so w attains its global maximum S.
*w is constant.* Suppose not. The set K = {w = S} is closed, nonempty and not all of R^4. Then there is an open ball U with center c and radius r, in the complement of K, whose closure meets K. By shrinking U towards a point of contact we may assume that the closure meets K in exactly one point z. On the shell r/2 <= |L-c| <= r put
b = exp(-j|L-c|^2) - exp(-j r^2). For large j one has tr(A Hess b) - ((1+eta)/2) L.grad b >= e^(-j|L-c|^2) [4j^2 a_0 r^2/4 - C j] > 0, with a_0 > 0 the smallest eigenvalue of A on the closure of U. So Q b < 0 on the shell.
For small e > 0 the function w - S + e b is <= 0 on both spheres that bound the shell (on the inner one w < S by compactness, on the outer one b = 0), and Q(w - S + e b) < 0. By the maximum argument above it is <= 0 on the shell. It vanishes at z, so its derivative along the outward normal is >= 0 at z.
The outward derivative of b at z is -2jr e^(-j r^2) < 0, so the outward derivative of w at z is positive. But z is a global maximum of w, where the gradient is zero. This is a contradiction. So w is constant.
Then 0 = Q w = 2 Re(kappa) w - 2 grad f*.A grad f with both terms <= 0, so grad f = 0. This proves the lemma.

By Lemma 2 every nonconstant f has Re kappa > 0, and a constant f has kappa = 0. Insert this in (8). QED

**Consequence.** To linear order, a flow that approaches the decoupled fixed point does so in the light-heavy sector as well once H is normalized to unit mass. The ratios (2) are then the infrared limit of the couplings, not only a property of a special line. With H of canonical dimension the coupling of y^2 grows fastest among the quartic ones on such a trajectory (it is driven by squares of the H^2 couplings), and since y^2 = (I1-D)^2/4 the raw ratios g1:a2:b1 drift to
1:1:-2. Note that g1=a2 holds in this case as well. Two trajectories tuned to criticality from generic couplings at finite anomaly show both facts (claim 6). Reading (iii) for a trajectory therefore depends on the normalization of H. The sum rules do not.

For the full-potential LPA fixed point with the source's regulator the lowest values of kappa are 0, 1.757, 3.734 for O(4) singlets, 1.152, 3.333 for spin 2 and 2.769 for spin 4 (numerical). The value 3-1.757 gives nu = 0.804. No value equals 2 (n=2) or 1 (n=4), so there is no resonance in Theorem 3b here either.

arXiv:1412.8026 reports that at finite anomaly the approach to the O(4) point has the exponent 2-5eps/3 and calls this a non-decoupling effect. Its own equations show that this concerns the rate and not the limit. In the notation of that paper the light-heavy couplings enter the light beta function (Eq. 15) only as f times a quadratic form in lambda, g2 and z.
There f = (k/M)^2/3 + O((k/M)^4) (Eq. 20), and g2 and z grow as (k/M)^(-5eps/6) (Eqs. 25, 27). So this term scales as (k/M)^(2-5eps/3). It vanishes in the infrared for eps < 6/5, in particular at eps = 1, and what remains is the O(4) beta function (Eq. 12).
In unit-mass normalization the same couplings scale as (k/M)^(2-5eps/6) and vanish too. So the fixed point and its ratios are unaffected. This is an argument at one loop in the scheme of that paper. The approach rate at finite k/M is not studied here.

## 6. What is proved, what is numerical, what is open

- Proved without truncation: Theorem 1. Proved for every finite derivative order: Corollary 1, Theorem 2, Theorem 3 (part b under the stated determinant condition). Proved exactly for the sextic LPA: the fixed point (6) and its uniqueness up to the marginal coupling of y^3. Proved for LPA and LPA' with the full potential: Theorem 4, given v*.
- Numerical: the order-d^2 fixed points, their stability matrices, the full-potential exponents and the critical trajectories.
- Not proved: the determinant condition of Theorem 3b at derivative orders above two, and the analogue of Theorem 4 with field-dependent derivative terms. Both concern uniqueness and approach. The existence of the decoupled fixed point, the ratios and the sum rules do not depend on them.
- The N_f=2 beta functions with anomaly are printed only in the Supplemental Material of the source, which could not be accessed (the publisher page refused the request). So the anomalous terms were not compared term by term. The beta functions here come from the flow equation and regulator stated in the paper. They reproduce the stated pattern, and their anomaly-free part equals the printed Eqs. (17a)-(17e) at N_f=2.

## 7. Relation to earlier work

- arXiv:1307.2184, Sec. II.3, Eqs. (31)-(38): LPA, quartic order, infinite anomaly. The fixed-point potential depends on sigma^2+pi^2 only. With Lemma 1 this gives 1:1:2. The paper does not discuss these ratios. This is the closest earlier result.
- arXiv:1412.8026, Eqs. (12), (15)-(29): one-loop version in 4-eps dimensions. The light coupling has the O(4) beta function at infinite anomaly.
- arXiv:2502.10134: remark that with an infinitely heavy half all quartic invariants become the square of the remaining squared field.
- hep-th/9402117, Theorem 3: decoupling of one heavy scalar to all orders of perturbation theory from a flow equation. hep-ph/9609408 (abstract): check of decoupling with the gradient expansion.
- hep-th/9404156 (Ball and Thorne, abstract): decoupling theorem from Wilson's exact renormalization group for two scalar fields with well separated masses and Z2 x Z2 symmetry. hep-th/9401104 (abstract): decoupling proofs from the Wilson renormalization group, including gauge theories. These general theorems make the sum rules expected. They do not treat this model, the ratios, or the derivative expansion of equation (1).
- The core argument is short: the trace of a block-diagonal operator splits, and x^2 and x^3 have binomial coefficients. The quartic LPA part is a corollary of arXiv:1307.2184.
- New here: the answer to the quoted sentence, the sextic ratios 1:1:3:3, the statement at all derivative orders with field renormalization, the sum rules for arbitrary light-heavy couplings, the exact sextic fixed point with its uniqueness up to one marginal pure-H coupling, the solved order-d^2 check, and Theorem 4 with the explanation of the negative eigenvalues.
