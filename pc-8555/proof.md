# Absolutely PPT states always satisfy the covariance matrix criterion

## 0. Statement and conventions

`rho` is a state on C^m x C^n and d = mn. It is absolutely PPT (APPT) if (U rho U*)^Gamma >= 0 for every unitary U, where Gamma is the partial
transpose on one factor. Gamma(rho) denotes the covariance matrix of the observables {G_a x 1, 1 x H_b} for complete orthonormal Hermitian bases.
The covariance matrix criterion (CMC, arXiv:0803.0757) asks for kappa_A and kappa_B, convex combinations of covariance matrices of pure states, with
Gamma(rho) >= kappa_A (+) kappa_B.

**Theorem.** Let m, n >= 3 and let rho be absolutely PPT on C^m x C^n. Then rho satisfies the CMC. So the CMC never detects entanglement
in an absolutely PPT state.

For min(m,n) = 2 the same is known, because there APPT states are absolutely separable (a theorem of Johnston, as reported in the introduction of arXiv:1405.5853). So the conclusion holds in all dimensions.

Both properties are symmetric under exchange of the two factors (a full transposition maps one partial transpose to the other and keeps positivity).
We therefore assume **3 <= m <= n**. All norms ||.|| of matrices are Frobenius norms unless marked "op". For an operator X and a unit vector psi,
<X>_psi = <psi|X|psi>. Var_rho(X) = Tr rho X^2 - (Tr rho X)^2. We write A_k + B_k for A_k x 1 + 1 x B_k.
For k >= 1 let j_k = k(k-1)/2. Eigenvalue lists are sorted in decreasing order unless stated otherwise.

The proof has three parts. Sections 1 to 3 give spectral conditions that imply the CMC. Section 4 gives linear inequalities for APPT spectra.
Sections 5 and 6 show that these inequalities imply the spectral conditions: by hand for all but 152 pairs (m,n), and by a finite exact computation for the rest.

## 1. Dual form and convexity

**Lemma 1.** (a) rho satisfies the CMC if and only if for all finite families of Hermitian A_k on C^m and B_k on C^n (same index set)

    sum_k Var_rho(A_k + B_k) >= U_A + U_B,   U_A = min_psi sum_k Var_psi(A_k),  U_B = min_phi sum_k Var_phi(B_k)   (psi, phi pure).

(b) The set of states that satisfy the CMC is convex.

*Proof.* (a) Let C be the set of all kappa_A (+) kappa_B + N with N >= 0 real symmetric. The set of kappa_A (+) kappa_B is compact and convex, so C is
closed and convex. The CMC says Gamma(rho) in C. If Gamma(rho) is not in C, there is a real symmetric Z with Tr Z Gamma(rho) < inf_{M in C} Tr Z M. The infimum
is finite, so Z >= 0. Conversely, if such a Z >= 0 exists, then Gamma(rho) is not in C. Write Z = sum_k z_k z_k^T with z_k = (x_k, y_k) and put A_k = sum_a x_{k,a} G_a,
B_k = sum_b y_{k,b} H_b. Then Tr Z Gamma(rho) = sum_k Var_rho(A_k + B_k). The minimum of Tr Z(kappa_A (+) kappa_B) is attained at pure states and
equals U_A + U_B. Every family (A_k, B_k) arises in this way from some Z >= 0. (This is the known equivalence with local uncertainty relations, Prop. V.2 of arXiv:0803.0757.)
(b) Var_rho(X) is concave in rho, so the left side in (a) is concave in rho, and the right side does not depend on rho. QED

Variances do not change when multiples of 1 are added to A_k or B_k. So we always take **A_k and B_k traceless**.

## 2. Structure of one family

Let A_k be traceless on C^m, S_A = sum A_k^2, D_A = S_A - U_A 1, d_A = Tr D_A. For every unit psi

    <D_A>_psi - sum_k <A_k>_psi^2 = sum_k Var_psi(A_k) - U_A >= 0.            (1)

Hence D_A >= 0. If d_A = 0 then D_A = 0, (1) gives <A_k>_psi = 0 for all psi, and all A_k vanish. In that case U_A = 0 and
sum Var_rho(B_k) = sum Var_{rho_B}(B_k) >= U_B by concavity, so the inequality of Lemma 1 holds. The same applies to B. From now on **d_A, d_B > 0** and we put

    a_k = A_k / sqrt(d_A),   omega_A = D_A / d_A,   u_A = U_A / d_A,   and b_k, omega_B, u_B likewise.

omega_A is a density matrix, sum_k a_k^2 = u_A 1 + omega_A, and sum_k <a_k>_psi^2 <= <omega_A>_psi for all unit psi. Define
z_A = sqrt(m/(m-1)) ||omega_A - 1/m||, a number in [0,1].

**Lemma 2.** Let G^A_{kl} = Tr a_k a_l (real, symmetric, positive semidefinite). Then

    (i) ||G^A||_op <= 1.   (ii) Tr G^A = 1 + m u_A <= m + 1, so u_A <= 1.   (iii) u_A <= 1 - z_A/(m+2).
    (iv) sum_k (Tr X a_k)^2 <= ||X||^2 for every Hermitian X.

The same holds for B with n in place of m.

*Proof.* (i) Let x be a real unit vector and g = sum x_k a_k with orthonormal eigenbasis (e_j). By Cauchy-Schwarz
x^T G^A x = ||g||^2 = sum_j <g>_{e_j}^2 <= sum_j sum_k <a_k>_{e_j}^2 <= sum_j <omega_A>_{e_j} = 1.
(ii) Tr G^A = Tr sum a_k^2 = m u_A + 1. For Haar random psi and traceless Hermitian a one has E <a>_psi^2 = Tr a^2/(m(m+1)). Averaging sum_k <a_k>^2 <= <omega_A> gives
Tr G^A/(m(m+1)) <= 1/m.
(iii) Let e be a unit eigenvector of omega_A for its smallest eigenvalue l and Y = |e><e|. Then E[<Y>(<omega_A> - sum_k <a_k>^2)] >= 0. The Haar moments are
E[<Y><omega>] = (1 + l)/(m(m+1)) and, for traceless a, E[<Y><a>^2] = (Tr a^2 + 2<e|a^2|e>)/(m(m+1)(m+2)). (The third moment is the sum over the six permutations. The terms
that contain Tr a vanish.) With sum_k <e|a_k^2|e> = u_A + l this gives (m+2)(1+l) >= 1 + m u_A + 2u_A + 2l, that is u_A <= 1 - (m/(m+2)) t with t = 1/m - l.
The numbers (eigenvalue of omega_A) - l are nonnegative with sum mt, so the sum of their squares is at most (mt)^2. Therefore ||omega_A - 1/m||^2 <= (mt)^2 - m t^2 = m(m-1)t^2, so z_A <= mt.
(iv) Let v_k = Tr X a_k. Then |v|^2 = Tr X (sum v_k a_k) <= ||X|| ||sum v_k a_k|| <= ||X|| |v| by (i). QED

**Lemma 3.** Let K = sum_k a_k x b_k. Then ||K||^2 = Tr G^A G^B <= 1 + min(m u_A, n u_B) <= m + 1. For m = n = 3 also ||K||^2 <= 4 - (3/5) max(z_A, z_B).

*Proof.* ||K||^2 = sum_{kl} Tr(a_k a_l) Tr(b_k b_l) = Tr G^A G^B. As G^A, G^B >= 0 and both have operator norm at most 1, this is at most min(Tr G^A, Tr G^B). Use Lemma 2 (ii), (iii). QED

**Reduction to numbers.** Let Delta = d Tr rho^2 - 1. Write alpha = rho_A - 1/m, beta = rho_B - 1/n and rho = 1/d + alpha x 1/n + 1/m x beta + T, where T has zero partial traces.
The four terms are orthogonal. With xi^2 = m||alpha||^2, eta^2 = n||beta||^2, tau^2 = d||T||^2 we get xi^2 + eta^2 + tau^2 = Delta. Put w = xi^2 + eta^2. Since a_k, b_k are traceless,

    V := sum Var_rho(A_k+B_k) - U_A - U_B
       = d_A Tr rho_A omega_A + d_B Tr rho_B omega_B + 2 sqrt(d_A d_B) Tr T K - sum_k (sqrt(d_A) Tr alpha a_k + sqrt(d_B) Tr beta b_k)^2.

Let x = max(0, 1 - m Tr rho_A omega_A) and y = max(0, 1 - n Tr rho_B omega_B). By Lemma 2 (iv), Minkowski and Cauchy-Schwarz the last sum is at most
(sqrt(d_A) xi/sqrt(m) + sqrt(d_B) eta/sqrt(n))^2 <= (d_A/m + d_B/n) w. Also |Tr T K| <= tau ||K||/sqrt(d). With P = d_A/m and Q = d_B/n this yields

    V >= P(1 - x - w) + Q(1 - y - w) - 2 sqrt(PQ) ||K|| tau.                          (2)

So **V >= 0 whenever 1-x-w >= 0, 1-y-w >= 0 and (1-x-w)(1-y-w) >= ||K||^2 (Delta - w)**.
Bounds on x and y: 1 - m Tr rho_A omega_A = -m Tr alpha(omega_A - 1/m) <= m||alpha|| ||omega_A - 1/m|| = sqrt(m-1) z_A xi. Hence

    x <= sqrt(m-1) z_A xi,  y <= sqrt(n-1) z_B eta,  w >= x^2/((m-1)z_A^2) + y^2/((n-1)z_B^2)      (3)

(a term with z = 0 has x = 0 or y = 0 and is dropped). Let L_A be the average of the n smallest and L_B the average of the m smallest eigenvalues of d rho.
Since Tr omega_A = 1 and the smallest eigenvalue of rho_A is at least the sum of the n smallest eigenvalues of rho, m Tr rho_A omega_A >= (m/d) n L_A = L_A. So
0 <= x <= 1 - L_A <= 1 and in the same way 0 <= y <= 1 - L_B <= 1.

## 3. Spectral conditions that imply the CMC

**Proposition 1.** Let 3 <= m <= n, kappa = (m-1)/(n-1) and h(x,y) = (1-x)(1-y) + x^2 + kappa y^2. If

    (m+1) Delta <= h(x,y)   for all 0 <= x <= 1 - L_A, 0 <= y <= 1 - L_B,

then rho satisfies the CMC.

*Proof.* Let a = 1-x-w, b = 1-y-w. By (3) and z_A, z_B <= 1, (m-1)w >= x^2 + kappa y^2. As x, y >= 0,
ab = (1-x)(1-y) - w(2-x-y) + w^2 >= (1-x)(1-y) - 2w + w^2. Therefore

    ab - (m+1)(Delta - w) >= (1-x)(1-y) + (m-1)w - (m+1)Delta >= h(x,y) - (m+1)Delta >= 0.       (4)

As w <= Delta and ||K||^2 <= m+1, it remains to show a, b >= 0. By (4), ab >= 0. If a or b is negative, then a, b <= 0, so 0 <= 1-x <= w and 0 <= 1-y <= w
(if a < 0 and b > 0 then ab < 0, which is impossible). Then (1-x)(1-y) <= w^2, and h(x,y) >= (m+1)Delta >= (m+1)w gives
w^2 + x^2 + kappa y^2 >= (m+1)w >= ((m+1)/(m-1))(x^2 + kappa y^2), so w^2 >= (2/(m-1)) x^2. The point (0,0) is in the range of the hypothesis, so
w <= Delta <= 1/(m+1) <= 1/4 and x >= 1-w >= 3/4. Hence 1/(m+1)^2 >= 9/(8(m-1)), which is false for m >= 3. QED

**Corollary.** For fixed y the minimum of (1-x)(1-y) + x^2 over real x is (1-y)(3+y)/4, which decreases for y >= 0. So (m+1)Delta <= L_B(4 - L_B)/4 suffices for the CMC.

**Proposition 2.** Let m = n = 3 and Delta = 9 Tr rho^2 - 1 <= 199/1000. Then rho satisfies the CMC.

*Proof.* Let D = 199/1000, z = max(z_A, z_B), r = sqrt(w). If z = 0, then x = y = 0 by (3) and ||K||^2 <= 4,
so (2) needs only (1-w)^2 >= 4(D-w). This holds since (1-w)^2 - 4(D-w) >= 1 - 4D + 2w > 0. Let z > 0.
By (3), q := x^2 + y^2 <= 2z^2 w. So x <= sqrt(2) r and 1-x-w >= 1 - sqrt(2 D) - D > 0, and the same for y. We must show F = (1-x-w)(1-y-w) - (4 - 3z/5)(D-w) >= 0.
Let s = x+y <= sqrt(2q) <= 2zr. Since xy = (s^2 - q)/2,

    (1-x-w)(1-y-w) = (1-w)^2 - s(1-w) + (s^2-q)/2 >= (1-w)^2 - s(1-w) + s^2/2 - z^2 w =: f(s).

f is convex with its minimum at s = 1-w.
*Case A, 2zr <= 1-w.* Then f(s) >= f(2zr) = (1-w-zr)^2, so F >= G(r,z) := (1-r^2-zr)^2 - (4-3z/5)(D-r^2).
If r < 1/10, then G >= (99/100 - z/10)^2 - 4D + (3/5)Dz. (The base is positive and r^2 >= 0.) This is at least (99/100)^2 - (198/1000)z - 4D + (3/5)Dz, which is linear in z and positive at z = 0 and z = 1.
If r >= 1/10, G is convex in z with dG/dz(z=1) = -2r(1-r-r^2) + (3/5)(D-r^2). This is negative: for r in [1/10,1/5] use 2r(1-r-r^2) >= (1/5)(1-1/5-1/25) > (3/5)(D-1/100),
and for r in [1/5, sqrt D] use sqrt D < 0.4462 and 2r(1-r-r^2) >= (2/5)(1-0.4462-0.4462^2) > (3/5)(D-1/25). So G(r,z) >= G(r,1) = p(r) := (1-r-r^2)^2 - (17/5)(D-r^2)
= r^4 + 2r^3 + (12/5)r^2 - 2r + 1 - (17/5)D. p is convex for r >= 0, so it lies above its tangent at r_0 = 0.2911, and that tangent is positive at r = 0.1 and at r = 0.4462.
*Case B, 2zr > 1-w.* Then 2 sqrt(w) > 1-w, which forces w > 0.17. Now f(s) >= (1-w)^2/2 - z^2 w >= (1-D)^2/2 - D > 4(D - 0.17) >= (4-3z/5)(D-w).
The numerical inequalities are checked with fractions (claim 3 of the program). Together the cases give F >= 0.0002. This is the smallest of the bounds used here and comes from the tangent line. (The polynomial p itself has a minimum of about 0.0011 on this interval.) QED

**Lemma 4 (spikes).** Let n >= m >= 3 and let phi be a unit vector. The state (1 + m|phi><phi|)/(d+m) satisfies the CMC.

*Proof.* We have sum_k Var_rho(A_k+B_k) - U_A - U_B = min over real c of Tr rho W_c, where W_c = sum_k (A_k+B_k+c_k)^2 - U_A - U_B. Now W_c >= -(U_A+U_B), and since A_k, B_k are traceless,
Tr W_c = n Tr S_A + m Tr S_B + d|c|^2 - d(U_A+U_B) >= n d_A + m d_B. By Lemma 2 (ii), U_A <= d_A and U_B <= d_B. This also holds if d_A or d_B is 0, because then the family vanishes. So
(d+m) Tr rho W_c = Tr W_c + m<phi|W_c|phi> >= n d_A + m d_B - m(d_A+d_B) = (n-m)d_A >= 0. QED

**Consequence (spike splitting).** Let rho have eigenvectors phi_i and eigenvalues lambda_i, not necessarily normalised. Let g >= 0, s_i = (lambda_i - g)_+, and
Y_i = min(lambda_i, g) - (sum_j s_j)/m. If all Y_i >= 0, then rho = sum_i s_i (1/m + |phi_i><phi_i|) + sum_i Y_i |phi_i><phi_i|. By Lemma 4 and convexity, rho satisfies the CMC if
Y = 0 or if the normalised spectrum Y satisfies Proposition 1 or 2.

## 4. Linear inequalities for APPT spectra

**Lemma 5.** Let rho be APPT with eigenvalues lambda_1 >= ... >= lambda_d, and let v be a vector in R^m with nonnegative entries. Let mu_1 <= ... <= mu_d be the numbers v_i^2 (i <= m), v_i v_j and -v_i v_j (i < j),
and d - m^2 zeros, in increasing order. Then sum_i lambda_i mu_i >= 0.

*Proof.* Let |v> = sum_i v_i |ii>. The operator |v><v|^Gamma = sum_{ij} v_i v_j |i j><j i| has the eigenvalues listed above. For each unitary U,
0 <= <v|(U rho U*)^Gamma|v> = Tr U rho U* |v><v|^Gamma. Choose U such that the eigenvector for lambda_i goes to the eigenvector for mu_i. QED

(This is the easy direction of Hildebrand's characterisation of APPT spectra.) For v = (1^k, 0^(m-k)) the list has j_k entries -1 and j_{k+1} entries +1, so for 2 <= k <= m

    (G_k)   lambda_1 + ... + lambda_{j_k} <= sum of the j_{k+1} smallest eigenvalues.

## 5. The analytic range

**Proposition 3.** Let N_0(m) = 41, 28, 24, 19, 19, 19, 18, 17, 17, 17, 17, 17, 16 for m = 3, ..., 15. If (m <= 15 and n >= N_0(m)) or (m >= 16 and n >= m), then every state whose spectrum satisfies
G_2, ..., G_m satisfies the CMC.

*Proof.* Let M = j_m and M' = j_{m+1}. As M + M' = m^2 <= d, the top M and the bottom M' positions are disjoint. Let mu = lambda_M and nu = lambda_{d+1-M'}. If nu = 0, then G_m gives M mu <= 0 and all sums vanish, a contradiction. Scale
the spectrum so that **nu = 1** and write mu = 1 + delta. By G_m, M mu <= M', so 0 <= delta <= 2/(m-1). Put s = (m-1)delta/2, a number in [0,1].
Let p_i = lambda_i - mu for i <= M, p_i = 0 for i > M, and r_i = 1 - lambda_{d+1-i} for i <= M'. Both sequences are nonnegative and decreasing. G_k says

    sum_{i<=j_k} p_i + sum_{i<=j_{k+1}} r_i <= j_{k+1} - j_k(1+delta) = k - j_k delta,    2 <= k <= m.      (5)

For k = m the right side is m - ms = m(1-s).

*Step 1, sum of squares.* Let z_i = p_i + r_i for i <= M', and Z(i) = z_1 + ... + z_i. By (5), Z(j_k) <= k for 2 <= k <= m, and Z(M') <= m. Let H be the piecewise linear function with H(0) = 0, H(1) = 2, H(2) = 3,
H((k^2-1)/2) = k+1 for 3 <= k <= m-1, constant after it reaches the value m. Its slopes are 2, 1, 1/2, then 2/(2k+1) on the piece from (k^2-1)/2 to ((k+1)^2-1)/2, then 0. So H is concave. We claim Z(i) <= H(i) for all integers i <= M'.
i = 1, 2: Z(1) <= 2 and Z(2) <= Z(3) <= 3. For i >= 3 choose k with j_k <= i <= j_{k+1}, 3 <= k <= m. If k = m, then Z(i) <= m, and H(i) = m because i >= j_m >= ((m-1)^2-1)/2 (for m = 3, H(i) = 3 for i >= 2).
Let k <= m-1. Z is concave with Z(0) = 0, so Z(i) <= (i/j_k)Z(j_k) <= 2i/(k-1), and Z(i) <= Z(j_{k+1}) <= k+1. Let t_k = (k^2-1)/2, which lies in [j_k, j_{k+1}]. For i >= t_k, H(i) >= H(t_k) = k+1 >= Z(i).
For i <= t_k the line 2i/(k-1) takes the value k+1 at t_k and has slope 2/(k-1). On [j_k, t_k] the slope of H is 2/(2k-1) (1/2 for k = 3), which is smaller. So 2i/(k-1) <= H(i) there.
Let y_i = H(i) - H(i-1), a decreasing nonnegative sequence. Summation by parts with decreasing nonnegative weights gives sum z_i^2 <= sum z_i y_i <= sum y_i^2. By Jensen on unit intervals sum y_i^2 <= integral of H'^2. Hence

    sum p_i^2 + sum r_i^2 <= sum z_i^2 <= S_m,   S_3 = 5,   S_m = 11/2 + sum_{k=3}^{m-2} 2/(2k+1)  (m >= 4).

*Step 2, the variance.* Let 1+u be the mean of the spectrum. Then sum(lambda_i - 1 - u)^2 = sum (lambda_i - 1)(lambda_i - mu) + d(mu - 1 - u)u. Eigenvalues between nu and mu contribute at most 0 to the first sum. The others contribute
p_i(p_i+delta) or r_i(r_i+delta). With (5) for k = m,

    (1+u)^2 Delta <= E/d + u(delta - u),    E = S_m + delta m(1-s) = S_m + 2ms(1-s)/(m-1).

*Step 3, the lowest eigenvalues.* Let R(i) = r_1 + ... + r_i. R is concave with R(j_{k+1}) <= k for 2 <= k <= m and R(M') <= m(1-s), both by (5).
As r_i >= 0 and m <= M', also R(m) <= R(M') <= m(1-s). Concavity and R(0) = 0 give R(m) <= e_m, where e_m is the minimum over k of k (if m <= j_{k+1}) and of mk/j_{k+1} (if m > j_{k+1}).
The average of the m lowest eigenvalues is therefore at least L := max(s, L_0), L_0 = 1 - e_m/m > 0.

*Step 4, the condition.* The mean-one spectrum has L_B >= L/(1+u) (and L_B <= 1). The function l(4-l)/4 increases on [0,1]. After multiplication by (1+u)^2 the Corollary shows that the CMC holds if

    L(1+u) - L^2/4 - (m+1)u(delta-u) >= (m+1)E/d.                                         (6)

If u >= 0: minimising over u gives the lower bound L - L^2/4 - ((m+1)delta - L)_+^2/(4(m+1)) for the left side, and (m+1)delta = 2s(m+1)/(m-1).
If u < 0: only the r_i lower the mean below 1, so u >= -m(1-s)/d = -(1-s)/n, and -(m+1)u(delta-u) >= 0. The left side is at least L - L^2/4 - L(1-s)/n.
On the right, E <= S_m + m/(2(m-1)). So the CMC holds if for all s in [0,1]

    min{ L - L^2/4 - (2s(m+1)/(m-1) - L)_+^2/(4(m+1)),  L - L^2/4 - L(1-s)/n } >= ((m+1)/(mn)) (S_m + m/(2(m-1))).       (7)

*Step 5, finitely many values of s.* For s <= L_0 we have L = L_0, the first expression decreases in s and the second increases. For s >= L_0 we have L = s, and both are concave in s (the second one for n >= 4: its s^2 coefficient is 1/n - 1/4).
So it is enough to check the first expression at s = L_0 and s = 1 and the second at s = 0, L_0 and 1. If (7) holds for one n it holds for all larger n, since the left side does not decrease and the right side decreases.
For m = 3, ..., 15 and n = N_0(m) the check is done with fractions (claim 4 of the program).

*Step 6, m >= 16.* Take k = 5 in the definition of e_m: m >= 15 = j_6, so e_m <= m/3 and L_0 >= 2/3. Let c = ((m+3)/(m-1))^2/(4(m+1)) <= (19/15)^2/68 < 0.0237. For s <= L_0 the first expression in (7) is at least its value L_0 - (1/4+c)L_0^2 at s = L_0,
and for s >= L_0 it equals s - (1/4+c)s^2. As 2(1/4+c) < 1 this function increases on [0,1], so the first expression is at least 2/3 - (4/9)(1/4+c) > 0.545. The second expression is at least L(1-1/n) - L^2/4, which increases for L <= 1, so it is at least
2/3 - 1/9 - 2/(3n) >= 5/9 - 2/(3m). This bound increases with m, and at m = 16 it is 5/9 - 2/48 < 0.514. So both expressions are at least 5/9 - 2/48.
The right side of (7) is at most J(m) = ((m+1)/m^2)(S_m + m/(2(m-1))), and J(16) < 0.5073 < 5/9 - 2/48. J decreases for m >= 16: (m+1)/m^2 and m/(2(m-1)) decrease, and (m+1)S_m/m^2 decreases because S_m >= 7,
S_{m+1} - S_m = 2/(2m-1), and the required inequality (m+2)m^2 (S_m + 2/(2m-1)) <= (m+1)^3 S_m is equivalent to 2(m+2)m^2/(2m-1) <= S_m(m^2+3m+1), whose left side is below 2m^2 and whose right side is above 7m^2. QED

## 6. The remaining 152 pairs

The remaining pairs are 3 <= m <= 15 and m <= n < N_0(m). Fix a pair and a finite list V of vectors v. Let C be the cone of all decreasing nonnegative (lambda_1, ..., lambda_d) that satisfy the inequalities of Lemma 5 for v in V.
Every APPT spectrum lies in C.

**Lemma 6.** If for every extreme ray lambda^e of C all states with spectrum proportional to lambda^e satisfy the CMC, then all states with spectrum in C satisfy it.

*Proof.* Write lambda = sum_e c_e lambda^e with c_e >= 0. All vectors are decreasing, so a state with eigenvectors phi_i and spectrum lambda is the mixture, with weights proportional to c_e times the trace, of the states with the same eigenvectors and spectra
lambda^e. Use Lemma 1 (b). QED

*Computation of the extreme rays.* Write lambda = sum_i x_i (1^i, 0^(d-i)) with x_i >= 0. The inequality for v becomes sum_i g_v(i) x_i >= 0, where g_v(i) is the sum of the i smallest entries of the list mu for v. All data are integers. A ray x of
{x >= 0, G x >= 0} is extreme if and only if the submatrix of G with the tight rows and the columns of the support S of x has rank |S| - 1. So |S| <= 1 + |V|.
For |V| = 2 the program lists all supports of size 1, 2 and 3. For larger V it uses the double description method: after adding one inequality, the new cone is generated by the old extreme rays on the nonnegative side and by the combinations of one ray
on the positive and one on the negative side that lie on the boundary. From this generating set only the rays that pass the rank test are kept.

*Test of the extreme rays.* The minimum of h over the box is computed exactly: the best x for given y is min((1-y)/2, 1-L_A), and the remaining function of y is piecewise quadratic with one breakpoint. So the minimum is at y = 0, at the right end, at the breakpoint or at a vertex of a piece.

**Proposition 4.** For all 152 pairs every extreme ray of C passes. The lists V are:

| pairs | inequalities V | test |
|---|---|---|
| (3,3) | (1,1), (2,1), (1,1,1), (2,2,1), (3,2,2), (2,1,1), (3,3,1) | spike splitting, then Proposition 2 |
| (3,4) | (1,1), (2,1), (1,1,1), (2,2,1), (3,2,2) | spike splitting, then Proposition 1 |
| (3,5) | (1,1), (2,1), (1,1,1), (2,2,1) | spike splitting, then Proposition 1 |
| (3,6) | (1,1), (2,1), (1,1,1) | spike splitting, then Proposition 1 |
| (4,4), (4,5) | (1,1), (2,1), (1,1,1), (1,1,1,1) | spike splitting, then Proposition 1 |
| (5,5) | (1,1), (1,1,1), (1,1,1,1,1) | spike splitting, then Proposition 1 |
| the other 145 | G_k and G_m for one k in {2,3,4}, or G_2, G_3, G_m | Proposition 1 |

Proof: exact computation (claim 5 of the program). `runs/finite_pairs.csv` lists for each pair the inequalities, the number of rays and the largest value of (m+1)Delta / min h, or of Delta/(199/1000) for (3,3). All values are below 1. The largest is 0.99800
at (3,4). The three largest values are
0.997993... at (3,4), 6399/6416 = 0.99735... at (8,10) and 19350/19477 = 0.99347... at (4,11).
For the 124 pairs with |V| = 2 the program first computes all ratios from integers below 2^53 with a few floating point operations. The relative rounding error is far below 10^-6.
Every ratio must be below 1 - 10^-6, and for each pair the 20 rays with the largest values are computed again with fractions. The table lists the exact maximum over these 20.
The other 28 pairs are done with fractions throughout.

**Proof of the Theorem.** Lemma 5 gives all inequalities used. If n is in the range of Proposition 3, the CMC follows from it. Otherwise it follows from Lemma 6 and Proposition 4. QED

## 7. Remarks

1. The proof uses only finitely many of the APPT inequalities. So the CMC also holds for all states whose spectrum satisfies just these, a larger set.
2. By-product: by Proposition 1, for m = n >= 3 every state with (m+1)(m^2 Tr rho^2 - 1) <= 2/3 satisfies the CMC (the minimum of h over real x and 0 <= y is 2/3 for kappa = 1). No positivity of a partial transpose is assumed.
3. The CMC can detect PPT entangled states in general (arXiv:0803.0757). The theorem shows that it cannot do so for APPT states. It does not decide whether APPT states are separable.
4. Not covered: the criterion applied after local filtering, since a filtered APPT state need not be APPT, and criteria that are not implied by the CMC, such as symmetric extensions.
