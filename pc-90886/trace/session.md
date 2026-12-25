# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90886. Model: claude-opus-5-5, claude-opus-5-6. All times are UTC. The record covers 2026-12-25T22:23:24 to 2026-12-25T23:08:08.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T22:23:24

[Instruction text removed. It starts the work on PC-90886 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T22:23:26

````
command:
cd /WORK/PC-9007725; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-9007725 | head -40
````

### TOOL RESULT  2026-12-25T22:23:27

````
Fri Dec 25 22:23:27 UTC 2026
.:
total 108
drwxrwxr-x   7 user user  4096 Dec 25 22:23 .
drwxrwxr-x 599 user user 28672 Dec 25 22:21 ..
-rw-rw-r--   1 user user  6636 Dec 25 19:10 notes_statement.md
drwxrwxr-x   5 user user  4096 Dec 25 22:22 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:06 input
drwxrwxr-x   2 user user  4096 Dec 25 19:10 out
-rw-rw-r--   1 user user  5286 Dec 25 19:10 notes_plan.md
-rw-rw-r--   1 user user  6654 Dec 25 22:23 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 25 19:07 runs
drwxrwxr-x   2 user user  4096 Dec 25 19:08 scripts

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 25 19:06 .
drwxrwxr-x 7 user user 4096 Dec 25 22:23 ..
-rw-rw-r-- 1 user user    2 Dec 25 19:06 accepted_results.json
-rw-rw-r-- 1 user user 6569 Dec 25 19:06 problem.json
-rw-rw-r-- 1 user user 1027 Dec 25 19:06 proposal_comments.md
-rw-rw-r-- 1 user user 8623 Dec 25 19:06 proposal_issue.md
-rw-rw-r-- 1 user user   69 Dec 25 19:06 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 19:06 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 19:10 .
drwxrwxr-x 7 user user 4096 Dec 25 22:23 ..
-rw-rw-r-- 1 user user 1238 Dec 25 22:23 log.md
-rw-rw-r-- 1 user user 1396 Dec 25 22:23 sources.md
   73  1121  6636 notes_statement.md
   79   902  5286 notes_plan.md
   83  1062  6654 notes_literature.md
    0     1     2 input/accepted_results.json
    8   774  6569 input/problem.json
   16   173  1027 input/proposal_comments.md
   69  1116  8623 input/proposal_issue.md
    1    12    69 input/related_index.md
    0     1     2 input/related_issues.json
  469  7178 47097 total
0 issue(s) name PC-9007725
````

### TOOL CALL Bash  2026-12-25T22:23:27

````
command:
cd /WORK/PC-9007725; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-25T22:23:27

````
[setup line removed]

## Main target (the whole question)

Write r = floor(n/2), e = n - 2r (0 or 1), m = n(n-1)/2, and E_N(a) = sum_{i=0}^{N} a^i/i!. Theorem to prove, for all n >= 2:

    F_n(a) = (1 / prod_{k=1}^{n-1} k!) * Pf[ (k-j) (j+k-1+2e)! E_{j+k+2e}(a) ]_{0 <= j,k <= 2r-1}
    F_n(a) = sum_{k=0}^{m} c_{n,k} a^{m-k}/(m-k)!

So c_{n,k} = (m-k)! [a^{m-k}] F_n(a), and CCdeg(S_+(2n)) = sum_k c_{n,k} = integral_0^infinity e^{-a} F_n(a) da.
This is a Pfaffian of size 2 floor(n/2) with explicit polynomial entries, so it is computable in polynomial time in n.

## What counts as settled

The question accepts a generating-function expression computable in polynomial time, or exact formulas for every c_{n,k}, with a rigorous
proof for all n >= 4. The theorem gives both. It must reproduce 13, 98, 2572, 318118.

## Routes

Route A (best, no open step found). Hilbert function of the graph, then its volume.
1. The bidegree (a,b) part of the coordinate ring of the graph closure is V_{a,b}, the span of products of a sub-Pfaffians and b
   functions from {1, t_ij}. Routine.
2. V_{a,b} is the direct sum of the GL_n-modules S_(l1,l1,l2,l2,...) over l1 >= ... >= lr >= 0 with sum_i max(l_i - a, 0) <= b.
   Known input: Sym(Lambda^2 C^n) is multiplicity free with these summands. The rest is a short argument (in the brief). Routine.
3. Weyl dimension formula and leading term: c_{n,k} are given by an integral of prod (x_i-x_j)^4 prod x_i^(2e). Routine.
4. Laplace transform in b, then de Bruijn's Pfaffian integration formula, with moments q! E_{q+1}(a). Known (de Bruijn 1955), and
   easy to reprove from the confluent Vandermonde determinant.
5. CCdeg equals the total degree of the graph. Known (arXiv:2505.17276, Theorem 28), and a direct transversality proof is short.

Route B. Toric degeneration or a chain polytope for the graph, as Feigin does for Grassmannians. The Minkowski sum property for skew
matrices is open as far as I saw. Not needed.
Route C. Intersection theory on the space of complete skew forms. The closed summation is open. Not needed.

## Probe

- `scripts/formula.py` (exact rationals, log `runs/formula.log`): sums 2, 4, 13, 98, 2572, 318118 for n = 2 to 7. The values for
  n = 4 to 7 equal the published table. For n = 2 to 10 all c_{n,k} are integers, c_{n,0} equals the known degree and c_{n,m} = 1.
  New values: n=8 gives 226743809, n=9 gives 1089767949616, n=10 gives 40339700037836482.
- c_{4,k} = 2,2,2,2,2,2,1 agrees with the proposal.
- `scripts/hilbert.py` (log `runs/hilbert.log`): ranks of V_{a,b} modulo a prime agree with step 2 in all ten cases tested,
  for n = 4, 5, 6 and small (a,b).
- `scripts/grass.py`: the same argument with minors gives a determinant for Gr(d,N). It returns the proved values of CCdeg Gr(2,N) for
  N = 4 to 9 and the published 250 for Gr(3,6) and 2883 for Gr(3,7) (table in arXiv:2308.05258). This is a control of the method.
- A first run of formula.py gave wrong numbers for n >= 4 because of a sign error in my Pfaffian elimination. It was fixed after a hand
  computation for n = 4. The formula was not changed.
- The proof is written as a sketch in the brief. It has not been written in full or reviewed.

## The bar

- arXiv:2505.17276, Table 2: numerical values 13, 98, 2572, 318118 for n = 4 to 7. No formula.
- arXiv:2310.15474, Theorem 2: CCdeg Gr(2,n) = (2/n) binom(2n-2,n-1) - 1.
- Closest method: arXiv:2610.40891 (truncated Grassmannians), Theorem A. It decomposes the graph coordinate ring for ordinary
  Grassmannians by a truncated Cauchy formula. Step 2 is the skew analogue. A search of its text found no Pfaffian, spinor or multidegree
  formula. It must be cited as the closest earlier result.
- Four web searches found no formula for the spinor case.

## Open statement

arXiv:2505.17276, end of Section 6: "This begs the question of whether we can use Schubert calculus to find the total degrees of their
graphs and therefore explain the fifth row of
[... 1285 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T22:23:28

````
command:
cd /WORK/PC-9007725; cat notes_statement.md | head -150; echo ------; cat notes_literature.md | head -120
````

### TOOL RESULT  2026-12-25T22:23:28

````
# Brief: closed formula for CCdeg(S_+(2n))

## Exact statement
- T is a complex skew n x n matrix, m = n(n-1)/2, Pf(T_I) for even I (Pf of the empty set is 1, Pf(T_{ij}) = t_ij for i<j).
- Graph closure G_n in P^m x P^(2^(n-1)-1) of T -> ([1:T], [Pf(T_I)]). dim G_n = m. h1, h2 are the two hyperplane classes.
- c_{n,k} = integral over G_n of h1^k h2^(m-k). (The proposal writes this as a class of the wrong degree. State the correct version.)
- CC equations: (H psi)_I = lambda psi_I for |I| in {0,2}, H generic of size 2^(n-1), psi_I = Pf(T_I). CCdeg is the number of solutions
  (lambda, T), and it equals sum_k c_{n,k}.
- Question (proposal): "Determine an explicit closed-form formula (as an elementary, binomial, sum-over-tableaux/partitions, or
  generating-function expression in $n$, computable in polynomial time in $n$ — or prove exact formulas for every multidegree
  coefficient $c_{n,k}$ summing to it) for $\mathrm{CCdeg}(S_+(2n))$ for all integers $n \ge 4$, and prove it rigorously".
- Checks: 13, 98, 2572, 318118 for n = 4 to 7, c_{n,0} = m! prod_{k=1}^{n-1} (k-1)!/(2k-1)!, c_{n,m} = 1.

## Theorem to write up
r = floor(n/2), e = n-2r, E_N(a) = sum_{i<=N} a^i/i!, C_n = 1/prod_{k=1}^{n-1} k!.

    F_n(a) = C_n Pf[ (k-j) (j+k-1+2e)! E_{j+k+2e}(a) ]_{0<=j,k<=2r-1} = sum_k c_{n,k} a^(m-k)/(m-k)!
    CCdeg(S_+(2n)) = sum_k (m-k)! [a^(m-k)] F_n(a) = integral_0^infinity e^(-a) F_n(a) da

Example n = 4: F_4 = 2 E_1 E_5 - 2 E_2 E_4 + E_3^2. The top coefficient times 6! is 2 and the constant term is 1.

## Proof sketch (every step needs a full write-up)
1. Coordinate ring. On the chart where the first coordinates are 1, the (a,b) part of the bihomogeneous coordinate ring of G_n is
   V_{a,b} = span of (product of a sub-Pfaffians) x (polynomial of degree <= b in the t_ij). The constant 1 is a sub-Pfaffian. G_n is
   irreducible, so for large a, b: dim V_{a,b} = sum_k c_{n,k} a^(m-k) b^k / ((m-k)! k!) + lower order.
2. Decomposition. C[Skew_n] = Sym(Lambda^2) = sum over l = (l1>=...>=lr>=0) of S_L with L = (l1,l1,l2,l2,...), multiplicity free,
   S_L in degree |l| = sum l_i. The highest weight vector is f_l = prod_i p_i^(l_i - l_(i+1)), p_i the leading 2i x 2i Pfaffian.
   Claim: V_{a,b} is the sum of S_L over l with sum_i max(l_i - a, 0) <= b.
   - V_{a,b} is GL_n-stable, because the span of the 2i x 2i sub-Pfaffians is a copy of Lambda^(2i).
   - Contains: f_l is a product of l1 Pfaffians, one for each column of L. The column with index j has size 2 #{i : l_i >= j}. Keep the
     first a columns as Pfaffians (pad with 1 if l1 < a). The other columns multiply to a polynomial of degree sum_i max(l_i - a, 0) <= b.
   - Contained: a product of a Pfaffians is in the image of a tensor product of a exterior powers, so by Pieri its components S_M have at
     most a columns, M = (m1,m1,...), m1 <= a. Multiplying by degree j <= b gives only S_L with L containing M and |l| - |m| = j.
     Then sum max(l_i - a, 0) <= sum (l_i - m_i) = j <= b.
3. Volume. Weyl dimension: dim S_L has leading term C_n prod_{i<j}(l_i - l_j)^4 prod_i l_i^(2e). The factors inside a pair (l_i,l_i)
   are 1. The degree is 2r(r-1) + 2er, and adding r for the sum gives m. So the leading form of dim V_{a,b} is
   W(a,b) = C_n * integral over x1>=...>=xr>=0, sum max(x_i - a,0) <= b, of prod(x_i-x_j)^4 prod x_i^(2e) dx.
4. Laplace in b. integral_0^infinity e^(-b) W(a,b) db replaces b^k/k! by 1, so it equals F_n(a) = sum_k c_{n,k} a^(m-k)/(m-k)!.
   It also equals C_n times the ordered integral with weight w(x) = 1 on [0,a] and e^(-(x-a)) for x > a.
5. de Bruijn. prod_{i<j}(x_i-x_j)^4 = det[x_i^j, j x_i^(j-1)] (size 2r). Hence the ordered integral equals
   Pf[(k-j) M_{j+k-1+2e}], M_q = integral x^q w dx = q! E_{q+1}(a). (Integrate by parts, or expand e^(-(x-a)).)
6. CCdeg = total degree. Cite Theorem 28 of arXiv:2505.17276. A direct proof: the equations say that the m+1 coordinates (H psi)_*
   are proportional to xi = (1, t_ij). For fixed (xi, psi) this is m independent lin
[... 9293 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T22:23:31

````
command:
cd /WORK/PC-9007725; cat input/proposal_issue.md; cat input/proposal_comments.md; python3 -I -c "
import json;d=json.load(open('input/problem.json'));print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in d.items()})"; cat out/log.md out/sources.md; ls scripts runs dl; wc -l scripts/*
````

### TOOL RESULT  2026-12-25T22:23:31

````
# [New problem] What is the exact closed-form coupled cluster degree of the spinor variety S_+(2n) for all n ≥ 4 spin-orbitals?

### Field

Quantum chemistry; algebraic geometry (second-quantized Fock-space coupled cluster theory, nonlinear algebra)

### Statement

Let $n \ge 4$ be an integer representing the number of spin-orbitals, write $[n] = \{1, \dots, n\}$, and set $m := \binom{n}{2}$. Let $\mathrm{Skew}_n(\mathbb{C}) \cong \mathbb{C}^m$ denote the vector space of complex $n \times n$ skew-symmetric matrices $T = (t_{ij})_{1\le i,j\le n}$ ($t_{ji} = -t_{ij}$, $t_{ii} = 0$). For every subset $I \subseteq [n]$ of even cardinality, let $T_I$ be the $|I| \times |I|$ principal submatrix of $T$ indexed by $I$, and let $\operatorname{Pf}(T_I) \in \mathbb{C}[t_{ij} : 1 \le i < j \le n]$ be its Pfaffian (a homogeneous polynomial of degree $|I|/2$, with the convention $\operatorname{Pf}(T_\varnothing) = 1$ and $\operatorname{Pf}(T_{\{i,j\}}) = t_{ij}$ for $i < j$). There are $2^{n-1}$ even subsets of $[n]$.

Consider the affine sub-Pfaffian parametrization
$$\Phi_n : \mathbb{C}^m \longrightarrow \mathbb{P}^{2^{n-1}-1}, \qquad T \longmapsto \bigl[\operatorname{Pf}(T_I)\bigr]_{I \subseteq [n],\ |I|\text{ even}},$$
whose Zariski-closed image is the spinor variety $S_+(2n) \subset \mathbb{P}^{2^{n-1}-1}$ (one connected component of the orthogonal Grassmannian $\mathrm{OG}(n, 2n)$ of maximal isotropic $n$-planes in $\mathbb{C}^{2n}$, of dimension $m = \binom{n}{2}$). In second-quantized Fock-space coupled cluster theory (Sverrisdóttir, arXiv:2505.17276, Sec. 5, Theorem labeled `thm:spin`), $S_+(2n)$ is isomorphic to the truncation variety $V_{\{(2,0),(1,1),(0,2)\}}$ for any reference electron count $d$.

**Equivalent definitions of $\mathrm{CCdeg}(S_+(2n))$.**
1. **Algebraic / coupled-cluster equations.** For a generic complex $2^{n-1} \times 2^{n-1}$ matrix $H$ (indexed by even subsets $I \subseteq [n]$), let $\mathrm{CCdeg}(S_+(2n))$ be the number of isolated complex solutions $(\lambda, T) \in \mathbb{C} \times \mathbb{C}^m$ (counted with multiplicity) to the square polynomial system of $m + 1$ equations
$$\bigl(H\,\psi(T)\bigr)_I = \lambda\,\psi_I(T) \qquad \text{for all } I \subseteq [n] \text{ with } |I| \in \{0, 2\},$$
where $\psi_I(T) := \operatorname{Pf}(T_I)$ for every even $I \subseteq [n]$ (eliminating $\lambda = (H\psi(T))_\varnothing$ yields $m$ polynomial equations in $m$ unknowns $t_{ij}$).
2. **Graph multidegree (bidegree sum).** Let $\overline{\Gamma}_n \subset \mathbb{P}^m \times \mathbb{P}^{2^{n-1}-1}$ be the Zariski closure of the graph $\bigl\{([1:T],\, [\operatorname{Pf}(T_I)]_{I\text{ even}}) : T \in \mathrm{Skew}_n(\mathbb{C})\bigr\}$, an irreducible projective variety of dimension $m$. Write its cohomology class in $H^*(\mathbb{P}^m \times \mathbb{P}^{2^{n-1}-1}, \mathbb{Z}) = \mathbb{Z}[h_1, h_2]/(h_1^{m+1}, h_2^{2^{n-1}})$ as $[\overline{\Gamma}_n] = \sum_{k=0}^m c_{n,k}\, h_1^k h_2^{m-k}$ (so $c_{n,0} = \deg S_+(2n)$ and $c_{n,m} = 1$). Then $\mathrm{CCdeg}(S_+(2n)) = \sum_{k=0}^m c_{n,k}$ is the total degree (sum of multidegree coefficients) of $\overline{\Gamma}_n$.

**Question.** Determine an explicit closed-form formula (as an elementary, binomial, sum-over-tableaux/partitions, or generating-function expression in $n$, computable in polynomial time in $n$ — or prove exact formulas for every multidegree coefficient $c_{n,k}$ summing to it) for $\mathrm{CCdeg}(S_+(2n))$ for all integers $n \ge 4$, and prove it rigorously (for example via Schubert calculus, Segre classes of Pfaffian degeneracy loci, or toric degenerations).

### Best known result

Sverrisdóttir (arXiv:2505.17276v2, May 22, 2025, Sec. 5–7) identified the Fock-space truncation variety $V_{\{(2,0),(1,1),(0,2)\}}$ with the spinor variety $S_+(2n)$ (independent of $d$), proved that $\mathrm{CCdeg}(S_+(2n))$ equals the total degree of the graph of the sub-Pfaffian map (Sec. 6, extending Theorem 1 of Borovik–Sturmfels–Sverrisdóttir, J. Symb. Com
[... 9122 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T22:23:32

````
command:
cd /WORK/PC-9007725; P=/TOOLS/read_paper.py; python3 -I $P 2505.17276 --lines 1225-1320; python3 -I $P 2505.17276 --lines 1395-1455 | cut -c1-300; cat scripts/hilbert.py scripts/formula.py | head -220
````

### TOOL RESULT  2026-12-25T22:23:32

````
1225: 
 1226: $\displaystyle\exp{T(t_{\sigma})}e_{[d]}$
 1227: $\displaystyle=\sum_{\begin{subarray}{c}I\subseteq[n]\\
 1228: I\text{ even}\end{subarray}}(-1)^{\ell d+\sum_{i\in[d]\cap I}(i-1)}\operatorname{Pf}(T_{I})a_{i_{1}}\cdots a_{i_{\ell}}a_{i_{\ell+1}}^{\dagger}\cdots a_{i_{2k}}^{\dagger}a_{1}^{\dagger}\cdots a_{d}^{\dagger}1$
 1229: 
 1230: $\displaystyle=\sum_{\begin{subarray}{c}I\subseteq[n]\\
 1231: I\text{ even}\end{subarray}}\operatorname{Pf}(T_{I})e_{[d]\oplus I}.$
 1232: 
 1233: The reason we introduced the signed basis for $F$ is to cancel out the signs appearing when multiplying the exponential operator $\exp{T}(t_{\sigma})$ with the reference state $e_{[d]}$. We now see that the truncation variety is parametrized by the Pfaffians of a skew symmetric matrix $T$. This parameterizes the spinor variety for vector space $\mathbb{C}^{2n}$.
 1234: 
 1235: We notice the truncation variety $V_{\{(2,0),(1,1),(0,2)\}}\cong S_{+}$ does not depend on the number of base electrons $d$. It only depends on the number of orbitals $n$.
 1236: 
 1237: ## 6 The coupled cluster equations
 1238: 
 1239: The central problem in electronic structure theory is to solve the electronic Schrödinger equation
 1240: 
 1241: $H\psi=\lambda\psi,\quad\psi\in\mathcal{F}$
 1242: 
 1243: for an electronic system of interest. Here $H$ is a $2^{n}\times 2^{n}$ symmetric matrix associated with the electronic system, called the Hamiltonian . The solutions to the Schrödinger equation describe the stable states of our system; the eigenvalues $\lambda$ are the energies and the eigenvectors $\psi$ are the wave functions representing the probability amplitude of finding an electron at a particular location. The lowest eigenvalue and the corresponding eigenvector describe the ground state , which is the most stable arrangement of electrons in the system. The higher energy solutions are called excited states and they require energy input, such as from heat, electricity or light, to be observed. Hence, all solutions of the equation can be of interest.
 1244: 
 1245: For the sake of this paper, we will assume $H$ is a generic symmetric matrix of size $2^{n}\times 2^{n}$. For large $n$, solving the Schrödinger equation is infeasible. Coupled cluster theory describes a hierarchy of approximations for the solutions of the Schrödinger equation, using the truncation varieties introduced in Section 4 . We will now describe the construction of these approximation systems for a given truncation.
 1246: 
 1247: With that being said, let $\sigma$ be a proper subset of the truncation grid $\mathcal{G}$. We define $\psi_{\sigma}$ to be the projection of vector $\psi\in\mathcal{F}$ to coordinates with excitation level in $\sigma$. This is the projection of quantum states in $\mathcal{F}$ onto the subspace
 1248: 
 1249: $\mathcal{F}_{\sigma}=\operatorname{span}\{e_{J}:J\subseteq[n]\text{ and }(a(J),c(J))\in\sigma\cup\{(0,0)\}\}\subseteq\mathcal{F}.$
 1250: 
 1251: We approximate the Schrödinger equation by restricting to quantum states on the truncation variety and by relaxing the constraints of the eigenvalue equations; only the projections of $H\psi$ and $\psi$ onto $\mathcal{F}_{\sigma}$ need to be linearly dependent. In symbols:
 1252: 
 1253: $(H\psi)_{\sigma}=\lambda\psi_{\sigma},\quad\psi\in V_{\sigma}.$
 1254: 
 1255: (13)
 1256: 
 1257: These are called the unlinked coupled cluster (CC) equations truncated at level set $\sigma$. Two variants of the coupled cluster equations are commonly used in the theory, the linked and unlinked CC equations.
 1258: See [ 11 , Section 4] for the definition of the linked CC equations. By [ 12 , Theorem 5.11] the two formulations agree in all cases that appear in the computational chemistry literature, including CCS, CCD, CCSD and CCSDT [ 11 ] . The unlinked equations are more elegant from an algebraic point of view and its algebraic degree is lower, explaining our choice.
 1259: The coupled cluster equations for systems with a fi
[... 12438 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T22:26:35

````
command:
cd /WORK/PC-9007725; mkdir -p out/src out/runs
cat > out/verify.py <<'EOF'
"""Checks for the bidegrees c_{n,k} of the sub-Pfaffian graph and CCdeg(S_+(2n)).
Run: python3 -I verify.py      (python 3, numpy).  Exit code 0 only if every claim passes.
Numbers refer to proof.md.  Exact arithmetic: Fractions, integers, or integers modulo the prime P."""
import sys, json, random, itertools, time, os
from fractions import Fraction as Q
from math import factorial as f, comb
import numpy as np
P = 2**31 - 1
random.seed(20261225)
OK = {}
def report(n, ok, msg):
    OK[n] = OK.get(n, True) and bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", msg), flush=True)

# ---------------------------------------------------------------- formula (Theorem A and Theorem B)
def E(N, a): return sum(Q(a)**i / f(i) for i in range(N + 1))
def pfaffian(A):
    A = [r[:] for r in A]; n = len(A); res = Q(1)
    for s in range(0, n, 2):
        p = next((j for j in range(s + 1, n) if A[s][j] != 0), None)
        if p is None: return Q(0)
        if p != s + 1:
            A[p], A[s+1] = A[s+1], A[p]
            for r in A: r[p], r[s+1] = r[s+1], r[p]
            res = -res
        v = A[s][s+1]; res *= v
        for i in range(s + 2, n):
            for j in range(s + 2, n): A[i][j] -= (A[s][i]*A[s+1][j] - A[s][j]*A[s+1][i]) / v
    return res
def determinant(A):
    A = [r[:] for r in A]; n = len(A); res = Q(1)
    for s in range(n):
        p = next((i for i in range(s, n) if A[i][s] != 0), None)
        if p is None: return Q(0)
        if p != s: A[p], A[s] = A[s], A[p]; res = -res
        res *= A[s][s]
        for i in range(s + 1, n):
            c = A[i][s] / A[s][s]
            for j in range(s, n): A[i][j] -= c * A[s][j]
    return res
def interpolate(vals):                      # polynomial through (i, vals[i]), coefficient list
    m = len(vals) - 1; d = [Q(v) for v in vals]
    for i in range(1, m + 1):
        for j in range(m, i - 1, -1): d[j] = (d[j] - d[j-1]) / i
    p = [Q(0)]
    for i in range(m, -1, -1):
        q = [Q(0)] + p
        for j, x in enumerate(p): q[j] -= i * x
        q[0] += d[i]; p = q
    return p[:m+1]
def bideg(F, m): return [F[m-k] * f(m-k) for k in range(m + 1)]
def spinor(n, twist=None, extra=0):         # list c_{n,0..m};  twist, extra: used by the negative controls
    r, e, m = n//2, n % 2, comb(n, 2); tw = 2*e if twist is None else twist
    C = Q(1)
    for k in range(1, n): C /= f(k)
    vals = []
    for a in range(m + 1):
        Ea = [E(N, a) for N in range(4*r + tw + extra + 1)]
        vals.append(C * pfaffian([[Q(0) if j == k else (k-j)*f(j+k-1+tw)*Ea[j+k+tw+extra]
                                   for k in range(2*r)] for j in range(2*r)]))
    return bideg(interpolate(vals), m)
def grass(d, N):                            # bidegrees for the all-minors map of a p x q matrix
    p = min(d, N-d); q = N - p; s = q - p; m = p*q; C = Q(1)
    for k in range(1, p): C /= f(k)
    for i in range(1, p + 1): C /= f(q - i)
    vals = [C*determinant([[f(i+j+s)*E(i+j+s+1, a) for j in range(p)] for i in range(p)]) for a in range(m+1)]
    return bideg(interpolate(vals), m)

# ---------------------------------------------------------------- independent evaluation of the integral
def pmul(p, q):
    r = [Q(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q): r[i+j] += x*y
    return r
def spinor_by_expansion(n):                 # expand prod (x_i-x_j)^4 into monomials, integrate each one, no Pfaffian
    r, e, m = n//2, n % 2, comb(n, 2); poly = {(2*e,)*r: 1}
    for i in range(r):
        for j in range(i + 1, r):
            new = {}
            for mon, c in poly.items():
                for t in range(5):
                    M = list(mon); M[i] += t; M[j] += 4-t; M = tuple(M)
                    new[M] = new.get(M, 0) + c*comb(4, t)*(-1)**t
            poly = new
    groups = {}
    for mon, c in poly.items():
        key = tuple(sorted(mon)); groups[key] = groups.get(key, 0) + c
    F = [Q(0)]*(m+1)
    for mon, c in groups.items():
        if c == 0: continue
        t = [Q(c)]
        for q in mon:                       # int_0^a x^q dx + int_a^oo x^q e^{a-x} dx, term by term
            mom = [Q(f(q), f(i)) for i in range(q+1)] + [Q(1, q+1)]
            t = pmul(t, mom)
        for i, x in enumerate(t): F[i] += x
    C = Q(1, f(r))
    for k in range(1, n): C /= f(k)
    return bideg([C*x for x in F], m)

# ---------------------------------------------------------------- linear algebra modulo P
def rref(M):
    M = M % P; r = 0; piv = []
    for c in range(M.shape[1]):
        if r == M.shape[0]: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        p = nz[0] + r
        if p != r: M[[r, p]] = M[[p, r]]
        M[r, c:] = M[r, c:] * pow(int(M[r, c]), P-2, P) % P
        o = np.nonzero(M[:, c])[0]; o = o[o != r]
        if len(o): M[o, c:] = (M[o, c:] - M[o, c][:, None]*M[r, c:][None] % P) % P
        piv.append(c); r += 1
    return M[:r], piv
def rnd(): return random.randrange(P)

# ---------------------------------------------------------------- claim 1: Hilbert function of the graph
def dimS(l, n):                             # Weyl dimension of S_(l1,l1,l2,l2,...)
    L = [x for x in l for _ in (0, 1)] + [0]*(n % 2); a = b = 1
    for i in range(n):
        for j in range(i+1, n): a *= L[i]-L[j]+j-i; b *= j-i
    return a//b
def predicted(n, a, b):
    r = n//2
    return sum(dimS(l, n) for l in itertools.product(range(a+b, -1, -1), repeat=r)
               if all(l[i] >= l[i+1] for i in range(r-1)) and sum(max(x-a, 0) for x in l) <= b)
def pfmod(T, I):
    if not I: return 1
    return sum((-1)**(k-1)*T[I[0]][I[k]]*pfmod(T, I[1:k]+I[k+1:]) for k in range(1, len(I))) % P
def hilbert_rank(n, a, b, N):               # rank of V_{a,b} evaluated at N random points
    pts = []
    for _ in range(N):
        T = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1, n): T[i][j] = rnd()
        pts.append(T)
    pf = [np.array([pfmod(T, I) for T in pts], dtype=np.int64)
          for s in range(0, n+1, 2) for I in itertools.combinations(range(n), s)]
    lin = pf[:1+comb(n, 2)]; B = np.zeros((0, N), dtype=np.int64); buf = []
    def prod(ix, src):
        v = np.ones(N, dtype=np.int64)
        for i in ix: v = v*src[i] % P
        return v
    LB = [prod(ix, lin) for ix in itertools.combinations_with_replacement(range(len(lin)), b)]
    for ia in itertools.combinations_with_replacement(range(len(pf)), a):
        va = prod(ia, pf)
        for w in LB:
            buf.append(va*w % P)
            if len(buf) >= 2*N: B, _ = rref(np.vstack([B]+[np.array(buf)])); buf = []
    if buf: B, _ = rref(np.vstack([B, np.array(buf)]))
    return len(B)

# ---------------------------------------------------------------- claim 4: point counts, no representation theory
def poly_mul(p, q):
    r = {}
    for x, c in p.items():
        for y, d in q.items():
            z = tuple(i+j for i, j in zip(x, y)); r[z] = (r.get(z, 0) + c*d) % P
    return r
def pf_poly(T, I, one):
    if not I: return one
    r = {}
    for k in range(1, len(I)):
        for z, c in poly_mul(T[I[0], I[k]], pf_poly(T, I[1:k]+I[k+1:], one)).items(): r[z] = (r.get(z, 0) + (-1)**(k-1)*c) % P
    return r
def quotient_dim(eqs, v, D):
    """dim of F_P[x]/(eqs).  W is a space of ideal elements of degree <= D with x_i*(W cap P_{D-1}) in W.  If the codimensions
    in degrees <= D, D-1, D-2 agree, the multiplication maps are defined and commute, and this number is the dimension."""
    mons = sorted((x for x in itertools.product(range(D+1), repeat=v) if sum(x) <= D), key=lambda x: (-sum(x), x))
    ix = {x: i for i, x in enumerate(mons)}; deg = np.array([sum(x) for x in mons])
    shift = np.array([[ix.get(tuple(x[j]+(j == i) for j in range(v)), -1) for x in mons] for i in range(v)])
    rows = []
    for e in eqs:
        r = np.zeros(len(mons), dtype=np.int64)
        for x, c in e.items(): r[ix[x]] = c
        rows.append(r)
    W, piv = rref(np.array(rows)); done = set()
    while True:
        new = []
        for r, c in zip(W, piv):
            if deg[c] <= D-1:
                key = r.tobytes()
                if key in done: continue
                done.add(key); s = np.nonzero(r)[0]
                for i in range(v):
                    w = np.zeros(len(mons), dtype=np.int64); w[shift[i][s]] = r[s]; new.append(w)
        if not new: break
        W2, piv2 = rref(np.vstack([W, np.array(new)]))
        if len(piv2) == len(piv): break
        W, piv = W2, piv2
    pd = deg[piv]
    N = [int((deg <= t).sum() - (pd <= t).sum()) for t in (D, D-1, D-2)]
    return N[0] if N[0] == N[1] == N[2] else None
def slice_count(n, k):
    """c_{n,k}: k random affine linear conditions on T and m-k random linear conditions on the vector of all sub-Pfaffians."""
    m = comb(n, 2); v = m-k
    if v == 0: return 1
    one = {(0,)*v: 1}; unit = [tuple(int(i == j) for j in range(v)) for i in range(v)]
    pairs = list(itertools.combinations(range(n), 2)); T = {}
    for p in pairs:                         # random affine v-dimensional subspace of the T-space
        T[p] = {(0,)*v: rnd()}
        for u in unit: T[p][u] = rnd()
    pf = [pf_poly(T, I, one) for s in range(0, n+1, 2) for I in itertools.combinations(range(n), s)]
    M = np.array([[rnd() for _ in pf] for _ in range(v)], dtype=np.int64)
    M = rref(M[:, ::-1].copy())[0][:, ::-1]   # row operations only: lowers degrees, same solutions
    eqs = []
    for r in M:
        e = {}
        for c, p in zip(r.tolist(), pf):
            for x, d in p.items(): e[x] = (e.get(x, 0) + c*d) % P
        eqs.append({x: d for x, d in e.items() if d})
    # equations that are affine linear after the reduction are used to eliminate variables
    lin = [e for e in eqs if max(map(sum, e)) <= 1]; rest = [e for e in eqs if max(map(sum, e)) > 1]
    if lin:
        A, piv = rref(np.array([[e.get(u, 0) for u in unit] + [e.get((0,)*v, 0)] for e in lin], dtype=np.int64))
        free = [i for i in range(v) if i not in piv]; w = len(free); sub = {}
        for t, i in enumerate(free): sub[i] = {tuple(int(t == j) for j in range(w)): 1}
        for r, i in zip(A.tolist(), piv):
            sub[i] = {(0,)*w: -r[v] % P}
            for t, j in enumerate(free): sub[i][tuple(int(t == s) for s in range(w))] = -r[j] % P
        out = []
        for e in rest:
            g = {}
            for x, c in e.items():
                q = {(0,)*w: c}
                for i, h in enumerate(x):
                    for _ in range(h): q = poly_mul(q, sub[i])
                for y, d in q.items(): g[y] = (g.get(y, 0) + d) % P
            out.append({y: d for y, d in g.items() if d})
        rest, v = out, w
    for D in range(max(max(map(sum, e)) for e in rest) + 1, 12):
        N = quotient_dim(rest, v, D)
        if N is not None: return N
    return None

# univariate polynomials modulo P, for the direct solution of the CC equations with n = 4
def utrim(p):
    p = [x % P for x in p]
    while p and p[-1] == 0: p.pop()
    return p
def uadd(p, q, s=1):
    L = max(len(p), len(q)); return utrim([(p[i] if i < len(p) else 0) + s*(q[i] if i < len(q) else 0) for i in range(L)])
def umul(p, q):
    r = [0]*max(len(p)+len(q)-1, 0)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] = (r[i+j] + x*y) % P
    return utrim(r)
def udivmod(p, q):
    p = p[:]; inv = pow(q[-1], P-2, P); out = [0]*max(len(p)-len(q)+1, 0)
    for i in range(len(p)-len(q), -1, -1):
        c = p[i+len(q)-1]*inv % P; out[i] = c
        for j, y in enumerate(q): p[i+j] = (p[i+j] - c*y) % P
    return utrim(out), utrim(p)
def ugcd(p, q):
    while q: p, q = q, udivmod(p, q)[1]
    return p
def cc_direct_n4():
    """(H psi)_I = lambda psi_I, |I| in {0,2}, H random 8 x 8, psi = (1, t, q), q = Pf(T).  For given lambda the six equations
    give t as an affine function of q, the equation for the empty set gives q, and q = Pf(t) is one polynomial in lambda."""
    A = [[rnd() for _ in range(6)] for _ in range(6)]; b = [rnd() for _ in range(6)]; c = [rnd() for _ in range(6)]
    h0, h, h1 = rnd(), [rnd() for _ in range(6)], rnd()
    I6 = [[int(i == j) for j in range(6)] for i in range(6)]      # Faddeev-LeVerrier: adj(x-A) = sum x^(5-j) B_j
    B = [I6]; ch = [1]
    for j in range(1, 7):
        AB = [[sum(A[i][k]*B[-1][k][l] for k in range(6)) % P for l in range(6)] for i in range(6)]
        cj = -sum(AB[i][i] for i in range(6))*pow(j, P-2, P) % P; ch.append(cj)
        B.append([[(AB[i][l] + cj*I6[i][l]) % P for l in range(6)] for i in range(6)])
    chi = utrim(ch[::-1])
    app = lambda w: [utrim([sum(B[5-d][i][k]*w[k] for k in range(6)) % P for d in range(6)]) for i in range(6)]
    U, V = app(b), app(c)                                          # t = (U + q V)/chi
    dot = lambda W: utrim([sum(h[i]*(W[i][d] if d < len(W[i]) else 0) for i in range(6)) for d in range(6)])
    Nq = uadd(uadd(umul([0, 1], chi), umul([h0], chi), -1), dot(U), -1)
    Dq = uadd(umul([h1], chi), dot(V))                             # q = Nq/Dq
    W = []
    for i in range(6):
        w, rem = udivmod(uadd(umul(U[i], Dq), umul(V[i], Nq)), chi)
        if rem: return None
        W.append(w)                                                # t = W/Dq, order 01 02 03 12 13 23
    pf = uadd(uadd(umul(W[0], W[5]), umul(W[1], W[4]), -1), umul(W[2], W[3]))
    R = uadd(umul(Nq, Dq), pf, -1); dR = utrim([i*x for i, x in enumerate(R)][1:])
    if len(ugcd(R, dR)) != 1 or len(ugcd(R, Dq)) != 1 or len(ugcd(R, chi)) != 1: return None
    return len(R) - 1

# ================================================================ run
def main():
    t0 = time.time()
    # claim 1
    good = True; tests = [(2,2,2),(3,1,1),(3,2,2),(4,1,1),(4,2,1),(4,1,2),(4,2,2),(4,3,1),(4,1,3),(5,1,1),(5,2,1),(5,1,2),(6,1,1)]
    for n, a, b in tests:
        want = predicted(n, a, b); got = hilbert_rank(n, a, b, want + 15); good &= got == want
        print("   dim V_{%d,%d}, n=%d: rank %d, formula %d" % (a, b, n, got, want))
    report(1, good, "graph ring dimensions, %d cases, rank at random points mod %d" % (len(tests), P))
    # claim 2
    table = {n: spinor(n) for n in range(2, 13)}; good = True
    for n, c in table.items():
        m = comb(n, 2); deg = Q(f(m))
        for k in range(1, n): deg *= Q(f(k-1), f(2*k-1))
        good &= all(x.denominator == 1 and x > 0 for x in c) and c[0] == deg and c[m] == 1
        good &= all(c[k]*c[k] >= c[k-1]*c[k+1] for k in range(1, m))   # bidegrees of a variety are log-concave
    report(2, good, "n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1")
    good = all(spinor_by_expansion(n) == table[n] for n in range(2, 9))
    report(2, good, "n=2..8: the Pfaffian equals the term by term integral")
    cert = {str(n): [str(x) for x in c] for n, c in table.items()}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bidegrees.json")
    if "--write" in sys.argv: json.dump(cert, open(path, "w"), indent=0)
    report(2, json.load(open(path)) == cert, "the table bidegrees.json agrees")
    # claim 3
    tot = {n: int(sum(c)) for n, c in table.items()}
    report(3, [tot[n] for n in (4,5,6,7)] == [13, 98, 2572, 318118], "CCdeg = 13, 98, 2572, 318118 for n = 4..7 (published values)")
    for n in range(8, 13): print("   CCdeg(S_+(%d)) = %d" % (2*n, tot[n]))
    d = [cc_direct_n4() for _ in range(3)]
    report(3, d == [13]*3, "CC equations for n=4 solved by elimination: %s distinct solutions" % d)
    # claim 4
    good = True
    for n, ks in ((3, range(4)), (4, range(7)), (5, range(11)), (6, range(9, 16))):
        got = [slice_count(n, k) for k in ks]; want = [int(table[n][k]) for k in ks]; good &= got == want
        print("   n=%d, k=%d..%d: counted %s, formula %s" % (n, ks[0], ks[-1], got, want), flush=True)
    report(4, good, "bidegrees counted as numbers of points of random linear sections")
    # claim 5
    good = all(sum(grass(2, N)) == Q(2, N)*comb(2*N-2, N-1) - 1 for N in range(3, 13))
    good &= sum(grass(3, 6)) == 250 and sum(grass(3, 7)) == 2883
    good &= all(grass(1, N) == [1]*N for N in range(2, 7))
    good &= all(x.denominator == 1 for d, N in ((3, 8), (4, 8), (4, 9), (5, 10)) for x in grass(d, N))
    report(5, good, "minors: CCdeg Gr(2,N) for N=3..12, Gr(3,6)=250, Gr(3,7)=2883. New: Gr(3,8)=%d, Gr(4,8)=%d"
           % (sum(grass(3, 8)), sum(grass(4, 8))))
    # negative controls
    bad = [int(sum(spinor(5, twist=0))) == 98 if sum(spinor(5, twist=0)).denominator == 1 else False,
           sum(spinor(4, extra=1)) == 13, sum(spinor(6, extra=-1)) == 2572,
           hilbert_rank(4, 1, 2, 200) == predicted(4, 2, 1), slice_count(4, 4) == table[4][4] + 1]
    print("NEGATIVE CONTROLS (wrong weight, wrong truncation, swapped (a,b), shifted count): %s"
          % ("all rejected" if not any(bad) else "NOT REJECTED"))
    ok = all(OK.values()) and not any(bad) and sorted(OK) == [1, 2, 3, 4, 5]
    print("ALL CLAIMS PASS" if ok else "FAILURE", "(%.0f s)" % (time.time()-t0))
    sys.exit(0 if ok else 1)
main()
EOF
python3 -c "import numpy,sys;print(sys.version,numpy.__version__)"; cd out; time OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py --write > runs/first.log 2>&1; tail -50 runs/first.log | cut -c1-300
````

### TOOL CALL WebSearch  2026-12-25T22:26:36

````
query:
coupled cluster degree spinor variety formula Pfaffian bidegrees graph sub-Pfaffians generating function

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T22:26:37

````
query:
coupled cluster degree Grassmannian Gr(d,n) closed formula d≥3 determinant multidegrees all minors map volume truncated Cauchy

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T22:26:38

````
query:
zero locus of a section of vector bundle top Chern class number of zeros lecture notes intersection theory "top Chern class" generic section pdf

mode:
standard
````

### TOOL RESULT  2026-12-25T22:26:40

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4

real	0m4.955s
user	0m4.455s
sys	0m0.496s
   dim V_{2,2}, n=2: rank 5, formula 5
   dim V_{1,1}, n=3: rank 10, formula 10
   dim V_{2,2}, n=3: rank 35, formula 35
   dim V_{1,1}, n=4: rank 34, formula 34
   dim V_{2,1}, n=4: rank 111, formula 111
   dim V_{1,2}, n=4: rank 105, formula 105
   dim V_{2,2}, n=4: rank 287, formula 287
   dim V_{3,1}, n=4: rank 293, formula 293
   dim V_{1,3}, n=4: rank 266, formula 266
   dim V_{1,1}, n=5: rank 111, formula 111
   dim V_{2,1}, n=5: rank 637, formula 637
   dim V_{1,2}, n=5: rank 511, formula 511
   dim V_{1,1}, n=6: rank 341, formula 341
CLAIM 1: PASS  graph ring dimensions, 13 cases, rank at random points mod 2147483647
CLAIM 2: PASS  n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1
CLAIM 2: PASS  n=2..8: the Pfaffian equals the term by term integral
CLAIM 2: PASS  the table bidegrees.json agrees
CLAIM 3: PASS  CCdeg = 13, 98, 2572, 318118 for n = 4..7 (published values)
   CCdeg(S_+(16)) = 226743809
   CCdeg(S_+(18)) = 1089767949616
   CCdeg(S_+(20)) = 40339700037836482
   CCdeg(S_+(22)) = 12916392928243032507254
   CCdeg(S_+(24)) = 39666034704240106859748418525
CLAIM 3: PASS  CC equations for n=4 solved by elimination: [13, 13, 13] distinct solutions
Traceback (most recent call last):
  File "/WORK/PC-9007725/out/verify.py", line 335, in <module>
    main()
  File "/WORK/PC-9007725/out/verify.py", line 316, in main
    got = [slice_count(n, k) for k in ks]; want = [int(table[n][k]) for k in ks]; good &= got == want
           ^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9007725/out/verify.py", line 231, in slice_count
    for D in range(max(max(map(sum, e)) for e in rest) + 1, 12):
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: max() iterable argument is empty
````

### TOOL RESULT  2026-12-25T22:26:46

````
Web search results for query: "coupled cluster degree Grassmannian Gr(d,n) closed formula d≥3 determinant multidegrees all minors map volume truncated Cauchy"

Links: [{"title":"Coupled Cluster Degree of the Grassmannian","url":"https://ar5iv.labs.arxiv.org/html/2310.15474"},{"title":"www.kurims.kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1897-07.pdf"},{"title":"Degree Formula for Grassmann Bundles","url":"https://ar5iv.arxiv.org/html/1504.03400"},{"title":"Degree Formula for Grassmann Bundles","url":"https://ar5iv.labs.arxiv.org/html/1504.03400"},{"title":"www.stat.uchicago.edu","url":"https://www.stat.uchicago.edu/~lekheng/work/degree.pdf"},{"title":"The Two Lives of the Grassmannian","url":"https://arxiv.org/pdf/2401.03684"},{"title":"uchicago.edu","url":"https://galton.uchicago.edu/~lekheng/work/degree.pdf"},{"title":"Degree Formula for Grassmann Bundles","url":"https://arxiv.org/pdf/1504.03400"},{"title":"Maximum Likelihood Estimation on the Grassmannian of Lines","url":"https://arxiv.org/pdf/2607.19593"},{"title":"Degree of the Grassmannian as an affine variety","url":"https://arxiv.org/pdf/2405.05128"}]

The search found a closed formula for the d = 2 case, but nothing for the d ≥ 3 coupled cluster (CC) degree, multidegrees, or a truncated Cauchy connection.

- **CC degree, d = 2:** The first result is the paper "Coupled Cluster Degree of the Grassmannian" (arXiv 2310.15474). It defines the CC degree as the degree of a graph of the map sending a d×(n−d) matrix to all its maximal minors, and it proves a closed formula for Gr(2,n) that was conjectured earlier. The result is 2/n·C(2n−2, n−1) − 1. The proof relies on a Gröbner basis, and the paper's d ≥ 3 coverage did not appear in the excerpt.
- **Related degree formulas:** Lim and Ye's paper on the degree of the Grassmannian as an affine variety (arXiv 2405.05128) gives a closed combinatorial formula for a different embedding, the projection Grassmannian in symmetric matrices. Its main result is stated for k ≤ n/2 in the excerpt. The "Two Lives of the Grassmannian" paper (arXiv 2401.03684) notes that the same authors give closed formulas for the degree when d = 3, 4 for that projection Grassmannian. These are not the CC degree.
- **Plücker degree and Grassmann bundles:** The classical degree of Gr(d,r) in the Plücker embedding, and a Schur-polynomial push-forward formula for Grassmann bundles (Kaji–Terasoma, arXiv 1504.03400), are also in the results. They do not address the CC degree.

Nothing in these results mentions multidegrees of the CC graph or a truncated Cauchy formula. A follow-up search aimed at the CC degree paper's full text, or at its d ≥ 3 conjectures, would be the next step.


````

### TOOL RESULT  2026-12-25T22:26:47

````
Web search results for query: "coupled cluster degree spinor variety formula Pfaffian bidegrees graph sub-Pfaffians generating function"

Links: [{"title":"Algebraic Varieties in Second Quantization","url":"https://arxiv.org/html/2505.17276v1"},{"title":"Algebraic Varieties in Second Quantization","url":"https://arxiv.org/pdf/2505.17276"},{"title":"Frobenius--Tschirnhausen ampleness","url":"https://arxiv.org/pdf/2608.11304"},{"title":"Symmetry, Integrability and Geometry: Methods and Applications","url":"https://www.emis.de/ft/24772"},{"title":"Semiorthogonal decompositions in algebraic geometry","url":"https://arxiv.org/pdf/1404.3143"},{"title":"Four-Electron Model Unlocks New Algebraic Relationships","url":"https://quantumzeitgeist.com/four-electron-model-unlocks-algebraic-relationships/"},{"title":"Symmetry, Integrability and Geometry: Methods and Applications","url":"https://arxiv.org/pdf/1903.01228"},{"title":"Double cluster swapping for spin models: Pfaffian relations and sharpness · Pith","url":"https://pith.science/paper/2609.01362"},{"title":"Algebraic Varieties in Second Quantization","url":"https://epubs.siam.org/doi/abs/10.1137/25M1762956?af=R"}]

The search didn't turn up an explicit formula for the coupled cluster (CC) degree of spinor varieties, nor a generating function or bidegree result for sub-Pfaffians. The closest material is a 2025 paper, "Algebraic Varieties in Second Quantization," which treats the spinor variety as a truncation variety.

- **Spinor variety and Pfaffians:** The paper says the spinor variety is parametrized by Pfaffians of a skew-symmetric matrix, and that it also arises as a Fock space truncation variety. In Theorem 23 we show that the spinor variety, which is parametrized by Pfaffians of a skew-symmetric matrix, also appears as a Fock space truncation variety.
- **CC degree defined:** This number is an invariant of the truncation variety, called the CC degree.
- **Link to graph degree:** The paper states that the CC degree of the spinor variety S+ is the total degree of the graph of the map, but the search snippet cuts off before the map is given. It also says the authors classify when the CC degree coincides with the degree of the graph of the exponential parametrization, including for the spinor variety. Furthermore, we classify all cases in which their coupled cluster degree coincides with the degree of the graph of the exponential parametrization—most notably for singleton truncations such as CCD and for the Schubert-like truncation varieties such as the Grassmannian, flag variety, and the spinor variety.
- **Computation:** The authors say they numerically calculate the CC degrees of Fl(d-1,d,d+1,n) and the spinor variety in small cases using HomotopyContinuation.jl, which suggests there is no closed formula in that paper, at least in the snippets I saw.
- **Sub-Pfaffians:** A separate source notes that the ideal of the spinor variety is generated in degree two by Kostant's theorem, it follows that all the algebraic relations between sub-Pfaffians are generated by quadratic relations. This concerns defining equations, not CC degrees.

To get the formula or generating function you're after, the full text of arXiv 2505.17276 is the place to check, especially the section on the spinor variety and its graph degree. A follow-up search on the exact graph-degree formula for S+ would also help.


````

### TOOL RESULT  2026-12-25T22:26:47

````
Web search results for query: "zero locus of a section of vector bundle top Chern class number of zeros lecture notes intersection theory "top Chern class" generic section pdf"

Links: [{"title":"hu-berlin.de","url":"https://www.mathematik.hu-berlin.de/~kraemeth/old-stuff/intersection/Notes.pdf"},{"title":"people.math.harvard.edu","url":"https://people.math.harvard.edu/%7Edafr/M392C-2012/Notes/lecture8.pdf"},{"title":"Virtual classes for hypersurfaces via two-periodic complexes","url":"https://arxiv.org/pdf/1811.12298"},{"title":"ucsd.edu","url":"https://math.ucsd.edu/sites/math.ucsd.edu/files/undergrad/honors-program/honors-theses/2022-2023/PaulAndrewThesis.pdf"},{"title":"alggeom 2002 c10","url":"https://agag-gathmann.math.rptu.de/class/alggeom-2002/alggeom-2002-c10.pdf"},{"title":"Virtual Fundamental Classes of Zero Loci","url":"https://arxiv.org/pdf/math/0006116"},{"title":"Multilinear Hyperquiver Representations","url":"https://arxiv.org/pdf/2305.05622"},{"title":"Virtual Class of Zero Loci and Mirror Theorems","url":"https://arxiv.org/pdf/math/0307386"},{"title":"Lectures on complex geometry, Calabi-Yau manifolds and toric geometry","url":"https://arxiv.org/pdf/hep-th/0702063"},{"title":"The number of singular vector tuples and uniqueness of best rank one approximation of tensors","url":"https://arxiv.org/pdf/1210.8316"}]

The search turned up several sources that connect the top Chern class to zero loci. The most direct statement of the result is in a set of lecture notes on algebraic geometry, and a few others cover the same ground.

- **Core fact:** The top Chern class of a rank-r bundle can be read as the locus where a section vanishes. Gathmann's notes make this point for algebraic geometry, noting that the top Chern class has an additional geometric interpretation as the zero locus of a section.
- **Counting points:** When the rank equals the dimension, the top Chern number gives a count. One paper on tensor approximation states that for a generic section in this case, the zero set is a collection of ν(E) simple points, where ν(E) is the top Chern number of E. That paper also assumes the bundle has enough global sections (the "almost generated" condition from a related paper, which relates zeros of a generic section to the top Chern class only when the vector bundle is "almost generated").
- **Transversality:** A third source (on virtual classes) explains that if a section transverse to the zero section exists, the fundamental class of its zero locus equals the Euler class e(E), which is the top Chern class in A_{n-r}(X).
- **Topological check:** The hep-th lecture notes state that the top Chern class is represented by the zeros of a single section of E, and for the tangent bundle the integral of c_m gives the Euler characteristic.
- **Application:** A UCSD honors thesis uses this interpretation to compute the number of lines on smooth cubic surfaces in P3, so it is a good worked example to look at.

I didn't find a single lecture-note PDF that treats this exact result from start to finish. The Gathmann chapter (Chern classes, Chapter 10) and the UCSD thesis are the closest matches for a self-contained treatment. The Harvard and Berlin notes cover Chern classes and intersection theory in general but weren't clearly about zero loci in the results I saw.


````

### TOOL CALL Bash  2026-12-25T22:26:54

````
command:
cd /WORK/PC-9007725/out; python3 - <<'EOF'
s=open('verify.py').read()
s=s.replace("""        rest, v = out, w
""","""        rest, v = out, w
        if v == 0 and not rest: return 1
""")
s=s.replace("(6, range(9, 16))","(6, range(8, 16))")
open('verify.py','w').write(s)
EOF
(time OMP_NUM_THREADS=1 timeout 1500 python3 -I verify.py) > runs/first.log 2>&1; tail -18 runs/first.log | cut -c1-300
P=/TOOLS/read_paper.py
python3 -I $P 1210.8316 --grep "simple" | cut -c1-500 | head -20
mkdir -p ../dl/gath; curl -sL -A "Mozilla/5.0 (compatible; generic-research-client)" -o ../dl/gath/c10.pdf https://agag-gathmann.math.rptu.de/class/alggeom-2002/alggeom-2002-c10.pdf; pdftotext -layout ../dl/gath/c10.pdf ../dl/gath/c10.txt; grep -n -i "zero locus\|zeros of\|top chern" ../dl/gath/c10.txt | head -20
````

### TOOL CALL Bash  2026-12-25T22:26:55

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2610.40891 --lines 43-110 | cut -c1-900; python3 -I $P 1308.0582 --lines 985-1010 | cut -c1-700; python3 -I $P 1911.00118 --lines 262-292 | cut -c1-700
````

### TOOL CALL WebSearch  2026-12-25T22:26:56

````
query:
ChemRxiv 2026 survey coupled cluster degree Grassmannian closed form d ≥ 3 open problem algebraic geometry quantum chemistry

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T22:26:56

````
query:
github.io OR zenodo "coupled cluster degree" spinor variety closed formula proof bidegrees Pfaffian 2026

mode:
extended
````

### TOOL RESULT  2026-12-25T22:28:54

````
Command did not complete within its 120s timeout and was moved to the background (ID: bdqe1j8pv). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9007725/out; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL RESULT  2026-12-25T22:28:54

````
43: ## 1. Introduction
   44: 
   45: Classical Grassmann varieties play an important role in various fields of
   46: mathematics [ Fu97 , H92 , MS74 ] due to a vast number of connections and
   47: applications. In particular, their geometric and topological
   48: properties are closely related to the representation theory of $\mathfrak{gl}_{n}$ and
   49: can be described via deep and beautiful combinatorics. The goal of this paper is to
   50: extend the algebraic and geometric constructions to the larger family of truncated
   51: Grassmannians.
   52: 
   53: Let $V$ be an $n$-dimensional complex vector space with a basis $\{v_{i}\}_{i=1}^{n}$.
   54: We fix $d<n$. To simplify notation, we always assume that $d\leq n-d$.
   55: The classical Grassmann variety $\mathrm{Gr}_{d}(V)$
   56: admits the Plücker embedding into the projective space ${\mathbb{P}}(\bigwedge^{d}V)$.
   57: The wedge power $\bigwedge^{d}V$ is isomorphic to the $d$-th fundamental representation
   58: $V_{\omega_{d}}$; in particular, the highest weight vector is equal to the wedge product
   59: $v_{1}\wedge\dots\wedge v_{d}$ of the first $d$ basis vectors of $V$.
   60: 
   61: We define the degree of a wedge monomial in the $v_{i}$ to be
   62: the number of indices larger than $d$. This degree coincides with the
   63: PBW degree which counts how far a vector is from the highest weight vector [ FFL11 , Fe12 , Fe23 ] .
   64: For each $r=0,\dots,d$, we define the space $V^{r}=V_{\omega_{d}}^{r}$ as the
   65: quotient of $V_{\omega_{d}}$ by the span of all wedge monomials of degree larger than $r$.
   66: In particular, $V^{0}$ is one-dimensional and $V^{d}$ coincides with $V_{\omega_{d}}$.
   67: One easily sees that all $V^{r}$ are acted upon by the maximal parabolic
   68: subalgebra ${\mathfrak{p}}^{-}_{d}\subset\mathfrak{gl}(V)$ and that all $V^{r}$ are cyclic with respect to the
   69: abelian radical ${\mathfrak{a}}_{d}\subset{\mathfrak{p}}^{-}_{d}$. The parabolic subalgebra ${\mathfrak{p}}_{d}^{-}$ contains the
   70: direct sum $\mathfrak{gl}(V_{d})\oplus\mathfrak{gl}(V_{n-d})$, where $V=V_{d}\oplus V_{n-d}$ is the direct sum
   71: decomposition into the span of the first $d$ and the last $n-d$ basis vectors.
   72: 
   73: The truncated Grassmannian $\mathrm{Gr}^{r}\subset{\mathbb{P}}(V^{r})$
   74: is defined as the closure of the $\exp({\mathfrak{a}}_{d})$-orbit passing through the highest weight
   75: line $[v^{r}]$ [ FO24 , Fe26 ] . Truncated Grassmannians are closely related to the partial versions of spaces
   76: of complete collineations [ L88 , MMMSV24 , Vain84 , Th99 ] and are useful for the study of coupled cluster theory [ FSS25 , FGNP26 , Sv25 ] and
   77: blow-ups along Schubert varieties [ BS25 , Fa26 , FW25 , Fe26 ] .
   78: 
   79: Clearly, the varieties $\mathrm{Gr}^{r}$ are acted upon by the $d$-th maximal parabolic subgroup of $GL_{n}$.
   80: We introduce the complete truncated Grassmannian
   81: $\mathrm{Gr}^{[d]}$ as the closure of the $\exp({\mathfrak{a}}_{d})$-orbit of the product of highest weight lines inside the
   82: product of all truncated Grassmannians $\mathrm{Gr}^{r}$, $1\leq r\leq d$. Our first goal is
   83: to study its coordinate ring.
   84: 
   85: Let ${\bf m}=(m_{1},\dots,m_{d})$ be a collection of nonnegative integers.
   86: Recall that a cyclic tensor product $M_{1}\odot M_{2}$ of two cyclic modules of a Lie algebra ${\mathfrak{a}}$
   87: is the $\mathrm{U}({\mathfrak{a}})$-span of the tensor product of cyclic vectors inside $M_{1}\otimes M_{2}$.
   88: Our central algebraic
   89: object of study is the cyclic tensor product $V_{\bf m}$:
   90: 
   91: $V_{\bf m}=(\underbrace{V^{1}\odot\dots\odot V^{1}}_{m_{1}})\odot\dots\odot(\underbrace{V^{d}\odot\dots\odot V^{d}}_{m_{d}}).$
   92: 
   93: The direct sum $\bigoplus_{{\bf m}}V_{\bf m}^{*}$ admits a natural structure of an associative
   94: commutative algebra generated by the dual spaces $(V^{r})^{*}$, $1\leq r\leq d$.
   95: If all $m
[... 6212 more characters cut ...]
````

### TOOL RESULT  2026-12-25T22:29:00

````
Web search results for query: "ChemRxiv 2026 survey coupled cluster degree Grassmannian closed form d ≥ 3 open problem algebraic geometry quantum chemistry"

Links: [{"title":"8 September 2026 On Coupled Cluster Theory and Beyond Mohsen Doust Mohammadi","url":"https://chemrxiv.org/doi/pdf/10.26434/chemrxiv.15008507/v1"},{"title":"On the Coupled Cluster Doubles Truncation Variety of Four Electrons","url":"https://arxiv.org/pdf/2602.16580"},{"title":"Integrating Coupled-Cluster Theory within AI Workflows for Accurate Molecular Geometries","url":"https://chemrxiv.org/doi/full/10.26434/chemrxiv.15004259/v1"},{"title":"From Generic to Real: Symmetry-Induced Degeneracy in the Coupled Cluster Doubles Solution Landscape","url":"https://chemrxiv.org/doi/full/10.26434/chemrxiv.15012806/v1"},{"title":"A robust and efficient solver for coupled cluster equations","url":"https://arxiv.org/pdf/2608.06669"},{"title":"Coupled cluster theory for multireference and open-shell molecules","url":"https://arxiv.org/pdf/2610.07440"},{"title":"Coupled Cluster Amplitude Extrapolation in Geometry Optimization","url":"https://arxiv.org/pdf/2610.09151"},{"title":"Variational coupled cluster for ground and excited states","url":"https://arxiv.org/pdf/2106.11305"},{"title":"Coupled cluster method tailored with quantum computing","url":"https://arxiv.org/pdf/2312.11012"}]

The most relevant hit is a ChemRxiv preprint, "On Coupled Cluster Theory and Beyond" by Mohsen Doust Mohammadi, dated 8 September 2026. It frames coupled cluster as a truncated eigenvalue problem on a projective variety that generalizes the Grassmannian, and it lists the open problem as number 6.14. Its text refers to a computable "CC degree" that counts solutions, and it links the Grassmannian Gr(d, n) with d ≥ 3 to a reference, [19]. The excerpt does not show a closed formula for that degree, so I can't confirm the closed-form question from it.

A reference list in a 2026 arXiv paper (arXiv:2602.16580) points to Borovik, Sturmfels, and Sverrisdóttir's "Coupled cluster degree of the Grassmannian," published in the Journal of Symbolic Computation in 2025. That may be the source of the [19] citation, but the search only shows it as a bibliography entry, not its contents.

The other results were not relevant: they cover CCSD gradients, solver methods, and multireference approaches, and none addresses the Grassmannian degree. I ran one search, so the closed-form status for d ≥ 3 is still unverified. The next step would be to open the ChemRxiv preprint and the Borovik–Sturmfels–Sverrisdóttir paper directly.


````

### TOOL RESULT  2026-12-25T22:29:00

````
Web search results for query: "github.io OR zenodo "coupled cluster degree" spinor variety closed formula proof bidegrees Pfaffian 2026"

Links: [{"title":"Coupled Cluster Degree of the Grassmannian","url":"https://arxiv.org/html/2310.15474v2"},{"title":"GitHub - CXY-one/cc-truncation-geometry: Algebraic geometry of coupled-cluster truncation varieties, with exact CC degrees, spin-adapted counts, reproducible Python certificates and Lean 4 checks. · GitHub","url":"https://github.com/CXY-one/cc-truncation-geometry"},{"title":"Algebraic Geometry for Spin-Adapted Coupled Cluster Theory","url":"https://arxiv.org/pdf/2601.16646"},{"title":"Algebraic Varieties in Second Quantization","url":"https://arxiv.org/pdf/2505.17276"},{"title":"arXiv:2310.15474v2 [math.AC] 8 Apr 2024 Coupled Cluster Degree of the","url":"https://arxiv.org/pdf/2310.15474"},{"title":"8 September 2026 On Coupled Cluster Theory and Beyond Mohsen Doust Mohammadi","url":"https://chemrxiv.org/doi/pdf/10.26434/chemrxiv.15008507/v1"},{"title":"Algebraic Varieties in Quantum Chemistry Bernd Sturmfels MPI Leipzig","url":"https://cmsa.fas.harvard.edu/media/SturmfelsCMSA.pdf"},{"title":"Excitation Energies from the Entanglement Coupled Cluster Model for Doublets","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12319896/"},{"title":"Algebraic Varieties in Quantum Chemistry","url":"https://arxiv.org/pdf/2308.05258"}]

I didn't find a closed formula for the coupled cluster degree of the spinor variety, or a proof involving bidegrees or Pfaffians. I shortened the query to a plain search, since the OR operators and site names weren't usable there.

- **Spinor variety:** A 2025 paper on second quantization says it classifies the cases where the CC degree of the spinor variety equals the degree of the graph of the exponential parameterization. It also reports numerical CC degrees for the spinor variety in small cases. The paper classifies cases where the CC degree coincides with the degree of the graph of the exponential parameterization, including for the spinor variety. The CC degree of the spinor variety S+ is the total degree of the graph of the map, and this map is birational.
- **Grassmannian:** A 2023 paper proves the closed formula for the Grassmannian of lines, where the CC degree is the Catalan-number-based degree of the Grassmannian. It proves the formula for the Grassmannian of lines which was conjectured in earlier work with Fabian Faulstich.
- **Open status:** A January 2026 arXiv paper on spin-adapted coupled cluster says in the CCS case, an explicit formula was obtained in Theorem 4.8. By contrast, for CCD and CCSD no such formula is known, and the degree for specific values of k and m must be determined numerically.
- **GitHub repo:** A GitHub project (CXY-one/cc-truncation-geometry) lists exact CC degrees, spin-adapted counts, and Lean 4 checks. Its contents were only partly visible in the results, and I couldn't confirm whether it covers the spinor variety.

I didn't search Zenodo or github.io directly, so any formula or proof hosted only there may be missing from these results.


````

### TOOL CALL WebFetch  2026-12-25T22:29:05

````
url:
https://github.com/CXY-one/cc-truncation-geometry

prompt:
List every theorem, formula and claimed result in this repository verbatim, all file and folder names, and the dates. In particular quote anything about spinor varieties, Pfaffians, skew-symmetric matrices, Grassmannians Gr(d,n) with d>=3, bidegrees, multidegrees, generating functions, or determinants.
````

### TOOL CALL Bash  2026-12-25T22:29:09

````
command:
cd /WORK/PC-9007725; mkdir -p dl/ccgeo dl/chemrxiv; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -sL -m 60 -A "$UA" "https://api.github.com/repos/CXY-one/cc-truncation-geometry/git/trees/HEAD?recursive=1" -o dl/ccgeo/tree.json; python3 -I -c "
import json,sys;d=json.load(open(sys.argv[1]));[print(x.get('size',''),x['path']) for x in d.get('tree',[])[:80]]" dl/ccgeo/tree.json
curl -sL -m 60 -A "$UA" "https://api.github.com/repos/CXY-one/cc-truncation-geometry" -o dl/ccgeo/repo.json; grep -E '"(created_at|pushed_at|description)"' dl/ccgeo/repo.json
curl -sL -m 60 -A "$UA" "https://chemrxiv.org/doi/pdf/10.26434/chemrxiv.15008507/v1" -o dl/chemrxiv/a.pdf; file dl/chemrxiv/a.pdf; pdftotext -layout dl/chemrxiv/a.pdf dl/chemrxiv/a.txt 2>/dev/null && grep -n -i "spinor\|closed form\|CC degree\|closed-form" dl/chemrxiv/a.txt | head -20
ls dl/gath; grep -n -i "zero locus\|zeros of\|top chern" dl/gath/c10.txt | head
tail -8 out/runs/first.log | cut -c1-300
````

### TOOL RESULT  2026-12-25T22:29:31

````
**Scope note:** This is the GitHub README for the repository. It summarizes results whose full proofs live in linked files I cannot see, so the list below covers only what the page states. Prose is paraphrased. Short phrases in quotation marks are exact wording from the page.

## Requested topics

- **Spinor varieties, Pfaffians, skew-symmetric matrices:** Not named. The page mentions "two families of maximal isotropic three-planes" for the CCD zero fiber, which is closely related but not labeled spinor.
- **Grassmannians Gr(d,n), d≥3:** The RCCS singles variety is identified with ν₂(Gr(k,m)). The table includes a row for (k,m)=(3,6), which is the d=3 case.
- **Bidegrees, generating functions:** Not mentioned.
- **Multidegrees:** The page refers to "graph multidegrees" and "all graph multidegrees" for the eight-orbital CCSD count, and to "dense multidegrees" recovered by a determinant.
- **Determinants:** (a) A "17 × 17 matrix of quadrics" whose determinant cuts out the degree-34 hypersurface. (b) An "independent factorial determinant of size a=min(k,m−k)" that recovers the dense multidegrees.

## Theorems and claimed results

**Enumeration (§01)**
- Projective degree equals g_D, and dense CC degree is the sum of g_i over i from 0 to D, per the graph lemma.
- CCSD, four electrons, eight spin orbitals: dense CC degree 16,966,113; projective degree 442,066. Status: Theorem.
- Projected levels {1,2,4}, same setting: dense CC degree 8,897,162. Status: Correction.
- Four electrons, seven spin orbitals: projective degree 43; dense CC degree 1,195.
- CCD, five electrons, ten spin orbitals: projective degree 33,554,432; dense CC degree 2,583,691,263.
- RCCSD, two pairs in four orbitals: 620 numerical solutions, with a characteristic-zero proof of the count. Status: Exact certificate.
- Claimed closure of FSS Example 3.9 for the two dense counts, and a correction shifting both counts down by one degree for levels {1,2,4}.
- The eight-orbital CCSD calculation uses five blowups and evaluates the localization formula at 881 torus fixed points.
- The page gives an "exact cubic count" for CCSD valid for every q≥0, and states there are no quadratic relations.

**Ideals and singularities (§02)**
- CCSD, four electrons, q≥4: a degree-34 minimal generator is needed beyond the 63 cubics. The degree-34 equation is a "reduced hypersurface" with components of degrees 2 and 32.
- Lower bound on degree-34 generators: β₃₄ ≥ dim of the Schur module S_(17,17,17,17)(ℂ^q), with the stated product formula.
- Lower bounds for q=4,5,6: 1, 5,985 and 8,756,055.
- CCSD cubic generator count formula β₃ (given below).
- Quartic relations for levels {1,2,4}: 46 cubics and 120 minimal quartics confirmed; 3,248 quartic relations after removing the free coordinate, of which 3,128 come from cubics times linear forms.
- Classification table: CCSD is a complete intersection, normal, and satisfies S₂ and Cohen–Macaulay for 4≤n≤6, and is normal with S₂ and Cohen–Macaulay at n=7 but not a complete intersection. CCSD loses normality, S₂ and Cohen–Macaulay at n≥8. RCCD holds all properties for 2≤m≤5 and fails from m≥6.
- CCSD singular locus: components of dimensions 24 and 23 at seven spin orbitals; dimension 50 at eight.
- For q≥4, the local model shows two smooth branches meeting in codimension 2+4(q−4).
- RCCD at five spatial orbitals: singular locus has three components of dimension 14.

**Spin-adapted theory (§03)**
- RCCS has a reduced quadratic Gröbner basis with squarefree leading monomials; nine examples contain 30,066 quadrics in total.
- Table values for RCCS, RCCD and RCCSD (projective, dense, and physical CC degrees), including physical counts 41, 231, 1,245, 3,483 for RCCS; 20 and 998 for RCCD; 620 for RCCSD.
- Physical RCCS count for one pair: P₁(m)=2^m−1.
- Two pairs, m≥4: closed form for P₂(m) (below).
- For fixed a≥1, P_a(m) satisfies a constant-coefficient linear recurrence for large m.
- Two-term asymptotic for P_a(m), a≥2 (below).
- The m-th roots of phy
[... 4000 more characters cut ...]
````

### TOOL RESULT  2026-12-25T22:29:33

````
377 .gitattributes
 .github
 .github/workflows
712 .github/workflows/checks.yml
551 .gitignore
9191 FORMAL.md
18064 LITERATURE.md
2681 NOTICE.md
17349 README.md
16161 README_ZH.md
4302 REPRODUCIBILITY.md
3979 REVISIONS.md
 docs
11328 docs/ASYMPTOTICS.md
2245 docs/BLOCK_48.md
12444 docs/CCD_GEOMETRY.md
17936 docs/CCD_LARGE.md
26568 docs/CCSD_48.md
8306 docs/CCSD_DEGREE34.md
17219 docs/CCSD_GEOMETRY.md
16339 docs/CCSD_NORMALITY.md
4078 docs/LEVELS_124.md
15475 docs/RCCD.md
11903 docs/RCCD_FIBER.md
12379 docs/RCCD_LOCAL.md
10567 docs/RCCSD_24.md
10940 docs/RCCS_RESIDUES.md
3343 docs/README.md
3238 docs/README_ZH.md
19332 docs/SPIN_ADAPTED.md
 lean
2831 lean/Audit.lean
82 lean/CCGeo.lean
 lean/CCGeo
4207 lean/CCGeo/Counting.lean
3543 lean/CCGeo/Fixed.lean
4405 lean/CCGeo/Identities.lean
713 lean/CCGeo/Loc0.lean
637 lean/CCGeo/Loc1.lean
646 lean/CCGeo/Loc2.lean
649 lean/CCGeo/Loc3.lean
3498 lean/CCGeo/Spin.lean
1248 lean/CCGeo/Sums.lean
763 lean/Inventory.lean
3130 lean/lake-manifest.json
269 lean/lakefile.toml
25 lean/lean-toolchain
2731 reproduce.py
48 requirements.txt
 results
6475 results/baseline8.json
2251 results/block48.json
13780 results/ccd_bounds.json
18482 results/ccd_quadrics.json
6425 results/ccd_ranks.json
593 results/ccsd48.csv
5892 results/ccsd48.json
5458 results/ccsd_blocks_2.json
638123 results/ccsd_blocks_3.json
911 results/ccsd_branches.json
4466 results/ccsd_cubics.json
1843 results/degree34.json
191007 results/fixed48.json
96 results/gb_1_2.json
213 results/gb_1_3.json
507 results/gb_1_4.json
1175 results/gb_1_5.json
2619 results/gb_2_4.json
20953 results/gb_2_5.json
109135 results/gb_2_6.json
455259 results/gb_2_7.json
384622 results/gb_3_6.json
1257 results/gb_summary.json
2329 results/generator_bounds.json
103784 results/large_ccd.json
3763 results/lean-axioms.json
15682 results/lean-build.txt
20229 results/lean-inventory.json
32073 results/levels124.json
5398 results/physical_diagonal.json
{"id":1497290963,"node_id":"R_kgDOWT7Y0w","name":"cc-truncation-geometry","full_name":"CXY-one/cc-truncation-geometry","private":false,"owner":{"login":"CXY-one","id":116233697,"node_id":"U_kgDOBu2V4Q","avatar_url":"https://avatars.githubusercontent.com/u/116233697?v=4","gravatar_id":"","url":"https://api.github.com/users/CXY-one","html_url":"https://github.com/CXY-one","followers_url":"https://api.github.com/users/CXY-one/followers","following_url":"https://api.github.com/users/CXY-one/following{/other_user}","gists_url":"https://api.github.com/users/CXY-one/gists{/gist_id}","starred_url":"https://api.github.com/users/CXY-one/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/CXY-one/subscriptions","organizations_url":"https://api.github.com/users/CXY-one/orgs","repos_url":"https://api.github.com/users/CXY-one/repos","events_url":"https://api.github.com/users/CXY-one/events{/privacy}","received_events_url":"https://api.github.com/users/CXY-one/received_events","type":"User","user_view_type":"public","site_admin":false},"html_url":"https://github.com/CXY-one/cc-truncation-geometry","description":"Algebraic geometry of coupled-cluster truncation varieties, with exact CC degrees, spin-adapted counts, reproducible Python certificates and Lean 4 checks.","fork":false,"url":"https://api.github.com/repos/CXY-one/cc-truncation-geometry","forks_url":"https://api.github.com/repos/CXY-one/cc-truncation-geometry/forks","keys_url":"https://api.github.com/repos/CXY-one/cc-truncation-geometry/keys{/key_id}","collaborators_url":"https://api.github.com/repos/CXY-one/cc-truncation-geometry/collaborators{/collaborator}","teams_url":"https://api.github.com/repos/CXY-one/cc-truncation-geometry/teams","hooks_url":"https://api.github.com/repos/CXY-one/cc-truncation-geometry/hooks","issue_events_url":"https://api.github.com/repos/CXY-one/cc-truncation-geometry/issues/events{/number}","events_url":"https://api.github.com/repos/CXY-one/cc-truncation-geometry/events","assignees_url":"https://api.github.com/repos/CXY-one/c
[... 4448 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T22:29:39

````
command:
cd /WORK/PC-9007725; UA="Mozilla/5.0 (compatible; generic-research-client)"
for x in LITERATURE.md docs/SPIN_ADAPTED.md docs/ASYMPTOTICS.md README.md docs/CCSD_48.md; do curl -sL -m 60 -A "$UA" https://raw.githubusercontent.com/CXY-one/cc-truncation-geometry/main/$x -o dl/ccgeo/$(basename $x) & done; wait
cd dl/ccgeo; grep -n -i "spinor\|pfaffian\|skew\|isotropic" *.md | cut -c1-260 | head -20; echo ---; grep -n -i "determinant\|multidegree\|weyl\|laplace\|volume\|Selberg\|Cauchy" SPIN_ADAPTED.md LITERATURE.md | cut -c1-500 | head -50
````

### TOOL CALL Bash  2026-12-25T22:29:42

````
command:
ps aux | grep "verify.py" | grep -v grep | awk '{print $2,$10,$11,$12,$13,$14}'; cd /WORK/PC-9007725; mkdir -p dl/gath; curl -sL -m 60 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/gath/c10.pdf https://agag-gathmann.math.rptu.de/class/alggeom-2002/alggeom-2002-c10.pdf; pdftotext -layout dl/gath/c10.pdf dl/gath/c10.txt; grep -n -i "zero locus\|zeros of\|top chern" dl/gath/c10.txt | head; python3 -I /TOOLS/read_paper.py 1210.8316 --grep "simple" 2>&1 | cut -c1-500 | head -20
````

### TOOL CALL WebSearch  2026-12-25T22:29:43

````
query:
Rees algebra all minors skew-symmetric matrix sub-Pfaffians mixed multiplicities multidegree graph Pfaffian de Bruijn formula spherical variety skew forms degree 2026

mode:
standard
````

### TOOL RESULT  2026-12-25T22:30:10

````
[1]   Done                    curl -sL -m 60 -A "$UA" https://raw.githubusercontent.com/CXY-one/cc-truncation-geometry/main/$x -o dl/ccgeo/$(basename $x)
[5]+  Done                    curl -sL -m 60 -A "$UA" https://raw.githubusercontent.com/CXY-one/cc-truncation-geometry/main/$x -o dl/ccgeo/$(basename $x)
[2]   Done                    curl -sL -m 60 -A "$UA" https://raw.githubusercontent.com/CXY-one/cc-truncation-geometry/main/$x -o dl/ccgeo/$(basename $x)
[3]-  Done                    curl -sL -m 60 -A "$UA" https://raw.githubusercontent.com/CXY-one/cc-truncation-geometry/main/$x -o dl/ccgeo/$(basename $x)
[4]+  Done                    curl -sL -m 60 -A "$UA" https://raw.githubusercontent.com/CXY-one/cc-truncation-geometry/main/$x -o dl/ccgeo/$(basename $x)
ASYMPTOTICS.md:65:- 自旋轨道。每条边的变量是 $`w\in W=\wedge^2\mathbb C^d`$，维数 $`s`$。输出保留所有占据 $`2r`$ 元组，初式为 $`w_1\wedge\cdots\wedge w_r\in A=\wedge^{2r}\mathbb C^d`$。不同配对次序的 $`r!`$ 正好抵消指
LITERATURE.md:38:定义 1.4、命题 2.1、式 (2.2)–(2.3) 给出 $`d=4`$ 纯双激发的仿射图。置 $`D=6\binom{n-4}2,\ s=\binom{n-4}4`$，虚空间为 $`W`$，按占据互补配对可写 $`\mathcal Q=\sum_{i=1}^3 A_i\wedge B_i`$。奇级置零，仿射
README.md:152:For $`q=n-4\ge9`$, let $`N=\binom q2`$. The [CCD zero fiber](docs/CCD_LARGE.md) has exactly two top-dimensional components, from the two families of maximal isotropic three-planes. Each has affine dimension $`3N+3`$, generic multiplicity one and 
---
SPIN_ADAPTED.md:37:**先行工作与本文范围。** [Shibuta，p.904](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-55/issue-3/Toric-ideals-for-high-Veronese-subrings-of-toric-algebras/10.1215/ijm/1369841790.pdf#page=10) 已讨论无平方初理想向 Veronese 逆像理想的传递。[Constantinescu 定理 3.1、3.3](https://arxiv.org/abs/1201.2851) 讨论离散直化代数和 Hibi 环的二次 Veronese 直化结构。以下具体给出单态像在去掉线性冗余
SPIN_ADAPTED.md:146:将两次数同乘整数 $`n`$ 并除以 $`n^d`$，令 $`n\to\infty`$。一边由多重 Hilbert 多项式给 $`\sum_i g_i t^i u^{d-i}/(i!(d-i)!)`$。另一边 Weyl 维数积的最高项为 $`\Delta(x)^2\prod x_i^{b-a}/C`$，总次数 $`d-a`$。取 Riemann 和，放宽到不排序坐标后需除 $`a!`$。因此对任意非负实数 $`t,u`$ 有
LITERATURE.md:52:- [Price、Stelzer、Sverrisdóttir, Plane Partitions and Spin Adapted Quantum States，v2](https://arxiv.org/abs/2601.06295v2)，2026-11-17。定理 1.2 为 Narayana 总维数，命题 2.11、2.12 和 §4 给 Cauchy 分解、永久式 Gröbner 基与不变激发模型。后续用到 $`R_2,R_4`$ 的判别以此版为准。
LITERATURE.md:53:- [Feigin，Birational Maps to Grassmannians, Representations and Poset Polytopes](https://doi.org/10.1007/s10468-024-10273-x)，[arXiv 版](https://arxiv.org/abs/2403.10074)。[Feigin–Makhlin，Truncated Grassmannians: polytopes, representations, and Cauchy formulas](https://arxiv.org/abs/2610.40891v1)，2026-10-29，§3 推论 3.3、3.4 及 §5 定理 5.9。图 Hilbert 函数、FFLV 多面体和支配截断的 Cauchy 公式为先行结果。本轮将其最高次齐次部作�
````

### TOOL RESULT  2026-12-25T22:30:13

````
2174831 0:00 timeout 1500 python3 -I
2174832 3:15 python3 -I verify.py 
/bin/bash: line 1: pdftotext: command not found
grep: dl/gath/c10.txt: No such file or directory
  118: is called a simple singular vector tuple, (or just simple), if the corresponding global section corresponding to $\mathcal{T}$ has a simple zero at $([\mathbf{x}_{1}],\ldots,[\mathbf{x}_{d}])$,
  125: Let $\mathcal{T}\in\mathbb{C}^{\mathbf{m}}$ be generic. Then $\mathcal{T}$ has exactly $c(\mathbf{m})$ simple singular vector tuples which correspond to nonzero singular values.
  128: and all of them are simple. The integer $c(\mathbf{m})$ is the coefficient of the monomial $\prod_{i=1}^{d}t_{i}^{m_{i}-1}$ in the polynomial
  199: Our object is to give the simplest possible intuitive description of basic results in algebraic geometry needed in this paper,
  201: complex manifolds and complex vector bundles, and for a simple axiomatic exposition on complex vector bundles with [ 15 ] .
  519: the generic $\sigma\in V$ consists of $\nu(E)$ simple points,
  589: a generic $\sigma\in\mathbf{V}$ consists of $\nu(E)$ simple points lying outside $\cup_{j\in[k]}Y_{j}$ ,
  622: which is smooth by the previous argument, given by finitely many simple points.
  858: Consider the following simple example.
  899: finite number of simple zeros. Moreover, this number is equal to the top Chern number of $R(\mathbf{m})$.
  937: Clearly, a generic $\mathcal{T}\in\mathbb{R}^{\mathbf{m}}$ has exactly $c(\mathbf{m})$ simple complex-valued singular value tuples. Only some of those can be realized
  943: distinct. The corresponding singular vector pairs are simple.
  953: of $U_{1},U_{2}$ respectively for $i=1,\ldots,l$. Then $([\mathbf{x}_{i}],[\mathbf{y}_{i}])$ is a simple singular value tuple corresponding to $\lambda_{i}$ for $i=1,\ldots,l$.
 1115: simple $\omega$ -symmetric singular vector tuples which correspond to nonzero singular values.
 1118: are simple.
 1175: Theorem 6 yields that a generic $\omega$ $\mathcal{T}\in\mathrm{S}^{\mbox{\boldmath{$ $}}}$ has exactly $\omega$ $c(\mathbf{m}^{\prime},\mbox{\boldmath{$ $}})$ simple $\omega$ -symmetric singular vector tuples.
 1289: the system ( 5.3 ) has exactly one simple solution in $\mathbb{P}(\mathbb{C}^{m})$.
 1331: distinct eigenvectors. It is left to show that each point $((u_{i},v_{i}),(\mathcal{S}_{0},\mathcal{T}_{0}),\mathbf{x}_{i})$ is a simple point of $V(m,d)$.
 1334: each eigenvalue of $B$ is a simple eigenvalue. Hence the projection of $V(m,d)$ on $\mathbb{P}(\mathbb{C}^{m^{\times d}}\times\mathbb{C}^{m^{\times d}})$
 1339: ( 5.5 ) has rank $m$ at each eigenvalue $\lambda_{i}=\frac{u_{i}}{v_{i}}$ and the corresponding eigenvector $\mathbf{x}_{i}$, one has a simple variation formula for
````

### TOOL RESULT  2026-12-25T22:30:18

````
Web search results for query: "Rees algebra all minors skew-symmetric matrix sub-Pfaffians mixed multiplicities multidegree graph Pfaffian de Bruijn formula spherical variety skew forms degree 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2302.07486v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.07486v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2302.07486v1"},{"title":"Rees algebra of maximal order Pfaffians and its diagonal subalgebras","url":"https://arxiv.org/pdf/2302.07486"},{"title":"Blowup algebras of determinantal ideals in prime characteristic","url":"https://arxiv.org/pdf/2109.00592"},{"title":"An analogue of the Aluffi algebra for modules","url":"https://arxiv.org/pdf/1601.02674"},{"title":"univie.ac.at","url":"https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2021/90Pawlowski.pdf"},{"title":"Debordering Closure Results in Determinantal and Pfaffian Ideals","url":"https://arxiv.org/pdf/2511.16492"},{"title":"Pfaffian Formulas and Schur Q๐‘„Q-Function Identities","url":"https://ar5iv.arxiv.org/html/1706.01029"},{"title":"Ideals, Determinants, and Straightening: Proving and Using Lower Bounds for Polynomial Ideals","url":"https://arxiv.org/pdf/2112.00792"}]

The search turned up several related papers, but none directly covers the full combination in your query (mixed multiplicities, spherical varieties, or a 2026 result).

- **Rees algebras of Pfaffian ideals:** Kumar and Venugopal give explicit defining equations for the Rees algebra of the ideal generated by maximal-order Pfaffians of a generic skew-symmetric matrix, and they show its diagonal subalgebras are Koszul (arXiv:2302.07486; 2-5). The paper's own Pfaffian background is in the same source, which notes that the ideal generated by the maximal order Pfaffians is found to be of linear type.
- **Sub-Pfaffians and determinants:** A 2021 paper on blowup algebras of determinantal ideals covers ideals of Pfaffians of skew-symmetric matrices, including their symbolic F-splitting (5-14). A separate 2022 paper defines the ideal generated by sub-Pfaffians of the same size, restricted to principal submatrices, and relates Pfaffians to determinants (10-10,10-11).
- **Multidegrees:** A 2025 paper on debordering closure for determinantal and Pfaffian ideals discusses the multidegree of bideterminants and notes that Pfaffians are only well-defined on principal submatrices (8-1; 8-13).
- **Gaps:** I found nothing on mixed multiplicities, graph Pfaffians, the de Bruijn formula in this setting, or spherical varieties of skew forms. The "2026" term also matched nothing specific.


````

### TOOL CALL Bash  2026-12-25T22:30:22

````
command:
cd /WORK/PC-9007725/dl/ccgeo; sed -n '105,185p' SPIN_ADAPTED.md | cut -c1-1300; grep -n "10468\|2610.40891" LITERATURE.md | cut -c1-1500
````

### TOOL RESULT  2026-12-25T22:30:22

````
g_h=\sum_{|\lambda|=h} A_\lambda f^\lambda,\qquad
N_{\rm phys}=\sum_{\lambda\subset b^a} A_\lambda B_\lambda
\tag{3}
```

给出全部多次数及物理根数。后一式只需有理函数在每个变量截至 $`m-1`$ 次的 Taylor 展开，分母因子可逐个用整数递推计算。

**证明。** 对任意 Schubert 类 $`\sigma_\lambda=s_\lambda(S^*)`$ 有

```math
\int_\Gamma \sigma_\lambda L^{d-h}
=\deg\big(\text{该 Schubert 簇在普通矩阵大胞腔中的仿射锥}\big)=A_\lambda.
```

解释第一等号。先按一般完全旗取 Schubert 簇。群 $`\mathrm{GL}_m`$ 在 $`G`$ 上传递，关联维数给出图边界与此条件的交维数至多 $`d-h-1`$，再用 $`d-h`$ 个一般 $`L`$ 切割避开。开图按泛横截性正常计数。一般旗的前 $`a`$ 维空间与虚空间互补。保持虚空间的块下三角群在这些旗上传递，且在矩阵图上作可逆仿射变换，在第二因子延拓为射影线性变换。可用它把一般旗化为先占据、后虚的标准旗。此时秩条件按 $`X\mapsto tX`$ 齐次，仿射开图的次数即相应锥的重数，包括零维锥按 1 计。没有直接假定一个特殊旗的切割与投影处处横截。

对第二等号，用一维环面在占据、虚空间的权分别取 $`0,1`$。在参考点限制 [Kempf–Laksov 公式，Anderson–Fulton 第 9 章定理 2.2](https://people.math.osu.edu/anderson.2804/ecag/bookECAG.2021.8.31.pdf#page=150)。第 $`i`$ 行使用的总陈类为 $`c(Q-F_{b+i-\lambda_i})`$，其中 $`Q`$ 是 Grassmannian 商丛，$`F`$ 为标准旗。其限制为 $`(1+t)^{\min(b,p_i)}`$，取第 $`\lambda_i-i+j`$ 项。所得是 $`t^h A_\lambda`$。在所有权均为 1 的矩阵空间中，余维 $`h`$ 的齐次锥的等变类正是 $`\deg(\text{锥})\,t^h`$。例如将锥平坦退化为单项理想，顶维坐标子空间带长度的和给次数，每个子空间的等变类为 $`t^h`$。这一计算也与 [Rosenthal–Zelevinsky 的 Schubert 重数公式](https://arxiv.org/abs/math/9901057) 相联系。

最后用 Pieri 法则展开 $`H^h`$ 得标准杨表数 $`f^\lambda`$。而 $`TG=S^*\otimes Q`$，在 $`K`$ 群中等于 $`m S^*-S^*\otimes S`$，所以总陈类为 (3) 的有理函数去掉 $`\Delta`$。乘交错行列式后提取严格下降幂次，得到陈类的 Schur 系数 $`B_\lambda`$。超矩形项在 Grassmannian 上为零。代回 (1)、(2) 即证。

## 5. 稠密族的阶乘行列式

令 $`E_j(t)=\sum_{i=0}^j t^i/i!`$，$`C=\prod_{i=0}^{a-1}i!(b-a+i)!`$。则

```math
\boxed{\ \sum_{i=0}^d g_i\frac{t^i}{i!}
= \frac1C\det_{0\le i,j<a}
  \big[(b-a+i+j)!\,E_{b-a+i+j+1}(t)\big].\ }\tag{4}
```

因此 $`N_{\rm dense}`$ 只需将第 $`i`$ 个普通幂系数乘 $`i!2^i`$ 再求和。行列式尺寸只依赖较小的一侧。这里给出与 §4 独立的证明和 [计算实现](../scripts/rccs.py)。

[Feigin–Makhlin，推论 3.4](https://arxiv.org/pdf/2610.40891#page=12) 给出该图坐标环双次 $`(t,u)`$ 的维数，取非负整数 $`t,u`$，Plücker 次在前。确实，图上取 $`t`$ 次完整楔坐标与 $`u`$ 次参考及单替代坐标所成的函数空间，对偶即这些向量张量幂的大胞腔轨道线性张成空间，正是该文的循环积。根据推论，维数为

```math
\sum_{\lambda:\ell(\lambda)\le a,\ \sum_j(\lambda_j-t)_+\le u}
\dim S_\lambda\mathbb C^a\,\dim S_\lambda\mathbb C^b.
```

分拆条件等价于该文的前缀支配，因为最大前缀超量等于正部之和。也可在 [Feigin 2024](https://arxiv.org/abs/2403.10074) 的图 Hilbert 函数框架中理解此步。

将两次数同乘整数 $`n`$ 并除以 $`n^d`$，令 $`n\to\infty`$。一边由多重 Hilbert 多项式给 $`\sum_i g_i t^i u^{d-i}/(i!(d-i)!)`$。另一边 Weyl 维数积的最高项为 $`\Delta(x)^2\prod x_i^{b-a}/C`$，总次数 $`d-a`$。取 Riemann 和，放宽到不排序坐标后需除 $`a!`$。因此对任意非负实数 $`t,u`$ 有

```math
\sum_i g_i\frac{t^i u^{d-i}}{i!(d-i)!}
=\frac1{a!C}\int_{x_i\ge0,\ \sum(x_i-t)_+\le u}
\Delta(x)^2\prod x_i^{b-a}\,dx .
```

先对有理数按同次性成立，再由连续性延拓。乘 $`e^{-u}`$ 对 $`u\in[0,\infty)`$ 积分，区域条件变为可分权重 $`\prod e^{-(x_i-t)_+}`$。展开两个 Vandermonde 并逐项积分（Andréief 恒等式），$`a!`$ 抵消，单变量矩为

```math
\int_0^\infty x^n e^{-(x-t)_+}\,dx=n! E_{n+1}(t).
```

于是得到 (4)。特别地 $`a=1`$ 给 FS 定理 4.10；$`a=2`$ 时右端为

```math
b E_{b-1}(t)E_{b+1}(t)-(b-1)E_b(t)^2 ,
```

所以 $`0\le i\le2b`$ 时

```math
g_i=\sum_{j=\max(0,i-b)}^{\min(b,i)}\binom ij
   -b\binom ib+b\binom i{b+1}.
\tag{5}
```

## 6. 固定电子对数的精确渐近常数

固定 $`a`$，$`b\to\infty`$。有

```math
\boxed{\displaystyle
\frac{N_{\rm dense}}{\deg V}\ \longrightarrow\
\frac{\det_{0\le i,j<a}\left[(i+j)!
 \left((-1)^{i+j}+(2a-1)^{-(i+j+1)}\right)\right]}{\prod_{i=0}^{a-1}(i!)^2}.}
\tag{6}
```

53:- [Feigin，Birational Maps to Grassmannians, Representations and Poset Polytopes](https://doi.org/10.1007/s10468-024-10273-x)，[arXiv 版](https://arxiv.org/abs/2403.10074)。[Feigin–Makhlin，Truncated Grassmannians: polytopes, representations, and Cauchy formulas](https://arxiv.org/abs/2610.40891v1)，2026-10-29，§3 推论 3.3、3.4 及 §5 定理 5.9。图 Hilbert 函数、FFLV 多面体和支配截断的 Cauchy 公式为先行结果。本轮将其最高次齐次部作矩积分，得到 RCCS 的单变量阶乘行列式。
````

### TOOL CALL Bash  2026-12-25T22:31:00

````
command:
cd /WORK/PC-9007725; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -sL -m 60 -A "$UA" "https://api.github.com/users/CXY-one/repos?per_page=100" -o dl/ccgeo/userrepos.json; python3 -I -c "
import json,sys
for r in json.load(open(sys.argv[1])): print(r['name'],r['created_at'],(r['description'] or '')[:160])" dl/ccgeo/userrepos.json
curl -sL -m 60 -A "$UA" "https://api.github.com/search/repositories?q=coupled+cluster+degree" -o dl/ccgeo/s1.json; curl -sL -m 60 -A "$UA" "https://api.github.com/search/repositories?q=spinor+variety" -o dl/ccgeo/s2.json
for f in s1 s2; do python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); print(d.get('total_count'))
for r in d.get('items',[])[:15]: print(' ',r['full_name'],r['created_at'][:10],(r['description'] or '')[:120])" dl/ccgeo/$f.json; done
curl -sL -m 60 -A "$UA" "https://zenodo.org/api/records?q=%22coupled+cluster+degree%22&size=10" -o dl/ccgeo/z.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); print('zenodo',d.get('hits',{}).get('total'))
for r in d.get('hits',{}).get('hits',[]): print(' ',r['created'][:10],r['metadata']['title'][:120])" dl/ccgeo/z.json
P=/TOOLS/read_paper.py; python3 -I $P 1210.8316 --lines 495-600 | cut -c1-700
tail -4 out/runs/first.log | cut -c1-300
````

### TOOL CALL Bash  2026-12-25T22:31:02

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2610.40891 --grep "Corollary 3" | head; python3 -I $P 2610.40891 --lines 105-135 | cut -c1-500; python3 -I $P 1911.00118 --grep "Proposition 6.3" | head -5; python3 -I $P 1911.00118 --lines 228-250 | cut -c1-500; python3 -I $P 1308.0582 --grep "Theorem 6.3" | head -5;  python3 -I $P 1308.0582 --lines 948-984 | cut -c1-400
````

### TOOL RESULT  2026-12-25T22:31:04

````
amino-acid-check 2026-11-27T07:55:54Z Offline review of protein side-chain protonation and amide orientation
baritone 2024-12-17T10:02:37Z google maps for block game
Bedrock-Miner-Extra 2026-08-10T09:31:50Z A client-side Fabric mod that breaks bedrock in survival with the vanilla headless-piston trick (MC-27056) — any mining speed, with auto mode.
bss-conjecture-14 2026-12-01T05:39:02Z Proof of BSS Conjecture 14(1), q-first squarefree Groebner bases for all (d,n), exact Q computations for (3,10) & (4,9), and Lean 4.19 certificates (arXiv:2310.
cc-truncation-geometry 2026-12-15T05:07:20Z Algebraic geometry of coupled-cluster truncation varieties, with exact CC degrees, spin-adapted counts, reproducible Python certificates and Lean 4 checks.
CXY-one 2022-11-03T00:14:34Z Config files for my GitHub profile.
four-electron-ccd-conjectures 2026-11-30T07:38:55Z Proof of FGNP (arXiv:2602.16580v2) Conjectures 2.8, 4.2, and 4.3 for four-electron Coupled Cluster Doubles (CCD), with 194 Lean 4.19.0 machine-checked certifica
hf-kinetic 2026-12-15T05:02:59Z Hartree-Fock kinetic energy at fixed external potential: Lean 4 proofs for three Coulomb centres and the Hubbard dimer, all-frequency Hooke's atom positivity, a
HUST-Course 2026-09-13T09:48:37Z 
moteor-Nether-Stalker 2024-12-15T12:17:39Z 自动追踪彗星端 Nether Stalker一个私人端前作者删库了
n2-coulomb-adiabatic-connection 2026-11-27T06:16:06Z Curvature of the Density-Fixed Adiabatic Connection for Two-Electron Coulomb Systems (Proofs, Manuscripts, Python Scripts, and Lean 4 Certificates)
packlite 2026-12-08T16:33:52Z 轻装算重 · 户外装备与打包方案管理
spin-adapted-cc-geometry 2026-12-01T09:08:54Z Spin-adapted coupled-cluster algebraic geometry: four-electron RCCD complete-intersection classification (m=4,5), excess quartic curve at m=5 (998), and general
Trouser-Streak 2024-12-24T13:03:57Z A compilation of modules optimized for maximum grief. Featuring powerful mods & exploits for Chunk Tracing, Base Hunting, and Griefing servers! A few modules we
3
  Pawelalg2718/draft-CC-degree-of-the-Grassmanian 2025-11-30 Draft of an article on the Coupled-Cluster degree of the Grassmanian, by Viktoriia Borovik, Mateusz Michałek, Paweł Piel
  NuclearPhysicsWorkshops/FRIB-TASummerSchoolQuantumComputing 2022-03-08 Recent developments in quantum information systems and technologies offer the possibility to address some of the most ch
  CXY-one/cc-truncation-geometry 2026-12-15 Algebraic geometry of coupled-cluster truncation varieties, with exact CC degrees, spin-adapted counts, reproducible Pyt
35
  kshyatt/Spin-Models-on-GPU 2011-07-11 An implementation of a variety of spin models on 1- and 2-D lattices in CUDA
  maropu/lockbench 2011-07-13 A benchmark for a variety of spin-lock implementation using x86 primitives
  dcorey2814/tropicalSpinorVarieties 2021-03-08 This is the code used in the paper "Initial degenerations of spinor varieties". 
  david44hello/paper_full-exceptional-collections-spinor-varieties 2026-12-17 Kuznetsov–Polishchuk Conjecture Solved for Every Spinor Variety (Lean 4 Companion)
  mrome007/Round-Variety 2018-01-08 You are a space ship trying its best to protect the planet. Destroy as much enemies as you can before they make landfall
  JoshuaSloan/TerminalCube 2025-08-23 A spinning terminal cube implemented in a variety of programming languages
  abraemer/SpinSim.jl 2021-03-31 Efficient simulation of quantum spin systems using a variety of algorithms
  Gregtom3/spinthyia 2024-02-16 A repository for handling StringSpinner with Pythia for a variety of spin asymmetries analyses
  Leo-runshi-jiang/CounterClockwiseClock 2024-05-09 Smart alarm that does a variety of things, but most importantly spins in the direction all clocks should spin in -- coun
  Spugnam/Trades_Analysis_Project 2017-08-08 Analysis of stock picking trades based on a variety of features (ROE, Debt, Spin-offs, etc...)
  maxwnewcomer/aws-up 2024-12-14 A personal tool to spin up an instances with a variety of cpu specs for compilation testing
  ZempTime/dad
[... 5841 more characters cut ...]
````

### TOOL RESULT  2026-12-25T22:31:05

````
653: ###### Corollary 3.3 .
  674: ###### Corollary 3.4 .
  753: By Corollary 3.3 , the sets $S_{\bf m}$ are Minkowski-additive with respect to ${\bf m}$ whenever the only
 1057: $(E_{d+i,j})_{i,j=1}^{k}$; in particular, $\Delta_{1}=E_{d+1,1}$. The following is proved in [ DCEP80 , Theorem 3.3 and Corollary 3.4] :
  105: ###### Theorem A .
  106: 
  107: The multihomogeneous coordinate ring of $\mathrm{Gr}^{[d]}$ is isomorphic to the direct sum of all
  108: $V_{\bf m}^{*}$.
  109: The space $V_{\bf m}$ admits the following decomposition as an $\mathfrak{sl}(V_{d})\oplus\mathfrak{gl}(V_{n-d})$-module:
  110: 
  111: $V_{\bf m}\simeq\bigoplus_{\begin{subarray}{c}\lambda\leq\Lambda_{\bf m}\\
  112: \ell(\lambda)\leq d\end{subarray}}\Sigma_{\lambda}V_{d}^{*}\otimes\Sigma_{\lambda}V_{n-d}.$
  113: 
  114: One may turn this decomposition into an isomorphism of $\mathfrak{gl}(V_{d})\oplus\mathfrak{gl}(V_{n-d})$-modules by tensoring the left-hand side with a one-dimensional $\mathfrak{gl}(V_{d})$-module.
  115: Furthermore, Theorem A is actually obtained in the greater generality of partial truncated Grassmannians $\mathrm{Gr}^{\bf r}$ with ${\bf r}\subset[d]$, defined analogously.
  116: 
  117: In order to study the representations $V_{\bf m}$, we introduce our main combinatorial objects of study: a family
  118: of convex polytopes. Let $P$ be a finite poset of width $w(P)=d$.
  119: For ${\bf m}\in{\mathbb{Z}}_{\geq 0}^{d}$, we introduce the convex polytope $X_{\bf m}\subset{\mathbb{R}}_{\geq 0}^{P}$ defined by the following
  120: inequalities labeled by all subposets $P^{\prime}\subset P$:
  121: 
  122: $\sum_{\alpha\in P^{\prime}}x_{\alpha}\leq\sum_{i=1}^{d}\min(i,w(P^{\prime}))m_{i}.$
  123: 
  124: We apply the above construction to the poset $P=P_{d}$ consisting of pairs $(i,j)$ with
  125: $i\in[d+1,n]$, $j\in[1,d]$ and with $(i,j)\leq(i_{1},j_{1})$ if and only if
  126: $i\leq i_{1}$, $j\leq j_{1}$. The elements of this poset label the matrix units $E_{i,j}\in{\mathfrak{a}}_{d}$.
  127: Hence, any point ${\bf s}\in S_{\bf m}=X_{\bf m}\cap{\mathbb{Z}}^{P_{d}}$ naturally defines a vector in $V_{\bf m}$, which
  128: is equal to $E^{\bf s}v_{\bf m}=\prod_{(i,j)\in P_{d}}E_{i,j}^{s_{i,j}}v_{\bf m}$.
  129: 
  130: ###### Theorem B .
  131: 
  132: The monomials $E^{\bf s}v_{\bf m}$, ${\bf s}\in S_{\bf m}$ form a basis of $V_{\bf m}$.
  133: 
  134: The proofs of the two theorems above use the RSK correspondence [ Kn70 ] and Greene’s
  135: theorem [ G74 ] . This technique also allows for a significantly more conceptual proof of the Minkowski sum property result in
  209: ###### Proposition 6.3 .
  242: The corollary immediately follows from Proposition 6.3 , additivity of the Newton–Okounkov polytope and the multi-linearity of mixed volume.
  247: Proposition 6.3 and Corollary 6.6 express the intersection numbers of generic elements of $G$-linear systems on $X=G/H$ in terms of volumes/mixed volumes of certain (virtual) polytopes. In this section we will modify this so that it computes the intersection numbers of hypersurfaces in the ring of c
  275: The theorem can be reduced to Proposition 6.3 via Kleiman’s transversality theorem and existence of a good compactification for $D$ (Theorem 3.1 ). Without loss of generality let $m=1$ and put $E=E_{m}$. Let $\overline{X}$ be a spherical embedding of $G/H$ which provides a good compactification for 
  286: The theorem now follows from Proposition 6.3 .
  228: $E\mapsto\Delta(E)$ is additive when restricted to each cone in $\Sigma$ (see [ 13 , Proposition 1.4] ).
  229: 
  230: When the line bundles belong to a cone of the above fan in which the Newton–Okounkov polytope is additive, the formula for their intersection number in Corollary 6.4 can be simplified to the mixed volume of their corresponding Newton–Okounkov polytopes.
  231: 
  232: ###### Corollary 6.6 .
  233: 
  234: Suppose $E_{1},\ldots,E_{n}$ are $G$-linear systems which lie in a cone on which the map $E\mapsto\Delt
[... 3508 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T22:31:28

````
command:
cd /WORK/PC-9007725; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/draft
curl -sL -m 60 -A "$UA" "https://api.github.com/repos/Pawelalg2718/draft-CC-degree-of-the-Grassmanian/git/trees/HEAD?recursive=1" -o dl/draft/tree.json; python3 -I -c "
import json,sys;d=json.load(open(sys.argv[1]));[print(x.get('size',''),x['path']) for x in d.get('tree',[])[:30]]" dl/draft/tree.json
cat > runs/edit.py <<'EOF'
p='out/verify.py'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
rep('''Run: python3 -I verify.py      (python 3, numpy).  Exit code 0 only if every claim passes.
''','''Run: python3 -I verify.py      (python 3, numpy).  Exit code 0 only if every claim passes.
     python3 -I verify.py --claim N   checks claim N only (N = 0: the negative controls), so parts can run side by side.
''')
rep('formula (Theorem A and Theorem B)','formula (Theorem 2)')
# matching sum replaces the Grassmannian code
a=s.index('def determinant(A):'); b=s.index('def interpolate(vals)'); s=s[:a]+s[b:]
a=s.index('def grass(d, N):'); b=s.index('# ---------------------------------------------------------------- independent evaluation')
s=s[:a]+'''def matchings(S):                           # perfect matchings of the sorted list S with their signs
    if not S: yield 1, (); return
    for t in range(1, len(S)):
        for sg, rest in matchings(S[1:t] + S[t+1:]): yield sg*(-1)**(t-1), ((S[0], S[t]),) + rest
def spinor_by_matchings(n):                 # Corollary 3: integers and multinomial coefficients only
    r, e, m = n//2, n % 2, comb(n, 2); c = [0]*(m+1); D = 1
    for k in range(1, n): D *= f(k)
    for sg, M in matchings(list(range(2*r))):
        w = sg
        for j, k in M: w *= (k-j)*f(j+k-1+2*e)
        for i in itertools.product(*[range(j+k+2*e+1) for j, k in M]):
            t = f(sum(i))
            for x in i: t //= f(x)
            c[m-sum(i)] += w*t
    return [Q(x, D) for x in c]

'''+s[b:]
a=s.index('# ================================================================ run'); s=s[:a]+'''# ================================================================ run
def claim1():
    good = True
    for n, a, b in [(2,2,2),(3,1,1),(3,2,2),(4,1,1),(4,2,1),(4,1,2),(4,2,2),(4,3,1),(4,1,3),(5,1,1),(5,2,1),(5,1,2),(6,1,1),(6,1,2)]:
        want = predicted(n, a, b); got = hilbert_rank(n, a, b, want + 15); good &= got == want
        print("   dim V_{%d,%d}, n=%d: rank %d, formula %d" % (a, b, n, got, want), flush=True)
    report(1, good, "graph ring dimensions, 14 cases, rank at random points mod %d" % P)
def claim2():
    table = {n: spinor(n) for n in range(2, 13)}; good = True
    for n, c in table.items():
        m = comb(n, 2); deg = Q(f(m))
        for k in range(1, n): deg *= Q(f(k-1), f(2*k-1))
        good &= all(x.denominator == 1 and x > 0 for x in c) and c[0] == deg and c[m] == 1
        good &= all(c[k]*c[k] >= c[k-1]*c[k+1] for k in range(1, m))   # bidegrees of a variety are log-concave
    report(2, good, "n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1")
    report(2, all(spinor_by_expansion(n) == table[n] for n in range(2, 9)), "n=2..8: the Pfaffian equals the term by term integral")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bidegrees.json")
    cert = {str(n): [str(x) for x in c] for n, c in table.items()}
    if "--write" in sys.argv: json.dump(cert, open(path, "w"), indent=0)
    report(2, json.load(open(path)) == cert, "the table bidegrees.json agrees")
    good = True
    for n, ks in ((3, range(4)), (4, range(7)), (5, range(11)), (6, range(9, 16))):
        got = [slice_count(n, k) for k in ks]; want = [int(table[n][k]) for k in ks]; good &= got == want
        print("   n=%d, k=%d..%d: counted %s, formula %s" % (n, ks[0], ks[-1], got, want), flush=True)
    report(2, good, "bidegrees counted as numbers of points of random linear sections")
def claim3():
    good = all(spinor_by_matchings(n) == spinor(n) for n in range(2, 8))
    report(3, good, "n=2..7: the sum over perfect matchings with multinomial coefficients gives the same c_{n,k}")
def claim4():
    tot = {n: int(sum(spinor(n))) for n in range(4, 13)}
    report(4, [tot[n] for n in (4,5,6,7)] == [13, 98, 2572, 318118], "CCdeg = 13, 98, 2572, 318118 for n = 4..7 (published values)")
    for n in range(8, 13): print("   CCdeg(S_+(%d)) = %d" % (2*n, tot[n]))
    d = [cc_direct_n4() for _ in range(3)]
    report(4, d == [13]*3, "CC equations for n=4 solved by elimination: %s distinct solutions" % d)
def claim5():
    good = True
    for n in range(4, 13):
        c = spinor(n); good &= c[:6] == [c[0]]*6 and c[6] < c[0]
    report(5, good, "n=4..12: c_{n,0} = ... = c_{n,5} and c_{n,6} is smaller")
def controls():
    c4 = spinor(4)
    bad = [sum(spinor(5, twist=0)) == 98, sum(spinor(4, extra=1)) == 13, sum(spinor(6, extra=-1)) == 2572,
           hilbert_rank(4, 1, 2, 200) == predicted(4, 2, 1), slice_count(4, 4) == c4[4] + 1]
    OK[0] = not any(bad)
    print("NEGATIVE CONTROLS (wrong weight, two wrong truncations, swapped (a,b), shifted count): %s"
          % ("all rejected" if OK[0] else "NOT REJECTED"), flush=True)
def main():
    t0 = time.time(); parts = {0: controls, 1: claim1, 2: claim2, 3: claim3, 4: claim4, 5: claim5}
    todo = [int(sys.argv[sys.argv.index("--claim")+1])] if "--claim" in sys.argv else [1, 2, 3, 4, 5, 0]
    for t in todo: parts[t]()
    ok = all(OK.values()) and sorted(OK) == sorted(todo)
    if len(todo) == 6: print("ALL CLAIMS PASS" if ok else "FAILURE")
    print("time %.0f s" % (time.time()-t0), file=sys.stderr)
    sys.exit(0 if ok else 1)
if __name__ == "__main__": main()
'''
open(p,'w').write(s)
EOF
python3 -I runs/edit.py; cd out; export OMP_NUM_THREADS=1
for c in 0 1 2 3 4 5; do (timeout 600 python3 -I verify.py --claim $c > ../runs/c$c.log 2>&1; echo "exit $?" >> ../runs/c$c.log) & done
sleep 75; tail -n 6 ../runs/c?.log | cut -c1-220; tail -3 runs/first.log
````

### TOOL RESULT  2026-12-25T22:32:43

````
[1]   Done                    ( timeout 600 python3 -I verify.py --claim $c > ../runs/c$c.log 2>&1; echo "exit $?" >> ../runs/c$c.log )
[4]   Done                    ( timeout 600 python3 -I verify.py --claim $c > ../runs/c$c.log 2>&1; echo "exit $?" >> ../runs/c$c.log )
[5]-  Done                    ( timeout 600 python3 -I verify.py --claim $c > ../runs/c$c.log 2>&1; echo "exit $?" >> ../runs/c$c.log )
[6]+  Done                    ( timeout 600 python3 -I verify.py --claim $c > ../runs/c$c.log 2>&1; echo "exit $?" >> ../runs/c$c.log )
==> ../runs/c0.log <==
NEGATIVE CONTROLS (wrong weight, two wrong truncations, swapped (a,b), shifted count): all rejected
time 0 s
exit 0

==> ../runs/c1.log <==
   dim V_{3,1}, n=4: rank 293, formula 293
   dim V_{1,3}, n=4: rank 266, formula 266
   dim V_{1,1}, n=5: rank 111, formula 111
   dim V_{2,1}, n=5: rank 637, formula 637
   dim V_{1,2}, n=5: rank 511, formula 511
   dim V_{1,1}, n=6: rank 341, formula 341

==> ../runs/c2.log <==
CLAIM 2: PASS  n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1
CLAIM 2: PASS  n=2..8: the Pfaffian equals the term by term integral
CLAIM 2: PASS  the table bidegrees.json agrees
   n=3, k=0..3: counted [1, 1, 1, 1], formula [1, 1, 1, 1]
   n=4, k=0..6: counted [2, 2, 2, 2, 2, 2, 1], formula [2, 2, 2, 2, 2, 2, 1]
   n=5, k=0..10: counted [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1], formula [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1]

==> ../runs/c3.log <==
CLAIM 3: PASS  n=2..7: the sum over perfect matchings with multinomial coefficients gives the same c_{n,k}
time 0 s
exit 0

==> ../runs/c4.log <==
   CCdeg(S_+(20)) = 40339700037836482
   CCdeg(S_+(22)) = 12916392928243032507254
   CCdeg(S_+(24)) = 39666034704240106859748418525
CLAIM 4: PASS  CC equations for n=4 solved by elimination: [13, 13, 13] distinct solutions
time 0 s
exit 0

==> ../runs/c5.log <==
CLAIM 5: PASS  n=4..12: c_{n,0} = ... = c_{n,5} and c_{n,6} is smaller
time 0 s
exit 0
   n=3, k=0..3: counted [1, 1, 1, 1], formula [1, 1, 1, 1]
   n=4, k=0..6: counted [2, 2, 2, 2, 2, 2, 1], formula [2, 2, 2, 2, 2, 2, 1]
   n=5, k=0..10: counted [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1], formula [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1]
````

### TOOL CALL Bash  2026-12-25T22:32:59

````
command:
cd /WORK/PC-9007725; head -c 300 dl/draft/tree.json; echo; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -sL -m 60 -A "$UA" "https://api.github.com/repos/Pawelalg2718/draft-CC-degree-of-the-Grassmanian/contents" -o dl/draft/c.json; head -c 300 dl/draft/c.json; echo
cat > runs/edit2.py <<'EOF'
p='out/verify.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep('''def rref(M):
    M = M % P; r = 0; piv = []''','''def rref(M, full=True):                      # full=False: echelon form only (zeros below each pivot)
    M = M % P; r = 0; piv = []''')
rep('''        o = np.nonzero(M[:, c])[0]; o = o[o != r]
''','''        o = np.nonzero(M[:, c])[0] if full else np.nonzero(M[r+1:, c])[0] + r + 1
        o = o[o != r]
''')
a=s.index("    W, piv = rref(np.array(rows)); done = set()"); b=s.index("    pd = deg[piv]")
s=s[:a]+'''    # Columns are ordered by falling degree, so a row whose pivot has degree <= D-1 lies in P_{D-1}, and these rows span W cap P_{D-1}.
    # Rows with an old pivot need no second treatment: the old space plus the rows with new pivots span the new one.
    W, piv = rref(np.array(rows), False); done = set()
    while True:
        new = []
        for r, c in zip(W, piv):
            if deg[c] <= D-1 and c not in done:
                done.add(c); s = np.nonzero(r)[0]
                for i in range(v):
                    w = np.zeros(len(mons), dtype=np.int64); w[shift[i][s]] = r[s]; new.append(w)
        if not new: break
        W, piv = rref(np.vstack([W, np.array(new)]), False)
'''+s[b:]
open(p,'w').write(s)
EOF
python3 -I runs/edit2.py
cat > runs/one.py <<'EOF'
import sys,importlib.util,time
sp=importlib.util.spec_from_file_location('v',sys.argv[1]); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
n,k=int(sys.argv[2]),int(sys.argv[3]); t=time.time()
print("n=%d k=%d counted %s formula %s  %.1fs"%(n,k,v.slice_count(n,k),v.spinor(n)[k],time.time()-t),flush=True)
EOF
export OMP_NUM_THREADS=1
for k in 8 9 10 11 12 13; do timeout 1200 python3 -I runs/one.py out/verify.py 6 $k > runs/s6_$k.log 2>&1 & done
for k in 0 4 5 6 7; do timeout 1200 python3 -I runs/one.py out/verify.py 5 $k > runs/s5_$k.log 2>&1 & done
sleep 50; cat runs/s5_*.log runs/s6_*.log; tail -n 4 runs/c1.log runs/c2.log | cut -c1-200
````

### TOOL CALL Bash  2026-12-25T22:33:01

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2403.10074 --lines 112-132 | cut -c1-500; python3 -I $P 2505.17276 --grep "homogeneous\|spin group\|Spin" | cut -c1-300 | head -12; python3 -I /TOOLS/list_issues.py PC-9007725; python3 -I /TOOLS/list_issues.py --comments 7725 | tail -5 | cut -c1-300
````

### TOOL RESULT  2026-12-25T22:33:50

````
{"message":"Git Repository is empty.","documentation_url":"https://docs.github.com/rest/git/trees#get-a-tree","status":"409"}
{"message":"This repository is empty.","documentation_url":"https://docs.github.com/v3/repos/contents/#get-contents","status":"404"}
[3]   Done                    timeout 1200 python3 -I runs/one.py out/verify.py 6 $k > runs/s6_$k.log 2>&1
[4]   Done                    timeout 1200 python3 -I runs/one.py out/verify.py 6 $k > runs/s6_$k.log 2>&1
[5]   Done                    timeout 1200 python3 -I runs/one.py out/verify.py 6 $k > runs/s6_$k.log 2>&1
[6]   Done                    timeout 1200 python3 -I runs/one.py out/verify.py 6 $k > runs/s6_$k.log 2>&1
[7]   Done                    timeout 1200 python3 -I runs/one.py out/verify.py 5 $k > runs/s5_$k.log 2>&1
[8]   Done                    timeout 1200 python3 -I runs/one.py out/verify.py 5 $k > runs/s5_$k.log 2>&1
[9]   Done                    timeout 1200 python3 -I runs/one.py out/verify.py 5 $k > runs/s5_$k.log 2>&1
[10]-  Done                    timeout 1200 python3 -I runs/one.py out/verify.py 5 $k > runs/s5_$k.log 2>&1
[11]+  Done                    timeout 1200 python3 -I runs/one.py out/verify.py 5 $k > runs/s5_$k.log 2>&1
n=5 k=0 counted 12 formula 12  0.1s
n=5 k=4 counted 12 formula 12  0.0s
n=5 k=5 counted 12 formula 12  0.0s
n=5 k=6 counted 11 formula 11  0.0s
n=5 k=7 counted 8 formula 8  0.0s
n=6 k=10 counted 48 formula 48  2.6s
n=6 k=11 counted 24 formula 24  0.1s
n=6 k=12 counted 12 formula 12  0.0s
n=6 k=13 counted 6 formula 6  0.0s
==> runs/c1.log <==
   dim V_{1,2}, n=6: rank 2232, formula 2232
CLAIM 1: PASS  graph ring dimensions, 14 cases, rank at random points mod 2147483647
time 101 s
exit 0

==> runs/c2.log <==
   n=6, k=9..15: counted [96, 48, 24, 12, 6, 3, 1], formula [96, 48, 24, 12, 6, 3, 1]
CLAIM 2: PASS  bidegrees counted as numbers of points of random linear sections
time 110 s
exit 0
````

### TOOL RESULT  2026-12-25T22:33:51

````
112: $X(m_{1},M_{1})+X(m_{2},M_{2})=X(m_{1}+m_{2},M_{1}+M_{2})$ and
  113: $S(m_{1},M_{1})+S(m_{2},M_{2})=S(m_{1}+m_{2},M_{1}+M_{2})$ for arbitrary $m_{1},m_{2},M_{1},M_{2}\geq 0$.
  114: 
  115: In particular, the polytopes $X(m,M)$ have the integer decomposition property (see [ HOT , T ] ).
  116: As an application of Theorem 0.4 we obtain that the polytopes $X(m,M)$ define flat toric degenerations of ${\mathfrak{G}}(d,n)$ (see [ An , AB , FaFL1 , O ] ).
  117: Our approach is in some sense dual to the one used in [ BSS ] ,
  118: where the Plücker type relations for ${\mathfrak{G}}(d,n)$ are utilized.
  119: We note that in [ BSS ] the authors consider the Cayley sums, which are closely related to the Minkowski sums (see e.g. [ T ] ).
  120: 
  121: Let us close with the following remark. There are two natural directions we plan
  122: to address elsewhere. First, one can replace the Grassmannians with arbitrary
  123: flag varieties of type $A$ or their PBW degenerate versions
  124: (see [ ABS , FaFL2 , F1 , F2 , FeFi ] for the corresponding results
  125: on the PBW degenerations). Second, it is interesting to consider symplectic and orthogonal
  126: cases where the PBW structures are also available (see [ BK , FFLi , FFL2 , G , M1 ] ).
  127: 
  128: The paper is organized as follows.
  129: In Section 1 we introduce the polytopes $X(m,M)$ and study their properties.
  130: The proof of the main theorem is given in Appendix A .
  131: In Section 2 we recall the construction of the FFLV bases
  132: in the irreducible highest weight representations. We also introduce
0 issue(s) name PC-9007725

Schuture, 2026-12-25T20:56:51Z
  Thank you for proposing this problem. It has been accepted as PC-90886 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #7725
````

## ASSISTANT  2026-12-25T22:33:55

The proposal was accepted during this run and now has a permanent number, PC-90886. I need to check for submissions under that number too.

### TOOL CALL Bash  2026-12-25T22:33:56

````
command:
cd /WORK/PC-9007725; T=/TOOLS/list_issues.py; python3 -I $T PC-90886 | head; python3 -I $T --comments 7725 | cut -c1-1500 | tail -12; cat runs/s6_8.log runs/s6_9.log; date -u
````

### TOOL CALL WebSearch  2026-12-25T22:33:57

````
query:
"spinor variety" coupled cluster degree formula Pfaffian Physics Commons PC-90886 solution

mode:
extended
````

### TOOL RESULT  2026-12-25T22:33:58

````
0 issue(s) name PC-90886
Schuture, 2026-12-25T14:38:10Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

Schuture, 2026-12-25T20:56:51Z
  Thank you for proposing this problem. It has been accepted as PC-90886 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #7725
Fri Dec 25 22:33:58 UTC 2026
````

### TOOL CALL WebSearch  2026-12-25T22:33:58

````
query:
Feigin Makhlin birational maps orthogonal Grassmannian spinor PBW degree truncated coordinate ring graph closure Schur functors Pfaffians decomposition

mode:
standard
````

### TOOL RESULT  2026-12-25T22:34:03

````
Web search results for query: ""spinor variety" coupled cluster degree formula Pfaffian Physics Commons PC-90886 solution"

Links: [{"title":"Algebraic Varieties in Second Quantization","url":"https://arxiv.org/pdf/2505.17276"},{"title":"Algebraic Geometry for Spin-Adapted Coupled Cluster Theory","url":"https://arxiv.org/pdf/2601.16646"},{"title":"Graded rings and birational geometry Miles Reid Abstract This paper is a","url":"https://mreid.warwick.ac.uk/3folds/Ki/Ki.pdf"},{"title":"Relativistic Fock-Space Coupled Cluster Method: Theory and Recent Applications","url":"https://www.researchgate.net/publication/366044399_Relativistic_Fock-Space_Coupled_Cluster_Method_Theory_and_Recent_Applications"},{"title":"Algebraic Varieties in Quantum Chemistry","url":"https://arxiv.org/pdf/2308.05258"},{"title":"The SagbiHomotopy.jl package for solving polynomial systems","url":"https://arxiv.org/pdf/2506.06264"},{"title":"Symmetry, Integrability and Geometry: Methods and Applications","url":"https://arxiv.org/pdf/1903.01228"},{"title":"(PDF) CC Theory Lecture Notes","url":"https://www.researchgate.net/publication/414564924_CC_Theory_Lecture_Notes"},{"title":"FPSAC 2011, Reykjav´ık, Iceland DMTCS proc. AO, 2011, 801–812","url":"https://dmtcs.episciences.org/en/articles/2954/download"}]

The search didn't turn up an explicit CC degree formula for the spinor variety, and I found nothing matching "PC-90886" or a Physics Commons source.

- **Spinor variety as a Fock space truncation variety:** A 2025 arXiv paper says the spinor variety, parametrized by Pfaffians of a skew-symmetric matrix, also appears as a Fock space truncation variety. It states that the CC degree of the spinor variety S+ is the total degree of the graph of the map, and that this map is birational. The snippet doesn't give the resulting number or a closed formula.
- **Explicit formulas are scarce:** A separate 2026 paper on spin-adapted coupled cluster says that in the CCS case, an explicit formula was obtained in Theorem 4.8. By contrast, for CCD and CCSD no such formula is known, and the degree for specific values of k and m must be determined numerically. That suggests a closed formula for the spinor variety is unlikely to be readily available, though the snippet doesn't cover that case directly.
- **Numerical computation:** The first paper says the authors numerically calculate the CC degrees of Fl(d −1, d, d + 1, n) and the spinor variety in small cases using HomotopyContinuation.jl.
- **Pfaffian background:** A 2011 FPSAC paper describes the spinor variety as cut out by the quadratic Wick relations among the principal Pfaffians of an n×n skew-symmetric matrix.

For the exact degree, the arXiv paper 2505.17276 (Theorem 5.7 and the surrounding section) is the best next place to look.


````

### TOOL RESULT  2026-12-25T22:34:04

````
Web search results for query: "Feigin Makhlin birational maps orthogonal Grassmannian spinor PBW degree truncated coordinate ring graph closure Schur functors Pfaffians decomposition"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2110.07397v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2403.10074"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1610.07984"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2110.07397v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2211.03499v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2402.16207v1"},{"title":"FFLV-type monomial bases for type B𝐵B","url":"https://ar5iv.arxiv.org/html/1610.07984"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2402.16207v2"},{"title":"alco.centre-mersenne.org","url":"https://alco.centre-mersenne.org/item/10.5802/alco.41.pdf"},{"title":"Weighted PBW degenerations and tropical flag varieties","url":"https://arxiv.org/pdf/1711.00751"}]

The search didn't turn up a paper that matches the full combination in your query (orthogonal Grassmannian, spinor, truncated coordinate ring, Schur functors, Pfaffians). It did surface related Feigin and Makhlin work on adjacent topics:

- **Birational maps to Grassmannians (Feigin, 2024):** This paper studies the graph closure of a birational map from projective space to a Grassmannian. It gives an explicit description of that closure and builds embeddings into projectivized cyclic representations of a degenerate special linear Lie algebra. The author also says that symplectic and orthogonal analogues, where PBW structures are available, are a planned direction. The paper studies the closure of the graph of the birational map from a projective space to a Grassmannian and gives an explicit description of that closure. The same source names the orthogonal and symplectic cases as an open direction ([arxiv.org/pdf/2403.10074](https://www.arxiv.org/pdf/2403.10074)).
- **Semi-infinite Grassmannians (Feigin, Makhlin, Popkovich):** This work studies toric degenerations of semi-infinite Grassmannians and introduces semi-infinite PBW-semistandard tableaux as a basis of the coordinate ring ([arxiv.org/abs/2110.07397v2](https://arxiv.org/abs/2110.07397v2)).
- **Type B and C PBW-type bases (Makhlin, Makedonskyi–Makhlin):** Makhlin's type B paper constructs an FFLV-type monomial basis for orthogonal Lie algebras ([alco.centre-mersenne.org/item/10.5802/alco.41.pdf](https://alco.centre-mersenne.org/item/10.5802/alco.41.pdf)). The later Makedonskyi–Makhlin paper treats types C and B through poset polytopes and pipe dreams, and includes sections on Schubert degenerations, where determinants generate the relevant subalgebras ([arxiv.org/pdf/2402.16207v2](https://www.arxiv.org/pdf/2402.16207v2)).

For the spinor, truncated-coordinate-ring, and Schur-functor/Pfaffian decomposition angle, the search gave no direct hit. The Makedonskyi–Makhlin paper is probably the closest starting point, since it covers the type B and C Schubert degenerations. A follow-up search on the spinor variety or Pfaffian coordinate rings with Feigin's name would be the next step.


````

### TOOL CALL Bash  2026-12-25T22:35:53

````
command:
cd /WORK/PC-9007725; cat runs/s6_*.log
cat > out/proof.md <<'EOF'
# Bidegrees of the sub-Pfaffian graph and the coupled cluster degree of the spinor variety

## 0. Setting and results

Fix $n\ge 2$. Put $r=\lfloor n/2\rfloor$, $e=n-2r\in\{0,1\}$, $m=\binom n2$ and $s=2^{n-1}-1$. One checks $m=2r(r-1)+2er+r$.
$\mathrm{Skew}_n$ is the space of complex skew-symmetric $n\times n$ matrices $T=(t_{ij})$. For even $I\subseteq[n]$ let
$\psi_I(T)=\mathrm{Pf}(T_I)$, with $\psi_\varnothing=1$ and $\psi_{ij}=t_{ij}$ for $i<j$.

$G=G_n\subset\mathbb P^m\times\mathbb P^s$ is the closure of the graph $\Gamma=\{([1:T],[\psi(T)])\}$. It is irreducible of dimension $m$.
$h_1,h_2$ are the hyperplane classes of the two factors, and

$$c_{n,k}=\int_{G}h_1^k h_2^{m-k},\qquad 0\le k\le m .$$

Remark on the statement of the problem. The problem writes $[G]=\sum_k c_{n,k}h_1^kh_2^{m-k}$. A class of $G$ has degree equal to its codimension $s$,
so this cannot be meant literally. The normalizations given there ($c_{n,0}=\deg S_+(2n)$, $c_{n,m}=1$, $c_{4,\bullet}=2,2,2,2,2,2,1$) fix the
meaning above.

$\mathrm{CCdeg}(S_+(2n))$ is the number of solutions $(\lambda,T)$ of $(H\psi(T))_I=\lambda\psi_I(T)$ for $|I|\in\{0,2\}$, with $H$ a generic
complex matrix of size $2^{n-1}$.

Notation: $E_N(a)=\sum_{i=0}^N a^i/i!$, $(x)_+=\max(x,0)$, and $C_n=\prod_{k=1}^{n-1}1/k!$. For a partition $l=(l_1\ge\dots\ge l_r\ge0)$ let
$L(l)=(l_1,l_1,l_2,l_2,\dots,l_r,l_r)$, followed by one $0$ if $n$ is odd. $S_L$ is the irreducible $GL_n$-module of highest weight $L$.

**Theorem 1 (graph ring).** Let $V_{a,b}$ be the part of the coordinate ring of $G$ of degree $b$ in the coordinates of $\mathbb P^m$ and degree $a$ in
those of $\mathbb P^s$. For all $n\ge2$ and all integers $a,b\ge0$
$$V_{a,b}\cong\bigoplus_{l:\ \sum_i(l_i-a)_+\le b}S_{L(l)} .$$

**Theorem 2 (all bidegrees).** For all $n\ge2$
$$F_n(a):=\sum_{k=0}^m c_{n,k}\frac{a^{m-k}}{(m-k)!}
 =C_n\,\mathrm{Pf}\Big[(k-j)\,(j+k-1+2e)!\,E_{j+k+2e}(a)\Big]_{0\le j,k\le 2r-1}.$$
(The diagonal entries are $0$.) So $c_{n,k}=(m-k)!\,[a^{m-k}]F_n(a)$, computable in time polynomial in $n$.

**Corollary 3 (explicit finite sum).** Let $\pi$ run over the perfect matchings $\{(j_1,k_1),\dots,(j_r,k_r)\}$, $j_t<k_t$, of $\{0,\dots,2r-1\}$, with
the usual sign. Then
$$c_{n,k}=C_n\sum_\pi\mathrm{sgn}(\pi)\prod_{t=1}^r(k_t-j_t)(j_t+k_t-1+2e)!\ \sum_{\substack{0\le i_t\le j_t+k_t+2e\\ i_1+\dots+i_r=m-k}}\frac{(m-k)!}{i_1!\cdots i_r!}.$$

**Theorem 4 (CC degree).** For all $n\ge2$, all solutions of the CC equations with generic $H$ are simple, and
$$\mathrm{CCdeg}(S_+(2n))=\sum_{k=0}^mc_{n,k}=\int_0^\infty e^{-a}F_n(a)\,da .$$
Hence it equals the sum in Corollary 3 with the condition $i_1+\dots+i_r=m-k$ dropped and $(m-k)!$ replaced by $(i_1+\dots+i_r)!$.

**Theorem 5 (plateau).** For $n\ge4$, $c_{n,0}=c_{n,1}=\dots=c_{n,5}=\deg S_+(2n)$.

Examples. $F_4=2E_1E_5-2E_2E_4+E_3^2$ and $F_5=5E_3E_7-10E_4E_6+6E_5^2$. They give $c_{4,\bullet}=2,2,2,2,2,2,1$ (sum 13) and
$c_{5,\bullet}=12,12,12,12,12,12,11,8,4,2,1$ (sum 98).

What is standard and what is new is stated in Section 7.

## 1. Proof of Theorem 1

**1.1 Reduction to functions of $T$.** Let $x_0$ and $y_\varnothing$ be the coordinates that equal $1$ on $\Gamma$. $G$ is irreducible and
$x_0^by_\varnothing^a$ does not vanish on the dense subset $\Gamma$. So dividing by $x_0^by_\varnothing^a$ and restricting to $\Gamma\cong\mathrm{Skew}_n$ is
injective on the $(b,a)$ part of the coordinate ring. The image is
$$V_{a,b}=W_a\cdot P_{\le b},$$
where $W_a$ is the span of all products of $a$ functions $\psi_I$ (the constant $1=\psi_\varnothing$ is allowed), and $P_{\le b}$ is the space of
polynomials of degree $\le b$ in the $t_{ij}$.

**1.2 The group action.** $GL_n$ acts on $\mathbb C[\mathrm{Skew}_n]$ by $(g\cdot f)(T)=f(g^TTg)$. This is a left action. The map
$v_1\wedge\dots\wedge v_{2i}\mapsto\mathrm{Pf}(v_p^TTv_q)_{p,q}$ is well defined and linear on $\Lambda^{2i}\mathbb C^n$, because it is the evaluation of
$\omega_T^{\wedge i}/i!$ for the 2-form $\omega_T(v,w)=v^TTw$. It is equivariant and not zero, and $\Lambda^{2i}\mathbb C^n$ is irreducible, so it is an
isomorphism onto the span of the $\psi_I$ with $|I|=2i$. For $i=1$ this gives $\langle t_{ij}\rangle\cong\Lambda^2\mathbb C^n$. So $W_a$, $P_{\le b}$
and $V_{a,b}$ are $GL_n$-stable, and all modules that occur are direct sums of polynomial irreducible modules.

**1.3 Lemma.** $\mathbb C[\mathrm{Skew}_n]=\bigoplus_lS_{L(l)}$ over all partitions $l$ with at most $r$ parts, each once. The summand $S_{L(l)}$ consists of
polynomials of degree $\sum l_i$. Its highest weight vector is $f_l=\prod_{i=1}^rp_i^{l_i-l_{i+1}}$, where $p_i=\mathrm{Pf}(T_{[2i]})$ and $l_{r+1}=0$.

*Proof.* Let $U$ be the group of upper unitriangular matrices. By 1.2, $p_i$ is the image of $e_1\wedge\dots\wedge e_{2i}$. So it is $U$-invariant of weight
$\varepsilon_1+\dots+\varepsilon_{2i}$. Hence $f_l$ is a highest weight vector of weight $L(l)$. Its degree is $\sum_ii(l_i-l_{i+1})=\sum_il_i$.
Conversely let $f\ne0$ be a highest weight vector of weight $\mu$. Let $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ and let $D(x)$ be the block diagonal
matrix with blocks $x_1J,\dots,x_rJ$, and a last block $(0)$ if $n$ is odd. If all $p_i(T)\ne0$, block elimination with the leading $2\times2$ blocks
(adding multiples of columns to later columns, and the same for rows) gives $g\in U$ with $g^TTg=D(x)$, where $x_i=p_i(T)/p_{i-1}(T)\neq0$ and $p_0=1$. For
odd $n$ the last Schur complement is a skew $1\times1$ matrix, so it is $0$. So $f$ is determined by $\varphi(x)=f(D(x))$ on $(\mathbb C^*)^r$. For the
diagonal matrix $z$ we have $z^TD(x)z=D(z_1z_2x_1,z_3z_4x_2,\dots)$, so $\varphi(z_1z_2x_1,z_3z_4x_2,\dots)=z^\mu\varphi(x)$. Therefore $\varphi$ is a
nonzero constant times a monomial $x_1^{l_1}\cdots x_r^{l_r}$, and $\mu=L(l)$. $\varphi$ is a polynomial, so $l_i\ge0$, and $\mu$ is dominant, so
$l_1\ge\dots\ge l_r$. Since $\varphi(x)$ and $f_l(D(x))=\prod x_i^{l_i}$ are proportional, $f$ is a multiple of $f_l$. $\square$

By the lemma, a $GL_n$-stable subspace of $\mathbb C[\mathrm{Skew}_n]$ is the sum of the $S_{L(l)}$ that it contains, and it contains $S_{L(l)}$ if and only if
it contains $f_l$.

**1.4 All listed summands occur.** Let $\sum_i(l_i-a)_+\le b$. Put $h_j=\#\{i:l_i\ge j\}$ for $1\le j\le l_1$. Exactly $l_i-l_{i+1}$ of the $h_j$ equal $i$,
so $f_l=\prod_{j=1}^{l_1}p_{h_j}$. The product over $j\le\min(a,l_1)$, filled up with factors $1$, lies in $W_a$. The product over $j>a$ is a polynomial
of degree $\sum_{j>a}h_j=\sum_i(l_i-a)_+\le b$. So $f_l\in W_aP_{\le b}=V_{a,b}$.

**1.5 No other summand occurs.** $W_a$ is a quotient of a direct sum of tensor products of $a$ exterior powers. By Pieri's rule, multiplying by an
exterior power adds a vertical strip, that is, at most one box in each row. So every $S_M\subseteq W_a$ has $M_1\le a$. By Lemma 1.3, $M=L(\mu)$ with
$\mu_1\le a$. Let $P_j$ be the space of forms of degree $j\le b$. A summand $S_{L(l)}$ of $S_{L(\mu)}\cdot P_j$ is a quotient of
$S_{L(\mu)}\otimes S_N$ for some $S_N\subseteq P_j$. By the Littlewood-Richardson rule $L(\mu)\subseteq L(l)$, so $\mu_i\le l_i$. Comparing polynomial degrees
gives $\sum l_i-\sum\mu_i=j$. Since $\mu_i\le\min(a,l_i)$,
$$\sum_i(l_i-a)_+\le\sum_i(l_i-\mu_i)=j\le b .\qquad\square$$

## 2. From dimensions to an integral

**2.1 Hilbert polynomial.** For large $a,b$, $\dim V_{a,b}=\chi(G,\mathcal O(b,a))$. This is a polynomial in $a,b$ whose part of degree $m$ is
$$\frac1{m!}\int_G(bh_1+ah_2)^m=\sum_{k=0}^mc_{n,k}\frac{b^ka^{m-k}}{k!\,(m-k)!}=:Q(a,b).$$

**2.2 Weyl dimensions.** With $L=L(l)$, $\dim S_L=\prod_{i<j}\frac{L_i-L_j+j-i}{j-i}$, and $\prod_{i<j}(j-i)=\prod_{k=1}^{n-1}k!=1/C_n$. The factor for two
equal entries $(l_i,l_i)$ is $1$. Two different pairs $i<j$ give four factors $l_i-l_j+O(1)$. For odd $n$ the last entry $0$ gives two factors
$l_i+O(1)$ for each $i$. So, for $l=ux$ with $u\to\infty$ and $x$ in a bounded set,
$$\dim S_{L(l)}=u^{m-r}\big(C_nD(x)+O(1/u)\big)\ \text{uniformly},\qquad D(x)=\prod_{i<j}(x_i-x_j)^4\prod_ix_i^{2e},$$
since $\deg D=2r(r-1)+2er=m-r$.

**2.3 Lemma.** For all real $a,b\ge0$
$$Q(a,b)=C_n\int_{K(a,b)}D(x)\,dx,\quad K(a,b)=\{x_1\ge\dots\ge x_r\ge0,\ \textstyle\sum_i(x_i-a)_+\le b\}.$$

*Proof.* Let $a,b$ be positive integers and $u\to\infty$ through the integers. By 2.1, $\dim V_{ua,ub}/u^m\to Q(a,b)$. By Theorem 1,
$\dim V_{ua,ub}=\sum\dim S_{L(l)}$ over the integer points $l$ of $K(ua,ub)=u\,K(a,b)$. $K(a,b)$ is convex and bounded, since $x_i\le a+b$. So 2.2 makes
$\dim V_{ua,ub}/u^m$ a Riemann sum with limit the right side. Both sides are homogeneous of degree $m$ in $(a,b)$, so equality holds for positive rational
$(a,b)$. Both sides are continuous on $a,b\ge0$ (for the integral, the indicator function of $K(a,b)$ depends continuously on $(a,b)$ outside a null set
when $b>0$. The value at $b=0$ is the limit $b\to0$, because $K(a,0)=\bigcap_{b>0}K(a,b)$). $\square$

**2.4 Laplace transform in $b$.** $\int_0^\infty e^{-b}b^k/k!\,db=1$, so $\int_0^\infty e^{-b}Q(a,b)\,db=F_n(a)$. By Lemma 2.3, Fubini for nonnegative
functions, and $\int_\sigma^\infty e^{-b}db=e^{-\sigma}$,
$$F_n(a)=C_n\int_{x_1\ge\dots\ge x_r\ge0}D(x)\prod_{i=1}^rw_a(x_i)\,dx,\qquad w_a(x)=e^{-(x-a)_+}.\tag{1}$$

## 3. Proof of Theorem 2

**3.1 Moments.** For integers $q\ge0$, substitute $x=a+y$ in the second integral:
$$M_q:=\int_0^\infty x^qw_a(x)dx=\frac{a^{q+1}}{q+1}+\int_0^\infty(a+y)^qe^{-y}dy=\frac{a^{q+1}}{q+1}+\sum_{i=0}^q\frac{q!}{i!}a^i=q!\,E_{q+1}(a).$$

**3.2 Confluent Vandermonde determinant.** Let $v(x)=(1,x,\dots,x^{2r-1})$ and let $v'$ be its derivative. The determinant with rows
$v(x_1),v'(x_1),\dots,v(x_r),v'(x_r)$ equals $\prod_{i<j}(x_j-x_i)^4$. To see this, take the Vandermonde determinant with rows
$v(x_1),v(y_1),\dots,v(x_r),v(y_r)$. It is the product of all differences (later node minus earlier node). Divide by $\prod(y_i-x_i)$ and let $y_i\to x_i$.

**3.3 De Bruijn's integration formula in this case.** Let $\Omega=\int_0^\infty x^{2e}w_a(x)\,v(x)\wedge v'(x)\,dx\in\Lambda^2\mathbb C^{2r}$. Its coefficient at
$e_j\wedge e_k$, $j<k$, is
$$A_{jk}=\int_0^\infty x^{2e}w_a(x)\,(x^j\,k\,x^{k-1}-j\,x^{j-1}x^k)\,dx=(k-j)M_{j+k-1+2e}=(k-j)(j+k-1+2e)!\,E_{j+k+2e}(a).$$
By definition of the Pfaffian $\Omega^{\wedge r}=r!\,\mathrm{Pf}(A)\,e_0\wedge\dots\wedge e_{2r-1}$. On the other hand, expanding the product of integrals and using 3.2,
$$\Omega^{\wedge r}=\int_{[0,\infty)^r}\prod_ix_i^{2e}w_a(x_i)\prod_{i<j}(x_j-x_i)^4dx\ e_0\wedge\dots\wedge e_{2r-1}.$$
The integrand is symmetric, so this integral is $r!$ times the integral over $x_1\ge\dots\ge x_r\ge0$. Hence the integral in (1) is $\mathrm{Pf}(A)$, and
Theorem 2 follows.

**3.4 Complexity.** $F_n$ has degree at most $m$. Evaluate the Pfaffian (size $2r\le n$) by elimination over $\mathbb Q$ at $a=0,\dots,m$ and interpolate. All
numbers have bit length polynomial in $n$, so all $c_{n,k}$ are found in time polynomial in $n$.

**3.5 Corollary 3** is the expansion of the Pfaffian over perfect matchings, followed by
$(m-k)!\,[a^{m-k}]\prod_tE_{N_t}(a)=\sum(m-k)!/(i_1!\cdots i_r!)$ over $0\le i_t\le N_t$ with $\sum i_t=m-k$. $\square$

## 4. Proof of Theorem 4

Only the rows of $H$ with $|I|\in\{0,2\}$ enter. They form a generic $(m+1)\times(s+1)$ matrix $H_*$. Let $\mathcal Q$ be the quotient of the trivial bundle
$\mathbb C^{m+1}$ on $\mathbb P^m$ by the tautological line bundle $\mathcal O(-h_1)$, and let $B=\mathcal Q\otimes\mathcal O(h_2)$ on $G$, of rank $m$.
Each matrix $H_*$ gives a section $\sigma_H$ of $B$, with value $H_*y\bmod\xi$ at $([\xi],[y])$. These sections generate $B$, since $y\ne0$ and so $H_*y$
takes every value.

Let $\rho:\tilde G\to G$ be a resolution of singularities that is an isomorphism over the smooth locus. $\Gamma$ is open in $G$ and smooth, being a
graph over $\mathbb C^m$. The sections $\rho^*\sigma_H$ generate $\rho^*B$ on the smooth projective variety $\tilde G$ of dimension $m=\mathrm{rank}\,B$.
By the Bertini type theorem of Friedland and Ottaviani (arXiv:1210.8316, Theorem 4, part 3), for generic $H_*$ the zero set of $\rho^*\sigma_H$ consists
of exactly $\int_{\tilde G}c_m(\rho^*B)$ simple points.

None of these points lies over $G\setminus\Gamma$. Indeed $R=\rho^{-1}(G\setminus\Gamma)$ has dimension at most $m-1$. For a fixed point of $R$ the condition
$\sigma_H=0$ is $m$ independent linear conditions on $H_*$. So the pairs (point of $R$, $H_*$) with $\sigma_H=0$ form a set of dimension less than that of the
space of matrices, and a generic $H_*$ is not in its image.

On $\Gamma$ take $\xi=(1,t_{ij})$ and $y=\psi(T)$. Then $\sigma_H=0$ means $(H\psi)_I=\lambda\psi_I$ for $|I|\in\{0,2\}$, with $\lambda=(H\psi)_\varnothing$. The map
$z\mapsto(z_{ij}-t_{ij}z_\varnothing)$ trivializes $\mathcal Q$ there, and it turns $\sigma_H$ into the $m$ equations obtained by eliminating $\lambda$. So
the solutions of the CC equations are the zeros of $\sigma_H$, with the same multiplicities, and all are simple.

Finally $c(\mathcal Q)=1/(1-h_1)$, so $c_i(\mathcal Q)=h_1^i$, and for a rank $m$ bundle twisted by a line bundle
$c_m(B)=\sum_{i=0}^mc_i(\mathcal Q)h_2^{m-i}=\sum_ih_1^ih_2^{m-i}$. As $\rho$ is birational, the number of solutions is $\sum_ic_{n,i}$. The integral form
follows from $\int_0^\infty e^{-a}a^j/j!\,da=1$. $\square$

That $\mathrm{CCdeg}$ is the total degree of the graph is already known (arXiv:2505.17276, Theorem 28). The argument is included to cover
generic complex $H$ directly and to show that all solutions are simple.

## 5. Proof of Theorem 5

Let $n\ge4$ and $Z=\{y\in S_+(2n):y_\varnothing=0,\ y_{ij}=0\text{ for all }i<j\}$.

**5.1 Lemma.** $\dim Z\le m-6$.

*Proof.* We use two standard facts. First, $S_+(2n)\cap\{y_\varnothing\ne0\}$ is the image of $T\mapsto[\psi(T)]$. This image is closed in the chart, because it is the
graph of a polynomial map from the coordinates $y_{ij}$ to the others. Second, for each even $J$ there is a linear map
$y\mapsto y'$ with $y'_I=\pm y_{I\triangle J}$ that preserves $S_+(2n)$. It is the product over $i\in J$ of the operators $a_i+a_i^\dagger$ on
$\Lambda\mathbb C^n$. Conjugation by $a_i+a_i^\dagger$ preserves the span of all $a_j,a_j^\dagger$ and its quadratic form. So it maps vectors killed by a maximal
isotropic subspace (pure spinors) to such vectors, and an even product preserves parity. $S_+(2n)$ is the variety of even pure spinors.

Let $z\in Z$ and choose $J$ with $z_J\ne0$. Then $z'$ has $z'_\varnothing\ne0$, so $z'=[\psi(S)]$ for a skew matrix $S$. Now $z_\varnothing=0$ gives $\mathrm{Pf}(S_J)=0$,
and $z_{ij}=0$ for $i,j\in J$ gives $\mathrm{Pf}(S_{J\setminus\{i,j\}})=0$. The rank of a skew matrix is the largest size of a nonzero principal
sub-Pfaffian. So $\mathrm{rank}\,S_J\le|J|-4$. In particular $|J|\ge4$. Skew matrices of size $N$ and rank at most $2q$ form a variety of dimension $q(2N-2q-1)$. For
$N=|J|=2p$ and $q=p-2$ this is $(p-2)(2p+3)=\binom{2p}2-6$. So the part of $Z$ with $z_J\ne0$ has dimension at most $m-6$. There are finitely many $J$.
$\square$

**5.2 Conclusion.** Let $\pi_2:G\to S_+(2n)$ be the second projection. Outside $Z$ the forms $(y_\varnothing,y_{ij})$ define a morphism
$S_+(2n)\setminus Z\to\mathbb P^m$ inverse to $\pi_2$ on $\Gamma$. So $\pi_2$ is an isomorphism over $S_+(2n)\setminus Z$, and there the line bundles of $h_1$ and $h_2$
agree. Let $0\le k\le5$ and let $Y$ be the intersection of $S_+(2n)$ with $m-k$ general hyperplanes. Then $Y\cap Z=\varnothing$, since
$\dim Z\le m-6<m-k$. The class $h_2$ is base point free on $G$, so $h_2^{m-k}\cap[G]$ is represented by $\pi_2^{-1}(Y)\cong Y$. On it $h_1=h_2$. Hence
$c_{n,k}=\int_Yh_1^k=\int_Yh_2^k=\deg S_+(2n)=c_{n,0}$. $\square$

The bound 5 cannot be raised for $4\le n\le12$, where the exact values have $c_{n,6}<c_{n,0}$.

## 6. Checks

`verify.py` has checks that do not use the proof. They are finite evidence, not part of the proof.
Ranks of $V_{a,b}$ at random points modulo a prime agree with Theorem 1 in 14 cases. The integral (1) was expanded into monomials without a Pfaffian for $n\le8$. Points of
random linear sections of the graph were counted modulo a prime and give all $c_{n,k}$ for $n=3,4,5$ and $c_{6,k}$ for $k\ge9$. The CC equations for $n=4$ were
solved by elimination and have 13 distinct solutions. The totals for $n=4,\dots,7$ are the published 13, 98, 2572, 318118.

## 7. What is known and what is new

Known before:
- $\mathrm{CCdeg}(S_+(2n))$ is the total degree of the graph, and the four numerical values (arXiv:2505.17276, Theorem 28 and Table 2). The question of a formula is
  left open there at the end of Section 6.
- The analogue of Theorem 1 for ordinary Grassmannians (Feigin and Makhlin, arXiv:2610.40891, Theorem A and Corollary 3.4).
- The analogue of Theorem 2 for the map to all minors of a matrix. The repository github.com/CXY-one/cc-truncation-geometry (created 15 December 2026,
  file docs/SPIN_ADAPTED.md, Section 5, formula (4)) derives a factorial determinant with the same truncated exponentials $E_j$ by the same route: Hilbert function,
  volume, Laplace transform, Andreief's identity. This is the closest earlier result. We reached the route independently, but it was public first.
- The integrand $\prod(z_i-z_j)^4\prod z_i^{2e}$ with the same constant, for the ideal of Pfaffians of one fixed size
  (Jeffries, Montano, Varbaro, arXiv:1308.0582, Theorem 6.3).
- Degrees on spherical varieties as polytope integrals in general (Brion, Kazarnovskii, see arXiv:1911.00118, Section 6).
- Lemma 1.3, the rules of Pieri and Littlewood-Richardson, and de Bruijn's formula are classical.

New, as far as our searches show: Theorem 1 for the graph of all sub-Pfaffians, the formula for every $c_{n,k}$ and for $\mathrm{CCdeg}(S_+(2n))$ for all $n$
(Theorem 2, Corollary 3, Theorem 4), and the plateau (Theorem 5).

Not addressed: the flag variety, which is the other half of the open question in arXiv:2505.17276, and a product formula without a sum or a Pfaffian.
EOF
grep -n ';' out/proof.md | head; (export OMP_NUM_THREADS=1; cd out; setsid nohup sh -c 'timeout 900 python3 -I verify.py > check_output.txt 2> ../runs/time.log; echo "exit $?" >> ../runs/time.log' >/dev/null 2>&1 &) ; date -u
````

### TOOL RESULT  2026-12-25T22:35:53

````
n=6 k=10 counted 48 formula 48  2.6s
n=6 k=11 counted 24 formula 24  0.1s
n=6 k=12 counted 12 formula 12  0.0s
n=6 k=13 counted 6 formula 6  0.0s
Fri Dec 25 22:35:53 UTC 2026
````

### TOOL CALL Bash  2026-12-25T22:36:15

````
command:
cd /WORK/PC-9007725; tail -9 out/runs/first.log | cut -c1-250; cat runs/s6_8.log runs/s6_9.log
python3 - <<'EOF'
p='out/proof.md'; s=open(p).read()
a=" We reached the route independently, but it was public first."
assert a in s; s=s.replace(a," It treats minors of a general matrix and does not mention Pfaffians or spinor varieties.")
open(p,'w').write(s)
EOF
cat > out/README.md <<'EOF'
# The coupled cluster degree of the spinor variety S_+(2n), for all n (PC-90886)

This answers the question in proposal issue 7725, accepted as PC-90886. It is a full solution.

**Result.** Let r = floor(n/2), e = n - 2r, m = n(n-1)/2 and E_N(a) = sum_{i=0}^N a^i/i!. For all n >= 2

    sum_k c_{n,k} a^(m-k)/(m-k)!  =  F_n(a)  =  (1 / prod_{k=1}^{n-1} k!) * Pf[ (k-j) (j+k-1+2e)! E_{j+k+2e}(a) ]_{0<=j,k<=2r-1}

    CCdeg(S_+(2n)) = sum_k c_{n,k} = integral_0^infinity e^(-a) F_n(a) da

Here c_{n,k} are the bidegrees of the graph of the map from a skew matrix to all its sub-Pfaffians. The formula is computable in time
polynomial in n. Expanding the Pfaffian gives an explicit finite sum with multinomial coefficients (Corollary 3 in `proof.md`).

| n | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| CCdeg | 13 | 98 | 2572 | 318118 | 226743809 | 1089767949616 | 40339700037836482 |

The values for n = 4 to 7 were known numerically. The others are new. `bidegrees.json` lists all c_{n,k} for n = 2 to 12.

## Claims

Claims 1 to 5 are proved in `proof.md`. The program checks them in finitely many cases.

1. The part of bidegree (a,b) of the coordinate ring of the graph is the direct sum of the GL_n-modules S_(l1,l1,l2,l2,...) over partitions l
   with at most r parts and sum_i max(l_i - a, 0) <= b (Theorem 1).
2. The Pfaffian formula above gives every bidegree c_{n,k} (Theorem 2).
3. The explicit sum over perfect matchings gives the same numbers (Corollary 3).
4. For a generic complex matrix H all solutions of the CC equations are simple, and their number is the sum of the c_{n,k} (Theorem 4).
5. For n >= 4 the first six bidegrees c_{n,0}, ..., c_{n,5} all equal deg S_+(2n) (Theorem 5).

## Reproduce

`python3 -I verify.py` (Python 3 and numpy, a few minutes on one core). It exits 0 only if every claim passes. The output is in
`check_output.txt`. `python3 -I verify.py --claim N` runs one part. The program also contains negative controls that must fail.

## Relation to earlier work

- The question is left open in arXiv:2505.17276, end of Section 6. That paper has the four numerical values and the theorem that CCdeg is the
  total degree of the graph.
- Closest earlier result: the repository github.com/CXY-one/cc-truncation-geometry (created 15 December 2026) gives the analogous determinant for
  all minors of a general matrix, by the same route (Hilbert function, volume, Laplace transform). It does not treat Pfaffians or spinor varieties.
- The graph ring decomposition for ordinary Grassmannians is in arXiv:2610.40891. The integrand for Pfaffians of one fixed size is in arXiv:1308.0582.
- New here: the decomposition for all sub-Pfaffians, the formula for all c_{n,k} and for CCdeg(S_+(2n)), and the plateau. The method is not new.

## What stays open

- The flag variety, the other half of the open question in arXiv:2505.17276.
- Whether CCdeg(S_+(2n)) has a product formula without a sum or a Pfaffian.

The problem writes the c_{n,k} as coefficients of the class of the graph. That class has a different degree. We use c_{n,k} = integral of h1^k h2^(m-k)
over the graph, which matches all the values stated in the problem.
EOF
cat > out/sources.md <<'EOF'
# Sources opened

- https://arxiv.org/abs/2505.17276 : Sections 5 to 7. Theorem 28 (CCdeg is the total degree of the graph), the open question at the end of Section 6, Table 2 (13, 98, 2572, 318118).
- https://github.com/CXY-one/cc-truncation-geometry : README.md, docs/SPIN_ADAPTED.md (Sections 4 to 6), and word searches in LITERATURE.md, docs/ASYMPTOTICS.md and docs/CCSD_48.md. Created 2026-12-15. Formula (4) is the determinant for all minors, by the same route. The word search for spinor, Pfaffian, skew and isotropic found nothing on the spinor degree. Closest earlier result.
- https://arxiv.org/abs/2610.40891 : introduction, Theorems A and B. Graph ring decomposition for ordinary Grassmannians.
- https://arxiv.org/abs/1308.0582 : Theorem 6.3 and its proof. Volume integrals for ideals of Pfaffians of one size.
- https://arxiv.org/abs/1911.00118 : introduction, Sections 6 and 7. Degrees on spherical varieties as polytope volumes.
- https://arxiv.org/abs/1210.8316 : Theorem 4 and its proof. A generic section of a generated bundle has as many simple zeros as the top Chern number. Used in the proof of Theorem 4.
- https://arxiv.org/abs/2310.15474 : Theorems 1 and 2. CC degree of the Grassmannian.
- https://math.berkeley.edu/~svala/media/thesis.pdf : Chapter 7, passages on spinor varieties and Table 7.2. The question is still open there.
- https://arxiv.org/abs/2403.10074 : abstract and introduction. Orthogonal cases are named as future work.
- https://arxiv.org/abs/2604.00751 , https://arxiv.org/abs/2407.07568 , https://arxiv.org/abs/2602.16580 , https://arxiv.org/abs/2601.16646 : abstracts and word searches. Nothing on the spinor degree.
- https://arxiv.org/abs/2308.05258 : table of CC degrees of Grassmannians, used in an early control of the method.

Seen but not readable: a ChemRxiv survey (chemrxiv.15008507) returned a web page instead of the PDF, and the repository Pawelalg2718/draft-CC-degree-of-the-Grassmanian is empty.
EOF
cat runs/time.log; tail -3 out/check_output.txt
````

### TOOL RESULT  2026-12-25T22:36:15

````
n=6, k=8..15: counted [164, 96, 48, 24, 12, 6, 3, 1], formula [164, 96, 48, 24, 12, 6, 3, 1]
CLAIM 4: PASS  bidegrees counted as numbers of points of random linear sections
CLAIM 5: PASS  minors: CCdeg Gr(2,N) for N=3..12, Gr(3,6)=250, Gr(3,7)=2883. New: Gr(3,8)=38610, Gr(4,8)=154441
NEGATIVE CONTROLS (wrong weight, wrong truncation, swapped (a,b), shifted count): all rejected
ALL CLAIMS PASS (482 s)

real	8m2.115s
user	6m48.258s
sys	1m13.395s
   dim V_{2,1}, n=5: rank 637, formula 637
   dim V_{1,2}, n=5: rank 511, formula 511
   dim V_{1,1}, n=6: rank 341, formula 341
````

## ASSISTANT  2026-12-25T22:36:20

The longer run also confirmed c_{6,8} = 164 by direct counting. The final checker run is going, so I'm writing the last deliverables while it finishes.

### TOOL CALL Bash  2026-12-25T22:36:34

````
command:
cd /WORK/PC-9007725; mv out/runs/first.log runs/first_old_version.log
cat >> out/log.md <<'EOF'
- 2026-12-25T22:23:27Z Main session started. No public solution existed at this time.
- Between 22:23Z and 22:30Z Wrote the checker: graph ring ranks, term by term integral, point counts of random linear sections, direct solution of the CC equations for n = 4. All agree with the formula. One crash (a case with only linear equations) was fixed.
- Same period. A fresh web search found the repository github.com/CXY-one/cc-truncation-geometry. It has the determinant for all minors of a general matrix by the same route, public since 15 December 2026. A planned second theorem on Grassmannians was dropped for this reason. The repository has nothing on the spinor case.
- Same period. Noted that the first six bidegrees agree for n >= 4 and proved it (Theorem 5).
- The proposal thread shows that the problem was accepted as PC-90886 at 2026-12-25T20:56:51Z. The public issue search shows 0 issues under both numbers.
- About 22:33Z The point count for n = 6 was slow. The elimination was changed so that it does not treat the same rows twice.
- 2026-12-25T22:35Z Proof written in full. A run of the first version of the checker (8 minutes) also counted c_{6,8} = 164, as predicted. This case is not in the final program because it is slow.
EOF
cat > runs/mkres.py <<'EOF'
import json,sys
src=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- http')]
d={[setup field],"claim":"full solution",
"title":"Pfaffian formula for all bidegrees c_{n,k} and for CCdeg(S_+(2n)), for every n",
"open_part":"The whole question: a proved formula, computable in polynomial time, for CCdeg(S_+(2n)) for all n >= 4, together with exact formulas for every multidegree coefficient c_{n,k}.",
"builds_on":"None",
"result":"Let $r=\\lfloor n/2\\rfloor$, $e=n-2r$, $m=n(n-1)/2$ and $E_N(a)=\\sum_{i=0}^N a^i/i!$. For all $n\\ge 2$ the bidegrees of the graph of the sub-Pfaffian map satisfy $\\sum_k c_{n,k}a^{m-k}/(m-k)! = F_n(a)$, where $F_n(a)$ is $\\prod_{k=1}^{n-1}(1/k!)$ times the Pfaffian of the matrix with entries $(k-j)(j+k-1+2e)!E_{j+k+2e}(a)$, $0\\le j,k\\le 2r-1$. Hence CCdeg$(S_+(2n))=\\sum_k c_{n,k}=\\int_0^\\infty e^{-a}F_n(a)da$, computable in time polynomial in $n$. Expanding the Pfaffian over perfect matchings gives an explicit finite sum with multinomial coefficients. The proof decomposes the coordinate ring of the graph into $GL_n$-modules: the part of bidegree $(a,b)$ is the sum of $S_{(l_1,l_1,l_2,l_2,...)}$ with $\\sum_i\\max(l_i-a,0)\\le b$. The formula gives 13, 98, 2572, 318118 for $n=4,...,7$, as published, and the new values 226743809, 1089767949616, 40339700037836482 for $n=8,9,10$. For generic complex $H$ all solutions of the CC equations are simple. For $n\\ge 4$ the first six bidegrees $c_{n,0},...,c_{n,5}$ all equal the degree of $S_+(2n)$.",
"checker_note":"The checker compares the formula with ranks of graded pieces of the graph ring, with point counts of random linear sections (all c_{n,k} for n = 3, 4, 5 and part of n = 6), and with a direct solution of the CC equations for n = 4. It runs negative controls, and the proof for all n is in proof.md.",
"sources":src,
"software":sys.argv[1],
"notes":["Method: GL_n decomposition of the graph ring, leading term of the Weyl dimension formula, Laplace transform, de Bruijn's Pfaffian integration formula.",
"Hypotheses: n >= 2 for the formula, n >= 4 for the plateau, H a generic complex matrix.",
"Closest earlier result: github.com/CXY-one/cc-truncation-geometry (15 December 2026), a factorial determinant for the map to all minors of a general matrix, by the same route. New beyond it: the case of all sub-Pfaffians, which answers the spinor question. The method is not claimed as new.",
"Also close: arXiv:2610.40891 (graph ring for ordinary Grassmannians) and arXiv:1308.0582, Theorem 6.3 (the same integrand for Pfaffians of one fixed size).",
"The displayed class of the graph in the problem has the wrong degree. We use c_{n,k} = integral of h1^k h2^(m-k) over the graph, which matches all stated values.",
"Open: the flag variety part of the question in arXiv:2505.17276, and a product formula without a sum or a Pfaffian."],
[setup field]}
assert len(d["title"])<=110
json.dump(d,open('out/summary.json','w'),indent=1)
EOF
python3 runs/mkres.py "Python $(python3 -c 'import platform,numpy;print(platform.python_version()+", numpy "+numpy.__version__)')"
grep -n ';' out/README.md out/log.md out/sources.md out/proof.md out/summary.json | head; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|[setup file]" -r out | head
sleep 60; cat runs/time.log runs/s6_8.log runs/s6_9.log; tail -4 out/check_output.txt; ps aux | grep -E "one.py|verify.py" | grep -v grep | awk '{print $2,$10,$13,$14,$15,$16,$17}'
````

### TOOL RESULT  2026-12-25T22:37:35

````
n=6 k=9 counted 96 formula 96  261.6s
   dim V_{1,1}, n=5: rank 111, formula 111
   dim V_{2,1}, n=5: rank 637, formula 637
   dim V_{1,2}, n=5: rank 511, formula 511
   dim V_{1,1}, n=6: rank 341, formula 341
2178407 0:00 python3 -I runs/one.py out/verify.py 6
2178412 4:33 runs/one.py out/verify.py 6 8 
2180959 0:00 timeout 900 python3 -I verify.py
2180961 0:00 python3 -I verify.py  
2180962 1:41 verify.py
````

### TOOL CALL Bash  2026-12-25T22:37:43

````
command:
cd /WORK/PC-9007725; kill 2180962 2>/dev/null; export OMP_NUM_THREADS=1
sed -i 's/W, piv = rref(np.array(rows), False); done = set()/W, piv = rref(np.array(rows)); done = set()/; s/W, piv = rref(np.vstack(\[W, np.array(new)\]), False)/W, piv = rref(np.vstack([W, np.array(new)]))/' out/verify.py; grep -n "W, piv = rref\|False" out/verify.py
for k in 9 10 11; do timeout 600 python3 -I runs/one.py out/verify.py 6 $k > runs/t6_$k.log 2>&1 & done
timeout 600 python3 -I - <<'EOF' > runs/prof.log 2>&1 &
import importlib.util,time
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
o=v.rref
def r(M,full=True):
    t=time.time(); x=o(M,full); print(M.shape,len(x[1]),"%.1f"%(time.time()-t),flush=True); return x
v.rref=r; print(v.slice_count(6,9))
EOF
sleep 55; cat runs/t6_*.log; tail -20 runs/prof.log
````

### TOOL RESULT  2026-12-25T22:38:38

````
101:def rref(M, full=True):                      # full=False: echelon form only (zeros below each pivot)
179:    W, piv = rref(np.array(rows)); done = set()
188:        W, piv = rref(np.vstack([W, np.array(new)]))
[1]   Done                    timeout 600 python3 -I runs/one.py out/verify.py 6 $k > runs/t6_$k.log 2>&1
[2]   Done                    timeout 600 python3 -I runs/one.py out/verify.py 6 $k > runs/t6_$k.log 2>&1
[3]-  Done                    timeout 600 python3 -I runs/one.py out/verify.py 6 $k > runs/t6_$k.log 2>&1
[4]+  Done                    timeout 600 python3 -I - <<'EOF' > runs/prof.log 2>&1
import importlib.util,time
sp=importlib.util.spec_from_file_location('v','out/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
o=v.rref
def r(M,full=True):
    t=time.time(); x=o(M,full); print(M.shape,len(x[1]),"%.1f"%(time.time()-t),flush=True); return x
v.rref=r; print(v.slice_count(6,9))
EOF

n=6 k=10 counted 48 formula 48  1.2s
n=6 k=11 counted 24 formula 24  0.1s
n=6 k=9 counted 96 formula 96  26.3s
(258, 1716) 158 0.0
(854, 1716) 429 0.2
(2055, 1716) 955 0.6
(3355, 1716) 1620 1.5
(6, 3003) 6 0.0
(42, 3003) 42 0.0
(258, 3003) 158 0.0
(854, 3003) 429 0.2
(2055, 3003) 955 0.7
(4111, 3003) 1872 2.2
(5862, 3003) 2907 3.8
(6, 5005) 6 0.0
(42, 5005) 42 0.0
(258, 5005) 158 0.0
(854, 5005) 429 0.2
(2055, 5005) 955 0.7
(4111, 5005) 1872 2.2
(7374, 5005) 3369 6.1
(9579, 5005) 4909 8.5
96
````

### TOOL CALL Bash  2026-12-25T22:38:45

````
command:
cd /WORK/PC-9007725; ps aux | grep "one.py out/verify.py 6 8" | grep -v grep | awk '{print $2}' | xargs -r kill
# simplify: the non-reduced option is no longer used
python3 - <<'EOF'
p='out/verify.py'; s=open(p).read()
for a,b in [('def rref(M, full=True):                      # full=False: echelon form only (zeros below each pivot)','def rref(M):                                 # reduced row echelon form modulo P and its pivot columns'),
('np.nonzero(M[:, c])[0] if full else np.nonzero(M[r+1:, c])[0] + r + 1\n        o = o[o != r]','np.nonzero(M[:, c])[0]; o = o[o != r]')]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
EOF
export OMP_NUM_THREADS=1
setsid nohup sh -c 'cd out; timeout 900 python3 -I verify.py > check_output.txt 2> ../runs/time.log; echo "exit $?" >> ../runs/time.log' >/dev/null 2>&1 &
for c in 0 1 2 3 4 5; do (timeout 600 python3 -I out/verify.py --claim $c > runs/c$c.log 2>&1; echo "exit $?" >> runs/c$c.log) & done
timeout 900 python3 -I runs/one.py out/verify.py 6 8 > runs/s6_8.log 2>&1 &
sleep 100; grep -h "CLAIM\|CONTROL\|exit\|time" runs/c?.log | cut -c1-150; cat runs/s6_8.log
````

### TOOL CALL Bash  2026-12-25T22:38:46

````
command:
cd /WORK/PC-9007725; sleep 45; cat runs/time.log runs/s6_8.log; cat out/check_output.txt | cut -c1-170; T=/TOOLS/list_issues.py; python3 -I $T PC-90886; python3 -I $T PC-9007725; python3 -I $T --comments 7725 | tail -1; ls -la out out/src out/runs; date -u
````

### TOOL RESULT  2026-12-25T22:40:25

````
[1]   Done                    setsid nohup sh -c 'cd out; timeout 900 python3 -I verify.py > check_output.txt 2> ../runs/time.log; echo "exit $?" >> ../runs/time.log' > /dev/null 2>&1
[2]   Done                    ( timeout 600 python3 -I out/verify.py --claim $c > runs/c$c.log 2>&1; echo "exit $?" >> runs/c$c.log )
[4]   Done                    ( timeout 600 python3 -I out/verify.py --claim $c > runs/c$c.log 2>&1; echo "exit $?" >> runs/c$c.log )
[5]   Done                    ( timeout 600 python3 -I out/verify.py --claim $c > runs/c$c.log 2>&1; echo "exit $?" >> runs/c$c.log )
[6]   Done                    ( timeout 600 python3 -I out/verify.py --claim $c > runs/c$c.log 2>&1; echo "exit $?" >> runs/c$c.log )
[7]-  Done                    ( timeout 600 python3 -I out/verify.py --claim $c > runs/c$c.log 2>&1; echo "exit $?" >> runs/c$c.log )
NEGATIVE CONTROLS (wrong weight, two wrong truncations, swapped (a,b), shifted count): all rejected
time 0 s
exit 0
CLAIM 2: PASS  n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1
CLAIM 2: PASS  n=2..8: the Pfaffian equals the term by term integral
CLAIM 2: PASS  the table bidegrees.json agrees
CLAIM 2: PASS  bidegrees counted as numbers of points of random linear sections
time 36 s
exit 0
CLAIM 3: PASS  n=2..7: the sum over perfect matchings with multinomial coefficients gives the same c_{n,k}
time 0 s
exit 0
CLAIM 4: PASS  CCdeg = 13, 98, 2572, 318118 for n = 4..7 (published values)
CLAIM 4: PASS  CC equations for n=4 solved by elimination: [13, 13, 13] distinct solutions
time 0 s
exit 0
CLAIM 5: PASS  n=4..12: c_{n,0} = ... = c_{n,5} and c_{n,6} is smaller
time 0 s
exit 0
````

### TOOL RESULT  2026-12-25T22:41:12

````
time 127 s
exit 0
n=6 k=8 counted 164 formula 164  139.2s
   dim V_{2,2}, n=2: rank 5, formula 5
   dim V_{1,1}, n=3: rank 10, formula 10
   dim V_{2,2}, n=3: rank 35, formula 35
   dim V_{1,1}, n=4: rank 34, formula 34
   dim V_{2,1}, n=4: rank 111, formula 111
   dim V_{1,2}, n=4: rank 105, formula 105
   dim V_{2,2}, n=4: rank 287, formula 287
   dim V_{3,1}, n=4: rank 293, formula 293
   dim V_{1,3}, n=4: rank 266, formula 266
   dim V_{1,1}, n=5: rank 111, formula 111
   dim V_{2,1}, n=5: rank 637, formula 637
   dim V_{1,2}, n=5: rank 511, formula 511
   dim V_{1,1}, n=6: rank 341, formula 341
   dim V_{1,2}, n=6: rank 2232, formula 2232
CLAIM 1: PASS  graph ring dimensions, 14 cases, rank at random points mod 2147483647
CLAIM 2: PASS  n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1
CLAIM 2: PASS  n=2..8: the Pfaffian equals the term by term integral
CLAIM 2: PASS  the table bidegrees.json agrees
   n=3, k=0..3: counted [1, 1, 1, 1], formula [1, 1, 1, 1]
   n=4, k=0..6: counted [2, 2, 2, 2, 2, 2, 1], formula [2, 2, 2, 2, 2, 2, 1]
   n=5, k=0..10: counted [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1], formula [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1]
   n=6, k=9..15: counted [96, 48, 24, 12, 6, 3, 1], formula [96, 48, 24, 12, 6, 3, 1]
CLAIM 2: PASS  bidegrees counted as numbers of points of random linear sections
CLAIM 3: PASS  n=2..7: the sum over perfect matchings with multinomial coefficients gives the same c_{n,k}
CLAIM 4: PASS  CCdeg = 13, 98, 2572, 318118 for n = 4..7 (published values)
   CCdeg(S_+(16)) = 226743809
   CCdeg(S_+(18)) = 1089767949616
   CCdeg(S_+(20)) = 40339700037836482
   CCdeg(S_+(22)) = 12916392928243032507254
   CCdeg(S_+(24)) = 39666034704240106859748418525
CLAIM 4: PASS  CC equations for n=4 solved by elimination: [13, 13, 13] distinct solutions
CLAIM 5: PASS  n=4..12: c_{n,0} = ... = c_{n,5} and c_{n,6} is smaller
NEGATIVE CONTROLS (wrong weight, two wrong truncations, swapped (a,b), shifted count): all rejected
ALL CLAIMS PASS
0 issue(s) name PC-90886
0 issue(s) name PC-9007725
2 comment(s) on #7725
out:
total 92
drwxrwxr-x 5 user user  4096 Dec 25 22:37 .
drwxrwxr-x 7 user user  4096 Dec 25 22:23 ..
-rw-rw-r-- 1 user user  3180 Dec 25 22:36 README.md
drwxrwxr-x 2 user user  4096 Dec 25 22:38 __pycache__
-rw-rw-r-- 1 user user  4419 Dec 25 22:26 bidegrees.json
-rw-rw-r-- 1 user user  1973 Dec 25 22:40 check_output.txt
-rw-rw-r-- 1 user user  2479 Dec 25 22:36 log.md
-rw-rw-r-- 1 user user 18056 Dec 25 22:36 proof.md
-rw-rw-r-- 1 user user  4648 Dec 25 22:36 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 22:36 runs
-rw-rw-r-- 1 user user  1959 Dec 25 22:36 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 22:26 src
-rw-rw-r-- 1 user user 17546 Dec 25 22:38 verify.py

out/runs:
total 8
drwxrwxr-x 2 user user 4096 Dec 25 22:36 .
drwxrwxr-x 5 user user 4096 Dec 25 22:37 ..

out/src:
total 8
drwxrwxr-x 2 user user 4096 Dec 25 22:26 .
drwxrwxr-x 5 user user 4096 Dec 25 22:37 ..
Fri Dec 25 22:41:12 UTC 2026
````

### TOOL CALL Bash  2026-12-25T22:41:21

````
command:
cd /WORK/PC-9007725; rm -r out/__pycache__; rmdir out/src; cp runs/s6_8.log out/runs/point_count_n6_k8.log
sed -i 's/(Python 3 and numpy, a few minutes on one core)/(Python 3 and numpy, about 2 minutes on one core)/; s|^The output is in$|The output is in|' out/README.md
python3 - <<'EOF'
p='out/proof.md'; s=open(p).read()
a="give all $c_{n,k}$ for $n=3,4,5$ and $c_{6,k}$ for $k\\ge9$."
assert a in s; s=s.replace(a,a+" A separate run\nof the same function gives $c_{6,8}=164$ (`runs/point_count_n6_k8.log`).")
open(p,'w').write(s)
EOF
cat >> out/log.md <<'EOF'
- 2026-12-25T22:38Z The elimination change of 22:33Z made one case slower. It was corrected (rows are kept fully reduced). The case n = 6, k = 9 went from 262 to 26 seconds with the same count.
- 2026-12-25T22:41Z Final run of the checker: all claims pass in 127 seconds, exit code 0. A separate run counts c_{6,8} = 164. The public issue search still shows 0 issues under both numbers.
EOF
cat > notes.md <<'EOF'
# Notes
Route A of the plan worked. Full proof in out/proof.md, checker out/verify.py. No open step.
Grassmannian side theorem dropped: public in github.com/CXY-one/cc-truncation-geometry (docs/SPIN_ADAPTED.md, formula (4)).
Problem accepted as PC-90886 during the session. Release must use that number and search issues under it.
EOF
python3 runs/mkres.py "$(python3 -c 'import platform,numpy;print("Python "+platform.python_version()+", numpy "+numpy.__version__)')"
python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],d['software'],len(d['sources']),len(d['title']))"; grep -n ';' out/*.md out/summary.json | head; ls out out/runs
````

### TOOL RESULT  2026-12-25T22:41:21

````
[setup value] full solution Python 3.12.9, numpy 2.3.4 11 78
out:
README.md
bidegrees.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
verify.py

out/runs:
point_count_n6_k8.log
````

## ASSISTANT  2026-12-25T22:41:22

Done.

## USER  2026-12-25T22:41:23

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T22:42:23

````
command:
cd /WORK/PC-9007725; date -u; ls -la out out/runs; tail -3 out/log.md | cut -c1-200; tail -2 out/check_output.txt; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],d['title'])"; ls wait.json job.done 2>&1 | head -2; T=/TOOLS/list_issues.py; python3 -I $T PC-90886; python3 -I $T PC-9007725; python3 -I $T --comments 7725 | tail -3 | cut -c1-300
````

### TOOL RESULT  2026-12-25T22:42:24

````
Fri Dec 25 22:42:23 UTC 2026
out:
total 84
drwxrwxr-x 3 user user  4096 Dec 25 22:41 .
drwxrwxr-x 7 user user  4096 Dec 25 22:41 ..
-rw-rw-r-- 1 user user  3182 Dec 25 22:41 README.md
-rw-rw-r-- 1 user user  4419 Dec 25 22:26 bidegrees.json
-rw-rw-r-- 1 user user  1973 Dec 25 22:40 check_output.txt
-rw-rw-r-- 1 user user  2866 Dec 25 22:41 log.md
-rw-rw-r-- 1 user user 18144 Dec 25 22:41 proof.md
-rw-rw-r-- 1 user user  4648 Dec 25 22:41 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 22:41 runs
-rw-rw-r-- 1 user user  1959 Dec 25 22:36 sources.md
-rw-rw-r-- 1 user user 17546 Dec 25 22:38 verify.py

out/runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 25 22:41 .
drwxrwxr-x 3 user user 4096 Dec 25 22:41 ..
-rw-rw-r-- 1 user user   40 Dec 25 22:41 point_count_n6_k8.log
- 2026-12-25T22:35Z Proof written in full. A run of the first version of the checker (8 minutes) also counted c_{6,8} = 164, as predicted. This case is not in the final program because it is slow.
- 2026-12-25T22:38Z The elimination change of 22:33Z made one case slower. It was corrected (rows are kept fully reduced). The case n = 6, k = 9 went from 262 to 26 seconds with the same count.
- 2026-12-25T22:41Z Final run of the checker: all claims pass in 127 seconds, exit code 0. A separate run counts c_{6,8} = 164. The public issue search still shows 0 issues under both numbers.
NEGATIVE CONTROLS (wrong weight, two wrong truncations, swapped (a,b), shifted count): all rejected
ALL CLAIMS PASS
[setup value] full solution Pfaffian formula for all bidegrees c_{n,k} and for CCdeg(S_+(2n)), for every n
ls: cannot access 'wait.json': No such file or directory
ls: cannot access 'job.done': No such file or directory
0 issue(s) name PC-90886
0 issue(s) name PC-9007725
  Thank you for proposing this problem. It has been accepted as PC-90886 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #7725
````

## ASSISTANT  2026-12-25T22:42:28

All deliverables are there. One required item is missing: `out/src/`. I'll add a small standalone program that computes the formula, then reread the parts of the proof that are weakest.

### TOOL CALL Bash  2026-12-25T22:42:35

````
command:
cd /WORK/PC-9007725; mkdir -p out/src; cat > out/src/ccdeg_spinor.py <<'EOF'
"""Bidegrees c_{n,k} of the sub-Pfaffian graph and CCdeg(S_+(2n)) from Theorem 2 of proof.md.
Usage: python3 -I ccdeg_spinor.py N   prints n, CCdeg and the list c_{n,0..m} for n = 2..N (exact rationals, standard library only)."""
import sys
from fractions import Fraction as Q
from math import factorial as f, comb
def pfaffian(A):
    A = [r[:] for r in A]; n = len(A); res = Q(1)
    for s in range(0, n, 2):
        p = next((j for j in range(s + 1, n) if A[s][j] != 0), None)
        if p is None: return Q(0)
        if p != s + 1:
            A[p], A[s+1] = A[s+1], A[p]
            for r in A: r[p], r[s+1] = r[s+1], r[p]
            res = -res
        v = A[s][s+1]; res *= v
        for i in range(s + 2, n):
            for j in range(s + 2, n): A[i][j] -= (A[s][i]*A[s+1][j] - A[s][j]*A[s+1][i]) / v
    return res
def bidegrees(n):
    r, e, m = n//2, n % 2, comb(n, 2); C = Q(1)
    for k in range(1, n): C /= f(k)
    E = lambda N, a: sum(Q(a)**i / f(i) for i in range(N + 1))
    vals = [C*pfaffian([[Q(0) if j == k else (k-j)*f(j+k-1+2*e)*E(j+k+2*e, a) for k in range(2*r)] for j in range(2*r)])
            for a in range(m + 1)]
    d = vals[:]                                  # Newton interpolation through a = 0..m
    for i in range(1, m + 1):
        for j in range(m, i - 1, -1): d[j] = (d[j] - d[j-1]) / i
    p = [Q(0)]
    for i in range(m, -1, -1):
        q = [Q(0)] + p
        for j, x in enumerate(p): q[j] -= i*x
        q[0] += d[i]; p = q
    return [p[m-k]*f(m-k) for k in range(m + 1)]
if __name__ == "__main__":
    for n in range(2, int(sys.argv[1]) + 1):
        c = bidegrees(n); print(n, sum(c), [str(x) for x in c])
EOF
cd out/src && timeout 60 python3 -I ccdeg_spinor.py 8 | cut -c1-120; cd ..; rm -rf src/__pycache__
grep -n "continuous\|Continu" proof.md | cut -c1-400
````

### TOOL RESULT  2026-12-25T22:42:35

````
2 2 ['1', '1']
3 4 ['1', '1', '1', '1']
4 13 ['2', '2', '2', '2', '2', '2', '1']
5 98 ['12', '12', '12', '12', '12', '12', '11', '8', '4', '2', '1']
6 2572 ['286', '286', '286', '286', '286', '286', '272', '230', '164', '96', '48', '24', '12', '6', '3', '1']
7 318118 ['33592', '33592', '33592', '33592', '33592', '33592', '32318', '28496', '22256', '15132', '8952', '4728', '236
8 226743809 ['23178480', '23178480', '23178480', '23178480', '23178480', '23178480', '22418784', '20139696', '16356720',
107:$(a,b)$. Both sides are continuous on $a,b\ge0$ (for the integral, the indicator function of $K(a,b)$ depends continuously on $(a,b)$ outside a null set
````

## ASSISTANT  2026-12-25T22:42:41

The proof has one loose step. The continuity argument in Lemma 2.3 is vague. I'll replace it with a monotonicity argument that is exact.

### TOOL CALL Bash  2026-12-25T22:42:42

````
command:
cd /WORK/PC-9007725/out; sed -n '105,109p' proof.md | cut -c1-600
````

### TOOL RESULT  2026-12-25T22:42:42

````
$\dim V_{ua,ub}=\sum\dim S_{L(l)}$ over the integer points $l$ of $K(ua,ub)=u\,K(a,b)$. $K(a,b)$ is convex and bounded, since $x_i\le a+b$. So 2.2 makes
$\dim V_{ua,ub}/u^m$ a Riemann sum with limit the right side. Both sides are homogeneous of degree $m$ in $(a,b)$, so equality holds for positive rational
$(a,b)$. Both sides are continuous on $a,b\ge0$ (for the integral, the indicator function of $K(a,b)$ depends continuously on $(a,b)$ outside a null set
when $b>0$. The value at $b=0$ is the limit $b\to0$, because $K(a,0)=\bigcap_{b>0}K(a,b)$). $\square$
````

### TOOL CALL Bash  2026-12-25T22:42:53

````
command:
cd /WORK/PC-9007725/out; python3 - <<'EOF'
p='proof.md'; s=open(p).read()
a=s[s.index("$(a,b)$. Both sides are continuous on"):s.index("$K(a,0)=\\bigcap_{b>0}K(a,b)$). $\\square$")+len("$K(a,0)=\\bigcap_{b>0}K(a,b)$). $\\square$")]
b="""$(a,b)$. Let $I(a,b)$ be the right side. $D\\ge0$ and $K(a,b)\\subseteq K(a',b')$ for $a\\le a'$, $b\\le b'$, so $I$ is nondecreasing in each
variable. For real $a,b>0$ choose positive rationals $a_1<a<a_2$, $b_1<b<b_2$. Then $Q(a_1,b_1)=I(a_1,b_1)\\le I(a,b)\\le I(a_2,b_2)=Q(a_2,b_2)$. $Q$ is a
polynomial, so letting $a_1,a_2\\to a$ and $b_1,b_2\\to b$ gives $I(a,b)=Q(a,b)$. This holds for all real $a,b>0$, which is all that 2.4 uses. $\\square$"""
s=s.replace(a,b)
a2="Fubini for nonnegative\nfunctions"
assert a2 in s
s=s.replace("$$F_n(a)=C_n\\int_{x_1\\ge\\dots\\ge x_r\\ge0}D(x)\\prod_{i=1}^rw_a(x_i)\\,dx,\\qquad w_a(x)=e^{-(x-a)_+}.\\tag{1}$$",
"$$F_n(a)=C_n\\int_{x_1\\ge\\dots\\ge x_r\\ge0}D(x)\\prod_{i=1}^rw_a(x_i)\\,dx,\\qquad w_a(x)=e^{-(x-a)_+}.\\tag{1}$$\nThis holds for $a>0$ (the set $b=0$ has measure zero). Both sides of (1) are continuous in $a\\ge0$, since $F_n$ is a polynomial and the right side equals the Pfaffian of Section 3, whose entries are polynomials in $a$. So (1) also holds at $a=0$.",1)
open(p,'w').write(s)
EOF
grep -n "nondecreasing\|measure zero" proof.md | cut -c1-120; grep -c ';' proof.md
python3 - <<'EOF'
p='README.md'; s=open(p).read()
s=s.replace("`python3 -I verify.py --claim N` runs one part.","`python3 -I verify.py --claim N` runs one part. `src/ccdeg_spinor.py N` prints all c_{n,k} and CCdeg for n = 2 to N, using only the standard library.")
open(p,'w').write(s)
EOF
grep -n "ccdeg_spinor" README.md | cut -c1-80
echo "- $(date -u +%Y-%m-%dT%H:%M:%SZ) Session resumed. Added src/ccdeg_spinor.py, a standalone evaluator of the formula (it reproduces 2, 4, 13, 98, 2572, 318118, 226743809). Lemma 2.3 now uses a monotonicity argument instead of continuity, and the case a = 0 of (1) is covered separately. The public issue search still shows 0 issues." >> log.md
````

### TOOL RESULT  2026-12-25T22:42:53

````
107:$(a,b)$. Let $I(a,b)$ be the right side. $D\ge0$ and $K(a,b)\subseteq K(a',b')$ for $a\le a'$, $b\le b'$, so $I$ is 
114:This holds for $a>0$ (the set $b=0$ has measure zero). Both sides of (1) are continuous in $a\ge0$, since $F_n$ is a
0
34:`check_output.txt`. `python3 -I verify.py --claim N` runs one part. `src/ccde
````

## ASSISTANT  2026-12-25T22:42:57

The proof fixes are in. Last step is one fresh search for prior work before closing.

### TOOL CALL WebSearch  2026-12-25T22:42:58

````
query:
"CC degree" spinor variety all n formula sub-Pfaffians graph bidegrees proof

mode:
standard
````

### TOOL RESULT  2026-12-25T22:43:03

````
Web search results for query: ""CC degree" spinor variety all n formula sub-Pfaffians graph bidegrees proof"

Links: [{"title":"On spinor varieties and their secants","url":"https://arxiv.org/pdf/0904.0565"},{"title":"sigma09 078","url":"https://www.imath.kiev.ua/~sigma/2009/078/sigma09-078.pdf"},{"title":"Varieties of sums of powers","url":"https://arxiv.org/pdf/math/9801110"},{"title":"Pfaffian Circuits","url":"https://arxiv.org/pdf/1101.0129"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1903.01228"},{"title":"P versus NP and geometry","url":"https://arxiv.org/pdf/0910.2443"},{"title":"Blow-ups of โ„™nโˆ’3superscriptโ„™๐‘›3\\mathbb{P}^{n-3} at n๐‘›nย points and spinor varieties","url":"https://ar5iv.arxiv.org/html/0906.5096"},{"title":"Frobenius--Tschirnhausen ampleness","url":"https://arxiv.org/pdf/2608.11304"},{"title":"Positive Geometry of Yang-Mills Correlators","url":"https://arxiv.org/pdf/2608.27594"},{"title":"Discriminants of Theta-Representations","url":"https://arxiv.org/pdf/2204.02020"}]

The search didn't turn up a source that matches the specific query. None of the results mention a "CC degree," a general-n degree formula, or graph bidegrees. They do cover related background on spinor varieties and sub-Pfaffians.

- **Relations between sub-Pfaffians:** One paper notes that the spinor variety's equations give polynomial relations among sub-Pfaffians, and that the ideal is generated by quadrics, which follows from Kostant's theorem, since the ideal of the spinor variety is generated in degree two. The quadratic relations can be completely explicited using the full set of quadratic equations obtained by Chevalley.
- **Parametrization:** Another source says an open subset of the spinor variety can be parametrized by Pfaffians, specifically by the complete set of sub-Pfaffians of a generic skew-symmetric matrix.
- **Degree data:** One result gives a concrete degree for one case: the spinor variety S_ev in P^15 has degree 12. This is a single low-dimensional case, not a general formula.
- **Sub-Pfaffian definition:** A P-versus-NP geometry paper defines the spinor variety as the Zariski closure of the set of vectors of sub-Pfaffians of a skew-symmetric matrix with variables as entries.

For the "CC degree" and graph-bidegree formula, try searching for "Chow form" or "CC degree" together with "spinor variety" or "Pfaffian," or look for the paper on degrees of spinor varieties in the Cayley-Chow or Chern-class literature.


````

### TOOL CALL Bash  2026-12-25T22:43:08

````
command:
cd /WORK/PC-9007725; echo "- $(date -u +%Y-%m-%dT%H:%M:%SZ) Final web search for prior work on the exact claim: nothing new. One result gives degree 12 for the spinor variety in P^15, which agrees with c_{5,0} = 12." >> out/log.md; echo "Resumed session: added out/src, tightened Lemma 2.3, final search clean. Finished." >> notes.md; ls out out/src; grep -c ';' out/log.md out/README.md
````

### TOOL RESULT  2026-12-25T22:43:08

````
out:
README.md
bidegrees.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/src:
ccdeg_spinor.py
out/log.md:0
out/README.md:0
````

## ASSISTANT  2026-12-25T22:43:11

Done.

## USER  2026-12-25T22:53:46

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T22:53:49

````
command:
cd /WORK/PC-9007725; date -u; wc -l notes_review.md; cat notes_review.md | head -120
````

### TOOL RESULT  2026-12-25T22:53:49

````
Fri Dec 25 22:53:49 UTC 2026
139 notes_review.md
[setup line removed]
Closest earlier result: github.com/CXY-one/cc-truncation-geometry, docs/SPIN_ADAPTED.md, Section 5, formula (4) (public by 15 December 2026): the factorial determinant with the same truncated exponentials for the bidegrees of the all-minors graph of Gr(k,m), by the same route. Nothing public on the spinor case beyond the four numerical values of arXiv:2505.17276, Table 2.
[setup line removed]

# Review report on the submission for PC-9007725

## 1. Does it settle the whole question?

The question, part by part.

- "Determine an explicit closed-form formula (as an elementary, binomial, sum-over-tableaux/partitions, or generating-function expression in n,
  computable in polynomial time in n". Settled by Theorem 2 and Theorem 4. F_n(a) = C_n Pf[(k-j)(j+k-1+2e)! E_{j+k+2e}(a)] is the exponential
  generating function of the c_{n,k}, and CCdeg(S_+(2n)) = integral of e^(-a) F_n(a). Section 3.4 gives the polynomial time bound
  (a Pfaffian of size at most n at m+1 points, then interpolation).
- "or prove exact formulas for every multidegree coefficient c_{n,k} summing to it)". Settled as well: c_{n,k} = (m-k)! [a^(m-k)] F_n(a)
  (Theorem 2), with the finite sum of Corollary 3.
- "for CCdeg(S_+(2n)) for all integers n >= 4". Settled for all n >= 2. The range is not narrowed.
- "and prove it rigorously". A complete proof is given. I found no gap (Section 3 below).
- Both definitions of the problem are covered. Definition 1 (number of solutions (lambda, T) for generic complex H, with multiplicity) is
  linked to definition 2 (sum of the bidegrees) by Theorem 4, which also shows that all solutions are simple.
- No word was narrowed. Same map, same projective spaces, same normalisation (c_{n,0} = deg S_+(2n), c_{n,m} = 1). The problem writes the class
  of the graph with the wrong degree. The submission says so and uses c_{n,k} = integral of h1^k h2^(m-k), which the stated normalisations fix.

One remark on wording. A reader who wants a product formula or a single binomial sum does not get one. The answer is a Pfaffian of size
2 floor(n/2) with explicit polynomial entries. The question lists this kind of answer, and the submission says in its last line that a product
formula is not addressed. "Full solution" is the right claim type.

## 2. What I checked, with my own numbers

All code is mine, in `ref/`, written from the stated formulas. Logs are in `runs/`.

- Formula (ref/mycheck.py). Pfaffian by cofactor expansion in sympy with polynomial entries, no elimination and no interpolation. n = 2 to 10
  give the sums 2, 4, 13, 98, 2572, 318118, 226743809, 1089767949616, 40339700037836482. The values for n = 4 to 7 are the published ones.
  For every n: all c_{n,k} are positive integers, c_{n,0} = m! prod (k-1)!/(2k-1)!, c_{n,m} = 1, and the table `bidegrees.json` agrees.
  c_5 = 12 (six times), 11, 8, 4, 2, 1. c_6 = 286 (six times), 272, 230, 164, 96, 48, 24, 12, 6, 3, 1.
- Theorem 1 (ref/mycheck2.py, part C). I expanded all products of a sub-Pfaffians and b functions from {1, t_ij} as explicit polynomials and took
  the rank of the coefficient matrix modulo 1000003 and modulo 998244353. This is a different method from the checker (which evaluates at random
  points). Nine cases, all equal to the predicted sum of Weyl dimensions: n=4: (a,b) = (2,1) 111, (2,2) 287, (3,2) 665, (2,3) 644.
  n=5: (2,1) 637, (1,2) 511, (2,2) 2422. n=6: (1,1) 341, (2,1) 3613. Five of these are not in the checker. By hand: n=4, V_{1,1} = 28 + 6 = 34
  and V_{1,2} = 84 + 21 = 105.
- Sections 2 and 3 without the Pfaffian (ref/mycheck.py, part B). I summed the Weyl dimensions over the lattice points of K(a,b), fitted the exact
  polynomial of degree m in (a,b) on random poin
[... 7521 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T22:53:52

````
command:
cd /WORK/PC-9007725; sed -n '120,139p' notes_review.md
````

### TOOL RESULT  2026-12-25T22:53:52

````
given says PC-9007725, "pending proposal", "Not yet accepted", and the comment thread in the input has only the automatic reply. I could not
   confirm the acceptance or the number. The release stage must confirm it, or use the placeholder number.
2. Date of the closest earlier result. The text says the repository was "created 15 December 2026". I could confirm only "last updated
   Dec 15, 2026" and a literature search date of 2026-12-15 inside it. Write "public by 15 December 2026".
3. References. Section 2.1 (bigraded Hilbert polynomial and its top form), the rules of Pieri and Littlewood-Richardson, and the two "standard
   facts" in 5.1 have no source. Add textbook references, or one line of proof each.
4. Checker text. Say in README.md that the table line is a consistency test, that CLAIM 5 and the first CLAIM 2 line evaluate the formula, and
   that c_{6,8} = 164 comes from a separate run.
5. Wording of the answer. State in README.md that the closed form is a Pfaffian of size 2 floor(n/2), that Corollary 3 has (2r-1)!! terms and is
   explicit but not the polynomial time route, and that no product formula is claimed.
6. arXiv:2505.17276 writes the source of the map as P^(C(n,2)-1). The submission follows the problem statement ([1:T] in P^m) and proves
   Theorem 4 directly for this setting. One sentence on this difference would help a reader who compares with Theorem 28.

## 7. Limits of this review

- The searches are finite. "Nothing found" is not a proof of absence. Feigin's programme names the orthogonal cases as future work
  (arXiv:2403.10074), so a competing paper can appear.
- The values for n >= 8 rest on the proof. No independent count exists for them. The agreement with 318118 at n = 7 is a strong test of a
  formula without free parameters.
- I did not open the thesis cited in the sources and did not check the Physics Commons site for the acceptance.
````

## ASSISTANT  2026-12-25T22:54:55

The report lists six minor problems and nothing fatal. Before editing, I'll get sources for the references it asks for and recheck the acceptance status.

### TOOL CALL Bash  2026-12-25T22:54:58

````
command:
cd /WORK/PC-9007725; T=/TOOLS/list_issues.py; python3 -I $T --comments 7725 | grep -n "accepted\|Z$" | cut -c1-200; python3 -I $T PC-90886; python3 -I $T PC-9007725
P=/TOOLS/read_paper.py; python3 -I $P 0904.0565 2>&1 | head -30 | cut -c1-200; python3 -I $P 0904.0565 --grep "pure spinor\|Pfaffian\|closed orbit" 2>&1 | head -20 | cut -c1-300
````

### TOOL RESULT  2026-12-25T22:55:01

````
1:Schuture, 2026-12-25T14:38:10Z
2:  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and no
4:Schuture, 2026-12-25T20:56:51Z
5:  Thank you for proposing this problem. It has been accepted as PC-90886 and will be listed in Physics Commons with proposer credit. 
0 issue(s) name PC-90886
0 issue(s) name PC-9007725
cache file: /PAPERS/0904.0565.txt (2029 lines)
# On spinor varieties and their secants

arXiv:0904.0565 (fetched 2026-12-25)

## Abstract

We study the secant variety of the spinor variety, focusing on its equations of degree three and four. We show that in type $D_n$, cubic equations exist if and only if $n\ge 9$. In general the ideal h

Full text source: arxiv html

section headings:
   11: # On Spinor Varieties and Their Secants
   20: ###### Abstract
   28: ###### keywords
   31: ###### AMS
   38: ## 1 Introduction
   88: ## 2 Spinor varieties and Pfaffians
  113: ### 2.1 Clifford algebras and spin representations
  167: ### 2.2 Pure spinors
  203: ###### Proposition 2.1 .
  209: ###### Proof 2.2 .
  251: ### 2.3 Pfaffians
  280: ### 2.4 Equations
  328: ###### Proposition 2.3 .
  338: ### 2.5 Pfaffian identities
  351: ###### Lemma 2.4 .
  360: ###### Proof 2.5 .
  398: ###### Theorem 2.6 .
  414: ###### Remark 2.7 .
````

## ASSISTANT  2026-12-25T22:55:05

I'll prove the two spinor facts in the text itself. For Pieri, Littlewood-Richardson and the bigraded Hilbert polynomial I need open sources.

### TOOL CALL WebSearch  2026-12-25T22:55:06

````
query:
lecture notes pdf Pieri rule tensor product exterior power vertical strip Littlewood-Richardson coefficient nonzero implies containment Schur functor GL_n

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T22:55:07

````
query:
arXiv multidegree bigraded Hilbert polynomial leading coefficients equal intersection numbers h1^i h2^j graph rational map mixed multiplicities projective degrees

mode:
standard
````

### TOOL RESULT  2026-12-25T22:55:12

````
Web search results for query: "lecture notes pdf Pieri rule tensor product exterior power vertical strip Littlewood-Richardson coefficient nonzero implies containment Schur functor GL_n"

Links: [{"title":"dept.math.lsa.umich.edu","url":"https://dept.math.lsa.umich.edu/~speyer/665_2012/Sept24.pdf"},{"title":"pillowmath.github.io","url":"https://pillowmath.github.io/Math 249/Lec20.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2512.18668v1"},{"title":"An Introduction to Algebraic Combinatorics","url":"https://arxiv.org/pdf/2506.00738"},{"title":"www.combinatorics.org","url":"https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i4p43/pdf"},{"title":"sites.math.washington.edu","url":"https://sites.math.washington.edu/~billey/classes/561.fall.2021/past.articles/Assaf.McNamara.2011.pdf"},{"title":"The pre-Pieri rules","url":"https://arxiv.org/pdf/2110.03108"},{"title":"Irreducible projective representations of the alternating group which remain irreducible in characteristic 2","url":"https://arxiv.org/pdf/2003.07713"},{"title":"The odd Littlewood-Richardson rule","url":"https://arxiv.org/pdf/1111.3932"},{"title":"A Generalized RSK for Enumerating Linear Series on $n$-pointed Curves","url":"https://arxiv.org/pdf/2201.00416"}]

The search turned up several sources on the Pieri rule for vertical strips, but none that directly covers the GL_n exterior-power statement you asked about.

- **Speyer's notes (Sept. 24, UMich):** These derive the dual Pieri rule for the elementary symmetric function e_k times s_λ, which is a sum over ν/λ vertical strips. [1-2]
- **Raban's Math 249 notes (Lecture 20):** These show the Pieri rules as special cases of the Littlewood–Richardson rule, where the coefficient for e_k is counted by vertical strips. [2-11, 2-12]
- **Lecture notes on algebraic combinatorics (arXiv 2506.00738):** These define a vertical n-strip and give worked examples of e_2 times a Schur function, with N-partition constraints. [4-3, 4-8]
- **Assaf–McNamara (UW course article):** This states the dual Pieri rule as s_λ · e_n, summed over partitions λ⁺ with λ⁺/λ a vertical strip of size n. [6-14, 6-15]
- **Representation-theory sources:** An arXiv paper (2512.18668) discusses Pieri rules for GL_n and classical groups, relating them to exterior powers. [3-6, 3-7] A paper in the Electronic Journal of Combinatorics covers the Pieri and dual Pieri rules for Sp_2n. [5-2, 5-3]

On your containment question: the search didn't return a source that states "LR coefficient nonzero implies containment" for GL_n directly. The closest is a definition stating that the Littlewood–Richardson coefficient is zero unless the smaller shape sits inside the larger one. [8-5] For a single-column partition, the coefficient is 1 exactly when the added shape is a vertical strip, which is the containment you want. [10-18] The GL_n statement follows from the symmetric-function version via the map sending s_λ to the Schur functor S_λ when λ has at most N rows, and 0 otherwise. [5-12]

I'd suggest searching for "Fulton Young tableaux" or "Fulton Harris representation theory Pieri" to find a source that states the GL_n version directly.


````

### TOOL RESULT  2026-12-25T22:55:13

````
Web search results for query: "arXiv multidegree bigraded Hilbert polynomial leading coefficients equal intersection numbers h1^i h2^j graph rational map mixed multiplicities projective degrees"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0211181v1"},{"title":"Hilbert polynomials","url":"https://ar5iv.labs.arxiv.org/html/math/0211181"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2001.00547v2"},{"title":"Mixed multiplicities and projective degrees of rational maps","url":"https://arxiv.org/pdf/2001.00547"},{"title":"arxiv.org","url":"https://arxiv.org/html/2311.15105v2"},{"title":"Mathematics > Commutative Algebra","url":"https://arxiv.org/abs/2001.00547v1"},{"title":"Hilbert polynomials of non-standard bigraded algebras","url":"https://arxiv.org/pdf/math/0211181"},{"title":"Hilbert functions of multigraded algebras, mixed multiplicities of ideals and their applications","url":"https://arxiv.org/pdf/0802.2329"},{"title":"Milnor numbers of projective hypersurfaces and the chromatic polynomial of graphs","url":"https://arxiv.org/pdf/1008.4749"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10282051"}]

The search turned up several arXiv papers in this area, but none states your exact formulation (leading coefficients equal intersection numbers h1^i h2^j on the graph), so treat that identification as something to verify in the papers themselves.

- **Cid-Ruiz, "Mixed multiplicities and projective degrees of rational maps" (arXiv:2001.00547):** This is the closest match. It develops mixed multiplicities for multigraded modules using Hilbert series, motivated by Miller and Sturmfels' multidegree, and applies them to projective degrees of rational maps. Contrary to the single-graded case, in a multigraded setting the approaches with Hilbert polynomials or Hilbert series may yield different results. The abstract says the framework determines the projective degrees of a rational map via a computation of the multiplicity of the saturated special fiber ring.
- **Graph-class formula (arXiv:1008.4749, Milnor numbers and chromatic polynomials):** This paper gives the relation you're asking about. It states that the standard relation between Hilbert polynomials and intersection theory gives the class of the graph of the rational map as a sum of mixed multiplicities times products of projective spaces, and the mixed multiplicities of m and J are the projective degrees of the rational map. This is the link between the Hilbert polynomial coefficients and intersection numbers on the graph.
- **Bigraded Hilbert polynomials (Trung/Verma-style, arXiv:math/0211181, "Hilbert polynomials of non-standard bigraded algebras"):** This paper covers the existence and coefficients of bigraded Hilbert polynomials. It notes that a mixed multiplicity can be a negative number for non-standard bigraded algebras, but that if R is a standard bigraded algebra, all mixed multiplicities are non-negative.

For a precise statement tying the leading coefficients to h1^i h2^j on the graph, the Cid-Ruiz paper and the 1008.4749 paper are the most useful starting points.


````

### TOOL CALL Bash  2026-12-25T22:55:17

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2001.00547 --grep "Hilbert polynomial" 2>&1 | head -25 | cut -c1-350; python3 -I $P 1008.4749 --grep "Hilbert polynomial\|mixed multiplicit" 2>&1 | head -12 | cut -c1-400
````

### TOOL RESULT  2026-12-25T22:55:20

````
28: mixed multiplicities, projective degrees, rational maps, Hilbert polynomials, Hilbert series, Rees algebra, saturated special fiber ring.
   42: This polynomial $P_{\mathbb{M}}({\mathbf{X}})$ is referred to as the Hilbert polynomial of $\mathbb{M}$, and its total degree is equal to the dimension $d_{++}=\dim\left(\text{Supp}_{++}(\mathbb{M})\right)$ of the relevant support $\text{Supp}_{++}(\mathbb{M})$ of $\mathbb{M}$.
   57: Contrary to the single-graded case, in a multigraded setting the approaches with Hilbert polynomials or Hilbert series may yield different results.
   58: This comes from the fact that the Hilbert polynomial can only read irreducible components which are relevant in the multigraded geometric sense.
   63: In our first main result we provide a different notion of mixed multiplicities (defined in terms of Hilbert series) and we relate it to the above notion of mixed multiplicities (defined in terms of Hilbert polynomials).
  103: One advantage of our approach with Hilbert series is that we can read certain mixed multiplicities which cannot be read using the Hilbert polynomial approach.
  107: We also provide a different proof for the existence of the Hilbert polynomial in a multigraded setting (see Theorem 3.4 ).
  182: In Section 3 , we relate this notion with the usual mixed multiplicities in terms of Hilbert polynomials.
  362: We made this choice so that we can relate $e_{\mathbf{n}}(\mathbb{M})$ with the usual definition in terms of Hilbert polynomials for ${\mathbf{n}}\geq\mathbf{0}$ (see Theorem 3.4 below).
  365: Then, the Hilbert polynomial and the Hilbert series of $S$ are given by
  514: ## 3. Relation with mixed multiplicities via Hilbert polynomials
  516: In this section we relate the mixed multiplicities introduced in Definition 2.4 with the usual mixed multiplicities defined in terms of Hilbert polynomials.
  520: The following theorem shows that in a multigraded setting we can define a multigraded Hilbert polynomial, which provides the usual approach for defining mixed multiplicities.
  557: For any ${\mathbf{n}}=(n_{1},\ldots,n_{r})\in\mathbb{N}^{r}$ with $\lvert{\mathbf{n}}\rvert\geq d_{++}$, the mixed multiplicity of $\mathbb{M}$ of type ${\mathbf{n}}$ defined in terms of Hilbert polynomials is given by
  598: The following theorem shows that the mixed multiplicities in terms of Hilbert polynomials can be expressed as the ones in terms of Hilbert series after modding out the torsion with respect to ${\mathfrak{N}}$.
 1006: The bigraded Hilbert polynomial of $\mathcal{R}(I)$ is given by
````

### TOOL CALL Bash  2026-12-25T22:55:23

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2001.00547 --lines 30-56 | cut -c1-500; python3 -I $P 2001.00547 --grep "Theorem 4\|Theorem 1\.\|degree of the graph\|projective degree" | head -15 | cut -c1-300
````

### TOOL RESULT  2026-12-25T22:55:23

````
30: ###### 2010 Mathematics Subject Classification
   31: Primary 13H15, 14E05; Secondary 13A30, 13D02.
   32: 
   33: ## 1. Introduction
   34: 
   35: Let $\mathfrak{B}$ be a standard multigraded algebra $\mathfrak{B}=\bigoplus_{\nu\in\mathbb{N}^{r}}{\left[\mathfrak{B}\right]}_{\nu}$ over an Artinian local ring $A={\left[\mathfrak{B}\right]}_{(0,\ldots,0)}$.
   36: Let $\mathbb{M}$ be a finitely generated $\mathbb{Z}^{r}$-graded $\mathfrak{B}$-module.
   37: It is known that the Hilbert function
   38: 
   39: $\nu\in\mathbb{Z}^{r}\;\,\mapsto\;\,\text{length}_{A}\big({\left[\mathbb{M}\right]}_{\nu}\big)\in\mathbb{N}$
   40: 
   41: of $\mathbb{M}$ coincides with a polynomial $P_{\mathbb{M}}({\mathbf{X}})=P_{\mathbb{M}}(X_{1},\ldots,X_{r})$ for $\nu\gg(0,\ldots,0)\in\mathbb{N}^{r}$ (see [ 15 , Theorem 4.1] ).
   42: This polynomial $P_{\mathbb{M}}({\mathbf{X}})$ is referred to as the Hilbert polynomial of $\mathbb{M}$, and its total degree is equal to the dimension $d_{++}=\dim\left(\text{Supp}_{++}(\mathbb{M})\right)$ of the relevant support $\text{Supp}_{++}(\mathbb{M})$ of $\mathbb{M}$.
   43: Let ${\mathfrak{N}}\subset\mathfrak{B}$ be the multigraded irrelevant ideal ${\mathfrak{N}}=\bigoplus_{\nu_{1}>0,\ldots,\nu_{r}>0}{\left[\mathfrak{B}\right]}_{\nu}$.
   44: Then, the relevant support $\text{Supp}_{++}(\mathbb{M})$ is given by $\mathbb{N}^{r}$ $\text{Supp}_{++}(\mathbb{M})=\{{\mathfrak{p}}\in\text{Supp}(\mathbb{M})\mid{\mathfrak{p}}\text{ is $ $-graded and }{\mathfrak{p}}\not\supseteq{\mathfrak{N}}\}$.
   45: If we write
   46: 
   47: $P_{\mathbb{M}}({\mathbf{X}})=\sum_{n_{1},\ldots,n_{r}\geq 0}e(n_{1},\ldots,n_{r})\binom{X_{1}+n_{1}}{n_{1}}\cdots\binom{X_{r}+n_{r}}{n_{r}},$
   48: 
   49: then $0\leq e(n_{1},\ldots,n_{r})\in\mathbb{Z}$ for all $n_{1}+\ldots+n_{r}=d_{++}$.
   50: For ${\mathbf{n}}\in\mathbb{N}^{r}$ with $\lvert{\mathbf{n}}\rvert=n_{1}+\cdots+n_{r}=d_{++}$, the non-negative integer $e(n_{1},\ldots,n_{r})$ is called the mixed multiplicity of $\mathbb{M}$ of type $\mathbf{n}=(n_{1},\ldots,n_{r})$ and it is denoted as $e(\mathbf{n};\mathbb{M})=e(n_{1},\ldots,n_{r};\mathbb{M})$.
   51: 
   52: The concept of mixed multiplicities provides the right generalization of multiplicities (or degrees) to a multigraded setting, and its study goes back to seminal work by van der Waerden [ 28 ] .
   53: These invariants have been further studied and developed by Bhattacharya [ 1 ] , by Katz, Mandal and Verma [ 20 ] , by Herrmann, Hyry, Ribbe and Tang [ 15 ] , and by Trung [ 27 ] .
   54: For more details, see the survey paper [ 25 ] and the references therein.
   55: 
   56: Motivated by the notion of multidegree defined by Miller and Sturmfels in [ 24 , §8.5] , in this paper, we develop the theory of mixed multiplicities for multigraded modules by using Hilbert series .
````

### TOOL CALL Bash  2026-12-25T22:55:28

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2001.00547 --grep "intersect\|MultiProj\|Chow\|general linear\|correspond to the degree" | head -20 | cut -c1-400
````

### TOOL RESULT  2026-12-25T22:55:28

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-25T22:55:32

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2001.00547 --grep "projective degrees" | head -12 | cut -c1-400; python3 -I $P 1008.4749 2>&1 | head -5; python3 -I $P 1008.4749 --grep "Hilbert pol\|mixed mult" | head -10 | cut -c1-500
````

### TOOL RESULT  2026-12-25T22:55:32

````
1: # Mixed multiplicities and projective degrees of rational maps
    7: We consider the notion of mixed multiplicities for multigraded modules by using Hilbert series, and this is later applied to study the projective degrees of rational maps. We use a general framework to determine the projective degrees of a rational map via a computation of the multiplicity of the sa
   11: # Mixed multiplicities and projective degrees of rational maps
   23: We consider the notion of mixed multiplicities for multigraded modules by using Hilbert series, and this is later applied to study the projective degrees of rational maps.
   24: We use a general framework to determine the projective degrees of a rational map via a computation of the multiplicity of the saturated special fiber ring.
   25: As specific applications, we provide explicit formulas for all the projective degrees of rational maps determined by perfect ideals of height two or by Gorenstein ideals of height three.
   28: mixed multiplicities, projective degrees, rational maps, Hilbert polynomials, Hilbert series, Rees algebra, saturated special fiber ring.
  111: In particular, our main focus will be on the projective degrees of rational maps.
  112: The projective degrees of rational maps are fundamental and classical invariants in Algebraic Geometry.
  114: Recently, the projective degrees of rational maps have also been considered in the area of Algebraic Statistics in [ 23 , §5] .
  116: Next, we describe our results regarding projective degrees.
  125: The projective degrees of $\mathcal{F}$ are defined as the multidegrees of the graph of $\mathcal{F}$ (see Definition 5.2 ), and they are denoted as $d_{i}(\mathcal{F})$ for $0\leq i\leq d$.
cache file: /PAPERS/1008.4749.txt (1252 lines)
# Milnor numbers of projective hypersurfaces and the chromatic polynomial of graphs

arXiv:1008.4749 (fetched 2026-12-25)
````

### TOOL CALL Bash  2026-12-25T22:55:35

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2001.00547 --grep "Definition 5.2\|Remark 5\|Proposition 5\|Theorem 5\|Lemma 5" | head; python3 -I $P 1008.4749 --grep "Hilbert\|multiplicit" | head -10 | cut -c1-600
````

### TOOL RESULT  2026-12-25T22:55:35

````
(Bash completed with no output)
````

## ASSISTANT  2026-12-25T22:55:39

The paper search tool does not accept alternation patterns. I'll search one word at a time.

### TOOL CALL Bash  2026-12-25T22:55:40

````
command:
P=/TOOLS/read_paper.py; for w in "Definition 5.2" "graph of" ; do python3 -I $P 2001.00547 --grep "$w" | head -8 | cut -c1-500; done; python3 -I $P 1008.4749 --grep "Hilbert" | head -8 | cut -c1-600
````

### TOOL RESULT  2026-12-25T22:55:40

````
125: The projective degrees of $\mathcal{F}$ are defined as the multidegrees of the graph of $\mathcal{F}$ (see Definition 5.2 ), and they are denoted as $d_{i}(\mathcal{F})$ for $0\leq i\leq d$.
  919: ###### Definition 5.2 .
  125: The projective degrees of $\mathcal{F}$ are defined as the multidegrees of the graph of $\mathcal{F}$ (see Definition 5.2 ), and they are denoted as $d_{i}(\mathcal{F})$ for $0\leq i\leq d$.
  908: These numbers are defined as the multidegrees of the graph of a rational map.
  917: Let $Y\subseteq{\mathbb{P}}_{\mathbb{k}}^{n}$ and $\Gamma\subseteq{\mathbb{P}}$ be the closed subschemes given as the closures of the image and the graph of $\mathcal{F}$, respectively.
  130: Then $R$ has a Hilbert polynomial, meaning that there is a polynomial $\text{HP}_{R}$ such that
  147: Note that a bihomogeneous polynomial $f$ in the variables $\{x_{i},y_{j}\}_{0\leq i\leq n,0\leq j\leq m}$ vanishes on $\Gamma_{J}$ iff it has zero image in $R$, that is, $R$ is the bihomogeneous coordinate ring of $\Gamma_{J}$. It follows from the standard relation between Hilbert polynomials and in
  162: where the sum is over the sequences $\mathbf{i}=(i_{0},i_{1},\ldots,i_{s})$ of nonnegative integers whose sum is $n$. Trung and Verma show in [ 47 , Corollary 1.6] that positive mixed multiplicities can be expressed as Hilbert-Samuel multiplicities. Let $S$ be a local ring with infinite residue fiel
````

### TOOL CALL Bash  2026-12-25T22:55:44

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 1008.4749 --lines 125-152 | cut -c1-900; python3 -I $P 2001.00547 --lines 905-935 | cut -c1-500
````

### TOOL RESULT  2026-12-25T22:55:44

````
125: 
  126: Let $S$ be a local or standard graded algebra, $\mathfrak{m}$ be the maximal or the irrelevant ideal, and $J$ be an ideal of $S$. We define the standard bigraded algebra $R$ by
  127: 
  128: $R=R(\mathfrak{m}|J)=\bigoplus_{(u,v)\in\mathbb{N}^{2}}\mathfrak{m}^{u}J^{v}/\mathfrak{m}^{u+1}J^{v},\qquad\text{where}\quad\mathfrak{m}^{0}=J^{0}=S.$
  129: 
  130: Then $R$ has a Hilbert polynomial, meaning that there is a polynomial $\text{HP}_{R}$ such that
  131: 
  132: $u$ $v$ $\text{HP}_{R}(u,v)=\dim_{S/\mathfrak{m}}\mathfrak{m}^{u}J^{v}/\mathfrak{m}^{u+1}J^{v}\quad\text{for large $ $ and large $ $}.$
  133: 
  134: We write
  135: 
  136: $\text{HP}_{R}(u,v)=\sum_{i=0}^{n}\frac{e_{i}}{(n-i)!i!}u^{n-i}v^{i}+\text{(lower degree terms)},$
  137: 
  138: where $n$ is the degree of $\text{HP}_{R}$. Then $e_{i}=e_{i}(\mathfrak{m}|J)$ are nonnegative integers, called the mixed multiplicities of $\mathfrak{m}$ and $J$. If $J$ is an ideal of positive height, then $n=\dim S-1$ [ 47 , Theorem 1.2] .
  139: 
  140: ###### Remark 4 .
  141: 
  142: Let $S$ be the homogeneous coordinate ring of a projective variety $X\subseteq\mathbb{P}^{n}$ over a field $\mathbb{K}$, $J\subset S$ be an ideal generated by nonzero homogeneous elements of the same degree $h_{0},h_{1},\ldots,h_{m}$, and $\varphi_{J}$ be the rational map
  143: 
  144: $\varphi_{J}:X\dashrightarrow\mathbb{P}^{m}$
  145: 
  146: defined by the ratio $(h_{0}:h_{1}:\cdots:h_{m})$. By the graph of $\varphi_{J}$ we mean the closure $\Gamma_{J}$ in $\mathbb{P}^{n}\times\mathbb{P}^{m}$ of the graph of $\varphi_{J}|_{U}$, where $U$ is an open subset of $X$ where $\varphi_{J}$ is defined.
  147: Note that a bihomogeneous polynomial $f$ in the variables $\{x_{i},y_{j}\}_{0\leq i\leq n,0\leq j\leq m}$ vanishes on $\Gamma_{J}$ iff it has zero image in $R$, that is, $R$ is the bihomogeneous coordinate ring of $\Gamma_{J}$. It follows from the standard relation between Hilbert polynomials and intersection theory that
  148: 
  149: $\big[\Gamma_{J}\big]=\sum_{i}e_{i}\big[\mathbb{P}^{k-i}\times\mathbb{P}^{i}\big]\in A_{k}(\mathbb{P}^{n}\times\mathbb{P}^{m}),$
  150: 
  151: where $k$ is the dimension of $X$.
  152: In other words, the mixed multiplicities of $\mathfrak{m}$ and $J$ are the projective degrees of the rational map $\varphi_{J}$ [ 12 , Example 19.4] . In particular, $e_{k}$ is the degree of $\varphi_{J}$ times the degree of the image of $\varphi_{J}$.
  905: ## 5. Projective degrees of rational maps
  906: 
  907: During this section, we concentrate on the projective degrees of a rational map.
  908: These numbers are defined as the multidegrees of the graph of a rational map.
  909: As applications, we provide explicit formulas for the projective degrees of rational maps determined by perfect ideals of height two or by Gorenstein ideals of height three.
  910: The following setup will be used throughout this section.
  911: 
  912: ###### Setup 5.1 .
  913: 
  914: Let $\mathbb{k}$ be a field, $R$ be the polynomial ring $R=\mathbb{k}[x_{0},\ldots,x_{d}]$ and ${\mathfrak{m}}\subset R$ be the graded irrelevant ideal ${\mathfrak{m}}=\left(x_{0},\ldots,x_{d}\right)$.
  915: Let $n\geq d$ and $\mathcal{F}:{\mathbb{P}}_{\mathbb{k}}^{d}=\text{Proj}(R)\dashrightarrow{\mathbb{P}}_{\mathbb{k}}^{n}$ be a rational map defined by $n+1$ homogeneous elements $\mathbf{f}=\{f_{0},\ldots,f_{n}\}\subset R$ of the same degree $\delta>0$.
  916: Let $I\subset R$ be the homogeneous ideal $I=\left(f_{0},\ldots,f_{n}\right)$ and ${\mathbb{P}}$ be the biprojective space ${\mathbb{P}}={\mathbb{P}}_{\mathbb{k}}^{d}\times_{\mathbb{k}}{\mathbb{P}}_{\mathbb{k}}^{n}$.
  917: Let $Y\subseteq{\mathbb{P}}_{\mathbb{k}}^{n}$ and $\Gamma\subseteq{\mathbb{P}}$ be the closed subschemes given as the closures of the image and the graph of $\mathcal{F}$, respectively.
  918: 
  919: ###### Definition 5.2 .
  920: 
  921: For $0\leq i\leq d$, the $i$-th projective degree of $\mathcal{F}:{\mathbb{P}}_{\mathbb{k}}
[... 988 more characters cut ...]
````

## ASSISTANT  2026-12-25T22:55:58

Huh, arXiv:1008.4749, Section 2 (Remark 4 and the text before it) states exactly the Hilbert polynomial fact used in 2.1. Next, a source for Pieri and Littlewood-Richardson.

### TOOL CALL Bash  2026-12-25T22:56:00

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2506.00738 2>&1 | head -4; for w in "Pieri" "Littlewood" "vertical strip" "GL"; do echo "== $w"; python3 -I $P 2506.00738 --grep "$w" | head -6 | cut -c1-250; done
````

### TOOL RESULT  2026-12-25T22:56:06

````
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
== Pieri
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
== Littlewood
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
== vertical strip
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
== GL
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  
[... 772 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T22:57:07

````
command:
cd out; grep -n -i "pieri\|littlewood\|standard fact\|created\|P^{C(n,2)\|P\^m\|\[1:T\]" proof.md README.md sources.md | cut -c1-300
````

### TOOL RESULT  2026-12-25T22:57:07

````
proof.md:9:$G=G_n\subset\mathbb P^m\times\mathbb P^s$ is the closure of the graph $\Gamma=\{([1:T],[\psi(T)])\}$. It is irreducible of dimension $m$.
proof.md:24:**Theorem 1 (graph ring).** Let $V_{a,b}$ be the part of the coordinate ring of $G$ of degree $b$ in the coordinates of $\mathbb P^m$ and degree $a$ in
proof.md:83:**1.5 No other summand occurs.** $W_a$ is a quotient of a direct sum of tensor products of $a$ exterior powers. By Pieri's rule, multiplying by an
proof.md:86:$S_{L(\mu)}\otimes S_N$ for some $S_N\subseteq P_j$. By the Littlewood-Richardson rule $L(\mu)\subseteq L(l)$, so $\mu_i\le l_i$. Comparing polynomial degrees
proof.md:142:$\mathbb C^{m+1}$ on $\mathbb P^m$ by the tautological line bundle $\mathcal O(-h_1)$, and let $B=\mathcal Q\otimes\mathcal O(h_2)$ on $G$, of rank $m$.
proof.md:172:*Proof.* We use two standard facts. First, $S_+(2n)\cap\{y_\varnothing\ne0\}$ is the image of $T\mapsto[\psi(T)]$. This image is closed in the chart, because it is the
proof.md:185:$S_+(2n)\setminus Z\to\mathbb P^m$ inverse to $\pi_2$ on $\Gamma$. So $\pi_2$ is an isomorphism over $S_+(2n)\setminus Z$, and there the line bundles of $h_1$ and $h_2$
proof.md:206:- The analogue of Theorem 2 for the map to all minors of a matrix. The repository github.com/CXY-one/cc-truncation-geometry (created 15 December 2026,
proof.md:212:- Lemma 1.3, the rules of Pieri and Littlewood-Richardson, and de Bruijn's formula are classical.
README.md:40:- Closest earlier result: the repository github.com/CXY-one/cc-truncation-geometry (created 15 December 2026) gives the analogous determinant for
sources.md:4:- https://github.com/CXY-one/cc-truncation-geometry : README.md, docs/SPIN_ADAPTED.md (Sections 4 to 6), and word searches in LITERATURE.md, docs/ASYMPTOTICS.md and docs/CCSD_48.md. Created 2026-12-15. Formula (4) is the determinant for all minors, by the same route. The word search for
````

### TOOL CALL Bash  2026-12-25T22:57:10

````
command:
cd /WORK/PC-9007725/out; sed -n 60,100p proof.md | cut -c1-400; echo ====; sed -n 160,215p proof.md | cut -c1-400
````

### TOOL RESULT  2026-12-25T22:57:10

````
isomorphism onto the span of the $\psi_I$ with $|I|=2i$. For $i=1$ this gives $\langle t_{ij}\rangle\cong\Lambda^2\mathbb C^n$. So $W_a$, $P_{\le b}$
and $V_{a,b}$ are $GL_n$-stable, and all modules that occur are direct sums of polynomial irreducible modules.

**1.3 Lemma.** $\mathbb C[\mathrm{Skew}_n]=\bigoplus_lS_{L(l)}$ over all partitions $l$ with at most $r$ parts, each once. The summand $S_{L(l)}$ consists of
polynomials of degree $\sum l_i$. Its highest weight vector is $f_l=\prod_{i=1}^rp_i^{l_i-l_{i+1}}$, where $p_i=\mathrm{Pf}(T_{[2i]})$ and $l_{r+1}=0$.

*Proof.* Let $U$ be the group of upper unitriangular matrices. By 1.2, $p_i$ is the image of $e_1\wedge\dots\wedge e_{2i}$. So it is $U$-invariant of weight
$\varepsilon_1+\dots+\varepsilon_{2i}$. Hence $f_l$ is a highest weight vector of weight $L(l)$. Its degree is $\sum_ii(l_i-l_{i+1})=\sum_il_i$.
Conversely let $f\ne0$ be a highest weight vector of weight $\mu$. Let $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ and let $D(x)$ be the block diagonal
matrix with blocks $x_1J,\dots,x_rJ$, and a last block $(0)$ if $n$ is odd. If all $p_i(T)\ne0$, block elimination with the leading $2\times2$ blocks
(adding multiples of columns to later columns, and the same for rows) gives $g\in U$ with $g^TTg=D(x)$, where $x_i=p_i(T)/p_{i-1}(T)\neq0$ and $p_0=1$. For
odd $n$ the last Schur complement is a skew $1\times1$ matrix, so it is $0$. So $f$ is determined by $\varphi(x)=f(D(x))$ on $(\mathbb C^*)^r$. For the
diagonal matrix $z$ we have $z^TD(x)z=D(z_1z_2x_1,z_3z_4x_2,\dots)$, so $\varphi(z_1z_2x_1,z_3z_4x_2,\dots)=z^\mu\varphi(x)$. Therefore $\varphi$ is a
nonzero constant times a monomial $x_1^{l_1}\cdots x_r^{l_r}$, and $\mu=L(l)$. $\varphi$ is a polynomial, so $l_i\ge0$, and $\mu$ is dominant, so
$l_1\ge\dots\ge l_r$. Since $\varphi(x)$ and $f_l(D(x))=\prod x_i^{l_i}$ are proportional, $f$ is a multiple of $f_l$. $\square$

By the lemma, a $GL_n$-stable subspace of $\mathbb C[\mathrm{Skew}_n]$ is the sum of the $S_{L(l)}$ that it contains, and it contains $S_{L(l)}$ if and only if
it contains $f_l$.

**1.4 All listed summands occur.** Let $\sum_i(l_i-a)_+\le b$. Put $h_j=\#\{i:l_i\ge j\}$ for $1\le j\le l_1$. Exactly $l_i-l_{i+1}$ of the $h_j$ equal $i$,
so $f_l=\prod_{j=1}^{l_1}p_{h_j}$. The product over $j\le\min(a,l_1)$, filled up with factors $1$, lies in $W_a$. The product over $j>a$ is a polynomial
of degree $\sum_{j>a}h_j=\sum_i(l_i-a)_+\le b$. So $f_l\in W_aP_{\le b}=V_{a,b}$.

**1.5 No other summand occurs.** $W_a$ is a quotient of a direct sum of tensor products of $a$ exterior powers. By Pieri's rule, multiplying by an
exterior power adds a vertical strip, that is, at most one box in each row. So every $S_M\subseteq W_a$ has $M_1\le a$. By Lemma 1.3, $M=L(\mu)$ with
$\mu_1\le a$. Let $P_j$ be the space of forms of degree $j\le b$. A summand $S_{L(l)}$ of $S_{L(\mu)}\cdot P_j$ is a quotient of
$S_{L(\mu)}\otimes S_N$ for some $S_N\subseteq P_j$. By the Littlewood-Richardson rule $L(\mu)\subseteq L(l)$, so $\mu_i\le l_i$. Comparing polynomial degrees
gives $\sum l_i-\sum\mu_i=j$. Since $\mu_i\le\min(a,l_i)$,
$$\sum_i(l_i-a)_+\le\sum_i(l_i-\mu_i)=j\le b .\qquad\square$$

## 2. From dimensions to an integral

**2.1 Hilbert polynomial.** For large $a,b$, $\dim V_{a,b}=\chi(G,\mathcal O(b,a))$. This is a polynomial in $a,b$ whose part of degree $m$ is
$$\frac1{m!}\int_G(bh_1+ah_2)^m=\sum_{k=0}^mc_{n,k}\frac{b^ka^{m-k}}{k!\,(m-k)!}=:Q(a,b).$$

**2.2 Weyl dimensions.** With $L=L(l)$, $\dim S_L=\prod_{i<j}\frac{L_i-L_j+j-i}{j-i}$, and $\prod_{i<j}(j-i)=\prod_{k=1}^{n-1}k!=1/C_n$. The factor for two
equal entries $(l_i,l_i)$ is $1$. Two different pairs $i<j$ give four factors $l_i-l_j+O(1)$. For odd $n$ the last entry $0$ gives two factors
$l_i+O(1)$ for each $i$. So, for $l=ux$ with $u\to\infty$ and $x$ in a bounded set,
$$\dim S_{L(l)}=u^{m-r}\big(C_nD(x)+O(1/u)\big)\ \text{uniformly},\qquad D(x)=\prod_{i<j}(x_i-x_j)^4\prod_ix_i^{2e},$$
since $\deg D=2r(r-1)+2er=m-r$.

=
[... 4857 more characters cut ...]
````

### TOOL CALL WebFetch  2026-12-25T22:57:24

````
url:
https://en.wikipedia.org/wiki/Schur_polynomial

prompt:
Quote exactly: (1) the definition of Schur polynomials as a ratio of alternants (bialternant formula), (2) the statement that Schur polynomials are characters of irreducible polynomial representations of GL_n, (3) the Pieri rule statement. Give short verbatim quotes.
````

### TOOL RESULT  2026-12-25T22:57:31

````
**1. Bialternant definition:** The article states that "The Schur polynomials are defined as the ratio" of two alternants, and calls this "the bialternant formula" of Jacobi.

**2. Representation theory:** The article says that in representation theory they are "the characters of polynomial irreducible representations of the general linear groups."

**3. Pieri rule:** The article notes that "Pieri's formula is a special case of the Littlewood-Richardson rule." It applies this to express products of a complete homogeneous symmetric function with a Schur polynomial in terms of Schur polynomials.
````

### TOOL CALL Bash  2026-12-25T22:57:49

````
command:
cd /WORK/PC-9007725/out; sed -n 1,22p proof.md | cut -c1-400; sed -n 50,60p proof.md | cut -c1-300
````

### TOOL RESULT  2026-12-25T22:57:49

````
# Bidegrees of the sub-Pfaffian graph and the coupled cluster degree of the spinor variety

## 0. Setting and results

Fix $n\ge 2$. Put $r=\lfloor n/2\rfloor$, $e=n-2r\in\{0,1\}$, $m=\binom n2$ and $s=2^{n-1}-1$. One checks $m=2r(r-1)+2er+r$.
$\mathrm{Skew}_n$ is the space of complex skew-symmetric $n\times n$ matrices $T=(t_{ij})$. For even $I\subseteq[n]$ let
$\psi_I(T)=\mathrm{Pf}(T_I)$, with $\psi_\varnothing=1$ and $\psi_{ij}=t_{ij}$ for $i<j$.

$G=G_n\subset\mathbb P^m\times\mathbb P^s$ is the closure of the graph $\Gamma=\{([1:T],[\psi(T)])\}$. It is irreducible of dimension $m$.
$h_1,h_2$ are the hyperplane classes of the two factors, and

$$c_{n,k}=\int_{G}h_1^k h_2^{m-k},\qquad 0\le k\le m .$$

Remark on the statement of the problem. The problem writes $[G]=\sum_k c_{n,k}h_1^kh_2^{m-k}$. A class of $G$ has degree equal to its codimension $s$,
so this cannot be meant literally. The normalizations given there ($c_{n,0}=\deg S_+(2n)$, $c_{n,m}=1$, $c_{4,\bullet}=2,2,2,2,2,2,1$) fix the
meaning above.

$\mathrm{CCdeg}(S_+(2n))$ is the number of solutions $(\lambda,T)$ of $(H\psi(T))_I=\lambda\psi_I(T)$ for $|I|\in\{0,2\}$, with $H$ a generic
complex matrix of size $2^{n-1}$.

Notation: $E_N(a)=\sum_{i=0}^N a^i/i!$, $(x)_+=\max(x,0)$, and $C_n=\prod_{k=1}^{n-1}1/k!$. For a partition $l=(l_1\ge\dots\ge l_r\ge0)$ let
$L(l)=(l_1,l_1,l_2,l_2,\dots,l_r,l_r)$, followed by one $0$ if $n$ is odd. $S_L$ is the irreducible $GL_n$-module of highest weight $L$.
**1.1 Reduction to functions of $T$.** Let $x_0$ and $y_\varnothing$ be the coordinates that equal $1$ on $\Gamma$. $G$ is irreducible and
$x_0^by_\varnothing^a$ does not vanish on the dense subset $\Gamma$. So dividing by $x_0^by_\varnothing^a$ and restricting to $\Gamma\cong\mathrm{Skew}_n$ is
injective on the $(b,a)$ part of the coordinate ring. The image is
$$V_{a,b}=W_a\cdot P_{\le b},$$
where $W_a$ is the span of all products of $a$ functions $\psi_I$ (the constant $1=\psi_\varnothing$ is allowed), and $P_{\le b}$ is the space of
polynomials of degree $\le b$ in the $t_{ij}$.

**1.2 The group action.** $GL_n$ acts on $\mathbb C[\mathrm{Skew}_n]$ by $(g\cdot f)(T)=f(g^TTg)$. This is a left action. The map
$v_1\wedge\dots\wedge v_{2i}\mapsto\mathrm{Pf}(v_p^TTv_q)_{p,q}$ is well defined and linear on $\Lambda^{2i}\mathbb C^n$, because it is the evaluation of
$\omega_T^{\wedge i}/i!$ for the 2-form $\omega_T(v,w)=v^TTw$. It is equivariant and not zero, and $\Lambda^{2i}\mathbb C^n$ is irreducible, so it is an
isomorphism onto the span of the $\psi_I$ with $|I|=2i$. For $i=1$ this gives $\langle t_{ij}\rangle\cong\Lambda^2\mathbb C^n$. So $W_a$, $P_{\le b}$
````

### TOOL CALL Bash  2026-12-25T22:57:53

````
command:
cd /WORK/PC-9007725/out; grep -n "S_+(2n)" proof.md | head -5 | cut -c1-250; grep -n "spinor" proof.md | head -5 | cut -c1-250
````

### TOOL RESULT  2026-12-25T22:57:54

````
15:so this cannot be meant literally. The normalizations given there ($c_{n,0}=\deg S_+(2n)$, $c_{n,m}=1$, $c_{4,\bullet}=2,2,2,2,2,2,1$) fix the
18:$\mathrm{CCdeg}(S_+(2n))$ is the number of solutions $(\lambda,T)$ of $(H\psi(T))_I=\lambda\psi_I(T)$ for $|I|\in\{0,2\}$, with $H$ a generic
38:$$\mathrm{CCdeg}(S_+(2n))=\sum_{k=0}^mc_{n,k}=\int_0^\infty e^{-a}F_n(a)\,da .$$
41:**Theorem 5 (plateau).** For $n\ge4$, $c_{n,0}=c_{n,1}=\dots=c_{n,5}=\deg S_+(2n)$.
168:Let $n\ge4$ and $Z=\{y\in S_+(2n):y_\varnothing=0,\ y_{ij}=0\text{ for all }i<j\}$.
1:# Bidegrees of the sub-Pfaffian graph and the coupled cluster degree of the spinor variety
176:isotropic subspace (pure spinors) to such vectors, and an even product preserves parity. $S_+(2n)$ is the variety of even pure spinors.
208:  volume, Laplace transform, Andreief's identity. This is the closest earlier result. It treats minors of a general matrix and does not mention Pfaffians or spinor varieties.
````

## ASSISTANT  2026-12-25T22:58:30

Sources are in hand. Now I edit proof.md: §1.5 gets a self-contained character argument, and §5.1 gets full proofs of the two facts.

### TOOL CALL Bash  2026-12-25T22:58:39

````
command:
cd /WORK/PC-9007725/out; cat > ../runs/edit3.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
a=s.index("**1.5 No other summand occurs.**"); b=s.index("Comparing polynomial degrees")
new=r"""**1.5 No other summand occurs.** We use the bialternant form of characters. For $\alpha\in\mathbb Z_{\ge0}^n$ let
$a_\alpha=\sum_{\sigma\in S_n}\mathrm{sgn}(\sigma)\,x_{\sigma(1)}^{\alpha_1}\cdots x_{\sigma(n)}^{\alpha_n}$ and $\delta=(n-1,\dots,1,0)$. The character of
$S_\lambda$ is the Schur polynomial $s_\lambda=a_{\lambda+\delta}/a_\delta$, and a polynomial module is determined up to isomorphism by its character
(the Weyl character formula for $GL_n$, see the article on Schur polynomials in sources.md). All modules here are completely reducible.

(i) *Bound on $W_a$.* $W_a$ is the image of a direct sum of tensor products $\Lambda^{k_1}\mathbb C^n\otimes\dots\otimes\Lambda^{k_a}\mathbb C^n$ under
multiplication (by 1.2). Every weight of $\Lambda^k\mathbb C^n$ is a vector with entries in $\{0,1\}$. So every weight of such a tensor product, and of its
quotient $W_a$, has all entries at most $a$. The highest weight $M$ of a summand $S_M\subseteq W_a$ is a weight of $W_a$, so $M_1\le a$. By Lemma 1.3,
$M=L(\mu)$ with $\mu_1\le a$.

(ii) *Containment.* If $S_\lambda$ is a summand of $S_\mu\otimes(\mathbb C^n)^{\otimes j}$, then $\mu_i\le\lambda_i$ for all $i$. For $j=1$: since
$x_1+\dots+x_n=x_{\sigma(1)}+\dots+x_{\sigma(n)}$ for every $\sigma$, we get $(x_1+\dots+x_n)a_{\mu+\delta}=\sum_ia_{\mu+\delta+\varepsilon_i}$. If $\mu+\varepsilon_i$
is not a partition, then $\mu_{i-1}=\mu_i$, the exponent vector $\mu+\delta+\varepsilon_i$ has two equal entries, and $a_{\mu+\delta+\varepsilon_i}=0$. So
the character of $S_\mu\otimes\mathbb C^n$ is $\sum s_{\mu+\varepsilon_i}$ over the $i$ with $\mu+\varepsilon_i$ a partition, and every summand contains $\mu$.
Induction on $j$ gives the claim.

(iii) Let $P_j$ be the space of forms of degree $j\le b$. It is isomorphic to $\mathrm{Sym}^j(\Lambda^2\mathbb C^n)$, a summand of
$(\mathbb C^n)^{\otimes 2j}$. A summand $S_{L(l)}$ of $S_{L(\mu)}\cdot P_j$ is a quotient, hence a summand, of $S_{L(\mu)}\otimes P_j$, and so of
$S_{L(\mu)}\otimes(\mathbb C^n)^{\otimes2j}$. By (ii), $L(\mu)\subseteq L(l)$, so $\mu_i\le l_i$. """
s=s[:a]+new+s[b:]
open(p,'w').write(s)
EOF
python3 -I ../runs/edit3.py proof.md && grep -n "Comparing polynomial degrees" proof.md | cut -c1-200
````

### TOOL RESULT  2026-12-25T22:58:40

````
101:$S_{L(\mu)}\otimes(\mathbb C^n)^{\otimes2j}$. By (ii), $L(\mu)\subseteq L(l)$, so $\mu_i\le l_i$. Comparing polynomial degrees
````

### TOOL CALL Bash  2026-12-25T22:59:07

````
command:
cd /WORK/PC-9007725/out; cat > ../runs/edit4.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
old="It is irreducible of dimension $m$.\n"
assert s.count(old)==1
s=s.replace(old,"It is irreducible of dimension $m$.\nThe spinor variety $S_+(2n)\\subset\\mathbb P^s$ is the closure of the image of $T\\mapsto[\\psi(T)]$, that is, the image of $G$ under the second projection.\n")
a=s.index("*Proof.* We use two standard facts."); b=s.index("Let $z\\in Z$ and choose $J$")
new=r"""*Proof.* We first prove three facts.

(a) *The chart.* $S_+(2n)\cap\{y_\varnothing\ne0\}$ is the image of $T\mapsto[\psi(T)]$. In the affine chart $y_\varnothing=1$ the image is the graph of the
polynomial map $(y_{ij})\mapsto(\mathrm{Pf}(T_I))_{|I|\ge4}$ with $T=(y_{ij})$. A graph of a polynomial map is closed, so it equals its closure in the chart.

(b) *Reflections.* Identify $\mathbb C^{s+1}$ with the even part of $\Lambda\mathbb C^n$, with basis $e_I=e_{i_1}\wedge\dots\wedge e_{i_k}$ for $i_1<\dots<i_k$.
For $\omega_T=\sum_{i<j}t_{ij}e_i\wedge e_j$ the coefficient of $e_I$ in $\exp(\omega_T)=\sum_k\omega_T^{\wedge k}/k!$ is $\mathrm{Pf}(T_I)$ (this is the
expansion of the Pfaffian used in 1.2). So $\psi(T)=\exp(\omega_T)$. On $\Lambda\mathbb C^n$ let $v\wedge$ (for $v\in\mathbb C^n$) and $\iota_\alpha$ (for
$\alpha\in(\mathbb C^n)^*$) act as usual, and let $W=\mathbb C^n\oplus(\mathbb C^n)^*$ act by $v+\alpha\mapsto v\wedge+\iota_\alpha$. Then
$xy+yx=2B(x,y)$ for $x,y\in W$, with $B(v+\alpha,w+\beta)=\frac12(\alpha(w)+\beta(v))$. Call $\phi\ne0$ *pure* if it is killed by an $n$-dimensional
subspace $L\subseteq W$ with $B|_L=0$.
- $\exp(\omega_T)$ is pure. Since $\iota_\alpha$ is a derivation and $\omega_T$ is even, $\iota_\alpha\exp(\omega_T)=(\iota_\alpha\omega_T)\wedge\exp(\omega_T)$. So
  $L_T=\{\iota_\alpha-(\iota_\alpha\omega_T)\wedge\}$ kills it. It has dimension $n$, and
  $2B(x_\alpha,x_\beta)=-\beta(\iota_\alpha\omega_T)-\alpha(\iota_\beta\omega_T)=-\omega_T(\alpha,\beta)-\omega_T(\beta,\alpha)=0$.
- A pure even $\phi$ with $\phi_\varnothing\ne0$ equals $\phi_\varnothing\exp(\omega_S)$ for a skew $S$. If $v\wedge\in L$ with $v\ne0$, then
  $v\wedge\phi$ has the degree-one part $\phi_\varnothing v\ne0$, a contradiction. So $L\cap\mathbb C^n=0$, the projection $L\to(\mathbb C^n)^*$ is
  bijective, and $L=\{\iota_\alpha+A(\alpha)\wedge\}$ for a linear $A$. $B|_L=0$ means $\alpha(A\beta)+\beta(A\alpha)=0$, so $A(\alpha)=-\iota_\alpha\omega_S$ for a
  2-form $\omega_S$. Put $\chi=\exp(-\omega_S)\wedge\phi$. Then
  $\iota_\alpha\chi=-(\iota_\alpha\omega_S)\wedge\chi+\exp(-\omega_S)\wedge(\iota_\alpha\omega_S)\wedge\phi=0$ for all $\alpha$, so $\chi\in\Lambda^0$, and
  $\chi=\phi_\varnothing$.
- Let $u_i=e_i\wedge+\iota_{e_i^*}\in W$. Then $u_i^2=B(u_i,u_i)=1$ and $u_ixu_i=(2B(u_i,x)-xu_i)u_i=2B(u_i,x)u_i-x$. So $x\mapsto u_ixu_i$ maps $W$ to
  $W$ and preserves $B$. If $L$ kills $\phi$, then $u_iLu_i$ kills $u_i\phi$. So $u_i$ maps pure vectors to pure vectors. Also $u_ie_I=\pm e_{I\triangle\{i\}}$.
  For an even set $J$ let $g_J=\prod_{i\in J}u_i$. It maps even forms to even forms, pure to pure, and $e_I$ to $\pm e_{I\triangle J}$. Since
  $u_iu_j=-u_ju_i$ for $i\ne j$, $g_J^{-1}=\pm g_J$.

(c) *$g_J$ preserves $S_+(2n)$.* $S_+(2n)$ is irreducible, as the closure of the image of an irreducible variety. The set $U$ of points
$[\exp(\omega_T)]$ with $\mathrm{Pf}(T_J)\ne0$ is dense in $S_+(2n)$. For $y\in U$ the vector $g_Jy$ is even, pure, and has coordinate
$\pm\mathrm{Pf}(T_J)\ne0$ at $\varnothing$. By (b) it is a point $[\exp(\omega_S)]$ of the image. So $g_J(U)\subseteq S_+(2n)$, and since $g_J$ is a linear
automorphism of $\mathbb P^s$, $g_J(S_+(2n))\subseteq\overline{g_J(U)}\subseteq S_+(2n)$.

(d) *Rank of skew matrices.* The rank of a skew matrix $S$ is the largest size of a nonsingular principal submatrix. Let $\rho$ be the rank and $R$ a
set of $\rho$ independent rows. By skewness the columns with index in $R$ span the column space, so $S=S_{\cdot,R}Y$ for a $\rho\times N$ matrix $Y$. Then
$S_{R,\cdot}=S_{R,R}Y$ has rank $\rho$, so $S_{R,R}$ is nonsingular. No submatrix has rank above $\rho$. Since $\det=\mathrm{Pf}^2$, a principal submatrix is
nonsingular exactly when its Pfaffian is nonzero.

(e) *Dimension.* Skew $N\times N$ matrices of rank at most $2q$ form a variety of dimension at most $2q(N-2q)+q(2q-1)=q(2N-2q-1)$. Indeed each such matrix,
seen as an element of $\Lambda^2\mathbb C^N$, lies in $\Lambda^2U$ for a subspace $U$ of dimension $2q$ that contains its column space. So the set is the
image of the vector bundle with fibre $\Lambda^2U$ over the Grassmannian of such $U$, which has dimension $2q(N-2q)+\binom{2q}2$.

"""
s=s[:a]+new+s[b:]
old2="Then $z'$ has $z'_\\varnothing\\ne0$, so $z'=[\\psi(S)]$ for a skew matrix $S$."
assert s.count(old2)==1, s.count(old2)
s=s.replace(old2,"By (c), $z'=g_Jz\\in S_+(2n)$, and $z'_\\varnothing=\\pm z_J\\ne0$. By (a), $z'=[\\psi(S)]$ for a skew matrix $S$, and $z=g_J^{-1}z'$ has $z_I=\\pm\\mathrm{Pf}(S_{I\\triangle J})$.")
old3="The rank of a skew matrix is the largest size of a nonzero principal\nsub-Pfaffian."
print(s.count(old3))
s=s.replace(old3,"By (d),")
old4="Skew matrices of size $N$ and rank at most $2q$ form a variety of dimension $q(2N-2q-1)$."
print(s.count(old4))
s=s.replace(old4,"By (e), skew matrices of size $N$ and rank at most $2q$ form a variety of dimension at most $q(2N-2q-1)$.")
open(p,'w').write(s)
EOF
python3 -I ../runs/edit4.py proof.md; grep -n "Let \$z\\\\in Z" proof.md; sed -n '/Let \$z\\in Z/,/^\*\*5.2/p' proof.md | cut -c1-300
````

### TOOL RESULT  2026-12-25T22:59:07

````
1
1
227:Let $z\in Z$ and choose $J$ with $z_J\ne0$. By (c), $z'=g_Jz\in S_+(2n)$, and $z'_\varnothing=\pm z_J\ne0$. By (a), $z'=[\psi(S)]$ for a skew matrix $S$, and $z=g_J^{-1}z'$ has $z_I=\pm\mathrm{Pf}(S_{I\triangle J})$. Now $z_\varnothing=0$ gives $\mathrm{Pf}(S_J)=0$,
Let $z\in Z$ and choose $J$ with $z_J\ne0$. By (c), $z'=g_Jz\in S_+(2n)$, and $z'_\varnothing=\pm z_J\ne0$. By (a), $z'=[\psi(S)]$ for a skew matrix $S$, and $z=g_J^{-1}z'$ has $z_I=\pm\mathrm{Pf}(S_{I\triangle J})$. Now $z_\varnothing=0$ gives $\mathrm{Pf}(S_J)=0$,
and $z_{ij}=0$ for $i,j\in J$ gives $\mathrm{Pf}(S_{J\setminus\{i,j\}})=0$. By (d), So $\mathrm{rank}\,S_J\le|J|-4$. In particular $|J|\ge4$. By (e), skew matrices of size $N$ and rank at most $2q$ form a variety of dimension at most $q(2N-2q-1)$. For
$N=|J|=2p$ and $q=p-2$ this is $(p-2)(2p+3)=\binom{2p}2-6$. So the part of $Z$ with $z_J\ne0$ has dimension at most $m-6$. There are finitely many $J$.
$\square$

**5.2 Conclusion.** Let $\pi_2:G\to S_+(2n)$ be the second projection. Outside $Z$ the forms $(y_\varnothing,y_{ij})$ define a morphism
````

### TOOL CALL Bash  2026-12-25T22:59:25

````
command:
cd /WORK/PC-9007725/out; cat > ../runs/edit5.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
reps=[("By (d), So $\\mathrm{rank}\\,S_J\\le|J|-4$.","So no principal submatrix of $S_J$ of size $|J|$ or $|J|-2$ is nonsingular, and by (d) $\\mathrm{rank}\\,S_J\\le|J|-4$."),
("So the part of $Z$ with $z_J\\ne0$ has dimension at most $m-6$.","The part of $Z$ with $z_J\\ne0$ lies in the image under $S\\mapsto g_J^{-1}[\\psi(S)]$ of $\\{S:\\mathrm{rank}\\,S_J\\le|J|-4\\}$, which has dimension at most $(m-\\binom{2p}2)+\\binom{2p}2-6=m-6$."),
("So\n  $L_T=\\{\\iota_\\alpha-(\\iota_\\alpha\\omega_T)\\wedge\\}$ kills it.","So\n  $L_T=\\{x_\\alpha\\}$ with $x_\\alpha=\\iota_\\alpha-(\\iota_\\alpha\\omega_T)\\wedge$ kills it."),
("$2B(x_\\alpha,x_\\beta)=-\\beta(\\iota_\\alpha\\omega_T)-\\alpha(\\iota_\\beta\\omega_T)=-\\omega_T(\\alpha,\\beta)-\\omega_T(\\beta,\\alpha)=0$.","$2B(x_\\alpha,x_\\beta)=-\\beta(\\iota_\\alpha\\omega_T)-\\alpha(\\iota_\\beta\\omega_T)=-\\iota_\\beta\\iota_\\alpha\\omega_T-\\iota_\\alpha\\iota_\\beta\\omega_T=0$."),
]
for o,n in reps:
    assert s.count(o)==1,o
    s=s.replace(o,n)
open(p,'w').write(s)
EOF
python3 -I ../runs/edit5.py proof.md && echo ok
````

### TOOL RESULT  2026-12-25T22:59:25

````
ok
````

### TOOL CALL Bash  2026-12-25T22:59:30

````
command:
cd /WORK/PC-9007725/out; grep -n "2.1 Hilbert\|^## 4\|^## 7\|Theorem 28" proof.md | cut -c1-200; sed -n '/^## 4/,/^\*Proof/p' proof.md | cut -c1-300 | head -12
````

### TOOL RESULT  2026-12-25T22:59:30

````
108:**2.1 Hilbert polynomial.** For large $a,b$, $\dim V_{a,b}=\chi(G,\mathcal O(b,a))$. This is a polynomial in $a,b$ whose part of degree $m$ is
155:## 4. Proof of Theorem 4
179:That $\mathrm{CCdeg}$ is the total degree of the graph is already known (arXiv:2505.17276, Theorem 28). The argument is included to cover
248:## 7. What is known and what is new
251:- $\mathrm{CCdeg}(S_+(2n))$ is the total degree of the graph, and the four numerical values (arXiv:2505.17276, Theorem 28 and Table 2). The question of a formula is
## 4. Proof of Theorem 4

Only the rows of $H$ with $|I|\in\{0,2\}$ enter. They form a generic $(m+1)\times(s+1)$ matrix $H_*$. Let $\mathcal Q$ be the quotient of the trivial bundle
$\mathbb C^{m+1}$ on $\mathbb P^m$ by the tautological line bundle $\mathcal O(-h_1)$, and let $B=\mathcal Q\otimes\mathcal O(h_2)$ on $G$, of rank $m$.
Each matrix $H_*$ gives a section $\sigma_H$ of $B$, with value $H_*y\bmod\xi$ at $([\xi],[y])$. These sections generate $B$, since $y\ne0$ and so $H_*y$
takes every value.

Let $\rho:\tilde G\to G$ be a resolution of singularities that is an isomorphism over the smooth locus. $\Gamma$ is open in $G$ and smooth, being a
graph over $\mathbb C^m$. The sections $\rho^*\sigma_H$ generate $\rho^*B$ on the smooth projective variety $\tilde G$ of dimension $m=\mathrm{rank}\,B$.
By the Bertini type theorem of Friedland and Ottaviani (arXiv:1210.8316, Theorem 4, part 3), for generic $H_*$ the zero set of $\rho^*\sigma_H$ consists
of exactly $\int_{\tilde G}c_m(\rho^*B)$ simple points.
````

### TOOL CALL Bash  2026-12-25T22:59:33

````
command:
cd /WORK/PC-9007725/out; sed -n 108,112p proof.md | cut -c1-400; sed -n 179,181p proof.md
````

### TOOL RESULT  2026-12-25T22:59:33

````
**2.1 Hilbert polynomial.** For large $a,b$, $\dim V_{a,b}=\chi(G,\mathcal O(b,a))$. This is a polynomial in $a,b$ whose part of degree $m$ is
$$\frac1{m!}\int_G(bh_1+ah_2)^m=\sum_{k=0}^mc_{n,k}\frac{b^ka^{m-k}}{k!\,(m-k)!}=:Q(a,b).$$

**2.2 Weyl dimensions.** With $L=L(l)$, $\dim S_L=\prod_{i<j}\frac{L_i-L_j+j-i}{j-i}$, and $\prod_{i<j}(j-i)=\prod_{k=1}^{n-1}k!=1/C_n$. The factor for two
equal entries $(l_i,l_i)$ is $1$. Two different pairs $i<j$ give four factors $l_i-l_j+O(1)$. For odd $n$ the last entry $0$ gives two factors
That $\mathrm{CCdeg}$ is the total degree of the graph is already known (arXiv:2505.17276, Theorem 28). The argument is included to cover
generic complex $H$ directly and to show that all solutions are simple.
````

### TOOL CALL Bash  2026-12-25T22:59:49

````
command:
cd /WORK/PC-9007725/out; cat > ../runs/edit6.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
reps=[(r"""**2.1 Hilbert polynomial.** For large $a,b$, $\dim V_{a,b}=\chi(G,\mathcal O(b,a))$. This is a polynomial in $a,b$ whose part of degree $m$ is""",
r"""**2.1 Hilbert polynomial.** By 1.1, $\dim V_{a,b}$ is the dimension of the part of bidegree $(b,a)$ of the bihomogeneous coordinate ring $R$ of $G$.
For all large $a$ and $b$ this equals the bigraded Hilbert polynomial of $R$. Its part of degree $m=\dim G$ is
$\sum_ie_i\,b^ia^{m-i}/(i!\,(m-i)!)$, where the mixed multiplicities $e_i$ are the coefficients of the class of $G$, that is,
$e_i=\int_Gh_1^ih_2^{m-i}$. For graphs of rational maps this is stated by Huh (arXiv:1008.4749, Section 2, Remark 4), and for general multigraded
rings by Cid-Ruiz (arXiv:2001.00547, Introduction and Definition 5.2). So the part of degree $m$ is"""),
(r"""That $\mathrm{CCdeg}$ is the total degree of the graph is already known (arXiv:2505.17276, Theorem 28). The argument is included to cover
generic complex $H$ directly and to show that all solutions are simple.""",
r"""That $\mathrm{CCdeg}$ is the total degree of the graph is already known (arXiv:2505.17276, Theorem 28). The argument is included to cover
generic complex $H$ directly and to show that all solutions are simple. That paper writes the source of the map as $\mathbb P^{\binom n2-1}$. We
follow the problem statement, with source $\mathbb P^m$ and points $[1:T]$, and the argument above proves Theorem 4 directly in this setting."""),
("(created 15 December 2026,","(public by 15 December 2026, the GitHub API gives created_at 2026-12-15T05:07:20Z,"),
("- Lemma 1.3, the rules of Pieri and Littlewood-Richardson, and de Bruijn's formula are classical.",
 "- Lemma 1.3, the facts on characters in 1.5, the facts on pure spinors in 5.1 (proved there in full), and de Bruijn's formula are classical."),
]
for o,n in reps:
    assert s.count(o)==1,o[:60]
    s=s.replace(o,n)
open(p,'w').write(s)
EOF
python3 -I ../runs/edit6.py proof.md && echo ok
````

### TOOL RESULT  2026-12-25T22:59:50

````
ok
````

## ASSISTANT  2026-12-25T22:59:53

proof.md is updated (§1.5, §2.1, §4, §5.1, §7). Next I'll add c_{6,8} to the checker's default run.

### TOOL CALL Bash  2026-12-25T22:59:54

````
command:
cd /WORK/PC-9007725/out; grep -n "range(9, 16)\|range(9,16)\|k>=9\|k >= 9\|point count" verify.py | cut -c1-200
````

### TOOL RESULT  2026-12-25T22:59:54

````
152:# ---------------------------------------------------------------- claim 4: point counts, no representation theory
303:    for n, ks in ((3, range(4)), (4, range(7)), (5, range(11)), (6, range(9, 16))):
````

### TOOL CALL Bash  2026-12-25T22:59:55

````
command:
cd /WORK/PC-9007725/out; grep -n "9, 16\|9,16\|slice_count(" verify.py | cut -c1-200
````

### TOOL RESULT  2026-12-25T22:59:55

````
191:def slice_count(n, k):
303:    for n, ks in ((3, range(4)), (4, range(7)), (5, range(11)), (6, range(9, 16))):
304:        got = [slice_count(n, k) for k in ks]; want = [int(table[n][k]) for k in ks]; good &= got == want
324:           hilbert_rank(4, 1, 2, 200) == predicted(4, 2, 1), slice_count(4, 4) == c4[4] + 1]
````

### TOOL CALL Bash  2026-12-25T22:59:59

````
command:
cd /WORK/PC-9007725/out; sed -i '303s/(6, range(9, 16))/(6, range(8, 16))/' verify.py; sed -n 298,312p verify.py; rm -rf __pycache__ src/__pycache__; for c in 0 1 2 3 4 5; do (OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py --claim $c > ../runs/vc$c.log 2>&1; echo "exit $?" >> ../runs/vc$c.log) & done; wait; tail -n 3 ../runs/vc*.log

timeout:
900000
````

### TOOL RESULT  2026-12-25T23:02:39

````
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bidegrees.json")
    cert = {str(n): [str(x) for x in c] for n, c in table.items()}
    if "--write" in sys.argv: json.dump(cert, open(path, "w"), indent=0)
    report(2, json.load(open(path)) == cert, "the table bidegrees.json agrees")
    good = True
    for n, ks in ((3, range(4)), (4, range(7)), (5, range(11)), (6, range(8, 16))):
        got = [slice_count(n, k) for k in ks]; want = [int(table[n][k]) for k in ks]; good &= got == want
        print("   n=%d, k=%d..%d: counted %s, formula %s" % (n, ks[0], ks[-1], got, want), flush=True)
    report(2, good, "bidegrees counted as numbers of points of random linear sections")
def claim3():
    good = all(spinor_by_matchings(n) == spinor(n) for n in range(2, 8))
    report(3, good, "n=2..7: the sum over perfect matchings with multinomial coefficients gives the same c_{n,k}")
def claim4():
    tot = {n: int(sum(spinor(n))) for n in range(4, 13)}
    report(4, [tot[n] for n in (4,5,6,7)] == [13, 98, 2572, 318118], "CCdeg = 13, 98, 2572, 318118 for n = 4..7 (published values)")
[1]   Done                    ( OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py --claim $c > ../runs/vc$c.log 2>&1; echo "exit $?" >> ../runs/vc$c.log )
[4]   Done                    ( OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py --claim $c > ../runs/vc$c.log 2>&1; echo "exit $?" >> ../runs/vc$c.log )
[2]   Done                    ( OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py --claim $c > ../runs/vc$c.log 2>&1; echo "exit $?" >> ../runs/vc$c.log )
[5]-  Done                    ( OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py --claim $c > ../runs/vc$c.log 2>&1; echo "exit $?" >> ../runs/vc$c.log )
[6]+  Done                    ( OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py --claim $c > ../runs/vc$c.log 2>&1; echo "exit $?" >> ../runs/vc$c.log )
[3]+  Done                    ( OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py --claim $c > ../runs/vc$c.log 2>&1; echo "exit $?" >> ../runs/vc$c.log )
==> ../runs/vc0.log <==
NEGATIVE CONTROLS (wrong weight, two wrong truncations, swapped (a,b), shifted count): all rejected
time 0 s
exit 0

==> ../runs/vc1.log <==
CLAIM 1: PASS  graph ring dimensions, 14 cases, rank at random points mod 2147483647
time 101 s
exit 0

==> ../runs/vc2.log <==
CLAIM 2: PASS  bidegrees counted as numbers of points of random linear sections
time 160 s
exit 0

==> ../runs/vc3.log <==
CLAIM 3: PASS  n=2..7: the sum over perfect matchings with multinomial coefficients gives the same c_{n,k}
time 0 s
exit 0

==> ../runs/vc4.log <==
CLAIM 4: PASS  CC equations for n=4 solved by elimination: [13, 13, 13] distinct solutions
time 0 s
exit 0

==> ../runs/vc5.log <==
CLAIM 5: PASS  n=4..12: c_{n,0} = ... = c_{n,5} and c_{n,6} is smaller
time 0 s
exit 0
````

## ASSISTANT  2026-12-25T23:02:43

All parts pass separately, and c_{6,8} is now in claim 2. I'll start the full checker run in the background and edit the README meanwhile.

### TOOL CALL Bash  2026-12-25T23:02:44

````
command:
cd /WORK/PC-9007725/out; grep -n "6,8\|k8\|k=9\|9\.\.15" verify.py README.md proof.md log.md sources.md | cut -c1-200; (OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/full_exit.txt) > /dev/null 2>&1 &
echo started
````

### TOOL RESULT  2026-12-25T23:02:44

````
proof.md:250:of the same function gives $c_{6,8}=164$ (`runs/point_count_n6_k8.log`). The CC equations for $n=4$ were
log.md:18:- 2026-12-25T22:35Z Proof written in full. A run of the first version of the checker (8 minutes) also counted c_{6,8} = 164, as predicted. This case is not in the final program because it is
log.md:20:- 2026-12-25T22:41Z Final run of the checker: all claims pass in 127 seconds, exit code 0. A separate run counts c_{6,8} = 164. The public issue search still shows 0 issues under both number
started
````

### TOOL CALL Bash  2026-12-25T23:02:45

````
command:
cd /WORK/PC-9007725/out; cat -n README.md | cut -c1-330
````

### TOOL RESULT  2026-12-25T23:02:45

````
1	# The coupled cluster degree of the spinor variety S_+(2n), for all n (PC-90886)
     2	
     3	This answers the question in proposal issue 7725, accepted as PC-90886. It is a full solution.
     4	
     5	**Result.** Let r = floor(n/2), e = n - 2r, m = n(n-1)/2 and E_N(a) = sum_{i=0}^N a^i/i!. For all n >= 2
     6	
     7	    sum_k c_{n,k} a^(m-k)/(m-k)!  =  F_n(a)  =  (1 / prod_{k=1}^{n-1} k!) * Pf[ (k-j) (j+k-1+2e)! E_{j+k+2e}(a) ]_{0<=j,k<=2r-1}
     8	
     9	    CCdeg(S_+(2n)) = sum_k c_{n,k} = integral_0^infinity e^(-a) F_n(a) da
    10	
    11	Here c_{n,k} are the bidegrees of the graph of the map from a skew matrix to all its sub-Pfaffians. The formula is computable in time
    12	polynomial in n. Expanding the Pfaffian gives an explicit finite sum with multinomial coefficients (Corollary 3 in `proof.md`).
    13	
    14	| n | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
    15	|---|---|---|---|---|---|---|---|
    16	| CCdeg | 13 | 98 | 2572 | 318118 | 226743809 | 1089767949616 | 40339700037836482 |
    17	
    18	The values for n = 4 to 7 were known numerically. The others are new. `bidegrees.json` lists all c_{n,k} for n = 2 to 12.
    19	
    20	## Claims
    21	
    22	Claims 1 to 5 are proved in `proof.md`. The program checks them in finitely many cases.
    23	
    24	1. The part of bidegree (a,b) of the coordinate ring of the graph is the direct sum of the GL_n-modules S_(l1,l1,l2,l2,...) over partitions l
    25	   with at most r parts and sum_i max(l_i - a, 0) <= b (Theorem 1).
    26	2. The Pfaffian formula above gives every bidegree c_{n,k} (Theorem 2).
    27	3. The explicit sum over perfect matchings gives the same numbers (Corollary 3).
    28	4. For a generic complex matrix H all solutions of the CC equations are simple, and their number is the sum of the c_{n,k} (Theorem 4).
    29	5. For n >= 4 the first six bidegrees c_{n,0}, ..., c_{n,5} all equal deg S_+(2n) (Theorem 5).
    30	
    31	## Reproduce
    32	
    33	`python3 -I verify.py` (Python 3 and numpy, about 2 minutes on one core). It exits 0 only if every claim passes. The output is in
    34	`check_output.txt`. `python3 -I verify.py --claim N` runs one part. `src/ccdeg_spinor.py N` prints all c_{n,k} and CCdeg for n = 2 to N, using only the standard library. The program also contains negative controls that must fail.
    35	
    36	## Relation to earlier work
    37	
    38	- The question is left open in arXiv:2505.17276, end of Section 6. That paper has the four numerical values and the theorem that CCdeg is the
    39	  total degree of the graph.
    40	- Closest earlier result: the repository github.com/CXY-one/cc-truncation-geometry (created 15 December 2026) gives the analogous determinant for
    41	  all minors of a general matrix, by the same route (Hilbert function, volume, Laplace transform). It does not treat Pfaffians or spinor varieties.
    42	- The graph ring decomposition for ordinary Grassmannians is in arXiv:2610.40891. The integrand for Pfaffians of one fixed size is in arXiv:1308.0582.
    43	- New here: the decomposition for all sub-Pfaffians, the formula for all c_{n,k} and for CCdeg(S_+(2n)), and the plateau. The method is not new.
    44	
    45	## What stays open
    46	
    47	- The flag variety, the other half of the open question in arXiv:2505.17276.
    48	- Whether CCdeg(S_+(2n)) has a product formula without a sum or a Pfaffian.
    49	
    50	The problem writes the c_{n,k} as coefficients of the class of the graph. That class has a different degree. We use c_{n,k} = integral of h1^k h2^(m-k)
    51	over the graph, which matches all the values stated in the problem.
````

### TOOL CALL Bash  2026-12-25T23:02:57

````
command:
cd /WORK/PC-9007725/out; cat > ../runs/edit7.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
reps=[
("This answers the question in proposal issue 7725, accepted as PC-90886. It is a full solution.",
 "This answers the question in proposal issue 7725. A comment in that thread (2026-12-25T20:56:51Z) says the proposal was accepted as PC-90886.\nThe working folder used the placeholder number PC-9007725 for the same problem. It is a full solution."),
("""Here c_{n,k} are the bidegrees of the graph of the map from a skew matrix to all its sub-Pfaffians. The formula is computable in time
polynomial in n. Expanding the Pfaffian gives an explicit finite sum with multinomial coefficients (Corollary 3 in `proof.md`).""",
"""Here c_{n,k} are the bidegrees of the graph of the map from a skew matrix to all its sub-Pfaffians. The closed form is a single Pfaffian of
size 2 floor(n/2) whose entries are explicit polynomials in a. It is computable in time polynomial in n. Expanding the Pfaffian gives an explicit
finite sum over the (2r-1)!! perfect matchings with multinomial coefficients (Corollary 3 in `proof.md`). This sum is explicit but it is not the
polynomial-time route. No product formula is claimed.

The source of the map is P^m with points [1:T], as in the problem statement. arXiv:2505.17276 writes the source as P^{C(n,2)-1}. Theorem 4 is
proved directly in the setting of the problem."""),
("""Claims 1 to 5 are proved in `proof.md`. The program checks them in finitely many cases.""",
"""Claims 1 to 5 are proved in `proof.md`. The program checks them in finitely many cases. What each line of the check tests:
- CLAIM 1 computes ranks of the graph ring at random points modulo a prime, independently of the proof.
- The first line of CLAIM 2 only evaluates the formula (integrality, log-concavity, end values). The next line compares the Pfaffian with a
  term-by-term expansion of the integral (1) for n = 2 to 8. The `bidegrees.json` line is a consistency test of the stored table. The last line
  counts points of random linear sections of the graph modulo a prime. This independent count gives all c_{n,k} for n = 3, 4, 5 and
  c_{6,k} for k = 8 to 15 (including c_{6,8} = 164).
- CLAIM 3 compares the matching sum with the Pfaffian.
- CLAIM 4 compares with the published values and solves the CC equations for n = 4 by elimination (13 distinct solutions).
- CLAIM 5 only evaluates the formula for n = 4 to 12. Theorem 5 itself rests on the proof."""),
("(Python 3 and numpy, about 2 minutes on one core)","(Python 3 and numpy, about 5 minutes on one core)"),
("(created 15 December 2026)","(public by 15 December 2026, the GitHub API gives created_at 2026-12-15T05:07:20Z)"),
]
for o,n in reps:
    assert s.count(o)==1,o[:60]
    s=s.replace(o,n)
open(p,'w').write(s)
EOF
python3 -I ../runs/edit7.py README.md && echo ok; grep -n "Created\|2001.00547\|1008.4749\|wikipedia" sources.md | cut -c1-120; tail -n 3 sources.md | cut -c1-200
````

### TOOL RESULT  2026-12-25T23:02:57

````
ok
4:- https://github.com/CXY-one/cc-truncation-geometry : README.md, docs/SPIN_ADAPTED.md (Sections 4 to 6), and word sear
- https://arxiv.org/abs/2308.05258 : table of CC degrees of Grassmannians, used in an early control of the method.

Seen but not readable: a ChemRxiv survey (chemrxiv.15008507) returned a web page instead of the PDF, and the repository Pawelalg2718/draft-CC-degree-of-the-Grassmanian is empty.
````

### TOOL CALL Bash  2026-12-25T23:03:01

````
command:
cd /WORK/PC-9007725; cut -c1-200 runs/vc2.log
````

### TOOL RESULT  2026-12-25T23:03:01

````
CLAIM 2: PASS  n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1
CLAIM 2: PASS  n=2..8: the Pfaffian equals the term by term integral
CLAIM 2: PASS  the table bidegrees.json agrees
   n=3, k=0..3: counted [1, 1, 1, 1], formula [1, 1, 1, 1]
   n=4, k=0..6: counted [2, 2, 2, 2, 2, 2, 1], formula [2, 2, 2, 2, 2, 2, 1]
   n=5, k=0..10: counted [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1], formula [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1]
   n=6, k=8..15: counted [164, 96, 48, 24, 12, 6, 3, 1], formula [164, 96, 48, 24, 12, 6, 3, 1]
CLAIM 2: PASS  bidegrees counted as numbers of points of random linear sections
time 160 s
exit 0
````

### TOOL CALL Bash  2026-12-25T23:03:10

````
command:
cd /WORK/PC-9007725/out; cat > ../runs/edit8.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
o="Created 2026-12-15."
assert s.count(o)==1
s=s.replace(o,"Public by 15 December 2026 (the GitHub API field created_at is 2026-12-15T05:07:20Z).")
anchor="\nSeen but not readable:"
add="""- https://arxiv.org/abs/1008.4749 : J. Huh, Milnor numbers of projective hypersurfaces and the chromatic polynomial of graphs. Section 2, Remark 4: the bigraded Hilbert polynomial of the coordinate ring of the graph of a rational map has top part sum_i e_i u^(n-i) v^i/((n-i)! i!), and the e_i are the coefficients of the class of the graph. Used in Section 2.1 of the proof.
- https://arxiv.org/abs/2001.00547 : Y. Cid-Ruiz, Mixed multiplicities and projective degrees of rational maps. Introduction (multigraded Hilbert polynomial and mixed multiplicities as its top coefficients) and Section 5, Definition 5.2 (projective degrees as multidegrees of the graph). Used in Section 2.1 of the proof.
- https://en.wikipedia.org/wiki/Schur_polynomial : the bialternant formula s_lambda = a_(lambda+delta)/a_delta and the statement that Schur polynomials are the characters of the polynomial irreducible representations of GL_n. Used in Section 1.5 of the proof.
"""
assert s.count(anchor)==1
s=s.replace(anchor,"\n"+add.rstrip("\n")+"\n"+anchor,1) if False else s.replace(anchor,"\n"+add+anchor[1:] if False else add.join(["",""])+anchor) 
open(p,'w').write(s)
EOF
echo skip
````

### TOOL RESULT  2026-12-25T23:03:10

````
skip
````

### TOOL CALL Bash  2026-12-25T23:03:15

````
command:
cd /WORK/PC-9007725/out; python3 - <<'EOF'
import re
p="../runs/edit8.py"; s=open(p).read()
i=s.index("assert s.count(anchor)==1")
s=s[:i]+"assert s.count(anchor)==1\ns=s.replace(anchor,'\\n'+add.rstrip('\\n')+anchor)\nopen(p,'w').write(s)\n"
open(p,'w').write(s)
EOF
python3 -I ../runs/edit8.py sources.md && grep -c "" sources.md && tail -n 6 sources.md | cut -c1-90
````

### TOOL RESULT  2026-12-25T23:03:15

````
18
- https://arxiv.org/abs/2308.05258 : table of CC degrees of Grassmannians, used in an earl

- https://arxiv.org/abs/1008.4749 : J. Huh, Milnor numbers of projective hypersurfaces and
- https://arxiv.org/abs/2001.00547 : Y. Cid-Ruiz, Mixed multiplicities and projective degr
- https://en.wikipedia.org/wiki/Schur_polynomial : the bialternant formula s_lambda = a_(l
Seen but not readable: a ChemRxiv survey (chemrxiv.15008507) returned a web page instead o
````

### TOOL CALL Bash  2026-12-25T23:03:23

````
command:
cd /WORK/PC-9007725/out; python3 - <<'EOF'
p="sources.md"; s=open(p).read()
s=s.replace("Grassmannians, used in an early control of the method.\n\n- https://arxiv.org/abs/1008.4749","Grassmannians, used in an early control of the method.\n- https://arxiv.org/abs/1008.4749")
s=s.replace("Section 1.5 of the proof.\nSeen but","Section 1.5 of the proof.\n\nSeen but")
open(p,'w').write(s)
EOF
P=/TOOLS/read_paper.py; python3 -I $P 1008.4749 | head -2 | cut -c1-150; python3 -I $P 2001.00547 | head -2 | cut -c1-150; tail -n 5 sources.md | cut -c1-60
````

### TOOL RESULT  2026-12-25T23:03:23

````
cache file: /PAPERS/1008.4749.txt (1252 lines)
# Milnor numbers of projective hypersurfaces and the chromatic polynomial of graphs
cache file: /PAPERS/2001.00547.txt (1516 lines)
# Mixed multiplicities and projective degrees of rational maps
- https://arxiv.org/abs/1008.4749 : J. Huh, Milnor numbers o
- https://arxiv.org/abs/2001.00547 : Y. Cid-Ruiz, Mixed mult
- https://en.wikipedia.org/wiki/Schur_polynomial : the bialt

Seen but not readable: a ChemRxiv survey (chemrxiv.15008507)
````

## ASSISTANT  2026-12-25T23:03:25

Sources are recorded. Now proof §6 and a check on the full run.

### TOOL CALL Bash  2026-12-25T23:03:28

````
command:
cd /WORK/PC-9007725/out; python3 - <<'EOF'
p="proof.md"; s=open(p).read()
o="""random linear sections of the graph were counted modulo a prime and give all $c_{n,k}$ for $n=3,4,5$ and $c_{6,k}$ for $k\\ge9$. A separate run
of the same function gives $c_{6,8}=164$ (`runs/point_count_n6_k8.log`)."""
assert s.count(o)==1
s=s.replace(o,"""random linear sections of the graph were counted modulo a prime and give all $c_{n,k}$ for $n=3,4,5$ and $c_{6,k}$ for $8\\le k\\le15$
(including $c_{6,8}=164$). An earlier separate run of the same count is kept in `runs/point_count_n6_k8.log`. The first line of CLAIM 2 and
CLAIM 5 only evaluate the formula, and the line on `bidegrees.json` is a consistency test of the stored table.""")
open(p,'w').write(s)
EOF
grep -c ";" proof.md README.md sources.md; cat ../runs/full_exit.txt 2>/dev/null; tail -n 2 check_output.txt
````

### TOOL RESULT  2026-12-25T23:03:28

````
proof.md:0
README.md:0
sources.md:0
   dim V_{1,2}, n=5: rank 511, formula 511
   dim V_{1,1}, n=6: rank 341, formula 341
````

### TOOL CALL Bash  2026-12-25T23:03:32

````
command:
cd /WORK/PC-9007725; grep -n "15 December\|checker_note\|PC-90886\|open_part\|\"result\"\|title\|builds_on" runs/mkres.py | cut -c1-400
````

### TOOL RESULT  2026-12-25T23:03:32

````
4:"title":"Pfaffian formula for all bidegrees c_{n,k} and for CCdeg(S_+(2n)), for every n",
5:"open_part":"The whole question: a proved formula, computable in polynomial time, for CCdeg(S_+(2n)) for all n >= 4, together with exact formulas for every multidegree coefficient c_{n,k}.",
6:"builds_on":"None",
7:"result":"Let $r=\\lfloor n/2\\rfloor$, $e=n-2r$, $m=n(n-1)/2$ and $E_N(a)=\\sum_{i=0}^N a^i/i!$. For all $n\\ge 2$ the bidegrees of the graph of the sub-Pfaffian map satisfy $\\sum_k c_{n,k}a^{m-k}/(m-k)! = F_n(a)$, where $F_n(a)$ is $\\prod_{k=1}^{n-1}(1/k!)$ times the Pfaffian of the matrix with entries $(k-j)(j+k-1+2e)!E_{j+k+2e}(a)$, $0\\le j,k\\le 2r-1$. Hence CCdeg$(S_+(2n))=\\sum_k c_{n,
8:"checker_note":"The checker compares the formula with ranks of graded pieces of the graph ring, with point counts of random linear sections (all c_{n,k} for n = 3, 4, 5 and part of n = 6), and with a direct solution of the CC equations for n = 4. It runs negative controls, and the proof for all n is in proof.md.",
13:"Closest earlier result: github.com/CXY-one/cc-truncation-geometry (15 December 2026), a factorial determinant for the map to all minors of a general matrix, by the same route. New beyond it: the case of all sub-Pfaffians, which answers the spinor question. The method is not claimed as new.",
18:assert len(d["title"])<=110
````

### TOOL CALL Bash  2026-12-25T23:03:35

````
command:
cd /WORK/PC-9007725; sed -n 9,17p runs/mkres.py | cut -c1-300
````

### TOOL RESULT  2026-12-25T23:03:35

````
"sources":src,
"software":sys.argv[1],
"notes":["Method: GL_n decomposition of the graph ring, leading term of the Weyl dimension formula, Laplace transform, de Bruijn's Pfaffian integration formula.",
"Hypotheses: n >= 2 for the formula, n >= 4 for the plateau, H a generic complex matrix.",
"Closest earlier result: github.com/CXY-one/cc-truncation-geometry (15 December 2026), a factorial determinant for the map to all minors of a general matrix, by the same route. New beyond it: the case of all sub-Pfaffians, which answers the spinor question. The method is not claimed as new.",
"Also close: arXiv:2610.40891 (graph ring for ordinary Grassmannians) and arXiv:1308.0582, Theorem 6.3 (the same integrand for Pfaffians of one fixed size).",
"The displayed class of the graph in the problem has the wrong degree. We use c_{n,k} = integral of h1^k h2^(m-k) over the graph, which matches all stated values.",
"Open: the flag variety part of the question in arXiv:2505.17276, and a product formula without a sum or a Pfaffian."],
[setup field]}
````

### TOOL CALL Bash  2026-12-25T23:03:42

````
command:
cd /WORK/PC-9007725; python3 - <<'EOF'
p="runs/mkres.py"; s=open(p).read()
reps=[("(15 December 2026)","(public by 15 December 2026)"),
('all c_{n,k} for n = 3, 4, 5 and part of n = 6), and with a direct solution of the CC equations for n = 4. It runs negative controls, and the proof for all n is in proof.md."',
 'all c_{n,k} for n = 3, 4, 5 and c_{6,k} for k = 8 to 15), and with a direct solution of the CC equations for n = 4. It runs negative controls, and the proof for all n is in proof.md, now with self-contained proofs of the facts on characters and pure spinors."'),
('"Open: the flag variety','"The answer is one Pfaffian of size 2 floor(n/2), computable in polynomial time. The matching sum of Corollary 3 has (2r-1)!! terms and is not the polynomial-time route. No product formula is claimed.",\n"Problem number: a comment in proposal thread 7725 (2026-12-25T20:56:51Z) says it was accepted as PC-90886. PC-9007725 is the placeholder number of the working folder.",\n"The source of the map is P^m with points [1:T], as in the problem. arXiv:2505.17276 writes P^{C(n,2)-1}. Theorem 4 is proved directly in the setting of the problem.",\n"Open: the flag variety'),
]
for o,n in reps:
    assert s.count(o)==1,o[:50]
    s=s.replace(o,n)
open(p,'w').write(s)
EOF
echo ok; cat runs/full_exit.txt 2>/dev/null; tail -n 1 out/check_output.txt | cut -c1-100
````

### TOOL RESULT  2026-12-25T23:03:42

````
ok
   dim V_{1,1}, n=6: rank 341, formula 341
````

## ASSISTANT  2026-12-25T23:03:45

While the full checker run finishes, I rerun the public issue search.

### TOOL CALL Bash  2026-12-25T23:03:47

````
command:
cd /WORK/PC-9007725; T=/TOOLS/list_issues.py; python3 -I $T PC-90886 2>&1 | tail -n 4 | cut -c1-200; python3 -I $T PC-9007725 2>&1 | tail -n 4 | cut -c1-200; python3 -I $T PC-9007725 --comments 7725 2>&1 | tail -n 8 | cut -c1-250
````

### TOOL RESULT  2026-12-25T23:03:48

````
0 issue(s) name PC-90886
0 issue(s) name PC-9007725
0 issue(s) name PC-9007725
````

### TOOL CALL Bash  2026-12-25T23:03:51

````
command:
cd /WORK/PC-9007725; T=/TOOLS/list_issues.py; python3 -I $T --help 2>&1 | head -8; python3 -I $T PC-90886 --comments 7725 2>&1 | tail -n 8 | cut -c1-250
````

### TOOL RESULT  2026-12-25T23:03:52

````
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
0 issue(s) name PC-90886
````

### TOOL CALL Bash  2026-12-25T23:03:55

````
command:
sed -n 25,52p /TOOLS/list_issues.py
````

### TOOL RESULT  2026-12-25T23:03:55

````
def main(a):
    if not a:
        sys.exit(__doc__)
    if a[0] == "--comments":
        return comments(int(a[1].lstrip("#")))
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
    since = a[a.index("--since") + 1] if "--since" in a else ""
    q = urllib.parse.quote('repo:%s "%s"' % (REPO, pid))
    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
    try:
        items = json.loads(r.stdout)["items"]
    except (ValueError, KeyError):
        sys.exit("search failed: %s" % r.stdout[:200])
    n = 0
    for i in items:
        if i["created_at"] < since or not re.search(r"\b%s\b" % pid, i["title"] + " " + (i["body"] or "")[:3000]):
            continue
        n += 1
        m = re.search(r"### Result\s*\n+(.*?)(?=\n### |\Z)", i["body"] or "", re.S)
        print("#%d by %s, %s, labels %s\n  %s\n  Result: %s\n" % (i["number"], i["user"]["login"], i["created_at"],
              ",".join(l["name"] for l in i["labels"]) or "none", i["title"][:160], re.sub(r"\s+", " ", m.group(1))[:600] if m else "(no Result field)"))
    print("%d issue(s) name %s%s" % (n, pid, " since " + since if since else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
````

### TOOL CALL Bash  2026-12-25T23:03:58

````
command:
python3 -I /TOOLS/list_issues.py --comments 7725 2>&1 | tail -n 6 | cut -c1-250
````

### TOOL RESULT  2026-12-25T23:03:58

````
Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, i

Schuture, 2026-12-25T20:56:51Z
  Thank you for proposing this problem. It has been accepted as PC-90886 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #7725
````

## ASSISTANT  2026-12-25T23:04:01

No new issues and no new comments. Next, a final quick web search for prior work while the run finishes.

### TOOL CALL WebSearch  2026-12-25T23:04:02

````
query:
coupled cluster degree spinor variety formula all n Pfaffian bidegrees

mode:
standard
````

### TOOL RESULT  2026-12-25T23:04:07

````
Web search results for query: "coupled cluster degree spinor variety formula all n Pfaffian bidegrees"

Links: [{"title":"On the Coupled Cluster Doubles Truncation Variety of Four Electrons","url":"https://arxiv.org/html/2602.16580v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2505.17276v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.16580"},{"title":"escholarship.org","url":"https://escholarship.org/content/qt6mq50911/qt6mq50911.pdf"},{"title":"math.berkeley.edu","url":"https://math.berkeley.edu/~svala/media/thesis.pdf"},{"title":"Algebraic Geometry for Spin-Adapted Coupled Cluster Theory","url":"https://arxiv.org/html/2601.16646v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.16646v3"},{"title":"# Algebraic Geometry for Spin-Adapted Coupled Cluster Theory","url":"https://arxiv.org/pdf/2601.16646"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.16580"},{"title":"Coupled Cluster Degree of the Grassmannian","url":"https://arxiv.org/pdf/2310.15474"}]

The search turned up related work, but no closed-form all-n CC degree for the spinor variety.

- **Four-electron CCD variety (Faulstich, Galgano, Neuhaus, Portakal, Feb 2026):** For 4 electrons on n ≤ 12 orbitals, the truncation variety is a complete intersection of degree 2^C(n-4,4) (binomial coefficient). The authors report a Pfaffian structure in the quadratic relations for any n, but this is about the variety's defining equations, not a general CC-degree formula. Their Conjecture 4.3 gives the CC degree, supported by numerical computations ([arxiv.org/abs/2602.16580](https://arxiv.org/abs/2602.16580)).
- **Spinor variety as a truncation variety (Faulstich et al., arXiv 2505.17276):** The spinor variety, parametrized by Pfaffians of a skew-symmetric matrix, appears as a Fock space truncation variety. The paper classifies the cases where the CC degree equals the degree of the parameterization graph, and the spinor variety is one of them. The authors computed the spinor variety's CC degrees numerically only in small cases, so no general formula is given there.
- **Grassmannian benchmark (Borovik, Sturmfels, Sverrisdóttir, arXiv 2310.15474):** This paper proves the CC-degree formula for the Grassmannian of lines, which is the closest closed-form result found.

Bottom line: the search did not find a general all-n formula for the spinor-variety CC degree or its Pfaffian bidegrees. The most relevant lead is the 2602.16580 paper's Pfaffian discussion and Conjecture 4.3, and the 2505.17276 paper's numerical data.


````

## ASSISTANT  2026-12-25T23:04:10

Nothing new turned up. All of these sources were already checked and cited. Next I check the full run.

### TOOL CALL Bash  2026-12-25T23:04:11

````
command:
sleep 60; cd /WORK/PC-9007725; cat runs/full_exit.txt 2>/dev/null; grep -c "" out/check_output.txt; tail -n 2 out/check_output.txt | cut -c1-120

timeout:
120000
````

### TOOL RESULT  2026-12-25T23:05:11

````
21
   n=4, k=0..6: counted [2, 2, 2, 2, 2, 2, 1], formula [2, 2, 2, 2, 2, 2, 1]
   n=5, k=0..10: counted [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1], formula [12, 12, 12, 12, 12, 12, 11, 8, 4, 2, 1]
````

### TOOL CALL Bash  2026-12-25T23:05:15

````
command:
sleep 150; cd /WORK/PC-9007725; cat runs/full_exit.txt 2>/dev/null; grep "CLAIM\|ALL\|time\|NEG" out/check_output.txt | cut -c1-110

timeout:
200000
````

### TOOL RESULT  2026-12-25T23:07:45

````
exit 0
CLAIM 1: PASS  graph ring dimensions, 14 cases, rank at random points mod 2147483647
CLAIM 2: PASS  n=2..12: all c_{n,k} positive integers, log-concave, c_{n,0} = deg S_+(2n), c_{n,m} = 1
CLAIM 2: PASS  n=2..8: the Pfaffian equals the term by term integral
CLAIM 2: PASS  the table bidegrees.json agrees
CLAIM 2: PASS  bidegrees counted as numbers of points of random linear sections
CLAIM 3: PASS  n=2..7: the sum over perfect matchings with multinomial coefficients gives the same c_{n,k}
CLAIM 4: PASS  CCdeg = 13, 98, 2572, 318118 for n = 4..7 (published values)
CLAIM 4: PASS  CC equations for n=4 solved by elimination: [13, 13, 13] distinct solutions
CLAIM 5: PASS  n=4..12: c_{n,0} = ... = c_{n,5} and c_{n,6} is smaller
NEGATIVE CONTROLS (wrong weight, two wrong truncations, swapped (a,b), shifted count): all rejected
time 244 s
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-25T23:07:48

The full run passes in 244 s with exit 0. Next: regenerate summary.json, write the log entries and run the final checks.

### TOOL CALL Bash  2026-12-25T23:07:55

````
command:
cd /WORK/PC-9007725; sed -i 's/about 5 minutes on one core/about 4 minutes on one core/' out/README.md; python3 runs/mkres.py "$(python3 -c 'import platform,numpy;print("Python "+platform.python_version()+", numpy "+numpy.__version__)')" && python3 -I -c 'import json;d=json.load(open("out/summary.json"));print(d['setup field'],d["claim"],len(d["sources"]),d["software"]);print(d["checker_note"][:200])'; D=$(date -u +%Y-%m-%dT%H:%MZ); cat >> out/log.md <<EOF
- $D Review fixes. The problem number is now given with its source (a comment in proposal thread 7725 at 2026-12-25T20:56:51Z says accepted as PC-90886), and the placeholder number PC-9007725 is named. The CXY-one repository is described as public by 15 December 2026.
- $D Proof: Section 2.1 now cites Huh (arXiv:1008.4749, Remark 4) and Cid-Ruiz (arXiv:2001.00547, Definition 5.2) for the bigraded Hilbert polynomial. Section 1.5 now proves the weight bound and the containment of shapes from the bialternant formula, instead of citing Pieri and Littlewood-Richardson. Section 5.1 now proves in full the chart fact, the reflection by pure spinors, the rank of skew matrices and the dimension count. Section 4 notes the source space P^m used here against P^{C(n,2)-1} in arXiv:2505.17276.
- $D README now says what each check line tests and how the answer is formed (one Pfaffian of size 2 floor(n/2), the matching sum is not the polynomial-time route, no product formula). The checker now counts c_{6,k} for k = 8 to 15 in its default run.
- $D Full run of the checker: all claims pass in 244 seconds, exit code 0, c_{6,8} = 164 counted. Public issue search: 0 issues under PC-90886 and PC-9007725, no new comments in thread 7725. A fresh web search found nothing beyond the sources already cited.
EOF
rm -rf out/__pycache__ out/src/__pycache__; grep -rln "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]" out/; grep -c ";" out/*.md; python3 -I -c 'import json;d=json.load(open("out/summary.json"));print(sum(str(v).count(";") for v in d.values()))'
````

### TOOL RESULT  2026-12-25T23:07:55

````
[setup value] full solution 14 Python 3.12.9, numpy 2.3.4
The checker compares the formula with ranks of graded pieces of the graph ring, with point counts of random linear sections (all c_{n,k} for n = 3, 4, 5 and c_{6,k} for k = 8 to 15), and with a direct
out/README.md:0
out/log.md:0
out/proof.md:0
out/sources.md:0
0
````

## ASSISTANT  2026-12-25T23:08:06

I fixed every problem in the report, and the verdict is still [setup value], full solution. The full checker run passes all claims in 244 s with exit 0, and its output is saved in `out/check_output.txt`.

What changed:
- **Problem number:** The README and `summary.json` now give the source for PC-90886. That source is the comment in proposal thread 7725 at 2026-12-25T20:56:51Z. They also say that PC-9007725 is the folder's placeholder number.
- **Repository date:** The CXY-one repository is now described as "public by 15 December 2026" in the proof, README, `sources.md` and `summary.json`. The GitHub API date (created_at 2026-12-15T05:07:20Z) is also given.
- **References:**
  - §2.1 now cites Huh (arXiv:1008.4749, Remark 4) and Cid-Ruiz (arXiv:2001.00547, Definition 5.2) for the Hilbert polynomial step.
  - §1.5 no longer relies on Pieri and Littlewood-Richardson. It now proves the weight bound and the containment step directly from the character formula, which is cited to the Wikipedia article on Schur polynomials.
  - §5.1 now proves in full the two facts it used to cite: the chart fact and the reflection argument by pure spinors. It also proves the rank fact for skew matrices and the dimension bound.
  - The three new sources are in `sources.md`.
- **Checker text:** The README now says what each check line actually tests. The first CLAIM 2 line and CLAIM 5 only evaluate the formula, and the `bidegrees.json` line is a consistency test. The checker's default run now also counts c_{6,k} for k = 8 to 15, so the count c_{6,8} = 164 no longer comes from a separate run.
- **Wording of the answer:** The README now says the closed form is one Pfaffian of size 2 floor(n/2). The matching sum in Corollary 3 is explicit but is not the polynomial-time route, and no product formula is claimed.
- **Source space:** The proof (§4) and README now say that arXiv:2505.17276 writes the source as P^{C(n,2)−1}. They also say that Theorem 4 is proved directly with the problem's P^m.

`summary.json` and `log.md` are updated. The prose has no semicolons, and no working file names appear in `out/`.

The final searches found nothing new. The public issue search shows 0 issues under PC-90886 and PC-9007725, and thread 7725 has no new comments. A fresh web search only returned papers that are already cited: [2505.17276](https://arxiv.org/html/2505.17276v2), [2602.16580](https://arxiv.org/abs/2602.16580), [2601.16646](https://arxiv.org/html/2601.16646v1), [2310.15474](https://arxiv.org/pdf/2310.15474) and the [Berkeley thesis](https://math.berkeley.edu/~svala/media/thesis.pdf).

Done.
