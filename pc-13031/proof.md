# Periods one and two determine a generic endomorphism of P^N

## 0. Statement

Everything is over the complex numbers. `M_d^N` is the moduli space of endomorphisms of P^N of degree d. For n >= 1 the n-spectrum of f is the multiset of the characteristic polynomials of D(f^n)(z) over the fixed points z of f^n, with multiplicity.

**Theorem A.** Let N >= 2 and d > N. There is a nonempty Zariski open set U in M_d^N such that, for [f] in U and any [g] in M_d^N, equality of the 1-spectra and of the 2-spectra of f and g implies [g] = [f]. For (N,d) = (2,3) equality of the 1-spectra is enough.

**Theorem B (the question).** For all N >= 2 and d >= 2 the multiplier spectrum is generically injective on M_d^N. The case d > N is Theorem A, which is new. The case d <= N is public issue #16411 and is cited, not proved here.

Theorem B follows from Theorem A for d > N and from public issue #16411 (gitchw) for 2 <= d <= N, where the 1-spectrum alone is shown to be enough.

**Notation.** m = N+1, V = C^m, r = d-1, S_k is the space of forms of degree k on V, h_k = dim S_k. A map f is written as F in V⊗S_d without common zero. For L in S_r the map F + Lx sends x to F(x) + L(x)x. We call the maps Lx *radial*. "General" means: in a suitable nonempty Zariski open set. Since finitely many conditions are imposed, they can be imposed together. A form of degree k pulled back from P^N is a section of O(kh).

The group GL(V) acts by conjugation. The scalar c acts by F -> c^(-r) F (or its inverse), so M_d^N is the quotient of the endomorphisms in V⊗S_d by GL(V). The tangent space of the orbit at F is *conj* = {[F,ξ] = DF(x)ξx - ξF(x) : ξ in gl(V)}.

**Standard facts used.**
- Bott's formula. H^q(P^n, Ω^p(k)) = 0 except for q = 0 and k > p, for p = q and k = 0, and for q = n and k < p - n (and O(k) with q = 0, k >= 0).
- Strong Lefschetz property (Stanley, Watanabe, see arXiv:1109.5718, Theorem 1.1). In R = C[x_1..x_n]/(x_1^(a_1)..x_n^(a_n)) multiplication by ℓ^k from R_i to R_(i+k) has maximal rank for a general linear form ℓ. Rescaling the variables shows this for ℓ = x_1+...+x_n. The Hilbert function is symmetric and unimodal with socle degree e = Σ(a_j - 1). Hence the map is injective if 2i+k <= e, surjective if 2i+k >= e, and bijective if 2i+k = e.
- The Baum–Bott formula on P^2 (see arXiv:0803.0703, Section 3.1, Theorem 13) and the global residue theorem. Both are used only for (N,d) = (2,3).

## 1. Fixed points

Let F have simple fixed points. There are s = (d^m - 1)/(d - 1) of them. Choose lifts x_i with F(x_i) = x_i (unique up to r-th roots of unity) and put X = {x_i}. Since DF(x_i)x_i = d x_i, the map DF(x_i) acts on V/x_i, and this action is D f at the fixed point. Put B_i = DF(x_i) - 1 on V/x_i. Simple means that all B_i are invertible.

**Lemma 1.1 (interpolation).** A form of degree k <= d that vanishes at all fixed points is zero.
*Proof.* Let Q = V⊗O/O(-1) on P^N. The section F mod x of Q(d) has zero scheme X, which has codimension N. The Koszul complex resolves I_X by ∧^i Q^∨(-id) = Ω^i(i-id), 1 <= i <= N. So H^0(I_X(k)) = 0 follows from H^(i-1)(Ω^i(k-ir)) = 0 for 1 <= i <= N. For i = 1 this is H^0(Ω^1(k-r)) with k-r <= 1, which is zero. For i >= 2 we have 0 < i-1 < N and i-1 ≠ i, so Bott's formula gives zero. ∎

**Lemma 1.2 (radial maps).** Let L be in S_r with 1+L(x_i) ≠ 0 for all i. Then F+Lx is an endomorphism, its fixed points are those of f, the new lifts are (1+L(x_i))^(-1/r) x_i, and B_i is replaced by B_i/(1+L(x_i)). If 1+L(x_i) = 0 for some i, then F+Lx is not an endomorphism.
*Proof.* (F+Lx)(x_i) = (1+L(x_i))x_i. If (F+Lx)(z) = 0 with z ≠ 0 then F(z) = -L(z)z, so z = c x_i for some i, and c^r = -L(z) = -c^r L(x_i). Conversely L(x_i) = -1 gives a zero. Fixed points of F+Lx are points with F(z) parallel to z. On V/x_i the derivative of F+Lx at x_i is DF(x_i) + L(x_i). At the lift cx_i with c^r = 1/(1+L(x_i)) it is (DF(x_i)+L(x_i))/(1+L(x_i)), and subtracting 1 gives B_i/(1+L(x_i)). ∎

**First order data.** Let H be in V⊗S_d. Along F+εH the lift x_i moves with velocity ẋ_i(H), where (DF(x_i)-1)ẋ_i = -H(x_i). Write C for the map that sends F to the ordered list of the characteristic polynomials of the B_i, locally near F. Write D for the same list with each polynomial taken up to the scaling B -> cB. So H lies in ker dD if for every i there is a number κ_i(H) such that the characteristic polynomial of B_i changes to first order like that of (1+εκ_i(H))B_i. The number κ_i(H) is unique if B_i is not nilpotent. Then ker dC = {H in ker dD : all κ_i(H) = 0}. Both kernels contain conj, with κ = 0. By Lemma 1.2 the radial map Lx lies in ker dD with κ_i(Lx) = -L(x_i) and ẋ_i = -L(x_i)x_i/r.

**Lemma 1.3.** Let all B_i be invertible and not nilpotent, and let the x_i span V and not lie in a union of two proper subspaces with zero intersection. Then conj has dimension m^2, rad = {Lx} has dimension h_r, and conj ∩ rad = 0.
*Proof.* If [F,ξ] = Lx, then at x_i we get (DF(x_i)-1)ξx_i = L(x_i)x_i, so ξx_i is parallel to x_i. All x_i are eigenvectors, so ξ is a scalar c by the assumption. Then [F,ξ] = rcF. If this equals Lx with c ≠ 0 then F is radial, which is impossible for an endomorphism with simple fixed points. So c = 0 and L = 0. ∎

**Lemma 1.4.** For general F the following holds.
(G1) The fixed points are simple, each DF(x_i) on V/x_i has N distinct eigenvalues, and tr B_i ≠ 0.
(G2) For all i ≠ k the set X minus {x_i, x_k} contains N+2 points in general position. Moreover X contains h_d points which are general in P^N with general lifts.
*Proof.* (G1) The set {(F,x) : x ≠ 0, F(x) = x} is an affine bundle over V minus 0, so it is irreducible. It maps to V⊗S_d with finite fibres over the maps with simple fixed points. The 1-jets of V⊗S_d at x are arbitrary up to Euler's relation, so the bad pairs form a proper closed subset, and they do not dominate V⊗S_d. (G2) General vectors z_1..z_(h_d) impose independent conditions on S_d, so there is exactly one F with F(z_a) = z_a for all a, and F runs through a dense set when the z_a vary, because the dimensions m·h_d agree and the fibres are finite. Moreover h_d >= N+4 for N >= 2, d >= 3. ∎

(G2) implies the hypothesis of Lemma 1.3.

## 2. The special map F_0 and its kernels

The family F_0 below, its normalization and the separation by characters are also used in public issue #16411 (Sections 3 and 4 of its proof) for d <= N. We need them for d > N and give full proofs.

Let A = (a_ij) be a general m×m matrix, A_i(y) = Σ_j a_ij y_j, and F_0 = (x_i A_i(x_0^r, ..., x_N^r))_i. In this section and in Section 3 we assume r >= 4 if N = 2, and r >= 3 if N >= 3.

**Fixed points of F_0.** For a nonempty S ⊂ {0..N} let A_S be the submatrix and u^S = A_S^(-1) 1. For general A all u^S_j are nonzero. The fixed lifts with support S are the x with x_j^r = u^S_j for j in S. This gives Σ_S r^(|S|-1) = s points, so all fixed points are simple.

**Derivative.** In the variables θ_j = log x_j (j in S) write F_i = x_i φ_i. At a fixed point with support S the matrix DF_0 is, after conjugation by diag(x), block triangular. Its block on S is 1 + N_S with N_S = (∂φ_i/∂θ_j) = r A_S diag(u^S), and its other diagonal entries are φ_l = A_l(u^S), l not in S. N_S has the eigenvalue r on the vector 1 (the direction x). So the eigenvalues of B are the other |S|-1 eigenvalues of N_S ("inside") and the numbers φ_l - 1 for l not in S ("outside"). For general A they are distinct and nonzero. This block form persists for deformations that vanish to the needed order, and the characteristic polynomial changes to first order through the diagonal blocks only.

**Characters.** The group (μ_r)^m acts by diagonal matrices and commutes with F_0. So V⊗S_d, conj, rad, ker dC and ker dD split into character spaces. The monomial x^b e_i has the character b - e_i mod r. Here |b - e_i| = r and only the entry i can be -1. Reducing mod r gives these classes.
- Type 0. The trivial class, spanned by x_i x_j^r e_i (m^2 monomials).
- Type 1. The class of e_k - e_i, i ≠ k, spanned by x_k x_j^r e_i (all j) and x_i^(r-1) x_k x_l e_l (l ≠ i). These are 2m-1 monomials, since the monomial with l = i is the first kind with j = i.
- Type 2. A vector q with 0 <= q_j <= r-1, |q| = r, which is not of the form (r-1)e_i + e_k. The class is spanned by x^q x_i e_i, all i. Here |supp q| >= 2. We call q *full* if all q_j >= 1. There are C(r-1,N) full q.
- Type 3. A vector p with 0 <= p_j <= r-1, |p| = 2r. The class is spanned by x^(p - r e_i) x_i e_i for i in I(p) = {i : p_i = r-1}. The class may be zero.

A deformation in the class χ has zero first order effect on the data at a point with support S unless supp χ ⊂ S, because the stabilizer of the point acts on the variation by χ. At points with support S ⊃ supp χ, equivariance reduces the conditions to one point for each S.

**First order formulas.** Let S ⊃ supp χ and let the deformation be φ_i -> φ_i + ε c_i t_i, where t_i is a monomial with exponent vector q^(i) in the θ_j. Then u̇ = -A_S^(-1)(c_i t_i)_(i in S), and
  Ṅ_S = Σ_(i in S) c_i t_i e_i (q^(i))^T + r A_S diag(u̇),  φ̇_l = c_l t_l + Σ_(j in S) a_lj u̇_j.
The vector 1 stays an eigenvector with eigenvalue r. So the inside data are the numbers tr(N_S^(k-1) Ṅ_S), 1 <= k <= |S|-1.

If u^S = 1 we write W = A_S, so W1 = 1. After scaling the coordinates every A with nonzero u^S has this form for a given S. Put v = W^(-1)c. For type 2 all t_i equal t = x^q, and
  tr(W^(k-1)Ṅ_S) = t f_k(v),  f_k(v) = q^T W^k v - r Σ_j (W^k)_jj v_j.   (2.1)
The condition of ker dD at this S is: inside f_k(v) = σ Σ' μ^k for 1 <= k <= |S|-1, where μ runs over the eigenvalues of W on C^S/1 and σ is a free number, together with φ̇_l = σ'(φ_l - 1), where σ' is the corresponding multiple of σ. Since N_S = rW, the scaling B -> (1+εσ')B changes tr N_S^k on C^S/1 by kσ' r^k Σ' μ^k.

**The matrices W_μ.** Let the base index be o in S and let μ_i (i in S, i ≠ o) be distinct, nonzero and general. Put W_oo = 1, W_oj = 0, W_io = 1-μ_i, W_ii = μ_i, and zero otherwise. Then W^k e_i = μ_i^k e_i and W^k e_o = e_o + Σ(1-μ_i^k)e_i. So (2.1) becomes
  f_k(v) = Σ_(i≠o) μ_i^k [ (q_i - r)v_i - q_i v_o ].   (2.2)
All dimension bounds below are semicontinuous in A. So for each class it is enough to check them at one matrix, as long as the equations used are regular there. The parameter space of A is irreducible and there are finitely many classes.

**Proposition 2.1.** For general A the kernels at F_0 are as follows.
(a) Type 0. ker dC = conj (dimension m), ker dD = conj + rad (dimension 2m).
(b) Type 2, q full. ker dC is a line spanned by w_q = x^q Σ c_i x_i e_i, and ker dD = <w_q, x^q x>. With A normalized by A1 = 1 and v_q = A^(-1)c we have Σ_i (r - q_i)v_(q,i) = 0.
(c) Type 2, q not full. ker dC = 0, ker dD = <x^q x> (radial).
(d) Type 3. ker dC = 0. ker dD = 0, except for N = 2 and p a permutation of (r-1, r-1, 2), where dim ker dD <= 1.
(e) Type 1. ker dC = conj (dimension 1). If N >= 3, then ker dD = conj + rad (dimension 2). If N = 2, then dim ker dD <= 3.

*Proof.* (a) At S = {j} the outside values are a_ij/a_jj, i ≠ j. So in ker dC all quotients a_ij/a_jj are constant to first order, and the deformation is a scaling of the columns of A. These are the deformations [F_0, x_i e_i]. In ker dD the vectors (a_ij/a_jj - 1)_i = ((a_ij - a_jj)/a_jj)_i are constant up to a factor for each j. This gives at most m more parameters, and the radial maps x_j^r x realize them.

(b) Only S = {0..N} matters. Take W_μ. By (2.2) and the Vandermonde determinant, f_1 = ... = f_N = 0 means (q_i - r)v_i = q_i v_o for all i ≠ o. This is a line, because q_i < r. The condition of ker dD gives (q_i - r)v_i - q_i v_o = σ for all i ≠ o, which is a plane. The radial map x^q x (c = 1, v = 1) lies in it with σ = -r ≠ 0. So both dimensions are upper bounds for general A. The lower bound for ker dC is the count of N equations in m unknowns. For the last statement write W = 1w^T + U with w^T 1 = 1 and U1 = 0. Then W^k = 1w^T(1 + U + ... + U^(k-1)) + U^k for k >= 1. The first summand has the form 1a^T, and q^T 1 a^T v - r Σ a_j v_j = 0. So
  f_k(v) = g_k(v), g_k(v) = q^T U^k v - r Σ_j (U^k)_jj v_j.   (2.3)
Let T^N - c_1 T^(N-1) - ... - c_N be the characteristic polynomial of U on C^m/1. Then U^N - c_1 U^(N-1) - ... - c_N has image in the line of 1, so it has the form 1a^T and contributes zero. Hence g_N - Σ_(k<N) c_(N-k) g_k = c_N Σ_j (q_j - r)v_j. For general A we have c_N ≠ 0, and the claim follows.

(c) Let T = supp q, 2 <= |T| <= N, and let l be outside T. Put S = T ∪ {l} and use W_μ on S with base o = l. Then u^S = 1. Moreover A_T = diag(μ), a_lj = 0 for j in T, u^T_j = 1/μ_j, and N_T = r·1. The equations at T which we use are the trace of the inside block and the outside value at l. Both are regular functions of A and are determined by the data for general A. Let c be in ker dD. At S we have q_l = 0. By the computation in (b) v = a v' + b 1 with v'_l = 1 and v'_i = -q_i/(r-q_i). So c_l = v_l = a+b and c_i = (1-μ_i)(a+b) + μ_i(b - a q_i/(r-q_i)) for i in T. At T (divide by x^q) the outside value gives c_l = σ_T(0 - 1), so σ_T = -(a+b). The inside trace is Σ_T (q_i - r)c_i, and it must equal σ_T r(|T|-1). Now Σ_T (q_i - r)c_i = b(r - r|T|) + a Σ_T(q_i - r + rμ_i) = -(a+b)r(|T|-1) + a r Σ_T μ_i. So a Σ_T μ_i = 0 and a = 0. Hence (c_i) for i in S is a multiple of 1 and σ_T is determined. For the remaining i outside S the value c_i is determined by the outside value at T. So dim ker dD <= 1, and the radial map attains it. It is not in ker dC, since its κ is not zero.

(d) Let T = supp p. Since p_i <= r-1 and |p| = 2r, we have |T| >= 3. Let S ⊃ T with a base o not in I = I(p). For i in I we have q^(i) = p - r e_i, whose entry i is -1. With W = W_μ and t_i = x^p (because x_j^r = 1) we get tr(W^(k-1)Ṅ_S) = x^p Σ_(i in I) c_i[ -μ_i^(k-1) - r μ_i^(k-1) ] = -(1+r)x^p Σ_(i in I) (c_i/μ_i) μ_i^k. The condition of ker dD gives -(1+r)c_i/μ_i = σ for i in I and 0 = σ for i in S minus I, i ≠ o. In ker dC we have σ = 0, hence c = 0.
If |I| <= |S|-2 for some such S, then σ = 0 and ker dD = 0. We have |I|(r-1) <= 2r. So |I| <= 2 for r >= 4, and |I| <= 3 for r = 3. If |I| <= 1, or |T| >= 4 and |I| <= 2, take S = T. If |T| = 3, |I| = 2 and N >= 3, take S = T ∪ {l}. If |T| = 3, |I| = 2 and N = 2, then p is a permutation of (r-1,r-1,2), ker dC = 0, and ker dD has at most the one parameter σ. If |I| = 3, then r = 3, p = (2,2,2) on T = I, and N >= 3. Take S = T ∪ {l} with base l. Then c_i = -σμ_i/(1+r). At T, as in (c), the outside value at l gives 0 = σ_T(0-1), so σ_T = 0. Here t_i = x^p/u^T_i = x^p μ_i, and the inside trace is -(1+r)x^p Σ c_i μ_i. It must vanish, so σ Σ_T μ_i^2 = 0 and σ = 0.

(e) Use the coordinates g_j (coefficient of x_k x_j^r e_i) and c_l (coefficient of x_i^(r-1)x_k x_l e_l). With t = x_k/x_i the deformation is φ_i -> φ_i + εt Σ_j g_j y_j and φ_l -> φ_l + εt c_l y_i, where y_j = x_j^r. So all equations have coefficients that are polynomials in r over Q when A is a rational matrix. Let N = 3. There are 7 unknowns and 4 scaling factors σ_S (S ⊃ {i,k}). `verify.py` computes, for an explicit integer matrix A, a 9×9 minor of the system of ker dD. It is a polynomial in r which is not zero at any integer r >= 2. So dim ker dD <= 2. Since conj and rad give two independent elements (rad has g_k = 0, and [F_0, x_k e_i] has g_k = a_ik - a_kk ≠ 0), equality holds. For N > 3 let J be a set of four indices that contains i and k. The data at S ⊂ J with outside values in J involve only the a_ab and the unknowns with indices in J, and they are the data of the case N = 3. So the restriction of an element of ker dD to J is a combination of conj and rad. For two sets J, J' the combinations agree, because conj and rad are independent on the common unknowns g_i, g_k, c_k. So ker dD = conj + rad. In ker dC the radial part vanishes, because its κ is not zero. Let N = 2. There are 5 unknowns and 2 factors. `verify.py` computes 4×4 minors in the same way for ker dC (4 equations, 5 unknowns) and for ker dD (4 equations, 7 unknowns). They give dim ker dC <= 1 and dim ker dD <= 3. ∎

**Corollary 2.2.** At F_0 we have ker dC = conj ⊕ W with W = <w_q : q full>, and
  dim ker dD = m^2 + h_r + C(r-1,N) if N >= 3,
  dim ker dD <= 9 + h_r + C(r-1,2) + 9 if N = 2.
*Proof.* Add the contributions. Every monomial of degree r is x_j^r (type 0), or x_i^(r-1)x_k (type 1), or of type 2, so rad is counted once. For N = 2 the excess over conj + rad is at most 1 for each of the 6 classes of type 1, at most 1 for each of the 3 exceptional classes of type 3, and 1 for each full q. ∎

## 3. Local injectivity and the number α

**Proposition 3.1.** Let d > N >= 2. For general F,
(R1) ker dC = conj, that is, C is an immersion on M_d^N near [F],
(R2) α := 2h_r + m^2 - dim ker dD is at least 2. For (N,d) = (2,3) it is at least 3.

**Proof of (R2).** The dimension of ker dD is upper semicontinuous. For N >= 3 (so r >= 3) Corollary 2.2 gives α >= h_r - C(r-1,N) = C(r+N,N) - C(r-1,N) >= C(r+N-1,N-1) >= 10. For N = 2 and r >= 5 it gives α >= (r+2)(r+1)/2 - (r-1)(r-2)/2 - 9 = 3r - 9 >= 6. For N = 2 and d = 3, 4, 5 see 3.4.

**3.2. Second order.** Let L_0 be in S_r and F_ε = F_0 + εL_0 x. By Lemma 1.2, D(F_0+δH+εL_0x) = D(F_0+δH). So ker dD is the same space K at F_ε and at F_0. For H in K the factor at the point i is (1+δκ_i(H))/(1+εL_0(x_i+δẋ_i(H))). So
  H in ker dC at F_ε  ⟺  κ_i(H)(1+εL_0(x_i)) = ε dL_0(x_i)(ẋ_i(H)) for all i.   (3.1)
Let K' be a graded complement of conj in K that contains rad and W. For small ε we have K = conj_ε ⊕ K', where conj_ε is the space conj at F_ε. So (R1) at F_ε is equivalent to: no nonzero H in K' satisfies (3.1). (R1) is an open condition. So if it fails for general F, there are ε_n -> 0 and unit vectors H_n in K' with (3.1). Pass to a limit H_0. Then κ(H_0) = 0, so H_0 is in K' ∩ ker dC = W and H_0 = Σ s_q w_q is not zero. (The intersection is graded. In the classes of types 0 and 1 it is zero, since there ker dC = conj. In the other classes ker dC is w_q or 0.) If there is no full q, this is a contradiction, and (R1) is proved.

Normalize A1 = 1. Then the lifts of full support are the x with x_j^r = 1 for all j, and functions on them split into characters. At such x we have ẋ_j(w_q) = -x^q v_(q,j) x_j / r. For a vector v let δ_v be the derivation with δ_v x_j = v_j x_j, so δ_v x^b = <v,b> x^b.

*Claim.* Let p be a class and let [.]_p be the component of a function on the full support points.
(i) If K has zero component in the class p, then [Σ_q s_q x^q δ_(v_q)L_0]_p = 0.
(ii) The same holds if p is a type 2 class that is not full.
*Proof.* (i) The component of κ(H_n) in the class p is zero. So (3.1) gives [κ(H_n)L_0]_p = [dL_0(ẋ(H_n))]_p. Let n -> ∞ and use κ(H_n) -> 0. (ii) By Proposition 2.1(c) the component of H_n in the class p is μ_n x^p x, with κ = -μ_n x^p. Compare (3.1) in the class p at the points with support supp p. There ẋ(H_n) -> ẋ(H_0) = 0, because w_q vanishes at points with a zero coordinate. So μ_n = o(ε_n). Then (3.1) at the points of full support gives the claim. ∎

**3.3. The case N >= 3.** Here r >= N+1. Let L_0 = ℓ^r with ℓ = Σx_j. For p with |p| = 2r and p_j <= r-1 and q full, the only monomial x^q x^b, |b| = r, in the class p is x^p itself. If such a monomial occurs, then p is full, and K is zero in the class p by Proposition 2.1(d). So by (i) Σ_q s_q x^q · rℓ^(r-1) η_q = 0 in C[x]/(x_j^r), where η_q = Σ_j v_(q,j)x_j. Write x^q = x_0...x_N x^(q'). The annihilator of x_0...x_N in C[x]/(x_j^r) is generated by the x_j^(r-1). So ℓ^(r-1) g = 0 in R' = C[x]/(x_j^(r-1)) with g = Σ s_q x^(q')η_q of degree r-N. The socle degree of R' is (N+1)(r-2), and 2(r-N)+(r-1) <= (N+1)(r-2) is equivalent to (N-2)r >= 1, which is true. So g = 0 in R', and g = 0 as a polynomial since r-N < r-1. For general A we have v_(q,0) ≠ 0 for all full q (true at W_μ with base 0, where v_(q,0) = 1). Let q be the largest full index in the lexicographic order with s_q ≠ 0. The monomial x^(q'+e_0) occurs in x^(q̃')η_(q̃) for q̃ ≠ q only if q̃' = q'+e_0-e_j with j ≠ 0, and then q̃ is larger than q. So s_q v_(q,0) = 0, a contradiction. This proves (R1).

**3.4. The case N = 2, r >= 5.** We choose A and L_0 such that (i) and (ii) force s = 0.

*Choice of v_q.* By (2.3) and the relation after it, for general A the line of v_q is the kernel of g_1 and Σ(r-q_j)v_j, and it depends only on U. Write U with off-diagonal entries a_ij and U_ii = -Σ_(j≠i)a_ij. Then g_1(v) = Σ_j G_j v_j with G_j = Σ_(i≠j)(q_i a_ij + (r-q_j)a_ji). Put c_j = r-q_j. So v_q = G × c (cross product), wherever this is not zero. Let U_0 have a_10 = 1, a_01 = -1 and all others zero. With j = q_2 we get G = (-j, j, 0) and v_q = j(c_2, c_2, -(c_0+c_1)), that is, v_q is proportional to (1, 1, -(r+j)/(r-j)). Let U_1 have a_01 = 1 and all others zero. It gives G × c = V_1 := (q_0c_2, -c_0c_2, c_0q_2). For U_0+eU_1 we have v_q = j c_2(1,1,-(r+j)/(r-j)) + eV_1. The injectivity that we prove is an open condition on A, so it is enough to prove it for these limit values of v_q with small e ≠ 0. (Every U with U1 = 0 occurs for some A with A1 = 1, and general A gives general U.)
For b with |b| = r and b_2 = k we get
  <(1,1,-(r+j)/(r-j)), b> = r(r-j-2k)/(r-j).   (3.2)

*Choice of L_0.* Let τ > 0 and
  L_0 = (x_0+x_1)^r + Σ_(2<=j<r/2) τ^(w(r-2j)) x_2^(r-2j) x_0 x_1^(2j-1) + τ^(w(r-2)) x_2^(r-2) x_1^2 + τ^(w(r-1)) x_2^(r-1) x_0.
The exponents w(k) are real numbers chosen below.

*Rows and columns.* Let Q_j = {q full : q_2 = j}, 1 <= j <= r-2. We use these equations. For exponent vectors p with |p| = 2r, equation E_p says that the coefficient of x^p in Σ s_q x^q δ_(v_q)L_0 is zero.
- P_l for 3 <= l <= r-2: all p with p_2 = l and p_0, p_1 <= r-1.
- P_2: the single vector (r, r-2, 2).
- P_(r-1): the p with p_2 = r-1 and 3 <= p_0 <= r-2.
- P_r: the p with p_2 = r and 2 <= p_0 <= r-2.
These equations follow from (i) and (ii). For l <= r-2 in the first item and for P_(r-1) the vector p is full, is not a permutation of (r-1,r-1,2), and K is zero in its class. Any q+b in the class of p has the same degree and is equal to p, since q+b >= 0 and p_j <= r-1. The vector (r,r-2,2) lies in the type 2 class (0,r-2,2) and those of P_r lie in the classes (p_0,p_1,0) with 2 <= p_0,p_1 <= r-2. If q+b lies in such a class, then q+b = p+rz with Σz_j = 0. We get z_j >= 0 where p_j < r. Where p_j = r we have (q+b)_j >= q_j >= 1, so z_j >= 0. Hence q+b = p.
The term of L_0 with x_2^k sends Q_j to P_(j+k). Call this block M_(j,l), l = j+k.

*Weights.* Let g(x) = sign(x)|x|^(1/2). Put α_j = β_j = g(2j-r) for 2 <= j <= r-2, w(0) = 0 and w(k) = 2k^(1/2) for the k = r-2j. Choose α_1 large, then β_(r-1) very negative, then β_r much more negative, and put w(r-2) = β_(r-1) - α_1 and w(r-1) = β_r - α_1. Multiply the unknowns s_q, q in Q_j, by τ^(α_j) and the equations in P_l by τ^(-β_l). Then the block M_(j,l) gets the factor τ^(e(j,l)) with e(j,l) = w(l-j)+α_j-β_l.
We claim that e(j,l) >= 0 for all blocks that occur, with equality exactly for (j,j) with 2 <= j <= r-2, for (j,r-j) with 2 <= j < r/2, for (1,r-1) and for (1,r).
For 2 <= j < l <= r-2 put x = 2j-r, y = 2l-r, k = l-j = (y-x)/2. We need g(y)-g(x) <= 2((y-x)/2)^(1/2), with equality only for x = -y. If x < 0 < y this is the strict concavity of the square root. If x and y do not have opposite signs, then |g(y)-g(x)| <= (y-x)^(1/2) < 2^(1/2)(y-x)^(1/2). For j = 1 and l <= r-2 we have e > 0 because α_1 is large. For j >= 2 and l = r-1, and for j >= 3 and l = r, we have e > 0 because β_(r-1) and β_r are very negative and these blocks have k <= r-3. For the block (2,r), which has k = r-2, we have e = β_(r-1)-α_1+α_2-β_r > 0 because β_r is much smaller than β_(r-1). The blocks (1,r-1) and (1,r) have k = r-2 and k = r-1, and e = 0.
So for τ -> 0 the system tends to the block diagonal system with these blocks:
 (I) Q_1 -> P_(r-1) ⊕ P_r,
 (II) Q_j ⊕ Q_(r-j) -> P_j ⊕ P_(r-j) for 2 <= j < r/2, with M_(r-j,j) = 0,
 (III) Q_(r/2) -> P_(r/2) if r is even.
If these are injective for some small e, then the system is injective for small τ > 0, so s = 0 and (R1) holds.

*Translation.* Let R = C[x_0,x_1]/(x_0^(r-1), x_1^(r-1)), with socle degree 2r-4. Write ∫ for the coefficient of (x_0x_1)^(r-2). Dividing by x_0x_1 (and by the power of x_2) identifies functions on Q_j with R_(r-j-2), a space of polynomials of degree at most r-3, and functions on P_l with R_(2r-l-2) for 3 <= l <= r-2. For e = 0 the block M_(j,l) is, up to the scalar (3.2) and the factor j c_2 that depends only on j, multiplication by the coefficient of x_2^(l-j) in L_0.

*(I).* The scalars (3.2) are nonzero, since r-1-2(r-2) = 3-r and r-1-2(r-1) = 1-r. Let s be in R_(r-3) and let both images vanish. The block to P_r is multiplication by x_0, and x_0^i x_1^(r-3-i) goes to p_0 = i+2. This lies in 2..r-2 for i <= r-4. So s = c x_0^(r-3). The block to P_(r-1) is multiplication by x_1^2, and x_0^(r-3) goes to p = (r-2, 3, r-1), which is in P_(r-1) because r >= 5. So c = 0.

*(III).* Here j = r/2 >= 3 and k = 0. The scalar is r ≠ 0, and the map is ℓ^r : R_(j-2) -> R_(3j-2) with ℓ = x_0+x_1. Since (j-2)+(3j-2) = 2r-4, it is bijective.

*(II).* Let K_j be the kernel of ℓ^r : R_(r-j-2) -> R_(2r-j-2). The scalars for k = 0 are nonzero. By the Lefschetz property this map is surjective and ℓ^r : R_(j-2) -> R_(r+j-2) is injective. So dim K_j = (r-j-1)-(j-1) = r-2j. The pairing ∫ identifies R_(r+j-2) modulo ℓ^r R_(j-2) with the dual of K_j, since the annihilator of ℓ^r R_(j-2) in R_(r-j-2) is {t : ℓ^r t = 0}.
First let j >= 3. The block system is injective if the map K_j -> R_(r+j-2)/ℓ^r R_(j-2) given by M_(j,r-j) is injective. (Here is the case of small e ≠ 0. The kernel K_j(e) and the image of the block (r-j,r-j) have constant dimension near e = 0, because the two diagonal blocks have maximal rank at e = 0. So both depend continuously on e. If M_(j,r-j) vanishes at e = 0, then it is e times a fixed matrix, because v_q is linear in e, and we may divide it by e. So injectivity for the limit at e = 0 gives injectivity for small e ≠ 0.) This map is the bilinear form B(s,t) = ∫ c(s) g s t on K_j × K_j with g = x_0x_1^(2j-1) and with scalars that are discussed now.
 *Degrees.* Let deg_0 be the degree in x_0. A nonzero s in K_j has deg_0 s >= j-1. Otherwise s = x_1^(r-2j)s'' with s'' of degree j-2. Then ℓ^r s'' = 0 in C[x_0,x_1]/(x_0^(r-1), x_1^(2j-1)), whose socle degree is r+2j-4 = (j-2)+(r+j-2). So multiplication by ℓ^r is bijective from degree j-2 to degree r+j-2, and s'' = 0. Since deg_0 s <= r-j-2 and dim K_j = r-2j, there is a basis s_0, ..., s_(r-2j-1) of K_j with deg_0 s_a = j-1+a.
 *The form.* The product g s_a s_b contributes to ∫ only through monomials whose x_0-degrees add up to r-3. Since deg_0 s_a + deg_0 s_b = 2j-2+a+b, the form is zero for a+b < r-2j-1. For a+b = r-2j-1 it is the product of the leading coefficients and the scalar of the leading monomial.
 *Scalars, j ≠ r/3.* By (3.2) with k = r-2j the scalar is a nonzero multiple of 3j-r, which is not zero. So B is antitriangular with nonzero antidiagonal entries, and it is nondegenerate.
 *Scalars, j = r/3.* Now M_(j,2j) vanishes at e = 0, and M_(j,2j)/e is given by V_1. For q in Q_j and b = (b_0,b_1,j), with c_2 = 2j, c_0 = 3j-q_0 and b_0+b_1 = 2j, we get <V_1,b> = 2jq_0b_0 - 2j(3j-q_0)b_1 + (3j-q_0)j^2 = 3j^2(q_0+j-2b_1). For the fixed g we have b_1 = 2j-1. Let x_0^(a_0) be the x_0-part of the monomial of s that belongs to q, so q_0 = a_0+1. The scalar is 3j^2(a_0+3-3j). For the leading monomial of s_a we have a_0 = j-1+a with 0 <= a <= j-1, and a_0+3-3j = a+2-2j <= 1-j < 0. So B is again antitriangular with nonzero antidiagonal entries.
Now let j = 2. Then r >= 5. Here P_2 is one equation φ(s) = 0, where φ(s) is a nonzero multiple of the coefficient of x_0^(r-1)x_1^(r-3) in the polynomial ℓ^r s, s in R_(r-4). Let K' be its kernel in R_(r-4). The map is injective if B is nondegenerate on K' × K_2. We have φ(x_1^(r-4)) = r times a nonzero number, so K' has dimension r-4 and contains no nonzero s with deg_0 s = 0. So K' has a basis with deg_0 = 1, ..., r-4, as has K_2, and the argument above applies without change (for r = 6 with j = r/3). This finishes the proof of (R1) for N = 2, r >= 5. ∎

**3.5. N = 2, d = 3, 4, 5.** Let p = 2^31 - 1. `verify.py` takes an explicit F with coefficients in F_p. It computes the coordinate algebra F_p[T]/(χ) of the fixed point scheme with χ squarefree of degree s. In this algebra it computes the linear equations of ker dC and ker dD. Result: rank dC = 21, 36, 54 = dim M_d^2, and dim ker dD - 9 = 9, 16, 24 for d = 3, 4, 5. Lift F to characteristic zero. The fixed point scheme is étale over the local ring, so the matrices reduce modulo p to the computed ones, and ranks can only be larger in characteristic zero. This gives (R1) and α >= 12-9 = 3, 20-16 = 4 and 30-24 = 6. ∎

## 4. Partners

Suppose that the set U of Theorem A does not exist for periods 1 and 2 (for period 1 if (N,d) = (2,3)). Let R ⊂ M×M, M = M_d^N, be the closed set of pairs with equal 1-spectra and 2-spectra (equal 1-spectra if (N,d) = (2,3)). Then the first projection of R minus the diagonal is constructible and dense. So there is an irreducible component Z of R which is not contained in the diagonal and whose first projection is dominant.

**Lemma 4.1.** Both projections of Z are dominant and generically finite.
*Proof.* Let σ be the 1-spectrum. By (R1) it is generically finite, so dim σ(pr_1 Z) = dim M. Since σ∘pr_1 = σ∘pr_2 on Z, pr_2(Z) has dimension dim M. For a general point ([f],[g]) of Z the map [g] is general, so σ is finite-to-one near [g], and the fibres of pr_1 on Z are finite there. The same holds for pr_2. ∎

Let z = ([f],[g]) be a general point of Z. Then f and g are both general, so all properties "for general F" hold for both, f and g are not conjugate, and Z is the graph of a local analytic isomorphism Θ from a neighbourhood of [f] to a neighbourhood of [g]. Let F and G be lifts. After moving z slightly there is a numbering of the fixed points y_i of G such that B_i^F and B_i^G have equal characteristic polynomials for all i on a whole neighbourhood of z in Z. (There are finitely many bijections, each gives a closed condition, and together they cover.) So C_G∘Θ = C_F and D_G∘Θ = D_F. Put
  A(F,G) = {L in S_r : there is L' in S_r with L'(y_i) = L(x_i) for all i}.
By Lemma 1.1 L' is unique. Write λ(L) = L'. The map λ : A(F,G) -> S_r is linear and injective.

**Proposition 4.2.** (a) dim A(F,G) >= α. (b) For small L in A(F,G) we have Θ[F+Lx] = [G+λ(L)y]. (c) For all L in A(F,G) such that F+Lx is an endomorphism, G+λ(L)y is an endomorphism with the same 1-spectrum, and (if (N,d) ≠ (2,3)) with the same 2-spectrum. (d) A(F,G) = {L : dΘ(Lx) is radial at G}.
*Proof.* (d) If dΘ(Lx) = L'y modulo conj, comparison of κ gives L(x_i) = L'(y_i). Conversely let L be in A(F,G). Then dC_F(Lx) = dC_G(λ(L)y), so dΘ(Lx) - λ(L)y is in ker dC_G = conj by (R1). (a) dΘ maps rad at F, modulo conj, into ker dD_G/conj, which has dimension 2h_r - α. This space also contains rad at G. Two subspaces of dimension h_r meet in dimension at least α. Use (d). (b) C_F(F+Lx) = C_G(G+λ(L)y) by Lemma 1.2, and C_G is locally injective on M by (R1). (c) By Lemma 1.2 the maps are endomorphisms under the same condition 1+L(x_i) ≠ 0. This defines an irreducible open subset of A(F,G). Equality of spectra is a closed condition and holds near 0 by (b). ∎

## 5. The surface of a map

Let Fl = {(p,q,ℓ) : p, q in ℓ, ℓ a line of P^N}. It is P(𝒰)×_Gr P(𝒰) for the tautological rank 2 bundle 𝒰 on Gr = Gr(2,V), and it is the blow up of P^N×P^N along the diagonal. Let h_1, h_2 be the hyperplane classes of p and q, η = c_1(𝒰^∨), H = h_1+h_2, and let Δ be the divisor p = q. The inclusion O(-h_2) -> 𝒰 -> 𝒰/O(-h_1) vanishes on Δ, so Δ = H - η. Let Fl~ = P(Sym^2 𝒰) be the quotient of Fl by the exchange of p and q. Its points are pairs c = (p+q, ℓ), which we regard as subschemes c of length two of ℓ.

For F in V⊗S_d restrict F to c and reduce modulo ℓ. This gives a section of the bundle 𝓔_d⊗(V/𝒰) on Fl~, where 𝓔_d has the fibre H^0(O_c(d)). Let S~_F be its zero scheme and S_F the preimage in Fl. So
  S_F = {(p,q,ℓ) : F(p), F(q) in ℓ} outside Δ.
It depends only on F modulo radial maps. Let Γ = S_F ∩ Δ.

**Lemma 5.1.** Let N >= 2, d >= 3 and F general. S_F and S~_F are smooth surfaces and Γ is a curve. No line is mapped into itself by f. The pullback of the canonical class of S~_F to S_F is aH + 3η with a = (N-1)(d-1)-3. If (N,d) ≠ (2,3), then the canonical class of S~_F is ample.
*Proof.* V⊗S_d generates the bundle 𝓔_d⊗(V/𝒰) of rank 2(N-1) on Fl~, on Fl, and on Δ, since S_d -> H^0(O_c(d)) is onto. These spaces have dimensions 2N, 2N and 2N-1. By Bertini's theorem the zero schemes are smooth of dimension 2, 2 and 1 or empty. They are not empty by Lemma 5.3. An invariant line gives (d+1)(N-1) conditions on F, and lines have 2(N-1) parameters, so a general F has none. On Fl the bundle has a filtration with quotients O(dh_1)⊗(V/𝒰) and O(dh_2-Δ)⊗(V/𝒰), so its first Chern class is (N-1)(dH-Δ)+2η. The relative canonical class of P(𝒰) over Gr is -2h+η. So K_Fl = -(N+1)η - 2H + 2η, and adjunction gives K_S = ((N-1)(d-1)-2)H + 2η. The map S_F -> S~_F is a double cover ramified along Γ = Δ|_S. So the pullback of the canonical class of S~_F is K_S - Γ = aH+3η. If (N,d) ≠ (2,3) and d >= 3, then a >= 0. The class η is ample on S~_F, because the map to Gr is finite: if infinitely many c in a line ℓ belong to S~_F, then F(p) is in ℓ for infinitely many p in ℓ, and ℓ is invariant. H descends to the class of the symmetric square of P^N, which is nef. So the canonical class is ample. ∎

**Curves.** For a fixed point x_i let E_i^1 = {p = x_i} and E_i^2 = {q = x_i} in S_F. Let Bl_i be the blow up of P^N at x_i with exceptional divisor E. It is the set of (q,ℓ) with x_i, q in ℓ. Let h be the hyperplane class of q, η the class of ℓ as a point of P^(N-1) = P(V/x_i), and e the class of E. Then e = h - η. On Bl_i the map F(q) mod ℓ vanishes on E, so it gives a section of (V/𝒰)⊗O(dh-e) = (V/𝒰)⊗O(rh+η). Let Q_i be its zero scheme. Then E_i^1 = Q_i as schemes.

**Lemma 5.2.** Let F be general.
(a) Q_i is a smooth connected curve. It meets E in N reduced points, which correspond to the eigenlines v of DF(x_i) on V/x_i. It contains each x_j, j ≠ i.
(b) On Q_i write F(q) = αq + βx_i. Here α is a section of O(rh) and β a section of O(dh). At the point v of E we have α = λ_v (the eigenvalue), and β = 1-λ_v ≠ 0. The divisor of β is Σ_(j≠i) x_j, reduced. So d h = Σ_(j≠i) x_j, deg h = (d^N-1)/(d-1) and deg η = deg h - N.
(c) H^0(Q_i,O(h)) = V^*. H^0(Q_i,O(rh)) is spanned by the restriction of S_r and by α.
*Proof.* (a) The maps F with F(x_i) = x_i generate the bundle (V/𝒰)⊗O(dh-e). Outside E the value F(q) is free, and at the point v of E the value is DF(x_i)v mod ℓ, which is free. So Q_i is smooth of dimension 1 for general F. On E the zero scheme is the scheme of eigenlines, which is reduced by (G1). If q = x_j then F(q) = q is in ℓ. Connectedness is shown in (c).
(b) Modulo x_i we have F(q) ≡ αq, where q mod x_i vanishes on E to first order. So α is regular and takes the value λ_v at v, because F(x_i+bv) ≡ bDF(x_i)v modulo x_i and b^2. Then βx_i = F(q)-αq is regular, with the value (1-λ_v)x_i at v. Outside E, β = 0 means F(q) = αq, so q is one of the x_j. The divisor is reduced at x_j: if F(q)-αq vanishes to second order along Q_i at x_j, then the tangent vector of Q_i at x_j is an eigenvector of DF(x_j) on V/x_j with eigenvalue 1, which contradicts (G1) and simplicity. The degree is d deg h = s-1. Finally deg e = N.
(c) The bundle 𝒰 on P^(N-1) is O ⊕ O(-1), and V/𝒰 =: Q' is the quotient bundle with ∧^iQ'^∨ = Ω^i(i) on P^(N-1). The ideal of Q_i twisted by kh is resolved by ∧^iQ'^∨⊗O((k-ir)h-iη), 1 <= i <= N-1. Let π be the projection to P^(N-1). For n >= 2 we have R^1π_*O(-nh) = Sym^(n-2)(𝒰)⊗det 𝒰, all other direct images of O(-nh) vanish, and for n = 1 all direct images vanish. Take k = 0, 1 or r, and (i,k) ≠ (1,r). Then n = ir-k >= 1. For n >= 2 the group H^j of the i-th term is a sum of groups H^(j-1)(P^(N-1), Ω^i(-1-b)), b >= 0. By Bott's formula these vanish unless j-1 = N-1. For j = i and j = i-1 we have j-1 <= N-2, so they vanish. For (i,k) = (1,r) the term is Q'^∨(-η) = Ω^1, and H^0 = 0, H^1 = C. So H^0 and H^1 of the twisted ideal vanish for k = 0 and k = 1, and for k = r we get H^0 = 0 and dim H^1 <= 1. This gives H^0(O) = C, H^0(O(h)) = V^*, and the restriction of S_r has codimension at most 1 in H^0(O(rh)). The section α is not in the restriction of S_r: a form L in S_r takes the same value L(x_i) at all N >= 2 points v, while the λ_v are distinct. ∎

**Lemma 5.3.** Let F be general.
(a) F(p) mod p is a section of O((d+1)h_1-η) on S_F with divisor Σ_i E_i^1.
(b) S_F and S~_F are connected.
(c) Let R_i be the image of E_i^1 in S~_F. The map Q_i -> R_i is an isomorphism, R_i^2 = 2N - (d^N-1)/(d-1), and for i ≠ j the curves R_i and R_j meet exactly in c_ij = {x_i,x_j}, transversally. We have R_i^2 < 0 if (N,d) ≠ (2,3).
*Proof.* (a) F(p) mod p lies in O(dh_1)⊗ℓ/p, and ℓ/p has the class h_1-η. The zero scheme of F mod p on P^N is the reduced set of the fixed points. So the zero scheme on S_F is the union of the schemes {p = x_i} = E_i^1, which are smooth curves.
(b) The curves E_i^1 and E_j^2 are connected and meet for i ≠ j. Since s >= 3 they all lie in one component. Suppose S' is another component. By (a) and its mirror image the classes (d+1)h_1-η and (d+1)h_2-η are trivial on S'. So h_1 = h_2 and Δ = H-η = (1-d)h_1 numerically on S'. Since Γ is a curve, Δ restricted to S' is effective or zero. Let Λ be an ample class. Then Δ·Λ >= 0 and h_1·Λ >= 0, so h_1·Λ = 0. So h_1, h_2 and η are numerically trivial on S' (nef classes of degree zero with respect to an ample class are numerically trivial on a surface). But H+η is ample on Fl. This is a contradiction.
(c) On E_i^1 the class h_1 is trivial and E_i^1 is disjoint from E_j^1, so (E_i^1)^2 = -deg η = N - deg h. The scheme E_i^1 ∩ E_i^2 is Q_i ∩ E, which has N reduced points. So 2R_i^2 = (E_i^1+E_i^2)^2 = 2(N-deg h)+2N. The map Q_i -> S~_F, q -> {x_i,q}, is injective. It is an immersion outside E because S_F -> S~_F is étale off Γ. At a point v of E the point p = x_i is fixed and q moves with nonzero velocity (Q_i is transversal to E), so the cycle p+q moves with nonzero velocity in the symmetric square. For i ≠ j, E_i^1 meets E_j^2 in the scheme {p = x_i, q = x_j}, one reduced point off Γ, and E_i^1 does not meet E_j^1. For N = 2 we have R_i^2 = 3-d, and for N >= 3, d >= 3 we have (d^N-1)/(d-1) >= (3^N-1)/2 > 2N. ∎

## 6. Two-cycles

Let F be general and let c = (p,q) be in S_F minus Γ. Then there are unique numbers with F(p) = α_p p + β_p q and F(q) = α_q q + β_q p, for given lifts p, q. By Lemma 5.3(a) β_p vanishes exactly if p is fixed. Let S~° be S~_F minus Γ and minus all R_i. For c in S~° let
  Fib_c = {L in S_r : L(p) = -α_p, L(q) = -α_q}.
This does not depend on the lifts. It is an affine space over I_c(r) = {L in S_r : L vanishes on c}, which has codimension 2, because r >= 1.

**Lemma 6.1.** Let L be in S_r with L(x_i) ≠ -1 for all i. The 2-cycles of F+Lx are the c in S~° with L in Fib_c.
*Proof.* p ≠ q is a 2-cycle if F(p)+L(p)p is a nonzero multiple of q and F(q)+L(q)q is a nonzero multiple of p. Then c is in S~_F minus Γ, L is in Fib_c, and β_pβ_q ≠ 0. The converse is clear. ∎

**Lemma 6.2.** Let d >= 3. For general F the characteristic polynomials of Df^2 at different 2-cycles are different.
*Proof.* A 2-cycle can be written with lifts F(p) = q, F(q) = p. Let 𝒲 be the set of (F,p_1,q_1,p_2,q_2) with pairwise non-proportional vectors, F(p_i) = q_i and F(q_i) = p_i. Four distinct points impose independent conditions on forms of degree d >= 3. So 𝒲 is an affine bundle over an open subset of V^4, and it is irreducible. It maps to V⊗S_d with finite fibres over the maps with simple 2-cycles, and dominantly, since a general f has at least two 2-cycles. General f has no 2-cycle through a critical point. Indeed the corresponding incidence variety for one cycle is irreducible, and the power map has the 2-cycle of a point (ζ_0,...,ζ_N), where the ζ_j are roots of unity of order dividing d^2-1, not all ζ_j^(d-1) equal, at which its derivative is invertible. So at a general point of 𝒲 the four vectors are general and DF is invertible at all four. It is enough to show that det DF(p_1)det DF(q_1) and det DF(p_2)det DF(q_2) are not equal identically on 𝒲. (The determinant of Df^2 on the tangent space is the product over the cycle divided by d^2.) Let ℓ_1, ℓ_2, ℓ_3 be general linear forms that vanish on {p_2,q_2}, {p_2,p_1}, {q_2,q_1}, and let h = ℓ_1ℓ_2ℓ_3 times a form of degree d-3 that is not zero at the four points. Then h vanishes to second order at p_2 and q_2 and to first order exactly at p_1 and q_1. For w in V the maps F+t h w stay in 𝒲. The product for the second cycle is constant in t. The product for the first cycle is multiplied by (1+tμ_1(w))(1+tμ_2(w)) with the nonzero linear forms μ_1 = dh(p_1)DF(p_1)^(-1) and μ_2 = dh(q_1)DF(q_1)^(-1). For general w it is not constant. So the set of points of 𝒲 with equal characteristic polynomials is a proper closed subset, and its image in V⊗S_d is not dense. ∎

**Lemma 6.3.** Let (N,d) be arbitrary with N >= 2, d >= 3, let F be general, and let A' ⊂ S_r be a linear subspace of dimension 2. For c in an open dense subset of S~_F the set Fib_c ∩ A' is one point L(c), and c -> L(c) is a dominant rational map S~_F ⇢ A'.
*Proof.* Let ξ_i be the evaluation at x_i on A'. By Lemma 1.1 the ξ_i span the dual of A'. Let ξ_i ≠ 0. Not all ξ_j are parallel to ξ_i. So for general q in Q_i the evaluations at x_i and q are independent on A'. So A' separates c for c in a dense open subset of S~_F, which contains the general point of R_i. Near a general point {x_i,q} of R_i the numbers α are regular and α_(x_i) = 1. So L(c) is regular there, and it maps R_i into the line H_i = {L in A' : L(x_i) = -1}. It is not constant on R_i: if L(c) = L_0 on R_i then L_0(q) = -α(q) on Q_i, so α is the restriction of a form, which contradicts Lemma 5.2(c). So the closure of the image of S~_F contains H_i. There are i, j with ξ_i and ξ_j independent, and then H_i ≠ H_j. The closure of the image is irreducible and contains two different lines, so it is A'. ∎

**Proposition 6.4.** Let (N,d) ≠ (2,3), let F and G be general, let A' ⊂ S_r have dimension 2 and let λ : A' -> S_r be linear and injective with λ(L)(y_i) = L(x_i) for all i. Assume that F+Lx and G+λ(L)y have the same 1-spectra and 2-spectra for general L in A', and that different 2-cycles of F+Lx, and of G+λ(L)y, have different characteristic polynomials for general L in A'. Then there is an isomorphism θ : S~_F -> S~_G such that, for general c, θ(c) is the 2-cycle of G+λ(L(c))y with the same characteristic polynomial as the 2-cycle c of F+L(c)x.
*Proof.* Let P_F be the set of pairs (L,c) with L in A' minus the lines H_i and c a 2-cycle of F+Lx. It is finite over this open set. Define P_G over the same set with G+λ(L)y. The 1-spectrum determines the contribution of the fixed points to the 2-spectrum. So for general L the characteristic polynomials of the 2-cycles agree, and they define a bijection between the 2-cycles. This gives a birational correspondence between the unions of the components of P_F and of P_G that dominate A', and it matches components. By Lemma 6.3 the points (L(c),c) form a component of P_F that dominates A' and is birational to S~_F. Any other component maps into the closed set of c that are not separated by A', which has dimension at most 1. The fibres of P_F over such c are open subsets of affine spaces of positive dimension. So any other component is covered by rational curves. The same holds for P_G. By Lemmas 5.1 and 5.3, S~_F and S~_G are smooth connected surfaces with ample canonical class, so they are not covered by rational curves. Hence the correspondence matches the two main components, and θ : S~_F ⇢ S~_G is birational. A birational map between smooth surfaces with ample (hence nef) canonical class is an isomorphism. ∎

## 7. All radial directions are matched

**Proposition 7.1.** Let (N,d) ≠ (2,3), d > N, and let z = ([f],[g]) in Z be general, as in Section 4. Then A(F,G) = S_r.
*Proof.* Let t run through a small ball B in S_r, F_t = F+tx, and let G_t be a lift of Θ[F_t] that depends analytically on t, with fixed lifts y_i^t. For small B all pairs ([F_t],[G_t]) are general points of Z. We may assume that the dimension of A_t := A(F_t,G_t) is constant on B, since z is general. By Proposition 4.2 and (R2) it is at least 2. Choose a subspace A'_t of dimension 2 in A_t, analytic in t, and let λ_t be the map of Section 4. By Proposition 4.2(c), and by Lemma 6.2 for F_t and G_t (the property holds at L = 0 and is open in L), Proposition 6.4 applies. Since S~_(F_t) = S~_F, we get isomorphisms θ_t : S~_F -> S~_(G_t).

*θ_t is analytic in t.* Choose a general c_0 in S~_F. For (t,c) near (0,c_0) the point L_t(c) in A'_t is analytic in (t,c). The 2-cycle θ_0(c_0) of G_0+λ_0(L_0(c_0))y is simple and its characteristic polynomial differs from that of the other 2-cycles. So for (t,c) near (0,c_0), θ_t(c) is the 2-cycle near θ_0(c_0), and it is analytic in (t,c) on B×W for a small open W. (Shrink B.) Let n be large, such that nK is very ample on all S~_(G_t) and has no higher cohomology. Let ω be an analytic family of sections of nK on S~_(G_t). The restriction of θ_t^*ω to W is analytic in t. The sections of nK on S~_F restrict injectively to W and form a finite dimensional space. So θ_t^*ω is analytic in t. Hence θ_t is analytic in t as a map to projective space.

*The curves.* Put χ_t = θ_t∘θ_0^(-1) : S~_(G_0) -> S~_(G_t). Let R_i^t be the curves of G_t. The surfaces S~_(G_t) form a smooth proper family over B, and χ_t is homotopic to a trivialization of it, since χ_0 is the identity. The class of R_i^t is locally constant. So χ_t(R_i^0) and R_i^t have the same class. Both are irreducible and the self-intersection is negative by Lemma 5.3(c), so they are equal. Then χ_t maps c_ij^0 = R_i^0 ∩ R_j^0 to c_ij^t. So χ_t gives isomorphisms Q_i^0 -> Q_i^t that send y_j^0 to y_j^t for j ≠ i and depend analytically on t. By Lemma 5.2(b) d·h_t is the sum of the y_j^t. So χ_t^*h_t - h_0 is a d-torsion class on Q_i^0 that depends continuously on t and is zero for t = 0. So it is zero. By Lemma 5.2(c) there is B_i^t in PGL(V) that induces χ_t on Q_i^0. It sends y_j^0 to y_j^t for j ≠ i. For i ≠ k the maps B_i^t and B_k^t agree on all y_j^0 with j ≠ i, k, so they are equal by (G2). Call this map B^t.

*Comparison of G_t and G_0.* Conjugate G_t by B^t. Then G_0 and G_t have the same fixed points in P^N and the same curves Q_i. Write y_i for the lifts with G_0(y_i) = y_i. On Q_i write G_0(q) = αq+βy_i and G_t(q) = α'q+β'y_i. By Lemma 5.2(b) β and β' have the same divisor, so β' = c_iβ with a constant c_i ≠ 0. (The lift y_i for G_t differs by a factor, which is absorbed in c_i.) By Lemma 5.2(c) α' = c''α+M with a constant c'' and M in S_r. At the points v of Q_i over y_i we have α = λ_v and β = 1-λ_v, and G_t(y_i) = (c''λ_v+M(y_i)+c_i(1-λ_v))y_i. This does not depend on v, and there are two different values λ_v. So c'' = c_i. Now G_t(q)-c_iG_0(q)-M(q)q = 0 for all q in Q_i, and also at y_i. So the map G_t-c_iG_0-My of degree d vanishes at all fixed points y_j. By Lemma 1.1 it is zero. So G_t = c_iG_0+My, and [G_t] is the class of G_0 plus a radial map.

So Θ[F+tx] is the class of G_0 plus a radial map for all t in B. Hence dΘ maps rad at F into rad at G modulo conj. By Proposition 4.2(d) A(F,G) = S_r. ∎

## 8. End of the proof for (N,d) ≠ (2,3)

Let A(F,G) = S_r. So λ : S_r -> S_r is a linear bijection with λ(L)(y_i) = L(x_i) for all i.

**8.1. θ on all of S~_F.** Let P_F be the set of (L,c) with L in S_r, L(x_i) ≠ -1 for all i, and c a 2-cycle of F+Lx. By Lemma 6.1 it is open in the bundle of the affine spaces Fib_c over S~°, so it is irreducible. As in the proof of 6.4, and by Proposition 4.2(c), the characteristic polynomials of 2-cycles give a birational map P_F ⇢ P_G over the identity of S_r (with λ). Compose it with P_G -> S~_G. If this map is not constant on general fibres Fib_c, then S~_G is covered by rational curves, which is false. So we get a rational map θ : S~_F ⇢ S~_G with (L,c) -> (λ(L),θ(c)). By symmetry it is birational, so it is an isomorphism. For general c an open subset of Fib_c is mapped by λ into Fib_θ(c). Both have the same dimension, so λ(Fib_c) = Fib_θ(c), and
  λ(I_c(r)) = I_θ(c)(r).   (8.1)
Both sides of (8.1) depend continuously on c, as subspaces of codimension 2. So (8.1) holds for all c in S~_F.

**8.2. θ(R_i) = R_i.** (On the right side R_i, Γ, Q_i, h, e belong to G. We write R'_i, Γ', Q'_i, h', e'.) Let c be in R_i. So x_i is in c, and I_c(r) ⊂ {L : L(x_i) = 0}. By (8.1) all forms in I_θ(c)(r) vanish at y_i. Since r >= 2, a point outside a length two scheme is separated from it by a form of degree r. So y_i is in θ(c), and θ(c) is in R'_i. Hence θ(R_i) = R'_i. The same argument with two points gives θ(c_ij) = c'_ij.

**8.3. θ(Γ) = Γ'.** Let c_0 be a point of Γ that is not on any R_i. Then θ(c_0) is not on any R'_i. Suppose that θ(c_0) is not in Γ'. Then the affine spaces Fib_c' are defined and continuous for c' near θ(c_0). Take general c_n -> c_0 and a convergent sequence L'_n in Fib_θ(c_n). Then L_n = λ^(-1)(L'_n) is in Fib_(c_n) and converges to some L. Let c_n = {p_n,q_n} with lifts that converge to the same vector p ≠ 0. We have F(p_n)+L_n(p_n)p_n = β_n q_n for some β_n. In the limit F(p)+L(p)p is a multiple of p. So p is a fixed point x_i, and c_0 is in R_i by the definition of E_i^1. This is a contradiction. No component of Γ is contained in a curve R_i, because R_i ∩ Γ is finite. So θ(Γ) ⊂ Γ', and equality follows by symmetry.

**8.4. The curves Q_i.** By 8.2 θ induces an isomorphism Q_i -> Q'_i, q -> q', with x_j -> y_j for j ≠ i. By Lemma 5.2(b) d h = θ^*(d h'). The points of R_i on Γ are the N points of Q_i ∩ E. So by 8.3 θ^*e' = e as divisors. Now let L be in S_r with L(x_i) = 0. For q in Q_i, not on E, (8.1) gives L(q) = 0 if and only if λ(L)(q') = 0. So on the space {L : L(x_i) = 0} the functionals L -> L(q) and L -> λ(L)(q') are proportional. For two such forms L, M that do not vanish identically on Q_i the functions L/M and θ^*(λ(L)/λ(M)) on Q_i are equal. So the divisor Ψ = θ^*div(λ(L)|Q'_i) - div(L|Q_i) does not depend on L. The common part of the divisors div(L|Q_i) for all L with L(x_i) = 0 is exactly e. Indeed, at a point q not on E some L with L(x_i) = 0 does not vanish. At a point v of E every such L vanishes, and it vanishes to first order if dL(x_i)v ≠ 0. The same holds for G with e'. So Ψ = θ^*e' - e = 0, and r h = θ^*(r h'). Since d = r+1, we get h = θ^*h'.

**8.5. Conclusion.** By Lemma 5.2(c) the isomorphism Q_i -> Q'_i is induced by B_i in PGL(V) with B_i x_j = y_j for j ≠ i. As in Section 7, B_i does not depend on i by (G2). Conjugate G by this map. Then x_i and y_i agree in P^N and Q_i = Q'_i for all i. The comparison in Section 7 gives G = cF+Mx with c ≠ 0 and M in S_r. Conjugation by a scalar gives c = 1. By Lemma 1.2 B_i^G = B_i^F/(1+M(x_i)). The traces of B_i^F and B_i^G are equal (same index i, by θ(c_ij) = c'_ij and the numbering of Section 4) and not zero by (G1). So M(x_i) = 0 for all i, and M = 0 by Lemma 1.1. So [g] = [f]. But f and g are not conjugate. This contradiction proves Theorem A for (N,d) ≠ (2,3). ∎

## 9. The case (N,d) = (2,3)

Here r = 2, h_r = 6, s = 13, and only 1-spectra are used. All numbers below are computed by `verify.py` exactly modulo p = 2^31-1 for one explicit map, as in 3.5.

**9.1. A quadratic form.** Let F be general and κ(H) = (κ_i(H))_i in C^13. Let W_F = κ(ker dD). By (R1) κ is injective on ker dD/conj. On W_F consider q_F(a,b) = Σ_i a_i b_i/det B_i.

*dim W_F = 9.* By 3.5 it is at most 9. In dimension two, scale-free data of B_i are the same as tr(B_i)^2/det B_i, as long as this number is a local coordinate, which holds for general F. So D has 13 components. By the Baum–Bott formula, Σ_i tr(B_i)^2/det B_i is constant, since B_i is the linear part at x_i of the vector fields that define the foliation F mod x. So the rank of dD is at most 12 and dim ker dD/conj >= 21-12 = 9.

*S_2|X is isotropic.* F mod x is a section of T(r) on P^2 with simple zeros, and det T(r)⊗K = O(2r). By the global residue theorem Σ_i P(x_i)/det B_i = 0 for all P in S_(2r). Take P = LM with L, M in S_2. Note that κ(Lx) = -L|X is in W_F.

*The radical.* The computed rank of q_F on W_F is 6 modulo p, so it is at least 6 for general F. (The kernel of dD is given by a matrix whose rank 12 is the same modulo p and in characteristic zero, so a basis of the kernel lifts.) An isotropic subspace of dimension 6 in a space of dimension 9 forces rank at most 6. So the radical Rad_F has dimension 3. The sum of S_2|X and Rad_F is isotropic, and isotropic subspaces have dimension at most 3+3 = 6. So Rad_F ⊂ S_2|X. Let A_0(F) ⊂ S_2 be the corresponding space of dimension 3.

**9.2. A_0(F) ⊂ A(F,G).** Let ([f],[g]) in Z be general. Since D_G∘Θ = D_F and C_G∘Θ = C_F, dΘ maps ker dD_F/conj onto ker dD_G/conj and preserves κ. So W_F = W_G. Also det B_i^F = det B_i^G, so q_F = q_G and Rad_F = Rad_G. By 9.1 Rad_F ⊂ S_2|X ∩ S_2|Y, which is the claim.

**9.3. A(F,G) = S_2.** Let L be in A(F,G) and small. By Proposition 4.2(b) the partner of F+Lx is G+λ(L)y. The new fixed lifts are (1+L(x_i))^(-1/2)x_i and (1+L(x_i))^(-1/2)y_i, with the same factor because λ(L)(y_i) = L(x_i). For M in S_2 the values M(x_i) and M(y_i) are all multiplied by 1/(1+L(x_i)). So A(F+Lx, G+λ(L)y) = A(F,G). With 9.2 for the general pair ([F+Lx],[G+λ(L)y]) we get A_0(F+Lx) ⊂ A(F,G) for all small L in A_0(F). `verify.py` finds for the explicit map three forms L_1, L_2, L_3 in A_0(F) such that A_0(F) and the A_0(F+L_ix) together span S_2 (dimension 6 modulo p). The set of (F,L_1,L_2,L_3) with L_i in A_0(F) is a vector bundle over an open set of maps, so it is irreducible, and the spanning condition is open. So for general F it holds for general L_i in A_0(F), in particular for some arbitrarily small ones. So A(F,G) = S_2.

**9.4. The fixed points.** Now λ : S_2 -> S_2 is bijective with λ(L)(y_i) = L(x_i). Let ν : P^2 -> P(S_2^*) = P^5 be the Veronese map, ν(x) = evaluation at x, and 𝒱 = ν(P^2). The transposed map λ^* sends ν(y_i) to ν(x_i). So the Veronese surface 𝒱' = λ^*(𝒱) contains ν(x_1), ..., ν(x_13).
*Claim. If z_1, ..., z_10 are general points of P^2, then 𝒱 is the only Veronese surface that contains ν(z_1), ..., ν(z_10).*
The variety of all (𝒱', w_1, ..., w_9) with w_a in the Veronese surface 𝒱' is irreducible of dimension 35-8+18 = 45, as is (P^5)^9. The kernel of the differential of the projection to (P^5)^9 at (𝒱, ν(z_1), ..., ν(z_9)) is the space of μ in gl(S_2^*) with μν(z_a) in the affine tangent space of 𝒱 at ν(z_a) for all a, modulo gl_3. `verify.py` computes for 9 points that the rank of these conditions is 27 = 36-9 modulo p. So the kernel is zero and the projection is dominant and generically finite. So for general z_1, ..., z_9 only finitely many Veronese surfaces contain the ν(z_a). Each of them, if different from 𝒱, meets 𝒱 in a proper closed subset. So a general z_10 excludes all of them. This proves the claim.
By (G2) ten of the x_i are general points. So 𝒱' = 𝒱, and λ^*∘ν = ν∘B^(-1) for some B in PGL_3. So y_i = Bx_i in P^2 for all i.

**9.5. Conclusion.** Conjugate G by B. Then G(x_i) is parallel to x_i for all i. `verify.py` computes that {G in V⊗S_3 : G(x_i) parallel to x_i for all i} has dimension 7 modulo p, so at most 7 for general F. It contains CF+S_2x, which has dimension 7. So G = cF+Mx with c ≠ 0 (c = 0 is impossible for an endomorphism), and the last lines of 8.5 give [g] = [f], a contradiction. This proves Theorem A for (2,3). ∎

## 10. What rests on a computation

- Proposition 2.1(e): three minors, polynomials in r with rational coefficients, computed exactly, with no integer root r >= 2.
- Section 3.5: ranks modulo p for N = 2, d = 3, 4, 5.
- Section 9: the ranks 6, 6, 27 and the dimension 7 modulo p.
All other steps are proved in the text. `verify.py` also tests consequences of the text for many parameters (kernel dimensions at F_0, the second order maps of 3.3 and 3.4, intersection numbers on S_F, the number of 2-cycles). It also tests single steps of the long arguments: Proposition 2.1 for every character class at F_0 for twelve pairs (N,r), the steps (c) and (d) at the special matrices W_μ for 672 exponent vectors, the degrees and the antitriangular form of 3.4 (II) for 5 <= r <= 30 and all j (with j = r/3), and the ranks of 3.5 also for d = 6 and 7. These tests are not used in the proof. They are samples. For N = 2 with d >= 6 and for N >= 3 the statements (R1) and (R2) rest on the written arguments of Sections 2 and 3, which are long and have not been formalized.

## 11. Relation to earlier results

- The question. arXiv:2309.15382, Section 1.5: "It is of great interest to extend McMullen's quasi-finiteness theorem (Theorem 1.1) and the generic injectivity theorem (Theorem 1.3) to higher dimension." arXiv:2511.12111, Section 5.4.4, repeats it.
- arXiv:2309.15382 (Ji, Xie) proves the case N = 1 and raises the case N >= 2.
- arXiv:2305.02246 (Gauthier, Taflin, Vigny), Corollary 2.4, proves that the multipliers are generically finite-to-one for all N and d. We do not use it, since Proposition 3.1 gives the finiteness for period 1 when d > N.
- Public issue #16411 proves the case 2 <= d <= N with period 1, and leaves d > N open. Theorem B uses it for d <= N. The following tools appear there too: the fixed lifts, the interpolation at the fixed points, the radial directions, the special family x_i A_i(x^r) with its normalization (its Section 3), and the separation into characters of sum r and 2r (its Section 4). Section 2 above uses the same family and the same separation in the range d > N, where the kernels are larger (the lines w_q and the exceptional classes for N = 2). New here are the whole range d > N, and the method for it: the second order argument, the matching of radial directions through the number α, the surface of pairs {p,q}, and the quadratic form for (2,3).
- The case (N,d) = (2,2) is a consequence of #16411 and not of this work. This includes what it says about quadratic self-maps of the plane and their fixed points, the subject of arXiv:1902.04433.
- Twin vector fields. Ramirez (arXiv:1508.02413, Theorem 3) shows that a generic quadratic vector field on C^2 has exactly one twin, that is, another field with the same singular points and the same spectra. Llibre and Valls, "Twin polynomial vector fields of arbitrary degree" (Bull. Braz. Math. Soc. 53 (2022), 295-306), study degree n > 2. Their abstract, which we saw only in a search result, says that generic fields of degree n > 2 have no twins. These results concern affine vector fields on C^2, so the line at infinity is special. Twins also have the same singular points by definition. Here the maps are general on P^N, and the position of the fixed points is not given. So neither result implies the other.

**Proposition 11.1 (a second proof for some degrees d <= N).** Let N >= 3 and 4 <= d <= N. Then equality of the 1-spectra and of the 2-spectra with those of a general f implies [g] = [f].
*Proof.* This is weaker than #16411, which needs only the 1-spectra. Nothing else in this text depends on it. We go through the sections and check where d > N was used. Now r >= 3 and r <= N-1.
- Section 1 needs d >= 2, and Lemma 1.4 needs d >= 3.
- Section 2 assumes only r >= 3 for N >= 3. The proof of Proposition 2.1 does not use d > N. There is no full q, since a full q has |q| >= N+1 > r. So Corollary 2.2 gives ker dC = conj and dim ker dD = m^2 + h_r at F_0.
- Both dimensions are upper semicontinuous, and conj and conj + rad are lower bounds for them. So for general F we get (R1) and α = h_r >= 2 directly, and Section 3 is not needed.
- Section 4 uses only (R1), the definition of α and Lemmas 1.1 and 1.2.
- Lemma 5.1 needs a = (N-1)(d-1)-3 >= 0. Here a >= 3. Lemma 5.2 holds for all N >= 2 and d >= 3. Lemma 5.3(c) needs (d^N-1)/(d-1) > 2N, which is shown there for N >= 3 and d >= 3.
- Section 6 needs d >= 3 and (N,d) ≠ (2,3).
- Proposition 7.1 uses d > N only through (R1) and α >= 2.
- Section 8 needs r >= 2. ∎

The cases d = 2 with N >= 2, and d = 3 with N >= 3, rest on #16411 alone.
