# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-2988. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T08:36:04 to 2027-01-01T09:12:00.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T08:36:04

[Instruction text removed. It starts the work on PC-2988 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T08:36:07

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-2988 | head -40; sed -n '1,120p' notes_plan.md

description:
List folder, public issues, and plan
````

### TOOL RESULT  2027-01-01T08:36:08

````
Fri Jan  1 08:36:07 UTC 2027
.:
total 160
drwxrwxr-x    7 user user  4096 Jan  1 08:36 .
drwxrwxr-x 2002 user user 69632 Jan  1 08:36 ..
drwxrwxr-x    2 user user  4096 Jan  1 08:33 __pycache__
-rw-rw-r--    1 user user  6213 Jan  1 08:35 notes_statement.md
-rw-rw-r--    1 user user  2378 Jan  1 08:33 check_int.py
drwxrwxr-x    2 user user  4096 Jan  1 08:27 dl
-rw-rw-r--    1 user user  1096 Jan  1 08:34 family.py
drwxrwxr-x    2 user user  4096 Jan  1 08:27 input
drwxrwxr-x    2 user user  4096 Jan  1 08:35 out
-rw-rw-r--    1 user user  4733 Jan  1 08:35 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 08:36 notes_literature.md
-rw-rw-r--    1 user user  7389 Jan  1 08:31 probe.py
drwxrwxr-x    2 user user  4096 Jan  1 08:34 runs
-rw-rw-r--    1 user user     0 Jan  1 08:36 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Jan  1 08:27 .
drwxrwxr-x 7 user user 4096 Jan  1 08:36 ..
-rw-rw-r-- 1 user user    2 Jan  1 08:27 accepted_results.json
-rw-rw-r-- 1 user user 3427 Jan  1 08:27 problem.json
-rw-rw-r-- 1 user user  101 Jan  1 08:27 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 08:27 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 08:35 .
drwxrwxr-x 7 user user 4096 Jan  1 08:36 ..
-rw-rw-r-- 1 user user  571 Jan  1 08:35 log.md
-rw-rw-r-- 1 user user  631 Jan  1 08:35 sources.md
   62   843  4733 notes_plan.md
   62  1100  6213 notes_statement.md
    5   105   547 notes_literature.md
  129  2048 11493 total
0 issue(s) name PC-2988
[setup line removed]

## Main target
Answer "No", for every prime p. Candidate theorem: let X1 = P(O + O(-1)^{p+3}) over CP^p (complex dimension 2p+3) and X2 = CP^p, with toric
Kaehler forms whose areas are rationally independent. Let h, g be the hyperplane classes (h pulled back from the base). Let B be a line in
the zero section of X1 (c1(B) = -2) and L a line in X2. Then
- the q^{2B+L} part of QSt_p(h) x QSt_p(g) is zero in all orders of t and theta,
- the q^{2B+L}, t^0 theta^0 part of QSt_p(h x g), paired with h^p x g^p, is -1, which is nonzero mod p.
So the identity fails for a1 = h, a2 = g. Degrees are even, so the sign in the statement is +1.

## What counts as settled
One non-monotone pair, one prime, one pair of classes where the identity fails, with a full proof for the Bai-Xu operation (arXiv:2606.15847, Theorem H).
The family above would give every prime.

## Routes
Route A (counterexample, best).
1. QSt at t = theta = 0 is the FOP count of (p+1)-marked spheres with fixed cross-ratios. Known from the definition (2606.15847, 24.1 to 24.3). Write out: routine.
2. Product side is zero by degree: c1(L) = p+1, so the q^L part of QSt_p(g) has degree p - (p+1) < 0. Routine.
3. Curves in class 2B+L lie in CP^p x CP^p. The moduli space M is a smooth compact complex orbifold with obstruction bundle
   E = H^1(f^*O(-1))^{p+3}. Routine.
4. The AMS chart of Bai-Xu is equivalent, as normally complex derived orbifold, to (M, E, 0). Expected and standard in style, but must be written.
   This is the main step that is not yet proved here.
5. FOP count = int_M e(E) alpha - int_F alpha c_rho(E_- - N_-), with F the Z/2 twisted sector (only Z/2 isotropy occurs). Proof: a generic section whose
   Z/2-odd normal part N_- -> E_- is linear and injective along F is FOP transverse, because the bad locus has codimension rho+1 in a
   rho-dimensional space. Then compare with the rational Euler number. Short proof, to be written with care.
6. int_M e(E) alpha = 0, since e(E) h^{2p} is pulled back from a s
[... 2656 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:36:08

````
command:
cd /WORK; sed -n '1,150p' notes_statement.md; echo ------; sed -n '1,120p' notes_literature.md

description:
Read brief and prior-work notes
````

### TOOL RESULT  2027-01-01T08:36:08

````
# Brief for PC-2988 (attempt: counterexample, answer "No")

## Exact statement
X1, X2 closed symplectic, p prime, a_i in H*(X_i; F_p) homogeneous. Question (input/problem.json, field statement): does
kappa(QSt_p^{X1}(a1) x QSt_p^{X2}(a2)) = (-1)^{|a1||a2|p(p-1)/2} QSt_p^{X1xX2}(kappa(a1 x a2)) hold with no monotonicity assumption?
"A proof, or a counterexample for some non-monotone pair, answers it." QSt_p is the Bai-Xu operation (arXiv:2606.15847, Theorem H).

## Candidate counterexample (every prime p)
X1 = P(O + O(-1)^r) over CP^k, k = p, r = p+3, dim_C = 2p+3. X2 = CP^m, m = p. a1 = h (from the base), a2 = g. |a_i| = 2, sign +1.
B = line in the zero section Z = CP^k, normal bundle O(-1)^r, c1(B) = k+1-r = -2. L = line in X2, c1(L) = p+1.
Claim: coefficient of q^{2B+L} t^0 theta^0 in QSt_p(h x g), paired with h^p x g^p, equals -1. Product side: 0.
Smallest case p = 2: X1 = P(O+O(-1)^5) over CP^2 (dim_C 7), X2 = CP^2.
Choose areas of B, fibre line and L rationally independent, so q^{2B+L} sees one class only (Pi = pi_2/(ker omega and ker c1)).

## Proof skeleton
1. Product side. q^L part of QSt_p(g) has complex degree p - c1(L) = -1 < 0, so it vanishes with all powers of t, theta. Splits
   of 2B+L over the two factors are only (2B, L).
2. t = theta = 0: one trajectory in S^infinity, no symmetry. The count is the FOP count of M = stable maps with p+1 marks over the fixed
   point (p-th roots of unity, infinity) of M_{0,p+1}. Bai-Xu: "at markings, one takes the ordinary Gromov compactification" (2606.15847, 24.1.1).
   So marks may lie on bubbles. This matters.
3. 2B is extremal, so curves lie in Z x CP^m. M = fibre of Mbar_{0,p+1}(CP^p x CP^p, (2,1)), a smooth compact orbifold of dim
   2p + 2(p+1) + (p+1) = 5p+3. E = H^1(C, f^*O(-1))^r, rank r = p+3 (one dimension per summand in degree 2). vdim = 4p. Constraints:
   h^p h_out^p g^p g_out^p (p inputs each h and g, output h^p g^p), degree 4p.
4. Isotropy is at most Z/2 (the X2-degree is 1). F = Z/2 twisted sector: C0 (contains the main component) - R (double cover of a line, ramified
   at its nodes/marks) - C1 (optional tree or mark). R part = gerbe over Mbar_{0,2}(CP^k,1) = Bl_Delta(CP^k x CP^k), factor 1/2.
5. Formula: FOP = int_M e(E) alpha - int_F alpha c_rho(E_- - N_-), rho = rk E_- - rk N_- = dim of F after constraints. (E_+ = 0 here.)
   Reason: odd linear injective normal part along F is FOP transverse, each point of F then contributes its rational excess term.
   N_- = L0 + [L1 if C1 is a curve] - [T_R at the far ramification point if C1 is absent] + H^0(f^*TCP^k)_- + (domain terms), L0 = T_{C0} x T_R at the node.
   E_- = r copies of a line bundle. Rank N_- = k+1 (C1 absent), k+2 (C1 = mark), k+3 (C1 curve).
6. int_M e(E) alpha = 0: e(E) h^{2p} is pulled back from the X1 moduli space of dimension k + 2(k+1) = 3p+2, and its degree is (p+3)+2p = 3p+3.
7. int_F. At most one mark lies on C1. All X1 constraints not on C1 sit at one point x0 of Z, so C1 must carry the output mark (else x0^{>=2p-1} = 0).
   x0^p x1^p = 1 on Bl_Delta. Two strata remain:
   (b1) C1 = degree L curve with the output mark, rho = 0: 1/2 * int over Mbar_{0,2}(CP^p,1) of y0^p y1^p = 1/2.
   (a1) C1 = output mark, L in C0, rho = 1: c_1(-L0) contains psi_out on C0. 1/2 * int_{M_Y} psi_out g_1...g_p g_out^p = 1/2. Other terms of c_1
        vanish because g^{2p} has degree 2p < 2p+1 = dim M_Y. The psi integral: psi_out is the boundary divisor where
        a bubble carries the output mark alone, main component constant, so it is int y0^p y1^p = 1.
   Sum = 1, FOP = 0 - 1 = -1.

## Still to prove or write
- Main gap: the AMS global chart used by Bai-Xu, with its normal complex structure, is equivalent to (M, E, 0). Tools: 2201.02688
  Theorem 1.1 (stabilization, product), Theorem 1.5 (independence), 2606.15847 Theorem 24.2(2) (AMS lifts are homotopic), 24.3.2 (thickening).
  J integrable on the toric manifold, obstruction bundle of constant rank, so a thickening restricted to zeros of the W-part is M
[... 2766 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:36:12

````
command:
cd /WORK; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',v)"; cat out/log.md out/sources.md; ls -la dl runs /PAPERS/2606.15847* /PAPERS/2607.25960* /PAPERS/2201.02688*; sed -n '185,215p' /PAPERS/2607.25960.txt

description:
Read problem statement and theorem source
````

### TOOL RESULT  2027-01-01T08:36:12

````
id : PC-002988
no : 2988
title : Product formula for quantum Steenrod powers beyond monotone symplectic manifolds
summary : Does an operation that counts symmetric spheres in curved phase spaces always combine by a simple product rule when two spaces are multiplied?
statement : Let (X₁, ω₁) and (X₂, ω₂) be closed symplectic manifolds and give X₁ × X₂ the product form. For a prime p, the quantum Steenrod power QSt_p^X of a closed symplectic manifold X is the ℤ/p-equivariant deformation of the total mod-p Steenrod power obtained from mod-p counts of genus-zero pseudoholomorphic spheres with p cyclically permuted inputs. For semipositive (weakly monotone) X it is the Seidel–Wilkins operation; for arbitrary closed X it is the operation constructed by Bai and Xu with FOP perturbations and global Kuranishi charts (arXiv:2606.15847, Theorem H), which coincides with the Seidel–Wilkins operation in the semipositive case. In general QSt_p sends H^k(X; 𝔽_p) to degree-pk cohomology with coefficients in a Novikov ring over the completed equivariant coefficients 𝔽_p[[t]]⟨θ⟩ (t of degree 2, θ of degree 1 with θ² = 0 for odd p, and t = θ² for p = 2), whose formal weights record symplectic area. When X is monotone the output lies in H*(X; Λ) ⊗ R_p, where Λ is the universal Novikov field over 𝔽_p and R_p = H*(B(ℤ/p); 𝔽_p). Let κ be the cohomological cross product, extended to these coefficients by adding Novikov weights and multiplying the equivariant parameters. Question: for arbitrary closed X₁ and X₂, with no monotonicity assumption on the factors or on the product, every prime p and all homogeneous aᵢ ∈ H*(Xᵢ; 𝔽_p), does κ(QSt_p^{X₁}(a₁) ⊗ QSt_p^{X₂}(a₂)) = (−1)^{|a₁||a₂|p(p−1)/2} QSt_p^{X₁×X₂}(κ(a₁ ⊗ a₂)) hold? A proof, or a counterexample for some non-monotone pair, answers it. The identity is proved (Bai, Shelukhin, Wilkins and Xu, 2026) when X₁, X₂ and X₁ × X₂ are all monotone, i.e. on spherical classes the symplectic area is a fixed positive multiple of the first Chern number. In general the stable-map moduli spaces of the product are not products of the factors' moduli spaces, so their virtual counts must be compared compatibly with the cyclic-equivariant mod-p perturbation scheme.
field : mathematical_physics
sub : other
also : []
tags : ['symplectic geometry', 'equivariant Floer theory', 'virtual counts', 'quantum operations']
type : conjecture
status : partially_resolved
recently_solved : False
year : 2026
evidence : E1
tier : open_problem
checked : 2026-12-05
sources : [{'venue': 'arXiv preprint', 'year': 2026, 'url': 'https://arxiv.org/abs/2607.25960', 'role': 'posed'}, {'title': 'A survey of equivariant operations on quantum cohomology for symplectic manifolds', 'venue': 'arXiv', 'year': 2024, 'url': 'https://arxiv.org/abs/2409.01743', 'role': 'survey'}]
verification : expert
difficulty : 2
importance : 1
entry_point : Prove the identity when both factors and the product are semipositive but not monotone, where classical perturbation methods still apply.
importance_why : It would extend a basic structural property of mod-p quantum operations to all closed symplectic manifolds, supporting computations on product spaces.
# Log (UTC)
- 2027-01-01 08:27 Read the problem entry. Public issue search shows no earlier work on it.
- 2027-01-01 08:33 Localization probe of the isotropy correction terms. The product identity fails at t = theta = 0 in many toric examples.
- 2027-01-01 08:33 Independent degree 2 localization. Corrected counts are integers in all tested cases.
- 2027-01-01 08:34 Family for p = 2, 3, 5 gives correction 1, so the count is -1 against 0 on the product side.
- 2027-01-01 08:35 Wrote the plan. Open step: compare the global chart with the algebraic obstruction bundle.
# Sources opened
- https://arxiv.org/abs/2607.25960 : Theorem 1.11 (product identity, monotone case) and Remark 1.12 (general case left open).
- https://arxiv.org/abs/2606.15847 : Theorem H, footnote to Theorem C, Definition 1.3 and the text after it, se
[... 4360 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:36:12

````
command:
cd /PAPERS; sed -n '385,410p' 2606.15847.txt; echo; echo =====; sed -n '10135,10380p' 2606.15847.txt

description:
Read definition of the quantum Steenrod operation
````

### TOOL RESULT  2027-01-01T08:36:12

````
resp. (${\sf p}>2$)

$St_{\sf p}:H^{*}(X;{\bf F}_{\sf p})\to H^{*}(X;{\bf F}_{\sf p}[\mathtt{U}]\langle\uptheta\rangle)\subseteq H^{*}(X;\widetilde{\bf K}_{\sf p}).$

The map $St_{\sf p}$ is additive and linear over ${\bf F}_{\sf p}$. Moreover, if we regard $\mathtt{U}$ of degree $2$ and $\uptheta$ of degree $1$, then $St_{\sf p}$ multiplies the grading by ${\sf p}$. Fukaya proposed the idea of defining quantum Steenrod operation [ 31 ] . It has been adapted in the Floer setting by Seidel [ 61 ] and Shelukhin–Zhao [ 62 ] and in the quantum cohomology setting by Wilkins [ 72 ] and Seidel–Wilkins [ 59 ] . A key point in the construction is the integrality of curve counts, which then admit well-defined mod ${\sf p}$ reduction. Hence the existing constructions are all restricted to monotone or semipositive settings. The FOP perturbation method developed in [ 13 ] allows one to extend to the general setting.

###### Theorem H (Quantum Steenrod operation on general symplectic manifold) .

For any compact symplectic manifold $(X,\omega)$, for each prime ${\sf p}$, there are well-defined additive maps

$\begin{split}QSt_{2}:&\ H^{k}(X;{\bf F}_{2})\to H^{2k}(X;\Lambda_{{\bf F}_{2}{[\![\uptheta]\!]}}^{\Pi})\subseteq H^{2k}(X;\Lambda_{\tilde{\bf K}_{2}}^{\Pi}),\ ({\sf p}=2)\\
QSt_{\sf p}:&\ H^{k}(X;{\bf F}_{\sf p})\to H^{{\sf p}k}(X;\Lambda_{{\bf F}_{\sf p}{[\![\mathtt{U}]\!]}}^{\Pi}\langle\uptheta\rangle)\subseteq H^{{\sf p}k}(X;\Lambda_{\widetilde{\bf K}_{\sf p}}^{\Pi})\ ({\sf p}>2)\end{split}$

satisfying the following conditions.

(1)

The classical part (i.e., setting the Novikov parameter to be zero) of $QSt_{\sf p}$ coincides with the classical Steenrod operation.

(2)

When $(X,\omega)$ is semipositive, $QSt_{\sf p}$ coincides with the quantum Steenrod operation defined by Seidel–Wilkins [ 59 ] (which, in ${\sf p}=2$ and monotone case, agrees with Wilkins’ definition of quantum Steenrod square in [ 72 ] ).

##### 1.2.2. Equivariant Floer cohomology

The Floer-theoretic version of the Steenrod operation has played important roles in many recent dynamical applications of Floer theory, see [ 61 ] [ 63 , 64 , 65 ] [ 21 ] etc. In this paper, we also generalize the construction of the Floer-theoretic Steenrod operation to general compact symplectic manifolds. Let $CF^{*}(H)$ be a Floer chain complex associated to a nondegenerate Hamiltonian $H$, a compatible almost complex structure $J$, and a system of choices $\Xi$; to simplify notation, we suppress $J$ and $\Xi$ from the notation.

=====
### 24. Quantum Steenrod Operations—Proof of Theorem H

The classical Steenrod operation can be viewed as a ${{\mathbb{Z}}_{\sf p}}$-equivariant extension of the map $x\mapsto x^{\sf p}$ in cohomology in characteristic ${\sf p}$. Proposed by Fukaya [ 31 ] , the quantum Steenrod operation deforms the classical one in analogy to the case that the quantum cup product deforms the classical cup product. Under topological restrictions such as monotonicity, the quantum Steenrod operation has been constructed by Seidel [ 61 ] , Wilkins [ 72 ] , and Seidel–Wilkins [ 59 ] (see also the recent survey by Wilkins [ 73 ] ).

The use of the FOP transverse perturbations allows us to define integer, hence ${\bf F}_{\sf p}$-counts of pseudoholomorphic curves, leading to a definition of the quantum Steenrod operation on all compact symplectic manifolds. In this section we go over the construction using the Morse model.

#### 24.1. Geometric setup

##### 24.1.1. The flow categories and bimodules associated to quantum Steenrod operation

Fix a prime ${\sf p}$. Let $(X,\omega)$ be a compact symplectic manifold and $J$ be a compatible almost complex structure. We abbreviate the data $(X,\omega,J)$ by $X$. We can reduce the consideration to a fixed $J$ using argument such as continuation maps. Therefore we will not address the dependence on $J$. Recall

$\Pi=\frac{\pi_{2}(X)}{{\rm ker}\omega\cap{\rm ker}c_{1}}.$

Let $(f,g)$ be a Morse–Smale pair on $X$ which defines a Mor
[... 19379 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:37:18

````
command:
cd /PAPERS; sed -n '80,240p' 2201.02688.txt | cut -c1-1800; grep -n '^#' 2201.02688.txt | head -120

description:
Read introduction and headings of FOP paper
````

### TOOL RESULT  2027-01-01T08:37:18

````
A normal complex structure on ${\mathcal{U}}$ resp. ${\mathcal{E}}$ consists of $G$-invariant complex structures on fibers of ${\mathcal{N}}_{\gamma}$ resp. $\check{\mathcal{E}}_{\gamma}$ for all isotropy types $\gamma$ which are “compatible” between adjacent strata (see Section 2 for the rigorous definition). In particular, if ${\mathcal{U}}$ and ${\mathcal{E}}$ are normally complex, then the isotropy types appearing are those $(G,V,W)$ with $\check{V}_{G}$, $\check{W}_{G}$ being complex representations; such isotropy types are called normally complex isotropy types .

For the purpose of dealing with infinite-dimensional situations, we need to introduce the stabilization of isotropy types. A normally complex isotropy type $(G,V,W)$ can be stabilized to $(G,V\oplus R,W\oplus R)$ where $R$ is a normally complex representation (cf. Definition 2.13 ). Let $\underline{\smash{\mathbb{\Gamma}}}^{\rm NC}$ be the set of all complex isotropy types modulo stabilization, which has induced partial order induced from inclusions of groups and representations. Let $\underline{\smash{\mathbb{\Gamma}}}_{k}^{\rm NC}\subseteq\underline{\smash{\mathbb{\Gamma}}}^{\rm NC}$ be the subset of elements whose virtual dimension ${\rm dim}_{\mathbb{R}}(V)-{\rm dim}_{\mathbb{R}}(W)$ is equal to $k\in{\mathbb{Z}}$. There is a special maximal element $\gamma_{k}^{*}\in\underline{\smash{\mathbb{\Gamma}}}_{k}^{\rm NC}$ represented by $(\{1\},{\mathbb{R}}^{m},{\mathbb{R}}^{n})$ with $m-n=k$.

Our main technical result is stated as the following blackbox-type theorem.

###### Theorem 1.1 .

Suppose ${\mathcal{U}}$ is a normally complex orbifold without boundary and ${\mathcal{E}}\to{\mathcal{U}}$ is a normally complex vector bundle. Let $\Gamma({\mathcal{U}},{\mathcal{E}})$ be the space of smooth sections. Then there is a $C^{0}$-dense 3 3
3

In general it is not $C^{1}$ -dense. See Remark 2.43 . subset $\Gamma^{\rm FOP}({\mathcal{U}},{\mathcal{E}})\subseteq\Gamma({\mathcal{U}},{\mathcal{E}})$ whose elements are called FOP transverse sections satisfying the following properties.

(1)

(Classical Transversality) If ${\mathcal{U}}$ is a manifold, FOP transversality is equivalent to classical transversality.

(2)

(Locality) The restrictions of FOP transverse sections to open subsets are still FOP transverse.

(3)

(Extension Property I) For any pair of closed subsets ${\mathcal{Y}}\subseteq{\mathcal{Y}}^{\prime}$ and open neighborhoods ${\mathcal{V}}\subseteq{\mathcal{U}}$ of ${\mathcal{Y}}$ and ${\mathcal{V}}^{\prime}\subseteq{\mathcal{U}}$ of ${\mathcal{Y}}^{\prime}$ , if ${\mathcal{S}}\in\Gamma^{\rm FOP}({\mathcal{V}},{\mathcal{E}}|_{{\mathcal{V}}})$ , then there exists ${\mathcal{S}}^{\prime}\in\Gamma^{\rm FOP}({\mathcal{V}}^{\prime},{\mathcal{E}}|_{{\mathcal{V}}^{\prime}})$ which agrees with ${\mathcal{S}}$ near ${\mathcal{Y}}$ .

(4)

(Extension Property II) Let ${\mathcal{X}}\subseteq{\mathcal{U}}$ be a suborbifold with ordinary normal bundle (Definition 2.4 ), which implies that ${\mathcal{X}}$ and ${\mathcal{E}}|_{\mathcal{X}}$ are normally complex. Let ${\mathcal{S}}_{\mathcal{X}}:{\mathcal{X}}\to{\mathcal{E}}|_{{\mathcal{X}}}$ be an FOP transverse section. Then there exists an FOP transverse extension of ${\mathcal{S}}_{\mathcal{X}}$ to ${\mathcal{U}}$ .

(5)

(Product Property) Let ${\mathcal{U}}^{\prime}$ be another normally complex orbifold and ${\mathcal{E}}^{\prime}\to{\mathcal{U}}^{\prime}$ be a normally complex vector bundle. Then the product map

$\Gamma({\mathcal{U}},{\mathcal{E}})\times\Gamma({\mathcal{U}}^{\prime},{\mathcal{E}}^{\prime})\to\Gamma({\mathcal{U}}\times{\mathcal{U}}^{\prime},{\mathcal{E}}\boxplus{\mathcal{E}}^{\prime})$

sends products of FOP transverse sections to FOP transverse sections.

(6)

(Stabilization Property) If $\pi_{\mathcal{F}}:{\mathcal{F}}\to{\mathcal{U}}$ is a normally complex orbifold vector bundle, 4 4
4

The total space ${\mathcal{F}}$ has a canonical concordance class of normal complex structures. then the st
[... 17162 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:37:19

````
command:
cd /PAPERS; grep -n '^#' 2606.15847.txt | cut -c1-110 | head -330

description:
List headings of the Bai-Xu paper
````

### TOOL RESULT  2027-01-01T08:37:19

````
1:# Integral Hamiltonian Floer theory: Foundations
5:## Abstract
13:# Integral Hamiltonian Floer Theory: Foundations Thanks: The first author is supported by NSF DMS-2404843 T
28:###### Abstract.
34:### 1. Introduction
64:#### 1.1. Main results on Floer complexes
66:##### 1.1.1. Floer complexes and Floer homology
102:###### Theorem A (Floer chain complex) .
116:###### Theorem B (Continuation Map) .
158:##### 1.1.2. Pair-of-pants product
162:###### Theorem C (Pair-of-pants product) .
199:##### 1.1.3. Poincaré duality
203:###### Theorem D (Poincaré duality) .
239:##### 1.1.4. PSS map and isomorphism
243:###### Theorem E (PSS and SSP maps) .
272:###### Theorem F .
276:###### Remark 1.1 .
282:###### Corollary 1.2 (Integral Arnold conjecture, cf. [ 14 ] ) .
288:###### Definition 1.3 .
305:###### Corollary 1.4 (Seidel representation) .
309:###### Proof.
318:##### 1.1.5. Comparison with known construction
322:###### Theorem G .
328:###### Remark 1.5 .
340:#### 1.2. Main results on equivariant Floer theory and Steenrod operations
363:###### Remark 1.6 .
379:##### 1.2.1. The quantum Steenrod operations
391:###### Theorem H (Quantum Steenrod operation on general symplectic manifold) .
408:##### 1.2.2. Equivariant Floer cohomology
412:###### Theorem I (Equivariant Floer cohomology) .
452:###### Remark 1.7 .
470:##### 1.2.3. Floer-theoretic Steenrod operation
472:###### Theorem J (Floer-theoretic Steenrod operation) .
518:#### 1.3. Main results on quantitative Floer theory
522:##### 1.3.1. Action filtration and spectral invariants
526:###### Theorem K (Filtered Floer complex and continuation map) .
566:###### Definition 1.8 .
574:###### Theorem L (Spectral invariants) .
628:##### 1.3.2. Barcodes
640:###### Corollary 1.9 (Floer barcodes) .
644:###### Proof.
649:##### 1.3.3. Quantitative features of equivariant Floer theory
657:###### Theorem M (Barcode stretching under prime iteration) .
685:##### 1.3.4. Quantitative Hamiltonian Floer theory for noncontractible orbits
695:###### Definition 1.10 .
719:###### Theorem 1.11 (Filtered Floer chain complex for noncontractible periodic orbits) .
737:###### Theorem 1.12 .
773:#### 1.4. What we do “virtually”
816:##### 1.4.1. Other AMS-type regularization schemes
824:#### 1.5. Structure of the paper
828:#### 1.6. Acknowledgements
832:## Part I FORMAL NOTIONS
834:### Outline of Part 1
838:### 2. Regular Stratification Categories
840:#### 2.1. Regular posets
844:##### 2.1.1. Partially ordered sets
854:###### Remark 2.1 .
864:###### Notation 2.2 .
870:###### Definition 2.3 .
894:###### Definition 2.4 .
919:###### Definition 2.5 .
931:###### Remark 2.6 .
937:###### Lemma 2.7 (Properties of regular posets) .
973:###### Proof.
996:###### Definition 2.8 .
1000:###### Proposition 2.9 .
1004:###### Proof.
1009:#### 2.2. Regular stratification categories and presentations
1011:###### Definition 2.10 .
1027:#### 2.3. Stratified spaces, manifolds, and pseudomanifolds
1029:##### 2.3.1. Regularly stratified spaces
1033:###### Definition 2.11 .
1066:###### Remark 2.12 .
1072:###### Definition 2.13 .
1096:##### 2.3.2. Notations for corners
1104:###### Definition 2.14 .
1125:##### 2.3.3. Stratified pseudomanifolds
1127:###### Definition 2.15 .
1139:###### Definition 2.16 .
1157:###### Definition 2.17 .
1163:### 3. Kuranishi Spaces
1171:#### 3.1. Kuranishi spaces
1173:###### Definition 3.1 .
1185:##### 3.1.1. Morphisms of Kuranishi spaces
1189:###### Definition 3.2 .
1201:###### Definition 3.3 (Conjugation) .
1205:###### Definition 3.4 (Stabilization) .
1220:###### Definition 3.5 (Shrinking and open embedding) .
1230:###### Definition 3.6 (Group enlargement) .
1244:###### Definition 3.7 (Morphisms of Kuranishi spaces) .
1255:###### Remark 3.8 .
1261:###### Definition 3.9 .
1265:###### Proposition 3.10 .
1269:###### Proof.
1274:##### 3.1.2. Free quotients
1278:###### Definition 3.11 .
1286:#### 3.2. Rigidified embeddings
1290:###### Definition 3.12 .
1318:###### Lemma 3.13 .
1330:###### Proof.
1335:###### Remark 3.14 
[... 8083 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:37:24

````
command:
cd /PAPERS; grep -n '^#' 2201.02688.txt | awk -F: '$1>1420' | cut -c1-100 | head -130; sed -n '1038,1075p;1189,1222p' 2201.02688.txt | cut -c1-1500

description:
Read normally complex section definitions
````

### TOOL RESULT  2027-01-01T08:37:24

````
1423:###### Definition 3.3 .
1452:###### Definition 3.4 .
1462:###### Definition 3.5 .
1476:###### Proposition 3.6 .
1492:###### Proof.
1497:###### Remark 3.7 .
1503:###### Proposition 3.8 .
1507:###### Proof.
1512:### 3.2. The canonical Whitney stratifications on the variety $Z$
1516:#### 3.2.1. The variety $Z$
1541:###### Proposition 3.9 .
1545:###### Proof.
1558:###### Remark 3.10 .
1562:#### 3.2.2. The canonical Whitney stratification
1591:###### Example 3.11 .
1615:###### Example 3.12 .
1629:#### 3.2.3. Invariance
1631:###### Proposition 3.13 .
1639:###### Proof.
1654:#### 3.2.4. Change of degrees
1664:###### Proposition 3.14 .
1676:###### Proof.
1681:#### 3.2.5. Change of groups
1696:###### Proposition 3.15 .
1723:###### Proof.
1728:#### 3.2.6. Product
1736:###### Proposition 3.16 .
1747:###### Proof.
1752:#### 3.2.7. Stabilization property
1756:###### Proposition 3.17 .
1781:###### Proof.
1786:###### Remark 3.18 .
1790:### 3.3. The set of universal strata
1794:#### 3.3.1. Category of NC triples
1796:###### Definition 3.19 .
1824:#### 3.3.2. A particular category
1832:###### Lemma 3.20 .
1836:###### Proof.
1857:#### 3.3.3. The universal strata
1883:###### Lemma 3.21 .
1889:###### Proof.
1905:###### Lemma 3.22 .
1917:### 3.4. Proof of Proposition 3.14
1927:###### Lemma 3.23 .
1931:###### Proof.
1940:###### Lemma 3.24 .
1961:###### Proof of Proposition 3.14 .
1970:###### Proof of Lemma 3.24 .
2001:### 3.5. Proof of Proposition 3.16
2005:###### Lemma 3.25 .
2021:###### Proof.
2042:###### Proof of Proposition 3.16 .
2052:### 3.6. Proof of Proposition 3.17
2089:###### Lemma 3.26 .
2095:###### Lemma 3.27 .
2103:###### Proof of Proposition 3.17 .
2118:###### Proof of Lemma 3.26 .
2131:###### Proposition 3.28 .
2135:###### Proof of Lemma 3.27 .
2222:### 3.7. Proof of Proposition 3.15
2226:###### Definition 3.29 .
2238:###### Lemma 3.30 .
2242:###### Proof.
2249:###### Lemma 3.31 .
2265:###### Proof.
2270:###### Lemma 3.32 .
2274:###### Proof.
2305:###### Proof of Proposition 3.15 .
2330:#### 3.7.1. Proof of Lemma 3.30
2332:###### Lemma 3.33 .
2345:###### Proof.
2401:#### 3.7.2. More preparations for Lemma 3.31
2403:###### Lemma 3.34 .
2407:###### Proof.
2424:###### Lemma 3.35 .
2433:###### Proof.
2458:#### 3.7.3. Proof of Lemma 3.31
2505:## 4. FOP Transverse Sections
2509:### 4.1. FOP transverse bundle maps
2517:###### Definition 4.1 .
2531:###### Lemma 4.2 .
2535:###### Proof.
2540:###### Lemma 4.3 .
2544:###### Proof.
2563:###### Lemma 4.4 .
2567:###### Proof.
2584:###### Lemma 4.5 .
2588:###### Proof.
2601:###### Lemma 4.6 .
2605:###### Proof.
2616:### 4.2. FOP transverse sections
2622:###### Definition 4.7 .
2632:###### Lemma 4.8 .
2636:###### Proof.
2641:###### Lemma 4.9 .
2645:###### Proof.
2652:###### Proposition 4.10 .
2656:###### Proof.
2689:### 4.3. Proof of Theorem
2692:#### 4.3.1. FOP transverse sections on orbifolds, classical transversality, and locality
2696:###### Definition 4.11 .
2718:#### 4.3.2. Density of FOP transverse sections and Extension Property I
2720:###### Proposition 4.12 .
2724:###### Proof.
2766:#### 4.3.3. Extension property II
2792:#### 4.3.4. Product property
2816:#### 4.3.5. Stratified transversality
2828:#### 4.3.6. Stabilization property
2858:#### 4.3.7. Stratification of zero locus
2905:## 5. Integral Euler Cycles
2909:### 5.1. Derived orbifold bordism
2911:###### Definition 5.1 .
2939:###### Definition 5.2 .
2976:###### Definition 5.3 .
2994:###### Proposition 5.4 .
3000:###### Proof.
3026:### 5.2. Definition of the Euler cycles
3034:###### Theorem 5.5 .
3048:###### Definition 5.6 .
3056:###### Lemma 5.7 .
3060:###### Proof.
3065:###### Proposition 5.8 .
3077:###### Proof.
3082:###### Proof of Theorem 5.5 .
3098:###### Lemma 5.9 .
3104:###### Proof.
3109:###### Lemma 5.10 .
3117:###### Proof.
3126:###### Lemma 5.11 .
3132:###### Proof.
#### 2.5.1. Normally complex maps between representations

We first discuss equivariant polynomial maps between representations. Let $G$ be a finite group a
[... 4313 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:37:25

````
command:
cd /PAPERS; sed -n '1343,1498p;1605,1697p' 2606.15847.txt | cut -c1-1600

description:
Read normal complex structure definitions
````

### TOOL RESULT  2027-01-01T08:37:25

````
#### 3.3. Stable complex structures and normal complex structures

Next, we discuss stable and normal complex structures on Kuranishi spaces. Geometrically, such structures arise from index-theoretic considerations of (virtual) tangent bundles of moduli spaces of pseudoholomorphic curves. Such structures are also instrumental for incorporating the FOP perturbation scheme to define integral invariants.

##### 3.3.1. Stable morphisms of vector bundles

We start with a few basic definitions.

###### Definition 3.16 .

Let $G$ be a Lie group, $V$ be a $G$-space, and $E\to V$ be an equivariant vector bundle.

(1)

Let $F\to V$ be another $G$-equivariant vector bundle. A $G$-equivariant stable (iso)morphism from $E$ to $F$ is an equivalence class of triples $(R^{-},R^{+},\tau)$ where $R^{\pm}$ are a pair of real vector spaces (viewed as trivial representations of $G$) and

$\tau:\underline{\smash{R}}^{-}\oplus E\to\underline{\smash{R}}^{+}\oplus F$

is a $G$-equivariant (iso)morphism of vector bundles. The equivalence relation is induced by $(R^{-},R^{+},\tau)\sim(R^{-}\oplus W,R^{+}\oplus W,\tau\oplus{\rm Id}_{\underline{\smash{W}}})$ where $W$ is another real vector space. Denote a stable (iso)morphism by

$\tau:E\overset{s}{\to}F.$

(2)

If $E,F$ are complex vector bundles, then a stable (iso)morphism $\tau:E\overset{s}{\to}F$ is called complex if it is represented by a triple $(R^{-},R^{+},\tau)$ where $R^{\pm}$ are complex vector spaces and $\tau$ is a complex vector bundle map.

One can verify that stable morphisms can be composed and stable isomorphisms admit inverses as stable isomorphisms.

##### 3.3.2. Stable complex structures

###### Definition 3.17 .

Let $G$ be a Lie group, $V$ be a $G$-space, and $E\to V$ be a $G$-equivariant vector bundle.

(1)

A $G$ -invariant stable complex structure on $E$ consists of an equivalence class of pairs $(\tau,F)$ where $F\to V$ is a $G$-equivariant complex vector bundle and $\tau:E\overset{s}{\to}F$ is a $G$-equivariant stable isomorphism. The equivalence relation is generated by the following relation: $(\tau_{1},F_{1})$ and $(\tau_{2},F_{2})$ are equivalent if there is a commutative diagram

$\textstyle{E\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces}$ $\scriptstyle{\tau_{1}}$ $\scriptstyle{{\rm Id}_{E}}$ $\textstyle{F_{1}\ignorespaces\ignorespaces\ignorespaces\ignorespaces}$ $\textstyle{E\ignorespaces\ignorespaces\ignorespaces\ignorespaces}$ $\scriptstyle{\tau_{2}}$ $\textstyle{F_{2}}$

of stable isomorphisms where the right vertical arrow is a complex stable isomorphism.

(2)

Suppose $E_{1}$ and $E_{2}$ are $G$-equivariant stably complex vector bundles over a $G$-space $V$. A $G$-equivariant stable (iso)morphism $f:E_{1}\overset{s}{\to}E_{2}$ is said to be stably complex if there exist representatives $(\tau_{1},F_{1})$ and $(\tau_{2},F_{2})$ of their stable complex structures and a commutative diagram of stable (iso)morphisms

$\textstyle{E_{1}\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces}$ $\scriptstyle{\tau_{1}}$ $\scriptstyle{f}$ $\textstyle{F_{1}\ignorespaces\ignorespaces\ignorespaces\ignorespaces}$ $\textstyle{E_{2}\ignorespaces\ignorespaces\ignorespaces\ignorespaces}$ $\scriptstyle{\tau_{2}}$ $\textstyle{F_{2}}$

where the right vertical arrow is a $G$-equivariant complex stable (iso)morphism.

(3)

Let $V$ be a smooth $G$-manifold (with boundary and corners). A $G$-equivariant stable complex structure on $V$ is a $G$-equivariant stable complex structure on $TV$. Notice that for each stratum $\partial^{\alpha}V\subseteq V$, the stable complex structure on $TV$ induces a stable complex structure on $T(\partial^{\alpha}V)$ because the normal direction is trivial.

Now we consider smooth Kuranishi space $K=(G,V,E,S)$ such that the $G$-action on $V$ has only finite stabilizers. In this setting, $TV$ contains a trivial subbundle isomorphic to $\underline{\smash{\
[... 12722 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:37:30

````
command:
cd /PAPERS; grep -n '^#' 2606.15847.txt | awk -F: '$1>5200 && $1<8200' | grep -v -i 'proof' | cut -c1-110 | grep '####\? 1[3-9]\.\|##### 1[3-9]' | head -90; grep -n '{\\mathfrak{g}}\|T_{1}({\\mathcal{G}}' 2606.15847.txt | awk -F: '$1>5200 && $1<8500{print $1": "substr($0,1,220)}' | head -40

description:
Locate the AMS smoothing and complex structure sections
````

### TOOL RESULT  2027-01-01T08:37:30

````
5292:### 14. The Flow Categories, Multimodules, and Homotopies of Domains
5296:#### 14.1. Monotone flow categories, multimodules, and homotopies
5298:##### 14.1.1. Monotone flow category
5349:##### 14.1.2. Monotone flow multimodules and homotopies
5455:#### 14.2. The category of curves
5518:##### 14.2.1. Lateral lines
5534:##### 14.2.2. Rigidifications
5587:##### 14.2.3. Stable complex structure
5637:#### 14.3. Construction of the domain flow categories
5641:##### 14.3.1. Some Lie groups and homogeneous spaces
5695:##### 14.3.2. Moduli spaces of cylinders in projective spaces
5735:##### 14.3.3. Orientations
5739:##### 14.3.4. Concatenation of cylinders
5809:##### 14.3.5. Rigidification
5896:##### 14.3.6. Stable complex structure
5927:##### 14.3.7. Orientation and concatenation
5948:#### 14.4. Multimodules and homotopies for smooth domains
5994:##### 14.4.1. Structural maps
6085:##### 14.4.2. Rigidification and stable complex structure
6114:##### 14.4.3. Homotopies
6134:##### 14.4.4. The case of cigar bimodule
6164:##### 14.4.5. The case of Poincaré duality multimodule
6192:### 15. Relatively Smooth AMS lifts
6196:#### 15.1. Integral modification of topological energy
6388:##### 15.1.1. Pullback the domain flow category, multimodule, and homotopy
6471:#### 15.2. Framed maps
6475:##### 15.2.1. Category of families of framed maps
6519:##### 15.2.2. Group reductions
6551:##### 15.2.3. Modification of energy density
6571:##### 15.2.4. Floer admissible maps
6615:##### 15.2.5. The structural maps
6658:##### 15.2.6. Group reductions
6709:##### 15.2.7. Linearizing the group reduction
6731:#### 15.3. The topological Kuranishi lifts
6733:##### 15.3.1. Thickening data
6806:##### 15.3.2. The thickenings
6903:##### 15.3.3. Transversality
6970:##### 15.3.4. The topological AMS lifts
7007:##### 15.3.5. Multimodules and homotopies
7147:#### 15.4. Relatively smooth AMS lifts
7151:##### 15.4.1. Relative spaces and relative smooth structures
7215:##### 15.4.2. The category of relative smooth Kuranishi spaces
7292:### 16. Vertical Normal Complex Structures and orientations
7294:#### 16.1. Main statements about normal complex structures
7339:#### 16.2. Abouzaid–Blumberg’s construction for a single moduli space
7343:##### 16.2.1. A complex-linear Cauchy–Riemann operator and an interpolation
7489:##### 16.2.2. An extended index bundle
7531:##### 16.3.1. An extended Kuranishi flow category
7594:##### 16.3.2. The construction of the normal complex structure
8132:#### 16.5. Orientations
8168:### 17. Stable Smoothings
8172:#### 17.1. Main results about stable smoothings
5683: 5683:$Q_{d}:={\mathfrak{g}}_{d}^{\mathbb{C}}/{\mathfrak{g}}_{d}.$
5855: 5855:$\zeta_{21}^{Q}:Q_{1}={\mathfrak{g}}_{1}^{\mathbb{C}}/{\mathfrak{g}}_{1}\to Q_{2}={\mathfrak{g}}_{2}^{\mathbb{C}}/{\mathfrak{g}}_{2}$
8469: 8469:${\mathfrak{g}}\oplus Q$
8473: 8473:$\tilde{K}:={\rm Stab}_{\mathfrak{g}}(K)=(G,\tilde{V},\tilde{E},\tilde{S}).$
8477: 8477:${\mathfrak{g}}_{\tilde{V}}\subseteq T\tilde{V}$
8479: 8479:be the subbundle spanned by infinitesimal $G$-actions. Then by Definition 3.24 , it remains to construct $G$-equivariant NC structures on the bundles $T\tilde{V}/{\mathfrak{g}}_{\tilde{V}}$. Indeed, for each chart $
8481: 8481:$T\tilde{V}=\pi^{*}TV\oplus\underline{\smash{\mathfrak{g}}}$
8485: 8485:$\pi^{*}TV\cong(\pi^{*}TV\oplus\underline{\smash{\mathfrak{g}}})/{\mathfrak{g}}_{\tilde{V}}.$
8489: 8489:$TV\cong{\mathfrak{g}}_{V}^{\bot}\oplus{\mathfrak{g}}_{V}.$
8491: 8491:Notice that ${\mathfrak{g}}_{V}$ is isomorphic with the trivial bundle $\underline{\smash{\mathfrak{g}}}$. Then define
8493: 8493:$\pi^{*}TV\cong\pi^{*}({\mathfrak{g}}_{V}^{\bot})\oplus\pi^{*}{\mathfrak{g}}_{V}\to\pi^{*}(TV\oplus\underline{\smash{\mathfrak{g}}})$
8495: 8495:by sending $\pi^{*}{\mathfrak{g}}_{V}$ into $\pi^{*}TV$ while sending $\pi^{*}{\mathfrak{g}}_{V}$ onto $\underline{\smash{\mathfrak{g}}}$. It is then easy to see that the composition
8497: 8497:$\pi^{*}TV\to\pi^{*}(TV\oplus\underline{\smash{\mathfra
[... 135 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:37:32

````
command:
cd /PAPERS; sed -n '2505,2535p;2616,2660p;2692,2716p;2816,2858p' 2201.02688.txt | cut -c1-1300; grep -n '^#' 2201.02688.txt | awk -F: '$1>3130 && $1<4200' | cut -c1-100

description:
Read FOP transverse section definitions
````

### TOOL RESULT  2027-01-01T08:37:32

````
## 4. FOP Transverse Sections

In this section we define the space of FOP transverse sections and prove Theorem 1.1 . Roughly speaking, a normally complex section is FOP transverse if it induces a certain map that is transverse to the variety $Z$ equipped with the canonical Whitney stratification specified in the previous section. The properties of the canonical Whitney stratifications allow us to deduce properties of FOP transverse sections. Within this section, let $({\mathcal{U}},{\mathcal{E}})$ be an NC pair (Definition 2.17 ), i.e., a normally complex vector bundle ${\mathcal{E}}$ over a normally complex orbifold ${\mathcal{U}}$.

### 4.1. FOP transverse bundle maps

We first discuss the FOP transversality on the local model. Let $(G,F,E)$ be a family NC triple over a smooth manifold $X$. Recall that one has the space

$C_{G}^{\rm NC}(F,E)\subseteq C_{G}^{\infty}(F,E)$

of normally complex bundle maps (Definition 2.45 ).

###### Definition 4.1 .

Consider an NC bundle map $S\in C_{G}^{\rm NC}(F,E)$ and a lift ${\mathfrak{p}}:F\to\widehat{\rm Poly}{}_{G}^{d}(F,E)$ (Definition 2.46 ).

(1)

The lift ${\mathfrak{p}}$ is said to be FOP transverse at $(x,v)\in F$ if $d\geq d_{1}(G,V,W)$ of Proposition 3.14 where $V$ and $W$ are fibers of $F$ and $E$ respectively, and if the graph ${\rm graph}({\mathfrak{p}})\subseteq M^{d}(G,F,E)$ is transverse to the canonical Whitney stratification of $Z^{d}(G,F,E)$ at $(x,v,{\mathfrak{p}}(x,v))$.

(2)

$S$ is said to be FOP transverse at $(x,v)\in F$ if there exists a lift ${\mathfrak{p}}$ which is FOP transverse at $(x,v)$.

We show that the transversality condition is independent of the lift.

###### Lemma 4.2 .

Let ${\mathfrak{p}}:F\to\widehat{\rm Poly}{}_{G}^{d}(F,E)$ and ${\mathfrak{p}}^{\prime}:F\to\widehat{\rm Poly}{}_{G}^{d^{\prime}}(F,E)$ be two lifts of $S:F\to E$, then ${\mathfrak{p}}$ is FOP transverse at $(x,v)$ if and only if ${\mathfrak{p}}^{\prime}$ is FOP transverse at $(x,v)$.

###### Proof.
### 4.2. FOP transverse sections

Suppose $({\mathcal{U}},{\mathcal{E}})$ is equipped with a straightening $({\mathcal{U}}^{\#},{\mathcal{E}}^{\#})$ (Definition 2.35 ). Let $\hat{C}=(G,U,E,\hat{\psi})$ be a bundle chart for ${\mathcal{E}}\to{\mathcal{U}}$. Then for each $U$-essential subgroup $H\subseteq G$, near $U_{H}$ a section $S:U\to E$ can be identified with a nonlinear bundle map

$S_{H}^{\#}:N^{\epsilon}U_{H}\to E|_{U_{H}}.$

###### Definition 4.7 .

We say that a $G$-equivariant section $S:U\to E$ is FOP transverse at $x\in U$ if it is an NC section in a neighborhood of $x$ and if the NC bundle map

$S_{G_{x}}^{\#}:N^{\epsilon}U_{G_{x}}\to E|_{U_{G_{x}}}$

is FOP transverse at $(x,0)$. $S$ is said to be FOP transverse if it is FOP transverse at all points.

It is easy to see that the FOP transversality condition is invariant under chart embeddings.

###### Lemma 4.8 .

Let $\hat{C}_{i}=(G_{i},U_{i},E_{i},\hat{\psi}_{i})$, $i=1,2$ be two overlapping bundle charts of ${\mathcal{E}}\to{\mathcal{U}}$ such that ${\mathcal{S}}$ is pulled back to equivariant sections $S_{i}:U_{i}\to E_{i}$. Suppose $\psi_{1}(x_{1})=\psi_{2}(x_{2})$. Then $S_{1}$ is FOP transverse at $x_{1}$ if and only if $S_{2}$ is FOP transverse at $x_{2}$.

###### Proof.

It follows from the invariance property of the canonical Whitney stratification provided by Proposition 3.13 .
∎

###### Lemma 4.9 .

Let $S:U\to E$ be a $G$-equivariant NC section. Then the set of points $x\in U$ where $S$ is FOP transverse is open.

###### Proof.

We may assume $G_{x}=G$. Using the straightening, we may assume $S$ is an NC bundle map $S_{G}^{\#}\in C_{G}^{\rm NC}(F,E)$ with $F=NU_{G}$ and $x$ is a point in the base $X=U_{G}$. Let ${\mathfrak{p}}:F\to\widehat{\rm Poly}{}_{G}^{d}(F,E)$ be a lift of $S_{G}^{\#}$. Then by definition, ${\rm graph}({\mathfrak{p}})\subseteq M^{d}(G,F,E)$ is transverse to $Z^{d}(G,F,E)$ at $(x,0,{\mathfrak{p}}(x,0))$. By Trotman’s theorem, they are transverse at all nearby points $(y,v)$. If $H=G_{v}\
[... 9856 more characters cut ...]
````

## ASSISTANT  2027-01-01T08:37:36

Reading so far confirms the local transversality step. Next I check how the normal complex structure is put on the chart, which is the one real gap in the plan.

### TOOL CALL Bash  2027-01-01T08:37:37

````
command:
cd /PAPERS; sed -n '7294,7337p;7339,7530p' 2606.15847.txt | cut -c1-1200; echo =======; sed -n '8450,8505p' 2606.15847.txt | cut -c1-900

description:
Read construction of normal complex structure on thickenings
````

### TOOL RESULT  2027-01-01T08:37:37

````
#### 16.1. Main statements about normal complex structures

Recall that one has defined the category of relatively smooth Kuranishi spaces $\underline{\smash{\bf S^{\rm rel}Kur}}$. Given any object $K/B=(G,V/B,E,S)$, one has a well-defined vertical tangent bundle

$T^{\rm vt}V\to V$

which is a $G$-equivariant relatively smooth vector bundle. Recall the definition of equivariant normal complex structures (Definition 3.23 ). Given a relatively smooth Kuranishi space $K/B=(G,V/B,E,S)$, a relative NC structure on $K/B$ is by definition a $G$-equivariant NC structure on $T^{\rm vt}V\to V$. One can then define the category of relative NC Kuranishi spaces, denoted by

$\underline{\smash{\bf S^{\rm rel}Kur}}^{\rm NC}.$

We can also consider the rigidified and collared versions. We omit the detailed definitions.

Now we state our main theorems about the existence of fiberwise stable complex structures of Floer flow categories, multimodules, and homotopies.

###### Theorem 16.1 .

In Situation Flow(iii) , the relatively smooth AMS lift $\hat{\mathbb{F}}$ admits a set of lifts, denoted temporarily by $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}$, to ${}_{\lfloor}\underline{\smash{\bf S^{\rm rel}Kur}}_{\rm rig}^{\rm NC}$. We call such a lift a relatively NC AMS lift .

###### Proof.

See Subsection 16.3 .
∎

###### Remark 16.2 .

In the following theorem, what we call a relative NC AMS lifts of $\hat{\mathbb{F}}$ actually involves more data than the lifts to ${}_{\lfloor}\underline{\smash{\bf S^{\rm rel}Kur}}_{\rm rig}^{\rm NC}$; they also include certain choices made for the construction. The construction of the relative NC AMS lifts for multimodules actually depends on these choices, not only on the resulting lifts of the flow categories.

###### Theorem 16.3 .

In Situation Module(iii) , suppose $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}_{1},\ldots,\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}_{m};\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}^{\prime}$ are relatively NC AMS lifts of them provided by Theorem 16.1 . Then $\hat{\mathbb{X}}$ admits a set of lifts, denoted temporarily by $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{X}}}}$, to ${}_{\lfloor}\underline{\smash{\bf S^{\rm rel}Kur}}_{\rm rig}^{\rm NC}$ as a multimodule over $(\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}_{1},\ldots,\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}_{m};\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}^{\prime})$. Each of such $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{X}}}}$ is called a relatively NC AMS lifts (of ${\mathbb{X}}$ or $\hat{\mathbb{X}}$).

###### Proof.

See Subsection 16.4 .
∎

###### Theorem 16.4 .

In Situation Homotopy(iii) , suppose $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}_{1},\ldots,\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}_{m},\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{F}}}}^{\prime}$ are relatively NC AMS lifts of the involved Floer flow categories, $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{X}}}}_{0}$ and $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{X}}}}_{1}$ are relatively NC AMS lifts of the two multimodules subject to the fixed outercollaring width and the fixed list of compatible integral actions. Then the relatively smooth AMS lift $\hat{\mathbb{H}}$ admits a lift, denoted by $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{H}}}}$ temporarily, to ${}_{\lfloor}\underline{\smash{\bf S^{\rm rel}Kur}}_{\rm rig}^{\rm NC}$ as a homotopy from $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{X}}}}_{0}$ to $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{X}}}}_{1}$. We call $\hat{\vphantom{\rule{1.0pt}{5.71527pt}}\smash{\hat{\mathbb{H}}}}$ a relatively NC AMS lift (of ${\mathbb{H}}$ or $\hat{\mathbb{H}}$).

###### Proof.

A tedious reformul
[... 17118 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:37:38

````
command:
cd /PAPERS; sed -n '3026,3125p;3148,3312p' 2201.02688.txt | cut -c1-1300; head -5 ../PC-2988/notes_literature.md | cut -c1-300

description:
Read Euler cycle definition and GW section
````

### TOOL RESULT  2027-01-01T08:37:38

````
### 5.2. Definition of the Euler cycles

There is a natural transformation from the oriented bordism to the integral homology

$\Omega_{*}^{\rm SO}(\cdot)\to H_{*}(\cdot;{\mathbb{Z}})$

defined by pushing forward the fundamental classes of compact oriented manifolds. A virtual fundamental class can be viewed as a lift of this natural transformation to the derived orbifold bordism, possibly after changing the coefficients.

###### Theorem 5.5 .

For $k\in{\mathbb{Z}}$ and a universal stratum $\theta\in{\mathfrak{Z}}_{k}^{\rm univ}$, there is a natural transformation

${\rm FOP}_{\theta}:{\rm d}\Omega_{k}^{\rm ONC}(\cdot)\to H_{k+n_{k}(\theta)}(\cdot;{\mathbb{Z}})$

such that for the special maximal $\theta_{k}\in{\mathfrak{Z}}_{k}^{\rm univ}$ (corresponding to the isotropy free part of the zero locus), the composition

$\Omega_{k}^{\rm SO}\to{\rm d}\Omega_{k}^{\rm ONC}\xrightarrow{{\rm FOP}_{\theta_{k}}}H_{k}(\cdot;{\mathbb{Z}})$

agrees with the natural transformation $\Omega_{k}^{\rm SO}(\cdot)\to H_{k}(\cdot;{\mathbb{Z}})$ which takes a closed oriented manifold to its fundamental class.

The proof is to construct the Euler cycles via FOP transverse perturbations.

###### Definition 5.6 .

Let ${\mathcal{D}}=({\mathcal{U}},{\mathcal{E}},{\mathcal{S}}_{0})$ be a compact derived orbifold. A perturbation of ${\mathcal{D}}$ is a section ${\mathcal{S}}:{\mathcal{U}}\to{\mathcal{E}}$ satisfying the following condition: there exists a precompact open neighborhood ${\mathcal{U}}^{\prime}$ of ${\mathcal{S}}_{0}^{-1}(0)$ and an inner product on ${\mathcal{E}}$ such that

$|{\mathcal{S}}_{0}(x)-{\mathcal{S}}(x)|<|{\mathcal{S}}_{0}(x)|\ \ \forall x\notin\overline{{\mathcal{U}}^{\prime}}.$

In particular, ${\mathcal{S}}$ does not vanish outside $\overline{{\mathcal{U}}^{\prime}}$.

###### Lemma 5.7 .

Let ${\mathcal{D}}=({\mathcal{U}},{\mathcal{E}},{\mathcal{S}}_{0})$ be a compact and NC derived orbifold. Then there exists a smooth FOP transverse perturbation ${\mathcal{S}}:{\mathcal{U}}\to{\mathcal{E}}$. Moreover, if ${\mathcal{D}}$ has boundary and ${\mathcal{S}}_{\partial}$ is an FOP transverse perturbation of $\partial{\mathcal{D}}$, then one can take ${\mathcal{S}}$ such that ${\mathcal{S}}|_{\partial{\mathcal{U}}}={\mathcal{S}}_{\partial}$.

###### Proof.

We can choose a precompact open neighborhood ${\mathcal{U}}^{\prime}$ of ${\mathcal{S}}_{0}^{-1}(0)$ and an inner product on ${\mathcal{E}}$ such that $|{\mathcal{S}}_{0}(x)|\geq 2\delta$ for some $\delta>0$ and all $x\notin{\mathcal{U}}^{\prime}$. Then by the $C^{0}$-density of the space of FOP transverse sections, there exists an FOP transverse ${\mathcal{S}}:{\mathcal{U}}\to{\mathcal{E}}$ such that $\|{\mathcal{S}}-{\mathcal{S}}_{0}\|_{C^{0}}\leq\delta$, which defines a perturbation of ${\mathcal{D}}$. If ${\mathcal{S}}_{\partial}$ is given, notice that $\partial{\mathcal{U}}\subseteq{\mathcal{U}}$ can be viewed as a suborbifold with ordinary normal bundle (the collar). Then by ( Extension Property II ) of Theorem 1.1 , there exists an FOP perturbation extending ${\mathcal{S}}_{\partial}$ to the interior.
∎

###### Proposition 5.8 .

Let ${\mathcal{D}}=({\mathcal{U}},{\mathcal{E}},{\mathcal{S}}_{0})$ be a compact NC derived orbifold.

(1)

For each FOP transverse perturbation ${\mathcal{S}}$ and each universal stratum $\theta$ , the closure $\overline{{\mathcal{S}}^{-1}(0)_{\theta}}$ is a compact oriented Thom–Mather stratified pseudomanifold (Definition C.6 ).

(2)

If $\tilde{\mathcal{S}}$ is an FOP transverse perturbation on the product $\tilde{\mathcal{D}}=[1,2]\times{\mathcal{D}}$ with boundary restrictions denoted by ${\mathcal{S}}_{1}$ and ${\mathcal{S}}_{2}$ respectively, then the closure $\overline{\tilde{\mathcal{S}}^{-1}(0)_{\theta}}$ is a cobordism of oriented Thom–Mather stratified pseudomanifolds (Definition C.8 ).

###### Proof.

For (1), by Theorem 1.1 , the closure $\overline{{\mathcal{S}}^{-1}(0)_{\theta}}$ is a compact oriented Thom–Mather stratified space; f
[... 15422 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:37:39

````
command:
cd /PAPERS; sed -n '3612,3692p' 2606.15847.txt | cut -c1-1000; echo ======; sed -n '2526,2547p;2961,3007p' 2606.15847.txt | cut -c1-900; sed -n '6519,6550p;6733,6805p' 2606.15847.txt | cut -c1-900

description:
Read perturbation theorem, count maps, and thickening data
````

### TOOL RESULT  2027-01-01T08:37:39

````
#### 8.1. FOP perturbations

###### Definition 8.1 (Perturbations on derived orbifolds) .

Given a derived orbifold ${\mathcal{D}}=({\mathcal{U}},{\mathcal{E}},{\mathcal{S}})$, a perturbation of ${\mathcal{D}}$ (or of ${\mathcal{S}}$) is a smooth section ${\mathcal{S}}^{\prime}:{\mathcal{U}}\to{\mathcal{E}}$ such that if ${\mathcal{S}}^{-1}(0)$ is compact, then $({\mathcal{S}}^{\prime})^{-1}(0)$ is also compact.

We recall the main “black-box” type theorem proved in [ 13 ] .

###### Theorem 8.2 .

[ 13 , Theorem 1.1]
Suppose ${\mathcal{U}}$ is an NC orbifold without boundary 14 14
14

When discussing FOP transverse sections for orbifolds with boundaries and corners, the behavior near boundary and corner strata are predetermined. and ${\mathcal{E}}\to{\mathcal{U}}$ is an NC vector bundle. Let $\Gamma({\mathcal{U}},{\mathcal{E}})$ be the space of smooth sections. Then there is a $C^{0}$-dense subset $\Gamma^{\rm FOP}({\mathcal{U}},{\mathcal{E}})\subseteq\Gamma({\mathcal{U}},{\mathcal{E}})$ whose elements are called FOP transverse sections satisfying the following properties.

(1)

(Classical transversality) If ${\mathcal{U}}$ is a manifold, FOP transversality is equivalent to classical transversality.

(2)

(Locality Property) The restrictions of FOP transverse sections to open subsets are still FOP transverse.

(3)

(Extension Property) For any pair of closed subsets ${\mathcal{Y}}\subseteq{\mathcal{Y}}^{\prime}$ and open neighborhoods ${\mathcal{V}}\subseteq{\mathcal{U}}$ of ${\mathcal{Y}}$ and ${\mathcal{V}}^{\prime}\subseteq{\mathcal{U}}$ of ${\mathcal{Y}}^{\prime}$ , if ${\mathcal{S}}\in\Gamma^{\rm FOP}({\mathcal{V}},{\mathcal{E}}|_{{\mathcal{V}}})$ , then there exists ${\mathcal{S}}^{\prime}\in\Gamma^{\rm FOP}({\mathcal{V}}^{\prime},{\mathcal{E}}|_{{\mathcal{V}}^{\prime}})$ which agrees with ${\mathcal{S}}$ near ${\mathcal{Y}}$ .

(4)

(Product Property) Let ${\mathcal{U}}^{\prime}$ be another normally complex orbifold and ${\mathcal{E}}^{\prime}\to{\mathcal{U}}^{\prime}$ be a normally complex vector bundle. Then the product map

$\Gamma({\mathcal{U}},{\mathcal{E}})\times\Gamma({\mathcal{U}}^{\prime},{\mathcal{E}}^{\prime})\to\Gamma({\mathcal{U}}\times{\mathcal{U}}^{\prime},{\mathcal{E}}\boxplus{\mathcal{E}}^{\prime})$

sends products of FOP transverse sections to FOP transverse sections.

(5)

(Stabilization Property) If $\pi_{\mathcal{F}}:{\mathcal{F}}\to{\mathcal{U}}$ is rigid complex vector bundle 15 15
15

This condition was stated in [ 13 ] for more general normally complex vector bundles. When ${\mathcal{F}}$ is a rigid bundle, the total space ${\mathcal{F}}$ carries a canonical NC structure. , then the stabilization map

$\Gamma({\mathcal{U}},{\mathcal{E}})\to\Gamma({\mathcal{F}},\pi_{\mathcal{F}}^{*}{\mathcal{E}}\oplus\pi_{\mathcal{F}}^{*}{\mathcal{F}}),\quad\quad{\mathcal{S}}\mapsto\pi_{\mathcal{F}}^{*}{\mathcal{S}}\oplus\tau_{\mathcal{F}},$

where $\tau_{\mathcal{F}}:{\mathcal{F}}\to\pi_{\mathcal{F}}^{*}{\mathcal{F}}$ is the tautological section, sends FOP transverse sections to FOP transverse sections.

(6)

(Main stratum) For each ${\mathcal{S}}\in\Gamma^{\rm FOP}({\mathcal{U}},{\mathcal{E}})$ , the closure

$\overline{{\mathcal{S}}^{-1}(0)\cap{\mathcal{U}}_{\rm free}}$

is a pseudomanifold (whose dimension is ${\rm dim}{\mathcal{U}}-{\rm rank}{\mathcal{E}}$ ).

###### Definition 8.3 .

Let $\underline{\smash{\bf dOrb}}^{\rm FOP}$ resp. $\underline{\smash{\bf dOrb}}^{\rm FOP}_{\rm rig}$ be the category whose objects are

$\mathring{\mathcal{D}}:=({\mathcal{U}},{\mathcal{E}},{\mathcal{S}},{\mathcal{S}}^{\prime})$

where ${\mathcal{D}}:=({\mathcal{U}},{\mathcal{E}},{\mathcal{S}})$ is an NC derived orbifold and ${\mathcal{S}}^{\prime}:{\mathcal{U}}\to{\mathcal{E}}$ is an FOP transverse perturbation. The morphism from $\mathring{\mathcal{D}}_{1}:=({\mathcal{U}}_{1},{\mathcal{E}}_{1},{\mathcal{S}}_{1},{\mathcal{S}}_{1}^{\prime})$ to $\mathring{\mathcal{D}}_{2}:=({\mathcal{U}}_{2},{\mathcal{E}}_{2},{\mathcal{S}}_{2}
[... 15817 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:41:13

````
command:
cd /PAPERS; head -3 ../PC-2988/notes_literature.md | cut -c1-200; grep -n '^#' 2606.15847.txt | awk -F: '$1>9700 && $1<10136' | cut -c1-120; grep -n '23.3\b' 2606.15847.txt | head; sed -n '6903,6969p' 2606.15847.txt | cut -c1-1000

description:
Locate quasi-Frobenius map and transversality statements
````

### TOOL RESULT  2027-01-01T08:41:13

````
The search for earlier work is still running. It started at the same time as this session (2027-01-01 08:36 UTC) and takes 5 to 10 minutes.

This file is replaced by its report as soon as it ends. Until then start with the main route of the plan, and do not wait for it.
9707:##### 22.1.3. Equivariant cohomology of free orbits
9715:###### Lemma 22.2 .
9721:###### Proof.
9726:#### 22.2. Ring structure using Morse model
9776:### 23. Equivariant Morse and Floer Cohomology
9780:#### 23.1. Tate Equivariant Cohomology
9782:##### 23.1.1. The algebraic construction
9817:###### Remark 23.1 .
9871:###### Lemma 23.2 .
9881:###### Proposition 23.3 .
9887:###### Proof.
9892:##### 23.1.2. Novikov coefficients
9970:##### 23.1.3. Quantitative results
9986:###### Lemma 23.4 .
10006:###### Proof.
10011:#### 23.2. ${{\mathbb{Z}}_{\sf p}}$-equivariant Morse complexes
10013:##### 23.2.1. Equivariant Morse cohomology for ${{\mathbb{Z}}_{\sf p}}$-manifolds
10035:###### Lemma 23.5 .
10039:###### Proof.
10135:### 24. Quantum Steenrod Operations—Proof of Theorem H
9778:The purpose of this section is to discuss both an algebraic and Morse-theoretic approach to equivariant cohomology. The former is used for constructing the quasi-Frobenius map (cf. Equation ( 23.3 )) and the latter uses the Morse flow category discussed in the previous section to define the $\uptheta$-action on equivariant cohomology.
9849:(23.3)
9881:###### Proposition 23.3 .
10259:Then by pre-composing with the quasi-Frobenius map ( 23.3 ) one obtains a map in homology
11084:Using Proposition 23.3 , we further see that ${\it FSt}_{{\sf p}}$ is an isomorphism. This is the generalization of the localization results in [ 60 , 62 ] for general compact symplectic manifolds in Hamiltonian Floer theory. We expect that the method in this paper can also be used for proving an analogous result for the fixed point Floer cohomology associated with a general symplectic automorphism, though one needs a slight different regularization procedure.
11614:For the third item, by Corollary 27.10 , the barcodes of the two complexes $C_{{{\mathbb{Z}}_{\sf p}}}(CF(H)^{\otimes{\sf p}})$ and $CF_{{{\mathbb{Z}}_{\sf p}}}(H^{\natural{\sf p}})$ are identical. On the other hand, there exists an algebraically defined quasi-Frobenius map (see ( 23.3 ))
##### 15.3.3. Transversality

Next we deal with transversality. For this we need to set up a certain Fredholm problem. For each pair of objects $p,q$, define

$V_{pq}^{\prime}:=\Big\{(\phi,u,e)|\ \phi\in{}_{\lfloor}B^{\mathbb{F}}_{pq},e\in W_{pq}^{\mathbb{F}},u:C_{\phi}\to X\text{ satisfies }\overline{\partial}_{H}u+\nu_{pq}^{\mathbb{F}}(e)=0\Big\}.$

###### Lemma 15.17 .

There is a canonical $G_{pq}$-equivariant isomorphism $V_{pq}^{\prime}\cong V_{pq}$.

###### Proof.

We show the natural map $V_{pq}\to V_{pq}^{\prime}$ is bijective. Indeed, given any $(\phi,u,e)\in V_{pq}^{\prime}$, the set of all frames $F$ on it are related by an element of ${\mathcal{G}}_{R}$ which linearly transforms the frame. Each frame $F$ induces a map $\phi_{F}:C_{\phi}\to\mathbb{P}^{\bf d}$. The condition that $\phi_{F}=\phi$ specifies a unique frame. Hence the map $V_{pq}\to V_{pq}^{\prime}$ is surjective. As it is obviously injective and $G_{pq}$-equivariant, the lemma follows.
∎

For a fixed $\phi$, let $V_{pq}^{\prime}(\phi)\subseteq V_{pq}^{\prime}$ be the preimage of $\phi$. Then $V_{pq}^{\prime}(\phi)$ is the zero locus of a smooth Fredholm section defined on a certain Banach manifold of maps from $C_{\phi}$ to $X$; the concrete choice of the Banach manifold depends on certain Sobolev parameters.

###### Definition 15.18 .

We say that $(\phi,u,e)\in V_{pq}^{\prime}(\phi)$ is transverse if the linearization of the corresponding Fredholm section is surjective (which is independent of the Sobolev parameters). We say that the perturbation $\mathbb{W}$ is transverse if all points of $V_{pq}^{\prime}(\phi)$ for all $p,q$ are transverse.

We can choose the thicikening data appropriately s
[... 3084 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:41:14

````
command:
cd /PAPERS; sed -n '8168,8260p' 2606.15847.txt | cut -c1-900; grep -n 'Theorem 2.1\|toral\|wasserman\|uniqueness' 2606.15847.txt | head

description:
Read stable smoothing statements
````

### TOOL RESULT  2027-01-01T08:41:14

````
### 17. Stable Smoothings

We proceed with the last step of constructing the AMS lifts. The original argument of such abstract smoothing of moduli spaces was contained in [ 3 ] . The inductive argument in the setting of Floer theories was first systematically discussed in [ 14 ] .

#### 17.1. Main results about stable smoothings

In the construction we will frequently stabilize thickened moduli spaces obtained in the AMS construction. To simplify the discussion, we always stabilize by trivial complex vector bundles. We make the following formal definition.

###### Definition 17.1 .

The category $\underline{\smash{\bf Kur}}^{+}$ has objects being $(K,R)$ where $K=(G,V,E,S)$ is a Kuranishi space and $R$ is a finite-dimensional unitary complex representation of $G$. A strict embedding from $(K_{1},R_{1})$ to $(K_{2},R_{2})$ consists of a strict embedding of Kuranishi spaces $\iota_{21}:K_{1}\to K_{2}$ and an $\iota_{21}^{G}$-equivariant isometric linear embedding $\iota_{21}^{R}:R_{1}\to R_{2}$. Morphisms of $\underline{\smash{\bf Kur}}^{+}$ are unitary conjugacy classes of strict embeddings.

Similarly, one can consider the collared and rigidified versions. Then there are two natural functors from $\underline{\smash{\bf Kur}}^{+}$ to $\underline{\smash{\bf Kur}}$: the first is to forget the representation $R$; the other is to take the stabilization by $R$. What we would consider is the version

${}_{\lfloor}\underline{\smash{\bf S^{\rm rel}Kur}}_{\rm rig}^{+}$

for collared, rigidified, relatively smooth Kuranishi spaces.

###### Definition 17.2 .

A stabilizer of a flow category/multimodule/homotopy enriched in $\underline{\smash{\bf Kur}}$ is a lift to $\underline{\smash{\bf Kur}}^{+}$.

###### Remark 17.3 .

In the AMS construction, a stabilizer can be viewed as adding trivial pieces to the thickening data.

Notice that there are two natural functors from ${}_{\lfloor}\underline{\smash{\bf S^{\rm rel}Kur}}_{\rm rig}^{+}$ to ${}_{\lfloor}\underline{\smash{\bf S^{\rm rel}Kur}}_{\rm rig}$. The first is to forget the stabilizer. The second is to stabilize each Kuranishi space by the corresponding trivial vector bundle via the vertical stabilization (see Definition 15.27 ). We often freely switch between the stabilizer, which is a system of representations, and the corresponding vertical stabilization, viewed as total space of the corresponding product equivariant vector bundles.

###### Definition 17.4 .

A smoothing of a flow category/multimodule/homotopy enriched in ${}_{\lfloor}\underline{\smash{\bf Kur}}_{\rm rig}$ is a lift to ${}_{\lfloor}\underline{\smash{\bf SKur}}_{\rm rig}$. A stable smoothing of a flow category/multimodule/homotopy enriched in ${}_{\lfloor}\underline{\smash{\bf Kur}}_{\rm rig}$ consists of a lift to ${}_{\lfloor}\underline{\smash{\bf Kur}}_{\rm rig}^{+}$ and a smoothing of the corresponding stabilization.

###### Theorem 17.5 .

(Stable Smoothing Theorem)

(1)

In Situation Flow(i) , suppose $\hat{\mathbb{F}}$ is a relatively smooth AMS lift of ${\mathbb{F}}$ subject to a certain outercollaring width. Then there exists a stable smoothing of $\hat{\mathbb{F}}$ . In other words, there exists a vertical stabilization $\hat{\mathbb{F}}^{+}$ and a smoothing of $\hat{\mathbb{F}}^{+}$ . We still denote the flow category enriched in ${}_{\lfloor}\underline{\smash{\bf SKur}}_{\rm rig}$ by $\hat{\mathbb{F}}^{+}$ and call it an AMS stable smoothing of $\hat{\mathbb{F}}$ .

(2)

In Situation Module(i) , suppose $\hat{\mathbb{F}}_{1},\cdots,\hat{\mathbb{F}}_{m};\hat{\mathbb{F}}^{\prime}$ are relatively smooth AMS lifts and $\hat{\mathbb{X}}$ is a relatively smooth AMS lift as a multimodule over $(\hat{\mathbb{F}}_{1},\ldots,\hat{\mathbb{F}}_{m};\hat{\mathbb{F}}^{\prime})$ . Suppose $\hat{\mathbb{F}}_{1}^{+},\ldots,\hat{\mathbb{F}}_{m}^{+},\hat{\mathbb{F}}^{\prime}{}^{+}$ are AMS stable smoothings of $\hat{\mathbb{F}}_{1},\ldots,\hat{\mathbb{F}}_{m},\hat{\mathbb{F}}^{\prime}$ respectively. Then there exists a class
[... 7447 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:41:19

````
command:
cd /PAPERS; sed -n '9782,9880p' 2606.15847.txt | cut -c1-700; echo; sed -n '10013,10034p;10050,10130p' 2606.15847.txt | cut -c1-700; sed -n '5641,5690p' 2606.15847.txt | cut -c1-600;  head -2 ../PC-2988/notes_literature.md | cut -c1-200

description:
Read equivariant complex conventions
````

### TOOL RESULT  2027-01-01T08:41:20

````
##### 23.1.1. The algebraic construction

Fix a prime ${\sf p}$. The coefficient ring will be ${\bf F}_{\sf p}$ unless otherwise declared. Let $D$ be a ${{\mathbb{Z}}_{\sf p}}$-equivariant cochain complex with differential $d_{D}$. Let $\tau:D\to D$ be the action of the generator $\tau\in{{\mathbb{Z}}_{\sf p}}$. Define cochain complexes of ${\bf K}_{\sf p}$-modules

$C_{{{\mathbb{Z}}_{\sf p}}}(D):=D\otimes\widetilde{\bf K}_{\sf p}\cong\left\{\begin{array}[]{ll}D\otimes{\bf F}_{2}{(\!(\uptheta)\!)},&\ {\sf p}=2,\\
D\otimes{\bf F}_{\sf p}{(\!(\mathtt{U})\!)}\langle\uptheta\rangle,&\ {\sf p}>2.\end{array}\right.$

where the differential $d_{{{\mathbb{Z}}_{\sf p}}}$ is defined as follows.

(1)

When ${\sf p}=2$, $d_{{{\mathbb{Z}}_{\sf p}}}$ is $\uptheta$-linear and is determined by

$d_{{{\mathbb{Z}}_{\sf p}}}(x\otimes\uptheta^{k})=d_{D}(x)\otimes\uptheta^{k}+(1-\tau)(x)\otimes\uptheta^{k+1}.$

(23.1)

(2)

When ${\sf p}>2$, $d_{{{\mathbb{Z}}_{\sf p}}}$ is $\mathtt{U}$-linear and is determined by

$\begin{split}d_{{\mathbb{Z}}_{\sf p}}(x\otimes 1)&\ =d_{D}(x)\otimes 1+(-1)^{|x|}(1-\tau)(x)\otimes\uptheta,\\
d_{{\mathbb{Z}}_{\sf p}}(x\otimes\uptheta)&\ =d_{D}(x)\otimes\uptheta+(-1)^{|x|}(1+\tau+\cdots+\tau^{p-1})(x)\otimes\mathtt{U}.\end{split}$

(23.2)

Here $|x|$ is the cohomological grading of $x$.

The resulting cohomology, called the (Tate) equivariant cohomology of $D$, is denoted by

$H_{{{\mathbb{Z}}_{\sf p}}}(D)$

which is naturally a ${\bf K}_{\sf p}$-module.
In fact the equivariant cohomology $H_{{{\mathbb{Z}}_{\sf p}}}(D)$ can be made a module over $\widetilde{\bf K}_{\sf p}$ in a non-obvious way (unless ${\sf p}=2$). We choose to construct the module structure in the Morse-theoretic approach. We will not use the above algebraic definition formally, but only provide it for algebraic intuition.

###### Remark 23.1 .

If we work with $D\otimes{\bf K}_{\sf p}$ equipped with the same differentials ( 23.1 ) and ( 23.2 ), then we obtain the Borel-equivariant cohomology. We mostly stick with the Tate setting because of intended applications.

The equivariant complex is functorial. Namely, if $f:D\to D^{\prime}$ is a ${{\mathbb{Z}}_{\sf p}}$-equivariant chain map, then it induces a chain map

$f_{{{\mathbb{Z}}_{\sf p}}}:C_{{{\mathbb{Z}}_{\sf p}}}(D)\to C_{{{\mathbb{Z}}_{\sf p}}}(D^{\prime}).$

If $f_{0}$ and $f_{1}$ are ${{\mathbb{Z}}_{\sf p}}$-equivariantly chain homotopic, then there is a corresponding ${\bf K}_{\sf p}$-linear chain homotopy from $f_{0,{{\mathbb{Z}}_{\sf p}}}$ to $f_{1,{{\mathbb{Z}}_{\sf p}}}$.

There are two special cases of the above construction which will appear in this paper soon. The first special case is when the ${{\mathbb{Z}}_{\sf p}}$-action on the complex $D$ is trivial. In this case

$H_{{{\mathbb{Z}}_{\sf p}}}(D)\cong H(D)\otimes\widetilde{\bf K}_{\sf p}.$

Notice that this is a priori only an isomorphism of ${\bf K}_{\sf p}$-modules but not $\widetilde{\bf K}_{\sf p}$-modules.

The second special case is the ${\sf p}$-fold tensor power. Let $D$ be a non-equivariant cochain complex of ${\bf F}_{\sf p}$-vector spaces. The tensor power

$(D^{\otimes{\sf p}},d_{D}^{\otimes{\sf p}})$

has the ${{\mathbb{Z}}_{\sf p}}$-action by permuting the factors as follows: let $\tau\in{{\mathbb{Z}}_{\sf p}}$ be the generator, then $\tau$ acts on the ${\sf p}$-fold tensor product by

$\tau(x_{1}\otimes\cdots\otimes x_{\sf p})=(-1)^{|x_{1}|(|x_{2}|+\cdots+|x_{\sf p}|)}x_{2}\otimes\cdots\otimes x_{\sf p}\otimes x_{1}.$

Then one has the chain complex

$C_{{{\mathbb{Z}}_{\sf p}}}(D^{\otimes{\sf p}}).$

One can calculate the Tate equivariant cohomology by the so-called quasi-Frobenius map. This map is not induced from any chain-level construction. We first define the quasi-Frobenius map

$qF:H(D)\to H_{{{\mathbb{Z}}_{\sf p}}}(D^{\otimes{\sf p}})$

(23.3)

in the case when the differential of $D$ is trivial. In this case, $H_{{{\mathbb{Z}}_{\sf p}}}(D)\cong H(D)\otimes\widetilde{\bf K}_{\sf p}$. Define

$qF(x)=\underbr
[... 10696 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:41:20

````
command:
cd /WORK; sed -n '1,200p' probe.py; cat check_int.py family.py; head -5 runs/check_int.log; head -3 runs/family_2_0.log

description:
Read existing probe code
````

### TOOL RESULT  2027-01-01T08:41:21

````
# Defect of the Kunneth identity for FOP counts at t=theta=0, class (2B,D): D = line in Y=P^m, B = line in zero section P^k of X=P(O+O(-1)^r)->P^k
# FOP = GW_Q - int_F alpha * c_rho(E_- - N_-), F = Z/2 twisted sector. Only F terms can differ.
import itertools, sys
from fractions import Fraction as Q
from math import factorial
from functools import lru_cache
def mul(a,b,n):
    c=[Q(0)]*(n+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if i+j<=n: c[i+j]+=x*y
    return c
def lin(w,n): return ([Q(1),Q(w)]+[Q(0)]*n)[:n+1]
def inv(w,n): return [Q(-w)**i for i in range(n+1)]
def vertex(n,ws,j,nodemark,special=None):
    """int_{Mbar_{0,n}} psi0^j prod 1/(w-psi); nodemark: psi0 mark sits here"""
    if not nodemark and j: raise ValueError
    if n==1: return ws[0]
    if n==2:
        if len(ws)==2: return 1/(ws[0]+ws[1])
        return (-ws[0])**j if nodemark else Q(1)
    d=n-3-j
    if d<0: return Q(0)
    if len(ws)==1: return Q(factorial(n-3),factorial(j)*factorial(d))*ws[0]**(-d-1)
    a,b=ws; s=Q(0)
    for u in range(d+1):
        v=d-u; s+=Q(factorial(n-3),factorial(j)*factorial(u)*factorial(v))*a**(-u-1)*b**(-v-1)
    return s
def prod(l):
    r=Q(1)
    for x in l: r*=x
    return r
U=Q(101)  # tangent weight of domain P^1 at 0
def graphY(m,mu,ycon,free,node,J):
    """A_j, j=0..J: int over Mbar_{0,n}(P^1 x P^m,(1,1)), marks fixed, psi0^j. free: extra free node mark; else node = index"""
    n=len(ycon); q=[i%2 for i in range(n)]  # lift of pt class
    A=[Q(0)]*(J+1); tq=[U,-U]
    for s in (0,1):
      for a in range(m+1):
        for b in range(m+1):
          if a==b: continue
          TY=lambda c: prod(mu[c]-mu[l] for l in range(m+1) if l!=c)
          wab=mu[a]-mu[b]
          eE=(-U*U)*TY(a); eF=-wab*wab*prod((mu[a]-mu[l])*(mu[b]-mu[l]) for l in range(m+1) if l not in(a,b))*tq[s]
          base=1/eE/eF*(tq[s]*TY(a))
          # vertices 0:(1-s,a) edge e; 1:(s,a) e,f ; 2:(s,b) f
          W=[[tq[1-s]],[tq[s],wab],[-wab]]; yv=[mu[a],mu[a],mu[b]]
          ch=[[0] if q[i]==1-s else [1,2] for i in range(n)]
          if free: ch.append([0,1,2])
          for loc in itertools.product(*ch):
            c=base
            for i in range(n): c*=tq[q[i]]*yv[loc[i]]**ycon[i]
            if not c: continue
            nv=loc[-1] if free else loc[node]
            val=[len(W[v])+sum(1 for x in loc if x==v) for v in range(3)]
            for v in range(3):
                if v!=nv: c*=vertex(val[v],W[v],0,False)
            for j in range(J+1): A[j]+=c*vertex(val[nv],W[nv],j,True)
    return A
def C1(m,mu,pre,con,J):
    """b-cases: C1 in Mbar_{0,1}(P^m,1) (con None) or Mbar_{0,2}: node value y0^pre, other mark y^con; psi_node^j"""
    A=[Q(0)]*(J+1)
    for a in range(m+1):
      for b in range(m+1):
        if a==b: continue
        w=mu[a]-mu[b]
        e=1/(-w*w*prod((mu[a]-mu[l])*(mu[b]-mu[l]) for l in range(m+1) if l not in(a,b)))
        for nl in (0,1):
          for ml in ((0,1) if con is not None else (None,)):
            ws=[w,-w]; y=[mu[a],mu[b]]; val=[1,1]; val[nl]+=1
            c=e*y[nl]**pre/2   # unordered edge
            if ml is not None: val[ml]+=1; c*=y[ml]**con
            c*=vertex(val[1-nl],[ws[1-nl]],0,False)
            for j in range(J+1): A[j]+=c*vertex(val[nl],[ws[nl]],j,True)
    return A
def R(k,r,lam,A,B,c1,A0,A1,rho):
    """half * sum over fixed pts of Mbar_{0,2}(P^k,1) of h0^A h1^B c_rho(E_- - N_-) with C0 psi-moments A0, C1 moments A1 (c1 True if L1 present)"""
    tot=Q(0)
    for i in range(k+1):
      for jj in range(k+1):
        if i==jj: continue
        li,lj=lam[i],lam[jj]
        oth=[lam[l] for l in range(k+1) if l not in(i,jj)]
        for same in (0,1):
          eT=prod((li-l)*(lj-l) for l in oth)*((li-lj)**2 if same else -(li-lj)**2)
          t0,t1=(Q(0),Q(0)) if same else ((li-lj)/2,(lj-li)/2)
          x1=li if same else lj
          if same: an=[lj-l for l in lam]+[li-lj]; neg=[lj-li]; e=-li
          else: an=[(li+lj)/2
[... 7198 more characters cut ...]
````

## ASSISTANT  2027-01-01T08:44:00

I now have a complete argument for the open step, so I'll record it in notes and then write the checker with fresh localization code.

### TOOL CALL Bash  2027-01-01T08:44:06

````
command:
cd /WORK; date -u; head -40 notes_literature.md | cut -c1-1200; cat > notes.md <<'E'
# Notes PC-2988
- Route A works. Step 4 of plan is replaced: no chart equivalence needed. Only 3 topological facts of the AMS chart (U,E,S0):
  (b) S0^*Thom = PD[M] u e(Ob); (c) S0+ on fixed locus F cuts [F_M] (Ob_+ = 0); (d) [E_-]-[N_-] = [Ob_-]-[(TM|F)_-] in K-theory.
  All follow from VERTICAL linearisation over B_d: ker d^vt e = H^0(u^*TX), coker = H^1(u^*TX) (transversality of nu). S0 only continuous after smoothing, so argue topologically.
  N_- after Stab_g: (TB_d + T^vt V)_-, E_- = (W + g_C)_-. And TM = TP - g_C, TP = TB_d + H^0(u^*TX), P = {e=0} complex manifold.
- Count lemma (isotropy <=2, rho>=0): free = int S0^*Thom ev^*[C] - 1/2 int_F c_rho(E_- - N_-) ev^*[C]. Explicit S = S_+ + A v near F, A complex linear, injective on constraint (codim rho+1 > dim rho).
- Morse part: f perfect (even indices), same S works for W^us/W^st and closed C, intersection number of pseudocycles.
- QSt t^0 theta^0 coefficient = count with w=w'=w_0^l (qF(x)=x^{(p)}, sec 23.1, Lemma 23.5).
E
sed -n '679,794p' /PAPERS/2201.02688.txt | grep -v '^$' | cut -c1-500 | head -60; sed -n '914,950p' /PAPERS/2201.02688.txt | grep -v '^$' | cut -c1-600; sed -n '1562,1628p' /PAPERS/2201.02688.txt | grep -v '^$' | cut -c1-600

description:
Save notes, check prior report, read straightening and Whitney definitions
````

### TOOL RESULT  2027-01-01T08:44:06

````
Fri Jan  1 08:44:06 UTC 2027
[setup line removed]
Closest earlier result: arXiv:2607.25960, Theorem 1.11 (the identity when X1, X2 and X1 x X2 are all monotone). Its Remark 1.12 leaves the general case open.

- Papers: abstract statement, method and objects searched on the web. No proof, counterexample or sketch for a non-monotone pair.
- Citing papers: all listed citers of 2607.25960 (3), 2606.15847 (1), 2201.02688 (8 on the first call, 4 on a second call that used INSPIRE only), 2212.11797 (2, INSPIRE only). For 2102.06432 (24) only a title filter was used, with no hit. None treats the target by title. The newest FOP paper (2612.31777) was opened and has no product statement.
- Public issues: 0 issues name PC-2988. One issue (#12698, PC-1148) names the two source papers. Its text was read only through a repository copy (below), not in the issue itself. It is about Chance-McDuff, not products.
- Theses: five index queries, no FAILED line. Wilkins (Oxford 2018) opened as text and searched: no product theorem for QSt of two manifolds in the search hits, only computations for products of CP^1 and blow-ups. Chen (MIT 2025, monotone, Fukaya categories) seen only in search results.
- GitHub: files from code_search.md that name the source papers downloaded and searched (TianyuCodings PC-1148 and logs, The-Next-Riemann, cross-theory-formal-database). They only use or list the papers. No PC-002988 folder at the guessed path in the TianyuCodings repository (404). Generic matches in code_search.md (symplectic notes, roadmaps) were judged by name and not opened. Repository search "quantum steenrod", "gromov-witten steenrod", "PC-2988": 0 hits.
- Zenodo and personal pages: Zenodo "quantum Steenrod" 0 hits. Two December/November 2026 records on integrality of local curve counts are on another question (descriptions read). Bai's MIT page, FOP lecture notes and slides opened: no product formula or counterexample.

## Gaps in this search
- Xu's Google page gave no publication list, a guessed Rutgers page gave 403, Hirschi's page gave no usable text, the guessed github.io addresses do not exist, and Bai's course index did not load.
- PDF notes, slides and the thesis were converted to text and searched by word, not read in full.

## Main target: counterexample, "No" for every prime p
Abstract statement: for a product of two compact targets, the isotropy-free (FOP) Euler class of the genus-0 stable map space to the product, at fixed domain
cross-ratios, is not the product of the two FOP Euler classes. So mod p power operations built from these counts are not multiplicative under products.
Equivalent mechanism: the FOP Euler class changes under a blow-up along an obstructed Z/2 locus.

Searched (web): quantum Steenrod + Kunneth / product / non-monotone / counterexample, FOP + product formula / blow-up / axioms fail, integer Euler class of
normally complex orbifolds against the rational Euler class through twisted sectors, integral quantum cohomology Kunneth, FOP against rational GW on projective
bundles, K-theoretic product formula, each also with github, github.io, Zenodo, thesis or 2026.

Found (line numbers refer to the paper cache):
- 2607.25960, lines 187-203: monotone theorem, and "We expect that proving Theorem 1.11 in general is a subtle problem." Section 5 (from line 2380) uses geometric perturbations under monotonicity.
- 2606.15847, lines 4025-4053: "coupling" of Floer flow categories equals the Floer flow category of the product manifold. This is a definition, with no comparison of FOP counts.
  Line 320 mentions integral Kunneth isomorphisms for weakly monotone X by classical methods. Line 294 says the FOP pairing may not be classical.
- 2201.02688, lines 110-116 (Theorem 1.1(5)): products of FOP sections are FOP. This gives multiplicativity on product charts, not on the chart of the product target.
  Line 194 (Remark 1.6): the relation between rational and FOP Euler cycles is left to "forthcoming work". Line 228 (Remark 1.9): S_n, forgetful and splitting 
[... 14738 more characters cut ...]
````

## ASSISTANT  2027-01-01T08:44:10

Prior-work search is clear. Writing the checker with an independent localization engine and an exact test of the count formula.

### TOOL CALL Bash  2027-01-01T08:45:08

````
command:
cd /WORK/out; python3 -c "import sympy;print(sympy.__version__)"; cat > verify.py <<'E'
#!/usr/bin/env python3
"""Exact checks for the counterexample to the product formula for quantum Steenrod powers.

Everything is exact (integers and fractions). Needs Python 3 and sympy (only for resultants in claim 2).
Run:  python3 -I verify.py        exit code 0 if and only if every claim passes.

What PASS means is printed with each claim. The statements for all p rest on proof.md.
The program checks the arithmetic for many p and recomputes the numbers by torus localization for small p.

Notation.  X1 = P(O + O(-1)^r) over P^k with r = p+3, k = p.  X2 = P^m with m = p.  X = X1 x X2.
B = line in the zero section of X1,  L = line in X2,  class A = 2B + L.
"""
import itertools, sys
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

# ---------------------------------------------------------------------------------------------
# 1. Torus localization on Mbar_{0,n}(P^k x P^m, (d1,d2)), all fixed trees, integrand
#    prod_i h^{x_i} g^{y_i} psi_i^{s_i}  *  e(H^1(f^*O(-1,0)))^r
# ---------------------------------------------------------------------------------------------
def prod(it):
    r = Q(1)
    for x in it: r *= x
    return r

def multinom_int(n, pows):            # int_{Mbar_{0,n}} prod psi_i^{pows_i}
    if sum(pows) != n - 3: return 0
    r = factorial(n - 3)
    for a in pows: r //= factorial(a)
    return r

def vertex(ws, psis):
    """int over Mbar_{0,n} of prod 1/(w-psi) over flags ws, times psi powers at the marks (usual conventions for n<3)."""
    n = len(ws) + len(psis)
    if n == 1: return ws[0]
    if n == 2:
        if len(ws) == 2: return 1 / (ws[0] + ws[1])
        return (-ws[0]) ** psis[0]
    rest = n - 3 - sum(psis)
    if rest < 0: return Q(0)
    tot = Q(0)
    for c in itertools.product(range(rest + 1), repeat=len(ws)):
        if sum(c) == rest:
            tot += multinom_int(n, list(c) + list(psis)) * prod(w ** (-a - 1) for w, a in zip(ws, c))
    return tot

def labelled_trees(V):
    if V == 1: return [()]
    pairs = list(itertools.combinations(range(V), 2)); out = []
    for T in itertools.combinations(pairs, V - 1):
        comp = list(range(V))
        for a, b in T:
            ca, cb = comp[a], comp[b]
            if ca == cb: break
            comp = [ca if c == cb else c for c in comp]
        else: out.append(T)
    return out

def degree_splits(d1, d2, E):
    """ordered lists of E edge degrees, each (a,0) or (0,a) with a>0, total (d1,d2)"""
    if E == 0:
        if d1 == d2 == 0: yield ()
        return
    for a in range(1, d1 + 1):
        for s in degree_splits(d1 - a, d2, E - 1): yield ((a, 0),) + s
    for a in range(1, d2 + 1):
        for s in degree_splits(d1, d2 - a, E - 1): yield ((0, a),) + s

def localize(k, m, deg, r, marks, lam, mu):
    """marks: list of (x,y,s) or functions; x may be a pair ('pt',j) meaning the equivariant class h - lam_j."""
    lam = [Q(v) for v in lam[:k + 1]]; mu = [Q(v) for v in mu[:m + 1]]
    d1, d2 = deg; n = len(marks); total = Q(0)
    Tk = [prod(lam[i] - lam[l] for l in range(k + 1) if l != i) for i in range(k + 1)]
    Tm = [prod(mu[a] - mu[l] for l in range(m + 1) if l != a) for a in range(m + 1)]
    @lru_cache(None)
    def edge(kind, i, j, d):          # Euler class of moving part of H^0(f^*T) along the edge factor
        t = lam if kind == 0 else mu
        return prod(x for l in range(len(t)) for a in range(d + 1)
                    for x in [(a * t[i] + (d - a) * t[j]) / d - t[l]] if x != 0)
    def cls(mk, i, a):
        x, y, _ = mk
        v = (lam[i] - lam[x[1]]) if isinstance(x, tuple) else lam[i] ** x
        return v * mu[a] ** y
    for E in range(1, d1 + d2 + 1):
        V = E + 1
        trees = labelled_trees(V)
        for degs in degree_splits(d1, d2, E):
            for T in trees:
                adj = [[] for _ in range(V)]
                for e, (u, v) in enumerate(T): adj[u].append((v, e)); adj[v].append((u, e))
                order = []; seen = {0}; st = [0]
                while st:
                    u = st.pop()
                    for v, e in adj[u]:
                        if v not in seen: seen.add(v); order.append((u, v, e)); st.append(v)
                def assign(idx, lab):
                    if idx == len(order): yield lab; return
                    u, v, e = order[idx]; i, a = lab[u]
                    if degs[e][0]:
                        for j in range(k + 1):
                            if j != i: yield from assign(idx + 1, {**lab, v: (j, a)})
                    else:
                        for b in range(m + 1):
                            if b != a: yield from assign(idx + 1, {**lab, v: (i, b)})
                for start in itertools.product(range(k + 1), range(m + 1)):
                    for lab in assign(0, {0: start}):
                        c = Q(1, factorial(V)); flags = [[] for _ in range(V)]; ob = Q(1)
                        zero = 0
                        for e, (u, v) in enumerate(T):
                            (i, a), (j, b) = lab[u], lab[v]; da, db = degs[e]; d = da or db
                            c /= d
                            if da:
                                c /= edge(0, i, j, d) * Tm[a]
                                w = (lam[i] - lam[j]) / d
                                for q in range(1, d): ob *= -(q * lam[i] + (d - q) * lam[j]) / d
                            else:
                                c /= edge(1, a, b, d) * Tk[i]
                                w = (mu[a] - mu[b]) / d
                                ob /= -lam[i]
                            flags[u].append(w); flags[v].append(-w)
                        for v in range(V):
                            i, a = lab[v]; val = len(flags[v])
                            c *= (Tk[i] * Tm[a]) ** (val - 1); ob *= (-lam[i]) ** (val - 1)
                        if r: c *= ob ** r
                        for loc in itertools.product(range(V), repeat=n):
                            t = c
                            for q in range(n):
                                t *= cls(marks[q], *lab[loc[q]])
                                if not t: break
                            if not t: continue
                            for v in range(V):
                                t *= vertex(flags[v], [marks[q][2] for q in range(n) if loc[q] == v])
                                if not t: break
                            total += t
    return total

LAM = [3, -7, 19, 41, -29, 67, -83, 101]; MU = [5, -11, 23, -37, 59, -71, 97, 113]
LAM2 = [v + 2 for v in LAM]; MU2 = [3 * v - 1 for v in MU]

# ---------------------------------------------------------------------------------------------
# 2. Fixed locus contributions  (1/2) int_F c_rho(E_- - N_-) * constraints   (proof.md, Section 7)
#    F = D x (near side A) x (far side C1),  D = Mbar_{0,2}(P^k,1) = Bl_Delta(P^k x P^k).
# ---------------------------------------------------------------------------------------------
def pmul(a, b, n):
    c = [Q(0)] * (n + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(min(len(b), n + 1 - i)): c[i + j] += x * b[j]
    return c
def plin(w, n): return ([Q(1), w] + [Q(0)] * n)[:n + 1]
def pinv(w, n): return [(-w) ** i for i in range(n + 1)]
def smooth_node(t, mom, n):
    """1/(1 + t - psi) expanded, psi^j replaced by its moment on the side away from the double cover"""
    out = [Q(0)] * (n + 1)
    for tot in range(n + 1):
        for j in range(min(tot, len(mom) - 1) + 1):
            d = tot - j                                   # (psi - t)^tot, coefficient of psi^j
            out[tot] += Q(factorial(tot), factorial(j) * factorial(d)) * mom[j] * (-t) ** d
    return out
def F_term(k, r, near_x, far_x, near_mom, far, far_mom, lam, use_L0=True):
    """far in {'none','mark','curve'}: what sits at the second ramification point."""
    rho = r - (k + 1) - {'none': 0, 'mark': 1, 'curve': 2}[far]
    if rho < 0: return Q(0)
    lam = [Q(v) for v in lam[:k + 1]]; tot = Q(0)
    for i in range(k + 1):
        for j in range(k + 1):
            if i == j: continue
            li, lj = lam[i], lam[j]; oth = [lam[l] for l in range(k + 1) if l not in (i, j)]
            for same in (0, 1):                            # both branch points at i, or at i and j
                eT = prod((li - l) * (lj - l) for l in oth) * ((li - lj) ** 2 if same else -(li - lj) ** 2)
                t0, t1 = (Q(0), Q(0)) if same else ((li - lj) / 2, (lj - li) / 2)
                x1 = li if same else lj
                if same: plus, minus, ob = [lj - l for l in lam] + [li - lj], [lj - li], -li
                else:    plus, minus, ob = [(li + lj) / 2 - l for l in lam], [], -(li + lj) / 2
                if far == 'none': minus = minus + [t1]
                S = [Q(1)] + [Q(0)] * rho
                for _ in range(r): S = pmul(S, plin(ob, rho), rho)
                for w in plus: S = pmul(S, pinv(w, rho), rho)
                for w in minus: S = pmul(S, plin(w, rho), rho)
                if use_L0: S = pmul(S, smooth_node(t0, near_mom, rho), rho)
                else: S = [s * near_mom[0] for s in S]
                if far == 'curve': S = pmul(S, smooth_node(t1, far_mom, rho), rho)
                tot += li ** near_x * x1 ** far_x * S[rho] / eT
    return tot / 2

def psi_moments_near(m, d, ys, extra_y, free, J, lam=LAM, mu=MU):
    """int psi_n^j prod g^{y_i}(mark i) g^{extra_y}(n), j=0..J, over the moduli of near sides with the domain cross ratio fixed.
    Computed on Mbar_{0,N}(P^1 x P^m,(1,d)): the P^1 factor rigidifies the main component. free: n is a further free mark."""
    marks = [(('pt', i % 2), y, 0) for i, y in enumerate(ys)]
    out = []
    for j in range(J + 1):
        nm = (0 if free else ('pt', len(ys) % 2), extra_y, j)
        out.append(localize(1, m, (1, d), 0, marks + [nm], lam, mu))
    return out

# ---------------------------------------------------------------------------------------------
ok_all = True
def claim(n, ok, text):
    global ok_all; ok_all &= bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
def is_prime(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))

def claim1():
    """Degrees. Toric data of X1: divisors h (k+1 times), xi, xi-h (r times), and h.B=1, xi.B=0, h.fib=0, xi.fib=1."""
    good = True
    for p in range(2, 200):
        k = m = p; r = p + 3
        c1B = (k + 1) * 1 + 0 + r * (0 - 1); c1L = m + 1
        dimX = (k + r) + m; c1A = 2 * c1B + c1L
        good &= c1B == -2 and c1A == p - 3
        good &= 3 - (k + r) <= c1B < 0                     # X1 is not semipositive
        good &= 2 * p - 2 * c1L < 0                        # real degree of the q^L part of QSt(g): no such class exists
        vdim = dimX + c1A; good &= vdim == p * 2 + (p + p) # = degree of (h g)^{x p} and h^p g^p
        dimM = k + m + 2 * (k + 1) + (m + 1); rkOb = r
        good &= dimM - rkOb == vdim
        rho = {(far, c): r - (k + 1 + {'none': 0, 'mark': 1, 'curve': 2}[far]) for far in ('none', 'mark', 'curve') for c in (0,)}
        good &= (rho['none', 0], rho['mark', 0], rho['curve', 0]) == (2, 1, 0)
        good &= r + 2 * p > k + 2 * (k + 1)                # e(Ob) h^{2p} lives on a space of dimension 3p+2
        good &= 2 * p > p and 2 * p - 1 > p                # h^{2p} and h^{2p-1} vanish on P^p
    return good

def claim2():
    """Count formula on P^2/(z -> -z) and E = O(a)+O(b): exact solution counts against e/2 - fixed contributions."""
    import random, sympy as sp
    rng = random.Random(7); x, w = sp.symbols('x w'); n = 0; bad = 0; wrong = 0
    for a in range(1, 5):
        for b in range(a, 5):
            for e1, e2 in itertools.product((0, 1), repeat=2):      # parity of the section in z
                polys = []
                for d, e in ((a, e1), (b, e2)):                     # z^e * q(x, y, z^2), y = 1, w = z^2
                    f = sum(rng.choice([-1, 1]) * rng.randint(1, 30) * x ** i * w ** j
                            for j in range((d - e) // 2 + 1) for i in range(d - e - 2 * j + 1))
                    polys.append(sp.Poly(f, x, w))
                def count(f, g):                                    # common zeros with w != 0, all simple
                    if f.total_degree() == 0 or g.total_degree() == 0: return 0
                    if f.degree(w) == 0 and g.degree(w) == 0: return 0
                    R = sp.Poly(sp.resultant(f.as_expr(), g.as_expr(), w), x)
                    assert R.gcd(R.diff(x)).degree() == 0
                    R0 = sp.gcd(sp.Poly(f.as_expr().subs(w, 0), x), sp.Poly(g.as_expr().subs(w, 0), x))
                    assert R0.degree() <= 0
                    return R.degree()
                free = count(*polys)
                odd_line = e1 + e2
                line = {2: a + b - 1, 1: (b if e1 else a), 0: 0}[odd_line]           # c_rho(E_- - N_-) on {z=0}
                odd_pt = ((a - e1) % 2 == 1) + ((b - e2) % 2 == 1)
                pt = 1 if odd_pt == 2 else 0                                         # isolated point [0:0:1], N_- has rank 2
                pred = Q(a * b, 2) - Q(line, 2) - Q(pt, 2)
                n += 1; bad += pred != free; wrong += Q(a * b, 2) - line - pt != free
    print("   %d pairs tested, %d mismatches. Negative control without the factor 1/2: %d mismatches" % (n, bad, wrong))
    return bad == 0 and wrong > 0

def fixed_sum(p, lam, mu):
    """all types (mark J on the far side or none, far degree 0 or 1) of the fixed locus for the main example"""
    k = m = p; r = p + 3; T = {}
    hx, gy = [1] * p + [p], [1] * p + [p]; SX, SY = sum(hx), sum(gy)
    T['no mark, L near'] = F_term(k, r, SX, 0, psi_moments_near(m, 1, gy, 0, True, 2, lam, mu) if p == 2 else [Q(1)] * 3, 'none', None, lam)
    T['no mark, L far'] = F_term(k, r, SX, 0, [Q(1)], 'curve', [localize(0, m, (0, 1), 0, [(0, SY, 0)], lam, mu)], lam)
    for J, name in ((0, 'input'), (p, 'output')):
        ys = [gy[i] for i in range(p + 1) if i != J]
        near = psi_moments_near(m, 1, ys, gy[J], False, 1, lam, mu)
        T['%s far, L near' % name] = F_term(k, r, SX - hx[J], hx[J], near, 'mark', None, lam)
        cf = localize(0, m, (0, 1), 0, [(0, SY - gy[J], 0), (0, gy[J], 0)], lam, mu)
        T['%s far, L far' % name] = F_term(k, r, SX - hx[J], hx[J], [Q(1)], 'curve', [cf], lam)
    tot = sum(v * (p if n.startswith('input') else 1) for n, v in T.items())
    return T, tot

def claim3():
    good = True
    for p in (2, 3, 5):
        for lam, mu in ((LAM, MU), (LAM2, MU2)):
            if p == 5 and lam is LAM2: continue
            T, tot = fixed_sum(p, lam, mu)
            want = {n: (Q(1, 2) if n.startswith('output') else Q(0)) for n in T}
            good &= T == want and tot == 1
        print("   p=%d fixed locus terms: %s  sum=%s" % (p, {n: str(v) for n, v in T.items()}, tot))
    for lam, mu in ((LAM, MU), (LAM2, MU2)):
        g = localize(2, 2, (2, 1), 5, [(1, 1, 0), (1, 1, 0), (2, 2, 0)], lam, mu)
        good &= g == 0
    print("   p=2 rational Gromov-Witten number of X in class 2B+L by direct localization: %s, so the count is %s" % (g, g - 1))
    return good

def claim4():
    """Integrality of (rational number) - (fixed locus terms) for many (k,r,m), three marks. Both parts computed separately."""
    n = half = nonint = ctrl = 0; fops = []
    def moments(m, ys, y, free, J): return psi_moments_near(m, 1, ys, y, free, max(J, 0))
    for k, m, rs in ((1, 1, range(1, 8)), (2, 1, range(2, 10)), (1, 2, range(1, 8))):
        for r in rs:
            dX, dY = 3 * k + 2 - r, 2 * m + 1                       # degrees of constraints, total dX + dY
            seen = 0
            for xs in itertools.combinations_with_replacement(range(k + 1), 3):
                ry = dX + dY - sum(xs)
                for ys in itertools.product(range(m + 1), repeat=3):
                    if sum(ys) != ry or seen >= 4: continue
                    seen += 1
                    gw = localize(k, m, (2, 1), r, [(x, y, 0) for x, y in zip(xs, ys)], LAM, MU)
                    def total(L0):
                        SX, SY = sum(xs), sum(ys); s = Q(0)
                        r0, r1, r2 = r - k - 1, r - k - 2, r - k - 3
                        if r0 >= 0: s += F_term(k, r, SX, 0, moments(m, ys, 0, True, r0), 'none', None, LAM, L0)
                        if r2 >= 0:
                            far = [localize(0, m, (0, 1), 0, [(0, SY, j)], LAM, MU) for j in range(r2 + 1)]
                            # near side is the main component with a free point n: int psi_n = 1 for three marks
                            s += F_term(k, r, SX, 0, [Q(0), Q(1)] + [Q(0)] * r2, 'curve', far, LAM, L0)
                        for J in range(3):
                            yy = [ys[i] for i in range(3) if i != J]
                            if r1 >= 0: s += F_term(k, r, SX - xs[J], xs[J], moments(m, yy, ys[J], False, r1), 'mark', None, LAM, L0)
                            if r2 >= 0:
                                far = [localize(0, m, (0, 1), 0, [(0, SY - ys[J], j), (0, ys[J], 0)], LAM, MU) for j in range(r2 + 1)]
                                s += F_term(k, r, SX - xs[J], xs[J], [Q(1)] + [Q(0)] * r2, 'curve', far, LAM, L0)
                        return s
                    f = total(True); n += 1
                    half += f.denominator != 1; nonint += (gw - f).denominator != 1
                    ctrl += (gw - total(False)).denominator != 1
                    fops.append(gw - f)
    print("   %d cases, fixed part not integral in %d, difference not integral in %d, nonzero in %d" % (n, half, nonint, sum(1 for v in fops if v)))
    print("   negative control, node smoothing line left out of N_-: difference not integral in %d" % ctrl)
    return n > 40 and half > 0 and nonint == 0 and ctrl > 0

def claim5():
    good = True
    for p in range(2, 1000):
        if is_prime(p):
            N, productside = 0 - (Q(1, 2) + Q(1, 2)), 0
            sign = (-1) ** ((2 * 2 * p * (p - 1) // 2) % 2)          # |a1| = |a2| = 2
            good &= sign == 1 and (productside - sign * int(N)) % p != 0
    return good

if __name__ == "__main__":
    claim(1, claim1(), "degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the product side. The general case is in proof.md.")
    claim(2, claim2(), "count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula itself is proved in proof.md.")
    claim(3, claim3(), "fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md.")
    claim(4, claim4(), "rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof.")
    claim(5, claim5(), "the value -1 against 0 violates the identity mod p for every prime p < 1000. Trivial for all p.")
    print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILED")
    sys.exit(0 if ok_all else 1)
E
time timeout 1500 python3 -I verify.py > ../runs/verify1.log 2>&1; tail -25 ../runs/verify1.log

description:
Write the checker and run it

timeout:
600000
````

### TOOL RESULT  2027-01-01T08:45:09

````
1.14.0

real	0m0.274s
user	0m0.235s
sys	0m0.039s
CLAIM 1: PASS  degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the product side. The general case is in proof.md.
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 331, in <module>
    claim(2, claim2(), "count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula itself is proved in proof.md.")
             ^^^^^^^^
  File "/WORK/out/verify.py", line 243, in claim2
    free = count(*polys)
           ^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 239, in count
    assert R.gcd(R.diff(x)).degree() == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
````

### TOOL CALL Bash  2027-01-01T08:45:17

````
command:
cd /WORK/out; python3 - <<'E'
s=open('verify.py').read()
old=s[s.index("                    if f.degree(w) == 0 and g.degree(w) == 0: return 0\n"):s.index("                    R0 = sp.gcd")]
new='''                    sh = lambda q: q.as_expr().subs(x, x + 3 * w)       # shear, so that x separates the solutions
                    R = sp.Poly(sp.resultant(sp.expand(sh(f)), sp.expand(sh(g)), w), x)
                    assert not R.is_zero and R.gcd(R.diff(x)).degree() <= 0
'''
s=s.replace(old,new); open('verify.py','w').write(s)
E
(time timeout 1500 python3 -I verify.py) > ../runs/verify1.log 2>&1; tail -25 ../runs/verify1.log

description:
Fix the resultant count and rerun

timeout:
600000
````

### TOOL RESULT  2027-01-01T08:45:24

````
p=3 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L far': '1/2'}  sum=1
   p=5 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L far': '1/2'}  sum=1
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 332, in <module>
    claim(3, claim3(), "fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md.")
             ^^^^^^^^
  File "/WORK/out/verify.py", line 278, in claim3
    g = localize(2, 2, (2, 1), 5, [(1, 1, 0), (1, 1, 0), (2, 2, 0)], lam, mu)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 133, in localize
    t *= vertex(flags[v], [marks[q][2] for q in range(n) if loc[q] == v])
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 38, in vertex
    if len(ws) == 2: return 1 / (ws[0] + ws[1])
                            ~~^~~~~~~~~~~~~~~~~
  File "/PYTHON/lib/python3.12/fractions.py", line 630, in reverse
    return monomorphic_operator(Fraction(a), b)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/fractions.py", line 763, in _div
    raise ZeroDivisionError('Fraction(%s, 0)' % db)
ZeroDivisionError: Fraction(1, 0)

real	0m6.463s
user	0m6.388s
sys	0m0.071s
````

### TOOL CALL Bash  2027-01-01T08:45:32

````
command:
cd /WORK/out; python3 - <<'E'
s=open('verify.py').read()
s=s.replace("MU = [5, -11, 23, -37, 59, -71, 97, 113]","MU = [1005, -2011, 5023, -9037, 17059, -33071]")
s=s.replace("if p == 2 else [Q(1)] * 3, 'none'","if p == 2 else [Q(1)] * 3, 'none'")
s=s.replace("    hx, gy = [1] * p + [p], [1] * p + [p]; SX, SY = sum(hx), sum(gy)\n","    hx, gy = [1] * p + [p], [1] * p + [p]; SX, SY = sum(hx), sum(gy)\n    # for p > 2 the first term is computed with dummy near side moments: it is zero for every value of them, since h^{2p} = 0\n")
open('verify.py','w').write(s)
E
(time timeout 1500 python3 -I verify.py) > ../runs/verify1.log 2>&1; tail -25 ../runs/verify1.log

description:
Use generic weights and rerun

timeout:
600000
````

### TOOL RESULT  2027-01-01T08:47:39

````
CLAIM 1: PASS  degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the product side. The general case is in proof.md.
   40 pairs tested, 0 mismatches. Negative control without the factor 1/2: 33 mismatches
CLAIM 2: PASS  count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula itself is proved in proof.md.
   p=2 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L far': '1/2'}  sum=1
   p=3 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L far': '1/2'}  sum=1
   p=5 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L far': '1/2'}  sum=1
   p=2 rational Gromov-Witten number of X in class 2B+L by direct localization: 0, so the count is -1
CLAIM 3: PASS  fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md.
   75 cases, fixed part not integral in 1, difference not integral in 0, nonzero in 59
   negative control, node smoothing line left out of N_-: difference not integral in 42
CLAIM 4: PASS  rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof.
CLAIM 5: PASS  the value -1 against 0 violates the identity mod p for every prime p < 1000. Trivial for all p.
ALL CLAIMS PASS

real	2m7.922s
user	2m7.784s
sys	0m0.056s
````

### TOOL CALL Bash  2027-01-01T08:48:00

````
command:
cd /WORK/out; python3 - <<'E'
s=open('verify.py').read()
a=s.index("def claim4():"); b=s.index("def claim5():")
new='''def case4(arg):
    """(rational number, fixed part, fixed part with the node line L0 left out) for one choice of data, three marks"""
    k, m, r, xs, ys = arg; SX, SY = sum(xs), sum(ys)
    gw = localize(k, m, (2, 1), r, [(x, y, 0) for x, y in zip(xs, ys)], LAM, MU)
    r0, r1, r2 = r - k - 1, r - k - 2, r - k - 3; terms = []
    if r0 >= 0: terms.append((SX, 0, psi_moments_near(m, 1, ys, 0, True, r0), 'none', None))
    if r2 >= 0:                       # near side: main component with a free point n, and int psi_n = 1 for three marks
        far = [localize(0, m, (0, 1), 0, [(0, SY, j)], LAM, MU) for j in range(r2 + 1)]
        terms.append((SX, 0, [Q(0), Q(1)] + [Q(0)] * r2, 'curve', far))
    for J in range(3):
        yy = [ys[i] for i in range(3) if i != J]
        if r1 >= 0: terms.append((SX - xs[J], xs[J], psi_moments_near(m, 1, yy, ys[J], False, r1), 'mark', None))
        if r2 >= 0:
            far = [localize(0, m, (0, 1), 0, [(0, SY - ys[J], j), (0, ys[J], 0)], LAM, MU) for j in range(r2 + 1)]
            terms.append((SX - xs[J], xs[J], [Q(1)] + [Q(0)] * r2, 'curve', far))
    f, f0 = (sum((F_term(k, r, *t, LAM, L0) for t in terms), Q(0)) for L0 in (True, False))
    return gw, f, f0

def claim4():
    """Integrality of (rational number) - (fixed locus terms) for many (k,r,m), three marks. Both parts computed separately."""
    import multiprocessing as mp
    cases = []
    for k, m, rmax in ((1, 1, 7), (1, 2, 6), (2, 1, 8)):
        for r in range(k + 1, rmax + 1):
            total = 3 * k + 2 - r + 2 * m + 1
            al = [(k, m, r, xs, ys) for xs in itertools.product(range(k + 1), repeat=3) for ys in itertools.product(range(m + 1), repeat=3)
                  if sum(xs) + sum(ys) == total and sorted(zip(xs, ys)) == list(zip(xs, ys))]
            cases += al[::max(1, len(al) // 6)]
    with mp.Pool(min(WORKERS, mp.cpu_count())) as pool: res = pool.map(case4, cases, chunksize=1)
    half = sum(f.denominator != 1 for _, f, _ in res); nonint = sum((g - f).denominator != 1 for g, f, _ in res)
    ctrl = sum((g - f0).denominator != 1 for g, _, f0 in res)
    print("   %d cases, fixed part not integral in %d, difference not integral in %d, nonzero in %d"
          % (len(res), half, nonint, sum(g != f for g, f, _ in res)))
    print("   negative control, node smoothing line left out of N_-: difference not integral in %d" % ctrl)
    return len(res) > 40 and half > 0 and nonint == 0 and ctrl > 0

'''
s=s[:a]+new+s[b:]
c=s.index('if __name__ == "__main__":')
s=s[:c]+'''if __name__ == "__main__":
    # optional arguments: claim numbers to run (default all), and -jN for the number of worker processes in claim 4 (default 1)
    args = sys.argv[1:]; WORKERS = max([int(a[2:]) for a in args if a.startswith("-j")] or [1])
    which = [int(a) for a in args if not a.startswith("-")] or [1, 2, 3, 4, 5]
    table = {
      1: (claim1, "degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the product side. The general case is in proof.md."),
      2: (claim2, "count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula itself is proved in proof.md."),
      3: (claim3, "fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md."),
      4: (claim4, "rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof."),
      5: (claim5, "the value -1 against 0 violates the identity mod p for every prime p < 1000. Trivial for all p.")}
    for n in which: claim(n, table[n][0](), table[n][1])
    print(("ALL CLAIMS PASS" if len(which) == 5 else "SELECTED CLAIMS PASS") if ok_all else "SOME CLAIM FAILED")
    sys.exit(0 if ok_all else 1)
'''
s=s.replace("ok_all = True\ndef claim","ok_all = True; WORKERS = 1\ndef claim")
open('verify.py','w').write(s)
E
export OMP_NUM_THREADS=1
(time python3 -I verify.py 1 2 5) > ../runs/v_a.log 2>&1 &
(time python3 -I verify.py 3) > ../runs/v_b.log 2>&1 &
(time python3 -I verify.py 4 -j9) > ../runs/v_c.log 2>&1 &
wait; grep -h -v '^$' ../runs/v_[abc].log | grep -v 'p=[35] fixed\|sys' | cut -c1-230; rm -rf __pycache__; ls

description:
Parallelise claim 4 and run the claims side by side

timeout:
400000
````

### TOOL RESULT  2027-01-01T08:48:18

````
[1]   Done                    ( time python3 -I verify.py 1 2 5 ) > ../runs/v_a.log 2>&1
[2]-  Done                    ( time python3 -I verify.py 3 ) > ../runs/v_b.log 2>&1
[3]+  Done                    ( time python3 -I verify.py 4 -j9 ) > ../runs/v_c.log 2>&1
CLAIM 1: PASS  degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the product side. The general case is in proof.md.
   40 pairs tested, 0 mismatches. Negative control without the factor 1/2: 33 mismatches
CLAIM 2: PASS  count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula itself is proved in proof.md.
CLAIM 5: PASS  the value -1 against 0 violates the identity mod p for every prime p < 1000. Trivial for all p.
SELECTED CLAIMS PASS
real	0m0.455s
user	0m0.391s
   p=2 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L far': '1/2'}  sum=1
   p=2 rational Gromov-Witten number of X in class 2B+L by direct localization: 0, so the count is -1
CLAIM 3: PASS  fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md.
SELECTED CLAIMS PASS
real	0m17.939s
user	0m17.923s
   104 cases, fixed part not integral in 2, difference not integral in 0, nonzero in 67
   negative control, node smoothing line left out of N_-: difference not integral in 42
CLAIM 4: PASS  rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof.
SELECTED CLAIMS PASS
real	0m17.938s
user	2m30.677s
log.md
sources.md
verify.py
````

### TOOL CALL Bash  2027-01-01T08:48:29

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 2612.31777 | head -30 | cut -c1-1500; python3 -I $T 2612.31777 --grep "Theorem A.2" | head -12 | cut -c1-700; python3 -I $T 2612.31777 --grep "rational" | head -14 | cut -c1-500; python3 -I $T 2212.11797 --grep "Theorem 1.3" | head -8 | cut -c1-900

description:
Open the closest recent FOP paper and the rational product formula
````

### TOOL RESULT  2027-01-01T08:48:29

````
cache file: /PAPERS/2612.31777.txt (2566 lines)
# FOP invariants, symplectic rational connectedness and the order of the fundamental group

arXiv:2612.31777 (fetched 2027-01-01)

## Abstract

Using integrality of the FOP invariants of Bai-Xu, we bound the order of $\pi_1(X)$ of a FOP rationally connected symplectic manifold $(X,\omega)$. Via the equivalence of genus zero GW invariants and FOP invariants on semipositive manifolds, we give explicit bounds for symplectic Fano hypersurfaces in $\CP^N$. In particular, we show that all degree 2 symplectic hypersurfaces are rationally connected and simply connected.

Full text source: arxiv html

section headings:
   11: # FOP invariants, symplectic rational connectedness and the order of the fundamental group
   15: ###### Abstract.
   19: ## 1. Introduction
   43: ###### Definition 1.1 .
   53: ### 1.1. FOP rational connectedness and $|\pi_{1}(X)|$
   57: ###### Definition 1.2 .
   80: ###### Theorem 1.3 .
   88: ###### Remark 1.4 .
   92: ###### Remark 1.5 (cf. Remark 2.3 ) .
   96: ###### Remark 1.6 .
  100: ###### Remark 1.7 .
  106: ###### Corollary 1.8 .
  120: ###### Theorem 1.9 .
  128: ### 1.2. Symplectic Fano hypersurfaces in $\mathbb{CP}^{N}$
  142: ###### Theorem 1.10 .
  154: ###### Theorem 1.11 .
  158: ###### Proof.
  168: ###### Remark 1.12 .
  126: More precisely, Theorem A.2 proves that the Ruan-Tian pseudocycle determines the same homology class in $X^{\times k}$ as $[\overline{\mathcal{M}}_{0,k}(X,A;J)]^{\FOP}_{*}$. Pairing the homology class with insertions $a_{1},\dots,a_{k}$ produces the numerical equality in Theorem 1.9 .
 1513: ###### Theorem A.2 .
 1519: Theorem A.2 confirms Expectation A.1 . Equivalently, by [ 37 ] , $[\overline{\mathcal{M}}_{0,k}(X,A;J)]_{\FOP}$ determines a pseudocycle in $X^{\times k}\times\overline{\mathcal{M}}_{0,k}$ bordant the Ruan-Tian pseudocycle $\ev\times\st$.
 1521: The main ingredient of the proof of Theorem A.2 is Proposition A.35 , which roughly states: Whenever a moduli space of pseudoholomorphic curves $\mathfrak{M}$ defines a pseudocycle $f$ with domain $M\subset\mathfrak{M}$, the integral Euler cycle $[\mathfrak{M}]_{\FOP}$ is homologous to $[f]$. The pr
 1745: ###### Theorem A.22 ( [ 4 ] *Theorem 1.1) .
 1869: ###### Theorem A.27 (Goresky [ 15 ] ) .
 1879: Theorem A.27 applied to the Thom-Mather stratified space $X_{k}$.
 1901: Let $s\colon\mathcal{U}\to\mathcal{E}$ be an FOP transverse perturbation with zero set $Z$. By the Stratified Regularity result of Theorem A.22 , $Z$ is a compact Thom-Mather stratified space, and its trivial isotropy stratum $Z^{*}$ is a smooth oriented $d$-manifold, where $d$ is the virtual dimens
 1927: The paper [ 4 ] defines a family of integral Euler cycles ${\sf eu}_{\theta}(\mathcal{D})\in H_{*}(\mathcal{U};\mathbb{Z})$ indexed by $\theta\in\mathfrak{Z}^{\univ}_{d}$ (cf. Theorem A.22 — Stratified Regularity , and [ 4 ] *§3.2 for more details). ${\sf eu}_{\theta}(\mathcal{D})$ is defined as the
 1945: We are now in a position to prove Theorem A.2 . The argument runs as follows. Fix a generic pair $(J,\nu)$, and consider the moduli space $\overline{\mathcal{M}}_{0,k}(A;J,\nu)$. We prove that its integral Euler cycle from Definition A.30 (b) is homologous to $[\ev\times\st]$, the class of the Ruan-
 1966: tubular neighborhood of $M_{\cpt}\setminus\partial M_{\cpt}$ in the smooth manifold $\mathcal{U}^{*}$. Then $\mathcal{V}:=\mathcal{W}^{\prime}\cup\mathcal{W}$ covers $K$. Near the compact subset $\overline{\mathcal{W}^{\prime}}\subset\mathcal{U}^{*}$, the section $s_{0}$ is transverse in the ordinar
 1989: The class $\mathfrak{o}_{X}$ is given in terms of the triangulation on $X$ from Theorem A.27 , which restricts to a smooth triangulation of the top-dimensional stratum $Z^{*}\subset X$. The manifold-with-boundary $M_{\cpt}$ is contained in $Z^{*}$ by ( A.4 ). It is a standard fact (see [ 28 ] *Probl
    1: # FOP invariants, symplectic rational connectedness and the order 
[... 2647 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:48:31

````
command:
cd /WORK/out; cat > /tmp/t_semi_2988.py <<'E'
import importlib.util,sys
s=importlib.util.spec_from_file_location("v",sys.argv[1]); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
import itertools
for k,m in((1,1),(2,1)):
    r=k+1; tot=3*k+2-r+2*m+1
    al=[(k,m,r,xs,ys) for xs in itertools.product(range(k+1),repeat=3) for ys in itertools.product(range(m+1),repeat=3) if sum(xs)+sum(ys)==tot]
    print(k,m,len(al),[tuple(map(str,v.case4(a)[:2])) for a in al[:8]])
E
python3 -I /tmp/t_semi_2988.py verify.py; rm /tmp/t_semi_2988.py

description:
Check the fixed part vanishes in semipositive cases
````

### TOOL RESULT  2027-01-01T08:48:43

````
1 1 1 [('1', '0')]
2 1 6 [('-1', '0'), ('-1', '0'), ('-1', '0'), ('0', '0'), ('0', '0'), ('0', '0')]
````

## ASSISTANT  2027-01-01T08:49:21

The semipositive cases give fixed part 0, as they must by the known FOP = Ruan-Tian theorem. I'll open two standard references I need for the written proof, then write it.

### TOOL CALL Bash  2027-01-01T08:49:25

````
command:
cd /WORK; T=/TOOLS/read_paper.py
for i in alg-geom/9608011 math/0605535; do python3 -I $T $i | head -12 | cut -c1-500; done
python3 -I $T alg-geom/9608011 --grep "Theorem 2" | head -6 | cut -c1-700; python3 -I $T alg-geom/9608011 --grep "Ext" | head -12 | cut -c1-500
python3 -I $T math/0605535 --grep "Theorem 1.1" | head -6 | cut -c1-900;python3 -I $T math/0605535 --grep "intersect" | head -6 | cut -c1-500
python3 -I /TOOLS/list_citing.py 2607.25960 --grep product,Kunneth,Steenrod | head -20 | cut -c1-250
python3 -I /TOOLS/list_citing.py 2201.02688 --grep product,isotropy,rational,Gromov | head -20 | cut -c1-250
sed -n 40,80p notes_literature.md | cut -c1-400

description:
Open standard references and check citing papers
````

### TOOL CALL WebSearch  2027-01-01T08:49:26

````
query:
quantum Steenrod operation product formula Künneth non-monotone counterexample FOP perturbation integer Gromov-Witten product axiom fails

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T08:49:26

````
query:
Bai Xu FOP integer-valued Gromov-Witten invariants relation with rational Gromov-Witten invariants isotropy Z/2 twisted sector formula thesis OR notes 2026

mode:
standard
````

### TOOL RESULT  2027-01-01T08:50:04

````
cache file: /PAPERS/alg_geom_9608011.txt (4717 lines)
# Notes on stable maps and quantum cohomology

arXiv:alg-geom/9608011 (fetched 2027-01-01)

## Abstract

These are notes from a jointly taught class at the University of Chicago and lectures by the first author in Santa Cruz. Topics covered include: construction of moduli spaces of stable maps, Gromov-Witten invariants, quantum cohomology, and examples. These notes will appear in the proceedings of the 1995 Santa Cruz conference.

Full text source: arxiv html

section headings:
cache file: /PAPERS/math_0605535.txt (1785 lines)
# Pseudocycles and Integral Homology

arXiv:math/0605535 (fetched 2027-01-01)

## Abstract

We describe a natural isomorphism between the set of equivalence classes of pseudocycles and the integral homology groups of a smooth manifold. Our arguments generalize to settings well-suited for applications in enumerative algebraic geometry and for construction of the virtual fundamental class in the Gromov-Witten theory.

Full text source: arxiv html

section headings:
  891: ###### Theorem 2 .
  955: The deformation arguments required to deduce Theorem 2
 2330: ### 5.2. Proof of Theorem 2
 2336: a deformation study is needed to establish Theorem 2 .
 2626: (ii) of Theorem 2 are established. Part (iii) follows
 3065: ${M}_{0,n}^{*}(X,\beta)$. By Theorem 2,
    9: Full text source: arxiv html
  115: $\cap$ $A^{d}X\stackrel{{\scriptstyle\sim}}{{\rightarrow}}A_{n-d}X,\ \ c\mapsto c\mathbin{\text{\scriptsize$ $}}[X].$
  135: product notation $\cup$ $\mathbin{\text{\scriptsize$ $}}$ for the product in $A^{*}X$.
  206: isomorphic to $\setminus$ $\mathbf{P}^{1}\mathbin{\text{\scriptsize$ $}}\{0,1,\infty\}$. It is not
  228: which “forgets” the points marked in $\setminus$ $A\mathbin{\text{\scriptsize$ $}}B$. On the open locus $M_{g,n}$ this map is the
  341: $\overline{M}_{g,n}\stackrel{{\scriptstyle\sim}}{{=}}\overline{M}_{g,n}(\text{point},0)$.
  343: $\overline{M}_{g,n}(\mathbf{P}^{r},d)$ in place of $\overline{M}_{g,n}(\mathbf{P}^{r},\,d[\text{line}])$.
  471: via evaluation maps discussed in the next section.
  512: $\cup$ $\cup$ $\rho_{1}^{*}(\gamma_{1})\mathbin{\text{\scriptsize$ $}}\cdots\mathbin{\text{\scriptsize$ $}}\rho_{n}^{*}(\gamma_{n})\in A^{*}(\overline{M}_{0,n}(X,\beta)).$
  514: If $\sum\text{codim}(\gamma_{i})=\text{dim}(\overline{M}_{0,n}(X,\beta))$, the
  521: $\cup$ $\cup$ $I_{\beta}(\gamma_{1}\cdots\gamma_{n})=\int_{\overline{M}_{0,n}(X,\beta)}\rho_{1}^{*}(\gamma_{1})\mathbin{\text{\scriptsize$ $}}\cdots\mathbin{\text{\scriptsize$ $}}\rho_{n}^{*}(\gamma_{n}).$
  537: $\beta=d[\text{line}]$, $n=3d-1$, and each $V_{i}$ is a point,
   79: ###### Theorem 1.1
  115: Thus, Theorem 1.1 leads to symplectic invariants
  129: This corollary is immediate from Theorem 1.1 .
  139: Theorem 1.1 fails for such pseudocycles.
 1443: In this subsection we conclude the proof of Theorem 1.1 .
  108: for defining invariants as intersection numbers.
  202: and a natural intersection pairing on ${\mathcal{H}}_{*}(X)$.
== public issues that name 2607.25960: 1
  #12698 2026-12-29  [PC-1148] Solution: Topological conditions (cup-product gcd and torsion primes) related to the Chance-McDuff conjecture on Gromov-  type:solution,no-checker,needs-changes
== papers that cite 2607.25960: 3, 0 with product/kunneth/steenrod
== public issues that name 2201.02688: 0
== papers that cite 2201.02688: 8, 3 with product/isotropy/rational/gromov
  2026-12-19  FOP invariants, symplectic rational connectedness and the order of the fundamental group  2612.31777
  2024-06-03  Cohomological splitting over rationally connected bases  2406.00931
  2022-12-22  Global Kuranishi charts and a product formula in symplectic Gromov–Witten theory  2212.11797
Abstract statement: if all three moduli problems can be made transverse by geometric perturbation, the mod p power operation is multiplicative.
Found: no source states it. It is close to known: the proof in 260
[... 523 more characters cut ...]
````

### TOOL RESULT  2027-01-01T08:50:09

````
Web search results for query: "Bai Xu FOP integer-valued Gromov-Witten invariants relation with rational Gromov-Witten invariants isotropy Z/2 twisted sector formula thesis OR notes 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2201.02688v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2201.02688.pdf"},{"title":"Mathematics > Symplectic Geometry","url":"https://arxiv.org/abs/2201.02688"},{"title":"A new transversality condition on orbifolds and integer-valued Gromov-Witten type invariants","url":"https://arxiv.org/pdf/2201.02688"},{"title":"Cohomological splitting over rationally connected bases","url":"https://arxiv.org/pdf/2406.00931"},{"title":"Cohomological splitting over rationally connected bases","url":"https://arxiv.org/html/2406.00931v2"},{"title":"Cohomological splitting over rationally connected bases","url":"https://ar5iv.arxiv.org/html/2406.00931"},{"title":"An Integral Euler Cycle in Normally Complex Orbifolds and \\mathbb{Z}-valued Gromov–Witten type invariants","url":"https://ar5iv.labs.arxiv.org/html/2201.02688"},{"title":"slides Real Complex","url":"https://web.math.princeton.edu/~shaoyunb/slides-Real-Complex.pdf"},{"title":"Gromov-Witten Invariants of Local P^2 and Modular Forms","url":"https://arxiv.org/pdf/1804.03292"}]

I ran one search. It found the main Bai–Xu paper and related work, but nothing from 2026 and no thesis or notes on the Z/2 twisted-sector formula you asked about.

- **Main paper:** Bai and Xu, "An integral Euler cycle in normally complex orbifolds and Z-valued Gromov-Witten type invariants" (arXiv:2201.02688, later retitled "A new transversality condition on orbifolds and integer-valued Gromov-Witten type invariants"). Its latest version is dated February 2025. The paper builds the FOP transversality condition for sections of orbifold bundles and uses it to define integer-valued genus-zero invariants for general compact symplectic manifolds. The FOP-Euler class is defined as the class of the zero locus of the section intersected with the free-isotropy locus, valued in integral homology. These classes can be viewed as refinements of the rational orbifold Euler class, which can be built with multi-valued perturbations.
- **Why rational values arise:** Gromov–Witten invariants are generally rational because of non-trivial automorphisms of stable maps, though genus-0 invariants are integer-valued for semi-positive symplectic manifolds.
- **Follow-up work:** Bai, Pomerleano and Xu, "Cohomological splitting over rationally connected bases" (arXiv:2406.00931), reviews these integer-valued invariants and applies them to cohomological splitting results.

I did not find anything addressing the isotropy Z/2 twisted-sector formula, so that part of your query is still open. A more targeted search on the arXiv listing or Shaoyun Bai's homepage might turn up newer notes or a thesis.


````

### TOOL RESULT  2027-01-01T08:50:10

````
Web search results for query: "quantum Steenrod operation product formula Künneth non-monotone counterexample FOP perturbation integer Gromov-Witten product axiom fails"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2102.06432"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10348436"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2111.09157"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2303.08949"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s11784-022-00967-4"},{"title":"Recent Issues","url":"https://msp.org/gt/2020/24-2/gt-v24-n2-p05-p.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2111.09157"},{"title":"The pp-curvature of quantum connections for Calabi–Yau threefolds","url":"https://arxiv.org/html/2601.01654v1"},{"title":"Rational Quantum Cohomology of Steenrod Uniruled Manifolds","url":"https://ar5iv.org/html/2111.09157"},{"title":"Steenrod operations in Gromov--Witten theory: a computation for CP^n","url":"https://arxiv.org/pdf/math/0509214"}]

I ran one search, and it did not find the specific material in your query. No result mentions a Künneth-type product formula, a non-monotone counterexample, FOP perturbation, or an integer product axiom failing for quantum Steenrod operations. Treat the rest of this as background, not confirmation of that counterexample.

What the results do cover:

- **Product structure:** The non-equivariant part of the quantum Steenrod operation for a class b is a p-fold quantum product with b, plus terms involving the extra variables ([1-14]). Seidel and Wilkins also show that extended versions of these operations are covariantly constant on equivariant quantum cohomology ([1-3]).
- **Beyond Gromov-Witten theory:** Jae Hee Lee reports the first examples of quantum Steenrod operations that ordinary Gromov-Witten theory and classical Steenrod operations do not determine ([4-4]).
- **Failure of classical relations:** Salomonsson notes that the Adem relations may not survive as a deformed identity in Gromov-Witten theory ([10-3]). This is a related kind of failure, but not the product-axiom counterexample you asked about.
- **Deformation results:** Rezchikov shows that for Steenrod uniruled manifolds, the rational quantum product is deformed, so the quantum cohomology ring differs from the classical one ([9-5]).
- **Recent work:** A 2026 arXiv preprint relates quantum Steenrod operations on divisor classes to the p-curvature of the quantum connection for Calabi–Yau sixfolds ([8-1]).

For the specific counterexample, try searching for the author names behind the Fukaya and Seidel–Wilkins papers, or for "Floer perturbation Steenrod product axiom" directly.


````

## ASSISTANT  2027-01-01T08:50:19

Searches are clean: nothing public gives this. Writing the full proof now.

### TOOL CALL Bash  2027-01-01T08:52:44

````
command:
cd /WORK; sed -n '891,912p' /PAPERS/alg_geom_9608011.txt | cut -c1-500; sed -n '79,100p' /PAPERS/math_0605535.txt | cut -c1-600
cat > out/proof.md <<'E'
# The product formula for quantum Steenrod powers fails outside the monotone case

## 0. Result

Let $p$ be a prime. Write $P=\mathbb{CP}^p$ with hyperplane class $h$ and $P'=\mathbb{CP}^p$ with hyperplane class $g$. Put $r=p+3$ and

- $X_1=\mathbb P_P(\mathcal O\oplus\mathcal O(-1)^{\oplus r})$, the bundle of lines in $\mathcal O\oplus\mathcal O(-1)^{\oplus r}$, of complex dimension $2p+3$, with bundle projection $\pi:X_1\to P$,
- $X_2=P'$, and $X=X_1\times X_2$, of complex dimension $3p+3$.

The zero section $Z\cong P$ of $X_1$ is the set of lines $\mathcal O\oplus 0$. Its normal bundle is $\mathrm{Hom}(\mathcal O,\mathcal O(-1)^{r})=\mathcal O(-1)^{\oplus r}$. Let $B$ be the class of a line in $Z$, let $f$ be the class of a line in a fibre of $\pi$, and let $L$ be the class of a line in $P'$. So $\pi_2(X)=\mathbb Z B\oplus\mathbb Z f\oplus\mathbb Z L$. Take toric Kähler forms with $\omega(B),\omega(f),\omega(L)$ linearly independent over $\mathbb Q$. They exist, since the Kähler cone of $X_1$ is open and $\omega_2$ can be scaled. Give $X$ the product form and the product complex structure $J$.

**Theorem 1.** Let $QSt_p$ be the operation of Bai and Xu (arXiv:2606.15847, Theorem H). Put $a_1=h$, $a_2=g$ and $A=2B+L$.

1. The coefficient of $q^{A}$ in $\kappa(QSt_p^{X_1}(h)\otimes QSt_p^{X_2}(g))$ is zero, in all orders of $t$ and $\theta$.
2. The coefficient of $q^{A}t^0\theta^0$ in $QSt_p^{X}(h\times g)$ is a class $c\in H^{2p+6}(X,\mathbb F_p)$ with $\int_X c\cup(h^p\times g^p)=-1\in\mathbb F_p$.

So the identity
$$\kappa(QSt_p^{X_1}(a_1)\otimes QSt_p^{X_2}(a_2))=(-1)^{|a_1||a_2|p(p-1)/2}\,QSt_p^{X_1\times X_2}(\kappa(a_1\otimes a_2))$$
is false for this pair, for every prime $p$.

The failure is already present at $t=\theta=0$, in the non-equivariant count of spheres with $p$ inputs at fixed positions. The rational count in the same class is $0$ and obeys the product formula. The value $-1$ comes from curves with $\mathbb Z/2$ symmetry, which the integer count treats in a different way.

**Conventions.** Dimensions of complex objects are complex dimensions unless "real" is said. Orbifold integrals $\int$ are rational and give a point with isotropy group $\Gamma$ the weight $1/|\Gamma|$. For a representation $V$ of a group $\{1,\gamma\}$ of order two, $V_+$ and $V_-$ are the even part ($\gamma=1$) and the odd part ($\gamma=-1$). NC means normally complex.

**What is used from Bai and Xu.** Section 4 lists it. The argument uses the definition of FOP transverse sections (arXiv:2201.02688, Definitions 4.1, 4.7 and 4.11) and the construction of the operation (arXiv:2606.15847, Sections 15 to 17, 23.1 and 24).

## 1. The product side

**Lemma 1.** Statement 1 of Theorem 1 holds.

*Proof.* We have $\pi_2(X)=\pi_2(X_1)\oplus\pi_2(X_2)$ and $\omega$ is injective on $\pi_2(X)$. So $q^{2B+L}$ in the product can only come from $q^{2B}$ in the first factor and $q^{L}$ in the second. The operation multiplies the degree by $p$, and $q^{L}$ has degree $2c_1(L)=2(p+1)$. So the coefficient of $q^L$ in $QSt_p^{X_2}(g)$ has total degree $2p-2(p+1)=-2$ in $H^*(P',\mathbb F_p)[[t]]\langle\theta\rangle$, where $t$ and $\theta$ have positive degree. This group is zero in negative degrees. $\square$

## 2. A count formula when all isotropy has order at most two

Let $(U,E,S_0)$ be a compact derived orbifold. So $U$ is a smooth effective orbifold without boundary, $E\to U$ is a vector bundle, and $S_0$ is a continuous section with compact zero set. Assume that $TU-E$ is oriented and that $U$ and $E$ are normally complex. Assume that all isotropy groups have order at most two. Let $F\subset U$ be the locus with isotropy $\mathbb Z/2$. It is a closed suborbifold. Its underlying space $|F|$ is a manifold. Along $F$ split $TU|_F=TF\oplus N_-$ and $E|_F=E_+\oplus E_-$. The bundles $N_-$ and $E_-$ are complex, by the NC structure, and $\mathbb Z/2$ acts on them by $-1$. On a component of $F$ put $\rho=\mathrm{rk}_{\mathbb C}E_--\mathrm{rk}_{\mathbb C}N_-$. Since $S_0$ is invariant, $S_{0}|_F$ is a section $S_{0+}$ of $E_+$.

Let $V$ be a closed oriented manifold of even dimension and $ev:U\to V$ a smooth submersion. Let the real virtual dimension $\dim U-\mathrm{rk}E$ be $2v$. An *admissible constraint* is an oriented submanifold $W\subset V$ of real codimension $2v$ with $\overline W\setminus W$ contained in a finite union of submanifolds $W'$ of $V$ of codimension at least $2v+2$. Closed submanifolds of codimension $2v$ are admissible. Chern classes of bundles on the orbifold $F$ are taken in $H^*(|F|,\mathbb Q)$, and $\tau_E$ is the Thom class of $E$. The section $S_0$ pulls $\tau_E$ back to a rational class with compact support.

**Lemma 2.** Assume $\rho\ge 0$ on each component of $F$. Let $\mathcal W$ be a finite set of admissible constraints. There is a smooth section $S$, as $C^0$-close to $S_0$ near $S_0^{-1}(0)$ as we like and nonzero outside a compact neighbourhood of $S_0^{-1}(0)$, with these properties. Put $Z^\circ=S^{-1}(0)\setminus F$.

1. $Z^\circ$ is a smooth oriented manifold of real dimension $2v$ and $ev|_{Z^\circ}$ is a pseudocycle in $V$.
2. For each $W\in\mathcal W$ the restriction of $S$ to the suborbifold $U_W=ev^{-1}(W)$ is FOP transverse, and its isotropy-free zeros form the finite set $Z^\circ\cap ev^{-1}(W)$, which is cut out transversally. There are no isotropy-free zeros over $\overline W\setminus W$, and there $S$ restricted to each $ev^{-1}(W')$ is FOP transverse as well.
3. If $C\in\mathcal W$ is a closed submanifold with Poincaré dual $\gamma_C$, then the signed number of isotropy-free zeros on $U_C$ is
$$\#(Z^\circ\cap ev^{-1}(C))=\int_U S_0^*\tau_E\cup ev^*\gamma_C-\int_F S_{0+}^*\tau_{E_+}\cup c_\rho(E_--N_-)\cup ev^*\gamma_C .$$

Here $\int_F=\tfrac12\int_{|F|}$, and $c_\rho(E_--N_-)$ is the degree $\rho$ part of $c(E_-)c(N_-)^{-1}$.

*Proof.* Replace $U$ by a relatively compact neighbourhood of $S_0^{-1}(0)$. We choose all perturbations small enough to keep the zeros inside.

*A tubular neighbourhood.* Since $ev$ is invariant, $d\,ev$ vanishes on $N_-$. So $ev|_F$ is a submersion too. Hence there is a tubular neighbourhood $N_-^{\epsilon}\to F$ such that $ev$ is constant on its fibres (take exponential maps inside the fibres of $ev$). On it we identify $E$ with the pullback of $E|_F$. Choose a Hermitian metric and a unitary connection on $N_-$ and on $E_-$, and a metric on $F$. The bundle metric on $N_-^\epsilon$ and the pulled back data form a straightening near $F$ in the sense of arXiv:2201.02688, Definitions 2.26 to 2.35. It extends to $U$ by Corollary 2.37 there. Away from $F$ there is no isotropy, and a straightening puts no condition on sections there.

*The section near $F$.* Let $S_+$ be a smooth section of $E_+$ over $F$, close to $S_{0+}$ and transverse to zero. Let $Y=S_+^{-1}(0)$. Then $\dim_{\mathbb R}Y=2v+2\rho$ on a component with number $\rho$, because $2v=\dim F+2\,\mathrm{rk}N_--\mathrm{rk}_{\mathbb R}E_+-2\,\mathrm{rk}E_-$. Let $A$ be a small section of $\mathrm{Hom}_{\mathbb C}(N_-,E_-)$ over $F$. Elements of this bundle are even, so it is an ordinary bundle on $|F|$. Near $F$ set
$$S(y,w)=S_+(y)\oplus A_y w .$$
In $\mathrm{Hom}(\mathbb C^n,\mathbb C^{n+\rho})$ the maps with kernel of dimension $j$ form a submanifold of complex codimension $j(j+\rho)$. For generic $A$ the sets $\Sigma_j=\{y\in Y:\dim\ker A_y=j\}$ are therefore submanifolds with
$$\dim_{\mathbb R}\Sigma_j=2v+2\rho-2j(j+\rho)\le 2v-2\qquad(j\ge1).$$
For generic $S_+$ and $A$ the following also holds, by parametric transversality. The maps $ev|_Y$ and $ev|_{\Sigma_j}$ are transverse to all $W$ and $W'$, and $S$ is transverse to zero at points with $w\ne0$, also after restriction to $U_W$ and $ev^{-1}(W')$. The last point uses that $(A,S_+)\mapsto S_+(y)\oplus A_yw$ is onto $E_+\oplus E_-$ for fixed $y$ and $w\neq0$. Since $\dim_{\mathbb R}\Sigma_j\le 2v-2$ and the codimensions of $W$ and $W'$ are at least $2v$, we get
$$\Sigma_j\cap ev^{-1}(\overline W)=\varnothing\quad(j\ge 1).\tag{2.1}$$

*The section on $U$.* On the small tube $S_0$ is $C^0$-close to the pullback of $S_{0}|_F$, by continuity and compactness, so $S$ is close to $S_0$ there. With a cutoff function we join $S$ to a smooth approximation of $S_0$ away from $F$. On the manifold $U\setminus F$ we then perturb it, away from a smaller tube, so that it is transverse to zero and $ev|_{Z^\circ}$ is transverse to all $W$ and $W'$. This is ordinary relative transversality.

*Property 1.* $Z^\circ$ is a manifold of real dimension $2v$, oriented by $TU-E$. Let a sequence in $Z^\circ$ have no limit in $Z^\circ$. After passing to a subsequence it has the form $(y_n,w_n)$ with $y_n\to y\in Y$, $w_n\to0$, $w_n\ne0$ and $A_{y_n}w_n=0$. A limit of $w_n/|w_n|$ is a unit vector in $\ker A_y$. So $y\in\bigcup_{j\ge1}\Sigma_j$. This set has real dimension at most $2v-2$, so $ev|_{Z^\circ}$ is a pseudocycle.

*Property 2.* Let $x\in F\cap U_W$. If $S(x)\neq0$ there is nothing to check at $x$. Otherwise $x\in Y\cap ev^{-1}(W)$, and $A_x$ is injective by (2.1). Since $ev$ is constant on the fibres of the tube, a neighbourhood of $F\cap U_W$ in $U_W$ is the restriction of $N_-^\epsilon$ to $F\cap ev^{-1}(W)$, with the same $N_-$ and $E_-$. The map $\mathfrak p(y,w)=(A_y,S_+(y))$ is a lift of $S$ to polynomial maps, of degree one in $w$. We have to compare its graph with the variety $\{(w,Q,e):Q(w)=0,\ e=0\}$, where $Q$ runs over odd polynomial maps $N_{-,x}\to E_{-,x}$ of degree at most $d$ and $e\in E_{+,x}$. Near $(0,A_x,0)$ we have $|Q(w)|\ge c|w|-C|w|^2$ with constants $c,C>0$. So this variety is there equal to $\{w=0,e=0\}$. It is smooth and all its points are fixed by $\mathbb Z/2$. By minimality the canonical Whitney stratification (arXiv:2201.02688, Section 3.2) has only one stratum there. The graph of $\mathfrak p$ is transverse to $\{w=0,e=0\}$, because $w$ is a coordinate and $S_+|_{F\cap ev^{-1}(W)}$ is transverse to zero. So $S|_{U_W}$ is FOP transverse at $x$, and near $x$ its only zeros lie in $F$. Off $F$ FOP transversality is ordinary transversality. The same argument applies to $W'$. The set $Z^\circ\cap ev^{-1}(W')$ is empty, since $ev|_{Z^\circ}$ is transverse to $W'$ and $2v-(2v+2)<0$. Suppose infinitely many points of $Z^\circ\cap ev^{-1}(W)$ existed. They would accumulate at a point of $Z^\circ\cap ev^{-1}(\overline W\setminus W)$, or at a point of $\Sigma_j\cap ev^{-1}(\overline W)$ with $j\geq 1$, or at a point of $Z^\circ\cap ev^{-1}(W)$. The first two sets are empty and the third is discrete by transversality. So the set is finite.

*Property 3.* $U_C$ is a closed suborbifold of $U$, and its class is dual to $ev^*\gamma_C$. The sections $S$ and $S_0$ are homotopic through sections without zeros outside a compact set. So the first integral equals $\int_{U_C}S^*\tau_E$. This is a sum of contributions of the closed and open pieces of $S^{-1}(0)\cap U_C$. By the proof of property 2 these are the finitely many isotropy-free zeros and the closed manifolds $Y_C=Y\cap ev^{-1}(C)$, of real dimension $2\rho$. A transverse isotropy-free zero contributes its sign. Near $Y_C$ the map $A$ is injective. Write $E=(E_+\oplus\mathrm{im}A)\oplus K$ with $K\cong E_-/A N_-$ of rank $\rho$. The section $S$ has zero component in $K$, and its component in $E_+\oplus\mathrm{im}A$ vanishes transversally along $Y_C$. So $S^*\tau_E=S^*\tau_{E_+\oplus\mathrm{im}A}\cup c_\rho(K)$, and the contribution is $\int_{Y_C}c_\rho(K)$ as an orbifold integral, which is $\tfrac12\int_{|Y_C|}c_\rho(E_--N_-)$. The orientations agree, because $A$ is complex linear and $N_-$, $E_-$ carry their complex orientations. Finally $[Y_C]$ is dual in $|F|$ to $S_+^*\tau_{E_+}\cup ev^*\gamma_C$, and $S_+$ is homotopic to $S_{0+}$ with zeros in a compact set. $\square$

**Remark.** The formula relates the rational and the integer count when isotropy has order at most two. The relation in general is left open in arXiv:2201.02688, Remark 1.6.

## 3. The curves

Let $z_1,\dots,z_p$ be the $p$-th roots of unity and $z_\infty=\infty$. Let $\sigma\in M_{0,p+1}$ be the class of $(\mathbb{CP}^1,z_1,\dots,z_p,z_\infty)$. For a closed complex manifold $Q$ let $M_\sigma(Q,\beta)$ be the space of stable genus zero maps with $p+1$ marks in class $\beta$ whose stabilised domain is $\sigma$. The domain of such a map has one *main component* $C_0$. On it the $p+1$ points $z_i$ are marks or nodes, and if $z_i$ is a node, the tree attached there carries the mark $i$. A tree attached at another point of $C_0$ carries no mark. Let $M=M_\sigma(X,2B+L)$.

**Lemma 3.**

1. Every stable map in $M$ has image in $Z\times P'\cong P\times P'$. So $M=M_\sigma(P\times P',(2,1))$.
2. $M$ is a compact complex orbifold of dimension $5p+3$.
3. For $f\in M$, the group $H^0(C,f^*TX)$ equals $H^0(C,f^*T(P\times P'))$, and $H^1(C,f^*TX)=\mathcal L_f^{\oplus r}$ with $\mathcal L_f=H^1(C,f_1^*\mathcal O(-1))$ of dimension one. Here $f=(f_1,f_2)$.

*Proof.* (1) Let $\mathcal S\subset\pi^*(\mathcal O\oplus\mathcal O(-1)^{r})$ be the tautological line bundle on $X_1$. Its dual is a quotient of $\pi^*(\mathcal O\oplus\mathcal O(1)^r)$, so it is globally generated. On $Z$ we have $\mathcal S=\mathcal O$, hence $c_1(\mathcal S^*)\cdot B=0$. Let $f_1:C\to X_1$ have class $2B$. On each component $C'$ the degree of $\mathcal S^*$ is nonnegative, and the sum is zero. So $f_1^*\mathcal S$ is trivial on $C'$. Let $d=h\cdot f_{1*}[C']\ge0$. If $d>0$, the map $\mathcal O\cong f_1^*\mathcal S\to\mathcal O(-d)^{r}$ vanishes and $f_1(C')\subset Z$. If $d=0$, then $f_1$ is constant on $C'$. The total degree is $2>0$, so some component maps to $Z$ nonconstantly, and by connectedness all of $C$ maps to $Z$.

(2) $P\times P'$ is homogeneous, so $H^1(C,u^*T(P\times P'))=0$ for every genus zero map $u$. By Fulton and Pandharipande (arXiv:alg-geom/9608011, Theorem 2 and Section 5) the space $\overline M_{0,p+1}(P\times P',(2,1))$ is a compact complex orbifold, and deformations of a map over any deformation of its domain are unobstructed. So it is smooth over the stack of prestable marked curves. The map from that stack to $\overline M_{0,p+1}$ is a submersion at curves over $\sigma$, since the $p+1$ special points on $C_0$ can be moved independently. So the fibre $M$ is smooth. Its dimension is $2p+c_1(2,1)=2p+2(p+1)+(p+1)=5p+3$.

(3) $TX_1|_Z=TP\oplus\mathcal O(-1)^{r}$, where $\pi$ gives the splitting. The line bundle $f_1^*\mathcal O(-1)$ has degree at most zero on every component and total degree $-2$. A section is constant on components of degree zero and vanishes on the others, so it vanishes by connectedness. By Riemann-Roch $h^1=-(-2+1)=1$. $\square$

By Lemma 3 the spaces $H^1(C,f^*TX)$ form a complex orbifold bundle $Ob=\mathcal L^{\oplus r}$ over $M$. The virtual dimension is $5p+3-(p+3)=4p$. This agrees with $\dim X+c_1(2B+L)=3p+3+2\cdot(-2)+(p+1)$, where $c_1(B)=(p+1)-r=-2$.

**Lemma 4.** Each $f\in M$ has automorphism group of order at most two. If $f$ has an automorphism $\gamma\ne1$, then $C=A\cup\hat R\cup C_1$ as follows.

- $\hat R$ is connected of genus zero and $f_2$ is constant on it. Either $\hat R\cong\mathbb{CP}^1$ and $f_1|_{\hat R}$ is a double cover of a line, or $\hat R$ is a contracted component with two further components, each of which $f_1$ maps isomorphically to the same line. The involution $\gamma$ acts on $\hat R$ as the covering involution, or it rotates the contracted component and exchanges the two others. It has two fixed points $0$ and $\infty$ on $\hat R$ that are not nodes of $\hat R$.
- $A$ contains $C_0$ and is attached to $\hat R$ at $0$.
- At $\infty$ there is nothing, or a mark, or a connected curve $C_1$ on which $f_2$ has degree one.
- $f_1$ is constant on $A$ and on $C_1$, and $\gamma$ is the identity on both.
- At most one mark is at $\infty$ or on $C_1$.

*Proof.* Let $\gamma\neq1$ be an automorphism. It fixes all marks, so it preserves $C_0$ and fixes the $p+1\ge3$ points $z_i$ on it. So it is the identity on $C_0$. Among the components on which $\gamma$ is not the identity take one, $R$, that is closest to $C_0$. Its neighbour towards $C_0$ is fixed pointwise. So $\gamma$ fixes the node $0$ between them and preserves $R$. It acts on $R$ as a rotation of some order $n\ge2$ with a second fixed point $\infty$. The degree of $f_2$ on $R$ is a multiple of $n$ and at most one, so it is zero. The degree of $f_1$ on $R$ is a multiple of $n$ and at most two. Branches of $C$ attached to $R$ outside $\{0,\infty\}$ come in free orbits of length $n$. They carry no mark. The component on which $f_2$ has degree one is unique, hence preserved, so they do not contain it. By stability $f_1$ has positive degree on each such branch.

If $f_1$ is not constant on $R$, then its degree is $2$ and $n=2$. All other components have $f_1$-degree zero, so there are no such branches, and $\hat R=R$. If $f_1$ is constant on $R$, then $R$ is contracted. By stability it has a special point outside $\{0,\infty\}$, hence an orbit of branches. The $f_1$-degree $2$ then forces $n=2$ and one orbit of two branches with $f_1$-degree one each. A branch has no marks and no $f_2$-degree. So by stability it is a single component, mapped isomorphically to a line. The two lines agree because $f\gamma=f$. Let $\hat R$ be the union of these components.

All of the $f_1$-degree is on $\hat R$. Suppose $\gamma$ were not the identity on a component outside $\hat R$. The first such component seen from $C_0$ would be a component $R$ as above, so it would carry $f_1$-degree $2$ with its branches, a contradiction. So $\gamma$ is the identity outside $\hat R$. On $\hat R$ it is the unique nontrivial automorphism over the line that fixes $0$. Hence the group has order two. Let $C_1$ be the part attached at $\infty$. By the description of the domains, the part of $C$ beyond $\hat R$ seen from $C_0$ carries at most one mark. If $f_2$ is constant on $C_1$, then $f$ is constant on $C_1$, and stability with at most one mark and one node is impossible. So in that case there is only a mark or nothing at $\infty$. $\square$

**Lemma 5.** $\int_M e(Ob)\cup\prod_{i=1}^p ev_i^*(h\times g)\cup ev_\infty^*(h^p\times g^p)=0$.

*Proof.* Let $c:M\to M_1=M_\sigma(P,2)$ be the map that forgets $f_2$ and stabilises. Since $p+1\geq3$, it is defined. The stabilisation contracts only trees on which $f_1$ is constant, so $H^1(C,f_1^*\mathcal O(-1))$ does not change and $\mathcal L=c^*\mathcal L_1$. Therefore $e(Ob)\cup\prod_i ev_i^*h\cup ev_\infty^*h^p$ is the pullback of a class of complex degree $(p+3)+p+p=3p+3$ on $M_1$. By the same argument as in Lemma 3, $M_1$ is a compact orbifold of dimension $p+2(p+1)=3p+2$. So the class is zero in rational cohomology. $\square$

## 4. What the chart of Bai and Xu gives

We recall the chart for $M$ from arXiv:2606.15847, Section 24.3. The choices are free, by Theorem 24.2(2) and Proposition 24.4 there. We take the integrable $J$, which is compatible with $\omega$, and an integral Kähler form $\Omega$ on $X$ with a holomorphic line bundle $\Lambda$ of curvature $\Omega$. Let $d=\Omega(2B+L)$, $\mathcal G=PGL(d+1)$ and $G=PU(d+1)$.

- $B_d$ is the space of nondegenerate stable maps $\phi$ of degree $d$ to $\mathbb{CP}^d$ with $p+1$ marks and stabilised domain $\sigma$. It is a complex manifold with an action of $\mathcal G$.
- $V$ is the space of $(\phi,u,e)$ with $\phi\in B_d$, a smooth map $u:C_\phi\to X$, $\phi=\phi_F$ for a frame $F$ of $H^0(C_\phi,u^*\Lambda)$, and $e\in W$ with $\bar\partial u+\nu(e)=0$. Here $W$ is a complex unitary representation of $G$ and $\nu$ is linear. The frame is determined by $(\phi,u)$ (Lemma 15.17 there). The thickening datum is transverse: $\nu$ and the linearisation $D_u$ at fixed domain are together surjective onto the $(0,1)$-forms (Definition 15.18, Proposition 15.19).
- $V\to B_d$ is relatively smooth. In local product charts of $V$ over $B_d$ the fibres are smooth, and all fibre derivatives are continuous.
- The obstruction bundle is $W\oplus Q$ with $Q=\mathfrak g_{\mathbb C}/\mathfrak g$. The section is $(e,\lambda)$, where $\lambda$ is induced by a $\mathcal G$-equivariant map $\Lambda_{\mathcal G}$ to $\mathcal G/G$.
- After stabilisation by a complex representation $V$ gets a smooth structure with $TV\cong TB_d\oplus T^{vt}V$ up to that representation (Section 17). After a further stabilisation by $\mathfrak g$ the obstruction bundle becomes $W\oplus\mathfrak g_{\mathbb C}$, and the tangent bundle of the quotient is identified with $TV$ (Section 17.4, proof of the theorem on NC lifts). The section $S_0$ is only continuous in this smooth structure.
- The NC structure comes from the complex structure of $B_d$ and from a path of operators from $D_u$ to the complex linear operator $D_u^{\mathbb C}=(\nabla\,\cdot)^{0,1}$, where $\nabla$ is a $J$-linear connection on $TX$ (Section 16.2). The ends terms in that section do not occur here, since there are no Hamiltonian orbits. We take for $\nabla$ the Levi-Civita connection of the Kähler metric. It is $J$-linear.

Let $(U,E,S_0)$ be the derived orbifold obtained by dividing by $G$. Its zero set is $M$, with isotropy groups $\mathrm{Aut}(f)$. By Lemma 4 we may shrink $U$ so that all isotropy groups have order at most two. Evaluation at the marks is a smooth submersion $ev:U\to X^{p+1}$. Let $F\subset U$ be the locus with isotropy $\mathbb Z/2$ and $F_M=F\cap M$. Then $F_M$ is the fixed locus of Lemma 4. It is a closed suborbifold of $M$. Along it split $TM|_{F_M}=TF_M\oplus N_-^M$, where $N^M_-$ is the odd part, and $Ob=Ob_+\oplus Ob_-$.

**Lemma 6.** Suppose $Ob_+=0$ along $F_M$. Then the following holds.

1. $\int_U S_0^*\tau_E\cup ev^*\gamma=\int_M e(Ob)\cup ev^*\gamma$ for $\gamma\in H^{8p}(X^{p+1},\mathbb Q)$.
2. $\int_F S_{0+}^*\tau_{E_+}\cup\beta=\int_{F_M}\beta|_{F_M}$ for rational classes $\beta$ on $F$.
3. $[E_-]-[N_-]=[Ob_-]-[N_-^M]$ in the K-theory of complex orbifold bundles on $F_M$.

*Proof.* *The space $\mathcal P$.* Let $\mathcal P=\{e=0\}\subset V$. Its points are the pairs $(\phi,u)$ with $u$ holomorphic and $\phi=\phi_F$. By Lemma 3, $u$ takes values in $P\times P'$ and $H^1(C_\phi,u^*T(P\times P'))=0$. So holomorphic maps extend over all small deformations of the domain, and $\mathcal P$ is a complex manifold with a holomorphic submersion $\mathcal P\to B_d$. (The condition $u^*\Lambda\cong\phi^*\mathcal O(1)$ is a condition on degrees of components, since the genus is zero. It persists under small deformations.) The vertical tangent space is $H^0(u^*T(P\times P'))=H^0(u^*TX)$. The group $\mathcal G$ acts on $\mathcal P$ properly with finite stabilisers $\mathrm{Aut}(u)$, and $\mathcal P/\mathcal G=M$.

*The vertical derivative.* Let $x=(\phi,u,0)\in\mathcal P$. Since $J$ is integrable and the metric is Kähler, $D_u$ is the operator $\bar\partial$ of the holomorphic bundle $u^*TX$, and $D^{\mathbb C}_u=D_u$. So the path of operators is constant at $x$. By transversality
$$T^{vt}_xV=\{(\xi,\dot e):\bar\partial\xi+\nu(\dot e)=0\},\qquad d^{vt}e(\xi,\dot e)=\dot e .$$
The kernel of $d^{vt}e$ is $H^0(u^*TX)=T^{vt}_x\mathcal P$. The image is $\{\dot e:\nu(\dot e)\in\mathrm{im}\,\bar\partial\}$. So the cokernel is $W/\nu^{-1}(\mathrm{im}\,\bar\partial)$, and $\nu$ maps it isomorphically to $H^1(u^*TX)$, again by transversality. All maps are complex linear and equivariant under stabilisers. By Lemma 3 the ranks are constant. So over $\mathcal P$ there is an exact sequence of $G$-equivariant complex bundles
$$0\to T^{vt}\mathcal P\to T^{vt}V\to W\to Ob\to0. \tag{4.1}$$

*Local structure.* Let $K\subset W$ be the image bundle over $\mathcal P$. Choose an invariant complement, so $W=K\oplus Ob$ over $\mathcal P$, and extend the splitting to a neighbourhood. Write $e=(e',e'')$. The vertical derivative of $e'$ is onto $K$ along $\mathcal P$. By the implicit function theorem in the fibres, with continuous dependence on $B_d$, the map $e'$ is near $\mathcal P$ a topological submersion to the fibres of $K$. Its zero set is a topological manifold that contains $\mathcal P$ and has the same dimension as $\mathcal P$. So near $\mathcal P$ it equals $\mathcal P$, by invariance of domain. Hence each point of $\mathcal P$ has a neighbourhood in $V$ of the form $O\times K_0$, with $O\subset\mathcal P$ open and $K_0$ a neighbourhood of zero in the fibre of $K$, on which $e'$ is the projection. The map $\lambda$ is $\mathcal G$-equivariant on $\mathcal P$. So $\mathcal P_0=\mathcal P\cap\lambda^{-1}(0)$ satisfies $\mathcal P=\mathcal G\times_G\mathcal P_0$, and $\lambda|_{\mathcal P}$ is near $\mathcal P_0$ the projection of $\mathcal P_0\times Q$ to $Q$. So $(e',\lambda)$ is a topologically transverse section of $K\oplus Q$ with zero set $\mathcal P_0$, and $\mathcal P_0/G=M$.

*(1)* The sections $(e',se'',\lambda)$, $0\le s\le1$, all have zero set $\mathcal P_0$ near $\mathcal P_0$, because $e'=0$ and $\lambda=0$ force $e''=0$. So $S_0^*\tau_E=(e',\lambda)^*\tau_{K\oplus Q}\cup e(Ob)$ with compact support near $M$. By the local product structure, $(e',\lambda)^*\tau_{K\oplus Q}$ restricts to the local generators along $M$. So it is the Poincaré dual of $M$ in $U$. The stabilisations add the same bundle to both sides, with the tautological section, and change nothing. The orientation of $TU-E$ is the complex one of $[TB_d]+[\ker]-[\mathrm{coker}]-[\mathfrak g_{\mathbb C}]$, which by (4.1) and (4.2) below is that of $TM-Ob$.

*(2)* Let $\gamma_0$ be the nontrivial stabiliser element at a point over $F_M$. The local product structure can be chosen equivariantly. Restrict it to the fixed set of $\gamma_0$. Since $Ob_+=0$, the even part of the section is the even part of $(e',\lambda)$. It is topologically transverse with zero set the fixed set in $\mathcal P_0$. So $S_{0+}^*\tau_{E_+}$ is the Poincaré dual of $F_M$ in $F$.

*(3)* By the description of the NC structure, as complex bundles on $F_M$ and up to equal summands from stabilisation,
$$[N_-]=[TB_d]_-+[T^{vt}V]_-,\qquad [E_-]=[W]_-+[\mathfrak g_{\mathbb C}]_- .$$
By (4.1), $[T^{vt}V]-[W]=[T^{vt}\mathcal P]-[Ob]$. The holomorphic submersion $\mathcal P\to B_d$ gives $[T\mathcal P]=[TB_d]+[T^{vt}\mathcal P]$. The action of $\mathcal G$ with quotient $M$ gives
$$[T\mathcal P]=[\mathfrak g_{\mathbb C}]+[TM].\tag{4.2}$$
Together $[N_-]-[E_-]=[TM]_--[Ob]_-$. $\square$

If another $J$-linear connection is used in the definition of the NC structure, the operators at $x$ are joined by a path of complex linear Fredholm operators with the same symbol. The complex index class, and so statement 3, does not change.

**Lemma 7.** Suppose $Ob_+=0$ along $F_M$ and $\mathrm{rk}Ob_-\ge\mathrm{rk}N_-^M$ on each component. Let
$$\mathcal N=\int_M e(Ob)\cup\alpha-\int_{F_M}c_\rho(Ob_--N_-^M)\cup\alpha,\qquad \alpha=\prod_{i=1}^p ev_i^*(h\times g)\cup ev_\infty^*(h^p\times g^p).$$
Then $\mathcal N$ is an integer, and the coefficient $c$ of $q^At^0\theta^0$ in $QSt^X_p(h\times g)$ satisfies $\int_Xc\cup(h^p\times g^p)=\mathcal N \bmod p$.

*Proof.* *The coefficient as a count.* Choose a Morse function $f_0$ on $X$ with only even indices, for example a generic component of the moment map, and a metric such that $(f_0,g_0)$ is Morse-Smale. The operation does not depend on the pair (Lemma 24.5 of arXiv:2606.15847). All Morse differentials vanish. So the quasi-Frobenius map is $x\mapsto x^{\otimes p}$ (equation (23.3) there). In the Morse model of $S^\infty$ the element $x\otimes1$ is $\sum_l\tau^lx\otimes w_0^l$, where $w_0^1,\dots,w_0^p$ are the critical points of index zero. The part of the output at $t^0\theta^0$ is the part at the same critical points $w_0^l$, and the only trajectory from $w_0^l$ to $w_0^l$ is constant. So the coefficient at $q^At^0\theta^0$ is given by the numbers $m(x_1,\dots,x_p,x')$ of isotropy-free zeros of an FOP transverse perturbation on the compactification of $ev^{-1}(W)$, for
$$W=W^{us}_{x_1}\times\dots\times W^{us}_{x_p}\times W^{st}_{x'}$$
of real codimension $8p$ in $X^{p+1}$. They are extended linearly in the $x_i$. The group $\mathbb Z/p$ permutes the points $w_0^l$ freely. So we may choose the perturbation for one $l$ without symmetry and transport it to the others.

*The choice of perturbation does not matter.* The compactification of $ev^{-1}(W)$ adds strata $ev^{-1}(W')\times(\text{Morse trajectories})$, where $W'$ is a product of the same kind with some critical points replaced. Since all indices are even, the codimension of $W'$ is at least $8p+2$. So the virtual dimension of $ev^{-1}(W')$ is at most $-2$. Two systems of perturbations are joined by a one-parameter family (Theorem N there, homotopy case). Its isotropy-free zeros form a one-dimensional pseudomanifold. It has no boundary points over the added strata, where the virtual dimension is at most $-1$ in the family. So $m(x_1,\dots,x_p,x')$ is well defined. All these $W$ are admissible constraints in the sense of Section 2.

*Use of Lemma 2.* By Lemma 6(3) the number $\rho=\mathrm{rk}E_--\mathrm{rk}N_-$ equals $\mathrm{rk}Ob_--\mathrm{rk}N_-^M\ge0$. Apply Lemma 2 to $(U,E,S_0)$, $V=X^{p+1}$, $2v=8p$, all products $W$ as above, and the closed submanifold
$$C=\big(\pi^{-1}(H)\times H'\big)^{p}\times\big(\pi^{-1}(pt)\times pt\big)\subset X^{p+1},$$
with hyperplanes $H\subset P$ and $H'\subset P'$. Pull the section $S$ back to the compactifications along the evaluation map, and extend it constantly over collars. By part 2 of Lemma 2 this is an FOP transverse perturbation on all strata, compatible with the product structure at the boundary. So $m(x_1,\dots,x_p,x')$ is the intersection number of the pseudocycle $ev|_{Z^\circ}$ with $W$. The closures of the $W^{us}_x$ and of the $W^{st}_{x'}$ are pseudocycles and represent dual bases of $H_*(X,\mathbb Z)$. The cochain $x$ corresponds to the class Poincaré dual to $W^{us}_x$. This is the usual identification of Morse and singular cohomology, and it is forced by the degree formula $|x'|=p|x|-2c_1(A)$. Intersection numbers of pseudocycles of complementary dimension depend only on homology classes (the identification of pseudocycles with integral homology is in Zinger, arXiv:math/0605535, Theorem 1.1). The homology of $X$ is free. The submanifold $\pi^{-1}(H)\times H'$ is dual to $h\times g$, and $\pi^{-1}(pt)\times pt$ is dual to $h^p\times g^p$. So
$$\int_Xc\cup(h^p\times g^p)=\#\big(Z^\circ\cap ev^{-1}(C)\big)\bmod p .$$
By Lemma 2(3) and Lemma 6 the right side is $\mathcal N$. $\square$

## 5. The fixed locus

A component type of $F_M$ is given by the set $I$ of marks at $\infty$ or on $C_1$, with $|I|\le1$, and the degree $\delta\in\{0,1\}$ of $f_2$ on $C_1$. Here $\delta=0$ means that $C_1$ is absent.

Let $D=\overline M_{0,2}(P,1)$, with marks $b_0,b_1$. It is the blow-up of $P\times P$ along the diagonal, of dimension $2p$. Let $x_0,x_1$ be the two evaluation maps $D\to P$. A point of $F_M$ gives a point of $D$: the quotient $R'=\hat R/\gamma$ with the images $b_0,b_1$ of $0,\infty$ and the induced map $g_0:R'\to P$ of degree one. This works for both forms of $\hat R$ in Lemma 4, and in the second form $R'$ has a contracted component that carries $b_0,b_1$. Conversely $\hat R$ with its map is determined by the point of $D$. So $F_M$ of type $(I,\delta)$ maps bijectively to the product of $D$ with a moduli space for $f_2$. We need this only for $I=\{\infty\}$.

**Lemma 8.** Let $I=\{\infty\}$.

- For $\delta=1$, $|F_M|\cong D\times\overline M_{0,2}(P',L)$. The inputs are at $(x_0,y_0)$ and the output is at $(x_1,y_1)$, where $y_0,y_1$ are the evaluation maps of the second factor.
- For $\delta=0$, $|F_M|\cong D\times M_\sigma(P',L)$. The input $i$ is at $(x_0,ev_i)$ and the output is at $(x_1,ev_\infty)$.

*Proof.* For $\delta=1$ the part $A$ carries no degree. So it is the main component with marks $1,\dots,p$ and with $0\in\hat R$ attached at $z_\infty$. The map $f_2$ is constant on $A\cup\hat R$, and $C_1$ with its node and the output mark is a point of $\overline M_{0,2}(P',L)$. For $\delta=0$ the curve $A$ with the node $n$ to $\hat R$ in the role of the output mark is a point of $M_\sigma(P',L)$, and $f_2|_{\hat R}$ is constant with value $ev_\infty$. In both cases the map is holomorphic and bijective. The right sides are complex manifolds, since a stable map of degree one to a projective space with the given marks has no automorphisms. $|F_M|$ is a complex manifold, as the fixed locus in an orbifold with isotropy of order at most two. A holomorphic bijection between complex manifolds of the same dimension is biholomorphic. $\square$

**Lemma 9.**

1. $Ob_+=0$ and $Ob_-=\mathcal L^{\oplus r}$ along $F_M$. The class $c_1(\mathcal L)$ is pulled back from $D$.
2. $\mathrm{rk}N_-^M=p+1$ for $(\varnothing,0)$, $p+2$ for $|I|=1,\delta=0$, and $p+3$ for $\delta=1$. So $\rho=2,1,0$ in these cases.
3. For $I=\{\infty\}$ and $\delta=0$, $c_1(Ob_--N_-^M)=\psi_n+(\text{a class pulled back from }D)$. Here $\psi_n=c_1(T_n^*A)$ on $M_\sigma(P',L)$.

*Proof.* (1) $f_1$ is constant on $A$ and $C_1$, which are attached at one point each. So $H^1(C,f_1^*\mathcal O(-1))=H^1(\hat R,f_1^*\mathcal O(-1))$. Let $q:\hat R\to R'$ be the quotient. It is a double cover branched at $b_0,b_1$ and étale over the node, if there is one. So $q_*\mathcal O=\mathcal O\oplus\mathcal B^{-1}$, where $\mathcal B$ has degree one on the component with $b_0,b_1$ and degree zero on the other one, and $\gamma$ acts by $-1$ on $\mathcal B^{-1}$. The even part of $H^1$ is $H^1(R',g_0^*\mathcal O(-1))=0$. By Lemma 3 the odd part has dimension one. The data $(\hat R,f_1|_{\hat R},0,\infty)$ form a stable map in $\overline M_{0,2}(P,2)$ with an involution. The moduli space $\tilde D$ of these pairs is a compact orbifold whose underlying space maps bijectively to $D$, and $\mathcal L$ is pulled back from $\tilde D$. Since $H^*(\tilde D,\mathbb Q)=H^*(D,\mathbb Q)$, the claim follows.

(2), (3) By deformation theory of maps, as in the proof of Lemma 3,
$$[TM]=[H^0(C,f^*T(P\times P'))]+[\mathrm{Ext}^1(\Omega_C(\text{marks}),\mathcal O_C)]-[\mathrm{Ext}^0(\Omega_C(\text{marks}),\mathcal O_C)]-[T_\sigma M_{0,p+1}] .$$
We take odd parts.

*Sections.* An odd section vanishes on $A$ and $C_1$, where $\gamma$ is the identity. On $\hat R$ the component in $TP'$ is an odd function, which is constant on components exchanged or preserved by $\gamma$ and continuous, hence zero. The component in $TP$ gives $G=H^0(R',g_0^*TP\otimes\mathcal B^{-1})$. Such sections vanish at $0$ and $\infty$, so they extend by zero to $C$. Since $H^1(C,f^*T(P\times P'))=0$, also $H^1(R',g_0^*TP\otimes\mathcal B^{-1})=0$. So $\mathrm{rk}G=\deg(g_0^*TP)-p+p=p+1$.

*Domains.* The nodes between $A$, $\hat R$ and $C_1$ persist along $F_M$. So the Ext terms split into the terms of $A$, $\hat R$, $C_1$ with their nodes added to the marks, and one line $T'\otimes T''$ for each of these nodes. The terms of $A$, $C_1$ and $\sigma$ are even. The node at $0$ gives $L_0=T_nA\otimes T_0\hat R$, and for $\delta=1$ the node at $\infty$ gives $L_1=T_\infty\hat R\otimes TC_1$. Both are odd, since $\gamma$ acts by $-1$ on $T_0\hat R$ and $T_\infty\hat R$. For $\hat R$ with $0$ and $\infty$ both special we have $\Omega_{\hat R}(0+\infty)=q^*\Omega_{R'}(b_0+b_1)$. So the odd part is $[\mathrm{Ext}^1]-[\mathrm{Ext}^0]$ of $(\Omega_{R'}(b_0+b_1),\mathcal B^{-1})$. It has constant rank. For $R'=\mathbb{CP}^1$ it is computed by the cohomology of $\mathcal O(2-2-1)=\mathcal O(-1)$, so the rank is zero. If $\infty$ is not special, the line $T_\infty\hat R$ has to be subtracted, because vector fields on $\hat R$ may then move $\infty$. Altogether
$$[N^M_-]=[G]+[L_0]+\delta[L_1]+[\text{rank }0\text{ class of }\hat R]-[T_\infty\hat R]\ (\text{last term only for }(\varnothing,0)).$$
This gives the ranks. Since $\mathrm{rk}Ob_-=p+3$, it gives $\rho$.

For $I=\{\infty\}$, $\delta=0$ we have $\rho=1$. The bundles $Ob_-$, $G$, $T_0\hat R$ and the rank zero class are pulled back from $\tilde D$. So modulo classes from $D$ we get $c_1(Ob_--N_-^M)=-c_1(L_0)=-c_1(T_nA)=\psi_n$. $\square$

**Lemma 10.** $\int_{M_\sigma(P',L)}\psi_\infty\cup\prod_{i=1}^pev_i^*g\cup ev_\infty^*g^p=1$.

*Proof.* The dimension of $M_\sigma(P',L)$ is $p+(p+1)=2p+1$, which is the degree of the integrand. Contraction of all trees is a map $\mathrm{ct}:A\to C_0=\mathbb{CP}^1$ with $\mathrm{ct}(n)=z_\infty$, where $n$ is the output mark. Its derivative at $n$ is a section of $T_n^*A\otimes T_{z_\infty}\mathbb{CP}^1$, and the second factor is a trivial line. It vanishes exactly when $n$ is not on $C_0$. Then $n$ lies on a tree attached at $z_\infty$. This tree carries all of the degree, since the total degree is one and a tree without degree with one mark and one node is unstable. So it is a single component of degree one, and $f_2$ is constant on $C_0$. This locus is $\mathcal D\cong\overline M_{0,2}(P',L)$, of dimension $2p$. In local coordinates a neighbourhood of $\mathcal D$ is given by the smoothing $xy=s$ of the node, where $s$ is a transverse coordinate, $x$ is a coordinate on $C_0$ and $y$ on the tree. Near $n$ we have $x=s/y$, so the derivative of $\mathrm{ct}$ is a unit times $s$. So the section vanishes to first order, and $\psi_\infty$ is dual to $\mathcal D$. On $\mathcal D$ the inputs are at $y_0$ and the output is at $y_1$. The integral is $\int_{\overline M_{0,2}(P',L)}y_0^*g^p\cup y_1^*g^p=1$, the number of lines through two general points, which is counted transversally. $\square$

**Lemma 11.** $\int_{F_M}c_\rho(Ob_--N^M_-)\cup\alpha=\tfrac12+\tfrac12=1$.

*Proof.* On $F_M$ all marks outside $I$ have $P$-coordinate $x_0$, and a mark in $I$ has $P$-coordinate $x_1$. In $\alpha$ the inputs carry $h$ and the output carries $h^p$.

*$I=\varnothing$.* The integrand contains $x_0^*h^{2p}$. This is zero, since $h^{p+1}=0$ on $P$.

*$I=\{i\}$ an input.* The integrand contains $x_0^*h^{2p-1}$. This is zero, since $2p-1\ge p+1$ for $p\ge2$.

*$I=\{\infty\}$.* The integrand contains $x_0^*h^p\cup x_1^*h^p$, of degree $2p=\dim D$, with integral $1$ over $D$. So every class of positive degree from $D$ contributes zero. For $\delta=1$ we have $\rho=0$, and by Lemma 8 the contribution is
$$\tfrac12\int_Dx_0^*h^p\cup x_1^*h^p\cdot\int_{\overline M_{0,2}(P',L)}y_0^*g^p\cup y_1^*g^p=\tfrac12 .$$
For $\delta=0$ we have $\rho=1$, and by Lemmas 8, 9 and 10 the contribution is
$$\tfrac12\int_Dx_0^*h^p\cup x_1^*h^p\cdot\int_{M_\sigma(P',L)}\psi_\infty\cup\prod_iev_i^*g\cup ev_\infty^*g^p=\tfrac12 .\qquad\square$$

## 6. End of the proof

By Lemma 9 the hypotheses of Lemma 7 hold: $Ob_+=0$ and $\rho\ge0$. By Lemmas 5, 7 and 11
$$\int_Xc\cup(h^p\times g^p)=\mathcal N=0-1=-1 .$$
This is statement 2. With Lemma 1 it proves Theorem 1. The sign in the identity is $(-1)^{2\cdot2\cdot p(p-1)/2}=1$, and a sign would not matter, since $-1$ and $1$ are both nonzero mod $p$. $\square$

Only Lemma 1 and the last sentence of Lemma 7 use that the operation is taken mod $p$. The integer $\mathcal N=-1$ is the same for every integer $p\ge2$ in the place of the prime.

## 7. Comments

**Scope.** $X_1$ is not semipositive, since $c_1(B)=-2$ and $3-\dim X_1=-2p\leq-2$. So there is no conflict with the definition of Seidel and Wilkins or with the monotone theorem (arXiv:2607.25960, Theorem 1.11). Whether the identity holds when both factors and the product are semipositive but not monotone is not decided here.

**Why the identity fails.** The map $M_\sigma(X_1\times X_2,(2B,L))\to M_\sigma(X_1,2B)\times M_\sigma(X_2,L)$ is birational but not an isomorphism. It is not injective where both factors have bubbles at the same point of the main component. Rational counts do not see this, and they satisfy a product formula on all closed symplectic manifolds (arXiv:2212.11797, Theorem 1.3). The integer count drops the part of the rational count that is carried by curves with symmetry. That part changes under such a map.

**Known failures.** Bai and Xu point out that integer counts of this kind may violate the $S_n$, forgetful and splitting axioms (arXiv:2201.02688, Remark 1.9). The product property is not mentioned there.

**Checks.** The program `verify.py` tests the formula of Lemma 2 on an explicit orbifold by exact solution counts. It recomputes the terms of Lemma 11 by torus localization for $p=2,3,5$ and the number of Lemma 5 for $p=2$. It also checks that the right side in Lemma 7 is an integer for many bundles $\mathcal O\oplus\mathcal O(-1)^r$. These are tests. The proof above does not depend on them.
E
grep -n ';' out/proof.md | head

description:
Write the full proof document
````

### TOOL RESULT  2027-01-01T08:52:44

````
###### Theorem 2 .

Let $X$ be a projective, nonsingular, convex variety.

(i)

$\overline{M}_{0,n}(X,\beta)$ is a normal projective
variety of pure dimension

$\text{{dim}}(X)+\int_{\beta}c_{1}(T_{X})+n-3.$

(ii)

$\overline{M}_{0,n}(X,\beta)$
is locally a quotient of a nonsingular variety by a finite group.

(iii)

$\overline{M}^{*}_{0,n}(X,\beta)$ is a nonsingular, fine
moduli space (for automorphism-free stable maps)
equipped with a universal family.

###### Theorem 1.1

If $X$ is a smooth manifold, there exist
natural  2 2
2

In other words, $\Psi_{*}$ and $\Phi_{*}$ are natural transformations
of functors $H_{*}(\cdot;\mathbb{Z})$ and ${\mathcal{H}}_{*}(\cdot)$ from
the category of smooth compact manifolds and maps.
homomorphisms of graded $\mathbb{Z}$-modules

$\Psi_{*}\!:H_{*}(X;\mathbb{Z})\longrightarrow{\mathcal{H}}_{*}(X)\quad\hbox{and}\quad\Phi_{*}\!:{\mathcal{H}}_{*}(X)\longrightarrow H_{*}(X;\mathbb{Z}),$

such that $\Phi_{*}\circ\Psi_{*}\!=\!\textnormal{Id}$ and $\Psi_{*}\circ\Phi_{*}\!=\!\textnormal{Id}$.

Remark 1: In [ McSa ] and [ RT ] , a pseudocycle is not explicitly
required to have a pre-compact image.
As [ McSa ] and [ RT ] work with compact manifolds,
this condition is automatically satisfied.
However, this requirement is essential in the non-compact case.
As observed in [ K ] , there is no surjective homomorphism from
$H_{*}(X;\mathbb{Z})$ to ${\mathcal{H}}_{*}(X)$ if $X$ is not compact
````

### TOOL CALL Bash  2027-01-01T08:53:13

````
command:
cd /WORK; grep -n '^####\? *17\.\|^#### 17\|Theorem 17' /PAPERS/2606.15847.txt | cut -c1-120; grep -n 'Thm\|###### Theorem N\|###### Lemma 24.5' /PAPERS/2606.15847.txt | head
cd out; python3 - <<'E'
s=open('proof.md').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("On $\\hat R$ the component in $TP'$ is an odd function, which is constant on components exchanged or preserved by $\\gamma$ and continuous, hence zero.","On $\\hat R$ the bundle $f_2^*TP'$ is trivial, so its global sections are constant and even, and there is no odd one.")
rep("- $V$ is the space of $(\\phi,u,e)$ with $\\phi\\in B_d$, a smooth map $u:C_\\phi\\to X$,","- $V$ is the space of $(\\phi,u,e)$ with $\\phi\\in B_d$, a smooth map $u:C_\\phi\\to X$ in class $2B+L$,")
open('proof.md','w').write(s)
v=open('verify.py').read()
def rv(a,b):
    global v
    assert v.count(a)==1,(v.count(a),a); v=v.replace(a,b)
rv('''    return len(res) > 40 and half > 0''','''    zero = [f for (_, f, _), c in zip(res, cases) if c[2] == c[0] + 1]
    print("   c1(B) = 0 (then the integer count is known to equal the rational one): fixed part zero in %d of %d cases" % (sum(f == 0 for f in zero), len(zero)))
    return zero and not any(zero) and len(res) > 40 and half > 0''')
open('verify.py','w').write(v)
E
(time python3 -I verify.py 1 2 5) > ../runs/v_a.log 2>&1 & (time python3 -I verify.py 3) > ../runs/v_b.log 2>&1 & (time python3 -I verify.py 4 -j9) > ../runs/v_c.log 2>&1 & (time python3 -I verify.py) > ../runs/full.log 2>&1 & 
sleep 30; tail -n 9 ../runs/v_c.log; grep -h CLAIM ../runs/v_[ab].log | cut -c1-90

description:
Fix wording, add semipositive consistency test, run checks in parallel

timeout:
120000
````

### TOOL RESULT  2027-01-01T08:53:43

````
8168:### 17. Stable Smoothings
8172:#### 17.1. Main results about stable smoothings
8200:###### Theorem 17.5 .
8216:#### 17.2. Preliminaries
8253:###### Theorem 17.9 .
8292:#### 17.3. Pre-smoothed relatively smooth Kuranishi spaces
8429:We construct $\mu_{pq}$ and the post-smoothing inductively. For the base case when $V_{pq}$ has no boundary strata,
8436:Now we can construct the stable smoothing on $V_{pq}$. Choose $\mu_{pq}^{\prime}$ sufficiently large such that the 
8439:#### 17.4. Normally complex AMS lifts
8443:###### Theorem 17.16 .
8502:#### 17.5. Coherent orientations
8560:Stabilization and lift to ${}_{\lfloor}\underline{\smash{\bf SKur}}_{\rm rig}^{\rm NC}$ (Theorem 16.1 and Theorem 1
12215:Theorem 17.9 .
3697:###### Theorem N .
10265:###### Lemma 24.5 .
[1]   Done                    ( time python3 -I verify.py 1 2 5 ) > ../runs/v_a.log 2>&1
[2]   Done                    ( time python3 -I verify.py 3 ) > ../runs/v_b.log 2>&1
[3]-  Done                    ( time python3 -I verify.py 4 -j9 ) > ../runs/v_c.log 2>&1
   104 cases, fixed part not integral in 2, difference not integral in 0, nonzero in 67
   negative control, node smoothing line left out of N_-: difference not integral in 42
   c1(B) = 0 (then the integer count is known to equal the rational one): fixed part zero in 5 of 5 cases
CLAIM 4: PASS  rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof.
SELECTED CLAIMS PASS

real	0m18.104s
user	2m31.908s
sys	0m0.071s
CLAIM 1: PASS  degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the 
CLAIM 2: PASS  count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula 
CLAIM 5: PASS  the value -1 against 0 violates the identity mod p for every prime p < 1000
SELECTED CLAIMS PASS
CLAIM 3: PASS  fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 
SELECTED CLAIMS PASS
````

### TOOL CALL Bash  2027-01-01T08:54:13

````
command:
cd /WORK/out; python3 - <<'E'
v=open('verify.py').read()
a='c1(B) = 0 (then the integer count is known to equal the rational one): fixed part zero'
assert v.count(a)==1
v=v.replace(a,'c1(B) = 0 (no holomorphic curve has negative Chern number): fixed part zero')
open('verify.py','w').write(v)
E
python3 -I verify.py -j9 > check_output.txt 2>&1 & 
cat > README.md <<'E'
# The product formula for quantum Steenrod powers fails beyond the monotone case

**Answer: no, for every prime p.** Let $X_1=\mathbb P(\mathcal O\oplus\mathcal O(-1)^{\oplus(p+3)})$ over $\mathbb{CP}^p$ and $X_2=\mathbb{CP}^p$, with toric Kähler forms of rationally independent periods. Let $h$ and $g$ be the hyperplane classes of the two projective spaces. Then
$$\kappa(QSt_p(a_1)\otimes QSt_p(a_2))=(-1)^{|a_1||a_2|p(p-1)/2}QSt_p(\kappa(a_1\otimes a_2))$$
is false for $a_1=h$, $a_2=g$. Here $QSt_p$ is the operation of Bai and Xu (arXiv:2606.15847, Theorem H).

Let $B$ be a line in the zero section of $X_1$ (so $c_1(B)=-2$) and $L$ a line in $X_2$. In the coefficient of $q^{2B+L}$ the left side is zero in all orders of $t$ and $\theta$. On the right side the part at $t=\theta=0$, paired with $h^p\times g^p$, is $-1$.

The smallest case is $p=2$, where $X_1$ is a $\mathbb{CP}^5$-bundle over $\mathbb{CP}^2$ and $X_2=\mathbb{CP}^2$.

## Reason

The operation counts only curves without symmetry, by FOP transverse perturbations. Curves with $\mathbb Z/2$ symmetry carry a part of the rational count. The integer count is the rational count minus this part. For the product manifold the rational count is 0 and the part with symmetry is $\tfrac12+\tfrac12=1$.

## Claims

1. The coefficient of $q^{2B+L}$ on the product side is zero. Proved (proof.md, Lemma 1). The program checks the degree arithmetic for $2\le p<200$.
2. Count formula: for a normally complex derived orbifold with isotropy of order at most two and $\rho\ge0$, the isotropy-free count equals the rational Euler number minus $\int_F c_\rho(E_--N_-)$ over the $\mathbb Z/2$ locus $F$. Proved (Lemma 2). The program tests it on $\mathbb{CP}^2/(z\mapsto-z)$ in 40 cases by exact solution counts.
3. The count in class $2B+L$ with inputs $h\times g$ ($p$ times) and output constraint $h^p\times g^p$ is $0-(\tfrac12+\tfrac12)=-1$ for every $p\ge2$. Proved (Lemmas 3 to 11). The program recomputes the fixed locus terms by torus localization for $p=2,3,5$ and the rational number 0 for $p=2$.
4. Test, not a proof: rational number minus fixed locus terms is an integer in all 104 tested cases for other bundles.
5. So the identity fails mod $p$ for every prime $p$. Proved (Section 6).

## How to reproduce

`python3 -I verify.py` from this folder. It needs sympy, takes about 3 minutes on one core, and exits with code 0 only if all claims pass. `python3 -I verify.py -j8` uses 8 processes for claim 4. Claim numbers can be given as arguments. The output is in `check_output.txt`. Negative controls are in claims 2 and 4.

## Hypotheses and what stays open

- The result is about the operation as defined by Bai and Xu. Their construction and its independence of choices are used as stated in their papers. The complex structure is the integrable toric one.
- $X_1$ is not semipositive. Whether the identity holds when the factors and the product are semipositive but not monotone is not decided here.
- A corrected product formula is not given.

## Closest earlier results

- Bai, Shelukhin, Wilkins, Xu, arXiv:2607.25960, Theorem 1.11: the identity holds when $X_1$, $X_2$ and $X_1\times X_2$ are monotone. Remark 1.12 leaves the general case open: "We expect that proving Theorem 1.11 in general is a subtle problem." New here: the general identity is false.
- Bai, Xu, arXiv:2201.02688, Remark 1.9: other axioms (symmetry in the marks, forgetting marks, splitting) may fail for FOP counts. The product property is not mentioned there.
- Hirschi, Swaminathan, arXiv:2212.11797, Theorem 1.3: rational Gromov-Witten invariants satisfy a product formula on all closed symplectic manifolds. So the failure is special to the integer count.

Files: `proof.md` (full proof), `verify.py`, `check_output.txt`, `sources.md`, `log.md`, `summary.json`.
E
cat > sources.md <<'E'
# Sources opened

- Bai, Shelukhin, Wilkins, Xu, https://arxiv.org/abs/2607.25960 : Theorem 1.11 (identity in the monotone case) and Remark 1.12 (general case left open).
- Bai, Xu, Integral Hamiltonian Floer theory, https://arxiv.org/abs/2606.15847 : Theorem H, Sections 3.3, 4.2, 7.1 to 7.2, 8, 15.2 to 15.3, 16.1 to 16.2, 17.1 to 17.4, 23.1 to 23.2, 24 (definition of the operation, global chart, normal complex structure, Morse model).
- Bai, Xu, A new transversality condition on orbifolds, https://arxiv.org/abs/2201.02688 : Theorems 1.1, 1.5, 1.7, Remarks 1.6 and 1.9, Sections 2.4, 2.5, 3.2, 4, 5.2, 6 (definition and properties of FOP transverse sections).
- Hirschi, Swaminathan, https://arxiv.org/abs/2212.11797 : Theorem 1.3 (product formula for rational Gromov-Witten invariants).
- FOP invariants, symplectic rational connectedness and the order of the fundamental group, https://arxiv.org/abs/2612.31777 : abstract, introduction and Theorem A.2 (FOP counts equal Ruan-Tian counts for semipositive manifolds).
- Fulton, Pandharipande, https://arxiv.org/abs/alg-geom/9608011 : Theorem 2 and Section 5 (moduli of stable maps to convex varieties are orbifolds).
- Zinger, Pseudocycles and integral homology, https://arxiv.org/abs/math/0605535 : Theorem 1.1.
- Survey of equivariant operations, https://arxiv.org/abs/2409.01743 : headings and lines on products only.
E
wait; cat check_output.txt | cut -c1-170; python3 -I /TOOLS/list_issues.py PC-2988 | head -5; python3 -I /TOOLS/read_paper.py 2212.11797 | sed -n '2,4p'; grep -n -m3 -i 'hirschi' ..//PAPERS/2212.11797.txt | cut -c1-200; sed -n 90,96p ..//PAPERS/2212.11797.txt | cut -c1-600; python3 -V; date -u; tail -4 ../runs/full.log

description:
Write README and sources, save checker output, recheck issues

timeout:
200000
````

### TOOL CALL WebSearch  2027-01-01T08:54:14

````
query:
"quantum Steenrod" product of symplectic manifolds Künneth fails OR counterexample github OR zenodo OR thesis FOP integer curve counts 2026

mode:
standard
````

### TOOL RESULT  2027-01-01T08:54:50

````
[1]+  Done                    python3 -I verify.py -j9 > check_output.txt 2>&1
CLAIM 1: PASS  degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the product side. The general case is in proof.md.
   40 pairs tested, 0 mismatches. Negative control without the factor 1/2: 33 mismatches
CLAIM 2: PASS  count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula itself is proved in proof.md.
   p=2 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L f
   p=3 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L f
   p=5 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L f
   p=2 rational Gromov-Witten number of X in class 2B+L by direct localization: 0, so the count is -1
CLAIM 3: PASS  fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md.
   104 cases, fixed part not integral in 2, difference not integral in 0, nonzero in 67
   negative control, node smoothing line left out of N_-: difference not integral in 42
   c1(B) = 0 (no holomorphic curve has negative Chern number): fixed part zero in 5 of 5 cases
CLAIM 4: PASS  rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof.
CLAIM 5: PASS  the value -1 against 0 violates the identity mod p for every prime p < 1000. Trivial for all p.
ALL CLAIMS PASS
0 issue(s) name PC-2988
# Global Kuranishi charts and a product formula in symplectic Gromov-Witten theory

arXiv:2212.11797 (fetched 2027-01-01)
13:Amanda Hirschi, Mohan Swaminathan
120:A.H. thanks her advisor Ailsa Keating for helpful discussions, her encouragement and feedback. She is grateful to Soham Chanda, Andrin Hirschi, Noah Porcelli and Luya Wang for interesting conversa
2873:A. Hirschi, Properties of Gromov-Witten invariants defined via global Kuranishi charts , arXiv:2312.03625 (2023).
Let $(X_{i},\omega_{i})$ for $i=0,1$ be closed symplectic manifolds and set $(X,\omega)=(X_{0},\omega_{0})\times(X_{1},\omega_{1})$. Let $A_{i}\in H_{2}(X_{i};\mathbb{Z})$ and $g,n\geq 0$ be such that $2g-2+n>0$ and $(g,n)$ is neither $(1,1)$ nor $(2,0)$. Then, for any $\alpha_{i}\in H^{*}(X_{i}^{n};\mathbb{Q})$, we have

$\displaystyle\sum\limits_{({\text{pr}_{i}})_{*}A=A_{i}}{\text{GW}^{(X,\omega)}_{g,n,A}}(\alpha_{0}\times\alpha_{1})=\text{GW}^{(X_{0},\omega_{0})}_{g,n,A_{0}}(\alpha_{0})\smile\text{GW}^{(X_{1},\omega_{1})}_{g,n,A_{1}}(\alpha_{1}),$

where the sum on the left side ranges over all $A\in H_{2}(X,\mathbb{Z})$ which map to $A_{i}$ under the natural projection $\text{pr}_{i}:X_{0}\times X_{1}\to X_{i}$ for $i=0,1$.

As a consequence of this product formula, we deduce a Künneth formula for quantum cohomology.
Python 3.12.9
Fri Jan  1 08:54:50 UTC 2027
   p=3 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L far': '1/2'}  sum=1
   p=5 fixed locus terms: {'no mark, L near': '0', 'no mark, L far': '0', 'input far, L near': '0', 'input far, L far': '0', 'output far, L near': '1/2', 'output far, L far': '1/2'}  sum=1
   p=2 rational Gromov-Witten number of X in class 2B+L by direct localization: 0, so the count is -1
CLAIM 3: PASS  fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md.
````

### TOOL RESULT  2027-01-01T08:54:56

````
Web search results for query: ""quantum Steenrod" product of symplectic manifolds Künneth fails OR counterexample github OR zenodo OR thesis FOP integer curve counts 2026"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2111.09157"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2111.09157"},{"title":"Quantum Steenrod powers and Hamiltonian maps","url":"https://arxiv.org/pdf/2607.25960"},{"title":"Quantum Steenrod operations of symplectic resolutions","url":"https://arxiv.org/pdf/2312.02100"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.05242v2"},{"title":"Covariant constancy of quantum Steenrod operations","url":"https://arxiv.org/pdf/2102.06432"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/1810.02738"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10348436"},{"title":"A construction of the quantum Steenrod squares and their algebraic   relations","url":"https://arxiv.org/pdf/1805.02438"},{"title":"Integral Hamiltonian Floer theory: Foundations","url":"https://arxiv.org/pdf/2606.15847"}]

I ran one search. It did not turn up a counterexample to a Künneth formula for quantum Steenrod operations, and no GitHub, Zenodo, or thesis results appeared.

- **Künneth property:** The most relevant hit is arXiv 2607.25960, "Quantum Steenrod powers and Hamiltonian maps." It says its proof of a Künneth property for quantum Steenrod operations is for monotone targets, so the result is not general. I did not find a source showing that the property fails.
- **Integer counts via FOP perturbations:** arXiv 2606.15847, "Integral Hamiltonian Floer theory: Foundations," says FOP transverse perturbations allow integer counts of pseudoholomorphic curves, and that this gives a definition of quantum Steenrod operations on all compact symplectic manifolds.
- **Background and related work:**
  - Rezchikov (arXiv 2111.09157) shows that for semipositive "Steenrod uniruled" manifolds, the rational quantum product is deformed.
  - Seidel and Wilkins (covariant constancy, per the NSF PAR record) relate quantum Steenrod operations to the quantum connection, which helps compute low-degree contributions.
  - Chen (arXiv 2405.05242) interprets the operations through Hochschild invariants of the Fukaya category for monotone manifolds.
  - Wilkins (arXiv 1810.02738) relates the quantum Steenrod square to the equivariant pair-of-pants product.

The search did not cover the "counterexample" angle directly, so a follow-up search on the Künneth property for non-monotone products would be the next step if needed.


````

## ASSISTANT  2027-01-01T08:55:06

The work is complete mathematically. Last steps: fix one small gap in Section 4, record the self-check, and write `summary.json` and the log.

### TOOL CALL Bash  2027-01-01T08:55:27

````
command:
cd /WORK; python3 - <<'E'
import json
s=open('out/proof.md').read()
a="By Lemma 4 we may shrink $U$ so that all isotropy groups have order at most two."
assert s.count(a)==1
s=s.replace(a,a+" We also shrink $U$ so that every component of the locus with isotropy $\\mathbb Z/2$ meets $M$. The orbifold $U$ is effective, since by Lemmas 6(3) and 9 below that locus has positive codimension.")
open('out/proof.md','w').write(s)
open('notes.md','a').write('''
# Self-check before finishing
- Direction of bounds, stored decimals: none, all arithmetic is exact (Fractions, integers). Printed numbers are exact.
- PASS lines say what is tested: arithmetic, tests, p = 2,3,5. The theorem for all p is called proved in proof.md.
- Ends of range: p = 2 checked separately (h^{2p-1} = h^3 = 0 on CP^2, M_{0,3} a point, sign for p = 2 is +1). rho = 0,1,2 all >= 0 (Lemma 2 needs it).
- Model: marks may lie on bubbles ("ordinary Gromov compactification at markings"), B_d = maps from Sigma with fixed cross ratio. Same space as M_sigma. Count is at t = theta = 0 with constant S^infinity trajectory.
- Claim type: negative result, whole question ("a counterexample for some non-monotone pair answers it").
- Closest earlier: 2607.25960 Thm 1.11 / Rem 1.12, 2201.02688 Rem 1.9, 2212.11797 Thm 1.3. Named in README and summary.json.
- Semipositive case stays open. c1(B)=0 cases give fixed part 0, consistent.
- Issues on PC-2988: 0 at start and at the end. Web searches: nothing.
''')
r={
[setup field],"claim":"negative result",
"title":"No: for every prime p the product formula fails on P(O+O(-1)^(p+3)) x CP^p (count -1 against 0)",
"open_part":"The whole question: whether the product identity for the Bai-Xu quantum Steenrod power holds for arbitrary closed symplectic factors. An explicit non-monotone pair shows for every prime p that it does not.",
"builds_on":"None",
"result":"The identity is false in general, for every prime p. Take $X_1=P(O+O(-1)^{p+3})$ over $CP^p$ and $X_2=CP^p$ with toric Kaehler forms of rationally independent periods, and $a_1=h$, $a_2=g$ the hyperplane classes. Let $B$ be a line in the zero section of $X_1$, with $c_1(B)=-2$, and $L$ a line in $X_2$. The coefficient of $q^{2B+L}$ on the product side is zero in all orders of $t$ and $\\theta$, by degree. The coefficient of $q^{2B+L}$ at $t=\\theta=0$ in $QSt_p(h\\times g)$ pairs with $h^p\\times g^p$ to $-1$, which is nonzero mod p. This number is the rational count 0 minus the contribution 1/2 + 1/2 of the curves with Z/2 symmetry, which the integer count leaves out. The proof covers all p and uses the construction of Bai and Xu as published. So the identity known for monotone factors and product does not extend to all closed symplectic manifolds.",
"checker_note":"Exact arithmetic only. The program tests the count formula on an explicit orbifold by exact solution counts, recomputes the fixed locus terms by torus localization for p = 2, 3, 5 and the rational number for p = 2, and checks integrality in 104 other cases, with negative controls. The statement for all p is proved in proof.md.",
"sources":[
"Bai, Shelukhin, Wilkins, Xu, arXiv:2607.25960, https://arxiv.org/abs/2607.25960, Theorem 1.11 (monotone case) and Remark 1.12 (general case left open)",
"Bai, Xu, arXiv:2606.15847, https://arxiv.org/abs/2606.15847, Theorem H and Sections 15 to 17, 23, 24 (definition of the operation, chart, normal complex structure)",
"Bai, Xu, arXiv:2201.02688, https://arxiv.org/abs/2201.02688, Theorems 1.1, 1.5, 1.7, Remarks 1.6, 1.9 and Sections 2 to 6 (FOP transverse sections)",
"Hirschi, Swaminathan, arXiv:2212.11797, https://arxiv.org/abs/2212.11797, Theorem 1.3 (product formula for rational Gromov-Witten invariants)",
"FOP invariants, symplectic rational connectedness and the order of the fundamental group, arXiv:2612.31777, https://arxiv.org/abs/2612.31777, Theorem A.2 (semipositive comparison, context)",
"Fulton, Pandharipande, arXiv:alg-geom/9608011, https://arxiv.org/abs/alg-geom/9608011, Theorem 2 and Section 5 (moduli of stable maps to convex varieties)",
"Zinger, arXiv:math/0605535, https://arxiv.org/abs/math/0605535, Theorem 1.1 (pseudocycles and integral homology)",
"Survey, arXiv:2409.01743, https://arxiv.org/abs/2409.01743, headings and lines on products only"],
"software":"Python 3.12.9, sympy 1.14.0",
"notes":[
"Method: count formula for Z/2 isotropy (integer count = rational count minus a fixed locus integral), applied to the global chart through its vertical linearisation, then intersection theory on the fixed locus",
"Hypotheses: the operation as defined by Bai and Xu, integrable toric complex structure, areas of the three generating classes rationally independent",
"Open: the identity when the factors and the product are semipositive but not monotone, and a corrected product formula",
"Closest earlier result: arXiv:2607.25960, Theorem 1.11, proves the identity when both factors and the product are monotone. New: it is false in general, already for the non-equivariant part",
"Related: arXiv:2201.02688, Remark 1.9, says that other axioms may fail for these integer counts and does not mention products. Rational invariants do satisfy a product formula (arXiv:2212.11797, Theorem 1.3)"],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open('out/summary.json','w'),indent=1)
E
cat >> out/log.md <<E
- 2027-01-01 08:44 Read the definitions of the operation, the chart and FOP transversality. Replaced the comparison of charts by three topological statements that follow from the vertical linearisation.
- 2027-01-01 08:47 New localization program and exact test of the count formula. First run stopped at a wrong solution count (shared coordinates) and at a coincidence of torus weights. Both fixed.
- 2027-01-01 08:52 Full proof written for all p. Added the test with c1(B) = 0, where the fixed part must vanish.
- $(date -u +'%Y-%m-%d %H:%M') All claims pass. Public issue search and three web searches repeated, nothing on this question found. Deliverables finished.
E
rm -rf out/__pycache__; rmdir out/src out/runs 2>/dev/null
grep -n ';' out/README.md out/proof.md out/sources.md out/log.md out/summary.json | head; grep -n -i 'notes_plan\.md\|brief\|notes_literature\.md\|notes\.md\|list_issues\.py\|[setup file]' out/*.md out/summary.json out/verify.py | head; head -12 out/log.md | cut -c1-160; wc -c out/*; sleep 45; tail -5 runs/full.log; cmp <(grep -v '^$\|^real\|^user\|^sys' runs/full.log | sed 's/then the integer count is known to equal the rational one/no holomorphic curve has negative Chern number/') out/check_output.txt && echo same

description:
Write result, log, and final consistency checks

timeout:
120000
````

### TOOL RESULT  2027-01-01T08:56:12

````
# Log (UTC)
- 2027-01-01 08:27 Read the problem entry. Public issue search shows no earlier work on it.
- 2027-01-01 08:33 Localization probe of the isotropy correction terms. The product identity fails at t = theta = 0 in many toric examples.
- 2027-01-01 08:33 Independent degree 2 localization. Corrected counts are integers in all tested cases.
- 2027-01-01 08:34 Family for p = 2, 3, 5 gives correction 1, so the count is -1 against 0 on the product side.
- 2027-01-01 08:35 Wrote the plan. Open step: compare the global chart with the algebraic obstruction bundle.
- 2027-01-01 08:44 Read the definitions of the operation, the chart and FOP transversality. Replaced the comparison of charts by three topological statements th
- 2027-01-01 08:47 New localization program and exact test of the count formula. First run stopped at a wrong solution count (shared coordinates) and at a coinc
- 2027-01-01 08:52 Full proof written for all p. Added the test with c1(B) = 0, where the fixed part must vanish.
- 2027-01-01 08:55 All claims pass. Public issue search and three web searches repeated, nothing on this question found. Deliverables finished.
 3818 out/README.md
 1653 out/check_output.txt
 1229 out/log.md
40733 out/proof.md
 3837 out/summary.json
 1377 out/sources.md
19568 out/verify.py
72215 total
ALL CLAIMS PASS

real	2m50.096s
user	2m49.938s
sys	0m0.080s
same
````

### TOOL CALL Bash  2027-01-01T08:56:19

````
command:
cd /WORK/out; tail -n 2 sources.md README.md proof.md log.md | cut -c1-260; grep -c '' sources.md README.md proof.md log.md; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),r['title'],len(r['sources']))"; (time python3 -I verify.py 1 2 5 >/dev/null; echo exit $?) 2>&1 | grep exit; ls

description:
Confirm the deliverable files are complete
````

### TOOL RESULT  2027-01-01T08:56:19

````
==> sources.md <==
- Zinger, Pseudocycles and integral homology, https://arxiv.org/abs/math/0605535 : Theorem 1.1.
- Survey of equivariant operations, https://arxiv.org/abs/2409.01743 : headings and lines on products only.

==> README.md <==

Files: `proof.md` (full proof), `verify.py`, `check_output.txt`, `sources.md`, `log.md`, `summary.json`.

==> proof.md <==

**Checks.** The program `verify.py` tests the formula of Lemma 2 on an explicit orbifold by exact solution counts. It recomputes the terms of Lemma 11 by torus localization for $p=2,3,5$ and the number of Lemma 5 for $p=2$. It also checks that the right side i

==> log.md <==
- 2027-01-01 08:52 Full proof written for all p. Added the test with c1(B) = 0, where the fixed part must vanish.
- 2027-01-01 08:55 All claims pass. Public issue search and three web searches repeated, nothing on this question found. Deliverables finished.
sources.md:10
README.md:39
proof.md:227
log.md:10
[setup value] negative result 95 No: for every prime p the product formula fails on P(O+O(-1)^(p+3)) x CP^p (count -1 against 0) 8
exit 0
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2027-01-01T08:56:21

Done.

## USER  2027-01-01T09:08:04

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T09:08:12

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; sed -n '1,200p' notes_review.md; python3 -I /TOOLS/list_issues.py PC-2988 | head

description:
Read the review and recheck public issues
````

### TOOL RESULT  2027-01-01T09:08:13

````
Fri Jan  1 09:08:12 UTC 2027
.:
total 200
drwxrwxr-x    7 user user  4096 Jan  1 09:08 .
drwxrwxr-x 2012 user user 69632 Jan  1 09:08 ..
drwxrwxr-x    2 user user  4096 Jan  1 08:33 __pycache__
-rw-rw-r--    1 user user  6213 Jan  1 08:35 notes_statement.md
-rw-rw-r--    1 user user  2378 Jan  1 08:33 check_int.py
-rw-rw-r--    1 user user 14455 Jan  1 08:37 code_search.md
drwxrwxr-x    2 user user  4096 Jan  1 08:27 dl
-rw-rw-r--    1 user user  1096 Jan  1 08:34 family.py
drwxrwxr-x    2 user user  4096 Jan  1 08:27 input
-rw-rw-r--    1 user user  2004 Jan  1 08:55 notes.md
drwxrwxr-x    2 user user  4096 Jan  1 08:55 out
-rw-rw-r--    1 user user  4733 Jan  1 08:35 notes_plan.md
-rw-rw-r--    1 user user  5839 Jan  1 08:42 notes_literature.md
-rw-rw-r--    1 user user  7389 Jan  1 08:31 probe.py
-rw-rw-r--    1 user user 10301 Jan  1 09:08 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 08:53 runs
-rw-rw-r--    1 user user     0 Jan  1 09:08 setup_record.json.lock

out:
total 88
drwxrwxr-x 2 user user  4096 Jan  1 08:55 .
drwxrwxr-x 7 user user  4096 Jan  1 09:08 ..
-rw-rw-r-- 1 user user  3818 Jan  1 08:54 README.md
-rw-rw-r-- 1 user user  1653 Jan  1 08:54 check_output.txt
-rw-rw-r-- 1 user user  1229 Jan  1 08:55 log.md
-rw-rw-r-- 1 user user 40733 Jan  1 08:55 proof.md
-rw-rw-r-- 1 user user  3837 Jan  1 08:55 summary.json
-rw-rw-r-- 1 user user  1377 Jan  1 08:54 sources.md
-rw-rw-r-- 1 user user 19568 Jan  1 08:54 verify.py
   63  1817 10301 notes_review.md
[setup line removed]
Closest earlier result: Bai, Shelukhin, Wilkins, Xu, arXiv:2607.25960, Theorem 1.11 (identity proved when X1, X2 and X1 x X2 are monotone). Remark 1.12 leaves the general case open ("We expect that proving Theorem 1.11 in general is a subtle problem."). No public counterexample found.
[setup line removed]

# Review report, PC-2988 (2027-01-01, 08:56 to 09:08 UTC)

## Does it settle the whole question?

Question (input/problem.json), part by part.

1. "for arbitrary closed X1 and X2, with no monotonicity assumption on the factors or on the product": settled, negatively. X1 = P(O + O(-1)^(p+3)) over CP^p, X2 = CP^p. X1 is not semipositive (c1(B) = -2). Theorem 1 of proof.md.
2. "every prime p": settled. One explicit pair for each prime p. The example depends on p, which the question allows.
3. "all homogeneous a_i": settled. The identity fails for a1 = h, a2 = g (degree 2 each, sign +1).
4. "does kappa(QSt x QSt) = sign * QSt(kappa) hold": No. Left side has zero q^(2B+L) coefficient in all orders of t and theta (Lemma 1). Right side has q^(2B+L) t^0 theta^0 coefficient c with int c (h^p x g^p) = -1 (Lemmas 2 to 11).
5. "A proof, or a counterexample for some non-monotone pair, answers it": a counterexample is given.

Nothing is narrowed. Same operation (Bai-Xu, arXiv:2606.15847, Theorem H), same Novikov coefficients (Pi = pi_2 here because the three periods are rationally independent), same kappa. The claim type "negative result / counterexample" is right and counts as a full answer.

## What I checked and how

Statement. Matches the problem. Degree check: |c| = 4p - 2 c1(2B+L) = 2p+6, and h^p x g^p has the complementary degree 4p in real dimension 6p+6.

Sources ope
[... 8386 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:08:53

````
command:
cd /WORK; (cd out && OMP_NUM_THREADS=1 python3 -I verify.py -j9 > ../runs/rev_base.log 2>&1 &) ; grep -n '^#\|^\*\*Lemma' out/proof.md | cut -c1-150; echo; sed -n '20,70p' out/proof.md

description:
Start a baseline checker run and read the start of the proof
````

### TOOL RESULT  2027-01-01T09:08:53

````
1:# The product formula for quantum Steenrod powers fails outside the monotone case
3:## 0. Result
27:## 1. The product side
29:**Lemma 1.** Statement 1 of Theorem 1 holds.
33:## 2. A count formula when all isotropy has order at most two
39:**Lemma 2.** Assume $\rho\ge 0$ on each component of $F$. Let $\mathcal W$ be a finite set of admissible constraints. There is a smooth section $S$
69:## 3. The curves
73:**Lemma 3.**
87:**Lemma 4.** Each $f\in M$ has automorphism group of order at most two. If $f$ has an automorphism $\gamma\ne1$, then $C=A\cup\hat R\cup C_1$ as fo
101:**Lemma 5.** $\int_M e(Ob)\cup\prod_{i=1}^p ev_i^*(h\times g)\cup ev_\infty^*(h^p\times g^p)=0$.
105:## 4. What the chart of Bai and Xu gives
118:**Lemma 6.** Suppose $Ob_+=0$ along $F_M$. Then the following holds.
145:**Lemma 7.** Suppose $Ob_+=0$ along $F_M$ and $\mathrm{rk}Ob_-\ge\mathrm{rk}N_-^M$ on each component. Let
161:## 5. The fixed locus
167:**Lemma 8.** Let $I=\{\infty\}$.
174:**Lemma 9.**
194:**Lemma 10.** $\int_{M_\sigma(P',L)}\psi_\infty\cup\prod_{i=1}^pev_i^*g\cup ev_\infty^*g^p=1$.
198:**Lemma 11.** $\int_{F_M}c_\rho(Ob_--N^M_-)\cup\alpha=\tfrac12+\tfrac12=1$.
211:## 6. End of the proof
219:## 7. Comments


The failure is already present at $t=\theta=0$, in the non-equivariant count of spheres with $p$ inputs at fixed positions. The rational count in the same class is $0$ and obeys the product formula. The value $-1$ comes from curves with $\mathbb Z/2$ symmetry, which the integer count treats in a different way.

**Conventions.** Dimensions of complex objects are complex dimensions unless "real" is said. Orbifold integrals $\int$ are rational and give a point with isotropy group $\Gamma$ the weight $1/|\Gamma|$. For a representation $V$ of a group $\{1,\gamma\}$ of order two, $V_+$ and $V_-$ are the even part ($\gamma=1$) and the odd part ($\gamma=-1$). NC means normally complex.

**What is used from Bai and Xu.** Section 4 lists it. The argument uses the definition of FOP transverse sections (arXiv:2201.02688, Definitions 4.1, 4.7 and 4.11) and the construction of the operation (arXiv:2606.15847, Sections 15 to 17, 23.1 and 24).

## 1. The product side

**Lemma 1.** Statement 1 of Theorem 1 holds.

*Proof.* We have $\pi_2(X)=\pi_2(X_1)\oplus\pi_2(X_2)$ and $\omega$ is injective on $\pi_2(X)$. So $q^{2B+L}$ in the product can only come from $q^{2B}$ in the first factor and $q^{L}$ in the second. The operation multiplies the degree by $p$, and $q^{L}$ has degree $2c_1(L)=2(p+1)$. So the coefficient of $q^L$ in $QSt_p^{X_2}(g)$ has total degree $2p-2(p+1)=-2$ in $H^*(P',\mathbb F_p)[[t]]\langle\theta\rangle$, where $t$ and $\theta$ have positive degree. This group is zero in negative degrees. $\square$

## 2. A count formula when all isotropy has order at most two

Let $(U,E,S_0)$ be a compact derived orbifold. So $U$ is a smooth effective orbifold without boundary, $E\to U$ is a vector bundle, and $S_0$ is a continuous section with compact zero set. Assume that $TU-E$ is oriented and that $U$ and $E$ are normally complex. Assume that all isotropy groups have order at most two. Let $F\subset U$ be the locus with isotropy $\mathbb Z/2$. It is a closed suborbifold. Its underlying space $|F|$ is a manifold. Along $F$ split $TU|_F=TF\oplus N_-$ and $E|_F=E_+\oplus E_-$. The bundles $N_-$ and $E_-$ are complex, by the NC structure, and $\mathbb Z/2$ acts on them by $-1$. On a component of $F$ put $\rho=\mathrm{rk}_{\mathbb C}E_--\mathrm{rk}_{\mathbb C}N_-$. Since $S_0$ is invariant, $S_{0}|_F$ is a section $S_{0+}$ of $E_+$.

Let $V$ be a closed oriented manifold of even dimension and $ev:U\to V$ a smooth submersion. Let the real virtual dimension $\dim U-\mathrm{rk}E$ be $2v$. An *admissible constraint* is an oriented submanifold $W\subset V$ of real codimension $2v$ with $\overline W\setminus W$ contained in a finite union of submanifolds $W'$ of $V$ of codimension at least $2v+2$. Closed submanifolds of codimension $2v$ are admissible. Chern cl
[... 7495 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:08:54

````
command:
cd /WORK; L=$(grep -n '^## 4' out/proof.md | cut -d: -f1); E=$(grep -n '^## 5' out/proof.md | cut -d: -f1); sed -n "${L},${E}p" out/proof.md

description:
Read Section 4 of the proof
````

### TOOL RESULT  2027-01-01T09:08:54

````
## 4. What the chart of Bai and Xu gives

We recall the chart for $M$ from arXiv:2606.15847, Section 24.3. The choices are free, by Theorem 24.2(2) and Proposition 24.4 there. We take the integrable $J$, which is compatible with $\omega$, and an integral Kähler form $\Omega$ on $X$ with a holomorphic line bundle $\Lambda$ of curvature $\Omega$. Let $d=\Omega(2B+L)$, $\mathcal G=PGL(d+1)$ and $G=PU(d+1)$.

- $B_d$ is the space of nondegenerate stable maps $\phi$ of degree $d$ to $\mathbb{CP}^d$ with $p+1$ marks and stabilised domain $\sigma$. It is a complex manifold with an action of $\mathcal G$.
- $V$ is the space of $(\phi,u,e)$ with $\phi\in B_d$, a smooth map $u:C_\phi\to X$ in class $2B+L$, $\phi=\phi_F$ for a frame $F$ of $H^0(C_\phi,u^*\Lambda)$, and $e\in W$ with $\bar\partial u+\nu(e)=0$. Here $W$ is a complex unitary representation of $G$ and $\nu$ is linear. The frame is determined by $(\phi,u)$ (Lemma 15.17 there). The thickening datum is transverse: $\nu$ and the linearisation $D_u$ at fixed domain are together surjective onto the $(0,1)$-forms (Definition 15.18, Proposition 15.19).
- $V\to B_d$ is relatively smooth. In local product charts of $V$ over $B_d$ the fibres are smooth, and all fibre derivatives are continuous.
- The obstruction bundle is $W\oplus Q$ with $Q=\mathfrak g_{\mathbb C}/\mathfrak g$. The section is $(e,\lambda)$, where $\lambda$ is induced by a $\mathcal G$-equivariant map $\Lambda_{\mathcal G}$ to $\mathcal G/G$.
- After stabilisation by a complex representation $V$ gets a smooth structure with $TV\cong TB_d\oplus T^{vt}V$ up to that representation (Section 17). After a further stabilisation by $\mathfrak g$ the obstruction bundle becomes $W\oplus\mathfrak g_{\mathbb C}$, and the tangent bundle of the quotient is identified with $TV$ (Section 17.4, proof of the theorem on NC lifts). The section $S_0$ is only continuous in this smooth structure.
- The NC structure comes from the complex structure of $B_d$ and from a path of operators from $D_u$ to the complex linear operator $D_u^{\mathbb C}=(\nabla\,\cdot)^{0,1}$, where $\nabla$ is a $J$-linear connection on $TX$ (Section 16.2). The ends terms in that section do not occur here, since there are no Hamiltonian orbits. We take for $\nabla$ the Levi-Civita connection of the Kähler metric. It is $J$-linear.

Let $(U,E,S_0)$ be the derived orbifold obtained by dividing by $G$. Its zero set is $M$, with isotropy groups $\mathrm{Aut}(f)$. By Lemma 4 we may shrink $U$ so that all isotropy groups have order at most two. We also shrink $U$ so that every component of the locus with isotropy $\mathbb Z/2$ meets $M$. The orbifold $U$ is effective, since by Lemmas 6(3) and 9 below that locus has positive codimension. Evaluation at the marks is a smooth submersion $ev:U\to X^{p+1}$. Let $F\subset U$ be the locus with isotropy $\mathbb Z/2$ and $F_M=F\cap M$. Then $F_M$ is the fixed locus of Lemma 4. It is a closed suborbifold of $M$. Along it split $TM|_{F_M}=TF_M\oplus N_-^M$, where $N^M_-$ is the odd part, and $Ob=Ob_+\oplus Ob_-$.

**Lemma 6.** Suppose $Ob_+=0$ along $F_M$. Then the following holds.

1. $\int_U S_0^*\tau_E\cup ev^*\gamma=\int_M e(Ob)\cup ev^*\gamma$ for $\gamma\in H^{8p}(X^{p+1},\mathbb Q)$.
2. $\int_F S_{0+}^*\tau_{E_+}\cup\beta=\int_{F_M}\beta|_{F_M}$ for rational classes $\beta$ on $F$.
3. $[E_-]-[N_-]=[Ob_-]-[N_-^M]$ in the K-theory of complex orbifold bundles on $F_M$.

*Proof.* *The space $\mathcal P$.* Let $\mathcal P=\{e=0\}\subset V$. Its points are the pairs $(\phi,u)$ with $u$ holomorphic and $\phi=\phi_F$. By Lemma 3, $u$ takes values in $P\times P'$ and $H^1(C_\phi,u^*T(P\times P'))=0$. So holomorphic maps extend over all small deformations of the domain, and $\mathcal P$ is a complex manifold with a holomorphic submersion $\mathcal P\to B_d$. (The condition $u^*\Lambda\cong\phi^*\mathcal O(1)$ is a condition on degrees of components, since the genus is zero. It persists under small deformations.) The vertical tangent spac
[... 7972 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:08:55

````
command:
cd /WORK; cat out/README.md out/log.md out/sources.md; cat out/summary.json

description:
Read README, log, sources and result
````

### TOOL RESULT  2027-01-01T09:08:55

````
# The product formula for quantum Steenrod powers fails beyond the monotone case

**Answer: no, for every prime p.** Let $X_1=\mathbb P(\mathcal O\oplus\mathcal O(-1)^{\oplus(p+3)})$ over $\mathbb{CP}^p$ and $X_2=\mathbb{CP}^p$, with toric Kähler forms of rationally independent periods. Let $h$ and $g$ be the hyperplane classes of the two projective spaces. Then
$$\kappa(QSt_p(a_1)\otimes QSt_p(a_2))=(-1)^{|a_1||a_2|p(p-1)/2}QSt_p(\kappa(a_1\otimes a_2))$$
is false for $a_1=h$, $a_2=g$. Here $QSt_p$ is the operation of Bai and Xu (arXiv:2606.15847, Theorem H).

Let $B$ be a line in the zero section of $X_1$ (so $c_1(B)=-2$) and $L$ a line in $X_2$. In the coefficient of $q^{2B+L}$ the left side is zero in all orders of $t$ and $\theta$. On the right side the part at $t=\theta=0$, paired with $h^p\times g^p$, is $-1$.

The smallest case is $p=2$, where $X_1$ is a $\mathbb{CP}^5$-bundle over $\mathbb{CP}^2$ and $X_2=\mathbb{CP}^2$.

## Reason

The operation counts only curves without symmetry, by FOP transverse perturbations. Curves with $\mathbb Z/2$ symmetry carry a part of the rational count. The integer count is the rational count minus this part. For the product manifold the rational count is 0 and the part with symmetry is $\tfrac12+\tfrac12=1$.

## Claims

1. The coefficient of $q^{2B+L}$ on the product side is zero. Proved (proof.md, Lemma 1). The program checks the degree arithmetic for $2\le p<200$.
2. Count formula: for a normally complex derived orbifold with isotropy of order at most two and $\rho\ge0$, the isotropy-free count equals the rational Euler number minus $\int_F c_\rho(E_--N_-)$ over the $\mathbb Z/2$ locus $F$. Proved (Lemma 2). The program tests it on $\mathbb{CP}^2/(z\mapsto-z)$ in 40 cases by exact solution counts.
3. The count in class $2B+L$ with inputs $h\times g$ ($p$ times) and output constraint $h^p\times g^p$ is $0-(\tfrac12+\tfrac12)=-1$ for every $p\ge2$. Proved (Lemmas 3 to 11). The program recomputes the fixed locus terms by torus localization for $p=2,3,5$ and the rational number 0 for $p=2$.
4. Test, not a proof: rational number minus fixed locus terms is an integer in all 104 tested cases for other bundles.
5. So the identity fails mod $p$ for every prime $p$. Proved (Section 6).

## How to reproduce

`python3 -I verify.py` from this folder. It needs sympy, takes about 3 minutes on one core, and exits with code 0 only if all claims pass. `python3 -I verify.py -j8` uses 8 processes for claim 4. Claim numbers can be given as arguments. The output is in `check_output.txt`. Negative controls are in claims 2 and 4.

## Hypotheses and what stays open

- The result is about the operation as defined by Bai and Xu. Their construction and its independence of choices are used as stated in their papers. The complex structure is the integrable toric one.
- $X_1$ is not semipositive. Whether the identity holds when the factors and the product are semipositive but not monotone is not decided here.
- A corrected product formula is not given.

## Closest earlier results

- Bai, Shelukhin, Wilkins, Xu, arXiv:2607.25960, Theorem 1.11: the identity holds when $X_1$, $X_2$ and $X_1\times X_2$ are monotone. Remark 1.12 leaves the general case open: "We expect that proving Theorem 1.11 in general is a subtle problem." New here: the general identity is false.
- Bai, Xu, arXiv:2201.02688, Remark 1.9: other axioms (symmetry in the marks, forgetting marks, splitting) may fail for FOP counts. The product property is not mentioned there.
- Hirschi, Swaminathan, arXiv:2212.11797, Theorem 1.3: rational Gromov-Witten invariants satisfy a product formula on all closed symplectic manifolds. So the failure is special to the integer count.

Files: `proof.md` (full proof), `verify.py`, `check_output.txt`, `sources.md`, `log.md`, `summary.json`.
# Log (UTC)
- 2027-01-01 08:27 Read the problem entry. Public issue search shows no earlier work on it.
- 2027-01-01 08:33 Localization probe of the isotropy correction terms. The pro
[... 6260 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:08:56

````
command:
P="python3 -I /TOOLS/read_paper.py 2606.15847"; $P --grep "Proposition 16.6" | head -20; $P --grep "extension property" | head; $P --grep "Theorem N" | head -20; $P --grep "acts freely" | head; $P --lines 7440-7527 | cut -c1-900

description:
Read the source passages behind the fixes
````

### TOOL RESULT  2027-01-01T09:08:56

````
7495: ###### Proposition 16.6 .
 3638: (Extension Property) For any pair of closed subsets ${\mathcal{Y}}\subseteq{\mathcal{Y}}^{\prime}$ and open neighborhoods ${\mathcal{V}}\subseteq{\mathcal{U}}$ of ${\mathcal{Y}}$ and ${\mathcal{V}}^{\prime}\subseteq{\mathcal{U}}$ of ${\mathcal{Y}}^{\prime}$ , if ${\mathcal{S}}\in\Gamma^{\rm FOP}({\m
 5176: Inductively, suppose we have chosen FOP transverse perturbations ${\mathcal{S}}_{rs}^{\prime}$ satisfying our requirement for all pairs $r,s$ such that ${\mathcal{A}}_{H}(r)-{\mathcal{A}}_{H}(s)<{\mathcal{A}}_{H}(p)-{\mathcal{A}}_{H}(q)$. To continue the induction, we analyze the induced perturbatio
  788: Now we summarize the technical framework underlying our implementation of the virtual technique. Compared to the regularization component, the perturbation component is to simply apply a blackbox theorem (Theorem N ) which was already established in [ 13 ] . However, the delicate prerequisite for th
 3697: ###### Theorem N .
 3717: ###### Proof of Theorem N .
 3719: We construct the FOP perturbations inductively. In general, the Novikov conditions of Definition 7.2 , Definition 7.5 , and Definition 7.24 allow us to choose a beginning of the induction process. The freeness assumed in Theorem N allows us to achieve equivariant transversality.
 3776: As the $\mathbb{\Pi}$-action is free, one can translate ${\mathcal{S}}_{pq}^{\prime}$ to all pairs on the same $\mathbb{\Pi}$-orbit. Apply the same procedure for all $\mathbb{\Pi}$-orbits of pairs $p^{\prime},q^{\prime}$ with $|{\mathcal{A}}|(p^{\prime})-|{\mathcal{A}}|(q^{\prime})\in[c_{l-1},c_{l})
 3857: Using the free $\mathbb{\Pi}_{1}\times\cdots\times\mathbb{\Pi}_{m}$-action, one can translate this perturbation to all tuples on the same orbit. Apply the same procedure to all orbits of tuples within this energy window. Therefore the induction can be carried out. Hence the multimodule case of Theor
 3859: The homotopy case of Theorem N is almost identical to the case of multimodules, hence is omitted.
 4697: In this section we prove (most of) the main theorems using previously stated theorems on Kuranishi lifts of various flow categories, bimodules, homotopies and the theorem on FOP perturbations (Theorem N ). The proofs are mostly formal consequences of the existence of the regularizations and coherent
 4701: Suppose we are in Situation Flow(i) . Theorem O provides, depending on a choice, an AMS lift $\tilde{\mathbb{F}}$ enriched in ${}_{\lfloor}\underline{\smash{\bf dOrb}}^{{\rm NC}}_{\rm rig}$ together with a coherent orientation. As the Floer flow category is an unobstructed (Definition 7.1 ) and $\Pi
 4723: By the part of Theorem O about outercollaring width, one can reduce the comparison to the case that the outercollaring widths are equal. Then by Proposition 12.2 , there exists a lift of the outercollaring of the diagonal bimodule $\mathbb{\Delta}^{\mathbb{FF}}$ to ${}_{\lfloor}\underline{\smash{\bf
 4727: Using the part of Proposition 12.2 stating that two lifts of ${\mathbb{\Delta}}^{\mathbb{FF}}$ are homotopic and Theorem N , one can prove that the homotopy type of $\Psi_{(01)}$ is well-defined.
 4743: Let $CF_{*}(H_{j},J_{j},\Xi_{j})$ resp. $CF_{*}(H^{\prime},J^{\prime},\Xi^{\prime})$ be Floer chain complexes associated to the Floer flow categories ${\mathbb{F}}_{j}$ resp. ${\mathbb{F}}^{\prime}$, which depend on the choices $\Xi_{j}$ resp. $\Xi^{\prime}$, including the information of the chosen 
 4761: Consider the trivial homotopy $\mathbb{H}$ from ${\mathbb{X}}$ to itself. The set of integral actions remain compatible with respect to ${\mathbb{H}}$. Therefore, by part (2) of Theorem P , there exists a homotopy $\tilde{\mathbb{H}}$ from $\tilde{\mathbb{X}}_{0}$ to $\tilde{\mathbb{X}}_{1}$ as a li
 4800: Then by Theorem N , the existing FOP perturbations can be extended to an FOP perturbation $\mathring{\mathbb{H}}$ on $\tilde{\mathbb{H}}$. The conclusion then follows.
 4823: as multimodules over $(\tilde{\mathbb{F}}_{1},\ldo
[... 7709 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:09:08

````
command:
P="python3 -I /TOOLS/read_paper.py 2606.15847"; $P --lines 7339-7440 | grep -v ': *$' | cut -c1-1100; tail -8 /WORK/runs/rev_base.log

description:
Read Section 16.2 of the source before the proposition
````

### TOOL RESULT  2027-01-01T09:09:08

````
7339: #### 16.2. Abouzaid–Blumberg’s construction for a single moduli space
 7341: We first review the construction of [ 1 , Section 11] in the case of a single moduli space from the Floer flow category. Let ${\mathbb{F}}$ be the Floer flow category associated to the Hamiltonian $H$. Consider a pair of objects $p<q$ such that there is no intermediate object $r$ with $p<r<q$. Let $K_{pq}=(G_{pq},V_{pq},E_{pq},S_{pq})$ be an AMS global chart of $M_{pq}^{\mathbb{F}}$, viewed as an object of $\underline{\smash{\bf S^{\rm rel}Kur}}$. We can ignore $E_{pq}$ and $S_{pq}$ for the discussion but should remember the reletive structure $V_{pq}/B_{pq}$. We will also drop the outercollaring for a moment.
 7343: ##### 16.2.1. A complex-linear Cauchy–Riemann operator and an interpolation
 7345: We first specify a family of complex linear Cauchy–Riemann operator for points in $V_{pq}$. Fix an almost complex structure $J_{0}$ and a $J_{0}$-linear connection $\nabla^{TX}$ such that its holonomy along each 1-periodic orbit of $H_{t}$ is trivial. Choose $\tau>2$.
 7347: We first look at an individual smooth map $u:{\mathbb{R}}\times S^{1}\to X$ which converges exponentially to 1-periodic orbits of $H$. Define the space
 7349: $\widetilde{W}^{1,\tau}(u^{*}TX)\subseteq W^{1,\tau}_{\rm loc}(u^{*}TX)$
 7351: to be the space of sections which differ from $\nabla^{TX}$-parallel sections along the limiting periodic orbits by $W^{1,\tau}$-small terms near infinity. Then the $J_{0}$-linear connection $\nabla^{TX}$ induces a complex-linear Cauchy–Riemann operator
 7353: $D_{u}^{\mathbb{C}}:\widetilde{W}^{1,\tau}(u^{*}TX)\to L^{\tau}(\Lambda^{0,1}\otimes u^{*}TX).$
 7355: As $u$ converges exponentially to periodic orbits, it is easy to see that $D_{u}^{\mathbb{C}}$ is Fredholm.
 7357: The operator $D_{u}^{\mathbb{C}}$ and the linearization of the Floer equation can be connected by a particular 1-parameter family of Fredholm operators modulo certain finite-dimensional corrections. Choose a cut-off function
 7359: $\chi:{\rm Dom}(u)\cong{\mathbb{R}}\times S^{1}\to[0,1]$
 7361: which only depends on the ${\mathbb{R}}$-variable such that $\chi(s)=0$ for $s\ll 0$ and $\chi(s)=1$ for $s\gg 0$. For each object $p$, let $u_{p}:{\mathbb{R}}\times S^{1}\to X$ be the corresponding constant solution to the Floer equation (which does not depend on the capping). Then there is an associated linearized operator
 7363: $D_{u_{p}}(\xi)=\partial_{s}\xi+J_{t}\left(\nabla_{t}\xi-\nabla_{\xi}X_{H_{t}}(p)\right).$
 7365: Let
 7367: $\widetilde{W}^{1,\tau}({\mathbb{R}}\times S^{1},u_{p}^{*}TX)\subseteq W^{1,\tau}_{\rm loc}({\mathbb{R}}\times S^{1},u_{p}^{*}TX)$
 7369: be the subspace of $W^{1,\tau}_{\rm loc}$-sections which satisfies the same asymptotic condition near $-\infty$ as $\widetilde{W}^{1,\tau}(u^{*}TX)$ and which is $W^{1,\tau}$-small near $+\infty$. Then consider the interpolation
 7371: $\begin{split}D_{p}:\widetilde{W}^{1,\tau}({\mathbb{R}}\times S^{1},u_{p}^{*}TX)\to&\ L^{\tau}({\mathbb{R}}\times S^{1},\Lambda^{0,1}\otimes u_{p}^{*}TX)\\
 7372: \xi\mapsto&\ (1-\chi)(\nabla^{TX}\xi)_{J_{0}}^{0,1}+\chi D_{u_{p}}(\xi).\end{split}$
 7374: (16.1)
 7376: Then $D_{p}$ is a real-linear Fredholm operator. Notice that from the definition, $D_{p}$ only depends on the underlying 1-periodic orbit but not the capping.
 7378: We now choose, for each object $p$ (actually, as discussed above, only depending on the underlying orbit), a finite-dimensional complex vector space $R_{p}^{+}$, a linear map
 7380: $\nu_{p}:R_{p}^{+}\to C_{0}^{\infty}({\mathbb{R}}\times S^{1},\Lambda^{0,1}\otimes u_{p}^{*}TX)$
 7382: (16.2)
 7384: such that the map
 7386: $\nu_{p}\oplus D_{p}:R_{p}^{+}\oplus\widetilde{W}^{1,\tau}({\mathbb{R}}\times S^{1},u^{*}TX)\to L^{\tau}({\mathbb{R}}\times S^{1},\Lambda^{0,1}\otimes u_{p}^{*}TX)$
 7388: is surjective. Denote
 7390: $R_{p}^{-}:={\rm Ker}(\theta_{p}\oplus D_{p})\subseteq R_{p}^{+}\oplus\widetilde{W}^{1,\tau}({\mathbb{R}}\times S^{1},u^{*}TX).$
 7392: Notic
[... 4190 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:09:09

````
command:
P="python3 -I /TOOLS/read_paper.py 2606.15847"; $P --lines 3625-3800 | grep -v ': *$' | cut -c1-1300

description:
Read the extension property and Theorem N with its proof
````

### TOOL RESULT  2027-01-01T09:09:09

````
3626: When discussing FOP transverse sections for orbifolds with boundaries and corners, the behavior near boundary and corner strata are predetermined. and ${\mathcal{E}}\to{\mathcal{U}}$ is an NC vector bundle. Let $\Gamma({\mathcal{U}},{\mathcal{E}})$ be the space of smooth sections. Then there is a $C^{0}$-dense subset $\Gamma^{\rm FOP}({\mathcal{U}},{\mathcal{E}})\subseteq\Gamma({\mathcal{U}},{\mathcal{E}})$ whose elements are called FOP transverse sections satisfying the following properties.
 3628: (1)
 3630: (Classical transversality) If ${\mathcal{U}}$ is a manifold, FOP transversality is equivalent to classical transversality.
 3632: (2)
 3634: (Locality Property) The restrictions of FOP transverse sections to open subsets are still FOP transverse.
 3636: (3)
 3638: (Extension Property) For any pair of closed subsets ${\mathcal{Y}}\subseteq{\mathcal{Y}}^{\prime}$ and open neighborhoods ${\mathcal{V}}\subseteq{\mathcal{U}}$ of ${\mathcal{Y}}$ and ${\mathcal{V}}^{\prime}\subseteq{\mathcal{U}}$ of ${\mathcal{Y}}^{\prime}$ , if ${\mathcal{S}}\in\Gamma^{\rm FOP}({\mathcal{V}},{\mathcal{E}}|_{{\mathcal{V}}})$ , then there exists ${\mathcal{S}}^{\prime}\in\Gamma^{\rm FOP}({\mathcal{V}}^{\prime},{\mathcal{E}}|_{{\mathcal{V}}^{\prime}})$ which agrees with ${\mathcal{S}}$ near ${\mathcal{Y}}$ .
 3640: (4)
 3642: (Product Property) Let ${\mathcal{U}}^{\prime}$ be another normally complex orbifold and ${\mathcal{E}}^{\prime}\to{\mathcal{U}}^{\prime}$ be a normally complex vector bundle. Then the product map
 3644: $\Gamma({\mathcal{U}},{\mathcal{E}})\times\Gamma({\mathcal{U}}^{\prime},{\mathcal{E}}^{\prime})\to\Gamma({\mathcal{U}}\times{\mathcal{U}}^{\prime},{\mathcal{E}}\boxplus{\mathcal{E}}^{\prime})$
 3646: sends products of FOP transverse sections to FOP transverse sections.
 3648: (5)
 3650: (Stabilization Property) If $\pi_{\mathcal{F}}:{\mathcal{F}}\to{\mathcal{U}}$ is rigid complex vector bundle 15 15
 3651: 15
 3653: This condition was stated in [ 13 ] for more general normally complex vector bundles. When ${\mathcal{F}}$ is a rigid bundle, the total space ${\mathcal{F}}$ carries a canonical NC structure. , then the stabilization map
 3655: $\Gamma({\mathcal{U}},{\mathcal{E}})\to\Gamma({\mathcal{F}},\pi_{\mathcal{F}}^{*}{\mathcal{E}}\oplus\pi_{\mathcal{F}}^{*}{\mathcal{F}}),\quad\quad{\mathcal{S}}\mapsto\pi_{\mathcal{F}}^{*}{\mathcal{S}}\oplus\tau_{\mathcal{F}},$
 3657: where $\tau_{\mathcal{F}}:{\mathcal{F}}\to\pi_{\mathcal{F}}^{*}{\mathcal{F}}$ is the tautological section, sends FOP transverse sections to FOP transverse sections.
 3659: (6)
 3661: (Main stratum) For each ${\mathcal{S}}\in\Gamma^{\rm FOP}({\mathcal{U}},{\mathcal{E}})$ , the closure
 3663: $\overline{{\mathcal{S}}^{-1}(0)\cap{\mathcal{U}}_{\rm free}}$
 3665: is a pseudomanifold (whose dimension is ${\rm dim}{\mathcal{U}}-{\rm rank}{\mathcal{E}}$ ).
 3667: ###### Definition 8.3 .
 3669: Let $\underline{\smash{\bf dOrb}}^{\rm FOP}$ resp. $\underline{\smash{\bf dOrb}}^{\rm FOP}_{\rm rig}$ be the category whose objects are
 3671: $\mathring{\mathcal{D}}:=({\mathcal{U}},{\mathcal{E}},{\mathcal{S}},{\mathcal{S}}^{\prime})$
 3673: where ${\mathcal{D}}:=({\mathcal{U}},{\mathcal{E}},{\mathcal{S}})$ is an NC derived orbifold and ${\mathcal{S}}^{\prime}:{\mathcal{U}}\to{\mathcal{E}}$ is an FOP transverse perturbation. The morphism from $\mathring{\mathcal{D}}_{1}:=({\mathcal{U}}_{1},{\mathcal{E}}_{1},{\mathcal{S}}_{1},{\mathcal{S}}_{1}^{\prime})$ to $\mathring{\mathcal{D}}_{2}:=({\mathcal{U}}_{2},{\mathcal{E}}_{2},{\mathcal{S}}_{2},{\mathcal{S}}_{2}^{\prime})$ is an embedding of underlying stratified orbifolds covered by a bundle embedding ${\bm{\iota}}_{21}=(\iota_{21},\widehat{\iota}_{21}):({\mathcal{U}}_{1},{\mathcal{E}}_{1})\to({\mathcal{U}}_{2},{\mathcal{E}}_{2})$ such that it induces both a morphism of $\underline{\smash{\bf dOrb}}^{\rm NC}$ resp. $\underline{\smash{\bf dOrb}}^{\rm NC}_{\rm rig}$ from ${\mathcal{D}}_{1}:=({\mathcal{U}}_{1},{\mathcal{E}}_{1},
[... 12487 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:09:10

````
command:
P="python3 -I /TOOLS/read_paper.py 2606.15847"; $P --grep "24.3\.\|Theorem 24.2\|Proposition 24.4\|NC structure" | cut -c1-260 | tail -40

description:
Locate the Section 24 chart statements
````

### TOOL RESULT  2027-01-01T09:09:10

````
(Bash completed with no output)
````

### TOOL CALL Bash  2027-01-01T09:09:59

````
command:
cd /WORK; tail -7 runs/rev_base.log; grep -n 'PASS\|CLAIM' out/verify.py | cut -c1-260; grep -n '^#\|^def' out/verify.py | head -60
P="python3 -I /TOOLS/read_paper.py"
$P 2201.02688 --grep "check" | cut -c1-500 | head -12
$P 2606.15847 --lines 10200-10390 | grep -v ': *$' | cut -c1-700 | head -90

description:
Check baseline run, claim texts, and source definitions
````

### TOOL RESULT  2027-01-01T09:09:59

````
CLAIM 3: PASS  fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md.
   104 cases, fixed part not integral in 2, difference not integral in 0, nonzero in 67
   negative control, node smoothing line left out of N_-: difference not integral in 42
   c1(B) = 0 (no holomorphic curve has negative Chern number): fixed part zero in 5 of 5 cases
CLAIM 4: PASS  rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof.
CLAIM 5: PASS  the value -1 against 0 violates the identity mod p for every prime p < 1000. Trivial for all p.
ALL CLAIMS PASS
7:What PASS means is printed with each claim. The statements for all p rest on proof.md.
201:    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
342:    print(("ALL CLAIMS PASS" if len(which) == 5 else "SELECTED CLAIMS PASS") if ok_all else "SOME CLAIM FAILED")
1:#!/usr/bin/env python3
18:# ---------------------------------------------------------------------------------------------
19:# 1. Torus localization on Mbar_{0,n}(P^k x P^m, (d1,d2)), all fixed trees, integrand
20:#    prod_i h^{x_i} g^{y_i} psi_i^{s_i}  *  e(H^1(f^*O(-1,0)))^r
21:# ---------------------------------------------------------------------------------------------
22:def prod(it):
27:def multinom_int(n, pows):            # int_{Mbar_{0,n}} prod psi_i^{pows_i}
33:def vertex(ws, psis):
48:def labelled_trees(V):
60:def degree_splits(d1, d2, E):
70:def localize(k, m, deg, r, marks, lam, mu):
141:# ---------------------------------------------------------------------------------------------
142:# 2. Fixed locus contributions  (1/2) int_F c_rho(E_- - N_-) * constraints   (proof.md, Section 7)
143:#    F = D x (near side A) x (far side C1),  D = Mbar_{0,2}(P^k,1) = Bl_Delta(P^k x P^k).
144:# ---------------------------------------------------------------------------------------------
145:def pmul(a, b, n):
151:def plin(w, n): return ([Q(1), w] + [Q(0)] * n)[:n + 1]
152:def pinv(w, n): return [(-w) ** i for i in range(n + 1)]
153:def smooth_node(t, mom, n):
161:def F_term(k, r, near_x, far_x, near_mom, far, far_mom, lam, use_L0=True):
187:def psi_moments_near(m, d, ys, extra_y, free, J, lam=LAM, mu=MU):
197:# ---------------------------------------------------------------------------------------------
199:def claim(n, ok, text):
202:def is_prime(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))
204:def claim1():
223:def claim2():
253:def fixed_sum(p, lam, mu):
269:def claim3():
284:def case4(arg):
302:def claim4():
322:def claim5():
   65: $\displaystyle\ V=V_{G}\oplus\check{V}_{G},\ $
   66: $\displaystyle\ W=W_{G}\oplus\check{W}_{G}$
   70: where $V_{G},W_{G}$ resp. $\check{V}_{G},\check{W}_{G}$ are the direct sums of irreducible trivial resp. nontrivial subrepresentations of $V,W$. If we restrict the tangent bundle $T{\mathcal{U}}$ and the bundle ${\mathcal{E}}$ to ${\mathcal{U}}_{\gamma}$, then one has corresponding decompositions
   73: $\displaystyle\ {\mathcal{E}}|_{{\mathcal{U}}_{\gamma}}={\mathcal{E}}_{\gamma}\oplus\check{\mathcal{E}}_{\gamma}.$
   75: The “normal” components ${\mathcal{N}}_{\gamma}$ and $\check{\mathcal{E}}_{\gamma}$ are roughly bundles with fibers being $\check{V}_{G}$ and $\check{W}_{G}$ specified above. Notice that for any section ${\mathcal{S}}:{\mathcal{U}}\to{\mathcal{E}}$, when restricted to ${\mathcal{U}}_{\gamma}$, the $
   77: ${\mathcal{S}}|_{{\mathcal{U}}_{\gamma}}={\mathcal{S}}_{\gamma}\oplus\check{\mathcal{S}}_{\gamma},$
   79: then usually the best we can hope is the transversality of ${\mathcal{S}}_{\gamma}:{\mathcal{U}}_{\gamma}\to{\mathcal{E}}_{\gamma}$. The derivative of ${\mathcal{S}}$ in the direction ${\mathcal{N}}_{\gamma}$ may not be enough to cover the missing direction $\check{\mathcal{E}}_{\gamma}$, causing th
   81: A normal complex structure on ${\mathcal{U}}$ resp. ${\mathcal{E}}$ consists of $G$-invariant complex structures on fibers of 
[... 15718 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:10:37

````
command:
cd /WORK
python3 -I /TOOLS/read_paper.py 2201.02688 --grep "Poly" | cut -c1-420 | head -14
mkdir -p runs; cp -r out runs/out_before_revision
cat > runs/edit1.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("# The product formula for quantum Steenrod powers fails outside the monotone case","# No: the product formula for quantum Steenrod powers fails outside the monotone case")
rep("and the construction of the operation (arXiv:2606.15847, Sections 15 to 17, 23.1 and 24).","and the construction of the operation (arXiv:2606.15847, Sections 15 to 17, 23.1 and 24). The second paper is a preprint of 2026. We take its definitions and its statements on independence of choices as given. The question is posed for this operation, so this cannot be avoided.")
# Lemma 2, property 2
rep("It is smooth and all its points are fixed by $\\mathbb Z/2$.","(In arXiv:2201.02688, Section 2.5, the component in $E_+$ of the polynomial lift is a constant $e$. An equivariant polynomial map $N_{-,x}\\to E_{+,x}$ can also have even terms $R(w)$ of degree at least two. If these are added as free parameters, the variety is $\\{Q(w)=0,\\ e+R(w)=0\\}$. Near $(0,A_x,0)$ the first equation still gives $w=0$, and then $R(0)=0$ gives $e=0$. So the variety is again $\\{w=0,e=0\\}$ there, and the argument below is unchanged.) It is smooth and all its points are fixed by $\\mathbb Z/2$.")
# Lemma 6 local structure
a=s.index("*Local structure.* Let $K\\subset W$"); b=s.index("*(1)* The sections $(e',se'',\\lambda)$")
s=s[:a]+r"""*Local structure.* Let $K\subset W$ be the image bundle over $\mathcal P$. Its fibrewise orthogonal projector is a $G$-equivariant function on $\mathcal P$ with values in $\mathrm{End}_{\mathbb C}(W)$. Extend it to an equivariant function on a neighbourhood in $V$ that is smooth in the fibres of $V\to B_d$ with continuous derivatives (locally by the charts below, then with an invariant partition of unity), and make it a projector again by spectral calculus. This gives a splitting $W=K\oplus K^\perp$ near $\mathcal P$, with $K^\perp\cong Ob$ on $\mathcal P$. Write $e=(e',e'')$. Since $e=0$ on $\mathcal P$, the vertical derivative of $e'$ there is the projection of $d^{vt}e$ to $K$. So it is onto $K$ with kernel $T^{vt}\mathcal P$.

Let $x\in\mathcal P_0:=\mathcal P\cap\lambda^{-1}(0)$, let $\pi:V\to B_d$ be the projection, and let $\Gamma\subset G$ be the finite stabiliser of $x$. We construct a $\Gamma$-equivariant product chart at $x$. In a local product chart of $V$ over $B_d$ choose a function $q_0$ from a $\Gamma$-invariant neighbourhood of $x$ to $T^{vt}_x\mathcal P$ that is smooth in the fibres with continuous derivatives, with $q_0(x)=0$, and whose vertical derivative at $x$ is the identity on $T^{vt}_x\mathcal P$ (a linear projection of the fibre coordinate). Put
$$q(v)=\frac1{|\Gamma|}\sum_{\gamma\in\Gamma}\gamma\,q_0(\gamma^{-1}v).$$
The group acts by maps that are smooth in the fibres, so $q$ has the same regularity. It is $\Gamma$-equivariant, and its vertical derivative at $x$ is still the identity on $T^{vt}_x\mathcal P$. Let $e'_x(v)\in K_x$ be the orthogonal projection of $e'(v)$ to $K_x$. For $v$ near $x$ the projection $K_v\to K_x$ is a $\Gamma$-equivariant isomorphism, so $e'_x$ and $e'$ have the same zeros. Consider
$$\Psi=(\pi,q,e'_x):\ V\supset N\longrightarrow B_d\times T^{vt}_x\mathcal P\times K_x .$$
Its vertical derivative at $x$ is an isomorphism, because $d^{vt}e'$ is onto $K_x$ with kernel $T_x^{vt}\mathcal P$. By the inverse function theorem in the fibres, with continuous dependence on $B_d$, the map $\Psi$ is a homeomorphism from a $\Gamma$-invariant neighbourhood $N$ of $x$ onto an open set. We may take the open set to be $D\times K_0$ with $D$ a $\Gamma$-invariant neighbourhood of $(\pi(x),0)$ in $B_d\times T_x^{vt}\mathcal P$ and $K_0$ a ball in $K_x$.

The set $\{e'=0\}\cap N$ is $\Psi^{-1}(D\times0)$. It contains $\mathcal P\cap N$. The inclusion $\mathcal P\to V$ is smooth in the fibres over $B_d$, and $\mathcal P\to B_d$ is a submersion. So the inverse function theorem in the fibres also applies to $(\pi,q)|_{\mathcal P}$, whose vertical derivative at $x$ is the identity. Hence $(\pi,q)$ maps a neighbourhood of $x$ in $\mathcal P$ onto a neighbourhood of $(\pi(x),0)$ in $B_d\times T^{vt}_x\mathcal P$. After shrinking $D$, every point of $D\times0$ is therefore the image of a point of $\mathcal P\cap N$. Since $\Psi$ is injective, $\{e'=0\}\cap N=\mathcal P\cap N$. We write $O=\mathcal P\cap N\cong D$. So $N\cong O\times K_0$ as spaces with $\Gamma$-action, $e'_x$ is the projection to $K_0$, and $O=O\times0$.

Next consider $\lambda$. The map $\Lambda_{\mathcal G}$ is $\mathcal G$-equivariant on $\mathcal P$, and $\mathfrak g_{\mathbb C}/\mathfrak g=Q\to\mathcal G/G$, $\xi\mapsto\exp(\xi)G$, is a $G$-equivariant diffeomorphism (with $Q$ identified with $i\mathfrak g$). So $\mathcal P=\mathcal G\times_G\mathcal P_0$, and $(y,\xi)\mapsto\exp(\xi)y$ is a $G$-equivariant homeomorphism $\mathcal P_0\times Q\to\mathcal P$, under which $\lambda|_{\mathcal P}$ becomes the projection to $Q$ (up to the chosen equivariant identification of $\mathcal G/G$ with $Q$). Hence $x$ has arbitrarily small $\Gamma$-invariant neighbourhoods $O_0\times Q_0\times K_0$ with $O_0\subset\mathcal P_0$. On them $e'_x$ is the projection to $K_0$, and $\lambda$ is the projection to $Q_0$ at the points with $e'=0$. On such a neighbourhood let $\mathrm{pr}$ be the projection to $O_0\times Q_0$. The sections $(e',(1-s)\lambda+s\,\lambda\circ\mathrm{pr})$, $0\le s\le1$, all have the zero set $O_0$, because $\lambda=\lambda\circ\mathrm{pr}$ where $e'=0$. At $s=1$ the section is the projection to $K_0\times Q_0$. In this sense $(e',\lambda)$ is a topologically transverse section of $K\oplus Q$, equivariantly for $\Gamma$. Its zero set is $\mathcal P_0$, and $\mathcal P_0/G=M$.

"""+s[b:]
rep("By the local product structure, $(e',\\lambda)^*\\tau_{K\\oplus Q}$ restricts to the local generators along $M$.","By the local product structure and the homotopy above, $(e',\\lambda)^*\\tau_{K\\oplus Q}$ restricts to the local generators along $M$.")
rep("The local product structure can be chosen equivariantly. Restrict it to the fixed set of $\\gamma_0$. Since $Ob_+=0$, the even part of the section is the even part of $(e',\\lambda)$. It is topologically transverse with zero set the fixed set in $\\mathcal P_0$.","It lies in $\\Gamma$. The product chart $O_0\\times Q_0\\times K_0$ and the homotopy above are $\\Gamma$-equivariant. So the fixed set of $\\gamma_0$ in the chart is $O_0^{\\gamma_0}\\times Q_0^{\\gamma_0}\\times K_0^{\\gamma_0}$, and the homotopy restricts to it. Since $Ob_+=0$, we have $E_+=K_+\\oplus Q_+$ there (up to stabilisation), and the even part of the section is the even part of $(e',\\lambda)$. After the homotopy it is the projection to $K_0^{\\gamma_0}\\times Q_0^{\\gamma_0}$. So it is topologically transverse with zero set $O_0^{\\gamma_0}$, the fixed set in $\\mathcal P_0$.")
rep("*(3)* By the description of the NC structure, as complex bundles on $F_M$ and up to equal summands from stabilisation,",r"""*(3)* The NC structure on $T^{vt}V$ is defined in arXiv:2606.15847 by Proposition 16.6 and the lines after it. The kernels of $\nu\oplus D$ along the path of operators form a vector bundle over $V\times[-\infty,\infty]$. Its restrictions to the two ends identify $T^{vt}V$ stably with the bundle $I^{\mathbb C}$ of kernels of $\nu\oplus D_u^{\mathbb C}$ on $W\oplus\Omega^0(u^*TX)$, which is a complex bundle. Here the summands for the ends are absent, and auxiliary complex representations occur equally on both sides, as equality of ranks requires. At the points of $\mathcal P$ the path is constant. So there the complex structure is the one of $T^{vt}_xV=\ker(\nu\oplus\bar\partial)$ used in (4.1). Hence, as complex bundles on $F_M$ and up to equal summands from stabilisation,""")
# Lemma 7
rep("Apply Lemma 2 to $(U,E,S_0)$,","By Lemma 9 its values are $\\rho=1$ and $\\rho=0$ on the components that meet the constraints, and $\\rho\\ge0$ on all others. So the hypothesis of Lemma 2 holds. Apply Lemma 2 to $(U,E,S_0)$,")
rep("By part 2 of Lemma 2 this is an FOP transverse perturbation on all strata, compatible with the product structure at the boundary.",r"""By part 2 of Lemma 2 this is an FOP transverse perturbation on all strata, compatible with the product structure at the boundary.

*Extension to a full equivariant system.* These perturbations are part of a system as in Theorem N of arXiv:2606.15847. Fix one index $l_0$. Call a moduli space of the multimodule *special* if its class is $A$ and its component in $S^\infty$ is the constant trajectory at $w_0^{l_0}$. The boundary strata of a special space are products of special spaces with spaces of Morse trajectories in $X$. Sphere bubbles give no strata (proof of the lemma before Theorem 24.2 there), and a constant trajectory in $S^\infty$ does not break. The spaces of Morse trajectories are manifolds with zero obstruction bundle and need no perturbation. So the special spaces with the pullbacks of $S$ form a compatible system that is closed under passing to strata. The group of the multimodule is generated by the Novikov shifts and $\mathbb Z/p$. It acts freely on the tuples of objects, since the shifts change the capping or the integer label, and $\mathbb Z/p$ permutes $w_0^1,\dots,w_0^p$ freely. A nontrivial element of $\mathbb Z/p$ moves special spaces to spaces at another $w_0^l$, so translating $S$ by the group meets no condition. Now run the induction in the proof of Theorem N. At a translate of a special space take the translate of $S$. At every other space the perturbation is already given on the boundary strata, and it extends to the whole space by the extension property of FOP transverse sections (Lemma 8.4 there). One does this for one tuple in each orbit and translates. The result is a full equivariant system which restricts to $S$ on the special spaces.""")
open(p,'w').write(s)
EOF
python3 -I runs/edit1.py out/proof.md; python3 -I /TOOLS/read_paper.py 2606.15847 --lines 10170-10209 | grep -v ': *$' | cut -c1-900
grep -n 'Lemma 9' out/proof.md | cut -c1-120; A=$(grep -n '^\*\*Lemma 8' out/proof.md|cut -d: -f1); sed -n "$((A-6)),$((A+30))p" out/proof.md; tail -14 out/proof.md

description:
Apply proof edits and check the facts they rely on
````

### TOOL RESULT  2027-01-01T09:10:37

````
166: The FOP transversality condition arises from the original proposal of Fukaya–Ono [ FO01 ] and the crucial contribution of B. Parker [ Par13 ] . Many difficult points in proving the desired properties of FOP transverse perturbations have their roots in [ Par13 ] . Besides these works, the notion of n
  204: Using the normally polynomial type section, the zero locus then becomes a Thom–Mather stratified space. In order to support a fundamental class rather than a chain, one needs to guarantee that adjacent strata differ in dimensions at least by 2. The assumption of the normal complex structure makes th
  251: There are other known $\mathbb{Z}$-valued Gromov–Witten type invariants in symplectic topology. Firstly, as mentioned above, for semi-positive symplectic manifolds, Ruan–Tian’s construction ( [ RT95 ] ) shows that the genus-$0$ Gromov–Witten invariants with at least three insertions are indeed $\mat
  681: The local models for FOP perturbations are equivariant complex polynomial maps between two complex representations. To consider this notion on an orbifold, one needs to locally linearize the orbifold and the bundle so that the notion of polynomial maps (or certain generalization) transits between di
 1036: Now we discuss the notion of normally complex sections originally introduced by Parker [ Par13 ] which generalizes Fukaya–Ono’s notion of normally polynomial sections [ FO01 ] . Such sections will form the category of perturbations we use.
 1040: We first discuss equivariant polynomial maps between representations. Let $G$ be a finite group and $V,W$ be complex representations of $G$. Let ${\rm Poly}_{G}(V,W)$ be the space of $G$-equivariant polynomial maps. For $d\geq 0$, let
 1042: ${\rm Poly}_{G}^{d}(V,W)\subseteq{\rm Poly}_{G}(V,W)$
 1046: $\widehat{\rm Poly}{}_{G}(V,W):={\rm Poly}_{G}(\check{V}_{G},\check{W}_{G})\oplus W_{G}.$
 1050: $\widehat{\rm Poly}{}_{G}(V,W)\subseteq C_{G}^{\infty}(V,W)$
 1052: where the latter is the space of smooth $G$-equivariant maps. Let $\widehat{\rm Poly}{}_{G}^{d}(V,W)\subseteq\widehat{\rm Poly}{}_{G}(V,W)$ be the subset of maps of degree at most $d$. It is the model of maps considered in [ FO01 ] . Parker [ Par13 ] generalizes it to the following larger space of e
 1056: Let $(G,V,W)$ be an NC triple. A $G$-equivariant normally complex map from $V$ to $W$ is an element of the module over the ring of $G$-invariant smooth functions $C_{G}^{\infty}(V;{\mathbb{R}})$ generated by $\widehat{\rm Poly}{}_{G}(V,W)$, denoted by
 1062: ${\mathfrak{p}}\in C_{G}^{\infty}(V,\widehat{\rm Poly}{}_{G}^{d}(V,W))$
 1070: $\displaystyle\operator@font colim$ $\textstyle\operator@font colim$ $\scriptstyle\operator@font colim$ $\scriptscriptstyle\operator@font colim$ $C_{G}^{\infty}(V,\widehat{\rm Poly}{}_{G}^{d}(V,W))\to\mathop{\mathchoice{\vtop{\halign{#\cr\hfil$ $\hfil\cr\kern 1.5pt\cr\rightarrow\textstyle\cr\kern-1.
 1086: $\displaystyle\operator@font colim$ $\textstyle\operator@font colim$ $\scriptstyle\operator@font colim$ $\scriptscriptstyle\operator@font colim$ $\textstyle{\displaystyle\mathop{\mathchoice{\vtop{\halign{#\cr\hfil$ $\hfil\cr\kern 1.5pt\cr\rightarrow\textstyle\cr\kern-1.0pt\cr\cr}}}{\vtop{\halign{#\c
10171: $z_{1},\ldots,z_{\sf p}\in{\mathbb{C}}\subseteq{\mathbb{C}}\cup\{\infty\}=\mathbb{CP}^{1}$
10173: and the positive marking is $z_{\infty}=\infty$.
10175: Consider pairs
10177: $(u,v)$
10179: where $u:\Sigma^{\mathbb{QSt}}\to X$ is a $J$-holomorphic sphere in $X$ with these ${\sf p}+1$ special markings and $v:{\mathbb{R}}\to S^{\infty}$ is a Morse trajectory of ${{\mathbb{E}}}$ in $S^{\infty}$. For each tuple of objects
10181: $(x_{1},\ldots,x_{\sf p},w)\in{\rm Ob}{\mathbb{M}}\times\cdots\times{\rm Ob}{\mathbb{M}}\times{\rm Ob}{\mathbb{E}},\ p^{\prime}=(x^{\prime},w^{\prime})\in{\rm Ob}{\mathbb{M}}\#{\mathbb{E}}$
10183: let
10185: $\mathring{M}_{x_{1}\cdots x_{\sf p}w;p^{\prime}}^{\mathbb{QSt}}$
10187: be the space of such pairs $(u,v)$ such that
10189: $\int_{S^{2}}u^{*}\omeg
[... 11097 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:11:09

````
command:
cd /WORK
cat > runs/edit2.py <<'EOF'
import json,re
def edit(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
edit('out/proof.md',[
("By Lemma 9 its values are $\\rho=1$ and $\\rho=0$ on the components that meet the constraints, and $\\rho\\ge0$ on all others. So the hypothesis of Lemma 2 holds. Apply","So the hypothesis $\\rho\\ge0$ of Lemma 2 holds on every component of $F$. (In our case the values are $2$, $1$ and $0$, by Lemma 9.) Apply"),
("Here the summands for the ends are absent, and auxiliary complex representations occur equally on both sides, as equality of ranks requires.","Here the summands for the ends are absent. The isomorphism displayed there also carries an auxiliary complex representation. We read it with that summand on both sides, which is the only reading with equal ranks, since $\\ker(\\nu\\oplus D_u)$ and $\\ker(\\nu\\oplus D^{\\mathbb C}_u)$ both have the rank $\\mathrm{ind}D_u+\\mathrm{rk}W$."),
("*special* if its class is $A$ and its component in $S^\\infty$ is the constant trajectory at $w_0^{l_0}$.","*special* if its class is $A$ and its component in $S^\\infty$ is the constant trajectory at $w_0^{l_0}$ or at a Novikov shift of it."),
("(proof of the lemma before Theorem 24.2 there)","(proof of Proposition 24.1 there)"),
("So the special spaces with the pullbacks of $S$ form a compatible system that is closed under passing to strata.","So the special spaces with the pullbacks of $S$ form a compatible system that is closed under passing to strata. It is invariant under the Novikov shifts, because the chart depends only on $A$ and the constraint $W$ only on the underlying critical points."),
])
edit('out/README.md',[
("# The product formula for quantum Steenrod powers fails beyond the monotone case","# No: the product formula for quantum Steenrod powers fails beyond the monotone case"),
("Proved (proof.md, Lemma 1). The program checks the degree arithmetic for $2\\le p<200$.","Proved (proof.md, Lemma 1). The program checks only the degree arithmetic, for $2\\le p<200$."),
("So the identity fails mod $p$ for every prime $p$. Proved (Section 6).","So the identity fails mod $p$ for every prime $p$. Proved (Section 6). The program only checks that $-1$ is nonzero mod $p$ for $p<1000$, which is trivial arithmetic. The evidence from the program is in claims 2 to 4."),
("Their construction and its independence of choices are used as stated in their papers.","The operation is defined in arXiv:2606.15847, a preprint of 2026 that we treat as not refereed. Its construction, its normal complex structure (Proposition 16.6 there) and its independence of choices (Theorem N, Theorem 24.2, Proposition 24.4 there) are used as stated and were not proved again here. The question is posed for this operation, so the answer depends on this definition."),
("The complex structure is the integrable toric one.","The complex structure is the integrable toric one.\n- The program does not test Lemmas 6 and 7 of proof.md, which connect the chart of Bai and Xu with the algebraic count. They rest on the written proof."),
])
edit('out/verify.py',[("(proof.md, Section 7)","(proof.md, Section 5)")])
edit('out/sources.md',[("Theorem H, Sections 3.3, 4.2, 7.1 to 7.2, 8,","Theorem H, Sections 3.3, 4.2, 7.1 to 7.2, 8 (Theorem 8.2, Lemma 8.4, Theorem N with proof),"),("16.1 to 16.2, 17.1","16.1 to 16.2 (Proposition 16.6), 17.1")])
j=json.load(open('out/summary.json'))
j['result']=j['result'].replace("uses the construction of Bai and Xu as published.","uses the construction of Bai and Xu (arXiv:2606.15847, a 2026 preprint) as stated there.")
assert '2026 preprint' in j['result']
j['notes'][1]="Hypotheses: the operation as defined by Bai and Xu, whose construction, normal complex structure and independence of choices are used as stated in arXiv:2606.15847 (a 2026 preprint, treated as not refereed), integrable toric complex structure, areas of the three generating classes rationally independent"
j['checker_note']=j['checker_note'].replace("The statement for all p is proved in proof.md.","The statement for all p, and the link from the Bai-Xu chart to the algebraic count (Lemmas 6 and 7), rest on the written proof in proof.md.")
assert 'Lemmas 6 and 7' in j['checker_note']
j['sources'][1]=j['sources'][1].replace("Theorem H and Sections 15 to 17, 23, 24","Theorem H, Theorem N, Lemma 8.4, Proposition 16.6 and Sections 15 to 17, 23, 24")
json.dump(j,open('out/summary.json','w'),indent=1,ensure_ascii=False)
EOF
python3 -I runs/edit2.py; sed -n '200,222p;320,345p' out/verify.py; grep -rn 'preprint' out | cut -c1-140; sed -n '/Local structure/,/^\*(1)/p' out/proof.md | head -30

description:
Tighten proof edits and update README, sources and result
````

### TOOL RESULT  2027-01-01T09:11:09

````
global ok_all; ok_all &= bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
def is_prime(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))

def claim1():
    """Degrees. Toric data of X1: divisors h (k+1 times), xi, xi-h (r times), and h.B=1, xi.B=0, h.fib=0, xi.fib=1."""
    good = True
    for p in range(2, 200):
        k = m = p; r = p + 3
        c1B = (k + 1) * 1 + 0 + r * (0 - 1); c1L = m + 1
        dimX = (k + r) + m; c1A = 2 * c1B + c1L
        good &= c1B == -2 and c1A == p - 3
        good &= 3 - (k + r) <= c1B < 0                     # X1 is not semipositive
        good &= 2 * p - 2 * c1L < 0                        # real degree of the q^L part of QSt(g): no such class exists
        vdim = dimX + c1A; good &= vdim == p * 2 + (p + p) # = degree of (h g)^{x p} and h^p g^p
        dimM = k + m + 2 * (k + 1) + (m + 1); rkOb = r
        good &= dimM - rkOb == vdim
        rho = {(far, c): r - (k + 1 + {'none': 0, 'mark': 1, 'curve': 2}[far]) for far in ('none', 'mark', 'curve') for c in (0,)}
        good &= (rho['none', 0], rho['mark', 0], rho['curve', 0]) == (2, 1, 0)
        good &= r + 2 * p > k + 2 * (k + 1)                # e(Ob) h^{2p} lives on a space of dimension 3p+2
        good &= 2 * p > p and 2 * p - 1 > p                # h^{2p} and h^{2p-1} vanish on P^p
    return good

    return zero and not any(zero) and len(res) > 40 and half > 0 and nonint == 0 and ctrl > 0

def claim5():
    good = True
    for p in range(2, 1000):
        if is_prime(p):
            N, productside = 0 - (Q(1, 2) + Q(1, 2)), 0
            sign = (-1) ** ((2 * 2 * p * (p - 1) // 2) % 2)          # |a1| = |a2| = 2
            good &= sign == 1 and (productside - sign * int(N)) % p != 0
    return good

if __name__ == "__main__":
    # optional arguments: claim numbers to run (default all), and -jN for the number of worker processes in claim 4 (default 1)
    args = sys.argv[1:]; WORKERS = max([int(a[2:]) for a in args if a.startswith("-j")] or [1])
    which = [int(a) for a in args if not a.startswith("-")] or [1, 2, 3, 4, 5]
    table = {
      1: (claim1, "degree and rank arithmetic for 2 <= p < 200. It gives the vanishing of the product side. The general case is in proof.md."),
      2: (claim2, "count formula for Z/2 isotropy, tested exactly on P^2/(z->-z). The formula itself is proved in proof.md."),
      3: (claim3, "fixed locus terms are 1/2 + 1/2 for p = 2, 3, 5 and the rational number is 0 for p = 2. All p: proof.md."),
      4: (claim4, "rational number minus fixed locus terms is an integer in every tested case. This is a test, not a proof."),
      5: (claim5, "the value -1 against 0 violates the identity mod p for every prime p < 1000. Trivial for all p.")}
    for n in which: claim(n, table[n][0](), table[n][1])
    print(("ALL CLAIMS PASS" if len(which) == 5 else "SELECTED CLAIMS PASS") if ok_all else "SOME CLAIM FAILED")
    sys.exit(0 if ok_all else 1)
out/summary.json:7: "result": "The identity is false in general, for every prime p. Take $X_1=P(O+O(-1)^{p+3})$ over $CP^p$ and $X_2=CP^p$ wi
out/summary.json:22:  "Hypotheses: the operation as defined by Bai and Xu, whose construction, normal complex structure and independence of c
out/proof.md:25:**What is used from Bai and Xu.** Section 4 lists it. The argument uses the definition of FOP transverse sections (arXiv:220
out/README.md:29:- The result is about the operation as defined by Bai and Xu. The operation is defined in arXiv:2606.15847, a preprint of 2
*Local structure.* Let $K\subset W$ be the image bundle over $\mathcal P$. Its fibrewise orthogonal projector is a $G$-equivariant function on $\mathcal P$ with values in $\mathrm{End}_{\mathbb C}(W)$. Extend it to an equivariant function on a neighbourhood in $V$ that is smooth in the fibres of $V\to B_d$ with continuous derivatives (locally by the charts below, then with an invariant partition of unity), and make it a projector again by spectral calculus.
[... 4579 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T09:11:20

````
command:
cd /WORK/out
(time OMP_NUM_THREADS=1 python3 -I verify.py -j9 > ../runs/rev_final.log 2>&1; echo "exit ${PIPESTATUS[0]} $?") 2>&1 | grep 'real\|exit'
tail -1 ../runs/rev_final.log; diff ../runs/rev_final.log check_output.txt && echo same
grep -q '^ALL CLAIMS PASS' ../runs/rev_final.log && cp ../runs/rev_final.log check_output.txt
cat >> log.md <<EOF
- $(date -u '+%Y-%m-%d %H:%M') Revision after an independent report (no fatal problem found). Lemma 2: even terms in the E_+ component treated. Lemma 6: explicit equivariant product chart, which replaces the invariance of domain step, and the exact source of the normal complex structure (Proposition 16.6 of arXiv:2606.15847). Lemma 7: the perturbation of Lemma 2 extended to a full equivariant system.
- $(date -u '+%Y-%m-%d %H:%M') README and result file: reliance on the 2026 preprint stated plainly, trivial checks labelled as such. Checker rerun, all claims pass, output unchanged. Public issue search repeated, no issue on this problem.
EOF
cat >> ../notes.md <<EOF

## Revision $(date -u '+%Y-%m-%d %H:%M')
All 8 minor points of the review handled. Old version in runs/out_before_revision. Edits by runs/edit1.py and runs/edit2.py.
Source check: displayed iso after Prop 16.6 has an extra W on one side, read with equal ranks (stated in Lemma 6(3)).
EOF
ls; python3 -I - <<'EOF'
import json,re
j=json.load(open('summary.json')); print(len(j['title']), j['setup field'], len(re.findall(r'\.(?=\s|$)',j['result'])))
for f in ['README.md','proof.md','log.md','sources.md','summary.json','check_output.txt']:
    t=open(f).read()
    print(f, t.count(';'), re.findall(r'(?:plan|brief|prior|review|notes|[setup file])\.md|list_issues\.py|review|grade|reviewer',t), t.count('$$')%2, len(re.findall(r'(?<!\$)\$(?!\$)',t))%2)
EOF
python3 -I /TOOLS/list_issues.py PC-2988 | head -3

description:
Rerun the checker, write the log, and run final text checks

timeout:
500000
````

### TOOL RESULT  2027-01-01T09:11:56

````
real	0m36.020s
exit 0 0
ALL CLAIMS PASS
same
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
95 [setup value] 8
README.md 0 [] 0 0
proof.md 0 [] 0 0
log.md 0 [] 0 0
sources.md 0 [] 0 0
summary.json 0 [] 0 0
check_output.txt 0 [] 0 0
0 issue(s) name PC-2988
````

## ASSISTANT  2027-01-01T09:11:58

Done.
