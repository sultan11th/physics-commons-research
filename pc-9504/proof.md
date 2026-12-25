# Projective and d-outcome thresholds differ for some covariant measurement in every dimension d >= 4

## 0. Setting and statement

Dimension d. The computational basis is |0>, ..., |d-1>, X|j> = |j+1>, Z|j> = w^j |j>, with w = exp(2 pi i/d). A label is g = (a,b) modulo d, and U_g = X^a Z^b. A seed is F >= 0 with Tr F = 1/d. The target has effects M_g = U_g F U_g^dag. Depolarized effects are t M_g + (1-t) Tr(M_g) I/d.

- t_proj(F) is the greatest t in [0,1] for which the depolarized target is a mixture of projective measurements (labelled by g, zeros for unused labels).
- t_d(F) is the same with arbitrary measurements that have at most d nonzero effects.

A projective measurement in dimension d has at most d nonzero effects, so t_proj <= t_d.

The conjecture (arXiv:1609.06139, Supplement, after Eq. (70)): "We thus conjecture that for any covariant POVM, the best $`d`$-outcome simulators are already PMs."

**Theorem 1 (d = 4, exact seed).** Let V = span{|0>+(1+i)|2>, |1>+(1+i)|3>} and F = P_V/8, where P_V is the orthogonal projector on V. Then t_4(F) = 1 and t_proj(F) <= 249/250.

**Theorem 2 (every d >= 5, explicit seed).** Put zeta = exp(i pi/4)/2 for d >= 6 and zeta = 0 for d = 5. Let 0 < eps <= 1/(1000 sqrt d),

    u_j = 4 w^j + w^(2j) + zeta w^(3j),      n_j = (1 + eps^2 |u_j|^2)^(-1/2),
    G_j0 = n_j (1 + eps u_j)/sqrt 2,         G_j1 = n_j w^j (1 - eps u_j)/sqrt 2     (j = 0, ..., d-1),

and F = G G^dag/d^2. Then t_d(F) = 1 and t_proj(F) <= 1 - eta/(d-2) with eta = eps^2/10^4. For eps = 1/(1000 sqrt d) this is t_proj(F) <= 1 - 1/(10^10 d (d-2)).

**Corollary 3.** The conjecture fails in every dimension d >= 4. In d = 2 the two thresholds coincide for every seed (Section 5).

**Status of d = 3.** arXiv:1609.06139 reports equality of the two thresholds for every qutrit covariant measurement in one sentence, without proof, in a part of the Supplement on exploratory numerical studies (after Eq. (70): "It is worthy to mention that for every qutrit covariant POVM, the critical depolarization needed to make it projective-simulable matches the critical depolarization needed to make it 3-outcome-simulable."). We neither prove nor check this, and no result here uses it. If it holds, d = 4 is the smallest dimension where the conjecture fails.

The bounds on t_proj are not sharp. They are only meant to be explicit and strictly below 1.

## 1. Two general facts

**Lemma 1 (projective measurements as labelled bases).** Every projective measurement (P_g) has an orthonormal basis v_1, ..., v_d and labels g_1, ..., g_d with P_g = sum over {i : g_i = g} of |v_i><v_i|.

Proof. The projectors P_g sum to I, so their ranges are pairwise orthogonal and span C^d. Take an orthonormal basis of each range. QED

**Lemma 2 (witness).** Let F = c P for a positive operator P with range V, dim V = 2, and suppose that for every orthonormal basis (v_i) with labels (g_i)

    sum_i || (1 - P_{V_{g_i}}) v_i ||^2 > eta,       V_g = U_g V.

Then t_proj(F) <= 1 - eta/(d-2).

Proof. For a labelled measurement N put w(N) = sum_g Tr(N_g P_{V_g}). It is linear in N. By Lemma 1 a projective measurement has w = sum_i (1 - ||(1-P_{V_{g_i}}) v_i||^2) < d - eta. So every mixture of projective measurements has w <= d - eta. The target effect M_g is supported on V_g, so w(M) = sum_g Tr M_g = d. The measurement Tr(M_g) I/d has w = sum_g (1/d)(2/d) = 2, because Tr M_g = 1/d, Tr P_{V_g} = 2 and there are d^2 labels. The depolarized target has w = t d + 2(1-t). Hence t(d-2) <= d - 2 - eta. QED

## 2. Dimension 4, simulation by four outcomes

Let B be the 4 x 2 matrix with columns (1,0,1+i,0) and (0,1,0,1+i). Then B^dag B = 3 I and P_V = B B^dag/3, so F = B B^dag/24 and Tr F = 1/4.

Write j = 2p + q, so C^4 = C^2_p tensor C^2_q and V = m tensor C^2 with m = (1,1+i)/sqrt 3. Here X^2 = sigma_x tensor 1 and Z = sigma_z tensor diag(1,i). So for the labels S = {(0,0),(0,1),(2,0),(2,1)} the spaces V_g are m' tensor C^2 with m' = m, sigma_z m, sigma_x m, sigma_x sigma_z m. The Bloch vector of m is (x,y,z) = (2/3, 2/3, -1/3). The four Bloch vectors are (x,y,z), (-x,-y,z), (x,-y,-z), (-x,y,-z). They sum to zero, so the four projectors on m' sum to 2 I, and

    sum over g in S of P_{V_g}/2 = I.

This is a measurement N with four nonzero effects. For each label h let N^h have the effect U_h N_g U_h^dag at label g+h. Weyl-Heisenberg operators multiply up to phases, so U_h N_g U_h^dag = P_{V_{g+h}}/2. The uniform mixture of the 16 measurements N^h has at label k the effect (1/16) * 4 * P_{V_k}/2 = P_{V_k}/8 = M_k. So t_4(F) = 1. Claim 1 of the checker repeats this in Gaussian integers.

## 3. Dimension 4, no projective simulation

**Certificates.** Let Q_g = U_g B/sqrt 3, an isometry with range V_g. The file `d4_certificate.json` lists 122 label sets S of size 4, one from each class under translation of labels. For each it gives Hermitian matrices with entries in Q(i), of one of two types.

- Type "inconsistent": one matrix Y with Tr Y = 1, Q_g^dag Y Q_g = 0 for all g in S, and ||Y||_F^2 <= 29/4.
- Type "half": for each g in S and s in {1, x, y, z} a matrix Y_{g,s} with Q_g^dag Y_{g,s} Q_g = sigma_s (sigma_1 = I), Q_h^dag Y_{g,s} Q_h = 0 for the other h in S, Tr Y_{g,1} = 1, Tr Y_{g,x} = Tr Y_{g,y} = Tr Y_{g,z} = 0, ||Y_{g,1}||_F^2 <= 29/4, and the 3 x 3 Gram matrix of Y_{g,x}, Y_{g,y}, Y_{g,z} in the Frobenius product is at most (29/4) I.

The checker verifies all these properties in exact arithmetic. It also verifies U_h P_{V_g} U_h^dag = P_{V_{g+h}} and that the translates of the 122 sets are all 1820 sets of four labels. Conjugation by U_h carries certificates for S to certificates for S+h, up to the choice of the isometries Q_{g+h}. Changing Q_g to Q_g W with W unitary rotates (x,y,z) by a rotation, which keeps all properties used below. So certificates exist for every S.

**Proof of t_proj(F) <= 249/250.** Put eta = 1/125 and K = sqrt(29/4). By Lemma 2 it is enough to exclude an orthonormal basis v_1..v_4 with labels g_1..g_4 and sum_i s_i <= eta, where s_i = ||(1-P_{V_{g_i}}) v_i||^2. Suppose there is one. Choose a set S of four labels that contains all g_i. Write v_i = p_i + q_i with p_i in V_{g_i} and q_i orthogonal to it, so ||p_i|| <= 1 and ||q_i||^2 = s_i. For Hermitian Y with ||Y|| <= K,

    | <v_i|Y|v_i> - <p_i|Y|p_i> | <= K (2 sqrt(s_i) + s_i).

By Cauchy-Schwarz sum_i sqrt(s_i) <= 2 sqrt(eta). So the four errors sum to at most R = K(4 sqrt(eta) + eta), and R + eta < 1 (checked with exact rational upper bounds, the value is below 0.993).

*Type "inconsistent".* All <p_i|Y|p_i> vanish, and sum_i <v_i|Y|v_i> = Tr Y = 1. So 1 <= R, a contradiction.

*Type "half".* Fix g in S and let n_g be the number of i with g_i = g. With Y = Y_{g,1} we have <p_i|Y|p_i> = ||p_i||^2 = 1 - s_i when g_i = g, and 0 otherwise. The sum of <v_i|Y|v_i> is 1. So |n_g - 1| <= eta + R < 1 and n_g = 1. Let i be the only index with g_i = g. Let p_i = Q_g c. There is a unit vector n in R^3 with c^dag (n.sigma) c = ||c||^2. Put Y = n_x Y_{g,x} + n_y Y_{g,y} + n_z Y_{g,z}. The Gram matrix bound gives ||Y|| <= ||Y||_F <= K. Now Tr Y = 0, <p_i|Y|p_i> = 1 - s_i, and the other <p_k|Y|p_k> vanish. So 1 - eta <= R, a contradiction.

Hence sum_i s_i > eta for every labelled basis, and Lemma 2 with d = 4 gives t_proj(F) <= 1 - eta/2 = 249/250. QED

**Why it works (hand argument for t_proj < 1 alone, not needed above).** At t = 1 every measurement N in a mixture that gives the target has N_g supported on V_g. For even a the space V_g is m' tensor C^2, and for odd a it is span{sigma_x m' tensor e_0, m' tensor e_1}, with m' one of the four vectors above. The two diagonal blocks (q = 0 and q = 1) of the N_g are multiples of the four projectors on the vectors m'. Those projectors are a basis of Herm(2) because x, y, z are nonzero, and I is half their sum. With at most four labels each vector then occurs once in each block with weight 1/2. A comparison of the off-diagonal block, where y^2 is different from z^2, shows that every N_g is half of a rank-2 projector. So N is not projective.

## 4. Dimension d >= 5

### 4.1 Simulation by d outcomes

The rows of G are unit vectors: |G_j0|^2 + |G_j1|^2 = n_j^2 (|1+eps u_j|^2 + |1-eps u_j|^2)/2 = n_j^2 (1 + eps^2 |u_j|^2) = 1. So Tr F = d/d^2 = 1/d. For fixed a put N^a_{(a,b)} = X^a Z^b G G^dag Z^(-b) X^(-a)/d for b = 0..d-1, and zero at all other labels. The matrix element (j,k) of sum_b Z^b G G^dag Z^(-b)/d is (G G^dag)_{jk} (1/d) sum_b w^(b(j-k)) = delta_{jk}. So N^a is a measurement with at most d nonzero effects. The mixture of N^0, ..., N^(d-1) with weights 1/d has at label (a,b) the effect U_g G G^dag U_g^dag/d^2 = M_g. So t_d(F) = 1.

### 4.2 The range of F in the Fourier basis

Let e_k = d^(-1/2) sum_j w^(jk) |j>, indices modulo d. Then Z e_k = e_{k+1} and X e_k = w^(-k) e_k. Let D = diag(n_j) in the computational basis. Define J on span(e_0,e_1) by

    J e_0 = 4 e_1 + e_2 + zeta e_3,      J e_1 = -(4 e_2 + e_3 + zeta e_4).

The columns of G are sqrt(d/2) D(1+eps J)e_0 and sqrt(d/2) D(1+eps J)e_1. So V = D(1+eps J) span(e_0,e_1). It is two-dimensional, because D is invertible and eps ||J|| < 1 (below).

*Norm of J.* Each column has squared norm at most 16+1+1/4 = 69/4. The inner product <J e_0|J e_1> has modulus at most 4 + |zeta| <= 9/2. So ||J||^2 <= 87/4 = 21.75 and ||J|| <= 4.67.

For g = (a,b) let E_b = span(e_b, e_{b+1}), let Pi_b be its projector and J_g = U_g J U_g^dag on E_b. If J e_i = sum_k J_{ki} e_k, then

    J_g e_{b+i} = sum_k J_{ki} w^(-a(k-i)) e_{b+k}.                                   (1)

Also V_g = D_g (1 + eps J_g) E_b with D_g = U_g D U_g^dag. Since |u_j| <= 5.5, the operator D_g has eigenvalues between 1 - 15.125 eps^2 and 1.

### 4.3 Assumption and first estimates

Let eta = (eps/100)^2. By Lemma 2 it is enough to exclude an orthonormal basis v_1..v_d with labels g_i = (a_i,b_i) and sum_i ||(1-P_{V_{g_i}}) v_i||^2 <= eta. **Assume there is one.** We use d eps^2 <= 10^(-6) and eps <= 1/(1000 sqrt 5) < 1/2236. All numerical inequalities below are checked with exact rational bounds in Claim 5.

(a) Let v = v_i and g = g_i = (a,b). Then P_{V_g} v = D_g y with y = (1+eps J_g)x for some x in E_b. We have ||y|| <= 1/(1-15.125 eps^2) <= 1 + 15.2 eps^2, and ||y - D_g y|| <= 15.2 eps^2. So

    || v - (1+eps J_g) x || <= rho,   rho = eps/100 + 15.2 eps^2 <= 0.017 eps.       (2)

Also ||x|| <= (1+15.2 eps^2)/(1-4.67 eps) <= 1.01, and

    || v - x || <= rho + 4.67 * 1.01 eps <= delta,   delta = 4.8 eps.                (3)

Write x = x_0 e_b + x_1 e_{b+1}. By (3) |x_i - <e_{b+i}|v>| <= delta.

(b) Let R_b be the span of the v_i with b_i = b, and T_b its projector. Then sum_b T_b = I. Let n = dim R_b. By (3) each of these n orthonormal vectors has <v|Pi_b|v> >= 1 - delta^2, so n(1-delta^2) <= Tr Pi_b = 2. As delta^2 < 1/3 we get n <= 2. The Frobenius norm of (1-Pi_b)T_b is at most sqrt 2 delta. So for every unit vector e orthogonal to E_b

    ||T_b e|| <= sqrt 2 delta,     <e|T_b|e> <= 2 delta^2.                            (4)

(c) Let t = <e_b|T_b|e_{b+1}>. Since sum_{b'} T_{b'} = I, t = - sum over b' different from b of <e_b|T_{b'}|e_{b+1}>. For b' = b-1 the vector e_{b+1} is orthogonal to E_{b'}. For b' = b+1 the vector e_b is orthogonal to E_{b'}. Each of these two terms is at most sqrt 2 delta by (4). For all other b' both vectors are orthogonal to E_{b'}, and the term <T_{b'} e_b|T_{b'} e_{b+1}> is at most 2 delta^2. So |t| <= tau = 2 sqrt 2 delta + 2 d delta^2.

(d) Let e be e_b or e_{b+1} and c = <e|T_b|e> = ||T_b e||^2. Expanding T_b e in the Fourier basis, c = c^2 + |t|^2 + ||(1-Pi_b)T_b e||^2. So c(1-c) <= tau^2 + 2 delta^2 and min(c,1-c) <= 2 tau^2 + 4 delta^2 <= gamma with gamma = 10^(-4).

Say that b **covers** b+i (i = 0 or 1) if <e_{b+i}|T_b|e_{b+i}> >= 1 - gamma. Otherwise this number is at most gamma.

(e) Every j is covered by b = j or by b = j-1. If not, then by (4) 1 = sum_{b'} <e_j|T_{b'}|e_j> <= 2 gamma + 2 d delta^2 < 1, a contradiction.

(f) Let A be the set of b that cover something. There is a b with b in A and b+2 in A. To see this take b' in A (nonempty by (e)). If b'+2 is in A, take b = b'. If not, then b'+2 must be covered by b'+1, so b'+1 is in A. The index b'+3 must be covered by b'+3 or by b'+2, and b'+2 is not in A, so b'+3 is in A. Take b = b'+1.

(g) Let b be in A. There are two cases.

- *Single.* b covers exactly one index b+i. Then Tr T_b <= 1 + gamma + 2 delta^2 < 2 and Tr T_b > 0, so R_b is spanned by one basis vector v, with one label. By (3), |x_i| >= sqrt(1-gamma) - delta >= 0.997 and |x_{1-i}| <= sqrt(gamma) + delta <= 0.0122.
- *Full.* b covers b and b+1. Then Tr T_b >= 2 - 2 gamma > 1, so R_b is spanned by two basis vectors v^1, v^2, with labels (a^1,b), (a^2,b) that may be equal or different. For each i, |<e_{b+i}|v^1>|^2 + |<e_{b+i}|v^2>|^2 >= 1 - gamma. So for each i we can choose one of the two vectors with |x_i| >= sqrt((1-gamma)/2) - delta >= 0.704 and |x_{1-i}| <= sqrt((1+gamma)/2) + delta <= 0.71.

(For the bound on Tr T_b, the part outside E_b is the squared Frobenius norm of (1-Pi_b)T_b, at most 2 delta^2.)

### 4.4 The overlap condition

Fix b as in (f). By the cyclic symmetry of all statements we write b' = b+2. Let v, v' be basis vectors with labels (a,b) and (a',b+2), with x in E_b and y in E_{b+2} from (2). As d >= 5, the indices b, b+1, b+2, b+3 are distinct, so <x|y> = 0. Also <v|v'> = 0. By (2) the vectors (1+eps J_g)x and (1+eps J_{g'})y have an inner product of modulus at most rho(2+rho). Expanding it,

    | <J_g x|y> + <x|J_{g'} y> | <= rho(2+rho)/eps + 21.75 * 1.01^2 * eps <= phi,   phi = 0.045.     (5)

(The program uses the sharper bound on ||x|| from (a) in place of 1.01.) Write the left side as |sum_{i,i'} conj(x_i) E_{ii'} y_{i'}| with

    E_{ii'} = <J_g e_{b+i}|e_{b+2+i'}> + <e_{b+i}|J_{g'} e_{b+2+i'}>.

**Lemma 3.** |E_00| = 1, |E_10| = 4, |E_11| = 1, and |E_01| = c with c = 1 for d = 5, c = 1/sqrt 2 for d = 6, c = 1/2 for d >= 7. For d = 5, E_00 depends only on a, E_01 = -w^(-2a'), and E_11 = -w^(2a).

Proof. By (1) the first terms are, for (i,i') = (0,0), (0,1), (1,0), (1,1),

    w^(2a),   conj(zeta) w^(3a),   -4 w^a,   -w^(2a).

The second term asks for the coefficient of e_b or e_{b+1} in J_{g'} e_{b+2} (a combination of e_{b+3}, e_{b+4}, e_{b+5}) or in J_{g'} e_{b+3} (a combination of e_{b+4}, e_{b+5}, e_{b+6}).
- d >= 7: these indices b+3..b+6 are different from b and b+1 modulo d. (b+d = b+7 or more.) So the second terms vanish.
- d = 6: only b+6 = b occurs, in J_{g'} e_{b+3}, with coefficient -zeta w^(-3a'). So E_01 = conj(zeta) w^(3a) - zeta w^(-3a'). Here w^3 = -1, so both powers are signs. The two terms have modulus 1/2 and phases -pi/4 and pi/4 up to signs, so they are orthogonal in the complex plane and |E_01|^2 = 1/4 + 1/4.
- d = 5: zeta = 0, so the combinations are e_{b+3}, e_{b+4} and e_{b+4}, e_{b+5}. Only b+5 = b occurs, in J_{g'} e_{b+3}, with coefficient -w^(-a'(3-1)). The first term of E_01 is zero. So E_01 = -w^(-2a'). QED

Claim 4 of the checker recomputes this for d = 5..40 and all a, a'.

### 4.5 Contradiction in every case

All |x_i|, |y_i| are at most 1.01. We contradict (5).

**Both b and b+2 full.** Choose v with |x_1| >= 0.704, |x_0| <= 0.71 and v' with |y_0| >= 0.704, |y_1| <= 0.71. With q = 0.71/0.704 the left side of (5) is at least |x_1||y_0|(4 - 2q - c q^2) >= 0.704^2 (4 - 2q - q^2) > 0.4 > phi.

**Both single.** Let the covered indices be b+i and b+2+i'. The main term has modulus at least 0.997^2/2. Each of the other three terms contains a factor of modulus at most 0.0122, and their coefficients sum to at most 6. So the left side is at least 0.497 - 6 * 0.0122 * 1.01 > 0.42 > phi.

**b single, b+2 full, and not (d = 5, i = 0).** Let b cover b+i. The row (E_i0, E_i1) has moduli (1,c) with c <= 1/sqrt 2, or (4,1). Choose v' with |y_0| >= 0.704 and |y_1| <= 0.71. Then |E_i0 y_0 + E_i1 y_1| >= 0.704 - 0.71/sqrt 2 > 0.2. The other row has norm at most sqrt 17, so it contributes at most 0.0122 * 1.01 * sqrt 17 < 0.051. The left side is at least 0.997 * 0.2 - 0.051 > 0.14 > phi.

**b full, b+2 single, and not (d = 5, i' = 1).** Let b+2 cover b+2+i'. The column (E_0i', E_1i') has moduli (1,4) or (c,1) with c <= 1/sqrt 2. Choose v with |x_1| >= 0.704 and |x_0| <= 0.71. The same estimate applies, since columns also have norm at most sqrt 17.

**d = 5, b single covering b, b+2 full.** Let v^1, v^2 be the two basis vectors of R_{b+2}, with labels (a'_s, b+2) and vectors y^s (s = 1, 2). The label (a,b) of v is fixed. From (5) and the bound 0.051 for the other row, |E_00 y^s_0 + E_01^s y^s_1| <= m with m <= (0.045+0.051)/0.997 < 0.097. By Lemma 3 E_00 does not depend on s and E_01^s = -w^(-2a'_s). So

    y^s_0 = theta w^(-2a'_s) y^s_1 + r_s,    |theta| = 1,  |r_s| <= m.

By (3) 1 - delta <= ||y^s|| <= 1.01, so with | |y^s_0| - |y^s_1| | <= m we get 0.65 < |y^s_1| < 0.77. Since <v^1|v^2> = 0, (3) gives |<y^1|y^2>| <= 2.01 delta. On the other hand

    <y^1|y^2> = (1 + w^(2(a'_1-a'_2))) conj(y^1_1) y^2_1 + error,   |error| <= 2 m * 0.77 + m^2.

As -1 is not a fifth root of unity, |1 + w^k| >= 2 cos(2 pi/5) > 0.618 for every integer k. So 0.618 * 0.65^2 <= 2 m * 0.77 + m^2 + 2.01 delta. The left side is above 0.26 and the right side is below 0.18, a contradiction.

**d = 5, b full, b+2 single covering b+3.** Let v^1, v^2 be the basis vectors of R_b with labels (a_s,b) and vectors x^s. The label a' is fixed. Now |conj(x^s_0) E_01 + conj(x^s_1) E_11^s| <= m with E_01 = -w^(-2a') fixed and E_11^s = -w^(2a_s). So conj(x^s_0) = -w^(2a_s+2a') conj(x^s_1) + r_s with |r_s| <= m, and <x^1|x^2> = (1 + w^(2(a_1-a_2))) conj(x^1_1) x^2_1 + error with the same bounds. The same contradiction follows.

All cases are covered, since each of b, b+2 is single or full. So the assumption of 4.3 is false. Lemma 2 gives t_proj(F) <= 1 - eta/(d-2) with eta = eps^2/10^4. QED

**Remark (origin of the seed).** For eps = 0 the rows of G are (1, w^j)/sqrt 2. As points of the Bloch sphere they lie on one circle, and then the Fourier basis is a projective measurement supported on the spaces V_g. The term eps u_j moves the rows off the circle. Three points always lie on a circle, so this mechanism is absent for d = 3.

## 5. Dimension 2

Let N, I-N be a two-outcome measurement and N = sum_i l_i |f_i><f_i|. For s in [0,1] let P^s be the projector on the f_i with l_i > s. Then N is the average of P^s over uniform s, a finite mixture. So {N, I-N} is a mixture of the projective measurements {P^s, I-P^s} with the same labels. Hence t_2 = t_proj for every seed in d = 2. (This is well known.)

## 6. Relation to earlier results

- arXiv:1609.06139, Lemma 10: for d > 3 there are d-outcome measurements with unit-trace effects that are not projective-simulable. The example is not Weyl-Heisenberg covariant, and the authors conjecture equality for covariant targets in the same paper.
- Zenodo record 10.5281/zenodo.24744541, release v1.1.0, file `paper/manuscript.md`, Theorem 2, part 1 (lines 102 to 107): the measurement (qubit tetrahedron) tensor I_m has projective threshold at most sqrt(3)/2. For d = 2m with m odd, m >= 3, the Weyl-Heisenberg group splits into factors of dimension 2 and m. The seed (T_1 tensor I_m)/m^2, with T_1 an effect of the tetrahedron, is then covariant, has t_d = 1, and by that theorem t_proj <= sqrt(3)/2. So for d = 6, 10, 14, ... a counterexample follows from known results in a few lines, with a larger gap than ours. We did not find this remark in print. It does not cover d = 4, odd d, or d divisible by 4.
  This manuscript is unreviewed work by one author. We use it only to describe prior art, not in any proof here.
- New here: the seeds in d = 4, in every odd d >= 5 and in every d divisible by 4, and one uniform construction and proof for all d >= 5.

## 7. What stays open

The exact values of t_proj for these seeds, and the largest possible gap in each dimension. The bounds above are far from sharp. Local searches suggest a smallest deficit of about 2.54, 3.79, 4.42 and 5.05 times eps^2 for d = 5, 6, 7, 8 (at eps = 1/(1000 sqrt d)), and about 0.0564 for the d = 4 seed, which would mean t_proj of about 0.972. These are the smallest values found in a search, rounded up. They are heuristic. A proof of the reported equality in d = 3 is also open as far as we know.
