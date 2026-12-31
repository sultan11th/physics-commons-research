# Proof

## 0. Statement

For real c, s let E(c,s) be the matrix with entries E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j). Write LOC for the set of pairs (c,s) such that E(c,s) lies in the convex hull of the sign matrices u v^T for every pair of finite angle lists.

**Theorem.** Let rho0 = 0.173. If c^2 + s^2 <= 1 and min(|c|,|s|) >= rho0 max(|c|,|s|), then (c,s) is in LOC. Hence LOC contains the convex hull of these arcs with the four points (+-1,0), (0,+-1).

The case min(|c|,|s|) < rho0 max(|c|,|s|) close to the unit circle is not covered. So this is a partial answer to the question.

The proof has a written part (Sections 1 to 6) and a finite part. The finite part consists of the inequalities (C1) to (C5) of Section 5, checked by `verify.py` in interval arithmetic for every value of s/c in [rho0,1] with the data in `certificates.npz`.

## 1. Reductions

1. The hull of the sign matrices is convex, so LOC is convex. It contains (+-1,0) and (0,+-1), because cos(alpha_i) cos(beta_j) is an outer product of two vectors with entries in [-1,1], and such a product is an average of sign matrices. It contains (0,0), so with (c,s) it contains (kc,ks) for 0 <= k <= 1. So c^2 + s^2 = 1 may be assumed.
2. Replacing alpha_i by -alpha_i changes the sign of s. Replacing alpha_i by pi - alpha_i changes the sign of c. Replacing all angles by pi/2 minus the angle exchanges c and s. So c >= s > 0 may be assumed, and rho = s/c is in [rho0,1].

From here on c^2 + s^2 = 1, c >= s > 0, T' = diag(c,s), T = diag(s,c), J is the rotation by +90 degrees, and F(a,b) = <T'a,b> for unit vectors a, b in the plane. Angles alpha, beta are the polar angles of a, b. The entries are E_ij = F(a_i,b_j).

## 2. One parameter for both parties

For real theta put u = (cos theta, sin theta), w = Ju, and

P = sqrt(c^2 cos^2 theta + s^2 sin^2 theta), Q = P(theta + 90 deg) = sqrt(s^2 cos^2 theta + c^2 sin^2 theta), h = (c^2 - s^2) sin theta cos theta.

Then P^2 + Q^2 = 1. Define a(theta) = T'u/P and b(theta) = P u + Q w. Both are unit vectors, and both change sign under theta -> theta + 180 deg.

**Lemma 1.** With ' for d/dtheta:
(i) a' = (cs/P^2) Ja and b' = (1 + h/(PQ)) Jb, with 1 + h/(PQ) > 0. So theta -> a(theta) and theta -> b(theta) are both bijections from the circle to the circle.
(ii) K(t,s) := d/dt d/ds F(a(t),b(s)) = A(t) B(s) <u_t,b(s)> with A = c^2 s^2/P^3, B = 1 + h/(PQ), and <u_t,b(s)> = P(s) cos(t-s) + Q(s) sin(t-s).
(iii) d/dt F(a(t),b(s)) = A(t) <w_t,b(s)>. This equals A(t) Q(t) at s = t and at s = t + 90 deg.
(iv) <T'a(t),Jb(t)> = -|T^2 b(t)| = -(PQ + h)(t), and <T'a(t), Jb(t+90 deg)> = -(PQ - h)(t) = -|T^2 b(t+90 deg)|.

Proof. (i) For a = T'u/P the polar angle has derivative det(T'u,T'w)/P^2 = cs/P^2. From P^2 = c^2 cos^2 + s^2 sin^2 one gets PP' = -h and QQ' = h. For b the derivative of the angle is <b',Jb> with b' = (P' - Q)u + (P + Q')w and Jb = Pw - Qu. This gives P^2 + Q^2 + PQ' - QP' = 1 + Ph/Q + Qh/P = 1 + h/(PQ). Next PQ + h > 0 holds because P^2 Q^2 - h^2 = c^2 s^2 (direct expansion: P^2Q^2 = c^2 s^2 (cos^4 + sin^4) + (c^4 + s^4) sin^2 cos^2, and h^2 = (c^4 + s^4 - 2c^2s^2) sin^2 cos^2). (ii) T'Ja = T'JT'u/P = cs Ju/P = cs w/P, so T'a' = A w. Then <w_t, b'(s)> = B(s) <Ju_t,Jb(s)> = B(s) <u_t,b(s)>. The last formula follows from <u_t,u_s> = cos(t-s) and <u_t,w_s> = sin(t-s). (iii) The first sentence is T'a' = Aw. At s = t we have <w,Pu+Qw> = Q. At s = t + 90 deg we have b = Qw - Pu, because u -> w, w -> -u, P -> Q, Q -> P, and again <w,b> = Q. (iv) T'a = T'^2u/P = Pu - (h/P) w, since <T'^2u,u> = P^2 and <T'^2u,w> = -h. So <T'a,Jb> = -PQ - h. The vector T^2 b has squared norm s^4 b_1^2 + c^4 b_2^2 with b_1 = P cos - Q sin, b_2 = P sin + Q cos. Put C = cos theta, S = sin theta and expand s^4 b_1^2 + c^4 b_2^2 = P^2 (s^4 C^2 + c^4 S^2) + Q^2 (s^4 S^2 + c^4 C^2) + 2PQ (c^4 - s^4) SC. Because c^2 + s^2 = 1 we have (c^4 - s^4) SC = h, s^4 C^2 + c^4 S^2 = Q^2 - c^2 s^2 and s^4 S^2 + c^4 C^2 = P^2 - c^2 s^2. The sum is 2P^2Q^2 - c^2 s^2 + 2PQh = P^2 Q^2 + h^2 + 2PQh = (PQ + h)^2, by P^2Q^2 - c^2s^2 = h^2. For t + 90 deg: b = Qw - Pu, Jb = -Qu - Pw, so <T'a,Jb> = -PQ + h, and |T^2 b(t+90)| = (PQ + h)(t+90) = (PQ - h)(t). QED

Two regions matter: B' = {t < s < t + 90 deg} and B = {t - 90 deg < s < t}. On B we have K > 0, because sin(t-s) and cos(t-s) are positive. By Lemma 1 (iii) the integral of K(t,s) over s in (t,t+90) is 0 for every t. By (iv) the integral of K(t,s) over t in (s-90,s) is B(s)(<T'a(s),Jb(s)> - <T'a(s-90),Jb(s)>) = B(s)(-|T^2b(s)| + |T^2b(s)|) = 0.

## 3. Strategies as walks

Let (X,Y) be a state with X an integer, Y a half-integer, |X - Y| = 1/2, both taken mod 4. Put f = +1 for X in {-1,0} and f = -1 for X in {1,2}. Put g = +1 for Y in {-1/2,1/2} and g = -1 for Y in {3/2,5/2}. A walk is a choice of six step positions in one window of length 90 deg and an order of steps +-1 of X (letter t) and of Y (letter s) that keeps |X - Y| = 1/2, extended by X(theta + 90) = X(theta) - 1, Y(theta + 90) = Y(theta) - 1 mod 4. The four types used are

- Z: order t s t s t s, all steps +1. Start (0,1/2).
- Y: order s t s t s t, all steps +1. Start (0,-1/2).
- A: order t s s t s t, steps + + - - - -. Start (0,1/2).
- A': order s t t s t s, steps + + - - - -. Start (0,-1/2).

In all four cases X and Y change by -1 mod 4 over the window, so the extension is consistent.

**From steps to jumps.** A step of X is a jump of f only in every second quarter turn. Suppose X steps between L and L + 1 (up or down) at the position t of the window. At t + 90 m it steps between L - m and L - m + 1. The value of f changes between 0 and 1 and between 2 and 3, and it does not change between -1 and 0 or between 1 and 2. So f jumps at t + 90 L and at its translates by 180 deg, and it does not jump at t + 90 (L + 1). In the same way, if Y steps between M + 1/2 and M + 3/2 at the position s of the window, then g jumps at s + 90 M and at its translates by 180 deg, and nowhere else at s mod 90. We call L and M the shifts of the steps. So each step gives exactly one jump per half turn, and each pair (step of X, step of Y) gives exactly one pair of jumps in B' or B, up to a common translation by 180 deg.

 Then f(theta + 180) = -f(theta) and g(theta + 180) = -g(theta). So f defines a function on unit vectors a = a(theta), and g one on unit vectors b = b(theta). Checking the eight states gives, with f_1 = f(theta + 90) and g_1 = g(theta + 90),

f (g - g_1) + f_1 (g + g_1) = 2 at every theta. (1)

A fifth family are the single-jump strategies: f jumps at t and g at s with t - 90 < s < t, f = +1 on (t-180,t), g = +1 on (s-180,s), both extended with period 360 and antiperiodic with period 180. They satisfy (1) too. Both sides of (1) are unchanged when f and g are both negated, so it is enough to take theta in one half turn, say theta in (s-90,s+90). The values (f,g,f_1,g_1) on the four parts (s-90,t-90), (t-90,s), (s,t), (t,s+90) are (1,1,1,-1), (1,1,-1,-1), (1,-1,-1,-1), (-1,-1,-1,-1), and (1) gives 1*2 + 1*0, 1*2 + (-1)*0, 1*0 + (-1)*(-2), (-1)*0 + (-1)*(-2). Each is 2.

**Lemma 2.** Let M be a finite positive measure on these strategies with jump positions that have a density. Suppose the signed jump measure satisfies E[df(t) dg(s)] = K(t,s) dt ds on B' and on B and has no mass on the lines s = t and s = t +- 90 deg. Then M is a probability measure and E[f(a) g(b)] = F(a,b) for all unit vectors a, b.

Proof. Let G(t,s) be the integral of f(t) g(s) dM and H = G - F. Both are antiperiodic with period 180 deg in each variable. The strips B' and B and their translates by 180 deg in s cover the plane up to the lines, and K and df dg both change sign under such a translation. So the mixed derivative of H vanishes, H(t,s) = p(t) + q(s). Antiperiodicity in t gives p(t+180) + p(t) = -2 q(s), so q is constant, and in the same way p is constant. Then H is constant and antiperiodic, so H = 0. Integrating (1) gives 2 M(total) = G(t,t) - G(t,t+90) + G(t+90,t) + G(t+90,t+90) = F(t,t) - F(t,t+90) + F(t+90,t) + F(t+90,t+90) with F(t,s) = F(a(t),b(s)). From T'a = Pu - (h/P)w this sum is 2P^2 + 2Q^2 = 2. So M has mass 1. QED

For finite lists of vectors, almost surely no jump sits at a listed angle, so E is the average of finitely many sign matrices u v^T with u_i = f(a_i), v_j = g(b_j). So the theorem follows once a measure as in Lemma 2 is found for each rho in [rho0,1].

The single-jump strategies have df dg = +4 at (t,s) in B and nothing in B' (in one period). So any nonnegative density on B is available. It is therefore enough to find a finite positive measure on walks of types Z, Y, A, A' with

(I) E[df dg]/4 = K/4 on B', and (II) E[df dg]/4 <= K/4 on B. (2)

For each type, the list of pairs (jump of f, jump of g), the shifts L and M, the region of each pair and the sign of df dg/4 is computed in `verify.py` (function `walktable`). CLAIM 1 compares this table with the jumps of the functions f, g built step by step. For Z and Y there are six pairs in B' and three in B, and those in B have sign -. For A and A' there are four pairs in B' and five in B. Every single jump has total sign zero in B'.

## 4. Cells

Fix a grid 0 = theta_0 < theta_1 < ... < theta_N = 90 deg, extended by theta_{i+N} = theta_i + 90. Cell i is (theta_i,theta_{i+1}). Indices of cells are taken mod 2N for the pair (t,s) up to the common shift by 180 deg. Write Da_i, Db_j for the increments of alpha over cell i and of beta over cell j. Define unit densities on cell i

p_i^0 = sin(alpha_{i+1} - alpha)/(1 - cos Da_i) d alpha, p_i^1 = sin(alpha - alpha_i)/(1 - cos Da_i) d alpha,

and q_j^0, q_j^1 in the same way with beta.

**Lemma 3.** If t is in cell i and s is in cell j then K/4 dt ds = sum over e,f in {0,1} of k_{ie,jf} p_i^e q_j^f with

k_{ie,jf} = (1/4) tan(Da_i/2) tan(Db_j/2) (cs/P_{i+e}) (P_{j+f} cos d + Q_{j+f} sin d), d = theta_{i+e} - theta_{j+f}.

Proof. K dt ds = <T'Ja,Jb> d alpha d beta = <Ta,b> d alpha d beta, since JT'J^{-1} = T. On cell i, a = [sin(alpha_{i+1}-alpha) a_i + sin(alpha-alpha_i) a_{i+1}]/sin Da_i, and the same for b. The form is bilinear. The factor (1 - cos D)/sin D = tan(D/2) comes from the normalisation. Finally Ta = TT'u/P = cs u/P. QED

**Triangles.** On the near triangle N_i = {t < s, both in cell i} K is positive, and on the far triangle F_i = {(t,s+90): s < t, both in cell i} K is negative, provided

tan(theta_{i+1} - theta_i) < min P/max Q on the cell. (3)

Indeed on N_i the sign is that of P(s) cos d + Q(s) sin d with d = t - s in (-(theta_{i+1}-theta_i),0). On F_i it is that of Q(s) sin d - P(s) cos d with d = t - s > 0. P and Q are monotone on each quarter turn, so the minimum and maximum are at the nodes.

Let m_i(t), n_i(s) be the two marginals of K/4 on N_i, and m'_i(t), n'_{i+N}(s) the marginals of -K/4 on F_i, where s runs over cell i+N. Let mu_i and mu'_i be the masses.

**Lemma 4.** (i) As functions on cell i, m'_i = m_i + sum_e kap_{ie} p_i^e where kap_{ie} is the sum of k_{ie,jf} over f and over the cells j = i+1,...,i+N-1. In the same way n'_j = n_j + sum_f lam_{jf} q_j^f with lam_{jf} the sum of k_{ie,jf} over e and i = j-N+1,...,j-1. In particular mu'_i = mu_i + sum_e kap_{ie}.
(ii) With d = theta_{i+1} - t, m_i/p_i^0 = (1/4)(1 - cos Da_i) P_{i+1} [P_{i+1} + (Q_{i+1} cos d - Q(t))/sin d]. With d = t - theta_i, m'_i/p_i^1 = (1/4)(1 - cos Da_i) P_i [P_i + (Q_i cos d - Q(t))/sin d]. Both decrease in d. Their suprema are the limits at d = 0, where the quotient tends to h_{i+1}/Q_{i+1} and -h_i/Q_i. Their infima are the values at the full cell.
(iii) With x = beta(s) - beta_i, V = |T^2 b| = PQ + h and dV = (c^4 - s^4) b_1 b_2, n_i/q_i^1 = (1/4)(1 - cos Db_i)[F(a_i,b_i) + (V_i cos x - V(s))/sin x]. It decreases in x, the limit at x = 0 of the quotient is -dV_i/V_i. With j = i+N and x = beta_{j+1} - beta(s), n'_j/q_j^0 = (1/4)(1 - cos Db_j)[-F(a_{i+1},b_{j+1}) + (V_{j+1} cos x - V(s))/sin x]. It decreases in x, and the limit at x = 0 of the quotient is +dV_{j+1}/V_{j+1}.

Proof. (i) The integral of K over s in (t,t+90) is zero. It splits into N_i, the full cells and F_i. The s statement is the same with the second zero marginal. (ii) By Lemma 1 (iii), m_i = (1/4) A(t) [<w_t,b(theta_{i+1})> - Q(t)] = (1/4) A(t) [P_{i+1} sin d + Q_{i+1} cos d - Q(t)], and m'_i = (1/4) A(t)[Q_i cos d + P_i sin d - Q(t)] because at the far end the value is again A Q(t) and <w_t,b(theta_i + 90)> = Q_i cos d + P_i sin d. Since sin(alpha_{i+1} - alpha) = det(a(t),a_{i+1}) = cs sin d/(P(t) P_{i+1}) and d alpha = cs/P(t)^2 dt, p_i^0 = A(t) sin d/(P_{i+1}(1 - cos Da_i)) dt. The formula for m_i follows, and that for m'_i in the same way. For the monotonicity note Q(t) = |T u_t| with T = diag(s,c) and u_t = cos d u_{i+1} - sin d w_{i+1}. With z = cot d the quotient is z|v_1| - |z v_1 - v_2|, v_1 = Tu_{i+1}, v_2 = Tw_{i+1}. Its z-derivative is |v_1| - <v_1, z v_1 - v_2>/|z v_1 - v_2| >= 0. So it increases in z and decreases in d. For z -> infinity it tends to <v_1,v_2>/|v_1| = h_{i+1}/Q_{i+1}. For m'_i replace w by -w. (iii) By Lemma 1 (iv), n_i = (1/4)[<T'a(s),Jb(s)> - <T'a_i,Jb(s)>] d beta = (1/4)[-V(s) - <T'a_i,Jb(s)>] d beta, and Jb(s) = -sin x b_i + cos x Jb_i, <T'a_i,Jb_i> = -V_i. The formula follows. Here V(s) = |cos x T^2 b_i + sin x T^2 Jb_i|, and <T^2b,T^2Jb> = (c^4 - s^4) b_1 b_2. The monotonicity argument is the same. For n'_j write S = s and t from S - 90 to theta_{i+1}: n'_j = -(1/4)[<T'a_{i+1},Jb(S)> - <T'a(S-90),Jb(S)>] d beta = (1/4)[-V(S) - <T'a_{i+1},Jb(S)>] d beta, Jb(S) = sin x b_{j+1} + cos x Jb_{j+1}, and <T'a_{i+1},Jb_{j+1}> = -V_{j+1}. QED

Write U and L for the supremum and the infimum in (ii) and (iii). Then L p <= m <= U p on the cell, and the same for the others.

## 5. Certificates

**Where the densities are taken.** The cells c_0,...,c_5 of a walk are the cells of its steps. The jump that belongs to step k sits in cell c_k + N L_k (step of X with shift L_k) or c_k + N M_k (step of Y with shift M_k), with indices mod 2N. The law of a walk is prescribed for these jumps. So the density is p_i^e with i = c_k + N L_k, or q_j^e with j = c_k + N M_k. The position of the step is the position of the jump moved back by 90 L_k or 90 M_k degrees. This matters, because p_{i+N}^e is not the translate of p_i^e by 90 deg. The order of the steps depends only on their cells, and for a pair element only on which of the two comes first, so it is not affected.

**Single walks.** A type in {Z,Y,A,A'}, six different increasing cells c_0 < ... < c_5 with c_5 - c_0 < N and six end types e_0,...,e_5. The jumps are independent, with density p^{e} (jumps of f) or q^{e} (jumps of g) in the cells where they sit. The weight is y >= 0.

**Pair walks.** The same, except that two consecutive steps of different letters lie in the same cell c. Put i = c + N L with the shift L of the step of X. If X steps first, then by the table the shifts L and M agree mod 2, so the two jumps form a point of N_i up to a translation by 180 deg, and their joint measure is K/4 on N_i (total mass mu_i, not normalised). If Y steps first, then L and M differ by an odd number, the two jumps form a point of F_i, and their joint measure is -K/4 on F_i (total mass mu'_i). The other four jumps are independent with unit densities. The walk is multiplied by W >= 0. Consecutive steps of different letters with X first give a pair of sign + in B' (near), with Y first a pair of sign - in B' (far), by the table. The program asserts this for every pair element.

In B' the contribution of a walk to E[df dg]/4 is a sum of signed products of the marginals. A product of two unpaired jumps gives +-W mu p^e q^f. A paired f-jump with an unpaired g-jump gives +-W m_i q^f (or m'_i), and so on. Use Lemma 4 (i) to write m' = m + sum kap p and n' = n + sum lam q. Then (I) holds if

(C1) the weights W of the pair walks on N_i sum to 1 for each i, the same for F_i, and for each i the signed sum of W over the terms m_i q_j^f vanishes for each (j,f), and for each j the signed sum of W over the terms p_i^e n_j vanishes for each (i,e).
(C2) for all full cell pairs in B', k_{ie,jf} = [sum of all remaining coefficients of p_i^e q_j^f from pair walks and single walks].

Condition (3) is (C3). For (II), all single jumps are in different cells, so the walks contribute to B only on full cell pairs (i, j = i - D), 1 <= D <= N-1. On the parts of B with t, s in the same cell mod 90 deg the left side of (II) is zero and K > 0. On full cell pairs positive terms with m, m', n, n' are bounded by U p or U q, negative ones by L p or L q. So (II) holds if

(C4) for each full cell pair in B and each (e,f), the resulting coefficient of p_i^e q_j^f is at most k_{ie,jf}.
(C5) all weights W and y are nonnegative.

(C1) is a statement about integers when the W are integers in units of 2^-40. It does not involve rho.

The matrices of these conditions have entries that are sums of at most nine signed weights per walk. The weights are multiples of 2^-40. The program asserts that all partial sums stay below 2^53 units, so these matrices are exact in double precision.

**Windows.** [rho0,1] is divided into windows [r1,r2]. A window has one grid and two weight sets (W1,y1), (W2,y2) on the same walks. For rho = (1-x) r1 + x r2 take W = (1-x) W1 + x W2 and y = (1-x) y1 + x y2 + g(rho), where g(rho) corrects (C2). (C1) is linear with right side 1 and 0, so it holds for W.

**Lemma 5 (correction).** Let R be the matrix of the contributions of the single walks to the coefficients in (C2), with entries sums of +-1. Let r = r(rho) be the residual of (C2) before the correction. Let C and Y be any real matrices, V the matrix that maps a coefficient vector on B' to its sums over all partners for each (i,e) and for each (j,f), and Z = (RC - I)(I - V^T Y V). If the maximal absolute row sum of Z is at most d < 1, then there is g with Rg = r and |g - Cr| <= rowsum|C| d/(1-d) max|r| in every coordinate, and g is zero in each coordinate in which the row of C is zero.

Proof. Every jump of every walk has total sign zero in B', and the total K-marginals on B' vanish. The near and far triangles are matched exactly by (C1). So the remaining function sum r p q has zero t-marginals and zero s-marginals. Since p_i^0 and p_i^1 are linearly independent, Vr = 0. The columns of R satisfy VR = 0 for the same reason. So for v with Vv = 0 we have RCv = v + Zv and VZv = V(RCv - v) = 0. The series g = C(r - Zr + Z^2 r - ...) converges, and Rg = r. The bound is the geometric series. QED

`verify.py` takes for C a floating-point weighted pseudo-inverse. Nothing about C is assumed. The row sum of Z is bounded by its computed value plus a forward error bound for the products.

**Sub-windows.** r is affine in the vector z(rho) = (k on B', mu), because mu' = mu + sum kap, and it is affine in x. On a sub-window [ra,rb] with centre rm and half width H the program encloses Cr(rho) by Cr(rm) + [-H,H] (Cr)'(rm) + [0,H^2/2] (Cr)''([ra,rb]). The derivatives of z are computed with interval jets of order two in rho, and those of x are 1/(r2-r1) and 0. This gives an interval for g valid for every rho in the sub-window. (C5) is checked with the lower end of g and the smaller of the two end values of the affine part. For (C4) let T(rho) be the upper bound of the coefficients on B (with U and L in place of the ratios) minus k. It is affine in the vector of k, mu, mu', U, L with coefficients that are affine in x, and the contribution of Cr(rho) enters through the matrix product of C with the table of the single walks on B. So T is one function of rho with interval jets, and it is enclosed by the same second order formula. (C4) holds on the sub-window if the upper end of this enclosure, plus the remainder of Lemma 5 multiplied by the absolute table, is at most 0.

The masses are enclosed in two ways. mu_i is the integral of (m_i/p_i^0) p_i^0, and by monotonicity the integral over each of M pieces lies between the end values of the ratio times the p_i^0 mass of the piece. For the derivatives the integral of m_i in the variable tan d is enclosed piece by piece with interval jets.

**Result of the check.** CLAIM 3 reports that (C1) to (C5) hold for every rho in [0.173,1], with 47 windows and 109 sub-windows. The largest use of capacity in (C4) is at most 0.9985 of k. Every single walk weight that is corrected stays at least 0.0001 times its uncorrected value, so (C5) holds with this margin. The constant d of Lemma 5 is at most 5.8e-08. With Section 3 this proves the theorem for c >= s > 0, c^2 + s^2 = 1, and with Section 1 in general. QED

## 6. The convex region

By Section 1, LOC contains the convex hull of (+-1,0), (0,+-1) and the arcs. In the first quadrant the arc runs from polar angle phi0 = arctan(0.173) to 90 deg - phi0, with phi0 < 0.1714 rad. The part of the disc that is missing is cut off by the chords from (1,0) to (cos phi0, sin phi0) and their mirror images. The distance of these chords from the origin is cos(phi0/2) > 0.9963. So the disc of radius 0.9963 is contained in LOC by this proof alone.

## 7. What is not proved

For s/c -> 0 the positive part of K near t = s spreads over about log(c/s) scales, at least in the numerical solutions. A fixed grid violates condition (3) once s/c is below the tangent of the width of its last cell, because P(90 deg) = s and Q(90 deg) = c. So more cells are needed as s/c decreases, and no finite set of certificates of this kind reaches s/c = 0. No violation is known there. The question for the thin remaining part min(|c|,|s|) < 0.173 max(|c|,|s|) near the unit circle stays open here.
