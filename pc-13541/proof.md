# The proposed qutrit pair minimises the probabilistic robustness

## 0. Statement

For orthonormal bases with projectors A = {A_a}, B = {B_b} of C^3 let eta_p(A,B) be the largest eta in [0,1] such that there are probability vectors p, q and positive operators G_ab with

    sum_b G_ab = eta A_a + (1-eta) p_a I,    sum_a G_ab = eta B_b + (1-eta) q_b I.

Let P* be the pair made of the standard basis (e1,e2,e3) and the basis

    b1 = (1,1,0)/sqrt2,   b2 = (1/2,-1/2,-1/sqrt2),   b3 = (1/2,-1/2,1/sqrt2).

**Theorem.** For every pair of orthonormal bases of C^3, eta_p(A,B) >= eta*, where eta* = 0.681271432149559... = eta_p(P*) is the only root in (0,1) of

    52 x^4 + 43 x^3 - 41 x^2 - 7 x - 1 = 0.

Equality holds only for pairs that are obtained from P* by a common unitary or antiunitary map, relabelling of the outcomes of A and of B, and exchange of A and B.

So the answer to the question is yes, and the minimiser is unique up to the symmetries of the problem. The digits of eta* above are truncated, so eta* > 0.681271432149559. In the same way R* = 1/eta* - 1 = 0.46784372984... is truncated, and R* < 0.46784372985.

**Corollary.** eta_p(A',B') >= eta* for every pair of projective measurements on C^3, of any rank and with any number of outcomes.

*Proof.* Decompose each nonzero projector of A' into rank-one projectors. They are orthogonal and sum to I, so they form an orthonormal basis A, and A'_x = sum of A_a over a in S_x, where the sets S_x are a partition of {1,2,3} (S_x is empty if A'_x = 0). In the same way B'_y = sum of B_b over b in S'_y. Let eta, p, q, G be feasible for (A,B). Put p'_x = sum over S_x of p_a, q'_y = sum over S'_y of q_b, and G'_xy = sum over S_x times S'_y of G_ab. These are probability vectors and positive operators, and summing the conditions for (A,B) gives the conditions for (A',B') with the same eta. So eta_p(A',B') >= eta_p(A,B) >= eta*. []

The corollary covers the wording "projective measurements" of the conjecture in arXiv:1906.00448. The uniqueness statement is for pairs of bases only.

The proof is computer-assisted. Sections 1 to 6 reduce the theorem to finitely many inequalities. The program `verify.py` checks them, with the certificate `tree.txt`. Section 7 describes the arithmetic. No numerical optimiser has to be trusted: every positive operator that is used is of the form L L^dagger with an explicit integer matrix L, and its marginals are summed exactly.

Notation. ||.|| is the operator norm and ||.||_F the Frobenius norm, so ||.|| <= ||.||_F. ad_K X = KX - XK. K_ij = |i><j| - |j><i|. R_ij(t) = exp(t K_ij), so R_12(t) has entries (1,1) = (2,2) = cos t, (1,2) = sin t, (2,1) = -sin t. Gamma(t) = diag(1,1,e^{it}) and D(t) = diag(e^{it},1,1).

## 1. A sublinear reformulation

Let V be the real vector space of tuples T = (T_1,T_2,T_3 | T'_1,T'_2,T'_3) of Hermitian 3x3 matrices with sum_a T_a = sum_b T'_b. For T in V let

    R(T) = min { sum_a p_a : p, q in R^3, G_ab >= 0, sum_b G_ab = T_a + p_a I, sum_a G_ab = T'_b + q_b I }.

Summing all G_ab in two ways gives sum p = sum q for each feasible point.

**Lemma 1.** (i) R is finite on V, the minimum is attained, and R(cT) = cR(T) for c >= 0, R(T+S) <= R(T) + R(S). So R is convex and continuous. (ii) R is invariant under a common unitary conjugation or a common transposition (complex conjugation) of all six matrices, under permutations of the T_a, permutations of the T'_b, and exchange of the two triples. (iii) For a pair of bases, eta_p(A,B) = 1/(1+R(A,B)).

*Proof.* Finiteness from above follows from Lemma 2 below. From below, G_ab >= 0 gives 3 sum p >= - tr sum_a T_a. If sum p is bounded, then tr sum_ab G_ab is bounded, so all G_ab lie in a compact set, and p_a, q_b are continuous functions of them. The feasible set is closed, so the minimum is attained. Scaling and adding feasible points gives sublinearity. A finite sublinear function on a finite dimensional space is convex and continuous. (ii) The defining conditions are invariant. (iii) If eta > 0 is feasible with (p,q,G), then G/eta is feasible for R with p' = p(1-eta)/eta and sum p' = 1/eta - 1, so R <= 1/eta - 1. Conversely take an optimal point of R(A,B). For each a there is a unit vector v with A_a v = 0, and <v, (sum_b G_ab) v> = p_a >= 0. In the same way q_b >= 0. Put eta = 1/(1+R). If R > 0, then eta G with the probability vectors p/R and q/R is feasible for eta. If R = 0, then p = q = 0 and eta = 1 is feasible. []

The same dual pairing is used below. If X_a, Y_b are Hermitian with X_a + Y_b >= 0 and tr X_a = tr Y_b = 1/2, then for each feasible point

    0 <= sum_ab tr (X_a+Y_b) G_ab = sum_a tr X_a T_a + sum_b tr Y_b T'_b + (sum p + sum q)/2,            (1)

so R(T) >= - sum tr X_a T_a - sum tr Y_b T'_b.

**Lemma 2 (repair of an approximate parent).** Let T in V, let G_ab >= 0, and let p, q in R^3 with sum p = sum q. Put D_a = sum_b G_ab - T_a - p_a I, F_b = sum_a G_ab - T'_b - q_b I, S = sum_a D_a, and Z_ab = (D_a + F_b)/3 - S/9. Then R(T) <= sum p + sum_ab ||Z_ab||.

*Proof.* sum_a D_a = sum_ab G_ab - sum T_a - (sum p) I = sum_b F_b because T is in V and sum p = sum q. So sum_b Z_ab = D_a + S/3 - S/3 = D_a, and sum_a Z_ab = F_b. Let t_ab = ||Z_ab||. Then G_ab - Z_ab + t_ab I >= 0, and its marginals are T_a + (p_a + sum_b t_ab) I and T'_b + (q_b + sum_a t_ab) I. []

**Corollary 3.** If T in V has sum_a T_a = sum_b T'_b = 0, then R(T) <= sum_a ||T_a|| + sum_b ||T'_b||.

*Proof.* Use Lemma 2 with G = 0, p = q = 0. Then D_a = -T_a, F_b = -T'_b, S = 0, and ||Z_ab|| <= (||T_a|| + ||T'_b||)/3. []

Let R* = R(P*) from now on. The theorem says R(A,B) <= R* with equality only in the listed cases.

## 2. Reduction to a compact set of parameters

By a common unitary map we may take A_a = |a><a|. Then B_b = U|b><b|U^dagger with U unitary. Write R(U) for R(A,B). Let

    U(a,b,c,d) = R_23(c) Gamma(d) R_13(b) R_12(a).

**Lemma 4.** Every pair of bases is equivalent, under the symmetries in Lemma 1 (ii), to a pair with U = U(a,b,c,d), where

    0 <= c <= a <= pi/4,   arcsin(1/sqrt3) <= b <= pi/2,   0 <= d <= pi,   and |U_13| = sin b >= |U_ij| for all i,j.

*Proof.* Multiplying a row or a column of U by a phase does not change the pair up to equivalence: column phases do not change B, and row phases are a common unitary map that fixes A. Permutations of rows and columns are relabellings. So we may assume that |U_13| is the largest modulus. The first row is a unit vector, so |U_13| >= 1/sqrt3, and |U_13| = sin b with b in [arcsin(1/sqrt3), pi/2].

*Parametrisation.* The first row of U(a,b,c,d) is (cos b cos a, cos b sin a, sin b), and its third column is (sin b, e^{id} sin c cos b, e^{id} cos c cos b). Suppose cos b > 0. Choose a, c in [0,pi/2] with |U_12|/|U_11| = tan a and |U_23|/|U_33| = tan c. Use column phases to make the first row of U non-negative, then phases of rows 2 and 3 to make the third column non-negative. Rows 2 and 3 are orthogonal to the first row r. The vectors v1 = (-sin a, cos a, 0) and v2 = (-sin b cos a, -sin b sin a, cos b) are an orthonormal basis of the complement of r. So row 2 is x v1 + (sin c) v2 and row 3 is x' v1 + (cos c) v2. Unitarity of the 2x2 coefficient matrix gives x = e^{is} cos c, x' = - e^{is} sin c for a real s. The matrix diag(1,e^{-id},e^{-id}) U(a,b,c,d) has the same form with e^{is} = e^{-id}. So U agrees with U(a,b,c,-s) up to phases. If cos b = 0, then U is, up to phases, 1 in the position (1,3) and a unitary 2x2 block on rows 2,3 and columns 1,2. Up to phases such a block is a real rotation, so U is equivalent to U(a,pi/2,0,0) with a in [0,pi/2].

*Symmetries.* All of the following fix |U_13|, so they keep it the largest modulus.
1. Exchange of columns 1 and 2. Since R_12(a) times this exchange equals diag(1,-1,1) R_12(pi/2-a), and diag(1,-1,1) commutes with R_13 and Gamma, and R_23(c) diag(1,-1,1) = diag(1,-1,1) R_23(-c) = diag(1,-1,-1) R_23(c) diag(1,1,-1), the parameters change to (pi/2-a, b, c, d+pi) up to row phases. Here diag(1,1,-1) = Gamma(pi).
2. Exchange of rows 2 and 3. This exchange times R_23(c) equals R_23(pi/2-c) diag(1,-1,1). The sign matrix commutes with Gamma and R_13, and diag(1,-1,1) R_12(a) = diag(-1,1,1) R_12(a) diag(-1,-1,1). Entry by entry, R_13(b) diag(-1,1,1) = diag(-1,1,-1) R_13(b) diag(1,1,-1) = diag(-1,1,1) Gamma(pi) R_13(b) Gamma(pi). Here diag(-1,1,1) commutes with R_23 and Gamma, and the last Gamma(pi) commutes with R_12. So the parameters change to (a, b, pi/2-c, d+pi) up to row and column phases.
3. Complex conjugation gives (a,b,c,-d).
4. Exchange of A and B replaces U by U^dagger, and with conjugation by U^T. Let J be the reversal of the indices 1,2,3. Up to phases U = R_23(c) [Gamma(d) R_13(b) Gamma(-d)] R_12(a), because Gamma commutes with R_12. The bracket W is changed by the map W -> J W^T J into itself: the entry (1,3) stays, the entry (3,1) stays, and the entries (1,1), (3,3) are both cos b. Also J R_12(a)^T J = R_23(a) and J R_23(c)^T J = R_12(c). So J U^T J has the parameters (c,b,a,d).

With 1 and 2 we get a, c <= pi/4, with 4 we get c <= a. Then d can be taken modulo 2 pi, and 3 brings it to [0,pi]. []

Call the set in Lemma 4 the reduced domain.

## 3. The value at the pair (Claim 1)

Let f = (1,-1,0)/sqrt2. In this section matrices and vectors are written in the orthonormal basis (b1, f, e3). There

    e1 = (1,1,0)/sqrt2,  e2 = (1,-1,0)/sqrt2,  e3 = (0,0,1),  b1 = (1,0,0),  b2 = (0,1,-1)/sqrt2,  b3 = (0,1,1)/sqrt2.

Let y be the positive root of h(y) = 2y^4 + 4y^3 + 10y^2 - y - 1. It is unique because the coefficients have one sign change, and y = 0.340007... Let

    w = sqrt((1+y)^2+4),   x = y^2,   P = (1-y)(w-1-y)/4,
    m = 1/sqrt2,   n = y/sqrt2,   s = sqrt(P/2),   t = sqrt((1/2+P-x/2)/2).

**Primal point.** p = (P,P,x), q = (x,P,P), G_31 = x(|b1><b1| + |e3><e3|), and G_ab = |g_ab><g_ab| in all other cases, with

    g_11 = (m,n,0),  g_21 = (m,-n,0),  g_33 = (0,n,m),  g_32 = (0,n,-m),
    g_12 = (s,t,-s), g_13 = (s,t,s),   g_22 = (s,-t,s), g_23 = (s,-t,-s).

*Marginals.* P is a root of P^2 + P(1-x)/2 = (1-y)^2/4, since both sides equal after inserting (1-x) = (1-y)(1+y) and w^2 = (1+y)^2+4. So (2st)^2 = P(1/2+P-x/2) = (1-y)^2/4 and 2st = (1-y)/2. Row 1 is, on (b1,f), [[m^2+2s^2, mn+2st],[mn+2st, n^2+2t^2]] and 2s^2 on e3. Here m^2+2s^2 = 1/2+P, mn + 2st = y/2 + (1-y)/2 = 1/2, n^2+2t^2 = x/2+1/2+P-x/2 = 1/2+P, and 2s^2 = P. This is A_1 + P I. Row 2 follows with f -> -f. Row 3 is diag(x, 2n^2, x+2m^2) = diag(x,x,1+x) = A_3 + x I. The map W that exchanges b1 and e3 and fixes f exchanges the families: W g_11 = g_33, W g_21 = -g_32, W g_12 = -g_23, W g_13 = g_13, W g_22 = g_22, W G_31 W = G_31, and W e3 = b1, W e1 = b3, W e2 = -b2. So G is mapped to itself with rows and columns exchanged (1 <-> 3, 2 <-> 2, 3 <-> 1), and the column conditions follow from the row conditions. Hence

    R(P*) <= 2P + x = y^2 + (1-y)(w-1-y)/2.

**Dual point.** Let c2 = -st/(2(s^2+t^2)), c1 = -c2 n/m, c3 = -c2 s/t, c4 = -c2 t/s - c1, and

    X_1 = [[c1,c2,0],[c2,c3,0],[0,0,c4]],  X_2 = the same with -c2,  X_3 = |f><f|/2,
    Y_1 = |f><f|/2,  Y_3 = W X_1 W,  Y_2 = W X_2 W.

The traces are 1/2: c1+c3+c4 = -c2(s/t+t/s) = 1/2. The conditions (X_a+Y_b) G_ab = 0 are, by the symmetries, the following.
- (a,b) = (3,1): X_3+Y_1 = |f><f| kills b1 and e3.
- (1,1): c1 m + c2 n = 0 holds by the choice of c1. c2 m + (c3+1/2) n = 0 is the stationarity condition. With 1/2 = -c2(s/t+t/s) and c3 = -c2 s/t it reads m/n = 2s/t + t/s, that is 1/y = 2s/t + t/s.
- (1,2): X_1 + Y_2 = [[c1+c4, c2, 0],[c2, 2c3, -c2],[0,-c2,c1+c4]] kills (s,t,-s) because (c1+c4)s + c2 t = 0 and 2 c2 s + 2 c3 t = 0.

*Stationarity.* Multiply 1/y = 2s/t + t/s by 2st: it is equivalent to (1-y)/(2y) = 4s^2 + 2t^2 = 2P + 1/2 + P - x/2, that is 6Py = 1 - 2y + y^3. With P = (1-y)(w-1-y)/4 and 1 - 2y + y^3 = (1-y)(1-y-y^2) this is 3y(w-1-y) = 2 - 2y - 2y^2, that is 3yw = y^2 + y + 2. Both sides are positive, so it is equivalent to 9y^2((1+y)^2+4) = (y^2+y+2)^2, which is 4h(y) = 0. So stationarity holds.

*Positivity.* X_3+Y_1 is a projector. Each other X_a+Y_b is real symmetric with a nonzero kernel vector, and the program checks that the trace and the sum of the principal 2x2 minors are at least 1/10. So the other two eigenvalues are positive, and X_a+Y_b >= 0 has rank 2.

By (1), and since (X_a+Y_b)G_ab = 0 gives equality there, R(P*) = 2P + x = R*. 

**Closed form.** Insert w = (y^2+y+2)/(3y) into R* = y^2 + (1-y)(w-1-y)/2. This gives 6yR* = 6y^3 + (1-y)(y^2+y+2-3y-3y^2) = 8y^3 - 4y + 2, so

    R* = (4y^3 - 2y + 1)/(3y).

Eliminate y with h(y) = 0. The resultant of h(y) and 6yR - (8y^3-4y+2) with respect to y is -5184 (R^4 + 11R^3 + 68R^2 + 64R - 46). So R*^4 + 11R*^3 + 68R*^2 + 64R* - 46 = 0. With R* = 1/eta* - 1 and multiplication by -eta*^4 this becomes 52 eta*^4 + 43 eta*^3 - 41 eta*^2 - 7 eta* - 1 = 0. This quartic has one sign change, so it has one positive root. It is -1 at 0 and 46 at 1, so the root is in (0,1). The program also checks both equations numerically to 10^-24. []

**Symmetries of the optimum.** Let T be the reflection that maps f to -f and fixes b1, e3, and let D' map e3 to -e3 and fix b1, f. T exchanges e1 and e2, fixes e3 up to sign, and exchanges b2 and b3 up to sign. D' fixes each e_a up to sign and exchanges b2 and b3 up to sign. By the formulas above T Y_2 T = Y_3 and D' Y_2 D' = Y_3, and T, D' commute with Y_1.

**Lemma 5a.** sum_b [B_b, Y_b] = 0.

*Proof.* The matrix N = sum_b [B_b,Y_b] is real and antisymmetric, and T N T = N, D' N D' = N. In the basis (b1,f,e3) the entries (b1,f) and (f,e3) change sign under T and the entry (b1,e3) changes sign under D'. So all are zero. []

## 4. The cover (Claim 3)

Angles are measured in exact dyadic rationals. The root box is [0,a1] x [b0,b1] x [0,c1] x [0,d1] with a1, c1 > pi/4, b1 > pi/2, d1 > pi and sin^2 b0 < 1/3 (all checked). It contains the reduced domain. The file `tree.txt` describes a binary tree. Line k lists the boxes of depth k from left to right with one digit each. A digit 0, 1, 2, 3 means that the box is halved in the direction a, b, c, d. A digit 4, 5, 6 ends the branch:

- 6: the box lies in N = { |a - pi/4| <= rho, |b - pi/4| <= rho, 0 <= c <= rho }, with rho = 0.06 and any d.
- 5: the box has no point that has to be treated. This is certified by one of the following.
  - The largest a in the box is at most the smallest c. Lemma 7 below shows that the reduced domain is still covered when these boxes are removed.
  - sin b_max < cos b_max cos a_max or sin b_max < cos b_max cos c_max. Then |U_13| < |U_11| or |U_13| < |U_33| in the whole box.
  - |U_ij| at the centre is larger than sin b_max + (sum of the half widths) for some i,j. Each partial derivative of U has operator norm at most 1, since the generators K_ij and diag(0,0,i) have norm 1. So |U_13| < |U_ij| in the whole box.
- 4: a leaf. It is treated in Section 5.

**Lemma 7.** Every point of the reduced domain lies in a box of type 4 or 6.

*Proof.* Let v = (a,b,c,d) be a point of the reduced domain. Define a path from the root to an end of the tree as follows. At a cut in the direction a at the value u, go to the upper half if a >= u and to the lower half if a < u. At a cut in the direction c at the value u, go to the upper half if c > u and to the lower half if c <= u. At a cut in b or d go to any half that contains the point. All boxes are closed, so v lies in each box of the path. Write [a_min,a_max] and [c_min,c_max] for the sides of the current box. Two statements hold on the whole path.
(i) a < a_max. At the root a <= pi/4 < a1 = a_max. A step to an upper half keeps a_max. A step to a lower half gives a_max = u, and it is taken only if a < u.
(ii) c_min < c or c_min = 0. At the root c_min = 0. A step to a lower half keeps c_min. A step to an upper half gives c_min = u, and it is taken only if c > u.
Suppose the last box has a_max <= c_min. If c_min = 0, then (i) gives 0 <= a < a_max <= 0, which is impossible. If c_min > 0, then (i) and (ii) give a < a_max <= c_min < c, which contradicts c <= a. So the last box was not removed by the first rule. It was not removed by the second or third rule either, because v lies in it and |U_13| >= |U_ij| at v for all i,j. So it has type 4 or 6. []

The cuts and sides are exact dyadic integers in the program, so the comparison a_max <= c_min has no rounding. Claim 5 also tests the lemma on 4000 points of the reduced domain that lie on cuts of the tree, 2499 of them with a = c.

The program rebuilds all boxes from the root, so the boxes at the ends of an accepted tree cover the root box. There are 8694 leaves, 888 boxes of type 5 and 232 boxes of type 6.

## 5. The bound on a leaf (Claim 4)

**A frame that splits the rotation.** Let g in [0,1] and

    V_A = R_23(c) Gamma(g d) R_13(b/2),      V_B = R_13(b/2) D((1-g)d) R_12(a).

**Lemma 5b.** V_A V_B = D((1-g)d) U(a,b,c,d) Gamma(-(1-g)d).

*Proof.* Put r = (1-g)d. Compare entries: D(-r) R_13(b) D(r) and Gamma(r) R_13(b) Gamma(-r) both have (1,3) entry e^{-ir} sin b, (3,1) entry -e^{ir} sin b and the same diagonal. So V_A V_B = R_23(c) Gamma(gd) D(r) Gamma(r) R_13(b) Gamma(-r) R_12(a). D(r) commutes with R_23 and Gamma, and Gamma(-r) commutes with R_12. []

Define the tuple F(a,b,c,d) = (V_A^dagger |i><i| V_A)_i | (V_B |j><j| V_B^dagger)_j. Conjugation by V_A and Lemma 5b give R(F(a,b,c,d)) = R(U(a,b,c,d)), for each g. The program takes g = k/64 with an integer k that depends on the box.

**Interpolation.** Let the box have centre z and half widths w_1,...,w_4 (directions a, b, c, d). For a C^2 function u on [-w,w], linear interpolation I u of the end values satisfies u(t) - Iu(t) = int k(t,s) (-u''(s)) ds with k >= 0 and int k(t,s) ds = (w^2-t^2)/2. Let I_i be the interpolation in direction i. From

    1 - I_1 I_2 I_3 I_4 = (1-I_1) + I_1(1-I_2) + I_1 I_2 (1-I_3) + I_1 I_2 I_3 (1-I_4)

we get for each point v of the box

    F(v) = sum_k lambda_k F(v_k) + sum_i m_i Cbar_i,    0 <= m_i <= w_i^2/2,                               (2)

where v_k are the 16 vertices, lambda_k >= 0 with sum 1, and Cbar_i is an average (with a probability measure) of C_i(u) = - d_i^2 F(u) over points u of the box. All tuples C_i have both sums equal to 0, because both sums of F are I. By sublinearity and continuity of R

    R(F(v)) <= max_k R(F(v_k)) + R( sum_i m_i C_i(z) ) + R( sum_i m_i (Cbar_i - C_i(z)) ).                 (3)

**Second term.** m -> R(sum m_i C_i(z)) is convex, so on the box 0 <= m_i <= M_i (with M_i >= w_i^2/2) it is at most its maximum over the 16 corners. The corner 0 gives 0. At each other corner the program uses one of two bounds. The first is a parent found numerically and repaired with Lemma 2. The second is the additive bound sum_i M_i r_i over the directions that are present, with r_1 = 4, r_2 = 3, r_3 = 4, r_4 = g^2 sin2c + (1-g)^2 sin2a (suprema over the box).

**Lemma 5.** R(C_i(u)) <= r_i.

*Proof.* By Corollary 3 it is enough to add operator norms. For projectors Q, ||ad_K Q|| <= sigma(K) ||Q - I/2|| = sigma(K)/2, where sigma(K) is the diameter of the spectrum of -iK, because [K,X] = [K-k,X] for scalars k. The same argument gives ||ad_K X|| <= sigma(K) ||X||. sigma(K_ij) = 2 and sigma(diag(0,0,i)) = 1.
Direction c: only the A part depends on c, and there only the elements 2 and 3. These are projectors in the plane of the axes 2, 3 whose dependence on c is a rotation of the Bloch vector by the angle 2c. The second derivative has norm 4/2 = 2. The sum is 4. Direction a is the same for the elements 1 and 2 of the B part.
Direction b: each part is conjugated by R_13(b/2)^{+-1}. The second derivative of each of the six projectors has norm at most (1/4) 2^2 (1/2) = 1/2. The sum is at most 3.
Direction d: in the A part, d acts by the phase g d on the entry (2,3) of the elements 2 and 3 (before the conjugation by R_13), and this entry has modulus sin(2c)/2. The second derivative has norm g^2 sin(2c)/2. The B part is the same with 1-g and a. []

**Third term.** For u in the box, C_i(u) - C_i(z) is an integral of first derivatives along a segment, so the norm of each of its elements is at most sum_j w_j sup ||d_j C_i||. The sup norms are bounded as in Lemma 5.

**Lemma 6.** Put S_c = sup sin 2c, S_a = sup sin 2a over the box. The elements 2, 3 of the A part satisfy

| | d_c | d_b | d_d |
|---|---|---|---|
| C_c | 4 | 2 | 2 g S_c |
| C_b | 1 | 1/2 | g S_c/2 |
| C_d | g^2 | g^2 S_c/2 | g^3 S_c/2 |

The element 1 of the A part depends on b only, with ||d_b C_b|| <= 1/2. The B part satisfies the same bounds with (c, g) replaced by (a, 1-g), where the special element is the element 3.

*Proof.* Write an element 2 or 3 as Q = R_13(b/2)^T M R_13(b/2), with M = I_{23}/2 +- (cos 2c Z + sin 2c X_phi)/2, where I_{23}, Z, X_phi are the identity, the diagonal Pauli matrix and the off-diagonal Pauli matrix with phase phi = g d on the axes 2, 3. Then ||d_c M|| = 1, ||d_c^2 M|| = 2, ||d_c^3 M|| = 4, ||d_d d_c^2 M|| = 2 g |sin 2c|, ||d_d M|| = g |sin 2c|/2, ||d_d^2 M|| = g^2 |sin 2c|/2, ||d_d^3 M|| = g^3 |sin 2c|/2, ||d_c d_d^2 M|| = g^2 |cos 2c| <= g^2. Each derivative in b multiplies the bound by sigma(K_13)/2 = 1, and for M itself the first factor uses ||M - I/2|| = 1/2 (M is a projector). So ||d_b^3 Q|| <= 1/2, and ||d_b^2 (.)|| of a derivative of M is at most the norm of that derivative. This gives all entries. The element 1 of the A part is |1><1| before the conjugation. For the B part the elements 1, 2 lie in the plane of the axes 1, 2, D((1-g)d) acts by a phase on the entry (1,2), and the element 3 is |3><3| before the conjugation. []

By Corollary 3 the third term of (3) is at most the sum over the six elements and the three or fewer directions i of (w_i^2/2) sum_j w_j (table entry). This is the function `deviation`.

**First term.** For each vertex the program finds a matrix L numerically, rounds it to integers, and applies Lemma 2 to G = L L^dagger.

**Claim 4.** For each of the 8694 leaves the sum of the three bounds is smaller than R*. So R(U) < R* on all leaves.

*On the size of the margins.* The margins are small by construction. The tree was made by cutting each box only until its bound fell below R* by 2*10^-6, so many leaves end close to the threshold. The checker solves the corner programs roughly at first and more accurately only for leaves that are not settled, and it stops as soon as the margin of a leaf exceeds 10^-7. So its margins reflect this stopping rule. With accurately solved corner programs the same certified bounds have a smallest margin of 8.8*10^-6 (`runs/leaf_margins.txt`). A small margin does not weaken the proof: the parents are exact integer matrices, and the floating point part of the bound is a sum of non-negative terms with relative error far below the inflation factor 1 + 10^-9.

## 6. The neighbourhood of the pair (Claim 2)

**Local coordinates.** Since Gamma(-d) R_23(c) Gamma(d) = exp(c(e^{id}|2><3| - e^{-id}|3><2|)), and Gamma(d) commutes with R_12 and can be moved into phases,

    U(a,b,c,d) = Gamma(d) exp(z1 K_23 + z2 K') R_13(b) R_12(a),     z1 + i z2 = c e^{id},  K' = i(|2><3|+|3><2|).

The left factor is a row phase. Write a = pi/4 + alpha, b = pi/4 + beta, h = (alpha,beta,z1,z2). Then R_13(b)R_12(a) = exp(beta K_13) exp(alpha R_13(pi/4) K_12 R_13(pi/4)^T) U_0 with U_0 = R_13(pi/4)R_12(pi/4). The matrix U_0 has the rows (1/2,1/2,1/sqrt2), (-1/sqrt2,1/sqrt2,0), (-1/2,-1/2,1/sqrt2). With the relabelling of the axes 1,2,3 as e1, e3, e2 and of the columns 1,2,3 as b2, b3, b1, this is the pair P*. In the basis (b1,f,e3) the generators for alpha, beta, z1, z2 become

    K_alpha = |f><e3| - |e3><f|,   K_beta = |f><b1| - |b1><f|,
    K_z1 = |e3><e2| - |e2><e3|,    K_z2 = i(|e3><e2| + |e2><e3|),    e2 = (b1-f)/sqrt2.

(For K_beta: |e1><e2| - |e2><e1| = |f><b1| - |b1><f|. For K_alpha: R_13(pi/4) maps axis 1 to (e1-e2)/sqrt2 = f.) So on N the pair is equivalent to (A, B(h)) with

    B_b(h) = exp(ad(z1 K_z1 + z2 K_z2)) exp(beta ad K_beta) exp(alpha ad K_alpha) B_b,    |h_i| <= rho,

and h = 0 if and only if the pair is P* in these coordinates.

**A polynomial family of parents.** Let L_ab(h) = L_0 + sum_{1<=|k|<=4} L_k h^k with 3x3 matrices, where L_0 L_0^dagger = G_ab is the exact parent of Section 3 (L_0 has the column g_ab, and the two columns y b1, y e3 for (a,b) = (3,1)). Then G_ab(h) = L_ab(h) L_ab(h)^dagger >= 0 for all h. Let B^(8)(h) be the Taylor polynomial of B(h) of degree 8. All its coefficients of degree >= 1 are commutators or sums of them, so they are traceless, and their sum over b is zero. Define p_a(h), q_b(h) as the polynomials that make D_a(h) = sum_b G_ab(h) - A_a - p_a(h) I and F_b(h) = sum_a G_ab(h) - B^(8)_b(h) - q_b(h) I traceless. Then sum p(h) = sum q(h) = (tr sum G_ab(h) - 3)/3 =: Pi(h). Define Z_ab(h) by Lemma 2, with coefficients Z_ab,k.

*Taylor remainder.* Along the ray r -> B(rh) each derivative is generated by ad maps, and with s(h) = 2(|alpha|+|beta|+|z1|+|z2|) the derivative of order 9 has norm at most s(h)^9/2, by the bound for ad_K in Lemma 5 and ||B_b - I/2|| = 1/2. Here the products of exponentials are treated by the multinomial formula, and the spectral diameter of -i(z1 K_z1 + z2 K_z2) is 2|z1+i z2| <= 2(|z1|+|z2|). So ||B_b(h) - B^(8)_b(h)|| <= s(h)^9/(2 * 9!). The remainders sum to zero over b. By Lemma 2, Corollary 3 and sublinearity

    R(A,B(h)) <= Pi(h) + sum_ab ||Z_ab(h)|| + 3 s(h)^9/(2 * 9!).                                            (4)

*Exact vanishing of the low orders.* The order 0 part of Z is zero and Pi(0) = R* by Section 3. The matrices L_k with |k| >= 2 are fixed dyadic numbers. For |k| = 1 the program has dyadic matrices L~_k.

**Lemma 8.** There are matrices E_k (|k| = 1) with ||E_ab,k||_F <= 1.5*10^-12 such that for L_k = L~_k + E_k the first order part of Z is exactly zero.

*Proof.* Fix k with |k| = 1. Let r be the first order residual (six traceless Hermitian matrices with equal sums over a and over b). We look for E_ab = (X_a + Y_b) L_0,ab with (X,Y) in the 40-dimensional space Q of six traceless Hermitian matrices with sum X_a = sum Y_b. Let Phi(X,Y) be the six traceless parts of the row sums and column sums of E_ab L_0,ab^dagger + L_0,ab E_ab^dagger. Both triples of sums add up to the same matrix, so Phi maps Q to Q. The equation to solve is Phi(X,Y) = -r. Since X_a and Y_b are traceless, the trace parts do not contribute to the inner product, and

    <(X,Y), Phi(X,Y)> = sum_ab tr (X_a+Y_b)(E_ab L_0,ab^dagger + L_0,ab E_ab^dagger) = 2 sum_ab ||(X_a+Y_b) L_0,ab||_F^2.          (5)

Here (X_a+Y_b) L_0,ab L_0,ab^dagger (X_a+Y_b) appears twice, once from each term. Phi is symmetric, because its matrix comes from the symmetric form belonging to (5). The program certifies that (5) is at least lambda ||(X,Y)||^2 on Q with lambda > 0.01. So Phi is positive definite and invertible on Q, and the solution (X,Y) = -Phi^{-1} r exists. By (5), 2 sum_ab ||E_ab||_F^2 = <r, Phi^{-1} r> <= ||r||^2/lambda. The program finds sum_ab ||Z_ab,k|| < 10^-13 for |k| = 1. Since D_a = sum_b Z_ab and F_b = sum_a Z_ab, sum_a ||D_a|| <= 10^-13 and sum_b ||F_b|| <= 10^-13, so ||r|| <= 2*10^-13. With lambda > 0.01 this gives ||E_ab||_F <= 2*10^-13/sqrt(0.02) < 1.5*10^-12. []

The proof of the theorem needs only the existence of E_k and its size. As a test, claim 5 solves the equation Phi = -r in 100-bit arithmetic by iterative refinement and finds that the residual drops to the rounding level.

*Effect of E on the higher coefficients.* All coefficients satisfy ||L_k||_F < 10. We follow the change through the definitions, in Frobenius norm.
1. G_ab,k with |k| = d >= 2 is the sum of L_i L_j^dagger over i + j = k. E enters through the at most 4 indices i with |i| = 1, and through the at most 4 indices j with |j| = 1. Each such product changes by at most 1.5*10^-12 * 10. Products of two E occur only for d = 2, at most 4 of them, each below 10^-23. So the change of G_ab,k is below delta = 1.3*10^-10.
2. The change of D_a,k is the traceless part of a sum of 3 changes, so it is at most 3 delta. The same holds for F_b,k. The change of S_k is the traceless part of a sum of 9 changes, so it is at most 9 delta.
3. Z_ab,k = (D_a,k + F_b,k)/3 - S_k/9 changes by at most (3 delta + 3 delta)/3 + 9 delta/9 = 3 delta.
4. The sum over the 9 pairs (a,b) of ||Z_ab,k|| changes by at most 27 delta = 3.51*10^-9 < 4*10^-9.
5. Pi_k = (1/3) tr sum_ab G_ab,k changes by at most (1/3) sqrt3 * 9 delta < 6.8*10^-10 < 10^-9, because |tr X| <= sqrt3 ||X||_F.

The sum of the changes in 4 and 5 is below 5*10^-9. The program adds 10^-8 to each coefficient bound of degree >= 2.

*The first order part of Pi is zero.* Apply (1) to T = (A, B(h)) and G_ab(h), up to first order in h, where the marginal conditions hold exactly:

    sum_ab tr (X_a+Y_b) G_ab(h) = Pi(h) - R* + sum_b tr Y_b (B_b(h) - B_b) + O(|h|^2).

The left side is O(|h|^2), because (X_a+Y_b)L_0,ab = 0. The first order part of B_b(h) is [K,B_b] with K = alpha K_alpha + beta K_beta + z1 K_z1 + z2 K_z2, and sum_b tr Y_b [K,B_b] = tr K sum_b [B_b,Y_b] = 0 by Lemma 5a.

*Conclusion.* So (4) reads R(A,B(h)) - R* <= h^T P_2 h + sum_{|k|>=2} c_k |h^k| + 3 s(h)^9/(2*9!), where P_2 is the computed quadratic part of Pi and c_k bounds sum_ab ||Z_ab,k|| plus, for |k| >= 3, |Pi_k|. Each c_k includes the added 10^-8, which for |k| = 2 also covers the change of P_2. For a multi-index k of degree d and |h_i| <= rho

    |h^k| <= sum_{i,j} [k_i(k_j - delta_ij)/(d(d-1))] rho^{d-2} |h_i||h_j|,

because the weights add up to 1 and rho^{d-2}|h_i||h_j| >= |h^k| when the weight is not zero. In the same way s(h)^9 <= (8 rho)^7 * 4 (sum |h_i|)^2. So the right side is at most -|h|^T (A_2 - M)|h|, where |h| is the vector of the |h_i|, M is an explicit non-negative matrix, and A_2 is -P_2 with its off-diagonal entries replaced by minus their absolute values. The program certifies that the smallest eigenvalue of A_2 - M is larger than 0.003 for rho = 0.06.

**Claim 2.** R(U) < R* on N except at a = b = pi/4, c = 0, where the pair is P*.

**End of the proof.** By Lemma 4 each pair is equivalent to a point of the reduced domain. This point lies in a leaf or in N, so R <= R*, with equality only at P*. Lemma 1 (iii) translates this to eta_p. []

## 7. Arithmetic of the checker

- Angles are integers in units of 2^-60. sin and cos are computed by integer Taylor sums in units of 2^-100, with total error below 2^-87 (truncation below 3.3^48/48!, fewer than 144 roundings of at most one unit, amplification at most e^3.3). All later products of these numbers have at most about ten factors of modulus at most 1, so the error stays below 2^-80. Targets are rounded to units of 2^-52, and the sum conditions of V are then restored exactly by defining one element of each triple from the others. The error of each entry is below 2^-50. Its effect in Lemma 2 is below 10^-12, which is added.
- G = L L^dagger with L an integer matrix in units of 2^-26 and entries below 2^28. All entries of G and all marginal sums are exact 64-bit integers, and the program checks the size limits. p and q are integers with equal sums. The Z_ab are exact integers. Their Frobenius norms are computed in double precision and multiplied by 1 + 10^-9. This is far above the relative rounding error of a sum of non-negative terms of this length.
- The bounds of Lemma 5 and Lemma 6 are sums and products of non-negative numbers. They are computed in double precision with the same inflation factor.
- A leaf is accepted only if its bound is below R* by more than 10^-7. R* is computed with 100 bits, and the threshold in the comparison is a value rounded down.
- Section 6: the Taylor coefficients of B, the matrix L_0 and all coefficients of G, Pi and Z are computed in integers in units of 2^-100. Conversions to double precision happen at the end, and the 10^-8 added to each coefficient covers them.
- A lower bound for an eigenvalue of a matrix A is certified by a numerical factor C: A - lambda I = C C^T + E gives lambda_min(A) >= lambda - ||E||_F.
- The numerical solver that proposes L is not trusted. A bad proposal can only make a bound larger.

## 8. Relation to earlier work

The pair, the value 0.6813 and the conjecture are from Designolle, Farkas and Kaniewski (arXiv:1906.00448, Eq. (79) and Sec. IV.3.2: "We conjecture that in dimension d=3 the pair defined in Eq. (79) is among the most incompatible pairs of projective measurements under eta^p"). They found the pair by numerical search. The best proved lower bound for d = 3 found in their paper is (1+sqrt17)/8 = 0.6404 (Eq. (28), stated for eta_d, and eta_d <= eta_p). The same quantity was introduced earlier under the name joint measurability degree in arXiv:1312.3499. Theorem 1 there gives the lower bound (2+d)/(2(1+d)) for all pairs of observables, which is 5/8 for d = 3, and the text says that "the smallest possible joint measurability degree in a fixed dimension remains an open question". The present theorem answers this for projective measurements in d = 3, not for general observables. The closest earlier theorem is the proof of the analogous statement for the measure eta_jm, in all dimensions d >= 3, in github.com/mxym/math, pull request 111. There unbiased bases are optimal. It says that the probabilistic case is not a consequence. New here are the proof for eta_p in d = 3, the exact value, and the uniqueness of the minimiser among pairs of bases.
