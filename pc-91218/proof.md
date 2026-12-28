# Four mutually unbiased qutrit bases are maximally incompatible

Throughout, c = (3+√5)/8 = 0.65450849... and L = (3+√5)/2 = 4c.

## 1. Statement

A POVM is a finite family of positive semidefinite 3×3 matrices with sum I = I_3. For four POVMs E_{a|x} (x = 1,...,4, a in a finite set A_x) let η_g(E) be the largest η in [0,1] for which there are matrices G_j, j in J = A_1×...×A_4, with

- G_j ⪰ 0 for every j, Σ_j G_j = I,
- Σ_{j: j_x=a} G_j ⪰ η E_{a|x} for every x and a.

**Theorem.** For every quadruple of qutrit POVMs, with any finite numbers of outcomes, projective or not, η_g(E) ≥ c. For the four mutually unbiased bases of the question η_g = c. So H_4^g(3) = inf_E η_g(E) = c, and the infimum is a minimum.

The parent is explicit up to a finite certificate. There is one function F of four rank-one projectors such that G_j = (weights)·F(Q_{j1},Q_{j2},Q_{j3},Q_{j4}) works for all quadruples at once (Section 5).

What is done by hand: Sections 2, 3, 5, 6 and the lemmas of Section 4. What is done by the program `verify.py` with exact arithmetic: positivity of five matrices over Q(√5) (Claim 1), two identities between finite linear combinations of graphs (Claims 2 and 3), and 81 characteristic polynomials (Claim 4). The theorem uses Claims 1 to 4 only. Claims 5 and 6 are tests.

## 2. Reduction to rank-one effects

**Lemma 1.** It is enough to prove η_g ≥ c for POVMs of the form E_a = w_a Q_a with w_a > 0 and Q_a a rank-one projector.

Proof. Let E_{a|x} be arbitrary. Write each nonzero effect by its spectral decomposition as E_{a|x} = Σ_k w_{ak} Q_{ak} with w_{ak} > 0 and Q_{ak} rank-one projectors. For each x the family (w_{ak} Q_{ak})_{(a,k)} is a POVM E'_{·|x} of the required form. Suppose G' is a parent of these four POVMs at the value c. For j = (a_1,...,a_4) put G_j = Σ_{k_1,...,k_4} G'_{(a_1 k_1),...,(a_4 k_4)}, where an empty sum (some E_{a_x|x} = 0) is zero. Then G_j ⪰ 0 and Σ_j G_j = I. The marginal at (x,a) is the sum over k of the marginals of G' at (x,(a,k)), so it is ⪰ c Σ_k w_{ak}Q_{ak} = c E_{a|x}. For a zero effect the condition reads 0 ⪰ 0. ∎

Such a family will be called a rank-one POVM. It satisfies

Σ_a w_a Q_a = I, Σ_a w_a = 3, (2.1)

the second equation being the trace of the first.

## 3. Graphs and three rules

**Graphs.** Let v_1,...,v_4 be unit vectors in C³ and Q_i = |v_i⟩⟨v_i|. A graph is a finite directed multigraph on the nodes 0,1,2,3,4. An edge (i,j) with i,j ≥ 1 stands for the number ⟨v_i|v_j⟩. An edge (0,j) stands for the column |v_j⟩ and an edge (i,0) for the row ⟨v_i|. At most one edge leaves node 0 and at most one enters it. The value g(v) of a graph is the product of all its numbers with the 3×3 matrix |v_b⟩⟨v_a| if (0,b) and (a,0) are present. If node 0 has no edges, or a loop (0,0), the matrix is I. A loop (i,i), i ≥ 1, equals ⟨v_i|v_i⟩ = 1 and is dropped.

A graph is balanced if every node has as many incoming as outgoing edges. The number deg_y(g) of outgoing edges at y is then called the degree at y. A phase change v_y → e^{iθ}v_y multiplies the value by e^{iθ(in−out)} = 1, so the value of a balanced graph is a function of Q_1,...,Q_4 only. The empty graph is the constant I. The graph with edges (0,1),(1,0) is Q_1.

All functions below are finite real linear combinations of balanced graphs. They are continuous functions of (Q_1,...,Q_4) with values in the complex 3×3 matrices.

**Null functions.** For y in {1,2,3,4} let W_y be the set of functions f(Q_1,...,Q_4) such that Σ_a w_a f(...,Q_a at place y,...) = 0 for every rank-one POVM (w_a Q_a) and all values of the other three arguments. For a set T of places let W_T = Σ_{y in T} W_y.

**Lemma 2 (POVM rule).** Let g be a balanced graph with deg_y(g) = 1, y ≥ 1, with incoming edge (u,y) and outgoing edge (y,w), u,w ≠ y. Let g' be the graph in which these two edges are replaced by the edge (u,w). Then g − g'/3 is in W_y.

Proof. The two edges contribute ⟨u|v_y⟩⟨v_y|w⟩ = ⟨u|Q_y|w⟩, where ⟨u| is ⟨v_u| for u ≥ 1 and an open row index for u = 0 (so ⟨u|Q_y|w⟩ is then a column or, if also w = 0, the matrix Q_y), and similarly for w. Nothing else in g depends on v_y. By (2.1), Σ_a w_a ⟨u|Q_a|w⟩ = ⟨u|w⟩, which is the contribution of the edge (u,w). It is 1 for u = w ≥ 1 and I for u = w = 0. Nothing in g' depends on v_y, so Σ_a w_a g'/3 = 3g'/3 = g'. The difference has sum zero. ∎

The graph g' is again balanced, and its degrees at the other nodes are the old ones, or lower by one if a loop at u = w was dropped. The rule can be repeated until no node of T has degree 1.

**Lemma 3 (DET rule).** Let b_1,...,b_4 be four different nodes of {0,...,4}, k_1,...,k_4 also, and let R be a multiset of edges. Then Σ_{σ in S_4} sgn(σ) [R ∪ {(b_t,k_{σ(t)}): t = 1,...,4}] = 0 as a function, provided that all these graphs are balanced graphs in the sense above.

Proof. For fixed row and column indices r and s, the value of the sum is the value of R times the determinant of the 4×4 matrix with entries β_t κ_{t'}, where β_t = ⟨v_{b_t}| (or ⟨e_r| if b_t = 0) are four rows and κ_{t'} = |v_{k_{t'}}⟩ (or |e_s⟩ if k_{t'} = 0) are four columns in C³. The entry for (0,0) is δ_{rs}, the matrix I, in agreement with the convention. The matrix is a product of a 4×3 and a 3×4 matrix, so its rank is at most 3 and its determinant is 0. ∎

This is the only place where the dimension three enters, apart from Σ_a w_a = 3.

**Averages.** For a permutation s of {1,2,3,4} and a function f let (f∘s)(Q_1,...,Q_4) = f(Q_{s(1)},...,Q_{s(4)}). For a graph g this is the graph with its nodes renamed by s. The adjoint of the value of a graph g is the value of the graph g^rev with all edges reversed. For a group S of permutations put

𝒜_S(f) = (1/(2|S|)) Σ_{s in S} (f∘s + (f∘s)†).

**Lemma 4 (AVERAGE rule).** 𝒜_S(g∘s) = 𝒜_S(g) for s in S, and 𝒜_S(g^rev) = 𝒜_S(g). If the set T of places is mapped to itself by S, then 𝒜_S(W_T) ⊂ W_T.

Proof. The first two statements are the invariance of the average over a group. For the third, f in W_y implies that f∘s is in W_{y'}, where y' is the place that s connects with y, and y' is in T. Since the weights w_a are real, f in W_y implies f† in W_y. ∎

We use S = S_4 with T = {1,2,3,4}, and S = S_3, the permutations fixing 1, with T = {2,3,4}. Write 𝒜_4 and 𝒜_3.

**Normal forms.** For a balanced graph g apply the POVM rule at the nodes of T as long as possible, say k times, and then take the smallest graph (in a fixed order) among all renamings by S and their reversals. Call the result n_T(g). By Lemmas 2 and 4,

𝒜_S(g) − 3^{−k} 𝒜_S(n_T(g)) is in W_T. (3.1)

**Lemma 5 (what an exact zero means).** Let f = Σ_g c_g g be a real combination of balanced graphs. Replace every g by 3^{−k} n_T(g). Do the same with a finite list of DET relations. If the vector obtained from f is a linear combination (over R) of the vectors obtained from the DET relations, then 𝒜_S(f) is in W_T.

Proof. Let f − Σ_i λ_i d_i = Σ_g a_g g be such that its vector of normal forms is zero, where d_i are the DET relations. As functions d_i = 0 (Lemma 3), so 𝒜_S(f) = Σ_g a_g 𝒜_S(g). By (3.1) this differs from Σ_g a_g 3^{−k(g)} 𝒜_S(n_T(g)) by an element of W_T, and the last sum is 𝒜_S applied to a combination with all coefficients zero. ∎

## 4. Sums of squares

**Amplitudes.** An amplitude is a matrix valued function A of the vectors v_1,...,v_4 of one of two types. In both types Π is a product of numbers ⟨v_i|v_j⟩, i,j ≥ 1.

- Type 1: A = Π |v_a⟩, a 3×1 matrix, a in {1,...,4}.
- Type 2: a 3×3 matrix with row index r and column index m. It is Π times a tensor made from the totally antisymmetric symbol ε_{xyz} as follows. If a = 0, one slot of ε is the index r. If a ≥ 1, the factor (v_a)_r is present instead. If b = 0, one slot of ε is the index m. If b ≥ 1, the factor (v_b)_m is present instead. The remaining slots of ε are contracted with complex conjugate vectors v̄_i from a list, so that all three slots are used. The order is r, m, list.

The charge of A at the node i is (number of factors v_i) − (number of factors v̄_i). A generator is a sum of one or two amplitudes with signs ±1. All amplitudes of one block have the same type and the same charges. (In a sum of two, the second is the first with two nodes of equal charge exchanged.)

**Lemma 6 (products).** Let A, A' be amplitudes of one block. Then A A'† is an integer combination of balanced graphs, found as follows. Take the edges (i,j) of Π, and the edge (j,i) for each edge (i,j) of Π'. For type 1 add the edges (0,a) and (a',0). For type 2 sum over the permutations p of three slots with sign sgn(p). Pair slot t of ε with slot p(t) of ε'. Two conjugate vectors v̄_i (from A) and v̄_j (from A') give the edge (i,j). A slot r of A gives a start 0, a slot r of A' gives an end 0. Factors (v_a)_r give (0,a) and factors conj (v_{a'})_r give (a',0). The index m is summed. It occurs once on each side and joins its two partners x and y to the edge (x,y), or gives the factor 3 if it is paired with itself.

Proof. For type 1 the statement is the definition. For type 2 use the determinant formula for a product of two ε symbols, ε_{x_1x_2x_3} ε_{y_1y_2y_3} = Σ_p sgn(p) δ_{x_1y_{p(1)}} δ_{x_2y_{p(2)}} δ_{x_3y_{p(3)}}. Contraction of v̄_i in a slot with the conjugate of v̄_j in the paired slot gives Σ_x conj((v_i)_x)(v_j)_x = ⟨v_i|v_j⟩. Pairing slot r with v_j gives (v_j)_r, the edge (0,j). Pairing r with r' gives δ_{rr'}, the loop at 0. The sum over m contracts the two objects that carry m, and Σ_m δ_{mm} = 3. The number of incoming minus outgoing edges at a node i ≥ 1 is the charge of A at i minus the charge of A' at i, which is zero. At node 0 one line enters and one leaves by construction. ∎

**Lemma 7.** Let A_1,...,A_n be the generators of a block and Φ = N Y Nᵀ with a real matrix N and a real symmetric positive definite matrix Y. Then Σ_{r,s} Φ_{rs} A_r A_s† is positive semidefinite for all unit vectors v_1,...,v_4.

Proof. Write Y = ZZᵀ and B_k = Σ_r (NZ)_{rk} A_r. The sum equals Σ_k B_k B_k†. ∎

**The certificate.** The file `certificate.json` has five blocks. The data N and Y have entries in Q(√5).

| block | role | type | charges at 1,2,3,4 | exchange, sign | generators | size of Y |
|---|---|---|---|---|---|---|
| A | parent | 1 | 1, 1, 0, −1 | 1↔2, + | 49 | 39 |
| B | parent | 1 | 1, 1, 0, −1 | 1↔2, − | 46 | 36 |
| C | parent | 2 | 1, 0, −1, −1 | 3↔4, − | 110 | 82 |
| D | residual | 1 | 0, 1, 1, −1 | 2↔3, + | 49 | 44 |
| E | residual | 2 | 0, 1, −1, −1 | 3↔4, + | 111 | 98 |

Let P be the sum of the expressions of Lemma 7 for the blocks A, B, C, and R the sum for the blocks D, E. Both are combinations of balanced graphs with coefficients in Q(√5) by Lemma 6. Both have positive semidefinite values once the five matrices Y are positive definite. Put

F = 𝒜_4(P), Ψ = 𝒜_3(R). (4.1)

Values of P and R are Hermitian, so F(Q_1,...,Q_4) = (1/24) Σ_{s in S_4} P(Q_{s(1)},...,Q_{s(4)}), and similarly for Ψ. Hence F ⪰ 0 and Ψ ⪰ 0 everywhere, and F is invariant under all permutations of its four arguments.

**Proposition 8 (computer check, exact).**

- (Y) The five matrices Y are positive definite. (Claim 1)
- (N) F − I/81 is in W_{1,2,3,4}. (Claim 2)
- (M) F − (c/27) Q_1 − Ψ is in W_{2,3,4}. (Claim 3)

How (N) and (M) are checked. For (N), the program forms the vector of normal forms of P − I/81 with T = {1,2,3,4} and S = S_4. For (M), S_4 is the disjoint union of four cosets of S_3, so that F = (1/4) Σ_z 𝒜_3(P_z), where P_z is P with the node z renamed 1 and the other nodes renamed 2,3,4 in some order. The program forms the vector of (1/4)Σ_z P_z − (c/27)Q_1 − R with T = {2,3,4} and S = S_3. In both cases it generates a list of 15690 DET relations, brings them to normal form, and solves them by exact Gaussian elimination over Q. Each pivot graph is then expressed through graphs that are not pivots, modulo the span of the relations. After this substitution every coefficient (a number p+q√5 with rational p and q) is exactly zero. So the vector is in the span of the relations, and Lemma 5 gives (N) and (M). No rank or completeness statement about the relations is needed. A list with missing relations could only make the check fail.

How (Y) is checked is described in Section 7.

## 5. The parent for every quadruple

By Lemma 1 let the four POVMs be w_{x,a} Q_{x,a} with rank-one projectors. For j = (j_1,...,j_4) define

G_j = w_{1,j_1} w_{2,j_2} w_{3,j_3} w_{4,j_4} F(Q_{1,j_1}, Q_{2,j_2}, Q_{3,j_3}, Q_{4,j_4}).

*Positivity.* The weights are positive and F ⪰ 0, so G_j ⪰ 0.

*Normalisation.* An element of W_y has zero sum against the weights of the POVM number y, so it has zero sum against the product of the four weights. By (N) and (2.1), Σ_j G_j = (1/81) I Σ_j w_{1,j_1}w_{2,j_2}w_{3,j_3}w_{4,j_4} = (3⁴/81) I = I.

*Marginals of setting 1.* Fix j_1 = a. Sum over j_2, j_3, j_4. The elements of W_2, W_3, W_4 have zero sum. By (M) and Σ_{j_2,j_3,j_4} w_{2,j_2}w_{3,j_3}w_{4,j_4} = 27,

Σ_{j: j_1=a} G_j = w_{1,a} ( c Q_{1,a} + Σ_{j_2,j_3,j_4} w_{2,j_2}w_{3,j_3}w_{4,j_4} Ψ(Q_{1,a},Q_{2,j_2},Q_{3,j_3},Q_{4,j_4}) ) ⪰ c w_{1,a} Q_{1,a} = c E_{a|1}.

*Other settings.* F is invariant under permutations of its arguments. Exchange the places 1 and x in the last argument. It gives the marginal condition for the setting x.

So G is a parent at the value c, and η_g ≥ c for every quadruple. Nothing was assumed about the outcome numbers, about different settings being different, or about projectivity. A one-outcome POVM {I} is covered through Lemma 1, for example by three orthogonal projectors. ∎ (lower bound)

## 6. The four mutually unbiased bases

This part was known (see the README). It is included to be complete. Let P_{a|x} be the twelve projectors of the computational basis and of the bases |v_{b,a}⟩ = 3^{−1/2} Σ_r ω^{br²+ar}|r⟩. For j in {0,1,2}⁴ let S_j = Σ_x P_{j_x|x}.

By Claim 4 (exact arithmetic in Q(ω)) 72 of the 81 matrices S_j have the characteristic polynomial x³−4x²+4x−1 = (x−1)(x²−3x+1), and the other 9 have x³−4x²+4x = x(x−2)². The largest roots are L = (3+√5)/2 and 2 < L. So S_j ⪯ L I for all j.

Let G be a parent at the value η, with marginals M_{a|x} ⪰ η P_{a|x}. Then

12η = η Σ_{x,a} tr(P_{a|x}²) ≤ Σ_{x,a} tr(P_{a|x} M_{a|x}) = Σ_j tr(S_j G_j) ≤ L Σ_j tr G_j = 3L.

So η ≤ L/4 = c. With Section 5, η_g = c for the four bases. Since η_g ≥ c for all quadruples, the infimum equals c and is attained. This proves the theorem. ∎

## 7. How the positivity of the matrices Y is certified

Each entry of Y is p + q√5 with rational p and q with one common denominator D > 0. The integer s = floor(√5·2^9000) is computed exactly by an integer square root, so s ≤ √5·2^9000 < s+1. For q ≥ 0 the numbers p·2^9000 + q s and p·2^9000 + q(s+1) bound (p+q√5)2^9000 from below and above. For q < 0 the two are exchanged. The lower bound is divided by D 2^{9000−220} and rounded down, the upper bound is rounded up. The program requires that the two integers l and h obtained in this way satisfy h − l ≤ 2, otherwise the claim fails. So the entry lies in [l, l+2]/2^220.

The matrix (l_{rs}) is scaled by a diagonal matrix with powers of two, 2^{e_r}, e_r ≥ 0, where e_r is shifted by a common integer s_0. This is a congruence, which does not change definiteness. The scaled lower bounds are integers W_{rs} = l_{rs}2^{e_r+e_s} in the unit 2^{−(220+2s_0)}, and the scaled true matrix differs from W entrywise by at most 2·2^{e_r+e_s} ≤ 2^{1+2 max e} units.

A floating-point Cholesky factor of W − μ, for a number μ > 0 near half of the smallest eigenvalue, is rounded to a matrix Γ with entries in 2^{−90}Z. From here on only integers are used. The program computes W − ΓΓᵀ − μI exactly, takes the largest row sum of absolute values, with the allowance 2^{1+2 max e} added to every entry, and requires that it is smaller than μ. Then the scaled true matrix is ΓΓᵀ + μI + E, where E is symmetric with largest absolute row sum smaller than μ. So the operator norm of E is smaller than μ, and the matrix is positive definite. The floating-point part only proposes Γ and μ. It has no influence on the correctness.

## 8. Format of the certificate

`scale` is an integer ρ and `pivot_denominator` an integer Δ. A block has the generators (sign, ket data, list of edges [i, j, multiplicity]), the nonzero entries of N as [row, column, p, q] for p+q√5, the lower triangle of ρY as integers, and a list of pivots [r, s, x, y, g]. At a pivot position the listed integer is 0 and the entry of Y is (x+y√5)/(gΔρ). There are 558 pivot positions in total. All other entries of Y are rational with denominator ρ = 10^10.

The certificate was found as follows. A semidefinite program over the coefficients of F and Ψ, with all charges of absolute value at most 2 and at most three edges in and out at each node of a product, has the optimal value c up to 2·10^−7 (numerically). At η = c equality holds at the four bases, which forces linear conditions on the range of each matrix Φ. The matrices N are bases of the allowed ranges. On the remaining face there is a strictly feasible point, found numerically. It was rounded, and the 558 pivot entries were then solved exactly from the linear system of the identities (N) and (M) by a p-adic method. None of these steps is used in the proof. The programs are in `src/`.

## 9. Remarks

- The sum over the three free settings uses only (2.1) for each of them. This is why one function F works for all outcome numbers.
- The theorem says nothing about uniqueness of the minimiser, and nothing about other dimensions or other numbers of settings. For three settings it gives the lower bound c by adding a trivial POVM. This is weaker than the known bound (4+√5)/9 ≥ 0.6928 from Eq. (47) of arXiv:2509.10381.
- Claim 5 of the program evaluates F from the definition of the amplitudes in floating-point arithmetic, without the graph rules, and tests all conditions on 37 quadruples. They include both orientations of the four bases, POVMs with up to nine outcomes, repeated settings and nearly equal settings. It is a test and not part of the proof.
- Claim 6 lists the negative controls. The value c + 10^−6 in place of c, one changed coefficient, no DET relations, a damaged matrix Y and a rescaled block are each rejected.
