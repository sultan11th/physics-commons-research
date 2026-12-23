# Stability at critical charge: one electron, two nuclei, and an upper bound on the critical coupling

## 0. Setting and statements

Units: hbar = c = 1. For N electrons, K fixed nuclei at distinct points R_k, a real vector potential A in L^2_loc, and z_k = alpha Z_k, let

    H = sum_j |p_j + A(x_j)| - sum_{j,k} z_k/|x_j-R_k| + alpha sum_{i<j} 1/|x_i-x_j| + (1/alpha) sum_{k<l} z_k z_l/|R_k-R_l| .

Write v = 2/pi, r_k = |x-R_k|, R_kl = |R_k-R_l|. All charges satisfy 0 <= z_k <= v. alpha_c is the supremum of the alpha > 0 with H >= 0 for all N, K, R_k, A
and all such charges (antisymmetric functions, two spin states). All forms are defined on the form domain of the kinetic energy.
By Kato's inequality |p| >= v/|x| the potentials are form bounded.

**Theorem 1.** For every K, all distinct R_k, all 0 <= z_k <= 2/pi and every A,

    |p+A| - sum_k z_k/|x-R_k|  >=  - pi sum_{k<l} z_k z_l/R_kl .

Hence H >= 0 whenever N pi alpha <= 1. For N <= 3 this covers alpha = 1/10, for every K, every A and all charges up to the critical one.
The constant pi cannot be replaced by a number below 1.392.

**Theorem 2.** For K = 2, H >= 0 for every N, every A, all 0 <= z_1, z_2 <= 2/pi and every 0 < alpha <= 1/4. No statistics is used, so this holds
for any number of spin states and also for bosons.

**Theorem 3.** Let K = 2, z_1 = z_2 = 2/pi, |R_1-R_2| = 1 and let -C = inf spec(|p| - v/r_1 - v/r_2). Then 0.56451 <= C <= 0.57083.
Hence the one-electron system with two critical nuclei is stable for alpha <= 0.71 and unstable for alpha >= 0.718.

**Theorem 4.** alpha_c <= 0.643. For every alpha >= 0.643 there is a configuration with charges alpha Z_k = 2/pi, A = 0 and at most two electrons whose energy is negative.

Combined with Theorem 2: the critical coupling of the class K = 2 (all N, all A) lies in [1/4, 0.718].

The older upper bound is alpha_c <= 128/(15 pi) = 2.716.. (Lieb and Yau 1988, Theorem 3, as quoted in math-ph/0610062). The two upper bounds are not of the same kind. The older instability above 128/(15 pi) holds for every nuclear charge Z > 0, with sufficiently many nuclei. The bound 0.643 uses critical charges alpha Z = 2/pi only. Both bound alpha_c as it is defined here, because critical charges are allowed.

Lieb, Loss and Siedentop (cond-mat/9608060) prove stability for alpha < 0.77 and q = 2 "if Z is not too large". This does not conflict with alpha_c <= 0.643. Their value is for small nuclear charges, and the instability here uses critical charges alpha Z = 2/pi, which the definition of alpha_c in this problem allows.

Theorem 1 improves the constant 3 pi of Daubechies and Lieb (CMP 90, 1983, Theorem 1) to pi. The constant C and the criterion "unstable if 4/(pi^2 alpha) < C"
are theirs (pp. 500-501), without a value. For N > 1 they only note the consequence of their Theorem 1 for few electrons (N <= 14 at alpha = 1/137.04. With pi in place of 3 pi this becomes N <= 43).

Theorem 1 has a short proof, with the trial function sum 1/r_k. No earlier statement of it was found, but a result this short may exist where the searches did not reach. Theorems 2 to 4 do not depend on it, except that the last sentence of Theorem 1 uses Theorem 3. Lieb and Yau 1988 could not be opened (every address tried returned a web page, not the paper). It is quoted through math-ph/0610062 and cond-mat/9608060. So we cannot exclude that it contains a one-electron constant better than 3 pi. No later paper that was opened mentions one.

## 1. Two tools

**Lemma 1 (positive trial function).** Let Omega = R^3 minus {R_1,...,R_K}. Let phi > 0 be C^2 on Omega with integral of phi(x)/(1+|x|)^4 finite, and put

    (|p|phi)(x) = lim_{eps->0} pi^{-2} int_{|x-y|>eps} (phi(x)-phi(y))/|x-y|^4 dy   for x in Omega.

Suppose |p|phi >= W phi on Omega, where W is continuous on Omega and |W| <= c(1 + sum_k 1/r_k). Then |p+A| >= W as forms, for every A in L^2_loc.

*Proof.* First let A = 0 and psi in C_c^infty(Omega). We use (psi,|p|psi) = (2 pi^2)^{-1} iint |psi(x)-psi(y)|^2/|x-y|^4 dx dy.
Put a = |psi|/phi. Then

    |psi(x)-psi(y)|^2 >= (|psi(x)|-|psi(y)|)^2
       = |psi(x)|^2 (1-phi(y)/phi(x)) + |psi(y)|^2 (1-phi(x)/phi(y)) + phi(x)phi(y)(a(x)-a(y))^2 ,

which is checked by expanding. Drop the last term, which is >= 0. Integrate over |x-y| > eps. Each of the two remaining terms is absolutely integrable there, since phi is bounded below
on the compact support of psi and phi/(1+|x|)^4 is integrable. By symmetry

    (2 pi^2)^{-1} iint_{|x-y|>eps} |psi(x)-psi(y)|^2/|x-y|^4 >= int |psi(x)|^2/phi(x) [ pi^{-2} int_{|x-y|>eps} (phi(x)-phi(y))/|x-y|^4 dy ] dx .

The bracket converges to |p|phi uniformly on supp psi, because phi is C^2 near supp psi and the first order Taylor term integrates to zero over shells. So (psi,|p|psi) >= int W |psi|^2.
C_c^infty(Omega) is dense in H^1(R^3), hence in H^{1/2}(R^3): multiplying a test function by a cut-off that vanishes for |x-R_k| < 1/n and equals 1 for |x-R_k| > 2/n
changes it in H^1 by O(n^{-1/2}). Both sides are continuous in H^{1/2} by Kato's inequality, so the bound holds on H^{1/2}(R^3).
For general A and psi in the form domain of |p+A|, the diamagnetic inequality gives |psi| in H^{1/2} and (psi,|p+A|psi) >= (|psi|,|p||psi|) >= int W|psi|^2. QED

**Lemma 2 (explicit images).** Let r = |x|, t, T > 0 and

    P_t = t/(t^2+r^2)^2,   L_t = 1/(t^2+r^2),   A_T = arctan(T/r)/r .

In the sense of Lemma 1, away from x = 0 for A_T and 1/r,

    |p|P_t = (3t^2-r^2)/(t^2+r^2)^3,   |p|L_t = 2P_t,   |p|A_T = 1/r^2 - 1/(T^2+r^2),   |p|(1/r) = v/r^2 .

Derivatives of P_t in x are mapped to the same derivatives of |p|P_t.

*Proof.* P_t/pi^2 is the Poisson kernel of the half space R^3 x (0,infinity), so exp(-s|p|)P_t = P_{t+s} and |p|P_t = -d/dt P_t, which is the stated function.
P_t is smooth with all derivatives in L^2, so this agrees with the pointwise formula, and |p| commutes with derivatives.
Next L_t = 2 int_t^infinity P_tau dtau and A_T = int_0^T L_t dt, and 1/r = (2/pi) int_0^infinity L_t dt. At a fixed x != 0 the pointwise formula is bounded by
a constant times the C^2 norm of the function in a small ball around x plus its integral against (1+|y|)^{-4}. For P_tau and tau >= t these are O(tau^{-3}), for L_t with t <= 1 they are bounded
uniformly in t, since L_t <= 1/r^2, and for L_t with t >= 1 they are O(t^{-2}). So the integrals in the parameter may be exchanged with |p|. This gives
|p|L_t = -2 int_t^infinity (d/dtau)P_tau dtau = 2P_t, then |p|A_T = int_0^T 2t/(t^2+r^2)^2 dt = 1/r^2 - 1/(T^2+r^2), and |p|(1/r) = (2/pi) int_0^infinity 2P_t dt = v/r^2. QED

**Lemma 3 (reduction to critical charges).** Fix N, K, R_k, A, alpha. Suppose that for every subset S of the nuclei H >= 0 (respectively the bound of Theorem 1) holds
with z_k = v for k in S and z_k = 0 otherwise. Then it holds for all 0 <= z_k <= v.

*Proof.* H is affine in each z_k separately, so inf spec H is concave in each z_k separately, as an infimum of affine functions. A function on [0,v] that is concave has its minimum at an end point.
Apply this to z_1, then z_2, and so on. For Theorem 1 use |p+A| - sum z_k/r_k + pi sum z_k z_l/R_kl, which is also affine in each z_k. QED

## 2. Proof of Theorem 1

By Lemma 3 let all z_k = v (after dropping the nuclei with charge 0. With no nucleus the claim is |p+A| >= 0). Take phi = sum_k 1/r_k. By Lemma 2, |p|phi = v sum_k 1/r_k^2 = W phi with

    W = v (sum_k r_k^{-2})/(sum_k r_k^{-1}),   0 <= W <= v max_k 1/r_k .

Lemma 1 gives the multi-centre inequality **|p+A| >= (2/pi) (sum_k r_k^{-2})/(sum_k r_k^{-1})**. With s = sum_k 1/r_k,

    v sum_k 1/r_k - W = (v/s) (s^2 - sum_k r_k^{-2}) = (2v/s) sum_{k<l} 1/(r_k r_l) .

The triangle inequality R_kl <= r_k + r_l gives 1/(r_k r_l) <= (1/R_kl)(r_k+r_l)/(r_k r_l) = (1/R_kl)(1/r_k + 1/r_l) <= s/R_kl. Hence

    v sum_k 1/r_k - W <= 2v sum_{k<l} 1/R_kl = pi v^2 sum_{k<l} 1/R_kl ,

because 2v = pi v^2. This is the claim.

For N electrons drop the electron repulsion and share the nuclear repulsion equally:
H >= sum_j [ |p_j+A| - sum_k z_k/|x_j-R_k| + (1/(N alpha)) sum_{k<l} z_k z_l/R_kl ] >= 0 if 1/(N alpha) >= pi. For N = 3, 1/(3 pi) > 0.106 > 1/10.

The last sentence of the theorem follows from Theorem 3: for K = 2 and critical charges at distance 1, a constant kappa in place of pi needs kappa v^2 >= C, so kappa >= 0.56451 pi^2/4 > 1.392. QED

(For A = 0 there is a second short proof. The kernel of |p|^{-1} is 1/(2 pi^2 |x-y|^2), and the integral of 1/(|x-y|^2 |y|^2) over y is pi^3/|x|. So |p|^{-1}(W phi) = phi, and the
Schur test with the function W^{1/2} phi gives W^{1/2}|p|^{-1}W^{1/2} <= 1.)

## 3. Proof of Theorem 2

Scaling lets us take |R_1-R_2| = 1. By Lemma 3 take z_1 = z_2 = v, or one nucleus with z = v, or none. In the last two cases H >= 0 by Kato's inequality and the diamagnetic inequality.

**Step 1 (electron repulsion).** Let s(x) = r_1(x) + r_2(x) >= 1. For two points x, y we have |x-y| <= r_k(x) + r_k(y) for k = 1, 2. The average is |x-y| <= (s(x)+s(y))/2. So

    1/|x-y| >= 2/(s(x)+s(y)) = 2 int_0^infinity e^{-t s(x)} e^{-t s(y)} dt .

Put g(t) = sum_j e^{-t s_j} with s_j = s(x_j). Then sum_{i<j} 1/|x_i-x_j| >= int g^2 dt - sum_j int e^{-2 t s_j} dt = int g^2 dt - sum_j 1/(2 s_j).
For f(t) = a e^{-2t} we have int g^2 >= 2 int g f - int f^2 = sum_j 2a/(s_j+2) - a^2/4. Choose a = 2v/alpha. Then alpha a^2/4 = v^2/alpha, which is exactly the nuclear repulsion, and

    alpha sum_{i<j} 1/|x_i-x_j| + v^2/alpha >= sum_j G(s_j),    G(s) = 4v/(2+s) - alpha/(2s) .

**Step 2 (one body).** Hence H >= sum_j h_j with h = |p+A| - v/r_1 - v/r_2 + G(s(x)). It is enough that h >= 0. G decreases in alpha, so alpha = 1/4 is enough.
By Lemma 1 with W = v/r_1 + v/r_2 - G it is enough to have one function phi > 0 with

    L := |p|phi - v(1/r_1+1/r_2) phi + G(s) phi > 0   on Omega.                                  (*)

**Step 3 (certificate).** phi is the function of the file `cert/two_nuclei_any_N.json`. In terms of the parameters Ts = (T_1,...,T_n), the list fam of triples (l,c,t) and the coefficients c_i it is

    phi = sum_{i<n} c_i [A_{T_i}/T_i - A_{T_n}/T_n]_{12} + sum_{(l,c,t)} c_{lct} t^l [ (d/dx_1)^l P_t ]_{c} + c' [A_{T_n}/T_n]_{12} + c'' (1/r_1+1/r_2) .

Here the nuclei are at -1/2 and +1/2 on the first axis. The index 12 means the sum over both nuclei. The index c means that the function is centred at c on the axis and, if c is not 0, its mirror image is added.
There are 42 coefficients. All images |p|phi are given by Lemma 2. phi is C^2 on Omega, behaves like a constant times 1/r_k at a nucleus and is O(1/|x|) at infinity.
W is bounded by c(1+1/r_1+1/r_2). So Lemma 1 applies once phi > 0 and (*) are known.

phi and L are invariant under rotation about the axis and under reflection. So they are functions of r = r_1 (nucleus at +1/2) and u = cos(angle), on the half space of points with first coordinate >= 0.
`verify.py` proves the two inequalities on this set with two charts.

- Chart N, 0 <= r <= 4: the functions r phi and r L. The singular terms cancel by hand. With q(y) = arctan(y)/y, the terms of L from the nearest nucleus are, for a term a A_T(r_1),
  a r [1/r^2 - 1/(T^2+r^2) - v arctan(T/r)/r^2] = a [ (v/T) q(r/T) - r/(T^2+r^2) ], since 1 - v arctan(T/r) = v arctan(r/T). For the term 1/r_1 they cancel exactly. So r phi and r L extend continuously to r = 0.
- Chart F, r >= 4, with w = 1/r in [0,1/4]: the functions phi/w and L/w^2, which extend continuously to w = 0.

On each box the program computes the functions at the midpoint and an enclosure of both partial derivatives over the box, by interval arithmetic with outward rounding. The mean value theorem gives a lower bound on the box.
Boxes without a positive lower bound are bisected. The run ends with positive lower bounds on all boxes (about 53000), which cover both charts. This proves (*) and Theorem 2. QED

## 4. Theorem 3, lower stability bound

By scaling and Lemma 1 with W = v/r_1 + v/r_2 - v^2/0.71 it is enough to have phi > 0 with |p|phi - v(1/r_1+1/r_2)phi + (v^2/0.71) phi > 0. The file `cert/one_electron_two_nuclei_lower.json` gives such a function,
of the same form with c'' = 0 and 58 coefficients. In chart F the scaled functions are now phi/w^2 and L/w^2. The same program proves the inequality (about 64000 boxes).
So C <= v^2/0.71 < 0.57083. The energy of the one-electron system is v^2/alpha - C, which is >= 0 for alpha <= 0.71.

## 5. Theorem 3, upper bound, and Theorem 4

**Matrix elements.** Let g_a(x) = (2a/pi)^{3/4} exp(-a|x-X|^2) and g_b likewise with centre Y. Put p = a+b, m = ab/p, d = |X-Y|, Q = (aX+bY)/p, S_0 = (2 sqrt(ab)/(a+b))^{3/2}. Then

    (g_a,g_b) = S = S_0 exp(-m d^2),
    (g_a,|p| g_b) = S_0 4 sqrt(m/pi) 1F1(2, 3/2, -m d^2),
    (g_a,|x-R|^{-1} g_b) = 2 S sqrt(p/pi) F0(p|Q-R|^2),        F0(t) = int_0^1 exp(-t u^2) du,
    (g_a g_b | g_c g_e) = S_ab S_ce 2 sqrt(rho/pi) F0(rho|Q_ab-Q_ce|^2),   rho = p_ab p_ce/(p_ab+p_ce) .

These are standard. The first, third and fourth follow from the Gaussian product rule and 1/|x| = (2/sqrt(pi)) int_0^infinity exp(-u^2 x^2) du. For the second, the Fourier transforms give
(g_a,|p|g_b) as a constant times int_0^infinity k^2 exp(-k^2/(4m)) sin(kd)/d dk, and the expansion of the sine in powers of d gives the confluent hypergeometric function.

The special functions are enclosed as follows. F0 and M(x) = 1F1(2, 3/2, -x) are expanded in Taylor series of order 10 about the points k/8. The derivatives at these points are
(-1)^m F_m(t), with F_m(t) = e^{-t} sum_i (2t)^i/((2m+1)(2m+3)...(2m+2i+1)), and (-1)^m ((2)_m/(3/2)_m) e^{-x} 1F1(-1/2, 3/2+m, x). In the last series all terms after the first are negative, so there is one subtraction.
The 10th derivatives are bounded by 1 and by (2)_10/(3/2)_10. For t > 40, F0(t) = sqrt(pi/t)/2 (1-e) with 0 <= e <= exp(-t). For x > 200 we use -2/x^2 <= M(x) <= exp(-x). This holds because
M(x) = e^{-x} - sum_{i>=1} e^{-x} x^i/(i!(4i^2-1)), 1/(4i^2-1) <= 2/((i+1)(i+2)) for i >= 1, and sum_i e^{-x} x^i/(i!(i+1)(i+2)) <= 1/x^2.

**One electron.** The trial function (file `cert/one_electron_two_nuclei_upper.json`) is a combination of 29 functions. Two of them are fixed sums of Gaussians with exponents 3^i up to 10^200,
which imitate 1/|x-R_k| with a slowly decreasing weight near the nucleus. They are ordinary finite sums of Gaussians, so the state is in H^{1/2}. The interval evaluation gives an energy quotient below -0.56451.
So C >= 0.56451, and v^2/alpha - C < 0 for alpha >= 0.718. This and Section 4 prove Theorem 3.

**Two electrons.** Nuclei at (0,0,0), (1,0,0), (1/2,4/5,0), all with alpha Z = 2/pi. The trial state is Psi(x,y) = sum_{ij} C_ij f_i(x) f_j(y) with a symmetric matrix C, times the spin singlet. So it is antisymmetric.
It has 30 functions f_i (file `cert/two_electrons_three_nuclei.json`), three of them sums of Gaussians as above. With the matrices h and S of |p| - V and of the overlap in the f_i,

    ||Psi||^2 = tr(CSCS),   one-body energy e_1 = 2 tr(ChCS),   repulsion D = sum C_ab C_cd (f_a f_c | f_b f_d) .

*Bound on D.* Write Psi = Psi_0 + Psi_1, where Psi_1 contains every product of Gaussians in which at least one exponent exceeds 10^30. The repulsion is a positive quadratic form, so D^{1/2} <= D(Psi_0)^{1/2} + D(Psi_1)^{1/2}.
By the triangle inequality D(Psi_1)^{1/2} is at most the sum of |coefficient| times (8 min(a,b)/pi)^{1/4} over its products, because the repulsion of two normalised Gaussian densities with exponents 2a and 2b
is at most 2 sqrt(rho/pi) with rho = 2ab/(a+b) <= 2 min(a,b). This sum is below 3e-6. In D(Psi_0) pair products with overlap below 1e-30 are dropped, with an explicit bound on their total that the program adds.

The program encloses all quantities. For the unnormalised energy E(alpha) = e_1 + alpha D + (v^2/alpha) ||Psi||^2 sum_{k<l} 1/R_kl it finds E/||Psi||^2 < -0.00307 at alpha = 0.643 and < -0.135 at alpha = 0.718.
E is convex in alpha on (0,infinity), so it is negative on [0.643, 0.718]. For alpha >= 0.718 the one-electron system of Theorem 3 has negative energy. So H >= 0 fails for every alpha >= 0.643, and alpha_c <= 0.643. QED

At alpha = 0.643 the charges are Z_k = 2/(0.643 pi) = 0.990.., about the charge of a hydrogen nucleus.

## 6. What is not proved

- The bound alpha_c >= 1/10 for all N and K. Theorem 1 gives it for N <= 3 and Theorem 2 gives alpha >= 1/4 for K = 2. The case N >= 4 with K >= 3 is open here.
- The proof of Theorem 2 uses no statistics. A proof for all N and K will have to use the Fermi statistics, as the known proofs do. For K >= 3 the one-body condition would have to be certified for all shapes of the nuclear configuration.
- The numbers 1/4, 0.71, 0.718 and 0.643 are not optimal. The trial functions were found by linear programming, a Ritz calculation and a two-electron configuration interaction. The proofs do not depend on how they were found.
- The arithmetic assumes IEEE double precision with correctly rounded + - * / sqrt, and library exp and arctan with relative error below 1e-14.
