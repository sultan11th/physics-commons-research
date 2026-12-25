# Bipartite Bell locality of the two biased trine families

## 0. Setting and results

Alice has three binary qubit measurements. The positive effects are M_k = [(1+b_k) I + eta n_k.s]/2, k = 1, 2, 3. Here s is the vector of Pauli
matrices and n_1, n_2, n_3 are coplanar unit vectors at 120 degrees. The negative effects are I - M_k. The domain is eta >= 0, |b| + eta <= 1.

- Family 1: b_k = b.
- Family 2: b_k = (-1)^k b.

"Local" means that for every state shared with Bob (any dimension), and for every collection of POVMs of Bob (any number of settings and
outcomes), the correlations have a model with shared classical randomness. The regime of the question is: every pair of Alice's measurements is
jointly measurable and the triple is not.

**Theorem A.** If all pairs of a member of family 1 are jointly measurable, the member is local. So family 1 never gives a bipartite Bell violation in
the regime.

**Theorem B.** Family 2 has members in the regime that violate a bipartite Bell inequality with a two-qubit pure state and four binary measurements
of Bob. One member is b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3. The known inequality I^2_3422 of Collins and Gisin, written with local bound 0, reaches at least
[(2 - sqrt3)(2 sqrt6 + sqrt15) + 5 sqrt3 - 11]/6 > 0.00178. There are such members for every b in [0.43, 0.469], and they contain an open set of (b, eta).

So the answer to the question is yes, through family 2, and only through family 2.

The method for Theorem A (conditions on one distribution q over Alice's deterministic strategies) is that of arXiv:2612.17107. Section 1 gives a
self-contained derivation for three binary settings. The inequality in Theorem B is I^2_3422 from quant-ph/0306129, Appendix A (numbered Eq. 46 in the arXiv HTML text).

### Reduction to pure states and to qubit POVMs of Bob

A mixed state is a mixture of pure states, and mixtures of local correlations are local. So let the state be pure, with reduced state r on Alice's side,
written r = (I + v.s)/2 with |v| <= 1. Write the state in Schmidt form as sum_i sqrt(l_i) |i>|f_i> with i = 1, 2 and orthonormal f_1, f_2
(if Bob's space has dimension 1, enlarge it and extend his POVMs in any way). For a POVM (N_o) of Bob put (N'_o)_{ji} = <f_i|N_o|f_j>.
This is a POVM on C^2. For every effect M of Alice

  p(M, o) = sum_{ij} sqrt(l_i l_j) M_ij <f_i|N_o|f_j> = tr( r^{1/2} M r^{1/2} N'_o ).

Below we write X~ = r^{1/2} X r^{1/2} and drop the prime. For a Hermitian matrix Y let Y_+ be its positive part. Then tr Y_+ = max tr(Y N) over 0 <= N <= I.
We use twice:

(0.1) If G >= 0 and G >= X, then tr (X~)_+ <= tr(r G). Indeed tr(X~ N) <= tr(G~ N) <= tr G~ = tr(r G) for 0 <= N <= I.

## 1. Conditions that suffice for locality

Write a in {0,1}^3 for a deterministic strategy of Alice, a_k = 1 meaning the positive outcome. Put M_k^1 = M_k and M_k^0 = I - M_k.

**Lemma 1.** Let q be a probability distribution on {0,1}^3 with q(a_k = 1) = tr(r M_k) for each k. Suppose

- (P) q(a_i = x, a_j = y) >= tr( (M_i^x + M_j^y - I)~ )_+ for i < j and (x, y) in {(1,1), (1,0)},
- (L) q(a) >= tr( (M_1^{a_1} + M_2^{a_2} + M_3^{a_3} - 2I)~ )_+ for each a,
- (U) q(a) <= sum_k tr( (M_k^{a_k})~ N_k ) for each a and each POVM (N_1, N_2, N_3).

Then the correlations are local for all POVMs of Bob.

*Proof.* The model draws a from q, Alice answers a_k, and Bob answers o to his setting with a probability s(o|a). Bob's settings can be treated one by one, because
q is fixed. So fix one POVM (N_o). We need z(o,a) = q(a) s(o|a) >= 0 with sum_o z(o,a) = q(a), sum_a z(o,a) = tr(r N_o) and
sum_{a: a_k = 1} z(o,a) = tr(M_k~ N_o). By Farkas' lemma this fails only if there are affine functions f_o on R^3 and a function g on {0,1}^3 with
g(a) >= f_o(a) for all o, a, and

(1.1) sum_o tr( f_o(M)~ N_o ) > sum_a q(a) g(a).

Here, for f(x) = c_0 + sum_k c_k x_k, f(M) means c_0 I + sum_k c_k M_k. We show that (1.1) is impossible.

*Step 1, triangulations.* For a set S of four affinely independent vertices of the cube let g_S be the affine function that equals g on S. For a triangulation T of the
cube (without new vertices) let K_T be the closed cone of all g with g_S <= g on {0,1}^3 for every S in T. Every g lies in some K_T (Step 4).
Take such a T. Let f be affine with f <= g on {0,1}^3. On each simplex S of T we have f <= g_S, since this holds at its vertices. So f <= max_S g_S on the cube.
By the minimax theorem (cube and weight simplex are compact and convex, the function is bi-affine) there are weights w_S >= 0 with sum 1 and
h = sum_S w_S g_S - f >= 0 on the cube. An affine h that is nonnegative on the cube equals its minimum m >= 0 plus a sum of terms |c_k| x_k or |c_k| (1 - x_k).
So h(M) = m I + sum_k |c_k| M_k^{1 or 0} >= 0.

*Step 2.* Apply this to each f_o, with weights w^o_S. Then N'_S = sum_o w^o_S N_o is a POVM and

(1.2) sum_o tr( f_o(M)~ N_o ) <= sum_{S in T} tr( g_S(M)~ N'_S ).

*Step 3, rays.* Consider 22 functions on {0,1}^3:
the six functions max(0, x_i + x_j - 1) and max(0, x_i - x_j) with i < j, the eight indicators 1_a, and the eight functions -1_a. With the literals l_k = x_k if a_k = 1 and l_k = 1 - x_k if a_k = 0
we have 1_a = max(0, l_1 + l_2 + l_3 - 2) and -1_a = max(-l_1, -l_2, -l_3) on the vertices. The affine functions inside each maximum are called its pieces.
Claim (exact enumeration, CLAIM 1 of `verify.py`): modulo affine functions, every cone K_T that occurs in Step 4 is generated by some of these 22 functions, and for a generator g_i of K_T and S in T
the function (g_i)_S is one of the pieces of g_i.
So g = f + sum_i c_i g_i with f affine and c_i >= 0. Since g -> g_S is linear, the right side of (1.2) is

  tr( f(M)~ ) + sum_i c_i sum_S tr( (g_i)_S(M)~ N'_S ).

The first term equals sum_a q(a) f(a), because q has the right marginals. In the inner sum collect the S with the same piece. This gives the value of the pieces of g_i on a coarser POVM. For the
pair functions and for 1_a one piece is 0, and the value is at most the right side of (P) or (L), so at most sum_a q(a) g_i(a).
For -1_a the value is -sum_k tr( (M_k^{a_k})~ N''_k ) <= -q(a) by (U). Altogether the right side of (1.2) is at most sum_a q(a) g(a). This contradicts (1.1).

*Step 4, completeness.* Functions on {0,1}^3 modulo affine functions form R^4. Call g generic if g_S(a) differs from g(a) for every S and every vertex a outside S. For generic g
let T(g) be the set of all S with g_S < g outside S. For a point x of the cube, a basic optimal solution of the linear program "minimise sum_a m_a g(a) with m >= 0, sum m_a = 1, sum m_a a = x"
has a basis S with g_S <= g on the vertices, so S is in T(g) and contains x. Hence T(g) covers the cube, which is all that Step 1 uses, and g lies in the interior of K_{T(g)}.
The program starts from one generic g and computes K_{T(g)} exactly: its extreme rays and its three-dimensional facets. For each facet it finds a generic point just beyond it whose cone contains the whole facet, and it repeats
this until no new cone appears. The result is 74 cones and 304 crossings. The union U of these cones is all of R^4. To see this, let p be outside the closed set U and let c be an interior point of a found cone.
The faces of dimension at most 2 of the found cones, joined with p, lie in finitely many sets of dimension at most 3. So c can be chosen such that the segment from c to p avoids these faces (they do not contain p). The last point of the segment
in the component of U that starts at c lies on the boundary of a found cone, so in the relative interior of one of its facets. Near such a point the found cone and the found neighbour across the facet cover a full neighbourhood. This is a
contradiction. QED

Remark. Lemma 1 with these three kinds of conditions is Eqs. 34 to 36 of arXiv:2612.17107, obtained there by an enumeration with other software. We do not claim it as new.

## 2. The tangent lemma

**Lemma 2.** Let X = -(c I + a.s) with c real, a in R^3 and E = |a|^2 - c^2 >= 0. Let w be a unit vector with C = c + a.w > 0. Then for every r = (I + v.s)/2, |v| <= 1,

  tr (X~)_+ <= E (1 - v.w) / (2C).

*Proof.* Put P = c + a.v = -tr(r X) and D = det r = (1 - |v|^2)/4. Then tr X~ = -P and det X~ = -E D <= 0. So X~ has one eigenvalue >= 0 and one <= 0, and L = tr (X~)_+ is the largest root
of x^2 + P x - E D. This polynomial has roots of opposite sign or a root 0, so a number l >= 0 with l^2 + P l >= E D satisfies l >= L.
Take l = E(1 - v.w)/(2C) >= 0. Split v = y w + z and a = a_w w + a_0 with z and a_0 orthogonal to w. Put t = 1 - y. Then P = C - a_w t + a_0.z and 1 - |v|^2 = 2t - t^2 - |z|^2, and

  l(l + P) - E D = (E/4) [ E t^2/C^2 + 2t - 2 a_w t^2/C + 2t a_0.z/C - 2t + t^2 + |z|^2 ]
         = (E/4) [ |z + t a_0/C|^2 + (t^2/C^2)(E - 2 a_w C + C^2 - |a_0|^2) ].

The last bracket is E - 2 a_w c - 2 a_w^2 + c^2 + 2 c a_w + a_w^2 - |a_0|^2 = E + c^2 - |a|^2 = 0. So l(l+P) - ED = (E/4)|z + t a_0/C|^2 >= 0. QED

(The bound is the tangent plane at the pure state v = w, where the left side vanishes.)

## 3. Family 1

### 3.1 Which members have pairwise joint measurability

The sign of b is irrelevant: swapping all outcomes changes (b, n_k) to (-b, -n_k), and a rotation by 180 degrees in the plane restores n_k.

*Case |b| >= 1/3.* By symmetry let b >= 1/3. Then the sum of the three negative effects is [3(1-b)/2] I <= I (the n_k add up to 0). The POVM with these three effects and the rest I - sum
is a joint measurement of the whole triple. So the member is outside the regime. It is local, since the joint outcome can be used as the shared variable.

*Case |b| < 1/3.* Put eta_1(b) = sqrt(3 - 2b^2) - 1, the solution of

(3.1) (2 - eta)^2 = 4 b^2 + 3 eta^2.

**Lemma 3.** If a pair is jointly measurable then eta <= eta_1(b) (this is part of Eq. 36 of arXiv:2008.10100).
*Proof.* Let i, j be the pair, k the third index. Then n_i + n_j = -n_k, and d = n_i - n_j is orthogonal to n_k with |d| = sqrt3. Put m = -n_k.
Any joint POVM has G(1,1) = [(1 + z + 2b) I + (u + eta m).s]/4 for some real z and some u in R^3. The marginals then give G(0,0) = [(1 + z - 2b) I + (u - eta m).s]/4 and
G(1,0), G(0,1) = [(1 - z) I + (-u +- eta d).s]/4. With p = u.m, positivity of the first two gives 1 + z + 2b >= |p + eta| and 1 + z - 2b >= |p - eta|, so 1 + z >= eta + |p - 2b|.
Positivity of the last two gives (1 - z)^2 >= |u|^2 + 3 eta^2 >= p^2 + 3 eta^2 (average the squares) and 1 - z >= 0. So
2 - eta >= |p - 2b| + sqrt(p^2 + 3 eta^2) >= sqrt(4b^2 + 3 eta^2), because p -> sqrt(p^2 + 3 eta^2) is 1-Lipschitz. This is eta^2 + 2 eta + 2 b^2 - 2 <= 0, that is, eta <= eta_1(b). QED

*Reduction to the boundary.* For eta < eta_1 = eta_1(b), the effect with parameter eta is (eta/eta_1) times the effect with eta_1 plus (1 - eta/eta_1) times (1+b)/2 I. So Alice can produce the statistics by using the boundary member
or a coin with bias (1+b)/2, chosen at random. Mixtures of local correlations are local. So it suffices to prove Theorem A for eta = eta_1(b), |b| < 1/3.

From now on eta = eta_1(b). We use the following facts. Each is one line.

- (F1) 2/3 <= eta <= 1 - |b|, and so eta >= 2|b|. (sqrt(3 - 2b^2) >= 5/3 since b^2 <= 1/9. And (2-|b|)^2 - (3 - 2b^2) = (1-|b|)(1-3|b|) >= 0.)
- (F2) eta >= (1+|b|)/2. (4(3 - 2b^2) - (3+|b|)^2 = 3(1+|b|)(1-3|b|) >= 0.)
- (F3) 5 eta/4 <= 1 - |b|/2. (This is sqrt(3-2b^2) <= (9 - 2|b|)/5, and (9-2|b|)^2 - 25(3-2b^2) = 6(3|b|-1)^2 >= 0.)

### 3.2 The distribution q

For {i,j,k} = {1,2,3} put

  G_k = (eta + 2b)(I - n_k.s)/4,  H_k = (eta - 2b)(I + n_k.s)/4.

They are positive by (F1). They are the elements (1,1) and (0,0) of a joint POVM of the pair i, j. Indeed I - M_i - M_j + G_k = H_k, and

(3.2) M_i - G_k = (2 - eta)(I - w_ij.s)/4 with w_ij = [eta (n_j - n_i) - 2b n_k]/(2 - eta),

where we used 2 n_i + n_k = n_i - n_j. By (3.1) w_ij is a unit vector, so (3.2) is positive.

Let x_k = v.n_k, so x_1 + x_2 + x_3 = 0. Then tr(r G_k) = (eta+2b)(1-x_k)/4 and tr(r H_k) = (eta-2b)(1+x_k)/4. Put T = 3 eta/4 - 1/2, which is >= 0 by (F1). For a number t to be chosen let

- q(1,1,1) = t and q(0,0,0) = T - t,
- q(a) = tr(r G_k) - t if a_k = 0 and the other two entries are 1,
- q(a) = tr(r H_k) - (T - t) if a_k = 1 and the other two entries are 0.

The pair marginals are q(a_i = a_j = 1) = tr(r G_k), q(a_i = a_j = 0) = tr(r H_k), and

(3.3) q(a_i = 1, a_j = 0) = tr(r H_i) + tr(r G_j) - T = [2 - eta + eta(x_i - x_j) + 2b x_k]/4 = tr(r (M_i - G_k)).

So the total is 1 and q(a_i = 1) = tr(r M_i). By (0.1), applied to the four elements of the pair POVM (G(x,y) >= 0 and G(x,y) - (M_i^x + M_j^y - I) >= 0, which is the opposite element), condition (P) holds for every t.

### 3.3 The lower conditions

Put c = (1-b)/2 and c' = (1+b)/2. The operators in (L) are

- a = (1,1,1): (3b-1)/2 I <= 0. a = (0,0,0): -(1+3b)/2 I <= 0. The right side of (L) is 0.
- a_k = 0, others 1: X_k = M_i + M_j - M_k - I = -(c I + eta n_k.s). Put L_k = tr (X_k~)_+.
- a_k = 1, others 0: X'_k = M_k - M_i - M_j = -(c' I - eta n_k.s). Put L'_k = tr (X'_k~)_+.

Put A_k = tr(r G_k) - L_k and A'_k = tr(r H_k) - L'_k. Condition (L) and q >= 0 hold if 0 <= t <= T, t <= A_k and T - t <= A'_k for all k. We choose

  t = max(0, T - min_j A'_j).

This works if

- (a) A_k >= 0 and A'_k >= 0 for all k,
- (b) A_k + A'_j >= T for all k, j.

*Proof of (a).* G_k - X_k = [(eta + 2) I + (3 eta - 2b) n_k.s]/4 is positive because 3 eta - 2b >= 0 and eta + 2 >= 3 eta - 2b, that is, eta <= 1 + b. With G_k >= 0 and (0.1) we get L_k <= tr(r G_k). The statement for A'_k
follows by (b, n_k) -> (-b, -n_k).

*Constants.* Let e = eta^2 - c^2 and e' = eta^2 - c'^2. Both are >= 0 by (F2).

*Proof of (b) for j = k.* Lemma 2 with w = n_k gives C = c + eta and L_k <= (eta - c)(1 - x_k)/2. For X'_k take w = -n_k. Then C = c' + eta and L'_k <= (eta - c')(1 + x_k)/2. With c + c' = 1 and c - c' = -b,

  L_k + L'_k <= (2 eta - 1 - b x_k)/2.

And tr(r G_k) + tr(r H_k) = eta/2 - b x_k. So A_k + A'_k - T >= 1 - 5 eta/4 - b x_k/2 >= 1 - |b|/2 - 5 eta/4 >= 0 by (F3).

*Proof of (b) for j != k.* Let w = w_jk = [eta(n_k - n_j) - 2b n_i]/(2 - eta), a unit vector. By (3.3) with (i, j, k) replaced by (j, k, i),

  tr(r G_k) + tr(r H_j) - T = (2 - eta)(1 - v.w)/4.

We have n_k.w = (3 eta + 2b)/(4 - 2 eta) and -n_j.w = (3 eta - 2b)/(4 - 2 eta). Lemma 2 for X_k and for X'_j with this w has the constants

  C = c + eta (3 eta + 2b)/(4 - 2 eta),  C' = c' + eta (3 eta - 2b)/(4 - 2 eta),

both positive. It gives L_k + L'_j <= (1 - v.w)(e/C + e'/C')/2. So it suffices to prove

(3.4) e/C + e'/C' <= (2 - eta)/2.

*C >= 1 and C' >= 1.* Let h = 2 - eta. By (3.1), 3 eta^2 = h^2 - 4b^2 and h^2 = 6h - 6 - 2b^2. So

  2h(C' - 1) = (1+b)h + 3 eta^2 - 2b eta - 2h = h^2 - (1-3b)h - 4b - 4b^2 = (5+3b)h - 6 - 4b - 6b^2.

This is >= 0 if and only if sqrt(3 - 2b^2) = 3 - h <= (9 + 5b - 6b^2)/(5 + 3b). The right side is positive for |b| <= 1/3, and

  (9 + 5b - 6b^2)^2 - (3 - 2b^2)(5 + 3b)^2 = 6(1 - b^2)(1 - 9b^2) >= 0.

C is C' with b replaced by -b, so C >= 1 too.

*End of the proof of (3.4).* So e/C + e'/C' <= e + e' = 2 eta^2 - (1 + b^2)/2 <= 2 eta^2 - 1/2. Since eta <= sqrt3 - 1,

  2 eta^2 + eta/2 <= 2(4 - 2 sqrt3) + (sqrt3 - 1)/2 = (15 - 7 sqrt3)/2 < 3/2,

because 7 sqrt3 > 12. This is 2 eta^2 - 1/2 < 1 - eta/2, which gives (3.4).

### 3.4 The upper conditions

If K <= M_k^{a_k} for k = 1, 2, 3, then the right side of (U) is at least sum_k tr(K~ N_k) = tr(r K). So it suffices to find such a K with tr(r K) >= q(a).

- a = (1,1,1): K = [(1 + b - eta)/2] I. Then tr(r K) = (1 + b - eta)/2 >= T >= t by (F3). a = (0,0,0): K = [(1 - b - eta)/2] I, the same.
- a_k = 0, others 1: K = G_k. It is below M_i and M_j by (3.2). And I - M_k - G_k = [(2 - 4b - eta) I - (eta - 2b) n_k.s]/4 >= 0, because eta - 2b >= 0 and 2 - 4b - eta >= eta - 2b, that is, eta <= 1 - b.
  And tr(r G_k) >= tr(r G_k) - t = q(a).
- a_k = 1, others 0: K = H_k, by (b, n_k) -> (-b, -n_k).

All conditions of Lemma 1 hold. This proves Theorem A. QED

## 4. Family 2

### 4.1 Notation

Let b > 0. Put F_1 = E_1(+), F_2 = E_2(-), F_3 = E_3(+), and u_1 = n_1, u_2 = -n_2, u_3 = n_3. Then F_k = [(1 - b) I + eta u_k.s]/2 for all three k. The angle between u_1 and u_2, and between u_2 and u_3, is 60 degrees, the angle between u_1 and u_3 is 120 degrees,
and u_1 + u_2 + u_3 = 2 u_2. Let c_k be 1 if the effect F_k occurs ("click"), otherwise 0. Relabelling outcomes changes neither joint measurability nor locality.

### 4.2 The inequality

Let Bob have four binary measurements with outcomes N_1, N_2, N_3, N_4 in {0, 1}. Consider the expectation of

  B = N_1 (c_2 - c_1) + N_2 (c_3 - c_1) + N_3 (1 - c_1 - c_2 - c_3) - N_4 c_2 - (1 - N_4) c_3 - 1 + c_1.

Each product contains one setting of Alice and one of Bob at a time. So B is a Bell functional. Its local maximum is 0:
the maximum over N_1, ..., N_4 for fixed c is (c_2-c_1)_+ + (c_3-c_1)_+ + (1-c_1-c_2-c_3)_+ - min(c_2, c_3) - 1 + c_1. If c_1 = 1 this is -min(c_2, c_3) <= 0. If c_1 = 0 the values for (c_2, c_3) = (0,0), (1,0), (0,1), (1,1)
are 0, 0, 0, 0. `verify.py` checks that B equals I^2_3422 - 1 after a relabelling, where I^2_3422 is the second new inequality in Appendix A of quant-ph/0306129 (numbered Eq. 46 in the arXiv HTML text).

### 4.3 The quantum value

Take the pure state with r = (I + p u_2.s)/2, -1 < p < 1. Bob uses the projectors onto the positive parts of the four operators below. The value is

  V = tr((F_2-F_1)~)_+ + tr((F_3-F_1)~)_+ + tr((I-F_1-F_2-F_3)~)_+ + tr((F_3-F_2)~)_+ - tr(r F_3) - 1 + tr(r F_1),

because -N_4 c_2 - (1-N_4) c_3 = -c_3 + N_4 (c_3 - c_2). If det X <= 0 then tr(X~)_+ = [t_X + sqrt(t_X^2 - 4 det(r) det X)]/2 with t_X = tr(r X), and 4 det r = 1 - p^2. We have

- F_2 - F_1 = eta (u_2-u_1).s/2, t = eta p/4, det = -eta^2/4. The term is eta [p + sqrt(4 - 3p^2)]/8.
- F_3 - F_1: t = 0, det = -3 eta^2/4. The term is eta sqrt(3(1 - p^2))/4.
- F_3 - F_2: t = -eta p/4, det = -eta^2/4. The term is eta [-p + sqrt(4 - 3p^2)]/8.
- I - F_1 - F_2 - F_3 = tau I - eta u_2.s with tau = (3b-1)/2. t = tau - eta p, det = tau^2 - eta^2 (we need |tau| <= eta).
- tr(r F_1) = tr(r F_3).

So

(4.1) V(b, eta, p) = (eta/4)[sqrt(4 - 3p^2) + sqrt(3(1 - p^2))] + (1/2)[tau - eta p + sqrt((tau - eta p)^2 + (1-p^2)(eta^2 - tau^2))] - 1.

A positive V shows that the member is not local. Then the triple is not jointly measurable, since jointly measurable triples are local.

### 4.4 Joint measurability of the pairs

**Lemma 4 (sufficient conditions).** Let 0 <= b < 1 and 0 <= eta <= 1 - b. The following conditions are sufficient. We do not claim that they are necessary, and Theorem B does not need it.
(i) The pair F_1, F_3 is jointly measurable if eta <= 2b.
(ii) Each of the pairs F_1, F_2 and F_2, F_3 is jointly measurable if either sqrt3 eta <= 2b, or 2b <= sqrt3 eta < 2 and eta <= sqrt3 - sqrt(1 + 2b^2).
*Proof.* The F_k are positive since eta <= 1 - b. If F_i + F_j <= I, then F_i, F_j, I - F_i - F_j is a POVM and the pair is jointly measurable. F_1 + F_3 = (1-b) I + eta u_2.s/2 <= I if and only if eta <= 2b. F_1 + F_2 = (1-b) I + sqrt3 eta m.s/2 with the unit vector
m = (u_1 + u_2)/sqrt3, so F_1 + F_2 <= I if and only if sqrt3 eta <= 2b. In the other case put G = (sqrt3 eta - 2b)(I + m.s)/4 >= 0. Then I - F_1 - F_2 + G = (sqrt3 eta + 2b)(I - m.s)/4 >= 0, and
F_1 - G = [(2 - sqrt3 eta) I + (eta(u_1 - u_2) + 2b m).s]/4, F_2 - G = [(2 - sqrt3 eta) I + (eta(u_2 - u_1) + 2b m).s]/4. Since |u_1 - u_2| = 1 and u_1 - u_2 is orthogonal to m, both are positive if and only if
(2 - sqrt3 eta)^2 >= eta^2 + 4b^2. The difference is 2[(sqrt3 - eta)^2 - (1 + 2b^2)], which is >= 0 by assumption. The pair 2, 3 is the mirror image. QED

Let b_0 = 2 sqrt3 - 3 = 0.4641..., and let eta*(b) = sqrt3 - sqrt(1+2b^2) for b <= b_0 and eta*(b) = 1 - b for b >= b_0. (The first expression equals Eq. 42 of arXiv:2008.10100, since 2(2 + b^2 - sqrt(3(1+2b^2))) is its square.) At b_0 both give 4 - 2 sqrt3, and there sqrt3 eta = 2b.
For 0 <= b <= b_0 we have sqrt3 - sqrt(1+2b^2) <= 1 - b, since (1 + 2b^2) - (sqrt3 - 1 + b)^2 = (1 - b)(b_0 - b) >= 0. Also sqrt3 eta*(b) - 2b is decreasing and vanishes at b_0, so it is >= 0 for b <= b_0. For b >= b_0 we have
sqrt3 (1-b) <= 2b. So by Lemma 4 all pairs are jointly measurable at (b, eta*(b)) for every b in [0.43, 0.469], where b < eta* < 2b is checked in `verify.py`. They stay so for smaller eta at the same b, by the mixing argument of Section 3.1.

### 4.5 The member b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3

Here b + eta = 1, so each F_k is eta times a rank one projector. All pairs are jointly measurable by Lemma 4. Take p = -2/3. Then tau = 3 sqrt3 - 5, tau - eta p = (5 sqrt3 - 7)/3, eta^2 - tau^2 = 14 sqrt3 - 24. The square root in (4.1) is

  sqrt( (124 - 70 sqrt3)/9 + (5/9)(14 sqrt3 - 24) ) = sqrt(4/9) = 2/3.

With sqrt(4 - 4/3) = 2 sqrt6/3 and sqrt(3 * 5/9) = sqrt15/3,

  V = [(2 - sqrt3)(2 sqrt6 + sqrt15) + 5 sqrt3 - 11]/6 = 0.00178239...

V > 0 is equivalent, after multiplication by 2 + sqrt3, to 2 sqrt6 + sqrt15 > (11 - 5 sqrt3)(2 + sqrt3) = 7 + sqrt3. Squaring gives 39 + 12 sqrt10 > 52 + 14 sqrt3, that is, 12 sqrt10 - 14 sqrt3 > 13. Squaring again gives
2028 - 336 sqrt30 > 169, that is, 1859 > 336 sqrt30. This holds because 1859^2 = 3455881 > 3386880 = 30 * 336^2. So this member is in the regime and is not local.

`verify.py` repeats the test without (4.1). It takes the state proportional to 72|00> + 161|11> and rational projectors, forms the joint probabilities from 4 x 4 matrices over Q(sqrt3), and finds an exact value above 0.00178.

### 4.6 Rational members and the curve

The same exact test gives a positive value at (b, eta) = (9/20, 1093/2000), (23/50, 539/1000) and (58/125, 5359/10000), all with b + eta < 1, with exact joint POVMs of all pairs.

For b in [0.43, 0.469], eta = eta*(b) and p = -(21 + 97b)/100, `verify.py` shows V > 0 with integer interval arithmetic, rounded outward, on 12000 cells. The smallest lower bound is above 1.5e-4. V is continuous and pairs stay jointly measurable for smaller eta.
So for each such b an interval of eta below eta*(b) consists of violating members in the regime, and the violating members contain an open set. This completes the proof of Theorem B. QED

## 5. Remarks

1. *Numerical observation, not proved.* The largest value of V over p vanishes on the curve eta*(b) at b = 0.4276 and b = 0.4698 (rounded). These two numbers refer only to states with Bloch vector along n_2 and to the inequality I^2_3422 in the form of Section 4.2. For 18 values of b between 0.05 and 0.8, a scan with the full set of conditions over in-plane states finds
   negative slack just above the threshold given by max_p V = 0 and none below -1e-9 just below it, or at the pair boundary if max_p V <= 0 there. This suggests that family 2 is nonlocal in the regime exactly where max_p V > 0. The exact extent of the window is not part of the question and is left open.
2. *The third family of arXiv:2008.10100.* On the edge b + eta = 1 the effects F_k are eta times the projectors along n_1, -n_2, n_3. This is the diagonal alpha = beta of the third family (Eq. 34 there), up to the labels. That paper reports I3322 violations in another part of the third family.
   The triple of arXiv:1406.6976, Appendix B, Eq. 17, has the same three axes with weights (2/3, 2/5, 2/3) times a parameter. It lies on the line beta = 3 alpha/5 of the third family, and it violates I^2_3422 numerically for parameter values above 0.8999 (Table 2 there). So neighbours of the corner member on another line were known to violate the same
   inequality. The corner member itself was not treated. We make no claim about I3322 for family 2. That it shows no I3322 violation in the regime is a numerical statement of arXiv:2008.10100, not a theorem, and nothing here depends on it.
3. *Closest earlier results.* arXiv:1406.6976 shows numerically that other pairwise jointly measurable qubit triples violate I^2_3422, one of them where I3322 is not violated. arXiv:1705.10069 proves locality of the unbiased trine at eta = 0.67. arXiv:2612.17107 proves locality of three noisy Pauli measurements up to 1/sqrt2.
   Theorem A for b = 0 gives locality of the unbiased trine up to the pair boundary sqrt3 - 1 = 0.7320. The value 0.8694 for the trine in arXiv:2403.10564 concerns the case where both parties use the noisy trine, so it is a different quantity.
