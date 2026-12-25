# Every real AME(4,6) tensor in the twenty sparse classes is isolated modulo O(6)^4

## 1. Setting and results

Labels run over 0,...,5 on each of four parties. Write Q for one of the two word sets P, P', and O for the other one. Tensors are scaled by
6√2, so an AME tensor w has three reshapings W_1, W_2, W_3 (36 by 36, for the splits 12|34, 13|24, 14|23) with W_k W_k^† = 2·1.
The scaling is a common factor and does not affect the question.

Let ψ_E be the vector with the entries ±1 on E of the source state (arXiv 2610.16673, Table 1. The signs are listed in `verify.py`).
For θ in R^Q put

  v_θ = ψ_E + √2 Σ_{x in Q} e^{iθ_x} e_x.

These are the two complex families (faces) of the source. If all e^{iθ_x} are ±1, then v_θ is real, and we call θ a sign pattern.
LU means a product of four unitaries of size 6. "Equivalent" means equivalent under LU maps and permutations of the parties.

**Theorem A.** Let Φ be a real tensor that is equivalent to v_θ for some θ in R^Q, Q = P or P'. Then there is r > 0 such that every real AME
tensor within distance r of Φ equals (O_1⊗O_2⊗O_3⊗O_4)Φ with O_j in O(6).

**Theorem B.** A member v_θ of either family is equivalent to a real tensor if and only if it is equivalent to one of the twenty real
representatives of the source (its Table 2).

**Corollary (answer to the question: yes).** Every real tensor in any of the twenty classes is isolated modulo O(6)^4, whatever its support.

Proof of the corollary. By Lemma 1 below, every real AME tensor with exact support E ∪ Q is LU equivalent to some v_θ. So every tensor in one of
the twenty classes is equivalent to some v_θ, and Theorem A applies. ∎

What was known: arXiv 2610.16673, Proposition 3, proves isolation when Φ itself has support exactly E ∪ P or E ∪ P'. Its Section VI says: "A
complex local unitary can map a real state to another real state without being orthogonal, so whether every real state of the 20 classes is
isolated modulo O(6)^{×4} is open."

"Checked in claim n" refers to exact computations in `verify.py`. They use integers, fractions, Gaussian integers and Z[√2]. Ranks are
bounded from below modulo the prime 2^31−1 (where √2 is 2^16) and from above by explicit kernel vectors.

## 2. Structure of the support (claim 1)

Checked facts, for Q = P and Q = P'.

- (F1) Every v_θ is AME. Each word of Q is alone in its row and column in each reshaping. The entries on E give an integer Gram matrix.
- (F2) Every word of E has exactly two entries in {1,2}. For a pair f of parties and the other pair g, there are exactly four label pairs (l,m)
  in {0,3,4,5}^2 on g for which E has words. For each of them the 2 by 2 block of signs on f is ± one of I, X, Y = [[0,1],[−1,0]], Z, and the four
  blocks are of the four different kinds. (Here Y is i times the usual Pauli matrix σ_y. We use this real version and call it a Pauli matrix too. Only its class up to a phase matters.) The label pairs of Q on g are the other twelve. We call the four pairs entangled, the twelve classical.
- (F3) Let A be a set of (party, label) pairs, with labels in {0,3,4,5}, such that every word of Q has at most one or all four of its pairs in A.
  There are 118 such sets. Either A is everything, or A consists of the four pairs of one word (12 sets), or A contains no
  full word and (each party has at most one label in A, or only one party has labels in A).
- (F4) The graph that joins the four pairs of each word is connected on all 16 pairs.

**Lemma 1.** A real AME tensor w (scaled as above) with exact support E ∪ Q is Dv_θ for a diagonal local unitary D and some θ.

This is contained in Proposition 2(b) of the source. We include a proof. A word of Q is alone in its row, so |w_x| = √2. All rows and columns
that meet E have squared norm 2. This linear system for the 48 numbers w_x^2 has rank 48 and the solution 1, so w_x = ±1 on E. Two different rows
(or columns) that meet E share 0 or 2 columns (rows), so orthogonality says that certain products of four signs equal −1. The sign patterns
that satisfy this form an affine space over F_2 of dimension 20 through ψ_E. For each of 20 basis vectors b of its direction space, the
system "the phases of a diagonal local unitary add up to b_x/2 modulo 1 on every x in E" is solvable. Products of such unitaries give every sign
pattern. So a diagonal local unitary D satisfies Dψ_E = w on E. Then D^{-1}w = v_θ for some θ. ∎

## 3. Product vectors of maximal overlap

**Lemma 2.** Let a, b, c, d be unit vectors in C^6. Then |v_θ(a,b,c,d)| ≤ √2, with equality if and only if a⊗b⊗c⊗d is a phase times e_x for a word x in Q.
(In normalized form the maximal overlap is 1/6.)

Proof. Let T = v_θ/√2. Its reshapings are unitary, so |T(a,b,c,d)| ≤ 1. Each e_x with x in Q gives 1. Assume equality. By Cauchy-Schwarz,
T^T(a⊗b) = ω·conj(c⊗d) with |ω| = 1, hence a⊗b = ω·conj(T)·conj(c⊗d), and the same for each of the other splits and for exchanged roles.

(i) Let x = (p,q,r,s) be a word of Q. It is alone in its row and column with an entry of modulus 1. So |a_p b_q| = |c_r d_s|, |a_p c_r| = |b_q d_s|,
|a_p d_s| = |b_q c_r|. If one of the four numbers is zero, these equations force at least two more to be zero, so at most one is nonzero. If all are nonzero,
multiplying two of the equations and dividing by the third shows that all four have equal modulus. So the set A of pairs (party, label) with a nonzero
coefficient is one of the sets of (F3).

(ii) Write a', b', c', d' for the parts in span{e_1,e_2}. Take parties C, D (every pair of parties is treated alike). For an entangled label
pair (l,m) on A, B, the row (l,m) of T is ±1/√2 times a block σ from (F2). So |a_l b_m| = |c'^T σ d'|/√2. The four vectors σ/√2 form an orthonormal
basis (Bell basis) of C^2⊗C^2.

(iii) Suppose A is everything. By (i) and (F4) all 16 coefficients have the same modulus, and it is not zero. So for every pair of parties the
four numbers |c'^T σ d'| are equal and nonzero. For Bloch vectors n of conj(c') and m of d', |c'^T σ d'|^2 = |c'|^2|d'|^2 (1 + n·R_σ m)/2, where R_σ is
diag(1,1,1), diag(1,−1,−1), diag(−1,1,−1), diag(−1,−1,1) for σ = I, X, Y, Z. Equality of the four numbers gives n_1m_1 = n_2m_2 = n_3m_3 = 0. Complex conjugation
only changes the sign of one coordinate. So the four Bloch vectors of a', b', c', d' are unit vectors in R^3 with pairwise disjoint coordinate
supports. This is impossible, since there are only three coordinates.

(iv) Suppose A is one of the other sets. Then for every pair of parties at most one label pair has a_l b_m ≠ 0. In the case of one full word this pair is
classical. So by (ii) at most one Bell component of c'⊗d' is nonzero. A nonzero product vector has rank 1 and a Bell vector has rank 2, so c'⊗d' = 0. This holds
for every pair of parties, so at least three parties have no part in span{e_1,e_2}, and all products a_l b_m over entangled pairs vanish.
Those three parties have labels in A, so "only one party has labels" is excluded, and each of the three has exactly one label, with modulus 1.
Take two of them. Their label pair has product of modulus 1, so it is not entangled. So it is classical, and the word of Q through it has two pairs in A, hence
all four. So A is the set of one word, all four moduli are equal to 1 by (i), and a⊗b⊗c⊗d is a phase times e_x. ∎

## 4. Local maps between v_θ and its conjugate (claim 2)

**Lemma 3.** Let S = S_1⊗S_2⊗S_3⊗S_4 be a local unitary with S v_θ = conj(v_θ) or S v_θ = v_θ. Then

(a) S_j e_l = (phase)·e_{π_j(l)} for l in {0,3,4,5}, where the bijections π_j map words of Q to words of Q, and S_j acts on span{e_1,e_2} as a
phase times a matrix V_j of the Clifford group (24 matrices up to phase). Moreover Sψ_E = ψ_E.
(b) If S_1,...,S_4 are all symmetric matrices, then all π_j are the identity, and there is σ in {I, X, Z} with V_j proportional to σ for all j. So
S e_x = χ_x e_x for every x in Q.
(c) If all π_j are the identity, then χ_x = c·(−1)^{s_σ(x)} for a phase c and a fixed pattern s_σ in {0,1}^Q that depends only on σ in {I,X,Y,Z}. For Q = P', all
four patterns are zero. For Q = P, s_I = 0 and s_X, s_Y, s_Z are not constant.
(d) If all π_j are the identity and S e_x = e_x for all x in Q, then for y in O the number S e_y = χ_y e_y depends only on σ.
It is 1 for σ = I.

Proof. (a) S maps the product vectors of maximal overlap of v_θ to those of its image. (S v)(a,b,c,d) = v(S^T a, ...), so the bijection is between the sets
of Lemma 2, up to conjugation, which does not change them. Both sets are the words of Q up to phases. Every label in {0,3,4,5} occurs at every party in some
word of Q. So S_j permutes the four lines of these labels, words go to words, and S_j preserves the orthogonal complement span{e_1,e_2}. The part of v_θ outside Q
is the real vector ψ_E, so Sψ_E = ψ_E. Compare blocks: for a pair f = (j,k), S sends the block σ of each entangled label pair to V_j σ V_k^T times a phase, and
this is again a block of ψ_E. By (F2), V_j σ V_k^T is proportional to a Pauli matrix for all four σ. With one fixed σ_0 this expresses V_k^T through V_j^{-1}, and it follows that
V_j τ V_j^{-1} is proportional to a Pauli matrix for all Pauli matrices τ. So V_j is in the Clifford group up to a phase. The same argument holds for every j.

For the rest there are finitely many cases. There are 12 tuples (π_1,...,π_4) of bijections of {0,3,4,5} that map words to words, and V_1 is one of 24. Then V_2, V_3, V_4 are
determined up to phase by the blocks. Claim 2 runs through all 12·24 cases in Gaussian integers. For each face the block conditions are solvable up to phases
in 4 cases with trivial π, 12 cases with π of order 2, and 32 cases with π of order 3.

(b) If S_j is symmetric, π_j is an involution or trivial, and V_j is symmetric. In each of the 12 cases with π of order 2, exactly one of V_1,...,V_4 is antisymmetric
and three are symmetric. An antisymmetric V_j ≠ 0 is not symmetric, so these cases are excluded. In the four cases with trivial π one finds
V_1 = V_2 = V_3 = V_4 = σ with σ in {I, X, Y, Z}, up to phases. Y is antisymmetric, so σ is I, X or Z.

(c) Let y be the vector of the 20 phases of S (four labels and one block phase for each party), in units of a full turn. The 24 block conditions read My = b
modulo 1, with an integer matrix M and b depending only on σ. Two solutions for the same σ differ by a solution of My = 0 modulo 1. The phase of a word x is N_x·y with
an integer row N_x. For all x, x' in P ∪ P', N_x − N_{x'} is an integer combination of the rows of M (checked with the Smith form). So the difference of two
solutions gives all words in P ∪ P' the same phase. One exact solution for each σ gives the stated patterns.

(d) By the last argument, the phase of y in O relative to that of a word of Q depends only on σ. For σ = I take the identity. ∎

Remark. The local unitary with e^{iα} on e_0,e_3,e_4,e_5 and e^{−iα} on e_1,e_2 at each party fixes ψ_E and multiplies every word of P ∪ P' by e^{4iα}. So θ can be shifted by a
common constant within a class.

## 5. Real forms

**Lemma 4.** Let v be a tensor and U a local unitary such that Φ = Uv is real. Put S_j = U_j^T U_j. Then S_j is a symmetric unitary and Sv = conj(v). If v is real, so that Sv = v,
let R_j be a symmetric unitary square root of S_j that is a polynomial in S_j. Then Rv is real, and Φ = (O_1⊗...⊗O_4)Rv with O_j in O(6).

Proof. Φ = conj(Φ) gives Uv = conj(U)conj(v), and conj(U_j)^{-1} = U_j^T, so Sv = conj(v). R_j exists by the spectral theorem and interpolation, and it is symmetric because S_j is.
So conj(R_j) = (R_j^T)^† = R_j^{-1}. Then conj(Rv) = R^{-1}v = R^{-1}Sv = Rv. The matrix O_j = U_j R_j^{-1} is unitary, and
O_j^T O_j = R_j^{-1} S_j R_j^{-1} = 1. So conj(O_j) = O_j and O_j is real orthogonal. ∎

(This is the standard description of real points in a complex orbit through the cohomology of the stabilizer. See arXiv 2201.11777, Theorem 4.1.)

**Proof of Theorem B.** The representatives are members of the families and real, so one direction is clear. For the other direction, let v_θ be equivalent to a real tensor. Permutations of the
parties keep a tensor real, so we may assume that Φ = Uv_θ is real with U local. By Lemma 4, S_j = U_j^T U_j are symmetric and Sv_θ = conj(v_θ). By Lemma 3(b,c),
S e_x = c(−1)^{s_σ(x)} e_x on Q with σ in {I,X,Z}. Comparing coefficients, c(−1)^{s_σ(x)} e^{iθ_x} = e^{−iθ_x}. So θ_x = γ + (π/2)s_σ(x) + πn_x with a constant γ and
integers n_x. By the remark after Lemma 3 we may take γ = 0. If s_σ = 0, then θ is a sign pattern. This covers Q = P' and also σ = I. For Q = P and σ in {X, Z}, claim 3 checks one explicit local map with a party
permutation (stored in `certificate.json`) that fixes ψ_E, permutes the words of P up to phases, and sends every sign pattern to a pattern (π/2)s_σ + π(integers), up to a common constant. It induces an injective map between two sets of 2^11
patterns (taken modulo a common constant), so it is a bijection. So v_θ is equivalent to a sign pattern.

It remains to show that every sign pattern is equivalent to a representative. Modulo a common sign there are 2^11 patterns on each face. The certificate contains three maps for each face that
fix ψ_E and act on these patterns. Claim 3 checks each map exactly, computes the orbits, and finds 8 orbits for P and 12 for P'. Each orbit contains exactly one of the 20 representatives. ∎

## 6. The linearization at the representatives (claim 4)

Let v be one of the twenty representatives and V_k its reshapings. For w = v + u, the AME equations are L(u) + G(u) = 0 with

  L(u) = (V_k U_k^† + U_k V_k^†)_k,  G(u) = (U_k U_k^†)_k,

where U_k are the reshapings of u. L is linear over R. Since v is real, for u = a + ib with real a and b

  L(u) = J(a) + iK(b),  J(a) = (V_k A_k^T + A_k V_k^T)_k (real symmetric),  K(b) = (B_k V_k^T − V_k B_k^T)_k (real antisymmetric).

Here A_k and B_k are the reshapings of a and b.

**Lemma 5.** ker L = u(6)^{⊕4}v + { i Σ_{x in Q} t_x v_x e_x : t real } + Ex. Here Ex = 0 for the classes 3 to 8 and 13 to 20. For the classes 1, 2, 9, 10, 11, 12, Ex is spanned over R by three
vectors w_1, w_2, w_3. Each w_k is either real or i times real, has entries ±1 (or ±i) on four words of O, and is zero elsewhere. The three sets of four words partition O. (All three are imaginary in the classes 1
and 9. Two are real and one is imaginary in the classes 2, 10, 11, 12.)

Proof. The right side lies in ker L. For the first two terms this holds because LU maps and changes of the word phases keep the AME equations, and for w_k it is an exact integer check. The real parts of the right side contain the 60 vectors from so(6)^{⊕4}
and the real w_k. Let ρ be the number of real w_k. The rank of these vectors is at least 60 + ρ. The imaginary parts contain Yv with Y in the real symmetric local generators, the word phases and the imaginary w_k. Their rank is at least 92 + ι, where ι
is the number of imaginary w_k. On the other side rank J ≥ 1296 − 60 − ρ and rank K ≥ 1296 − 92 − ι. All four lower bounds are ranks modulo a prime. So equality holds everywhere.
Count dimensions: dim ker L = (60 + ρ) + (92 + ι) = 152 + 3 = 155 for the six classes with extra lines. The first two terms of the right side have dimensions 60 + 81 = 141 and 12, and they share the common phase
direction of the remark after Lemma 3. So their sum has dimension at most 152. Since Ex has dimension at most 3, it has dimension 3 and it meets the sum of the first two terms only in 0. ∎

The dimension of ker L modulo the orbit directions is 11 or 14, as reported in the source. The three extra directions at class 1 are also described there.

**Lemma 6 (claim 5).** Let v be a representative of class 1, 2, 9, 10, 11 or 12, and let D_k = G(w_k). (a) For real c_k, G(Σ c_k w_k) = Σ c_k^2 D_k, and D_k is real diagonal. (b) For any two different indices k and l, D_k and D_l are linearly
independent modulo the image of J. (c) Let S be a local unitary with symmetric factors and Sv = v. On the four words of w_k it acts as a common sign s_k. Put ε_k = s_k if w_k is real and ε_k = −s_k if w_k is imaginary.
Then ε_k = −1 for at least one k.

Proof. (a) Different words of O never share a row or a column in a reshaping, so all cross terms vanish and only diagonal entries of modulus 1 occur. (b) The rank of [J | D_k | D_l] modulo the prime is rank J + 2. (c) By
Lemma 3, S is of type σ in {I, X, Z}, and S e_x = e_x on Q, because v_x ≠ 0. For Q = P this requires σ = I by Lemma 3(c). By Lemma 3(d) the action on O depends only on σ. Claim 5 evaluates it for each class and each allowed σ and finds the
statement. ∎

(The three D_k together are dependent modulo the image of J in the control computation modulo the prime. So (c) is needed for this argument. This fits the source, where the three directions come from curves of complex AME states.)

## 7. Proof of Theorem A

Permutations of the parties are orthogonal maps of the tensor space. They preserve reality, the AME property and the set of O(6)^4 orbits. By Theorem B we may therefore assume that Φ = Uv with v one of the twenty
representatives and U local. By Lemma 4, Φ = O·Rv with O in O(6)^4, S = R^2, Sv = v and S_j symmetric. Since O preserves everything, assume Φ = Rv.

*Real tensors in the frame of v.* A tensor h is real if and only if u = R^{-1}h satisfies conj(u) = Su, because conj(R) = R^{-1}. Let τ(u) = S^{-1}conj(u) and let F = {u : τ(u) = u} = R^{-1}(R^{1296}), a real vector space. Since conj(S) = S^{-1}, τ is an involution. The tensor Φ + h is AME if and only if
v + u is AME, that is L(u) + G(u) = 0.

*First order.* Claim: ker L ∩ F = R^{-1}so(6)^{⊕4}Φ + Ex_τ, with Ex_τ = {e in Ex : τ(e) = e}. Let u be in ker L ∩ F. By Lemma 5, u = Xv + iθv + e, where X is in u(6)^{⊕4}, iθv stands for i Σ_{x in Q} t_x v_x e_x, and e is in Ex. This decomposition need not be unique (the common phase direction lies in both of the first two terms). The averaging below does not use uniqueness, it works for any fixed choice of X, t and e. By Lemma 3(b), S fixes
each line of a word of Q, and S e_x = e_x since Sv = v. So τ(iθv) = −iθv. By Lemma 6(c), τ(w_k) = ε_k w_k, so τ preserves Ex. And τ(Xv) = S^{-1}conj(X)Sv. Taking the mean of u and τ(u) = u gives

  u = X'v + e',  X' = (X + S^{-1}conj(X)S)/2,  e' = (e + τ(e))/2 in Ex_τ.

Put X'' = RX'R^{-1}. From conj(R) = R^{-1} and conj(X') = SX'S^{-1} we get conj(X'') = R^{-1}SX'S^{-1}R = X''. So X'' is a real element of u(6)^{⊕4}, that is X'' is in so(6)^{⊕4}, and X'v = R^{-1}X''Φ. The reverse inclusion is clear. This proves the claim. By
Lemma 6(c), Ex_τ is spanned by at most two of the lines w_k.

*Slice.* Let T = R^{-1}so(6)^{⊕4}Φ. Choose a subspace M of F such that T ∩ (Ex_τ + M) = 0, F = T ⊕ N with N = Ex_τ ⊕ M, and M ∩ ker L = 0. This is possible: by the claim ker L ∩ F = T + Ex_τ, and T ∩ Ex_τ = 0 because T lies in u(6)^{⊕4}v and Ex meets this space only in 0 (last step of the proof of Lemma 5), so M can be any complement
of ker L ∩ F in F. The map (g,n) → g(Φ + Rn) from O(6)^4 × N to the real tensors has a surjective derivative at (1,0). So every real tensor close enough to Φ is g(Φ + Rn) with g near 1 and n in N near 0. If it is AME, then L(n) + G(n) = 0. It
remains to show that n = 0 is the only small solution in N.

*Second order.* Write n = e + m with e in Ex_τ and m in M. L is injective on M, so |m| ≤ C|L(m)| = C|G(n)| ≤ C'(|e| + |m|)^2 ≤ 2C'|e|^2 + 2C'|m|^2. For 2C'|m| ≤ 1/2 this gives |m| ≤ 4C'|e|^2. If Ex_τ = 0, then m = 0 and we are done. Otherwise let p be the
linear map that takes a triple of Hermitian matrices to its real part modulo the image of J. By the formula for L, p(L(m)) = 0. So p(G(e + m)) = 0. The difference G(e + m) − G(e) is bounded by a constant times |e||m| + |m|^2, that is by C''|e|^3 for small e. On the other hand e = c_k w_k + c_l w_l for two different
indices (one coefficient may be 0), and p(G(e)) = c_k^2 p(D_k) + c_l^2 p(D_l) by Lemma 6(a). By Lemma 6(b) its norm is at least δ(c_k^2 + c_l^2) ≥ δ'|e|^2 with δ' > 0. So δ'|e|^2 ≤ C'''|e|^3, and e = 0 for small e. Then m = 0. ∎

## 8. Remarks

1. *Number of real forms.* Claim 6 lists all symmetric S with Sv = v, up to scalars λ_j with product 1. There are 16 for each of the classes 1 to 8 and 48 for each of the classes 9 to 20. By Lemma 4, the LU orbit of a representative contains at most 16, respectively 48, real tensors modulo O(6)^4. (Such a rescaling changes Rv at
   most by a sign, and −1 is in O(6).)
2. *New cases.* For σ = X, 16 of the 48 forms Rv in each of the classes 9 to 20 do not have all of E in their support. The published proposition does not apply to these forms directly.
3. *A direct check.* Claim 6 builds all 704 real forms Rv and computes dim ker of the real linearization at Rv modulo a second prime, without Lemmas 5 and 6. It equals 60 plus the number of k with ε_k = 1 in all cases, that is 60 or 62.
4. *Self-conjugate members that are not real.* Let Q = P and θ_x = (π/2)s_Y(x). Then v_θ is LU equivalent to its complex conjugate, by a map of type σ = Y combined with the remark after Lemma 3. But v_θ is not equivalent to any real tensor. A real form would give, by Lemma 3(b,c), a relation 2θ = constant + πs_σ modulo 2π with σ in {I,X,Z}. Then s_Y + s_σ
   would be constant modulo 2. Type Y composed with type σ is of type Y, Z or X (for σ = I, X, Z) with the same product rule for the patterns, so s_{Yσ} would be constant with Yσ ≠ I. This contradicts Lemma 3(c).
5. *What is not covered.* Real AME(4,6) tensors that are not equivalent to a member of the two families. The complex families with support E ∪ P ∪ P' of the source are not treated either.
6. *Use of the source.* The proof uses the source only for the state, the word sets and the list of representatives. All facts about them that are needed are checked again.
