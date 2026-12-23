# Isotropic boxes cannot be distilled in the quantum range, for any number of copies

## 1. Statement

Inputs and outputs are bits, written as signs when convenient. The isotropic box is P_v(a,b|x,y) = (1 + v (-1)^(a+b+xy))/4. The CHSH score of a box q is S(q) = E_00 + E_01 + E_10 - E_11, where E_xy is the expectation of the product of the two output signs. So S(P_v) = 4v.

A wiring of n boxes lets each party use its n box ends in an order, and with inputs, that may depend on its own input and its own earlier outputs. No communication is allowed. Shared and local randomness are allowed, and an output is required on every run.

**Theorem.** Let 1/2 <= v <= 1/sqrt2 and let n be any finite number. Every two-input, two-output box obtained from n copies of P_v by a wiring with shared randomness has S <= 4v.

One copy attains 4v, so the bound is exact. With Theorem 10 of Beigi and Gohari (arXiv:1409.3665), which covers 1/sqrt2 <= v < 1 (and v = 1 is trivial), the bound S <= 4v holds for all v in [1/2,1]. The answer to the problem is no.

The proof has an analytic part (Sections 2 to 5) and three finite checks done by `verify.py` with interval arithmetic (Sections 5 to 7). The checks evaluate listed test functions. They do not search.

**Reduction.** S is linear in the box. A box made with randomness is a mixture of boxes made by deterministic wirings, so it is enough to bound deterministic wirings. We may assume each party uses each of its n box ends exactly once, by appending unused boxes with input 0 and ignoring the outputs.

## 2. Two inequalities for one box

Norms are ||f||_r = (E f^r)^(1/r) for nonnegative f and r > 0. Let (a,b) be uniform signs with E[ab] = v.

- (F) If p,q > 1 and (p-1)(q-1) >= v^2, then E[f(a)g(b)] <= ||f||_p ||g||_q for all f,g >= 0. This is the Bonami-Beckner inequality in two-function form.
- (R) If 0 < p,q < 1 and (1-p)(1-q) >= v^2, then E[f(a)g(b)] >= ||f||_p ||g||_q for all f,g >= 0. This is Borell's reverse inequality in two-function form. Both (F) and (R) are stated in this form, for this pair of bits, in Theorem 8.3.3 of the survey arXiv:2211.01788, with the parameter regions (8.87) and (8.88).

*Link to the one-function form of (R).* Equation (1.2) of arXiv:1108.1210 states Borell's result as ||T g||_Q >= ||g||_q for g > 0, Q < q < 1 and v^2 <= (1-q)/(1-Q), where T is the noise operator with correlation v. We need it with the negative exponent Q = p/(p-1). This case is included: the range there is every Q < q < 1, and the text after (1.2) says that p and q "may be negative", with g positive. Here 1-Q = 1/(1-p), so the condition is v^2 <= (1-p)(1-q). The reverse Hoelder inequality E[f Tg] >= ||f||_p ||Tg||_Q for positive functions then gives (R) for f,g > 0. Nonnegative f,g follow by continuity, since p,q > 0.

Flipping the sign of b gives the same statements for correlation -v. So (F) and (R) hold for the output pair of P_v at each of its four input pairs.

**Entropic forms.** Statements of this type are known and are not claimed as new. For finite alphabets they are Theorem 10.2.2 of arXiv:2211.01788, which credits Kamath for the reverse case with positive parameters and Beigi and Nair for the whole reverse region. The equivalence of (R) and (R') is also (119) and (120) of arXiv:1702.06260. Short proofs are included for completeness. The new step is in Section 3: Lemma 1 and Lemma 3 carry the reverse inequality through adaptive wirings with different local orders. D is relative entropy. Let P be one of the four output laws of P_v with v < 1, which has full support, and let u be the uniform law on a bit.

- (F') For every law r on pairs, D(r||P) >= D(r_A||u)/p + D(r_B||u)/q. Proof. Put f = (r_A/u)^(1/p) and g = (r_B/u)^(1/q). Then ||f||_p = ||g||_q = 1. By the Gibbs variational principle E_r[log f + log g] - D(r||P) <= log E_P[fg] <= 0, and E_r[log f + log g] is the right side of (F').
- (R') For all laws r_A, r_B on a bit there is a coupling C of them with D(C||P) <= D(r_A||u)/p + D(r_B||u)/q. Proof. The minimum of D(C||P) over couplings is a convex program with linear constraints and it is finite, since P has full support. By duality it equals the supremum over functions phi, psi of E_{r_A} phi + E_{r_B} psi - log E_P[exp(phi+psi)]. By (R) with f = exp(phi), g = exp(psi), log E_P[exp(phi+psi)] >= (1/p) log E_u[exp(p phi)] + (1/q) log E_u[exp(q psi)]. By the Gibbs principle this is at least E_{r_A} phi - D(r_A||u)/p + E_{r_B} psi - D(r_B||u)/q. So the supremum is at most the right side of (R').

## 3. Both inequalities survive every wiring

Fix a deterministic wiring and the outer inputs x,y. Let U be Alice's full transcript (all her outputs) and W Bob's. For a box i let T_i be Alice's history just before she uses box i, and S_i Bob's history just before he uses it. T_i determines her input x_i and the position of box i in her order. The orders of the two parties can be different and can depend on outputs. The law of the transcripts is p(u,w) = prod_i P(a_i,b_i | x_i(T_i), y_i(S_i)).

**Lemma 1.** For each i let C_i(a,b|t,s) be probability laws on pairs, defined for every history t at which Alice uses box i and every history s at which Bob uses it. Assume no signaling: the sum over b is alpha_i(a|t), independent of s, and the sum over a is beta_i(b|s), independent of t. Then r(u,w) = prod_i C_i(a_i,b_i|T_i,S_i) is a probability law. Its marginals are prod_i alpha_i(a_i|T_i) and prod_i beta_i(b_i|S_i). Given T_i = t and S_i = s (when this has positive probability), the pair (a_i,b_i) has law C_i(.|t,s).

*Proof.* For partial histories t of Alice and s of Bob, let A(t) and B(s) be the sets of boxes used. Let F(t,s) be the product of C_i over i in both sets, of alpha_i(a_i|T_i) over i in A(t) only, and of beta_i(b_i|S_i) over i in B(s) only. We claim that the sum of r over all completions of (t,s) is F(t,s). We use induction on the number of remaining steps of both parties. With no steps left it is the definition of r. If t is incomplete, let j be Alice's next box. The sum over completions is the sum over a_j of F(ta_j,s). If j is in B(s), the factor beta_j(b_j|S_j) of F(t,s) has been replaced by C_j(a_j,b_j|t,S_j), and the sum over a_j gives beta_j back. If j is not in B(s), the new factor alpha_j(a_j|t) sums to 1. If t is complete and s is not, the argument is the same with the parties exchanged. This proves the claim. Empty t and s give total mass 1. A complete t with empty s gives the marginal of U, and similarly for W. If t and s are histories just before box i, then F(ta_i,sb_i) = F(t,s) C_i(a_i,b_i|t,s), which is the last statement. QED

**Lemma 2 (forward).** Let p,q > 1 with v^2 <= (p-1)(q-1) <= 1. Then E[f(U)g(W)] <= ||f(U)||_p ||g(W)||_q for all f,g >= 0.

*Proof.* Put lam = 1/p and mu = 1/q. Then lam, mu are in (0,1), and lam + mu >= 1 because (p-1)(q-1) <= 1. We first show, for every law r of (U,W) that is absolutely continuous with respect to p,

D(r||p) >= lam D(r_U||p_U) + mu D(r_W||p_W).   (1)

All entropies below are taken under r. T_i determines the position of box i in Alice's order, so the chain rule along her order gives H(U) = sum_i H(A_i|T_i). In the same way H(W) = sum_i H(B_i|S_i) and H(W|U) = sum_i H(B_i|S_i,U). Let D_i, D_i^A, D_i^B be the averages over (T_i,S_i) of the relative entropies of the conditional laws of (A_i,B_i), A_i, B_i given (T_i,S_i) with respect to the laws of the box at inputs (x_i,y_i). Writing out the logarithms,

- D(r||p) = sum_i D_i + sum_i H(A_iB_i|T_iS_i) - H(UW),
- D(r_U||p_U) = sum_i D_i^A - sum_i I(A_i:S_i|T_i),
- D(r_W||p_W) = sum_i D_i^B - sum_i I(B_i:T_i|S_i).

By (F'), D_i >= lam D_i^A + mu D_i^B. So the left side of (1) minus the right side is at least

G(lam,mu) = sum_i H(A_iB_i|T_iS_i) - H(UW) + lam sum_i I(A_i:S_i|T_i) + mu sum_i I(B_i:T_i|S_i).

G is affine and nondecreasing in lam and mu, so for lam + mu >= 1 it is at least its minimum on the segment lam + mu = 1, hence at least min(G(1,0),G(0,1)). Now

G(1,0) = sum_i [H(A_i|T_i) + H(B_i|A_iT_iS_i)] - H(U) - H(W|U) = sum_i [H(B_i|A_iT_iS_i) - H(B_i|S_iU)] >= 0,

because U determines A_i and T_i. By symmetry G(0,1) >= 0. This proves (1).

Let f,g be positive and let r be the law with density f(U)g(W)/E[fg] with respect to p. Then log E[fg] = E_r log f + E_r log g - D(r||p) <= lam (E_r log f^p - D(r_U||p_U)) + mu (E_r log g^q - D(r_W||p_W)) <= lam log E[f^p] + mu log E[g^q]. The last step is the Gibbs principle. Nonnegative f,g follow by continuity. QED

(Lemma 2 is the case of isotropic boxes of Theorem 3 of arXiv:1409.3665. The proof above is included so that the argument is complete.)

**Lemma 3 (reverse).** Let 0 < p,q < 1 with (1-p)(1-q) >= v^2. Then E[f(U)g(W)] >= ||f(U)||_p ||g(W)||_q for all f,g >= 0.

*Proof.* By continuity let f,g > 0. Let r_U have density f^p/E[f^p] with respect to p_U and let r_W have density g^q/E[g^q] with respect to p_W. For histories t and s at which box i is used, let C_i(.|t,s) be the coupling from (R') of the conditional laws r_U(a_i|T_i=t) and r_W(b_i|S_i=s), for the box law at inputs x_i(t), y_i(s). Its marginals are r_U(a_i|t) and r_W(b_i|s), so the family is no-signaling. By Lemma 1 the product r is a coupling of r_U and r_W, and (a_i,b_i) has law C_i(.|t,s) given (T_i,S_i) = (t,s). So D(r||p) is the sum over i of the averages of D(C_i(.|T_i,S_i)||P(.|x_i,y_i)). By (R') and the chain rule along each party's own order, D(r||p) <= D(r_U||p_U)/p + D(r_W||p_W)/q. The Gibbs principle gives

log E[fg] >= E_r log f + E_r log g - D(r||p) >= (1/p)(E_{r_U} log f^p - D(r_U||p_U)) + (1/q)(E_{r_W} log g^q - D(r_W||p_W)) = (1/p) log E[f^p] + (1/q) log E[g^q]. QED

The final outputs are functions of U and of W, so the output pair of the wiring at each x,y satisfies the same two inequalities.

## 4. Four numbers and a cycle

Let q be the output box of a deterministic wiring. By no signaling, m_x = E[a|x] and n_y = E[b|y] are well defined. For a pair of signs with means m,n and E[ab] = E, take f = 1+sa and g = 1+tb with s,t in [-1,1]. Then E[fg] = 1 + ms + nt + E st. Put N_r(s,m) = ((1+m)/2 (1+s)^r + (1-m)/2 (1-s)^r)^(1/r). Lemmas 2 and 3 give

E <= B(m,n) := (N_p(s,m) N_q(t,n) - 1 - ms - nt)/(st)   (2)

in the forward case (p,q > 1, v^2 <= (p-1)(q-1) <= 1, st > 0) and in the reverse case (0 < p,q < 1, (1-p)(1-q) >= v^2, st < 0). Positivity of the probabilities gives

E <= 1 - |m - n|.   (3)

Let Psi_v(m,n) be the infimum of all these upper bounds. Then Psi_v(m,n) = Psi_v(n,m) = Psi_v(-m,-n), and Psi_v is nondecreasing in v. Apply this to the three pairs (x,y) != (1,1), and to the pair (1,1) after flipping Bob's sign. This gives

S <= Psi_v(m_0,n_0) + Psi_v(m_0,n_1) + Psi_v(m_1,n_0) + Psi_v(m_1,-n_1).   (4)

It remains to bound a function of four real numbers. The number of boxes n no longer appears. The set [-1,1]^4 is covered by three regions.

## 5. Region near the local edges (v in [1/2, 0.51])

**Symmetry.** Four choices of a pair (x*,y*) and two choices of sign give eight charts. In a chart, after relabeling, the scores are written with a_x = P(A_x=-1), b_y = P(B_y=-1), P_xy = P(A_x=-1,B_y=-1), where the first three terms of S have sign + and the (1,1) term has sign -. Then S - 2 = 4(P_00 + P_01 + P_10 - P_11 - a_0 - b_0). The relabelings flip outputs and exchange inputs, and they keep S and all inequalities above.

**Lemma 4 (edge lemma).** Let v be in [1/2,0.51]. Let a_0,a_1,b_0,b_1 be in [0,1/2] and min(a_0,b_0) <= 1e-8. If the four pairs satisfy the inequalities of Lemmas 2 and 3, then S <= 2.

*Proof.* If a_0 = 0 then P_00 = P_01 = 0 and P_10 <= b_0. If b_0 = 0 the argument is the same. If a_1 = 0 or b_1 = 0 then P_11 = 0, one of P_10, P_01 is 0, and the other two terms are bounded by a_0 and b_0. So let all four be positive. Put g = 1/(1-v^2), u = sqrt(ln 1/a_0), w = sqrt(ln 1/b_0), A = sqrt(ln 1/a_1), B = sqrt(ln 1/b_1), C = sqrt(ln 1/(1-b_1)), D = sqrt(ln 1/(1-a_1)) and L = sqrt(ln 2). Then u,w,A,B >= L and 0 < C,D <= L. Also max(u,w) >= 4.29, since exp(-4.29^2) > 1e-8.

*Set bounds.* Let two events have probabilities exp(-X^2), exp(-Y^2) with X,Y > 0, and let Q be the probability of both.

- (i) If Y > vX and X > vY then Q <= exp(-g(X^2+Y^2-2vXY)). Use (F) with indicators and p-1 = v(Y-vX)/(X-vY), q-1 = v^2/(p-1). Then X^2/p = gX(X-vY) and Y^2/q = gY(Y-vX). The exponent equals X^2 + g(Y-vX)^2 and also Y^2 + g(X-vY)^2.
- (ii) Always Q <= min(exp(-X^2),exp(-Y^2)).
- (iii) Q >= exp(-g(X^2+Y^2+2vXY)). Use (R) with 1-p = v(Y+vX)/(X+vY) and 1-q = v^2/(1-p). Then X^2/p = gX(X+vY) and Y^2/q = gY(Y+vX). The exponent equals X^2 + g(Y+vX)^2.

(In (i) and (iii) the product (p-1)(q-1) equals v^2, which is below 1.)

Put L_01 = a_0 - P_01 = P(A_0=-1,B_1=+1) and L_10 = b_0 - P_10. We must show P_00 <= L_01 + L_10 + P_11. Assume the contrary. Then P_00 > L_01, P_00 > L_10 and P_00 > P_11. By symmetry let w >= u, so w >= 4.29.

*Step 1: w < 2vu + C and u < 2vw + D.* The second holds because 2v >= 1, D > 0 and w >= u. Suppose w >= 2vu + C. By (iii), L_01 >= a_0 exp(-g(C+vu)^2). If u > vw, then w - vu >= C + vu > 0 and (i) gives P_00 <= a_0 exp(-g(w-vu)^2) <= L_01, a contradiction. If u <= vw, then P_00 <= exp(-w^2), and it is enough that w^2 - u^2 >= g(C+vu)^2. For u >= 0.9 we have u(1/v - 2v) >= 0.9 x 0.9407 > L >= C, so w_0 = u/v satisfies w_0 - vu >= vu + C. Since w >= w_0, w^2 - u^2 >= u^2/v^2 - u^2 = g(w_0-vu)^2 >= g(C+vu)^2. For u < 0.9 the left side is at least 18.4 - 0.81 and the right side is at most 1.352 x (0.833+0.459)^2 < 2.3. Both cases give a contradiction.

*Step 2: bounds on A and B.* Now w < 2vu + L, so u > (w-L)/(2v). This is larger than vw, because w(1-2v^2) >= 4.29 x 0.4798 > L. Also w >= u > vu. So (i) applies to P_00. Put e_a = exp(-g(w-vu)^2) and e_b = exp(-g(u-vw)^2), so P_00 <= a_0 e_a and P_00 <= b_0 e_b. Put

beta = vu + sqrt(-ln(1-e_a)/g),  alpha = vw + sqrt(-ln(1-e_b)/g).

The check below shows beta <= u/v and alpha <= w/v. Suppose B >= beta. If B < u/v, (i) gives P_01 <= a_0 exp(-g(B-vu)^2) <= a_0 exp(-g(beta-vu)^2) = a_0(1-e_a). If B >= u/v, then P_01 <= exp(-B^2) <= a_0 exp(u^2-u^2/v^2) = a_0 exp(-g(u/v-vu)^2) <= a_0(1-e_a). In both cases L_01 >= a_0 e_a >= P_00, a contradiction. So B < beta, and in the same way A < alpha.

*Step 3.* By (iii), P_11 >= exp(-g(alpha^2+beta^2+2v alpha beta)). So P_11 >= P_00, the final contradiction, if

z := u^2 + w^2 - 2vuw - (alpha^2 + beta^2 + 2v alpha beta) >= 0.   (5)

*Check of (5) and of beta <= u/v, alpha <= w/v, for 4.29 <= w <= 9, u <= w, w < 2vu + L.* `verify.py` covers this set by cells of side 0.01 in (u,w) and five intervals of v, and evaluates everything in interval arithmetic. The smallest lower bound of z is above 1.03.

*Proof for w >= 9.* Here u > (9-0.8326)/1.02 > 8. First w - vu >= 0.49w > 4.4. Next u - vw > u(1-2v^2) - vL > 0.4798 x 8 - 0.425 > 3.41. So e_a and e_b are at most exp(-(4/3) x 3.41^2) < 2e-7. The two square roots in alpha and beta are therefore at most eta = 6e-4, by -ln(1-x) <= 2x and 1/g <= 3/4. Hence beta < u/v and alpha < w/v. Expanding, z >= (1-v^2)(u^2+w^2) - 2v(1+v^2)uw - 2 eta v(1+v)(u+w) - 2(1+v) eta^2. Since 2uw <= u^2+w^2 and 1-v-v^2-v^3 > 0.097 on [1/2,0.51], z >= 0.097(u^2+w^2) - 0.001(u+w) - 2e-6 > 0. QED

## 6. Region near the isotropic point (all biases at most 0.08)

**Lemma 5.** Let v be in [1/2,0.7072]. There is a number k = k(v) with

Psi_v(m,n) <= v + k (mn - (m^2+n^2)/(2 sqrt2)) for |m|,|n| <= 0.08.   (6)

*Consequence.* Sum (6) over the four terms of (4). The products give k(m_0n_0+m_0n_1+m_1n_0-m_1n_1) <= k sqrt2 |m||n| <= (k/sqrt2)(|m|^2+|n|^2), where |m|, |n| are the lengths of (m_0,m_1), (n_0,n_1), since the matrix with rows (1,1), (1,-1) has norm sqrt2. Every k used is positive, which `verify.py` checks. Each square occurs twice, so the squares give -(k/sqrt2)(|m|^2+|n|^2). So S <= 4v when all four biases are at most 0.08.

*Proof of (6).* By symmetry write m = r cos(phi), n = r sin(phi) with |phi| <= pi/4 and 0 <= r <= 0.08 sqrt2. Let sg = +1 (forward) or -1 (reverse), z > 0, sigma != 0, and take p = 1 + sg v z, q = 1 + sg v/z, s = r sigma/sqrt(z), t = sg r sigma sqrt(z). Then (p-1)(q-1) = v^2 and st = sg r^2 sigma^2, and the constraints of (2) hold as soon as vz < 1 and v/z < 1 in the reverse case. The numerator N(r) of (2) is analytic in r. It is even, because N_r(-s,-m) = N_r(s,m). Its r^2 coefficient is sg v sigma^2. So for r > 0

(B(m,n) - v)/r^2 = c_4 + c_6 r^2 + c_8(xi) r^4, for some xi in [0,r],

where c_4, c_6 are the Taylor coefficients of N at 0 and c_8(xi) is the order 8 Taylor coefficient at xi, all divided by sg sigma^2. A direct expansion gives, with mu = cos(phi) and nu = sin(phi),

c_4 = mu nu - v/2 + v(1-v^2)(z+1/z) sigma^2/12 - (v sigma/3) [ mu (sg v sqrt(z) - 1/sqrt(z)) + nu (v/sqrt(z) - sg sqrt(z)) ].

The certificate lists 57 blocks of v that cover [1/2,0.7072], a value k for each block, and (sg,z,sigma) for each of 158 blocks of phi. `verify.py` bounds c_4 on subcells and c_6, c_8 on blocks. The power series are computed in interval arithmetic, with xi in 24 pieces of [0,0.08 sqrt2]. It confirms that c_4 + c_6 r^2 + c_8 r^4 - k(mu nu - 1/(2 sqrt2)) < 0 in every cell. The largest upper bound is below -0.0048. For r = 0 use the same tests with r replaced by a small number and m = n = 0. They give E <= v in the limit. QED

## 7. The remaining region

**Lemma 6 (bilinear majorant).** Fix a test (p,q,s,t) and a cell [m',m''] x [n',n'']. Let l_A and l_B be the tangent lines of N_p(s,.) and N_q(t,.) at the cell midpoints. In the reverse case assume that l_A and l_B are nonnegative on the cell. Then the bilinear function M(m,n) = (l_A(m) l_B(n) - 1 - ms - nt)/(st) is at least B(m,n) on the cell.

*Proof.* N_r(s,m) is the power 1/r of a nonnegative affine function of m. It is concave for r > 1 and convex for 0 < r < 1. In the forward case 0 <= N <= l for both factors and st > 0. In the reverse case 0 <= l <= N for both factors and st < 0. QED

The two bounds 1-m+n and 1+m-n from (3) are also bilinear.

**Lemma 7 (the maximum is at nodes).** Take a grid on [-1,1], symmetric about 0, and one bilinear majorant on each cell, chosen symmetrically under (m,n) -> (n,m) and (m,n) -> (-m,-n). Let U(i,j) be the largest value at node (i,j) of the majorants of the cells that contain it. On a product of four grid intervals, the right side of (4) is at most the maximum over its 16 corners of U(m_0,n_0) + U(m_0,n_1) + U(m_1,n_0) + U(m_1,-n_1).

*Proof.* On the product the sum of the four bilinear majorants is affine in each of m_0, m_1, n_0, n_1 separately. So its maximum is at a corner, where each term is at most U. QED

**The check.** The grid is geometric near m = +-1 and has steps between 0.005 and 0.02 inside. For v <= 0.51 the first interval is P(-1) in [0,1e-8]. The node at its inner end is stored twice, once for each neighbouring interval, so that values from the end cells do not leak into boxes that do not contain them. A product of four intervals is skipped only in two cases: all four intervals lie in [-0.08,0.08] (Section 6), or v <= 0.51 and in one of the eight charts all four intervals lie in the halves required by Lemma 4 with one of the two intervals for x*, y* equal to the end interval (Section 5). The interval [1/2,0.7072] is divided into 907 cells [v_1,v_2]. On each cell the tests satisfy (p-1)(q-1) >= v_2^2, so they are valid for every v <= v_2. `verify.py` evaluates the majorants at the listed tests in interval arithmetic and finds the maximum over all remaining corners exactly, by maximizing over m_0 and m_1 separately for each (n_0,n_1). In every cell the maximum is at most 4v_1, with slack at least 8e-9. So S <= 4v there.

## 8. Conclusion

For v in [1/2,1/sqrt2] every point (m_0,m_1,n_0,n_1) of [-1,1]^4 lies in one of the three regions, and S <= 4v in each of them. This proves the theorem. QED

## 9. Remarks

- **Arithmetic.** The three checks are not done with directed rounding or in a proof assistant. Interval bounds are double precision numbers, and after each sum, product or quotient they are moved outward by at least four units in the last place. This is more than the rounding error of these operations in IEEE arithmetic. Grid probabilities above 1/2 are enclosed, since they are stored as rounded values of 1 minus a small number. For the elementary functions there is no such guarantee. The program assumes that the numpy functions exp and log have relative error below 2e-15 (for log, absolute error below 2e-15(1+|log|)), and sin and cos have error below 1e-15. The accuracy of these library functions is an assumption, not part of the proof. A sampled comparison with 40-digit values (`src/library_accuracy.py`) finds errors at least 15 times smaller than assumed. The smallest slack, 8e-9, is far above all these widths. A separate program (`src/independent_check.py`) compares the majorants with 40-digit values at random points.
- **Why the reverse inequality is needed.** Forward tests alone do not close the middle region near v = 1/2. The control in `verify.py` shows this for the listed tests, and a grid scan (`src/psi_scan.cpp`) suggests it for all forward tests. This is a numerical observation.
- **What is not covered.** The theorem is about isotropic boxes, wirings, and CHSH. It says nothing about distillation of other boxes, or about protocols with communication.
