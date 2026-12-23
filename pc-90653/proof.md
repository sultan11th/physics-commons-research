# Exchange beyond the LDA for smooth slowly varying densities: a conditional trajectory formula

Conditional on the unproved hypotheses (H0), (H1), (H2) of Section 2, the 10/81 expansion fails for u = 0. This is a partial result. It does not settle the question of the problem.

## 0. Status of each part

- Section 1 (existence, finiteness, uniqueness for gapped projectors, size of u) is a complete proof. It is the only part that is proved without hypotheses. Lemmas 1 to 3 are standard.
- Section 2 derives the corrected formula. The derivation uses three semiclassical hypotheses, (H0), (H1) and (H2), which are stated and **not proved** here. (H2) is the sharp form of an open conjecture. The failure of 10/81 is therefore conditional on them.
- Sections 3 to 5 evaluate the formula. The algebra is exact. The value for the Gaussian is a numerical quadrature, not an interval bound.
- Section 6 is an independent test that uses none of the hypotheses: orbital sums at the exact Gaussian density.

## Notation

One spin channel has density n = rho/2 and local wave number k = (6 pi^2 n)^(1/3) = (3 pi^2 rho)^(1/3). Put L = int |grad k|^2 dx and U = 1/(144 pi^3). With h = zeta^(-1/3) and X = x/h, the density rho_zeta is h^(-6) rho(X), and the exchange energy at order zeta is a number that depends only on rho. In the scaled variable the one-particle operator is H = -h^2 Lap/2 + V, and lengths are of order one.

**Gradient term in these units.** C_x rho^(4/3) = k^4/(4 pi^3) and s = 3|grad k|/(2 k^2), because rho = k^3/(3 pi^2). So (10 C_x/81) int rho^(4/3) s^2 = (10/81)(9/4) L/(4 pi^3) = 10 U L for two spins. The conjectured term is **-5 U L per spin**. The coefficient 7/81 is -7/2 per spin. A coefficient -c per spin means 2c/81.

## 1. Minimizers (Claim 1)

Let n >= 0 be integrable with integral N (an integer), bounded, with grad sqrt(n) in L^2. Every rho_zeta/2 in the class satisfies this, since rho is a Gaussian times a smooth factor that is constant for |x| > 2.

**Lemma 1.** The set of rank-N orthogonal projectors with density n and finite kinetic energy is not empty, and the kinetic energy attains its minimum on it.

*Proof.* Let g(x_1) = (1/N) int_{s<x_1} n(s,y,z) ds dy dz and phi_j = sqrt(n/N) exp(2 pi i j g(x_1)), j = 1,...,N. The substitution s = g(x_1) gives <phi_j,phi_l> = int_0^1 exp(2 pi i (l-j) s) ds = delta_{jl}. The sum of |phi_j|^2 is n. For the Gaussian-tail densities g' = (1/N) int n dy dz is bounded, so |grad phi_j|^2 <= 2|grad sqrt(n/N)|^2 + 2 (2 pi j g')^2 n/N is integrable. The set is not empty.
Take a minimizing sequence gamma_m = sum_j |phi_j^m><phi_j^m|. The orbitals are bounded in H^1. By Rellich and a diagonal argument a subsequence converges for every j, weakly in H^1 and strongly in L^2 on every ball. Since |phi_j^m|^2 <= n with n integrable, the mass outside a large ball is small uniformly in m, so the convergence is strong in L^2(R^3). Orthonormality passes to the limit, and sum_j |phi_j^m|^2 converges in L^1 to the density of the limit, which is therefore n. The kinetic energy is weakly lower semicontinuous. The limit is a minimizer. QED

**Lemma 2.** For a rank-N projector gamma of finite kinetic energy, 0 <= iint |gamma(x,y)|^2/|x-y| dx dy <= 2 N^(1/2) (Tr(-Lap gamma))^(1/2). So E_x^min is finite.

*Proof.* Cauchy-Schwarz bounds the integral by (iint |gamma|^2)^(1/2) (iint |gamma|^2/|x-y|^2)^(1/2). The first factor is N^(1/2) because gamma^2 = gamma. Hardy's inequality in y at fixed x gives int |gamma(x,y)|^2/|x-y|^2 dy <= 4 int |grad_y gamma(x,y)|^2 dy. Integration over x gives 4 Tr(-Lap gamma). All kinetic minimizers share the same kinetic energy, so the infimum over K is finite. QED

**Lemma 3.** Let V be real, bounded below and locally bounded, with int |V| n finite, let H = -Lap/2 + V (form sum), and suppose H has exactly N eigenvalues (with multiplicity) below a gap. If the projector P on these eigenfunctions has density n, then K = {P}.

*Proof.* Let gamma be a rank-N projector with density n and finite kinetic energy. Then Tr(-Lap gamma)/2 = Tr(H gamma) - int V n, and int V n does not depend on gamma. By the variational principle Tr(H gamma) >= Tr(H P). For the case of equality, let mu lie in the gap. Then Tr((H-mu)(gamma-P)) = Tr(|H-mu| (1-P) gamma (1-P)) + Tr(|H-mu| P(1-gamma)P). Both terms are nonnegative and |H-mu| is bounded below by a positive constant. Equality forces (1-P) gamma = 0 and P(1-gamma)P = 0, so gamma = P. QED

So for a gapped closed-shell potential, E_x^min is the exchange energy of one explicit projector. Section 6 uses this.

**References for Lemmas 1 to 3.** The orbitals in Lemma 1 are of the type of Harriman, Phys. Rev. A 24, 680 (1981). Existence of a finite-energy wave function with a given density and of a minimizer goes back to Lieb (1983), as reviewed by Lewin, Lieb and Seiringer, arXiv:1912.10424 (Theorems 1 and 2). The proofs are given here because the problem asks for projectors. The equality argument in Lemma 3 is the usual variational one. No novelty is claimed for them.

**Lemma 4.** Every admissible u satisfies |u| <= 2.5e-5, |u'| <= 2.2e-4 and |u''| <= 1.4e-3 (radial derivatives).

*Proof.* Along a ray, v(r) = u(r e) is smooth, vanishes outside (1/2,2), and |v^(6)| <= 1/10, since v^(6) is a pure sixth partial derivative on a coordinate axis. All derivatives of v vanish at r = 1/2 and r = 2. The Hermite interpolation error with triple zeros at both ends gives v(r) = v^(6)(xi) (r-1/2)^3 (r-2)^3/720, so |v| <= (1/10)(9/16)^3/720 < 2.5e-5. The same for v' with a double and a triple zero gives |v'| <= (1/10)(3/2)^5 (2/5)^2 (3/5)^3/120 < 2.2e-4. For v'' with two double zeros, |v''| <= (1/10)(9/16)^2/24 < 1.4e-3. QED

So every member of the class is a very small perturbation of the Gaussian. This is used in Section 5.

## 2. The corrected formula

### 2.1 Hypotheses

Let P = P_h be the minimizer for one spin along a sequence h -> 0. Split 1/r = w_K^s(r) + w_K^l(r), with w_K^s = exp(-K r)(1 + K r/2)/r and K fixed in scaled units. The Fourier transform of w_K^l is 4 pi K^4/(q^2 (q^2+K^2)^2). It is nonnegative and of order q^(-6) at large q.

- **(H0)** P is a spectral projector of -h^2 Lap/2 + V_h at level mu, with V_h - mu = -k^2/2 + O(h^2) in the sense needed to replace V_h by its limit in terms that already carry the relative factor h^2. The region where k is of order h contributes o(h^2) relative to the leading term.
- **(H1)** For the kernel w_K^s, the relative h^2 term of iint |P|^2 w is given by the second-order Wigner expansion of P, up to an error that vanishes when first h -> 0 and then K -> infinity.
- **(H2)** For each q the variance S_h(q) = -(1/2) Tr([P, e^{iqX}][P, e^{-iqX}]) satisfies h^2 S_h(q) -> S_cl(q), the classical expression (2) below, with a majorant that is integrable against the transform of w_K^l.

(H2) is the sharp form of a published conjecture. Deleporte and Lambert (arXiv:2109.02121, Conjecture 1 and the text before it) expect the variance of a smooth statistic to be of order h^(1-n) in dimension n >= 2 and to "depend strongly on properties of the Newtonian dynamics". They prove the upper bound of this order.

### 2.2 Long range part

Let E_m be the eigenvalues of H. For f = e^{iqX}, S_h = sum over E_m < mu < E_n of |f_mn|^2. The semiclassical matrix element sum rule replaces the sum of |f_mn|^2 at mean energy mu and frequency w by the Fourier transform of the correlation C(t) = int dx dp delta(H-mu) f(x) conj f(X(t)), divided by (2 pi h)^3. The number of admissible initial energies at frequency w is proportional to h w for w > 0. With int_0^infinity w C^(w) dw = (1/pi) int_0^infinity (C(0)-C(t)) t^(-2) dt and int dp delta(H-mu) = k dOmega this gives, after integration over q with the transform of w = w_K^l,

(1) iint |P|^2 w dx dy = w(0) N - S_h[w],

(2) S_h[w] = (1/(8 pi^4 h^2)) int d^3x k(x) int dOmega int_0^infinity (w(0) - w(|X(t)-x|)) t^(-2) dt + o(h^(-2)).

Here X(t) is the classical orbit with acceleration -grad V = grad(k^2)/2, start x and initial velocity k(x) times the direction. Near t = 0 the bracket is O(t^2), because w_K^l(r) = K/2 + O(K^3 r^2). So (2) converges. Check: for free motion, t = r/k gives |gamma|^2 = k^2/(8 pi^4 r^4), which is the average of the free value (k cos(kr)/(2 pi^2 r^2))^2.

### 2.3 Trajectory term

Define the finite part functional

(3) T[k] U = -(1/(16 pi^4)) int d^3x k(x) int dOmega fp int_0^infinity dt/(t^2 |X(t)-x|),

where fp means: start the integral at t = 1/k(x)^2 (h = 1 units), drop the pure power terms and keep the logarithm. Write p = k e, g = -grad V, A = p.g/k^2, B = (g^2/4 + p.j/3)/k^2 with j = (p.grad) g. Then

|X(t)-x| = k t (1 + A t + B t^2 + ...)^(1/2).

Angular averages: <A^2> = g^2/(3k^2) and <B> = g^2/(4k^2) - Lap V/9. The coefficient of dt/t in (3) is (3A^2/8 - B/2)/k. Its angular average is **Lap V/(18 k)**. So the logarithm multiplies int Lap V, which vanishes when there is no edge.

**The same integral with a short-range kernel w = w_K^s, K -> infinity.** Expand w(kt(1+eps)) with eps = At/2 + (B/2 - A^2/8)t^2. With s = kt and b = B/2 - A^2/8 the relative second-order part is (1/k) int ds [b s w' + (A^2/8) s^2 w'']. Integration by parts from s_0, where w = 1/s, gives

(1/k) [ -b + 3A^2/8 + (A^2/4 - b) int_{s_0} w ds ].

Here int_{s_0} w = -ln(s_0 K) + const and s_0 = k * k^(-2) = 1/k. The constants multiply <A^2/4 - b> = Lap V/18/k^2 (times k^2 in the integral), a total derivative. The average <-b + 3A^2/8> k^2 equals g^2/24 + Lap V/18 (in units k^2 = 1). Finally int Lap V ln k = int g^2/k^2 = L, since grad k = g/k. The result for (3) with w_K^s is

-(1/(16 pi^4)) * 4 pi * (1/24 + 1/18) L = -(3/2 + 2) U L = **-(7/2) U L**.

### 2.4 Short range part from quantum mechanics

Let gamma_w be the Wigner symbol of P. The identity Tr(P e^{iqX} P e^{-iqX}) = (2 pi)^(-3) int dx dp gamma_w(x,p) gamma_w(x,p-q) is exact. To second order

gamma_w = f(e) - (1/8) Lap V f''(e) - (1/24) [ |grad V|^2 + (p.grad)^2 V ] f'''(e), f(e) = theta(mu - e), e = p^2/2 + V.

So the relative h^2 term of -(1/2) iint |P|^2 w is - int dx (2 pi)^(-3) int dp G(p) gamma_2(p), where G is the potential of a filled Fermi ball of radius k. For w = exp(-K r)/r,

G(p) = (1/(2 pi p)) int_0^k q ln[((p+q)^2+K^2)/((p-q)^2+K^2)] dq,

which is elementary. With J_j(p) = p^(1+j) G(p)/(2 pi^2) and D = p^(-1) d/dp the term is int dx [ F_0(k) g^2 + F_1(k) Lap V ], F_0 = -(1/24) D^2 J_0, F_1 = (1/8) D J_0 - (1/72) D^2 J_2 at p = k. By parts, int F_1 Lap V = int g^2 F_1'(k)/k. For K/k -> 0 the two coefficients of g^2/k^2 are **9/2 and -5** in units of U (evaluated from the closed form with 40 digits, error proportional to K). The sum is **-(1/2) U L**. The extra piece K exp(-K r)/2 of w_K^s changes this only by a total derivative, by the computation in 2.3 with w bounded at 0.

Check. The same expansion gives the density n = k_V^3/(6 pi^2) - (1/(24 pi^2)) [Lap V/k + g^2/(2k^3)], where k_V^2 = 2(mu-V). Since the LDA potential is -k/pi per spin, replacing the density k_V^3/(6 pi^2) by the exact one changes the LDA energy by

(4) E_LDA[n] = E_LDA[k_V^3/(6 pi^2)] + (1/(48 pi^3)) L = E_LDA[k_V^3/(6 pi^2)] + 3 U L.

So a Yukawa interaction with K small gives -1/2 - 3 = -7/2 per spin beyond the LDA at the exact density. This is 7/81, Sham's coefficient.

### 2.5 Sum

The order-h^2 term at fixed V is [quantum short range] + [T minus classical short range] = -1/2 + T/L + 7/2 = T/L + 3 in units U L. Subtracting (4) removes the 3. With (H0), (H1), (H2) and for each spin,

**(5) E_x[P] = E_LDA[n] + T[k] U + o(zeta) (after scaling).**

The whole correction to the LDA is the trajectory integral (3), cut at t = 1/k^2. No local constant is left. For two equal spins

E_x^min[rho_zeta] = -C_x int rho_zeta^(4/3) - (zeta/(8 pi^4)) int d^3x k int dOmega fp int_0^infinity dt/(t^2|X(t)-x|) + o(zeta), k = (3 pi^2 rho)^(1/3).

The 10/81 expansion holds for a density exactly when T/L = -5.

## 3. Linear response gives 10/81 exactly (Claim 3)

Take k^2 = 1 + 2 eps cos z, so V = -eps cos z + const, and let c be the z component of the initial direction. All averages are over the starting point. Per unit volume L = eps^2/2. The orbit is X - x = e t + eps d1 + eps^2 d2 with

d1 = cos(z_0) e t - Z int_0^t (t-s) sin(z_0+cs) ds, d2 = -(1/2) cos^2(z_0) e t - Z int_0^t (t-s) cos(z_0+cs) d1_z(s) ds,

where Z is the unit vector along z. The second-order part of <k/|X-x|> is

<k_2> f + <k_1 grad f . d1> + grad f . <d2> + (1/2) <d1 d1> : grad grad f, with f = 1/r at r = e t, k_1 = cos z_0, k_2 = -(1/2) cos^2 z_0.

Put theta = c t. The averages are elementary and the sum is (1/t)[alpha(theta) + beta(theta)/c^2] with

alpha = -(1/2) cos(theta) - 1/4 + (3/2)(1 - cos(theta))/theta^2,

beta = (1/2) cos(theta) + 3/4 - sin(theta)/theta - (1 - cos(theta))/(2 theta^2).

At small theta alpha = (3/16) theta^2 + O(theta^4) and beta = -(1/16) theta^2 + O(theta^4). Hence int dt t^(-3)(alpha + beta/c^2) = c^2 int alpha theta^(-3) d theta + int beta theta^(-3) d theta. Let A_1 and B_1 be the finite parts (cut at theta_0, logarithm dropped). By the Mellin transforms of sine and cosine,

A_1 = 47/192 - (3/16) gamma_E, B_1 = -5/192 + gamma_E/16.

The cut in theta is c t_0, which adds -(3/16) c^2 ln c + (1/16) ln c. Integration over c in (-1,1) and the azimuth gives 4 pi M with M = A_1/3 + (3/16)/9 + B_1 - 1/16 = **1/72**. The logarithms ln t_0 cancel, since (3/16)/3 - 1/16 = 0. The dependence t_0 = 1/k^2 adds (2 pi/9) <Lap V ln k^2> = (4 pi/9) L. In units of U (factor -9/pi) and per L:

T/L = -(9/pi)(4 pi/72)/(1/2) - (9/pi)(4 pi/9) = -1 - 4 = **-5**.

So (5) reproduces 10/81 for a weak sinusoidal modulation of an infinite uniform gas. The difference between 7/81 and 10/81 is the part of the trajectory integral at distances of the order of the wavelength.

## 4. Exact data for the trap and the Bohr atom (Claim 4)

These systems have a sharp edge or a nucleus. They are outside the class. Only the leading logarithm is compared. The counting of edge, core and refocusing terms below is heuristic, and the core value is a rational number identified from a quadrature. So this section is a consistency check. It does not validate the formula.

**An unresolved tension.** The same core value suggests a factor 21/10 over the gradient expansion for the Z ln Z term of neutral atoms, because a neutral Thomas-Fermi atom has no sharp edge and no common period. The published conjecture is 27/10 for all atoms, that is B = 1/(4 pi^2) = 0.0253, and it agrees with a fit to atoms with Z <= 120 (0.0254). The factor 21/10 would give B = 7/(36 pi^2) = 0.0197. Either the asymptotic regime is not reached at Z = 120, or a logarithm is missed here, or the formula fails for atoms. This is not resolved. It is a real sign that the formula or the counting may be incomplete.

**Linear edge.** For V linear and g/k = 1 the angular average of k/|X-x| is (1/t)[(1+t/2) - |1-t/2|]/t, that is 1/t for t < 2 and 2/t^2 for t > 2. So fp int = -1/8 + 1/12 = -1/24 and T density = **+3/2** times g^2/k^2.

**Coulomb core.** For V = -Z/r at the escape energy the problem is scale invariant and Lap V = 0 for r > 0. In Levi-Civita variables the orbits are straight lines, and (3) is a two-dimensional integral. Quadrature gives -10.4999 with refinement towards **-21/2** times g^2/k^2. The rational value is an identification from the quadrature, not a proof.

**Refocusing.** If all orbits at the Fermi level have period P, then |X(t)-x| ~ k|t-nP| near t = nP, and each return contributes (2/k) (nP)^(-2) ln(k^2 P). Since sum n^(-2) = pi^2/6, (3) gets -(pi^2/3) (4 pi/(16 pi^4)) Vol/P^2 ln(k^2 P) = -(1/(12 pi)) (Vol/P^2) ln(k^2 P).

**Isotropic trap** V = r^2/2, mu = M + O(1). P = 2 pi, ln k^2 ~ ln M, edge at R = sqrt(2M), L ~ (3/2) Vol ln(R/delta) with delta ~ R^(-1/3), so L ~ Vol ln M. In units U L:
- refocusing: -144 pi^3/(12 pi * 4 pi^2) = -3
- the Lap V = 3 logarithm: -(1/(16 pi^4)) * (4 pi/18) * 3 * 144 pi^3 = -6
- edge: +3/2, and the +3 from 2.5 at fixed V.

The total is **-9/2**. Eq. (28) of arXiv:2311.09013 has the exchange logarithm (1/2)(2/pi^2) 5 ln(6N) N^(1/2)/(30 sqrt 3) with N ~ M^3/6. The factor 1/2 is the convention of that paper: the text before its Eq. (24) states E_N^(1) = (F_M - G_M)/2, so the exchange energy is -G/2. This equals L/(32 pi^3), which is 9/2 in units U L. They agree.

**Bohr atom** (V = -Z/r, n closed shells, N ~ n^3/3 per spin). With Z = 1, R = 2a, a = n^2, P = 2 pi a^(3/2), the pieces of L are 4 pi ln n (core) and (4 pi/3) ln n (edge). Vol/P^2 = 8/(3 pi), so refocusing gives -(2/(9 pi^2)) ln n = -32 pi U ln n. There is no Lap V logarithm for r > 0. Beyond the LDA at the exact density: -(21/2)(4 pi) + (3/2)(4 pi/3) - 32 pi = -72 pi. By (4) the LDA itself carries 3(4 pi + 4 pi/3) = 16 pi. With two spins and ln N = 3 ln n (Z = N):

| quantity | from (3), (4), (5) | arXiv:2204.01030 |
|---|---|---|
| coefficient of -N ln N in E_x - E_LDA | 1/(3 pi^2) | 1/(3 pi^2), Eq. (12) |
| the same in E_LDA | -2/(27 pi^2) | -2/(27 pi^2) to about 0.1 percent |
| the same in E_x | 7/(27 pi^2) | 7/(27 pi^2) to 5 digits |

The region near the nucleus alone gives -1/(18 pi^2) in E_LDA, which is also the value stated in that paper. The 10/81 term alone gives 10/(81 pi^2). The ratio is 27/10. In arXiv:2204.01030 the ratio is stated as exactly 27/10 for the Bohr atom. It comes from analytic expressions for closed shells, evaluated with high precision, whose limiting coefficients were identified numerically as the rational multiples above. That paper calls a semiclassical derivation missing.

## 5. The Gaussian density (Claim 5)

For u = 0, k^2 is proportional to exp(-2r^2/3). T/L does not depend on the prefactor, because a constant factor rescales time and int Lap V = 0. At the Fermi level the orbits with nonzero angular momentum are bounded rosettes, since r k(r) has one maximum and tends to 0. The integral (3) was computed with a fourth-order integrator with adaptive time step, Gauss-Legendre nodes in r and in the direction, and a mean-value tail. Runs with 48x64 to 110x160 nodes, two step sizes and end times gave values between -8.22 and -8.19:

**T/L = -8.20 +- 0.03** (estimated error from refinement, not a rigorous bound).

L = (6 pi^2)^(2/3) pi^(1/2) (3/2)^(7/2) (4/9) = 49.47... in scaled units. So, under (H0), (H1), (H2),

E_x^min[rho_zeta] + C_x int rho_zeta^(4/3) = -(0.182 +- 0.001) zeta + o(zeta) (estimated error), while the 10/81 term is -0.1108 zeta.

The extra contribution is about -0.071 zeta. In the form of the problem, and under the hypotheses, the coefficient is 16.4/81 (estimated error 0.06/81) for this density, not 10/81. Under the same hypotheses the expansion fails for u = 0, a member of the class. No other universal coefficient works either: T/L is -5 in linear response, -8.20 for the Gaussian and -10.5 for the Coulomb core.

**Other members.** By Lemma 4 the gradient integral L changes by less than 0.05 percent over the class. The integral (3) was also computed for u = d b(r), with b a smooth bump on (1/2,2) of maximum 1 and d = +-0.0025, +-0.005, +-0.02. T/L moves by at most 0.05, and the slope in d is below 5. At the largest admissible size |u| = 2.5e-5 this is a shift of about 1e-4, far below the estimated error 0.03. So, under the hypotheses, the same value -8.20 is expected for every member. This rests on one family of perturbations and is not a proof.

## 6. Orbital sums at the exact density (Claim 6)

This part does not use (H0), (H1), (H2). The radial problem is solved in a ball of radius 6.8 with a Dirichlet condition (the density there is below 1e-19 N). For closed-shell occupations, a radial potential was found by Newton iteration such that the N lowest orbitals of one spin have density N exp(-r^2)/pi^(3/2). At the grid points the integrated density error is below 1e-9 N. Between the grid points, with the orbitals interpolated in the sine basis on a three times finer grid, the L1 error is larger: at most 4.1e-5 N for all cases and at most 6.9e-6 N for N >= 1000. Using the interpolated density in place of the Gaussian changes the LDA energy by less than 1e-4 in units of the coefficient. Only cases where the filled orbitals are the N lowest with a positive gap were kept. The state is an eigenprojector of a discretized operator in a ball, not of an operator on R^3, and its density is the Gaussian only up to the errors above. So Lemma 3 applies only approximately, and the exchange energy approximates E_x^min per spin. This is numerical evidence and not a certified enclosure. Exchange is computed by exact angular reduction and a radial double sum with the kink correction and an h^4 extrapolation. The code reproduces the closed formula for the trap to 4e-6 relative.

Coefficient (E_x - E_LDA)/(U L), where 10/81 means -5:

The table shows selected values. The checker recomputes all 34 cases and prints them.

| N per spin | 95 | 292 | 481 | 1086 | 1289 | 2050 | 3461 | 6882 | 8648 |
|---|---|---|---|---|---|---|---|---|---|
| coefficient | -6.544 | -7.394 | -7.417 | -7.592 | -7.644 | -7.681 | -7.707 | -7.648 | -7.713 |

The coefficients lie between -7.72 and -6.06 for all kept particle numbers from N = 13 to 8648. None is near -5. From N = 2050 to 8648 they stay between -7.64 and -7.72 and **do not visibly approach -8.20**. A fit C + b N^(-1/3) to these data alone gives C = -7.84 (all 34 cases), -8.01 (N >= 100) and -7.92 (N >= 1000), with standard errors 0.09, 0.12 and 0.20. So the exact-density data argue against -5. They do not confirm -8.20.

The potentials for all 34 particle numbers are stored in `cert/`. The checker confirms occupation, gap, density error, exchange energy and the three fits from the stored potentials with one eigenvalue problem per angular momentum, without the Newton search.

**A different system.** To average the shell oscillations (size 0.1 to 0.3), the well V = -c^2 exp(-2r^2/3)/2 with all negative levels filled was used. Its density is only close to the Gaussian, with the same limit. Window means are -7.234 (c = 12), -7.639 (22), -7.840 (33), -7.818 (35), -7.908 (47) and -7.915 (49). The checker recomputes the first three. The last three, and the fits that follow, come from the logs `runs/w*.log`. Fits C + b/c, C + b/c + d/c^2 and C + b/c + d ln(c)/c give C = -8.14, -8.18 and -8.21, with statistical errors 0.04, 0.10 and 0.17. This is consistent with T/L = -8.20, but it is a fit for a different system at finite N and it proves no limit.

## 7. What stays open

- The question of the problem itself. It is not settled here.
- A proof of (H0), (H1), (H2). The hardest points are (H0) in the Gaussian tail and (H2), which is an open conjecture in its general form.
- An interval bound for T/L of the Gaussian, and a closed form if there is one.
- Orbital sums for members with u not 0. Only the orbit integral was computed for them.
- The tension between 21/10 and 27/10 for neutral atoms (Section 4).
