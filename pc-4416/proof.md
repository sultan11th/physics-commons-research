# Boost solutions of spin-3/2 SU(2)_k anyonic chains: two for every k >= 8, three only at k = 7

## 1. Statement

Let k >= 7, n = k+2, g = pi/n, t = 2cos g. Let V be the spin-3/2 object of the unitary SU(2)_k category.
Put h_i = al P_{1,i} + be P_{2,i} + ga P_{3,i}, Q_2 = sum_i h_i and Q_3 = sum_i ([h_i,h_{i+1}] + [h_i,h_{i+2}]) on the periodic chain of even
length L, as in the question. The couplings may be complex.

**Theorem.** Let (al, be, ga) be nonzero.
1. If [Q_2,Q_3] = 0 for one even L >= 2k+9, then [Q_2,Q_3] = 0 for every even L >= 4.
2. For every k >= 8 the solutions form exactly two points of the projective plane, both real:
   - TL = [1 : 1 : 1],
   - FZ = [cot g : cot g + cot 2g : cot g + cot 2g + cot 3g] = [t^2(t^2-1) : 2(t^2-1)^2 : (t^2-2)(3t^2-1)].
3. For k = 7 they form exactly three points, all real: TL, FZ and
   [4(1+cos(pi/9)+cos(2pi/9)) : 5+4cos(pi/9) : 1] = [2t^2+2t : 2t+5 : 1].

Here Q_3 has zero extra local term, as in the question. Proposition 5 in Section 7 shows that an extra two-site term in span(P_1,P_2,P_3) adds no solution.

So the answer to the question is NO. "Exactly three points for each k >= 7" is true at k = 7 and false at every k >= 8.

The part of the theorem that uses computer algebra consists of the polynomial identities displayed in Sections 5 and 6. `verify.py` checks them
exactly. Everything else is proved below.

## 2. Setting

Spins are written doubled, so heights are a = 0, 1, ..., k and V is the height 3. Write a ~ b if b occurs in a x V, that is, if a+b is odd,
|a-b| <= 3 <= a+b and a+b+3 <= 2k. All multiplicities are 0 or 1. Let Gamma be the graph with these edges. It is bipartite (even and odd heights).
Let [m] = sin(mg)/sin(g), d_a = [a+1] > 0, and d_V = [4]. Then sum_{b ~ a} d_b = d_V d_a.

**Paths.** Hom(c, a x V^m) has the orthonormal basis of paths a = x_0 ~ x_1 ~ ... ~ x_m = c. Let B_m be the algebra of all operators on paths of length m
that preserve both end heights. So B_m is the direct sum over (a,c) of full matrix algebras. The map X -> id_a x X (all a) embeds End(V^m) in B_m.
It is faithful already on a = 0, where the block (0,c) is End(Hom(c,V^m)).

**Projectors.** On B_2 the projector P_j (j = 0,1,2,3, doubled channel 2j) has, in the block (a,c), the entries
P_j(b',b) = F[b',j] F[b,j], where F[b,j] = (-1)^{(a+c+6)/2} ([b+1][2j+1])^{1/2} {a 3 b, 3 c 2j}_q. The last factor is the standard Racah-Wigner q-6j symbol
(claim 6 of the program tests the final counts with projectors built from Jones-Wenzl projectors, without this formula),

{a b e, c d f}_q = D(a,b,e) D(a,d,f) D(c,b,f) D(c,d,e) * sum_z (-1)^z [z+1]! / ( [z-(a+b+e)/2]! [z-(a+d+f)/2]! [z-(c+b+f)/2]! [z-(c+d+e)/2]!
[(a+b+c+d)/2-z]! [(a+e+c+f)/2-z]! [(b+e+d+f)/2-z]! ),

D(a,b,c)^2 = [(a+b-c)/2]! [(a-b+c)/2]! [(-a+b+c)/2]! / [(a+b+c)/2+1]!.

Another normalization of the fusion vertices conjugates all operators by one diagonal matrix, which does not affect the question.
The formula is symmetric under a <-> c, because this exchange permutes the four triads and the last two quadrilateral sums. Hence

(R) P_j has the same matrix in the block (a,c) as in the block (c,a).

For X in B_2 let X_1 and X_2 in B_3 be its actions on the heights (x_0,x_1,x_2) and (x_1,x_2,x_3) of a path (x_0,x_1,x_2,x_3).

## 3. From the chain to three sites

h_i changes only the height x_i and reads x_{i-1} and x_{i+1}. So h_i and h_l commute unless l = i-1, i, i+1 (cyclically). In particular
[h_i,h_{i+2}] = 0 and Q_3 = sum_i [h_i,h_{i+1}].

**Lemma 1.** For even L >= 4, [Q_2,Q_3] = sum_i C_i with C_i = [h_i+h_{i+1}, [h_i,h_{i+1}]].

*Proof.* Only h_{i-1}, h_i, h_{i+1}, h_{i+2} can fail to commute with [h_i,h_{i+1}]. The outer terms give, after a shift of the index in the first one,
sum_i ( [h_i,[h_{i+1},h_{i+2}]] + [h_{i+2},[h_i,h_{i+1}]] ). By the Jacobi identity each summand equals -[h_{i+1},[h_{i+2},h_i]] = 0. QED

C_i is the operator C = [h_1+h_2,[h_1,h_2]] in End(V^3), contained in B_3, acting on the heights (x_{i-1},x_i,x_{i+1},x_{i+2}).

**Lemma 2.** Let C be any element of B_3 and L >= 2k+9 even. If sum_i C_i = 0 on the periodic chain of length L, then C = M_1 - M_2 for some M in B_2.

*Proof.* Write C(a,b,c,d -> a,b',c',d) for the entries.

(i) Entries with b' != b and c' != c. Extend a,b,c,d to a closed walk of length L >= 6 in Gamma: go back along c,b,a and then back and forth on one edge. The matrix element
of sum_i C_i that changes exactly these two neighbouring heights in this way comes from one C_i only. So the entry is zero.

(ii) Entries that change one height. Take z ~ a ~ b ~ c ~ d with b' != b and a ~ b' ~ c. Extend z,a,b,c,d to a closed walk of length L >= 8 in the same way.
The matrix element that changes only b to b' gets one contribution where b is the first inner height and one where it is the second. So
C(a,b,c,d -> a,b',c,d) + C(z,a,b,c -> z,a,b',c) = 0 for all such z and d. The first term does not depend on z and the second does not depend on d. So there is
G with C(a,b,c,d -> a,b',c,d) = G(a,b -> b',c) for all d ~ c, and C(z,a,b,c -> z,a,b',c) = -G(a,b -> b',c) for all z ~ a.

(iii) Diagonal entries f(a,b,c,d). Let W be the directed graph whose vertices are the walks (a,b,c) of length 2 in Gamma, with an arrow (a,b,c) -> (b,c,d) of
weight f(a,b,c,d). Closed walks of length m in W are closed walks of length m in Gamma, so m is even. Let S be the total weight of a walk in W. We know
S(w) = 0 for every closed w of length L.
- The two-cycle e = ((b,c,b),(c,b,c)) repeated L/2 times gives (L/2) S(e) = 0. So S(e) = 0.
- Let w be a closed walk at (a,b,c) of length m <= L-4. The closed walk p: (a,b,c),(b,c,b),(c,b,a),(b,a,b),(a,b,c) has length 4 and passes (b,c,b). So w p with
  (L-m-4)/2 copies of e inserted has length L, and p with (L-4)/2 copies of e inserted has length L. Hence S(w)+S(p) = 0 and S(p) = 0. So S(w) = 0.
- Diameter. For 1 <= a <= k-2 we have a ~ a+1. Also 0 ~ 3 and k ~ k-3. So for k >= 7 any two vertices of Gamma have distance at most k. A shortest walk in Gamma
  from c to a', continued by b', c', shows that W is strongly connected with directed distances at most D = k+2.
- Fix v0 in W and for each v a walk p_v from v0 to v of length at most D, and let u(v) = S(p_v). For an arrow v -> v' of weight f let r be a walk from v' to v0
  of length at most D. The closed walks p_v (v->v') r and p_{v'} r have length at most 2D+1 = 2k+5 <= L-4. So both have weight zero, and
  u(v) + f = u(v'). With m(a,b,c) = -u(a,b,c) this reads f(a,b,c,d) = m(a,b,c) - m(b,c,d).

Let M in B_2 have the entries G(a,b -> b',c) off the diagonal and m(a,b,c) on it. By (i), (ii), (iii), C = M_1 - M_2. QED

## 4. The operator M can be taken in End(V x V)

**Lemma 3.** If C in the algebra generated by all P_{j,1}, P_{j,2} has the form M_1 - M_2 with M in B_2, then C = A_1 - A_2 with A in span(P_0,P_1,P_2,P_3).

*Proof.* Let R_2 = span(P_0,...,P_3) = End(V x V) inside B_2, and let R_3 in B_3 be the algebra generated by the P_{j,1} and P_{j,2}. It lies in End(V^3).
Both are closed under the adjoint. On B_m use the positive trace tau_m(X) = sum_{a,c} d_a d_c tr(X_{ac}) and the inner product tau_m(X^* Y). Let E_m be the
orthogonal projection of B_m onto R_m (m = 2, 3).

*Partial trace.* For Y in End(V^3) let Phi(Y) in End(V^2) be the closure of the last strand. Its entries in path space are

Phi(Y)(a,b,c -> a,b',c) = sum_{d ~ c} (d_d/d_c) Y(a,b,c,d -> a,b',c,d).

Indeed id_a x Y is a combination of maps that factor through one height d, with path (a,b,c,d) in and path (a,b',c',d) out. Closing the last strand leaves the
two paths of length 2 and, between them, the closure of c x V -> d -> c' x V. This is a morphism c -> c' of simple objects, so it is zero for c != c'. For c = c' it
is a number times id_c, and taking the full trace gives the number d_d/d_c.

*First embedding.* Let M in B_2 and Y in R_3. M_1 keeps c and d, so
tau_3(Y^* M_1) = sum_{a,c} d_a d_c sum_{b,b'} conj( sum_d (d_d/d_c) Y(a,b,c,d -> a,b',c,d) ) M(a,b,c -> a,b',c) = tau_2(Phi(Y)^* M).
Since Phi(Y) is in End(V x V) = R_2, we may replace M by E_2(M). So tau_3(Y^* M_1) = tau_3(Y^* E_2(M)_1) for all Y in R_3. As E_2(M)_1 is in R_3, this says
E_3(M_1) = E_2(M)_1.

*Second embedding.* Let r_m be the conjugation of B_m by the reversal of paths. It preserves tau_m. By (R), r_2 fixes every P_j, and r_3 exchanges P_{j,1} and P_{j,2}.
So r_3 maps R_3 onto itself and commutes with E_3, and E_2 r_2 = E_2. Also M_2 = r_3( r_2(M)_1 ). Hence
E_3(M_2) = r_3( E_2(r_2 M)_1 ) = r_3( E_2(M)_1 ) = E_2(M)_2.

Now C is in R_3, so C = E_3(C) = E_2(M)_1 - E_2(M)_2. Take A = E_2(M). QED

**Corollary 4.** If [Q_2,Q_3] = 0 for one even L >= 2k+9, then

(*) [h_1+h_2,[h_1,h_2]] = A_1 - A_2 for some A = a0 P_0 + a1 P_1 + a2 P_2 + a3 P_3.

Conversely, (*) implies [Q_2,Q_3] = 0 for every even L >= 4, because the sum over i telescopes. This proves part 1 of the theorem.

**Blocks.** By faithfulness on a = 0, (*) is an identity in End(Hom(J,V^3)) for each J. The paths are 0 ~ 3 ~ 2j ~ J, labelled by the channel j. In the block J the
operator h_1 is the diagonal matrix D of the couplings (0, al, be, ga) of the channels present, and h_2 = F D F with F = F_J the symmetric 6j matrix above for
a = 3, c = J. It satisfies F^2 = 1. With D_A = diag(a_j) condition (*) reads

(*_J) [D + FDF, [D, FDF]] = D_A - F D_A F.

The channels are J=1: {1,2}, J=3: {0,1,2,3}, J=5: {1,2,3}, J=7: {2,3}, J=9: {3}. For k = 8 the block J=9 is absent. For k = 7 the block J=9 is absent and the block J=7
is {2}. A 1x1 block gives no condition. So for all k >= 8 the conditions are the same four blocks J = 1, 3, 5, 7 with entries that are rational functions of t.
(A diagonal conjugation makes the entries of F rational in t. It commutes with D and D_A and changes nothing else.)

All denominators in F are products of [m] with 1 <= m <= 9. These are nonzero for n >= 10, so identities in Q(t) may be evaluated at t = 2cos(pi/n).

## 5. All levels k >= 8

Let x = al - be and y = be - ga. Adding a multiple of 1 to D or to D_A does not change (*_J), so blocks without channel 0 depend on x and y only.

**Range of t.** For n >= 10, 2 > t >= 2cos(pi/10) = ((5+5^{1/2})/2)^{1/2} > 19/10. Call a rational function of t *safe* if it has no zero and no pole in [19/10, 2).
Every function called safe below is the product of a rational constant and powers of irreducible polynomials. `verify.py` lists all of them (14 in total)
and shows by exact root counting that none has a root in [19/10, 2). The largest root below 2 is 2cos(pi/9) = 1.8794 (from [9]).

**Blocks J=1 and J=7.** They are 2x2. Direct expansion gives that (*_J) is equivalent to

a1 - a2 = -2 x^3 / (t^2-2)^2,  a2 - a3 = -2 y^3 / (t^2 (t^2-3)^2).

(Reason: if D = m + (x/2) s with s = diag(1,-1) and s' = F s F, both s and s' are reflections, and [s+s',[s,s']] is a multiple of s - s'.)

**Block J=5.** Insert these two values. The nine entries of the difference of the two sides of (*_5) are all divisible by the linear form

l = t^2(t^2-3)(x-y) - 2y.

One entry is a safe multiple of l qA and one is a safe multiple of l qB, where

qA = t^2(t^2-3)^2 x^2 + t^2(t^2-3)(t^2-2)(t^4-5t^2+5) xy + (t^2-2)^2 y^2,

qB = t^2(t^2-3)^2(t^6-5t^4+8t^2-3) x^2 + t^2(t^2-3)(t^2-1)(t^2-2)(t^4-5t^2+5) xy - (t^2-2)^2(t^6-5t^4+6t^2-1) y^2.

Their resultant as binary forms is

Res(qA,qB) = -t^4 (t^2-4) (t^2-3)^4 (t^2-2)^6 (t^4-3t^2+1)^4,

which is safe. So qA and qB have no common zero (x,y) != (0,0). Hence every solution has x = y = 0 or l(x,y) = 0.

**Case x = y = 0.** This is al = be = ga, the point TL.

**Case l = 0, (x,y) != (0,0).** Then y is not 0, since y = 0 would give t^2(t^2-3)x = 0. The condition is homogeneous, so scale to
x = t^2(t^2-3)+2, y = t^2(t^2-3). Now al is the only unknown coupling and a0 - a1 is the only unknown in A. Eliminate a0 - a1 from the 16 entries of (*_3) with one of
them (the pivot is safe). One of the remaining entries is a safe multiple of (al + t^4 - t^2) U1 and one is a safe multiple of (al + t^4 - t^2) U2, where

U1 = al (t^8-8t^6+19t^4-9t^2-9) + (t^10-8t^8+19t^6-5t^4-23t^2+12),

U2 = al (-t^4+t^2+6) + (t^6-7t^4+18t^2-8).

The determinant of the two linear forms is 2 t^2 (t^2-1) (t^2-3)^2 (t^2-2) (t^4-3t^2+1), which is safe. So U1 and U2 have no common zero, and al = -t^2(t^2-1).
Then be = al - x = -2(t^2-1)^2 and ga = be - y = -(t^2-2)(3t^2-1). This is at most one point.

**Both points are solutions.** For TL and for this point the differences of the two sides vanish identically in t in all four blocks (exact substitution). For J=9 there is
nothing to check. The cotangent form follows from cot(2g)/cot(g) = (t^2-2)/t^2 and cot(3g)/cot(g) = (t^2-3)/(t^2-1). The two points differ, because y is not 0
at the second one. This proves part 2.

**Remark (SU(2) limit).** At t = 2 the resultant vanishes and qA = 4(x+y)^2. The line x + y = 0 then carries the two further SU(2)-invariant points
[1:0:1] and [-1/2 : 1 : -1/2]. The factor t^2-4 is what removes them at every finite k >= 8.

## 6. The level k = 7

Now n = 9 and t = 2cos(pi/9), with t^3 = 3t+1. All arithmetic is exact in the cubic field Q(t). Here [9] = 0 and [m] != 0 for m < 9. The numbers that occur in
denominators are nonzero. The block J=7 is 1x1, so a2 - a3 is a further unknown.

Block J=1 fixes a1 - a2 as before. Eliminating a2 - a3 from (*_5) leaves one cubic, a nonzero multiple of x l l', where l is as in Section 5 and l' is the linear form that
vanishes on the direction (x,y) of [2t^2+2t : 2t+5 : 1]. Eliminating a0 - a1 and a2 - a3 from (*_3) and (*_5) leaves a space of cubics of dimension 4. In the reduced
echelon basis (al first) exactly one of them has degree 1 in al. It has the form

al ( x^2 + (4-2t-2t^2)/3 xy + (t^2-2t-5)/3 y^2 ) + (1+t-2t^2) x^2 y + (2+2t-t^2) x y^2 + (1+t) y^3.

So al is determined by (x,y) whenever the bracket is nonzero. A solution with (x,y) != (0,0) lies on one of the three lines x = 0, l = 0, l' = 0. The bracket is nonzero on each of
them (exact evaluation).
- On x = 0 (scaled to y = 1) the resulting al violates another of the four cubics. There is no solution.
- On l = 0 the only candidate is FZ, and on l' = 0 it is [2t^2+2t : 2t+5 : 1]. Both satisfy all four cubics.

With TL (x = y = 0) this gives exactly three points, and they are distinct. Finally 2t^2+2t = 4(1+cos(pi/9)+cos(2pi/9)) and 2t+5 = 5+4cos(pi/9). This proves part 3. QED

**Remark (G2).** With a = pi/18 the third point equals [cot a + cot 6a : cot a + cot 6a - cot 4a : cot 6a] (checked exactly in the field of 18th roots of unity). These are, up to a
constant and a scale, the logarithmic derivatives at u = 0 of the functions in the spectral decomposition of the U_q(G2) R-matrix (hep-th/9502039, eq. (1)), with
spins 1, 2, 3 matched to the representations of dimension 27, 7, 14. At k = 9 and a = 2pi/11 the matching 14, 27, 7 gives a point that equals FZ, because
cot 6a = cot(pi/11) and cot 4a = -cot(3pi/11). So it adds no third point there (checked exactly in the field of 11th roots of unity).

## 7. Relation to earlier work

**The conflict with the posing paper.** arXiv:2605.28946 says in its introduction: "k >= 7 is generic and we find three isolated integrable points, which we also verify
numerically for k=8,9." Sec. 6.6 says: "We expect three isolated integrable points to be the general situation for spin-3/2 chains of arbitrary k, since the su(2)_6 case had
extra symmetry." (The mathematical notation of the quotes is written in plain text.) The theorem contradicts both sentences for k >= 8. The paper prints no couplings at k = 8, 9, so
the reported third point cannot be tested and its origin is not known to us. Three facts bear on it.
- Direct periodic chains, built without 6j symbols and without the reduction, also give two at k = 8 and 9, complex points included (claim 6).
- Q_3 in the paper may contain an extra local term. A term in the span of the projectors does not help:

  **Proposition 5.** Let q_i be any (complex) combination of P_{1,i}, P_{2,i}, P_{3,i}, the same for all i. If [Q_2, Q_3 + sum_i q_i] = 0, then [Q_2,Q_3] = 0.

  *Proof.* In the path basis all P_{j,i} are real symmetric matrices. So Q_2 and q = sum_i q_i are symmetric under transposition, and Q_3, a sum of commutators of symmetric matrices, is
  antisymmetric. Then [Q_2,Q_3] is symmetric and [Q_2,q] is antisymmetric. Their sum is zero, so both vanish. QED

- The footnote in Sec. 6.6 names psu(2)_8 and psu(2)_9. For even k the integer sector psu(2)_k has no object equivalent to spin 3/2, because the
  identification j <-> k/2-j sends 3/2 to 5/2 at k = 8. So the setting of the footnote at level 8 is unclear.

**Labels in the posing paper.** With P_j the projector onto channel j, some printed couplings hold only after a relabelling (tested on periodic chains with L = 6).
- k = 7: (107) and (108) hold after al <-> ga and fail as printed. The decimals of d_1 and d_3 in (105) are exchanged as well.
- k = 6: the points (102) hold after al <-> be and fail as printed. The line of solutions is al = be + ga, while (104) prints al + be = ga. (103) holds as printed.

**Closest earlier result.**
- Bytsko, arXiv:math/0412482, Prop. 6, is the closest earlier result: for q not a root of unity there are exactly two regular U_q(sl2)-invariant R-matrices of spin 3/2. It concerns
  the Yang-Baxter equation. New here are the roots of unity (every k >= 7 with no exceptional level), the commutator condition on the constrained periodic
  chain, and completeness of the list at k = 7. The points themselves are not new.
