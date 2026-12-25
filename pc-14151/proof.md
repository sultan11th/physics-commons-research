# Projected fermionic Gaussian graph states are exactly the circle graph states

## 0. Setting and result

There are n sites with four Majorana operators each, {c_a, c_b} = 2 delta_ab. At site j, D_j = -c_{j,1}c_{j,2}c_{j,3}c_{j,4}. On D_j = +1 the qubit
operators are X = -i c_{j,1}c_{j,4}, Y = -i c_{j,2}c_{j,4}, Z = -i c_{j,3}c_{j,4}. P denotes the projector on D_j = +1 for all j. For a simple graph G on the
sites, |G> is the graph state, whose amplitude on the basis string with ones exactly on S is 2^{-n/2} (-1)^{e(S)}, where e(S) = e(G[S]) is the number of edges inside S.

**Main theorem.** Let psi be a pure fermionic Gaussian state on the 2n modes with P psi nonzero. If P psi is proportional to a graph state |G>, then G is a circle graph.

With the known converse (arXiv:2510.05557, Theorems 5.12 and 5.13: the state of every connected circle graph arises in this way, even from a matching state, and tensor products over components give the disconnected case), a graph state is a projected
Gaussian state if and only if its graph is a circle graph. The answer to the question is NO.

**Corollary (SLOCC closure).** Let G be a circle graph and let M_v be a complex 2 x 2 matrix for each vertex v. If the product of all M_v applied to |G> is c|G'> with c nonzero
and G' a graph, then G' is a circle graph. This settles the question left open in arXiv:2603.08847, Section 1.2.2.

The proof uses one deep known theorem, Bouchet's obstruction theorem (A. Bouchet, Circle graph obstructions, J. Combin. Theory Ser. B 60 (1994) 107-144): a graph is not a circle graph if and only if it has W5, BW3
or W7 as a vertex-minor. Here Wk is the cycle 0..k-1 with a hub k joined to all of it, and BW3 is the 6-cycle 0..5 with a vertex 6 joined to 0, 2, 4.
The original paper could not be opened (publisher access check), so the statement was taken from two papers that quote it: J. Geelen and S. Oum, Circle graph obstructions under pivoting, Theorem 1.1, and arXiv:1703.05960, Theorem 15.
Figure 1 of Geelen and Oum draws the three graphs. The third one, called F7 there, is a 6-cycle with a centre joined to every other vertex, which is the edge list above.
This agrees with arXiv:1504.04299, Section 8, which says that BW3 is a fundamental graph of the Fano matroid. Indeed, for a basis e1, e2, e3 of the Fano plane the other four points are e1+e2, e2+e3, e1+e3 and e1+e2+e3. The first three with the basis form a 6-cycle, and the last one is joined to all of e1, e2, e3.
A brute-force check over all graphs on at most 7 vertices (`src/sanity_obstructions.py`) confirms the list up to that size.
A vertex-minor is obtained by local complementations and vertex deletions. The proof is computer-assisted. The computer part is exact linear algebra and exact root finding
over Q(i), done by `verify.py`. Sections 1 to 5 say exactly what is computed and why it is enough.

## 1. The dictionary

**Modes.** At each site a = (c_1 + i c_2)/2 and b = (c_3 + i c_4)/2. Then 1 - 2a^dag a = -i c_1c_2 and 1 - 2b^dag b = -i c_3c_4, so
D = (1 - 2a^dag a)(1 - 2b^dag b). So D = +1 is spanned by the empty state |0> and by |1> = a^dag b^dag |0>. On these two vectors
Z = 1 - 2b^dag b has values +1 and -1. From c_4 = -i(b - b^dag) one gets X|0> = -i c_1 c_4|0> = a^dag b^dag|0> = |1>, and X^2 = 1.
Also XY = -c_1c_4c_2c_4 = c_1c_2, and c_1c_2 = c_3c_4 on D = +1, so XY = iZ. Products over sites are unambiguous because a^dag b^dag is even.

**Gaussian vectors.** Call a nonzero vector psi of the Fock space Gaussian if the space L(psi) of all linear combinations u of the c_a with u psi = 0 has dimension 2n (the maximum,
since u^2 = 0 and anticommutators vanish on L). Every pure fermionic Gaussian state is Gaussian in this sense, because it is annihilated by its 2n quasi-particle annihilators.
Conversely, every Gaussian vector in this sense is, after normalization, a physical pure Gaussian state. For u, w in L(psi) we have {u, w} = 0, which says that u^dag and w are orthogonal as coefficient vectors.
In particular u and u^dag cannot both lie in L(psi) for u nonzero, since {u, u^dag} is a positive multiple of the squared norm of u. So C^{4n} is the orthogonal sum of L(psi) and its adjoint. An orthonormal basis of L(psi), suitably scaled, gives operators d_1, ..., d_2n with {d_k, d_l} = 0 and {d_k, d_l^dag} = delta_kl.
Then psi is the vacuum of these 2n modes, which is the unique ground state of the quadratic Hamiltonian sum_k d_k^dag d_k. So the two notions agree.

**Lemma 1.** (a) If psi is Gaussian and <vac|psi> is nonzero, then psi = c exp((1/2) sum A_kl a_k^dag a_l^dag)|vac> for a complex antisymmetric 2n x 2n matrix A and c nonzero, where a_k runs over all 2n modes.
(b) If Q is a complex quadratic form in the Majorana operators, then exp(Q) maps Gaussian vectors to Gaussian vectors.

*Proof.* (b) exp(Q) c_a exp(-Q) is a linear combination of the c_b, and this linear map is invertible. So L(exp(Q)psi) is the image of L(psi).
(a) Suppose L(psi) contains a nonzero u = sum u_k a_k^dag. Choose w = sum w_k a_k with {w, u} = 1. Then psi = (uw + wu)psi = u w psi, and <vac|u = 0, so <vac|psi> = 0, a contradiction.
So the projection of L(psi) to the span of the a_k is injective, hence bijective, and L(psi) has a basis d_k = a_k - sum_l A_kl a_l^dag. From {d_k, d_l} = 0 follows A_lk = -A_kl.
Put T = exp((1/2) sum A_kl a_k^dag a_l^dag). Since T a_k T^{-1} = d_k, the vector T^{-1}psi is annihilated by all a_k, so it is a multiple of |vac>. QED

Order the modes a_1, b_1, a_2, b_2, and so on. For a set S of sites, A[S] is the principal submatrix on both modes of every site of S, and Pf is the Pfaffian with Pf(empty) = 1.
Expanding the exponential, the amplitude of the vector in (a) on the basis string S is c Pf(A[S]).

**Proposition 2.** P psi is proportional to |G> for some Gaussian psi if and only if there is a complex antisymmetric A with

  (1)  Pf(A[S]) = (-1)^{e(S)} for every set S of sites.

*Proof.* If P psi is proportional to |G>, then <vac|psi> is nonzero, because the amplitude of |G> on the empty string is nonzero. Lemma 1(a) gives A, and comparing amplitudes gives (1).
Conversely exp((1/2) sum A_kl a_k^dag a_l^dag)|vac> is Gaussian by Lemma 1(b), and after normalization it is a physical pure Gaussian state by the remark above. QED

Call A a *solution for G* if (1) holds. Claim 1 of the checker tests this dictionary exactly in the Fock space for 1, 2 and 3 sites (Majorana relations, qubit operators, Pfaffian amplitudes).

## 2. Reduction to three graphs

**Proposition 3.** The set of graphs that have a solution is closed under vertex-minors and isomorphism.

*Proof.* Isomorphism is clear. Deletion of v: restrict A to the other sites. Condition (1) for the sets S without v is condition (1) for G - v.
Local complementation at v: let N be the neighbourhood of v and U = exp(-i(pi/4) X_v) prod_{w in N} exp(i(pi/4) Z_w). The state |G> is fixed by all K_u = X_u Z_{N(u)}, and these determine it up to a scalar.
First, exp(i(pi/4)Z) X exp(-i(pi/4)Z) = -iXZ and exp(-i(pi/4)X) Z exp(i(pi/4)X) = -iXZ. So U K_v U^dag = K_v, and U K_u U^dag = K_u when u is neither v nor in N.
For w in N, U K_w U^dag = (-iX_wZ_w)(-iX_vZ_v) Z_{N(w) minus v} = -X_wZ_w X_vZ_v Z_{N(w) minus v}. Multiply on the right by K_v = X_v Z_N and use X_vZ_vX_v = -Z_v. The result is
X_w Z_v Z_T, where T is the symmetric difference of N(w) minus v and N minus w. This is the operator K_w of the graph G*v obtained by complementing the edges inside N. So U|G> is proportional to |G*v>.
Now exp(i t X_v), exp(i t Z_w) are the restrictions of exp(t c_{v,1}c_{v,4}), exp(t c_{w,3}c_{w,4}). These commute with every D_j, hence with P, and by Lemma 1(b) they preserve Gaussian vectors.
So if P psi is proportional to |G>, there is a Gaussian psi' with P psi' proportional to |G*v>. Proposition 2 gives a solution for G*v. QED

By Bouchet's theorem it remains to show that W5, BW3 and W7 have no solution. By Proposition 3 each of them may be replaced by a locally equivalent graph. Let C5 be the cycle 0,1,2,3,4 and let
C5 + N_5 + N_6 + ... be the graph where site 5 is added with neighbourhood N_5 among the earlier sites, then site 6 with neighbourhood N_6, and so on.

- W5 = C5 + {0,1,2,3,4}.
- B7 = C5 + {0,1} + {0,1,3} becomes BW3 after local complementation at 5.
- B8 = C5 + {0,1} + {0,1,2} + {0,1,3,4,5} becomes W7 after local complementations at 4, 5, 6 in this order.

Claim 1 of the checker verifies these identifications with explicit isomorphisms.

## 3. All solutions for the five-cycle

In this section the sites are 1,...,5 (they are 0,...,4 in the program) with edges 12, 23, 34, 45, 51. Put J = [[0,1],[-1,0]] and write the 2 x 2 blocks as A_ij = q_ij J. Condition (1) for one site says A_ii = J, so q_ii = 1.
Antisymmetry means q_ji = adj(q_ij), where adj(q) = J q^T J^{-1} is the adjugate.

**Gauge.** For g_i in SL(2,C) the replacement q_ij -> g_i q_ij g_j^{-1} multiplies A on both sides by a block-diagonal matrix and its transpose, with blocks of determinant 1. So all Pf(A[S]) stay the same.

**Trace formulas.** For generic blocks,

- (T2) Pf(A[ij]) = 1 - det q_ij.
- (T3) Pf(A[ijk]) = 1 - (sum of the 3 determinants) + tr(q_ij q_jk q_ki).
- (T4) Pf(A[ijkl]) = 1 - (sum of the 6 determinants) + (sum over the 4 triples of the traces in (T3)) + (sum over the 3 perfect matchings of the product of the two determinants)
  - (sum over the 3 four-cycles of tr(q q q q) along the cycle).

These are identities of polynomials with integer coefficients. The checker expands both sides for four generic sites (claim 2).

**Consequences for a solution of the five-cycle.** (T2) gives det q_ij = 2 on edges and 0 on non-edges. (T3) gives tr(q_ij q_jk q_ki) = 4 if the triple contains two edges, and 0 if it contains one edge.
Every triple of the five-cycle is of one of these two kinds.

*Gauge choice.* Take g_1 = 1 and then g_2, g_3, g_4, g_5 one after the other such that q_12 = q_23 = q_34 = q_45 = sqrt(2) 1. This is possible because these blocks have determinant 2. Put H = q_51.
What is left is a common g in SL(2,C), acting by conjugation on all blocks. Triples 123, 234, 345 give tr q_31 = tr q_42 = tr q_53 = 2. So q_13 = 2P, q_24 = 2R, q_35 = 2P' with
matrices P, R, P' of trace 1 and determinant 0. Conjugate R to diag(0,1). What is left are the diagonal matrices diag(s, 1/s), which multiply every (1,2) entry by s^2 and every (2,1) entry by s^{-2}.

*Triples with one edge.* 124: tr(R q_41) = 0, so (q_41)_22 = 0, and det q_41 = 0 gives (q_41)_12 (q_41)_21 = 0. So q_41 = sqrt(2) M with M = [[a,b],[0,0]] (type A) or M = [[a,0],[b,0]] (type B).
245: tr(R q_52) = 0, so in the same way q_52 = sqrt(2) N with N = [[c,d],[0,0]] or [[c,0],[d,0]]. 134: tr(PM) = 0. 235: tr(P'N) = 0.

*Left half.* Write P = [[x,y],[z,1-x]] with x(1-x) = yz. Apply (T4) to the path 1,2,3,4. The determinants sum to 6, the triples to 4 + 4 + 0 + 0, the matchings to 4, and the value must be -1. So the three four-cycle traces sum to 8. They are
tr(q_12q_23q_34q_41) = 4 tr M = 4a, tr(q_12q_24q_43q_31) = 8 tr(R(1-P)) = 8x, and tr(q_13q_32q_24q_41) = 8 tr(PRM), which is 0 for type A and 8yb for type B. So

- type A: a/2 + x = 1, xa + zb = 0, x(1-x) = yz.
- type B: a/2 + x + yb = 1, xa + yb = 0, x(1-x) = yz.

If b is nonzero, scale it to b = 1 with diag(s,1/s).

- Type A, b = 1. Then a = 2(1-x), z = -2x(1-x), and x(1-x)(1+2y) = 0. So one of these holds. **A1**: x = z = 0, a = 2, y free. **A2a**: x = 1, a = z = 0, y free. **A2b**: y = -1/2, x free, a = 2(1-x), z = -2x(1-x).
- Type B, b = 1. Then y = -ax, a(1/2 - x) = 1 - x and x(1-x) = -axz. If x = 0 then a = 2, y = 0 and z is free (**B1**). If x is nonzero then 1 - x = -az, so a(1/2 - x + z) = 0.
  If a = 0 then x = 1, y = 0 and z is free (**B2a**). Otherwise z = x - 1/2. With t = 1 - 2x the middle equation is a t = 1 + t, so t is nonzero and a = 1 + 1/t, x = (1-t)/2, y = (t - 1/t)/2, z = -t/2 (**B2b**).
- b = 0. Then M = [[a,0],[0,0]] for both types, and a/2 + x = 1, xa = 0, x(1-x) = yz. If a = 0 then q_41 = 0, which contradicts tr(q_45q_51q_14) = 4 (triple 451). So a = 2, x = 0 and yz = 0. **Z1**: z = 0, y free. **Z2**: y = 0, z free.

*Right half.* Apply (T4) to the path 2,3,4,5. The four-cycle traces are 4 tr N, 8 tr(P'(1-R)) = 8 P'_11 and 8 tr(R P' N) = 8 tr(N^T P'^T R). Also tr(P'N) = tr(P'^T N^T). So the pair (M, P) = (N^T, P'^T) satisfies exactly the equations of the left half.
In the case d = 0 the triple 512 replaces the triple 451, since tr(q_51q_12q_25) = 4 rules out q_52 = 0.
So (N^T, P'^T) is in one of the same eight families, up to the scaling by a diagonal matrix. If the scaling was already used on the left, the right half carries a free nonzero scale d in place of the normalization b = 1.

*Finite systems.* This gives 8 x 8 = 64 cases. In each case the unknowns are at most one parameter on each side, the scale d if both halves have b nonzero, the inverses of t and d where they occur, and the four entries of H. The conditions are all 31 equations (1).
To stay in Q(i), conjugate sites 2 and 4 by diag(zeta^{-1}, zeta) with zeta = exp(i pi/4). This is a gauge transformation. It turns sqrt(2) 1 into diag(1+i, 1-i) or diag(1-i, 1+i), and all coefficients are then in Q(i).

**Lemma 4 (claim 2).** Every solution for the five-cycle is gauge equivalent to one of 97 explicit matrices with entries in Q(i).

*Proof.* By the case analysis above and the complete solution of the 64 systems by the procedure `solve`, described now. QED

The 97 matrices are pairwise gauge-inequivalent. The traces of q_ij q_jk ... along the 4-cycles and 5-cycles of sites do not change under a gauge transformation, and the checker finds 97 different exact vectors of these traces. This fact is not needed for the exclusion.

**Why `solve` is complete.** It takes polynomials over Q(i) and returns all their common complex zeros. It uses only these steps.
1. Replace the list by its reduced row echelon form, or enlarge it by products of its members with variables. The new list has the same common zeros.
2. If the list contains a nonzero constant, there are no zeros.
3. If it contains a polynomial of degree one, solve it for a variable and substitute.
4. If linear algebra finds a nonzero polynomial in one variable v in the span of the list, find all its roots and branch over them. The roots are guessed numerically and then certified: exact division must split the squarefree part completely into linear factors over Q(i).
5. If no step applies up to the degree bound, or if a variable stays free, it raises an error and the check fails.

No error occurs in any call. So all systems are zero-dimensional or empty, and the returned lists are complete.

## 4. Adding one site

Let A be a solution for a graph G on n sites, and let G+ be G with one more site v with nonempty neighbourhood N(v). A solution for G+ that restricts to A has the form B = [[A, C], [-C^T, J]] with C = (-x^T, -y^T). Here x, y in C^{2n} are the two new rows. Put W = x^T y - y^T x, that is W_pq = x_p y_q - y_p x_q.

**Lemma 5.** Pf(B[S+v]) = Pf(A[S] - W[S]) = Pf(A[S]) - sum over p < q in S of s_pq Pf(A[S] without p, q) W_pq, where s_pq = (-1)^{q-p+1} with p, q counted inside S (modes).

*Proof.* A congruence by a unitriangular matrix turns B[S+v] into the direct sum of A[S] + C J^{-1} C^T and J. Since J^{-1} = -J, C J^{-1} C^T = -C J C^T = -W, and Pf J = 1. This is the first equality.
The expansion Pf(A' + W') = sum over T of signs times Pf(A'[T]) Pf(W'[complement of T]) and Pf(W'[T']) = 0 for |T'| >= 4 (W has rank at most 2) give the second one. QED

So the conditions (1) for the sets S+v are *linear* equations in the entries W_pq:

  (2)  sum over p < q in S of s_pq Pf(A[S] without p, q) W_pq + (-1)^{e(S+v)} - (-1)^{e(S)} = 0 for every nonempty S.

Besides (2), W must satisfy the Pluecker relations W_pq W_rs - W_pr W_qs + W_ps W_qr = 0, which say that W has the form x^T y - y^T x. W is not zero because N(v) is not empty. A nonzero W of this form determines (x, y) up to SL(2,C),
which is the gauge group of the site v. So the solutions for G+ over A, up to gauge at v, are the W that satisfy (2) and the Pluecker relations. A gauge transformation of A carries solutions over A to solutions over the transformed matrix, so one representative A per gauge class is enough.

**Certificates.** The system (2) has no solution if and only if there are numbers lambda_S with sum lambda_S (linear part of (2) for S) = 0 and sum lambda_S (constant of (2) for S) = 1. By Lemma 5 such numbers give the identity

  (3)  sum over nonempty S of lambda_S ((-1)^{e(S+v)} - Pf(B[S+v])) = 1 for all rows x, y.

For a solution B every bracket is 0, so (3) shows at once that A has no extension to G+.

## 5. The three obstructions

**W5 (claim 3).** For each of the 97 matrices of Lemma 4 and N(v) = {0,1,2,3,4}, the checker finds lambda with (3). So W5 has no solution.

**BW3 (claim 4).** For N(5) = {0,1}, the procedure `solve` applied to (2) and the Pluecker relations over the 97 matrices gives exactly 129 solutions for C5 + {0,1} up to gauge, all over Q(i), and pairwise gauge-inequivalent.
(Some of the 97 have no extension.) For each of the 129 and N(6) = {0,1,3} there is a lambda with (3). So B7 has no solution, hence BW3 has none.

**W7 (claim 5).** Over the same 129 matrices, N(6) = {0,1,2} gives exactly 65 solutions for C5 + {0,1} + {0,1,2}. For each of them and N(7) = {0,1,3,4,5} there is a lambda with (3). So B8 has no solution, hence W7 has none.

All matrices and all lambda are stored in `runs/certificates.json`. The program `src/cross_check.py` checks them with separate code.

**What rests on what.** The completeness of the three lists (97, 129, 65) is established only by the case analysis of Section 3 and the procedure `solve` in `verify.py`. The program `src/cross_check.py` checks that the listed matrices are solutions and that the certificates are valid. It does not check completeness.
There is numerical evidence for completeness, which is not part of the proof. For the five-cycle, a random-start enumeration on the locally equivalent fan K1+P4 gave exactly the Gram matrices of the 97 solutions. For the two extension steps, `src/enumerate_extensions_numerical.py` found exactly the stored 129 and 65 solutions, for every parent matrix.

## 6. Proof of the main theorem

Suppose P psi is proportional to |G> and G is not a circle graph. By Proposition 2, G has a solution. By Bouchet's theorem G has W5, BW3 or W7 as a vertex-minor, so by Proposition 3 one of these graphs has a solution. This contradicts Section 5. QED

The proof never uses that psi is normalized or has a physical covariance matrix. It holds for every complex antisymmetric A.

## 7. Proof of the corollary

*One invertible matrix.* Every invertible 2 x 2 matrix is a scalar times a product of matrices exp(t X), exp(t Z) with complex t, because iX and iZ generate the Lie algebra sl(2,C) and SL(2,C) is connected. As in Proposition 3 these are restrictions of
exponentials of complex quadratic forms that commute with P. So by Lemma 1(b) the set of vectors P psi with psi Gaussian is closed under invertible matrices at single sites.
(Claim 1 of the checker also tests an explicit form: 1 + beta |0><1| at site v turns A into (1 - AK)^{-1}A, where K is beta J on the block of v and zero elsewhere, whenever 1 + beta A_{av,bv} is nonzero.)

*General case.* Let G be a circle graph and let M = prod M_v with M|G> = c|G'>, c nonzero. No M_v is zero. Let R be the set of v for which M_v has rank one, M_v = |alpha_v><beta_v|. Then |G'> is a product of the |alpha_v>, v in R, and a state on the other vertices.
A vertex of a graph state is in a pure state only if it is isolated, so all vertices of R are isolated in G', and the rest of the state is proportional to |G''> with G'' = G' - R. Choose invertible matrices T_v with <beta_v| = <0|T_v for v in R, and put T_v = M_v for the other v.
By the forward direction (arXiv:2510.05557) |G> is proportional to some P psi. By the first part prod T_v |G> is proportional to P phi with phi Gaussian. Its component with all sites of R in the state |0> is proportional to |G''> on the other sites, so it is not zero.
The amplitude of |G''> on the empty string is nonzero, so <vac|phi> is nonzero and Lemma 1(a) gives a matrix A for phi. Restrict A to the sites outside R. The amplitudes of the component are Pf(A[S]) with S disjoint from R, up to a common factor.
So G'' has a solution, and it is a circle graph by the main theorem. Adding isolated vertices keeps a graph a circle graph (add chords that cross nothing). So G' is a circle graph. QED

In a stochastic protocol of local operations and classical communication with one qubit per party, each branch acts as such a product of matrices. So a circle graph state is never converted, with any nonzero probability, into a graph state of a non-circle graph on the same parties.
This is a statement about graph states as outputs. That circle graph states cannot prepare every state is not presented as a new result here (see Section 8).
Outputs on a subset of the parties are covered too: replace each matrix C^2 -> C at a discarded site by |+> times that row vector.

## 8. What is known and what is new

- Known: the forward direction, and the matching-state case (arXiv:2510.05557, Section 2.3 and Theorems 5.12, 5.13). That paper says in Section 3 that graph states with circle-graph-forbidden vertex-minors "might necessarily contain non-Gaussianity in the fermionic representation". It proves no converse.
- Known: Bouchet's theorem, and that W5, BW3, W7 have no matrix representation of the associated multimatroid away from characteristic 2 (arXiv:1703.05960, Proposition 16). That statement is about ordinary matrices with one column per element, not about block Pfaffians.
- Known: closure of circle graph states under local Clifford operations with Pauli measurements, and under local unitaries (arXiv:2603.08847).
- Not claimed as new: non-universality of circle graph states. arXiv:2603.08847 notes that it would follow from SLOCC closure. According to search summaries, a Zenodo note (record 24800726, removed on 2026-12-18, text not read) claimed non-universality under local operations and classical communication by another argument, and treated closure among graph states as a separate question.
- New: the converse for arbitrary pure Gaussian states, the finite list for the five-cycle, the linear one-site extension with its certificates, and SLOCC closure.

## 9. What stays open

- A proof without a computer.
- Approximation. The theorem is about exact graph states. It gives no lower bound on the distance between a non-circle graph state and the set of projected Gaussian states.
- The least number of Gaussian terms (Gaussian rank) needed for W5, BW3 and W7.
