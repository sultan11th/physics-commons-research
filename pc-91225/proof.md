# No perfect quantum protractor for spin 4

## 0. Setting and results

Let d = 2j+1. A unit vector psi in the spin-j space is a *perfect quantum protractor* if all 3d probabilities |<m|_a psi>|^2 (a = x, y, z, m = -j..j) equal 1/d.
By Proposition 1 of Piotrak et al. (arXiv:2310.13045) this is equivalent to the requirement that for each axis a the d vectors exp(-2 pi i l J_a/d) psi, l = 0..d-1, form an orthonormal basis.
(The overlaps with the nonidentity rotations are the nonconstant discrete Fourier coefficients of the d probabilities.)

**Theorem 1.** For j = 4 there is no perfect quantum protractor. (Section 2, by hand, exact.)

For a phase vector u = (u_0,...,u_{d-1}), |u_k| = 1, let psi_u = d^{-1/2} sum_k u_k |j-k>, let p_a(r) be its probabilities on the axis a, and put

    F(u) = sum over a in {x, y} and over all r of (d p_a(r) - 1)^2.

A perfect protractor exists for spin j if and only if F has a zero on the torus.

**Theorem 2.** For j = 4, F(u) >= 0.7494 for every u, and the minimum of F lies in [0.7494, 0.749481]. (Section 3, exact certificate.)
This is a second proof of Theorem 1. It shares only Lemma 1 with the first.

**Theorem 3.** Take any spin-4 probe without an ancilla, pure or mixed, and any three measurements, one for each axis. The error probability in the
identification of l, averaged over the nine angles and the three axes, is at least 0.0024. So the largest error over axes and angles is at least 0.0024. (Section 4.)

**Theorem 4.** There is no perfect quantum protractor for the further spins listed in Section 5. (Exact certificates of the same kind.)

## 1. The amplitudes

Let n = 2j, B_k = C(n,k), and let K_r(k) be the coefficient of t^r in (1-t)^k (1+t)^(n-k). Order the J_z basis as |j-k>, k = 0..n.

**Lemma 1.** The probabilities of psi_u on the x axis (outcome j-r) and on the y axis (outcome j-r) satisfy

    d p_x(r) = |sum_k c(r,k) u_k|^2,   d p_y(r) = |sum_k c(r,k) (-i)^k u_k|^2,   c(r,k) = K_r(k) sqrt(B_k) / sqrt(2^n B_r).

*Proof.* The matrix of J_x has the entries (1/2) sqrt((k+1)(n-k)) between k and k+1. Let v_r(k) = K_r(k) sqrt(B_k). Since sqrt(B_{k+1}/B_k) = sqrt((n-k)/(k+1)),
the equation J_x v_r = (n/2 - r) v_r is equivalent to (n-k) K_r(k+1) + k K_r(k-1) = (n-2r) K_r(k) for all k.
This is the coefficient of t^r in an identity for g_k = (1-t)^k (1+t)^(n-k). With g = g_k one has g_{k+1} = g (1-t)/(1+t), g_{k-1} = g (1+t)/(1-t) and
2t g' = 2t g [(n-k)/(1+t) - k/(1-t)]. Now (n-k)(1-t)/(1+t) + 2t(n-k)/(1+t) = n-k and k(1+t)/(1-t) - 2tk/(1-t) = k,
so (n-k) g_{k+1} + k g_{k-1} + 2t g' = n g, and the coefficient of t^r gives the claim. The eigenvalues n/2 - r are distinct, so the v_r are orthogonal and complete.
The norm: sum_k B_k g_k(t) g_k(s) = ((1+t)(1+s) + (1-t)(1-s))^n = 2^n (1+ts)^n, whose coefficient of t^r s^r is 2^n B_r.
For y: with D = diag(i^k) the entry (k,k+1) of D J_x D^(-1) is i^k (-i)^(k+1) = -i times that of J_x, which is the entry of J_y = (J_+ - J_-)/(2i).
So D v_r is the eigenvector of J_y, and its overlap with u has the factor (-i)^k. (`verify.py` also checks these identities in integers for each spin used.) QED

From here to the end of Section 2, j = 4. The global phase is fixed by u_4 = 1. For k = 0..3 put

    s_k = u_k + u_{8-k},  d_k = u_k - u_{8-k},  X_k = |s_k|^2,  so  |s_k|^2 + |d_k|^2 = 4.     (1)

The symmetries K_r(8-k) = (-1)^r K_r(k) and K_{8-r}(k) = (-1)^k K_r(k) (put t -> -t, or reverse the polynomial) show that the amplitudes of the outcomes r and 8-r are
E + O and E - O, where E collects the even k and O the odd k. Explicitly:

| r | E on x | O on x |
|---|---|---|
| 0 | (s_0 + 2 sqrt7 s_2 + sqrt70)/16 | sqrt2 (s_1 + sqrt7 s_3)/8 |
| 1 | (d_0 + sqrt7 d_2)/(4 sqrt2) | (3 d_1 + sqrt7 d_3)/8 |
| 2 | (7 s_0 + 2 sqrt7 s_2 - sqrt70)/(8 sqrt7) | sqrt2 (sqrt7 s_1 - s_3)/8 |
| 3 | (sqrt7 d_0 - d_2)/(4 sqrt2) | (sqrt7 d_1 - 3 d_3)/8 |
| 4 | (70 s_0 - 20 sqrt7 s_2 + 6 sqrt70)/(16 sqrt70) | 0 |

| r | E on y | O on y |
|---|---|---|
| 0 | (s_0 - 2 sqrt7 s_2 + sqrt70)/16 | -i sqrt2 (d_1 - sqrt7 d_3)/8 |
| 1 | (d_0 - sqrt7 d_2)/(4 sqrt2) | -i (3 s_1 - sqrt7 s_3)/8 |
| 2 | (7 s_0 - 2 sqrt7 s_2 - sqrt70)/(8 sqrt7) | -i sqrt2 (sqrt7 d_1 + d_3)/8 |
| 3 | (sqrt7 d_0 + d_2)/(4 sqrt2) | -i (sqrt7 s_1 + 3 s_3)/8 |
| 4 | (70 s_0 + 20 sqrt7 s_2 + 6 sqrt70)/(16 sqrt70) | 0 |

The vector is a perfect protractor exactly when |E + O| = |E - O| = 1 in all rows, that is

    |E|^2 + |O|^2 = 1  for r = 0..4,      Re(E conj(O)) = 0  for r = 0..3,      on x and on y.     (2)

## 2. Proof of Theorem 1

Suppose that (2) holds.

**Lemma 2.** (a) X_0 + X_2 = 4 and X_1 + X_3 = 4. (b) Re(s_0 conj s_2) = -(3 sqrt70/35) Re s_2. (c) Re s_0 = sqrt70 (2 - X_0)/28.

*Proof.* (a) In rows 1 and 3 on x the pair of E values is an orthogonal matrix [[1, sqrt7],[sqrt7, -1]]/sqrt8 times (d_0, d_2)/2, and the pair of O values is the
orthogonal matrix [[3, sqrt7],[sqrt7, -3]]/4 times (d_1, d_3)/2. So the sum of the two equations |E|^2+|O|^2 = 1 is
2 = (|d_0|^2+|d_2|^2+|d_1|^2+|d_3|^2)/4 = (16 - X_0-X_1-X_2-X_3)/4, and X_0+X_1+X_2+X_3 = 8.
On y the same computation has s_1, s_3 in place of d_1, d_3, so 2 = (8 - X_0 - X_2 + X_1 + X_3)/4 and X_1+X_3 = X_0+X_2. Both sums are 4.

(b) Row 4 says |70 s_0 + 6 sqrt70 -+ 20 sqrt7 s_2|^2 = 256*70 on x (upper sign) and y (lower sign). Subtract: Re[(70 s_0 + 6 sqrt70) conj s_2] = 0.

(c) Add the two equations of row 4: (4900 X_0 + 840 sqrt70 Re s_0 + 2520) + 2800 X_2 = 17920. Insert X_2 = 4 - X_0:
2100 X_0 + 840 sqrt70 Re s_0 = 4200, which is (c). QED

**Polar form.** Write u_k = exp(i(A+a)) and u_{8-k} = exp(i(A-a)). Then with the unit number f_k = exp(iA)

    s_k = 2 cos(a_k) f_k,    d_k = 2 sin(a_k) i f_k.     (3)

Put rho_k = 2 cos a_k and sigma_k = 2 sin a_k, so rho_k^2 + sigma_k^2 = 4. For k = 1, 3 Lemma 2(a) gives rho_1^2 + rho_3^2 = 4, hence

    rho_3^2 = sigma_1^2,   sigma_3^2 = rho_1^2.     (4)

For complex e, h write e.h = Re(e conj h), the real inner product of the plane.

**Lemma 3.** f_3 = +f_1 or f_3 = -f_1, and d_0, d_2 are real multiples of f_1.

*Proof.* Let A_k = d_0.(i f_k) and C_k = d_2.(i f_k) for k = 1, 3. By (3), d_k = sigma_k i f_k, and -i s_k = -rho_k i f_k.
The equations Re(E conj O) = 0 in the rows r = 1, 3 on x and r = 1, 3 on y are, up to nonzero constant factors,

    3 sigma_1 (A_1 + sqrt7 C_1) + sqrt7 sigma_3 (A_3 + sqrt7 C_3) = 0
    sqrt7 sigma_1 (sqrt7 A_1 - C_1) - 3 sigma_3 (sqrt7 A_3 - C_3) = 0
    3 rho_1 (A_1 - sqrt7 C_1) - sqrt7 rho_3 (A_3 - sqrt7 C_3) = 0
    sqrt7 rho_1 (sqrt7 A_1 + C_1) + 3 rho_3 (sqrt7 A_3 + C_3) = 0.

This is a homogeneous linear 4x4 system for (A_1, C_1, A_3, C_3). Its determinant is
448 (9 rho_1^2 sigma_3^2 + 2 rho_1 rho_3 sigma_1 sigma_3 + 9 rho_3^2 sigma_1^2) (expanded exactly in `verify.py`).
By (4) this is 448 (9 P^2 + 2 e P Q + 9 Q^2) with P = rho_1^2 >= 0, Q = sigma_1^2 >= 0 and a sign e = +1 or -1.
And 9P^2 + 2ePQ + 9Q^2 = 8(P^2+Q^2) + (P + eQ)^2 > 0, since P + Q = 4. So A_1 = C_1 = A_3 = C_3 = 0.
Therefore d_0 and d_2 are orthogonal to i f_1 and to i f_3, that is, they are real multiples of f_1 and also of f_3.
By Lemma 2(a), |d_0|^2 + |d_2|^2 = 8 - 4 = 4, so d_0 and d_2 are not both zero. Hence f_1 and f_3 are parallel. QED

If f_3 = -f_1, replace a_3 by a_3 + pi and f_3 by -f_3. This changes neither s_3 nor d_3 in (3), nor (4). So let f_1 = f_3 = f.

**Lemma 4.** f = i or f = -i, and s_0 is real.

*Proof.* The equations Re(E conj O) = 0 in the rows r = 0 and r = 2 on x and y are, up to nonzero constants, with d_k = sigma_k i f and s_k = rho_k f,

    (s_0 + 2 sqrt7 s_2 + sqrt70).f   (rho_1 + sqrt7 rho_3) = 0,        (7 s_0 + 2 sqrt7 s_2 - sqrt70).f   (sqrt7 rho_1 - rho_3) = 0,
    (s_0 - 2 sqrt7 s_2 + sqrt70).f   (sigma_1 - sqrt7 sigma_3) = 0,    (7 s_0 - 2 sqrt7 s_2 - sqrt70).f   (sqrt7 sigma_1 + sigma_3) = 0.

*Claim: s_2.f = 0.* If d_2 is not 0, then by (3) s_2 is a real multiple of i d_2, and d_2 is a real multiple of f by Lemma 3, so s_2.f = 0.
If d_2 = 0, then |s_2|^2 = 4, X_0 = 0 by Lemma 2(a), so s_0 = 0. But Lemma 2(c) gives Re s_0 = sqrt70/14, a contradiction. So d_2 is not 0.

Hence the first bracket is the same number b = s_0.f + sqrt70 Re f on x and on y, and the second is b' = 7 s_0.f - sqrt70 Re f on x and on y.
If b were not 0, then rho_1 = -sqrt7 rho_3 and sigma_1 = sqrt7 sigma_3, so 4 = rho_1^2+sigma_1^2 = 7(rho_3^2+sigma_3^2) = 28, a contradiction.
If b' were not 0, then rho_3 = sqrt7 rho_1 and sigma_3 = -sqrt7 sigma_1, so 4 = 28 again. So b = b' = 0.
Then 7b - b' = 8 sqrt70 Re f = 0 and b + b' = 8 s_0.f = 0. The first gives f = i or f = -i, and then the second gives Im s_0 = 0. QED

**End of the proof.** By Lemma 4, s_0 is real, so s_0^2 = X_0 and Lemma 2(c) reads s_0 = sqrt70 (2 - s_0^2)/28.

*Case s_2 = 0.* Then X_0 = 4 by Lemma 2(a) (equivalently d_0 = 0), so s_0 = 2 or -2. Lemma 2(c) gives s_0 = -sqrt70/14, whose square is 5/14. Contradiction.

*Case s_2 not 0.* By the claim in Lemma 4 and f = +-i, Im s_2 = 0, so s_2 is real and not zero. Lemma 2(b) reads s_0 s_2 = -(3 sqrt70/35) s_2, so s_0 = -3 sqrt70/35 < 0 and X_0 = 18/35.
Lemma 2(c) gives s_0 = sqrt70 (2 - 18/35)/28 > 0. Contradiction.

So (2) has no solution. **Theorem 1 is proved.** QED

*Which equations are used.* Rows 1, 3, 4 of the symmetric part and rows 0 to 3 of the antisymmetric part of (2).

## 3. Proof of Theorem 2: a sum of squares

For an integer vector e with sum 0 write u^e = prod u_k^{e_k}, where a negative power means a power of conj(u_k). On the torus |u^e| = 1.
By Lemma 1 and sum_k c(r,k)^2 = 1, d p_x(r) - 1 = sum_{k != l} c(r,k) c(r,l) u_k conj(u_l), and on y each term has the additional factor (-i)^(k-l).
So F is an explicit finite sum of terms u^e. Its coefficients are rational multiples of square roots of integers.

The file `cert_spin4.json.gz` contains ten blocks. A block has exponent vectors e_1, ..., e_N (sum 0, sum of |entries| at most 4), a list of
maps h (identity, reversal of the entries, change of sign, both) with signs eps_h, and an integer matrix L. It stands for

    Q_B(u) = 4^(-bits) sum_rows | sum_i L(row,i) sum_h eps_h u^{h e_i} |^2,

and for a block marked charge 1 for Q_B(u) + Q_B(conj u). Every Q_B is >= 0. Expand and subtract:

    F(u) - sum_B Q_B(u) = g_0 + sum_{e != 0} R_e u^e.

Since |u^e| = 1 this gives F(u) >= g_0 - sum_{e != 0} |R_e| for every u.
`verify.py` computes the matrices L^T L exactly in integers, and g_0 and the R_e in rational arithmetic. A square root sqrt(P) is replaced by a rational number that is below it by less than 10^-40.
The sum of the absolute values of all coefficients of such roots, times 10^-40, is subtracted at the end. The exact result for j = 4 is above 0.7494.
The monomials are coded as integers sum_k e_k 16^k. This code is injective here, because all entries of the exponent differences have absolute value at most 4.
(An entry of an exponent vector with sum 0 and absolute sum at most 4 has absolute value at most 2.)
How the matrices L were found (a semidefinite program, `src/sos2.py`) plays no role in the proof.

For the upper end, `points.json` lists an explicit phase vector with F = 0.74948085 (rounded). `verify.py` evaluates F there in interval arithmetic with 50 digits, and the upper end of the interval is below 0.749481. QED

## 4. Proof of Theorem 3: the unavoidable error

Let g > 0 be a number with F >= g on the torus. The argument works for every d and is used with d = 9.

*Step 1, the best measurement.* Fix the axis a, let U = exp(-2 pi i J_a/d), and let (M_l) be a measurement. The success probability averaged over l is <psi|R|psi> with
R = (1/d) sum_l U^{-l} M_l U^l >= 0. In the J_a basis each diagonal entry of R is (1/d) sum_l <m|M_l|m> = 1/d. So all entries of R have modulus at most 1/d, and the average success is at most

    S_a = (1/d) (sum_m |<m|_a psi>|)^2.

*Step 2, three nearby phase vectors.* Let phi_a = d^{-1/2} sum_m w_m |m>_a, where w_m is the phase of <m|_a psi> (and 1 if this is zero). Then S_a = |<phi_a|psi>|^2.
So S_x+S_y+S_z <= largest eigenvalue of sum_a |phi_a><phi_a|, which is the largest eigenvalue 1 + mu of the 3x3 Gram matrix of the phi_a.
Let g_ab = |<phi_a|phi_b>|. The Gram matrix minus the identity has trace 0 and the eigenvalues mu, nu, nu', with mu^2+nu^2+nu'^2 = 2(g_xy^2+g_yz^2+g_zx^2).
Since nu^2+nu'^2 >= (nu+nu')^2/2 = mu^2/2, we get mu <= 2 sqrt(G), where G is the mean of the three g_ab^2.

*Step 3, the gap enters.* Fix a and let b, c be the other axes. The rotation by 120 degrees about (1,1,1) permutes the axes cyclically and maps eigenbases to eigenbases up to phases.
So F >= g holds with a in the role of z and b, c in the role of x, y. Let w_b(r) = sqrt(d) |<r|_b phi_a>|. Then sum_r w_b(r)^2 = d.
All components of phi_b in the basis b have modulus d^{-1/2}, so g_ab <= (1/d) sum_r w_b(r). Put t_ab = 1 - g_ab. Then

    sum_r (w_b(r) - 1)^2 = 2d - 2 sum_r w_b(r) <= 2d t_ab.

Let kappa^2 = 2d (t_ab + t_ac). Every |w - 1| is at most kappa, so w + 1 <= 2 + kappa and

    g <= sum over b, c and r of (w^2-1)^2 = sum (w-1)^2 (w+1)^2 <= kappa^2 (2+kappa)^2.

So (1+kappa)^2 >= 1 + sqrt(g), and t_ab + t_ac >= tau with tau = (sqrt(1+sqrt(g)) - 1)^2/(2d). Here tau < 1.

*Step 4.* Let q_ab = 1 - g_ab^2 = t_ab (2 - t_ab), which increases with t_ab in [0,1]. Then q_ab + q_ac >= tau(2-tau).
Indeed, if one of the two t is at least tau, its q alone is at least tau(2-tau). Otherwise t(2-t) >= t(2-tau) for both, and the sum of the t is at least tau.
Add this over the three choices of a. Each pair is counted twice, so the mean of the three q is at least tau(2-tau)/2, and G <= 1 - tau(2-tau)/2.

*Step 5.* The error averaged over axes and angles is at least 1 - (S_x+S_y+S_z)/3 >= (2 - mu)/3 >= (2 - 2 sqrt(1 - tau(2-tau)/2))/3.
This increases with g. With d = 9 and the g of Theorem 2 it is above 0.0024 (interval arithmetic with 50 digits in `verify.py`).
For a mixed probe the average success is linear in the state, so the bound for pure probes carries over. QED

*Remark.* `points.json` lists a probe with S_a >= 0.993886 for all three axes. The Fourier measurement reaches S_a for every angle, so the error 0.006114 is achievable.
A second listed probe has an error of at most 0.005865 averaged over the axes and angles. Both upper values are checked in interval arithmetic.
The bound 0.0024 is for the average error. So the best average error lies between 0.0024 and 0.005865, and the best worst-case error lies between 0.0024 and 0.006114.
The lower bound is therefore at most a factor of about 2.5 below the best average error. The two probes were found in searches and were not proved optimal. The value 0.006114 agrees with the one stated in the problem (success above 0.99388).

## 5. Theorem 4: further spins

**Theorem 4.** There is no perfect quantum protractor for the spins 9/2, 5, 11/2 and 6.

*Proof.* Lemma 1 and the argument of Section 3 hold for every d. The certificates below have the same format, and `verify.py` checks them with the same exact program. QED

| spin | d | certificate | proved lower bound for F | upper value for min F: a direct search found F at most (not a proof) |
|---|---|---|---|---|
| 9/2 | 10 | `cert_spin9_2.json.gz` | 0.9345 | 0.936906 |
| 5 | 11 | `cert_spin5.json.gz` | 0.52 | 0.533538 |
| 11/2 | 12 | `cert_spin11_2.json.gz` | 0.48 | 0.581577 |
| 6 | 13 | `cert_spin6.json.gz` | 0.66 | 0.823436 |

For these spins only the certificate is given, not a proof by hand. Spins above 6 stay open.
