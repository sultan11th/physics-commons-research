# The star maximises the first excited multiplicity of a two-body Ising thermometer

## 0. Statement

Let N >= 2 and H = sum_i h_i Z_i + sum_{i<j} J_ij Z_i Z_j with arbitrary finite real coefficients. Let E(s) be the energy of the configuration s in {+1,-1}^N. Assume that exactly one configuration has the minimum energy E_0. Let E_1 be the smallest energy above E_0, let Delta = E_1 - E_0 > 0, and let g_1 be the number of configurations with energy E_1. Put

  G_N = 2^(N-1) + N - 1.

**Theorem A (the conjecture).** g_1 <= G_N for every N >= 2 and every such H. The star of Abiuso et al. has g_1 = G_N, so the bound is sharp for every N.

**Theorem B (a whole window of energies).** At most G_N configurations have energy in the interval [E_1, E_0 + (4/3) Delta). For every N >= 3 the constant 4/3 is the largest possible: there is an H with one ground state for which G_N + 1 configurations have energy in the closed interval [E_1, E_0 + (4/3) Delta].

**Theorem C (all maximisers).** g_1 = G_N holds exactly for the Hamiltonians of Section 5. For fixed Delta there are 4 of them for N = 2, 24 for N = 3, and 2^N N(N+1)/2 for N >= 4. For N >= 4 they form two classes that differ by more than spin flips and permutations of spins: the star of Abiuso et al. and a second star with two central spins.

**Theorem D (low-temperature Fisher information).** Let F_T = Var_T(H)/T^4 be the temperature Fisher information of the Gibbs state (k_B = 1). For every H as above and every T <= Delta/2,

  F_T <= (Delta^2/T^4) e^(-Delta/T) [ G_N + (2^(N-1) - N) (16/9) e^(-Delta/(3T)) ].

Hence, at fixed N and Delta, the supremum of F_T over all such H divided by (Delta^2/T^4) e^(-Delta/T) tends to G_N as T -> 0.

Theorem A follows from Theorem B, since the level E_1 lies in the window. Theorem B follows from a statement about families of cuts (Theorem 1), which uses no energies.

## 1. Cuts, and the statement about families

Let V be a finite set with n >= 2 elements. A cut is an unordered pair {S, V\S} with S nonempty and S != V. We write cut(S) for it, so cut(S) = cut(V\S). There are 2^(n-1) - 1 cuts. A cut splits a set U if both S∩U and U\S are nonempty. It separates a and b if it splits {a,b}. S+U is the symmetric difference. Two sets S and U cross if the four sets S∩U, S\U, U\S and V\(S∪U) are all nonempty. Crossing does not change when S or U is replaced by its complement.

**Definition.** A family F of cuts of V is *free* if S, U crossing with cut(S), cut(U) in F implies that cut(S+U) is not in F.

Equivalent form: there is no partition of V into four nonempty parts P1, P2, P3, P4 with cut(P1∪P2), cut(P1∪P3) and cut(P2∪P3) all in F. To see this, take P1 = S∩U, P2 = S\U, P3 = U\S and P4 = the rest. Then S = P1∪P2, U = P1∪P3 and S+U = P2∪P3. Conversely every four-part partition arises in this way.

**Star families.** For a != b in V let F_ab consist of all cuts that separate a and b, and of all cuts cut({x}) with x in V.

For n >= 3, |F_ab| = 2^(n-2) + n - 2. There are 2^(n-2) cuts that separate a and b, and cut({a}), cut({b}) are among them. The n - 2 cuts cut({x}) with x not in {a,b} do not separate a and b. They are different from each other: cut({x}) = cut({y}) with x != y needs n = 2.

F_ab is free. A set {x}, or its complement, crosses nothing. So crossing S, U with cuts in F_ab both separate a and b. Then S+U contains both or none of a and b. Since S and U cross, S+U contains the disjoint nonempty sets S\U and U\S, and its complement contains the disjoint nonempty sets S∩U and V\(S∪U). Both sides have at least two elements, so cut(S+U) is not in F_ab.

**Theorem 1.** A free family F of cuts of an n-element set, n >= 2, has |F| <= 2^(n-2) + n - 2.

**Theorem 2.** Let n >= 3. A free family with |F| = 2^(n-2) + n - 2 is a star family F_ab.

## 2. Proof of Theorem 1

Induction on n. For n = 2 there is one cut and the bound is 1.

Let n >= 3 and assume the theorem for smaller sets. If F is empty there is nothing to prove. Otherwise some set U satisfies

 (1) cut(U) in F, |U| >= 2, U != V,

because one side of every cut has at least two elements when n >= 3. Choose U with (1) and with the smallest size k = |U|. So 2 <= k <= n-1. Put W = V\U, which is nonempty.

*Cuts in F that do not split U.* Contract U to one new element u. This gives a set V' = W ∪ {u} with n' = n-k+1 elements, 2 <= n' < n. The cuts of V that do not split U correspond one to one to the cuts of V'. Let F' be the family of cuts of V' that come from F. A partition of V' into four nonempty parts lifts to such a partition of V, so F' is free. By induction

 (2) |F'| <= 2^(n-k-1) + n - k - 1.

*Cuts in F that split U.* Such a cut is cut(A∪B) with A a nonempty proper subset of U and B a subset of W. The pairs (A,B) and (U\A, W\B) give the same cut, and no other pair does. So there are (2^k - 2) 2^(n-k) / 2 = 2^(n-1) - 2^(n-k) of them. The map cut(S) -> cut(S+U) sends (A,B) to (U\A, B). It is well defined on cuts, it is an involution, and it has no fixed point, since U\A != A and since (U\A, B) = (U\A, W\B) would force W to be empty. So the splitting cuts fall into 2^(n-2) - 2^(n-k-1) pairs.

- Let B be neither empty nor W. Then S = A∪B and U cross, with the four parts A, B, U\A and W\B. Since cut(U) is in F and F is free, cut(S) and cut(S+U) are not both in F. The pair has at most one member in F.
- Let B be empty or B = W. Then the pair is {cut(A), cut(U\A)}. Suppose both are in F. The sets A and U\A are smaller than U, so by the choice of U neither has two or more elements. Hence |A| = |U\A| = 1 and k = 2. For k = 2 there is exactly one pair of this kind, {cut({i}), cut({j})} with U = {i,j}.

Let e = 1 if k = 2 and cut({i}), cut({j}) are both in F, and e = 0 otherwise. Then F has at most 2^(n-2) - 2^(n-k-1) + e splitting cuts. With (2),

 (3) |F| <= 2^(n-2) + n - k - 1 + e.

For k = 2 the right side is at most 2^(n-2) + n - 2. For k >= 3 we have e = 0 and the right side is at most 2^(n-2) + n - 4. QED.

## 3. Proof of Theorem 2

For n = 3 the family consists of all three cuts, and this is F_ab for every pair a, b.

Let n >= 4, |F| = 2^(n-2) + n - 2, and take U as in Section 2. Equality in (3) forces the following.

 (a) k = 2, U = {i,j}, and cut({i,j}), cut({i}), cut({j}) are in F.
 (b) F' is a free family of maximal size on V' = R ∪ {m}, where R = V\{i,j} and m is the contracted element. Here |R| = n-2 >= 2.
 (c) For every X ⊂ R with X != ∅ and X != R exactly one of cut(X∪{i}), cut(X∪{j}) is in F.

**n = 4.** Let R = {x,y}. V' has three elements and F' has three members, so cut({x}) and cut({y}) are in F as well as cut({i,j}). By (c) with X = {x} exactly one of cut({x,i}), cut({x,j}) is in F. Say cut({x,j}) is not (the other case is the same with i and j exchanged). Then F consists of the four cuts of single elements and of the two cuts cut({x,i}), cut({x,y}) = cut({i,j}). Both separate x and j. So F ⊂ F_xj, and the sizes agree, so F = F_xj.

**n >= 5.** Assume the theorem for n-1. So F' = F'_ab for two elements a, b of V'. For X ⊂ R with X != ∅, R let t(X) in {i,j} be the element with cut(X∪{t(X)}) in F. Two rules hold.

 (T1) t(R\X) != t(X). Indeed cut((R\X)∪{i}) = cut(X∪{j}) and cut((R\X)∪{j}) = cut(X∪{i}).

 (T2) Let Y ⊂ R with cut(Y) in F, X∩Y != ∅, Y not a subset of X, and X+Y != R. Then t(X+Y) != t(X). Proof: put t = t(X) and S = X∪{t}. Then S∩Y = X∩Y is nonempty, S\Y contains t, Y\S = Y\X is nonempty, and the other element of {i,j} is outside S∪Y. So S and Y cross and cut(S+Y) is not in F. Here S+Y = (X+Y)∪{t}. The set X+Y contains Y\X, so it is nonempty, and it is not R. So t(X+Y) is defined and is not t.

*Case A: m is one of a, b.* Say m = a, so b is in R. Every Y ⊂ R with b in Y gives a cut of V' that separates m and b, so cut(Y) is in F.

Claim: t(Z) != t(X) whenever b is in Z ⊂ R, Z != R, X ⊂ R is nonempty, b is not in X, and X is not a subset of Z. Proof: apply (T2) to X and Y = X+Z. Y contains b, so cut(Y) is in F. X∩Y = X\Z is nonempty. Y is not a subset of X since b is in Y. X+Y = Z != R.

Take Z = {b}, which is not R since |R| >= 3. No nonempty X without b is a subset of {b}. So t(X) != t({b}) for all nonempty X ⊂ R without b. Now let b be in Z, Z != R. Choose x in R\Z. The claim with X = {x} gives t(Z) != t({x}), and t({x}) != t({b}). There are only two values, so t(Z) = t({b}). Name the elements so that t({b}) = i. Then the members of F are

- the cuts cut(Z∪{i}) with b in Z != R. They separate j and b.
- the cuts cut(X∪{j}) with b not in X != ∅. They separate j and b.
- cut({j}), which separates j and b, and cut({i}), the cut of a single element.
- the members of F'. They either separate m and b, and then they separate j and b, or they are cut({x}) with x in R.

So F ⊂ F_jb, and the sizes agree. Hence F = F_jb.

*Case B: a and b are both in R.* Let L = R\{a,b}, so |L| = n-4 >= 1. For Y ⊂ R that contains exactly one of a, b, cut(Y) is in F.

Suppose |L| >= 2 and choose l in L. Apply (T2) twice.

- X = {a,l}, Y = {a}∪(L\{l}). X∩Y = {a}, Y is not a subset of X, X+Y = L != R. So t(L) != t({a,l}).
- X = {a,b}, Y = {b,l}. X∩Y = {b}, Y is not a subset of X, X+Y = {a,l} != R. So t({a,l}) != t({a,b}).

Together t(L) = t({a,b}). But {a,b} = R\L, and (T1) says t(L) != t({a,b}). This is a contradiction.

So |L| = 1, n = 5, L = {l} and R = {a,b,l}. (T2) with X = {l}, Y = {a,l} has X∩Y = {l} and X+Y = {a}, so t({a}) != t({l}). In the same way t({b}) != t({l}). Name the elements so that t({l}) = j. Then t({a}) = t({b}) = i, and (T1) gives t({a,b}) = i, t({b,l}) = j, t({a,l}) = j. So the cuts of F that split {i,j} are those of {i}, {j}, {a,i}, {b,i}, {a,b,i}, {l,j}, {a,l,j} and {b,l,j} (some of these coincide). All of them except cut({j}) separate i and l. The members of F' are cut({i,j}), cut({l}), cut({a}), cut({b}), cut({a,l}) and cut({b,l}). Of these cut({a}) and cut({b}) are cuts of single elements and the others separate i and l. So F ⊂ F_il, and the sizes agree. Hence F = F_il. QED.

## 4. From energies to cuts. Proof of Theorems A and B

**Reduction.** Let s0 be the ground state. Write s_i = s0_i t_i and add a ghost spin with index 0 and t_0 = 1. Put V = {0,1,...,N}, n = N+1, K_0i = h_i s0_i, K_ij = J_ij s0_i s0_j. Then E(s) = sum_{i<j in V} K_ij t_i t_j. With w_ij = -2 K_ij and S = {i : t_i = -1},

 (4) E(s) - E_0 = c(S), where c(S) is the sum of w_ij over the pairs {i,j} separated by S.

Indeed exactly the terms with t_i t_j = -1 change, each by -2K_ij, when all t are set from +1 to the given values. The configurations s != s0 correspond one to one to the nonempty subsets S of {1,...,N}, and so to the cuts of V (take the side without 0). So c(S) >= Delta for every cut, and g_1 is the number of cuts with c(S) = Delta.

**Lemma 3.** For a partition of V into four nonempty parts,

 (5) c(P1∪P2) + c(P1∪P3) + c(P2∪P3) = c(P1) + c(P2) + c(P3) + c(P1∪P2∪P3).

Proof. Compare the coefficient of w_xy on both sides. If x, y are in the same part it is 0 on both sides. If x is in Pr and y in Ps with r, s in {1,2,3}, r != s, the left side counts the two unions that contain exactly one of Pr, Ps, and the right side counts c(Pr) and c(Ps). So it is 2 on both sides. If x is in Pr with r in {1,2,3} and y in P4, the left side counts the two unions that contain Pr, and the right side counts c(Pr) and c(P1∪P2∪P3). So it is 2 on both sides. QED. (This relation is in the problem statement.)

**Proof of Theorem B, upper bound.** Let F be the family of cuts with c(S) < (4/3) Delta. If F were not free, a four-part partition would have all three terms on the left of (5) below (4/3) Delta, so the left side would be below 4 Delta. The right side is at least 4 Delta. This is a contradiction. So F is free, and Theorem 1 with n = N+1 gives |F| <= 2^(N-1) + N - 1 = G_N. QED.

**Theorem A.** The cuts with c(S) = Delta are among those with c(S) < (4/3) Delta. So g_1 <= G_N. For the lower bound take b > 0 and H = b(N-3) Z_1 + b sum_{i>=2} (1+Z_1) Z_i. For s_1 = +1 with k positive leaves the energy is b(4k-N-1), and there are C(N-1,k) such configurations. For s_1 = -1 the energy is b(3-N), for all 2^(N-1) configurations. So the ground state is unique (s_1 = +1, k = 0), the gap is 4b, and the first excited level contains the N-1 configurations with k = 1 and the 2^(N-1) configurations with s_1 = -1. For k >= 2 the energy is higher. So g_1 = G_N. QED. (This model and its multiplicity are due to Abiuso et al.)

**Proof of Theorem B, sharpness.** Let N >= 3, n = N+1 >= 4 and Delta = 1. Choose different a, b, p, q in V and let M be the set of the other m = n-4 elements. Put

 w_ap = w_aq = w_bp = w_bq = w_pq = 1/3, w_ab = 1/3 - m/2, w_xa = w_xb = 1/2 for x in M, all other weights 0.

Let S be a side of a cut. Every x in M is separated from exactly one of a, b if S separates a and b. So for such S the elements of M contribute m/2 in total, and this cancels the term -m/2 in w_ab. What is left is the cut value of the complete graph on {a,b,p,q} with all weights 1/3, which is 1 for a cut into 1+3 and 4/3 for a cut into 2+2. If S does not separate a and b, take S to be the side without a and b. Then c(S) = |S∩M| + r, where r = 0, 1, 4/3 if S contains 0, 1, 2 of the elements p, q. So every cut has c(S) >= 1, and Delta = 1 is attained by cut({p}). The number of cuts with c(S) <= 4/3 is 2^(n-2) (all cuts that separate a and b) plus m (S = {x}) plus 3 (S = {p}, {q}, {p,q}). This is 2^(n-2) + n - 1 = G_N + 1. The Hamiltonian with K_ij = -w_ij/2 has a unique ground state with this spectrum. QED.

(For N = 2 there are only three excited configurations and G_2 = 3, so no window is too large.)

## 5. All maximisers. Proof of Theorem C

Let g_1 = G_N and n = N+1 >= 3. The family of cuts with c(S) = Delta is free (Section 4) and has the maximal size. By Theorem 2 it is F_ab for some a, b in V. This determines all weights.

- Let x, y be different elements outside {a,b}. For Y ⊂ {x,y} the cut of {a}∪Y separates a and b, so it has the value Delta. The combination c({a,x,y}) - c({a,x}) - c({a,y}) + c({a}) is 0 on one side and -2 w_xy on the other. So w_xy = 0.
- Let x be outside {a,b}. With the previous point, c({a,x}) - c({a}) = w_xb - w_xa. So w_xa = w_xb. Also c({x}) = w_xa + w_xb = Delta. So w_xa = w_xb = Delta/2.
- c({a}) = w_ab + (n-2) Delta/2 = Delta. So w_ab = (4-n) Delta/2 = (3-N) Delta/2.

Conversely, with these weights a cut that separates a and b has the value w_ab + (n-2) Delta/2 = Delta, and any other cut has the value |S| Delta, where S is the side without a and b. So all cut values are at least Delta, and exactly the cuts in F_ab have the value Delta.

So the maximisers are, up to spin flips s_i -> s0_i s_i, the following (with K = -w/2).

- **Class I**, the ghost spin is one of a, b and the other is the spin p:
  H = (Delta/4) [ (N-3) Z_p - (1+Z_p) sum_{r != p} Z_r ]. Flipping the leaves gives the star of Abiuso et al. with b = Delta/4.
- **Class II**, a and b are two spins p, q:
  H = (Delta/4) [ (N-3) Z_p Z_q - (Z_p+Z_q) (1 + sum_{r != p,q} Z_r) ].

In both forms the ground state is s = (+1,...,+1).

*Count at fixed Delta.* The pair (ground state, weights) determines H and is determined by H. There are 2^N ground states. The number of different weight systems is the number of different star families, since a weight system determines its family of minimum cuts and is determined by it.

- n = 3: one family. Total 4.
- n = 4: F_ab contains all four cuts of single elements and the two of the three cuts into 2+2 that separate a and b. So F_ab = F_cd for {c,d} = V\{a,b}, and there are 3 families. Total 24.
- n >= 5: the family F_ab contains cut({x,y}), x != y, exactly if one of x, y is in {a,b} and the other is not. (The cut of a pair is not the cut of a single element, because n-2 >= 3.) As a graph on V this is the complete bipartite graph between {a,b} and the other n-2 >= 3 elements. Its parts have different sizes, so it determines {a,b}. There are n(n-1)/2 families. Total 2^N N(N+1)/2.

*The two classes for N >= 4.* Flips and permutations of spins keep the number of nonzero two-spin couplings. It is N-1 in class I. In class II it is 2(N-2)+1 = 2N-3, since N-3 != 0. These are different for N >= 4. For N = 3 the classes coincide as sets, by F_ab = F_cd. QED.

**Proposition 4 (same spectrum).** At equal N and Delta all maximisers have the same spectrum: E_0 + Delta with multiplicity 2^(N-1), and in addition E_0 + k Delta with multiplicity C(N-1,k) for k = 0,...,N-1.

Proof. By the values computed above, the 2^(n-2) = 2^(N-1) cuts that separate a and b have the value Delta. The other configurations, with the ground state included, correspond to the subsets S of V\{a,b}, which has N-1 elements, and have the value |S| Delta. This does not depend on whether the ghost spin is in {a,b}. QED.

So the two-centre star is the star of Abiuso et al. with the vertices of V relabelled so that the ghost spin becomes a leaf. Its partition function, heat capacity and Fisher information are the same functions of T. It is a different set of couplings and fields and not a better thermometer.

## 6. Low temperature. Proof of Theorem D

Put x = Delta/T >= 2 and e(s) = (E(s)-E_0)/Delta. The Gibbs weights are p(s) = e^(-x e(s))/Z with Z = sum_s e^(-x e(s)) >= 1, because the ground state contributes 1. The variance is at most the second moment about any point, so

 Var_T(H)/Delta^2 <= sum_s p(s) e(s)^2 <= sum_{s != s0} e(s)^2 e^(-x e(s)).

The function u -> u^2 e^(-x u) is decreasing for u >= 2/x, and 2/x <= 1. Let A = e^(-x) and B = (16/9) e^(-4x/3) be its values at u = 1 and u = 4/3, so B <= A. By Theorem B the number m of configurations with 1 <= e(s) < 4/3 is at most G_N. Each of them contributes at most A. Each of the other 2^N - 1 - m excited configurations contributes at most B. So the sum is at most m A + (2^N-1-m) B <= G_N A + (2^N-1-G_N) B, and 2^N - 1 - G_N = 2^(N-1) - N. Multiply by Delta^2/T^4. This is the bound of Theorem D.

*The limit.* The bound shows that the limit superior of the scaled supremum is at most G_N. For the star with gap Delta, Z -> 1 as T -> 0. The first moment sum_s p(s) e(s) is O(e^(-x)), so its square times e^x tends to 0. The second moment times e^x tends to G_N, because all levels other than the first excited one have e(s) >= 2. So the star reaches G_N in the limit. QED.

The pointwise law F_T ~ g_1 (Delta^2/T^4) e^(-Delta/T) for one fixed H is known (arXiv:2606.25933). It does not give the statement about the supremum, because the next level of H can lie arbitrarily close to E_1. Theorem B removes this difficulty.

## 7. Which hypotheses are needed

- *One ground state.* With four ground states the bound can fail. H = -Z_1 - Z_2 - Z_1 Z_2 on N = 4 spins has first excited multiplicity 12 > 11 = G_4.
- *Two-body terms only.* H = -(Z_1+Z_2+Z_3+Z_1Z_2+Z_1Z_3+Z_2Z_3+Z_1Z_2Z_3) has one ground state and g_1 = 7 > 6 = G_3.
- The coefficients can be any real numbers. No graph structure, sign or size condition is used.

## 8. Relation to known results on cuts and splits

- *Facets.* A. Deza and M. Deza (1994, Theorem 5.1) show that a facet of the cut polytope on n vertices contains at most 3*2^(n-3) cuts, with equality for triangle facets. An inequality that is valid for the whole cut polytope is not our situation, because the empty cut (the ground state) violates c(S) >= Delta. Moreover no bound that holds for all facets can imply Theorem A for n >= 5: triangle facets reach 3*2^(n-3), and 3*2^(n-3) > 2^(n-2) + n - 2 for n >= 5.
- *Weakly compatible split systems.* In phylogenetics a cut is called a split. A split system is weakly compatible if no three of its splits induce the three splits 12|34, 13|24, 14|23 on some four elements. The cuts of P1∪P2, P1∪P3 and P2∪P3 do this on any four elements taken from the four parts. So every weakly compatible system is free. The converse fails, since our condition forbids only triples of the form S, U, S+U. Weakly compatible systems have at most n(n-1)/2 members (quoted in arXiv:2612.01710), while free families can have 2^(n-2) + n - 2.
- *Small cuts.* For nonnegative weights at most n(n-1)/2 cuts are below 4/3 of the minimum cut (Nagamochi, Nishimura and Ibaraki 1997, as quoted by Goemans 2001 and in arXiv:2609.10255). Theorem B is the counterpart for weights of any sign.

## 9. What the program checks and what rests on the proof

The theorems for all N rest on Sections 1 to 6. `verify.py` tests them. It finds all free families of maximal size for n = 3,...,6 by exhaustive branching. It tests the two counts of Section 2 on random maximal free families for n = 4,...,8. It enumerates the energies of all integer Hamiltonians in small boxes for N = 2, 3, 4 (for N = 4 all 5^10 with coefficients from -2 to 2) and of random and structured Hamiltonians up to N = 8. It checks the star, the two-centre star with its whole spectrum and the sharpness example at larger N. It checks Theorem D with interval arithmetic at sample temperatures.
