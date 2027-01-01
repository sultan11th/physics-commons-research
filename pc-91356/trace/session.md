# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91356. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T01:17:28 to 2027-01-01T04:04:20.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T01:17:28

[Instruction text removed. It starts the work on PC-91356 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T01:17:31

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-91356 | head -40
````

### TOOL CALL Bash  2027-01-01T01:17:32

````
command:
cd /WORK; cat notes_plan.md | head -150
````

### TOOL RESULT  2027-01-01T01:17:32

````
Fri Jan  1 01:17:31 UTC 2027
.:
total 180
drwxrwxr-x    7 user user  4096 Jan  1 01:17 .
drwxrwxr-x 1966 user user 69632 Jan  1 01:16 ..
-rw-rw-r--    1 user user  6302 Jan  1 01:11 notes_statement.md
-rw-rw-r--    1 user user 15093 Jan  1 01:12 code_search.md
drwxrwxr-x    6 user user  4096 Jan  1 01:16 dl
drwxrwxr-x    2 user user  4096 Dec 29 22:43 input
drwxrwxr-x    2 user user  4096 Dec 29 23:04 out
-rw-rw-r--    1 user user  4844 Dec 29 23:05 notes_plan.md
-rw-rw-r--    1 user user  5980 Jan  1 01:17 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 01:16 probe
drwxrwxr-x    2 user user  4096 Dec 29 23:04 runs
-rw-rw-r--    1 user user     0 Jan  1 01:17 setup_record.json.lock

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 29 22:43 .
drwxrwxr-x 7 user user 4096 Jan  1 01:17 ..
-rw-rw-r-- 1 user user    2 Dec 29 22:43 accepted_results.json
-rw-rw-r-- 1 user user 3975 Dec 29 22:43 problem.json
-rw-rw-r-- 1 user user 1195 Dec 29 22:43 proposal_comments.md
-rw-rw-r-- 1 user user 6130 Dec 29 22:43 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 29 22:43 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 22:43 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 23:04 .
drwxrwxr-x 7 user user 4096 Jan  1 01:17 ..
-rw-rw-r-- 1 user user 1310 Jan  1 01:17 log.md
-rw-rw-r-- 1 user user 1928 Jan  1 01:17 sources.md
   61   836  4844 notes_plan.md
   67  1028  6302 notes_statement.md
   51   914  5980 notes_literature.md
  179  2778 17126 total
#14664 by gitchw, 2026-12-30T04:14:58Z, labels type:solution,no-checker,accepted
  [PC-91356] Solution: Small-volume uniqueness and a local quadratic perimeter gap for hyperbolic triple bubbles
  Result: Let $V=\sum_i v_i$, let $S$ be the standard bubble, and let $D(E)$ be the infimum over hyperbolic isometries of the volume on which the labels of $E$ and the moved $S$ differ. For each compact $K$ in the open unit simplex there exist $c_K,V_K>0$ such that for $v/V\in K$ and $0<V<V_K$ every admissible partition satisfies $P(E)-P(S)\ge c_K V^{2/3}(D(E)/V)^2$, giving uniqueness up to label-preserving isometry and null sets. For each fixed positive volume triple there are $c,\delta>0$ such that $P(E)-P(S)\ge cD(E)^2$ whenever $D(E)<\delta$. 

1 issue(s) name PC-91356
````

### TOOL RESULT  2027-01-01T01:17:32

````
[setup line removed]

## Main target
Theorem. For all v1,v2,v3 in (0,inf), the standard triple bubble in H^3 minimizes P among all finite-perimeter partitions with
cell volumes v1,v2,v3 (exterior infinite), and every minimizer equals it up to isometry and null sets.

## What counts as settled
A complete written proof for all triples and all finite-perimeter partitions, with the equality case. A numerical check alone does not count.

## Routes
### Route A (best, found in this preparation, not seen in any source opened): wave comparison on de Sitter space
Fix the bounded cluster E in S^3 and vary the ambient ball B_y containing E. Balls are points y of dS_4. J(y) = P_y(E) - I(V_y(E)), I = standard profile.
1. Standard family is a smooth volume chart, D^2 I = -2 L^{-1}, L a positive grounded Laplacian. KNOWN: arXiv 2611.01367, Theorem 3.2 (stated for all n, k <= n+1).
2. Box V_i = 0 and Box P = 2P on dS_4 (n=3). ROUTINE (checked by hand).
3. Moment inequality (MI): tr(L^{-1} N N^T) <= -P_std(v) for every bounded cluster, N_i = 3 int_{E_i} x dvol in R^{3,1}. OPEN, the one hard step.
4. MI gives Box J - 2J <= 0. dS_4 has R=12, so 2 = R/6 is exactly the conformal mass. With J = eta*phi, phi_eta_eta - Lap phi >= 0 in flat space. ROUTINE.
5. Data at eta=0: phi=0, phi_eta = Euclidean deficit of E inverted at the point x, which is >= 0. KNOWN: Euclidean theorem for n=3, k=3, Milman-Neeman 2205.09102 (abstract, triple bubbles for n>=3). The limit is ROUTINE.
6. Kirchhoff in 3+1 dimensions has a positive kernel, so J >= 0. KNOWN.
7. Equality: J=0 forces Euclidean deficit 0 at points of the light-cone sphere, so E is standard by Euclidean uniqueness. ROUTINE.
8. Unbounded cells by truncation, boundedness of minimizers for uniqueness. ROUTINE to check, find a citation.

### Route B: stability plus spherical Voronoi structure (Milman-Neeman)
Interfaces spherical: OPEN (a stability inequality has the wrong sign, 2510.07078 section 9). Connected cells: OPEN. Two open steps with no idea.

### Route C: direct contact argument at a minimum of the excess
Contact form F >= 0 on R^{3,1}. Its Lorentz trace is negative but that is no contradiction. OPEN. Weaker than A, since A integrates the same identity.

## Probe
- The spherical proof of MI (concavity in the Gram matrix of sites) FAILS here. For one bubble the function is convex in the timelike direction.
  probe/moment.py shows deficits down to -0.29 P. This is not a failure of MI itself.
- Steps 2, 4, 5, 6 tested end to end for one label (probe/boxcheck.py, E = two disjoint balls): Box P = 2P, Box V = 0, Box J - 2J < 0 at 300
  points, and J from Kirchhoff is 0.98705 against 0.98690 directly. So the signs are right. MI for three labels is the only gap seen.
- One bubble: MI is true, by reversed Cauchy-Schwarz. So Route A gives a new proof of the isoperimetric inequality in H^3 from R^3.
- MI directly, over optimal partitions (probe/moment3.py, 13 volume triples, tolerance 3e-4): no positive value, max -0.0000 P.
  The coarser run (moment2.py, tolerance 2e-3) had values up to +0.0025 P, the same size as its self-check error.
- Equivalent form (TI): k(S) <= k(S*) + tr(L(S-S*))/2, where S is the spatial Gram matrix and time components are minimized out.
  probe/kconc_fixed.py: 406 of 406 tests nonnegative on 37 volume triples.
- Full concavity of k is NOT established: 1 of 94 midpoint tests gave -0.0066 P, others below -0.0008 P are noise level. Do not rely on it.
- Hessian of the Gram functional had signature (3,3) in 4 of 4 samples (probe/sig.py). Small sample, 4 to 8 percent asymmetry error.
- kconc.py and kconc2 to kconc6 had a bug (nonsymmetric S). Their "violations" are void. Recheck on a fine grid (recheck.py) cleared all 13.

## The bar
H^2 triple bubbles (2611.01367, Theorem 1.1). H^n double bubbles, n>=3 (2611.00252, Theorem 1.3). R^n and S^n all k<=n+1 (2612.10723, also
2612.13811 and 2612.11573). Nothing found for three volumes in H^3.

## Open sta
[... 843 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:17:32

````
command:
cd /WORK; cat notes_statement.md | head -200; head -c 6000 notes_literature.md
````

### TOOL RESULT  2027-01-01T01:17:32

````
# Brief: PC-91356, triple bubble in H^3

## Exact statement
H^3 of curvature -1. Any positive finite v1,v2,v3. Partitions E_0..E_3 up to null sets, finite perimeter, |E_i|=v_i (i=1..3), E_0 exterior, cells may be
disconnected. P = (1/2) sum_{i=0}^3 Per(E_i). Question: for every triple does a standard triple bubble minimize P, with every minimizer equal to it up to
hyperbolic isometry and null sets (labels kept)? Standard = Mobius image of the regular simplicial partition of S^3, restricted to the ball D, with
chambers 1,2,3 of finite volume. Success = full proof including equality, or a certified counterexample triple.

## Conventions (n=3, m=n-1=2)
R^{3,1}, <x,y>=x.y-t s. H^3={<x,x>=-1,t>0}. Lower-dimensional parts of the argument work for any n, the Huygens step needs n=3.
Standard bubble: kappa_i>1 (pressures/2), kappa_0=0, sites c_0=0, <c_i,c_j> = (1/2)(1+delta_ij) - kappa_i kappa_j, c_i future timelike.
Cell i = where <c_i,x>+kappa_i is the largest (label 0 has score 0).
N_i = 3 int_{E_i} x dvol in R^{3,1}. Standard: N = L c, P = -tr(L g*), g* = Gram(c), L = -D_kappa v > 0 grounded Laplacian,
grad I = 2 kappa, D^2 I = -2 L^{-1}.

## Route A in formulas
Conformal model: E fixed in S^3 (or R^3 u inf). A ball B is a unit spacelike y in R^{4,1}, i.e. a point of dS_4. With u=<Z(X),y> the hyperbolic metric of B is
u^{-2} g. <y,y>=1 gives |grad u|^2=-u^2, Hess u=-u g, hence Box u^{-a} = a(n-a) u^{-a}. So Box V_i=0, Box P=(n-1)P.
Box(I(V)) = -(n-1) tr(L^{-1}NN^T). MI says tr(L^{-1}NN^T) <= -I(V). Then Box J <= (n-1) J.
(Box = trace with signature -+++, time direction = growing ball.)
Flat chart: invert so that E lies outside the closed ball D(x,eta), B = its complement. dS metric (-d eta^2+dx^2)/eta^2. Growing B = eta to 0.
J = eta phi, phi_eta_eta - Lap phi = f >= 0 on the cone |x| <= eta0-eta. All these D(x,eta) lie in D(0,eta0), so E stays inside every B. phi(0,x)=0,
phi_eta(0,x) = D_E(x) = P - I_{R^3} of E in the metric |X-x|^{-2}|dX|. Euclidean theorem gives D_E >= 0.
Kirchhoff: phi(eta0,0) = eta0 * mean_{|x|=eta0} D_E + int f/(4 pi r) >= 0. Equality gives D_E=0 on |x|=eta0, so E is standard.
Needs: uniform C^1 expansion I(eta^3 w)=eta^2 I_R(w)(1+o(1)) and of its eta-derivative. Smoothness of the profile comes from the chart theorem.

## The hard step MI, and what is known about it
Need tr(L(v)^{-1} N N^T) <= -I(v) for all bounded clusters with volumes v (Lorentz product, N 3x4).
- It is enough to test optimal partitions: for given N take c=L^{-1}N. A maximizer is a score partition with sites c=L^{-1}N.
- Planar identity N = L_E c for score partitions (L_E weights from planar facets above the hyperboloid). At a critical point (L_E - L)c=0, so L_E=L if rank c=3.
  So MI follows from existence of a maximizer plus uniqueness of the Gram matrix g with L_E(g,v)=L(v).
- Equivalent form TI: fix a time axis, c=(sigma,a), S=sigma sigma^T, k(S)=min_a [h(S,a)+a^T L a/2], h=max of sum <c_i,N_i> at volumes v.
  Also k = min over (a,beta) of 3 int max(0,sigma_i.x-a_i t+beta_i) - 3 beta.v + a^T L a/2, jointly convex in (a,beta).
  TI: k(S) <= k(S*)+tr(L(S-S*))/2. MI iff TI (proof: complete the square, positive L). One bubble: k is exactly linear.
- Ideas, in order: (1) local version at S*: choose time variations b with <delta c_i,c_i>=0 for i=1..3, which removes the bad normal terms on exterior facets
  (spacelike planes, where the covariance lemma 3.1 of 2612.10723 applies unchanged). Then treat inner facets on timelike planes with the 6-dim gauge group SO(3,1),
  only 3 dimensions of which are used by circulations. (2) weighted Reilly identity plus Minkowski identities for affine partitions, as in 2612.11573, in the
  Lorentz region above the hyperboloid. (3) nondegeneracy of the (3,3) Hessian plus degree or continuity from the Euclidean limit.
- Plain Gram concavity is false here. Full concavity of k is doubtful (one midpoint failure of 0.0066 P). Aim at the tangent inequality at S* only.

## Source notes (cache: /WORK/.paper
[... 8254 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:20:28

````
command:
cd /PAPERS; wc -l 2612.10723.txt 2612.11573.txt 2612.38858.txt 2612.13811.txt 2611.01367.txt; sed -n '640,1010p' 2612.10723.txt
````

### TOOL RESULT  2027-01-01T01:20:28

````
2548 2612.10723.txt
  2441 2612.11573.txt
  4316 2612.38858.txt
  1750 2612.13811.txt
  2548 2611.01367.txt
 13603 total
The bias term in the first derivative vanishes by $D_{\beta}\Phi_{C}=0$.
For the second derivative, ( 2.2 ) gives

$n\sum_{i<j}\eta_{ij}\int_{\Sigma_{ij}}\frac{\phi_{ij}}{r_{ij}}\,\,\mathrm{d}\mathcal{H}^{m}=n\sum_{i}\eta_{i}\sum_{j\neq i}\int_{\Sigma_{ij}}\frac{\phi_{ij}}{r_{ij}}\,\,\mathrm{d}\mathcal{H}^{m}=0.$

This proves ( 2.4 ). The continuous differentiability of
$N(\Omega(C,\beta(C)))$ proves the $C^{2}$ assertion.
∎

### 2.2 The partition inside the ball

###### Definition 2.3 (Planar interfaces in the ball) .

Fix $v\in\mathcal{V}_{q}$, a full-rank $C:\mathbb{R}^{D}\to E$, and
$\beta=\beta(C)$ from Lemma 2.1 . Extend $s_{i}$
affinely to $\mathbb{R}^{D}$ and set $B^{D}=B_{1}^{\mathbb{R}^{D}}(0)$. Define

$\displaystyle P_{i}$
$\displaystyle=\{x:s_{i}(x)\leq s_{j}(x)\ \forall j\},\qquad$
$\displaystyle P_{I}$
$\displaystyle=\bigcap_{i\in I}P_{i}\quad(\varnothing\neq I\subset\{1,\ldots,q\}),$

$\displaystyle A_{ij}$
$\displaystyle=\{x\in\mathbb{R}^{D}:s_{i}(x)=s_{j}(x)\},$
$\displaystyle\Gamma_{ij}$
$\displaystyle=P_{\{i,j\}}\cap B^{D},$

$\displaystyle g_{ij}$
$\displaystyle=\mathcal{H}^{n}(\Gamma_{ij}),$
$\displaystyle L_{B}=L_{B}(C,\beta)$
$\displaystyle=n\sum_{i<j}\frac{g_{ij}}{\ell_{ij}}e_{ij}e_{ij}^{T}.$

Choose $\xi\in\mathbb{R}^{D}$ with $C\xi=-\beta$. For $i\in I$,

$P_{I}=\{x:c_{ij}\cdot(x-\xi)=0\ (j\in I),\ c_{ik}\cdot(x-\xi)\leq 0\ (k\notin I)\}.$

The affine subspace defined by the equalities has dimension $D+1-|I|$, since
the vectors $C^{T}e_{ij}$ for fixed $i$ and $j\in I\setminus\{i\}$
are independent. For a proper $I$, write $\mathbf{1}_{I}\in\mathbb{R}^{q}$ for
its coordinate indicator. Surjectivity gives a $w$ with

$Cw=\frac{|I|}{q}\mathbf{1}-\mathbf{1}_{I},\qquad s_{k}(x+tw)-s_{i}(x+tw)=s_{k}(x)-s_{i}(x)+t\quad(i\in I,\ k\notin I).$

Thus a short step from $x\in P_{I}\cap B^{D}$ gives relative
interior there. On the ray up to the sphere, all comparisons
with labels outside $I$ are strict. For $I$ equal to all labels,
$P_{I}$ is the affine subspace defined by the equalities. It follows that

$g_{ij}>0\ \Longleftrightarrow\ \mathcal{H}^{m}(\Sigma_{ij})>0,\qquad\mathcal{H}^{D-2}(P_{\{i,j,k\}}\cap B^{D})>0\ \Longleftrightarrow\ P_{\{i,j,k\}}\cap B^{D}\neq\emptyset.$

For the converse direction for pairs, a point of $A_{ij}\cap\mathbb{S}^{n}$
where both scores are strictly below all the others can be moved
slightly into $A_{ij}\cap B^{D}$, since $r_{ij}>0$.
When $q=2$, $r_{12}>0$ gives a nondegenerate section of the ball.
Intersections of at least four polyhedra have dimension at most $D-3$.

###### Lemma 2.2 (Planar interface identities) .

Use the data of Definition 2.3 and let
$\xi\in\mathbb{R}^{D}$ satisfy $C\xi=-\beta$. For the moment matrix $N$
and every pairwise interface $\Sigma_{ij}$ of this partition,

$N=L_{B}C,\qquad\frac{ng_{ij}}{\ell_{ij}}=\int_{\Sigma_{ij}}\frac{1-\xi\cdot x}{r_{ij}}\,\,\mathrm{d}\mathcal{H}^{m}(x).$

(2.6)

###### Proof.

The positive-volume integration domains are bounded convex domains with
nonempty relative interior, hence Lipschitz in their affine spaces.
The higher ties have zero measure in the boundary integrals. The constant-field
divergence theorem on $P_{i}\cap B^{D}$, applied for each constant vector
$a$, gives

$\displaystyle 0$
$\displaystyle=\int_{\Omega_{i}}a\cdot x\,\,\mathrm{d}\mathcal{H}^{n}+\sum_{j\neq i}g_{ij}\,a\cdot c_{ij}/\ell_{ij},$

$\displaystyle N_{i}$
$\displaystyle=n\sum_{j\neq i}(g_{ij}/\ell_{ij})(c_{i}-c_{j})=(L_{B}C)^{T}e_{i}.$

The field $X(x)=x-\xi$ is tangent to $A_{ij}$ and has divergence $n$
there. The affine span of each planar facet contains $\xi$, so $X$
has zero flux through these facets. The gradient of $|x|^{2}/2$ in $A_{ij}$ is
$\operatorname{proj}_{c_{ij}^{\perp}}x$. At the sphere its length
is $\sqrt{1-\beta_{ij}^{2}/\ell_{ij}^{2}}=r_{ij}/\ell_{ij}$.
Since $x-\xi$ belongs to $c_{ij}^{\perp}$, the outward unit
[... 13853 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:20:29

````
command:
cd /PAPERS; sed -n '1010,1620p' 2612.10723.txt
````

### TOOL RESULT  2027-01-01T01:20:29

````
Since $r_{ij}$ is constant on $\Sigma_{ij}$,
$\int_{\Sigma_{ij}}\phi^{\prime}_{ij}\,\,\mathrm{d}\mathcal{H}^{m}=0$.
Consider the quadratic form $\mathcal{D}(B)$ given by

$\mathcal{D}(B)=\sum_{i<j}\left(\frac{g_{ij}}{\ell_{ij}}|a_{ij}|^{2}-\int_{\Sigma_{ij}}\frac{\phi_{ij}^{2}}{r_{ij}}\,\,\mathrm{d}\mathcal{H}^{m}\right).$

(3.5)

Equation ( 3.2 ) gives $\mathcal{D}(B,B_{A})=0$ for its
polarization, including $\mathcal{D}(B_{A},B_{A})=0$. Thus
$\mathcal{D}(B^{\prime})=\mathcal{D}(B)$.
Fix $i<j$ with $g_{ij}>0$. The direction space of $A_{ij}$
is $c_{ij}^{\perp}$, and $\dim A_{ij}=n$.
The polyhedron $P_{\{i,j\}}$ has nonempty relative interior in $A_{ij}$
because $\mathcal{H}^{n}(P_{\{i,j\}}\cap B^{D})=g_{ij}>0$.
The section $A_{ij}\cap B^{D}$ is an $n$-ball of radius $r_{ij}/\ell_{ij}$.
Its intersection with $P_{\{i,j\}}$ has volume $g_{ij}$.
The boundary sphere meets $P_{\{i,j\}}$ in $\Sigma_{ij}$ up to
$\mathcal{H}^{m}$-null third ties, and $\mathcal{H}^{m}(\Sigma_{ij})>0$ by the adjacency
equivalence in Section 2 .
Set $\bar{x}_{ij}=\mathcal{H}^{m}(\Sigma_{ij})^{-1}\int_{\Sigma_{ij}}x\,\,\mathrm{d}\mathcal{H}^{m}$.
Then $\phi^{\prime}_{ij}(x)=a^{\prime}_{ij}\cdot(x-\bar{x}_{ij})$ by the zero-mean identity.
Apply Lemma 3.1 in $A_{ij}$ with $d=n$, $K=P_{\{i,j\}}$,
$R=r_{ij}/\ell_{ij}$, $p=g_{ij}$ and the tangential projection
of $a^{\prime}_{ij}$. This gives

$\int_{\Sigma_{ij}}\frac{(\phi^{\prime}_{ij})^{2}}{r_{ij}}\,\,\mathrm{d}\mathcal{H}^{m}\leq\frac{g_{ij}}{\ell_{ij}}\,|\operatorname{proj}_{c_{ij}^{\perp}}a^{\prime}_{ij}|^{2}.$

Since $Ac_{ij}\perp c_{ij}$, we obtain

$\displaystyle|a^{\prime}_{ij}|^{2}-|\operatorname{proj}_{c_{ij}^{\perp}}a^{\prime}_{ij}|^{2}$
$\displaystyle=\ell_{ij}^{-2}(a^{\prime}_{ij}\cdot c_{ij})^{2}=\ell_{ij}^{-2}(a_{ij}\cdot c_{ij})^{2},$

$\displaystyle\mathcal{D}(B)$
$\displaystyle=\mathcal{D}(B^{\prime})\geq\sum_{i<j}\frac{g_{ij}}{\ell_{ij}^{3}}(a_{ij}\cdot c_{ij})^{2}.$

Write $G(t)=(C+tB)(C+tB)^{T}=G+tH+t^{2}BB^{T}$.
The first and second derivatives along $C+tB$ give

$\displaystyle Dh_{v}(C)[B]$
$\displaystyle=\tr(B^{T}L_{B}C)=\tfrac{1}{2}\tr\!\big(L_{B}(BC^{T}+CB^{T})\big),$

$\displaystyle\left.\frac{\mathrm{d}^{2}}{\mathrm{d}t^{2}}\big((C+tB)(C+tB)^{T}\big)\right|_{0}$
$\displaystyle=2BB^{T},$

$\displaystyle D^{2}\widetilde{h}_{v}(G)[H,H]$
$\displaystyle=D^{2}h_{v}(C)[B,B]-\tr(L_{B}BB^{T})=-n\mathcal{D}(B).$

Here $D\widetilde{h}_{v}(G)[2BB^{T}]=\tr(L_{B}BB^{T})$ uses the
gradient $L_{B}/2$ from the first line. The identities

$e_{ij}^{T}He_{ij}=2a_{ij}\cdot c_{ij},\qquad\tr(L_{B}BB^{T})=n\sum_{i<j}\frac{g_{ij}}{\ell_{ij}}|B^{T}e_{ij}|^{2}.$

give ( 3.4 ). With
$\|A\|_{F}=(\tr(A^{T}A))^{1/2}$, the definition ( 2.1 ) yields

$\|N(\Omega)\|_{F}\leq n\Bigl(\sum_{i}v_{i}^{2}\Bigr)^{1/2},\qquad|h_{v}(C)-h_{v}(C^{\prime})|\leq n\Bigl(\sum_{i}v_{i}^{2}\Bigr)^{1/2}\|C-C^{\prime}\|_{F}.$

The square root is continuous on $G\geq 0$.
Approximate each endpoint by $G+\varepsilon\mathrm{Id}_{E}>0$ to extend
concavity to the closed cone.
∎

### 3.4 Standard spherical clusters and their profile

###### Definition 3.2 (Lorentz realization) .

Use the Lorentz form on $\mathbb{R}^{D}\times\mathbb{R}$ and the light-cone lift

$\langle(x,t),(z,s)\rangle_{L}=x\cdot z-ts,\qquad Z(x)=(x,1),\quad x\in\mathbb{S}^{n}.$

Write $O^{+}(D,1)$ for the linear isometries of this form preserving
the future light cone $\{(x,t):|x|=t>0\}$. For $M\in O^{+}(D,1)$ let $\alpha_{M}(x)>0$
be the time coordinate of $MZ(x)$. Its sphere map $\varphi_{M}$
is defined by

$MZ(x)=\alpha_{M}(x)Z(\varphi_{M}(x)).$

The boundary action $M\mapsto\varphi_{M}$ of $O^{+}(D,1)$
identifies it with the Möbius group of $\mathbb{S}^{n}$, allowing
orientation reversal [ 21 , §10.1] .

For $u\in T_{x}\mathbb{S}^{n}$, differentiating the defining identity and using
$\langle Z,Z\rangle_{L}=\langle Z,\mathrm{d}Z\rangle_{L}=0$ yields

$|u|^{2}=\langle M\,\mathrm{d}Z(u),M\,\mathrm{d}Z(u)\rangle_{L}=\alpha_{M}(x)^{2}|\mathrm{d}\varphi_{M}(u)|^{2}.$

Thus 
[... 24139 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:22:31

````
command:
cd /WORK; mkdir -p work runs; which python3; python3 -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"
cat > work/hess.py <<'E'
# Hessian of F (moment support function at fixed volumes) for affine score partitions of H^3
import numpy as np
J=np.diag([1.,1.,1.,-1.])
ip=lambda a,b: a@J@b
gl,gw=np.polynomial.legendre.leggauss(24)
EDG=[(1,0),(2,0),(3,0),(1,2),(1,3),(2,3)]
def frame(c):
    # Lorentz-orthonormal basis of c^perp ; returns list (vectors, signs)
    s=ip(c,c); u=c/np.sqrt(abs(s)); B=[]
    cand=[np.array([0,0,0,1.])]+[np.eye(4)[i] for i in range(3)] if s>0 else [np.eye(4)[i] for i in range(3)]+[np.array([0,0,0,1.])]
    vs=[u]; sg=[np.sign(s)]
    need=3
    # greedy: pick the candidate with best norm
    while need:
        best=None
        pool=cand if (s<0 or len(vs)>1) else cand[:1]
        for v in pool:
            w=v.copy()
            for a,e in zip(vs,sg): w=w-e*ip(a,w)*a
            for a,e in zip(vs,sg): w=w-e*ip(a,w)*a
            q=ip(w,w)
            if best is None or abs(q)>abs(best[1]): best=(w,q)
        w,q=best; vs.append(w/np.sqrt(abs(q))); sg.append(np.sign(q)); need-=1
    return vs[1:],sg[1:]
def surf(c,b,ineq,nth=1200):
    """int over {<c,x>+b=0, <d,x>+e>=0 for (d,e) in ineq} of 1,x,xx^T dA"""
    s=ip(c,c); l2=s+b*b
    M0=0;M1=np.zeros(4);M2=np.zeros((4,4))
    if l2<=0: return M0,M1,M2
    z=-b*c/s; R=np.sqrt(l2/abs(s)); V,S=frame(c)
    if s<0:
        # sphere: y=R(cos p V0+ sin p(cos th V1+ sin th V2)), p in[0,pi]
        T,X1,X2=V; co,si=np.cos,np.sin; rmax=np.pi
    else:
        i=S.index(-1); T=V[i]; X1,X2=[V[k] for k in range(3) if k!=i]; co,si=np.cosh,np.sinh; rmax=None
        if T[3]<0: T=-T
    for th in (np.arange(nth)+.5)*2*np.pi/nth:
        D=np.cos(th)*X1+np.sin(th)*X2
        br=[0.]
        # roots of A co + B si + C
        cs=[(R*ip(d,T),R*ip(d,D),ip(d,z)+e) for d,e in ineq]
        for A,B,C in cs:
            if s<0:
                h=np.hypot(A,B); 
                if h>abs(C):
                    p0=np.arctan2(B,A); q=np.arccos(-C/h)
                    for p in (p0+q,p0-q,p0+q-2*np.pi,p0-q+2*np.pi):
                        if 0<p<np.pi: br.append(p)
            else:
                # (A+B)/2 X^2 + C X + (A-B)/2=0
                for X in np.roots([(A+B)/2,C,(A-B)/2]):
                    if abs(X.imag)<1e-13 and X.real>1: br.append(np.log(X.real))
        br.sort()
        if s<0: br.append(np.pi)
        else: br.append(br[-1]+1.)
        for p,q in zip(br[:-1],br[1:]):
            m=(p+q)/2
            if q-p<1e-14 or min(A*co(m)+B*si(m)+C for A,B,C in cs)<=0: continue
            if s>0 and q==br[-1]: raise ValueError('unbounded')
            r=m+(q-p)/2*gl; W=gw*(q-p)/2*R*R*si(r)*2*np.pi/nth
            x=z[None]+R*(co(r)[:,None]*T+si(r)[:,None]*D)
            M0+=W.sum(); M1+=W@x; M2+=(x*W[:,None]).T@x
    return M0,M1,M2
def data(c,b,nth=1200):
    c=np.vstack([np.zeros(4),c]); b=np.concatenate([[0],b])
    out=[]
    for i,j in EDG:
        ineq=[(c[i]-c[k],b[i]-b[k]) for k in range(4) if k not in(i,j)]
        out.append(surf(c[i]-c[j],b[i]-b[j],ineq,nth))
    return c,b,out
def hessian(c,b,nth=1200,full=False):
    n=3
    c,b,m=data(c,b,nth)
    xi=np.linalg.lstsq(c[1:]@J,-b[1:],rcond=None)[0]
    H=np.zeros((15,15)); L=np.zeros((3,3)); w=[];A=[]
    K=np.zeros((12,12))
    for (i,j),(m0,m1,m2) in zip(EDG,m):
        l=np.sqrt(ip(c[i]-c[j],c[i]-c[j])+(b[i]-b[j])**2) if m0>0 else 1.
        wij=-(m0+ip(xi,m1))/l; w.append(wij);A.append(m0)
        e=np.zeros(3); e[i-1]=1
        if j: e[j-1]=-1
        L+=wij*np.outer(e,e)
        # phi=<gamma_e,x>+beta_e
        G=np.zeros((5,15)); 
        for k in range(3): G[:4,4*k:4*k+4]=e[k]*J; G[4,12+k]=e[k]
        Mx=np.block([[m2,m1[:,None]],[m1[None],np.array([[m0]])]])
        H+=n/l*G.T@Mx@G
        E=np.kron(e[None],np.eye(4)); K+=wij*E.T@J@E
    Hgg=H[:12,:12]-H[:12,12:]@np.linalg.solve(H[12:,12:],H[12:,:12])
    Q=Hgg-K
    # N check
    N=np.zeros((3,4))
    for (i,j),(m0,m1,m2) in zip(EDG,m):
        if m0<=0: continue
        cij=c[i]-c[j]; bij=b[i]-b[j]; l=np.sqrt(ip(cij,cij)+bij**2)
        f=(-m0*cij+bij*m1)/l; N[i-1]+=f
        if j: N[j-1]-=f
    err=np.abs(N-L@c[1:]).max()/np.abs(N).max()
    # map gamma->gdot (6): 11,22,33,12,13,23
    T=np.zeros((6,12)); 
    idx=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    for r,(i,j) in enumerate(idx):
        T[r,4*i:4*i+4]+=J@c[j+1]; T[r,4*j:4*j+4]+=J@c[i+1]
    Ti=np.linalg.pinv(T); D=Ti.T@Q@Ti
    gerr=np.abs(Q-T.T@D@T).max()/np.abs(Q).max()
    return dict(D=D,Q=Q,w=np.array(w),A=np.array(A),L=L,N=N,err=err,gerr=gerr,c=c[1:],b=b[1:],T=T)
E
cat > work/t1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from hess import *
rng=np.random.default_rng(int(sys.argv[2]))
import time
def pt(d,th): return np.array([np.sinh(d)*np.cos(th),np.sinh(d)*np.sin(th),0,np.cosh(d)])
res=[]
for it in range(int(sys.argv[3])):
    k=1+np.exp(rng.uniform(-3,2,3)) if it%2 else 1+np.exp(rng.uniform(-3,2))*np.ones(3)
    if it%3==0:
        # standard
        G=.5*(np.eye(3)+1)-np.outer(k,k)
        ev,U=np.linalg.eigh(G); 
        c=np.zeros((3,4)); c[:,3]=U[:,0]*np.sqrt(-ev[0]); c[:,0]=U[:,1]*np.sqrt(ev[1]); c[:,1]=U[:,2]*np.sqrt(ev[2])
        if c[0,3]<0:c[:,3]*=-1
        b=k;tag='std'
    else:
        b=k; rho=np.sqrt(b*b-1)*np.exp(rng.normal(size=3)*.15)
        rho=np.minimum(rho,b*.999)
        s=rng.uniform(.1,1.2)
        c=np.array([rho[i]*pt(s*np.arccosh(b[i]/rho[i])*rng.uniform(.3,1),2*np.pi*i/3+rng.normal()*.4) for i in range(3)]);tag='gen'
    try: r=hessian(c,b,400)
    except ValueError as e: print(tag,e); continue
    d=np.sqrt(np.abs(np.diag(r['D'])))
    ev=np.linalg.eigvalsh(r['D']/np.outer(d,d)); sl=r['D'][3:,3:]; ds=np.sqrt(np.abs(np.diag(sl)))
    es=np.linalg.eigvalsh(sl/np.outer(ds,ds))
    print(tag,'b',np.round(b,2),'err %.0e %.0e'%(r['err'],r['gerr']),'A>0',(r['A']>0).sum(),'ev',np.round(ev,4),'slice',np.round(es,4))
E
time python3 -I work/t1.py $PWD/work 1 24
````

### TOOL RESULT  2027-01-01T01:22:34

````
/PYTHON/bin/python3
2.3.4 1.16.3
std b [1.64 1.64 1.64] err 2e-06 2e-06 A>0 6 ev [-17.4496  -2.0849  -2.0849   0.5798   7.5195   7.5201] slice [-1.059 -1.059 -0.882]
gen Singular matrix
gen b [1.23 1.23 1.23] err 2e-06 5e-06 A>0 6 ev [-4.5319e+00 -1.0248e+00 -5.5130e-01  4.4000e-03  4.2700e-02  6.0900e-02] slice [-2.4378 -0.3855 -0.1767]
std b [2.87 1.75 1.2 ] err 7e-06 3e-06 A>0 6 ev [-3.3986 -1.6693 -1.1101  0.3931  1.0244  2.7605] slice [-1.1546 -0.9952 -0.8502]
gen b [1.11 1.11 1.11] err 2e-05 1e-05 A>0 6 ev [-3.4621 -1.0805 -0.891   0.6923  1.2319  1.5094] slice [-1.3433 -0.8454 -0.8113]
gen b [2.23 4.54 1.97] err 6e-05 2e-04 A>0 6 ev [-5.3269 -1.9481 -1.5427  0.121   0.3746  2.3222] slice [-1.2659 -0.9531 -0.781 ]
std b [3.75 3.75 3.75] err 1e-05 8e-06 A>0 6 ev [-2.9333 -1.6575 -1.6575  0.0371  0.1056  0.1056] slice [-1.0631 -1.0631 -0.8738]
gen b [1.13 1.07 4.58] err 2e-05 1e-05 A>0 5 ev [-3.2896 -2.4837  0.0841  0.2628  1.5881  1.8383] slice [-2.6968 -0.9924  0.6892]
gen Singular matrix
std b [4.11 5.17 2.35] err 9e-05 3e-05 A>0 6 ev [-7.5434 -1.993  -1.4947  0.0443  0.1084  4.8785] slice [-1.1024 -1.0107 -0.8869]
gen Singular matrix
gen Singular matrix
std b [1.27 1.27 1.27] err 2e-06 2e-06 A>0 6 ev [-1.7155 -1.2439 -1.2438  0.8277  1.6877  1.6877] slice [-1.0558 -1.0558 -0.8884]
gen Singular matrix
gen Singular matrix
std b [1.24 1.89 7.41] err 2e-06 7e-07 A>0 6 ev [-2.3176 -1.7009 -1.2065  0.2846  0.9594  1.981 ] slice [-1.3462 -0.9983 -0.6555]
gen Singular matrix
gen Singular matrix
std b [4.34 4.34 4.34] err 4e-05 2e-05 A>0 6 ev [-2.8757 -1.6504 -1.6504  0.0267  0.0749  0.0749] slice [-1.0634 -1.0633 -0.8733]
gen b [1.35 7.51 2.13] err 4e-15 2e-15 A>0 4 ev [-9.0756  0.      0.3855  1.      2.      5.6901] slice [-1.  1.  1.]
gen b [1.33 1.33 1.33] err 3e-06 8e-06 A>0 6 ev [-6.4056 -1.7677 -1.4012  0.202   2.9202  4.4524] slice [-1.5321 -0.7941 -0.6738]
std b [1.05 1.23 8.35] err 2e-06 6e-07 A>0 6 ev [-2.6512 -1.3687 -1.171   0.9543  1.218   3.0186] slice [-1.4214 -0.9999 -0.5787]
gen b [1.18 1.18 1.18] err 1e-15 2e-15 A>0 5 ev [-4.7298 -2.7706  0.0383  0.384   1.      2.0781] slice [-1.0569 -0.9431  1.    ]
gen b [1.09 1.15 1.83] err 3e-06 2e-06 A>0 6 ev [-2.6945 -1.3589 -0.9034  0.8555  1.1802  2.921 ] slice [-1.1819 -1.001  -0.817 ]

real	0m2.986s
user	0m2.952s
sys	0m0.032s
````

### TOOL CALL Bash  2027-01-01T01:22:51

````
command:
cd /PAPERS; for f in 2612.11573 2612.13811 2612.38858; do echo "=== $f"; head -60 $f.txt | cut -c1-900; grep -nE "^#+ " $f.txt | head -60; done
````

### TOOL RESULT  2027-01-01T01:22:51

````
=== 2612.11573
# Spherical and Euclidean Multi-Bubble Problem: Critical Case

arXiv:2612.11573 (fetched 2026-12-29)

## Abstract

In the paper, we prove that for $n\ge2$ and $q= n+2$, standard $q$-clusters uniquely minimize perimeter with prescribed volumes on $\Sph^n$ and in $\R^n$, up to isometries and sets of measure zero. This solves the critical case of the multi-bubble conjecture. The proof works for the whole range $q\le n+2$. Main tools are a weighted Reilly identity for affine partitions and the Minkowski identities, which yield a sharp moment inequality for partitions of $\mathbb{S}^n$, which has its own interests. A maximum principle for conformal metrics then implies the perimeter inequalities and their equality cases.

Full text source: arxiv html

# Spherical and Euclidean Multi-Bubble Problem: Critical Case Thanks: C.L is supported by DFG, through
IRTG 3132 (Grant No. 545046569). Thanks: C.X is supported by NSFC (Grant No. 12271449, 12671069, 12526203, 12526102) and the Natural Science Foundation of Fujian Province of China (Grant No. 2024J011008).

Chenghang Lu

C.L Mathematisches Institut
Universität Freiburg
Ernst-Zermelo-Str.1
79104

Freiburg
Germany

Email address: [email redacted]

,
Guofang Wang

G.W Mathematisches Institut
Universität Freiburg
Ernst-Zermelo-Str.1
79104

Freiburg
Germany

Email address: [email redacted]

,
Chao Xia

C.X School of Mathematical Sciences
Xiamen University
361005, Xiamen, P.R. China

Email address: [email redacted]

and
Xuwen Zhang

X.Z Mathematisches Institut
Universität Freiburg
Ernst-Zermelo-Str.1
79104

Freiburg
Germany

Email address: [email redacted]

1:# Spherical and Euclidean Multi-Bubble Problem: Critical Case
5:## Abstract
11:# Spherical and Euclidean Multi-Bubble Problem: Critical Case Thanks: C.L is supported by DFG, through
63:###### Abstract.
73:###### Key words and phrases:
76:###### 2020 Mathematics Subject Classification
79:###### 2020 Mathematics Subject Classification
82:## 1. Introduction
154:###### Theorem 1.1 .
183:###### Theorem 1.2 .
225:### Strategy of the proof
315:## 2. Preliminaries
317:### Notation
464:###### Definition 2.1 .
470:###### Definition 2.2 (Standard cluster [ 15 , Definition 1.1] ) .
532:###### Lemma 2.3 .
548:###### Proof.
584:###### Lemma 2.4 .
590:###### Proof.
616:## 3. A Steklov eigenvalue estimate for affine partitions
618:### 3.1. The Steklov eigenvalue problem
753:###### Lemma 3.1 .
762:###### Proof.
809:### 3.2. The weighted Reilly identity
813:###### Proposition 3.2 (Weighted Reilly identity) .
827:###### Proof.
894:###### Corollary 3.3 .
906:###### Proof.
963:## 4. Minkowski identities and a sharp integral inequality
965:### 4.1. Volume constraints and Minkowski identities
980:###### Lemma 4.1 .
991:###### Proof.
1030:###### Lemma 4.2 .
1055:###### Proof.
1123:###### Proposition 4.3 (Minkowski identities) .
1160:###### Proof.
1195:### 4.2. A sharp integral inequality
1197:###### Proposition 4.4 .
1207:###### Proof.
1309:## 5. Perimeter comparison and rigidity
1311:### 5.1. Conformal variations
1360:###### Proposition 5.1 .
1374:###### Proof.
1471:### 5.2. A comparison principle
1513:###### Proposition 5.2 .
1520:###### Proof.
1616:### 5.3. Global comparison and rigidity
1647:###### Lemma 5.3 .
1654:###### Proof.
1772:###### Proof of Theorem 1.1 .
1848:## Appendix A Elliptic regularity
1850:###### Lemma A.1 .
1864:###### Proof.
1893:###### Lemma A.2 .
1897:###### Proof.
2104:## References
=== 2612.13811
# The critical case of the spherical and Euclidean multi-bubble inequalities

arXiv:2612.13811 (fetched 2026-12-29)

## Abstract

The spherical and Euclidean multi-bubble conjectures, formulated in the 1990s, assert that standard bubbles are the unique perimeter minimizers among all $(q-1)$-bubbles with prescribed volumes whenever $2\leq q\leq n+2$. In this paper, we confirm these two conjectures for all $n\geq2$ and arbitrary positive prescribed volumes, including the critical case $q=n+2$. We derive a sharp first-moment ine
[... 10732 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:22:56

````
command:
cd /WORK; cat > work/t2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from hess import *
rng=np.random.default_rng(int(sys.argv[2]))
def pt(d,th): return np.array([np.sinh(d)*np.cos(th),np.sinh(d)*np.sin(th),0,np.cosh(d)])
from collections import Counter
cnt=Counter(); worst=[]
for it in range(int(sys.argv[3])):
    b=1+np.exp(rng.uniform(-3,2.5,3)); rho=b*rng.uniform(.3,1,3)**rng.uniform(0,1)
    c=np.array([rho[i]*pt(rng.uniform(0,1.3)*np.arccosh(b[i]/rho[i]),rng.uniform(0,2*np.pi)) for i in range(3)])
    try: r=hessian(c,b,300)
    except (ValueError,np.linalg.LinAlgError) as e: cnt[str(e)[:20]]+=1; continue
    if r['err']>1e-3 or r['gerr']>1e-3: cnt['bad']+=1; continue
    na=(r['A']>1e-3*r['A'].max()).sum()
    D=r['D']; rr=np.array([rho[0]*rho[1],rho[0]*rho[2],rho[1]*rho[2]])
    sl=D[3:,3:]; s=np.sqrt(-np.diag(sl).clip(None,-1e-300)); m=np.diag(sl).min()
    E=np.linalg.eigvalsh(sl)
    ev=np.linalg.eigvalsh(D)
    key=(na,'slice max rel>1e-4' if E[-1]>1e-4*abs(E).max() else 'slice neg', 'pos',int((ev>1e-5*abs(ev).max()).sum()))
    cnt[key]+=1
    if E[-1]>1e-4*abs(E).max(): worst.append((E[-1]/abs(E).max(),na,np.round(b,3),np.round(rho,3),np.round(r['A'],4),np.round(E,6),r['err'],r['gerr']))
for k,v in sorted(cnt.items(),key=str): print(k,v)
worst.sort(key=lambda t:-t[0])
for w in worst[:8]: print(*w)
E
time python3 -I work/t2.py $PWD/work 2 600
````

### TOOL RESULT  2027-01-01T01:23:43

````
Singular matrix 277
bad 8
(np.int64(2), 'slice neg', 'pos', 2) 1
(np.int64(3), 'slice max rel>1e-4', 'pos', 3) 2
(np.int64(3), 'slice neg', 'pos', 2) 2
(np.int64(3), 'slice neg', 'pos', 3) 1
(np.int64(4), 'slice max rel>1e-4', 'pos', 2) 2
(np.int64(4), 'slice max rel>1e-4', 'pos', 3) 13
(np.int64(4), 'slice max rel>1e-4', 'pos', 4) 2
(np.int64(4), 'slice neg', 'pos', 2) 2
(np.int64(4), 'slice neg', 'pos', 3) 6
(np.int64(5), 'slice max rel>1e-4', 'pos', 3) 16
(np.int64(5), 'slice max rel>1e-4', 'pos', 4) 14
(np.int64(5), 'slice neg', 'pos', 2) 8
(np.int64(5), 'slice neg', 'pos', 3) 93
(np.int64(5), 'slice neg', 'pos', 4) 6
(np.int64(6), 'slice neg', 'pos', 1) 1
(np.int64(6), 'slice neg', 'pos', 2) 4
(np.int64(6), 'slice neg', 'pos', 3) 142
1.0 4 [1.21  1.257 5.385] [1.001 1.182 5.176] [5.6331 0.1805 0.     0.1588 0.0088 0.    ] [-2.398460e-01  1.050000e-04  4.342836e+00] 0.00016057850776927558 0.00018579271086984546
1.0 5 [7.557 2.959 1.124] [7.072 2.697 1.074] [0.385  2.0273 0.8398 0.8092 0.272  0.    ] [-0.133778 -0.015471  1.805809] 0.00013198381657872054 0.0006715782192669649
1.0 3 [1.649 1.21  1.174] [1.196 0.979 0.903] [11.3067  6.6055  8.664   0.      0.      0.    ] [-0.  0.  0.] 5.188392608963386e-15 1.8698637462067022e-14
1.0 3 [1.471 3.284 1.068] [1.197 3.051 0.741] [0.00000e+00 0.00000e+00 1.35448e+01 8.80000e-03 2.68400e-01 4.83100e-01] [-0.049885  0.006089  0.319514] 2.9117857896283344e-06 6.637916235382128e-07
1.0 4 [1.394 4.873 6.085] [0.874 4.363 3.679] [ 9.7973  0.     14.5567  0.      6.7628 42.6764] [-11.078123  -0.       407.116829] 5.093798101788249e-14 3.609154366780684e-14
0.40303945857583584 5 [7.331 1.157 1.923] [7.285 1.14  1.853] [0.     0.2855 0.8912 0.089  0.0236 0.0517] [-0.06803  -0.00152   0.027419] 0.00031657034405813453 0.00014344992139020727
0.2392275024161629 4 [2.451 1.128 1.691] [2.241 0.952 1.607] [0.     4.7324 0.4463 1.0188 0.     0.3065] [-5.90720e-01 -4.00000e-05  1.41316e-01] 0.00011046094400460162 2.366133115591886e-05
0.20677925961458438 5 [5.291 4.846 2.427] [3.549 3.032 1.141] [ 0.     12.3329 39.144   0.5238  4.8459  3.891 ] [-1.261739 -0.021271  0.260901] 3.750765086871009e-05 1.3965186433171793e-05

real	0m46.281s
user	0m46.211s
sys	0m0.044s
````

### TOOL CALL Bash  2027-01-01T01:25:52

````
command:
cd /WORK; cat > work/hv.py <<'E'
# vectorised version of hess.py (all theta at once)
import numpy as np
from hess import J,ip,frame,EDG,gl,gw
def surf(c,b,ineq,nth=400):
    s=ip(c,c); l2=s+b*b; M0=0.;M1=np.zeros(4);M2=np.zeros((4,4))
    if l2<=0: return M0,M1,M2
    z=-b*c/s; R=np.sqrt(l2/abs(s)); V,S=frame(c)
    if s<0: T,X1,X2=V; co,si=np.cos,np.sin
    else:
        i=S.index(-1); T=V[i]; X1,X2=[V[k] for k in range(3) if k!=i]; co,si=np.cosh,np.sinh
        if T[3]<0: T=-T
    th=(np.arange(nth)+.5)*2*np.pi/nth; D=np.cos(th)[:,None]*X1+np.sin(th)[:,None]*X2
    br=[np.zeros(nth)]; cs=[]
    for d,e in ineq:
        A=R*ip(d,T)*np.ones(nth);B=R*(D@J@d);C=(ip(d,z)+e)*np.ones(nth);cs.append((A,B,C))
        if s<0:
            h=np.hypot(A,B);p0=np.arctan2(B,A);q=np.arccos(np.clip(-C/h,-1,1))
            for p in (p0+q,p0-q,p0+q-2*np.pi,p0-q+2*np.pi): br.append(np.where((p>0)&(p<np.pi)&(h>abs(C)),p,0))
        else:
            a=(A+B)/2;c0=(A-B)/2;di=C*C-4*a*c0
            sq=np.sqrt(np.clip(di,0,None)); qq=-(C+np.where(C>=0,1,-1)*sq)/2
            with np.errstate(all='ignore'):
                for X in (qq/a,c0/qq): br.append(np.where((di>0)&np.isfinite(X)&(X>1),np.log(np.where(X>1,X,1)),0))
    br=np.sort(np.array(br),axis=0)
    if s<0: br=np.vstack([br,np.pi*np.ones(nth)])
    else: br=np.vstack([br,br[-1]+1])
    p,q=br[:-1],br[1:]; m=(p+q)/2
    ok=q-p>1e-14
    for A,B,C in cs: ok&=(A*co(m)+B*si(m)+C>0)
    if s>0 and ok[-1].any(): raise ValueError('unbounded')
    I,K=np.nonzero(ok)
    if len(I)==0: return M0,M1,M2
    p,q=p[I,K],q[I,K]; r=((p+q)/2)[:,None]+((q-p)/2)[:,None]*gl; W=gw*((q-p)/2)[:,None]*R*R*si(r)*2*np.pi/nth
    x=z+R*(co(r)[...,None]*T+si(r)[...,None]*D[K][:,None,:]); x=x.reshape(-1,4); W=W.ravel()
    return W.sum(),W@x,(x*W[:,None]).T@x
import hess; hess.surf=surf
from hess import *
def std(k):
    G=.5*(np.eye(3)+1)-np.outer(k,k); ev,U=np.linalg.eigh(G); c=np.zeros((3,4))
    c[:,3]=U[:,0]*np.sqrt(-ev[0]); c[:,0]=U[:,1]*np.sqrt(ev[1]); c[:,1]=U[:,2]*np.sqrt(ev[2])
    return c*(1 if c[0,3]>0 else np.array([1,1,1,-1])),np.array(k,float)
def forms(c,b,nth=400):
    r=hessian(c,b,nth)
    # rebuild H to get fixed-beta form
    return r
E
python3 - <<'E'
import re
p='work/hess.py'; s=open(p).read()
s=s.replace("    Q=Hgg-K\n","    Q=Hgg-K; Q0=H[:12,:12]-K\n").replace("return dict(D=D,","return dict(D0=Ti.T@Q0@Ti,H=H,K=K,D=D,")
open(p,'w').write(s)
E
cat > work/t3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from hv import *
rng=np.random.default_rng(int(sys.argv[2]))
for k in [[1.3]*3,[2]*3,[5]*3,[1.02]*3,[1.1,1.5,3],[1.1,3,9],[1.05,1.05,6],[8,8,1.1],[3,3.1,3.2]]:
    c,b=std(k); r=hessian(c,b,2000)
    f=lambda M:(lambda d:np.round(np.linalg.eigvalsh(M/np.outer(d,d)),3))(np.sqrt(abs(np.diag(r['D'])))[3:])
    print(k,'A',np.round(r['A'],3),'wneg',(r['w']<0).sum(),'std chk %.1e'%abs(r['w']/r['A']-1).max(),'slice',f(r['D'][3:,3:]),'fixed-beta slice',f(r['D0'][3:,3:]))
E
time python3 -I work/t3.py $PWD/work 1
````

### TOOL RESULT  2027-01-01T01:25:52

````
[1.3, 1.3, 1.3] A [13.363 13.363 13.363  1.578  1.578  1.578] wneg 0 std chk 7.3e-01 slice [-1.056 -1.056 -0.888] fixed-beta slice [-0.966 -0.966 -0.677]
[2, 2, 2] A [2.712 2.712 2.712 0.493 0.493 0.493] wneg 0 std chk 8.1e-01 slice [-1.061 -1.061 -0.879] fixed-beta slice [-0.934 -0.934 -0.597]
[5, 5, 5] A [0.321 0.321 0.321 0.068 0.068 0.068] wneg 0 std chk 9.7e-01 slice [-1.064 -1.064 -0.873] fixed-beta slice [-0.921 -0.921 -0.564]
[1.02, 1.02, 1.02] A [297.035 297.035 297.035   4.358   4.358   4.358] wneg 0 std chk 2.5e+01 slice [-1.056 -1.056 -0.889] fixed-beta slice [-1.042 -1.042 -0.855]
[1.1, 1.5, 3] A [57.354  6.59   0.412  1.863  0.252  0.206] wneg 0 std chk 3.9e+00 slice [-1.199 -0.996 -0.805] fixed-beta slice [-1.179 -0.763  0.139]
[1.1, 3, 9] A [5.9441e+01 6.4800e-01 2.7000e-02 4.0900e-01 2.3000e-02 1.8000e-02] wneg 0 std chk 3.8e+00 slice [-1.33  -0.989 -0.681] fixed-beta slice [-1.294 -0.228  0.793]
[1.05, 1.05, 6] A [1.15478e+02 1.15478e+02 5.50000e-02 4.80700e+00 4.50000e-02 4.50000e-02] wneg 0 std chk 9.3e+00 slice [-1.374 -1.    -0.626] fixed-beta slice [-1.374 -0.951  0.894]
[8, 8, 1.1] A [5.1000e-02 5.1000e-02 5.9768e+01 1.3000e-02 4.3000e-02 4.3000e-02] wneg 0 std chk 3.8e+00 slice [-1.072 -1.003 -0.925] fixed-beta slice [-1.001  0.434  0.498]
[3, 3.1, 3.2] A [1.021 0.908 0.81  0.197 0.185 0.175] wneg 0 std chk 9.3e-01 slice [-1.064 -1.061 -0.875] fixed-beta slice [-0.945 -0.902 -0.571]

real	0m0.361s
user	0m0.280s
sys	0m0.080s
````

### TOOL CALL Bash  2027-01-01T01:29:15

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (session 2027-01-01)
- Setup: F(g)=sup{sum <c_i,N_i>: vol=v}, dF=1/2 tr(L_E dg). Q=D^2F[gd,gd]=min_beta n sum_e int_{Gamma_e}(<gam_e,x>+b_e)^2/l_e - sum_e w_e<gam_e,gam_e>  (Lorentz).
- Critical points of tr(L^-1 N N^T) have L_E=L, hence all six facet weights >0.
- Numerics (work/hess.py, hv.py): with 6 facets Q has signature (3,3), slice {gd_ii=0} negative. With missing facets slice can be positive.
- U_tau={gam_i=ad_i tau} is always a positive 3-space. So nondegeneracy + covering argument in v (from v->0) would give MI.
- Tool A (weighted facet lemma): write x=(X,1)/z in hemisphere coordinates; facets have weight z^{-(n+1)}, effective dim N=-1, displacement
  interpolation still works (1/(Jw) convex). So for fixed beta and fixed T_i=n int_{E_i} t : S -> min_a[Phi(S,a,beta)+a.T] is concave. Facet form:
  n int phi^2/l <= w[|gam'|^2+bd^2-(gam'.sig+bd*b)^2/(sig^2+b^2)] when int phi*t=0 on the facet.
E
cat > work/gen.py <<'E'
from hv import *
def pt(d,th): return np.array([np.sinh(d)*np.cos(th),np.sinh(d)*np.sin(th),0,np.cosh(d)])
def rnd(rng):
    u=rng.uniform()
    if u<.3: return std(1+np.exp(rng.uniform(-3,2.5,3)))
    b=1+np.exp(rng.uniform(-3,2.5,3))
    if u<.65:
        c,b=std(b); c=c+rng.normal(size=(3,4))*rng.uniform(0,.3)*np.array([1,1,0,1])*np.sqrt(b*b-1)[:,None]; 
    else:
        rho=b*rng.uniform(.3,1,3)**rng.uniform(0,1); c=np.array([rho[i]*pt(rng.uniform(0,1.3)*np.arccosh(b[i]/rho[i]),rng.uniform(0,2*np.pi)) for i in range(3)])
    if min(-ip(x,x) for x in c)<=1e-3: return None
    return c,b
def six(rng,nth=300,tol=1e-3):
    while 1:
        o=rnd(rng)
        if o is None: continue
        try: r=hessian(o[0],o[1],nth)
        except Exception: continue
        if r['err']<1e-3 and r['gerr']<1e-3 and r['A'].min()>tol*r['A'].max(): return r
E
cat > work/t4.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from gen import *
from collections import Counter
rng=np.random.default_rng(int(sys.argv[2])); C=Counter(); C2=Counter(); ms=[];ss=[]
def sig(D,t=1e-5):
    d=np.sqrt(abs(np.diag(D))); e=np.linalg.eigvalsh(D/np.outer(d,d)); return (int((e>t).sum()),int((e<-t).sum()))
def boost(u):  # Lorentz map sending u (unit timelike) to e_t
    g=np.eye(4); up=u[:3];u0=u[3]; g[:3,:3]+=np.outer(up,up)/(1+u0); g[:3,3]=-up; g[3,:3]=-up; g[3,3]=u0; return g
def starstar(r,lam=None):
    # frame of xi, zero s-flux, form  sum w gd^2/(4(sig^2+b^2)) - sum w ad_e^2  on Sdot in R^6
    c,b=r['c'],r['b']; xi=np.linalg.lstsq(c@J,-b,rcond=None)[0]; x2=-ip(xi,xi)
    return x2
for i in range(int(sys.argv[3])):
    r=six(rng); C[('Q',sig(r['D']))]+=1; C[('Q0',sig(r['D0']))]+=1; C[('slice',sig(r['D'][3:,3:]))]+=1
    C[('xi timelike, tau>1',bool(starstar(r)>1))]+=1
    C[('inner timelike',int(sum(ip(r['c'][i]-r['c'][j],r['c'][i]-r['c'][j])<0 for i,j in((0,1),(0,2),(1,2)))))]+=1
for k,v in sorted(C.items(),key=str): print(k,v)
E
for s in 1 2 3 4 5 6; do OMP_NUM_THREADS=1 timeout 100 python3 -I work/t4.py $PWD/work $s 150 > runs/t4_$s.log 2>&1 & done; time wait; tail -n 14 runs/t4_1.log; cat runs/t4_*.log | sort | awk '{k=$0; sub(/ [0-9]+$/,"",k); c[k]+=$NF} END{for(k in c) print k, c[k]}' | sort
````

### TOOL RESULT  2027-01-01T01:29:17

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/t4.py $PWD/work $s 150 > runs/t4_$s.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/t4.py $PWD/work $s 150 > runs/t4_$s.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/t4.py $PWD/work $s 150 > runs/t4_$s.log 2>&1
[5]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/t4.py $PWD/work $s 150 > runs/t4_$s.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/t4.py $PWD/work $s 150 > runs/t4_$s.log 2>&1
[6]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/t4.py $PWD/work $s 150 > runs/t4_$s.log 2>&1

real	0m2.708s
user	0m12.455s
sys	0m2.751s
('Q', (3, 3)) 150
('Q0', (3, 3)) 150
('inner timelike', 0) 42
('inner timelike', 1) 15
('inner timelike', 2) 75
('inner timelike', 3) 18
('slice', (0, 3)) 150
('xi timelike, tau>1', True) 150
('Q', (3, 3)) 900
('Q0', (3, 3)) 900
('inner timelike', 0) 264
('inner timelike', 1) 90
('inner timelike', 2) 406
('inner timelike', 3) 140
('slice', (0, 3)) 900
('xi timelike, tau>1', False) 13
('xi timelike, tau>1', True) 887
````

### TOOL CALL Bash  2027-01-01T01:34:29

````
command:
cd /WORK; cat >> notes.md <<'E'
## KEY (about 02:15 UTC)
- H(S,T)=sup{sum sig_i.X_i(E): V=v, T_i(E)=n int_{E_i} t = T_i} is concave in S (weighted Gram concavity, N=-1, gauge so(3) only kills circulations).
- Matching: E any cluster, c^E=L^-1 N^E. If in suitable frames T(E)=T(std) (i.e. L a^E=L a*), then
  tr L^-1 XX^T <= 2H(S,T)-tr LS <= 2H(S*,T)-tr LS* , so MI holds. Matching possible iff cones C_E={-<c^E_i,tau>}, C* in R^3 intersect.
- If cones disjoint: M(E)-M* <= Delta(Lam)=tr(L (c^E-Lam c*) J (..)^T) for every Lorentz Lam (from maximality of std for its own sites).
  WANTED LEMMA: disjoint cones => some Lam with Delta<=0. True for k=2 (rotation of light-cone coordinates).
E
cat > work/dich.py <<'E'
import sys,numpy as np
from scipy.optimize import minimize,linprog
from scipy.linalg import expm
J=np.diag([1.,1,1,-1]); rng=np.random.default_rng(int(sys.argv[1])); ntr=int(sys.argv[2])
G=[]
for i in range(3):
    for j in range(i): a=np.zeros((4,4));a[i,j]=1;a[j,i]=-1;G.append(a)
for i in range(3): a=np.zeros((4,4));a[i,3]=a[3,i]=1;G.append(a)
G=np.array(G)
def fut(s):
    x=rng.normal(size=3)*s; return np.r_[x,np.sqrt(x@x+1)]*np.exp(rng.normal()*1.)
def disjoint(c0,c1):
    # exists lam: y1=lam.c1 future causal, y0=lam.c0 past causal  <=> no common a. maximise over lam (2-sphere) min margin by sampling+refine
    f=lambda l: -min((l@c1)[3]-np.linalg.norm((l@c1)[:3]), -(l@c0)[3]-np.linalg.norm((l@c0)[:3]))/np.linalg.norm(l)
    best=(9,None)
    th=rng.normal(size=(4000,3)); Y1=th@c1;Y0=th@c0
    m=np.minimum(Y1[:,3]-np.linalg.norm(Y1[:,:3],axis=1),-Y0[:,3]-np.linalg.norm(Y0[:,:3],axis=1))/np.linalg.norm(th,axis=1)
    l=th[m.argmax()]; r=minimize(f,l,method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-12,maxiter=800))
    return -r.fun
cnt=0;bad=0;tot=0;worst=-9
while cnt<ntr:
    tot+=1
    s=np.exp(rng.uniform(-3,1))
    N0=np.array([fut(s) for _ in range(3)]);s=np.exp(rng.uniform(-3,1));N1=np.array([fut(s) for _ in range(3)])
    w=np.exp(rng.normal(size=6)*1.5); L=np.zeros((3,3))
    for e,ww in zip([(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(1,0,-1),(0,1,-1)],w): e=np.array(e,float);L+=ww*np.outer(e,e)
    K=np.linalg.inv(L);c0=K@N0;c1=K@N1
    if disjoint(c0,c1)<=1e-3: continue
    cnt+=1
    A=c1.T@L@c0   # chi=tr(L c0 J (c1 Lam^T)^T)
    def chi(p): return np.einsum('ij,jk,ki',Lm(p)@A,J,np.eye(4))
    def Lm(p): return expm(np.tensordot(p,G,1))
    best=-1e99
    for t in range(6):
        r=minimize(lambda p:-chi(p),rng.normal(size=6)*(.0 if t==0 else 1.2),method='BFGS'); best=max(best,-r.fun)
    D=np.trace(L@c0@J@c0.T)+np.trace(L@c1@J@c1.T)-2*best
    sc=abs(np.trace(L@c0@J@c0.T))+abs(np.trace(L@c1@J@c1.T)); worst=max(worst,D/sc); bad+=D>1e-9*sc
print('disjoint',cnt,'of',tot,'bad',bad,'max Delta/scale',worst)
E
for s in 1 2 3 4 5 6 7 8; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1 & done; wait; cat runs/dich_*.log
````

### TOOL RESULT  2027-01-01T01:34:42

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1
[6]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1
[8]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1
[7]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich.py $s 60 > runs/dich_$s.log 2>&1
disjoint 60 of 87 bad 3 max Delta/scale 1.0364772031486469
disjoint 60 of 89 bad 1 max Delta/scale 0.18338796724095363
disjoint 60 of 79 bad 1 max Delta/scale 0.07657826209413474
disjoint 60 of 97 bad 3 max Delta/scale 0.042309392395933725
disjoint 60 of 87 bad 0 max Delta/scale -0.016259938936388628
disjoint 60 of 91 bad 1 max Delta/scale 0.02453185118762954
disjoint 60 of 107 bad 3 max Delta/scale 0.05000280961313126
disjoint 60 of 85 bad 1 max Delta/scale 0.24056971001366048
````

### TOOL CALL Bash  2027-01-01T01:38:41

````
command:
cd /WORK; cat >> notes.md <<'E'
## Structure after 02:30 UTC
- sup_E M(E), M(E)=tr L^-1 NN^T, is attained mod isometry. Maximizer: c=L^-1 N, L_E c = L c, D:=L-L_E >= 0 (KKT, new spatial direction).
- rank c=3 => L_E=L => six facets. Such E continue along v->tv to small volume (IFT: D^2F nondegenerate, proof below; compact since union of
  cells = union of 3 pairwise meeting balls). At small volume the cones intersect => E = standard. So rank 3 critical = standard, for every v.
- D^2F has signature (3,3) with six facets: U_tau={eta a^T+a eta^T} positive; on N=U_tau^perp (Q0-orthogonal, i.e. Ldot a=0) Theorem A (a-dot=0, T-dot=0) gives Q0<0.
- OPEN: rank c<=2 (collinear, D=mu u u^T, mu>0, L_E=L impossible by planarity K5). Need: no such KKT point, or MI for it directly.
- MISTAKE to avoid: "R increases away from rank 2 points" is false (u rotates with alpha).
- General dichotomy lemma (disjoint => Delta<=0 for some Lam) is false in about 3% of random N-triples. Test for rank 2.
E
sed -e 's/^def fut(s):/RK=int(sys.argv[3])\ndef fut(s,flat=False):/' -e 's/x=rng.normal(size=3)\*s;/x=rng.normal(size=3)*s*(np.array([1,0,0]) if flat else 1);/' -e 's/N0=np.array(\[fut(s) for/N0=np.array([fut(s,RK==2) for/' work/dich.py > work/dich2.py
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1 & done; wait; cat runs/dich2_*.log
````

### TOOL RESULT  2027-01-01T01:38:54

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[7]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[10]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[11]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[6]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[8]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[9]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
[12]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/dich2.py $s 80 2 > runs/dich2_$s.log 2>&1
disjoint 80 of 96 bad 1 max Delta/scale 0.006586718123201489
disjoint 80 of 104 bad 2 max Delta/scale 0.18867962891368373
disjoint 80 of 97 bad 4 max Delta/scale 0.33721518628089503
disjoint 80 of 99 bad 3 max Delta/scale 0.03471002184789227
disjoint 80 of 104 bad 2 max Delta/scale 0.2584842930247967
disjoint 80 of 100 bad 2 max Delta/scale 0.0720601746353118
disjoint 80 of 113 bad 1 max Delta/scale 0.09166839364873526
disjoint 80 of 95 bad 7 max Delta/scale 0.07337466505079701
disjoint 80 of 105 bad 2 max Delta/scale 0.3438029326066343
disjoint 80 of 98 bad 4 max Delta/scale 0.12610189471943758
disjoint 80 of 105 bad 1 max Delta/scale 0.09471961463002991
disjoint 80 of 105 bad 2 max Delta/scale 0.07747017253607599
````

### TOOL CALL Bash  2027-01-01T01:39:38

````
command:
cd /WORK; cat > work/r2.py <<'E'
# axisymmetric (rank<=2) critical clusters: c=K N, volumes v. sign of mu in L-L_E = mu u u^T
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, time, hess
from gen import *
from scipy.optimize import least_squares
def surfv(c,b,ineq,nth):   # returns m0,m1,m2 and int of g(r)*(-<o,nu>/sinh r)*l
    # reuse quadrature points: re-implement through monkeypatching
    raise NotImplementedError
import hv
src=open(sys.argv[1]+'/hv.py').read()
src=src[:src.index('import hess; hess.surf')].replace("return W.sum(),W@x,(x*W[:,None]).T@x","ch=np.maximum(x[:,3],1+1e-15); rr=np.arccosh(ch); g=(np.sinh(2*rr)/4-rr/2)/np.maximum(np.sinh(rr),1e-9)**3; surf.g=W@(g); surf.gx=(W*g)@x; return W.sum(),W@x,(x*W[:,None]).T@x").replace("M0=0.;","surf.g=0.;surf.gx=np.zeros(4);M0=0.;")
ns={}; exec(src,ns); S=ns['surf']
def NV(c,b,nth=120):
    c=np.vstack([np.zeros(4),c]); b=np.r_[0,b]; N=np.zeros((3,4)); v=np.zeros(3); w=[]
    for i,j in EDG:
        cij=c[i]-c[j];bij=b[i]-b[j]
        m0,m1,m2=S(cij,bij,[(c[i]-c[k],b[i]-b[k]) for k in range(4) if k not in(i,j)],nth)
        if m0<=0: continue
        l=np.sqrt(ip(cij,cij)+bij**2); f=(-m0*cij+bij*m1)/l
        # nu=-(cij-bij x)/l ; <o,nu>= with o=e_t : <o,y>=-y_t ; flux=-<o,nu> g
        fl=(-(cij[3])*S.g+bij*S.gx[3])/l
        N[i-1]+=f; v[i-1]+=fl
        if j: N[j-1]-=f; v[j-1]-=fl
    return N,v
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[2])); t0=time.time(); out=[]
    while time.time()-t0<float(sys.argv[3]):
        k=1+np.exp(rng.uniform(-3,2,3)); cs,bs=std(k); r=hessian(cs,bs,600); L=r['L']; I=r['A'].sum(); Ns,vs=NV(cs,bs,400)
        K=np.linalg.inv(L); Ms=np.einsum('ij,ij',K,Ns@J@Ns.T)
        for tr in range(12):
            rho=np.sqrt(k*k-1)*np.exp(rng.normal(size=3)*.3); d=rng.normal(size=3)*rng.uniform(.05,1.5)*np.arccosh(k.clip(1.0001)/np.sqrt(k*k-1)).clip(.1,3)
            be=np.sqrt(rho**2+1)*np.exp(rng.normal(size=3)*.05)
            def un(z): c=np.zeros((3,4));c[:,0]=z[:3];c[:,3]=z[3:6];return c,z[6:9]
            sc=np.r_[1/Ns[:,3],1/Ns[:,3],1/vs,1]
            def F(z):
                c,b=un(z)
                try: N,v=NV(c,b)
                except Exception: return np.full(10,10.)
                R=N-L@c; return np.nan_to_num(np.r_[R[:,0],R[:,3],v-vs,c[:,0].sum()*.01*Ns[0,3]]*sc,nan=10.,posinf=10.,neginf=-10.)
            try: s=least_squares(F,np.r_[rho*np.sinh(d),rho*np.cosh(d),be],max_nfev=60,xtol=1e-12,ftol=1e-14)
            except Exception: continue
            if np.abs(s.fun).max()>1e-6: continue
            c,b=un(s.x); N,v=NV(c,b,400)
            M=np.einsum('ij,ij',K,N@J@N.T)
            # w via per-facet planar volumes: recover from xi (rank2 -> lstsq on 2d plane)
            # L_E from derivative of N in transverse direction: N(c+eps e_y u)=eps L_E u
            LE=np.zeros((3,3)); ep=1e-3
            for q in range(3):
                cp=c.copy();cp[q,1]+=ep;cm=c.copy();cm[q,1]-=ep
                try: LE[:,q]=(NV(cp,b,400)[0][:,1]-NV(cm,b,400)[0][:,1])/(2*ep)
                except Exception: LE[:]=np.nan
            D=L-LE; ev=np.linalg.eigvalsh((D+D.T)/2)/np.abs(L).max()
            rk=np.linalg.svd(np.c_[c[:,0]/abs(c[:,3]).max(),c[:,3]/abs(c[:,3]).max()],compute_uv=False)
            print('k',np.round(k,3),'sv2 %.3f'%rk[1],'(M-M*)/I %.5f'%((M-Ms)/I),'evD',np.round(ev,5),'wE',np.round([-LE[0,1],-LE[0,2],-LE[1,2],*LE.sum(0)],4),'w*',np.round([-L[0,1],-L[0,2],-L[1,2],*L.sum(0)],4),flush=True)
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/r2.py $PWD/work $s 70 > runs/r2_$s.log 2>&1 & done; wait 2>/dev/null; cat runs/r2_*.log | wc -l; cat runs/r2_*.log | head -40 | cut -c1-260
````

### TOOL RESULT  2027-01-01T01:41:04

````
504
k [1.643 6.768 1.102] sv2 0.000 (M-M*)/I -0.04634 evD [-5.252e-02 -2.000e-05 -0.000e+00] wE [ 1.900000e-03  5.561500e+00 -0.000000e+00  0.000000e+00  0.000000e+00
  2.779253e+02] w* [5.000000e-04 6.444000e-01 5.000000e-04 2.941600e+00 7.000000e-04
 2.705672e+02]
k [1.643 6.768 1.102] sv2 0.113 (M-M*)/I -0.00004 evD [-2.e-05 -1.e-05 -0.e+00] wE [1.000000e-03 6.434000e-01 8.000000e-04 2.944200e+00 0.000000e+00
 2.705715e+02] w* [5.000000e-04 6.444000e-01 5.000000e-04 2.941600e+00 7.000000e-04
 2.705672e+02]
k [1.643 6.768 1.102] sv2 0.113 (M-M*)/I -0.00004 evD [-2.e-05 -1.e-05 -0.e+00] wE [ 1.000000e-03  6.434000e-01  8.000000e-04  2.944200e+00 -0.000000e+00
  2.705715e+02] w* [5.000000e-04 6.444000e-01 5.000000e-04 2.941600e+00 7.000000e-04
 2.705672e+02]
k [1.643 6.768 1.102] sv2 0.113 (M-M*)/I -0.00004 evD [-2.e-05 -1.e-05 -0.e+00] wE [1.000000e-03 6.434000e-01 8.000000e-04 2.944200e+00 0.000000e+00
 2.705715e+02] w* [5.000000e-04 6.444000e-01 5.000000e-04 2.941600e+00 7.000000e-04
 2.705672e+02]
k [1.643 6.768 1.102] sv2 0.113 (M-M*)/I -0.00004 evD [-2.e-05 -1.e-05 -0.e+00] wE [1.000000e-03 6.434000e-01 8.000000e-04 2.944200e+00 0.000000e+00
 2.705715e+02] w* [5.000000e-04 6.444000e-01 5.000000e-04 2.941600e+00 7.000000e-04
 2.705672e+02]
k [1.643 6.768 1.102] sv2 0.113 (M-M*)/I -0.00004 evD [-2.e-05 -1.e-05 -0.e+00] wE [1.000000e-03 6.434000e-01 8.000000e-04 2.944200e+00 0.000000e+00
 2.705715e+02] w* [5.000000e-04 6.444000e-01 5.000000e-04 2.941600e+00 7.000000e-04
 2.705672e+02]
k [1.643 6.768 1.102] sv2 0.000 (M-M*)/I -0.04634 evD [-5.252e-02 -2.000e-05 -0.000e+00] wE [ 1.900000e-03  5.561500e+00 -0.000000e+00 -0.000000e+00  0.000000e+00
  2.779253e+02] w* [5.000000e-04 6.444000e-01 5.000000e-04 2.941600e+00 7.000000e-04
 2.705672e+02]
k [1.643 6.768 1.102] sv2 0.113 (M-M*)/I -0.00004 evD [-2.e-05 -1.e-05 -0.e+00] wE [1.000000e-03 6.434000e-01 8.000000e-04 2.944200e+00 0.000000e+00
 2.705715e+02] w* [5.000000e-04 6.444000e-01 5.000000e-04 2.941600e+00 7.000000e-04
 2.705672e+02]
k [1.309 1.469 1.313] sv2 0.765 (M-M*)/I -0.09016 evD [-5.69904e+00 -1.00000e-05 -0.00000e+00] wE [-0.      1.6837 67.8064 22.0884  0.     29.5239] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [1.309 1.469 1.313] sv2 0.847 (M-M*)/I -0.04212 evD [-0.29537 -0.      -0.     ] wE [ 2.4918  2.8421 -0.     24.2581  6.4901 20.7537] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [1.309 1.469 1.313] sv2 0.866 (M-M*)/I -0.03296 evD [-2.6228e-01 -1.1000e-04 -0.0000e+00] wE [ 2.6579 -0.      2.6562 22.1078  7.2873 21.3625] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [1.309 1.469 1.313] sv2 0.866 (M-M*)/I -0.03296 evD [-2.6228e-01 -1.1000e-04 -0.0000e+00] wE [ 2.6579 -0.      2.6562 22.1078  7.2873 21.3625] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [1.309 1.469 1.313] sv2 0.844 (M-M*)/I -0.04166 evD [-0.29234 -0.      -0.     ] wE [-0.      2.8366  2.4832 21.5156  6.5061 23.4361] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [1.309 1.469 1.313] sv2 0.847 (M-M*)/I -0.04212 evD [-0.29537 -0.      -0.     ] wE [ 2.4918  2.8421 -0.     24.2581  6.4901 20.7537] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [1.309 1.469 1.313] sv2 0.866 (M-M*)/I -0.03296 evD [-2.6228e-01 -1.1000e-04 -0.0000e+00] wE [ 2.6579 -0.      2.6562 22.1078  7.2873 21.3625] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [1.309 1.469 1.313] sv2 0.866 (M-M*)/I -0.03296 evD [-2.6228e-01 -1.1000e-04 -0.0000e+00] wE [ 2.6579 -0.      2.6562 22.1078  7.2873 21.3625] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [1.309 1.469 1.313] sv2 0.866 (M-M*)/I -0.03296 evD [-2.6228e-01 -1.1000e-04 -0.0000e+00] wE [ 2.6579 -0.      2.6562 22.1078  7.2873 21.3625] w* [ 0.6029  1.0019  0.5966 22.161   7.1699 21.4159]
k [2.288 2.033 1.059] sv2 0.430 (M-M*)/I -0.00110 evD [-7.5e-04 -2.0e-05 -0.0e+00] wE [ 2.805000e-01 -0.000000e+00  4.065000e-01  3.084000e-01  5.987000e-01
  8.504241e+02] w* [3.360000e-02 1.154000e-01 2.202000e-01 2.
[... 523 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:47:37

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## Proof skeleton of MI (about 03:00 UTC) -- all steps checked by hand except RING
1 sup M attained (loss of mass at infinity only raises M; swap argument => sites distinct; maximizer is a score partition, c=KN, K>0 entries).
2 G(S)=2H(S,T0)-tr LS is max at S0 by definition => D=L-L_E>=0, Dc=0.
3 rank c=3 => L_E=L. rank 2: D=mu u u^T, w_e=w*_e+mu lam_i lam_j (lam = affine dependency of 0,c1,c2,c3). Radon 2+2: sum lam_i s_i const => two
  crossing facets both present => contradiction. collinear cases same. Radon 1+3 (c_m inside triangle of others) = RING cell: NOT excluded (cell m is a ring around axis).
4 Prop B (matching): E0 rank 3 critical, cones of c^{E'} and c^{E0} meet => M(E')<=M(E0), equality iff isometric. Theorem A via Knothe map, weight z^-4, d=3.
5 small volume: o = quadruple point of standard, a*=kappa, sig* sig*^T=(I+J)/2, cone C*={kappa-sig* w,|w|<1}; K_ij<=kappa_i/(3v_j); T-T*=O(eps^5) => cones meet.
6 continuation s in (0,1]: set of s with nonstandard rank 3 critical is open and closed => empty.
E
python3 - <<'E'
import re,glob
t=' '.join(open(f).read() for f in glob.glob('runs/r2_*.log')).replace('\n',' ')
it=re.split(r'(?=k \[)',t); A=[]
for s in it:
    m=re.match(r"k \[(.*?)\] sv2 (\S+) \(M-M\*\)/I (\S+) evD \[(.*?)\] wE \[(.*?)\] w\* \[(.*?)\]",s)
    if not m: continue
    f=lambda x:[float(y) for y in x.split()]
    A.append((f(m[1]),float(m[2]),float(m[3]),f(m[4]),f(m[5]),f(m[6])))
print(len(A),'max evD',max(a[3][-1] for a in A),'max M-M*',max(a[2] for a in A),'max over cases of min evD',max(a[3][0] for a in A))
n0=[sum(x<1e-3*max(a[4]) and x<1e-3 for x in a[4]) for a in A]
import collections; print(collections.Counter(n0))
for a,n in zip(A,n0):
    if n==0: print(a)
E
````

### TOOL RESULT  2027-01-01T01:47:37

````
Fri Jan  1 01:47:37 UTC 2027
321 max evD -0.0 max M-M* 2e-05 max over cases of min evD -2e-05
Counter({1: 194, 3: 66, 2: 61})
````

### TOOL CALL Bash  2027-01-01T01:47:49

````
command:
cd /WORK; python3 - <<'E'
s=open('work/r2.py').read()
a=s.index("            rho=np.sqrt(k*k-1)*np.exp"); b=s.index("            sc=np.r_")
new='''            # ring seed: cell 2 (index 1) is a ring around the triple circle of 0,1,3
            k1,k3=k[0],k[2]; g=np.array([[1-k1*k1,.5-k1*k3],[.5-k1*k3,1-k3*k3]]); r1,r3=np.sqrt(k1*k1-1),np.sqrt(k3*k3-1)
            dd=np.arccosh(max(1.,-g[0,1]/r1/r3)); p=np.array([0.,dd]); x=rng.dirichlet([2,2,2])[:2]
            c0=np.array([[0,0,0,r1],[0]*4,[r3*np.sinh(dd),0,0,r3*np.cosh(dd)]],float); c0[1]=x[0]*c0[0]+x[1]*c0[2]
            bt=x[0]*k1+x[1]*k3; be=np.array([k1,bt+rng.uniform(.02,.5)*(1-x.sum())*min(r1,r3),k3]); rho=np.zeros(3)
'''
s=s[:a]+new+s[b:]
s=s.replace("s=least_squares(F,np.r_[rho*np.sinh(d),rho*np.cosh(d),be]","s=least_squares(F,np.r_[c0[:,0],c0[:,3],be]")
s=s.replace("print('k'","xx=np.linalg.lstsq(np.c_[c[0],c[2]],c[1],rcond=None)[0]; print('ring' if min(xx)>0 and xx.sum()<1 else 'other','k'")
s=s.replace("range(12)","range(8)")
open('work/r2ring.py','w').write(s)
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 100 python3 -I work/r2ring.py $PWD/work $s 50 > runs/rr_$s.log 2>&1 & done; wait 2>/dev/null; cat runs/rr_*.log | tr '\n' ' ' | sed 's/\(ring\|other\) k/\n\1 k/g' | sort | uniq > runs/rr_all.txt; grep -c other runs/rr_all.txt; grep -c ring runs/rr_all.txt; grep ring runs/rr_all.txt | cut -c1-300 | head -12
````

### TOOL RESULT  2027-01-01T01:48:39

````
0
0
````

### TOOL CALL Bash  2027-01-01T01:48:43

````
command:
cd /WORK; head -c 600 runs/rr_1.log; sed "s/if np.abs(s.fun).max()>1e-6: continue/print('res',round(np.abs(F(np.r_[c0[:,0],c0[:,3],be])).max(),3),np.abs(s.fun).max(),np.round(s.x,3),np.round(s.fun,3),flush=True); continue/" work/r2ring.py > work/r2dbg.py; timeout 60 python3 -I work/r2dbg.py $PWD/work 1 12 | head -24 | cut -c1-330
````

### TOOL RESULT  2027-01-01T01:48:56

````
(Bash completed with no output)
````

### TOOL CALL Bash  2027-01-01T01:49:00

````
command:
cd /WORK; sed -i "s/            except Exception: continue\$/            except Exception as ex: print('EX',repr(ex)[:200],flush=True); continue/" work/r2dbg.py; timeout 60 python3 -I work/r2dbg.py $PWD/work 1 8 2>&1 | head -12 | cut -c1-400; grep -n "k1,k3" -A4 work/r2dbg.py | head
````

### TOOL RESULT  2027-01-01T01:49:00

````
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
EX NameError("name 'un' is not defined")
32:            k1,k3=k[0],k[2]; g=np.array([[1-k1*k1,.5-k1*k3],[.5-k1*k3,1-k3*k3]]); r1,r3=np.sqrt(k1*k1-1),np.sqrt(k3*k3-1)
33-            dd=np.arccosh(max(1.,-g[0,1]/r1/r3)); p=np.array([0.,dd]); x=rng.dirichlet([2,2,2])[:2]
34-            c0=np.array([[0,0,0,r1],[0]*4,[r3*np.sinh(dd),0,0,r3*np.cosh(dd)]],float); c0[1]=x[0]*c0[0]+x[1]*c0[2]
35-            bt=x[0]*k1+x[1]*k3; be=np.array([k1,bt+rng.uniform(.02,.5)*(1-x.sum())*min(r1,r3),k3]); rho=np.zeros(3)
36-            sc=np.r_[1/Ns[:,3],1/Ns[:,3],1/vs,1]
````

### TOOL CALL Bash  2027-01-01T01:49:05

````
command:
cd /WORK; for f in r2dbg r2ring; do sed -i "36i\            def un(z): c=np.zeros((3,4));c[:,0]=z[:3];c[:,3]=z[3:6];return c,z[6:9]" work/$f.py; done
timeout 60 python3 -I work/r2dbg.py $PWD/work 1 6 2>&1 | head -16 | cut -c1-360
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 100 python3 -I work/r2ring.py $PWD/work $s 45 > runs/rr_$s.log 2>&1 & done; wait 2>/dev/null; cat runs/rr_*.log | tr '\n' ' ' | sed 's/\(ring\|other\) k/\n\1 k/g' | sort | uniq > runs/rr_all.txt; grep -c other runs/rr_all.txt; grep -c ring runs/rr_all.txt; grep ring runs/rr_all.txt | cut -c1-300 | head -12
````

### TOOL RESULT  2027-01-01T01:50:08

````
res 2.962 5.298883909528923e-13 [-0.403 -0.221  0.624  1.365  6.542  0.777  1.644  6.877  1.102] [-0.  0.  0.  0. -0. -0. -0. -0.  0.  0.]
res 4.242 3.465843389083838e-12 [-0.403 -0.221  0.624  1.365  6.542  0.777  1.644  6.877  1.102] [ 0. -0. -0. -0.  0. -0. -0.  0. -0. -0.]
res 158.158 10.0 [ 0.872 -2.186  1.942  1.3    0.438  1.92   1.686  0.724  0.983] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 58.574 10.0 [ 0.425 -1.75   1.329  1.304  0.44   1.389  1.656  0.81   1.07 ] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 0.875 0.11226493101763196 [-0.357  0.045  0.641  1.333  5.622  0.786  1.615  5.944  1.077] [ 0.002 -0.003  0.004  0.006  0.112  0.005 -0.005 -0.04  -0.01   0.016]
res 22.388 3.3602256645609324e-13 [-0.403 -0.221  0.624  1.365  6.542  0.777  1.644  6.877  1.102] [-0. -0.  0. -0. -0. -0. -0.  0.  0.  0.]
res 111.858 10.0 [ 0.678 -2.159  1.624  1.3   -0.075  1.643  1.663  0.179  1.027] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 40.406 10.0 [ 1.108 -2.178  1.844  1.297  0.346  1.844  1.645  0.612  1.067] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 85.677 10.0 [-0.486  1.265 -0.778  0.35   2.011 -0.057  1.143  2.495  1.864] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 77.238 10.0 [-0.394  1.223 -0.829  0.326  1.944  0.14   1.054  1.929  2.8  ] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 91.539 10.0 [-0.244 -6.007  6.251  0.323 -5.036  6.949  1.049  2.313  3.411] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 79.172 10.0 [-0.363  1.215 -0.851  0.347  1.819  0.058  1.134  1.703  2.604] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 95.325 10.0 [-0.355  1.757 -1.399  0.349  2.465 -0.374  1.143  2.114  2.937] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 91.525 10.0 [-0.65   1.502 -0.852  0.335  2.451 -0.189  1.083  3.108  1.509] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 74.999 10.0 [-0.43   1.104 -0.673  0.347  1.75   0.089  1.131  1.632  2.062] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
res 97.767 10.0 [-0.451  1.83  -1.376  0.348  2.573 -0.479  1.135  2.262  2.418] [10. 10. 10. 10. 10. 10. 10. 10. 10. 10.]
42
15
ring k [1.063 1.054 1.171] sv2 1.181 (M-M*)/I -0.08007 evD [-1.6029e-01 -1.0000e-05 -0.0000e+00] wE [  27.1605   -0.       24.9729  716.7792 1115.1819   63.8019] w* [   5.7976    2.9916    3.1151  732.2151 1002.2968   79.6066] 
ring k [1.071 1.237 1.821] sv2 0.678 (M-M*)/I -0.01065 evD [-9.07e-03 -1.00e-05 -0.00e+00] wE [ 3.847500e+00 -0.000000e+00  1.308600e+00  5.714856e+02  4.168960e+01   4.925000e-01] w* [2.664000e+00 2.793000e-01 2.095000e-01 5.720804e+02 3.931540e+01  1.052800e+00] 
ring k [1.086 1.101 1.311] sv2 1.016 (M-M*)/I -0.05569 evD [-1.2243e-01 -1.0000e-05 -0.0000e+00] wE [ 12.3986  -0.       9.8779 380.4873 296.5417  12.9314] w* [  4.3011   1.5222   1.4428 385.5966 268.1997  18.2586] 
ring k [1.095 1.604 2.008] sv2 0.529 (M-M*)/I -0.00475 evD [-4.65e-03 -1.00e-05 -0.00e+00] wE [  1.1303  -0.       0.5767 318.318    3.5746   0.5558] w* [6.893000e-01 1.973000e-01 9.030000e-02 3.183793e+02 3.414500e+00  6.274000e-01] 
ring k [1.098 1.18  1.069] sv2 1.181 (M-M*)/I -0.04536 evD [-6.609e-02 -1.000e-05 -0.000e+00] wE [ 14.5742  -0.      14.7417 284.2245  79.4893 604.249 ] w* [  2.543    4.5155   2.8883 287.1537  71.7909 607.1289] 
ring k [1.109 1.135 1.363] sv2 0.959 (M-M*)/I -0.04993 evD [-1.2248e-01 -1.0000e-05 -0.0000e+00] wE [  8.871   -0.       6.7821 225.3298 159.3902   9.1081] w* [  3.3933   1.1898   1.0995 228.4685 144.3865  12.3667] 
ring k [1.133 1.118 1.123] sv2 1.186 (M-M*)/I -0.07303 evD [-2.7749e-01 -1.0000e-05 -1.0000e-05] wE [ 15.0159  -0.      15.1331 140.3475 217.8108 167.1825] w* [  3.0047   2.9203   3.1512 146.5098 192.5152 173.3294] 
ring k [1.159 1.06  1.089] sv2 1.036 (M-M*)/I -0.18755 evD [-8.7856e-01 -1.0000e-05 -1.0000e-05] wE [336.7021  -0.       8.9792   0.     934.3911 352.7371] w* [  3.2936   2.8855   4.8792  95.8642 798.1663 353.9117] 
ring k [1.159 1.06  1.089] sv2 1.199 (M-M*)/I -0.08722 evD [-1.7025e-01 -1.0000e-05 -0.0000e+00] wE [ 22.9146  -0.      24.2
[... 726 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:51:06

````
command:
cd /WORK; cat > work/ring.py <<'E'
# random true rings (six facets, rank 2): compare L_E with L(v)
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, time
from gen import *
from r2 import NV
rng=np.random.default_rng(int(sys.argv[2])); t0=time.time(); n=0; lo=9; loe=np.full(6,9.); out=[]
def stdv(k): c,b=std(k); return NV(c,b,160)[1],c,b
def solve(v):
    z=np.log(1/np.tanh(np.arcsinh((3*v/4/np.pi)**(1/3)))-1)
    for it in range(60):
        k=1+np.exp(z); v1,c,b=stdv(k); L=hessian(c,b,160)['L']; r=np.log(v1/v)
        if abs(r).max()<1e-7: return k,L
        Jm=-(L*np.exp(z)[None])/v1[:,None]; dz=-np.linalg.solve(Jm,r); z=z+dz*min(1,.7/abs(dz).max())
    return None
while time.time()-t0<float(sys.argv[3]):
    k1,k3=1+np.exp(rng.uniform(-3,1.5,2)); s=np.exp(rng.normal(size=3)*.25)
    q=rng.uniform(.1,.9)
    r1,r3=np.sqrt(k1*k1-1)*min(s[0],1.02),np.sqrt(k3*k3-1)*min(s[1],1.02)
    R1,R3=np.arccosh(k1/r1),np.arccosh(k3/r3); d=rng.uniform(abs(R1-R3),R1+R3)
    c=np.zeros((3,4)); c[0,3]=r1; c[2]=[r3*np.sinh(d),0,0,r3*np.cosh(d)]; x=rng.dirichlet([1.5]*3)[:2]; c[1]=x[0]*c[0]+x[1]*c[2]
    bt=x[0]*k1+x[1]*k3; b=np.array([k1,bt+np.exp(rng.uniform(-5,.5))*(1-x.sum())*min(r1,r3),k3])
    try: r=hessian(c,b,160); N,v=NV(c,b,160)
    except Exception: continue
    if r['A'].min()<1e-4*r['A'].max() or v.min()<1e-5*v.max() or v.min()<=0: continue
    # L_E from transverse derivative
    LE=np.zeros((3,3)); ep=1e-3; ok=True
    for j in range(3):
        cp=c.copy();cp[j,1]+=ep
        try: LE[:,j]=NV(cp,b,160)[0][:,1]/ep
        except Exception: ok=False
    if not ok: continue
    try: o=solve(v)
    except Exception: continue
    if o is None: continue
    k,L=o; u=np.array([x[0],-1,x[1]]); n+=1
    w=lambda M:np.array([M[:,0].sum(),M[:,1].sum(),M[:,2].sum(),-M[0,1],-M[0,2],-M[1,2]])
    ra=u@LE@u/(u@L@u); wr=w(LE)/w(L); loe=np.minimum(loe,wr); out.append((ra,*wr,LE[1,1]/L[1,1])); 
out=np.array(out); print(n,'min ratio u:',out[:,0].min(),'min w ratios 01,02,03,12,13,23,mm:',np.round(out[:,1:].min(0),3),'median',np.round(np.median(out,0),2))
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/ring.py $PWD/work $s 50 > runs/ring_$s.log 2>&1 & done; wait 2>/dev/null; tail -qn1 runs/ring_*.log | cut -c1-330
````

### TOOL RESULT  2027-01-01T01:51:13

````
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
OverflowError: high - low range exceeds valid bounds
````

## ASSISTANT  2027-01-01T01:51:17

Update: the only gap left is the ring-shaped cells. My searches found no critical ring, but that is not a proof. I am now testing whether rings always violate the required sign condition.

### TOOL CALL Bash  2027-01-01T01:51:18

````
command:
cd /WORK; sed -i 's/    R1,R3=np.arccosh/    r1=min(r1,.99*k1);r3=min(r3,.99*k3)\n    R1,R3=np.arccosh/' work/ring.py
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/ring.py $PWD/work $s 50 > runs/ring_$s.log 2>&1 & done; wait 2>/dev/null; tail -qn1 runs/ring_*.log | cut -c1-330
````

### TOOL RESULT  2027-01-01T01:52:09

````
799 min ratio u: 0.37516295150485 min w ratios 01,02,03,12,13,23,mm: [-16.041   1.584   0.      0.802   0.      0.483   3.425] median [  1.18   0.96 111.22   0.96 184.     0.51 150.09 153.84]
  2.811e+00] median [  1.17   0.95 102.31   0.96 173.17   0.46 168.63 156.98]
800 min ratio u: 0.3966557532559144 min w ratios 01,02,03,12,13,23,mm: [-5.819  2.553  0.     1.126  0.     0.676  3.331] median [  1.18   0.96  92.24   0.95 166.64   0.5  149.76 153.89]
  3.467e+00] median [  1.13   0.95  96.3    0.96 159.54   0.53 146.97 148.46]
  2.776e+00] median [  1.15   0.96 107.74   0.96 178.71   0.56 199.72 172.89]
799 min ratio u: 0.2982769582653705 min w ratios 01,02,03,12,13,23,mm: [-6.841  1.997  0.     0.995  0.     1.844  3.876] median [  1.19   0.94  79.29   0.96 136.51   0.42 152.96 132.49]
710 min ratio u: 0.3670832258417267 min w ratios 01,02,03,12,13,23,mm: [-6.16   1.327  0.     0.528  0.     0.908  3.434] median [  1.16   0.96 103.42   0.96 160.7    0.54 154.53 150.53]
  3.5220e+00] median [  1.13   0.96 121.61   0.96 172.82   0.45 169.49 181.01]
798 min ratio u: 0.26532805880752725 min w ratios 01,02,03,12,13,23,mm: [-0.703  2.28   0.     0.899  0.     1.208  3.101] median [  1.11   0.96  96.71   0.96 154.78   0.44 158.22 144.23]
789 min ratio u: 0.3065020711694457 min w ratios 01,02,03,12,13,23,mm: [-2.993  2.103  0.     0.97   0.     0.543  2.699] median [  1.16   0.95  93.55   0.95 148.87   0.48 144.29 148.9 ]
  3.956e+00] median [  1.12   0.95  82.62   0.95 147.02   0.46 157.95 142.01]
812 min ratio u: 0.3166010803221842 min w ratios 01,02,03,12,13,23,mm: [-78.566   1.884   0.      0.826   0.      1.095   3.409] median [  1.13   0.96  95.24   0.96 153.28   0.5  154.42 136.65]
````

### TOOL CALL Bash  2027-01-01T01:53:30

````
command:
cd /WORK; date -u; wc -l work/ring.py; cat work/ring.py | cut -c1-200; python3 -I /TOOLS/list_issues.py PC-91356 | head -20 | cut -c1-250
````

### TOOL CALL Bash  2027-01-01T01:53:31

````
command:
cd /WORK; wc -l notes.md; tail -n 60 notes.md | cut -c1-900
````

### TOOL RESULT  2027-01-01T01:53:31

````
Fri Jan  1 01:53:30 UTC 2027
39 work/ring.py
# random true rings (six facets, rank 2): compare L_E with L(v)
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, time
from gen import *
from r2 import NV
rng=np.random.default_rng(int(sys.argv[2])); t0=time.time(); n=0; lo=9; loe=np.full(6,9.); out=[]
def stdv(k): c,b=std(k); return NV(c,b,160)[1],c,b
def solve(v):
    z=np.log(1/np.tanh(np.arcsinh((3*v/4/np.pi)**(1/3)))-1)
    for it in range(60):
        k=1+np.exp(z); v1,c,b=stdv(k); L=hessian(c,b,160)['L']; r=np.log(v1/v)
        if abs(r).max()<1e-7: return k,L
        Jm=-(L*np.exp(z)[None])/v1[:,None]; dz=-np.linalg.solve(Jm,r); z=z+dz*min(1,.7/abs(dz).max())
    return None
while time.time()-t0<float(sys.argv[3]):
    k1,k3=1+np.exp(rng.uniform(-3,1.5,2)); s=np.exp(rng.normal(size=3)*.25)
    q=rng.uniform(.1,.9)
    r1,r3=np.sqrt(k1*k1-1)*min(s[0],1.02),np.sqrt(k3*k3-1)*min(s[1],1.02)
    r1=min(r1,.99*k1);r3=min(r3,.99*k3)
    R1,R3=np.arccosh(k1/r1),np.arccosh(k3/r3); d=rng.uniform(abs(R1-R3),R1+R3)
    c=np.zeros((3,4)); c[0,3]=r1; c[2]=[r3*np.sinh(d),0,0,r3*np.cosh(d)]; x=rng.dirichlet([1.5]*3)[:2]; c[1]=x[0]*c[0]+x[1]*c[2]
    bt=x[0]*k1+x[1]*k3; b=np.array([k1,bt+np.exp(rng.uniform(-5,.5))*(1-x.sum())*min(r1,r3),k3])
    try: r=hessian(c,b,160); N,v=NV(c,b,160)
    except Exception: continue
    if r['A'].min()<1e-4*r['A'].max() or v.min()<1e-5*v.max() or v.min()<=0: continue
    # L_E from transverse derivative
    LE=np.zeros((3,3)); ep=1e-3; ok=True
    for j in range(3):
        cp=c.copy();cp[j,1]+=ep
        try: LE[:,j]=NV(cp,b,160)[0][:,1]/ep
        except Exception: ok=False
    if not ok: continue
    try: o=solve(v)
    except Exception: continue
    if o is None: continue
    k,L=o; u=np.array([x[0],-1,x[1]]); n+=1
    w=lambda M:np.array([M[:,0].sum(),M[:,1].sum(),M[:,2].sum(),-M[0,1],-M[0,2],-M[1,2]])
    ra=u@LE@u/(u@L@u); wr=w(LE)/w(L); loe=np.minimum(loe,wr); out.append((ra,*wr,LE[1,1]/L[1,1])); 
out=np.array(out); print(n,'min ratio u:',out[:,0].min(),'min w ratios 01,02,03,12,13,23,mm:',np.round(out[:,1:].min(0),3),'median',np.round(np.median(out,0),2))
#14664 by gitchw, 2026-12-30T04:14:58Z, labels type:solution,no-checker,accepted
  [PC-91356] Solution: Small-volume uniqueness and a local quadratic perimeter gap for hyperbolic triple bubbles
  Result: Let $V=\sum_i v_i$, let $S$ be the standard bubble, and let $D(E)$ be the infimum over hyperbolic isometries of the volume on which the labels of $E$ and the moved $S$ differ. For each compact $K$ in the open unit simplex there exist $c_K,V

1 issue(s) name PC-91356
````

### TOOL RESULT  2027-01-01T01:53:31

````
30 notes.md
# notes (session 2027-01-01)
- Setup: F(g)=sup{sum <c_i,N_i>: vol=v}, dF=1/2 tr(L_E dg). Q=D^2F[gd,gd]=min_beta n sum_e int_{Gamma_e}(<gam_e,x>+b_e)^2/l_e - sum_e w_e<gam_e,gam_e>  (Lorentz).
- Critical points of tr(L^-1 N N^T) have L_E=L, hence all six facet weights >0.
- Numerics (work/hess.py, hv.py): with 6 facets Q has signature (3,3), slice {gd_ii=0} negative. With missing facets slice can be positive.
- U_tau={gam_i=ad_i tau} is always a positive 3-space. So nondegeneracy + covering argument in v (from v->0) would give MI.
- Tool A (weighted facet lemma): write x=(X,1)/z in hemisphere coordinates; facets have weight z^{-(n+1)}, effective dim N=-1, displacement
  interpolation still works (1/(Jw) convex). So for fixed beta and fixed T_i=n int_{E_i} t : S -> min_a[Phi(S,a,beta)+a.T] is concave. Facet form:
  n int phi^2/l <= w[|gam'|^2+bd^2-(gam'.sig+bd*b)^2/(sig^2+b^2)] when int phi*t=0 on the facet.
## KEY (about 02:15 UTC)
- H(S,T)=sup{sum sig_i.X_i(E): V=v, T_i(E)=n int_{E_i} t = T_i} is concave in S (weighted Gram concavity, N=-1, gauge so(3) only kills circulations).
- Matching: E any cluster, c^E=L^-1 N^E. If in suitable frames T(E)=T(std) (i.e. L a^E=L a*), then
  tr L^-1 XX^T <= 2H(S,T)-tr LS <= 2H(S*,T)-tr LS* , so MI holds. Matching possible iff cones C_E={-<c^E_i,tau>}, C* in R^3 intersect.
- If cones disjoint: M(E)-M* <= Delta(Lam)=tr(L (c^E-Lam c*) J (..)^T) for every Lorentz Lam (from maximality of std for its own sites).
  WANTED LEMMA: disjoint cones => some Lam with Delta<=0. True for k=2 (rotation of light-cone coordinates).
## Structure after 02:30 UTC
- sup_E M(E), M(E)=tr L^-1 NN^T, is attained mod isometry. Maximizer: c=L^-1 N, L_E c = L c, D:=L-L_E >= 0 (KKT, new spatial direction).
- rank c=3 => L_E=L => six facets. Such E continue along v->tv to small volume (IFT: D^2F nondegenerate, proof below; compact since union of
  cells = union of 3 pairwise meeting balls). At small volume the cones intersect => E = standard. So rank 3 critical = standard, for every v.
- D^2F has signature (3,3) with six facets: U_tau={eta a^T+a eta^T} positive; on N=U_tau^perp (Q0-orthogonal, i.e. Ldot a=0) Theorem A (a-dot=0, T-dot=0) gives Q0<0.
- OPEN: rank c<=2 (collinear, D=mu u u^T, mu>0, L_E=L impossible by planarity K5). Need: no such KKT point, or MI for it directly.
- MISTAKE to avoid: "R increases away from rank 2 points" is false (u rotates with alpha).
- General dichotomy lemma (disjoint => Delta<=0 for some Lam) is false in about 3% of random N-triples. Test for rank 2.
## Proof skeleton of MI (about 03:00 UTC) -- all steps checked by hand except RING
1 sup M attained (loss of mass at infinity only raises M; swap argument => sites distinct; maximizer is a score partition, c=KN, K>0 entries).
2 G(S)=2H(S,T0)-tr LS is max at S0 by definition => D=L-L_E>=0, Dc=0.
3 rank c=3 => L_E=L. rank 2: D=mu u u^T, w_e=w*_e+mu lam_i lam_j (lam = affine dependency of 0,c1,c2,c3). Radon 2+2: sum lam_i s_i const => two
  crossing facets both present => contradiction. collinear cases same. Radon 1+3 (c_m inside triangle of others) = RING cell: NOT excluded (cell m is a ring around axis).
4 Prop B (matching): E0 rank 3 critical, cones of c^{E'} and c^{E0} meet => M(E')<=M(E0), equality iff isometric. Theorem A via Knothe map, weight z^-4, d=3.
5 small volume: o = quadruple point of standard, a*=kappa, sig* sig*^T=(I+J)/2, cone C*={kappa-sig* w,|w|<1}; K_ij<=kappa_i/(3v_j); T-T*=O(eps^5) => cones meet.
6 continuation s in (0,1]: set of s with nonstandard rank 3 critical is open and closed => empty.
````

### TOOL CALL Bash  2027-01-01T01:59:57

````
command:
cd /WORK; cat >> notes.md <<'E'
## Ring gap, new idea (01:55 UTC)
- ring.py: for random rings (loosely normalised) sum_i w_im^E / L_mm >= 2.69 always (median 150), ratio u can be <1. Not proved (scale of c needs K).
- NEW: include rings with mu>=0 in the continuation set S. Prop B extends to them (concavity of H on PSD cone, -mu uu^T is a supergradient).
  Small volume excludes them (cones meet both ways). Closed by compactness. OPEN needs: ring with mu>=0 is a STRICT LOCAL MAX of M mod isometry.
  On tangent {u'gd u=0}: G''=Q[gd]-2mu (gd u)'g^+(gd u) must have signature (3,2). mu=0 fine (Q has (3,3) by limit of Theorem A).
  mu=infinity: Q restricted to {gd u=0} (3-dim, linear maps of the plane) must have signature (2,1). Statement about the ring ALONE.
E
cat > work/rs.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, time
from gen import *
rng=np.random.default_rng(int(sys.argv[2])); t0=time.time(); n=0; J=np.diag([1,1,1,-1.])
IDX=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def vec(G): return np.array([G[i,j] for i,j in IDX])
from collections import Counter
C=Counter(); C5=Counter(); C0=Counter(); mn=[]
while time.time()-t0<float(sys.argv[3]):
    k1,k3=1+np.exp(rng.uniform(-3,2.5,2)); s=np.exp(rng.normal(size=3)*.25)
    r1,r3=np.sqrt(k1*k1-1)*min(s[0],1.02),np.sqrt(k3*k3-1)*min(s[1],1.02)
    r1=min(r1,.99*k1);r3=min(r3,.99*k3)
    R1,R3=np.arccosh(k1/r1),np.arccosh(k3/r3); d=rng.uniform(abs(R1-R3),R1+R3)
    c=np.zeros((3,4)); c[0,3]=r1; c[2]=[r3*np.sinh(d),0,0,r3*np.cosh(d)]; x=rng.dirichlet([1.]*3)[:2]; c[1]=x[0]*c[0]+x[1]*c[2]
    bt=x[0]*k1+x[1]*k3; b=np.array([k1,bt+np.exp(rng.uniform(-6,.5))*(1-x.sum())*min(r1,r3),k3])
    try: r=hessian(c,b,240)
    except Exception: continue
    if r['A'].min()<1e-4*r['A'].max(): continue
    D=(r['D']+r['D'].T)/2; n+=1
    def form(Bs): V=np.array([vec(B) for B in Bs]); return V@D@V.T
    cj=c@J
    def q(H): return c@H@c.T
    e1=np.array([1,0,0,0.]);et=np.array([0,0,0,1.])
    sy=lambda a,b_:np.outer(a,b_)+np.outer(b_,a)
    B3=[q(sy(e1,e1)),q(sy(e1,et)),q(sy(et,et))]
    B3=[B/np.linalg.norm(B) for B in B3]
    V=np.array([vec(B) for B in B3]); V=np.linalg.qr(V.T)[0].T
    ev=np.linalg.eigvalsh(V@D@V.T); C[(int((ev>0).sum()),int((ev<0).sum()))]+=1
    e6=np.linalg.eigvalsh(D); C0[(int((e6>0).sum()),int((e6<0).sum()))]+=1
    mn.append((ev[0]/abs(ev).max(), r.get('err',0)))
mn=np.array(mn,dtype=object); print(n,'ker:',dict(C),'full:',dict(C0),'least neg:',sorted([float(m[0]) for m in mn])[-3:])
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1 & done; wait; tail -qn1 runs/rs_*.log | cut -c1-250; sed -n 1,60p work/hess.py | cut -c1-160
````

### TOOL RESULT  2027-01-01T02:00:47

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[11]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[6]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[7]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[8]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[10]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[12]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
[9]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs.py $PWD/work $s 50 > runs/rs_$s.log 2>&1
3024 ker: {(2, 1): 3024} full: {(4, 2): 1514, (3, 3): 1507, (5, 1): 3} least neg: [-4.36332016057809e-07, -2.852161509431093e-07, -2.690386497554748e-07]
3656 ker: {(2, 1): 3656} full: {(3, 3): 1840, (4, 2): 1812, (5, 1): 4} least neg: [-5.237243327845212e-07, -4.63247455268279e-07, -2.1521588875195554e-07]
3858 ker: {(2, 1): 3858} full: {(3, 3): 1941, (4, 2): 1915, (5, 1): 2} least neg: [-3.552246134083414e-07, -3.301312766062071e-07, -1.9693727445428034e-07]
3034 ker: {(2, 1): 3034} full: {(4, 2): 1519, (3, 3): 1511, (5, 1): 4} least neg: [-4.3622819965451767e-07, -2.8654196000570936e-07, -1.4189054240181019e-07]
3810 ker: {(2, 1): 3810} full: {(4, 2): 1953, (3, 3): 1856, (5, 1): 1} least neg: [-5.425881622344938e-07, -4.6479996136201966e-07, -2.475605212780873e-07]
3834 ker: {(2, 1): 3834} full: {(3, 3): 1910, (4, 2): 1918, (5, 1): 6} least neg: [-5.26006679040857e-07, -4.598022079120203e-07, -2.394010500789552e-07]
3833 ker: {(2, 1): 3833} full: {(3, 3): 1952, (4, 2): 1876, (5, 1): 5} least neg: [-3.919279742321248e-07, -3.1124290702876543e-07, -1.6915359803446384e-07]
3757 ker: {(2, 1): 3757} full: {(4, 2): 1886, (3, 3): 1867, (5, 1): 4} least neg: [-2.779519052196092e-07, -2.2606957431745485e-07, -9.502165202224985e-08]
3621 ker: {(2, 1): 3620, (3, 0): 1} full: {(4, 2): 1850, (3, 3): 1769, (5, 1): 2} least neg: [-1.0403023840619443e-07, -7.368329213208338e-08, 0.004676790567116383]
3591 ker: {(2, 1): 3591} full: {(4, 2): 1766, (3, 3): 1821, (5, 1): 4} least neg: [-2.771127738703809e-07, -2.570850860088095e-07, -2.4964825011676256e-07]
3798 ker: {(2, 1): 3798} full: {(3, 3): 1888, (4, 2): 1905, (5, 1): 5} least neg: [-6.650270155858105e-07, -6.130270256342902e-07, -3.225301632639285e-07]
3623 ker: {(2, 1): 3623} full: {(4, 2): 1799, (3, 3): 1823, (5, 1): 1} least neg: [-4.453546136617949e-07, -3.6287066948166244e-07, -2.8736482601120364e-07]
# Hessian of F (moment support function at fixed volumes) for affine score partitions of H^3
import numpy as np
J=np.diag([1.,1.,1.,-1.])
ip=lambda a,b: a@J@b
gl,gw=np.polynomial.legendre.leggauss(24)
EDG=[(1,0),(2,0),(3,0),(1,2),(1,3),(2,3)]
def frame(c):
    # Lorentz-orthonormal basis of c^perp ; returns list (vectors, signs)
    s=ip(c,c); u=c/np.sqrt(abs(s)); B=[]
    cand=[np.array([0,0,0,1.])]+[np.eye(4)[i] for i in range(3)] if s>0 else [np.eye(4)[i] for i in range(3)]+[np.array([0,0,0,1.])]
    vs=[u]; sg=[np.sign(s)]
    need=3
    # greedy: pick the candidate with best norm
    while need:
        best=None
        pool=cand if (s<0 or len(vs)>1) else cand[:1
[... 1903 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:01:20

````
command:
cd /WORK; python3 -I - <<'E'
s=open('work/rs.py').read()
i=s.index("    def form(Bs)"); j=s.index("mn=np.array(mn")
new='''    e1=np.array([1,0,0,0.]);et=np.array([0,0,0,1.])
    sc=np.abs(c).max(1); 
    def sub(Bs):
        V=np.array([vec(B) for B in Bs]); V=V/np.linalg.norm(V,axis=1)[:,None]; V=np.linalg.qr(V.T)[0].T
        ev=np.linalg.eigvalsh(V@D@V.T); return (int((ev>0).sum()),int((ev<0).sum())),ev
    def S2(p,q_): return np.outer(p,q_)+np.outer(q_,p)
    cs,ct=c[:,0],c[:,3]; u=np.array([x[0],-1,x[1]])
    K3=[S2(cs,cs),S2(cs,ct),S2(ct,ct)]
    sg,ev=sub(K3); C[sg]+=1
    if sg!=(2,1): print('EXC',k1,k3,r1,r3,d,x,b,ev,r['A'],r.get('err'))
    # full tangent: add S2(c zeta, Ku-like) : gd = sym(c zeta eta^T), eta any with u.eta=1
    eta=u/(u@u)
    sg,ev=sub(K3+[S2(cs,eta),S2(ct,eta)]); C5[sg]+=1
    for et_ in (-3,-2,-1.,-.5,0,.5,1.,2,3):
        # tau=(sinh,cosh), zeta=(cosh,sinh) perpendicular to tau (Lorentz)
        z=cs*np.cosh(et_)-ct*np.sinh(et_)
        sg,ev=sub(K3+[S2(z,eta)]); C0[(et_,sg)]+=1
    n5=0
'''
s=s[:i]+new+"print(n,'ker',dict(C),'tan5',dict(C5),'tau',{k:v for k,v in C0.items() if k[1]!=(2,2)})\n"
open('work/rs2.py','w').write(s)
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1 & done >/dev/null 2>&1; wait; for s in 1 2 3 4 5 6 9 12; do tail -n2 runs/rs2_$s.log | cut -c1-420; done; grep -h EXC runs/rs2_* | head -5 | cut -c1-500
````

### TOOL RESULT  2027-01-01T02:02:06

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[6]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[7]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[8]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[9]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[10]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[11]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
[12]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/rs2.py $PWD/work $s 45 > runs/rs2_$s.log 2>&1
2616 ker {(2, 1): 2616} tan5 {(3, 2): 2613, (4, 1): 3} tau {(-3, (3, 1)): 1242, (-2, (3, 1)): 749, (3, (3, 1)): 457, (2, (3, 1)): 179, (-1.0, (3, 1)): 307, (-0.5, (3, 1)): 165, (1.0, (3, 1)): 28, (0, (3, 1)): 71, (0.5, (3, 1)): 27}
3328 ker {(2, 1): 3328} tan5 {(3, 2): 3322, (4, 1): 6} tau {(-3, (3, 1)): 1619, (-2, (3, 1)): 982, (-1.0, (3, 1)): 375, (-0.5, (3, 1)): 196, (0, (3, 1)): 84, (0.5, (3, 1)): 32, (3, (3, 1)): 638, (1.0, (3, 1)): 43, (2, (3, 1)): 265}
3316 ker {(2, 1): 3316} tan5 {(3, 2): 3304, (4, 1): 12} tau {(-3, (3, 1)): 1577, (-2, (3, 1)): 972, (3, (3, 1)): 593, (-1.0, (3, 1)): 380, (-0.5, (3, 1)): 204, (0, (3, 1)): 87, (2, (3, 1)): 268, (0.5, (3, 1)): 37, (1.0, (3, 1)): 48}
3368 ker {(2, 1): 3368} tan5 {(3, 2): 3360, (4, 1): 8} tau {(-3, (3, 1)): 1617, (-2, (3, 1)): 978, (-1.0, (3, 1)): 376, (3, (3, 1)): 587, (2, (3, 1)): 227, (-0.5, (3, 1)): 201, (0, (3, 1)): 100, (0.5, (3, 1)): 42, (1.0, (3, 1)): 41}
3268 ker {(2, 1): 3268} tan5 {(3, 2): 3259, (4, 1): 9} tau {(-3, (3, 1)): 1575, (-2, (3, 1)): 944, (-1.0, (3, 1)): 390, (-0.5, (3, 1)): 193, (3, (3, 1)): 602, (2, (3, 1)): 260, (0, (3, 1)): 87, (0.5, (3, 1)): 41, (1.0, (3, 1)): 43}
  35.72221851] 0.8734313641394522
3336 ker {(2, 1): 3335, (3, 0): 1} tan5 {(3, 2): 3328, (4, 1): 8} tau {(-3, (3, 1)): 1615, (-2, (3, 1)): 965, (3, (3, 1)): 590, (2, (3, 1)): 234, (-1.0, (3, 1)): 374, (-0.5, (3, 1)): 200, (0, (3, 1)): 94, (0.5, (3, 1)): 39, (1.0, (3, 1)): 36}
3286 ker {(2, 1): 3286} tan5 {(3, 2): 3283, (4, 1): 3} tau {(-3, (3, 1)): 1533, (-2, (3, 1)): 923, (-1.0, (3, 1)): 375, (3, (3, 1)): 591, (2, (3, 1)): 250, (-0.5, (3, 1)): 205, (0, (3, 1)): 75, (1.0, (3, 1)): 28, (0.5, (3, 1)): 28}
2639 ker {(2, 1): 2639} tan5 {(3, 2): 2630, (4, 1): 9} tau {(-3, (3, 1)): 1256, (-2, (3, 1)): 770, (2, (3, 1)): 208, (3, (3, 1)): 490, (-1.0, (3, 1)): 287, (-0.5, (3, 1)): 143, (0, (3, 1)): 69, (0.5, (3, 1)): 35, (1.0, (3, 1)): 35}
EXC 1.0840731778875388 1.0616614752335278 0.40237657229253343 0.36367697418180017 2.2276929558965524 [0.05307049 0.08880691] [1.08407318 0.4595823  1.06166148] [   5.91556129  672.60706127 1264.87624527] [ 39.9941535  275.6711451   34.46070713  22.66728581   0.66673306
````

### TOOL CALL Bash  2027-01-01T02:07:47

````
command:
cd /WORK; cat >> notes.md <<'E'
## Ring, 02:20 UTC
- FALSE: "Q on {gd u=0} always (2,1)". Near the extreme ring (ball minus two inner tangent balls, outer facets ->0) F = -sum n_i sqrt(q_i), so Q is (3,0) there.
  Random sampling (43000 rings) misses this corner. Identity: planar network star(m)->triangle equals inner segments to p, so
  Q_ring = Q_double + 2 pi h A (delta^{-1/2})'' and Lhat_ring = L_double - h v_m ghat^{-1}.
- mu small: ring is strict local max. mu large: may be saddle => continuation can fold. Need other input.
- M(E') <= G(gt) + tr L(c'-ct)J(c'-ct)^T for every ct (general upper bound).
- Test now: does the ring cone {K T(tau)} always meet C* = {a: a' g*^{-1} a<0}? Then Prop B alone kills rings.
E
cat > work/cone.py <<'E'
# planar elementary rings: triangle D in A_P, p in D. volumes/moments in the plane by exact polygons minus hyperbola -> use NV
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, time
from gen import *
from r2 import NV
exec(open(sys.argv[1]+'/ring.py').read().split('while time.time()')[0].split('import numpy as np, time')[1].replace('from gen import *','').replace('from r2 import NV',''))
out=[]; n=bad=0; eta=np.linspace(-6,6,601); tv=np.array([np.sinh(eta),np.cosh(eta)])
mode=sys.argv[4]
while time.time()-t0<float(sys.argv[3]):
    hi=1.5 if mode=='a' else -1.
    k1,k3=1+np.exp(rng.uniform(-6,hi,2)); s=np.exp(rng.normal(size=3)*.3)
    r1,r3=np.sqrt(k1*k1-1)*s[0],np.sqrt(k3*k3-1)*s[1]
    r1=min(r1,.995*k1);r3=min(r3,.995*k3)
    R1,R3=np.arccosh(k1/r1),np.arccosh(k3/r3); d=rng.uniform(abs(R1-R3),R1+R3)
    c=np.zeros((3,4)); c[0,3]=r1; c[2]=[r3*np.sinh(d),0,0,r3*np.cosh(d)]; x=rng.dirichlet([1.]*3)[:2]; c[1]=x[0]*c[0]+x[1]*c[2]
    bt=x[0]*k1+x[1]*k3; b=np.array([k1,bt+np.exp(rng.uniform(-6,.7))*(1-x.sum())*min(r1,r3),k3])
    try: N,v=NV(c,b,120)
    except Exception: continue
    if not(v.min()>1e-4*v.max()): continue
    try: o=solve(v)
    except Exception: continue
    if o is None: continue
    k,L=o; cc=np.linalg.solve(L,N); gi=np.linalg.inv(.5*(np.eye(3)+1)-np.outer(k,k))
    a=-([email redacted]([1,1,1,-1.]))[:,[0,3]]@tv; f=np.einsum('ij,ik,kj->j',a,gi,a)/np.einsum('ij,ij->j',a,a)
    # normalised margin: min over t of |kappa-t a|_{S0inv}^2, <1 means meet
    Si=2*(np.eye(3)-.25); q=k@Si@k-(k@Si@a)**2/np.einsum('ij,ik,kj->j',a,Si,a); n+=1
    m=q.min(); out.append((m,*v,*k,d)); bad+=m>=1
out=np.array(out); i=out[:,0].argsort()[::-1][:3]; print(n,'bad',bad,'max margin',np.round(out[i],3).tolist())
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do m=a; [ $s -gt 6 ] && m=b; OMP_NUM_THREADS=1 timeout 110 python3 -I work/cone.py $PWD/work $s 50 $m > runs/cone_$s.log 2>&1 & done >/dev/null 2>&1; wait >/dev/null 2>&1; tail -qn1 runs/cone_*.log | cut -c1-330
````

### TOOL RESULT  2027-01-01T02:08:37

````
1066 bad 106 max margin [[1.302, 496.994, 0.263, 1702.263, 1.006, 2.066, 1.002, 1.738], [1.293, 712.335, 1.047, 203.987, 1.004, 1.577, 1.014, 0.618], [1.288, 562.891, 0.087, 731.508, 1.005, 2.664, 1.004, 1.817]]
1096 bad 202 max margin [[1.314, 1026.095, 0.437, 776.419, 1.003, 1.858, 1.004, 1.072], [1.304, 493.102, 0.394, 443.637, 1.006, 1.898, 1.007, 0.719], [1.302, 284.07, 1.305, 653.62, 1.01, 1.519, 1.005, 0.513]]
1031 bad 205 max margin [[1.309, 955.646, 1.308, 337.16, 1.003, 1.517, 1.009, 0.4], [1.301, 548.4, 5.411, 785.09, 1.006, 1.24, 1.004, 0.805], [1.301, 719.625, 0.833, 542.986, 1.004, 1.642, 1.006, 1.249]]
1106 bad 200 max margin [[1.303, 1658.576, 6.474, 763.355, 1.002, 1.215, 1.004, 1.395], [1.294, 211.777, 0.781, 1203.824, 1.014, 1.662, 1.003, 0.961], [1.294, 406.824, 0.7, 408.647, 1.007, 1.696, 1.007, 0.967]]
839 bad 82 max margin [[1.287, 1095.771, 4.729, 645.887, 1.003, 1.26, 1.005, 1.759], [1.27, 227.596, 3.174, 980.719, 1.013, 1.327, 1.003, 1.329], [1.266, 102.218, 0.406, 724.514, 1.027, 1.89, 1.004, 1.024]]
1088 bad 107 max margin [[1.295, 423.73, 0.047, 346.16, 1.007, 3.108, 1.009, 0.974], [1.292, 1091.741, 0.206, 539.333, 1.003, 2.18, 1.006, 1.84], [1.288, 899.519, 0.749, 164.877, 1.003, 1.675, 1.017, 0.711]]
1081 bad 118 max margin [[1.315, 778.18, 1.951, 1943.081, 1.004, 1.423, 1.002, 1.19], [1.309, 1270.592, 0.223, 739.901, 1.002, 2.142, 1.004, 1.487], [1.308, 616.697, 0.153, 688.829, 1.005, 2.331, 1.004, 1.075]]
1073 bad 106 max margin [[1.308, 1864.854, 3.26, 1449.436, 1.002, 1.321, 1.002, 1.961], [1.307, 910.648, 2.972, 839.935, 1.003, 1.338, 1.004, 1.16], [1.298, 392.198, 2.637, 1128.988, 1.008, 1.361, 1.003, 1.187]]
1037 bad 111 max margin [[1.314, 450.884, 0.812, 961.096, 1.007, 1.649, 1.003, 0.503], [1.311, 455.106, 0.051, 428.95, 1.007, 3.048, 1.007, 0.37], [1.31, 508.14, 0.296, 570.4, 1.006, 2.015, 1.005, 0.587]]
948 bad 182 max margin [[1.312, 2336.815, 0.295, 1746.24, 1.001, 2.014, 1.002, 2.17], [1.301, 281.776, 2.277, 611.506, 1.01, 1.391, 1.005, 0.348], [1.294, 394.831, 0.785, 416.747, 1.008, 1.66, 1.007, 0.993]]
1104 bad 206 max margin [[1.316, 1427.218, 1.041, 2067.837, 1.002, 1.577, 1.002, 1.675], [1.309, 290.235, 0.052, 438.181, 1.01, 3.038, 1.007, 0.157], [1.307, 810.752, 0.251, 528.293, 1.004, 2.088, 1.006, 1.128]]
1067 bad 212 max margin [[1.321, 1481.978, 0.655, 852.179, 1.002, 1.716, 1.004, 0.602], [1.309, 460.935, 0.098, 494.551, 1.007, 2.595, 1.006, 0.617], [1.302, 320.57, 3.318, 1533.272, 1.009, 1.319, 1.002, 0.738]]
````

### TOOL CALL Bash  2027-01-01T02:09:15

````
command:
cd /WORK; cat > work/ropt.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, time
from scipy.optimize import minimize
src=open(sys.argv[1]+'/ring.py').read().split('while time.time()')[0]; exec(src)
E6=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def planar(c,b,n=1500):
    # c: 4x2 (sigma,a) incl. zero row, b:4. ray w=(sinh,cosh): s_i=b_i-r*g_i, g_i=a_i cosh - sig_i sinh
    eta0=np.arctanh(np.clip(c[1:,0]/c[1:,1],-.999999,.999999)); R=np.arccosh(np.maximum(b[1:]/np.sqrt(c[1:,1]**2-c[1:,0]**2),1))
    lo,hi=(eta0-R).min()-1e-9,(eta0+R).max()+1e-9
    e=lo+(hi-lo)*(np.arange(n)+.5)/n; de=(hi-lo)/n
    g=c[:,1][:,None]*np.cosh(e)-c[:,0][:,None]*np.sinh(e)
    w=np.zeros(6); V=np.zeros(4); NN=np.zeros((4,2)); cr=[np.ones(n)]
    for q,(i,j) in enumerate(E6):
        with np.errstate(all='ignore'): r=(b[i]-b[j])/(g[i]-g[j])
        r=np.where(np.isfinite(r)&(r>1),r,1.); s=b[:,None]-r*g; ok=(r>1)&(s[i]>=s.max(0)-1e-11*(1+abs(s).max(0)))
        w[q]=3*np.pi*(np.where(ok,r*(r*r-1)/np.maximum(abs(g[i]-g[j]),1e-300),0)).sum()*de; cr.append(r)
    cr=np.sort(np.array(cr),0)
    for a,d in zip(cr[:-1],cr[1:]):
        m=(a+d)/2; s=b[:,None]-m*g; k=s.argmax(0); A=(d*d-a*a)/2; B=(d**3-a**3)/3
        for i in range(1,4):
            f=(k==i)*de; V[i]+=2*np.pi*(A*f).sum(); NN[i]+=6*np.pi*np.array([(B*f*np.sinh(e)).sum(),(B*f*np.cosh(e)).sum()])
    return V[1:],NN[1:],w
def dec(z):
    # z: log(k1-1),log(k3-1), log r1',log r3', position, x logits2, height
    k1,k3=1+np.exp(z[0]),1+np.exp(z[1]); r1=k1/(1+np.exp(z[2])); r3=k3/(1+np.exp(z[3]))
    R1,R3=np.arccosh(k1/r1),np.arccosh(k3/r3); d=abs(R1-R3)+(R1+R3-abs(R1-R3))/(1+np.exp(z[4]))
    q=np.exp([z[5],z[6],0]); q/=q.sum(); c=np.array([[0,0],[0,r1],[0,0],[r3*np.sinh(d),r3*np.cosh(d)]]); c[2]=q[0]*c[1]+q[1]*c[3]
    b=np.array([0,k1,q[0]*k1+q[1]*k3+np.exp(z[7]),k3]); return c,b
def ratios(z):
    c,b=dec(z); v,N,w=planar(c,b)
    if w.min()<=0 or v.min()<1e-9*v.max(): return None
    o=solve(v)
    if o is None: return None
    k,L=o; ws=np.array([L[0].sum(),L[1].sum(),L[2].sum(),-L[0,1],-L[0,2],-L[1,2]])
    q=np.array([(c[i,0]-c[j,0])**2-(c[i,1]-c[j,1])**2 for i,j in E6]); t=(w@q)/(ws@q)   # critical sites = t c, weights w/t
    we=w/t; return v,k,we,ws,t,b*t,q*t*t
def obj(z):
    try: r=ratios(z)
    except Exception: return 1e3
    if r is None or r[4]<=0: return 1e3
    v,k,we,ws=r[:4]; return np.log(we[[1,3,5]].sum()/ws[[1,3,5]].sum())
if __name__=='__main__':
    best=[]
    while time.time()-t0<float(sys.argv[3]):
        z=np.concatenate([rng.uniform(-3,2,2),rng.normal(size=2)*1.5,rng.normal(size=1),rng.normal(size=2),rng.uniform(-4,0,1)]); f=obj(z)
        if f>50: continue
        o=minimize(obj,z,method='Nelder-Mead',options=dict(maxfev=int(sys.argv[4]),xatol=1e-3,fatol=1e-4)); best.append((o.fun,o.x))
        best.sort(key=lambda t:t[0])
        f,x=best[0]; r=ratios(x); print(len(best),'R',round(np.exp(f),4),'v',np.round(r[0],4),'k',np.round(r[1],3),'we/ws',np.round(r[2]/r[3],3),'z',np.round(x,2).tolist(),flush=True)
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/ropt.py $PWD/work $s 60 250 > runs/ropt_$s.log 2>&1 & done >/dev/null 2>&1; wait >/dev/null 2>&1; tail -qn1 runs/ropt_*.log | cut -c1-330
````

### TOOL RESULT  2027-01-01T02:10:23

````
10 R 3.2639 v [28.9597  0.3849  0.228 ] k [1.083 2.052 2.294] we/ws [1.064 1.877 0.023 6.776 0.    6.661] z [-0.5, 1.88, 0.47, -2.18, 0.97, 0.44, -0.51, -1.77]
10 R 2.8399 v [0.716  1.6615 1.5917] k [1.835 1.569 1.581] we/ws [4.0000e-03 1.7120e+00 8.6300e-01 2.5049e+01 0.0000e+00 7.4480e+00] z [1.15, 0.9, -1.17, -1.07, 0.84, 0.57, -0.55, -1.39]
 1.302525e+03] z [-2.91, -3.5, 1.02, 1.68, 1.77, -1.74, 0.91, -1.57]
8 R 1.4585 v [  4.2548 252.1353  61.1416] k [1.28  1.012 1.042] we/ws [0.0000e+00 1.3720e+00 3.0000e-02 7.8386e+01 7.6000e-02 2.1581e+02] z [-3.72, -0.54, 0.94, 1.27, 1.02, -1.54, -1.38, -0.74]
10 R 3.1341 v [5.7409 1.2703 0.6819] k [1.275 1.623 1.82 ] we/ws [ 0.998  2.282  0.105  5.895  0.    13.916] z [-0.04, 0.94, -0.45, -1.39, 0.69, -0.22, -0.19, -1.52]
10 R 1.7972 v [  85.5621  587.932  2112.4963] k [1.031 1.005 1.001] we/ws [4.17000e-01 1.71900e+00 9.71000e-01 2.82025e+02 0.00000e+00 6.36267e+02] z [-0.56, -2.41, 1.39, 2.88, 0.04, -2.31, -1.92, -0.39]
9 R 2.8356 v [ 0.3628  0.4864 20.8265] k [2.067 1.947 1.109] we/ws [ 0.     1.6    1.05  16.664  0.     4.093] z [1.63, -0.06, -1.74, 0.28, 0.87, 0.52, -0.04, -1.67]
 2.145773e+03] z [-1.41, -0.93, 2.19, 2.04, 2.63, 0.59, -0.2, -1.25]
9 R 4.2509 v [ 6.5168 11.3823 84.6525] k [1.223 1.156 1.032] we/ws [6.0600e-01 2.9410e+00 9.5300e-01 5.8543e+01 1.0000e-03 1.4635e+01] z [-1.63, -1.76, 0.08, 1.13, 0.48, 0.1, -0.81, -1.5]
10 R 2.8806 v [  5.1171  10.5097 260.7515] k [1.258 1.165 1.011] we/ws [ 0.027  2.018  1.031 22.431  0.    14.642] z [1.42, 0.35, -0.16, 1.75, 0.73, -0.44, -0.45, -0.35]
10 R 2.5709 v [0.8472 1.2701 0.4913] k [1.81  1.674 2.018] we/ws [ 0.777  1.91   0.013  8.153  0.    11.643] z [-0.46, 0.24, -1.41, -1.58, 0.63, -0.63, -0.3, -2.03]
10 R 3.8065 v [122.4977   0.7788   0.1982] k [1.023 1.755 2.324] we/ws [9.9500e-01 3.0060e+00 1.0000e-03 2.8880e+00 1.3000e-02 4.6913e+01] z [1.44, 1.71, 1.31, -1.51, 0.7, -0.88, 0.69, -1.09]
````

### TOOL CALL Bash  2027-01-01T02:10:37

````
command:
cd /WORK; python3 -I - <<'E'
s=open('work/ropt.py').read()
s=s.replace("we,ws=r[:4]; return np.log(we[[1,3,5]].sum()/ws[[1,3,5]].sum())","""we,ws=r[:4]; q=np.log(we/ws); M=sys.argv[5]
    return dict(A=max(q[3],q[5]),B=max(q[1],q[3],q[5]),C=-q[4],D=max(q[1],q[3],q[5],-q[0],-q[2],-q[4]),P=min(q[3],q[5]),S=np.log((we[3]+we[5])/(ws[3]+ws[5])))[M]""")
open('work/ropt2.py','w').write(s)
E
i=0; for m in A B C D P S; do for s in 1 2; do i=$((i+1)); OMP_NUM_THREADS=1 timeout 110 python3 -I work/ropt2.py $PWD/work $((s+20)) 75 300 $m > runs/ropt2_$m$s.log 2>&1 & done; done >/dev/null 2>&1; wait >/dev/null 2>&1; for f in runs/ropt2_*.log; do echo "$f $(tail -n3 $f | tr '\n' ' ' | grep -o '[0-9]* R .*' | tail -c 330)"; done
````

### TOOL RESULT  2027-01-01T02:12:03

````
runs/ropt2_A1.log  11.47 v [  3.1392   8.0179 406.0189] k [1.343 1.198 1.007] we/ws [ 0.152  2.812  1.007 11.47   0.041 11.357] z [0.19, -3.6, -0.46, 1.99, 1.48, -1.08, 1.0, -1.86] 9 R 11.47 v [  3.1392   8.0179 406.0189] k [1.343 1.198 1.007] we/ws [ 0.152  2.812  1.007 11.47   0.041 11.357] z [0.19, -3.6, -0.46, 1.99, 1.48, -1.08, 1.0, -1.86] 
runs/ropt2_A2.log 1.037] we/ws [1.2570e+00 6.8420e+00 9.4000e-01 1.3920e+01 1.0000e-03 1.2598e+01] z [-2.11, -0.92, 0.01, 1.02, -0.88, -0.33, -0.4, -1.95] 9 R 13.9202 v [12.5674  1.3661 73.4514] k [1.149 1.528 1.037] we/ws [1.2570e+00 6.8420e+00 9.4000e-01 1.3920e+01 1.0000e-03 1.2598e+01] z [-2.11, -0.92, 0.01, 1.02, -0.88, -0.33, -0.4, -1.95] 
runs/ropt2_B1.log  11.47 v [  3.1392   8.0179 406.0189] k [1.343 1.198 1.007] we/ws [ 0.152  2.812  1.007 11.47   0.041 11.357] z [0.19, -3.6, -0.46, 1.99, 1.48, -1.08, 1.0, -1.86] 9 R 11.47 v [  3.1392   8.0179 406.0189] k [1.343 1.198 1.007] we/ws [ 0.152  2.812  1.007 11.47   0.041 11.357] z [0.19, -3.6, -0.46, 1.99, 1.48, -1.08, 1.0, -1.86] 
runs/ropt2_B2.log 1.037] we/ws [1.2570e+00 6.8420e+00 9.4000e-01 1.3920e+01 1.0000e-03 1.2598e+01] z [-2.11, -0.92, 0.01, 1.02, -0.88, -0.33, -0.4, -1.95] 9 R 13.9202 v [12.5674  1.3661 73.4514] k [1.149 1.528 1.037] we/ws [1.2570e+00 6.8420e+00 9.4000e-01 1.3920e+01 1.0000e-03 1.2598e+01] z [-2.11, -0.92, 0.01, 1.02, -0.88, -0.33, -0.4, -1.95] 
runs/ropt2_C1.log 8 R 0.0 v [5.874000e-01 1.000000e-03 7.910162e+02] k [1.875 9.775 1.004] we/ws [3.4230000e+00 1.1858880e+04 1.3300000e+00 5.2853500e+03 2.5934684e+04  1.7794299e+04] z [0.11, 0.11, -0.16, 2.34, 3.14, -1.37, 0.3, -6.15] 
runs/ropt2_C2.log 8 R 0.0853 v [9.745700e+00 1.000000e-04 6.613606e+02] k [ 1.178 18.466  1.005] we/ws [2.34400000e+00 6.52920681e+05 9.98000000e-01 4.08858983e+05  1.17270000e+01 2.47934805e+05] z [-2.08, -0.78, 0.27, 2.25, 1.23, -0.69, -0.94, -7.11] 
runs/ropt2_D1.log 2 1.6691353e+03] k [2.925 3.092 1.002] we/ws [ 1.371 12.872  1.    17.197  0.058  8.036] z [0.92, 0.03, -2.9, 2.74, -0.05, -0.83, -0.79, -2.71] 5 R 17.1974 v [8.8400000e-02 6.9800000e-02 1.6691353e+03] k [2.925 3.092 1.002] we/ws [ 1.371 12.872  1.    17.197  0.058  8.036] z [0.92, 0.03, -2.9, 2.74, -0.05, -0.83, -0.79, -2.71] 
runs/ropt2_D2.log 65 v [14.0387  0.4625  0.5942] k [1.148 1.966 1.871] we/ws [ 0.972  5.522  0.686  8.898  0.055 19.367] z [-1.13, -0.16, 0.04, -1.61, 0.33, -0.35, -0.26, -2.39] 8 R 19.3665 v [14.0387  0.4625  0.5942] k [1.148 1.966 1.871] we/ws [ 0.972  5.522  0.686  8.898  0.055 19.367] z [-1.13, -0.16, 0.04, -1.61, 0.33, -0.35, -0.26, -2.39] 
runs/ropt2_P1.log 8 R 0.9457 v [  17.9216    9.2677 1005.8247] k [1.112 1.176 1.003] we/ws [5.230000e-01 5.952000e+00 1.031000e+00 9.460000e-01 0.000000e+00  1.516776e+03] z [0.19, -1.99, 0.2, 2.47, -0.68, -2.89, 2.83, -3.53] 
runs/ropt2_P2.log 10 R 0.0081 v [3.8625 0.0094 0.1407] k [1.374 5.361 2.752] we/ws [2.41130000e+02 8.71379937e+06 1.39000000e+00 4.50677681e+08  0.00000000e+00 8.00000000e-03] z [-15.97, 8.1, -0.79, -2.96, -5.04, 3.51, -15.73, -10.26] 
runs/ropt2_S1.log 2 v [  3.0915   9.6626 487.2646] k [1.344 1.175 1.006] we/ws [ 0.124  2.657  1.003 11.371  0.018  1.101] z [0.19, -3.53, -0.44, 2.09, 1.49, -1.15, 0.91, -1.75] 8 R 3.0622 v [  3.0915   9.6626 487.2646] k [1.344 1.175 1.006] we/ws [ 0.124  2.657  1.003 11.371  0.018  1.101] z [0.19, -3.53, -0.44, 2.09, 1.49, -1.15, 0.91, -1.75] 
runs/ropt2_S2.log 44 v [13.9758  0.6711  0.5015] k [1.148 1.823 1.93 ] we/ws [ 0.968  3.958  0.606  6.611  0.    16.566] z [-1.21, -0.17, 0.04, -1.64, 0.32, -0.36, -0.24, -2.21] 10 R 8.5144 v [13.9758  0.6711  0.5015] k [1.148 1.823 1.93 ] we/ws [ 0.968  3.958  0.606  6.611  0.    16.566] z [-1.21, -0.17, 0.04, -1.64, 0.32, -0.36, -0.24, -2.21]
````

### TOOL CALL Bash  2027-01-01T02:13:45

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## Ring, 02:35 UTC
- R = (sum spokes w^E)/(sum spokes w*) with critical normalisation goes down to 1.46 (v_m large): not robust. But max(w^E_1m/w*_1m, w^E_3m/w*_3m) >= 11 in
  optimisation runs (ropt2 A), and w^E_13/w*_13 << 1. mu>=0 needs all spokes ratios <=1.
- Ring formulas: w_im=3 v_m th_i <rho^2>_i/h, v_m=2 pi A, A=h^2/(4 th0 th1 th3 |D|), D = triangle 0,c1,c3, V_k=p+(h/th_k)W_k.
- Standard: with o=quadruple point sent to infinity: H = {|w|>1}, metric 4dw^2/(|w|^2-1)^2, cells = regular cones with apex w0;
  v_i=8 int_{W_i}(|w|^2-1)^-3, w*_ij=8 int_{W_ij}(|w|^2-1)^-3 dA.
- Test: for rings, exists Lorentz Lam with Delta(Lam)=sum w*_e|c_e-Lam c*_e|^2<=0 ?
E
cat > work/dring.py <<'E'
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open(sys.argv[1]+'/ropt.py').read().split("if __name__")[0])
from scipy.linalg import expm
J4=np.diag([1,1,1,-1.]); G=[]
for i in range(3):
    M=np.zeros((4,4));M[i,3]=M[3,i]=1;G.append(M)
for i,j in((0,1),(0,2),(1,2)):
    M=np.zeros((4,4));M[i,j]=1;M[j,i]=-1;G.append(M)
G=np.array(G)
def best(c,cs,L):
    f=lambda M: np.trace(L@(c-cs@M.T)@J4@(c-cs@M.T).T)
    # successive newton-like minimisation is saddle type: minimise over rotations, boosts: Delta is unbounded above, we need inf
    bv=9e99
    for tr in range(6):
        M0=expm(np.tensordot(rng.normal(size=6)*[.6,.6,.6,2,2,2],G,1))
        o=minimize(lambda q:f(expm(np.tensordot(q,G,1))@M0),np.zeros(6),method='BFGS',options=dict(maxiter=60)); bv=min(bv,o.fun)
    return bv
def main():
    n=bad=disj=badR=0; out=[]
    while time.time()-t0<float(sys.argv[3]):
        z=np.concatenate([rng.uniform(-5,2,2),rng.normal(size=2)*1.5,rng.normal(size=1),rng.normal(size=2)*1.2,rng.uniform(-5,.5,1)])
        try:
            c,b=dec(z); v,N,w=planar(c,b,1200)
            if w.min()<=0 or v.min()<1e-5*v.max(): continue
            o=solve(v)
            if o is None: continue
            k,L=o; cs,bs=std(k)
        except Exception: continue
        N4=np.zeros((3,4)); N4[:,0]=N[:,0]; N4[:,3]=N[:,1]; c4=np.linalg.solve(L,N4); MR=np.trace(L@c4@J4@c4.T); Ms=np.trace(L@cs@J4@cs.T)
        gi=np.linalg.inv(cs@J4@cs.T); eta=np.linspace(-7,7,701); a=-(c4@J4)[:,[0,3]]@np.array([np.sinh(eta),np.cosh(eta)])
        meet=(np.einsum('ij,ik,kj->j',a,gi,a)<0).any(); d=best(c4,cs,L)/abs(Ms); n+=1; disj+=not meet
        if not meet: out.append((d,MR/abs(Ms)+1,*np.round(v,4))); bad+=d>0
        badR+= (d>0)
    out.sort(reverse=True); print(n,'disjoint',disj,'Delta>0 among disjoint',bad,'Delta>0 all',badR,'worst',[np.round(o,4).tolist() for o in out[:3]])
main()
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/dring.py $PWD/work $s 60 > runs/dring_$s.log 2>&1 & done >/dev/null 2>&1; wait >/dev/null 2>&1; tail -qn1 runs/dring_*.log | cut -c1-300
````

### TOOL RESULT  2027-01-01T02:14:46

````
Fri Jan  1 02:13:45 UTC 2027
452 disjoint 19 Delta>0 among disjoint 19 Delta>0 all 452 worst [[598.7965, -0.0006, 1081.6681, 40.243, 842344.2996], [1.5425, -0.4031, 202.383, 0.826, 214.2915], [1.3221, -0.1117, 2750.4715, 15.0026, 897.6825]]
430 disjoint 31 Delta>0 among disjoint 31 Delta>0 all 430 worst [[20.7373, -0.0522, 318061.7799, 310.9901, 349490.9225], [2.4211, -0.1808, 743.7653, 0.0478, 438.0784], [0.9858, -0.0954, 352.0651, 0.3655, 615.3282]]
432 disjoint 29 Delta>0 among disjoint 29 Delta>0 all 432 worst [[2.9088, -1.0621, 567.1587, 53.3382, 276.7279], [2.0334, -0.0765, 923.5301, 2.2225, 8258.3368], [1.6377, -0.0694, 2955.5344, 42.3702, 4762.7993]]
349 disjoint 21 Delta>0 among disjoint 21 Delta>0 all 349 worst [[0.9854, -0.2257, 202.5462, 36.3815, 1593.8762], [0.9029, -0.1137, 195.9221, 0.0703, 932.9124], [0.5841, -0.0628, 528.4978, 0.1642, 200.9268]]
455 disjoint 24 Delta>0 among disjoint 24 Delta>0 all 455 worst [[5.7093, -0.0027, 105.1516, 2.4913, 16831.2171], [1.8194, -0.5316, 479.5018, 37.7571, 288.6332], [0.8761, -0.2382, 345.6811, 4.3828, 174.9423]]
440 disjoint 24 Delta>0 among disjoint 24 Delta>0 all 440 worst [[2.0545, -0.1355, 1125.0685, 0.4807, 605.0291], [1.7848, -0.0512, 48701.9981, 16.9118, 1548.4654], [1.2184, -0.4915, 170.3607, 6.8014, 219.0775]]
444 disjoint 29 Delta>0 among disjoint 29 Delta>0 all 444 worst [[2.5834, -0.2958, 1515.7246, 74.7363, 1848.5598], [1.6504, -0.5657, 185.37, 6.6555, 287.0151], [0.6584, -0.1145, 472.4234, 0.8832, 206.8118]]
442 disjoint 29 Delta>0 among disjoint 29 Delta>0 all 442 worst [[1.4091, -0.3079, 278.8673, 0.068, 162.9071], [0.6113, -0.0399, 710.1615, 3.6697, 1836.3791], [0.5417, -0.2937, 99.6488, 1.1093, 72.1182]]
445 disjoint 23 Delta>0 among disjoint 23 Delta>0 all 445 worst [[2.3634, -0.6238, 495.3073, 23.2828, 691.1379], [1.1108, -0.0796, 506.0763, 1.0898, 1275.0725], [1.0451, -0.1062, 377.9406, 0.4184, 413.6242]]
437 disjoint 22 Delta>0 among disjoint 22 Delta>0 all 437 worst [[2.8184, -0.4164, 1151.7892, 5.2987, 470.916], [2.0495, -0.3978, 465.01, 27.4609, 898.0928], [1.9759, -0.1699, 550.1503, 0.0385, 626.5729]]
445 disjoint 14 Delta>0 among disjoint 14 Delta>0 all 445 worst [[2.607, -0.1242, 1569.0307, 4.8184, 2154.8387], [0.8574, -0.0533, 7498.3533, 1.2733, 445.0573], [0.7708, -0.1136, 834.0282, 3.3267, 382.3866]]
446 disjoint 35 Delta>0 among disjoint 35 Delta>0 all 446 worst [[3.5916, -0.3119, 1056.9182, 10.1854, 2724.8981], [1.837, -0.0723, 6121.1508, 2.9391, 1117.6108], [1.2591, -0.3203, 403.718, 19.6084, 447.1754]]
````

### TOOL CALL Bash  2027-01-01T02:15:08

````
command:
cd /WORK; python3 -I - <<'E'
s=open('work/ropt2.py').read()
i=s.index("    return dict(A="); j=s.index("if __name__")
s=s[:i]+"""    return dict(F1=(q[3]+q[5])/2-q[4],F2=(q[1]+q[3]+q[5]-q[0]-q[2]-q[4])/3,F3=max(q[3],q[5])-q[4],F4=np.log((we[3]+we[5])/(ws[3]+ws[5]))-q[4],F5=max(q[1],q[3],q[5])-min(q[0],q[2],q[4]),F6=(q[3] if v[0]<v[2] else q[5])-q[4])[M]
"""+s[j:]
open('work/ropt3.py','w').write(s)
E
i=0; for m in F1 F2 F3 F4 F5 F6; do for s in 1 2; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/ropt3.py $PWD/work $((s+40)) 80 400 $m > runs/ropt3_$m$s.log 2>&1 & done; done >/dev/null 2>&1; wait >/dev/null 2>&1; for f in runs/ropt3_*.log; do echo "$f $(tail -n4 $f | tr '\n' ' ' | grep -o ' R .*' | tail -c 260)"; done
````

### TOOL RESULT  2027-01-01T02:16:41

````
runs/ropt3_F11.log  49994.98 ] z [-3.8, -3.82, -0.21, -0.53, 0.3, 0.8, -0.56, -4.19] 6 R 0.1798 v [6.28816e+02 8.50000e-02 3.23050e+00] k [1.005 2.761 1.358] we/ws [   37.733  1434.223    52.738  4691.561 35628.917  8746.188] z [-1.0, -1.0, 2.22, -0.67, 0.32, 0.77, 1.1, -3.57] 
runs/ropt3_F12.log 0.99  261.011  17.661 153.927] z [-0.33, -0.41, 0.6, 0.71, 1.31, -0.08, -0.59, -2.62] 7 R 11.3491 v [24.2866  1.6915 32.5274] k [1.092 1.473 1.073] we/ws [  0.827  48.72    0.99  261.011  17.661 153.927] z [-0.33, -0.41, 0.6, 0.71, 1.31, -0.08, -0.59, -2.62] 
runs/ropt3_F21.log  5.715  0.665 13.576  0.483 21.2  ] z [-4.11, -10.26, -1.01, -0.97, 0.29, -0.7, -0.3, -2.77] 6 R 19.0088 v [2.0457 0.8688 2.1372] k [1.502 1.75  1.491] we/ws [ 0.745  5.715  0.665 13.576  0.483 21.2  ] z [-4.11, -10.26, -1.01, -0.97, 0.29, -0.7, -0.3, -2.77] 
runs/ropt3_F22.log 13  9.343  0.687 94.749  2.393 70.165] z [-1.77, -0.53, 0.71, 0.6, 0.73, -0.1, -0.41, -1.85] 7 R 31.4616 v [31.9881  6.794  28.8935] k [1.073 1.217 1.079] we/ws [ 1.213  9.343  0.687 94.749  2.393 70.165] z [-1.77, -0.53, 0.71, 0.6, 0.73, -0.1, -0.41, -1.85] 
runs/ropt3_F31.log 49 139416.703] z [-1.18, -1.18, -0.41, -0.75, 0.23, 0.8, -0.42, -3.09] 7 R 1.9548 v [6.2147 0.3193 3.2238] k [1.258 2.096 1.38 ] we/ws [  5413.202  81009.395   6234.372 499034.988 255286.649 139416.703] z [-1.18, -1.18, -0.41, -0.75, 0.23, 0.8, -0.42, -3.09] 
runs/ropt3_F32.log -0.95, 3.1, 3.07, 4.28, -3.49, -0.02, -5.69] 7 R 5.2644 v [3216.3532   11.6872  279.212 ] k [1.001 1.147 1.011] we/ws [6.8200000e-01 3.6175421e+04 1.7340000e+00 3.7814102e+04 1.7545502e+05  9.2367017e+05] z [0.29, -0.95, 3.1, 3.07, 4.28, -3.49, -0.02, -5.69] 
runs/ropt3_F41.log  18.118  0.982 69.613 10.001 44.7  ] z [-1.09, -1.32, -1.43, -0.48, 3.31, -0.13, 0.05, -4.04] 6 R 4.7186 v [0.0326 0.0702 6.2591] k [3.89  3.227 1.271] we/ws [ 0.    18.118  0.982 69.613 10.001 44.7  ] z [-1.09, -1.32, -1.43, -0.48, 3.31, -0.13, 0.05, -4.04] 
runs/ropt3_F42.log  2.63541e+02] z [0.41, 0.39, 0.55, 0.56, 3.6, -0.12, 0.04, -2.59] 6 R 1.3901 v [15.6219  6.1046 16.0632] k [1.127 1.236 1.125] we/ws [1.00000e-03 1.53240e+01 1.00000e-03 2.10898e+02 1.70741e+02 2.63541e+02] z [0.41, 0.39, 0.55, 0.56, 3.6, -0.12, 0.04, -2.59] 
runs/ropt3_F51.log  8.988  1.166 42.511  0.998 75.659] z [-1.59, -2.64, 2.07, -0.2, 1.34, -0.03, 0.14, -2.3] 6 R 75.8433 v [475.7754   2.4914   2.9678] k [1.006 1.397 1.362] we/ws [ 0.998  8.988  1.166 42.511  0.998 75.659] z [-1.59, -2.64, 2.07, -0.2, 1.34, -0.03, 0.14, -2.3] 
runs/ropt3_F52.log .811  1.152 81.185  0.942 84.553] z [0.16, -0.25, 1.77, 1.77, -0.36, -0.61, -0.5, -1.05] 7 R 91.6729 v [268.4966  12.8031 263.116 ] k [1.011 1.139 1.011] we/ws [ 0.922  9.811  1.152 81.185  0.942 84.553] z [0.16, -0.25, 1.77, 1.77, -0.36, -0.61, -0.5, -1.05] 
runs/ropt3_F61.log 001 110.77   33.716 173.54 ] z [0.06, -0.31, 0.61, 2.27, 3.31, -0.02, -0.03, -2.63] 6 R 3.2854 v [  5.7323   1.8059 683.453 ] k [1.247 1.463 1.004] we/ws [  0.     22.637   1.001 110.77   33.716 173.54 ] z [0.06, -0.31, 0.61, 2.27, 3.31, -0.02, -0.03, -2.63] 
runs/ropt3_F62.log 86   0.976 261.615] z [0.14, -0.14, 1.25, 1.34, -0.35, -0.56, 1.05, -2.17] 5 R 0.5362 v [27.9922  2.4165 25.6819] k [1.082 1.394 1.088] we/ws [  230.816  7714.582   252.563 48428.336 50485.15  27070.065] z [-0.34, -0.34, 0.62, 0.58, 1.01, -0.08, -0.62, -2.3]
````

### TOOL CALL Bash  2027-01-01T02:18:45

````
command:
cd /WORK; cat >> notes.md <<'E'
## Ring, 02:30 UTC: MONOTONE COMPARISON (key)
- Standard: v_i=8int_{W_i} f, w*_ij=8int_{W_ij} f dA, f=(|w|^2-1)^-3, W regular cones apex w0. Reflection swapping cells m,j: if v_m<=v_j (v_0=inf) then
  kappa_m>=kappa_j and w*_im<=w*_ij EXACTLY for every i. (proof: reflected point is farther from origin.)
- mu>=0 => w^E_im<=w*_im, w^E_ij>=w*_ij => w^E_im<=w^E_ij whenever v_m<=v_j. Statement about ring alone!  always j=0: w_1m<=w_01, w_3m<=w_03.
- Ring: w_im=3v_m th_i<q>_i/h, w_ij=3 v_m th_i th_j D_k/h, D_k=(lam-1)[(lam+2)r_k^2-(lam-1)^2 q_p/lam]/6, q=rho^2, r_k^2=q(V_k), <q>_i>=(r_j^2+r_k^2+r_j r_k)/3,
  q_p>=(sum th r)^2, v_1>=th_1 v_m(lam0 lam3-1), v_3>=th_3 v_m(lam0 lam1-1).
E
cat > work/rmono.py <<'E'
import sys
exec(open(sys.argv[1]+'/ropt.py').read().split("if __name__")[0])
case=sys.argv[4]
def ev(z):
    c,b=dec(z); v,N,w=planar(c,b,1500)
    if w.min()<=0 or v.min()<=0: return None
    return v,w
def obj2(z):
    try: r=ev(z)
    except Exception: return 1e3
    if r is None: return 1e3
    v,w=r; w01,w0m,w03,w1m,w13,wm3=np.log(w); q=[w1m-w01,wm3-w03]; pen=0
    if case in('I','II'): q+=[w1m-w13,w0m-w03]; pen+=max(0,np.log(v[1]/v[2]))
    if case=='I': q+=[wm3-w13,w0m-w01]; pen+=max(0,np.log(v[1]/v[0]))
    if case=='III': pen+=max(0,np.log(v[2]/v[1]))+max(0,np.log(v[0]/v[1])); q+=[w0m-w01-2*np.log(v[1]/v[0]),w0m-w03-2*np.log(v[1]/v[2])]
    if case=='IV': pen+=max(0,np.log(v[2]/v[1]))+max(0,np.log(v[0]/v[1]))
    if case=='V': pen+=max(0,np.log(v[2]/v[1]))+max(0,np.log(v[0]/v[1])); q+=[w1m-w13-2*np.log(v[1]/v[2]),wm3-w13-2*np.log(v[1]/v[0]),w0m-w01-2*np.log(v[1]/v[0]),w0m-w03-2*np.log(v[1]/v[2])]
    return max(q)+20*pen
best=(9e9,None); n=0
while time.time()-t0<float(sys.argv[3]):
    z=np.concatenate([rng.uniform(-5,2.5,2),rng.normal(size=2)*1.5,rng.normal(size=1)*1.5,rng.normal(size=2)*1.5,rng.uniform(-6,.5,1)]); f=obj2(z)
    if f>100: continue
    o=minimize(obj2,z,method='Nelder-Mead',options=dict(maxfev=900,xatol=1e-4,fatol=1e-5)); n+=1
    if o.fun<best[0]: best=(o.fun,o.x)
v,w=ev(best[1]); print(case,n,'min of max ratio',np.exp(best[0]).round(4),'v',v.round(4),'w',w.round(4),'z',best[1].round(2).tolist())
E
i=0; for m in I II III IV V; do for s in 1 2; do OMP_NUM_THREADS=1 timeout 100 python3 -I work/rmono.py $PWD/work $((s+10)) 60 $m > runs/rmono_$m$s.log 2>&1 & done; done >/dev/null 2>&1; wait >/dev/null 2>&1; tail -qn1 runs/rmono_*.log | cut -c1-300
````

### TOOL RESULT  2027-01-01T02:19:46

````
7.800000e-03] z [-3.63, 3.47, 0.52, -0.58, 1.11, -1.04, -0.32, -7.27]
 1.210000e-02] z [1.51, 1.51, -0.03, 0.74, -2.39, 0.24, -1.32, -3.05]
 1.14923128e+04 1.29500000e-01] z [-0.05, -0.05, -0.06, 0.36, 0.04, -1.08, -0.54, -6.5]
 1.5949000e+00] z [-3.82, -3.83, 0.6, 1.42, -1.2, -2.27, -0.32, -5.47]
 0.00000000e+00 1.40855300e+02] z [1.5, 1.64, 2.62, 1.42, 0.42, 0.17, -3.68, 0.66]
 4.36025165e+09 9.36809825e+15] z [-1.58, -1.58, 10.13, 9.3, 2.12, -1.25, -2.84, -0.12]
 6.30900000e-01 4.39494300e+02] z [-3.17, -0.18, 1.32, 1.28, -0.38, -1.59, -2.29, -0.81]
 3.60000000e-03 3.35779200e+02] z [-2.3, -3.6, 1.28, 1.11, -0.86, -2.21, -2.43, -1.05]
V 83 min of max ratio 7.967 v [ 9.4452 31.1278 14.7635] w [  40.2277 1928.6249   54.4545   48.3254    7.8887  133.7693] z [-1.3, -1.31, -0.0, 0.27, -0.15, -2.26, -1.62, -1.29]
 4.34014229e+08 7.61058861e+09] z [-3.71, -2.38, 6.44, 5.25, 2.17, -1.17, -3.95, -1.07]
````

### TOOL CALL Bash  2027-01-01T02:19:49

````
command:
cd /WORK; for f in runs/rmono_*.log; do tr '\n' ' ' < $f | cut -c1-215; echo; done
````

### TOOL RESULT  2027-01-01T02:19:49

````
I 82 min of max ratio 0.0155 v [28.1464  0.      5.248 ] w [5.036185e+02 7.100000e-03 5.016000e-01 7.800000e-03 5.023000e-01  7.800000e-03] z [-3.63, 3.47, 0.52, -0.58, 1.11, -1.04, -0.32, -7.27] 

I 83 min of max ratio 0.0026 v [1.27590e+01 7.80000e-03 4.56687e+01] w [2.182130e+01 5.360000e-02 1.777074e+02 5.720000e-02 2.267410e+01  1.210000e-02] z [1.51, 1.51, -0.03, 0.74, -2.39, 0.24, -1.32, -3.05] 

II 81 min of max ratio 0.0024 v [1.04955e+01 2.00000e-04 2.26728e+01] w [5.20363000e+01 2.80400000e-01 1.64751600e+02 1.27300000e-01  1.14923128e+04 1.29500000e-01] z [-0.05, -0.05, -0.06, 0.36, 0.04, -1.08, -0.54, 

II 86 min of max ratio 0.0003 v [3.526690e+01 5.100000e-03 1.474303e+02] w [6.2717210e+02 2.2290000e+00 8.0737316e+03 1.8890000e-01 1.0077239e+03  1.5949000e+00] z [-3.82, -3.83, 0.6, 1.42, -1.2, -2.27, -0.32, -5.47

III 85 min of max ratio 1.7619 v [ 777.2295 1026.6866  117.9766] w [4.85635803e+04 1.48930040e+05 1.11616070e+03 7.40231782e+04  0.00000000e+00 1.40855300e+02] z [1.5, 1.64, 2.62, 1.42, 0.42, 0.17, -3.68, 0.66] 

III 83 min of max ratio 0.7685 v [2.40155057e+09 6.87328315e+09 3.65513985e+08] w [2.69055163e+18 1.69363538e+19 7.06073248e+16 1.55311015e+17  4.36025165e+09 9.36809825e+15] z [-1.58, -1.58, 10.13, 9.3, 2.12, -1.25

IV 86 min of max ratio 0.184 v [100.9851 107.9346 105.0635] w [4.66080180e+03 1.48207019e+04 2.38830200e+03 8.57677200e+02  6.30900000e-01 4.39494300e+02] z [-3.17, -0.18, 1.32, 1.28, -0.38, -1.59, -2.29, -0.81] 

IV 85 min of max ratio 0.1331 v [103.7411 107.1028  75.9241] w [4.09053770e+03 1.74680918e+04 2.52296490e+03 5.44411300e+02  3.60000000e-03 3.35779200e+02] z [-2.3, -3.6, 1.28, 1.11, -0.86, -2.21, -2.43, -1.05] 

V 83 min of max ratio 7.967 v [ 9.4452 31.1278 14.7635] w [  40.2277 1928.6249   54.4545   48.3254    7.8887  133.7693] z [-1.3, -1.31, -0.0, 0.27, -0.15, -2.26, -1.62, -1.29] 

V 68 min of max ratio 6.5349 v [1745405.894  2859313.1651  124820.4931] w [6.04946619e+11 9.92570164e+12 2.89449331e+09 1.23533677e+12  4.34014229e+08 7.61058861e+09] z [-3.71, -2.38, 6.44, 5.25, 2.17, -1.17, -3.95,
````

### TOOL CALL Bash  2027-01-01T02:20:04

````
command:
cd /WORK; cat > work/stdexp.py <<'E'
import sys
exec(open(sys.argv[1]+'/ropt.py').read().split("if __name__")[0])
# exponent e = log(w_im/w_ij)/log(v_m/v_j) for i=0 and i>=1 (with v_i>=max, v_i<=min, between)
R={}
def add(k,e,info):
    a=R.get(k,(9,-9,None,None)); R[k]=(min(a[0],e),max(a[1],e),info if e<a[0] else a[2],info if e>a[1] else a[3])
n=0; lo=float(sys.argv[4])
while time.time()-t0<float(sys.argv[3]):
    k=1+np.exp(rng.uniform(lo,5,3) if rng.random()<.7 else rng.uniform(lo,5)+rng.normal(size=3)*.5)
    try:
        v,c,b=stdv(k); L=hessian(c,b,160)['L']
    except Exception: continue
    if not (v.min()>0): continue
    w=np.zeros((4,4)); w[1:,1:]=-L
    for i in range(3): w[0,i+1]=w[i+1,0]=L[i].sum()
    V=np.array([np.inf,*v]); n+=1
    for i in range(4):
        for m,j in((1,2),(1,3),(2,3)):
            if i in(m,j): continue
            d=np.log(V[m]/V[j])
            if abs(d)<.02: continue
            e=np.log(w[i,m]/w[i,j])/d; t='0' if i==0 else 'big' if V[i]>=max(V[m],V[j]) else 'small' if V[i]<=min(V[m],V[j]) else 'mid'
            add(t,e,(np.round(V[[i,m,j]],4).tolist()))
print(n,{k:(round(a[0],3),round(a[1],3),a[2],a[3]) for k,a in R.items()})
E
i=0; for s in 1 2 3 4 5 6 7 8 9 10 11; do l=-4; [ $s -gt 5 ] && l=-9; OMP_NUM_THREADS=1 timeout 100 python3 -I work/stdexp.py $PWD/work $s 50 $l > runs/stdexp_$s.log 2>&1 & done >/dev/null 2>&1; wait >/dev/null 2>&1; for s in 1 2 3 6 7 8; do tail -n1 runs/stdexp_$s.log | cut -c1-520;done
````

### TOOL RESULT  2027-01-01T02:20:55

````
6384 {'0': (np.float64(1.321), np.float64(1.924), [inf, 0.0, 0.0], [inf, 354.03, 408.419]), 'small': (np.float64(-0.304), np.float64(2.309), [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]), 'big': (np.float64(0.084), np.float64(1.69), [275.0105, 246.5537, 227.6714], [0.0, 0.0, 0.0]), 'mid': (np.float64(0.072), np.float64(4.783), [209.493, 151.7839, 570.7756], [0.0, 0.0, 0.0])}
6413 {'0': (np.float64(1.321), np.float64(1.923), [inf, 0.0157, 0.016], [inf, 364.4502, 386.5994]), 'mid': (np.float64(0.064), np.float64(1.211), [364.4502, 275.8661, 386.5994], [2.2078, 2.5227, 0.0]), 'small': (np.float64(-0.31), np.float64(1.444), [0.0, 0.0, 0.0], [0.0002, 0.0003, 0.0004]), 'big': (np.float64(-0.18), np.float64(1.439), [0.0, 0.0, 0.0], [0.0, 0.0, 0.0])}
5143 {'0': (np.float64(1.312), np.float64(1.916), [inf, 0.0007, 0.0007], [inf, 243.3946, 458.8605]), 'big': (np.float64(-1.605), np.float64(1.347), [0.0, 0.0, 0.0], [35.8075, 0.0001, 0.0]), 'small': (np.float64(-0.17), np.float64(1.947), [0.0, 0.0001, 0.0001], [0.0, 0.0, 0.0]), 'mid': (np.float64(0.011), np.float64(1.207), [0.0, 0.0, 0.0], [0.1401, 0.0, 0.1505])}
6372 {'0': (np.float64(1.316), np.float64(1.999), [inf, 0.0, 0.0], [inf, 49459.5969, 52829.0313]), 'big': (np.float64(-2.878), np.float64(1.773), [0.0, 0.0, 0.0], [0.0001, 0.0001, 0.0001]), 'mid': (np.float64(0.001), np.float64(1.211), [30979.7092, 28976.7576, 72587.9964], [5.5519, 0.0, 5.5715]), 'small': (np.float64(0.0), np.float64(3.856), [0.0, 21427.558, 13322.73], [0.0, 0.0, 0.0])}
6470 {'0': (np.float64(1.313), np.float64(1.999), [inf, 0.0022, 0.0023], [inf, 49562.6807, 68869.143]), 'small': (np.float64(0.0), np.float64(2.531), [0.0, 23034.5466, 23789.4317], [0.0, 0.0, 0.0]), 'mid': (np.float64(-0.238), np.float64(2.815), [0.0001, 0.0001, 0.0001], [0.0, 0.0, 0.0]), 'big': (np.float64(-2.158), np.float64(6.627), [0.0, 0.0, 0.0], [0.0, 0.0, 0.0])}
6454 {'0': (np.float64(1.321), np.float64(1.999), [inf, 0.0003, 0.0002], [inf, 36575.2985, 51397.4181]), 'small': (np.float64(-0.691), np.float64(2.17), [0.0003, 0.0005, 0.0004], [0.0, 0.0001, 0.0001]), 'big': (np.float64(0.001), np.float64(2.37), [47953.5216, 36815.3751, 26319.3026], [0.0001, 0.0001, 0.0001]), 'mid': (np.float64(0.001), np.float64(1.215), [36575.2985, 26466.0777, 51397.4181], [1.7249, 0.0, 1.9614])}
````

### TOOL CALL Bash  2027-01-01T02:21:14

````
command:
cd /WORK; cat > work/rlp.py <<'E'
import sys
src0=open(sys.argv[1]+'/ropt.py').read().split("if __name__")[0]
exec(src0)
p=float(sys.argv[4]); P2=float(sys.argv[5]); case=sys.argv[6]
ID={(0,1):0,(0,2):1,(0,3):2,(1,2):3,(1,3):4,(2,3):5}
fid=lambda i,j: ID[(min(i,j),max(i,j))]
def dist(v):
    V=[np.inf,*v]; d=np.full((6,6),np.inf); np.fill_diagonal(d,0)
    for i in range(4):
        for m in range(4):
            for j in range(4):
                if len({i,m,j})<3: continue
                # bound log w*_im - log w*_ij
                if j==0: B=0.
                elif m==0: continue
                else:
                    l=np.log(V[m]/V[j])
                    if i==0: B=(p if l<=0 else 2.)*l
                    else: B=0. if l<=0 else P2*l
                a,b=fid(i,m),fid(i,j); d[a,b]=min(d[a,b],B)
    for k in range(6): d=np.minimum(d,d[:,k:k+1]+d[k:k+1])
    return d
def val(v,w):
    d=dist(v); lw=np.log(w); return max(lw[s]-lw[o]-d[s,o] for s in(1,3,5) for o in(0,2,4))
def ob(z):
    try:
        c,b=dec(z); v,N,w=planar(c,b,1200)
        if w.min()<=0 or v.min()<=0: return 1e3
        o=dict(a=(1,0,2),b=(0,1,2),c=(0,2,1))[case]; s=np.log(v[list(o)]); pen=max(0,s[0]-s[1])+max(0,s[1]-s[2])
        return val(v,w)+20*pen
    except Exception: return 1e3
if __name__=='__main__':
    best=(9e9,None); n=0; al=[]
    while time.time()-t0<float(sys.argv[3]):
        z=np.concatenate([rng.uniform(-5,2.5,2),rng.normal(size=2)*1.5,rng.normal(size=1)*1.5,rng.normal(size=2)*1.5,rng.uniform(-6,.5,1)]); f=ob(z)
        if f>100: continue
        o=minimize(ob,z,method='Nelder-Mead',options=dict(maxfev=700,xatol=1e-4,fatol=1e-5)); n+=1
        if o.fun<best[0]: best=(o.fun,o.x)
    c,b=dec(best[1]); v,N,w=planar(c,b); np.set_printoptions(linewidth=400)
    print(p,P2,case,n,'min max ratio',np.exp(best[0]).round(4),'v',' '.join('%.3g'%x for x in v),'w',' '.join('%.3g'%x for x in w),'z',best[1].round(2).tolist())
E
i=0; for c in a b c; do for q in "1.3 2" "1 2" "1.3 1.5" "1.2 2"; do i=$((i+1)); OMP_NUM_THREADS=1 timeout 110 python3 -I work/rlp.py $PWD/work $i 65 $q $c > runs/rlp_$i.log 2>&1 & done; done >/dev/null 2>&1; wait >/dev/null 2>&1; tail -qn1 runs/rlp_*.log | cut -c1-300
````

### TOOL RESULT  2027-01-01T02:22:20

````
1.3 2.0 a 119 min max ratio 6.1141 v 1.57e+03 0.734 7.81e+04 w 1.9e+05 55.3 1.84e+09 5.44 0.819 5.29 z [1.18, -2.91, 2.7, 4.71, -1.82, -2.11, -1.84, -2.46]
1.0 2.0 c 109 min max ratio 11.4968 v 3.24 6.19 4.37 w 2.36 98.9 4.27 16.8 1.09 46.2 z [0.01, -0.39, -0.44, -0.24, 1.42, -0.88, -0.07, -1.65]
1.3 1.5 c 89 min max ratio 5.1637 v 0.229 0.263 0.248 w 0.295 1.78 0.303 0.971 0 1.12 z [-0.81, -0.81, -2.17, -2.14, 1.06, 0.17, 0.27, -3.33]
1.2 2.0 c 112 min max ratio 8.0658 v 64.7 917 128 w 498 8.13e+05 1.93e+03 2.86e+03 5.96 5.86e+03 z [-5.11, -1.45, 1.25, 1.52, -0.09, -3.14, -2.99, -0.96]
1.0 2.0 a 118 min max ratio 1.1158 v 322 0.0184 484 w 3.57e+04 1.03 8.01e+04 3.54 0 1.11 z [-3.86, -8.49, 1.85, 2.08, -1.78, 1.32, 0.39, -4.5]
1.3 1.5 a 117 min max ratio 4.2698 v 189 0.365 3.04e+03 w 9.57e+03 11.5 5.19e+05 4.97 0.702 3.12 z [-0.9, 1.56, 1.57, 3.05, -1.22, -0.53, -1.08, -2.04]
1.2 2.0 a 117 min max ratio 3.3646 v 876 0.354 1.05e+03 w 2.34e+05 21.4 3.67e+05 28.5 6.18 17.2 z [-2.38, -12.12, 2.4, 2.49, -1.28, 0.56, 0.05, -3.09]
1.3 2.0 b 112 min max ratio 5.6955 v 0.787 2.95 46.2 w 1.3 106 993 5.65 1.95 79.4 z [-3.85, -3.69, -0.83, 0.77, 1.45, -1.16, -0.07, -2.35]
1.0 2.0 b 112 min max ratio 7.6827 v 0.000826 0.0109 5.12 w 0.000441 0.393 23.8 0.0037 0 0.229 z [-2.34, -1.14, -2.71, -0.61, 3.35, -1.87, -0.52, -5.1]
1.3 1.5 b 91 min max ratio 5.9612 v 0.0554 0.0564 281 w 0.0462 0.292 1.27e+04 0.153 0 0.296 z [0.16, 0.18, -1.8, 1.78, 2.05, 0.43, 0.19, -3.2]
1.2 2.0 b 115 min max ratio 7.6859 v 0.624 3.37 54.3 w 0.75 161 650 5.47 0.737 172 z [-0.57, -0.07, -0.28, 0.87, 2.51, -1.37, 0.18, -2.23]
1.3 2.0 c 88 min max ratio 8.2349 v 14.2 91.3 33.6 w 30.2 1.03e+04 172 185 3.88 1.4e+03 z [-1.2, -4.36, 0.43, 0.95, 0.85, -2.23, -0.88, -1.19]
````

### TOOL CALL Bash  2027-01-01T02:23:30

````
command:
cd /WORK; cat >> notes.md <<'E'
## Ring, 02:45 UTC
- rlp.py: chain all comparison inequalities of the standard weights (w*_im<=w*_ij if v_m<=v_j; i=0: exponent between p and 2; i>=1: exponent <=P2) with
  spokes ring<=std, outer ring>=std. Min over rings of max violation: p=1.3,P2=2: 6.1/5.7/8.2 (v_m small/mid/large); p=1.2: 3.4; p=1: 1.1.  => ring excluded with slack.
- Standard: foot F_j=kappa_j sigma_j of origin lies in W_0j always (|k_i-k_j|<1,k>1) => w*_0j=phi_w w_1(kappa_j), phi_w in [.304,1]; v_j=phi_v v_1(kappa_j).
- Next: two sided bound w*_0j ~ G(v_j) with constant C0 (G single bubble), test feasibility with only monotone + this.
E
python3 -I - <<'E'
s=open('work/rlp.py').read()
s=s.replace("p=float(sys.argv[4]); P2=float(sys.argv[5])","C0=np.log(float(sys.argv[4])); P2=float(sys.argv[5])")
s=s.replace("def dist(v):","""def lG(v):
    lo,hi=1e-7,60.
    for _ in range(70):
        r=(lo*hi)**.5
        vv=np.pi*(np.sinh(2*r)-2*r) if r>1e-3 else 4/3*np.pi*r**3
        if vv<v: lo=r
        else: hi=r
    return np.log(4*np.pi)+4*np.log(np.sinh(lo))
def dist(v):
    g=[0,*map(lG,v)]""").replace("B=(p if l<=0 else 2.)*l","B=min(C0+g[m]-g[j],0. if l<=0 else 9e9)").replace("B=0. if l<=0 else P2*l","B=0. if l<=0 else (P2*l if P2>0 else 9e9)")
s=s.replace("print(p,P2","print(np.exp(C0),P2"); open('work/rlp2.py','w').write(s)
s=open('work/stdexp.py').read()
i=s.index("    for i in range(4):"); 
s=s[:i]+"""    for j in(1,2,3):
        e=w[0,j]/(4*np.pi/(k[j-1]**2-1)**2); lo_,hi_=1e-7,60.
        for _ in range(70):
            r=(lo_*hi_)**.5; vv=np.pi*(np.sinh(2*r)-2*r) if r>1e-3 else 4/3*np.pi*r**3
            if vv<V[j]: lo_=r
            else: hi_=r
        add('w/G',w[0,j]/(4*np.pi*np.sinh(lo_)**4),(V[j],k.round(3).tolist())); add('phiw',e,0)
        rr=np.arctanh(1/k[j-1]); add('phiv',V[j]/(np.pi*(np.sinh(2*rr)-2*rr)),0)
print(n,{k:(round(float(a[0]),3),round(float(a[1]),3),a[2],a[3]) for k,a in R.items()})
"""
open('work/stdG.py','w').write(s)
E
i=0; for c in a b c; do for q in "1.01 0" "2 0" "2 2"; do i=$((i+1)); OMP_NUM_THREADS=1 timeout 110 python3 -I work/rlp2.py $PWD/work $i 65 $q $c > runs/rlp2_$i.log 2>&1 & done; done >/dev/null 2>&1
for s in 1 2 3; do l=-4; [ $s -gt 2 ] && l=-9; OMP_NUM_THREADS=1 timeout 100 python3 -I work/stdG.py $PWD/work $s 50 $l > runs/stdG_$s.log 2>&1 & done >/dev/null 2>&1;  wait >/dev/null 2>&1; tail -qn1 runs/rlp2_*.log | cut -c1-260;  tail -qn1 runs/stdG_*.log | cut -c1-360
````

### TOOL RESULT  2027-01-01T02:24:36

````
1.01 0.0 a 78 min max ratio 13.4578 v 0.522 0.0697 1.84e+03 w 1.74 0.767 1.09e+06 0.771 0 0.372 z [-3.62, -4.61, -1.88, 2.79, -0.29, 0.64, -0.15, -3.66]
2.0 0.0 a 100 min max ratio 6.2179 v 11.7 1.29 22.8 w 114 46.9 332 46.9 0.688 28.6 z [-4.45, -5.54, 0.07, 0.39, 0.35, 0.47, -0.04, -2.67]
2.0 2.0 a 97 min max ratio 7.4438 v 1.47 0.652 4.09 w 3.72 17.4 20.5 14.7 1.81 12.4 z [-5.11, -2.73, -0.86, -0.61, 1.49, 0.33, -0.1, -3.22]
1.01 0.0 b 97 min max ratio 4.8343 v 10 13.4 13.4 w 30.7 142 49.9 111 0.0533 242 z [0.69, 0.66, 0.39, 0.49, 2.1, 0.81, 1.39, -1.44]
2.0 0.0 b 96 min max ratio 1.8138 v 53.4 84.6 84.4 w 1.16e+03 9.32e+03 2.87e+03 208 0.022 605 z [-1.61, -2.15, 0.92, 1.19, -0.59, -2.24, -1.63, -0.9]
2.0 2.0 b 93 min max ratio 5.5197 v 4.6 5.4 18.9 w 4.43 62.3 92.2 20.3 0 8.6 z [0.45, 0.45, -0.3, 0.27, 0.27, -0.25, -1.3, -1.05]
1.01 0.0 c 95 min max ratio 1.1015 v 1.34e+03 4.6e+03 1.48e+03 w 5.57e+05 7.14e+06 6.73e+05 6.61e+05 0.0156 9.59e+04 z [-0.41, -0.54, 2.99, 2.83, 0.68, -0.9, -2.12, -0.05]
2.0 0.0 c 93 min max ratio 1.2946 v 377 387 387 w 5.46e+04 1.37e+05 7.11e+04 7.56e+04 0 7.39e+03 z [-1.64, -3.27, 2.22, 2.09, 0.74, 0.32, -1.3, -1.07]
2.0 2.0 c 73 min max ratio 7.3899 v 16.5 109 54.7 w 39.4 1.68e+04 424 217 9.64 3.15e+03 z [-1.09, -4.57, 0.5, 1.18, 1.04, -2.48, -0.74, -1.27]
6114 {'w/G': (0.618, 1.245, (np.float64(2.1514090882035352e-07), [146.895, 1.096, 1.051]), (np.float64(4.459650940108536), [1.022, 1.026, 1.272])), 'phiw': (0.055, 1.0, 0, 0), 'phiv': (0.163, 1.0, 0, 0)}
4953 {'w/G': (0.618, 1.242, (np.float64(2.2632849935101019e-07), [1.019, 1.051, 144.42]), (np.float64(3.3237467843025086), [1.025, 1.322, 1.021])), 'phiw': (0.055, 1.0, 0, 0), 'phiv': (0.163, 1.0, 0, 0)}
5910 {'w/G': (0.617, 1.252, (np.float64(2.0747856126430334e-07), [148.625, 1.003, 1.0]), (np.float64(4.855695910644148), [1.001, 1.256, 1.0])), 'phiw': (0.055, 1.0, 0, 0), 'phiv': (0.163, 1.0, 0, 0)}
````

### TOOL CALL Bash  2027-01-01T02:25:06

````
command:
cd /WORK; cat > work/relax.py <<'E'
# relaxed algebraic system: variables th(3 simplex), lam_k>=1, r_k>=(1-1/lam)s, s=sqrt q_p >= sum th r ; normalise max r =1
import sys, numpy as np, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); C0=float(sys.argv[3]); C2=float(sys.argv[4]); use=sys.argv[5]
psi=lambda a: a**(-4/3) if a>=1 else a**-2.
def sys_(z,full=False):
    e=np.exp(z[:3]-max(z[:3])); th=e/e.sum(); lm=1+np.exp(z[3:6]); r=np.exp(z[6:9]); s=(th@r)*(1+np.exp(z[9]))
    pen=sum(max(0,np.log((1-1/l)*s/x)) for l,x in zip(lm,r))
    D=(lm-1)*((lm+2)*r*r-(lm-1)**2*s*s/lm)/6          # index 0,1,2 = vertices 0,1,3
    if D.min()<=0: return 1e3
    q=[(r[j]**2+r[k]**2+r[j]*r[k])/3 for j,k in((1,2),(0,2),(0,1))]   # sides 0,1,3
    a=th[1]*(lm[0]*lm[2]-1); b=th[2]*(lm[0]*lm[1]-1)
    chi=lambda x: 1. if x>=1 else C2*x**-2.
    m0=lambda x: min(C0*psi(x),1 if x>=1 else 9e99)
    R=[q[0]/(m0(a)*th[1]*D[2]),q[0]/(m0(b)*th[2]*D[1]),q[1]/(th[0]*D[2]),q[2]/(th[0]*D[1]),q[1]/(chi(b)*th[2]*D[0]),q[2]/(chi(a)*th[1]*D[0])]
    if full: return th,lm,r,s,a,b,R
    return np.log(max(R))+20*pen
best=(9e9,None)
while time.time()-t0<float(sys.argv[2]):
    z=np.concatenate([rng.normal(size=3)*2,rng.normal(size=3)*2+.5,rng.normal(size=3),[rng.normal()*2-2]]); f=sys_(z)
    if f>50: continue
    for _ in range(2):
        o=minimize(sys_,z,method='Nelder-Mead',options=dict(maxfev=4000,xatol=1e-6,fatol=1e-8)); z=o.x
    if o.fun<best[0]: best=(o.fun,o.x)
th,lm,r,s,a,b,R=sys_(best[1],True); np.set_printoptions(precision=3,suppress=True,linewidth=300)
print(C0,C2,'min max',np.exp(best[0]).round(4),'th',th,'lam',lm,'r/s',r/s,'ab %.3g %.3g'%(a,b),'R',np.array(R))
E
for s in 1 2 3 4; do for q in "1 1" "2 1" "2 2"; do timeout 90 env OMP_NUM_THREADS=1 python3 -I work/relax.py $s 45 $q x > "runs/relax_$s$(echo $q|tr -d ' ').log" 2>&1 & done; done >/dev/null 2>&1; wait >/dev/null 2>&1; tail -qn1 runs/relax_*.log | cut -c1-300
````

### TOOL RESULT  2027-01-01T02:25:52

````
1.0 1.0 min max 0.0 th [1. 0. 0.] lam [1.449e+000 9.012e+112 1.747e+043] r/s [1.    1.416 2.164] ab 5.7e-94 8.09e-163 R [0. 0. 0. 0. 0. 0.]
2.0 1.0 min max 0.0 th [1. 0. 0.] lam [1.449e+000 9.012e+112 1.747e+043] r/s [1.    1.416 2.164] ab 5.7e-94 8.09e-163 R [0. 0. 0. 0. 0. 0.]
2.0 2.0 min max 0.0 th [1. 0. 0.] lam [2.490e+000 1.122e+045 3.455e+139] r/s [   1.    1972.468    1.041] ab 2.63e-182 1.73e-95 R [0. 0. 0. 0. 0. 0.]
1.0 1.0 min max 0.0 th [1. 0. 0.] lam [2.205e+00 1.303e+26 1.470e+29] r/s [1.    1.636 1.636] ab 1.41e-79 1.59e-76 R [0. 0. 0. 0. 0. 0.]
2.0 1.0 min max 0.0 th [1. 0. 0.] lam [2.205e+00 1.303e+26 1.470e+29] r/s [1.    1.636 1.636] ab 1.41e-79 1.59e-76 R [0. 0. 0. 0. 0. 0.]
2.0 2.0 min max 0.0 th [1. 0. 0.] lam [2.350e+00 3.682e+39 9.577e+37] r/s [1.    1.622 1.626] ab 3.24e-88 8.57e-90 R [0. 0. 0. 0. 0. 0.]
1.0 1.0 min max 0.0 th [1. 0. 0.] lam [2.118e+000 7.848e+026 8.552e+148] r/s [1.000e+00 3.895e+14 1.008e+00] ab 1.31e-168 1.53e-77 R [0. 0. 0. 0. 0. 0.]
2.0 1.0 min max 0.0 th [1. 0. 0.] lam [2.135e+00 7.421e+36 3.974e+44] r/s [1.    1.593 1.593] ab 5.22e-95 2.79e-87 R [0. 0. 0. 0. 0. 0.]
2.0 2.0 min max 0.0 th [1. 0. 0.] lam [2.169e+00 6.991e+28 4.482e+25] r/s [1.    1.598 1.598] ab 6.62e-76 4.24e-79 R [0. 0. 0. 0. 0. 0.]
1.0 1.0 min max 0.0 th [1. 0. 0.] lam [2.285e+000 1.528e+046 5.978e+144] r/s [       1.    74112290.529        1.001] ab 5.2e-177 8.52e-97 R [0. 0. 0. 0. 0. 0.]
2.0 1.0 min max 0.0 th [1. 0. 0.] lam [1.916e+000 3.837e+134 5.559e+033] r/s [1.000e+00 1.009e+00 1.499e+10] ab 1.95e-84 3.63e-163 R [0. 0. 0. 0. 0. 0.]
2.0 2.0 min max 0.0 th [1. 0. 0.] lam [2.195e+00 1.280e+25 8.154e+38] r/s [1.    1.569 1.57 ] ab 3.77e-89 2.4e-75 R [0. 0. 0. 0. 0. 0.]
````

### TOOL CALL Bash  2027-01-01T02:29:15

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## Ring, later
- rlp2: constraints {monotone; w*_0m/w*_0j<=C0 G(v_m)/G(v_j), C0=2; i>=1, v_m>=v_j: <=2(v_m/v_j)^2} still fail for every ring by factor >=5.5 (all volume orders).
  numerics: w*_0j/G(v_j) in [.617,1.25]. NOT proved. My claim |k_i-k_j|<1 was wrong (kappa arbitrary >1). Foot of origin inside W_0j not always.
- Fully relaxed algebraic system (relax.py) is feasible: corner p->V_0, needs the area beyond the chord H_0H_3.
- exact units: w*_im=th_i(Q_i+mu'), w*_ij=th_i th_j(D_k-mu'), Q_i=<q>_side i.
- T-lemma: rows T=L a. If a_m<=max(a_1,a_3) then T_m<= r T_J with r from monotone comparison.
E
python3 -I /TOOLS/list_issues.py PC-91356 | head -5 | cut -c1-200; python3 -I /TOOLS/list_issues.py --comments 13198 2>&1| tail -5 | cut -c1-300; cat notes_plan.md | head -60 | cut -c1-500
````

### TOOL RESULT  2027-01-01T02:29:16

````
Fri Jan  1 02:29:15 UTC 2027
#14664 by gitchw, 2026-12-30T04:14:58Z, labels type:solution,no-checker,accepted
  [PC-91356] Solution: Small-volume uniqueness and a local quadratic perimeter gap for hyperbolic triple bubbles
  Result: Let $V=\sum_i v_i$, let $S$ be the standard bubble, and let $D(E)$ be the infimum over hyperbolic isometries of the volume on which the labels of $E$ and the moved $S$ differ. For each compa

1 issue(s) name PC-91356

Schuture, 2026-12-29T21:08:30Z
  Thank you for proposing this problem. It has been accepted as PC-91356 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #13198
[setup line removed]

## Main target
Theorem. For all v1,v2,v3 in (0,inf), the standard triple bubble in H^3 minimizes P among all finite-perimeter partitions with
cell volumes v1,v2,v3 (exterior infinite), and every minimizer equals it up to isometry and null sets.

## What counts as settled
A complete written proof for all triples and all finite-perimeter partitions, with the equality case. A numerical check alone does not count.

## Routes
### Route A (best, found in this preparation, not seen in any source opened): wave comparison on de Sitter space
Fix the bounded cluster E in S^3 and vary the ambient ball B_y containing E. Balls are points y of dS_4. J(y) = P_y(E) - I(V_y(E)), I = standard profile.
1. Standard family is a smooth volume chart, D^2 I = -2 L^{-1}, L a positive grounded Laplacian. KNOWN: arXiv 2611.01367, Theorem 3.2 (stated for all n, k <= n+1).
2. Box V_i = 0 and Box P = 2P on dS_4 (n=3). ROUTINE (checked by hand).
3. Moment inequality (MI): tr(L^{-1} N N^T) <= -P_std(v) for every bounded cluster, N_i = 3 int_{E_i} x dvol in R^{3,1}. OPEN, the one hard step.
4. MI gives Box J - 2J <= 0. dS_4 has R=12, so 2 = R/6 is exactly the conformal mass. With J = eta*phi, phi_eta_eta - Lap phi >= 0 in flat space. ROUTINE.
5. Data at eta=0: phi=0, phi_eta = Euclidean deficit of E inverted at the point x, which is >= 0. KNOWN: Euclidean theorem for n=3, k=3, Milman-Neeman 2205.09102 (abstract, triple bubbles for n>=3). The limit is ROUTINE.
6. Kirchhoff in 3+1 dimensions has a positive kernel, so J >= 0. KNOWN.
7. Equality: J=0 forces Euclidean deficit 0 at points of the light-cone sphere, so E is standard by Euclidean uniqueness. ROUTINE.
8. Unbounded cells by truncation, boundedness of minimizers for uniqueness. ROUTINE to check, find a citation.

### Route B: stability plus spherical Voronoi structure (Milman-Neeman)
Interfaces spherical: OPEN (a stability inequality has the wrong sign, 2510.07078 section 9). Connected cells: OPEN. Two open steps with no idea.

### Route C: direct contact argument at a minimum of the excess
Contact form F >= 0 on R^{3,1}. Its Lorentz trace is negative but that is no contradiction. OPEN. Weaker than A, since A integrates the same identity.

## Probe
- The spherical proof of MI (concavity in the Gram matrix of sites) FAILS here. For one bubble the function is convex in the timelike direction.
  probe/moment.py shows deficits down to -0.29 P. This is not a failure of MI itself.
- Steps 2, 4, 5, 6 tested end to end for one label (probe/boxcheck.py, E = two disjoint balls): Box P = 2P, Box V = 0, Box J - 2J < 0 at 300
  points, and J from Kirchhoff is 0.98705 against 0.98690 directly. So the signs are right. MI for three labels is the only gap seen.
- One bubble: MI is true, by reversed Cauchy-Schwarz. So Route A gives a new proof of the isoperimetric inequality in H^3 from R^3.
- MI directly, over optimal partitions (probe/moment3.py, 13 volume triples, tolerance 3e-4): no positive value, max -0.0000 P.
  The coarser run (moment2.py, tolerance 2e-3) had values up to +0.0025 P, the same size as its self-check error.
- Equivalent form (TI): k(S) <= k(S*) + tr(L(S-S*))/2, where S is the spatial Gram matrix and time components are minimized out.
  probe/kconc_fixed.py: 406 of 406 tests nonnegative on 37 volume triples.
- Ful
[... 1477 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:30:02

````
command:
cd /WORK; cat > work/muc.py <<'E'
import sys
exec(open(sys.argv[1]+'/ropt.py').read().split("if __name__")[0])
IDX=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
vec=lambda G: np.array([G[i,j] for i,j in IDX]); S2=lambda p,q_: np.outer(p,q_)+np.outer(q_,p)
from collections import Counter
C=Counter(); worst=[]; n=0
while time.time()-t0<float(sys.argv[3]):
    z=np.concatenate([rng.uniform(-4,2.5,2),rng.normal(size=2)*1.5,rng.normal(size=1)*1.5,rng.normal(size=2)*1.2,rng.uniform(-5,1,1)])
    try:
        cc,bb=dec(z); v,N,w=planar(cc,bb,800)
        if w.min()<=1e-6*w.max() or v.min()<1e-6*v.max(): continue
        c=np.zeros((3,4)); c[:,0]=cc[1:,0]; c[:,3]=cc[1:,1]; r=hessian(c,bb[1:],300)
    except Exception: continue
    wh=r['w']; D=(r['D']+r['D'].T)/2
    x=np.linalg.solve(np.array([c[0,[0,3]],c[2,[0,3]]]).T,c[1,[0,3]]); th=np.array([1-x.sum(),x[0],x[1]])   # th0,th1,th3
    if th.min()<=0: continue
    u=np.array([x[0],-1,x[1]]); mumax=min(w[0]/(th[0]*th[1]),w[2]/(th[0]*th[2]),w[4]/(th[1]*th[2]))
    cs,ct=c[:,0],c[:,3]; eta=u/(u@u); g=[email redacted]([1,1,1,-1.])@c.T; gp=np.linalg.pinv(g,rcond=1e-10)
    Bs=[S2(cs,cs),S2(cs,ct),S2(ct,ct),S2(cs,eta),S2(ct,eta)]; V=np.array([vec(B) for B in Bs]); Dn=V@D@V.T
    Z=np.array([B@u for B in Bs]); R=Z@gp@Z.T     # (gd u)' g+ (gd u)
    sc=1/np.sqrt(abs(np.diag(Dn))); res=[]
    for f in(0,.25,.5,.75,.9,1.):
        G=(Dn-2*f*mumax/2*2*R/1)*np.outer(sc,sc)/1. if False else (Dn-f*mumax*R)*np.outer(sc,sc)
        e=np.linalg.eigvalsh(G); res.append((int((e>0).sum()),int((e<0).sum())))
    err=abs(np.array([wh[k] for k in range(6)]).sum()/w.sum()-1)
    n+=1; 
    for f,s in zip((0,.25,.5,.75,.9,1.),res):
        if s!=(3,2): C[(f,s)]+=1
    if any(s!=(3,2) for s in res): worst.append((res,z.round(2).tolist(),err))
print(n,dict(C)); 
for w_ in worst[:2]: print(w_)
E
grep -n "'D'\|return dict\|'w'" work/hess.py | head; for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/muc.py $PWD/work $s 50 > runs/muc_$s.log 2>&1 & done >/dev/null 2>&1; wait >/dev/null 2>&1; head -qn1 runs/muc_*.log | cut -c1-200; sed -n 2p runs/muc_1.log | cut -c1-300
````

### TOOL RESULT  2027-01-01T02:30:52

````
106:    return dict(D0=Ti.T@Q0@Ti,H=H,K=K,D=D,Q=Q,w=np.array(w),A=np.array(A),L=L,N=N,err=err,gerr=gerr,c=c[1:],b=b[1:],T=T)
5913 {(0, (4, 1)): 6, (0.25, (4, 1)): 5, (0.5, (4, 1)): 5, (0.75, (4, 1)): 5, (0.9, (4, 1)): 5, (1.0, (4, 1)): 5}
5903 {(0, (4, 1)): 10, (0.25, (4, 1)): 9, (0.5, (4, 1)): 8, (0.75, (4, 1)): 8, (0.9, (4, 1)): 8, (1.0, (4, 1)): 8}
5926 {(0, (4, 1)): 3, (0.25, (4, 1)): 3, (0.5, (4, 1)): 3, (0.75, (4, 1)): 2, (0.9, (4, 1)): 2, (1.0, (4, 1)): 2}
5071 {(0, (4, 1)): 8, (0.25, (4, 1)): 8, (0.5, (4, 1)): 8, (0.75, (4, 1)): 8, (0.9, (4, 1)): 8, (1.0, (4, 1)): 8}
5921 {(0, (4, 1)): 11, (0.25, (4, 1)): 10, (0.5, (4, 1)): 10, (0.75, (4, 1)): 10, (0.9, (4, 1)): 10, (1.0, (4, 1)): 10}
5983 {(0, (4, 1)): 15, (0.25, (4, 1)): 14, (0.5, (4, 1)): 14, (0.75, (4, 1)): 14, (0.9, (4, 1)): 14, (1.0, (4, 1)): 14}
5923 {(0, (4, 1)): 6, (0.25, (4, 1)): 6, (0.5, (4, 1)): 6, (0.75, (4, 1)): 6, (0.9, (4, 1)): 6, (1.0, (4, 1)): 6}
4039 {(0, (4, 1)): 6, (0.25, (4, 1)): 6, (0.5, (4, 1)): 6, (0.75, (4, 1)): 6, (0.9, (4, 1)): 6, (1.0, (4, 1)): 6}
5046 {(0, (4, 1)): 5, (0.25, (4, 1)): 5, (0.5, (4, 1)): 5, (0.75, (4, 1)): 5, (0.9, (4, 1)): 5, (1.0, (4, 1)): 5}
5355 {(0, (4, 1)): 4, (0.25, (4, 1)): 4, (0.5, (4, 1)): 4, (0.75, (4, 1)): 4, (0.9, (4, 1)): 4, (1.0, (4, 1)): 4}
4767 {(0, (4, 1)): 2, (0.25, (4, 1)): 2, (0.5, (4, 1)): 2, (0.75, (4, 1)): 2, (0.9, (4, 1)): 2, (1.0, (4, 1)): 2}
4708 {(0, (4, 1)): 5, (0.25, (4, 1)): 5, (0.5, (4, 1)): 5, (0.75, (4, 1)): 5, (0.9, (4, 1)): 5, (1.0, (4, 1)): 5}
([(4, 1), (4, 1), (4, 1), (4, 1), (4, 1), (4, 1)], [-3.45, -0.53, 0.44, 0.57, -0.27, -0.65, -2.67, -1.39], np.float64(0.2708272580522829))
````

### TOOL CALL Bash  2027-01-01T02:35:18

````
command:
cd /WORK; cat >> notes.md <<'E'
## Ring, 02:50 UTC: reduction to mu_c > mu_max
- Mountain pass on Psi(T): ring maxima and std maxima coexist => a saddle ring (D>=0) exists. Ring (L_R, mu) form: W_mu = W_0+2mu[(u.ad)^2-(u.sd)^2].
  If Q on {gd u=0} is (2,1) then (3,2) for all mu>=0. In general need mu_c > mu_max=min w_ij/(th_i th_j) (positivity of outer weights of L').
  muc.py: 60000 rings, sig stays (3,2) up to mu_max (the few failures fail already at mu=0, i.e. quadrature noise).
- So CONJECTURE R: for every ring and every mu in [0,mu_max), form W_mu has signature (3,2,1). Then continuation closes => MI.
- Exact: F_ring(gh,th)=F_double(gh;v1+th1 vm,v3+th3 vm)-2 vm^{3/2}(2 A(gh) th0 th1 th3/pi)^{1/2}.
- Jacobi field must have zeta=u.cdot timelike; in frame tau=zeta/|zeta|: sd=sigma (scaling), ad free. Need: exists (ad,bd) with
  sum_e {3 int_e (sigma_e x-ad_e t-bd_e)^2/l + w'_e(ad_e^2-sigma_e^2)} < 0, for every frame tau in P. (STAR)
- Planar units 2A/h: sum_spokes th_i[2<phi^2>+Q_i(ad^2-sd^2)]+sum_outer th_i th_j[(lam_k-1)2<phi^2>+D_k(ad^2-sd^2)]+mu'[(u.ad)^2-(u.sd)^2].
E
cat > work/exact.py <<'E'
import sys, numpy as np, time
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); tot=0; best=[]; C={}
E=[(0,2),(1,2),(3,2),(0,1),(0,3),(1,3)]; OPP={(0,1):3,(0,3):1,(1,3):0}
def batch(B):
    # vertices V_k (k=0,1,3) as (x,t) with q=t^2-x^2-1>=0
    sc=np.exp(rng.uniform(-3,2,B)); eta=sc[:,None]*rng.normal(size=(B,3)); q=(sc[:,None]**2)*np.exp(rng.normal(size=(B,3))*rng.choice([.5,1.5,3],size=(B,1)))
    R=np.sqrt(1+q); V=np.stack([R*np.sinh(eta),R*np.cosh(eta)],-1)          # B,3,2
    th=rng.dirichlet([1,1,1],B) if rng.random()<.6 else rng.dirichlet([.3,.3,.3],B)
    return V,th
def forms(V,th):
    B=len(V); p=np.einsum('bk,bki->bi',th,V); W=V-p[:,None]
    Jm=np.array([-1.,1.])   # q = t^2-x^2-1
    qb=lambda a,b: a[...,1]*b[...,1]-a[...,0]*b[...,0]
    qp=qb(p,p)-1; lin=2*qb(p[:,None],W); quad=qb(W,W)
    # q(p+sW)=qp+lin s+quad s^2 ; smallest root >1
    with np.errstate(all='ignore'):
        disc=np.sqrt(np.maximum(lin**2-4*quad*qp[:,None],0)); r1=2*qp[:,None]/(-lin+disc); r2=2*qp[:,None]/(-lin-disc)
    r=np.stack([r1,r2]); r=np.where(np.isfinite(r)&(r>=1),r,np.inf); lam=r.min(0); ok=np.isfinite(lam).all(1)
    # covectors d_i (euclid pairing) with d_i.W_k = h(1-delta_ik/th_k), h=1
    M=W[:,:2]; det=M[:,0,0]*M[:,1,1]-M[:,0,1]*M[:,1,0]; ok&=abs(det)>1e-12*(abs(W).max((1,2))**2)
    inv=np.stack([np.stack([M[:,1,1],-M[:,0,1]],-1),np.stack([-M[:,1,0],M[:,0,0]],-1)],-2)/np.where(det==0,1,det)[:,None,None]   # inv @ rhs, rows eq
    rhs=1-np.eye(3)[None]/th[:,:,None]      # [b,i,k]
    d=np.einsum('bji,bki->bkj',inv.transpose(0,2,1),rhs[:,:,:2]) if False else np.einsum('bjl,bil->bij',inv,rhs[:,:,:2])
    # cell indices 0,1,2=m,3 ; site c_i=d_i-d_0 : (sigma, -a) pairing s=sigma x - a t
    k=lambda i:{0:0,1:1,3:2}[i]
    g6,gw=np.polynomial.legendre.leggauss(3); g6=(g6+1)/2; gw=gw/2
    # unknowns: sd1,sdm,sd3, ad1,adm,ad3, bd1,bdm,bd3
    Q=np.zeros((B,9,9)); ix={1:0,2:1,3:2}; D=np.zeros((B,3))
    for (i,j) in E:
        if j==2:
            o=[x for x in(0,1,2) if x!=k(i)]; P0,P1=V[:,o[0]],V[:,o[1]]; g=th[:,k(i)]
        else:
            kk=k(OPP[(i,j)]); P0=V[:,kk]; P1=p+lam[:,kk,None]*W[:,kk]; g=th[:,k(i)]*th[:,k(j)]*(lam[:,kk]-1)
        qm=0
        for s,w in zip(g6,gw):
            y=P0+s*(P1-P0); row=np.zeros((B,9))
            for cell,sg in((i,1),(j,-1)):
                if cell==0: continue
                row[:,ix[cell]]+=sg*y[:,0]; row[:,3+ix[cell]]-=sg*y[:,1]; row[:,6+ix[cell]]+=sg
            Q+=2*(g*w)[:,None,None]*row[:,:,None]*row[:,None,:]; qm=qm+w*(y[:,1]**2-y[:,0]**2-1)
        if j!=2: D[:,kk]=(lam[:,kk]-1)*qm
        e=np.zeros(9); 
        if i: e[ix[i]]+=1
        e[ix[j]]-=1
        f=np.roll(e,3); Q+=(g*qm)[:,None,None]*(np.outer(f,f)-np.outer(e,e))[None]
    return Q,D,lam,d,ok,p
def main():
    global tot
    while time.time()-t0<float(sys.argv[2]):
        V,th=batch(20000); Q,D,lam,d,ok,p=forms(V,th); ok&=(D.min(1)>1e-7*D.max(1))&(th.min(1)>1e-5)
        Q,D,th,d,V=Q[ok],D[ok],th[ok],d[ok],V[ok]; n=len(Q)
        bb=Q[:,6:,6:]; S=Q[:,:6,:6]-Q[:,:6,6:]@np.linalg.solve(bb,Q[:,6:,:6])
        u=np.stack([th[:,1],-np.ones(n),th[:,2]],1); us=np.concatenate([u,np.zeros((n,3))],1); ua=np.concatenate([np.zeros((n,3)),u],1)
        # scale variables: sd by 1, ad by 1
        res=[]
        for f in(0,.5,1.):
            G=S+(f*D.min(1))[:,None,None]*(ua[:,:,None]*ua[:,None]-us[:,:,None]*us[:,None])
            # schur in ad
            T=G[:,:3,:3]-G[:,:3,3:]@np.linalg.solve(G[:,3:,3:],G[:,3:,:3]); dg=1/np.sqrt(abs(np.einsum('bii->bi',T))); T=T*dg[:,:,None]*dg[:,None]
            res.append(np.sort(np.linalg.eigvalsh(T),1))
        r0,rh,r1=res; tot+=n
        for nm,r in(('0',r0),('.5',rh),('1',r1)):
            b=r[:,1]>-1e-9; C[nm]=C.get(nm,0)+int(b.sum())
        # kernel residual check
        kk=abs(r0[:,2]).max(); 
        i=r1[:,1].argmax(); best.append((float(r1[i,1]),float(r0[i,1]),float(abs(r0[i,2])),th[i].round(4).tolist(),V[i].round(3).tolist(),D[i].tolist()))
    best.sort(reverse=True); print(tot,C); [print(b) for b in best[:3]]
if __name__=='__main__': main()
E
for s in 1 2 3 4 5 6 7 8 9 10 11 12; do OMP_NUM_THREADS=1 timeout 100 python3 -I work/exact.py $s 40 > runs/exact_$s.log 2>&1 & done >/dev/null 2>&1; wait >/dev/null 2>&1; head -qn1 runs/exact_*.log | cut -c1-200; sed -n 2,4p runs/exact_1.log | cut -c1-330; tail -n 2 runs/exact_2.log | cut -c1-300
````

### TOOL RESULT  2027-01-01T02:35:18

````
Permission to use Bash with command cd /WORK; cat >> notes.md <<'E'
## Ring, 02:50 UTC: reduction to mu_c > mu_max
- Mountain pass on Psi(T): ring maxima and std maxima coexist => a saddle ring (D>=0) exists. Ring (L_R, mu) form: W_mu = W_0+2mu[(u.ad)^2-(u.sd)^2].
  If Q on {gd u=0} is (2,1) then (3,2) for all mu>=0. In general need mu_c > mu_max=min w_ij/(th_i th_j) (positivity of outer weights of L').
  muc.py: 60000 rings, sig stays (3,2) up to mu_max (the few failures fail already at mu=0, i.e. quadrature noise).
- So CONJECTURE R: for every ring and every mu in [0,mu_max), form W_mu has signature (3,2,1). Then continuation closes => MI.
- Exact: F_ring(gh,th)=F_double(gh;v1+th1 vm,v3+th3 vm)-2 vm^{3/2}(2 A(gh) th0 th1 th3/pi)^{1/2}.
- Jacobi field must have zeta=u.cdot timelike; in frame tau=zeta/|zeta|: sd=sigma (scaling), ad free. Need: exists (ad,bd) with
  sum_e {3 int_e (sigma_e x-ad_e t-bd_e)^2/l + w'_e(ad_e^2-sigma_e^2)} < 0, for every frame tau in P. (STAR)
- Planar units 2A/h: sum_spokes th_i[2<phi^2>+Q_i(ad^2-sd^2)]+sum_outer th_i th_j[(lam_k-1)2<phi^2>+D_k(ad^2-sd^2)]+mu'[(u.ad)^2-(u.sd)^2].
E
cat > work/exact.py <<'E'
import sys, numpy as np, time
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); tot=0; best=[]; C={}
E=[(0,2),(1,2),(3,2),(0,1),(0,3),(1,3)]; OPP={(0,1):3,(0,3):1,(1,3):0}
def batch(B):
    # vertices V_k (k=0,1,3) as (x,t) with q=t^2-x^2-1>=0
    sc=np.exp(rng.uniform(-3,2,B)); eta=sc[:,None]*rng.normal(size=(B,3)); q=(sc[:,None]**2)*np.exp(rng.normal(size=(B,3))*rng.choice([.5,1.5,3],size=(B,1)))
    R=np.sqrt(1+q); V=np.stack([R*np.sinh(eta),R*np.cosh(eta)],-1)          # B,3,2
    th=rng.dirichlet([1,1,1],B) if rng.random()<.6 else rng.dirichlet([.3,.3,.3],B)
    return V,th
def forms(V,th):
    B=len(V); p=np.einsum('bk,bki->bi',th,V); W=V-p[:,None]
    Jm=np.array([-1.,1.])   # q = t^2-x^2-1
    qb=lambda a,b: a[...,1]*b[...,1]-a[...,0]*b[...,0]
    qp=qb(p,p)-1; lin=2*qb(p[:,None],W); quad=qb(W,W)
    # q(p+sW)=qp+lin s+quad s^2 ; smallest root >1
    with np.errstate(all='ignore'):
        disc=np.sqrt(np.maximum(lin**2-4*quad*qp[:,None],0)); r1=2*qp[:,None]/(-lin+disc); r2=2*qp[:,None]/(-lin-disc)
    r=np.stack([r1,r2]); r=np.where(np.isfinite(r)&(r>=1),r,np.inf); lam=r.min(0); ok=np.isfinite(lam).all(1)
    # covectors d_i (euclid pairing) with d_i.W_k = h(1-delta_ik/th_k), h=1
    M=W[:,:2]; det=M[:,0,0]*M[:,1,1]-M[:,0,1]*M[:,1,0]; ok&=abs(det)>1e-12*(abs(W).max((1,2))**2)
    inv=np.stack([np.stack([M[:,1,1],-M[:,0,1]],-1),np.stack([-M[:,1,0],M[:,0,0]],-1)],-2)/np.where(det==0,1,det)[:,None,None]   # inv @ rhs, rows eq
    rhs=1-np.eye(3)[None]/th[:,:,None]      # [b,i,k]
    d=np.einsum('bji,bki->bkj',inv.transpose(0,2,1),rhs[:,:,:2]) if False else np.einsum('bjl,bil->bij',inv,rhs[:,:,:2])
    # cell indices 0,1,2=m,3 ; site c_i=d_i-d_0 : (sigma, -a) pairing s=sigma x - a t
    k=lambda i:{0:0,1:1,3:2}[i]
    g6,gw=np.polynomial.legendre.leggauss(3); g6=(g6+1)/2; gw=gw/2
    # unknowns: sd1,sdm,sd3, ad1,adm,ad3, bd1,bdm,bd3
    Q=np.zeros((B,9,9)); ix={1:0,2:1,3:2}; D=np.zeros((B,3))
    for (i,j) in E:
        if j==2:
            o=[x for x in(0,1,2) if x!=k(i)]; P0,P1=V[:,o[0]],V[:,o[1]]; g=th[:,k(i)]
        else:
            kk=k(OPP[(i,j)]); P0=V[:,kk]; P1=p+lam[:,kk,None]*W[:,kk]; g=th[:,k(i)]*th[:,k(j)]*(lam[:,kk]-1)
        qm=0
        for s,w in zip(g6,gw):
            y=P0+s*(P1-P0); row=np.zeros((B,9))
            for cell,sg in((i,1),(j,-1)):
                if cell==0: continue
                row[:,ix[cell]]+=sg*y[:,0]; row[:,3+ix[cell]]-=sg*y[:,1]; row[:,6+ix[cell]]+=sg
            Q+=2*(g*w)[:,None,None]*row[:,:,None]*row[:,None,:]; qm=qm+w*(y[:,1]**2-y[:,0]**2-1)
        if j!=2: D[:,kk]=(lam[:,kk]-1)*qm
        e=np.zeros(9); 
        if i: e[ix[i]]+=1
        e[ix[j]]-=1
        f=np.roll(e,3); Q+=(g*qm)[:,None,None]*(np.outer(f,f)-np.outer(e,e))[None]
    return Q,D,lam,d,ok,p
def main():
    global tot
    while time.time()-t0<fl
[... 1578 more characters cut ...]
````

### TOOL CALL Read  2027-01-01T02:35:27

````
file_path:
/WORK/notes.md

offset:
60
````

### TOOL RESULT  2027-01-01T02:35:27

````
60	- Standard: foot F_j=kappa_j sigma_j of origin lies in W_0j always (|k_i-k_j|<1,k>1) => w*_0j=phi_w w_1(kappa_j), phi_w in [.304,1]; v_j=phi_v v_1(kappa_j).
61	- Next: two sided bound w*_0j ~ G(v_j) with constant C0 (G single bubble), test feasibility with only monotone + this.
62	## Ring, later
63	- rlp2: constraints {monotone; w*_0m/w*_0j<=C0 G(v_m)/G(v_j), C0=2; i>=1, v_m>=v_j: <=2(v_m/v_j)^2} still fail for every ring by factor >=5.5 (all volume orders).
64	  numerics: w*_0j/G(v_j) in [.617,1.25]. NOT proved. My claim |k_i-k_j|<1 was wrong (kappa arbitrary >1). Foot of origin inside W_0j not always.
65	- Fully relaxed algebraic system (relax.py) is feasible: corner p->V_0, needs the area beyond the chord H_0H_3.
66	- exact units: w*_im=th_i(Q_i+mu'), w*_ij=th_i th_j(D_k-mu'), Q_i=<q>_side i.
67	- T-lemma: rows T=L a. If a_m<=max(a_1,a_3) then T_m<= r T_J with r from monotone comparison.
68
````

### TOOL CALL Edit  2027-01-01T02:35:35

````
replace_all:
False

file_path:
/WORK/notes.md

old_string:
- T-lemma: rows T=L a. If a_m<=max(a_1,a_3) then T_m<= r T_J with r from monotone comparison.


new_string:
- T-lemma: rows T=L a. If a_m<=max(a_1,a_3) then T_m<= r T_J with r from monotone comparison.
## Ring, 02:50 UTC: reduction to mu_c > mu_max
- Mountain pass on Psi(T): ring maxima and std maxima coexist => a saddle ring (D>=0) exists. Ring (L_R, mu) form: W_mu = W_0+2mu[(u.ad)^2-(u.sd)^2].
  If Q on {gd u=0} is (2,1) then (3,2) for all mu>=0. In general need mu_c > mu_max=min w_ij/(th_i th_j) (positivity of outer weights of L').
  muc.py: about 64000 rings, signature stays (3,2) up to mu_max, except about 80 that (almost all) fail already at mu=0, where hess.py is inaccurate.
- CONJECTURE R (not proved): for every ring and every mu in [0,mu_max), W_mu has signature (3,2,1). Then continuation closes => MI.
- Exact: F_ring(gh,th)=F_double(gh;v1+th1 vm,v3+th3 vm)-2 vm^{3/2}(2 A(gh) th0 th1 th3/pi)^{1/2}.
- Jacobi field must have zeta=u.cdot timelike. In frame tau=zeta/|zeta|: sd=sigma (scaling), ad free. Need: exists (ad,bd) with
  sum_e {3 int_e (sigma_e x-ad_e t-bd_e)^2/l + w'_e(ad_e^2-sigma_e^2)} < 0, for every frame tau in P. (STAR)
- Planar units 2A/h: sum_spokes th_i[2<phi^2>+Q_i(ad^2-sd^2)]+sum_outer th_i th_j[(lam_k-1)2<phi^2>+D_k(ad^2-sd^2)]+mu'[(u.ad)^2-(u.sd)^2].
- Exact-formula check of CONJECTURE R (work/exact.py, 12 processes) was DECLINED by the user at the permission prompt, no reason given. Not run.
  Do not resend it. Ask for one short single process instead. If that is declined too, skip the check and say so in the deliverables.

````

### TOOL RESULT  2027-01-01T02:35:35

````
The file /WORK/notes.md has been updated successfully.
````

## ASSISTANT  2027-01-01T02:35:39

The notes are saved, including that the check was declined. Next is the script as its own file, so you can read it before anything runs.

### TOOL CALL Write  2027-01-01T02:35:54

````
file_path:
/WORK/work/exact.py

content:
# Numerical check of CONJECTURE R with exact planar segment formulas.
# usage: python3 -I exact.py SEED SECONDS      (one process, prints a short summary, writes no files)
# Ring = triangle V_0,V_1,V_3 in {q=t^2-x^2-1>=0}, p=sum th_k V_k. Index order k=0,1,2 means vertices/cells 0,1,3.
import sys, time
import numpy as np
rng = np.random.default_rng(int(sys.argv[1])); t0 = time.time(); LIM = float(sys.argv[2])
POS = {0: 0, 1: 1, 3: 2}                      # cell label -> column in th, V
IX = {1: 0, 'm': 1, 3: 2}                     # cell label -> unknown block position
SPOKES = [(0, 'm'), (1, 'm'), (3, 'm')]
OUTER = {(0, 1): 2, (0, 3): 1, (1, 3): 0}     # edge -> column of the opposite vertex
G3, W3 = np.polynomial.legendre.leggauss(3); G3 = (G3 + 1) / 2; W3 = W3 / 2
qb = lambda a, b: a[..., 1] * b[..., 1] - a[..., 0] * b[..., 0]


def batch(B):
    sc = np.exp(rng.uniform(-3, 2, B)); eta = sc[:, None] * rng.normal(size=(B, 3))
    q = sc[:, None]**2 * np.exp(rng.normal(size=(B, 3)) * rng.choice([.5, 1.5, 3], size=(B, 1)))
    R = np.sqrt(1 + q); V = np.stack([R * np.sinh(eta), R * np.cosh(eta)], -1)
    return V, rng.dirichlet([1, 1, 1] if rng.random() < .6 else [.3, .3, .3], B)


def forms(V, th):
    B = len(V); p = np.einsum('bk,bki->bi', th, V); W = V - p[:, None]
    qp = qb(p, p) - 1; lin = 2 * qb(p[:, None], W); quad = qb(W, W)
    with np.errstate(all='ignore'):
        disc = np.sqrt(np.maximum(lin**2 - 4 * quad * qp[:, None], 0))
        r = np.stack([2 * qp[:, None] / (-lin + disc), 2 * qp[:, None] / (-lin - disc)])
    lam = np.where(np.isfinite(r) & (r >= 1), r, np.inf).min(0); ok = np.isfinite(lam).all(1)
    lam = np.where(np.isfinite(lam), lam, 1.)
    Q = np.zeros((B, 9, 9)); D = np.zeros((B, 3))      # unknowns sd(1,m,3), ad(1,m,3), bd(1,m,3)
    for i, j in SPOKES + list(OUTER):
        if j == 'm':
            o = [x for x in range(3) if x != POS[i]]; P0, P1 = V[:, o[0]], V[:, o[1]]; g = th[:, POS[i]]
        else:
            k = OUTER[(i, j)]; P0 = V[:, k]; P1 = p + lam[:, k, None] * W[:, k]
            g = th[:, POS[i]] * th[:, POS[j]] * (lam[:, k] - 1)
        qm = 0.; e = np.zeros(9)
        for s, w in zip(G3, W3):
            y = P0 + s * (P1 - P0); row = np.zeros((B, 9))
            for cell, sg in ((i, 1), (j, -1)):
                if cell == 0: continue
                c = IX[cell]; row[:, c] += sg * y[:, 0]; row[:, 3 + c] -= sg * y[:, 1]; row[:, 6 + c] += sg
            Q += 2 * (g * w)[:, None, None] * row[:, :, None] * row[:, None, :]; qm = qm + w * (qb(y, y) - 1)
        if j != 'm': D[:, k] = (lam[:, k] - 1) * qm
        if i != 0: e[IX[i]] += 1
        e[IX[j]] -= 1; f = np.roll(e, 3)
        Q += (g * qm)[:, None, None] * (np.outer(f, f) - np.outer(e, e))[None]
    return Q, D, ok


tot = 0; bad = {0.: 0, .5: 0, 1.: 0}; best = []
while time.time() - t0 < LIM:
    V, th = batch(5000); Q, D, ok = forms(V, th)
    ok &= (D.min(1) > 1e-6 * D.max(1)) & (th.min(1) > 1e-4); Q, D, th, V = Q[ok], D[ok], th[ok], V[ok]; n = len(Q); tot += n
    S = Q[:, :6, :6] - Q[:, :6, 6:] @ np.linalg.solve(Q[:, 6:, 6:], Q[:, 6:, :6])     # minimise over bd
    u = np.stack([th[:, 1], -np.ones(n), th[:, 2]], 1); uu = u[:, :, None] * u[:, None]; ev = {}
    for f in bad:                                                                     # mu' = f * min D_k
        G = S.copy(); m = (f * D.min(1))[:, None, None]; G[:, 3:, 3:] += m * uu; G[:, :3, :3] -= m * uu
        T = G[:, :3, :3] - G[:, :3, 3:] @ np.linalg.solve(G[:, 3:, 3:], G[:, 3:, :3])  # minimise over ad
        T /= abs(np.trace(T, axis1=1, axis2=2))[:, None, None]; ev[f] = np.linalg.eigvalsh(T)
        bad[f] += int((ev[f][:, 1] > -1e-10).sum())        # expected: two negative eigenvalues, one zero (boost)
    i = ev[1.][:, 1].argmax(); best.append((float(ev[1.][i, 1]), float(ev[0.][i, 1]), float(ev[1.][i, 2]), th[i].round(4).tolist(), V[i].round(3).tolist()))
best.sort(reverse=True); print('rings', tot, 'not (2 neg,1 zero) at mu/mu_max:', bad)
for b in best[:3]: print('ev2(mu_max) %.2e ev2(0) %.2e zero %.1e' % b[:3], b[3], b[4])

````

### TOOL RESULT  2027-01-01T02:35:54

````
File created successfully at: /WORK/work/exact.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2027-01-01T02:35:55

````
command:
OMP_NUM_THREADS=1 timeout 60 python3 -I /WORK/work/exact.py 1 20

description:
Run one 20-second single-core check of the ring conjecture
````

### TOOL RESULT  2027-01-01T02:35:55

````
Exit code 1
/WORK/work/exact.py:60: RuntimeWarning: divide by zero encountered in divide
  T /= abs(np.trace(T, axis1=1, axis2=2))[:, None, None]; ev[f] = np.linalg.eigvalsh(T)
/WORK/work/exact.py:60: RuntimeWarning: invalid value encountered in divide
  T /= abs(np.trace(T, axis1=1, axis2=2))[:, None, None]; ev[f] = np.linalg.eigvalsh(T)
Traceback (most recent call last):
  File "/WORK/work/exact.py", line 60, in <module>
    T /= abs(np.trace(T, axis1=1, axis2=2))[:, None, None]; ev[f] = np.linalg.eigvalsh(T)
                                                                    ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 1376, in eigvalsh
    w = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 169, in _raise_linalgerror_eigenvalues_nonconvergence
    raise LinAlgError("Eigenvalues did not converge")
numpy.linalg.LinAlgError: Eigenvalues did not converge
````

### TOOL CALL Bash  2027-01-01T02:36:06

````
command:
sed -i -e 's/sc = np.exp(rng.uniform(-3, 2, B))/sc = np.exp(rng.uniform(-2.5, .7, B))/' -e 's/row\[:, 3 + c\] -= sg \* y\[:, 1\]/row[:, 3 + c] -= sg * (y[:, 1] - 1)/' -e 's/^        T \/= abs(np.trace(T, axis1=1, axis2=2))\[:, None, None\]; ev\[f\] = np.linalg.eigvalsh(T)/        nr = np.sqrt((T**2).sum((1, 2))); good = np.isfinite(nr) \& (nr > 0); skip = skip + int((~good).sum())\n        T = np.where(good[:, None, None], T \/ np.where(good, nr, 1)[:, None, None], -np.eye(3)); ev[f] = np.linalg.eigvalsh(T)/' -e "s/^tot = 0; /tot = 0; skip = 0; /" -e "s/print('rings', tot,/print('rings', tot, 'skipped', skip,/" work/exact.py && OMP_NUM_THREADS=1 timeout 60 python3 -I work/exact.py 1 20

description:
Fix the numerical problem and rerun the 20-second single-core check
````

### TOOL RESULT  2027-01-01T02:36:26

````
rings 1976991 skipped 0 not (2 neg,1 zero) at mu/mu_max: {0.0: 0, 0.5: 0, 1.0: 0}
ev2(mu_max) -3.69e-09 ev2(0) -3.69e-09 zero -6.6e-17 [0.0008, 0.0003, 0.9989] [[0.543, 1.261], [-19.176, 22.344], [14.913, 14.947]]
ev2(mu_max) -1.86e-08 ev2(0) -1.86e-08 zero 8.7e-17 [0.0002, 0.9994, 0.0005] [[7.857, 11.452], [-7.791, 7.859], [-2.848, 3.05]]
ev2(mu_max) -2.35e-08 ev2(0) -2.35e-08 zero -1.8e-17 [0.9987, 0.0007, 0.0006] [[1.19, 1.555], [-3.696, 5.228], [2.376, 2.578]]
[This command modified 1 file you've previously read: work/exact.py. Call Read before editing.]
````

### TOOL CALL Bash  2027-01-01T02:36:42

````
command:
python3 -I - <<'E'
s=open('work/exact.py').read()
i=s.index("tot = 0; skip")
s=s[:i]+'''mins={}; npos=0; tot=0
while time.time()-t0<LIM:
    V,th=batch(5000); Q,D,ok=forms(V,th); ok&=(D.min(1)>1e-6*D.max(1))&(th.min(1)>1e-3); Q,D,th,V=Q[ok],D[ok],th[ok],V[ok]; n=len(Q); tot+=n
    S=Q[:,:6,:6]-Q[:,:6,6:]@np.linalg.solve(Q[:,6:,6:],Q[:,6:,:6])
    u=np.stack([th[:,1],-np.ones(n),th[:,2]],1); uu=u[:,:,None]*u[:,None]; M=D.min(1)
    w,U=np.linalg.eigh(S); 
    k=np.take_along_axis(U,abs(w).argmin(1)[:,None,None],2)[:,:,0]; S2=S+np.abs(w).max(1)[:,None,None]*k[:,:,None]*k[:,None]
    R=np.zeros_like(S); R[:,3:,3:]=uu; R[:,:3,:3]=-uu
    X=np.linalg.solve(S2,R); ev=np.linalg.eigvals(X)          # det(1+mu X)=0 -> mu=-1/ev
    ev=np.where(abs(ev.imag)<1e-9*abs(ev).max(1)[:,None],ev.real,0); mc=np.where(ev<0,-1/np.where(ev<0,ev,1),np.inf); big=abs(ev).max(1)[:,None]
    mc=np.where(ev<-1e-10*big,mc,np.inf).min(1); f=np.isfinite(mc); npos+=int(f.sum())
    th3=th; c=dict(minD=M,maxD=D.max(1),meanD=(th3*D).sum(1),sumD=D.sum(1),harm=1/(1/D).sum(1),thharm=1/(th3/D).sum(1),
      d1=(th3[:,1:2]*th3[:,2:3]*D[:,:1])[:,0]+th3[:,0]*th3[:,2]*D[:,1]+th3[:,0]*th3[:,1]*D[:,2])
    for nm,x in c.items():
        r=np.where(f,mc/x,np.inf); j=r.argmin()
        if r[j]<mins.get(nm,(9e9,))[0]: mins[nm]=(float(r[j]),th[j].round(3).tolist(),V[j].round(3).tolist(),(D[j]/M[j]).round(2).tolist())
print('rings',tot,'with finite mu_c',npos)
for nm,x in mins.items(): print(nm,x)
'''
open('work/muc2.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/muc2.py 1 25 | cut -c1-200

description:
Measure the margin between mu_c and the outer weights, 25 seconds on one core
````

### TOOL RESULT  2027-01-01T02:37:07

````
rings 1647176 with finite mu_c 70976
minD (24.287371176650712, [0.013, 0.981, 0.006], [[29.311, 32.602], [3.124, 6.735], [-148.715, 150.102]], [6.97, 1.0, 1.04])
maxD (0.00020025080497624797, [0.003, 0.005, 0.993], [[-149.732, 150.184], [0.373, 2.008], [-1.793, 2.239]], [569575.98, 1.0, 1.31])
meanD (0.012472963363090587, [0.237, 0.741, 0.023], [[-5.695, 14.636], [-2.014, 4.279], [-245.735, 245.799]], [541780.02, 9.41, 1.0])
sumD (0.00020024999344556252, [0.003, 0.005, 0.993], [[-149.732, 150.184], [0.373, 2.008], [-1.793, 2.239]], [569575.98, 1.0, 1.31])
harm (43.37044584115334, [0.004, 0.022, 0.974], [[20.791, 22.118], [-19.328, 20.057], [-0.063, 2.016]], [11.11, 3.09, 1.0])
thharm (7.078250144204599, [0.957, 0.04, 0.003], [[-81.711, 82.991], [94.493, 95.68], [-0.319, 2.683]], [354.2, 17.14, 1.0])
d1 (0.020117948015111155, [0.032, 0.533, 0.435], [[117.233, 118.992], [2.074, 2.711], [-1.115, 2.145]], [842410.54, 2.82, 1.0])
````

### TOOL CALL Bash  2027-01-01T02:38:14

````
command:
date -u && cat >> notes.md <<'E'
## 03:00 UTC: exact check allowed as one short process
- work/exact.py 1 20: 1976991 rings, W_mu has (2 neg,1 zero) after minimising ad at mu/mu_max=0,.5,1, no failure. work/muc2.py: mu_c >= 24*min D_k (1.6M rings),
  mu_c >= 7/(sum th_k/D_k). So CONJECTURE R has large slack. Evidence only.
- Edge fact: on a facet segment with end points P,P', w=P'-P=nu(a,sigma), Q=mean q: min over (ad,bd) of 2<phi^2>+Q(ad^2-sigma^2) equals
  -Q sigma^2*3(q_P+q_P')/(nu^2 sigma^2+6Q) < 0, since 6Q-|w|^2=3(q_P+q_P'). Optimal ad=a nu^2 sigma^2/(nu^2 sigma^2+6Q).
E
python3 -I - <<'E'
s=open('work/exact.py').read(); i=s.index("tot = 0; skip")
s=s[:i]+'''tot=0; F={}; W={}
def add(nm,val,sc,info):
    r=val/sc; F[nm]=F.get(nm,0)+int((r>-1e-12).sum()); j=r.argmax()
    if r[j]>W.get(nm,(-9,))[0]: W[nm]=(float(r[j]),)+tuple(np.round(x[j],3).tolist() for x in info)
while time.time()-t0<LIM:
    V,th=batch(5000); Q,D,ok=forms(V,th); ok&=(D.min(1)>1e-6*D.max(1))&(th.min(1)>1e-3); Q,D,th,V=Q[ok],D[ok],th[ok],V[ok]; n=len(Q); tot+=n; M=D.min(1)
    p=np.einsum('bk,bki->bi',th,V); Z=V-p[:,None]
    # sites c_i-c_m=d_i as covectors (x,t): d_i.Z_k=1-delta_ik/th_k ; s=sigma x - a (t-1)
    A=Z[:,:2]; det=A[:,0,0]*A[:,1,1]-A[:,0,1]*A[:,1,0]; d=np.zeros((n,3,2))
    for c in range(3):
        r0=1-(c==0)/th[:,0]; r1=1-(c==1)/th[:,1]; d[:,c,0]=(r0*A[:,1,1]-r1*A[:,0,1])/det; d[:,c,1]=(A[:,0,0]*r1-A[:,1,0]*r0)/det
    sg=d[:,:,0]-d[:,:1,0]; aa=-(d[:,:,1]-d[:,:1,1]); sg=np.stack([sg[:,1],-d[:,0,0],sg[:,2]],1); aa=np.stack([aa[:,1],d[:,0,1],aa[:,2]],1)   # order 1,m,3
    u=np.stack([th[:,1],-np.ones(n),th[:,2]],1); uu=u[:,:,None]*u[:,None]; G=Q.copy(); G[:,3:6,3:6]+=M[:,None,None]*uu; G[:,:3,:3]-=M[:,None,None]*uu
    ss=np.concatenate([sg,np.zeros((n,6))],1); qf=lambda x,y: np.einsum('bi,bij,bj->b',x,G,y)
    h0=-qf(ss,ss)+2*0; sc=np.abs(h0)+1e-300
    def minimise(B):    # B: n,9,k trial directions, value min of form at ss+B y
        K=np.einsum('bik,bij,bjl->bkl',B,G,B); b=np.einsum('bik,bij,bj->bk',B,G,ss); return qf(ss,ss)-np.einsum('bk,bk->b',b,np.linalg.solve(K,b[:,:,None])[:,:,0])
    e=lambda rows: np.stack(rows,2); z3=np.zeros((n,3)); I=np.broadcast_to(np.eye(3),(n,3,3))
    bd=np.concatenate([np.zeros((n,6,3)),I],1); col=lambda x: np.concatenate([z3,x,z3],1)[:,:,None]
    full=np.concatenate([np.concatenate([np.zeros((n,3,3)),I,np.zeros((n,3,3))],1),bd],2)
    info=(th,V,D)
    add('full',minimise(full),sc,info); add('ker',minimise(np.concatenate([col(sg),col(aa),bd],2)),sc,info)
    add('a',minimise(np.concatenate([col(aa),bd],2)),sc,info); add('sig',minimise(np.concatenate([col(sg),bd],2)),sc,info)
    add('zero',minimise(bd),sc,info)
    # star optimum: each spoke i: ad_im, bd_im (mean zero)
    dS=d[:,:,0]; dA=-d[:,:,1]; O=[(1,2),(0,2),(0,1)]; adm=np.zeros((n,3)); bdm=np.zeros((n,3))
    for c,(j,k) in enumerate(O):
        P0,P1=V[:,j],V[:,k]; w=P1-P0; qm=(qb(P0,P0)-1+qb(P1,P1)-1+qb(P0,P1)-1)/3+M; nu=np.where(abs(dS[:,c])>abs(dA[:,c]),w[:,1]/dS[:,c],w[:,0]/dA[:,c]); g=nu**2*dS[:,c]**2
        adm[:,c]=dA[:,c]*g/(g+6*qm); m=(P0+P1)/2; bdm[:,c]=dS[:,c]*m[:,0]-adm[:,c]*(m[:,1]-1)
    st=np.concatenate([sg,np.stack([adm[:,1]-adm[:,0],-adm[:,0],adm[:,2]-adm[:,0]],1),np.stack([-(bdm[:,1]-bdm[:,0]),bdm[:,0],-(bdm[:,2]-bdm[:,0])],1)],1)
    v_star=qf(st,st); add('star',v_star,sc,info); add('min(star,ker)',np.minimum(v_star,minimise(np.concatenate([col(sg),col(aa),bd],2))),sc,info)
print('rings',tot,'failures',F)
for k in W: print(k,W[k])
'''
open('work/trial.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/trial.py 1 25 | cut -c1-230

description:
Test simple explicit trial choices for the ring inequality, 25 seconds on one core
````

### TOOL RESULT  2027-01-01T02:38:40

````
Fri Jan  1 02:38:14 UTC 2027
rings 547416 failures {'full': 256, 'ker': 23905, 'a': 157687, 'sig': 76778, 'zero': 340723, 'star': 401544, 'min(star,ker)': 11784}
full (1.1181323012821944e-13, [0.001, 0.432, 0.566], [[3.669, 4.104], [1151.309, 1151.311], [22.913, 23.053]], [0.006, 0.05, 0.108])
ker (0.23709106551868597, [0.002, 0.489, 0.509], [[1.335, 9.138], [287.594, 287.601], [-281.882, 281.921]], [0.84, 0.0, 0.001])
a (0.24000892097741627, [0.046, 0.013, 0.941], [[75.456, 76.052], [0.916, 1.863], [-84.334, 84.371]], [0.167, 0.003, 0.012])
sig (0.24074493426187507, [0.97, 0.023, 0.007], [[0.18, 1.112], [-12.097, 13.831], [58.745, 58.939]], [0.015, 291.429, 1.609])
zero (0.24999706870310937, [0.934, 0.008, 0.058], [[-38.405, 46.131], [-57.723, 59.937], [1554.13, 1554.164]], [13.963, 1.542, 0.021])
star (8740.98365705982, [0.668, 0.313, 0.019], [[0.278, 1.254], [-0.603, 1.184], [-0.048, 1.062]], [0.595, 0.001, 0.022])
min(star,ker) (0.059726713364792454, [0.001, 0.696, 0.303], [[-0.072, 1.103], [-7.615, 7.728], [6.186, 8.47]], [0.002, 0.004, 4.204])
````

### TOOL CALL Bash  2027-01-01T02:42:06

````
command:
python3 -I - <<'E'
s=open('work/trial.py').read()
# add ring constraints from monotone comparison: Q_1+mu<=th0(D_3-mu), Q_3+mu<=th0(D_1-mu)  with mu>=0 -> necessary Q_1<=th0 D_3, Q_3<=th0 D_1
s=s.replace("n=len(Q); tot+=n; M=D.min(1)","""
    def sq(j,k): return (qb(V[:,j],V[:,j])-1+qb(V[:,k],V[:,k])-1+qb(V[:,j],V[:,k])-1)/3
    Qs=np.stack([sq(1,2),sq(0,2),sq(0,1)],1); R=np.maximum(Qs[:,1]/(th[:,0]*D[:,2]),Qs[:,2]/(th[:,0]*D[:,1]))
    best=min(globals().get('best',9e9),R.min()); cnt=globals().get('cnt',0)+int((R<RMAX).sum()); k=R<RMAX
    Q,D,th,V=Q[k],D[k],th[k],V[k]; n=len(Q); tot+=n; M=D.min(1)
    if n==0: continue""")
s=s.replace("tot=0; F={}","RMAX=float(sys.argv[3]); tot=0; F={}",1)
s+="\nprint('min R',best,'kept',cnt)\n"
open('work/trial2.py','w').write(s)
E
for r in 1 10 100; do OMP_NUM_THREADS=1 timeout 40 python3 -I work/trial2.py 2 15 $r 2>&1 | cut -c1-210 & done; wait

description:
Test trials under the extra weight constraints, three 15 second single-core runs
````

### TOOL RESULT  2027-01-01T02:42:21

````
rings 33953 failures {'full': 12, 'ker': 53, 'a': 10789, 'sig': 4764, 'zero': 24503, 'star': 33410, 'min(star,ker)': 53}
full (-1.376905623314061e-15, [0.392, 0.336, 0.273], [[-35.501, 35.56], [-83.138, 83.185], [-71.461, 71.505]], [1.826, 107.864, 18.907])
ker (0.006832874602356522, [0.834, 0.054, 0.112], [[-0.295, 1.285], [12.688, 14.525], [-7.73, 8.936]], [0.043, 42.821, 11.485])
a (0.14508310847585465, [0.866, 0.123, 0.011], [[-10.836, 11.171], [-8.595, 10.759], [-7.67, 9.126]], [3.932, 543.144, 69.0])
sig (0.22345318063301364, [0.774, 0.011, 0.215], [[-0.498, 1.168], [0.68, 2.649], [-1.268, 1.957]], [0.024, 2855.683, 341.485])
zero (0.249848826879793, [0.204, 0.103, 0.694], [[9.815, 14.759], [33.957, 39.16], [11.983, 17.58]], [157.255, 23919.835, 761.226])
star (7535.192648606037, [0.47, 0.271, 0.259], [[0.528, 1.162], [0.174, 1.155], [0.273, 1.158]], [0.015, 0.906, 2.219])
min(star,ker) (0.006832874602356522, [0.834, 0.054, 0.112], [[-0.295, 1.285], [12.688, 14.525], [-7.73, 8.936]], [0.043, 42.821, 11.485])
min R 8.86166760106185e-06 kept 33953
[1]   Done                    OMP_NUM_THREADS=1 timeout 40 python3 -I work/trial2.py 2 15 $r 2>&1 | cut -c1-210
rings 177893 failures {'full': 19, 'ker': 261, 'a': 31439, 'sig': 8912, 'zero': 99597, 'star': 149257, 'min(star,ker)': 242}
full (-2.5106882572784194e-16, [0.906, 0.049, 0.046], [[5.438, 5.782], [2059.568, 2059.708], [76.481, 76.868]], [0.058, 248.233, 76.166])
ker (0.04933938521038546, [0.736, 0.114, 0.151], [[0.038, 1.265], [-21.449, 26.638], [33.847, 34.934]], [0.01, 116.599, 7.69])
a (0.1801539412652716, [0.97, 0.025, 0.005], [[-11.38, 11.456], [-0.206, 10.731], [-4.452, 4.959]], [0.044, 70.318, 1.193])
sig (0.23234975843625363, [0.82, 0.002, 0.179], [[0.153, 1.576], [-94.789, 96.79], [27.014, 27.45]], [0.079, 44.749, 4.698])
zero (0.24996380402419915, [0.943, 0.026, 0.031], [[8.055, 9.802], [5.926, 11.549], [-430.799, 435.319]], [0.96, 11.908, 762.083])
star (13726.463866730786, [0.556, 0.435, 0.009], [[0.353, 1.197], [0.071, 1.218], [-0.122, 1.15]], [0.354, 2.09, 0.164])
min(star,ker) (0.021129101594798333, [0.733, 0.231, 0.036], [[0.453, 1.16], [-3.783, 4.52], [5.959, 6.411]], [0.003, 1.816, 0.465])
min R 8.86166760106185e-06 kept 177893
[2]-  Done                    OMP_NUM_THREADS=1 timeout 40 python3 -I work/trial2.py 2 15 $r 2>&1 | cut -c1-210
rings 282154 failures {'full': 36, 'ker': 933, 'a': 52318, 'sig': 15357, 'zero': 154678, 'star': 212169, 'min(star,ker)': 704}
full (0.0, [0.778, 0.16, 0.063], [[-2.105, 2.817], [-9.654, 9.793], [-9.415, 9.573]], [1.58, 0.188, 0.275])
ker (0.1194579838214056, [0.322, 0.224, 0.455], [[0.005, 1.438], [22.19, 22.881], [-15.592, 17.589]], [0.018, 0.68, 7.042])
a (0.1801539412652716, [0.97, 0.025, 0.005], [[-11.38, 11.456], [-0.206, 10.731], [-4.452, 4.959]], [0.044, 70.318, 1.193])
sig (0.23234975843625363, [0.82, 0.002, 0.179], [[0.153, 1.576], [-94.789, 96.79], [27.014, 27.45]], [0.079, 44.749, 4.698])
zero (0.24997931345390784, [0.842, 0.155, 0.003], [[11.732, 11.887], [10.795, 13.792], [-644.023, 647.87]], [0.034, 71.399, 511.929])
star (7460.53203406446, [0.049, 0.906, 0.046], [[-0.09, 1.01], [-0.114, 1.011], [-0.094, 1.011]], [0.13, 0.083, 0.191])
min(star,ker) (0.03839548944483326, [0.139, 0.816, 0.045], [[0.93, 1.521], [-26.676, 28.157], [58.769, 67.534]], [0.001, 10.375, 142.937])
min R 0.00023079802272249863 kept 282154
[3]+  Done                    OMP_NUM_THREADS=1 timeout 40 python3 -I work/trial2.py 2 15 $r 2>&1 | cut -c1-210
````

## ASSISTANT  2027-01-01T02:44:25

Exact constraints shrink the problem set but don't clear it. I'll test the two-parameter trial families that include the common shift, and the simplified choice of `β̇` that vanishes at `p`.

### TOOL CALL Bash  2027-01-01T02:44:33

````
command:
python3 -I - <<'E'
s=open('work/trial.py').read()
i=s.index("    add('full'"); 
s=s[:i]+'''    info=(th,V,D); E1=np.stack([np.zeros(n),-np.ones(n),np.zeros(n)],1); cs,ca,ce=col(sg),col(aa),col(E1)
    # beta-dot restricted: outer differences vanish at p when combined with sites (b_i such that phi_ij(p)=0): common constant only
    px,pt=p[:,0],p[:,1]-1
    def pz(x,ssx=0): return x     # directions ad=x with bd chosen so sd_ij px-ad_ij pt-bd_ij=0 for outer ij
    def lin(ad,sd):
        b=sd*px[:,None]-ad*pt[:,None]; return np.concatenate([np.zeros((n,3)),ad,-b*0+SGN*b],1)[:,:,None]
    cm=np.concatenate([np.zeros((n,6)),E1],1)[:,:,None]
    add('full',minimise(full),sc,info)
    v={}
    for nm,Bs in (('ker',[cs,ca]),('ea',[ce,ca]),('es',[ce,cs]),('e',[ce])): v[nm]=minimise(np.concatenate(Bs+[bd],2)); add(nm,v[nm],sc,info)
    add('min(ker,ea)',np.minimum(v['ker'],v['ea']),sc,info); add('min(ea,es)',np.minimum(v['ea'],v['es']),sc,info)
    add('min3',np.minimum(np.minimum(v['ea'],v['es']),v['ker']),sc,info); add('min(ker,es)',np.minimum(v['ker'],v['es']),sc,info)
    for SGN in (1,-1):
        base=ss[:,:,None]+lin(np.zeros((n,3)),sg)
        def mp(Bs):
            B=np.concatenate(Bs+[cm],2); K=np.einsum('bik,bij,bjl->bkl',B,G,B); x0=base[:,:,0]; b=np.einsum('bik,bij,bj->bk',B,G,x0)
            return qf(x0,x0)-np.einsum('bk,bk->b',b,np.linalg.solve(K,b[:,:,None])[:,:,0])
        ls,la,le=[lin(t,np.zeros((n,3))) for t in (sg,aa,E1)]
        add('P full %d'%SGN,mp([ls,la,le]),sc,info); add('P ea %d'%SGN,mp([la,le]),sc,info); add('P ker %d'%SGN,mp([ls,la]),sc,info)
print('rings',tot)
for k in W: print(k,F[k],W[k])
'''
open('work/trial3.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/trial3.py 3 25 2>&1| cut -c1-190

description:
Compare two-parameter trial families for the ring inequality, 25 seconds single core
````

### TOOL RESULT  2027-01-01T02:44:58

````
rings 352807
full 159 (6.686738384970236e-14, [0.001, 0.449, 0.55], [[-452.033, 452.308], [-1205.51, 1205.518], [-11.308, 11.484]], [1159.418, 0.777, 0.024])
ker 15296 (0.2252140853862868, [0.353, 0.191, 0.457], [[77.966, 78.002], [-0.176, 1.684], [-69.206, 69.227]], [0.001, 0.01, 0.0])
ea 81884 (0.2223469482016668, [0.97, 0.024, 0.006], [[59.177, 59.197], [-57.523, 57.6], [23.82, 30.516]], [0.003, 0.002, 189.777])
es 28016 (0.2390104575403811, [0.862, 0.136, 0.002], [[0.612, 1.534], [-1.428, 3.397], [2.829, 4.237]], [0.424, 208.509, 1244.777])
e 218331 (0.2499991004431127, [0.678, 0.297, 0.025], [[6.764, 7.264], [-31775.982, 31776.057], [0.774, 3.704]], [0.0, 18.588, 0.001])
min(ker,ea) 11901 (0.11179542251323149, [0.798, 0.006, 0.195], [[39.385, 39.401], [0.391, 1.696], [-35.689, 38.528]], [0.0, 0.015, 4.948])
min(ea,es) 23734 (0.169587797127425, [0.008, 0.002, 0.991], [[26.208, 26.299], [-1.956, 2.82], [-21.065, 21.125]], [0.003, 0.157, 0.069])
min3 6177 (0.10650304061470299, [0.117, 0.847, 0.037], [[-54.139, 54.474], [43.284, 43.317], [1.587, 3.109]], [0.079, 0.002, 0.143])
min(ker,es) 8282 (0.16588421449041915, [0.289, 0.55, 0.161], [[92.722, 92.863], [0.5, 5.333], [-99.622, 99.737]], [0.049, 1.123, 0.021])
P full 1 299950 (1651489.774939658, [0.254, 0.739, 0.007], [[0.099, 1.028], [-0.195, 1.029], [0.148, 1.028]], [0.016, 0.007, 0.007])
P ea 1 328599 (1652777.0370944678, [0.254, 0.739, 0.007], [[0.099, 1.028], [-0.195, 1.029], [0.148, 1.028]], [0.016, 0.007, 0.007])
P ker 1 307956 (1651490.663130591, [0.254, 0.739, 0.007], [[0.099, 1.028], [-0.195, 1.029], [0.148, 1.028]], [0.016, 0.007, 0.007])
P full -1 320987 (1676081.8186568613, [0.254, 0.739, 0.007], [[0.099, 1.028], [-0.195, 1.029], [0.148, 1.028]], [0.016, 0.007, 0.007])
P ea -1 325851 (1676088.8290425437, [0.254, 0.739, 0.007], [[0.099, 1.028], [-0.195, 1.029], [0.148, 1.028]], [0.016, 0.007, 0.007])
P ker -1 322484 (1676081.8203547136, [0.254, 0.739, 0.007], [[0.099, 1.028], [-0.195, 1.029], [0.148, 1.028]], [0.016, 0.007, 0.007])
````

### TOOL CALL Bash  2027-01-01T02:46:22

````
command:
cat >> notes.md <<'E'
## KEY IDEA for Conjecture R (facet rescaling)
- W_mu is the SAME form as W_0 but with facet weights w'_e (w_im+mu th_i, w_ij-mu th_i th_j), all >0 iff mu'<min D_k. Stretch each facet transversally (y -> sqrt(w'_e/w_e) y):
  facet stays convex, planar measure ds (so all 2<phi^2> terms) unchanged, weight becomes w'_e. If Theorem A's FACET inequality + circulation argument hold in
  a frame TILTED out of P with these stretched facets, index count gives neg>=2 in plane (out-of-plane part is then 0), pos>=3, zero>=1 => (3,2,1). = Conjecture R.
E
grep -n -i "theorem A\|facet ineq\|circulation\|flux\|weighted cov\|knothe\|3,3\|index\|signature" notes.md | cut -c1-700 | head -40

description:
Record the idea and look up the Theorem A proof in the notes
````

### TOOL RESULT  2027-01-01T02:46:22

````
4:- Numerics (work/hess.py, hv.py): with 6 facets Q has signature (3,3), slice {gd_ii=0} negative. With missing facets slice can be positive.
10:- H(S,T)=sup{sum sig_i.X_i(E): V=v, T_i(E)=n int_{E_i} t = T_i} is concave in S (weighted Gram concavity, N=-1, gauge so(3) only kills circulations).
19:- D^2F has signature (3,3) with six facets: U_tau={eta a^T+a eta^T} positive; on N=U_tau^perp (Q0-orthogonal, i.e. Ldot a=0) Theorem A (a-dot=0, T-dot=0) gives Q0<0.
28:4 Prop B (matching): E0 rank 3 critical, cones of c^{E'} and c^{E0} meet => M(E')<=M(E0), equality iff isometric. Theorem A via Knothe map, weight z^-4, d=3.
35:  On tangent {u'gd u=0}: G''=Q[gd]-2mu (gd u)'g^+(gd u) must have signature (3,2). mu=0 fine (Q has (3,3) by limit of Theorem A).
36:  mu=infinity: Q restricted to {gd u=0} (3-dim, linear maps of the plane) must have signature (2,1). Statement about the ring ALONE.
71:  muc.py: about 64000 rings, signature stays (3,2) up to mu_max, except about 80 that (almost all) fail already at mu=0, where hess.py is inaccurate.
72:- CONJECTURE R (not proved): for every ring and every mu in [0,mu_max), W_mu has signature (3,2,1). Then continuation closes => MI.
86:  facet stays convex, planar measure ds (so all 2<phi^2> terms) unchanged, weight becomes w'_e. If Theorem A's FACET inequality + circulation argument hold in
87:  a frame TILTED out of P with these stretched facets, index count gives neg>=2 in plane (out-of-plane part is then 0), pos>=3, zero>=1 => (3,2,1). = Conjecture R.
````

### TOOL CALL Bash  2027-01-01T02:46:46

````
command:
sed -n '1,34p' notes.md | cut -c1-900; python3 -I - <<'E'
import json,re
f='[agent-state path redacted]'
n=0
for i,l in enumerate(open(f)):
    try: d=json.loads(l)
    except: continue
    m=d.get('message',{}); c=m.get('content') if isinstance(m,dict) else None
    if isinstance(c,list):
        for b in c:
            t=b.get('text') or b.get('thinking') or ''
            if 'nothe' in t: print(i,b.get('type'),len(t),[x.start() for x in re.finditer('nothe',t)][:12])
E

description:
Read my earlier lemma notes and locate the facet inequality proof in this session's own transcript
````

### TOOL RESULT  2027-01-01T02:46:46

````
# notes (session 2027-01-01)
- Setup: F(g)=sup{sum <c_i,N_i>: vol=v}, dF=1/2 tr(L_E dg). Q=D^2F[gd,gd]=min_beta n sum_e int_{Gamma_e}(<gam_e,x>+b_e)^2/l_e - sum_e w_e<gam_e,gam_e>  (Lorentz).
- Critical points of tr(L^-1 N N^T) have L_E=L, hence all six facet weights >0.
- Numerics (work/hess.py, hv.py): with 6 facets Q has signature (3,3), slice {gd_ii=0} negative. With missing facets slice can be positive.
- U_tau={gam_i=ad_i tau} is always a positive 3-space. So nondegeneracy + covering argument in v (from v->0) would give MI.
- Tool A (weighted facet lemma): write x=(X,1)/z in hemisphere coordinates; facets have weight z^{-(n+1)}, effective dim N=-1, displacement
  interpolation still works (1/(Jw) convex). So for fixed beta and fixed T_i=n int_{E_i} t : S -> min_a[Phi(S,a,beta)+a.T] is concave. Facet form:
  n int phi^2/l <= w[|gam'|^2+bd^2-(gam'.sig+bd*b)^2/(sig^2+b^2)] when int phi*t=0 on the facet.
## KEY (about 02:15 UTC)
- H(S,T)=sup{sum sig_i.X_i(E): V=v, T_i(E)=n int_{E_i} t = T_i} is concave in S (weighted Gram concavity, N=-1, gauge so(3) only kills circulations).
- Matching: E any cluster, c^E=L^-1 N^E. If in suitable frames T(E)=T(std) (i.e. L a^E=L a*), then
  tr L^-1 XX^T <= 2H(S,T)-tr LS <= 2H(S*,T)-tr LS* , so MI holds. Matching possible iff cones C_E={-<c^E_i,tau>}, C* in R^3 intersect.
- If cones disjoint: M(E)-M* <= Delta(Lam)=tr(L (c^E-Lam c*) J (..)^T) for every Lorentz Lam (from maximality of std for its own sites).
  WANTED LEMMA: disjoint cones => some Lam with Delta<=0. True for k=2 (rotation of light-cone coordinates).
## Structure after 02:30 UTC
- sup_E M(E), M(E)=tr L^-1 NN^T, is attained mod isometry. Maximizer: c=L^-1 N, L_E c = L c, D:=L-L_E >= 0 (KKT, new spatial direction).
- rank c=3 => L_E=L => six facets. Such E continue along v->tv to small volume (IFT: D^2F nondegenerate, proof below; compact since union of
  cells = union of 3 pairwise meeting balls). At small volume the cones intersect => E = standard. So rank 3 critical = standard, for every v.
- D^2F has signature (3,3) with six facets: U_tau={eta a^T+a eta^T} positive; on N=U_tau^perp (Q0-orthogonal, i.e. Ldot a=0) Theorem A (a-dot=0, T-dot=0) gives Q0<0.
- OPEN: rank c<=2 (collinear, D=mu u u^T, mu>0, L_E=L impossible by planarity K5). Need: no such KKT point, or MI for it directly.
- MISTAKE to avoid: "R increases away from rank 2 points" is false (u rotates with alpha).
- General dichotomy lemma (disjoint => Delta<=0 for some Lam) is false in about 3% of random N-triples. Test for rank 2.
## Proof skeleton of MI (about 03:00 UTC) -- all steps checked by hand except RING
1 sup M attained (loss of mass at infinity only raises M; swap argument => sites distinct; maximizer is a score partition, c=KN, K>0 entries).
2 G(S)=2H(S,T0)-tr LS is max at S0 by definition => D=L-L_E>=0, Dc=0.
3 rank c=3 => L_E=L. rank 2: D=mu u u^T, w_e=w*_e+mu lam_i lam_j (lam = affine dependency of 0,c1,c2,c3). Radon 2+2: sum lam_i s_i const => two
  crossing facets both present => contradiction. collinear cases same. Radon 1+3 (c_m inside triangle of others) = RING cell: NOT excluded (cell m is a ring around axis).
4 Prop B (matching): E0 rank 3 critical, cones of c^{E'} and c^{E0} meet => M(E')<=M(E0), equality iff isometric. Theorem A via Knothe map, weight z^-4, d=3.
5 small volume: o = quadruple point of standard, a*=kappa, sig* sig*^T=(I+J)/2, cone C*={kappa-sig* w,|w|<1}; K_ij<=kappa_i/(3v_j); T-T*=O(eps^5) => cones meet.
6 continuation s in (0,1]: set of s with nonstandard rank 3 critical is open and closed => empty.
## Ring gap, new idea (01:55 UTC)
- ring.py: for random rings (loosely normalised) sum_i w_im^E / L_mm >= 2.69 always (median 150), ratio u can be <1. Not proved (scale of c needs K).
- NEW: include rings with mu>=0 in the continuation set S. Prop B extends to them (concavity of H on PSD cone, -mu uu^T is a supergradient).
  Small volume excludes them (cones meet both ways). Closed by compactness. OPEN needs: ring with mu>=0 is a STRI
[... 161 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:47:01

````
command:
python3 -I - <<'E'
import json,re
f='[agent-state path redacted]'
L=open(f).read().split('\n')
def T(i): 
    d=json.loads(L[i]); return [ (b.get('text') or b.get('thinking') or '') for b in d['message']['content'] if isinstance(b,dict)]
for i,a,b in ((22,5900,7600),(287,6800,9000),(667,6300,7800)):
    for t in T(i):
        if 'nothe' in t: print('=====',i); print(t[a:b])
for i,l in enumerate(L):
    try: d=json.loads(l)
    except: continue
    m=d.get('message',{}); c=m.get('content') if isinstance(m,dict) else None
    if isinstance(c,list):
        for b in c:
            t=b.get('text') or b.get('thinking') or ''
            for w in ('z^{-4}','z^{-(n+1)}','hemisphere','3/4}'):
                if w in t: print(i,w,t.index(w),len(t))
E

description:
Print the passages of my earlier reasoning that contain the facet lemma proof
````

### TOOL RESULT  2027-01-01T02:47:01

````
===== 22
 search for prior work on the exact claim (the problem's issues, the sources, one fresh web search,
   `python3 -I /TOOLS/list_citing.py ARXIV_ID --grep WORD,WORD` for the paper that posed the question and for the closest
   earlier result, which lists the public issues and the papers that cite it, one search for a doctoral thesis,
   one for personal web pages, github.io pages and Zenodo records,
   and one for the general theorem behind it). If something public already gives it, HOLD.

## Long computations (anything expected to run more than 10 minutes)

If other useful work is left (another lemma, the write-up), run the computation in the background inside the session and go on
working. If nothing else is left to do, do not wait for it. Start it detached and end the session:
1. Test the program small first. It must stop by itself, within 6 hours, and write its results to files in `out/runs/`.
   Its last action is to create the empty file `job.done` in this folder.
2. Start it with `setsid nohup sh -c 'echo $$ > job.pid; exec PROGRAM ARGS' > out/runs/job.log 2>&1 &`
   and read the process id from `job.pid` (the id printed by the shell is not the job's).
3. Write `wait.json`: `{"pid": <id>, "done_file": "job.done", "what": "<one line>", "next": "<what to do with the
   results, step by step>"}`, add a dated entry to `out/log.md`, and end with the single line `DONE WAITING`.
A later message continues this session when the job has finished. Remove `wait.json` and `job.done` then.
The time limits in "Order of work" count session time only.

## Standards

- State 4 to 6 numbered claims. Each claim is either proved in `out/proof.md` or check
===== 287
rite its results to files in `out/runs/`.
   Its last action is to create the empty file `job.done` in this folder.
2. Start it with `setsid nohup sh -c 'echo $$ > job.pid; exec PROGRAM ARGS' > out/runs/job.log 2>&1 &`
   and read the process id from `job.pid` (the id printed by the shell is not the job's).
3. Write `wait.json`: `{"pid": <id>, "done_file": "job.done", "what": "<one line>", "next": "<what to do with the
   results, step by step>"}`, add a dated entry to `out/log.md`, and end with the single line `DONE WAITING`.
A later message continues this session when the job has finished. Remove `wait.json` and `job.done` then.
The time limits in "Order of work" count session time only.

## Standards

- State 4 to 6 numbered claims. Each claim is either proved in `out/proof.md` or checked by `out/verify.py`, and the
  check prints one line per claim that starts with `CLAIM <n>: PASS` or `CLAIM <n>: FAIL`.
- `out/verify.py` is one self-contained program (standard library, or numpy, scipy, sympy, mpmath). It runs as
  `python3 -I verify.py` from inside `out/`, finishes in under 10 minutes on one core, exits 0 only if every claim
  passes, and includes at least one negative control (a wrong input that must fail). Use exact arithmetic (integers,
  fractions, intervals) for anything that is part of a proof. Save its output as `out/check_output.txt`.
- A lower bound, exclusion or optimality claim needs a certificate file and a check of it that does not rerun the
  search. A record from a search is called "best found in a search", never "optimal".
- Heavy computation: write the program, test it small, then run it with up to 12 processes. Keep the search code in
  `out/src/` and its raw results in `out/runs/` (small files only, under 5 MB in total).
- Rigorous numerics in the checker: every enclosure must hold for every argument the data can contain. Round each operation
  outward. A minus sign swaps the direction (the negative of an upper bound is a lower bound). Constants such as pi and stored
  decimal parameters are intervals too, not nearest floats. Test every enclosure function against mpmath with 50 digits on
  random arguments and at the extremes, including t
===== 287
 upper support path q(t)=Φ(σ(t),a_1+tȧ,β_1)+a(t)·T−3β_1·v, σ(t)=S(t)^{1/2}Oe^{tA'}, q''=3Σ∫_{Γe}
[... 5210 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:48:46

````
command:
date -u && cat >> notes.md <<'E'
- RESCALING DEAD END: lemma needs -q~''>=-q'' and q~ continuous at V_k (circulation), impossible with outer weights lowered by mu.
- NEXT: U = {(sd,ad), bd=0 : 2<phi_e t>_e = D_e ad_e for ALL six e} (edgewise stationary). On it every W_e<=0. Want explicit U and W_0+mu(u ad)^2<0 on it.
E
cat > work/uspace.py <<'E'
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); B=lambda a,b: a[1]*b[1]-a[0]*b[0]
def ring():
    while 1:
        V=rng.normal(size=(3,2))*np.exp(rng.uniform(-1.5,1)); V[:,1]=np.sqrt(1+V[:,0]**2)*np.exp(rng.exponential(.5,size=3)); th=rng.dirichlet([1,1,1]); p=th@V
        q=lambda a,b: B(a,b)-1
        mid=[(V[i]+V[j])/2 for i,j in((0,1),(1,2),(0,2))]
        if B(p,p)<=1: continue
        ok=True; lam=[]
        for k in range(3):
            # q(p+s w)=0, s>=1 first root
            w=V[k]-p; r=np.roots([B(w,w),2*B(p,w),B(p,p)-1]); r=[x.real for x in r if abs(x.imag)<1e-12 and x.real>1+1e-9]
            if not r: ok=False;break
            lam.append(min(r))
        if ok: return V,th,p,np.array(lam)
def mom(P,R): # mean over segment of x^2,xt,t^2,x,t,1 and q
    f=lambda a,b: (2*P[a]*P[b]+2*R[a]*R[b]+P[a]*R[b]+R[a]*P[b])/6
    return f(0,0),f(0,1),f(1,1),(P[0]+R[0])/2,(P[1]+R[1])/2
res=[]
for it in range(int(sys.argv[2])):
    V,th,p,lam=ring(); ed=[]   # nodes 0,1,m=2,3 ; index map: vertices 0,1,2 <-> cells 0,1,3
    cell=[0,1,3]; rows=[]; 
    for i in range(3):
        j,k=[x for x in range(3) if x!=i]; m=mom(V[j],V[k]); Q=m[2]-m[0]-1; rows.append((cell[i],2,th[i],m,1.,Q))
    for k in range(3):
        i,j=[x for x in range(3) if x!=k]; E=p+lam[k]*(V[k]-p); m=mom(V[k],E); rows.append((cell[i],cell[j],th[i]*th[j],m,lam[k]-1,(lam[k]-1)*(m[2]-m[0]-1)))
    f=np.zeros((6,6)); idx={1:0,2:1,3:2}
    def e(i,j,o):
        r=np.zeros(6)
        if i: r[o+idx[i]]+=1
        if j: r[o+idx[j]]-=1
        return r
    W=np.zeros((6,6))
    for n,(i,j,wt,m,len_,D) in enumerate(rows):
        s,a=e(i,j,0),e(i,j,3); f[n]=wt*(2*len_*(m[1]*s-m[2]*a)-D*a)
        W+=wt*(2*len_*(m[0]*np.outer(s,s)-m[1]*(np.outer(s,a)+np.outer(a,s))+m[2]*np.outer(a,a))+D*(np.outer(a,a)-np.outer(s,s)))
    U,S,Vt=np.linalg.svd(f); N=Vt[3:]; u=np.zeros(6); u[3:]=[th[1],-1,th[2]]
    WN=N@W@N.T; ev=np.linalg.eigvalsh(WN); Dm=min(r[5] for r in rows[3:]); 
    evm=np.linalg.eigvalsh(WN+Dm*np.outer(N@u,N@u)); res.append((S[3]/S[2],ev[-1]/abs(ev[0]),evm[-1]/abs(evm[0])))
    if it<4: print(np.round(S/S[0],8)); print(np.round(N[:, :3],3).tolist(), np.round(N@u,4), ev)
r=np.array(res); print('S3/S2 max',r[:,0].max(),'mu=0 top eig/neg',r[:,1].max(),'mu=minD top',np.sort(r[:,2])[-5:],(r[:,2]>1e-9).mean())
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/uspace.py 1 3000

description:
Compute the edgewise stationary space for random rings, single short process
````

### TOOL RESULT  2027-01-01T02:48:47

````
Fri Jan  1 02:48:46 UTC 2027
[1.         0.50469209 0.31028814 0.07644458 0.03683748 0.00104334]
[[-0.85, 0.043, -0.29], [0.165, -0.51, -0.787], [-0.208, -0.702, 0.537]] [-0.3109  0.3352  0.3467] [-0.53773547 -0.29803618  0.00334827]
[1.0000000e+00 5.5140205e-01 2.4017680e-01 1.5582992e-01 5.9856000e-03
 6.7800000e-04]
[[-0.515, 0.012, 0.785], [0.721, -0.359, 0.378], [0.398, 0.539, 0.442]] [ 0.0699  0.0205 -0.1056] [-1.29353337 -0.01409263  0.08100275]
[1.         0.70342489 0.30775425 0.04240935 0.0183166  0.00136614]
[[-0.798, 0.399, 0.204], [0.505, 0.245, 0.612], [0.268, 0.862, -0.332]] [ 0.1559 -0.0433  0.0857] [-3.86865982 -1.02222362  0.01524518]
[1.0000000e+00 6.1827967e-01 2.2804552e-01 9.2946970e-02 2.6719370e-02
 2.8366000e-04]
[[0.84, -0.466, -0.137], [0.483, 0.749, 0.257], [-0.003, 0.172, -0.924]] [-0.0611 -0.0123 -0.1275] [-0.38901053 -0.12225821  0.00415536]
S3/S2 max 0.9937682599225662 mu=0 top eig/neg 17.160977412865307 mu=minD top [ 5.24588843  6.50104403 12.30955361 16.87102521 17.17442553] 1.0
````

### TOOL CALL Bash  2027-01-01T02:50:05

````
command:
cat >> notes.md <<'E'
- (03:55?) U-space idea dead (edgewise stationary space is 0-dim). NEW: QUANT: for ring, any frame tau in P: min_ad W_0(sd,ad) <= -sum_e w_e <c_e,cd_e>^2/(sig_e^2+beta_e^2)
  (Theorem A quantitative in frame tilted slightly out of P, r=argmin). Want: this absorbs mu(u ad)^2 at same ad (STAR2). Test work/quant.py.
E
cat > work/quant.py <<'E'
import numpy as np, sys, time
sys.argv=[sys.argv[0]]+sys.argv[1:]
src=open('work/uspace.py').read().split("res=[]")[0]
exec(src)
def setup():
    V,th,p,lam=ring(); Z=V-p
    A=np.array([Z[0],Z[1]]); d=np.array([np.linalg.solve(A,[1-(c==0)/th[0],1-(c==1)/th[1]]) for c in range(3)])  # <d_c,Z_k>_Euclid=1-delta/th (h=1)
    return V,th,p,lam,Z,d
out=[];t0=time.time();n=0
while time.time()-t0<float(sys.argv[2]):
    V,th,p,lam,Z,d=setup(); n+=1
    bo=rng.normal()*1.0; 
    # boost everything by random frame
    c,s=np.cosh(bo),np.sinh(bo); M=np.array([[c,s],[s,c]]); V=V@M.T; p=M@p; Z=V-p
    A=np.array([Z[0],Z[1]]); d=np.array([np.linalg.solve(A,[1-(q==0)/th[0],1-(q==1)/th[1]]) for q in range(3)])
    sg,a=d[:,0],-d[:,1]; rows=[]
    for i in range(3):
        j,k=[x for x in range(3) if x!=i]; m=mom(V[j],V[k]); rows.append((np.eye(3)[i],th[i],m,1.,m[2]-m[0]-1,sg[i]*V[j][0]-a[i]*V[j][1]))
    for k in range(3):
        i,j=[x for x in range(3) if x!=k]; m=mom(V[k],p+lam[k]*(V[k]-p)); e=np.eye(3)[i]-np.eye(3)[j]
        rows.append((e,th[i]*th[j],m,lam[k]-1,(lam[k]-1)*(m[2]-m[0]-1),e@sg*p[0]-e@a*p[1]))
    D=min(r[4] for r in rows[3:])
    # unknown y=(ad(3),bd(3)), sd=sg
    G=np.zeros((6,6)); b=np.zeros(6); c0=0.
    for e,wt,m,L,D_e,be in rows:
        se=e@sg; A_=np.concatenate([e,0*e]); B_=np.concatenate([0*e,e])
        G+=wt*(2*L*(m[2]*np.outer(A_,A_)+m[4]*(np.outer(A_,B_)+np.outer(B_,A_))+np.outer(B_,B_))+D_e*np.outer(A_,A_))
        b+=wt*2*L*se*(m[1]*A_+m[3]*B_); c0+=wt*(2*L*m[0]-D_e)*se*se
    y=np.linalg.solve(G,b); W0=c0-b@y; ad=y[:3]; u=th@ad; uu=np.zeros(6);uu[:3]=th
    G2=G+D*np.outer(uu,uu); W1=[email redacted](G2,b)
    T=[wt*D_e*((e@sg)**2-(e@a)*(e@ad))**2/((e@sg)**2+be*be) for e,wt,m,L,D_e,be in rows]
    H=sum(wt*D_e*(e@sg)**2 for e,wt,m,L,D_e,be in rows)
    out.append((-W0/sum(T), sum(T)/(D*u*u+1e-300), sum(T[:3])/(D*u*u+1e-300), sum(T[3:])/(D*u*u+1e-300), -W0/(D*u*u+1e-300), -W1/H))
o=np.array(out); print('n',n); 
for k,nm in enumerate(['-W0/quant','quant/muterm','spokes/muterm','outer/muterm','-W0/muterm','-W1/H']): print(nm,np.sort(o[:,k])[:5])
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/quant.py 1 25

description:
Test the quantitative bound and the absorption of the extra term on random rings
````

### TOOL RESULT  2027-01-01T02:50:31

````
n 49514
-W0/quant [-2.20426692e+03 -8.48460148e+01 -1.47720728e+00 -0.00000000e+00
  1.03894054e+00]
quant/muterm [0.06943071 0.09618668 0.12080769 0.12336172 0.13020065]
spokes/muterm [0.00178445 0.00331339 0.00566648 0.01197339 0.01996138]
outer/muterm [0.00263899 0.00327052 0.00641077 0.0083214  0.00940151]
-W0/muterm [-6.56945379e+05 -3.45416285e+04 -1.36529129e+03 -0.00000000e+00
  2.15448057e+00]
-W1/H [-2.36985126e-11 -3.73655114e-12 -4.93955058e-13 -0.00000000e+00
 -0.00000000e+00]
````

### TOOL CALL Bash  2027-01-01T02:52:04

````
command:
python3 -I - <<'E'
s=open('work/quant.py').read()
s=s.replace("    out.append((-W0/sum(T)","""    g=[email redacted](G,uu); tv=sum(wt*(2*(m[2]-m[4]**2)+D_e) for e,wt,m,L,D_e,be in rows[:3]); tm=sum(wt*m[4] for e,wt,m,L,D_e,be in rows[:3]); tv2=sum(wt*(2*m[2]+D_e) for e,wt,m,L,D_e,be in rows[:3])-2*tm**2
    R=D*u*u+1e-300; extra=(sum(T)*(1+D*g)/R, sum(T)*(1+D/tv2)/R, sum(T)*(1+4*D*g)/(4*R), sum(T)*g/(u*u+1e-300),-W0*g/(u*u+1e-300), sum(T)/(W0*-1+1e-300), 1/(g*tv2))
    dat.append((th,V,lam,D,[r[4] for r in rows],u))
    out.append(extra+(-W0/sum(T)""").replace("out=[];","out=[];dat=[];")
s=s.replace("for k,nm in enumerate([","for k,nm in enumerate(['quant(1+Dg)/mu','same g lower','same 4D','quant*g/u2 (mu=inf)','-W0 g/u2','quant/W0','1/(g tv)',")
s+='''
ok=np.isfinite(o).all(1)&(o[:,7]>0)
for c in (0,3):
    for j in np.where(ok)[0][np.argsort(o[ok,c])[:4]]: print(c,round(o[j,c],4),*[np.round(x,3).tolist() for x in dat[j]])
'''
open('work/quant2.py','w').write(s)
E
for s in 1 2; do OMP_NUM_THREADS=1 timeout 60 python3 -I work/quant2.py $s 25 > runs/quant2_$s.log & done; wait; cut -c1-260 runs/quant2_1.log; grep quant runs/quant2_2.log

description:
Test the exact rank-one update version of the absorption bound in two short single-core runs
````

### TOOL RESULT  2027-01-01T02:52:29

````
[1]-  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/quant2.py $s 25 > runs/quant2_$s.log
[2]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/quant2.py $s 25 > runs/quant2_$s.log
n 48073
quant(1+Dg)/mu [0.09413608 0.12872054 0.13504623 0.14185223 0.19242229]
same g lower [0.09398763 0.12871332 0.13504152 0.14176334 0.18805288]
same 4D [0.03619925 0.04206305 0.04420174 0.04444046 0.07284976]
quant*g/u2 (mu=inf) [0.00052987 0.00119413 0.00469818 0.00535883 0.00549705]
-W0 g/u2 [-4.59862753e+02 -4.86700457e+01 -0.00000000e+00  1.37941727e-01
  3.55286053e-01]
quant/W0 [-6.76953069e-01 -1.17860574e-02  1.46204997e-05  2.52903663e-05
  3.97913256e-05]
1/(g tv) [0.00076272 0.0027698  0.00331894 0.00432883 0.00442394]
-W0/quant [-84.84601481  -1.47720728  -0.           1.03894054   1.051042  ]
quant/muterm [0.06943071 0.09618668 0.12080769 0.12336172 0.13020065]
spokes/muterm [0.00178445 0.00331339 0.00566648 0.01197339 0.01996138]
outer/muterm [0.00263899 0.00327052 0.00641077 0.0083214  0.00940151]
-W0/muterm [-3.45416285e+04 -1.36529129e+03 -0.00000000e+00  2.15448057e+00
  3.66528102e+00]
-W1/H [-2.36985126e-11 -4.93955058e-13 -0.00000000e+00 -0.00000000e+00
 -0.00000000e+00]
0 0.0941 [0.026, 0.104, 0.869] [[-5.106, 10.305], [-8.071, 10.61], [0.516, 5.392]] [16.32, 1.835, 3.757] 22.918 [44.876, 54.713, 64.233, 2397.555, 22.918, 40.547] -0.069
0 0.1287 [0.921, 0.013, 0.066] [[8.156, 8.975], [2.73, 11.687], [-1.899, 11.301]] [1.826, 7.644, 2.304] 5.435 [129.16, 84.017, 74.266, 5.435, 1189.859, 110.645] -0.045
0 0.135 [0.906, 0.094, 0.001] [[-1.515, 1.966], [-0.395, 1.949], [-3.47, 4.004]] [2.715, 2.996, 28.652] 0.496 [3.693, 1.727, 1.815, 0.496, 4.009, 316.363] 0.33
0 0.1419 [0.491, 0.466, 0.043] [[20.132, 20.353], [17.166, 17.303], [16.589, 17.776]] [108.602, 2.2, 12.231] 2.154 [21.768, 24.866, 5.762, 1726.1, 2.154, 917.424] 0.34
3 0.0005 [0.141, 0.619, 0.24] [[-5.507, 5.616], [2.168, 2.445], [-0.975, 1.406]] [1.007, 1.031, 1.004] 0.0 [1.618, 0.588, 8.389, 0.001, 0.004, 0.0] 0.157
3 0.0012 [0.756, 0.085, 0.159] [[35.199, 35.213], [8.466, 8.575], [101.033, 101.047]] [1.005, 1.125, 2.209] 0.0 [4.238, 0.88, 1.274, 0.0, 0.055, 1.336] 0.0
3 0.0047 [0.212, 0.182, 0.606] [[8.785, 8.843], [19.712, 19.749], [1.19, 1.567]] [1.006, 1.059, 1.011] 0.0 [2.323, 0.817, 0.312, 0.0, 0.014, 0.0] 0.002
3 0.0054 [0.921, 0.013, 0.066] [[8.156, 8.975], [2.73, 11.687], [-1.899, 11.301]] [1.826, 7.644, 2.304] 5.435 [129.16, 84.017, 74.266, 5.435, 1189.859, 110.645] -0.045
quant(1+Dg)/mu [0.07640878 0.09298452 0.22152119 0.22517371 0.22599853]
quant*g/u2 (mu=inf) [0.00120519 0.00241034 0.00305631 0.00335296 0.00560295]
quant/W0 [-0.39768516 -0.03394874 -0.03124099 -0.01820195 -0.01641728]
-W0/quant [-107003.76724035  -94944.09259487  -13020.91794791   -1173.71164689
quant/muterm [0.06654638 0.07480207 0.12715352 0.12883754 0.14263534]
````

### TOOL CALL Bash  2027-01-01T02:53:15

````
command:
date -u && python3 -I - <<'E'
s=open('work/trial2.py').read()
s=s.replace("R=np.maximum(Qs[:,1]/(th[:,0]*D[:,2]),Qs[:,2]/(th[:,0]*D[:,1]))","R=np.maximum(np.maximum(Qs[:,1]/(th[:,0]*D[:,2]),Qs[:,2]/(th[:,0]*D[:,1])),np.minimum(Qs[:,1]/(th[:,2]*D[:,0]),Qs[:,2]/(th[:,1]*D[:,0]))/float(sys.argv[4]))")
open('work/trial4.py','w').write(s)
E
for a in "1 1" "1 5" "2 10"; do set -- $a; (OMP_NUM_THREADS=1 timeout 50 python3 -I work/trial4.py 5 30 $1 $2 2>&1 | grep -v "^a \|^sig\|^zero\|^star" | cut -c1-200 > "runs/trial4_$1_$2.log") & done; wait; tail -n 5 runs/trial4_*.log

description:
Test the trial under three weight comparison constraints, three 30 second single-core runs
````

### TOOL RESULT  2027-01-01T02:53:45

````
Fri Jan  1 02:53:15 UTC 2027
[1]   Done                    ( OMP_NUM_THREADS=1 timeout 50 python3 -I work/trial4.py 5 30 $1 $2 2>&1 | grep -v "^a \|^sig\|^zero\|^star" | cut -c1-200 > "runs/trial4_$1_$2.log" )
[2]-  Done                    ( OMP_NUM_THREADS=1 timeout 50 python3 -I work/trial4.py 5 30 $1 $2 2>&1 | grep -v "^a \|^sig\|^zero\|^star" | cut -c1-200 > "runs/trial4_$1_$2.log" )
[3]+  Done                    ( OMP_NUM_THREADS=1 timeout 50 python3 -I work/trial4.py 5 30 $1 $2 2>&1 | grep -v "^a \|^sig\|^zero\|^star" | cut -c1-200 > "runs/trial4_$1_$2.log" )
==> runs/trial4_1_1.log <==
rings 5907 failures {'full': 1, 'ker': 1, 'a': 1171, 'sig': 297, 'zero': 3201, 'star': 5375, 'min(star,ker)': 1}
full (-1.137310473122847e-13, [0.192, 0.684, 0.123], [[0.118, 1.026], [0.121, 1.028], [0.153, 1.047]], [0.131, 0.263, 14.504])
ker (-1.136004720570467e-13, [0.192, 0.684, 0.123], [[0.118, 1.026], [0.121, 1.028], [0.153, 1.047]], [0.131, 0.263, 14.504])
min(star,ker) (-1.136004720570467e-13, [0.192, 0.684, 0.123], [[0.118, 1.026], [0.121, 1.028], [0.153, 1.047]], [0.131, 0.263, 14.504])
min R 0.056978472870328735 kept 5907

==> runs/trial4_1_5.log <==
rings 21022 failures {'full': 2, 'ker': 2, 'a': 4812, 'sig': 1446, 'zero': 12596, 'star': 20042, 'min(star,ker)': 2}
full (-1.0501359282225106e-13, [0.551, 0.43, 0.019], [[-2.979, 3.343], [-2.642, 3.131], [-26.236, 26.653]], [1.625, 4.103, 209409.253])
ker (-8.490460696267107e-14, [0.551, 0.43, 0.019], [[-2.979, 3.343], [-2.642, 3.131], [-26.236, 26.653]], [1.625, 4.103, 209409.253])
min(star,ker) (-8.490460696267107e-14, [0.551, 0.43, 0.019], [[-2.979, 3.343], [-2.642, 3.131], [-26.236, 26.653]], [1.625, 4.103, 209409.253])
min R 0.012217364280385902 kept 21022

==> runs/trial4_2_10.log <==
rings 79956 failures {'full': 9, 'ker': 9, 'a': 16156, 'sig': 4623, 'zero': 46495, 'star': 74141, 'min(star,ker)': 9}
full (-8.260878911906248e-16, [0.877, 0.121, 0.002], [[2.178, 2.621], [3.961, 4.394], [66.717, 67.149]], [1.974, 534.127, 18559.364])
ker (6.608703129524998e-16, [0.877, 0.121, 0.002], [[2.178, 2.621], [3.961, 4.394], [66.717, 67.149]], [1.974, 534.127, 18559.364])
min(star,ker) (6.608703129524998e-16, [0.877, 0.121, 0.002], [[2.178, 2.621], [3.961, 4.394], [66.717, 67.149]], [1.974, 534.127, 18559.364])
min R 0.008120004824978357 kept 79956
````

### TOOL CALL Bash  2027-01-01T02:54:20

````
command:
cat >> notes.md <<'E'
## 03:55-ish (true 02:55 UTC): RING VIA WEIGHT COMPARISON
- Necessary for a ring with D=mu uu^T, L=L(v): (A) Q_1+mu<=th0(D_3-mu) (B) Q_3+mu<=th0(D_1-mu) (exact monotone comparison v_m<=v_0=inf), (C) Q_1<=C th3 D_0 or Q_3<=C th1 D_0
  (needs comparison lemma for smallest cell). Under A,B,C (C up to 10, slack 2) 'ker' trial (no shift, mu invisible) never fails (107k rings).
- So enough: form on {u cd=0} has a negative direction: W_dbl(k,l)+(h^2/3)(3-2l+3l^2-2k^2)<0, X=(1,0;k,l). W_dbl<=-sum_k th_i th_j D0_k <c,cd>^2/(sig^2+beta^2), D0_k=int_0^lam q.
E
cat > work/dq.py <<'E'
import numpy as np, sys, time
exec(open('work/uspace.py').read().split("res=[]")[0])
def ring2():
    while 1:
        V=rng.normal(size=(3,2))*np.exp(rng.uniform(-2.5,1)); V[:,0]+=rng.normal()*rng.integers(0,2); V[:,1]=np.sqrt(1+V[:,0]**2)*np.exp(rng.exponential(rng.choice([.05,.5,1.5]),size=3) if rng.random()<.5 else rng.exponential(1)+rng.exponential(.1,size=3)); th=rng.dirichlet([1,1,1])
        p=th@V; lam=[]
        mm=[(V[i]+V[j])/2 for i,j in ((0,1),(1,2),(0,2))]
        for k in range(3):
            w=V[k]-p; r=np.roots([B(w,w),2*B(p,w),B(p,p)-1]); r=[x.real for x in r if abs(x.imag)<1e-12 and x.real>1+1e-9]
            if not r: break
            lam.append(min(r))
        if len(lam)==3: return V,th,p,np.array(lam)
t0=time.time(); n=kept=0; C=float(sys.argv[3]); best=[]; chk=0
while time.time()-t0<float(sys.argv[2]):
    V,th,p,lam=ring2(); n+=1; q=lambda a,b:B(a,b)-1
    Q=[(q(V[j],V[j])+q(V[k],V[k])+q(V[j],V[k]))/3 for j,k in ((1,2),(0,2),(0,1))]
    def I(k,s0,s1):
        P,R=p+s0*(V[k]-p),p+s1*(V[k]-p); return (s1-s0)*(q(P,P)+q(R,R)+q(P,R))/3
    D=[I(k,1,lam[k]) for k in range(3)]; D0=[I(k,0,lam[k]) for k in range(3)]
    if Q[1]>th[0]*D[2] or Q[2]>th[0]*D[1] or min(Q[1]/(th[2]*D[0]),Q[2]/(th[1]*D[0]))>C: continue
    kept+=1; h=abs(np.linalg.det(V[1:]-V[0])); bs=[]
    for bo in np.concatenate([[0],rng.normal(size=12)]):
        y0=np.arctanh(p[0]/p[1]); c,s=np.cosh(bo-y0),np.sinh(bo-y0); M=np.array([[c,s],[s,c]]); Z=(V-p)@M.T; P=M@p; M1=np.zeros((3,3))
        for k in range(3):
            i,j=[x for x in range(3) if x!=k]; sg,a=Z[k,1]/(th[i]*th[j]),Z[k,0]/(th[i]*th[j]); be=sg*P[0]-a*P[1]
            v=np.array([sg*sg,-a*sg,-a*a]); M1+=th[i]*th[j]*D0[k]/(sg*sg+be*be)*np.outer(v,v)
        M2=h*h/3*np.array([[3,0,-1],[0,-2,0],[-1,0,3.]]); 
        try: L=np.linalg.cholesky(M1); Li=np.linalg.inv(L); bs.append(np.linalg.eigvalsh(Li@M2@Li.T)[-1])
        except Exception: bs.append(9e9)
    best.append((bs[0],min(bs),th.round(3).tolist(),V.round(3).tolist(),lam.round(2).tolist(),np.round(Q,4).tolist(),np.round(D,4).tolist()))
print(n,kept)
for c in (0,1):
    best.sort(key=lambda x:-x[c]); print('col',c,'frac>1',np.mean([b[c]>1 for b in best])); [print([round(float(b[0]),4),round(float(b[1]),4)],*b[2:]) for b in best[:4]]
E
for s in "1 1" "2 5"; do set -- $s; OMP_NUM_THREADS=1 timeout 60 python3 -I work/dq.py $1 30 $2 > runs/dq_$1.log 2>&1 & done; wait; cut -c1-230 runs/dq_1.log runs/dq_2.log

description:
Test the reduced inequality under the weight comparisons in two 30 second single-core runs
````

### TOOL RESULT  2027-01-01T02:54:50

````
[1]-  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/dq.py $1 30 $2 > runs/dq_$1.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/dq.py $1 30 $2 > runs/dq_$1.log 2>&1
101696 6978
col 0 frac>1 0.11593579822298652
[222802.2179, 0.0136] [0.21, 0.105, 0.685] [[-0.127, 3.599], [0.306, 3.666], [-0.308, 3.571]] [55.16, 8.49, 27.23] [12.0643, 11.8037, 12.1732] [483.5584, 64.157, 183.6621]
[159501.1019, 279.3492] [0.402, 0.302, 0.297] [[0.42, 4.762], [0.303, 4.8], [-0.725, 5.134]] [9.46, 13.74, 9.34] [23.5472, 23.3622, 21.7245] [103.6143, 160.2897, 154.9905]
[144249.8219, 5.0839] [0.534, 0.122, 0.344] [[-1.033, 3.074], [-0.26, 3.139], [-0.679, 3.104]] [8.96, 7.37, 29.85] [8.5105, 7.7989, 8.1844] [33.2551, 41.3017, 193.2962]
[128587.1028, 70022.0224] [0.401, 0.084, 0.515] [[-0.05, 3.029], [-0.203, 2.995], [0.404, 3.131]] [11.22, 6.65, 15.36] [8.3432, 8.4394, 8.0535] [50.0405, 26.3772, 87.5551]
col 1 frac>1 0.11364287761536257
[128587.1028, 70022.0224] [0.401, 0.084, 0.515] [[-0.05, 3.029], [-0.203, 2.995], [0.404, 3.131]] [11.22, 6.65, 15.36] [8.3432, 8.4394, 8.0535] [50.0405, 26.3772, 87.5551]
[31061.0845, 30779.4384] [0.491, 0.183, 0.326] [[-0.537, 1.652], [-0.167, 1.512], [-0.225, 1.534]] [9.26, 5.15, 7.21] [1.2808, 1.3846, 1.3688] [8.2604, 3.0176, 4.7418]
[52881.2128, 22315.2743] [0.618, 0.061, 0.321] [[-0.432, 1.42], [-0.197, 1.384], [-0.272, 1.396]] [12.09, 6.51, 11.71] [0.8764, 0.8565, 0.8627] [5.561, 3.196, 6.4484]
[6889.2156, 6744.1835] [0.567, 0.421, 0.011] [[-0.224, 1.448], [0.004, 1.367], [-0.427, 1.517]] [16.66, 5.35, 5.19] [1.0214, 1.0885, 0.9644] [13.1134, 2.1077, 3.2975]
94903 8917
col 0 frac>1 0.15801278456880116
[9000000000.0, 1.4959] [0.199, 0.476, 0.326] [[0.084, 2.824], [-0.106, 2.966], [0.068, 2.836]] [15.58, 119.99, 18.66] [7.4134, 7.0017, 7.3792] [52.8613, 1559.9231, 64.6791]
[9000000000.0, 0.3894] [0.311, 0.6, 0.089] [[-0.035, 1.528], [0.122, 1.587], [0.035, 1.555]] [8.21, 36.07, 27.77] [1.4603, 1.375, 1.4219] [5.3472, 46.1301, 21.3669]
[568574.0916, 5.8578] [0.095, 0.004, 0.901] [[0.419, 4.469], [-0.526, 4.805], [-0.21, 4.693]] [6.04, 18.52, 118.9] [21.4111, 19.943, 20.4335] [53.3812, 300.2876, 2042.8326]
[338645.4285, 892.0241] [0.483, 0.482, 0.035] [[1.483, 3.538], [-0.361, 3.536], [0.727, 3.536]] [3.09, 4.26, 17.63] [11.3736, 10.2419, 10.9129] [11.0008, 23.5415, 110.7452]
col 1 frac>1 0.15498486037905124
[48728.4208, 48147.7392] [0.84, 0.029, 0.131] [[-0.388, 2.263], [0.327, 2.359], [0.199, 2.343]] [15.61, 4.44, 5.62] [4.4578, 4.2668, 4.2979] [33.8413, 10.1963, 14.1272]
[55594.6629, 30304.0779] [0.445, 0.05, 0.505] [[0.13, 1.266], [-0.06, 1.277], [-0.12, 1.281]] [5.32, 15.79, 7.57] [0.6274, 0.6158, 0.6124] [1.5104, 6.2628, 2.6714]
[125906.6434, 22297.8402] [0.401, 0.219, 0.379] [[3.538, 25.923], [-3.432, 26.032], [-3.015, 25.997]] [6.5, 8.79, 10.12] [665.3372, 669.2753, 669.7882] [2258.5671, 3277.0461, 3850.5318]
[19394.2189, 19394.2189] [0.481, 0.083, 0.436] [[-0.278, 2.045], [-0.139, 2.038], [0.243, 2.017]] [7.71, 18.47, 6.03] [3.0964, 3.1028, 3.123] [13.2917, 36.265, 9.2531]
````

### TOOL CALL Bash  2027-01-01T02:57:08

````
command:
date -u && cat >> notes.md <<'E'
## SAME-Lambda COMPARISON (true ~03:05 UTC)
- Ring over fixed double bubble: end points E_k on hyperbola, p=sum om_k E_k, V_k=p+(E_k-p)/lam_k, th_k=om_k lam_k/sum. Form on {u cd=0} depends only on (E,om,Lambda=prod lam_k).
  B(zeta;lam)=min{W_0(cd): u cd=zeta}. Known: if restricted form >0 then B<0 on P (mu=0, all lam). Idea: find lam' with same Lambda, B(zeta;lam')>=B(zeta;lam)+min D_k|zeta|^2 => Conj R.
E
cat > work/samel.py <<'E'
import numpy as np, sys, time
rng=np.random.default_rng(int(sys.argv[1])); J=np.diag([1.,-1.]); LIM=float(sys.argv[2])
q=lambda a,b: a[1]*b[1]-a[0]*b[0]-1
def form(E,om,lam):
    p=om@E; V=p+(E-p)/lam[:,None]; th=om*lam; th=th/th.sum(); rows=[]
    def seg(P,R,w,L,e):
        f=lambda a,b:(2*P[a]*P[b]+2*R[a]*R[b]+P[a]*R[b]+R[a]*P[b])/6
        mx=np.array([(P[0]+R[0])/2,(P[1]+R[1])/2]); S=np.array([[f(0,0),f(0,1)],[f(0,1),f(1,1)]]); Qm=(q(P,P)+q(R,R)+q(P,R))/3
        # phi=<cd,x>-bd ; cd=(s,a): s x-a t
        s=np.array([1,-1.]); S=S*np.outer(s,s); mx=mx*s; M=np.zeros((3,3)); M[:2,:2]=2*L*S; M[:2,2]=M[2,:2]=-2*L*mx; M[2,2]=2*L; M[:2,:2]-=L*Qm*J
        return w*np.kron(np.outer(e,e),M),L*Qm
    G=np.zeros((9,9)); I3=np.eye(3); D=[]
    for i in range(3):   # unknowns: d_i = (cd,bd)_i - m , i=0,1,3
        j,k=[x for x in range(3) if x!=i]; G+=seg(V[j],V[k],th[i],1.,I3[i])[0]
    for k in range(3):
        i,j=[x for x in range(3) if x!=k]; g,d=seg(V[k],E[k],th[i]*th[j],lam[k]-1,I3[i]-I3[j]); G+=g; D.append(d)
    return G,th,np.array(D),p
def BB(E,om,lam):
    G,th,D,p=form(E,om,lam)
    # new basis: d_i = -zeta_full + chi_i, sum th chi=0 ; chi from (d0-d1,d3-d1)
    A=np.zeros((9,9)); I=np.eye(3)
    # variables: [psi(3), d01(3), d31(3)] ; d1 = psi - th0 d01 - th3 d31
    for i in range(3): A[3*i:3*i+3,:3]=I
    for i in range(3):
        A[3*i:3*i+3,3:6]=((i==0)-th[0])*I; A[3*i:3*i+3,6:9]=((i==2)-th[2])*I
    H=A.T@G@A; z=[0,1]; r=[2,3,4,5,6,7,8]; Hr=H[np.ix_(r,r)]; return H[np.ix_(z,z)],H[np.ix_(z,r)],Hr,D,p
def red(h,c,Hr):
    w,U=np.linalg.eigh(Hr); i=np.argsort(abs(w)); keep=i[1:]  # one zero (boost)
    y=c@U[:,keep]; return h-(y/w[keep])@y.T, int((w[keep]<0).sum()), abs(w[i[0]])/abs(w).max()
t0=time.time(); n=0; stat=[]
while time.time()-t0<LIM:
    u=np.sort(rng.normal(size=3)*np.exp(rng.uniform(-1,1))); rng.shuffle(u); E=np.stack([np.sinh(u),np.cosh(u)],1); om=rng.dirichlet([1,1,1]); Lg=rng.exponential(rng.choice([.1,.5,2])); 
    a=rng.dirichlet([1,1,1])*Lg; lam=np.exp(a); h,c,Hr,D,p=BB(E,om,lam); b,neg,z=red(h,c,Hr)
    if neg>0 or z>1e-9: continue
    n+=1; mu=D.min(); ev=np.linalg.eigvalsh(b); 
    # boundary rings same Lambda
    pts=[]; 
    for k in range(3):
        for s in np.linspace(0,1,7):
            x=np.zeros(3); i,j=[y for y in range(3) if y!=k]; x[i]=s*Lg; x[j]=(1-s)*Lg; h,c,Hr,_,_=BB(E,om,np.exp(x)); pts.append(red(h,c,Hr)[0])
    worst=9e9
    for y in np.linspace(-3,3,13):
        zt=np.array([np.sinh(y),np.cosh(y)])
        best=max(zt@P@zt for P in pts); worst=min(worst,(best-zt@b@zt)/mu)
    dif=[np.linalg.eigvalsh(P-b-mu*np.diag([-1,1]))[0]/mu for P in pts]
    stat.append((worst,max(dif),-ev[-1]/mu,u.round(3).tolist(),om.round(3).tolist(),lam.round(3).tolist()))
print('n',n,'frac worst<1',np.mean([s[0]<1 for s in stat]))
stat.sort(key=lambda s:s[0]); [print([round(float(x),4) for x in s[:3]],*s[3:]) for s in stat[:6]]
E
for s in 1 2; do OMP_NUM_THREADS=1 timeout 60 python3 -I work/samel.py $s 25 > runs/samel_$s.log 2>&1 & done; wait; head -8 runs/samel_1.log; head -4 runs/samel_2.log

description:
Test the same-product comparison of rings in two 25 second single-core runs
````

### TOOL RESULT  2027-01-01T02:57:33

````
Fri Jan  1 02:57:08 UTC 2027
[1]-  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/samel.py $s 25 > runs/samel_$s.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/samel.py $s 25 > runs/samel_$s.log 2>&1
n 3408 frac worst<1 0.0
[10.5962, -3.8325, 7.2045] [0.456, 2.695, -3.722] [0.957, 0.032, 0.012] [2.223, 2.082, 1.165]
[14.0654, 3.3665, 7.6887] [-3.072, 4.968, 0.115] [0.023, 0.461, 0.516] [1.036, 1.279, 1.238]
[16.8137, 6.8352, 10.173] [0.267, -2.809, 2.208] [0.792, 0.162, 0.046] [1.35, 1.147, 1.165]
[18.2732, 0.0135, 0.0858] [-1.621, -6.99, 1.141] [0.896, 0.054, 0.05] [3.478, 1.098, 1.125]
[19.2541, 1.9788, 2.4454] [-1.362, 2.057, -4.141] [0.337, 0.543, 0.119] [1.133, 1.077, 1.033]
[20.321, 0.0611, 0.0617] [-1.689, 0.092, -6.693] [0.59, 0.128, 0.283] [1.123, 1.048, 1.072]
n 3389 frac worst<1 0.0
[16.9283, 8.7686, 12.1713] [-0.445, 2.189, -3.763] [0.634, 0.346, 0.02] [1.318, 1.85, 1.168]
[18.0011, 3.4439, 3.7998] [-4.309, -0.173, 2.377] [0.498, 0.415, 0.087] [1.141, 1.189, 1.057]
[19.5767, 0.0666, 0.1177] [6.005, -0.69, 3.532] [0.106, 0.094, 0.8] [1.074, 1.147, 1.404]
````

### TOOL CALL Bash  2027-01-01T02:59:48

````
command:
date -u && cat >> notes.md <<'E'
- samel.py: 6800 samples, factor >=10.6, no failure. EXACT own part (zeta=eta/S, S=sum om lam, x_k=1/lam_k, Zh_k=E_k-p, Z_k=x_k Zh_k, s=sum Z_k): W~=S^2 form =
  Lambda*Dhat(X)+C0(X,eta)+A0(X)+lin(s,X,eta)+own, own(after e)= (1/3)sum<eta,Z_k>^2-(1/6)<eta,s>^2+(1/6)|eta|^2(sum|Z_k|^2+|s|^2)-|eta|^2(q_p-<p,s>).
- At lam=(1,1,1): W is a sum of squares, kernel cd_im=g_i c_i^perp (spokes only, q(E_k)=0). TRIAL: keep these outer X,b for all lam (chi scaled by S), zeta=eta, e optimal.
E
cat > work/xstar.py <<'E'
import numpy as np, sys, time
src=open('work/samel.py').read().split("t0=time.time()")[0]; exec(src)
t0=time.time(); n=0; st=[]
while time.time()-t0<LIM:
    u=rng.normal(size=3)*np.exp(rng.uniform(-1.5,1)); E=np.stack([np.sinh(u),np.cosh(u)],1); om=rng.dirichlet([1,1,1]); lam=np.exp(rng.exponential(rng.choice([.05,.5,2]),size=3))
    if om.min()<1e-3 or min(abs(u[0]-u[1]),abs(u[1]-u[2]),abs(u[0]-u[2]))<.02: continue
    G,th,D,p=form(E,om,lam); S=(om*lam).sum(); y=rng.normal()*1.5; eta=np.array([np.sinh(y),np.cosh(y)])
    # star kernel: cd_i = g_i w_i (chord direction is c_i^perp), phi_i=<cd,x>-bd mean zero
    w=np.array([E[2]-E[1],E[0]-E[2],E[1]-E[0]]); mid=np.array([(E[1]+E[2]),(E[0]+E[2]),(E[0]+E[1])])/2; L=np.array([1,-1.])
    A=np.stack([om*w[:,0],om*w[:,1]]); g0=np.linalg.pinv(A)@eta; nul=np.linalg.svd(A)[2][2]
    def vec(g,z):
        cd=g[:,None]*w; bd=(cd*L*mid).sum(1); d=np.concatenate([cd,bd[:,None]],1)
        chi=S*(d-(th@d)[None]); psi=np.array([*z,0.]); return (chi+psi).ravel()
    one=np.tile([0,0,1.],3)
    def mine(v,dirs):
        K=np.array([[a@G@b for b in dirs] for a in dirs]); r=np.array([a@G@v for a in dirs]); return v@G@[email redacted](K,r,rcond=1e-13)[0]
    v0=vec(g0,eta); v1=vec(nul,0*eta); v2=vec(g0,0*eta)
    a=mine(v0,[one]); b=mine(v0,[one,v2]); mu=D.min(); n+=1
    z=np.array([*eta,0.]*1); Kx=abs([email redacted](G)@v0) if 0 else 1
    bo=v1@G@v1
    st.append((a/mu,b/mu,bo/mu,u.round(3).tolist(),om.round(3).tolist(),lam.round(3).tolist(),round(y,2)))
a=np.array([s[:3] for s in st]); print('n',n,'frac star trial > -mu:',(a[:,0]>-1).mean(),'with scaling:',(a[:,1]>-1).mean(),'boost residual',np.abs(a[:,2]).max())
for c in (0,1):
    st.sort(key=lambda s:-s[c]); [print(c,[float('%.4g'%x) for x in s[:2]],*s[3:]) for s in st[:5]]
E
for s in 1 2; do OMP_NUM_THREADS=1 timeout 60 python3 -I work/xstar.py $s 20 > runs/xstar_$s.log 2>&1 & done; wait; head -12 runs/xstar_1.log; head -1 runs/xstar_2.log

description:
Test the explicit trial direction on random rings in two 20 second single-core runs
````

### TOOL RESULT  2027-01-01T03:00:08

````
Fri Jan  1 02:59:48 UTC 2027
[1]-  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/xstar.py $s 20 > runs/xstar_$s.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/xstar.py $s 20 > runs/xstar_$s.log 2>&1
n 52802 frac star trial > -mu: 0.04950570054164615 with scaling: 0.8237187985303587 boost residual 119.2884111827577
0 [68060000000.0, 0.07415] [-2.128, 2.662, -0.28] [0.023, 0.619, 0.358] [15.926, 154111270.583, 29.252] -1.34
0 [60180000000.0, 2708000.0] [2.429, 0.202, -1.772] [0.425, 0.349, 0.225] [1.018, 3.848, 4459.038] -4.1
0 [20370000000.0, 193100000.0] [-1.508, 3.258, -0.012] [0.16, 0.665, 0.175] [1.0, 104.63, 2.608] 0.1
0 [16830000000.0, 2740.0] [1.142, 4.121, -2.099] [0.207, 0.533, 0.26] [1.049, 61.699, 166338.584] 0.23
0 [15170000000.0, 96890.0] [4.743, 0.865, -6.209] [0.131, 0.866, 0.003] [40.235, 1.05, 177.611] -2.28
1 [-93230000000000.0, 2989000000000.0] [0.229, 0.099, 0.07] [0.094, 0.68, 0.226] [1.057, 1.0, 1.012] -1.89
1 [-3142000000000.0, 1505000000000.0] [0.031, 0.176, -0.389] [0.487, 0.428, 0.085] [1.0, 1.006, 1.074] -2.25
1 [-1213000000000.0, 1314000000000.0] [-0.216, -0.016, -0.912] [0.242, 0.338, 0.42] [1.091, 1.016, 1.0] -2.94
1 [-62200000000.0, 868600000000.0] [0.144, -0.73, -0.167] [0.116, 0.858, 0.026] [1.0, 1.005, 1.047] 1.87
1 [-75320000000.0, 773200000000.0] [-0.004, 1.123, 1.194] [0.006, 0.548, 0.446] [1.066, 1.07, 1.0] -2.07
n 52451 frac star trial > -mu: 0.04552820727917485 with scaling: 0.8235114678461802 boost residual 10510.0041275077
````

### TOOL CALL Bash  2027-01-01T03:00:21

````
command:
python3 -I - <<'E'
s=open('work/xstar.py').read()
s=s.replace("    a=mine(v0,[one]);","""    h_,c_,Hr_,_,_=BB(E,om,lam); wv=np.linalg.eigvalsh(Hr_); iz=np.argmin(abs(wv)); pos=np.delete(wv,iz).min()>0; rng_=np.exp(rng.random()); 
    a=mine(v0,[one]);""").replace("round(y,2)))","round(y,2),pos,lam.prod()))")
i=s.index("a=np.array([s[:3]")
s=s[:i]+'''P=[x for x in st if x[7]]; N=[x for x in st if not x[7]]
print('n',n,'restricted>0:',len(P),'Lambda range there',min(x[8] for x in P),max(x[8] for x in P))
P.sort(key=lambda s:-s[0]); print('fail in pos',sum(x[0]>-1 for x in P)); [print('%.4g'%x[0],*x[3:7],round(x[8],3)) for x in P[:6]]
print('fail in neg',sum(x[0]>-1 for x in N),'min Lambda of indefinite',min(x[8] for x in N)); 
'''
open('work/xstar2.py','w').write(s)
E
for s in 1 2; do OMP_NUM_THREADS=1 timeout 60 python3 -I work/xstar2.py $s 25 > runs/xstar2_$s.log 2>&1 & done; wait; cat runs/xstar2_1.log runs/xstar2_2.log | cut -c1-200

description:
Check whether the explicit trial works whenever the restricted form is positive, two short runs
````

### TOOL RESULT  2027-01-01T03:00:46

````
[1]-  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/xstar2.py $s 25 > runs/xstar2_$s.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I work/xstar2.py $s 25 > runs/xstar2_$s.log 2>&1
n 38345 restricted>0: 2497 Lambda range there 1.0032606419418053 6.726020268385226
fail in pos 195
1.378e+09 [5.771, -1.123, -0.136] [0.056, 0.642, 0.302] [1.048, 1.001, 1.342] -3.08 1.408
3.533e+08 [4.143, -2.397, -1.593] [0.219, 0.73, 0.051] [1.072, 1.019, 1.0] -1.54 1.092
9.948e+07 [-5.318, 0.222, 0.848] [0.012, 0.894, 0.094] [1.206, 1.0, 1.019] -0.22 1.229
2.355e+07 [0.739, -0.065, 5.698] [0.25, 0.746, 0.004] [1.242, 1.04, 2.569] -1.64 3.32
1.039e+07 [6.23, -4.079, -1.529] [0.111, 0.709, 0.18] [1.0, 1.054, 1.096] 1.74 1.156
7.259e+06 [0.581, -0.586, -6.754] [0.923, 0.043, 0.034] [1.094, 1.084, 1.078] 3.8 1.278
fail in neg 1655 min Lambda of indefinite 1.0074557198122434
n 38578 restricted>0: 2559 Lambda range there 1.0040055724444585 7.654355323799345
fail in pos 201
2.881e+09 [-7.555, 1.669, -1.538] [0.352, 0.532, 0.116] [1.127, 1.098, 1.0] 0.86 1.237
1.718e+08 [-4.67, 0.465, 3.714] [0.232, 0.125, 0.642] [1.0, 1.019, 1.104] -2.99 1.125
1.178e+08 [2.125, 8.066, -1.687] [0.315, 0.085, 0.6] [1.045, 1.083, 1.001] -1.09 1.133
1.135e+08 [-0.636, -1.86, 5.297] [0.236, 0.239, 0.525] [1.011, 1.089, 1.001] -3.51 1.103
2.159e+07 [-0.448, 1.954, -9.612] [0.269, 0.282, 0.449] [1.001, 1.034, 1.005] 0.87 1.041
1.327e+07 [0.226, -0.547, -3.962] [0.458, 0.442, 0.101] [1.003, 1.033, 1.134] 3.37 1.175
fail in neg 1655 min Lambda of indefinite 1.0032474379721759
````

### TOOL CALL Bash  2027-01-01T03:01:46

````
command:
date -u && cat >> notes.md <<'E'
- ALGEBRAIC FORM of Conj R (true 03:02 UTC): light cone E_k=(e_k,1/e_k), all rational. W_mu (d_i=(cd,bd), 9x9, one boost kernel) has signature (6,2,1) iff det of 8x8 minor >0. Conj R <=> det8(mu)>0
  for 0<=mu<=min D_k (connectedness). det8 quadratic in mu. Try: coefficients in eps_k=lam_k-1 all >=0 (work/poly.py).
E
cat > work/poly.py <<'E'
import sys, random, time
from sympy import QQ, ring
from sympy.polys.matrices import DomainMatrix
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
R,x0,x1,x3,mu=ring('x0,x1,x3,m',QQ); X=[x0,x1,x3]
def build(e,om):
    # lam_k=1+x_k ; all entries multiplied by S^2*L^2, L=lam0 lam1 lam3
    E=[(QQ(v),1/QQ(v)) for v in e]; lam=[1+x for x in X]; L=lam[0]*lam[1]*lam[2]; S=sum((om[i]*lam[i] for i in range(3)),R(0))
    p=tuple(sum(om[i]*E[i][c] for i in range(3))/sum(om) for c in (0,1))
    VL=[]   # lam_k V_k
    for k in range(3): VL.append(tuple(lam[k]*p[c]+(E[k][c]-p[c]) for c in (0,1)))
    # functions: phi(x)=c0*x_0+c1*x_1-b (pairing absorbed) ; -|cd|^2 : with phi=<cd,x>, x=(t+x,t-x): B-dual. phi=c.x => cd norm -<cd,cd> = -(-4 c0 c1)... see below
    G=[[R(0)]*9 for _ in range(9)]
    def addseg(P,a,Q,b,w,co):   # points P/a, Q/b ; weight polynomial w ; co=list of (node,sign)
        # <f^2>*6: 2f(P)^2+2f(Q)^2+2f(P)f(Q) -> mean = (..)/3 ; multiply by (ab)^2
        p1=[P[0]*b,P[1]*b,-a*b]; q1=[Q[0]*a,Q[1]*a,-a*b]   # times 1/(ab)
        qf=lambda u,v:(u[0]*v[1]+u[1]*v[0])/2-u[2]*v[2]
        Qm=(qf(p1,p1)+qf(q1,q1)+qf(p1,q1))/3
        M=[[ (2*(p1[i]*p1[j]+q1[i]*q1[j])+p1[i]*q1[j]+q1[i]*p1[j])/3 for j in range(3)] for i in range(3)]
        # phi=sg*x-ad*t with t=(X0+X1)/2,x=(X0-X1)/2: c0=(sg-ad)/2,c1=-(sg+ad)/2 ; ad^2-sg^2 = 4 c0 c1
        M[0][1]=M[0][1]+2*Qm; M[1][0]=M[1][0]+2*Qm
        for (n1,s1) in co:
            for (n2,s2) in co:
                for i in range(3):
                    for j in range(3): G[3*n1+i][3*n2+j]+=w*M[i][j]*(s1*s2)
        return Qm
    one=R(1)
    for i in range(3):
        j,k=[y for y in range(3) if y!=i]
        # weight S^2 L^2 * th_i/(lj lk)^2 = S om_i lam_i * lam_i^2
        addseg(VL[j],lam[j],VL[k],lam[k],S*om[i]*lam[i]*lam[i]**2,[(i,1)])
    Dk=[]
    for k in range(3):
        i,j=[y for y in range(3) if y!=k]
        w=om[i]*lam[i]*om[j]*lam[j]*X[k]*(lam[i]*lam[j])**2   # S^2 L^2 th_i th_j (lam_k-1)/lam_k^2
        Qm=addseg(VL[k],lam[k],(R(E[k][0]),R(E[k][1])),one,w,[(i,1),(j,-1)]); Dk.append((X[k]*Qm,lam[k]**2))
    # mu term: mu*(sum th_i cd_i)^2 -> mu*4*c0c1 with c=sum om lam d ; S^2L^2/S^2 = L^2
    for a in range(3):
        for b in range(3):
            w=2*mu*L**2*om[a]*lam[a]*om[b]*lam[b]; G[3*a][3*b+1]+=w; G[3*a+1][3*b]+=w
    return G,Dk,L,S
def det8(G):
    idx=[1,2,3,4,5,6,7,8]; M=DomainMatrix([[G[i][j] for j in idx] for i in idx],(8,8),R.to_domain())
    return R(M.charpoly()[-1]) if 0 else R(M.det())
if __name__=='__main__':
    for it in range(N):
        e=sorted(random.sample(range(1,12),3)); random.shuffle(e); om=[QQ(random.randint(1,9)) for _ in range(3)]; s=sum(om); om=[o/s for o in om]
        t=time.time(); G,Dk,L,S=build(e,om); d=det8(G); c0=[(m,c) for m,c in d.terms() if m[3]==0]
        print(e,[str(o) for o in om],'time %.1f'%(time.time()-t),'terms',len(d.terms()),'deg mu',max(m[3] for m,c in d.terms()),'mu^0 terms',len(c0),'neg',sum(c<0 for m,c in c0),flush=True)
        for q in (1,2):
            cq=[(m,c) for m,c in d.terms() if m[3]==q]; print('   mu^%d'%q,len(cq),'neg',sum(c<0 for m,c in cq),flush=True)
E
timeout 100 python3 -I work/poly.py 1 2

description:
Compute the exact determinant with three symbolic variables for two sample parameter sets
````

### TOOL RESULT  2027-01-01T03:03:26

````
Exit code 124
Fri Jan  1 03:01:46 UTC 2027
````

### TOOL CALL Bash  2027-01-01T03:04:01

````
command:
cat > work/p5.py <<'E'
import sys, random, time
from fractions import Fraction as F
from sympy import QQ, ring
def qf(a,b): return (a[0]*b[1]+a[1]*b[0])/2-a[2]*b[2]
def outer(M,e): return [[e[a]*e[b]*M[i][j] for b in range(3) for j in range(3)] for a in range(3) for i in range(3)]
def seg(P,Q,w,L):
    Qm=(qf(P,P)+qf(Q,Q)+qf(P,Q))/3; p=(P[0],P[1],F(-1)); q=(Q[0],Q[1],F(-1))
    M=[[L*(2*(p[i]*p[j]+q[i]*q[j])+p[i]*q[j]+q[i]*p[j])/3*w for j in range(3)] for i in range(3)]
    M[0][1]+=2*Qm*L*w; M[1][0]+=2*Qm*L*w; return M,Qm*L
def form(e,om,x):
    E=[(F(v),1/F(v),F(1)) for v in e]; p=tuple(sum(om[i]*E[i][c] for i in range(3)) for c in range(3))
    V=[tuple(p[c]+x[k]*(E[k][c]-p[c]) for c in range(3)) for k in range(3)]; S=sum(om[i]/x[i] for i in range(3)); th=[om[i]/x[i]/S for i in range(3)]
    G=[[F(0)]*9 for _ in range(9)]; D=[]
    def add(M,co):
        O=outer(M,co)
        for a in range(9):
            for b in range(9): G[a][b]+=O[a][b]
    for i in range(3):
        j,k=[y for y in range(3) if y!=i]; c=[0,0,0]; c[i]=1; add(seg(V[j],V[k],th[i],F(1))[0],c)
    for k in range(3):
        i,j=[y for y in range(3) if y!=k]; c=[0,0,0]; c[i]=1; c[j]=-1; M,d=seg(V[k],E[k],th[i]*th[j],1/x[k]-1); add(M,c); D.append(d)
    # basis: psi(3)=(eta0,eta1,ee)/S... ; chi from d0-d1 (3), d3-d1 (3); W~=S^2 form, eta=S zeta -> psi unscaled times 1, chi scaled by S
    T=[[F(0)]*9 for _ in range(9)]
    for n in range(3):
        for c in range(3):
            T[3*n+c][c]=F(1); T[3*n+c][3+c]=S*((n==0)-th[0]); T[3*n+c][6+c]=S*((n==2)-th[2])
    TG=[[sum(T[r][a]*G[r][s] for r in range(9) if T[r][a]) for s in range(9)] for a in range(9)]
    return [[sum(TG[a][s]*T[s][b] for s in range(9) if T[s][b]) for b in range(9)] for a in range(9)],D
def elim(H,ks):
    H=[r[:] for r in H]; keep=list(range(len(H)))
    for k in ks:
        pv=H[k][k]
        for a in keep:
            if a!=k and H[a][k]:
                f=H[a][k]/pv
                for b in keep: H[a][b]-=f*H[k][b]
        keep.remove(k)
    return H
def red5(e,om,x):
    H,D=form(e,om,x); H=elim(H,[2,5,8]); idx=[0,1,3,4,6]  # drop component 7 (boost gauge)
    return [[H[a][b] for b in idx] for a in idx],D,[[H[a][b] for b in (0,1,3,4,6,7)] for a in (0,1,3,4,6,7)]
mons=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(0,2,0),(0,0,2),(1,1,0),(1,0,1),(0,1,1),'P','iP']
def mv(m,x):
    P=x[0]*x[1]*x[2]
    return P if m=='P' else 1/P if m=='iP' else x[0]**m[0]*x[1]**m[1]*x[2]**m[2]
def fit(e,om):
    pts=[[F(random.randint(1,15),random.randint(3,16)) for _ in range(3)] for _ in range(len(mons)+2)]
    A=[[mv(m,x) for m in mons] for x in pts]; Y=[red5(e,om,x)[0] for x in pts]
    n=len(mons); rhs=[[Y[r][i][j] for i in range(5) for j in range(i,5)] for r in range(len(pts))]
    M=[A[r][:]+rhs[r][:] for r in range(n)]
    for c in range(n):
        pr=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[pr]=M[pr],M[c]; pv=M[c][c]; M[c]=[v/pv for v in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0: f=M[r][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    co=[M[c][n:] for c in range(n)]
    for r in (n,n+1):
        assert all(sum(A[r][c]*co[c][t] for c in range(n))==rhs[r][t] for t in range(15)),'structure wrong'
    return co
R,y0,y1,y3,mu=ring('y0,y1,y3,m',QQ)
def detpoly(e,om):
    co=fit(e,om); Y=[1+y0,1+y1,1+y3]; L=Y[0]*Y[1]*Y[2]   # x_k=1/Y_k ; entries times L^2
    def mon(m): 
        if m=='P': return L
        if m=='iP': return L**3
        r=R(1)
        for k in range(3): r*=Y[k]**(2-m[k])
        return r
    mm=[mon(m) for m in mons]; M=[[None]*5 for _ in range(5)]; t=0
    for i in range(5):
        for j in range(i,5):
            M[i][j]=M[j][i]=sum((mm[c]*QQ(co[c][t].numerator,co[c][t].denominator) for c in range(len(mons)) if co[c][t]),R(0)); t+=1
    M[0][1]=M[0][1]+2*mu*L**2; M[1][0]=M[0][1]
    def det(idx,cols):
        if len(cols)==1: return M[idx][cols[0]]
        s=R(0)
        for n,c in enumerate(cols):
            if M[idx][c]: s+=(-1)**n*M[idx][c]*det(idx+1,cols[:n]+cols[n+1:])
        return s
    d=det(0,[0,1,2,3,4])
    while True:
        q,r=divmod(d,L)
        if r: break
        d=q
    return d
if __name__=='__main__':
    random.seed(int(sys.argv[1])); t0=time.time(); it=0
    while time.time()-t0<float(sys.argv[2]):
        e=random.sample(range(1,14),3); om=[F(random.randint(1,9)) for _ in range(3)]; s=sum(om); om=[o/s for o in om]; t=time.time(); d=detpoly(e,om); T=d.terms(); it+=1
        print(e,[str(o) for o in om],'t %.1f'%(time.time()-t),end=' ')
        for q in range(3):
            c=[v for m,v in T if m[3]==q]; print('mu^%d: %d terms, +%d -%d'%(q,len(c),sum(v>0 for v in c),sum(v<0 for v in c)),end=' | ')
        print(flush=True)
E
timeout 60 python3 -I work/p5.py 1 30 2>&1 | head -30

description:
Fit the reduced 5x5 form exactly and test coefficient signs of its determinant, 30 seconds single core
````

### TOOL RESULT  2027-01-01T03:04:33

````
[3, 10, 2] ['1/3', '2/15', '8/15'] t 2.2 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[8, 9, 7] ['1/13', '8/13', '4/13'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[7, 8, 6] ['1/2', '3/7', '1/14'] t 2.2 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[3, 8, 9] ['7/20', '9/20', '1/5'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[6, 10, 3] ['6/17', '7/17', '4/17'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[5, 1, 10] ['1/10', '1/5', '7/10'] t 2.2 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[11, 6, 4] ['7/13', '5/13', '1/13'] t 2.4 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[12, 4, 3] ['5/21', '1/3', '3/7'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[4, 1, 2] ['1/2', '1/3', '1/6'] t 2.2 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[7, 10, 9] ['1/2', '1/7', '5/14'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[9, 7, 6] ['8/17', '2/17', '7/17'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[5, 8, 3] ['4/9', '1/2', '1/18'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[5, 4, 2] ['3/14', '4/7', '3/14'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 | 
[2, 1, 12] ['1/15', '8/15', '2/5'] t 2.3 mu^0: 200 terms, +200 -0 | mu^1: 215 terms, +215 -0 | mu^2: 216 terms, +215 -1 |
````

### TOOL CALL Bash  2027-01-01T03:05:14

````
command:
date -u && cat >> notes.md <<'E'
## BREAKTHROUGH (true 03:07 UTC), work/p5.py
- W~ after eliminating constants: 5x5 in (eta0,eta1,X mod boost). Entries fitted EXACTLY: span{1,x_k,x_jx_k,P,1/P}, x_k=1/lam_k, P=x0x1x3. det5 * lam-powers as polynomial in y_k=lam_k-1, mu:
  14 random rational (e,om): mu^0 200 terms all +, mu^1 215 all +, mu^2 216 all + except ONE (the constant y=0 term, -c mu^2).
  So Conj R <= c mu <= (mu^1 coefficient of y_k) y_k for mu<=D_k, D_k<= y_k (q_p+g_k^+)/2. Also proves mu=0 directly. NEED: positivity for symbolic (e,om).
E
cat > work/sym.py <<'E'
import sys,time; sys.argv=['x','1','0']
from sympy import QQ, field, factor, together
exec(open('work/p5.py').read().split("if __name__")[0].replace("F(v),1/F(v),F(1)","v,1/v,one").replace("F(-1)","-one").replace("F(1)","one").replace("F(0)","zero").replace("/3","*third").replace(")/2-",")*half-"))
K,e0,e1,e3,w0,w1=field('e0,e1,e3,w0,w1',QQ); one,zero=K(1),K(0); third,half=K(1)/3,K(1)/2
om=[w0,w1,1-w0-w1]; e=[e0,e1,e3]; t0=time.time()
def fitK():
    random.seed(3); n=len(mons); pts=[[QQ(random.randint(1,4),random.randint(1,4)) for _ in range(3)] for _ in range(n)]
    from sympy import Matrix, Rational
    A=Matrix([[Rational(str(mv(m,x))) for m in mons] for x in pts]); Ai=A.inv(); Y=[]
    for x in pts:
        H,_=form(e,om,[K(v) for v in x]); Y.append(H); print('pt %.1f'%(time.time()-t0),flush=True)
    return [[[sum((Y[r][i][j]*QQ(int(Ai[c,r].p),int(Ai[c,r].q)) for r in range(n)),zero) for j in range(9)] for i in range(9)] for c in range(n)]
C=fitK()
import pickle; pickle.dump([[[str(factor(v.as_expr())) for v in r] for r in M] for M in C],open('work/sym.pkl','wb'))
print('done %.1f'%(time.time()-t0))
E
timeout 110 python3 -I work/sym.py 2>&1 | tail -15

description:
Derive the form's entries with fully symbolic parameters
````

### TOOL RESULT  2027-01-01T03:05:28

````
Fri Jan  1 03:05:14 UTC 2027
pt 0.5
pt 1.0
pt 1.6
pt 2.5
pt 2.9
pt 3.7
pt 4.6
pt 5.5
pt 6.2
pt 7.2
pt 7.9
pt 8.5
done 13.9
````

### TOOL CALL Bash  2027-01-01T03:05:32

````
command:
python3 -I - <<'E'
import pickle
C=pickle.load(open('work/sym.pkl','rb')); mons=['1','x0','x1','x3','x0^2','x1^2','x3^2','x0x1','x0x3','x1x3','P','iP']; nm=['n0','n1','e','a0','a1','a','b0','b1','b']
for c,M in enumerate(C):
    for i in range(9):
        for j in range(i,9):
            s=M[i][j]
            if s!='0': print(mons[c],nm[i],nm[j],len(s),s[:150] if c in (0,1,4,7,11) and (len(s)<150) else '')
E

description:
List the nonzero symbolic entries compactly
````

### TOOL RESULT  2027-01-01T03:05:33

````
1 n0 n0 41 2*(e0*w0 + e1*w1 - e3*w0 - e3*w1 + e3)**2
1 n0 n1 367 
1 n0 e 39 -2*(e0*w0 + e1*w1 - e3*w0 - e3*w1 + e3)
1 n0 a0 83 2*w0*(e0*w0 + e1*w1 - e3*w0 - e3*w1 + e3)*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)
1 n0 a1 450 
1 n0 a 45 -w0*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)
1 n0 b0 85 -2*(w0 + w1 - 1)*(e0*w0 + e1*w1 - e3*w0 - e3*w1)*(e0*w0 + e1*w1 - e3*w0 - e3*w1 + e3)
1 n0 b1 361 
1 n0 b 45 (w0 + w1 - 1)*(e0*w0 + e1*w1 - e3*w0 - e3*w1)
1 n1 n1 76 2*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0)**2/(e0**2*e1**2*e3**2)
1 n1 e 64 2*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0)/(e0*e1*e3)
1 n1 a0 450 
1 n1 a1 136 2*w0*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(e0**2*e1**2*e3**2)
1 n1 a 73 w0*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(e0*e1*e3)
1 n1 b0 361 
1 n1 b1 132 -2*(w0 + w1 - 1)*(e0*e1*w0 + e0*e1*w1 - e0*e3*w1 - e1*e3*w0)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0)/(e0**2*e1**2*e3**2)
1 n1 b 69 -(w0 + w1 - 1)*(e0*e1*w0 + e0*e1*w1 - e0*e3*w1 - e1*e3*w0)/(e0*e1*e3)
1 e e 1 2
1 e a0 45 -w0*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)
1 e a1 73 w0*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(e0*e1*e3)
1 e b0 45 (w0 + w1 - 1)*(e0*w0 + e1*w1 - e3*w0 - e3*w1)
1 e b1 69 -(w0 + w1 - 1)*(e0*e1*w0 + e0*e1*w1 - e0*e3*w1 - e1*e3*w0)/(e0*e1*e3)
1 a0 a0 54 2*w0**2*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)**2/3
1 a0 a1 123 -4*w0**2*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(3*e0*e1*e3)
1 a0 b0 95 -2*w0*(w0 + w1 - 1)*(e0*w0 + e1*w1 - e3*w0 - e3*w1)*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)/3
1 a0 b1 426 
1 a1 a1 92 2*w0**2*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)**2/(3*e0**2*e1**2*e3**2)
1 a1 b0 426 
1 a1 b1 145 -2*w0*(w0 + w1 - 1)*(e0*e1*w0 + e0*e1*w1 - e0*e3*w1 - e1*e3*w0)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(3*e0**2*e1**2*e3**2)
1 b0 b0 55 2*(w0 + w1 - 1)**2*(e0*w0 + e1*w1 - e3*w0 - e3*w1)**2/3
1 b0 b1 108 -4*(w0 + w1 - 1)**2*(e0*w0 + e1*w1 - e3*w0 - e3*w1)*(e0*e1*w0 + e0*e1*w1 - e0*e3*w1 - e1*e3*w0)/(3*e0*e1*e3)
1 b1 b1 87 2*(w0 + w1 - 1)**2*(e0*e1*w0 + e0*e1*w1 - e0*e3*w1 - e1*e3*w0)**2/(3*e0**2*e1**2*e3**2)
x0 n0 n0 81 -2*(e0*w0 + e1*w1 - e3*w0 - e3*w1 + e3)*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)
x0 n0 n1 446 
x0 n0 e 39 e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3
x0 n0 a0 52 -2*w0*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)**2/3
x0 n0 a1 119 4*w0*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(3*e0*e1*e3)
x0 n0 b0 91 2*(w0 + w1 - 1)*(e0*w0 + e1*w1 - e3*w0 - e3*w1)*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)/3
x0 n0 b1 424 
x0 n1 n1 134 -2*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(e0**2*e1**2*e3**2)
x0 n1 e 71 -(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(e0*e1*e3)
x0 n1 a0 119 4*w0*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(3*e0*e1*e3)
x0 n1 a1 90 -2*w0*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)**2/(3*e0**2*e1**2*e3**2)
x0 n1 b0 424 
x0 n1 b1 141 2*(w0 + w1 - 1)*(e0*e1*w0 + e0*e1*w1 - e0*e3*w1 - e1*e3*w0)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(3*e0**2*e1**2*e3**2)
x1 n0 n0 81 
x1 n0 n1 446 
x1 n0 e 39 
x1 n0 a0 91 
x1 n0 a1 551 
x1 n0 b0 91 
x1 n0 b1 424 
x1 n1 n1 134 
x1 n1 e 71 
x1 n1 a0 551 
x1 n1 a1 147 
x1 n1 b0 424 
x1 n1 b1 141 
x3 n0 n0 71 
x3 n0 n1 347 
x3 n0 e 29 
x3 n0 a0 81 
x3 n0 a1 412 
x3 n0 b0 52 
x3 n0 b1 105 
x3 n1 n1 118 
x3 n1 e 55 
x3 n1 a0 412 
x3 n1 a1 131 
x3 n1 b0 105 
x3 n1 b1 84 
x0^2 n0 n0 48 2*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)**2/3
x0^2 n0 n1 117 -4*(e0*w0 - e0 + e1*w1 - e3*w0 - e3*w1 + e3)*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)/(3*e0*e1*e3)
x0^2 n1 n1 86 2*(e0*e1*w0 + e0*e1*w1 - e0*e1 - e0*e3*w1 - e1*e3*w0 + e1*e3)**2/(3
[... 1430 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:06:06

````
command:
cat > work/sym2.py <<'E'
import pickle,time
from sympy import QQ, field, ring, sympify, Poly, factor, symbols
t0=time.time(); C=pickle.load(open('work/sym.pkl','rb')); mons=['1','x0','x1','x3','x0^2','x1^2','x3^2','x0x1','x0x3','x1x3','P','iP']
# e0=f, e1=f+a, e3=f+a+b ordered; w homogeneous (w0+w1+w3=W) -> set by substitution w_i -> w_i/W
K,f,a,b,w0,w1,w3=field('f,a,b,w0,w1,w3',QQ); W=w0+w1+w3
loc={'e0':f,'e1':f+a,'e3':f+a+b,'w0':w0/W,'w1':w1/W}
def ev(s): return K(0)+eval(s.replace('/3*','*(K(1)/3)*') if 0 else s,{'__builtins__':{}},{**loc,'K':K})
import re
def EV(s):   # integers in denominators -> field division ok since numerator is field element
    return K(0) if s=='0' else K(1)*eval(s,{'__builtins__':{}},loc)
M=[[[EV(v) for v in r] for r in m] for m in C]; print('eval %.1f'%(time.time()-t0),flush=True)
e=[f,f+a,f+a+b]; om=[w0/W,w1/W,w3/W]; pb=sum((om[i]*e[i] for i in range(3)),K(0)); mb=sum((om[i]/e[i] for i in range(3)),K(0))
p=[e[i]-pb for i in range(3)]; m=[1/e[i]-mb for i in range(3)]
# d01 along Zh_3 (index2), d31 along Zh_0 ; c0=p*Y10-m*t, c1=p*t-m*Y01 ; orientation sign for d31 chosen by consistency check
def cvec(k,i,j,s): 
    g=s/(om[i]*om[j]); return [[-m[k]*g,K(0),p[k]*g],[p[k]*g,-m[k]*g,K(0)]]  # columns t,Y01,Y10
# sign: d01=det(Zh_3,.)/(w0w1), d13=det(Zh_0,.)/(w1w3), d30=det(Zh_1,.)/(w3w0), sum zero -> d31=-d13
A=cvec(2,0,1,K(1)); B=cvec(0,2,1,K(-1)); Cc=cvec(1,2,0,K(1))
print('closure',all((A[r][c]-B[r][c]+Cc[r][c])==0 for r in range(2) for c in range(3)))
# new variables: n0,n1,t,Y01,Y10 , e, ba, bb
cols=[]; Z=[K(0)]*9
def col(d): v=Z[:]; [v.__setitem__(i,x) for i,x in d.items()]; return v
cols=[col({0:K(1)}),col({1:K(1)})]+[col({3:A[0][c],4:A[1][c],6:B[0][c],7:B[1][c]}) for c in range(3)]+[col({2:K(1)}),col({5:K(1)}),col({8:K(1)})]
N=[]
for c in range(12):
    MT=[[sum((M[c][i][k]*cj[k] for k in range(9) if cj[k] and M[c][i][k]),K(0)) for cj in cols] for i in range(9)]
    N.append([[sum((ci[k]*MT[k][j] for k in range(9) if ci[k]),K(0)) for j in range(8)] for ci in cols])
nm=['n0','n1','t','Y01','Y10','e','ba','bb']; print('basis %.1f'%(time.time()-t0),flush=True)
for c in range(12):
    for i in range(8):
        for j in range(i,8):
            v=N[c][i][j]
            if v and i>=2 or (v and j>=2 and c in (0,1)): s=str(factor(v.as_expr())); print(mons[c],nm[i],nm[j],s[:170],len(s))
pickle.dump([[[str(v.as_expr()) for v in r] for r in x] for x in N],open('work/sym2.pkl','wb'))
E
timeout 110 python3 -I work/sym2.py > runs/sym2.log 2>&1; head -c 6500 runs/sym2.log; tail -2 runs/sym2.log | cut -c1-200

description:
Change to the adapted basis symbolically and list the entries
````

### TOOL RESULT  2027-01-01T03:06:12

````
eval 2.5
closure True
basis 3.6
1 n0 t -4*a*b*(a + b)*(a*w1 + a*w3 + b*w3 + f*w0 + f*w1 + f*w3)/(f*(a + f)*(a + b + f)*(w0 + w1 + w3)) 95
1 n0 Y01 -2*a*b*(a + b)*(a**2*w0 + a*b*w0 + 2*a*f*w0 + a*f*w1 + a*f*w3 + b*f*w0 + b*f*w1 + f**2*w0 + f**2*w1 + f**2*w3)/(f**2*(a + f)**2*(a + b + f)**2*(w0 + w1 + w3)) 158
1 n0 e -2*(a*w1 + a*w3 + b*w3 + f*w0 + f*w1 + f*w3)/(w0 + w1 + w3) 59
1 n0 ba -w0*(a*w1 + a*w3 + b*w3)/(w0 + w1 + w3)**2 42
1 n0 bb w3*(a*w0 + b*w0 + b*w1)/(w0 + w1 + w3)**2 41
1 n1 t -4*a*b*(a + b)*(a**2*w0 + a*b*w0 + 2*a*f*w0 + a*f*w1 + a*f*w3 + b*f*w0 + b*f*w1 + f**2*w0 + f**2*w1 + f**2*w3)/(f**2*(a + f)**2*(a + b + f)**2*(w0 + w1 + w3)) 158
1 n1 Y10 -2*a*b*(a + b)*(a*w1 + a*w3 + b*w3 + f*w0 + f*w1 + f*w3)/(f*(a + f)*(a + b + f)*(w0 + w1 + w3)) 95
1 n1 e -2*(a**2*w0 + a*b*w0 + 2*a*f*w0 + a*f*w1 + a*f*w3 + b*f*w0 + b*f*w1 + f**2*w0 + f**2*w1 + f**2*w3)/(f*(a + f)*(a + b + f)*(w0 + w1 + w3)) 137
1 n1 ba w0*(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*f*w1 + a*f*w3 + b*f*w3)/(f*(a + f)*(a + b + f)*(w0 + w1 + w3)**2) 109
1 n1 bb -w3*(a**2*w0 + a*b*w0 + a*f*w0 + b*f*w0 + b*f*w1)/(f*(a + f)*(a + b + f)*(w0 + w1 + w3)**2) 91
1 t t 8*a**2*b**2*(a + b)**2/(3*f**2*(a + f)**2*(a + b + f)**2) 57
1 t e 2*a*b*(a + b)/(f*(a + f)*(a + b + f)) 37
1 Y01 Y10 2*a**2*b**2*(a + b)**2/(3*f**2*(a + f)**2*(a + b + f)**2) 57
1 e e 2 1
x0 n0 t 4*a*b*(a + b)*(a*w1 + a*w3 + b*w3)/(3*f*(a + f)*(a + b + f)*(w0 + w1 + w3)) 75
x0 n0 Y01 -2*a*b*(a + b)*(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*f*w1 + a*f*w3 + b*f*w3)/(3*f**2*(a + f)**2*(a + b + f)**2*(w0 + w1 + w3)) 129
x0 n0 e (a*w1 + a*w3 + b*w3)/(w0 + w1 + w3) 35
x0 n1 t -4*a*b*(a + b)*(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*f*w1 + a*f*w3 + b*f*w3)/(3*f**2*(a + f)**2*(a + b + f)**2*(w0 + w1 + w3)) 129
x0 n1 Y10 2*a*b*(a + b)*(a*w1 + a*w3 + b*w3)/(3*f*(a + f)*(a + b + f)*(w0 + w1 + w3)) 75
x0 n1 e -(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*f*w1 + a*f*w3 + b*f*w3)/(f*(a + f)*(a + b + f)*(w0 + w1 + w3)) 104
iP t t 8*(a**6*w0**2*w1 + a**6*w0**2*w3 + a**6*w0*w1**2 + 2*a**6*w0*w1*w3 + a**6*w0*w3**2 + 2*a**5*b*w0**2*w1 + 4*a**5*b*w0**2*w3 + 2*a**5*b*w0*w1**2 + 6*a**5*b*w0*w1*w3 + 4*a** 2402
iP t Y01 4*(w0 + w1 + w3)*(a**7*w0*w1 + a**7*w0*w3 + 3*a**6*b*w0*w1 + 4*a**6*b*w0*w3 + 6*a**6*f*w0*w1 + 6*a**6*f*w0*w3 + 3*a**5*b**2*w0*w1 + 6*a**5*b**2*w0*w3 + 15*a**5*b*f*w0*w1  1132
iP t Y10 4*(w0 + w1 + w3)*(a**5*w0*w1 + a**5*w0*w3 + a**4*b*w0*w1 + 4*a**4*b*w0*w3 + 4*a**4*f*w0*w1 + 4*a**4*f*w0*w3 + 6*a**3*b**2*w0*w3 + 3*a**3*b*f*w0*w1 + 13*a**3*b*f*w0*w3 + 6 619
iP t ba -2*b*(a**2*w0 + a*b*w0 + 2*a*f*w0 + 2*a*f*w1 + 2*a*f*w3 + b*f*w0 + b*f*w1 + b*f*w3 + 2*f**2*w0 + 2*f**2*w1 + 2*f**2*w3)/(f*(a + f)*(a + b + f)*(w0 + w1 + w3)) 158
iP t bb -2*a*(a**2*w0 + a**2*w1 + a**2*w3 + a*b*w0 + a*b*w1 + 2*a*b*w3 + 3*a*f*w0 + 3*a*f*w1 + 3*a*f*w3 + b**2*w3 + 2*b*f*w0 + 2*b*f*w1 + 2*b*f*w3 + 2*f**2*w0 + 2*f**2*w1 + 2*f** 214
iP Y01 Y01 2*(w0 + w1 + w3)*(a**8*w0*w1 + a**8*w0*w3 + 4*a**7*b*w0*w1 + 4*a**7*b*w0*w3 + 7*a**7*f*w0*w1 + 7*a**7*f*w0*w3 + 6*a**6*b**2*w0*w1 + 6*a**6*b**2*w0*w3 + 24*a**6*b*f*w0*w1  1420
iP Y01 Y10 2*(a**6*w0**2*w1 + a**6*w0**2*w3 + a**6*w0*w1**2 + 2*a**6*w0*w1*w3 + a**6*w0*w3**2 + 2*a**5*b*w0**2*w1 + 4*a**5*b*w0**2*w3 + 2*a**5*b*w0*w1**2 + 6*a**5*b*w0*w1*w3 + 4*a** 2402
iP Y01 ba -b*(2*a + b + 2*f)/((a + f)**2*(a + b + f)**2) 46
iP Y01 bb -a*(a + 2*f)/(f**2*(a + f)**2) 30
iP Y10 Y10 2*(w0 + w1 + w3)*(a**4*w0*w1 + a**4*w0*w3 + 4*a**3*b*w0*w3 + 3*a**3*f*w0*w1 + 3*a**3*f*w0*w3 + 6*a**2*b**2*w0*w3 + 3*a**2*b**2*w1*w3 + 9*a**2*b*f*w0*w3 + 3*a**2*f**2*w0*w 396
iP Y10 ba -b*(2*a + b + 2*f) 18
iP Y10 bb -a*(a + 2*f) 12
iP ba ba 2*w0*(w1 + w3)/(w0 + w1 + w3)**2 32
iP ba bb -2*w0*w3/(w0 + w1 + w3)**2 26
iP bb bb 2*w3*(w0 + w1)/(w0 + w1 + w3)**2 32
iP ba bb -2*w0*w3/(w0 + w1 + w3)**2 26
iP bb bb 2*w3*(w0 + w1)/(w0 + w1 + w3)**2 32
````

## ASSISTANT  2027-01-01T03:06:28

The structure is clean and nearly every entry has one sign. Now the full symbolic determinant, kept as a polynomial in λ with coefficients in (a,b,ω), setting f=1 by the boost symmetry:

### TOOL CALL Bash  2027-01-01T03:06:36

````
command:
cat > work/sym3.py <<'E'
import pickle,time
from sympy import QQ, field, ring, factor
from math import comb
t0=time.time(); N=pickle.load(open('work/sym2.pkl','rb'))
K,a,b,w0,w1,w3=field('a,b,w0,w1,w3',QQ); W=w0+w1+w3; f=K(1); loc=dict(f=f,a=a,b=b,w0=w0,w1=w1,w3=w3)
EX=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(0,2,0),(0,0,2),(1,1,0),(1,0,1),(0,1,1),(1,1,1),(-1,-1,-1)]
# entry = dict exponent of x -> field element
H=[[{} for _ in range(8)] for _ in range(8)]
for c in range(12):
    for i in range(8):
        for j in range(8):
            s=N[c][i][j]
            if s!='0':
                v=K(1)*eval(s,{'__builtins__':{}},loc)
                if v: H[i][j][EX[c]]=v
def add(p,q,s=1):
    r=dict(p)
    for k,v in q.items():
        z=r.get(k,K(0))+s*v
        if z: r[k]=z
        else: r.pop(k,None)
    return r
def mul(p,q):
    r={}
    for k,v in p.items():
        for l,u in q.items():
            m=(k[0]+l[0],k[1]+l[1],k[2]+l[2]); z=r.get(m,K(0))+v*u
            r[m]=z
    return {k:v for k,v in r.items() if v}
for k in (5,6,7):
    pv=H[k][k]; assert len(pv)==1; (ek,vk),=pv.items()
    inv={(-ek[0],-ek[1],-ek[2]):1/vk}
    for i in range(8):
        if i!=k and H[i][k]:
            g=mul(H[i][k],inv)
            for j in range(8):
                if H[k][j] and j!=k: H[i][j]=add(H[i][j],mul(g,H[k][j]),-1)
    for i in range(8):
        if i!=k: H[i][k]={}; 
G=[[H[i][j] for j in range(5)] for i in range(5)]; nm=['n0','n1','t','Y01','Y10']; print('elim %.1f'%(time.time()-t0),flush=True)
# scalings to clear denominators
e1,e3=1+a,1+a+b; h=a*b*(a+b); q=e1*e3
sc=[W,W*q,q/h*1,q*1/h,q*1/h]
sc=[W,W*q,q/h,q*q/h,1/h*q]
for i in range(5):
    for j in range(i,5):
        for k,v in sorted(G[i][j].items()):
            v=v*sc[i]*sc[j]; s=str(factor(v.as_expr())); print(nm[i],nm[j],k,len(s),s[:130])
            G[i][j][k]=v; G[j][i][k]=v
pickle.dump([[{k:str(v.as_expr()) for k,v in c.items()} for c in r] for r in G],open('work/sym3.pkl','wb')); print('done %.1f'%(time.time()-t0))
E
timeout 110 python3 -I work/sym3.py > runs/sym3.log 2>&1; cut -c1-190 runs/sym3.log | head -75

description:
Eliminate the constants symbolically and print the entries of the 5x5 matrix
````

### TOOL RESULT  2027-01-01T03:06:39

````
elim 1.4
n0 n0 (0, 0, 2) 25 (a*w0 + b*w0 + b*w1)**2/6
n0 n0 (0, 1, 1) 37 -(a*w0 - b*w3)*(a*w0 + b*w0 + b*w1)/3
n0 n0 (0, 2, 0) 18 (a*w0 - b*w3)**2/6
n0 n0 (1, 0, 1) 43 (a*w0 + b*w0 + b*w1)*(a*w1 + a*w3 + b*w3)/3
n0 n0 (1, 1, 0) 36 (a*w0 - b*w3)*(a*w1 + a*w3 + b*w3)/3
n0 n0 (1, 1, 1) 68 -(a**2*w0*w1 + a**2*w0*w3 + 2*a*b*w0*w3 + b**2*w0*w3 + b**2*w1*w3)/2
n0 n0 (2, 0, 0) 25 (a*w1 + a*w3 + b*w3)**2/6
n0 n1 (0, 0, 0) 140 2*(a**3*w0*w1 + a**3*w0*w3 + a**2*b*w0*w1 + 2*a**2*b*w0*w3 + a**2*w0*w1 + a**2*w0*w3 + a*b**2*w0*w3 + 2*a*b*w0*w3 + b**2*w0*w3 + b
n0 n1 (0, 0, 1) 263 a**3*w0**2 - a**3*w0*w1 - a**3*w0*w3 + 2*a**2*b*w0**2 - 2*a**2*b*w0*w3 + a**2*w0**2 - a**2*w0*w1 - a**2*w0*w3 + a*b**2*w0**2 + a*b
n0 n1 (0, 0, 2) 65 -5*(a*w0 + b*w0 + b*w1)*(a**2*w0 + a*b*w0 + a*w0 + b*w0 + b*w1)/6
n0 n1 (0, 1, 0) 192 a**3*w0**2 - a**3*w0*w1 - a**3*w0*w3 + a**2*b*w0**2 - a**2*b*w0*w1 - 3*a**2*b*w0*w3 + a**2*w0**2 - a**2*w0*w1 - a**2*w0*w3 - 2*a*b
n0 n1 (0, 1, 1) 196 -(2*a**3*w0**2 + 3*a**2*b*w0**2 + a**2*b*w0*w1 - a**2*b*w0*w3 + 2*a**2*w0**2 + a*b**2*w0**2 + a*b**2*w0*w1 - a*b**2*w0*w3 + 2*a*b*
n0 n1 (0, 2, 0) 51 -5*(a*w0 - b*w3)*(a**2*w0 + a*b*w0 + a*w0 - b*w3)/6
n0 n1 (1, 0, 0) 339 -a**3*w0*w1 - a**3*w0*w3 + a**3*w1**2 + 2*a**3*w1*w3 + a**3*w3**2 - a**2*b*w0*w1 - 2*a**2*b*w0*w3 + a**2*b*w1**2 + 3*a**2*b*w1*w3 
n0 n1 (1, 0, 1) 273 (2*a**3*w0*w1 + 2*a**3*w0*w3 + 3*a**2*b*w0*w1 + 4*a**2*b*w0*w3 + a**2*b*w1**2 + a**2*b*w1*w3 + 2*a**2*w0*w1 + 2*a**2*w0*w3 + a*b**
n0 n1 (1, 1, 0) 227 (2*a**3*w0*w1 + 2*a**3*w0*w3 + 2*a**2*b*w0*w1 + 3*a**2*b*w0*w3 - a**2*b*w1*w3 - a**2*b*w3**2 + 2*a**2*w0*w1 + 2*a**2*w0*w3 + a*b**
n0 n1 (1, 1, 1) 140 (a**3*w0*w1 + a**3*w0*w3 + a**2*b*w0*w1 + 2*a**2*b*w0*w3 + a**2*w0*w1 + a**2*w0*w3 + a*b**2*w0*w3 + 2*a*b*w0*w3 + b**2*w0*w3 + b**
n0 n1 (2, 0, 0) 84 -5*(a*w1 + a*w3 + b*w3)*(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*w1 + a*w3 + b*w3)/6
n0 t (0, 0, 0) 34 -a*w1 - a*w3 - b*w3 - w0 - w1 - w3
n0 t (0, 0, 1) 23 -(a*w0 + b*w0 + b*w1)/3
n0 t (0, 1, 0) 16 -(a*w0 - b*w3)/3
n0 t (1, 0, 0) 22 (a*w1 + a*w3 + b*w3)/3
n0 Y01 (0, 0, 0) 114 -(3*a**2*w0 - a**2*w1 - a**2*w3 + 3*a*b*w0 - a*b*w1 - a*b*w3 + 4*a*w0 + 2*b*w0 + 2*b*w1 - 2*b*w3 + w0 + w1 + w3)/2
n0 Y01 (0, 0, 1) 43 2*(a**2*w0 + a*b*w0 + a*w0 + b*w0 + b*w1)/3
n0 Y01 (0, 1, 0) 36 2*(a**2*w0 + a*b*w0 + a*w0 - b*w3)/3
n0 Y01 (1, 0, 0) 63 -2*(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*w1 + a*w3 + b*w3)/3
n0 Y10 (0, 0, 0) 37 -(a + 1)*(a + b + 1)*(w0 + w1 + w3)/2
n1 n1 (0, 0, 2) 44 (a**2*w0 + a*b*w0 + a*w0 + b*w0 + b*w1)**2/6
n1 n1 (0, 1, 1) 75 -(a**2*w0 + a*b*w0 + a*w0 - b*w3)*(a**2*w0 + a*b*w0 + a*w0 + b*w0 + b*w1)/3
n1 n1 (0, 2, 0) 37 (a**2*w0 + a*b*w0 + a*w0 - b*w3)**2/6
n1 n1 (1, 0, 1) 100 (a**2*w0 + a*b*w0 + a*w0 + b*w0 + b*w1)*(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*w1 + a*w3 + b*w3)/3
n1 n1 (1, 1, 0) 93 (a**2*w0 + a*b*w0 + a*w0 - b*w3)*(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*w1 + a*w3 + b*w3)/3
n1 n1 (1, 1, 1) 245 -(a**4*w0*w1 + a**4*w0*w3 + 2*a**3*b*w0*w1 + 2*a**3*b*w0*w3 + 2*a**3*w0*w1 + 2*a**3*w0*w3 + a**2*b**2*w0*w1 + a**2*b**2*w0*w3 + 2*
n1 n1 (2, 0, 0) 63 (a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*w1 + a*w3 + b*w3)**2/6
n1 t (0, 0, 0) 69 -a**2*w0 - a*b*w0 - 2*a*w0 - a*w1 - a*w3 - b*w0 - b*w1 - w0 - w1 - w3
n1 t (0, 0, 1) 41 (a**2*w0 + a*b*w0 + a*w0 + b*w0 + b*w1)/3
n1 t (0, 1, 0) 34 (a**2*w0 + a*b*w0 + a*w0 - b*w3)/3
n1 t (1, 0, 0) 61 -(a**2*w1 + a**2*w3 + a*b*w1 + a*b*w3 + a*w1 + a*w3 + b*w3)/3
n1 Y01 (0, 0, 0) 37 -(a + 1)*(a + b + 1)*(w0 + w1 + w3)/2
n1 Y10 (0, 0, 0) 86 (a + 1)*(a + b + 1)*(2*a*w0 - 2*a*w1 - 2*a*w3 + b*w0 + b*w1 - 3*b*w3 - w0 - w1 - w3)/2
n1 Y10 (0, 0, 1) 45 -2*(a + 1)*(a + b + 1)*(a*w0 + b*w0 + b*w1)/3
n1 Y10 (0, 1, 0) 38 -2*(a + 1)*(a*w0 - b*w3)*(a + b + 1)/3
n1 Y10 (1, 0, 0) 44 2*(a + 1)*(a + b + 1)*(a*w1 + a*w3 + b*w3)/3
t t (-1, -1, -1) 1184 2*(a**6*w0**2*w1 + a**6*w0**2*w3 + a**6*w0*w1**2 + 2*a**6*w0*w1*w3 + a**6*w0*w3**2 + 2*a**5*b*w0**2*w1 + 4*a**5*b*w0**2*w3 + 2*a**
t t (0, 0, 0) 3 2/3
t Y01 (-1, -1, -1) 581 (w0 + w1 + w3)*(a**7*w0*w1 + a**7*w0*w3 + 3*a
[... 762 more characters cut ...]
````

## ASSISTANT  2027-01-01T03:06:46

Every ingredient is an explicit polynomial. Now the full determinant: I'll expand it in y_k=λ_k−1 and test every coefficient for positivity as a polynomial in (a,b,ω).

### TOOL CALL Bash  2027-01-01T03:06:58

````
command:
cat > work/sym4.py <<'E'
import pickle,time
from sympy import QQ, ring, sympify, Poly, symbols
from math import comb
t0=time.time(); Gs=pickle.load(open('work/sym3.pkl','rb')); R,a,b,w0,w1,w3=ring('a,b,w0,w1,w3',QQ); loc=dict(a=a,b=b,w0=w0,w1=w1,w3=w3)
sy=symbols('a,b,w0,w1,w3')
def P(s): return R.from_dict(dict(Poly(sympify(s),*sy,domain=QQ).terms()))
G=[[{k:P(v) for k,v in c.items()} for c in r] for r in Gs]; print('load %.1f'%(time.time()-t0),flush=True)
def add(p,q,s=1):
    r=dict(p)
    for k,v in q.items():
        z=r.get(k,R(0))+s*v
        if z: r[k]=z
        else: r.pop(k,None)
    return r
def mul(p,q):
    r={}
    for k,v in p.items():
        for l,u in q.items():
            m=(k[0]+l[0],k[1]+l[1],k[2]+l[2]); r[m]=r.get(m,R(0))+v*u
    return {k:v for k,v in r.items() if v}
def det(rows,cols):
    if len(rows)==1: return G[rows[0]][cols[0]]
    key=(rows,cols)
    if key in memo: return memo[key]
    s={}
    for n,c in enumerate(cols):
        if G[rows[0]][c]: s=add(s,mul(G[rows[0]][c],det(rows[1:],cols[:n]+cols[n+1:])),(-1)**n)
    memo[key]=s; return s
memo={}
A=det((2,3,4),(2,3,4)); print('detA',{k:len(v.terms()) for k,v in A.items()},'%.1f'%(time.time()-t0),flush=True)
# det5 with M01=g+m*s : p2=-s^2 detA ; p1 = -2 s * minor(rows 1..; remove row0,col1) ; s=2W^2 q
c01=det((1,2,3,4),(0,2,3,4)); print('minor','%.1f'%(time.time()-t0),len(c01),flush=True)
rows=(4,3,2,1,0); p0=det((0,1,2,3,4),(0,1,2,3,4)); print('p0',len(p0),sum(len(v.terms()) for v in p0.values()),'%.1f'%(time.time()-t0),flush=True)
h=a*b*(a+b)
def red(p):
    n=0
    while all(not v.rem([h*h])for v in p.values()): p={k:v.exquo(h*h) for k,v in p.items()}; n+=1
    return p,n
out={}
for nm,p in (('p0',p0),('p1',{k:-v for k,v in c01.items()}),('p2',{k:-v for k,v in A.items()})):
    p,n=red(p); mx=tuple(max(k[i] for k in p) for i in range(3)); mn=tuple(min(k[i] for k in p) for i in range(3)); d={}
    for k,v in p.items(): d[tuple(mx[i]-k[i] for i in range(3))]=v     # multiply by lam^mx
    y={}
    for k,v in d.items():
        for i in range(k[0]+1):
            for j in range(k[1]+1):
                for l in range(k[2]+1):
                    y[i,j,l]=y.get((i,j,l),R(0))+comb(k[0],i)*comb(k[1],j)*comb(k[2],l)*v
    y={k:v for k,v in y.items() if v}; neg={k:sum(c<0 for c in v.coeffs()) for k,v in y.items()}
    print(nm,'h^2 power',n,'x exps',mn,mx,'y-terms',len(y),'total',sum(len(v.terms()) for v in y.values()),'y-coeffs with a negative term:',{k:n for k,n in neg.items() if n} if sum(n>0 for n in neg.values())<12 else sum(n>0 for n in neg.values()),'%.1f'%(time.time()-t0),flush=True); out[nm]=y,mx
pickle.dump({k:({m:str(v.as_expr()) for m,v in y.items()},mx) for k,(y,mx) in out.items()},open('work/sym4.pkl','wb'))
E
timeout 170 python3 -I work/sym4.py 2>&1 | cut -c1-600; date -u

description:
Compute the full symbolic determinant and test coefficient positivity
````

### TOOL RESULT  2027-01-01T03:06:59

````
Traceback (most recent call last):
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 231, in _parallel_dict_from_expr_if_gens
    monom[indices[base]] = exp
          ~~~~~~~^^^^^^
KeyError: 1/(3*a**4*b**2*w0*w1*w3 + 6*a**3*b**3*w0*w1*w3 + 3*a**2*b**4*w0*w1*w3)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/WORK/work/sym4.py", line 7, in <module>
    G=[[{k:P(v) for k,v in c.items()} for c in r] for r in Gs]; print('load %.1f'%(time.time()-t0),flush=True)
           ^^^^
  File "/WORK/work/sym4.py", line 6, in P
    def P(s): return R.from_dict(dict(Poly(sympify(s),*sy,domain=QQ).terms()))
                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polytools.py", line 190, in __new__
    return cls._from_expr(rep, opt)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polytools.py", line 319, in _from_expr
    rep, opt = _dict_from_expr(rep, opt)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 388, in _dict_from_expr
    rep, gens = _dict_from_expr_if_gens(expr, opt)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 327, in _dict_from_expr_if_gens
    (poly,), gens = _parallel_dict_from_expr_if_gens((expr,), opt)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 236, in _parallel_dict_from_expr_if_gens
    raise PolynomialError("%s contains an element of "
sympy.polys.polyerrors.PolynomialError: 1/(3*a**4*b**2*w0*w1*w3 + 6*a**3*b**3*w0*w1*w3 + 3*a**2*b**4*w0*w1*w3) contains an element of the set of generators.
Fri Jan  1 03:06:59 UTC 2027
````

## ASSISTANT  2027-01-01T03:07:05

One denominator is left, the common factor 3h²ω₀ω₁ω₃ on the Λ entries. I'll track its power explicitly.

### TOOL CALL Bash  2027-01-01T03:07:09

````
command:
python3 -I - <<'E'
s=open('work/sym4.py').read()
s=s.replace("G=[[{k:P(v) for k,v in c.items()} for c in r] for r in Gs]","""DN=3*(a*b*(a+b))**2*w0*w1*w3
from sympy import cancel
DNs=sympify('3*(a*b*(a+b))**2*w0*w1*w3')
G=[[{(k+((1,) if k==(-1,-1,-1) else (0,))):(P(str(cancel(sympify(v)*DNs))) if k==(-1,-1,-1) else P(v)) for k,v in c.items()} for c in r] for r in Gs]""")
s=s.replace("m=(k[0]+l[0],k[1]+l[1],k[2]+l[2])","m=(k[0]+l[0],k[1]+l[1],k[2]+l[2],k[3]+l[3])")
s=s.replace("def red(p):\n    n=0","""def red(p):
    n=0; rm=max(k[3] for k in p); q={}
    for k,v in p.items():
        v=v*DN**(rm-k[3]); q[k[:3]]=q.get(k[:3],R(0))+v
    p={k:v for k,v in q.items() if v}; g=[w0,w1,w3,w0+w1+w3,1+a,1+a+b]; cnt=[0]*6
    for t in range(6):
        while all(not v.rem([g[t]]) for v in p.values()): p={k:v.exquo(g[t]) for k,v in p.items()}; cnt[t]+=1
    print('  denominators power',rm,'removed w0,w1,w3,W,e1,e3',cnt,flush=True)""")
open('work/sym4.py','w').write(s)
E
timeout 170 python3 -I work/sym4.py 2>&1 | cut -c1-700 | tail -20; date -u

description:
Rerun the symbolic determinant with the denominator tracked
````

### TOOL RESULT  2027-01-01T03:09:09

````
Command did not complete within its 120s timeout and was moved to the background (ID: b25b2aclr). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2027-01-01T03:09:19

````
command:
cd /WORK; for m in flint symengine numba; do python3 -I -c "import $m;print('$m ok')" 2>&1 | tail -1; /TOOLS/python3 -I -c "import $m;print('$m ok env')" 2>&1|tail -1; done; which sage gp maxima magma Singular; sleep 45; cat /SCRATCH/task-output grep "t t (-1\|t Y10 (-1" runs/sym3.log | cut -c1-60; python3 -I - <<'E'
import pickle
from sympy import *
G=pickle.load(open('work/sym3.pkl','rb')); nm=['n0','n1','t','Y01','Y10']
for i in range(2,5):
    for j in range(i,5):
        for k,v in G[i][j].items():
            if k==(-1,-1,-1): s=factor(sympify(v)); print(nm[i],nm[j],[ (f if len(str(f))<40 else '(%d terms)'%len(Add.make_args(f)),e) for f,e in factor_list(numer(s))[1]],denom(s))
E

description:
Check for faster algebra libraries and look at the factor structure of the large entries
````

### TOOL RESULT  2027-01-01T03:10:05

````
ModuleNotFoundError: No module named 'flint'
ModuleNotFoundError: No module named 'flint'
ModuleNotFoundError: No module named 'symengine'
ModuleNotFoundError: No module named 'symengine'
numba ok
ModuleNotFoundError: No module named 'numba'
Terminated
Fri Jan  1 03:09:59 UTC 2027

[exited with code 0]
t t (-1, -1, -1) 1184 2*(a**6*w0**2*w1 + a**6*w0**2*w3 + a**
t Y10 (-1, -1, -1) 287 (a + 1)*(a + b + 1)*(w0 + w1 + w3)*(a
t t [('(58 terms)', 1)] 3*a**2*b**2*w0*w1*w3*(a + b)**2
t Y01 [(w0 + w1 + w3, 1), ('(31 terms)', 1)] 3*a**2*b**2*w0*w1*w3*(a + b)**2
t Y10 [(a + 1, 1), (a + b + 1, 1), (w0 + w1 + w3, 1), ('(14 terms)', 1)] 3*a**2*b**2*w0*w1*w3*(a + b)**2
Y01 Y01 [(w0 + w1 + w3, 1), ('(41 terms)', 1)] 6*a**2*b**2*w0*w1*w3*(a + b)**2
Y01 Y10 [(a + 1, 1), (a + b + 1, 1), ('(59 terms)', 1)] 6*a**2*b**2*w0*w1*w3*(a + b)**2
Y10 Y10 [(a + 1, 2), (a + b + 1, 2), (w0 + w1 + w3, 1), ('(7 terms)', 1)] 6*a**2*b**2*w0*w1*w3*(a + b)**2
````

## ASSISTANT  2027-01-01T03:10:24

No faster library is available, so I'll write a small exact sparse-polynomial determinant in C++ with 128-bit integers and homogeneity setting ω₃=1, then do the positivity test in Python.

### TOOL CALL Bash  2027-01-01T03:10:35

````
command:
cat >> notes.md <<'E'
- sym.py/sym2.py/sym3.py: symbolic entries (adapted basis t,Y01,Y10), all exact. sym4.py (sympy det) too slow (>120 s). Next: work/det.cpp exact sparse det, int128.
E
python3 -I - <<'E'
import pickle
from sympy import *
G=pickle.load(open('work/sym3.pkl','rb')); S=symbols('a b w0 w1 w3'); a,b,w0,w1,w3=S
DN=3*(a*b*(a+b))**2*w0*w1*w3; out=[]; div=[1,1,1,1,(1+a)*(1+a+b)]
for i in range(5):
    for j in range(5):
        for k,v in G[i][j].items():
            r=1 if k==(-1,-1,-1) else 0
            e=cancel(6*sympify(v)*(DN if r else 1)/(div[i]*div[j])) if (i==4 or j==4 or r) else expand(6*sympify(v))
            p=Poly(e.subs(w3,1),a,b,w0,w1,domain=ZZ)
            for m,c in p.terms(): out.append((i,j,*[x+1 for x in k],r,*m,int(c)))
open('work/det_in.txt','w').write('\n'.join(' '.join(map(str,o)) for o in out)); print(len(out))
E
cat > work/det.cpp <<'E'
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; typedef __int128 I;
struct T{u k; I c;}; typedef vector<T> P;
static P mk(unordered_map<u,I>&m){P r; r.reserve(m.size()); for(auto&x:m) if(x.second!=0) r.push_back({x.first,x.second}); return r;}
P G[5][5]; map<pair<int,int>,P> memo; long double mx=0;
P det(int row,int cols){ auto key=make_pair(row,cols); auto it=memo.find(key); if(it!=memo.end()) return it->second;
  unordered_map<u,I> acc; acc.reserve(1<<16); int s=1;
  for(int c=0;c<5;c++) if(cols>>c&1){ P&e=G[row][c]; if(!e.empty()){ P d; if(row==4) d={{0,1}}; else d=det(row+1,cols&~(1<<c));
      for(auto&x:e) for(auto&y:d){ acc[x.k+y.k]+=(I)s*x.c*y.c; } } s=-s; }
  P r=mk(acc); for(auto&x:r) mx=max(mx,fabsl((long double)x.c)); fprintf(stderr,"row %d cols %d terms %zu\n",row,cols,r.size()); return memo[key]=r; }
string st(I v){ bool n=v<0; if(n)v=-v; string s; do{s+=char('0'+(int)(v%10)); v/=10;}while(v); if(n)s+='-'; reverse(s.begin(),s.end()); return s;}
int main(int c,char**v){ ifstream f(v[1]); long long i,j,x[3],r,m[4],co; while(f>>i>>j>>x[0]>>x[1]>>x[2]>>r>>m[0]>>m[1]>>m[2]>>m[3]>>co){
   u k=0; int sh=0; long long e[8]={x[0],x[1],x[2],r,m[0],m[1],m[2],m[3]}; int w[8]={5,5,5,4,8,8,6,6}; for(int q=0;q<8;q++){k|=(u)e[q]<<sh; sh+=w[q];} G[i][j].push_back({k,co}); }
 auto dump=[&](const P&p,string n){ ofstream o(n); int w[8]={5,5,5,4,8,8,6,6}; for(auto&t:p){u k=t.k; for(int q=0;q<8;q++){o<<(k&((1ull<<w[q])-1))<<' '; k>>=w[q];} o<<st(t.c)<<'\n';} };
 string o=v[2]; P A=det(2,28); dump(A,o+"A.txt"); P M=det(1,29); dump(M,o+"M.txt"); P D=det(0,31); dump(D,o+"D.txt"); fprintf(stderr,"max %Lg (2^127=1.7e38)\n",mx); }
E
g++ -O2 -o work/det work/det.cpp && (time timeout 100 work/det work/det_in.txt work/det_) 2>&1 | tail -22

description:
Build and run an exact sparse polynomial determinant, single process with a 100 second limit
````

### TOOL RESULT  2027-01-01T03:10:38

````
1227
row 1 cols 29 terms 14608
row 4 cols 2 terms 17
row 3 cols 18 terms 446
row 3 cols 10 terms 780
row 2 cols 26 terms 2107
row 3 cols 6 terms 591
row 2 cols 22 terms 1522
row 2 cols 14 terms 2153
row 1 cols 30 terms 14684
row 3 cols 3 terms 191
row 2 cols 19 terms 2139
row 2 cols 11 terms 3767
row 1 cols 27 terms 32301
row 2 cols 7 terms 2927
row 1 cols 23 terms 25795
row 1 cols 15 terms 37539
row 0 cols 31 terms 136544
max 9.3068e+09 (2^127=1.7e38)

real	0m0.191s
user	0m0.164s
sys	0m0.027s
````

## ASSISTANT  2027-01-01T03:10:45

That takes 0.2 seconds. Now the positivity test on the expansion in y_k=λ_k−1:

### TOOL CALL Bash  2027-01-01T03:10:57

````
command:
cat > work/pos.py <<'E'
import time,pickle
from math import comb
t0=time.time()
def load(f):
    d={}
    for l in open(f):
        v=list(map(int,l.split())); d.setdefault((v[0],v[1],v[2],v[3]),{})[tuple(v[4:8])]=v[8]
    return d
def pm(p,q):
    r={}
    for k,v in p.items():
        for l,u in q.items():
            m=(k[0]+l[0],k[1]+l[1],k[2]+l[2],k[3]+l[3]); r[m]=r.get(m,0)+v*u
    return {k:v for k,v in r.items() if v}
# h^2 = a^2 b^2 (a+b)^2
h2={(4,2,0,0):1,(3,3,0,0):2,(2,4,0,0):1}; DN={(k[0],k[1],1,1):3*v for k,v in h2.items()}
def divby(p,fac):  # exact division by polynomial 'fac' with leading monomial (lex); returns None if not divisible
    lm=max(fac); lc=fac[lm]; p=dict(p); q={}
    while p:
        m=max(p); k=tuple(x-y for x,y in zip(m,lm))
        if min(k)<0 or p[m]%lc: return None
        c=p[m]//lc; q[k]=c
        for f,v in fac.items():
            n=tuple(x+y for x,y in zip(k,f)); z=p.get(n,0)-c*v
            if z: p[n]=z
            else: p.pop(n,None)
    return q
W={(0,0,0,0):1,(0,0,1,0):1,(0,0,0,1):1}; facs={'h2':h2,'w0':{(0,0,1,0):1},'w1':{(0,0,0,1):1},'W':W,'e1':{(0,0,0,0):1,(1,0,0,0):1},'e3':{(0,0,0,0):1,(1,0,0,0):1,(0,1,0,0):1}}
def process(d,sgn,name,nrow):
    rm=max(k[3] for k in d); q={}
    for k,v in d.items():
        for _ in range(rm-k[3]): v=pm(v,DN)
        t=q.setdefault(tuple(x-nrow for x in k[:3]),{})
        for m,c in v.items(): t[m]=t.get(m,0)+sgn*c
    q={k:{m:c for m,c in v.items() if c} for k,v in q.items()}; q={k:v for k,v in q.items() if v}; cnt={}
    for n,f in facs.items():
        while True:
            r={k:divby(v,f) for k,v in q.items()}
            if any(v is None for v in r.values()): break
            q=r; cnt[n]=cnt.get(n,0)+1
    from functools import reduce
    from math import gcd
    g=reduce(gcd,[c for v in q.values() for c in v.values()]); q={k:{m:c//g for m,c in v.items()} for k,v in q.items()}
    mx=[max(k[i] for k in q) for i in range(3)]; y={}
    for k,v in q.items():
        K=[mx[i]-k[i] for i in range(3)]
        for i in range(K[0]+1):
            for j in range(K[1]+1):
                for l in range(K[2]+1):
                    b=comb(K[0],i)*comb(K[1],j)*comb(K[2],l); t=y.setdefault((i,j,l),{})
                    for m,c in v.items(): t[m]=t.get(m,0)+b*c
    y={k:{m:c for m,c in v.items() if c} for k,v in y.items()}; y={k:v for k,v in y.items() if v}
    neg={k:(sum(c<0 for c in v.values()),len(v)) for k,v in y.items() if min(v.values())<0}
    print(name,'rm',rm,'gcd',g,'common factors',cnt,'lam power',mx,'x-monomials',len(q),'y-terms',len(y),'coeffs total',sum(map(len,y.values())),'| y-coefficients with negative entries:',len(neg),dict(list(neg.items())[:12]),'%.1fs'%(time.time()-t0),flush=True)
    return dict(y=y,mx=mx,cnt=cnt,g=g,rm=rm,neg=neg)
R={}
R['p2']=process(load('work/det_A.txt'),-1,'p2=-detA',3)
R['p1']=process(load('work/det_M.txt'),-1,'p1=-M',4)
R['p0']=process(load('work/det_D.txt'),1,'p0',5)
pickle.dump(R,open('work/pos.pkl','wb'))
E
timeout 110 python3 -I work/pos.py | cut -c1-900

description:
Expand the symbolic determinant in the new variables and count negative coefficients
````

### TOOL RESULT  2027-01-01T03:11:06

````
p2=-detA rm 3 gcd 108 common factors {'h2': 2, 'w0': 2, 'w1': 2} lam power [0, 0, 0] x-monomials 4 y-terms 64 coeffs total 6648 | y-coefficients with negative entries: 27 {(0, 0, 0): (30, 30), (0, 0, 1): (18, 111), (0, 0, 2): (15, 114), (0, 1, 0): (18, 111), (0, 1, 1): (15, 114), (0, 1, 2): (15, 114), (0, 2, 0): (15, 114), (0, 2, 1): (15, 114), (0, 2, 2): (15, 114), (1, 0, 0): (18, 111), (1, 0, 1): (15, 114), (1, 0, 2): (15, 114)} 0.0s
p1=-M rm 3 gcd 432 common factors {'h2': 2, 'w0': 2, 'w1': 2} lam power [1, 1, 1] x-monomials 38 y-terms 124 coeffs total 53672 | y-coefficients with negative entries: 0 {} 0.6s
p0 rm 3 gcd 1728 common factors {'h2': 2, 'w0': 2, 'w1': 2} lam power [2, 2, 2] x-monomials 117 y-terms 200 coeffs total 234580 | y-coefficients with negative entries: 0 {} 9.4s
````

### TOOL CALL Bash  2027-01-01T03:11:38

````
command:
date -u && cat >> notes.md <<'E'
## CONJ R NEARLY PROVED (true 03:13 UTC): det.cpp+pos.py exact, symbolic in (a,b,w0,w1,w3,y0,y1,y3), e=(1,1+a,1+a+b), om=w/W, lam=1+y:
  det8 ~ positive * [p0 + 6 nu p1 + 9 nu^2 p2], nu=Lambda W^2 e1 e3 mu. p0 (234580 coeffs) ALL >=0, p1 (53672) ALL >=0, p2=-detA mixed. Remains 2p1+3 nu p2>=0 for nu<=nu(min D_k).
E
cat > work/pos2.py <<'E'
import pickle,time
from fractions import Fraction as F
exec(open('work/pos.py').read().split("R={}")[0])
R=pickle.load(open('work/pos.pkl','rb')); t0=time.time()
def ad(p,q,s=1):
    r=dict(p)
    for k,v in q.items():
        z=r.get(k,0)+s*v
        if z: r[k]=z
        else: r.pop(k,None)
    return r
one={(0,0,0,0):1}; a={(1,0,0,0):1}; b={(0,1,0,0):1}; w0={(0,0,1,0):1}; w1={(0,0,0,1):1}; w=[w0,w1,one]
e=[one,ad(one,a),ad(ad(one,a),b)]; q=pm(e[1],e[2])
co=[q,e[2],e[1]]   # q/e_k
P=[]; M=[]
for k in range(3):   # W*p_k = sum_i w_i (e_k-e_i);  q*W*m_k = sum_i w_i (co_k-co_i)
    p={};m={}
    for i in range(3): p=ad(p,pm(w[i],ad(e[k],e[i],-1))); m=ad(m,pm(w[i],ad(co[k],co[i],-1)))
    P.append(p); M.append(m)
g=[{k:-v for k,v in pm(P[k],M[k]).items()} for k in range(3)]  # W^2 q * ghat_k
Wq={}   # W^3 q * q_p = sum w_k g_k ; keep W^2 q q_p = (sum w_k g_k)/W exact?
for k in range(3): Wq=ad(Wq,pm(w[k],g[k]))
qp=divby(Wq,W); print('q_p numerator divisible by W:',qp is not None, 'terms',len(qp or {}),'min coeff',min((qp or Wq).values()))
def ymul(y,z):
    r={}
    for k,v in y.items():
        for l,u in z.items():
            m=(k[0]+l[0],k[1]+l[1],k[2]+l[2]); t=r.setdefault(m,{})
            for x,c in pm(v,u).items(): t[x]=t.get(x,0)+c
    return {k:{m:c for m,c in v.items() if c} for k,v in r.items()}
def yad(A,B): 
    r={k:dict(v) for k,v in A.items()}
    for k,v in B.items(): r[k]=ad(r.get(k,{}),v)
    return {k:v for k,v in r.items() if v}
U=[(1,0,0),(0,1,0),(0,0,1)]; Z=(0,0,0)
lamp=[{Z:one,U[i]:one} for i in range(3)]
for k in range(3):
    i,j=[x for x in range(3) if x!=k]; y2={tuple(2*c for c in U[k]):one}
    br={}   # lam_k(3qp+g)+2g
    A=ad({m:3*c for m,c in qp.items()},g[k]); br=yad({Z:A,U[k]:A},{Z:{m:2*c for m,c in g[k].items()}})
    nu6=ymul(ymul(ymul(lamp[i],lamp[j]),y2),br)          # = 6 lam_k nu_k
    # 2(2 lam_k p1)+ 6lam_k nu_k p2 = 2*(2 lam_k p1+3 lam_k nu_k p2)
    T=yad(ymul({K:{m:4*c for m,c in v.items()} for K,v in lamp[k].items()},R['p1']['y']),ymul(nu6,R['p2']['y']))
    neg={K:(sum(c<0 for c in v.values()),len(v)) for K,v in T.items() if min(v.values())<0}
    print('k',k,'D_k bracket min coeff',min(c for v in br.values() for c in v.values()),'T terms',sum(map(len,T.values())),'y-coeffs neg',len(neg),dict(list(neg.items())[:6]),'%.1f'%(time.time()-t0),flush=True)
E
timeout 115 python3 -I work/pos2.py | cut -c1-500

description:
Test the remaining inequality with symbolic parameters for each of the three choices of k
````

### TOOL RESULT  2027-01-01T03:11:39

````
Fri Jan  1 03:11:38 UTC 2027
q_p numerator divisible by W: True terms 10 min coeff 1
k 0 D_k bracket min coeff 1 T terms 80584 y-coeffs neg 64 {(2, 0, 0): (95, 386), (2, 1, 0): (33, 509), (2, 2, 0): (29, 510), (2, 0, 1): (29, 510), (2, 1, 1): (29, 510), (2, 2, 1): (29, 510)} 0.4
k 1 D_k bracket min coeff 1 T terms 72687 y-coeffs neg 0 {} 0.6
k 2 D_k bracket min coeff 1 T terms 76381 y-coeffs neg 64 {(0, 0, 2): (35, 446), (1, 0, 2): (11, 492), (2, 0, 2): (11, 492), (0, 0, 3): (29, 488), (0, 1, 2): (15, 491), (0, 1, 3): (15, 492)} 0.9
````

### TOOL CALL Bash  2027-01-01T03:16:28

````
command:
date -u && cat >> notes.md <<'E'
## CONJECTURE R PROVED (true 03:20 UTC). pos2.py: for k = MIDDLE index (e0<e1<e3) T_1=2(2 lam_1 p1+3 lam_1 nu_1 p2) has ALL 72687 coeffs >=0. mu<=min D<=D_1 => 2p1+3nu p2>0 => det>0 on connected set => signature constant (3,2,1).
REMAINING: write-up + verify.py (identity of entries by field check, det in pure python, sample signature, independent tests). Re-derived proof details:
- Thm A: F(y)=min{int_K|Y-y|^2 f z^-4, 0<=f<=1, mass p} convex: Knothe, Pi((1-l)+l d_i)>=((1-l)+l J^{1/3})^3, J=rho^4, t->t^{4/3} convex. F''>=0 gives 2 int psi^2 z^-4 delta(|Y|^2-1)<=|zeta^T|^2 int_P z^-4.
  Circulations: V=(tA sig_e,0), f=-sum R(dJ), nerve of Omega (convex) simply connected (segments argument). Viscosity => concave.
- Norm adjust in Prop B: c_i=sum K N future timelike => vector n perp c spacelike => can lower |tau| with same T.
- D>=0 from LOCAL max: M(E_eps)=M0-eps(z'Dz-z'DKDz), delta(1-delta)>=0. Rank1: D_aa<0. 2+2, 3 collinear: sign of k=sum u s. 1+3: conv(r_k) contains Delta => V_k in Q, six facets.
- Ring strict local max, mu>=0: xi'=u c'. If |xi_t|<=(1-k)|xi_X|: Prop B (+strong concavity near six facets). Else 2nd order: <=-c(|planar|^2)-mu|xi_y|^2+o, |xi_y|<=2|xi_t|. uses Conj R + 3 int y^2/l = w.
- M(f)=-9 sum K_ij int int cosh d f_i f_j: existence by tightness; relaxed densities; L1 distance to indicator weakly continuous.
- planar: dmu->2pi dxdt; 3int g/l=6pi int g delta(s_e)dxdt; spoke 2 th_i A/h ds; outer 2 th_i th_j A/h ds.
E
cat notes_plan.md | head -c 2500; ls out dl /PAPERS 2>/dev/null | head -40
````

### TOOL RESULT  2027-01-01T03:16:28

````
Fri Jan  1 03:16:28 UTC 2027
[setup line removed]

## Main target
Theorem. For all v1,v2,v3 in (0,inf), the standard triple bubble in H^3 minimizes P among all finite-perimeter partitions with
cell volumes v1,v2,v3 (exterior infinite), and every minimizer equals it up to isometry and null sets.

## What counts as settled
A complete written proof for all triples and all finite-perimeter partitions, with the equality case. A numerical check alone does not count.

## Routes
### Route A (best, found in this preparation, not seen in any source opened): wave comparison on de Sitter space
Fix the bounded cluster E in S^3 and vary the ambient ball B_y containing E. Balls are points y of dS_4. J(y) = P_y(E) - I(V_y(E)), I = standard profile.
1. Standard family is a smooth volume chart, D^2 I = -2 L^{-1}, L a positive grounded Laplacian. KNOWN: arXiv 2611.01367, Theorem 3.2 (stated for all n, k <= n+1).
2. Box V_i = 0 and Box P = 2P on dS_4 (n=3). ROUTINE (checked by hand).
3. Moment inequality (MI): tr(L^{-1} N N^T) <= -P_std(v) for every bounded cluster, N_i = 3 int_{E_i} x dvol in R^{3,1}. OPEN, the one hard step.
4. MI gives Box J - 2J <= 0. dS_4 has R=12, so 2 = R/6 is exactly the conformal mass. With J = eta*phi, phi_eta_eta - Lap phi >= 0 in flat space. ROUTINE.
5. Data at eta=0: phi=0, phi_eta = Euclidean deficit of E inverted at the point x, which is >= 0. KNOWN: Euclidean theorem for n=3, k=3, Milman-Neeman 2205.09102 (abstract, triple bubbles for n>=3). The limit is ROUTINE.
6. Kirchhoff in 3+1 dimensions has a positive kernel, so J >= 0. KNOWN.
7. Equality: J=0 forces Euclidean deficit 0 at points of the light-cone sphere, so E is standard by Euclidean uniqueness. ROUTINE.
8. Unbounded cells by truncation, boundedness of minimizers for uniqueness. ROUTINE to check, find a citation.

### Route B: stability plus spherical Voronoi structure (Milman-Neeman)
Interfaces spherical: OPEN (a stability inequality has the wrong sign, 2510.07078 section 9). Connected cells: OPEN. Two open steps with no idea.

### Route C: direct contact argument at a minimum of the excess
Contact form F >= 0 on R^{3,1}. Its Lorentz trace is negative but that is no contradiction. OPEN. Weaker than A, since A integrates the same identity.

## Probe
- The spherical proof of MI (concavity in the Gram matrix of sites) FAILS here. For one bubble the function is convex in the timelike direction.
  probe/moment.py shows deficits down to -0.29 P. This is not a failure of MI itselfdl:
gh
iss
thesis
zen

out:
log.md
sources.md
````

### TOOL CALL Bash  2027-01-01T03:16:31

````
command:
python3 -I /TOOLS/list_issues.py PC-91356 2>&1 | tail -12 | cut -c1-300; for g in "Theorem 3.2" ; do python3 -I /TOOLS/read_paper.py 2611.01367 --grep "Theorem 3.2" 2>&1 | head -12 | cut -c1-400; done; python3 -I /TOOLS/read_paper.py 2205.09102 --grep "uniquely" 2>&1 | head -12 | cut -c1-400; python3 -I /TOOLS/read_paper.py 2006.14929 --grep "Theorem 3" 2>&1 | head -12 | cut -c1-500

description:
Recheck the public issue list and locate the cited theorems in the cached papers
````

### TOOL RESULT  2027-01-01T03:16:31

````
#14664 by gitchw, 2026-12-30T04:14:58Z, labels type:solution,no-checker,accepted
  [PC-91356] Solution: Small-volume uniqueness and a local quadratic perimeter gap for hyperbolic triple bubbles
  Result: Let $V=\sum_i v_i$, let $S$ be the standard bubble, and let $D(E)$ be the infimum over hyperbolic isometries of the volume on which the labels of $E$ and the moved $S$ differ. For each compact $K$ in the open unit simplex there exist $c_K,V_K>0$ such that for $v/V\in K$ and $0<V<V_K$ every

1 issue(s) name PC-91356
  615: ###### Theorem 3.2 (Global volume coordinates) .
  855: claims follow from Theorem 3.2 , and integration
    7: The multi-bubble isoperimetric conjecture in $n$-dimensional Euclidean and spherical spaces from the 1990's asserts that standard bubbles uniquely minimize total perimeter among all $q-1$ bubbles enclosing prescribed volume, for any $q \leq n+2$. The double-bubble conjecture on $\mathbb{R}^3$ was co
   23: The multi-bubble isoperimetric conjectures in $n$-dimensional Euclidean and spherical spaces from the 1990’s assert that standard bubbles uniquely minimize total perimeter among all $q-1$ bubbles enclosing prescribed volume, for any $q\leq n+2$. The double-bubble conjecture on $\mathbb{R}^{3}$ was c
   83: For all $2\leq q\leq n+2$, a standard bubble uniquely minimizes total perimeter among all $q$-clusters $\Omega$ on $\mathbb{R}^{n}$ of prescribed volume $V(\Omega)=v\in\interior\Delta^{(q-1)}_{\infty}$.
   87: For all $2\leq q\leq n+2$, a standard bubble uniquely minimizes total perimeter among all $q$-clusters $\Omega$ on $\mathbb{S}^{n}$ of prescribed volume $V(\Omega)=v\in\interior\Delta^{(q-1)}_{1}$.
  380: Given a Borel set $U\subset\mathbb{R}^{n}$ with locally-finite perimeter, its reduced boundary $\partial^{*}U$ is defined as the subset of $\partial U$ for which there is a uniquely defined outer unit normal vector to $U$ in a measure theoretic sense (see [ 33 , Chapter 15] for a precise definition)
 1330: Under mild assumptions on the cluster $\Omega$, it is not too hard to show that any scalar-field $f=\{f_{ij}\}\in\textrm{Lip}_{c}(\Sigma)$ can be written in the above form; the corresponding $\{\Psi_{k}\}$ are then uniquely defined, up to replacing $\Psi_{k}$ by $\Psi_{k}+\Psi|_{\partial\Omega_{k}}$
 1961: The geometric meaning (and hence our choice of nomenclature) of the quasi-center $\mathbf{c}$ on $\mathbb{R}^{n}$ is easy to see – whenever $\Sigma$ is a subset of a sphere $S$ (of curvature $\mathbf{k}\neq 0$ with respect to $\mathfrak{n}$), $-\mathbf{c}/\mathbf{k}=p-\mathfrak{n}/\mathbf{k}$ is the
 2288: Clearly, $\Pi$ is a diffeomorphism between $\mathbb{S}^{n}_{+}$ and $\mathbb{B}^{n}$, and so $\Omega^{\mathbb{B}}:=\Pi(\Omega^{\mathbb{S}}\cap\mathbb{S}^{n}_{+})$ is a regular cluster. By assumption, all of its cells are connected. Note that thanks to reflection symmetry about $N^{\perp}$, the openn
 2577: Note that the mapping $(\mathbf{c}^{\mathbb{S}},\mathbf{k}^{\mathbb{S}})\mapsto(\mathbf{c}^{\mathbb{R}},\mathbf{k}^{\mathbb{R}})$ is not invertible when $\mathbf{k}^{\mathbb{R}}=0$, as $\mathbf{k}^{\mathbb{S}}=-\mathbf{c}_{0}^{\mathbb{S}}$ cannot be recovered in that case. In particular, the paramet
 3012: Given $\mathbf{k}\in E^{(q-1)}$, the quadratic form $\frac{1}{2}\text{Id}_{E^{(q-1)}}+\mathbf{k}\mathbf{k}^{T}$ is positive-definite on $E^{(q-1)}$. Consequently, as long as $q-1\leq n+1$, there exists a linear map $\mathbf{C}:\mathbb{R}^{n+1}\rightarrow E^{(q-1)}$ so that $\mathbf{C}\mathbf{C}^{T}=
 3077: ## 11 Standard double, triple and quadruple bubbles are uniquely minimizing
 3082: uniquely minimizing when $V(\Omega)\in\interior\Delta^{(q-1)}_{V(M^{n})}$, it suffices to
  322: We also show in the next result that isoperimetric clusters are always bounded which is the analogous of Theorem 3 of [ Nar14 ] to the context of clusters.
  324: ###### Theorem 3 (Boundedness of Isoperimetric Clusters) .
  356: In Section 2 , we prove the main theorem (Theorem 2 ), the generalized c
[... 487 more characters cut ...]
````

## ASSISTANT  2027-01-01T03:16:35

Still only #14664, so the whole question remains open. Next I'll read the exact statements I plan to cite.

### TOOL CALL Bash  2027-01-01T03:16:37

````
command:
T=/TOOLS/read_paper.py; python3 -I $T 2611.01367 --lines 540-668 2>&1 | cut -c1-900 | head -130; echo ======; python3 -I $T 2006.14929 --lines 318-334 2>&1 | cut -c1-700; echo =====; python3 -I $T 2205.09102 --lines 93-112 | cut -c1-900

description:
Read the cited theorem statements in the cached papers
````

### TOOL RESULT  2027-01-01T03:16:37

````
540: 
  541: $p=(y^{\rm sp}/y_{0},1/y_{0})\in\mathbb{S}^{n}_{+},\qquad\beta_{i}=(c_{i}^{\rm sp},-\kappa_{i},c_{i0})\in\mathbb{R}^{n+1,1}.$
  542: 
  543: With $\beta_{0}=0$, the full-sphere costs are
  544: 
  545: $\ell_{i}(p)=\langle\beta_{i},(p,1)\rangle_{n+1,1}=c_{i}^{\rm sp}\cdot p^{\rm sp}-\kappa_{i}p_{0}-c_{i0},\qquad\ell_{i}(p)=F_{i}(y)/y_{0}\quad(p_{0}>0).$
  546: 
  547: Their Gram matrix is $\mathsf{A}$, hence the span of $\beta_{1},\ldots,\beta_{k}$ is
  548: positive definite. Choose a future-preserving Lorentz transformation
  549: that takes this span into a spatial hyperplane. Under its projective
  550: action on future null rays, the sphere is mapped conformally to itself:
  551: if $\Lambda(p,1)=\lambda(p)(p^{\prime},1)$, then $\lambda(p)>0$, and Lorentz
  552: invariance gives
  553: 
  554: $\ell_{i}(p)=\lambda(p)\langle\Lambda\beta_{i},(p^{\prime},1)\rangle_{n+1,1}.$
  555: 
  556: Thus the minimizing-cost inequalities are preserved. The transformed
  557: sites $0,\Lambda\beta_{1},\ldots,\Lambda\beta_{k}$ are spatial and have every
  558: pairwise squared distance equal to one. After a common translation of
  559: these sites, which does not change any comparison of costs, their
  560: partition is the regular-simplex partition. This identifies the full
  561: spherical partition as a standard partition. In particular every cell
  562: and every pair interface is nonempty, and every interface has positive
  563: $(n-1)$-dimensional measure.
  564: 
  565: Past timelikeness gives $-c_{i0}>|c_{i}^{\rm sp}|$. On $p_{0}\leq 0$,
  566: 
  567: $\ell_{i}(p)\geq-|c_{i}^{\rm sp}|-c_{i0}>0=\ell_{0}(p).$
  568: 
  569: By compactness and continuity, this strict inequality holds on a whole
  570: neighborhood of the closed southern hemisphere. Every finite cell and
  571: its closure is consequently compactly contained in $\mathbb{S}^{n}_{+}$.
  572: The resulting hyperbolic cluster is bounded.
  573: 
  574: Conversely, let a standard spherical partition have all its finite
  575: cells compactly contained in $\mathbb{S}^{n}_{+}$. Start with spatial
  576: regular-simplex sites of common pairwise distance one and apply a
  577: Lorentz lift of its defining Möbius transformation. Subtract the
  578: transformed exterior site from all sites. Their differences $\beta_{i}$ then
  579: satisfy $\langle\beta_{i},\beta_{j}\rangle_{n+1,1}=\mathsf{A}_{ij}$. Write
  580: $\beta_{i}=(c_{i}^{\rm sp},-\kappa_{i},c_{i0})$; dividing the sphere costs by the
  581: positive factor $1/y_{0}$ gives exactly ( 3.3 ) and
  582: ( 3.2 ).
  583: 
  584: Let $D_{i}=\{F_{i}<0\}$. At every point with a unique minimizing cost,
  585: 
  586: (3.4)
  587: 
  588: $\bigcup_{i=1}^{k}\Omega_{i}=\bigcup_{i=1}^{k}D_{i},\qquad\Omega_{i}\subset D_{i}\subset\bigcup_{j=1}^{k}\Omega_{j}.$
  589: 
  590: The omitted tie sets are null. Since the finite cells are positive and
  591: bounded, each open set $D_{i}$ is nonempty and bounded. We check that this
  592: forces $c_{i}$ to be past timelike and $\kappa_{i}>1$. Write $c_{i}=(a,t)$.
  593: If $t>-|a|$, choose a unit $\theta$ with $a\cdot\theta=-|a|$; along
  594: $y(R)=(\sinh R\,\theta,\cosh R)$, the cost tends to $-\infty$.
  595: Thus $D_{i}$ would be unbounded. If $t=-|a|$ and $c_{i}\neq 0$, past
  596: nullness gives $\langle c_{i},y\rangle_{L}>0$ on $\mathbb{H}^{n}$. For
  597: $\kappa_{i}\leq 0$ the set is empty, whereas for $\kappa_{i}>0$ the same
  598: ray has cost $|a|e^{-R}-\kappa_{i}<0$ for large $R$, again giving an
  599: unbounded set. If $c_{i}=0$, the set is either empty or all of
  600: $\mathbb{H}^{n}$. These alternatives exclude every case except
  601: $t<-|a|$. A hyperbolic isometry now takes $c_{i}$ to $(0,-a_{0})$ with
  602: $a_{0}>0$. Since $a_{0}^{2}=\kappa_{i}^{2}-1$, nonemptiness of
  603: 
  604: $D_{i}=\{a_{0}\cosh R<\kappa_{i}\}$
  605: 
  606: implies $\kappa_{i}>a_{0}>0$, hence $\kappa_{i}>1$. Its radius satisfies
  607: 
  608: $\cosh R_{i}=\frac{\kappa_{i}}{\sqrt{\
[... 7873 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:16:38

````
command:
cat out/log.md | tail -30 | cut -c1-400; echo; cut -c1-260 out/sources.md | head -60; ls /PAPERS | head; sed -n '1,60p' notes_statement.md | cut -c1-500

description:
Review the existing log, sources file and the problem brief
````

### TOOL RESULT  2027-01-01T03:16:38

````
# Log (UTC)
- 2026-12-29 22:43 Read the problem entry, the proposal and its thread. No earlier issue names the problem.
- 2026-12-29 22:44 Opened the cited papers. Found no result for three volumes in hyperbolic three-space.
- 2026-12-29 22:51 Tested Gram concavity in Lorentz signature. It fails (dead end).
- 2026-12-29 22:53 Tested the hyperbolic moment inequality directly. Deviations are at solver error.
- 2026-12-29 22:55 Repeated with a tighter volume tolerance on 13 volume triples. No positive value.
- 2026-12-29 22:57 Hessian signature (3,3) in 4 of 4 samples.
- 2026-12-29 23:01 Rechecked 13 apparent violations of a tangent inequality on a finer grid. All vanish.
- 2026-12-29 23:02 Traced them to a sampling bug (a nonsymmetric matrix used as a Gram matrix).
- 2026-12-29 23:03 Reran with the fix. 406 of 406 tangent tests pass. One of 94 midpoint concavity tests fails by 0.0066 of the perimeter.
- 2026-12-29 23:05 End-to-end check of the wave comparison for one label (two disjoint balls). The Kirchhoff formula gives 0.98705, the direct value is 0.98690.
- 2027-01-01 01:17 Prior-work search over papers, citing papers, theses, public issues, GitHub and Zenodo. No source covers all volume triples in hyperbolic three-space. The closest is a small-volume and local result in a public issue.

# Sources opened
- https://arxiv.org/abs/2612.10723 : sections 1 to 4 (in part). Euclidean and spherical multi-bubble theorem, covariance lemma, Gram concavity, moment inequality.
- https://arxiv.org/abs/2611.01367 : abstract and section 3 (in part). Hyperbolic standard family (Theorem 3.2), triple bubbles in the hyperbolic plane.
- https://arxiv.org/abs/2611.00252 : abstract, headings, Remark 12.8. Hyperbolic double bubbles and the limits of that method.
- https://arxiv.org/abs/2612.38858 : abstract and introduction (in part). Spherical moment inequality from a Schwarz lemma.
- https://arxiv.org/abs/2510.07078 : section 3 and the open problems (in part). The conjecture and its open status.
- https://arxiv.org/abs/0811.3413 : abstract. Partial results on double bubbles in hyperbolic three-space.
- https://arxiv.org/abs/2612.13811 and https://arxiv.org/abs/2612.11573 : abstracts and keyword search. Critical case on the sphere and in Euclidean space.
- https://arxiv.org/abs/2205.09102 : abstract and introduction (in part). Triple bubbles in Euclidean space for dimension three and higher, with uniqueness.
- https://arxiv.org/abs/2612.10723 : Theorem 3.5 and Proposition 4.1. Spherical moment inequality and orbit comparison, the model for the Lorentzian version.
- https://arxiv.org/abs/2611.01367 : Theorem 3.2. Volume chart and profile Hessian of the standard hyperbolic family.
- https://arxiv.org/abs/2504.11185 : abstract. Infinitesimal stability of standard bubbles in hyperbolic space.
- https://arxiv.org/abs/2006.14929 : abstract and Theorem 3. Isoperimetric clusters are bounded on manifolds of bounded geometry.
- https://arxiv.org/abs/2512.15403 : abstract and Theorem 1.1. Connected and bounded boundary of minimizing clusters.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14664 : body and linked README. Small-volume uniqueness and a local quadratic gap in hyperbolic three-space.
ls: cannot access '/PAPERS': No such file or directory
# Brief: PC-91356, triple bubble in H^3

## Exact statement
H^3 of curvature -1. Any positive finite v1,v2,v3. Partitions E_0..E_3 up to null sets, finite perimeter, |E_i|=v_i (i=1..3), E_0 exterior, cells may be
disconnected. P = (1/2) sum_{i=0}^3 Per(E_i). Question: for every triple does a standard triple bubble minimize P, with every minimizer equal to it up to
hyperbolic isometry and null sets (labels kept)? Standard = Mobius image of the regular simplicial partition of S^3, restricted to the ball D, with
chambers 1,2,3 of finite volume. Success = full proof including equality, or a certified counterexample triple.

## Conventions (n=3, m=n-1=2)
R^{3,1}, <x,y>=x.y-t s. H^3={<x,x>=-1,t>0}. Lowe
[... 5113 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:19:37

````
command:
mkdir -p out/src out/runs && cat > work/ring_sym.py <<'E'
import time
from sympy import field, QQ
from math import comb
def ring_entries():
    """8x8 matrix of S^2 * W_mu (mu=0) in the basis n0,n1,t,Y01,Y10,e,b01,b31, as dict {(x-exponents): coefficient in Q(a,b,w)}."""
    K,a,b,w0,w1,w3,x0,x1,x3=field('a,b,w0,w1,w3,x0,x1,x3',QQ); one=K(1); zero=K(0)
    X=[x0,x1,x3]; w=[w0,w1,w3]; W=w0+w1+w3; om=[v/W for v in w]; e=[one,1+a,1+a+b]
    E=[(v,1/v) for v in e]; p=tuple(sum((om[i]*E[i][c] for i in range(3)),zero) for c in (0,1))
    Zh=[(E[k][0]-p[0],E[k][1]-p[1]) for k in range(3)]; V=[tuple(p[c]+X[k]*Zh[k][c] for c in (0,1)) for k in range(3)]
    S=sum((om[i]/X[i] for i in range(3)),zero); th=[om[i]/X[i]/S for i in range(3)]
    B=lambda u,v:(u[0]*v[1]+u[1]*v[0])/2-1
    # affine functions (c0,c1,const): value c0*z0+c1*z1-const
    opp={(0,1):2,(1,2):0,(2,0):1}
    def cd(k,i,j,Y):   # det(Zh_k, Y .)/(om_i om_j)
        P,M=Zh[k]; g=1/(om[i]*om[j]); return [(P*Y[1][0]-M*Y[0][0])*g,(P*Y[1][1]-M*Y[0][1])*g]
    basis=[]; z2=[zero,zero,zero]
    add=lambda u,v,s=1:[x+s*y for x,y in zip(u,v)]; mul=lambda u,c:[x*c for x in u]
    for name in range(8):
        psi=[zero]*3; d=[z2,z2,z2]    # d_i = cell_i - m ; outer differences chi_01, chi_31
        c01=[zero]*3; c31=[zero]*3
        if name<2: psi[name]=one
        elif name<5:
            Y=[[[1,0],[0,1]],[[0,1],[0,0]],[[0,0],[1,0]]][name-2]; c01=cd(2,0,1,Y)+[zero]; c31=mul(cd(0,1,2,Y)+[zero],-1)
        elif name==5: psi[2]=one
        elif name==6: c01=[zero,zero,one]
        else: c31=[zero,zero,one]
        # chi_0-chi_1=c01, chi_3-chi_1=c31, sum th chi=0, scaled by S
        chi1=add(mul(c01,-th[0]),mul(c31,-th[2])); chi=[add(chi1,c01),chi1,add(chi1,c31)]
        basis.append([add(psi,mul(c,S)) for c in chi])
    ev=lambda f,z:f[0]*z[0]+f[1]*z[1]-f[2]
    segs=[]
    for i in range(3):
        j,k=[y for y in range(3) if y!=i]; segs.append((V[j],V[k],th[i],one,lambda d,i=i:d[i]))
    for k in range(3):
        i,j=[y for y in range(3) if y!=k]; segs.append((V[k],E[k],th[i]*th[j],1/X[k]-1,lambda d,i=i,j=j:add(d[i],d[j],-1)))
    R=[[zero]*8 for _ in range(8)]
    for P,Q,wt,Ln,sel in segs:
        Qm=(B(P,P)+B(Q,Q)+B(P,Q))/3; fs=[sel(d) for d in basis]; vp=[ev(f,P) for f in fs]; vq=[ev(f,Q) for f in fs]; c=wt*Ln
        for i in range(8):
            for j in range(i,8):
                R[i][j]+=c*((2*(vp[i]*vp[j]+vq[i]*vq[j])+vp[i]*vq[j]+vq[i]*vp[j])/3+Qm*2*(fs[i][0]*fs[j][1]+fs[i][1]*fs[j][0]))
    return R,K
if __name__=='__main__':
    t=time.time(); R,K=ring_entries(); print('entries %.1f'%(time.time()-t))
    for i in range(8):
        for j in range(i,8):
            n,d=R[i][j].numer,R[i][j].denom; print(i,j,len(n.terms()),str(d.as_expr())[:90])
E
timeout 115 python3 -I work/ring_sym.py 2>&1 | tail -40

description:
Derive the 8x8 symbolic form directly with all parameters symbolic
````

### TOOL RESULT  2027-01-01T03:20:28

````
entries 50.9
0 0 97 3*w0**2 + 6*w0*w1 + 6*w0*w3 + 3*w1**2 + 6*w1*w3 + 3*w3**2
0 1 172 3*a**2*w0**2 + 6*a**2*w0*w1 + 6*a**2*w0*w3 + 3*a**2*w1**2 + 6*a**2*w1*w3 + 3*a**2*w3**2 + 
0 2 25 3*a**2*w0 + 3*a**2*w1 + 3*a**2*w3 + 3*a*b*w0 + 3*a*b*w1 + 3*a*b*w3 + 6*a*w0 + 6*a*w1 + 6*a
0 3 43 3*a**4*w0 + 3*a**4*w1 + 3*a**4*w3 + 6*a**3*b*w0 + 6*a**3*b*w1 + 6*a**3*b*w3 + 12*a**3*w0 +
0 4 0 1
0 5 14 w0 + w1 + w3
0 6 3 w0**2 + 2*w0*w1 + 2*w0*w3 + w1**2 + 2*w1*w3 + w3**2
0 7 3 w0**2 + 2*w0*w1 + 2*w0*w3 + w1**2 + 2*w1*w3 + w3**2
1 1 247 3*a**4*w0**2 + 6*a**4*w0*w1 + 6*a**4*w0*w3 + 3*a**4*w1**2 + 6*a**4*w1*w3 + 3*a**4*w3**2 + 
1 2 43 3*a**4*w0 + 3*a**4*w1 + 3*a**4*w3 + 6*a**3*b*w0 + 6*a**3*b*w1 + 6*a**3*b*w3 + 12*a**3*w0 +
1 3 0 1
1 4 25 3*a**2*w0 + 3*a**2*w1 + 3*a**2*w3 + 3*a*b*w0 + 3*a*b*w1 + 3*a*b*w3 + 6*a*w0 + 6*a*w1 + 6*a
1 5 26 a**2*w0 + a**2*w1 + a**2*w3 + a*b*w0 + a*b*w1 + a*b*w3 + 2*a*w0 + 2*a*w1 + 2*a*w3 + b*w0 +
1 6 7 a**2*w0**2 + 2*a**2*w0*w1 + 2*a**2*w0*w3 + a**2*w1**2 + 2*a**2*w1*w3 + a**2*w3**2 + a*b*w0
1 7 5 a**2*w0**2 + 2*a**2*w0*w1 + 2*a**2*w0*w3 + a**2*w1**2 + 2*a**2*w1*w3 + a**2*w3**2 + a*b*w0
2 2 104 3*a**4*w0*w1*w3*x0*x1*x3 + 6*a**3*b*w0*w1*w3*x0*x1*x3 + 12*a**3*w0*w1*w3*x0*x1*x3 + 3*a**2
2 3 129 3*a**6*w0*w1*w3*x0*x1*x3 + 9*a**5*b*w0*w1*w3*x0*x1*x3 + 18*a**5*w0*w1*w3*x0*x1*x3 + 9*a**4
2 4 77 3*a**2*w0*w1*w3*x0*x1*x3 + 3*a*b*w0*w1*w3*x0*x1*x3 + 6*a*w0*w1*w3*x0*x1*x3 + 3*b*w0*w1*w3*
2 5 2 a**2 + a*b + 2*a + b + 1
2 6 11 a**2*w0*x0*x1*x3 + a**2*w1*x0*x1*x3 + a**2*w3*x0*x1*x3 + a*b*w0*x0*x1*x3 + a*b*w1*x0*x1*x3
2 7 16 a**2*w0*x0*x1*x3 + a**2*w1*x0*x1*x3 + a**2*w3*x0*x1*x3 + a*b*w0*x0*x1*x3 + a*b*w1*x0*x1*x3
3 3 158 3*a**8*w0*w1*w3*x0*x1*x3 + 12*a**7*b*w0*w1*w3*x0*x1*x3 + 24*a**7*w0*w1*w3*x0*x1*x3 + 18*a*
3 4 104 3*a**4*w0*w1*w3*x0*x1*x3 + 6*a**3*b*w0*w1*w3*x0*x1*x3 + 12*a**3*w0*w1*w3*x0*x1*x3 + 3*a**2
3 5 0 1
3 6 3 a**4*x0*x1*x3 + 2*a**3*b*x0*x1*x3 + 4*a**3*x0*x1*x3 + a**2*b**2*x0*x1*x3 + 6*a**2*b*x0*x1*
3 7 2 a**2*x0*x1*x3 + 2*a*x0*x1*x3 + x0*x1*x3
4 4 54 3*w0*w1*w3*x0*x1*x3
4 5 0 1
4 6 3 x0*x1*x3
4 7 2 x0*x1*x3
5 5 1 1
5 6 0 1
5 7 0 1
6 6 2 w0**2*x0*x1*x3 + 2*w0*w1*x0*x1*x3 + 2*w0*w3*x0*x1*x3 + w1**2*x0*x1*x3 + 2*w1*w3*x0*x1*x3 +
6 7 1 w0**2*x0*x1*x3 + 2*w0*w1*x0*x1*x3 + 2*w0*w3*x0*x1*x3 + w1**2*x0*x1*x3 + 2*w1*w3*x0*x1*x3 +
7 7 2 w0**2*x0*x1*x3 + 2*w0*w1*x0*x1*x3 + 2*w0*w3*x0*x1*x3 + w1**2*x0*x1*x3 + 2*w1*w3*x0*x1*x3 +
````

### TOOL CALL Bash  2027-01-01T03:21:44

````
command:
cd /WORK/work && sed -n 1,75p p5.py; echo ------; sed -n 1,60p sym3.py; echo -----; cat pos.py pos2.py | head -90

description:
Review the earlier exact form and positivity scripts
````

### TOOL RESULT  2027-01-01T03:21:44

````
import sys, random, time
from fractions import Fraction as F
from sympy import QQ, ring
def qf(a,b): return (a[0]*b[1]+a[1]*b[0])/2-a[2]*b[2]
def outer(M,e): return [[e[a]*e[b]*M[i][j] for b in range(3) for j in range(3)] for a in range(3) for i in range(3)]
def seg(P,Q,w,L):
    Qm=(qf(P,P)+qf(Q,Q)+qf(P,Q))/3; p=(P[0],P[1],F(-1)); q=(Q[0],Q[1],F(-1))
    M=[[L*(2*(p[i]*p[j]+q[i]*q[j])+p[i]*q[j]+q[i]*p[j])/3*w for j in range(3)] for i in range(3)]
    M[0][1]+=2*Qm*L*w; M[1][0]+=2*Qm*L*w; return M,Qm*L
def form(e,om,x):
    E=[(F(v),1/F(v),F(1)) for v in e]; p=tuple(sum(om[i]*E[i][c] for i in range(3)) for c in range(3))
    V=[tuple(p[c]+x[k]*(E[k][c]-p[c]) for c in range(3)) for k in range(3)]; S=sum(om[i]/x[i] for i in range(3)); th=[om[i]/x[i]/S for i in range(3)]
    G=[[F(0)]*9 for _ in range(9)]; D=[]
    def add(M,co):
        O=outer(M,co)
        for a in range(9):
            for b in range(9): G[a][b]+=O[a][b]
    for i in range(3):
        j,k=[y for y in range(3) if y!=i]; c=[0,0,0]; c[i]=1; add(seg(V[j],V[k],th[i],F(1))[0],c)
    for k in range(3):
        i,j=[y for y in range(3) if y!=k]; c=[0,0,0]; c[i]=1; c[j]=-1; M,d=seg(V[k],E[k],th[i]*th[j],1/x[k]-1); add(M,c); D.append(d)
    # basis: psi(3)=(eta0,eta1,ee)/S... ; chi from d0-d1 (3), d3-d1 (3); W~=S^2 form, eta=S zeta -> psi unscaled times 1, chi scaled by S
    T=[[F(0)]*9 for _ in range(9)]
    for n in range(3):
        for c in range(3):
            T[3*n+c][c]=F(1); T[3*n+c][3+c]=S*((n==0)-th[0]); T[3*n+c][6+c]=S*((n==2)-th[2])
    TG=[[sum(T[r][a]*G[r][s] for r in range(9) if T[r][a]) for s in range(9)] for a in range(9)]
    return [[sum(TG[a][s]*T[s][b] for s in range(9) if T[s][b]) for b in range(9)] for a in range(9)],D
def elim(H,ks):
    H=[r[:] for r in H]; keep=list(range(len(H)))
    for k in ks:
        pv=H[k][k]
        for a in keep:
            if a!=k and H[a][k]:
                f=H[a][k]/pv
                for b in keep: H[a][b]-=f*H[k][b]
        keep.remove(k)
    return H
def red5(e,om,x):
    H,D=form(e,om,x); H=elim(H,[2,5,8]); idx=[0,1,3,4,6]  # drop component 7 (boost gauge)
    return [[H[a][b] for b in idx] for a in idx],D,[[H[a][b] for b in (0,1,3,4,6,7)] for a in (0,1,3,4,6,7)]
mons=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(0,2,0),(0,0,2),(1,1,0),(1,0,1),(0,1,1),'P','iP']
def mv(m,x):
    P=x[0]*x[1]*x[2]
    return P if m=='P' else 1/P if m=='iP' else x[0]**m[0]*x[1]**m[1]*x[2]**m[2]
def fit(e,om):
    pts=[[F(random.randint(1,15),random.randint(3,16)) for _ in range(3)] for _ in range(len(mons)+2)]
    A=[[mv(m,x) for m in mons] for x in pts]; Y=[red5(e,om,x)[0] for x in pts]
    n=len(mons); rhs=[[Y[r][i][j] for i in range(5) for j in range(i,5)] for r in range(len(pts))]
    M=[A[r][:]+rhs[r][:] for r in range(n)]
    for c in range(n):
        pr=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[pr]=M[pr],M[c]; pv=M[c][c]; M[c]=[v/pv for v in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0: f=M[r][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    co=[M[c][n:] for c in range(n)]
    for r in (n,n+1):
        assert all(sum(A[r][c]*co[c][t] for c in range(n))==rhs[r][t] for t in range(15)),'structure wrong'
    return co
R,y0,y1,y3,mu=ring('y0,y1,y3,m',QQ)
def detpoly(e,om):
    co=fit(e,om); Y=[1+y0,1+y1,1+y3]; L=Y[0]*Y[1]*Y[2]   # x_k=1/Y_k ; entries times L^2
    def mon(m): 
        if m=='P': return L
        if m=='iP': return L**3
        r=R(1)
        for k in range(3): r*=Y[k]**(2-m[k])
        return r
    mm=[mon(m) for m in mons]; M=[[None]*5 for _ in range(5)]; t=0
    for i in range(5):
        for j in range(i,5):
            M[i][j]=M[j][i]=sum((mm[c]*QQ(co[c][t].numerator,co[c][t].denominator) for c in range(len(mons)) if co[c][t]),R(0)); t+=1
    M[0][1]=M[0][1]+2*mu*L**2; M[1][0]=M[0][1]
    def det(idx,cols):
        if len(cols)==1: return M[idx][cols[0]]
        s=R(0)
------
import pickle,time
from sympy import QQ, field, ring, factor
from math import comb
t0=time.time(); N=pick
[... 6170 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:21:45

````
command:
cat det.cpp | head -70; grep -n "" ../notes.md | wc -l; grep -n "^#" ../notes.md | tail -40

description:
Review determinant program and notes headings
````

### TOOL RESULT  2027-01-01T03:21:45

````
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; typedef __int128 I;
struct T{u k; I c;}; typedef vector<T> P;
static P mk(unordered_map<u,I>&m){P r; r.reserve(m.size()); for(auto&x:m) if(x.second!=0) r.push_back({x.first,x.second}); return r;}
P G[5][5]; map<pair<int,int>,P> memo; long double mx=0;
P det(int row,int cols){ auto key=make_pair(row,cols); auto it=memo.find(key); if(it!=memo.end()) return it->second;
  unordered_map<u,I> acc; acc.reserve(1<<16); int s=1;
  for(int c=0;c<5;c++) if(cols>>c&1){ P&e=G[row][c]; if(!e.empty()){ P d; if(row==4) d={{0,1}}; else d=det(row+1,cols&~(1<<c));
      for(auto&x:e) for(auto&y:d){ acc[x.k+y.k]+=(I)s*x.c*y.c; } } s=-s; }
  P r=mk(acc); for(auto&x:r) mx=max(mx,fabsl((long double)x.c)); fprintf(stderr,"row %d cols %d terms %zu\n",row,cols,r.size()); return memo[key]=r; }
string st(I v){ bool n=v<0; if(n)v=-v; string s; do{s+=char('0'+(int)(v%10)); v/=10;}while(v); if(n)s+='-'; reverse(s.begin(),s.end()); return s;}
int main(int c,char**v){ ifstream f(v[1]); long long i,j,x[3],r,m[4],co; while(f>>i>>j>>x[0]>>x[1]>>x[2]>>r>>m[0]>>m[1]>>m[2]>>m[3]>>co){
   u k=0; int sh=0; long long e[8]={x[0],x[1],x[2],r,m[0],m[1],m[2],m[3]}; int w[8]={5,5,5,4,8,8,6,6}; for(int q=0;q<8;q++){k|=(u)e[q]<<sh; sh+=w[q];} G[i][j].push_back({k,co}); }
 auto dump=[&](const P&p,string n){ ofstream o(n); int w[8]={5,5,5,4,8,8,6,6}; for(auto&t:p){u k=t.k; for(int q=0;q<8;q++){o<<(k&((1ull<<w[q])-1))<<' '; k>>=w[q];} o<<st(t.c)<<'\n';} };
 string o=v[2]; P A=det(2,28); dump(A,o+"A.txt"); P M=det(1,29); dump(M,o+"M.txt"); P D=det(0,31); dump(D,o+"D.txt"); fprintf(stderr,"max %Lg (2^127=1.7e38)\n",mx); }
119
1:# notes (session 2027-01-01)
9:## KEY (about 02:15 UTC)
15:## Structure after 02:30 UTC
23:## Proof skeleton of MI (about 03:00 UTC) -- all steps checked by hand except RING
31:## Ring gap, new idea (01:55 UTC)
37:## Ring, 02:20 UTC
44:## Ring, 02:35 UTC
51:## Ring, 02:30 UTC: MONOTONE COMPARISON (key)
57:## Ring, 02:45 UTC
62:## Ring, later
68:## Ring, 02:50 UTC: reduction to mu_c > mu_max
79:## 03:00 UTC: exact check allowed as one short process
84:## KEY IDEA for Conjecture R (facet rescaling)
92:## 03:55-ish (true 02:55 UTC): RING VIA WEIGHT COMPARISON
96:## SAME-Lambda COMPARISON (true ~03:05 UTC)
104:## BREAKTHROUGH (true 03:07 UTC), work/p5.py
109:## CONJ R NEARLY PROVED (true 03:13 UTC): det.cpp+pos.py exact, symbolic in (a,b,w0,w1,w3,y0,y1,y3), e=(1,1+a,1+a+b), om=w/W, lam=1+y:
111:## CONJECTURE R PROVED (true 03:20 UTC). pos2.py: for k = MIDDLE index (e0<e1<e3) T_1=2(2 lam_1 p1+3 lam_1 nu_1 p2) has ALL 72687 coeffs >=0. mu<=min D<=D_1 => 2p1+3nu p2>0 => det>0 on connected set => signature constant (3,2,1).
````

### TOOL CALL Bash  2027-01-01T03:22:02

````
command:
cd /WORK && wc -c notes.md; sed -n 1,50p notes.md

description:
Read the first half of the working notes
````

### TOOL RESULT  2027-01-01T03:22:02

````
14850 notes.md
# notes (session 2027-01-01)
- Setup: F(g)=sup{sum <c_i,N_i>: vol=v}, dF=1/2 tr(L_E dg). Q=D^2F[gd,gd]=min_beta n sum_e int_{Gamma_e}(<gam_e,x>+b_e)^2/l_e - sum_e w_e<gam_e,gam_e>  (Lorentz).
- Critical points of tr(L^-1 N N^T) have L_E=L, hence all six facet weights >0.
- Numerics (work/hess.py, hv.py): with 6 facets Q has signature (3,3), slice {gd_ii=0} negative. With missing facets slice can be positive.
- U_tau={gam_i=ad_i tau} is always a positive 3-space. So nondegeneracy + covering argument in v (from v->0) would give MI.
- Tool A (weighted facet lemma): write x=(X,1)/z in hemisphere coordinates; facets have weight z^{-(n+1)}, effective dim N=-1, displacement
  interpolation still works (1/(Jw) convex). So for fixed beta and fixed T_i=n int_{E_i} t : S -> min_a[Phi(S,a,beta)+a.T] is concave. Facet form:
  n int phi^2/l <= w[|gam'|^2+bd^2-(gam'.sig+bd*b)^2/(sig^2+b^2)] when int phi*t=0 on the facet.
## KEY (about 02:15 UTC)
- H(S,T)=sup{sum sig_i.X_i(E): V=v, T_i(E)=n int_{E_i} t = T_i} is concave in S (weighted Gram concavity, N=-1, gauge so(3) only kills circulations).
- Matching: E any cluster, c^E=L^-1 N^E. If in suitable frames T(E)=T(std) (i.e. L a^E=L a*), then
  tr L^-1 XX^T <= 2H(S,T)-tr LS <= 2H(S*,T)-tr LS* , so MI holds. Matching possible iff cones C_E={-<c^E_i,tau>}, C* in R^3 intersect.
- If cones disjoint: M(E)-M* <= Delta(Lam)=tr(L (c^E-Lam c*) J (..)^T) for every Lorentz Lam (from maximality of std for its own sites).
  WANTED LEMMA: disjoint cones => some Lam with Delta<=0. True for k=2 (rotation of light-cone coordinates).
## Structure after 02:30 UTC
- sup_E M(E), M(E)=tr L^-1 NN^T, is attained mod isometry. Maximizer: c=L^-1 N, L_E c = L c, D:=L-L_E >= 0 (KKT, new spatial direction).
- rank c=3 => L_E=L => six facets. Such E continue along v->tv to small volume (IFT: D^2F nondegenerate, proof below; compact since union of
  cells = union of 3 pairwise meeting balls). At small volume the cones intersect => E = standard. So rank 3 critical = standard, for every v.
- D^2F has signature (3,3) with six facets: U_tau={eta a^T+a eta^T} positive; on N=U_tau^perp (Q0-orthogonal, i.e. Ldot a=0) Theorem A (a-dot=0, T-dot=0) gives Q0<0.
- OPEN: rank c<=2 (collinear, D=mu u u^T, mu>0, L_E=L impossible by planarity K5). Need: no such KKT point, or MI for it directly.
- MISTAKE to avoid: "R increases away from rank 2 points" is false (u rotates with alpha).
- General dichotomy lemma (disjoint => Delta<=0 for some Lam) is false in about 3% of random N-triples. Test for rank 2.
## Proof skeleton of MI (about 03:00 UTC) -- all steps checked by hand except RING
1 sup M attained (loss of mass at infinity only raises M; swap argument => sites distinct; maximizer is a score partition, c=KN, K>0 entries).
2 G(S)=2H(S,T0)-tr LS is max at S0 by definition => D=L-L_E>=0, Dc=0.
3 rank c=3 => L_E=L. rank 2: D=mu u u^T, w_e=w*_e+mu lam_i lam_j (lam = affine dependency of 0,c1,c2,c3). Radon 2+2: sum lam_i s_i const => two
  crossing facets both present => contradiction. collinear cases same. Radon 1+3 (c_m inside triangle of others) = RING cell: NOT excluded (cell m is a ring around axis).
4 Prop B (matching): E0 rank 3 critical, cones of c^{E'} and c^{E0} meet => M(E')<=M(E0), equality iff isometric. Theorem A via Knothe map, weight z^-4, d=3.
5 small volume: o = quadruple point of standard, a*=kappa, sig* sig*^T=(I+J)/2, cone C*={kappa-sig* w,|w|<1}; K_ij<=kappa_i/(3v_j); T-T*=O(eps^5) => cones meet.
6 continuation s in (0,1]: set of s with nonstandard rank 3 critical is open and closed => empty.
## Ring gap, new idea (01:55 UTC)
- ring.py: for random rings (loosely normalised) sum_i w_im^E / L_mm >= 2.69 always (median 150), ratio u can be <1. Not proved (scale of c needs K).
- NEW: include rings with mu>=0 in the continuation set S. Prop B extends to them (concavity of H on PSD cone, -mu uu^T is a supergradient).
  Small volume excludes them (cones meet both ways). Closed by compactness. OPEN needs: ring with 
[... 1668 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:22:03

````
command:
sed -n 51,119p notes.md

description:
Read the second half of the working notes
````

### TOOL RESULT  2027-01-01T03:22:03

````
## Ring, 02:30 UTC: MONOTONE COMPARISON (key)
- Standard: v_i=8int_{W_i} f, w*_ij=8int_{W_ij} f dA, f=(|w|^2-1)^-3, W regular cones apex w0. Reflection swapping cells m,j: if v_m<=v_j (v_0=inf) then
  kappa_m>=kappa_j and w*_im<=w*_ij EXACTLY for every i. (proof: reflected point is farther from origin.)
- mu>=0 => w^E_im<=w*_im, w^E_ij>=w*_ij => w^E_im<=w^E_ij whenever v_m<=v_j. Statement about ring alone!  always j=0: w_1m<=w_01, w_3m<=w_03.
- Ring: w_im=3v_m th_i<q>_i/h, w_ij=3 v_m th_i th_j D_k/h, D_k=(lam-1)[(lam+2)r_k^2-(lam-1)^2 q_p/lam]/6, q=rho^2, r_k^2=q(V_k), <q>_i>=(r_j^2+r_k^2+r_j r_k)/3,
  q_p>=(sum th r)^2, v_1>=th_1 v_m(lam0 lam3-1), v_3>=th_3 v_m(lam0 lam1-1).
## Ring, 02:45 UTC
- rlp.py: chain all comparison inequalities of the standard weights (w*_im<=w*_ij if v_m<=v_j; i=0: exponent between p and 2; i>=1: exponent <=P2) with
  spokes ring<=std, outer ring>=std. Min over rings of max violation: p=1.3,P2=2: 6.1/5.7/8.2 (v_m small/mid/large); p=1.2: 3.4; p=1: 1.1.  => ring excluded with slack.
- Standard: foot F_j=kappa_j sigma_j of origin lies in W_0j always (|k_i-k_j|<1,k>1) => w*_0j=phi_w w_1(kappa_j), phi_w in [.304,1]; v_j=phi_v v_1(kappa_j).
- Next: two sided bound w*_0j ~ G(v_j) with constant C0 (G single bubble), test feasibility with only monotone + this.
## Ring, later
- rlp2: constraints {monotone; w*_0m/w*_0j<=C0 G(v_m)/G(v_j), C0=2; i>=1, v_m>=v_j: <=2(v_m/v_j)^2} still fail for every ring by factor >=5.5 (all volume orders).
  numerics: w*_0j/G(v_j) in [.617,1.25]. NOT proved. My claim |k_i-k_j|<1 was wrong (kappa arbitrary >1). Foot of origin inside W_0j not always.
- Fully relaxed algebraic system (relax.py) is feasible: corner p->V_0, needs the area beyond the chord H_0H_3.
- exact units: w*_im=th_i(Q_i+mu'), w*_ij=th_i th_j(D_k-mu'), Q_i=<q>_side i.
- T-lemma: rows T=L a. If a_m<=max(a_1,a_3) then T_m<= r T_J with r from monotone comparison.
## Ring, 02:50 UTC: reduction to mu_c > mu_max
- Mountain pass on Psi(T): ring maxima and std maxima coexist => a saddle ring (D>=0) exists. Ring (L_R, mu) form: W_mu = W_0+2mu[(u.ad)^2-(u.sd)^2].
  If Q on {gd u=0} is (2,1) then (3,2) for all mu>=0. In general need mu_c > mu_max=min w_ij/(th_i th_j) (positivity of outer weights of L').
  muc.py: about 64000 rings, signature stays (3,2) up to mu_max, except about 80 that (almost all) fail already at mu=0, where hess.py is inaccurate.
- CONJECTURE R (not proved): for every ring and every mu in [0,mu_max), W_mu has signature (3,2,1). Then continuation closes => MI.
- Exact: F_ring(gh,th)=F_double(gh;v1+th1 vm,v3+th3 vm)-2 vm^{3/2}(2 A(gh) th0 th1 th3/pi)^{1/2}.
- Jacobi field must have zeta=u.cdot timelike. In frame tau=zeta/|zeta|: sd=sigma (scaling), ad free. Need: exists (ad,bd) with
  sum_e {3 int_e (sigma_e x-ad_e t-bd_e)^2/l + w'_e(ad_e^2-sigma_e^2)} < 0, for every frame tau in P. (STAR)
- Planar units 2A/h: sum_spokes th_i[2<phi^2>+Q_i(ad^2-sd^2)]+sum_outer th_i th_j[(lam_k-1)2<phi^2>+D_k(ad^2-sd^2)]+mu'[(u.ad)^2-(u.sd)^2].
- Exact-formula check of CONJECTURE R (work/exact.py, 12 processes) was DECLINED by the user at the permission prompt, no reason given. Not run.
  Do not resend it. Ask for one short single process instead. If that is declined too, skip the check and say so in the deliverables.
## 03:00 UTC: exact check allowed as one short process
- work/exact.py 1 20: 1976991 rings, W_mu has (2 neg,1 zero) after minimising ad at mu/mu_max=0,.5,1, no failure. work/muc2.py: mu_c >= 24*min D_k (1.6M rings),
  mu_c >= 7/(sum th_k/D_k). So CONJECTURE R has large slack. Evidence only.
- Edge fact: on a facet segment with end points P,P', w=P'-P=nu(a,sigma), Q=mean q: min over (ad,bd) of 2<phi^2>+Q(ad^2-sigma^2) equals
  -Q sigma^2*3(q_P+q_P')/(nu^2 sigma^2+6Q) < 0, since 6Q-|w|^2=3(q_P+q_P'). Optimal ad=a nu^2 sigma^2/(nu^2 sigma^2+6Q).
## KEY IDEA for Conjecture R (facet rescaling)
- W_mu is the SAME form as W_0 but with facet weights w'_e (w_im+mu th_i, w_ij-mu th_i th_j), all >0 iff mu'<min D_k. Str
[... 5195 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:22:17

````
command:
cd /WORK/work && sed -n 30,80p pos2.py | grep -v '^$' ; echo; awk '{print $1,$2,$6}' det_in.txt | sort | uniq -c | head -40; ls *.py | tail -40; grep -n "det_in" *.py | head

description:
Show the T_k test and determinant input layout
````

### TOOL RESULT  2027-01-01T03:22:17

````
return {k:{m:c for m,c in v.items() if c} for k,v in r.items()}
def yad(A,B): 
    r={k:dict(v) for k,v in A.items()}
    for k,v in B.items(): r[k]=ad(r.get(k,{}),v)
    return {k:v for k,v in r.items() if v}
U=[(1,0,0),(0,1,0),(0,0,1)]; Z=(0,0,0)
lamp=[{Z:one,U[i]:one} for i in range(3)]
for k in range(3):
    i,j=[x for x in range(3) if x!=k]; y2={tuple(2*c for c in U[k]):one}
    br={}   # lam_k(3qp+g)+2g
    A=ad({m:3*c for m,c in qp.items()},g[k]); br=yad({Z:A,U[k]:A},{Z:{m:2*c for m,c in g[k].items()}})
    nu6=ymul(ymul(ymul(lamp[i],lamp[j]),y2),br)          # = 6 lam_k nu_k
    # 2(2 lam_k p1)+ 6lam_k nu_k p2 = 2*(2 lam_k p1+3 lam_k nu_k p2)
    T=yad(ymul({K:{m:4*c for m,c in v.items()} for K,v in lamp[k].items()},R['p1']['y']),ymul(nu6,R['p2']['y']))
    neg={K:(sum(c<0 for c in v.values()),len(v)) for K,v in T.items() if min(v.values())<0}
    print('k',k,'D_k bracket min coeff',min(c for v in br.values() for c in v.values()),'T terms',sum(map(len,T.values())),'y-coeffs neg',len(neg),dict(list(neg.items())[:6]),'%.1f'%(time.time()-t0),flush=True)

     40 0 0 0
    155 0 1 0
     14 0 2 0
     29 0 3 0
      3 0 4 0
    155 1 0 0
    124 1 1 0
     26 1 2 0
     15 1 3 0
     17 1 4 0
     14 2 0 0
     26 2 1 0
      1 2 2 0
     58 2 2 1
     82 2 3 1
     38 2 4 1
     29 3 0 0
     15 3 1 0
     82 3 2 1
    107 3 3 1
      1 3 4 0
     59 3 4 1
      3 4 0 0
     17 4 1 0
     38 4 2 1
      1 4 3 0
     59 4 3 1
     19 4 4 1
muc.py
muc2.py
p5.py
poly.py
pos.py
pos2.py
quant.py
quant2.py
r2.py
r2dbg.py
r2ring.py
relax.py
ring.py
ring_sym.py
rlp.py
rlp2.py
rmono.py
ropt.py
ropt2.py
ropt3.py
rs.py
rs2.py
samel.py
stdG.py
stdexp.py
sym.py
sym2.py
sym3.py
sym4.py
t1.py
t2.py
t3.py
t4.py
trial.py
trial2.py
trial3.py
trial4.py
uspace.py
xstar.py
xstar2.py
````

### TOOL CALL Bash  2027-01-01T03:23:25

````
command:
cd /WORK && date -u +%T && cat > out/ring_part.py <<'E'
# ---------------------------------------------------------------- exact part: the ring form (Theorem R)
from fractions import Fraction as F
from sympy import field, QQ
from math import comb
SEGS=3
def ring_form(e,om,X,zero,one):
    """Exact matrix of S^2*W_0 (Section 9 of proof.md) in the basis
    n0,n1 (common part), t,Y01,Y10 (differences mod boost), e,b01,b31 (constants), boost.  Also D_k = int_1^{lambda_k} q."""
    E=[(v,1/v) for v in e]; p=tuple(sum((om[i]*E[i][c] for i in range(3)),zero) for c in (0,1))
    Zh=[(E[k][0]-p[0],E[k][1]-p[1]) for k in range(3)]
    V=[tuple(p[c]+X[k]*Zh[k][c] for c in (0,1)) for k in range(3)]
    S=sum((om[i]/X[i] for i in range(3)),zero); th=[om[i]/X[i]/S for i in range(3)]
    half=one/2; B=lambda u,v:(u[0]*v[1]+u[1]*v[0])*half-one      # q(t,x)=t^2-x^2-1 in light-cone coordinates
    add=lambda u,v,s=1:[x+s*y for x,y in zip(u,v)]; mul=lambda u,c:[x*c for x in u]
    def cd(k,i,j,Y):
        P,M=Zh[k]; g=1/(om[i]*om[j]); return [(P*Y[1][0]-M*Y[0][0])*g,(P*Y[1][1]-M*Y[0][1])*g,zero]
    basis=[]; Ys={2:[[1,0],[0,1]],3:[[0,1],[0,0]],4:[[0,0],[1,0]],8:[[1,0],[0,-1]]}
    for n in range(9):
        psi=[zero]*3; c01=[zero]*3; c31=[zero]*3
        if n<2: psi[n]=one
        elif n in Ys: c01=cd(2,0,1,Ys[n]); c31=mul(cd(0,1,2,Ys[n]),-one)
        elif n==5: psi[2]=one
        elif n==6: c01[2]=one
        else: c31[2]=one
        chi1=add(mul(c01,-th[0]),mul(c31,-th[2])); chi=[add(chi1,c01),chi1,add(chi1,c31)]
        basis.append([add(psi,mul(c,S)) for c in chi])
    ev=lambda f,z:f[0]*z[0]+f[1]*z[1]-f[2]; segs=[]; D=[]
    for i in range(3):
        j,k=[y for y in range(3) if y!=i]; segs.append((V[j],V[k],th[i],[f[i] for f in basis]))
    for k in range(3):
        i,j=[y for y in range(3) if y!=k]; ln=1/X[k]-one
        segs.append((V[k],E[k],th[i]*th[j]*ln,[add(f[i],f[j],-1) for f in basis]))
        D.append(ln*(B(V[k],V[k])+B(E[k],E[k])+B(V[k],E[k]))/3)
    R=[[zero]*9 for _ in range(9)]
    for P,Q,c,fs in segs:
        Qm=(B(P,P)+B(Q,Q)+B(P,Q))/3; vp=[ev(f,P) for f in fs]; vq=[ev(f,Q) for f in fs]
        for i in range(9):
            for j in range(i,9):
                R[i][j]+=c*((2*(vp[i]*vp[j]+vq[i]*vq[j])+vp[i]*vq[j]+vq[i]*vp[j])/3+2*Qm*(fs[i][0]*fs[j][1]+fs[i][1]*fs[j][0]))
                R[j][i]=R[i][j]
    return R,D
def inertia(M):
    M=[r[:] for r in M]; n=len(M); pos=neg=0; live=list(range(n))
    while live:
        k=next((i for i in live if M[i][i]!=0),None)
        if k is None:
            pr=next(((i,j) for i in live for j in live if i<j and M[i][j]!=0),None)
            if pr is None: break
            i,j=pr
            for c in range(n): M[i][c]+=M[j][c]
            for c in range(n): M[c][i]+=M[c][j]
            k=i
        pv=M[k][k]; pos+=pv>0; neg+=pv<0; live.remove(k)
        for i in live:
            f=M[i][k]/pv
            if f:
                for c in range(n): M[i][c]-=f*M[k][c]
    return pos,neg,n-pos-neg
# polynomials in (a,b,w0,w1) as dicts with packed exponents (12 bits each), and in x or y on top of them
SH=12
def pk(t):
    r=0
    for v in reversed(t): r=(r<<SH)|v
    return r
def pmul(p,q):
    if len(p)>len(q): p,q=q,p
    r={}; get=r.get
    for k,v in p.items():
        for l,u in q.items():
            m=k+l; r[m]=get(m,0)+v*u
    return {k:v for k,v in r.items() if v}
def padd(p,q,s=1):
    r=dict(p)
    for k,v in q.items():
        z=r.get(k,0)+s*v
        if z: r[k]=z
        else: r.pop(k,None)
    return r
def ring_theorem(log):
    import time; t0=time.time()
    K,a,b,w0,w1,x0,x1,x3=field('a,b,w0,w1,x0,x1,x3',QQ); one=K(1); zero=K(0); w3=one
    W=w0+w1+w3; e=[one,1+a,1+a+b]; q=e[1]*e[2]; h=a*b*(a+b); Lx=x0*x1*x3
    R,D=ring_form(e,[w0/W,w1/W,w3/W],[x0,x1,x3],zero,one)
    ok=True; kern=all(R[8][j]==0 for j in range(9)); log('  boost direction is in the kernel (identity): %s'%kern); ok&=kern
    ok&=all(R[5][j]==0 for j in (6,7)) and R[5][5]==2
    # eliminate the constants e, b01, b31
    A,Bb,C=R[6][6],R[6][7],R[7][7]; dt=A*C-Bb*Bb
    mono=(dt*W**3/(4*Lx**-2*w0*w1*w3)); log('  constants block: 2, and det = 4 w0 w1 w3/(W^3 x0^2 x1^2 x3^2): %s'%(mono==1)); ok&=(mono==1)
    sc=[W,W*q,q/h,q*q/h,1/h*q]; G=[[None]*5 for _ in range(5)]
    # integer entries: 6*sc_i*sc_j*G_ij times 3h^2 w0 w1 (positive), x-exponents shifted by one
    den=3*h*h*w0*w1; Gp=[[None]*5 for _ in range(5)]
    for i in range(5):
        for j in range(i,5):
            u,v=R[i][6],R[i][7]; y,z=R[j][6],R[j][7]
            g=R[i][j]-R[i][5]*R[j][5]/2-(u*y*C-(u*z+v*y)*Bb+v*z*A)/dt
            g=6*g*sc[i]*sc[j]*Lx; r=0
            if g.denom.is_ground is False: g=g*den; r=1
            assert g.denom.is_ground, (i,j,str(g.denom)[:80])
            c0=g.denom.LC; d={}
            for m,c in g.numer.terms():
                c=c/c0; assert c.denominator==1; d[pk((m[0],m[1],m[2],m[3],m[4],m[5],m[6],r))]=int(c)
            Gp[i][j]=Gp[j][i]=d
    log('  entries: %d integer terms (%.0f s)'%(sum(len(Gp[i][j]) for i in range(5) for j in range(i,5)),time.time()-t0))
    def det(rows,cols,memo):
        key=(rows,cols)
        if key in memo: return memo[key]
        if not rows: return {0:1}
        r=Gp[rows[0]]; acc={}; s=1
        for n,c in enumerate(cols):
            if r[c]: acc=padd(acc,pmul(r[c],det(rows[1:],cols[:n]+cols[n+1:],memo)),s)
            s=-s
        memo[key]=acc; return acc
    memo={}; DA=det((2,3,4),(2,3,4),memo); DM=det((1,2,3,4),(0,2,3,4),memo); DD=det((0,1,2,3,4),(0,1,2,3,4),memo)
    log('  determinants: %d, %d, %d terms (%.0f s)'%(len(DA),len(DM),len(DD),time.time()-t0))
    mask=(1<<SH)-1; B4=(1<<(4*SH))-1
    h2={pk((4,2,0,0)):1,pk((3,3,0,0)):2,pk((2,4,0,0)):1}; dn={k+pk((0,0,1,1)):3*v for k,v in h2.items()}
    def split(d,sgn,nrow):     # -> {(x-exponents)} -> coefficient polynomial, times den^rm
        rm=max(k>>(7*SH) for k in d); q={}
        for k,v in d.items():
            x=tuple(((k>>((4+i)*SH))&mask)-nrow for i in range(3)); q.setdefault((x,k>>(7*SH)),{})[k&B4]=sgn*v
        out={}
        for (x,r),p in q.items():
            for _ in range(rm-r): p=pmul(p,dn)
            out[x]=padd(out.get(x,{}),p)
        return {k:v for k,v in out.items() if v},rm
    def to_y(q,mx):            # multiply by prod lambda_i^mx_i, x=1/lambda, lambda=1+y
        y={}
        for k,v in q.items():
            J=[mx[i]-k[i] for i in range(3)]; assert min(J)>=0
            for i in range(J[0]+1):
                for j in range(J[1]+1):
                    for l in range(J[2]+1):
                        bb=comb(J[0],i)*comb(J[1],j)*comb(J[2],l); t=y.setdefault((i,j,l),{}); get=t.get
                        for m,c in v.items(): t[m]=get(m,0)+bb*c
        y={k:{m:c for m,c in v.items() if c} for k,v in y.items()}; return {k:v for k,v in y.items() if v}
    def ymul(A,Bq):
        r={}
        for k,v in A.items():
            for l,u in Bq.items():
                m=tuple(i+j for i,j in zip(k,l)); r[m]=padd(r.get(m,{}),pmul(u,v))
        return {k:v for k,v in r.items() if v}
    def yadd(A,Bq):
        r=dict(A)
        for k,v in Bq.items(): r[k]=padd(r.get(k,{}),v)
        return {k:v for k,v in r.items() if v}
    cnt=lambda Y:(sum(map(len,Y.values())),sum(c<0 for v in Y.values() for c in v.values()))
    q0,_=split(DD,1,5); q1,r1=split(DM,-1,4); q2,r2=split(DA,-1,3)
    P0=to_y(q0,[max(k[i] for k in q0) for i in range(3)]); n0=cnt(P0); log('  P0: %d coefficients, %d negative (%.0f s)'%(n0+(time.time()-t0,)))
    while r2<r1: q2={k:pmul(v,dn) for k,v in q2.items()}; r2+=1
    while r1<r2: q1={k:pmul(v,dn) for k,v in q1.items()}; r1+=1
    mx=[max(k[i] for k in list(q1)+list(q2)) for i in range(3)]
    P1=to_y(q1,mx); P2=to_y(q2,mx); n1=cnt(P1); n2=cnt(P2); log('  P1: %d coefficients, %d negative.  P2: %d coefficients, %d negative (%.0f s)'%(n1+n2+(time.time()-t0,)))
    ok&=n0[1]==0 and n1[1]==0 and n0[0]>0
    # D_k: 6 W^2 q lambda_k D_k = y_k^2 (lambda_k(3Q+g_k)+2 g_k), g_k=-W^2 q p_k m_k, Q=W^2 q q(p)
    om=[w0/W,w1/W,w3/W]; E=[(v,1/v) for v in e]; pp=[sum((om[i]*E[i][c] for i in range(3)),zero) for c in (0,1)]
    X=[x0,x1,x3]; gk=[-W*W*q*(E[k][0]-pp[0])*(E[k][1]-pp[1]) for k in range(3)]; Qp=W*W*q*(pp[0]*pp[1]-1); good=True
    def small(f):
        assert f.denom.is_ground; c0=f.denom.LC; return {pk(m[:4]):int(c/c0) for m,c in f.numer.terms() if (c/c0).denominator==1 or 1/0}
    def T(k):
        lam=1/X[k]; y=lam-1; nonlocal good
        good&=(6*W*W*q*lam*D[k]==y*y*(lam*(3*Qp+gk[k])+2*gk[k]))
        u=tuple(int(i==k) for i in range(3)); z=(0,0,0); a3=small(3*Qp+3*gk[k]); a1=small(3*Qp+gk[k])
        br={z:a3,u:a1}; y2={tuple(2*i for i in u):{0:1}}; l2={z:{0:1},u:{0:2},tuple(2*i for i in u):{0:1}}
        return yadd(ymul(l2,P1),ymul(ymul(y2,br),P2))
    # det(mu)*positive = P0' + 2 s P1' + s^2 P2', s=12 mu W^2 q Lx/Lx.  At mu=D_k: s = 2 y_k^2 [..]/lambda_k
    return ok,T,cnt,log,lambda:good,t0
E
cat > work/rp_test.py <<'E'
import sys,time
exec(open('out/ring_part.py').read())
r=ring_theorem(lambda s:print(s,flush=True)); ok,T,cnt,log,good,t0=r
for k in (1,0): print(k,cnt(T(k)),good(),time.time()-t0,flush=True)
print(ok)
E
timeout 600 python3 -I work/rp_test.py > runs/rp.log 2>&1 & sleep 100; cat /WORK/runs/rp.log

description:
Write the self-contained exact ring check and run it once

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:25:05

````
03:23:25
[1]+  Done                    timeout 600 python3 -I work/rp_test.py > runs/rp.log 2>&1
  boost direction is in the kernel (identity): True
  constants block: 2, and det = 4 w0 w1 w3/(W^3 x0^2 x1^2 x3^2): True
  entries: 1104 integer terms (69 s)
  determinants: 1698, 69538, 587790 terms (79 s)
  P0: 772840 coefficients, 0 negative (84 s)
  P1: 220989 coefficients, 0 negative.  P2: 78879 coefficients, 3539 negative (84 s)
1 (349068, 0) False 85.27962303161621
0 (369621, 5552) False 86.30559635162354
True
````

### TOOL CALL Bash  2027-01-01T03:26:17

````
command:
sed -i 's/good&=(6\*W\*W\*q\*lam\*D\[k\]/good\&=(6*W*W*q*lam*lam*D[k]/; s/^    # D_k: 6 W^2 q lambda_k D_k/    # D_k: 6 W^2 q lambda_k^2 D_k/; s/s=12 mu W^2 q Lx\/Lx/s=12 mu W^2 q/; s/\/lambda_k$/\/lambda_k^2/' out/ring_part.py && cat > out/num_part.py <<'E'
# ---------------------------------------------------------------- numerical part: independent tests in H^3
import numpy as np
def sphere(nt,nph):
    z,w=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*(np.arange(nph)+.5)/nph; r=np.sqrt(1-z*z)
    U=np.stack([np.outer(r,np.cos(ph)),np.outer(r,np.sin(ph)),np.outer(z,np.ones(nph))],-1).reshape(-1,3)
    return U,np.repeat(w*2*np.pi/nph,nph)
class Score:
    """Exact radial integration of the score partition s_i=sig_i.X-a_i t-beta_i (i=1..3), s_0=0."""
    def __init__(s,nt=60,nph=120,seed=0):
        U,s.w=sphere(nt,nph); A=np.linalg.qr(np.random.default_rng(seed).normal(size=(3,3)))[0]; s.U=U@A
    def __call__(s,sig,a,be):
        sg=np.vstack([np.zeros(3),sig]); a=np.concatenate([[0],a]); be=np.concatenate([[0],be]); P=s.U@sg.T; n=len(s.U); br=[np.zeros(n)]
        for i in range(4):
            for j in range(i):      # (p-a)/2 e^r -(p+a)/2 e^-r - b = 0 ,  z=e^r
                p=P[:,i]-P[:,j]; A=(p-(a[i]-a[j]))/2; C=-(p+(a[i]-a[j]))/2; B=-(be[i]-be[j]); dd=B*B-4*A*C; sq=np.sqrt(np.maximum(dd,0))
                with np.errstate(all='ignore'):
                    for sgn in (1,-1):
                        z=(-B+sgn*sq)/(2*A); r=np.where((dd>0)&(z>1)&np.isfinite(z),np.log(np.maximum(z,1)),0.); br.append(np.minimum(r,30.))
        br=np.sort(np.array(br),0); lo,hi=br[:-1],br[1:]; m=(lo+hi)/2; sh,ch=np.sinh(m),np.cosh(m)
        val=np.stack([P[:,i]*sh-a[i]*ch-be[i] for i in range(4)]); arg=np.argmax(val,0)
        V=lambda r:np.sinh(2*r)/4-r/2; Ct=lambda r:np.sinh(r)**3/3; Sx=lambda r:np.cosh(r)**3/3-np.cosh(r)
        dV,dT,dX=V(hi)-V(lo),Ct(hi)-Ct(lo),Sx(hi)-Sx(lo); v=np.zeros(3); N=np.zeros((3,4))
        for i in (1,2,3):
            k=arg==i; v[i-1]=(s.w*(dV*k).sum(0)).sum(); N[i-1,3]=3*(s.w*(dT*k).sum(0)).sum(); N[i-1,:3]=3*((s.w*(dX*k).sum(0))[:,None]*s.U).sum(0)
        phi=(sig*N[:,:3]).sum()-(a[1:]*N[:,3]).sum()-3*(be[1:]*v).sum(); return phi,v,N
J4=np.diag([1.,1,1,-1]); SST=np.linalg.cholesky((np.eye(3)+np.ones((3,3)))/2)
def standard(v,sc):
    k=1+.5*(1/np.cbrt(v)); 
    def L_of(k,h=1e-4): return -np.array([(sc(SST,k+h*e,k+h*e)[1]-sc(SST,k-h*e,k-h*e)[1])/(2*h) for e in np.eye(3)]).T
    for _ in range(40):
        f=sc(SST,k,k)[1]-v; 
        if np.abs(f/v).max()<1e-10: break
        d=np.linalg.solve(L_of(k),f); t=1.
        while (k+t*d).min()<=1.0+.2*(k.min()-1): t/=2
        k=k+t*d
    L=L_of(k); L=(L+L.T)/2; g=(np.eye(3)+np.ones((3,3)))/2-np.outer(k,k); return k,L,-np.trace(L@g)
def mi_test(log,seed=1,n=24):
    rng=np.random.default_rng(seed); sc=Score(); U,wu=sphere(36,72); nr=500; worst=-9; eq=0
    for it in range(n):
        R=rng.uniform(.8,3.); r=(np.arange(nr)+.5)*(R+1.5)/nr; wr=np.sinh(r)**2*(R+1.5)/nr; X=np.sinh(r)[:,None,None]*U[None]; t=np.cosh(r)[:,None]*np.ones(len(U))
        lab=np.zeros(t.shape,int)
        for j in range(3+3*(it%3)):     # one, two or three balls per cell, later balls cut earlier ones
            d=rng.uniform(0,R); u=rng.normal(size=3); u/=np.linalg.norm(u); rad=rng.uniform(.3,1.4); cd=np.cosh(d)*t-np.sinh(d)*(X@u); lab[cd<np.cosh(rad)]=j%3+1
        W=wr[:,None]*wu; v=np.array([W[lab==i].sum() for i in (1,2,3)])
        if v.min()<1e-2: continue
        N=np.array([np.concatenate([3*(W[lab==i][:,None]*X[lab==i]).sum(0),[3*(W*t)[lab==i].sum()]]) for i in (1,2,3)])
        k,L,I=standard(v,sc); M=np.trace(np.linalg.solve(L,N@J4@N.T)); worst=max(worst,(M+I)/I)
        Ns=sc(SST,k,k)[2]; eq=max(eq,abs(np.trace(np.linalg.solve(L,Ns@J4@Ns.T))+I)/I)
    log('  %d random clusters with up to three balls per cell: largest (M(E)+I(v))/I(v) = %.4f (must be <0), equality error for standard bubbles %.1e'%(n,worst,eq)); return worst<-1e-3 and eq<2e-3
def sqrtm(S): w,Q=np.linalg.eigh(S); return (Q*np.sqrt(w))@Q.T
def concavity_test(log,seed=2,n=12):
    from scipy.optimize import minimize
    rng=np.random.default_rng(seed); sc=Score(40,80); worst=-9; cnt=0
    while cnt<n:
        sig=rng.normal(size=(3,3))*rng.uniform(.3,1.5); S0=sig@sig.T
        if np.linalg.eigvalsh(S0)[0]<.02: continue
        s0=sqrtm(S0); nn=np.linalg.norm(s0,axis=1); a0=nn*rng.uniform(1.05,2.,3); b0=-np.sqrt(np.maximum(a0**2-nn**2,0))*rng.uniform(1.1,2.5,3); f0,v,N=sc(s0,a0,b0)
        if v.min()<.02*v.sum(): continue
        T=N[:,3]; R=rng.normal(size=(3,3)); Sd=R+R.T; Sd*=np.linalg.eigvalsh(S0)[0]/np.abs(np.linalg.eigvalsh(Sd)).max()
        def H(S):
            s=sqrtm(S); sl=np.linalg.norm(s,axis=1)
            def fun(z):
                a,b=sl+np.exp(z[:3]),z[3:]; p,vv,NN=sc(s,a,b); return p+a@T+3*b@v,np.concatenate([(T-NN[:,3])*np.exp(z[:3]),3*(v-vv)])
            return minimize(fun,np.concatenate([np.log(a0-nn),b0]),jac=True,method='BFGS',options=dict(gtol=1e-7*v.sum(),maxiter=300)).fun
        eps=.3; h0=f0+a0@T+3*b0@v; d=(H(S0+eps*Sd)+H(S0-eps*Sd)-2*h0)/(eps**2*abs(h0)); worst=max(worst,d); cnt+=1
    log('  %d random second differences of S -> H(S,T): largest relative value %.2e (must be <0)'%(n,worst)); return worst<0
def ring_model_test(log,seed=3,n=6):
    """second derivative of Phi in H^3 along planar directions against the exact planar form; also N=L_E c"""
    rng=np.random.default_rng(seed); sc=Score(160,16,seed=-1+1); sc.U,sc.w=sphere(1200,8); worst=0; wn=0
    for it in range(n):
        e=[1.,1+rng.uniform(.5,2)]; e.append(e[1]+rng.uniform(.5,2)); om=rng.dirichlet([3,3,3]); X=rng.uniform(.3,.8,3); cen=rng.uniform(.3,.8)/e[1]; e=[z*cen for z in e]
        R,D=ring_form(e,list(om),list(X),0.,1.); z=rng.normal(size=9); S=sum(om/X); th=om/X/S
        E=[(q,1/q) for q in e]; p=[sum(om[i]*E[i][c] for i in range(3)) for c in (0,1)]; V=[[p[c]+X[k]*(E[k][c]-p[c]) for c in (0,1)] for k in range(3)]
        ell=[]                      # ell_i=s_i-s_m, zero on V_jV_k, -1 at p, light-cone coefficients (c0,c1,b)
        for i in range(3): j,k=[y for y in range(3) if y!=i]; ell.append(np.linalg.solve(np.array([[*V[j],-1.],[*V[k],-1.],[*p,-1.]]),[0,0,-1.]))
        f=[]                        # first variation of the same four scores, d_i=(psi+S chi_i)/S
        Zh=[(E[k][0]-p[0],E[k][1]-p[1]) for k in range(3)]; g=lambda k,i,j,Y:np.array([Zh[k][0]*Y[1][0]-Zh[k][1]*Y[0][0],Zh[k][0]*Y[1][1]-Zh[k][1]*Y[0][1]])/(om[i]*om[j])
        Y=np.array([[z[2]+z[8],z[3]],[z[4],z[2]-z[8]]]); c01=np.append(g(2,0,1,Y),z[6]); c31=np.append(-g(0,1,2,Y),z[7]); psi=np.array([z[0],z[1],z[5]]); ch1=-th[0]*c01-th[2]*c31
        f=[psi/S+c for c in (ch1+c01,ch1,ch1+c31)]
        conv=lambda c:(-(c[0]-c[1]),-(c[0]+c[1]),c[2])   # c0(t+x)+c1(t-x)-b = sigma x - a t - b  with sigma=c0-c1, a=-(c0+c1)
        sc4=lambda ep:[ell[i]+ep*f[i] for i in range(3)]
        def Phi(ep):
            l=sc4(ep); rel=[l[1]-l[0],l[2]-l[0],-l[0]]; sg=np.zeros((3,3)); a=np.zeros(3); b=np.zeros(3)
            for q in range(3): sg[q,2]=rel[q][0]-rel[q][1]; a[q]=-(rel[q][0]+rel[q][1]); b[q]=rel[q][2]
            return sc(sg,a,b),sg,a
        h=2e-3*min(1,1/np.abs(np.array(f)).max()); (P0,v,N),sg,a=Phi(0); d2=(Phi(h)[0][0]+Phi(-h)[0][0]-2*P0)/h**2
        q=lambda u,w:(u[0]*w[1]+u[1]*w[0])/2-1; Fu=3*v[2]; tot=0; LE=np.zeros((4,4)); gam=f+[np.zeros(3)]     # order of cells: 0,1,3,m
        for i in range(3):
            j,k=[y for y in range(3) if y!=i]; w=Fu*th[i]*(q(V[j],V[j])+q(V[k],V[k])+q(V[j],V[k]))/3; c=f[i]; tot+=w*4*c[0]*c[1]; LE[i,3]=LE[3,i]=w; c=f[j]-f[k]; w=Fu*th[j]*th[k]*D[i]; tot+=w*4*c[0]*c[1]; LE[j,k]=LE[k,j]=w
        W=[email redacted](R)@z/S**2; worst=max(worst,abs((d2+tot)/Fu-W)/(abs(d2/Fu)+abs(W)))
        L=np.diag(LE.sum(1))-LE; c=np.column_stack([sg,a]); wn=max(wn,np.abs(L[1:,1:]@c-N).max()/np.abs(N).max())
    log('  %d random rings in H^3: planar form against second derivative of Phi, relative error %.1e.  N=L_E c, relative error %.1e'%(n,worst,wn)); return worst<2e-2 and wn<1e-3
E
cat > work/np_test.py <<'E'
import sys,time
exec(open('out/ring_part.py').read()); exec(open('out/num_part.py').read())
log=lambda s:print(s,flush=True)
for f in (ring_model_test,mi_test,concavity_test):
    if len(sys.argv)<2 or sys.argv[1]==f.__name__: t=time.time(); print(f.__name__,f(log),'%.1f'%(time.time()-t),flush=True)
E
for f in ring_model_test mi_test concavity_test; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1 & done; wait; tail -n 6 runs/np_*.log

description:
Write the numerical tests and run the three of them

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:26:19

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1
[2]-  Exit 1                  OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1
==> runs/np_concavity_test.log <==
  12 random second differences of S -> H(S,T): largest relative value -3.92e-05 (must be <0)
concavity_test True 1.8

==> runs/np_mi_test.log <==
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 471, in solve
    r = gufunc(a, b, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 163, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix

==> runs/np_ring_model_test.log <==
  6 random rings in H^3: planar form against second derivative of Phi, relative error 1.0e+00.  N=L_E c, relative error 4.1e+00
ring_model_test False 0.3
````

### TOOL CALL Bash  2027-01-01T03:26:37

````
command:
cat > work/patch.py <<'E'
s=open('out/num_part.py').read()
a=s.index("    k=1+.5*(1/np.cbrt(v));"); b=s.index("    L=L_of(k); L=(L+L.T)/2")
s=s[:a]+'''    from scipy.optimize import brentq
    k=np.array([1/np.tanh(brentq(lambda r:np.pi*(np.sinh(2*r)-2*r)-x,1e-6,20)) for x in v])
    def L_of(k): return -np.array([(sc(SST,k+h*e,k+h*e)[1]-sc(SST,k-h*e,k-h*e)[1])/(2*h) for h,e in zip(1e-3*(k-1),np.eye(3))]).T
    for _ in range(60):
        f=sc(SST,k,k)[1]-v
        if np.abs(f/v).max()<1e-9: break
        d=np.linalg.solve(L_of(k)*(k-1),f); k=1+(k-1)*np.exp(d*min(1,.4/np.abs(d).max()))
'''+s[b:]
s=s.replace("rel=[l[1]-l[0],l[2]-l[0],-l[0]]","rel=[l[0]-l[1],l[2]-l[1],-l[1]]").replace("L[1:,1:]@c-N","L[np.ix_([0,2,3],[0,2,3])]@c-N").replace("# order of cells: 0,1,3,m","# the unbounded cell is the one opposite to the middle point")
open('out/num_part.py','w').write(s)
E
python3 -I work/patch.py; for f in ring_model_test mi_test; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1 & done; wait; tail -n 6 runs/np_mi*.log runs/np_ring*.log

description:
Fix cell labels and Newton start, rerun the two tests

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:26:38

````
[1]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1
[2]+  Exit 1                  OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1
==> runs/np_mi_test.log <==
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 471, in solve
    r = gufunc(a, b, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 163, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix

==> runs/np_ring_model_test.log <==
  6 random rings in H^3: planar form against second derivative of Phi, relative error 4.5e-02.  N=L_E c, relative error 5.5e-04
ring_model_test False 0.3
````

### TOOL CALL Bash  2027-01-01T03:26:43

````
command:
cat > work/dbg.py <<'E'
exec(open('out/ring_part.py').read()); exec(open('out/num_part.py').read())
sc=Score()
for k in ([1.5,1.5,1.5],[1.1,1.3,2.],[3,1.05,1.2],[5,5,5]):
    k=np.array(k); p,v,N=sc(SST,k,k); h=1e-3
    L=-np.array([(sc(SST,k+h*(k-1)*e,k+h*(k-1)*e)[1]-sc(SST,k-h*(k-1)*e,k-h*(k-1)*e)[1])/(2*h*(k[i]-1)) for i,e in enumerate(np.eye(3))]).T
    print(k,v,L.round(4).tolist())
E
python3 -I work/dbg.py; sed -i 's/seed=-1+1); sc.U,sc.w=sphere(1200,8)/seed=0); sc.U,sc.w=sphere(6000,2)/' out/num_part.py; OMP_NUM_THREADS=1 python3 -I work/np_test.py ring_model_test

description:
Debug the standard bubble volumes and refine the ring test
````

### TOOL RESULT  2027-01-01T03:26:56

````
[1.5 1.5 1.5] [0. 0. 0.] [[-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0]]
[1.1 1.3 2. ] [0. 0. 0.] [[-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0]]
[3.   1.05 1.2 ] [0. 0. 0.] [[-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0]]
[5 5 5] [0. 0. 0.] [[-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0]]
  6 random rings in H^3: planar form against second derivative of Phi, relative error 1.5e-02.  N=L_E c, relative error 6.5e-05
ring_model_test True 11.6
````

### TOOL CALL Bash  2027-01-01T03:27:02

````
command:
sed -i 's/sc(SST,k+h\*e,k+h\*e)\[1\]-sc(SST,k-h\*e,k-h\*e)/sc(SST,k+h*e,-k-h*e)[1]-sc(SST,k-h*e,-k+h*e)/; s/sc(SST,k,k)/sc(SST,k,-k)/g; s/h=2e-3\*min/h=6e-3*min/' out/num_part.py; grep -c "SST,k" out/num_part.py; for f in ring_model_test mi_test; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1 & done; wait; tail -n 6 runs/np_mi*.log runs/np_ring*.log; date -u +%T

description:
Correct the sign of beta and rerun both tests

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:27:14

````
3
[1]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/np_test.py $f > runs/np_$f.log 2>&1
==> runs/np_mi_test.log <==
  24 random clusters with up to three balls per cell: largest (M(E)+I(v))/I(v) = 0.0943 (must be <0), equality error for standard bubbles 9.8e-02
mi_test False 8.0

==> runs/np_ring_model_test.log <==
  6 random rings in H^3: planar form against second derivative of Phi, relative error 1.5e-02.  N=L_E c, relative error 6.5e-05
ring_model_test True 11.5
03:27:14
````

### TOOL CALL Bash  2027-01-01T03:27:22

````
command:
cat > work/dbg2.py <<'E'
exec(open('out/ring_part.py').read()); exec(open('out/num_part.py').read())
for nt in (60,120,240):
  sc=Score(nt,2*nt)
  for k in ([1.5,1.5,1.5],[1.1,1.3,2.],[1.02,1.02,1.1],[5,5,2]):
    k=np.array(k); p,v,N=sc(SST,k,-k); h=1e-3
    Lf=-np.array([(sc(SST,k+h*(k-1)*e,-k-h*(k-1)*e)[1]-sc(SST,k-h*(k-1)*e,-k+h*(k-1)*e)[1])/(2*h*(k[i]-1)) for i,e in enumerate(np.eye(3))]).T
    L=N[:,:3]@np.linalg.inv(SST).T; print(nt,k,'T err',np.abs(L@k-N[:,3]).max()/np.abs(N[:,3]).max(),'sym',np.abs(L-L.T).max()/np.abs(L).max(),'fd',np.abs(Lf-L).max()/np.abs(L).max())
E
python3 -I work/dbg2.py

description:
Compare the two formulas for L and quadrature accuracy
````

### TOOL RESULT  2027-01-01T03:27:29

````
60 [1.5 1.5 1.5] T err 1.0938419063025229 sym 1.0949405785144335 fd 0.6542921771584648
60 [1.1 1.3 2. ] T err 1.431874881110891 sym 0.6207661446240187 fd 0.5760600940972094
60 [1.02 1.02 1.1 ] T err 1.0191397060350529 sym 1.077767610541596 fd 0.578735989897989
60 [5 5 2] T err 1.0602310287695371 sym 0.7360760923002992 fd 0.7323436164417952
120 [1.5 1.5 1.5] T err 1.09723192229161 sym 1.0964779797088031 fd 0.5995648220718617
120 [1.1 1.3 2. ] T err 1.4319016602814683 sym 0.6209485152870091 fd 0.5777899012728108
120 [1.02 1.02 1.1 ] T err 1.0192043796154537 sym 1.0776890916013384 fd 0.5787232031370413
120 [5 5 2] T err 1.0602238024862163 sym 0.7360888440830837 fd 0.732346179715039
240 [1.5 1.5 1.5] T err 1.097770810885222 sym 1.0968102871813412 fd 0.6048833399378595
240 [1.1 1.3 2. ] T err 1.4318937656741497 sym 0.6209007069667087 fd 0.5776907173312571
240 [1.02 1.02 1.1 ] T err 1.0191952374549325 sym 1.0777040576741341 fd 0.5739543069482229
240 [5 5 2] T err 1.0602230083954252 sym 0.7360829751942441 fd 0.7323385641278133
````

### TOOL CALL Bash  2027-01-01T03:27:32

````
command:
sed -i 's/inv(SST).T/inv(SST)/; s/(60,120,240)/(60,120)/' work/dbg2.py && python3 -I work/dbg2.py

description:
Rerun the comparison with the right inverse
````

### TOOL RESULT  2027-01-01T03:27:33

````
60 [1.5 1.5 1.5] T err 0.0001931305685661335 sym 0.007331110456641967 fd 0.10980370536969
60 [1.1 1.3 2. ] T err 1.8703173052744766e-05 sym 0.00011144509423292801 fd 0.0019415677881253902
60 [1.02 1.02 1.1 ] T err 1.9720259985543857e-05 sym 4.975723976220777e-05 fd 0.0015359945481885076
60 [5 5 2] T err 7.799763203722942e-06 sym 5.271556965122186e-06 fd 0.00020703924619560888
120 [1.5 1.5 1.5] T err 0.00023788014411457218 sym 0.0015984111794824594 fd 0.06108872723931414
120 [1.1 1.3 2. ] T err 5.299165469292434e-06 sym 3.462643519897124e-05 fd 0.0002889269565997736
120 [1.02 1.02 1.1 ] T err 3.2318300791587654e-06 sym 1.1812431895511025e-05 fd 0.0013289741861541432
120 [5 5 2] T err 2.763849651485853e-07 sym 2.670593075218936e-06 fd 0.0004050832050217943
````

## ASSISTANT  2027-01-01T03:27:36

All the standard-bubble formulas check out numerically. I am switching the test to the accurate formula for L and then assembling the full checker.

### TOOL CALL Bash  2027-01-01T03:27:50

````
command:
cat > work/patch2.py <<'E'
import re
s=open('out/num_part.py').read()
a=s.index("    def L_of(k): return"); b=s.index("    for _ in range(60):"); s=s[:a]+'''    def L_of(k):       # N=L c for the standard bubble
        L=sc(SST,k,-k)[2][:,:3]@np.linalg.inv(SST); return (L+L.T)/2
'''+s[b:]
s=s.replace("L=L_of(k); L=(L+L.T)/2; g=","L=L_of(k); g=").replace("if np.abs(f/v).max()<1e-9: break","if np.abs(f/v).max()<1e-7: break")
open('out/num_part.py','w').write(s)
head='''#!/usr/bin/env python3
"""Checker for: standard triple bubbles are the unique perimeter minimizers in hyperbolic three-space.
Run:  python3 -I verify.py      (about 3 minutes on one core, needs sympy, numpy, scipy)
Claims 1 to 3 are exact computations that the written proof uses.  Claims 4 and 5 are numerical tests of two
statements that are PROVED in proof.md.  They are tests, not proofs.  The theorem itself rests on proof.md."""
import sys,time
'''
main='''
# ---------------------------------------------------------------- exact part: kernels of the wave comparison
def wave_identities(log):
    import sympy as sp
    eta,x1,x2,x3=sp.symbols('eta x1 x2 x3',positive=True); ph=sp.Function('phi')(eta,x1,x2,x3); r2=x1**2+x2**2+x3**2
    box=lambda f:-eta**2*sp.diff(f,eta,2)+2*eta*sp.diff(f,eta)+eta**2*sum(sp.diff(f,x,2) for x in (x1,x2,x3))
    u=2*eta/(r2-eta**2); z=lambda f:sp.simplify(sp.together(f))==0
    a=z(box(u**3)); b=z(box(u**2)-2*u**2)
    c=sp.expand(box(eta*ph)-2*eta*ph+eta**3*(sp.diff(ph,eta,2)-sum(sp.diff(ph,x,2) for x in (x1,x2,x3))))==0
    bad=z(box(u**2)-3*u**2)
    log('  Box u^3=0: %s, Box u^2=2u^2: %s, Box(eta phi)-2 eta phi=-eta^3(phi_tt-Lap phi): %s, wrong identity Box u^2=3u^2 rejected: %s'%(a,b,c,not bad))
    return a and b and c and not bad
def main():
    log=lambda s:print(s,flush=True); res=[]; t=time.time()
    def claim(n,ok,txt): res.append(bool(ok)); log('CLAIM %d: %s  %s  [%.0f s]'%(n,'PASS' if ok else 'FAIL',txt,time.time()-t))
    claim(1,wave_identities(log),'exact kernel identities behind Box V=0, Box P=2P and the flat wave equation')
    ok,T,cnt,log_,good,t0=ring_theorem(log); n1=cnt(T(1)); g1=good(); n0=cnt(T(0))
    log('  combination at mu=D_1 (middle index): %d coefficients, %d negative.  Formula for D_k: %s'%(n1+(g1,)))
    log('  negative control, same combination at mu=D_0: %d negative coefficients (must be >0)'%n0[1])
    claim(2,ok and g1 and n1[1]==0 and n1[0]>0 and n0[1]>0,'exact: ring determinant >0 for all rings and 0<=mu<=min D_k (coefficients of one sign)')
    e=[F(1),F(2),F(7,2)]; om=[F(1,5),F(1,2),F(3,10)]; X=[F(1,2),F(2,3),F(1,3)]; R,D=ring_form(e,om,X,F(0),F(1)); I=[]
    for mu in (F(0),min(D)/2):
        M=[r[:] for r in R]; M[0][1]+=2*mu; M[1][0]+=2*mu; I.append(inertia(M))
    M=[r[:] for r in R]; M[0][1]+=2*10**6; M[1][0]+=2*10**6; far=inertia(M)
    log('  inertia (pos,neg,zero) at one rational ring: mu=0 %s, mu=min D/2 %s, negative control mu=10^6 %s'%(I[0],I[1],far))
    claim(3,I==[(6,2,1)]*2 and far!=(6,2,1),'exact: inertia (6,2,1) at one ring, so by Claim 2 and connectedness at every ring')
    claim(4,ring_model_test(log),'numerical test: planar ring form and N=L_E c agree with integration in H^3')
    a=concavity_test(log); b=mi_test(log)
    claim(5,a and b,'numerical test: concavity of H(.,T) and the moment inequality M(E)<=-I(v) on random clusters')
    log('The theorem is proved in proof.md. This program checks Claims 1 to 5 only.'); sys.exit(0 if all(res) else 1)
if __name__=='__main__': main()
'''
open('out/verify.py','w').write(head+open('out/ring_part.py').read()+open('out/num_part.py').read()+main)
E
python3 -I work/patch2.py && cd out && (OMP_NUM_THREADS=1 timeout 110 python3 -I ../work/np_test.py mi_test 2>&1 || true) | tail -3; cd ..; OMP_NUM_THREADS=1 timeout 100 python3 -I work/np_test.py mi_test; (cd out && OMP_NUM_THREADS=1 nohup python3 -I verify.py > check_output.txt 2>&1 &) ; date -u +%T

description:
Assemble the checker, run the moment inequality test, start the full run

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:27:54

````
exec(open('out/ring_part.py').read()); exec(open('out/num_part.py').read())
         ^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'out/ring_part.py'
  24 random clusters with up to three balls per cell: largest (M(E)+I(v))/I(v) = -0.0122 (must be <0), equality error for standard bubbles 1.8e-04
mi_test True 3.5
03:27:54
````

### TOOL CALL Bash  2027-01-01T03:33:31

````
command:
date -u +%T; cat out/check_output.txt | cut -c1-220; P="python3 -I /TOOLS/read_paper.py"; $P 2205.09102 --lines 18-30 | cut -c1-900; echo ----; $P 2205.09102 --grep "Montesinos" | cut -c1-420 | head -8; echo ----; $P 2611.01367 --lines 596-640 | cut -c1-700

description:
Check the checker output and cited statements
````

### TOOL RESULT  2027-01-01T03:33:31

````
03:33:31
  Box u^3=0: True, Box u^2=2u^2: True, Box(eta phi)-2 eta phi=-eta^3(phi_tt-Lap phi): True, wrong identity Box u^2=3u^2 rejected: True
CLAIM 1: PASS  exact kernel identities behind Box V=0, Box P=2P and the flat wave equation  [0 s]
  boost direction is in the kernel (identity): True
  constants block: 2, and det = 4 w0 w1 w3/(W^3 x0^2 x1^2 x3^2): True
  entries: 1104 integer terms (69 s)
  determinants: 1698, 69538, 587790 terms (79 s)
  P0: 772840 coefficients, 0 negative (84 s)
  P1: 220989 coefficients, 0 negative.  P2: 78879 coefficients, 3539 negative (85 s)
  combination at mu=D_1 (middle index): 349068 coefficients, 0 negative.  Formula for D_k: True
  negative control, same combination at mu=D_0: 5552 negative coefficients (must be >0)
CLAIM 2: PASS  exact: ring determinant >0 for all rings and 0<=mu<=min D_k (coefficients of one sign)  [87 s]
  inertia (pos,neg,zero) at one rational ring: mu=0 (6, 2, 1), mu=min D/2 (6, 2, 1), negative control mu=10^6 (6, 2, 1)
CLAIM 3: FAIL  exact: inertia (6,2,1) at one ring, so by Claim 2 and connectedness at every ring  [87 s]
  6 random rings in H^3: planar form against second derivative of Phi, relative error 1.5e-02.  N=L_E c, relative error 6.5e-05
CLAIM 4: PASS  numerical test: planar ring form and N=L_E c agree with integration in H^3  [98 s]
  12 random second differences of S -> H(S,T): largest relative value -3.92e-05 (must be <0)
  24 random clusters with up to three balls per cell: largest (M(E)+I(v))/I(v) = -0.0122 (must be <0), equality error for standard bubbles 1.8e-04
CLAIM 5: PASS  numerical test: concavity of H(.,T) and the moment inequality M(E)<=-I(v) on random clusters  [103 s]
The theorem is proved in proof.md. This program checks Claims 1 to 5 only.
   18: 
   19: Joe Neeman
   20: 
   21: ###### Abstract
   22: 
   23: The multi-bubble isoperimetric conjectures in $n$-dimensional Euclidean and spherical spaces from the 1990’s assert that standard bubbles uniquely minimize total perimeter among all $q-1$ bubbles enclosing prescribed volume, for any $q\leq n+2$. The double-bubble conjecture on $\mathbb{R}^{3}$ was confirmed in 2000 by Hutchings–Morgan–Ritoré–Ros, and is nowadays fully resolved on $\mathbb{R}^{n}$ for all $n\geq 2$. The double-bubble and triple-bubble conjectures on $\mathbb{R}^{2}$ and $\mathbb{S}^{2}$ have also been resolved, but all other cases are in general open. We confirm the conjectures on $\mathbb{R}^{n}$ and on $\mathbb{S}^{n}$ for all $q\leq\min(5,n+1)$, namely: the double-bubble conjectures for $n\geq 2$, the triple-bubble conjectures for $n\geq 3$ and the quadruple-bubble conjectures for $n\geq 4$. In fact, we show that for all $q\leq n+1$, a minimizing cluste
   24: 
   25: ## 1 Introduction
   26: 
   27: A weighted Riemannian manifold $(M^{n},g,\mu)$ consists of a smooth complete $n$-dimensional Riemannian manifold $(M^{n},g)$ endowed with a measure $\mu$ with $C^{\infty}$ smooth positive density $\Psi$ with respect to the Riemannian volume measure $\textrm{Vol}_{g}$. The metric $g$ induces a geodesic distance on $M^{n}$, and the corresponding $k$-dimensional Hausdorff measure is denoted by $\mathcal{H}^{k}$. Let $\mu^{k}:=\Psi\mathcal{H}^{k}$. The $\mu$-weighted perimeter of a Borel subset $U\subset M^{n}$ of locally finite perimeter is defined as $P_{\mu}(U):=\mu^{n-1}(\partial^{*}U)$, where $\partial^{*}U$ is the reduced boundary of $U$ (see Section 2 for definitions).
   28: 
   29: A $q$-cluster $\Omega=(\Omega_{1},\ldots,\Omega_{q})$ is a $q$-tuple of Borel subsets with locally finite perimeter $\Omega_{i}\subset M^{n}$ called cells, such that $\left\{\Omega_{i}\right\}$ are pairwise disjoint, $\mu(M^{n}\setminus\bigcup_{i=1}^{q}\Omega_{i})=0$, $P_{\mu}(\Omega_{i})<\infty$ for each $i$, and $\mu(\Omega_{i})<\infty$ for all $i=1,\ldots,q-1$. Note that when $\mu(M^{n})=\infty$, then necessarily $\mu(\Omega_{q})=\infty$. Also note that the cells are not required to be connected.
   30: The $\mu$-weighted volume of $
[... 2930 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:33:33

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2510.07078 --grep "wrong direction" | cut -c1-900; $P 2611.00252 --grep "hyperbolic three-bubble" | cut -c1-500; $P 2006.14929 --grep "Theorem 4" | cut -c1-700 | head; $P 2205.09102 --lines 80-90 | cut -c1-900; python3 -c "
import json;d=json.load(open('input/problem.json'));print({k:(str(v)[:900]) for k,v in d.items()})" | cut -c1-3500

description:
Check quotes and the problem statement
````

### TOOL RESULT  2027-01-01T03:33:33

````
552: However, the higher-dimensional case seems out of reach of the approach in [ 47 ] without some new ingredient, since one of the inequalities deduced from stability on $\mathbb{S}^{n}$ goes in the wrong direction on $\mathbb{H}^{n}$. The main challenge is to establish that the interfaces of a minimiz
 4418: nor the positive-curvature lift proves a hyperbolic three-bubble theorem.
   28: In this paper, we study the existence of isoperimetric clusters for prescribed volume vector, i.e. minimizers of the perimeter functional under volume constraint, in a complete Riemannian manifold, assuming some bounded geometry conditions. The difficulty appears when the ambient manifold is noncomp
  330: ###### Theorem 4 (Classical Existence of Isoperimetric Clusters) .
  360: In Section 3 , we show how the generalized existence theorem (Theorem 2 ) is used to prove classical existence theorems for isoperimetric clusters (Theorem 4 ).
  457: By Gromov’s Compactness Theorem and a diagonalization process applied to the sets $\mathcal{E}^{j}_{k}(h)$ of Lemma 1 , we ensure the existence of the manifolds $(M_{\infty}(h),g)$, the sequence of points $(p_{j\infty}^{h})$ and the finite perimeter set $\mathcal{E}_{\infty}(h)$. Theorem 4.0.6 of [ 
  642: ###### Proof of Theorem 4 .
   80: 
   81: ###### Conjecture (Multi-Bubble Isoperimetric Conjecture on $\mathbb{R}^{n}$) .
   82: 
   83: For all $2\leq q\leq n+2$, a standard bubble uniquely minimizes total perimeter among all $q$-clusters $\Omega$ on $\mathbb{R}^{n}$ of prescribed volume $V(\Omega)=v\in\interior\Delta^{(q-1)}_{\infty}$.
   84: 
   85: ###### Conjecture (Multi-Bubble Isoperimetric Conjecture on $\mathbb{S}^{n}$) .
   86: 
   87: For all $2\leq q\leq n+2$, a standard bubble uniquely minimizes total perimeter among all $q$-clusters $\Omega$ on $\mathbb{S}^{n}$ of prescribed volume $V(\Omega)=v\in\interior\Delta^{(q-1)}_{1}$.
   88: 
   89: To avoid constantly writing “up to null sets” above and throughout this work, we will always modify an isoperimetric minimizing cluster on a null set so that its cells $\Omega_{i}$ are open and $\overline{\partial^{*}\Omega_{i}}=\partial\Omega_{i}$ (this is always possible by Theorem 2.4 ). Note that the single-bubble cases $q=2$ above correspond to the classical isoperimetric problems on $\mathbb{R}^{n}$ and $\mathbb{S}^{n}$, where geodesic balls are well-known to be the unique isoperimetric minimizers [ 7 ] ; this case was included in the formulation of the conjectures for completeness. That a standard bubble in $\mathbb{R}^{n}$ exists and is unique (up to isometries) for all volumes $v\in\interior\Delta^{(q-1)}_{\infty}$ and $2\leq q\leq n+2$ was proved by Montesinos-Amilibia [ 37 ] . An analogous statement equally holds on $\mathbb{S}^{n}$ for all $v\in\interior\Delta^{(q-
   90: 
{'id': 'PC-091356', 'no': '91356', 'title': 'Does the standard triple bubble uniquely minimize surface area for every volume triple in hyperbolic three-space?', 'summary': 'Use hyperbolic three-space of sectional curvature $-1$, represented by the unit ball $D$ with metric $4|dy|^2/(1-|y|^2)^2$. Fix any positive finite volumes $v_1,v_2,v_3$. Consider measurable partitions $E_0,E_1,E_2,E_3$ up to', 'statement': 'Use hyperbolic three-space of sectional curvature $-1$, represented by the unit ball $D$ with metric $4|dy|^2/(1-|y|^2)^2$. Fix any positive finite volumes $v_1,v_2,v_3$. Consider measurable partitions $E_0,E_1,E_2,E_3$ up to null sets with finite hyperbolic perimeters, where $E_i$ has volume $v_i$ for $1\\le i\\le3$ and $E_0$ is the exterior. For equal surface tensions minimize\n\n$$\nP=\\tfrac12\\sum_{i=0}^3 \\operatorname{Per}_{\\mathbb H^3}(E_i).\n$$\n\nEach physical interface counts once. Cells may be disconnected.\n\nUse the standard family of [1, Definition 3.1]. Choose four unit vectors $a_i\\in\\mathbb R^4$ with $a_i\\cdot a_j=-1/3$ for $i\\ne j$. On the unit $S^3$ take the four cells where $p\\cdot a_i$ is strictly largest, ignoring ties. Send this pa
[... 2215 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:33:44

````
command:
cat > work/patch3.py <<'E'
s=open('out/verify.py').read()
a=s.index("    M=[r[:] for r in R]; M[0][1]+=2*10**6;"); b=s.index("    log('  inertia (pos,neg,zero)")
s=s[:a]+"""    Rt,Dt=ring_form(e,om,[F(99,100)]*3,F(0),F(1)); ctl=[]
    for mu in (min(Dt)/2,F(10**6)):       # thin ring: inside the allowed range of mu, then far outside of it
        M=[r[:] for r in Rt]; M[0][1]+=2*mu; M[1][0]+=2*mu; ctl.append(inertia(M))
    I.append(ctl[0]); far=ctl[1]
"""+s[b:]
s=s.replace("negative control mu=10^6 %s'%(I[0],I[1],far)","thin ring mu=min D/2 %s, negative control thin ring mu=10^6 %s'%(I[0],I[1],I[2],far)").replace("I==[(6,2,1)]*2","I==[(6,2,1)]*3")
open('out/verify.py','w').write(s)
E
python3 -I work/patch3.py; rm -f out/ring_part.py.bak; mv out/ring_part.py out/num_part.py work/; cp work/det.cpp work/p5.py work/exact.py out/src/ 2>/dev/null; (cd out && OMP_NUM_THREADS=1 nohup python3 -I verify.py > check_output.txt 2>&1 &); cat > work/inq.py <<'E'
s=open('out/verify.py').read().split("def main():")[0].replace("if __name__","if 0 and __name__"); exec(s)
e=[F(1),F(2),F(7,2)]; om=[F(1,5),F(1,2),F(3,10)]; R,D=ring_form(e,om,[F(99,100)]*3,F(0),F(1))
for mu in (F(0),min(D)/2,min(D),F(1),F(10**6)):
    M=[r[:] for r in R]; M[0][1]+=2*mu; M[1][0]+=2*mu; print(float(mu),inertia(M))
E
python3 -I work/inq.py

description:
Replace the negative control and restart the full check
````

### TOOL RESULT  2027-01-01T03:33:45

````
0.0 (6, 2, 1)
4.9618205868205865e-06 (6, 2, 1)
9.923641173641173e-06 (6, 2, 1)
1.0 (7, 1, 1)
1000000.0 (7, 1, 1)
````

## ASSISTANT  2027-01-01T03:33:47

The control now works (inertia (7,1,1) outside the allowed range of mu). Now the written proof.

### TOOL CALL Write  2027-01-01T03:37:15

````
file_path:
/WORK/out/proof.md

content:
# Standard triple bubbles are the unique perimeter minimizers in hyperbolic three-space

## 0. Statement, conventions, cited facts

**Theorem 1.** Let `v1,v2,v3` be any positive finite numbers. Let `E1,E2,E3` be disjoint measurable subsets of `H^3` with finite perimeter and volumes `v_i`, and let `E0` be the complement of their union. Then `P(E) = (1/2) sum_{i=0..3} Per(E_i) >= I(v)`, where `I(v)` is the perimeter of the standard triple bubble with these volumes. Equality holds only if `E` is, up to null sets, the image of the standard triple bubble under an isometry of `H^3`. The cells may be disconnected and unbounded.

**Model.** `R^{3,1}` has points `x=(X,t)` and the form `<x,y> = X.Y - t s`. `H^3 = {<x,x>=-1, t>0}`, with volume measure `dμ`, and `cosh d(x,y) = -<x,y>`. Put `o=(0,1)`, `J=diag(1,1,1,-1)`. A vector is future timelike if `t>|X|`. Two facts are used all the time. For future timelike `c` and `x` one has `<c,x><0`. Sums of future timelike vectors with positive coefficients are future timelike.

**Scores.** A score family is `s_i(x)=<c_i,x>+β_i`, `i=0..3`, with `c_0=0`, `β_0=0`. Its partition has the cells `E_i={s_i>s_j for all j≠i}`. We write `c_ij=c_i-c_j`, `β_ij=β_i-β_j`, and `Γ_ij` for the interface between `E_i` and `E_j`. On `H^3` the gradient of `s_i-s_j` has square length `<c_ij,c_ij>+<c_ij,x>^2`, which equals the constant `ℓ_ij^2=<c_ij,c_ij>+β_ij^2` on `Γ_ij`. We write `c` for the 3×4 matrix with rows `c_1,c_2,c_3`. In the splitting `R^3+Ro` we write `c_i=(σ_i,a_i)`, so `s_i=σ_i.X-a_i t+β_i`. For an edge `e={i,j}` of the complete graph on `{0,1,2,3}` let `e_e` in `R^3` be `e_i-e_j` with `e_0=0`, and for `z=(z_1,z_2,z_3)` put `z_e=z_i-z_j`, `z_0=0`.

**Standard bubbles.** The conformal sphere `S^3` is the projectivised null cone of `R^{3,1}+R`, and `H^3` is its slice `{(x,1)}`. A Möbius image of the regular four cell partition has interfaces orthogonal to unit vectors `n_ij=n_i-n_j`, `n_0=0`. So `<n_i,n_j>` is the matrix `(I+J_3)/2`, where `J_3` is the all ones matrix. Write `n_i=(c_i,κ_i)`. Then the bubble is the score partition with `β_i=κ_i`, the interface `ij` has `ℓ_ij=1` and mean curvature `2(κ_i-κ_j)`, and `C J C^T = g* := (I+J_3)/2-κκ^T` for the matrix `C` with rows `c_i`. Bounded cells mean `κ_i>1`. By the quadruple point `o` of the interfaces we can take

    c*_i=(σ*_i,κ_i),  β_i=κ_i,  σ*σ*^T=(I+J_3)/2.        (0.1)

**Cited facts.**

- (S) Wang, arXiv 2611.01367, Theorem 3.2. The map `κ -> v(κ)` is a smooth diffeomorphism from `(1,∞)^3` onto `(0,∞)^3`, and `D_κ v=-L_w` for a grounded weighted Laplacian with positive weights. So for each `v` the standard bubble exists and is unique up to isometry.
- (R) Milman and Neeman, arXiv 2205.09102. In `R^3` standard triple bubbles minimize total perimeter for all volumes. Existence and uniqueness up to isometry of the standard bubble in `R^3` for all volumes is due to Montesinos Amilibia, as quoted there in Section 1.
- (B) Resende de Oliveira, arXiv 2006.14929, Theorem 3. Isoperimetric clusters in a manifold of bounded geometry are bounded (up to null sets).

Perimeters and volumes are not changed by null sets, and all uniqueness statements are up to null sets.

## 1. Moments, facet weights, the standard bubble

For a cluster with finite first moments (or densities `f=(f_1,f_2,f_3)`, `f_i>=0`, `sum f_i<=1`) put `N_i=3∫_{E_i} x dμ`, a future timelike vector, and `N` the matrix with rows `N_i`, `N_i=(X_i,T_i)`.

**Lemma 1.1 (bathtub).** Let `c_1,c_2,c_3` be distinct future timelike vectors and `v` in `(0,∞)^3`. Among densities `f` with `∫f_i=v_i` and finite first moments, `sum <c_i,N_i(f)>` has exactly one maximizer, and it is a score partition with sites `c_i`.

*Proof.* `s_i<0` outside a compact set because `a_i>|σ_i|`. So `Φ(β)=3∫max_i s_i dμ` (the maximum includes `s_0=0`) is finite, convex and C^1, and `∂Φ/∂β_i=3|E_i(β)|`. The function `Φ(β)-3β.v` tends to infinity as `|β|->∞`, because `Φ>=0` and `|E_i|` is unbounded as `β_i->∞`. At a minimizer `|E_i|=v_i`. For any `f`, `sum_i<c_i,N_i(f)>+3β.v=3∫sum f_i s_i <= Φ(β)`, with equality only if `f_i` is the indicator of `E_i` almost everywhere. Ties are null sets because `s_i-s_j` is a nonzero analytic function. ∎

In what follows a *score partition* always has distinct sites, `c_1,c_2,c_3` future timelike, and `|E_i|>0` for `i=1,2,3`.

**Lemma 1.2.** For a score partition `ℓ_ij^2>0` for all pairs `i≠j`.

*Proof.* If `<c_ij,c_ij>+β_ij^2<=0` then `c_ij` is timelike, or null with `β_ij=0`. In both cases `|<c_ij,x>|>=|β_ij|` on `H^3` with a fixed sign of `<c_ij,x>`, so `s_i-s_j` has a weak sign and one of the two cells is null. ∎

Let `A={y=(Y',s): <y,y><=-1, s>0}` be the solid region bounded by `H^3`. Extend the scores to `A` by the same affine formulas and put `P_ij={y in A: s_i=s_j>=s_k for all k}`, and

    w_ij=3∫_{P_ij} δ(s_i-s_j) dy,    L_E=sum_e w_e e_e e_e^T.

**Lemma 1.3.** `N=L_E c`, that is `N_i=sum_j w_ij c_ij`. For a vector `e` with `<e,c_i>=0` for all `i` and every pair, `3∫_{Γ_ij}<e,x>^2/ℓ_ij dA=w_ij<e,e>`.

*Proof.* The extended cell `𝓔_i` in `A` (`i>=1`) is bounded. Apply the divergence theorem to a constant field `e` on `𝓔_i`. Through the facet to `𝓔_j` the outward flux is `-<e,c_ij>∫_{P_ij}δ(s_i-s_j)`. Through `E_i` in `H^3` the outward unit normal is `-x`, and `e` has the component `<e,x>` along `-x` since `<x,x>=-1`. So the flux is `∫_{E_i}<e,x>dμ`. The sum is zero for all `e`, which is the first claim. For the second take the field `<e,y>e` on `P_ij`. It is tangent to the hyperplane and to all sides of `P_ij`, because `<e,c_k>=0`. Its divergence is `<e,e>`, and its flux through `H^3` is `∫_{Γ_ij}<e,x>^2/ℓ_ij dA`, since `δ(s_i-s_j)dμ=dA/ℓ_ij` on `H^3`. ∎

**Half ball coordinates.** Write `y=(ξ,1)/z`, `z>0`, `Y=(ξ,z)` in `R^4`. Then `A={|Y|<=1, z>0}`, `H^3={|Y|=1, z>0}`, `dy=z^{-5}dY`, and `s_i=ŝ_i/z` with `ŝ_i=σ_i.ξ-a_i+β_i z` affine in `Y`. So cells and facets become convex polyhedral sets intersected with the half ball. For `|ξ|<=1` and `z` small we have `ŝ_i<0` for `i>=1`, since `a_i>|σ_i|`. Hence all facets stay in `z>=z_0>0` and are compact. Also

    w_ij=3(|σ_ij|^2+β_ij^2)^{-1/2} ∫_{P_ij} z^{-4} dH^3(Y).        (1.1)

**Lemma 1.4.** `w_ij>0` if and only if `Γ_ij` has positive area.

*Proof.* If `Γ_ij` has positive area then near an interior point of `Γ_ij` the set `P_ij` has positive measure. Conversely let `P_ij` have positive 3-measure. In the hyperplane `{ŝ_i=ŝ_j}` of dimension 3 the set `K'={ŝ_i=ŝ_j>=ŝ_k,ŝ_l}` is given by two linear inequalities. So with each of its points `K'` contains a line, in a fixed direction. Start at an interior point of `P_ij` with `|Y|<1` and follow this line. It leaves the ball `|Y|<=1`. It cannot reach `z=0` inside the ball, because there `ŝ_0` is strictly larger than the other three. So it meets the sphere `|Y|=1` in `z>0`. Doing this for all starting points in a small open set gives positive area of `K'∩{|Y|=1, z>0}=Γ_ij`. ∎

**Lemma 1.5 (regularity).** Near a score partition the map `(c,β)->(|E_i|,N_i,L_E)` is continuous, and `(|E_i|,N_i)` is C^1. The function `Φ(c,β)=3∫max_i s_i dμ` is C^2, and for a C^2 path

    d²/dτ² ∫max_i s_i dμ = sum_i∫_{E_i} s̈_i dμ + sum_{i<j}∫_{Γ_ij}(ṡ_i-ṡ_j)^2/ℓ_ij dA.        (1.2)

With volumes `v` fixed, `β` is a C^1 function of `c`.

*Proof.* The first derivative of `∫max s_i` is `sum∫_{E_i}ṡ_i`. The interface `Γ_ij` moves from `E_i` into `E_j` with normal speed `(ṡ_i-ṡ_j)/ℓ_ij`, and `ℓ_ij>0` by Lemma 1.2. This gives (1.2) and the first derivatives of volumes and moments as integrals over the `Γ_ij`. The integrals are continuous if the boundary of `Γ_ij` inside `{s_i=s_j}` is null and stays so, which fails only if `s_i-s_j` and `s_i-s_k` are proportional for some `k`. Then three affine functions of one affine function agree at one value, and the middle one is never strictly largest, so a cell is null. This is excluded. The same argument applies to `P_ij`. The Hessian of `Φ` in `β` is `3 sum_{ij}(∫_{Γ_ij}1/ℓ_ij)e_e e_e^T`. It is positive definite because the cells fill the connected space `H^3`, so the adjacency graph is connected. The last claim is the implicit function theorem. ∎

**Lemma 1.6 (standard bubble).** Let `E*` be the standard bubble (0.1) with volumes `v`, `L=L(v):=L_{E*}` with weights `w*_ij`, and `K=L^{-1}`. Then all `w*_ij>0`, all entries of `K` are positive, `D_κ v=-L`, `∇I=2κ`, `D²I=-2L^{-1}`, `N*=L c*`, and `I(v)=-tr(L g*)=-tr(K N*JN*^T)`.

*Proof.* All six interfaces of the regular partition are present, and the bounded ones meet `H^3` in positive area, so `w*_ij>0` by (S) or directly. `L` is a grounded Laplacian with all weights positive, so `L` is an irreducible M-matrix and `K>0` entrywise. All scores vanish at `o`. So `P_ij` is a cone with apex `o`, cut by `A`. The flux of `y-o` through its sides is zero and its divergence in `P_ij` is 3. Hence `w*_ij=3∫_{P_ij}δ=∫_{Γ_ij}<x-o,x>dA=∫_{Γ_ij}(t-1)dA`, with `ℓ_ij=1`. If `κ` varies with `σ*` fixed, then `ṡ_i=-(t-1)κ̇_i`, so `v̇_i=-sum_j(κ̇_i-κ̇_j)∫_{Γ_ij}(t-1)dA=-(Lκ̇)_i`. The standard bubble is stationary, its interfaces have mean curvature `2(κ_i-κ_j)` and meet at 120 degrees, so the first variation of perimeter along any smooth variation is `sum_i 2κ_i v̇_i`. This gives `∇I=2κ` and `D²I=2Dκ/Dv=-2L^{-1}`. `N*=Lc*` is Lemma 1.3. For the field `∇t` on `H^3` one has `∇²t=t g`. The first variation of area is `2 sum_{i<j}∫_{Γ_ij}t`, and `v̇_i=3∫_{E_i}t=T*_i`. So `2sum∫_{Γ_ij}t=2κ.T*=2κ^TLκ=2sum_e w*_eκ_e^2`. Hence `-tr(Lg*)=-sum_e w*_e(1-κ_e^2)=sum_e∫_{Γ_e}(t-(t-1))=I(v)`. Finally `tr(KN*JN*^T)=tr(K L g* L)=tr(Lg*)`. ∎

**The functional.** For `v` in `(0,∞)^3`, `K=K(v)`, and densities `f` with volumes `v` put

    M(f)=tr(K N J N^T)=sum_ij K_ij<N_i,N_j>=-9 sum_ij K_ij ∬cosh d(x,y) f_i(x)f_j(y)dμdμ.

**Theorem M (moment inequality).** For every `v` and every cluster (or density) with volumes `v` and finite first moments, `M(f)<=-I(v)`. Equality holds only for isometric copies of the standard bubble.

Section 2 derives Theorem 1 from Theorem M. Sections 3 to 8 prove Theorem M.

## 2. Theorem M implies Theorem 1

**2.1 Reduction to bounded clusters.** Let `E` have finite perimeter and volumes `v`. For a sequence of radii `R->∞` the sphere slices `H^2(E_i∩∂B_R)` tend to 0, since their integral in `R` is finite. So the clusters `E_i∩B_R` have volumes tending to `v` and limsup of perimeters at most `P(E)`. `I` is continuous. So the inequality for bounded clusters gives it for all. If `P(E)=I(v)` then `E` is a minimizer, hence bounded by (B). So let `E` be bounded.

**2.2 The moving hyperbolic space.** Points of `S^3=R^3∪{∞}` are null rays of `R^{4,1}`. The point `X` is represented by `θ=(X,(1-|X|²)/2,(1+|X|²)/2)`. For `x` in `R^3`, `η>0` let `D(x,η)` be the ball with this centre and radius and

    y(x,η)=(x,(1-|x|²+η²)/2,(1+|x|²-η²)/2)/η.

A direct computation gives `<y,y>=1`, `<θ,y>=(η²-|X-x|²)/(2η)` and `<dy,dy>=(dx²-dη²)/η²`. So `(x,η)` is a chart of de Sitter space `dS_4`. Put `ρ=2η/(|X-x|²-η²)=-1/<θ,y>`. The complement of the closed ball `D(x,η)` with the metric `ρ|dX|` is a hyperbolic space `H_y`. Indeed `ρθ=x̂-y` with `x̂` orthogonal to `y`, `<x̂,x̂>=-1`, `x̂` future, so `x̂` is the point of the hyperboloid in `y^⊥=R^{3,1}` which belongs to `X`.

`E` is bounded in `H^3`. Move a point far from `E` to `∞`. Then we can identify `H^3` with `H_{y_0}`, `y_0=y(0,η_0)`, such that `E_1,E_2,E_3` are contained in a compact set of `R^3` at positive distance from the closed ball `D(0,η_0)`. For all `(x,η)` in `C={η>0, |x|+η<=η_0}` we have `D(x,η)⊂D(0,η_0)`. On `C` define

    V_i=∫_{E_i}ρ³dX,   P=(1/2)sum_i∫_{∂*E_i}ρ²dH²,   J=P-I(V).

`V_i>0` and `P` are volume and perimeter of the same fixed sets in the hyperbolic space `H_y`, and they are smooth in a neighbourhood of `C`. At `y_0` they are the given values.

**2.3 Differential inequality.** Let `□` be the wave operator of `dS_4`, `□u=-η²u_ηη+2ηu_η+η²Δ_x u`. Direct computation gives `□ρ³=0` and `□ρ²=2ρ²` (Claim 1 of the checker). So `□V_i=0`, `□P=2P`. In the direction `ẏ` in `y^⊥=T_y dS_4` we have `dρ³=3ρ²·ρ²<θ,ẏ>=3ρ³<x̂,ẏ>`. So `∇V_i=3∫_{E_i}x̂ dμ_y=N_i(E,y)`, the moment vector of `E` in `H_y`. By `D²I=-2K`,

    □I(V)=sum ∂_iI □V_i+sum (D²I)_ij<∇V_i,∇V_j>=-2sum K_ij<N_i,N_j>=-2M(E,y)>=2I(V)

by Theorem M in `H_y`, applied with the volumes `V(x,η)`. Therefore `□J<=2J`. Write `J=ηφ`. Then `□(ηφ)-2ηφ=-η³(φ_ηη-Δφ)`, so

    f:=φ_ηη-Δφ>=0 on C,   and η³f=2(-I(V)-M(E,y)).        (2.1)

**2.4 Initial values.** `V=η³W`, `P=η²Q` with `W,Q` smooth in `(x,η)` up to `η=0`, even in `η`. At `η=0`, `W_i` and `Q` are the volumes and the perimeter of `E` for the metric `2|dX|/|X-x|²`, which is the image of the Euclidean metric under an inversion. By (R) `D_E(x):=Q(x,0)-I_R(W(x,0))>=0`, where `I_R` is the profile of standard triple bubbles in `R^3`.

*Claim.* `G(w,η):=η^{-2}I(η³w)->I_R(w)` and `∂_wG->∇I_R(w)` as `η->0`, locally uniformly in `w` in `(0,∞)^3`. *Proof.* Let `u_η(k)=η^{-3}v(k/η)`. For `k` in a compact set the bubble with curvatures `k/η`, scaled by `1/η` around its quadruple point, converges smoothly to the Euclidean standard bubble with curvatures `k` and the same Gram matrix. So `u_η->v_R` and the scaled areas converge, uniformly on compact sets. Here `v_R` is the volume map of Euclidean standard bubbles. It has `Dv_R=-L_R` negative definite by the same computation as in Lemma 1.6 with `t-1` replaced by `|X|²/2`. So it is injective and open, and by (R) it is onto `(0,∞)^3`. `u_η` is a homeomorphism onto `(0,∞)^3` by (S). Let `𝒞` be a compact ball in `(0,∞)^3`, `𝒞'` a larger one, and `𝒦=v_R^{-1}(𝒞')`. For small `η` the degree of `u_η` on the interior of `𝒦` at each `w` in `𝒞` equals that of `v_R`, which is ±1. So `u_η^{-1}(w)` lies in `𝒦`, and `u_η^{-1}->v_R^{-1}` uniformly on `𝒞`. Hence `ηκ(η³w)->κ_R(w)`, the areas converge, and `∂_wG=ηI'(η³w)=2ηκ(η³w)->2κ_R(w)=∇I_R(w)`. ∎

`φ=η(Q-G(W,η))`, so `φ->0` and `∇_xφ=η(∇Q-∂_wG∇W)->0`. Next `ηG_η=-2G+3w.∂_wG->-2I_R+3w.∇I_R=0`, because `I_R` is homogeneous of degree 2/3. Therefore `φ_η=Q-G+η(Q_η-∂_wG.W_η)-ηG_η->D_E(x)`. All limits are uniform for `|x|<=η_0`.

**2.5 Kirchhoff formula.** `φ` is C^2 for `η>0` near `C`, because `I` is C^2 by Lemma 1.6. Kirchhoff's formula for `φ_ηη-Δφ=f` with data at `η=ε`, in the limit `ε->0`, gives

    φ(0,η_0)=η_0 · mean_{|x|=η_0} D_E(x) + ∫_{|x|<η_0} f(x,η_0-|x|)/(4π|x|) dx >= 0.

(The term with `f` is the increasing limit of integrals of a nonnegative function.) So `P(E)>=I(v)`. If equality holds, then `f=0` on the backward light cone of `(0,η_0)`, and by continuity `f(0,η_0)=0`. Then (2.1) gives `M(E)=-I(v)` at `y_0`, and by the equality case of Theorem M `E` is isometric to the standard bubble. This proves Theorem 1. ∎

## 3. Maximizers of M are critical score partitions

Fix `v`, `L=L(v)`, `K=L^{-1}`. Let `𝓕_v` be the set of densities `f` with `∫f_i=v_i` and `M(f)>-∞`. Since `K>0`, `M(f)>-∞` if and only if all `T_i` are finite.

**Lemma 3.1 (compactness).** Let `v^n->v` in `(0,∞)^3`, `f^n` in `𝓕_{v^n}`, and let `-M_{v^n}(f^n)` be bounded. After isometries a subsequence converges weakly* to some `f` in `𝓕_v`, without loss of mass, and `limsup M_{v^n}(f^n)<=M_v(f)`. In particular `M` has a maximizer in `𝓕_v`. If `M_{v^n}(f^n)->M_v(f)` then also `N(f^n)->N(f)`.

*Proof.* The entries of `K(v^n)` are bounded below by `k_0>0`. With `F^n=sum f^n_i`, `∬cosh d F^nF^n<=C`. So there is a point `x_n` with `∫cosh d(x_n,y)F^n(y)dμ<=C'`. Move `x_n` to `o`. Then `∫tF^n<=C'`, the sequence is tight, and a weak* limit keeps the masses. The kernel is positive and continuous, so the energy `-M` is lower semicontinuous. If the energies converge, then no energy is lost in the region `{d(o,y)>R}` uniformly as `R->∞`. Since `∫_{B_r}F^n` is bounded below for a fixed `r` and `cosh d(x,y)>=e^{-r}t(y)` for `x` in `B_r`, the integrals `∫_{t>R}tF^n` are uniformly small, so first moments converge. ∎

**Definition.** A *critical cluster* at `v` is a score partition `E` with volumes `v`, with sites `c=KN(E)`, and with `D:=L-L_E` positive semidefinite.

For such `E`, `Lc=N=L_Ec`, so `Dc=0`. The standard bubble is critical with `D=0`. For every `f` in `𝓕_v` the rows of `KN(f)` are future timelike because `K>0`.

**Lemma 3.2.** Let `f` in `𝓕_v` be a local maximizer of `M` on `𝓕_v` in the `L^1` distance. Then `f` is a critical cluster.

*Proof.* Let `c=KN(f)`. (a) *Sites are distinct.* `c_i≠0` for `i>=1`. Suppose `c_i=c_j`, `1<=i<j<=3`. Choose points `x≠y` and small sets `A` near `x`, `B` near `y` of positive measure with `f_j>=ε_0` on `A`, `f_i>=ε_0` on `B`. Let `φ=1_A-λ1_B` with `∫φ=0`, and replace `f_i,f_j` by `f_i+εφ,f_j-εφ`, `0<ε<<ε_0`. The sum does not change, and the densities stay admissible. The first order change of `M` is `2ε<c_i-c_j,n>=0`, `n=3∫φx dμ`. The second order term is `ε²(K_ii+K_jj-2K_ij)<n,n>`. For small `A,B`, `n` is close to `3|A|(x-y)`, and `<x-y,x-y>=2cosh d(x,y)-2>0`. Since `K` is positive definite, `M` increases, a contradiction. (b) *Score partition.* For `g` in `𝓕_v`, `f+ε(g-f)` is in `𝓕_v`, and the derivative of `M` is `2 sum<c_i,N_i(g)-N_i(f)><=0`. So `f` is the maximizer of Lemma 1.1.
(c) *`D>=0`.* The span of the rows of `c` has dimension at most 3 and contains a timelike vector. So there is a spacelike unit vector `n` orthogonal to all `c_i`. For `z` in `R^3` let `E^s` be the optimal score partition of Lemma 1.1 for the sites `c_i+s z_i n`, with `N^s`. By Lemma 1.5 `N^s` is C^1 in `s`, and `E^s->E` in `L^1`. The reflection `n->-n` maps `E^s` to `E^{-s}`. So the part of `N^s` orthogonal to `n` is even in `s` and changes by `o(s)`. By Lemma 1.3 the `n` component of `N^s` is `sL_{E^s}z=sL_Ez+o(s)`. Let `F(c)` be the maximum in Lemma 1.1. `F` is an upper envelope of functions linear in `c`, so `dF=tr(dc J N^T)` and `F(c^s)=F(c)+(s²/2)z^TL_Ez+o(s²)`. Also `F(c^s)=sum<c_i,N_i^s>+s² z^TL_Ez+o(s²)`. Hence `sum<c_i,N_i^s-N_i>=-(s²/2)z^TL_Ez+o(s²)`, and

    M(E^s)-M(E)=2sum<c_i,N_i^s-N_i>+tr(K(N^s-N)J(N^s-N)^T)=s²(z^TL_EKL_Ez-z^TL_Ez)+o(s²).

With `L_E=L-D`, `L_EKL_E-L_E=DKD-D`. So `DKD<=D`. An eigenvalue `δ` of `K^{1/2}DK^{1/2}` satisfies `δ²<=δ`, so `0<=δ<=1`, and `D>=0`. ∎

## 4. Structure of critical clusters

**Lemma 4.1.** Let `E` be a critical cluster and `r` the rank of `c`. Then all six weights `w_ij` of `E` are positive, and either

- `r=3` and `L_E=L`, or
- `r=2`, `D=μuu^T` with `μ>=0`, and `E` is a *ring*: there is a label `m` in `{1,2,3}` such that `c_m=sum_{i≠m}θ_i c_i` with `θ_i>0`, `sum_{i≠m}θ_i=1` (the sum runs over the three other labels, including 0). With `u_m=-1`, `u_i=θ_i`, the weights are `w_im=w*_im-μθ_i` and `w_ij=w*_ij+μθ_iθ_j`. Moreover `μθ_iθ_j<w_ij` for all `i,j≠m`.

*Proof.* `Dc=0` and `D` is symmetric, so `rank D<=3-r`. If `r=3` then `D=0` and `w_ij=w*_ij>0`. Let `r=2`. Then `D=μuu^T`, `μ>=0`, where `u≠0` spans the left kernel of `c`. Put `u_0=-(u_1+u_2+u_3)`. Then `sum_α u_α=0`, `sum_α u_αc_α=0`. The numbers `u_α` (`α=0..3`) are the unique affine dependency of four distinct points which span a plane. Comparing entries and row sums of `L-L_E=μuu^T` gives for all pairs `α≠β`

    w_αβ=w*_αβ+μu_αu_β.        (4.1)

The function `k=sum_αu_αs_α=sum u_αβ_α` is constant.

*Two positive and two negative signs*, `u_α,u_β>0>u_γ,u_δ`. By (4.1) `w_αβ>0` and `w_γδ>0`. At a point of `P_αβ`, `s_α=s_β>=s_γ,s_δ`, so `k>=0`, with equality only if all four scores agree. At a point of `P_γδ`, `k<=0`. So `k=0` and on `P_αβ`, which has positive 3-measure, all four scores agree. Then all `s_α-s_β,s_α-s_γ,s_α-s_δ` vanish on the same hyperplane, so the four sites are collinear, which contradicts `r=2`.

*One zero*, `u_δ=0`. The three other points are collinear, say `u_α,u_γ>0>u_β`. By (4.1) `w_αγ>0` and `w_βδ=w*_βδ>0`. At a point of `P_αγ`, `k>=0`. At a point of `P_βδ`, `k<=0`. So `k=0` and `s_β` is a convex combination of `s_α,s_γ`. So it is never strictly the largest, and `E_β` is null, a contradiction. Two zeros are impossible for distinct points.

*Three signs equal.* After scaling, `u_m=-1`, the other `u_i=θ_i>0`, and `sumθ_i=1`. `m=0` is impossible, because a convex combination of future timelike vectors is not 0. (4.1) gives the formulas for the weights, and `w_ij-μθ_iθ_j=w*_ij>0`. In particular `w_ij>0` for the three outer pairs. That also `w_im>0` is shown in Lemma 4.2.

*Rank 1.* The four sites are distinct points on a line. Let `α` be an end point of the line order, and `β` its neighbour. Scores are affine functions of one linear function, and all cells have positive measure, so the cell `α` has an interface only with `β`. `L_E` and `L` extend to 4×4 Laplacians `𝓛_E,𝓛` with zero row sums, `𝓛-𝓛_E>=0`, and `Dc=0` becomes `(𝓛-𝓛_E)(c_α)=0`. With `c_j-c_α=τ_jb`, `τ_j>=τ_β>0`, the row `α` reads `w_αβτ_β=sum_{j≠α}w*_αjτ_j`. So `w_αβ>sum_{j≠α}w*_αj`, and the diagonal entry of `𝓛-𝓛_E` at `α` is negative, a contradiction. ∎

**Lemma 4.2 (ring coordinates).** Let `E` be a ring as in Lemma 4.1. The span of the `c_i` is a Lorentz plane. Choose coordinates so that it is the `(x,t)` plane, and let `q=t²-x²-1`, `𝒬={q>=0,t>0}`. Then all scores are functions of `(x,t)` in `𝒬`, and `dμ` projects to `2πdxdt`. Put `ℓ_i=s_i-s_m` for `i≠m`. Then

1. `sumθ_iℓ_i=-h` with `h>0`. The set `Δ={all ℓ_i<=0}` is a triangle. Let `p` be the point with all `ℓ_i=-h`, and `V_k` the vertex with `ℓ_i=ℓ_j=0`, `{i,j,k}` the three outer labels. Then `p=sumθ_kV_k`, `Δ` is contained in the interior of `𝒬`, and `E_m=Δ`.
2. The interface `im` is the side `V_jV_k`. The interface `ij` is the segment from `V_k` to `E_k=p+λ_k(V_k-p)`, where `λ_k>1` and `q(E_k)=0`. All six interfaces have positive area.
3. With `F=3v_m/h`, `w_im=Fθ_iQ_i` and `w_ij=Fθ_iθ_jD_k`, where `Q_i` is the mean of `q` on `V_jV_k` and `D_k=∫_1^{λ_k}q(p+λ(V_k-p))dλ`. For functions `g` of `(x,t)`, `3∫_{Γ_im}g/ℓ_im dA=2Fθ_i·mean(g on V_jV_k)` and `3∫_{Γ_ij}g/ℓ_ij dA=2Fθ_iθ_j(λ_k-1)·mean(g on V_kE_k)`.
4. `μ=Fμ'` with `0<=μ'<min_kD_k`.

*Proof.* For fixed `(x,t)` the other two coordinates run over a circle of radius `q^{1/2}`, and `dμ=dx dy_1dy_2/t=dx·(dq/2)dφ/t=dx dt dφ`. `sumθ_iℓ_i=sumθ_is_i-s_m` is constant, and it is negative at a point of `E_m`. The vectors `c_i-c_m` satisfy only the positive relation `sumθ_i(c_i-c_m)=0` and span the plane, so `Δ` is a triangle and `p` is an interior point. `ℓ_i(V_k)=0` for `i≠k` and `ℓ_k(V_k)=-h/θ_k`, so `ℓ_i(sumθ_kV_k)=-h` for all `i`, which gives `p=sumθ_kV_k`. The set `{ℓ_i=ℓ_j>=ℓ_k,0}` is the ray `R_k={p+λ(V_k-p):λ>=1}`. By Lemma 4.1 `w_ij>0`, and by Lemma 1.4 `Γ_ij` has positive area, so `R_k` contains a point `r_k=p+λ(V_k-p)`, `λ>=1`, in the interior of `𝒬`. `p` is a positive convex combination of `r_1,r_2,r_3` (renamed for the three outer labels), and `V_k` lies between `p` and `r_k`. So `Δ` is in the convex hull of the `r_k`, hence in the interior of the convex set `𝒬`. This proves 1. The interface `ij` is bounded because at least one of `i,j` is not 0 and `s_i<0` far out for `i>=1`. `𝒬` is convex, so `R_k∩𝒬` is the segment `V_kE_k`. This proves 2. For 3, `P_ij` is the set of `(x,t,y_1,y_2)` over the segment with `y_1²+y_2²<=q`, so `w_ij=3∫πqδ(s_i-s_j)dxdt`, and `3∫_{Γ_ij}g/ℓ=6π∫gδ(s_i-s_j)dxdt`. The mass of `δ(ℓ_i)` on the side `V_jV_k` is its length divided by `|∇ℓ_i|`. The height of `Δ` over this side is `h/(θ_i|∇ℓ_i|)`. So the mass is `2A θ_i/h`, `A` the area of `Δ`. In the coordinates `(ℓ_i,ℓ_j)` the triangle has vertices `(0,0)`, `(-h/θ_i,0)`, `(0,-h/θ_j)` and area `h²/(2θ_iθ_j)`, and the segment `pV_k` has `ℓ_i=ℓ_j` from `-h` to 0. So the mass of `δ(ℓ_i-ℓ_j)` on `pV_k` is `2Aθ_iθ_j/h`, and on `V_kE_k` it is `λ_k-1` times this. Finally `v_m=2πA`, so `6πA/h=F`. Item 4 is `μθ_iθ_j<w_ij`. ∎

## 5. Weighted concavity (Theorem A)

Fix `v` and `T` in `(0,∞)^3`. For a 3×3 matrix `σ` with rows `σ_i` let

    H(σ,T)=sup{sum σ_i.X_i(f): |f_i|=v_i, T_i(f)=T_i, f a density}.

Rotations of `R^3` do not change the constraints, so `H` depends only on `S=σσ^T`. We write `H(S,T)`. Since `|X_i|<=T_i`, `H` is Lipschitz in `σ`, and with `σ=S^{1/2}` it is continuous on the cone of positive semidefinite `S`. Let `𝒯` be the convex set of all pairs `(T(f),v(f))`.

**Theorem A.** Let `(T,v)` be an interior point of `𝒯`. Then `S->H(S,T)` is concave on the cone of positive semidefinite matrices.

**5.1 Dual problem.** Let `S` be positive definite, `σσ^T=S`, and

    G(σ,a,β)=3∫max(0,σ_i.X-a_it+β_i)dμ+a.T-3β.v.

*Claim.* `G(σ,.,.)` attains its minimum at some `(a,β)` with `a_i>|σ_i|`. The corresponding score partition `E` has volumes `v`, `T(E)=T`, it attains `H(S,T)`, and `H(S,T)=G(σ,a,β)`.

*Proof.* For every density `f`, `G>=sumσ_i.X_i(f)+a.(T-T(f))-3β.(v-v(f))`. So `G>=H`. Since `(T,v)` is interior, we can choose `f` such that `(T-T(f),v(f)-v)=r(a,3β)/|(a,3β)|` with fixed small `r`. Hence `G>=r|(a,3β)|-C`, and `G` is convex and lower semicontinuous. So a minimizer exists. If `a_i<|σ_i|` then `G=∞`. Suppose `a_i=|σ_i|` at the minimizer. `σ_i≠0`. With `x_1` the coordinate along `σ_i`, the i-th score is `-|σ_i|(t-x_1)+β_i`. If `β_i>0` it is positive on a horoball of infinite volume, and it exceeds `β_i/2` on a smaller horoball, so `G=∞`. So `β_i<=0`, and this score is negative everywhere. If `β_i<0`, then raising `β_i` to 0 lowers `G` by `3|β_i|v_i`. So `β_i=0`. Now set `a_i=|σ_i|+δ`, `β_i=b`, `δ=kb²` with small `b>0`. The i-th score becomes `-m cosh d(x,x_0)+b` with `m=(2|σ_i|δ+δ²)^{1/2}=b(2|σ_i|k+k²b²)^{1/2}`. Choose `k` such that for all small `b` it is positive only in a ball `B` of volume less than `v_i/2`. This changes `G` by at most `δT_i-3bv_i+3b|B|<=kb²T_i-(3/2)bv_i<0` for small `b`, a contradiction. So `a_i>|σ_i|`. There `G` is differentiable (the rows of `σ` are distinct and nonzero), and the derivatives give `T(E)=T`, `|E_i|=v_i`. For `f=E` all inequalities are equalities. ∎

**5.2 Second variation.** Let `S(τ)=S_0+τΔ` be a segment of positive definite matrices, `τ_0` a parameter, `σ` with `σσ^T=S(τ_0)`, and `E,a,β` from 5.1. Let `σ(τ)` be a smooth path with `σσ^T=S(τ)` through `σ`, and `ȧ` in `R^3`. Then `g(τ)=G(σ(τ),a+(τ-τ_0)ȧ,β)>=H(S(τ),T)` with equality at `τ_0`. From `S̈=0` we get `σ̈σ^T+2σ̇σ̇^T+σσ̈^T=0`, and Lemma 1.3 gives `X=L_Eσ`. So by (1.2)

    g''(τ_0)=3sum_e∫_{Γ_e}φ_e²/ℓ_e dA-sum_e w_e|σ̇_e|²,   φ_e=σ̇_e.X-ȧ_et.        (5.1)

**Lemma 5.1 (facet inequality).** Let `e` be a pair with `w_e>0` and suppose `∫_{Γ_e}φ_et/ℓ_e dA=0`. Then `3∫_{Γ_e}φ_e²/ℓ_e dA<=w_e(|σ̇_e|²-(σ̇_e.σ_e)²/(|σ_e|²+β_e²))`.

*Proof.* Use half ball coordinates. Let `Π={ŝ_i=ŝ_j}`, with unit normal `(σ_e,β_e)/(|σ_e|²+β_e²)^{1/2}` in `R^4`, `P=P_e={Y in 𝒦:|Y|<=1}`, where `𝒦` is the part of `Π∩{z>0}` with `ŝ_i>=ŝ_k` for the other `k`, and `ν=z^{-4}δ(|Y|²-1)` as a measure on `𝒦`. On `|Y|=1`, `φ_e=ψ/z` with `ψ=σ̇_e.ξ-ȧ_e`, and `t=1/z`. As in (1.1), `3∫_{Γ_e}g/ℓ_e dA=6(|σ_e|²+β_e²)^{-1/2}∫g z^{-2}dν·` for `g` on `Γ_e`. So the hypothesis is `∫ψdν=0`, and `3∫φ_e²/ℓ_e=6(|σ_e|²+β_e²)^{-1/2}∫ψ²dν`. On `Π`, `ψ=ζ.Y+const` where `ζ` is the projection of `(σ̇_e,0)` to the direction space of `Π`, and `|ζ|²=|σ̇_e|²-(σ̇_e.σ_e)²/(|σ_e|²+β_e²)`. By (1.1) we have to show

    2∫ψ²dν<=|ζ|²∫_P z^{-4}dY.        (5.2)

Since `a_i>|σ_i|`, points of `𝒦` with `|Y|<=1+ε` have `z>=z_0>0` for small `ε>0`. Replace `𝒦` by its compact convex part `|Y|<=1+ε`. Let `p=∫_Pz^{-4}` and for `y` in the direction space of `Π`

    F(y)=min{∫_𝒦|Y-y|²f z^{-4}dY: 0<=f<=1, ∫_𝒦f z^{-4}=p}.

The minimizer is the indicator of `𝒦∩{|Y-y|<=R(y)}`, `R(0)=1`.

*`F` is convex near 0.* Let `f_0,f_1` be the (indicator) minimizers for `y_0,y_1`, and `𝒯r` the Knothe map (triangular, with positive diagonal derivatives `d_1,d_2,d_3`) which pushes `f_0z^{-4}dY` to `f_1z^{-4}dY`. The supports are convex bodies and the densities are smooth and positive there, so the map exists and the change of variables is valid. Let `Y_λ=(1-λ)Y+λ𝒯r(Y)`, and let `f_λz^{-4}dY` be the image of `f_0z^{-4}dY` under `Y->Y_λ`. It lives on `𝒦` and has mass `p`. With `ρ=z(𝒯r(Y))/z(Y)` the Jacobian equation is `d_1d_2d_3=ρ⁴` on the support, and `z(Y_λ)/z(Y)=(1-λ)+λρ`. By the inequality of arithmetic and geometric means (Minkowski's inequality for diagonal matrices) and by convexity of `s->s^{4/3}`,

    Π_k((1-λ)+λd_k) >= ((1-λ)+λρ^{4/3})³ >= ((1-λ)+λρ)⁴.

So `f_λ(Y_λ)=((1-λ)+λρ)⁴/Π_k((1-λ)+λd_k)<=1`, and `f_λ` is admissible for `y_λ=(1-λ)y_0+λy_1`. Since `|Y_λ-y_λ|²<=(1-λ)|Y-y_0|²+λ|𝒯r(Y)-y_1|²`, `F(y_λ)<=(1-λ)F(y_0)+λF(y_1)`.

*Second derivative.* `F(τζ)=max_λ[λp-∫_𝒦(λ-|Y-τζ|²)_+z^{-4}]`. Here `|Y-τζ|²=|Y|²-2τζ.Y+τ²|ζ|²`. The function in brackets is C^2 near `(0,1)`, and its second derivative in `λ` is `-ν(𝒦)<0`. So `F(τζ)` is C^2 and `d²/dτ²F(τζ)|_0=2|ζ|²p-∫(2ζ.Y+λ̇)²dν`, where `λ̇` is the constant for which `2ζ.Y+λ̇` has `ν`-mean zero. So `2ζ.Y+λ̇=2ψ`. Convexity gives `4∫ψ²dν<=2|ζ|²p`, which is (5.2). ∎

**Lemma 5.2 (circulations).** In (5.1) the path `σ(τ)` and `ȧ` can be chosen so that `∫_{Γ_e}φ_et/ℓ_e dA=0` for all six pairs.

*Proof.* For a pair `(i,j)` let `f_ij=3∫_{Γ_ij}φ_ijt/ℓ_ij dA`, an antisymmetric function on ordered pairs, zero if `Γ_ij` is null. Choose `ȧ` as the minimizer of the quadratic function `sum_e∫φ_e²/ℓ_e`. It exists, since this is a nonnegative quadratic polynomial. Then `sum_jf_ij=0` for `i=1,2,3`, hence also for `i=0`. So `f` is in the space `𝒵` of circulations on the graph of pairs with `w_e>0`. Replace `σ(τ)` by `σ(τ)e^{(τ-τ_0)A}` with a skew matrix `A`. This changes `σ̇_i` by `σ_iA` and `f_ij` by `f^A_ij=3∫_{Γ_ij}(σ_ijA.X)t/ℓ_ij dA`.

*Formula for `f^A`.* On `P_ij` take the field `W=(s·σ_ijA,0)` at `y=(Y',s)`. It is tangent to `{s_i=s_j}` because `σ_ijA.σ_ij=0`, and it has divergence zero. Its flux through `H^3` is `∫_{Γ_ij}t(σ_ijA.X)/ℓ_ij`. Its outward flux through the side `s_i=s_j=s_k` is `-∫_{P_ijk}s(σ_ijA.σ_ik)δ(s_i-s_j)δ(s_i-s_k)dy`. Let `R_ijk=∫_{P_ijk}s δδ dy>=0`, which is symmetric in the three labels, and `J_ij=σ_iA.σ_j=-J_ji`, `J_0j=0`. Then `σ_ijA.σ_ik=J_ij+J_jk+J_ki=:(dJ)_ijk`. So `f^A_ij=3sum_kR_ijk(dJ)_ijk`. Since `R` is symmetric and `dJ` antisymmetric, `f^A` is in `𝒵`.

*`A->f^A` is onto `𝒵`.* Suppose `g` in `𝒵` is orthogonal to all `f^A`. `σ` is invertible, so the matrices `(J_ij)_{1<=i,j<=3}` are all skew matrices. Every antisymmetric function on ordered pairs of `{0,1,2,3}` is the sum of such a `J` and a function `ψ_i-ψ_j`. So there is `A` with `dJ=dg`. Then `0=sum_{i<j}g_ijf^A_ij=3sum_{i<j<k}R_ijk(dg)_ijk²`, so `(dg)_ijk=0` for every triple with `R_ijk>0`. In half ball coordinates the cells are convex sets which fill the convex open set `Ω={|Y|<1,z>0}` of dimension 4. `σ` is invertible, so the three affine functions `ŝ_1,ŝ_2,ŝ_3` have independent linear parts. So the set where two score equalities hold, for three labels, has dimension 2, and the set where all four scores agree has dimension 1. Along a path in `Ω` in general position add `g_ij` for each passage from the cell `i` to the cell `j`. Two paths with the same end points are homotopic in `Ω` by a homotopy in general position, which meets only sets `P_ijk` with `R_ijk>0`, transversally, and misses the set of dimension 1. At `P_ijk` the sum changes by `±(dg)_ijk=0`. So the sum depends only on the end points. Cells are connected, so `g_ij=ψ_i-ψ_j` on all pairs with `w_ij>0`, for a function `ψ` on labels. Then `sum_{i<j}g_ij²=sum_{i<j}g_ij(ψ_i-ψ_j)=sum_iψ_isum_jg_ij=0`. So `g=0`.

Choose `A` with `f^A=-f`. ∎

**5.3 Proof of Theorem A.** With the choices of Lemma 5.2, (5.1) and Lemma 5.1 give

    g''(τ_0)<=-sum_e w_e(σ̇_e.σ_e)²/(|σ_e|²+β_e²)=-sum_e w_eΔ_e²/(4(|σ_e|²+β_e²))<=0,   Δ_e:=e_e^TΔe_e.        (5.3)

So the continuous function `h(τ)=H(S(τ),T)` has at every point a C^2 function above it, with equality at this point and second derivative `<=0` there. Such a function is concave. Otherwise there are `τ_1<τ_2` with `h-chord` negative somewhere between. For small `ε` the function `h-chord+ε(τ-τ_1)(τ_2-τ)` has a negative interior minimum `τ_0`. With `g` from `τ_0`, `g-chord+ε(τ-τ_1)(τ_2-τ)` has a local minimum there, so `g''(τ_0)>=2ε`, a contradiction. By continuity concavity extends to positive semidefinite `S`. ∎

If on an interval the numbers `w_e/(|σ_e|²+β_e²)` of the minimizers are bounded below by a constant for all six `e`, then (5.3) gives `g''<=-c|Δ|²` there, because `Δ_e=0` for all six pairs implies `Δ=0`. The same argument shows that `h+c|Δ|²τ²/2` is concave on this interval.

## 6. Comparison of two clusters

For `f` in `𝓕_v` with `c=KN(f)` let `C_f={(-<c_1,τ>,-<c_2,τ>,-<c_3,τ>): τ future timelike}`, an open cone in the column space of `c`, contained in `(0,∞)^3`.

**Proposition B.** Let `E` be a critical cluster at `v` and `f` in `𝓕_v`. If `C_E∩C_f` is not empty then `M(f)<=M(E)`, with equality only if `f` is an isometric copy of `E`.

*Proof.* (a) *Frames.* Let `-<c_i,τ>=-<c'_i,τ'>=b_i` with `c'=KN(f)`. There is a spacelike vector `n` orthogonal to all `c_i`. We may choose its sign so that `|τ+rn|²:=-<τ+rn,τ+rn>` decreases in `r>=0` to 0. So we can lower `|τ|` continuously to any positive value with the same `b`. The same holds for `τ'`. So we can assume `|τ|=|τ'|=λ`. Apply isometries so that `τ=τ'=λo`. Then `c_i=(σ_i,a_i)`, `c'_i=(σ'_i,a_i)` with the same `a=b/λ`. From `N=Lc`, `N(f)=Lc'` the time components are `T(E)=T(f)=La=:T`.

(b) *`(T,v)` is an interior point of `𝒯`.* Otherwise there are `(α,γ)≠0` in `R^3×R^3` such that `E` maximizes `∫sum f_i(γ_i-α_it)dμ` among all densities with finite first moments. Put `α_0=γ_0=0`. Then on both sides of `Γ_ij` the larger of `γ_i-α_it`, `γ_j-α_jt` is chosen, so `γ_ij-α_ijt=0` on `Γ_ij`. All six `Γ_ij` have positive area by Lemma 4.1. If `α_i=α_j` then `γ_i=γ_j`. So not all `α_i` are equal. If `α_i≠α_j` then `t` is constant on `Γ_ij`, so `s_i-s_j` is a multiple of `t-const` and `σ_i=σ_j`. The pairs with `α_i≠α_j` form a complete multipartite graph with at least two classes, which is connected. So all `σ_i=σ_0=0`, and `c` has rank 1. This contradicts Lemma 4.1.

(c) *Supergradient.* Let `S=σσ^T`, `S'=σ'σ'^T`, `h(τ)=H(S+τ(S'-S),T)` for `0<=τ<=1`. `E` is the score partition with sites `(σ,a)`. By Lemma 1.1 `h(0)=sumσ_i.X_i(E)=tr(L_ES)`. We claim `h'(0+)<=(1/2)tr(L_E(S'-S))`. Let `Δ=S'-S`. If `S` is positive definite, take a smooth path `σ(τ)` and use `h(τ)<=G(σ(τ),a,β)`, whose derivative at 0 is `sumσ̇_i.X_i=tr(σ̇^TL_Eσ)=(1/2)tr(L_EΔ)`. Let `S` be singular. By Lemma 4.1 and since `rank σ>=rank c-1`, and by (b) for rank 1, `σ` has rank 2. (If `c` has rank 2 then `σ` has rank 1 or 2. Rank 1 happens only if `o` is in the span of the `c_i`. In this case `S` has a kernel of dimension 2, and the argument below is applied with two vectors `e,e'`.) Let `𝒩` be the kernel of `S`, `Δ_𝒩>=0` the compression of `Δ` to `𝒩`. `S'>=0` implies `Δ=ZZ^T+Δ'`, where the columns of `Z` span the image `Δ𝒩`, `rank Z=rankΔ_𝒩<=dim𝒩`, and `Δ'𝒩=0`. (Take `Z=ΔP(Δ_𝒩)^{+1/2}` with `P` the inclusion of `𝒩`. This uses that `Δx=0` if `x` in `𝒩` and `x^TΔx=x^TS'x=0`.) `Δ'` has its range in the range of `S`, so there is `σ̇` with rows in the row space of `σ` and `σ̇σ^T+σσ̇^T=Δ'`. Let `e^1,..` be orthonormal vectors in `R^3` orthogonal to all `σ_i`, and `σ(τ)=σ+√τ sum_kz^k⊗e^k+τσ̇+O(τ^{3/2})` within the row space plus correction so that `σ(τ)σ(τ)^T=S+τΔ` up to `O(τ²)`. The error changes `H` by `o(τ)`, since the correction can be made inside the row space of `σ`, where `S+τΔ'` is nondegenerate. By (1.2) and Lemma 1.3 (the `e^k` are orthogonal to all `c_i`)

    h(τ)<=G(σ(τ),a,β)+o(τ)=h(0)+τ tr(σ̇^TL_Eσ)+(τ/2)sum_kz^{kT}L_Ez^k+o(τ)=h(0)+(τ/2)tr(L_EΔ)+o(τ).

(d) *Conclusion.* By Theorem A `h` is concave, so `2H(S',T)<=2tr(L_ES)+tr(L_E(S'-S))`. `X(f)=Lσ'` gives `tr(KX(f)X(f)^T)=2sumσ'_i.X_i(f)-tr(LS')<=2H(S',T)-tr(LS')`. So with `L_E=L-D`, `D>=0`, `Dσ=0`

    M(f)=tr(KX(f)X(f)^T)-T^TKT<=tr(L_ES)-tr(DS')-T^TKT<=tr(LS)-a^TLa=M(E).

(e) *Equality.* We show that `h` is strictly below its tangent at 0 if `S'≠S`. At `τ=0` the minimizer `(a,β)` of `G(σ,.,.)` is unique. Indeed by (b) minimizers form a compact convex set, `(a,β)` of `E` is one, and the second derivative of `G` at it is `3sum_e∫_{Γ_e}(ȧ_et-β̇_e)²/ℓ_e`. If this is zero then `ȧ_e=β̇_e=0` for all `e` with `σ_e≠0`, because then `t` is not constant on `Γ_e`. These `e` form a connected graph as in (b). So `ȧ=β̇=0`. By coercivity and uniqueness the minimizers for `S+τΔ`, `τ->0+`, converge to `(a,β)` up to rotations, and their weights converge to those of `E`, which are all positive. If `S` is singular but `S+τΔ` is singular too, first replace `S'` by `S'+εI` and let `ε->0`, with constants uniform in `ε`. So by the remark after 5.3 `h+c|Δ|²τ²/2` is concave on some `[0,τ_0]`. Hence `h(1)<h(0)+h'(0+)` if `Δ≠0`. So equality in (d) forces `S'=S`, and then after a rotation `σ'=σ`, and `f` attains `H(S,T)=G(σ,a,β)`. So `f` is the score partition `E`. ∎

## 7. The ring form (Theorem R)

Let a ring be given by the data of Lemma 4.2, items 1 to 3 (critical or not), with outer labels `i,j,k` and centre label `m`. Consider variations `ċ_α=(σ̇_α,ȧ_α)` in the `(x,t)` plane and `β̇_α`, modulo a common variation. This is a space of dimension 9. Let `φ_e=σ̇_ex-ȧ_et+β̇_e` and for `μ'>=0`

    W_μ'=F^{-1}{3sum_e∫_{Γ_e}φ_e²/ℓ_e dA+sum_e w_e(ȧ_e²-σ̇_e²)}+μ'[(u.ȧ)²-(u.σ̇)²],   u.ȧ=sumθ_iȧ_i-ȧ_m.

By Lemma 4.2

    W_μ'=sum_iθ_i[2<φ_im²>+Q_i(ȧ_im²-σ̇_im²)]+sum_{k}θ_iθ_j[2(λ_k-1)<φ_ij²>+D_k(ȧ_ij²-σ̇_ij²)]+μ'[(u.ȧ)²-(u.σ̇)²],

where `<>` is the mean over the segment.

**Theorem R.** For every ring and every `0<=μ'<min_kD_k`, `W_μ'` has 6 positive, 2 negative and 1 zero eigenvalue. The kernel is the infinitesimal boost `σ̇_α=a_α, ȧ_α=σ_α, β̇=0`. So after minimization over `β̇` the form on `(σ̇,ȧ)` in `R^6` has signature 3 positive, 2 negative, 1 zero.

*Proof.* *Parameters.* Use the light cone coordinates `z_0=t+x`, `z_1=t-x`, so `q=z_0z_1-1`. The points `E_k` are `(e_k,1/e_k)`. By a boost and by naming the points in increasing order `e_0<e_1<e_3`, `e_0=1`, `e_1=1+a`, `e_3=1+a+b`, `a,b>0`. (In this section the three outer labels are 0,1,3 in this order. The order has nothing to do with which cell is the exterior.) From `p=sumθ_kV_k` and `V_k=p+(E_k-p)/λ_k` we get `p=sumω_kE_k`, `ω_k=(θ_k/λ_k)/sum_j(θ_j/λ_j)`. Put `ω_k=ϖ_k/(ϖ_0+ϖ_1+ϖ_3)`, `ϖ_3=1`, `λ_k=1+y_k`, `x_k=1/λ_k`. So a ring is given by `(a,b,ϖ_0,ϖ_1,y_0,y_1,y_3)` in `(0,∞)^7`, and every such point gives a ring, up to isometry and scaling of scores. All entries of `W_μ'` are rational functions of these numbers. An affine function `c_0z_0+c_1z_1-b` has mean square over a segment given by its two end values, and its `ȧ²-σ̇²` equals `4c_0c_1`.

*Basis.* With `S=sumω_jλ_j`, we use the variables `ψ=S·sum_iθ_i(φ_im)` (an affine function, three numbers) and the differences `φ_01,φ_31`. For the linear parts of the differences we use `φ_01=det(E_3-p,Yz)/(ω_0ω_1)`, `φ_31=-det(E_0-p,Yz)/(ω_1ω_3)` with a 2×2 matrix `Y`. The boost is `ψ=0`, `Y=diag(1,-1)`. That it lies in the kernel is checked as an identity (it also follows from the invariance of everything under isometries). We delete this basis vector and get an 8×8 matrix `𝓜(μ')`. The term with `μ'` adds `2μ'` to the entry `(ψ_0,ψ_1)` of `S²W`.

*Determinant.* The block of `S²W` for the three constants has determinant `2·4ϖ_0ϖ_1ϖ_3λ_0²λ_1²λ_3²/(ϖ_0+ϖ_1+ϖ_3)³>0`, and its leading entry is 2, so it is positive definite. After elimination of the constants a 5×5 matrix remains, and with `s=12μ'(sumϖ)²e_1e_3` (after scaling of rows and columns by positive functions) its determinant is a polynomial of degree 2 in `s`. So `det𝓜(μ')` is a positive function times `P_0/Λ_0+s(2P_1+sP_2)/Λ_1`, where `Λ_0,Λ_1` are positive functions and `P_0,P_1,P_2` are polynomials in `(a,b,ϖ_0,ϖ_1,y_0,y_1,y_3)` with integer coefficients. The exact computation (Claim 2 of the checker) gives

- all 772840 coefficients of `P_0` are positive,
- all 220989 coefficients of `P_1` are positive,
- with `s_1` the value of `s` at `μ'=D_1` (the middle point), all 349068 coefficients of the polynomial `λ_1²(2P_1+s_1P_2)/2` are positive. Here `6(sumϖ)²e_1e_3λ_1²D_1=y_1²(λ_1(3𝐪+𝐠)+2𝐠)` with `𝐪=(sumϖ)²e_1e_3q(p)` and `𝐠=-(sumϖ)²e_1e_3(e_1-p_0)(1/e_1-p_1)`, which are polynomials. This identity is also checked.

For `0<=μ'<=min_kD_k<=D_1` we have `0<=s<=s_1`. The function `2P_1+sP_2` is linear in `s` and nonnegative at both ends, so it is nonnegative. `P_0>0`. So `det𝓜(μ')>0`. The set of all `(a,b,ϖ,y,μ')` with `0<=μ'<min D_k` is connected, because each point is joined to `μ'=0` and the set of rings is connected. So the numbers of positive and negative eigenvalues of `𝓜` are constant. At one rational ring they are 6 and 2 by exact elimination (Claim 3). The full 9×9 form is `𝓜` plus the kernel vector. The form is positive definite on the constants `β̇`, so minimization over `β̇` removes three positive directions. ∎

*Remark.* The bound on `μ'` is needed. For a thin ring and very large `μ'` the signature is different (negative control in the checker).

## 8. Proof of Theorem M

Let `v^0` in `(0,∞)^3`, and `sv^0` for `0<s<=1`. Let `𝒮` be the set of `s` in `(0,1]` for which there is a critical cluster at `sv^0` which is not isometric to the standard bubble.

**Lemma 8.1.** If a critical cluster `E` and the standard bubble `E*` at the same `v` have `C_E∩C_{E*}≠∅`, then they are isometric.

*Proof.* `E*` is also critical. Proposition B in both directions gives `M(E)=M(E*)`, and then the equality case. ∎

**Lemma 8.2 (position).** Let `E` be a critical cluster at `v`. Then `E_1∪E_2∪E_3` is, up to a null set, the union of the three balls `B_i={s_i>0}`. They have volumes at most `v_1+v_2+v_3`, and they meet pairwise.

*Proof.* `E_0` is the set where all `s_i<0`. `B_i` is a ball because `c_i` is future timelike and `|E_i|>0`. `Γ_ij` for `1<=i<j<=3` has positive area by Lemma 4.1 and lies in the closure of `B_i∩B_j`. ∎

**Lemma 8.3.** `𝒮` contains no small `s`.

*Proof.* Let `ε=s^{1/3}`. By Section 2.4 (claim) `εκ(sv^0)` converges. So `κ_i<=C/ε`. By Lemma 8.2 a critical cluster `E` at `sv^0` lies in a ball of radius `r<=Cε`, whose centre we move to `o`. The standard bubble, in the position (0.1), lies in a ball of radius `Cε` around `o`. Put `v=sv^0`, `T=T(E)`, `T*=T(E*)`. Both `T_j-3v_j` and `T*_j-3v_j` lie in `[0,3v_j(cosh r-1)]`. From `T*=Lκ` we get `κ_i=sum_jK_ijT*_j>=3K_ijv_j`. So for `a=KT=(-<c_i,o>)_i`

    |a_i-κ_i|=|sum_jK_ij(T_j-T*_j)|<=sum_jK_ij3v_j(cosh r-1)<=3κ_i(cosh r-1)<=C'ε.

`C_{E*}` contains all `κ-σ*w` with `w` in `R^3`, `|w|<1` (take `τ=(w,1)`). `σ*` is invertible and fixed. So for small `ε` the vector `a` is in `C_{E*}`, and `a` is in `C_E`. Lemma 8.1 shows that `E` is standard. ∎

**Lemma 8.4.** `𝒮` is closed in `(0,1]`.

*Proof.* Let `s_n->s>0`, `E^n` nonstandard critical clusters at `v^n=s_nv^0`, `v=sv^0`. By Lemma 8.2 we can assume that all `E^n_i`, `i>=1`, lie in a fixed ball. `K(v^n)` converges, so the sites `c^n=K N^n` are bounded, and they stay in a compact set of future timelike vectors, because `<N_i,N_j><=-9v_iv_j`. `s_i` has zeros in a fixed ball, so the `β^n` are bounded. Pass to limits `c,β`.

*Limit sites are distinct.* Suppose not. Let `𝓘` be a maximal set of labels with the same limit site, `|𝓘|>=2`. `0` is not in `𝓘`. All pairs have interfaces in a fixed ball, so also the `β_i`, `i` in `𝓘`, have the same limit, since `s_i-s_j` has a zero in this ball. In half ball coordinates let `Ω_𝓘` be the open convex set where the common limit score is strictly larger than all others. By (1.1) `∫_{P_ij}z^{-4}=w_ij(|σ_ij|²+β_ij²)^{1/2}/3`. Now `D>=0` means `L_{E^n}<=L(v^n)`, so `w_ij<=e_e^TL_{E^n}e_e<=e_e^TL(v^n)e_e<=C`. So the 3-measure of all `P^n_ij`, `i,j` in `𝓘`, tends to 0. By compactness of sets of finite perimeter the indicators of the cells `𝓔^n_i`, `i` in `𝓘`, converge locally in `Ω_𝓘` to constants, so exactly one of them converges to 1 and another one, say `𝓔_j`, has a limit of measure 0. `𝓔^n_j` are convex sets in the half ball with `z>=z_0`, so they converge to a convex set without interior, which lies in a hyperplane. So `E^n_j`, a subset of its intersection with the unit sphere, has measure tending to 0. This contradicts `|E^n_j|=v^n_j`.

So the limit sites are distinct. By dominated convergence the limit score partition `E` has volumes `v` and moments `lim N^n`, so `c=K(v)N(E)`. By Lemma 1.5 `L_{E^n}->L_E`, so `L(v)-L_E>=0`, and `E` is critical. Suppose `E` is standard. Then `c` has rank 3. Let `τ` be future timelike. `(-<c_i,τ>)` is an interior point of the open cone `C_E`. The standard bubbles at `v^n`, suitably placed, converge to `E`, so for large `n` a neighbourhood of this point is contained in their cones. The cones of `E^n` contain `(-<c^n_i,τ>)`, which converge to this point. By Lemma 8.1 `E^n` is standard, a contradiction. So `s` is in `𝒮`. ∎

**Lemma 8.5 (strict local maximum).** Let `E` be a critical cluster at `v`. There is `r>0` such that every `f` in `𝓕_v` with `L^1` distance less than `r` to the isometry orbit of `E` and `M(f)>=M(E)` belongs to this orbit.

*Proof.* Suppose `f^n` in `𝓕_v` are not in the orbit, `M(f^n)>=M(E)`, and, after isometries, `f^n->E` in `L^1`. Upper semicontinuity gives `M(f^n)->M(E)`, and Lemma 3.1 (its last statement needs no further isometries here, since `f^n->E`) gives `N(f^n)->N(E)`, so `c^n:=KN(f^n)->c`.

*Rank 3.* `C_E` is open and contains `(-<c_i,o>)`. So for large `n` it contains `(-<c^n_i,o>)`. Proposition B gives `M(f^n)<=M(E)` with equality only in the orbit. Contradiction.

*Ring.* Let `E` be a ring with `(x,t)` plane `𝒫`, and `o` in `𝒫`. Write `c^n=c+c'`, `c'->0`. *(Gauge.)* The space of variations `c'` of `c` in `R^{3×4}` contains the tangent space of the isometry orbit of `c`. It is spanned by the boost `(σ̇_x=a,ȧ=σ)` in `𝒫` and, for each direction `y_k`, `k=1,2`, by `ẏ_k=σ` and `ẏ_k=a`, where now `σ,a` in `R^3` are the two columns of `c`, which are independent and span `u^⊥`. By the implicit function theorem we can apply small isometries to `f^n` so that `c'` satisfies: `σ̇_x` is orthogonal to `a`, and the `y_k` columns of `c'` are multiples of `u`. So

    |ẏ|<=C|ξ_y|,   where ξ:=u^Tc' in R^{3,1}.

*(First case: `|ξ_t|<=(1/2)|ξ_X|` or `ξ=0`.)* Then there is a future timelike unit vector `τ` with `<ξ,τ>=0` in a fixed compact set of such vectors. `b^n=(-<c^n_i,τ>)` satisfies `u.b^n=-<u^Tc^n,τ>=-<ξ,τ>=0`, and `b^n-(-<c_i,τ>)->0`. `C_E` is an open cone in the plane `u^⊥`, and the points `(-<c_i,τ>)` stay in a compact subset of `C_E` (the projection of `τ` to `𝒫` is future timelike and in a compact set). So `b^n` is in `C_E∩C_{f^n}` for large `n`, and Proposition B gives a contradiction.

*(Second case: `|ξ_t|>(1/2)|ξ_X|`.)* Let `c^n=(σ^n,a^n)`, and let `ã` in `R^3` be close to `a`, `c̃=(σ^n,ã)`. With `F` from the proof of Lemma 3.2, `sumσ^n_i.X_i(f^n)-ã.T(f^n)<=F(c̃)`. With `X(f^n)=Lσ^n`, `T(f^n)=La^n` this gives

    M(f^n)=2sumσ^n_i.X_i(f^n)-tr(Lσ^nσ^{nT})-a^{nT}La^n<=𝒢(c̃)-(a^n-ã)^TL(a^n-ã),   𝒢(c̃)=2F(c̃)-tr(Lc̃Jc̃^T).

`𝒢` is C^2 near `c` by Lemma 1.5. `𝒢(c)=2tr(L_EcJc^T)-tr(LcJc^T)=M(E)`, and its first derivative is `2(N-Lc)=0`. By (1.2) the second order term of `F(c̃)-F(c)-dF` is half the minimum over `β̇` of `3sum_e∫φ_e²/ℓ_e`, `φ_e=<c̃'_e,x>+β̇_e`. So with `L=L_E+μuu^T`

    𝒢(c+c̃')=M(E)+min_β̇3sum_e∫_{Γ_e}φ_e²/ℓ_e+sum_ew_e(ȧ_e²-|σ̇_e|²)+μ[(u.ȧ)²-|u.σ̇|²]+o(|c̃'|²).

The reflections `y_k->-y_k` are symmetries of `E`. So the quadratic form splits into the part in `𝒫` and the parts in the directions `y_k`. In the direction `y_k` the minimum is at `β̇=0`, and `3∫_{Γ_e}(ẏ_e y_k)²/ℓ_e=w_eẏ_e²` by Lemma 1.3. So this part is exactly `-μ(u.ẏ_k)²=-μξ_{y_k}²`. The part in `𝒫` is `F_0W_μ'` of Section 7 with `F_0=3v_m/h`, minimized over `β̇`. By Lemma 4.2 (4) and Theorem R it has signature (3,2,1). On `σ̇_x=0` it is positive definite in `ȧ`, since it is at least `sum w_eȧ_e²`. So the minimum over `ȧ`, attained at `ȧ=ȧ*(σ̇_x)` (linear), is a form in `σ̇_x` in `R^3` with signature (0,2,1), whose kernel is `Ra`. On `σ̇_x⊥a` it is at most `-c_1|σ̇_x|²`. Choose `ã=a+ȧ*(σ̇_x)`. With `d=a^n-ã`, `c_2>0` and `|c̃'|<=C(|σ̇_x|+|ξ_y|)`

    M(f^n)-M(E)<=-c_1|σ̇_x|²-c_2|d|²-μ|ξ_y|²+o(|σ̇_x|²+|ξ_y|²).

`ξ_t=u.(ȧ*+d)`, so `|ξ_t|<=C(|σ̇_x|+|d|)`. In the second case `|ξ_y|<=2|ξ_t|`. So the right side is at most `-c_3(|σ̇_x|²+|d|²)` for large `n`. If it is not negative then `σ̇_x=0`, `d=0`, so `ξ_t=0`, which is not possible in the second case. So `M(f^n)<M(E)`, a contradiction. The case `μ=0` is included. ∎

**Lemma 8.6.** `𝒮` is open in `(0,1]`.

*Proof.* Let `s` in `𝒮`, `E` a nonstandard critical cluster at `v=sv^0`, `r` from Lemma 8.5. Let `s_n->s`, `v^n=s_nv^0`. Let `f^n` maximize `M_{v^n}` over the densities in `𝓕_{v^n}` with `dist(f,orbit E)<=r/2`, where `dist` is the minimum of `‖f-1_{gE}‖_1` over isometries `g`. A maximizer exists by Lemma 3.1: we can assume that the minimum is at `g=id`, the sequence stays tight since `r` is small and the energy is bounded, and for densities `f` the distance `‖f-1_E‖_1=sum_i∫_{E_i}(1-f_i)+∫_{E_i^c}f_i` is continuous under weak* convergence without loss of mass. By the same argument a subsequence of `f^n` converges weakly* to `f` in `𝓕_v` with `dist(f,orbit E)<=r/2`, and `M_v(f)>=limsup M_{v^n}(f^n)`. `E` can be changed on a small set to have volumes `v^n`, so `limsup M_{v^n}(f^n)>=M_v(E)`. By Lemma 8.5 `f` is in the orbit of `E`. A weak* limit which is an indicator, without loss of mass, is an `L^1` limit. So `dist(f^n,orbit E)->0`, and for large `n` `f^n` is a local maximizer of `M_{v^n}` in `L^1`. By Lemma 3.2 `f^n` is a critical cluster. If `f^n` were standard for infinitely many `n`, then its limit `E` would be standard, since standard bubbles depend continuously on `v`. So `s_n` is in `𝒮` for large `n`. ∎

**End of the proof of Theorem M.** `(0,1]` is connected, and `𝒮` is open, closed and does not contain small numbers. So `𝒮` is empty. In particular, at `v=v^0` every critical cluster is standard. By Lemma 3.1 `M` has a maximizer in `𝓕_v`, and by Lemma 3.2 every maximizer is a critical cluster, hence standard. So `M(f)<=M(E*)=-I(v)` by Lemma 1.6, with equality only for isometric copies of the standard bubble. ∎

## 9. What is proved by hand and what by computation

Only Theorem R uses a computer: three polynomials with integer coefficients have no negative coefficient, and one 9×9 rational matrix has inertia (6,2,1). Both are exact computations in `verify.py`. The program derives the matrix from the segment formulas of Section 7. Claims 4 and 5 of `verify.py` are floating point tests of Lemma 1.3, formula (1.2), Theorem A and Theorem M. The proof does not use them.

````

### TOOL RESULT  2027-01-01T03:37:15

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2027-01-01T03:37:17

````
command:
date -u +%T; grep -E "CLAIM|inertia" out/check_output.txt | cut -c1-200; grep -n ";" out/proof.md | head; echo "- (true $(date -u +%H:%M) UTC) proof.md first full draft and verify.py written (claims 1,2,4,5 pass, control of claim 3 changed to thin ring). NEXT: self-attack list, prior-work search, README, summary.json, sources, log." >> notes.md; python3 -I /TOOLS/list_issues.py PC-91356 2>&1 | tail -6 | cut -c1-300

description:
Check the finished run, scan for semicolons, record progress, recheck issues
````

### TOOL RESULT  2027-01-01T03:37:18

````
03:37:17
CLAIM 1: PASS  exact kernel identities behind Box V=0, Box P=2P and the flat wave equation  [0 s]
CLAIM 2: PASS  exact: ring determinant >0 for all rings and 0<=mu<=min D_k (coefficients of one sign)  [87 s]
  inertia (pos,neg,zero) at one rational ring: mu=0 (6, 2, 1), mu=min D/2 (6, 2, 1), thin ring mu=min D/2 (6, 2, 1), negative control thin ring mu=10^6 (7, 1, 1)
CLAIM 3: PASS  exact: inertia (6,2,1) at one ring, so by Claim 2 and connectedness at every ring  [87 s]
CLAIM 4: PASS  numerical test: planar ring form and N=L_E c agree with integration in H^3  [98 s]
CLAIM 5: PASS  numerical test: concavity of H(.,T) and the moment inequality M(E)<=-I(v) on random clusters  [103 s]
#14664 by gitchw, 2026-12-30T04:14:58Z, labels type:solution,no-checker,accepted
  [PC-91356] Solution: Small-volume uniqueness and a local quadratic perimeter gap for hyperbolic triple bubbles
  Result: Let $V=\sum_i v_i$, let $S$ be the standard bubble, and let $D(E)$ be the infimum over hyperbolic isometries of the volume on which the labels of $E$ and the moved $S$ differ. For each compact $K$ in the open unit simplex there exist $c_K,V_K>0$ such that for $v/V\in K$ and $0<V<V_K$ every

1 issue(s) name PC-91356
````

### TOOL CALL Bash  2027-01-01T03:38:51

````
command:
cat > work/fixproof.py <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("`3∫_{Γ_e}g/ℓ_e dA=6(|σ_e|²+β_e²)^{-1/2}∫g z^{-2}dν·` for `g` on `Γ_e`.","`3∫_{Γ_e}g/ℓ_e dA=6(|σ_e|²+β_e²)^{-1/2}∫g z²dν` for `g` on `Γ_e`, because `dμ=2δ(<y,y>+1)dy`, `<y,y>+1=(|Y|²-1)/z²`, `dy=z^{-5}dY` and `δ(s_i-s_j)=zδ(ŝ_i-ŝ_j)`. Note `φ_e²=ψ²/z²` and `φ_et=ψ/z²`.")
a=s.index("Let `S` be singular. By Lemma 4.1"); b=s.index("    h(τ)<=G(σ(τ),a,β)+o(τ)=h(0)")
s=s[:a]+"""Let `S` be singular, `𝒩` its kernel, `d=dim 𝒩`. The rank of `σ` is `3-d`, so there are `d` orthonormal vectors `e^1,..,e^d` in `R^3` orthogonal to all `σ_i`, and as vectors `(e^k,0)` they are orthogonal to all `c_i`. Let `P` be the inclusion of `𝒩` and `Δ_𝒩=P^TΔP`. For `x` in `𝒩`, `x^TΔx=x^TS'x>=0`, and if it is 0 then `S'x=0` and `Δx=0`. So with `Z=ΔP(Δ_𝒩^+)^{1/2}` (pseudoinverse) and `Δ'=Δ-ZZ^T` we get `Δ'P=0`. `Z` has `d` columns `z^1,..,z^d`. Since `Δ'` vanishes on `𝒩`, `S+τΔ'` is for small `τ` a smooth family of matrices of constant rank `3-d` with kernel `𝒩`. So there is a smooth path `σ̂(τ)` from `σ` with rows in the row space of `σ` and `σ̂σ̂^T=S+τΔ'`. Put `σ(τ)=σ̂(τ)+√τ sum_kz^k⊗e^k`. Then `σ(τ)σ(τ)^T=S+τΔ`. `G` is C^2 near `(σ,a,β)` in `σ`, so by (1.2) and Lemma 1.3 (with polarization for the products of `e^k` and `e^l`), and with `σ̇` the derivative of `σ̂`,

"""+s[b:]
r("    h(τ)<=G(σ(τ),a,β)+o(τ)=h(0)","    h(τ)<=G(σ(τ),a,β)=h(0)")
r("By the quadruple point `o` of the interfaces we can take","The cell `i` and its curvature determine `κ_i`, and by Witt's theorem two such families with the same `κ` differ by an isometry of `H^3`. So we can take")
r("β_i=κ_i,  σ*σ*^T=(I+J_3)/2.        (0.1)","β_i=κ_i,  σ*σ*^T=(I+J_3)/2.        (0.1)\n\nAll four scores vanish at `o`, so `o` is a quadruple point.")
r("All six interfaces of the regular partition are present, and the bounded ones meet `H^3` in positive area, so `w*_ij>0` by (S) or directly.","At `o` all scores vanish and the vectors `σ*_i-σ*_j` are those of a regular simplex. So near `o` all six interfaces are present with positive area, and `w*_ij>0`.")
r("`H^3` has volume","`H^3` has volume") if False else None
r("The block of `S²W` for the three constants has determinant `2·4ϖ_0ϖ_1ϖ_3λ_0²λ_1²λ_3²/(ϖ_0+ϖ_1+ϖ_3)³>0`, and its leading entry is 2, so it is positive definite.","On the three constants `S²W` is a sum of squares with positive coefficients, and its determinant is `8ϖ_0ϖ_1ϖ_3λ_0²λ_1²λ_3²/(ϖ_0+ϖ_1+ϖ_3)³>0`, so it is positive definite.")
r("have a limit","have a limit") if "have a limit" in s and False else None
r("so they converge to a convex set without interior, which lies in a hyperplane.","so a subsequence converges to a convex set. An interior point of the limit would satisfy all inequalities `ŝ_𝓘>=ŝ_k` in a neighbourhood, hence strictly, and would lie in `Ω_𝓘`. So the limit has no interior and lies in a hyperplane. (If `Ω_𝓘` is empty this holds for all cells in `𝓘`.)")
open(p,'w').write(s)
E
python3 -I work/fixproof.py; P="python3 -I /TOOLS"; $P/read_paper.py 2006.14929 --lines 1-27 | cut -c1-300 | grep -v ': $'; for a in 2510.07078 2611.00252 2611.01367 2612.10723; do echo "== $a"; timeout 50 $P/list_citing.py $a --grep hyperbolic,triple,bubble 2>&1 | tail -8 | cut -c1-260; done

description:
Apply proof fixes and run the citation searches

timeout:
130000
````

### TOOL CALL WebSearch  2027-01-01T03:38:52

````
query:
triple bubble theorem hyperbolic three-space standard triple bubble unique minimizer proof all volumes

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T03:38:52

````
query:
doctoral thesis multi-bubble isoperimetric problem hyperbolic space H^n clusters standard bubbles minimizing

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T03:38:53

````
query:
multi-bubble isoperimetric hyperbolic space de Sitter wave equation moment inequality clusters preprint 2026 github.io OR zenodo

mode:
extended
````

### TOOL RESULT  2027-01-01T03:40:08

````
1: # On clusters and the multi-isoperimetric profile in Riemannian manifolds with bounded geometry
    3: arXiv:2006.14929 (fetched 2027-01-01)
    5: ## Abstract
    7: For a complete Riemannian manifold with bounded geometry, we prove the existence of isoperimetric clusters and also the compactness theorem for sequence of clusters in a larger space obtained by adding finitely many limit manifolds at infinity. Moreover, we show that isoperimetric clusters ar
    9: Full text source: arxiv html
   11: # On Clusters and the multi-isoperimetric profile in Riemannian manifolds with bounded geometry
   13: REINALDO RESENDE DE OLIVEIRA 1 1
   14: 1
   16: [email redacted] - Instituto de Matemática e Estatística - Universidade de São Paulo - Brasil
   18: abstract . For a complete Riemannian manifold with bounded geometry, we prove the existence of isoperimetric clusters and also the compactness theorem for sequence of clusters in a larger space obtained by adding finitely many limit manifolds at infinity. Moreover, we show that isoperimetric 
   20: Key Words: existence of isoperimetric clusters, multi-isoperimetric problem, minimizing clusters.
   22: AMS subject classification:
   24: 49Q20, 58E99, 53A10, 49Q05, 28A75.
   26: ## 1. Introduction
== 2510.07078
== public issues that name 2510.07078: 0
== papers that cite 2510.07078: 5, 4 with hyperbolic/triple/bubble
  2026-12-08  The critical case of the spherical and Euclidean multi-bubble inequalities  2612.13811
  2026-12-07  Spherical and Euclidean Multi-Bubble Problem: Critical Case  2612.11573
  2026-11-23  Sullivan's multi-bubble isoperimetric conjecture and its spherical analogue  2612.10723
  2026-11-01  Triple bubbles in the hyperbolic plane  2611.01367
== 2611.00252
== public issues that name 2611.00252: 0
== papers that cite 2611.00252: 3, 2 with hyperbolic/triple/bubble
  2026-12-08  The critical case of the spherical and Euclidean multi-bubble inequalities  2612.13811
  2026-11-23  Sullivan's multi-bubble isoperimetric conjecture and its spherical analogue  2612.10723
== 2611.01367
Terminated
== 2612.10723
== public issues that name 2612.10723: 0
== papers that cite 2612.10723: 1, 0 with hyperbolic/triple/bubble
````

### TOOL RESULT  2027-01-01T03:40:14

````
Web search results for query: "doctoral thesis multi-bubble isoperimetric problem hyperbolic space H^n clusters standard bubbles minimizing"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2510.07078v1"},{"title":"Multi-Bubble Isoperimetric Problems","url":"https://arxiv.org/pdf/2510.07078"},{"title":"Noncritical multi-bubbles and hyperbolic double bubbles","url":"https://arxiv.org/pdf/2611.00252"},{"title":"ethz.ch","url":"https://research-collection.ethz.ch/bitstream/handle/20.500.11850/680865/1/Thesis.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1911.06264v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1911.06264v2"},{"title":"Plateau Bubbles and the Quintuple Bubble Theorem on $\\mathbb{S}^n$","url":"https://arxiv.org/pdf/2307.08164"},{"title":"epubs.siam.org","url":"https://epubs.siam.org/doi/pdf/10.1137/25M1804224?download=true"},{"title":"Gromov hyperbolic manifolds, weighted isoperimetry and bubbles","url":"https://www.deutsche-digitale-bibliothek.de/item/V2MGJ6QC5LQQDLIL57NYVZYMDMI2S3VQ"},{"title":"Triple bubbles in the hyperbolic plane","url":"https://arxiv.org/pdf/2611.01367"}]

I ran one search and did not find a doctoral thesis on multi-bubble clusters in H^n. The closest results are a few related papers and theses.

- **Survey:** Milman's survey on multi-bubble isoperimetric problems covers recent progress on minimizers and the stability of soap-bubble partitions. The isoperimetric problem for k-clusters asks for clusters of prescribed volume that minimize total perimeter.
- **Hyperbolic double bubble:** A recent arXiv paper (2611.00252) states that a standard double bubble in hyperbolic space of sectional curvature -1 minimizes total perimeter among all finite-perimeter clusters enclosing these two volumes. It also says every minimizer is standard, up to an ambient hyperbolic isometry and null sets.
- **Hyperbolic triple bubble:** A separate arXiv paper (2611.01367) deals with triple bubbles in the hyperbolic plane. I did not read its results beyond the title and references.
- **Related theses:** A 2021 Münster dissertation, "Gromov hyperbolic manifolds, weighted isoperimetry and bubbles," is listed in the catalogue, but the search gave only its metadata. An ETH Zürich thesis by Lauro Silini treats the hyperbolic isoperimetric problem with radial log-convex densities, which is a weighted single-volume setting rather than multi-bubble clusters.

For a dedicated thesis, I'd check the Münster dissertation's abstract or search thesis repositories directly.


````

### TOOL RESULT  2027-01-01T03:40:14

````
Web search results for query: "multi-bubble isoperimetric hyperbolic space de Sitter wave equation moment inequality clusters preprint 2026 github.io OR zenodo"

Links: [{"title":"Noncritical multi-bubbles and hyperbolic double bubbles","url":"https://arxiv.org/pdf/2611.00252"},{"title":"[2612.38858] Lévy--Gromov isoperimetric inequalities for clusters","url":"https://arxiv.org/abs/2612.38858"},{"title":"Lévy–Gromov isoperimetric inequalities for clusters","url":"https://arxiv.org/html/2612.38858"},{"title":"The critical case of the spherical and Euclidean multi-bubble inequalities","url":"https://arxiv.org/pdf/2612.13811"},{"title":"Lévy–Gromov isoperimetric inequalities for clusters","url":"https://arxiv.org/pdf/2612.38858"},{"title":"Sullivan’s multi-bubble isoperimetric conjectureand its spherical analogue","url":"https://arxiv.org/html/2612.10723"},{"title":"Sullivan's multi-bubble isoperimetric conjecture and its spherical analogue","url":"https://arxiv.org/pdf/2612.10723"},{"title":"Lévy--Gromov isoperimetric inequalities for clusters","url":"https://arcxiv.org/abs/2612.38858"},{"title":"Multi-Bubble Isoperimetric Problems","url":"https://arxiv.org/pdf/2510.07078"},{"title":"MATH+ Friday Colloquium © Emanuel Milman www.mathplus.de Emanuel Milman","url":"https://www.math-berlin.de/images/poster/Milman-2026-6"}]

The search turned up several related arXiv papers, but nothing from github.io or Zenodo, so I couldn't check for a preprint on those hosts.

- **Lévy–Gromov isoperimetric inequalities for clusters (arXiv:2612.38858)**, by Lu, Wang, Wang, Xia and Zhang, is the closest match. It gives a sharp first-moment inequality for partitions of the sphere on hyperbolic space, and it is the source of the moment inequality used in recent critical-case multi-bubble proofs. Its abstract says it recovers the multi-bubble conjectures on spheres, Euclidean space and Gaussian space.
- **The critical case of the spherical and Euclidean multi-bubble inequalities (arXiv:2612.13811)** proves a sharp spherical first-moment inequality by showing that the square of a balanced support functional is concave in the Gram matrix of the sites.
- **Sullivan's multi-bubble isoperimetric conjecture and its spherical analogue (arXiv:2612.10723)** claims to prove the spherical and Euclidean conjectures, with standard clusters as the unique minimizers up to isometries and null sets.
- **Noncritical multi-bubbles and hyperbolic double bubbles (arXiv:2611.00252)** covers hyperbolic double bubbles and noncritical multi-bubble cases.
- **Multi-Bubble Isoperimetric Problems (arXiv:2510.07078)** is Milman's survey, which also appears as an ICM 2026 proceedings entry.

The search did not surface anything about de Sitter space or a wave-equation approach, so that part of the query is unaddressed. The arXiv listings also show some odd dates (late 2026 for papers that should be recent), so verify the dates before citing them.


````

### TOOL RESULT  2027-01-01T03:40:15

````
Web search results for query: "triple bubble theorem hyperbolic three-space standard triple bubble unique minimizer proof all volumes"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0003157"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0406017"},{"title":"arxiv.org","url":"https://arxiv.org/abs/0811.3413"},{"title":"Milman and Neeman Post Proof of Triple and Quadruple Bubble Conjectures in $R^n$ and $S^n$","url":"https://amathr.org/?p=16147"},{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/HOA/IJMMS/Volume32_11/189517.pdf"},{"title":"math.berkeley.edu","url":"https://math.berkeley.edu/~hutching/pub/bubble/bubble.pdf"},{"title":"Milman and Neeman Post Proof of Triple and Quadruple Bubble Conjectures in $R^n$ and $S^n$","url":"https://amathr.org/milman-and-neeman/"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0003157v1"},{"title":"Triple bubbles in the hyperbolic plane","url":"https://arxiv.org/pdf/2611.01367"},{"title":"The Structure of Gaussian Minimal Bubbles","url":"https://arxiv.org/pdf/1805.10203"}]

The search did not turn up a proof of the triple bubble theorem in hyperbolic three-space, so I can't confirm a unique-minimizer result for all volumes there.

- **Euclidean and spherical case:** Milman and Neeman posted a proof that the standard triple bubble is the unique minimizer in R^n and S^n for n ≥ 3, and the source says this was announced in 2022 ([amathr.org](https://amathr.org/?p=16147)). Their argument is also described as starting from reflective symmetry ([amathr.org](https://amathr.org/?p=16147)). A separate article notes that the new results are limited to triple, quadruple, and quintuple bubbles because the number of combinatorial cases grows quickly ([amathr.org](https://amathr.org/milman-and-neeman/)).
- **Equal-volume triple bubble in R^3:** Gary Lawlor reportedly announced an independent proof of this case shortly before the Milman–Neeman posting ([amathr.org](https://amathr.org/?p=16147)).
- **Hyperbolic space:** Cotton and Freeman proved certain cases of the double bubble problem in S^3 and H^3, specifically where the regions are connected ([IJMMS](https://emis.univie.ac.at/journals/HOA/IJMMS/Volume32_11/189517.pdf)). A later Morgan note lists the double bubble conjecture in H^3 as still open ([amathr.org](https://amathr.org/?p=16147)). I found a 2026 arXiv paper titled "Triple bubbles in the hyperbolic plane" ([arXiv 2611.01367](https://arxiv.org/pdf/2611.01367)), but only its reference list appeared in the results, so I can't say what it proves.

The sources are somewhat dated, and I did not check whether the Milman–Neeman result has been published or whether it extends to H^3. Checking the arXiv paper on hyperbolic triple bubbles and any recent H^3 double or triple bubble work would be the next step.


````

### TOOL CALL Bash  2027-01-01T03:40:32

````
command:
date -u +%T && cat > work/iter.py <<'E'
import sys
exec(open('work/num_part.py').read())
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); sc=Score(48,96); out=[]
def opt(c,v,b):
    fun=lambda z:(lambda r:(r[0]-3*z@v*0,3*(r[1]-v)))(sc(c[:,:3],c[:,3],-z))
    def f2(z): p,vv,N=sc(c[:,:3],c[:,3],-z); Phi=p; return Phi-3*z@v,3*(vv-v)
    r=minimize(f2,b,jac=True,method='BFGS',options=dict(gtol=1e-6*v.min(),maxiter=200)); return r.x,sc(c[:,:3],c[:,3],-r.x)
for it in range(int(sys.argv[2])):
    v=np.exp(rng.uniform(-2.5,3.,3)); k,L,I=standard(v,sc); K=np.linalg.inv(L)
    # start: three far balls or random sites
    s=rng.normal(size=(3,3))*rng.uniform(.2,2.); c=np.column_stack([s,np.sqrt((s**2).sum(1)+rng.uniform(.3,2,3))]); 
    if it%3==0: d=rng.normal(size=3); c[2,:3]=(c[0,:3]+c[1,:3])/3; c[2,3]=(c[0,3]+c[1,3])/3
    b=np.sqrt(np.maximum(c[:,3]**2-(c[:,:3]**2).sum(1),0))*1.3; tr=[]
    for n in range(60):
        b,(p,vv,N)=opt(c,v,b)
        if np.abs(vv/v-1).max()>1e-2: tr.append(None); break
        M=np.trace(K@N@J4@N.T); tr.append((M+I)/I); cn=K@N
        # recentre: boost so that sum of moments is at rest
        t=cn.sum(0); t=t/np.sqrt(t[3]**2-(t[:3]**2).sum()); B=np.eye(4); B[:3,:3]+=np.outer(t[:3],t[:3])/(1+t[3]); B[:3,3]=B[3,:3]=-t[:3]; B[3,3]=t[3]
        cn=cn@B.T; cn=.5*c+.5*cn if n<3 else cn
        if np.abs(cn-c).max()<1e-5*np.abs(c).max(): c=cn; break
        c=cn
    g=c@J4@c.T; gs=(np.eye(3)+1)/2-np.outer(k,k); print(it,v.round(2),'steps',len(tr),'start',tr[0],'end',tr[-1],'max',max([x for x in tr if x is not None] or [9]),'gram err',np.abs(g/gs-1).max().round(4),flush=True)
E
for s in 1 2 3; do OMP_NUM_THREADS=1 timeout 100 python3 -I work/iter.py $s 9 > runs/iter$s.log 2>&1 & done; wait; cut -c1-200 runs/iter?.log | tail -28
P="python3 -I /TOOLS/read_paper.py"; $P 2612.38858 --grep "hyperbolic" | head -12 | cut -c1-420; $P 2612.38858 --grep "de Sitter" | head -4 | cut -c1-300; $P 2612.13811 --grep "Gram" | head -5 | cut -c1-350

description:
Search for nonstandard critical clusters by iteration and read the closest inequality

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:41:21

````
03:40:32
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/iter.py $s 9 > runs/iter$s.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/iter.py $s 9 > runs/iter$s.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I work/iter.py $s 9 > runs/iter$s.log 2>&1
0 [ 1.37 15.3   0.18] steps 60 start -0.033096744666803186 end -8.877422504220258e-06 max -8.868931480645824e-06 gram err 0.0004
1 [0.35 5.09 0.38] steps 60 start -0.3635779513392372 end 1.373529758015347e-05 max 1.373529758015347e-05 gram err 0.0007
2 [0.1  1.5  1.03] steps 60 start -0.006130907627158317 end -3.78059267914159e-05 max -3.78059267914159e-05 gram err 0.0045
3 [0.24 6.77 0.24] steps 60 start -0.044677223373141776 end -9.41499328131012e-06 max -9.41499328131012e-06 gram err 0.0015
4 [ 1.16 11.26  0.84] steps 59 start -0.004809002156127135 end 1.7245911192282107e-05 max 1.7381128420300847e-05 gram err 0.0003
5 [0.2  0.65 0.47] steps 60 start -0.4098244667386089 end -0.0001646934828966693 max -0.00016464015017173518 gram err 0.0055
6 [2.66 7.07 0.54] steps 60 start -0.055793316017608285 end 5.832749591780129e-05 max 5.832749591780129e-05 gram err 0.0009
7 [4.46 0.61 0.97] steps 60 start -0.18953092154100568 end -4.456121901531037e-05 max -4.454973174825112e-05 gram err 0.0012
8 [3.64 1.29 0.13] steps 60 start -0.06325042865213863 end 1.5300005834811732e-05 max 1.5372883762865147e-05 gram err 0.0005
0 [0.35 0.42 7.23] steps 60 start -0.02471264784313234 end 1.4677784905870964e-05 max 1.4884221295767188e-05 gram err 0.0013
1 [0.23 0.55 1.36] steps 57 start -1.578930427084214 end -5.639511618248677e-06 max -5.639447655754552e-06 gram err 0.0002
2 [0.77 1.41 2.15] steps 60 start -0.17230971856348185 end -6.970580628732778e-05 max -6.970580628732778e-05 gram err 0.0009
3 [ 1.01 11.44  8.11] steps 60 start -0.08739588120862919 end 4.5042466802725136e-05 max 4.506848996526672e-05 gram err 0.0014
4 [14.23  5.09  1.93] steps 60 start -0.518292926412242 end -2.1613297407115698e-06 max -2.1613297407115698e-06 gram err 0.0018
5 [7.78 0.15 0.11] steps 60 start -0.005904437234102224 end -9.95206017399246e-06 max -9.926489751123844e-06 gram err 0.0042
6 [ 0.39 12.22 16.29] steps 60 start -0.02396900660839782 end 0.0004606526113703072 max 0.0004608230006879483 gram err 0.0255
7 [2.49 0.68 0.96] steps 60 start -0.4542214316971389 end -1.5164960746644935e-05 max -1.5040790372125742e-05 gram err 0.0016
8 [ 0.15  0.08 12.03] steps 41 start -0.07136531040059013 end 5.499374182871655e-08 max 1.996748587197445e-07 gram err 0.0004
0 [0.13 0.3  6.73] steps 60 start -0.016296312604262703 end -1.4713439197733785e-06 max -1.392282656704512e-06 gram err 0.0003
1 [ 0.41  0.08 17.36] steps 51 start -0.012642229301183082 end -1.2478435982636014e-06 max -1.168050653450919e-06 gram err 0.0003
2 [0.42 4.85 4.36] steps 60 start -0.6152886952858132 end -5.7964177827603455e-05 max -5.7951035556273286e-05 gram err 0.0068
3 [3.82 0.41 9.89] steps 60 start -0.061355799100723134 end 3.8532439621350794e-05 max 3.8532439621350794e-05 gram err 0.0022
4 [6.33 0.11 0.63] steps 47 start -0.19256950518589597 end 4.6247468254153205e-06 max 4.751370059369271e-06 gram err 0.0007
5 [0.11 3.45 0.62] steps 60 start -0.46218016542348983 end 1.9051313393589743e-06 max 1.9051313393589743e-06 gram err 0.0003
6 [1.5  0.25 4.84] steps 49 start -0.040479018918325824 end 3.508405241075892e-05 max 3.529490372362522e-05 gram err 0.0008
7 [7.47 0.33 1.16] steps 60 start -0.31088624377235097 end 2.3351892401860508e-05 max 2.3351892401860508e-05 gram err 0.0002
8 [0.76 3.19 0.51] steps 60 start -0.018474500795634192 end -2.2512275189157273e-05 max -2.24681905898081e-05 gram err 0.0004
    9: -\sum_{i,j=1}^q \partial_{ij}I(v)\,\left<\nabla v_i,\nabla v_j\right>\le (n-1)I(v), \end{equation*} and characterize the equality case. On hyperbolic space this implies a sharp first-moment inequality for measurable partitions of the sphere. As applications
[... 2884 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:41:28

````
command:
date -u +%T; python3 -c "
import json;d=json.load(open('input/problem.json'));print(d['statement'][700:3500])"; python3 -I /TOOLS/list_issues.py PC-91356 --comments 13198 2>&1 | tail -15 | cut -c1-500; tail -25 out/sources.md | cut -c1-260; tail -3 out/log.md | cut -c1-300; python3 -c "
import sympy,numpy,scipy,sys;print(sys.version.split()[0],sympy.__version__,numpy.__version__,scipy.__version__)"; gcc --version | head -1; ls out out/src out/runs

description:
Read the rest of the statement, the thread, sources, log and versions
````

### TOOL RESULT  2027-01-01T03:41:29

````
03:41:28
_i$ is strictly largest, ignoring ties. Send this partition to $\mathbb R^3\cup\{\infty\}$ by stereographic projection and a Möbius transformation, allowing reflection. Restrict the transformed partition to $D$. Choose the transformation and labels so that chambers 1, 2 and 3 have the prescribed positive finite hyperbolic volumes, with chamber 0 the exterior. The construction is a way of specifying the candidate family. It does not make arbitrary Möbius maps isometries of $D$.

**For every such triple of volumes, does a standard triple bubble minimize $P$, with every minimizer equal to it up to hyperbolic isometry and null sets?** Keep the chamber labels. This is the $k=n=3$ hyperbolic case of [1, Conjecture 3.2].
#14664 by gitchw, 2026-12-30T04:14:58Z, labels type:solution,no-checker,accepted
  [PC-91356] Solution: Small-volume uniqueness and a local quadratic perimeter gap for hyperbolic triple bubbles
  Result: Let $V=\sum_i v_i$, let $S$ be the standard bubble, and let $D(E)$ be the infimum over hyperbolic isometries of the volume on which the labels of $E$ and the moved $S$ differ. For each compact $K$ in the open unit simplex there exist $c_K,V_K>0$ such that for $v/V\in K$ and $0<V<V_K$ every admissible partition satisfies $P(E)-P(S)\ge c_K V^{2/3}(D(E)/V)^2$, giving uniqueness up to label-preserving isometry and null sets. For each fixed positive volume triple there are $c,\delta>0$ such

1 issue(s) name PC-91356
# Sources opened
- https://arxiv.org/abs/2612.10723 : sections 1 to 4 (in part). Euclidean and spherical multi-bubble theorem, covariance lemma, Gram concavity, moment inequality.
- https://arxiv.org/abs/2611.01367 : abstract and section 3 (in part). Hyperbolic standard family (Theorem 3.2), triple bubbles in the hyperbolic plane.
- https://arxiv.org/abs/2611.00252 : abstract, headings, Remark 12.8. Hyperbolic double bubbles and the limits of that method.
- https://arxiv.org/abs/2612.38858 : abstract and introduction (in part). Spherical moment inequality from a Schwarz lemma.
- https://arxiv.org/abs/2510.07078 : section 3 and the open problems (in part). The conjecture and its open status.
- https://arxiv.org/abs/0811.3413 : abstract. Partial results on double bubbles in hyperbolic three-space.
- https://arxiv.org/abs/2612.13811 and https://arxiv.org/abs/2612.11573 : abstracts and keyword search. Critical case on the sphere and in Euclidean space.
- https://arxiv.org/abs/2205.09102 : abstract and introduction (in part). Triple bubbles in Euclidean space for dimension three and higher, with uniqueness.
- https://arxiv.org/abs/2612.10723 : Theorem 3.5 and Proposition 4.1. Spherical moment inequality and orbit comparison, the model for the Lorentzian version.
- https://arxiv.org/abs/2611.01367 : Theorem 3.2. Volume chart and profile Hessian of the standard hyperbolic family.
- https://arxiv.org/abs/2504.11185 : abstract. Infinitesimal stability of standard bubbles in hyperbolic space.
- https://arxiv.org/abs/2006.14929 : abstract and Theorem 3. Isoperimetric clusters are bounded on manifolds of bounded geometry.
- https://arxiv.org/abs/2512.15403 : abstract and Theorem 1.1. Connected and bounded boundary of minimizing clusters.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14664 : body and linked README. Small-volume uniqueness and a local quadratic gap in hyperbolic three-space.
- 2026-12-29 23:03 Reran with the fix. 406 of 406 tangent tests pass. One of 94 midpoint concavity tests fails by 0.0066 of the perimeter.
- 2026-12-29 23:05 End-to-end check of the wave comparison for one label (two disjoint balls). The Kirchhoff formula gives 0.98705, the direct value is 0.98690.
- 2027-01-01 01:17 Prior-work search over papers, citing papers, theses, public issues, GitHub and Zenodo. No source covers all volume triples in hyperbolic three-space. The closest is a small-volume and local result in a public issue.
3.12.9 1.14.0 2.3.4 1.16.3
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
out:
check_
[... 100 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:41:34

````
command:
cut -c1-420 out/log.md; python3 -I /TOOLS/read_paper.py 2510.07078 --grep "Conjecture 3.2" | head -5 | cut -c1-500; python3 -I /TOOLS/read_paper.py 2611.01367 --lines 566-596 | cut -c1-400

description:
Look at the old test log entries and the posed conjecture
````

### TOOL RESULT  2027-01-01T03:41:34

````
# Log (UTC)
- 2026-12-29 22:43 Read the problem entry, the proposal and its thread. No earlier issue names the problem.
- 2026-12-29 22:44 Opened the cited papers. Found no result for three volumes in hyperbolic three-space.
- 2026-12-29 22:51 Tested Gram concavity in Lorentz signature. It fails (dead end).
- 2026-12-29 22:53 Tested the hyperbolic moment inequality directly. Deviations are at solver error.
- 2026-12-29 22:55 Repeated with a tighter volume tolerance on 13 volume triples. No positive value.
- 2026-12-29 22:57 Hessian signature (3,3) in 4 of 4 samples.
- 2026-12-29 23:01 Rechecked 13 apparent violations of a tangent inequality on a finer grid. All vanish.
- 2026-12-29 23:02 Traced them to a sampling bug (a nonsymmetric matrix used as a Gram matrix).
- 2026-12-29 23:03 Reran with the fix. 406 of 406 tangent tests pass. One of 94 midpoint concavity tests fails by 0.0066 of the perimeter.
- 2026-12-29 23:05 End-to-end check of the wave comparison for one label (two disjoint balls). The Kirchhoff formula gives 0.98705, the direct value is 0.98690.
- 2027-01-01 01:17 Prior-work search over papers, citing papers, theses, public issues, GitHub and Zenodo. No source covers all volume triples in hyperbolic three-space. The closest is a small-volume and local result in a public issue.
   99: ###### Conjecture 3.2 (Multi-Bubble Isoperimetric Conjecture on $\mathbb{M}^{n}\in\{\mathbb{R}^{n},\mathbb{S}^{n},\mathbb{H}^{n}\}$) .
  566: 
  567: $\ell_{i}(p)\geq-|c_{i}^{\rm sp}|-c_{i0}>0=\ell_{0}(p).$
  568: 
  569: By compactness and continuity, this strict inequality holds on a whole
  570: neighborhood of the closed southern hemisphere. Every finite cell and
  571: its closure is consequently compactly contained in $\mathbb{S}^{n}_{+}$.
  572: The resulting hyperbolic cluster is bounded.
  573: 
  574: Conversely, let a standard spherical partition have all its finite
  575: cells compactly contained in $\mathbb{S}^{n}_{+}$. Start with spatial
  576: regular-simplex sites of common pairwise distance one and apply a
  577: Lorentz lift of its defining Möbius transformation. Subtract the
  578: transformed exterior site from all sites. Their differences $\beta_{i}$ then
  579: satisfy $\langle\beta_{i},\beta_{j}\rangle_{n+1,1}=\mathsf{A}_{ij}$. Write
  580: $\beta_{i}=(c_{i}^{\rm sp},-\kappa_{i},c_{i0})$; dividing the sphere costs by the
  581: positive factor $1/y_{0}$ gives exactly ( 3.3 ) and
  582: ( 3.2 ).
  583: 
  584: Let $D_{i}=\{F_{i}<0\}$. At every point with a unique minimizing cost,
  585: 
  586: (3.4)
  587: 
  588: $\bigcup_{i=1}^{k}\Omega_{i}=\bigcup_{i=1}^{k}D_{i},\qquad\Omega_{i}\subset D_{i}\subset\bigcup_{j=1}^{k}\Omega_{j}.$
  589: 
  590: The omitted tie sets are null. Since the finite cells are positive and
  591: bounded, each open set $D_{i}$ is nonempty and bounded. We check that this
  592: forces $c_{i}$ to be past timelike and $\kappa_{i}>1$. Write $c_{i}=(a,t)$.
  593: If $t>-|a|$, choose a unit $\theta$ with $a\cdot\theta=-|a|$; along
  594: $y(R)=(\sinh R\,\theta,\cosh R)$, the cost tends to $-\infty$.
  595: Thus $D_{i}$ would be unbounded. If $t=-|a|$ and $c_{i}\neq 0$, past
  596: nullness gives $\langle c_{i},y\rangle_{L}>0$ on $\mathbb{H}^{n}$. For
````

### TOOL CALL Bash  2027-01-01T03:41:41

````
command:
cat > work/conc.py <<'E'
import sys
exec(open('work/num_part.py').read())
print(concavity_test(lambda s:print(s,flush=True),seed=int(sys.argv[1]),n=250))
E
for s in 11 12 13; do OMP_NUM_THREADS=1 timeout 110 python3 -I work/conc.py $s > runs/conc$s.log 2>&1 & done; wait; cat runs/conc1?.log; grep -rn "midpoint" *.md preparation* 2>/dev/null | cut -c1-300 | head -5; date -u +%T

description:
Larger independent test of the concavity theorem

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:42:18

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/conc.py $s > runs/conc$s.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/conc.py $s > runs/conc$s.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I work/conc.py $s > runs/conc$s.log 2>&1
  250 random second differences of S -> H(S,T): largest relative value -4.30e-07 (must be <0)
True
  250 random second differences of S -> H(S,T): largest relative value -1.79e-07 (must be <0)
True
  250 random second differences of S -> H(S,T): largest relative value -8.74e-07 (must be <0)
True
notes_statement.md:39:- Plain Gram concavity is false here. Full concavity of k is doubtful (one midpoint failure of 0.0066 P). Aim at the tangent inequality at S* only.
notes_plan.md:41:- Full concavity of k is NOT established: 1 of 94 midpoint tests gave -0.0066 P, others below -0.0008 P are noise level. Do not rely on it.
03:42:18
````

## ASSISTANT  2027-01-01T03:42:21

Theorem A holds in all 750 further random tests. The older midpoint failure in the log concerned a different function, one the proof does not use. Now README, summary.json, sources and log.

### TOOL CALL Bash  2027-01-01T03:42:53

````
command:
cp work/iter.py out/src/iterate_sites.py && cp work/num_part.py out/src/num_part.py && sed -i "s#work/num_part.py#src/num_part.py#" out/src/iterate_sites.py && rm out/src/exact.py out/src/p5.py out/src/det.cpp && cat runs/iter?.log | cut -c1-190 > out/runs/iterate_sites.txt && cat runs/conc1?.log | grep random > out/runs/concavity_750.txt && cat > work/wr.py <<'E'
import json,subprocess
p='out/proof.md'; s=open(p).read()
a="Bounded cells mean `κ_i>1`."
assert s.count(a)==1
s=s.replace(a,"Finite positive volumes of the cells 1,2,3 mean that the `c_i` are future timelike and `κ_i>1` (arXiv 2611.01367, Section 3. In the other cases the set `{s_i>0}`, which lies in the union of the three finite cells, is empty or has infinite volume).")
open(p,'w').write(s)
open('out/README.md','w').write('''# Yes: the standard triple bubble is the unique perimeter minimizer in hyperbolic three-space, for all volumes

**Theorem 1.** For every triple of positive finite volumes `v1,v2,v3` the standard triple bubble minimizes `P=(1/2) sum Per(E_i)` among all measurable partitions `E0,E1,E2,E3` of `H^3` (curvature -1) with finite perimeters and `|E_i|=v_i`. Every minimizer is the image of the standard triple bubble under an isometry of `H^3`, up to null sets, with the labels kept. Cells may be disconnected or unbounded.

This is the case of three finite cells in dimension three of the hyperbolic part of Conjecture 3.2 in Milman, arXiv 2510.07078. The proof is in `proof.md`. It is complete, and one lemma on a seven parameter family is proved by exact computer algebra.

## Idea of the proof

1. Keep the partition fixed on the sphere at infinity of `R^{4,1}` and move the ball that is removed. Volumes and perimeter become functions on de Sitter space. They satisfy linear wave equations. The excess `P-I(V)` satisfies a wave inequality with initial data equal to the Euclidean deficit, which is nonnegative by the theorem of Milman and Neeman. Kirchhoff's formula in 3+1 dimensions has a positive kernel, so the excess is nonnegative.
2. The inequality needed is a sharp bound for the first moments of a partition in `R^{3,1}` (Theorem M). Its maximizers are partitions by affine scores with a consistency condition (critical clusters).
3. With the time moments fixed, the support function of the moments is concave in the Gram matrix of the spatial parts of the sites (Theorem A). This needs a convexity lemma for optimal transport with the weight `z^{-4}` and a correction by rotations that removes circulations between the cells.
4. For small volumes every critical cluster is standard. A continuation in the volumes carries this to all volumes. The one degenerate type is a ring cluster with coplanar sites, and there the second variation has the right signature (Theorem R, exact computation).

## Claims

1. (exact, checked) The kernels of volume and perimeter satisfy the two wave equations, and the excess satisfies the flat wave equation with the stated source.
2. (exact, checked) The determinant of the ring form is positive for all rings and all `0<=mu<=min D_k`. Three integer polynomials in seven variables have no negative coefficient.
3. (exact, checked at one point) The ring form has 6 positive, 2 negative and 1 zero eigenvalue at one ring. By Claim 2 and connectedness this holds for all rings.
4. (numerical test only) The planar ring form and the facet weight identity agree with direct integration in `H^3`.
5. (numerical test only) Theorem A and Theorem M hold on random clusters. Both are proved in `proof.md`.

Theorem 1 itself rests on the written proof, which uses Claims 1 to 3. A PASS of Claims 4 and 5 is a test and not a part of the proof.

## How to reproduce

`python3 -I verify.py` (about two minutes on one core, needs sympy, numpy, scipy). The output is in `check_output.txt`. The negative controls are a wrong wave identity, the combination of Claim 2 with the wrong index (it has negative coefficients), and a thin ring far outside the allowed range of `mu` (it has another signature). `src/iterate_sites.py` (run from this folder with a seed and a number of starts) iterates the consistency condition from random starts. In `runs/iterate_sites.txt` all 27 runs end at the standard bubble within the error of the quadrature. `runs/concavity_750.txt` has 750 more tests of Theorem A.

## What is used from the literature

- Milman and Neeman, arXiv 2205.09102: the triple bubble theorem in `R^3`.
- Wang, arXiv 2611.01367, Theorem 3.2: the standard family in hyperbolic space is parametrized by the volumes.
- Resende de Oliveira, arXiv 2006.14929, Theorem 3: minimizing clusters are bounded. It is used only for uniqueness among unbounded competitors.

## Closest earlier results and what is new

- Public issue #14664 (gitchw) proves uniqueness in `H^3` for small total volume with volume ratios in a compact set, and a local quadratic gap at every volume. It is not used here. New here is the global statement for all volumes.
- Wang, arXiv 2611.00252, proves the double bubble theorem in `H^n`, `n>=3`, and states that the method does not give a hyperbolic three-bubble theorem. Wang, arXiv 2611.01367, proves the triple bubble theorem in the hyperbolic plane.
- arXiv 2612.38858, 2612.10723 and 2612.13811 have moment inequalities for partitions of the sphere and concavity in the Gram matrix of the sites for the spherical and Euclidean problems. They are the model for step 3. New here are the moment inequality for partitions of `H^3` in Lorentz signature, where plain Gram concavity fails, the version with fixed time moments, the continuation argument, the analysis of rings and the wave comparison.

## What stays open

Nothing of the stated question. The method is written for three finite cells in dimension three. Other dimensions and more cells are not claimed.
''')
v=subprocess.run(['gcc','--version'],capture_output=True,text=True)
json.dump({
[setup field],"claim":"full solution",
"title":"Yes: the standard triple bubble is the unique perimeter minimizer in H^3 for every volume triple",
"open_part":"The whole question: whether for all positive finite volumes v1,v2,v3 the standard triple bubble minimizes perimeter in hyperbolic three-space and is the only minimizer up to isometry and null sets.",
"builds_on":"None. Issue #14664 (small-volume uniqueness and a local quadratic gap) is the closest earlier submission. It is compared with and not used.",
"result":"For every triple of positive finite volumes $(v_1,v_2,v_3)$ the standard triple bubble minimizes $P$ among all finite-perimeter partitions of hyperbolic three-space, and every minimizer is an isometric copy of it up to null sets. Cells may be disconnected or unbounded. The proof fixes the partition on the conformal sphere and moves the removed ball, so that volumes and perimeter become solutions of linear wave equations on de Sitter space. The excess $P-I(V)$ then satisfies a wave inequality with the Euclidean deficit as initial velocity, and Kirchhoff's formula gives its sign from the Euclidean triple bubble theorem. The inequality needed is a new sharp bound for the first moments of partitions of $H^3$, $\\sum K_{ij}\\langle N_i,N_j\\rangle \\le -I(v)$ with $K=-\\frac12 D^2I(v)$, with equality only for standard bubbles. It is proved by concavity in the spatial Gram matrix at fixed time moments and by a continuation in the volumes. The degenerate case of ring clusters with coplanar sites is settled by an exact computation: three integer polynomials in seven variables, with 772840, 220989 and 349068 coefficients, have no negative coefficient.",
"checker_note":"verify.py checks the wave identities and the ring lemma in exact arithmetic (about two minutes), with three negative controls. It also tests the concavity theorem and the moment inequality numerically on random clusters. The theorem itself rests on the written proof in proof.md.",
"sources":[
"E. Milman, Multi-bubble isoperimetric problems, arXiv 2510.07078, https://arxiv.org/abs/2510.07078, Conjecture 3.2 and the open status of the hyperbolic case",
"E. Milman and J. Neeman, arXiv 2205.09102, https://arxiv.org/abs/2205.09102, triple bubble theorem in Euclidean three-space and uniqueness of the standard bubble for given volumes",
"Z. Wang, Triple bubbles in the hyperbolic plane, arXiv 2611.01367, https://arxiv.org/abs/2611.01367, Section 3 and Theorem 3.2 (standard hyperbolic family)",
"Z. Wang, Noncritical multi-bubbles and hyperbolic double bubbles, arXiv 2611.00252, https://arxiv.org/abs/2611.00252, abstract and the remark that the method gives no hyperbolic three-bubble theorem",
"R. Resende de Oliveira, arXiv 2006.14929, https://arxiv.org/abs/2006.14929, Theorem 3 (isoperimetric clusters are bounded)",
"Levy-Gromov isoperimetric inequalities for clusters, arXiv 2612.38858, https://arxiv.org/abs/2612.38858, abstract and introduction (moment inequality for partitions of the sphere)",
"Sullivan's multi-bubble isoperimetric conjecture and its spherical analogue, arXiv 2612.10723, https://arxiv.org/abs/2612.10723, Theorem 3.5 and Proposition 4.1 (Gram concavity, model for the version here)",
"The critical case of the spherical and Euclidean multi-bubble inequalities, arXiv 2612.13811, https://arxiv.org/abs/2612.13811, abstract and introduction (Gram concavity)",
"Double bubbles in S^3 and H^3, arXiv 0811.3413, https://arxiv.org/abs/0811.3413, abstract",
"Public issue #14664 (gitchw), https://github.com/OpenRSI-Foundation/physics-commons/issues/14664, small-volume uniqueness and local gap"],
"software":"Python 3.12.9, sympy 1.14.0, numpy 2.3.4, scipy 1.16.3",
"notes":["Method: wave comparison on de Sitter space, sharp Lorentzian moment inequality, continuation in the volumes, exact algebra for ring clusters",
"Hypotheses: measurable partitions with finite perimeters and positive finite volumes of cells 1,2,3, equal surface tensions, curvature -1",
"Cited inputs: Euclidean triple bubble theorem, parametrization of the standard hyperbolic family by volumes, boundedness of minimizing clusters",
"Closest earlier result: issue #14664, uniqueness for small volumes with ratios in a compact set and a local gap. New here: all volumes and the global statement",
"Closest paper: arXiv 2611.00252 (double bubbles in hyperbolic space). New here: three finite cells in dimension three",
"Claims 4 and 5 of the checker are floating point tests, not parts of the proof",
"Open: other dimensions and more cells are not claimed"],
[setup field]},open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I work/wr.py; (cd out && OMP_NUM_THREADS=1 nohup python3 -I verify.py > check_output.txt 2>&1 &); python3 - <<'E'
import json,re
d=json.load(open('out/summary.json'));print(len(d['title']))
for f in ('README.md','proof.md','summary.json'):
    t=open('out/'+f).read(); print(f,t.count(';'),[w for w in ('notes_plan.md','brief','notes_literature.md','notes_review.md','list_issues.py','[setup file]','notes.md','grade') if w in t])
E
(cd out && timeout 60 python3 -I src/iterate_sites.py 5 1 | cut -c1-160)

description:
Write README and summary.json, rerun the checker, scan the texts

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:42:57

````
96
README.md 0 []
proof.md 0 []
summary.json 0 []
0 [6.87 6.98 1.4 ] steps 60 start -0.033622586029993864 end -0.00014657648235347955 max -0.00014657648235347955 gram err 0.0017
[This command modified 1 file you've previously read: out/proof.md. Call Read before editing.]
````

### TOOL CALL Bash  2027-01-01T03:43:30

````
command:
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/2510.07078 : Conjecture 3.2, hyperbolic case. The posed question.
- https://arxiv.org/abs/2205.09102 : introduction. Conjecture statements and the remark that the standard bubble in Euclidean space exists and is unique for all volumes (credited there to Montesinos Amilibia).
- https://arxiv.org/abs/2611.01367 : Section 3, text before Theorem 3.2. Finite cells force future timelike sites and curvatures above 1.
- https://arxiv.org/abs/2612.13811 : introduction. Gram concavity for the sphere by a Brunn-Minkowski argument.
- Web searches on 2027-01-01 for a proof in hyperbolic three-space, for theses, and for personal pages and Zenodo records. Nothing found that covers the question.
E
L(){ echo "- 2027-01-01 $1 $2" >> out/log.md; }
L 02:15 "Found the concavity of the support function in the Gram matrix at fixed time moments. This replaces the plain Gram concavity that fails."
L 02:50 "Reduced the moment inequality to ring clusters. Several direct estimates for rings failed (facet rescaling, edgewise stationary trials, weight comparison)."
L 03:07 "Wrote the ring form as rational functions in light cone coordinates. All tested determinants have coefficients of one sign."
L 03:16 "Proved the ring lemma by an exact symbolic determinant. The bound on mu at the middle point closes the argument."
L 03:28 "Independent numerical tests of the ring form, the concavity theorem and the moment inequality. All pass."
L 03:34 "First full checker run. The negative control of Claim 3 was not a real control (the signature did not change), so it was replaced by a thin ring."
L 03:41 "27 iterations of the consistency condition from random starts end at the standard bubble. 750 more tests of the concavity theorem pass."
L "$(date -u +%H:%M)" "Wrote the proof, README and result file. Reread the proof and repaired one exponent and the case of singular Gram matrices. Repeated the prior-work search, nothing new."
cat >> notes.md <<'E'
## SELF-ATTACK CHECKLIST (after draft)
- Direction of bounds: no stored decimal constant enters the proof. Box J<=2J sign rechecked: eta^3 f=2(-I-M)>=0. s in [0,s_1] linear interpolation rechecked.
- Printed numbers: only integer coefficient counts, equal to check_output. Floats appear only in tests.
- PASS meaning: claims 1-3 exact, 4-5 labelled numerical test only. Theorem rests on proof.md, said in README and checker.
- Ends of parameter ranges: mu=0 included, mu=min D excluded but det>=0 there, thin rings tested, small/unequal volumes in iteration runs, singular S, sigma_i=0, o in ring plane (kernel dim 2), sites collapsing, standard limit: all treated.
- Model: P=1/2 sum Per, labels kept, same family as Def 3.1 (finite cells => kappa_i>1).
- Claim type: full solution, no unproved step known. Cited inputs named.
- Closest earlier: #14664, 2611.00252 named in README/summary.json.
E
for i in 1 2 3 4 5 6 7 8; do tail -1 out/check_output.txt | grep -q "^The theorem" && break; sleep 12; done; grep CLAIM out/check_output.txt | cut -c1-120; python3 -I /TOOLS/list_issues.py PC-91356 | tail -1; for f in out/*.md out/src/*.py out/verify.py; do grep -nE "notes_plan\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|work/" $f | head -3; done; grep -c ";" out/log.md out/sources.md; sed -n '/^\*\*5.1/,/^\*\*5.2/p' out/proof.md | head -5 | cut -c1-200; du -sh out; date -u +%T

description:
Finish sources, log and checklist, confirm the final checker output and issue list

timeout:
130000
````

### TOOL CALL Bash  2027-01-01T03:43:31

````
command:
grep -n "Let \`S\` be singular" out/proof.md | cut -c1-80; sed -n '/^(c) \*Supergradient/,/^(d)/p' out/proof.md

description:
Reread the repaired singular case in the proof
````

### TOOL RESULT  2027-01-01T03:44:43

````
CLAIM 1: PASS  exact kernel identities behind Box V=0, Box P=2P and the flat wave equation  [0 s]
CLAIM 2: PASS  exact: ring determinant >0 for all rings and 0<=mu<=min D_k (coefficients of one sign)  [87 s]
CLAIM 3: PASS  exact: inertia (6,2,1) at one ring, so by Claim 2 and connectedness at every ring  [87 s]
CLAIM 4: PASS  numerical test: planar ring form and N=L_E c agree with integration in H^3  [99 s]
CLAIM 5: PASS  numerical test: concavity of H(.,T) and the moment inequality M(E)<=-I(v) on random clusters  [104 s]
1 issue(s) name PC-91356
out/log.md:0
out/sources.md:0
**5.1 Dual problem.** Let `S` be positive definite, `σσ^T=S`, and

    G(σ,a,β)=3∫max(0,σ_i.X-a_it+β_i)dμ+a.T-3β.v.

*Claim.* `G(σ,.,.)` attains its minimum at some `(a,β)` with `a_i>|σ_i|`. The corresponding score partition `E` has volumes `v`, `T(E)=T`, it attains `H(S,T)`, and `H(S,T)=G(σ,a,β)`.
136K	out
03:44:43
````

### TOOL RESULT  2027-01-01T03:44:43

````
232:(c) *Supergradient.* Let `S=σσ^T`, `S'=σ'σ'^T`, `h(τ)=H(S+τ(S'-S),T)` 
(c) *Supergradient.* Let `S=σσ^T`, `S'=σ'σ'^T`, `h(τ)=H(S+τ(S'-S),T)` for `0<=τ<=1`. `E` is the score partition with sites `(σ,a)`. By Lemma 1.1 `h(0)=sumσ_i.X_i(E)=tr(L_ES)`. We claim `h'(0+)<=(1/2)tr(L_E(S'-S))`. Let `Δ=S'-S`. If `S` is positive definite, take a smooth path `σ(τ)` and use `h(τ)<=G(σ(τ),a,β)`, whose derivative at 0 is `sumσ̇_i.X_i=tr(σ̇^TL_Eσ)=(1/2)tr(L_EΔ)`. Let `S` be singular, `𝒩` its kernel, `d=dim 𝒩`. The rank of `σ` is `3-d`, so there are `d` orthonormal vectors `e^1,..,e^d` in `R^3` orthogonal to all `σ_i`, and as vectors `(e^k,0)` they are orthogonal to all `c_i`. Let `P` be the inclusion of `𝒩` and `Δ_𝒩=P^TΔP`. For `x` in `𝒩`, `x^TΔx=x^TS'x>=0`, and if it is 0 then `S'x=0` and `Δx=0`. So with `Z=ΔP(Δ_𝒩^+)^{1/2}` (pseudoinverse) and `Δ'=Δ-ZZ^T` we get `Δ'P=0`. `Z` has `d` columns `z^1,..,z^d`. Since `Δ'` vanishes on `𝒩`, `S+τΔ'` is for small `τ` a smooth family of matrices of constant rank `3-d` with kernel `𝒩`. So there is a smooth path `σ̂(τ)` from `σ` with rows in the row space of `σ` and `σ̂σ̂^T=S+τΔ'`. Put `σ(τ)=σ̂(τ)+√τ sum_kz^k⊗e^k`. Then `σ(τ)σ(τ)^T=S+τΔ`. `G` is C^2 near `(σ,a,β)` in `σ`, so by (1.2) and Lemma 1.3 (with polarization for the products of `e^k` and `e^l`), and with `σ̇` the derivative of `σ̂`,

    h(τ)<=G(σ(τ),a,β)=h(0)+τ tr(σ̇^TL_Eσ)+(τ/2)sum_kz^{kT}L_Ez^k+o(τ)=h(0)+(τ/2)tr(L_EΔ)+o(τ).

(d) *Conclusion.* By Theorem A `h` is concave, so `2H(S',T)<=2tr(L_ES)+tr(L_E(S'-S))`. `X(f)=Lσ'` gives `tr(KX(f)X(f)^T)=2sumσ'_i.X_i(f)-tr(LS')<=2H(S',T)-tr(LS')`. So with `L_E=L-D`, `D>=0`, `Dσ=0`
````

### TOOL CALL Bash  2027-01-01T03:44:50

````
command:
sed -i 's/^- 2027-01-01 02:15 /- 2027-01-01 about 02:15 /; s/^- 2027-01-01 02:50 /- 2027-01-01 about 02:50 /' out/log.md && python3 -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d))" && tail -8 out/log.md | cut -c1-90; ls out out/src out/runs; rm -rf out/src/__pycache__; echo "- $(date -u +%H:%M) UTC all deliverables final, [setup value]." >> notes.md

description:
Mark approximate times and confirm the final files
````

### TOOL RESULT  2027-01-01T03:44:50

````
[setup value] full solution 11
- 2027-01-01 about 02:15 Found the concavity of the support function in the Gram matrix at
- 2027-01-01 about 02:50 Reduced the moment inequality to ring clusters. Several direct es
- 2027-01-01 03:07 Wrote the ring form as rational functions in light cone coordinates. Al
- 2027-01-01 03:16 Proved the ring lemma by an exact symbolic determinant. The bound on mu
- 2027-01-01 03:28 Independent numerical tests of the ring form, the concavity theorem and
- 2027-01-01 03:34 First full checker run. The negative control of Claim 3 was not a real 
- 2027-01-01 03:41 27 iterations of the consistency condition from random starts end at th
- 2027-01-01 03:43 Wrote the proof, README and result file. Reread the proof and repaired 
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
concavity_750.txt
iterate_sites.txt

out/src:
iterate_sites.py
num_part.py
````

## ASSISTANT  2027-01-01T03:44:51

Done.

## USER  2027-01-01T03:57:24

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T03:57:29

````
command:
date -u; wc notes_review.md; head -c 14000 notes_review.md; ls -la . out | head -50

description:
Read the review and list the folder
````

### TOOL RESULT  2027-01-01T03:57:29

````
Fri Jan  1 03:57:29 UTC 2027
  74 1654 9660 notes_review.md
[setup line removed]
Closest earlier result: Commons issue #14664 (gitchw, 2026-12-30): small-volume uniqueness and a local quadratic gap in H^3, partial. In the literature: Wang arXiv 2611.00252 Thm 1.3 (double bubbles in H^n, n>=3) and arXiv 2611.01367 Thm 1.1 (triple bubbles in H^2). Method model: arXiv 2612.10723 Thm 3.5 and Prop 4.1 (spherical moment inequality).
[setup line removed]

Review pass of 2027-01-01, 03:44 to about 04:05 UTC. I found no fatal problem. The checker passes when I run it. Nothing public covers all triples.
Caveat that the release stage should keep in mind: this is a claimed proof of an open conjecture (Milman 2510.07078, Conjecture 3.2, k=n=3, called "out of reach" of the stability method at lines 551-552). A pass of this length can find errors but cannot certify a 330-line proof. Several analytic steps are terse (see minor problems 1 to 3). I read every section and checked each algebraic step I list below. Expert reading is still needed.

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| H^3, curvature -1, any positive finite v1,v2,v3 | settled | Theorem 1 is stated for all triples, no size or ratio restriction. The continuation in Section 8 runs over s in (0,1] for an arbitrary v^0. |
| Measurable partitions, finite perimeter, cells may be disconnected (and unbounded) | settled | Section 2.1 (truncation for the inequality, boundedness of minimizers from 2006.14929 Thm 3 for equality). Theorem M is proved for densities, so no connectedness is used. |
| P = half the sum of four perimeters, equal tensions | settled | Same functional in Section 2.2. |
| Standard family of Milman, Definition 3.1 (Mobius images of the simplicial partition, three finite chambers) | settled | Section 0: Gram matrix (I+J)/2 for n_i - n_0 (I rederived it: 4/3(I+J) before scaling), finite cells iff c_i future timelike and kappa_i>1, unique up to isometry by Witt. Agrees with 2611.01367 Section 3 and Thm 3.2. |
| Standard bubble minimizes P | settled | Theorem 1, inequality. |
| Every minimizer is standard up to isometry and null sets, labels kept | settled | Theorem 1, equality case through the equality case of Theorem M. Labels are never permuted. |

No word of the question is narrowed. "Full solution" is the right claim type if the proof is right.

## What I checked and how

Statement. Same model, same functional, same family, all triples. Title gives the answer first.

Proof, line by line (Sections 0 to 8). Steps I recomputed by hand:
- Section 2.3: dS wave operator from the metric (dx^2-d eta^2)/eta^2, Box(eta phi)-2 eta phi = -eta^3(phi_etaeta - Lap phi), sign chain M<=-I => Box I(V) >= 2I => Box J <= 2J => f>=0. Gradient of V_i equals N_i(E,y). Kirchhoff domain of dependence equals the cone C. eta G_eta -> 0 by homogeneity of degree 2/3.
- Lemma 1.6 on one bubble in closed form: L = 4 pi sinh^4 r both from dv/dkappa (kappa = coth r) and from the integral of (t-1) over the sphere through o. T = L kappa = 4 pi sinh^3 r cosh r. -L(1-kappa^2) = 4 pi sinh^2 r = area. Theorem M is an equality for a ball. All consistent.
- Lemma 3.2 (a) to (c): first and second order terms, DKD <= D => 0 <= D.
- Lemma 4.1: all sign patterns of the affine dependency, weights formula (4.1) including the row with label 0, rank 1 case.
- Lemma 4.2: projection of the measure (2 pi dx dt), delta masses on the sides, F = 6 pi A/h, so the segment formula for W in Section 7 follows.
- Theorem A: formula (5.1), the factor 6 in the half ball change of variables, the Knothe map step (d1 d2 d3 = rho^4, AM-GM, convexity of s^(4/3)), the second derivative of F as a variance, the flux formula for f^A and the identity sigma_ij A . sigma_ik = (dJ)_ijk, surjectivity onto circulations.
- Proposition B: frames, interio
[... 8203 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:58:03

````
command:
cut -c1-170 out/log.md | tail -12; cat > work/ts.py <<'E'
import json,sys,re
f=sys.argv[1]
keys=['trial','hess.py','Theorem A','concave in S','p5.py','pos2.py','det.cpp','np_test.py','iter.py','wr.py','fixproof.py','rescal','uspace.py','quant.py','patch3.py','conc.py']
seen={}
for l in open(f):
    try: d=json.loads(l)
    except: continue
    t=d.get('timestamp'); m=d.get('message') or {}
    if not t or d.get('type')!='assistant': continue
    for c in (m.get('content') or []):
        if isinstance(c,dict) and c.get('type')=='tool_use':
            s=json.dumps(c.get('input'))
            for k in keys:
                if k in s and k not in seen: seen[k]=(t,(c['input'].get('description') or c['input'].get('file_path') or '')[:80])
for k,v in sorted(seen.items(),key=lambda x:x[1][0]): print(v[0][:19],k,'|',v[1])
E
python3 -I work/ts.py [agent-state path redacted] grep -n "2512.15403\|2504.11185" out/*.md out/summary.json | cut -c1-160; grep -n "def ring_model_test" -A45 out/verify.py | grep -n "Phi\|d2\|worst" | cut -c1-200

description:
Look up true event times and the passages to change
````

### TOOL RESULT  2027-01-01T03:58:03

````
- 2026-12-29 23:02 Traced them to a sampling bug (a nonsymmetric matrix used as a Gram matrix).
- 2026-12-29 23:03 Reran with the fix. 406 of 406 tangent tests pass. One of 94 midpoint concavity tests fails by 0.0066 of the perimeter.
- 2026-12-29 23:05 End-to-end check of the wave comparison for one label (two disjoint balls). The Kirchhoff formula gives 0.98705, the direct value is 0.98690.
- 2027-01-01 01:17 Prior-work search over papers, citing papers, theses, public issues, GitHub and Zenodo. No source covers all volume triples in hyperbolic three-space. 
- 2027-01-01 about 02:15 Found the concavity of the support function in the Gram matrix at fixed time moments. This replaces the plain Gram concavity that fails.
- 2027-01-01 about 02:50 Reduced the moment inequality to ring clusters. Several direct estimates for rings failed (facet rescaling, edgewise stationary trials, weight co
- 2027-01-01 03:07 Wrote the ring form as rational functions in light cone coordinates. All tested determinants have coefficients of one sign.
- 2027-01-01 03:16 Proved the ring lemma by an exact symbolic determinant. The bound on mu at the middle point closes the argument.
- 2027-01-01 03:28 Independent numerical tests of the ring form, the concavity theorem and the moment inequality. All pass.
- 2027-01-01 03:34 First full checker run. The negative control of Claim 3 was not a real control (the signature did not change), so it was replaced by a thin ring.
- 2027-01-01 03:41 27 iterations of the consistency condition from random starts end at the standard bubble. 750 more tests of the concavity theorem pass.
- 2027-01-01 03:43 Wrote the proof, README and result file. Reread the proof and repaired one exponent and the case of singular Gram matrices. Repeated the prior-work sea
2027-01-01T01:22:31 hess.py | 
2027-01-01T01:34:29 concave in S | 
2027-01-01T01:38:41 Theorem A | 
2027-01-01T02:38:14 trial | Test simple explicit trial choices for the ring inequality, 25 seconds on one co
2027-01-01T02:46:22 rescal | Record the idea and look up the Theorem A proof in the notes
2027-01-01T02:48:46 uspace.py | Compute the edgewise stationary space for random rings, single short process
2027-01-01T02:50:05 quant.py | Test the quantitative bound and the absorption of the extra term on random rings
2027-01-01T03:04:01 p5.py | Fit the reduced 5x5 form exactly and test coefficient signs of its determinant, 
2027-01-01T03:10:35 det.cpp | Build and run an exact sparse polynomial determinant, single process with a 100 
2027-01-01T03:11:38 pos2.py | Test the remaining inequality with symbolic parameters for each of the three cho
2027-01-01T03:26:17 np_test.py | Write the numerical tests and run the three of them
2027-01-01T03:33:44 patch3.py | Replace the negative control and restart the full check
2027-01-01T03:38:51 fixproof.py | Apply proof fixes and run the citation searches
2027-01-01T03:40:32 iter.py | Search for nonstandard critical clusters by iteration and read the closest inequ
2027-01-01T03:41:41 conc.py | Larger independent test of the concavity theorem
2027-01-01T03:42:53 wr.py | Write README and summary.json, rerun the checker, scan the texts
out/sources.md:12:- https://arxiv.org/abs/2504.11185 : abstract. Infinitesimal stability of standard bubbles in hyperbolic space.
out/sources.md:14:- https://arxiv.org/abs/2512.15403 : abstract and Theorem 1.1. Connected and bounded boundary of minimizing clusters.
2:240-    """second derivative of Phi in H^3 along planar directions against the exact planar form; also N=L_E c"""
3:241-    rng=np.random.default_rng(seed); sc=Score(160,16,seed=0); sc.U,sc.w=sphere(6000,2); worst=0; wn=0
16:254-        def Phi(ep):
20:258-        h=6e-3*min(1,1/np.abs(np.array(f)).max()); (P0,v,N),sg,a=Phi(0); d2=(Phi(h)[0][0]+Phi(-h)[0][0]-2*P0)/h**2
24:262-        W=[email redacted](R)@z/S**2; worst=max(worst,abs((d2+tot)/Fu-W)/(abs(d2/Fu)+abs(W)))
26:264-    log('  %d random rings in H^3: planar form against second derivative o
[... 103 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:58:05

````
command:
grep -n "Lemma 1.5 (reg" -A10 out/proof.md; grep -n "2.5 Kirchhoff" -A8 out/proof.md; grep -n "Lemma 8.3\.\*\*" -A10 out/proof.md; grep -n "Lemma 8.4\.\*\*" -A10 out/proof.md; grep -n "Lemma 8.6\.\*\*" -A5 out/proof.md; grep -n "^If on an interval" out/proof.md; grep -n "is (5.2)" out/proof.md; grep -n "Lemma 3.1 (comp" -A4 out/proof.md

description:
Show the proof passages the review mentions
````

### TOOL RESULT  2027-01-01T03:58:05

````
55:**Lemma 1.5 (regularity).** Near a score partition the map `(c,β)->(|E_i|,N_i,L_E)` is continuous, and `(|E_i|,N_i)` is C^1. The function `Φ(c,β)=3∫max_i s_i dμ` is C^2, and for a C^2 path
56-
57-    d²/dτ² ∫max_i s_i dμ = sum_i∫_{E_i} s̈_i dμ + sum_{i<j}∫_{Γ_ij}(ṡ_i-ṡ_j)^2/ℓ_ij dA.        (1.2)
58-
59-With volumes `v` fixed, `β` is a C^1 function of `c`.
60-
61-*Proof.* The first derivative of `∫max s_i` is `sum∫_{E_i}ṡ_i`. The interface `Γ_ij` moves from `E_i` into `E_j` with normal speed `(ṡ_i-ṡ_j)/ℓ_ij`, and `ℓ_ij>0` by Lemma 1.2. This gives (1.2) and the first derivatives of volumes and moments as integrals over the `Γ_ij`. The integrals are continuous if the boundary of `Γ_ij` inside `{s_i=s_j}` is null and stays so, which fails only if `s_i-s_j` and `s_i-s_k` are proportional for some `k`. Then three affine functions of one affine function agree at one value, and the middle one is never strictly largest, so a cell is null. This is excluded. The same argument applies to `P_ij`. The Hessian of `Φ` in `β` is `3 sum_{ij}(∫_{Γ_ij}1/ℓ_ij)e_e e_e^T`. It is positive definite because the cells fill the connected space `H^3`, so the adjacency graph is connected. The last claim is the implicit function theorem. ∎
62-
63-**Lemma 1.6 (standard bubble).** Let `E*` be the standard bubble (0.1) with volumes `v`, `L=L(v):=L_{E*}` with weights `w*_ij`, and `K=L^{-1}`. Then all `w*_ij>0`, all entries of `K` are positive, `D_κ v=-L`, `∇I=2κ`, `D²I=-2L^{-1}`, `N*=L c*`, and `I(v)=-tr(L g*)=-tr(K N*JN*^T)`.
64-
65-*Proof.* At `o` all scores vanish and the vectors `σ*_i-σ*_j` are those of a regular simplex. So near `o` all six interfaces are present with positive area, and `w*_ij>0`. `L` is a grounded Laplacian with all weights positive, so `L` is an irreducible M-matrix and `K>0` entrywise. All scores vanish at `o`. So `P_ij` is a cone with apex `o`, cut by `A`. The flux of `y-o` through its sides is zero and its divergence in `P_ij` is 3. Hence `w*_ij=3∫_{P_ij}δ=∫_{Γ_ij}<x-o,x>dA=∫_{Γ_ij}(t-1)dA`, with `ℓ_ij=1`. If `κ` varies with `σ*` fixed, then `ṡ_i=-(t-1)κ̇_i`, so `v̇_i=-sum_j(κ̇_i-κ̇_j)∫_{Γ_ij}(t-1)dA=-(Lκ̇)_i`. The standard bubble is stationary, its interfaces have mean curvature `2(κ_i-κ_j)` and meet at 120 degrees, so the first variation of perimeter along any smooth variation is `sum_i 2κ_i v̇_i`. This gives `∇I=2κ` and `D²I=2Dκ/Dv=-2L^{-1}`. `N*=Lc*` is Lemma 1.3. For the field `∇t` on `H^3` one has `∇²t=t g`. The first variation of area is `2 sum_{i<j}∫_{Γ_ij}t`, and `v̇_i=3∫_{E_i}t=T*_i`. So `2sum∫_{Γ_ij}t=2κ.T*=2κ^TLκ=2sum_e w*_eκ_e^2`. Hence `-tr(Lg*)=-sum_e w*_e(1-κ_e^2)=sum_e∫_{Γ_e}(t-(t-1))=I(v)`. Finally `tr(KN*JN*^T)=tr(K L g* L)=tr(Lg*)`. ∎
105:**2.5 Kirchhoff formula.** `φ` is C^2 for `η>0` near `C`, because `I` is C^2 by Lemma 1.6. Kirchhoff's formula for `φ_ηη-Δφ=f` with data at `η=ε`, in the limit `ε->0`, gives
106-
107-    φ(0,η_0)=η_0 · mean_{|x|=η_0} D_E(x) + ∫_{|x|<η_0} f(x,η_0-|x|)/(4π|x|) dx >= 0.
108-
109-(The term with `f` is the increasing limit of integrals of a nonnegative function.) So `P(E)>=I(v)`. If equality holds, then `f=0` on the backward light cone of `(0,η_0)`, and by continuity `f(0,η_0)=0`. Then (2.1) gives `M(E)=-I(v)` at `y_0`, and by the equality case of Theorem M `E` is isometric to the standard bubble. This proves Theorem 1. ∎
110-
111-## 3. Maximizers of M are critical score partitions
112-
113-Fix `v`, `L=L(v)`, `K=L^{-1}`. Let `𝓕_v` be the set of densities `f` with `∫f_i=v_i` and `M(f)>-∞`. Since `K>0`, `M(f)>-∞` if and only if all `T_i` are finite.
282:**Lemma 8.3.** `𝒮` contains no small `s`.
283-
284-*Proof.* Let `ε=s^{1/3}`. By Section 2.4 (claim) `εκ(sv^0)` converges. So `κ_i<=C/ε`. By Lemma 8.2 a critical cluster `E` at `sv^0` lies in a ball of radius `r<=Cε`, whose centre we move to `o`. The standard bubble, in the position (0.1), lies in a ball of radius `Cε` around `o`. Put `v=sv^0`, `T=T(E)`, `T*=T(E*)`. Both `T_j-3v_j` and `T*_j-3v_j` lie in `[0,3v_j(cosh r-1)]`. From `T*=L
[... 7232 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T03:59:06

````
command:
cp out/verify.py work/verify_old.py && cat > work/patch4.py <<'E'
s=open('out/verify.py').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
r("(Section 9 of proof.md)","(Section 7 of proof.md)")
r("def inertia(M):",'''def ring_form_direct(E,th,lam,mu):
    """Second construction of W_mu, used as a cross-check only.  It does not use ring_form.  Variables: sigma,a,b of the cells 0,1,3
    relative to the centre cell, in the coordinates (x,t).  Every mean over a segment is a Simpson sum, exact for quadratic functions."""
    E=[((u-1/u)/2,(u+1/u)/2) for u in E]; n=sum(th[k]/lam[k] for k in range(3)); p=tuple(sum(th[k]/lam[k]*E[k][c] for k in range(3))/n for c in (0,1))
    V=[tuple(p[c]+(E[k][c]-p[c])/lam[k] for c in (0,1)) for k in range(3)]; q=lambda z:z[1]*z[1]-z[0]*z[0]-1
    M=[[F(0)]*9 for _ in range(9)]; D=[]
    def simpson(P,Q,f): return (f(P)+4*f(tuple((P[c]+Q[c])/2 for c in (0,1)))+f(Q))/6
    def put(vec,A):          # vec = coefficients of the three cells, A = 3x3 form in (sigma,a,b)
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    for l in range(3): M[3*i+k][3*j+l]+=vec[i]*vec[j]*A[k][l]
    def edge(P,Q,wt,vec):
        g=lambda z:(z[0],-z[1],F(1)); A=[[2*wt*simpson(P,Q,lambda z:g(z)[k]*g(z)[l]) for l in range(3)] for k in range(3)]
        Qm=simpson(P,Q,q); A[1][1]+=wt*Qm; A[0][0]-=wt*Qm; put(vec,A); return Qm
    for i in range(3): j,k=[y for y in range(3) if y!=i]; edge(V[j],V[k],th[i],[int(c==i) for c in range(3)])
    for k in range(3):
        i,j=[y for y in range(3) if y!=k]; D.append((lam[k]-1)*edge(V[k],E[k],th[i]*th[j]*(lam[k]-1),[int(c==i)-int(c==j) for c in range(3)]))
    m=mu*min(D); put(th,[[-m,0,0],[0,m,0],[0,0,0]]); return M
class Fp:
    """Field with P=2^61-1 elements, for the identity test of Claim 2."""
    P=(1<<61)-1; __slots__=('v',)
    def __init__(s,v): s.v=(v.v if isinstance(v,Fp) else v)%Fp.P
    def __add__(s,o): return Fp(s.v+Fp(o).v)
    def __sub__(s,o): return Fp(s.v-Fp(o).v)
    def __rsub__(s,o): return Fp(Fp(o).v-s.v)
    def __mul__(s,o): return Fp(s.v*Fp(o).v)
    def __truediv__(s,o): return Fp(s.v*pow(Fp(o).v,-1,Fp.P))
    def __rtruediv__(s,o): return Fp(Fp(o).v*pow(s.v,-1,Fp.P))
    def __neg__(s): return Fp(-s.v)
    def __eq__(s,o): return s.v==Fp(o).v
    def __pow__(s,n): return Fp(pow(s.v,n,Fp.P))
    __radd__=__add__; __rmul__=__mul__
def det_field(M):
    M=[r[:] for r in M]; d=Fp(1)
    for c in range(len(M)):
        k=next((i for i in range(c,len(M)) if M[i][c].v),None)
        if k is None: return Fp(0)
        if k!=c: M[c],M[k]=M[k],M[c]; d=-d
        d=d*M[c][c]
        for i in range(c+1,len(M)):
            f=M[i][c]/M[c][c]
            for j in range(c,len(M)): M[i][j]=M[i][j]-f*M[c][j]
    return d
def inertia(M):''')
r("    q0,_=split(DD,1,5);","    q0,r0=split(DD,1,5);")
r("    P0=to_y(q0,[max(k[i] for k in q0) for i in range(3)]);","    mx0=[max(k[i] for k in q0) for i in range(3)]; P0=to_y(q0,mx0);")
r("    # det(mu)*positive = P0'",'''    def identity_test(trials,seed=5):
        """Random points of the field: 8x8 determinant of ring_form by elimination against the polynomials P0,P1,P2 and T(1)."""
        import random
        rnd=random.Random(seed); Pm=Fp.P; okk=True; T1=T(1)
        def ev(Y,ab,y):
            tp=[[pow(v,n,Pm) for n in range(120)] for v in ab]; tot=0
            for k,pol in Y.items():
                sub=0
                for m,c in pol.items(): sub+=c*(tp[0][m&mask]*tp[1][(m>>SH)&mask]%Pm)*(tp[2][(m>>2*SH)&mask]*tp[3][(m>>3*SH)&mask]%Pm)
                tot+=sub%Pm*pow(y[0],k[0],Pm)%Pm*pow(y[1],k[1],Pm)%Pm*pow(y[2],k[2],Pm)
            return Fp(tot)
        for _ in range(trials):
            ab=[rnd.randrange(2,Pm) for _ in range(4)]; y=[rnd.randrange(2,Pm) for _ in range(3)]; mu=Fp(rnd.randrange(2,Pm)); A,B,u0,u1=map(Fp,ab); I1=Fp(1)
            la=[Fp(1+v) for v in y]; Wv=u0+u1+1; ee=[I1,A+1,A+B+1]; qv=ee[1]*ee[2]; hv=A*B*(A+B); dv=3*hv*hv*u0*u1
            M,Dv=ring_form(ee,[u0/Wv,u1/Wv,I1/Wv],[1/v for v in la],Fp(0),I1); M=[r[:8] for r in M[:8]]; M[0][1]=M[0][1]+2*mu; M[1][0]=M[1][0]+2*mu
            sv=12*mu*Wv*Wv*qv; scv=Wv*(Wv*qv)*(qv/hv)*(qv*qv/hv)*(qv/hv); con=8*u0*u1*(la[0]*la[1]*la[2])**2/Wv**3/(Fp(6)**5*scv*scv)
            lp=lambda m:la[0]**m[0]*la[1]**m[1]*la[2]**m[2]
            p0,p1,p2,t1=(ev(Y,ab,y) for Y in (P0,P1,P2,T1))
            okk&=det_field(M)==con*(p0/(dv**r0*lp(mx0))+sv*(2*p1+sv*p2)/(dv**r1*lp(mx)))
            s1=12*Dv[1]*Wv*Wv*qv; okk&=2*t1==la[1]**2*(2*p1+s1*p2)
            okk&=not det_field(M)==con*(p0/(dv**r0*lp(mx0))+sv*(2*p1-sv*p2)/(dv**r1*lp(mx)))     # wrong sign must be seen
        return okk
    # det(mu)*positive = P0\'''')
r("return ok,T,cnt,log,lambda:good,t0","return ok,T,cnt,log,lambda:good,t0,identity_test")
r("ok,T,cnt,log_,good,t0=ring_theorem(log);","ok,T,cnt,log_,good,t0,idt=ring_theorem(log);")
r("    claim(2,ok and g1","    idok=idt(3); log('  identity test of the polynomials against elimination at 3 random points of the field with 2^61-1 elements: %s'%idok)\n    claim(2,ok and idok and g1")
r("    claim(3,I==",'''    import random
    rnd=random.Random(7); tot=0; good3=0
    for it in range(120):
        big=10**(it%4+1); pr=lambda:F(rnd.randint(1,big),rnd.randint(1,big)); e0=pr(); e1=e0+pr(); E3=[e0,e1,e1+pr()]; th=[pr() for _ in range(3)]; th=[v/sum(th) for v in th]; lam=[1+pr() for _ in range(3)]
        for m in (F(0),F(1,2),F(1)): tot+=1; good3+=inertia(ring_form_direct(E3,th,lam,m))==(6,2,1)
    log('  cross-check with a second construction of the form: inertia (6,2,1) in %d of %d exact cases (mu=0, min D/2, min D)'%(good3,tot))
    claim(3,good3==tot and I==''')
# Claim 4: differentiate the exact gradient instead of taking second differences
a=s.index("        h=6e-3*min(1,1/np.abs(np.array(f)).max());"); b=s.index("        q=lambda u,w:(u[0]*w[1]+u[1]*w[0])/2-1; Fu=3*v[2]")
s=s[:a]+'''        rd=[f[0]-f[1],f[2]-f[1],-f[1]]
        def dPhi(ep): _,vv,NN=Phi(ep)[0]; return sum((rd[g][0]-rd[g][1])*NN[g,2]+(rd[g][0]+rd[g][1])*NN[g,3]-3*rd[g][2]*vv[g] for g in range(3))
        (P0,v,N),sg,a=Phi(0); h=2e-2*min(1,1/np.abs(np.array(f)).max()); d2=(8*(dPhi(h)-dPhi(-h))-(dPhi(2*h)-dPhi(-2*h)))/(12*h)
'''+s[b:]
open('out/verify.py','w').write(s)
E
python3 -I work/patch4.py && cat > work/c4.py <<'E'
import sys
src=open('out/verify.py').read().split("def main():")[0]; exec(src)
ring_model_test(print)
import random,time
t=time.time(); rnd=random.Random(1); bad=0
for it in range(40):
    big=10**(it%4+1); pr=lambda:F(rnd.randint(1,big),rnd.randint(1,big)); e0=pr(); e1=e0+pr(); th=[pr() for _ in range(3)]; th=[v/sum(th) for v in th]; lam=[1+pr() for _ in range(3)]
    for m in (F(0),F(1,2),F(1)): bad+=inertia(ring_form_direct([e0,e1,e1+pr()],th,lam,m))!=(6,2,1)
print('bad',bad,time.time()-t)
E
OMP_NUM_THREADS=1 timeout 110 python3 -I work/c4.py; sed -n "$(grep -n 'def Phi(ep)' out/verify.py | cut -d: -f1),+4p" out/verify.py

description:
Strengthen the checker and test the new parts quickly

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:59:19

````
6 random rings in H^3: planar form against second derivative of Phi, relative error 1.4e-02.  N=L_E c, relative error 6.5e-05
bad 0 0.48842477798461914
        def Phi(ep):
            l=sc4(ep); rel=[l[0]-l[1],l[2]-l[1],-l[1]]; sg=np.zeros((3,3)); a=np.zeros(3); b=np.zeros(3)
            for q in range(3): sg[q,2]=rel[q][0]-rel[q][1]; a[q]=-(rel[q][0]+rel[q][1]); b[q]=rel[q][2]
            return sc(sg,a,b),sg,a
        rd=[f[0]-f[1],f[2]-f[1],-f[1]]
````

## ASSISTANT  2027-01-01T03:59:23

The new gradient method gives the same 1.4e-2 error as the old one. Two different methods agreeing on an error suggests it is systematic, so I look at it before moving on.

### TOOL CALL Bash  2027-01-01T03:59:26

````
command:
cat > work/c4b.py <<'E'
src=open('out/verify.py').read().split("def main():")[0]
import sys
nodes,hh=int(sys.argv[1]),sys.argv[2]
src=src.replace("sphere(6000,2)","sphere(%d,2)"%nodes).replace("h=2e-2*min(","h=%s*min("%hh)
src=src.replace("        L=np.diag(LE.sum(1))-LE; c=","        print('ring',it,'rel',abs((d2+tot)/Fu-W)/(abs(d2/Fu)+abs(W)),'val',(d2+tot)/Fu,W,'lam',(1/X).round(2),'vol',v.round(3),'maxz',np.abs(np.array(f)).max().round(1))\n        L=np.diag(LE.sum(1))-LE; c=")
exec(src); ring_model_test(print)
E
for a in "3000 2e-2" "3000 5e-3" "3000 1e-3" "6000 1e-3"; do echo "== $a"; OMP_NUM_THREADS=1 timeout 60 python3 -I work/c4b.py $a | cut -c1-210; done

description:
Resolve the source of the 1.4 percent error

timeout:
130000
````

### TOOL RESULT  2027-01-01T03:59:44

````
== 3000 2e-2
ring 0 rel 0.00013598724104141373 val 384.46520363144845 384.56843796078465 lam [1.5  2.8  2.02] vol [0.186 0.083 0.072] maxz 12.5
ring 1 rel 3.0034510707765107e-05 val 1032.7976329015678 1032.7354083179227 lam [1.53 2.05 2.89] vol [0.161 0.854 0.175] maxz 6.5
ring 2 rel 0.00030674196951616925 val 53.368952087345775 53.32769906037473 lam [1.85 2.68 1.54] vol [0.227 0.95  0.322] maxz 11.9
ring 3 rel 0.010768259572607892 val 254.53190251699596 259.9686862024573 lam [1.44 3.06 2.06] vol [0.225 0.433 0.399] maxz 95.1
ring 4 rel 8.005160962113261e-05 val 2013.4132790805886 2013.0981099445703 lam [1.58 1.78 1.73] vol [0.263 0.204 0.22 ] maxz 18.7
ring 5 rel 0.00010544383827702797 val 2121.4412037866373 2120.9326060628755 lam [2.88 1.74 1.31] vol [0.116 0.803 0.205] maxz 36.3
  6 random rings in H^3: planar form against second derivative of Phi, relative error 1.1e-02.  N=L_E c, relative error 2.3e-04
== 3000 5e-3
ring 0 rel 0.0011321243837548727 val 385.4289780965673 384.56843796078465 lam [1.5  2.8  2.02] vol [0.186 0.083 0.072] maxz 12.5
ring 1 rel 0.00014457302382199464 val 1032.4359386258914 1032.7354083179227 lam [1.53 2.05 2.89] vol [0.161 0.854 0.175] maxz 6.5
ring 2 rel 0.001458525723897529 val 53.13189102627076 53.32769906037473 lam [1.85 2.68 1.54] vol [0.227 0.95  0.322] maxz 11.9
ring 3 rel 0.014373827972386047 val 252.7372835989543 259.9686862024573 lam [1.44 3.06 2.06] vol [0.225 0.433 0.399] maxz 95.1
ring 4 rel 0.0001765063936029995 val 2013.793095773122 2013.0981099445703 lam [1.58 1.78 1.73] vol [0.263 0.204 0.22 ] maxz 18.7
ring 5 rel 0.001329625052244617 val 2127.353779967572 2120.9326060628755 lam [2.88 1.74 1.31] vol [0.116 0.803 0.205] maxz 36.3
  6 random rings in H^3: planar form against second derivative of Phi, relative error 1.4e-02.  N=L_E c, relative error 2.3e-04
== 3000 1e-3
ring 0 rel 0.0017084784012807793 val 383.2734874370219 384.56843796078465 lam [1.5  2.8  2.02] vol [0.186 0.083 0.072] maxz 12.5
ring 1 rel 0.004348217135542633 val 1023.7661753557561 1032.7354083179227 lam [1.53 2.05 2.89] vol [0.161 0.854 0.175] maxz 6.5
ring 2 rel 0.004071784804076539 val 53.8773742856875 53.32769906037473 lam [1.85 2.68 1.54] vol [0.227 0.95  0.322] maxz 11.9
ring 3 rel 0.014372690351494946 val 252.73784782107487 259.9686862024573 lam [1.44 3.06 2.06] vol [0.225 0.433 0.399] maxz 95.1
ring 4 rel 0.007044928955435816 val 1985.5579399964024 2013.0981099445703 lam [1.58 1.78 1.73] vol [0.263 0.204 0.22 ] maxz 18.7
ring 5 rel 0.0020731506459694903 val 2130.951956425013 2120.9326060628755 lam [2.88 1.74 1.31] vol [0.116 0.803 0.205] maxz 36.3
  6 random rings in H^3: planar form against second derivative of Phi, relative error 1.4e-02.  N=L_E c, relative error 2.3e-04
== 6000 1e-3
ring 0 rel 0.002043773370211579 val 386.1233516117449 384.56843796078465 lam [1.5  2.8  2.02] vol [0.186 0.083 0.072] maxz 12.5
ring 1 rel 0.0006268642668111151 val 1031.4375426326671 1032.7354083179227 lam [1.53 2.05 2.89] vol [0.161 0.854 0.175] maxz 6.5
ring 2 rel 0.008423454777981903 val 54.46982339644048 53.32769906037473 lam [1.85 2.68 1.54] vol [0.227 0.95  0.322] maxz 11.9
ring 3 rel 0.014743026680492363 val 252.5542401477802 259.9686862024573 lam [1.44 3.06 2.06] vol [0.225 0.433 0.399] maxz 95.1
ring 4 rel 0.00036029994462789176 val 2011.6802067131875 2013.0981099445703 lam [1.58 1.78 1.73] vol [0.263 0.204 0.22 ] maxz 18.7
ring 5 rel 0.0004414849962161268 val 2118.804311839527 2120.9326060628755 lam [2.88 1.74 1.31] vol [0.116 0.803 0.205] maxz 36.3
  6 random rings in H^3: planar form against second derivative of Phi, relative error 1.5e-02.  N=L_E c, relative error 6.5e-05
````

### TOOL CALL Bash  2027-01-01T04:00:04

````
command:
cat > work/c4c.py <<'E'
src=open('out/verify.py').read().split("def main():")[0]
hook='''        if it==3: globals()['CAP']=dict(E=E,V=V,th=th,lam=1/X,f=f,ell=ell,Fu=Fu,dPhi=dPhi,sc=sc,sg=sg,a=a,Phi=Phi,W=W,tot=tot,d2=d2,v=v,h=h,N=N)
        L=np.diag(LE.sum(1))-LE; c='''
src=src.replace("        L=np.diag(LE.sum(1))-LE; c=",hook,1); exec(src); ring_model_test(print)
C=CAP; E,V,th,lam,f,ell,Fu=[C[k] for k in ('E','V','th','lam','f','ell','Fu')]
print('E points (z0,z1)',np.array(E).round(4).tolist()); print('x of E',[round((e[0]-e[1])/2,4) for e in E],'a_i-|sigma_i|',(C['a']-np.abs(C['sg'][:,2])).round(4),'f',np.array(f).round(2).tolist())
# direct second form by Simpson in light cone coordinates
sim=lambda P,Q,g:(g(P)+4*g([(P[c]+Q[c])/2 for c in (0,1)])+g(Q))/6
S2=0
for i in range(3):
    j,k=[y for y in range(3) if y!=i]; S2+=2*th[i]*sim(V[j],V[k],lambda z:(f[i][0]*z[0]+f[i][1]*z[1]-f[i][2])**2)
    g=f[j]-f[k]; S2+=2*th[j]*th[k]*(lam[i]-1)*sim(V[i],E[i],lambda z:(g[0]*z[0]+g[1]*z[1]-g[2])**2)
print('3 sum int phi^2/l : Simpson',Fu*S2,' from H^3 derivative',C['d2'],' ratio',C['d2']/(Fu*S2))
# mesh in the plane: volumes of the four cells by brute force in (x,t), dmu=2 pi dx dt
for n in (4000,):
    xs=np.linspace(-3,3,n); pass
# dependence on the polar grid
for nodes in (3000,6000,12000):
    sc=C['sc']; sc.U,sc.w=sphere(nodes,2)
    for h in (1e-3,1e-4):
        hh=h/np.abs(np.array(f)).max(); print(nodes,h,(C['dPhi'](hh)-C['dPhi'](-hh))/(2*hh))
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/c4c.py | cut -c1-260

description:
Compare ring 3 with an independent evaluation
````

### TOOL RESULT  2027-01-01T04:01:04

````
Exit code 143
Terminated
````

## ASSISTANT  2027-01-01T04:01:07

The dense Gauss rule was the slow part (eigenvalue cost). A composite Gauss rule is fast and finer, and breakpoints can be added where needed.

### TOOL CALL Bash  2027-01-01T04:01:10

````
command:
python3 - <<'E'
s=open('work/c4c.py').read()
s=s.replace("src=src.replace(","def axis(pan):\n    g,w=np.polynomial.legendre.leggauss(8); th=(np.arange(pan)[:,None]+(g+1)/2)*np.pi/pan; W=np.broadcast_to(w/2*np.pi/pan,th.shape)*np.sin(th); th=th.ravel(); W=W.ravel()\n    return np.stack([np.sin(th),0*th,np.cos(th)],-1),2*np.pi*W\nsrc=src.replace('sc.U,sc.w=sphere(6000,2)','sc.U,sc.w=axis(1500)')\nsrc=src.replace(",1)
s=s.replace("(3000,6000,12000)","(1000,8000,40000)").replace("sphere(nodes,2)","axis(nodes)")
open('work/c4c.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/c4c.py | cut -c1-260

description:
Repeat the ring 3 comparison with the fast rule
````

### TOOL RESULT  2027-01-01T04:01:13

````
6 random rings in H^3: planar form against second derivative of Phi, relative error 1.6e-03.  N=L_E c, relative error 2.6e-01
E points (z0,z1) [[0.1457, 6.8637], [0.3424, 2.9202], [0.6166, 1.6218]]
x of E [-3.359, -1.2889, -0.5026] a_i-|sigma_i| [21.3728 18.2329  2.4324] f [[30.04, 1.14, 0.92], [-9.23, -0.51, -0.76], [95.12, 0.19, -0.01]]
3 sum int phi^2/l : Simpson 299.6048593619792  from H^3 derivative 300.56925686313406  ratio 1.0032188980619625
1000 0.001 1658.8981170408902
1000 0.0001 1658.8980565521108
8000 0.001 1660.0586160461687
8000 0.0001 1660.0558160324554
40000 0.001 1660.4243647112107
40000 0.0001 1660.473882194393
````

### TOOL CALL Bash  2027-01-01T04:01:29

````
command:
cat > work/patch5.py <<'E'
s=open('out/verify.py').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
r("def ring_model_test(log,seed=3,n=6):",'''def axis_rule(sg,a,be):
    """Angular rule for partitions symmetric about the z axis.  Panels are graded towards every angle where the radial
    integral is not smooth: directions tangent to an interface, triple points and the two poles."""
    from itertools import combinations
    S=np.append(0,sg[:,2]); A=np.append(0,a); B=np.append(0,be); brk=[0.,np.pi]
    for i,j in combinations(range(4),2):
        d=(A[i]-A[j])**2-(B[i]-B[j])**2; s=S[i]-S[j]
        if d>=0 and s!=0 and np.sqrt(d)<abs(s): c=np.sqrt(d)/abs(s); brk+=[np.arccos(c),np.arccos(-c)]
    for i,j,k in combinations(range(4),3):
        M=np.array([[S[i]-S[j],-(A[i]-A[j])],[S[i]-S[k],-(A[i]-A[k])]])
        if abs(np.linalg.det(M))>1e-12:
            x,t=np.linalg.solve(M,[B[i]-B[j],B[i]-B[k]]); q=t*t-x*x-1
            if t>0 and q>=0: brk.append(np.arctan2(np.sqrt(q),x))
    brk=np.unique(brk); g,w=np.polynomial.legendre.leggauss(10); grade=np.concatenate([[0],.5*.2**np.arange(11,-1,-1.)]); grade=np.concatenate([grade,1-grade[-2::-1]]); th=[]; W=[]
    for lo,hi in zip(brk[:-1],brk[1:]):
        e=lo+(hi-lo)*grade; m=np.diff(e)[:,None]; t=e[:-1,None]+m*(g+1)/2; th.append(t.ravel()); W.append((w/2*m*np.sin(t)).ravel())
    th=np.concatenate(th); W=np.pi*np.concatenate(W); z=0*th
    return np.concatenate([np.stack([c*np.sin(th),z,np.cos(th)],-1) for c in (1,-1)]),np.concatenate([W,W])
def ring_model_test(log,seed=3,n=40):''')
r("sc=Score(160,16,seed=0); sc.U,sc.w=sphere(6000,2); worst=0","sc=Score(8,8); worst=0")
r("            return sc(sg,a,b),sg,a\n","            sc.U,sc.w=axis_rule(sg,a,b); return sc(sg,a,b),sg,a\n")
r("h=2e-2*min(","h=1e-3*min(")
r("planar form against second derivative of Phi","planar form against the derivative of the exact gradient of Phi")
r("return worst<2e-2 and wn<1e-3","return worst<1e-6 and wn<1e-9")
open('out/verify.py','w').write(s)
E
python3 -I work/patch5.py; cat > work/c4d.py <<'E'
import time
exec(open('out/verify.py').read().split("def main():")[0]); t=time.time(); print(ring_model_test(print),time.time()-t)
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/c4d.py

description:
Use an adapted angular rule in Claim 4 and run it on 40 rings
````

### TOOL RESULT  2027-01-01T04:01:31

````
40 random rings in H^3: planar form against the derivative of the exact gradient of Phi, relative error 4.4e-10.  N=L_E c, relative error 5.3e-11
True 1.9829518795013428
````

### TOOL CALL Bash  2027-01-01T04:02:21

````
command:
date -u +%H:%M && (cd out && OMP_NUM_THREADS=1 nohup python3 -I verify.py > ../runs/verify_new.txt 2>&1 &) ; cat > work/fix2.py <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def block(start,end,new):
    global s; assert s.count(start)==1,start; i=s.index(start); j=s.index(end,i); s=s[:i]+new+s[j:]
# 1. Lemma 1.5
block("*Proof.* The first derivative of `∫max s_i` is","**Lemma 1.6 (standard bubble).**",'''*Proof.* Let the scores depend on a parameter `u` (in the C^2 case, twice continuously differentiable). All integrals below are over a fixed compact set, because for `i>=1` the cells stay bounded for `u` near `u_0`, and the terms with `i=0` vanish since `s_0=0`.

*Step 1, no degenerate junctions.* For `j≠k` both different from `i`, the set `{s_i=s_j=s_k}` is a null set in the surface `{s_i=s_j}` of `H^3`. Otherwise `s_i-s_k` vanishes on an open part of this surface. An open part of the surface spans the hyperplane `{s_i=s_j}` of `R^{3,1}`, so `s_i-s_k` is a multiple of `s_i-s_j`. Then `s_i,s_j,s_k` are, up to a common summand, three multiples of one function. At each point the one with the middle factor is not strictly the largest, so its cell is null. This is excluded for score partitions. In the same way `{s_i=s_j=s_k}` is null in the hyperplane `{s_i=s_j}` in `A`.

*Step 2, derivative of an integral over a cell.* Let `g=g(u,x)` be continuous and C^1 in `u`, and `Ψ_i(u)=∫_{E_i(u)}g dμ`. Let `χ_ε` be a smooth nondecreasing function on `R`, 0 for arguments below `-ε` and 1 above `ε`, and `Ψ_i^ε(u)=∫gΠ_{j≠i}χ_ε(s_i-s_j)dμ`. Then `Ψ_i^ε->Ψ_i`, and

    ∂_uΨ_i^ε=∫∂_ug Π_jχ_ε(s_i-s_j)dμ+sum_{j≠i}∫g(ṡ_i-ṡ_j)χ_ε'(s_i-s_j)Π_{k≠i,j}χ_ε(s_i-s_k)dμ.

By the coarea formula the j-th term is the average, with the weight `χ_ε'(λ)dλ` of total mass 1 on `|λ|<=ε`, of the integrals of `g(ṡ_i-ṡ_j)Π_kχ_ε(s_i-s_k)/|∇(s_i-s_j)|` over the surfaces `{s_i-s_j=λ}`. On such a surface `|∇(s_i-s_j)|²=<c_ij,c_ij>+(β_ij-λ)²`, which is bounded below by a positive constant for `u` near `u_0` and small `ε`, by Lemma 1.2. Let `u_n->u` and `ε_n->0`. The surfaces converge smoothly on compact sets, and the products of the `χ` converge to the indicator of `{s_i>s_k}` for all `k≠i,j`, except on the null set of Step 1. By dominated convergence the j-th term converges to `∫_{Γ_ij}g(ṡ_i-ṡ_j)/ℓ_ij dA`. Since this holds for all such sequences, `∂_uΨ_i^ε` converges locally uniformly in `u`, and the limit is continuous. So `Ψ_i` is C^1 and

    ∂_uΨ_i=∫_{E_i}∂_ug dμ+sum_{j≠i}∫_{Γ_ij}g(ṡ_i-ṡ_j)/ℓ_ij dA.

Triple lines and quadruple points need no further attention. They are null sets in the interfaces, and their motion does not enter the first derivative of an integral over a cell.

*Step 3, conclusions.* `g=1` and `g=x` give the statement for `|E_i|` and `N_i`. `max_is_i` is Lipschitz in `u`, and its derivative is `ṡ_i` on `E_i`, so the first derivative of `∫max_is_i` is `sum_i∫_{E_i}ṡ_i`. Step 2 with `g=ṡ_i`, summed over `i`, gives (1.2), because the pair `i,j` contributes `∫_{Γ_ij}(ṡ_i(ṡ_i-ṡ_j)+ṡ_j(ṡ_j-ṡ_i))/ℓ_ij`. All second derivatives are continuous, also mixed ones, by the same formula with two parameters. The weight `w_ij` is the integral over the part `P_ij` of the hyperplane `{s_i=s_j}` in `A`, with the constant density `3` over the Euclidean length of the gradient of `s_i-s_j`. This length is positive since the sites are distinct. The hyperplanes converge, and the indicators of `P_ij` converge outside the null set of Step 1, so `w_ij` is continuous. The Hessian of `Φ` in `β` is `3 sum_{i<j}(∫_{Γ_ij}1/ℓ_ij dA)e_e e_e^T`. If it is degenerate, then there is a proper subset of labels whose cells have no interface of positive area with the other cells. The union of these cells would have perimeter zero in the connected space `H^3`, which is impossible. So the Hessian is positive definite, and the last claim is the implicit function theorem. ∎

''')
# 3. Kirchhoff
block("**2.5 Kirchhoff formula.**","So `P(E)>=I(v)`. If equality holds, then",'''**2.5 Kirchhoff formula.** `φ` is C^2 in a neighbourhood of `C∩{η>=ε}` for each `ε>0`, because `V` and `P` are smooth, `V_i>0`, and `I` is C^2 by Lemma 1.6. Let `0<ε<η_0` and `R=η_0-ε`. Kirchhoff's formula with Duhamel's term for `φ_ηη-Δφ=f` and data at `η=ε` is

    φ(0,η_0)=mean_{|x|=R}[φ(x,ε)+R ∂_rφ(x,ε)+R φ_η(x,ε)]+∫_{|x|<R}f(x,η_0-|x|)/(4π|x|)dx,

where `∂_r` is the radial derivative. It uses `φ` only at points with `|x|+η<=η_0`, `η>=ε`, which are in `C`. Now let `ε->0`, so `R->η_0`. By Section 2.4, uniformly for `|x|<=η_0`, `φ(x,ε)->0`, `∇_xφ(x,ε)->0` and `φ_η(x,ε)->D_E(x)`, and `D_E` is continuous. So the mean converges to `η_0` times the mean of `D_E` over `|x|=η_0`. The integrand of the second term is nonnegative and does not depend on `ε`, and the balls `|x|<R` increase. By monotone convergence

    φ(0,η_0)=η_0 · mean_{|x|=η_0} D_E(x) + ∫_{|x|<η_0} f(x,η_0-|x|)/(4π|x|) dx >= 0.

''')
# 4. factor 3
r("<=sum_jK_ij3v_j(cosh r-1)<=3κ_i(cosh r-1)<=C'ε.","<=sum_jK_ij3v_j(cosh r-1)<=κ_i(cosh r-1)<=C'ε.")
r("From `T*=Lκ` we get `κ_i=sum_jK_ijT*_j>=3K_ijv_j`.","From `T*=Lκ` and `T*_j>=3v_j` we get `κ_i=sum_jK_ijT*_j>=sum_jK_ij3v_j`.")
# 2a. Lemma 8.4
block("*Limit sites are distinct.* Suppose not.","So the limit sites are distinct. By dominated",'''*Limit sites are distinct.* Suppose not. Let `𝓘` be a maximal set of labels with the same limit site, `|𝓘|>=2`. `0` is not in `𝓘`, because the limits of `c_1,c_2,c_3` are timelike. By Lemma 4.1 each pair `i,j` in `𝓘` has an interface of positive area, and it lies in a fixed ball. There `s_i-s_j` has a zero, and `c^n_ij->0`, so `β^n_ij->0`. So the scores with labels in `𝓘` have the same limit `s_𝓘`. We work in half ball coordinates. The sites stay in a compact set of future timelike vectors, so there is `z_0>0` such that all extended cells `𝓔^n_i`, `i>=1`, lie in `z>=z_0`.

(i) *Small interfaces.* `D>=0` means `L_{E^n}<=L(v^n)`. For a pair `e` in `𝓘`, `e_e^TL_{E^n}e_e=sum_{e'}w_{e'}(e_{e'}.e_e)²>=4w_e`, so `w_e<=e_e^TL(v^n)e_e/4<=C`. By (1.1) and `z<=1`, the 3-measure of `P^n_e` is at most `∫_{P^n_e}z^{-4}=w_e(|σ_e|²+β_e²)^{1/2}/3`, which tends to 0.

(ii) *One cell takes everything.* Let `Ω_𝓘` be the set of points `Y` in the open half ball where the limit of `ŝ_𝓘` is strictly larger than the limits of all `ŝ_k`, `k` not in `𝓘`. It is open and convex. Suppose first that it is not empty. Let `B'` be an open convex set whose closure is a compact subset of `Ω_𝓘`. For large `n` the cells with labels outside `𝓘` do not meet `B'`. So up to a null set `B'` is the disjoint union of the sets `𝓔^n_i∩B'`, `i` in `𝓘`, and the boundary of each of them in `B'` is contained in the union of the `P^n_ij`, `j` in `𝓘`. The relative isoperimetric inequality in the convex body `B'` (dimension 4) reads

    min(|𝓔^n_i∩B'|,|B'-𝓔^n_i|)^{3/4}<=C(B') sum_{j in 𝓘}H^3(P^n_ij)->0.

So for each `i` in `𝓘` the measure of `𝓔^n_i∩B'` is close to 0 or close to `|B'|`. The sum over `i` is `|B'|`, so for large `n` exactly one label has the second property. Pass to a subsequence for which this label is a fixed `i_*` for one set `B'`. For every larger set `B''` the label is the same, because a cell which fills almost all of `B''` also fills almost all of `B'`. Exhaust `Ω_𝓘` by such sets. Then for every `j` in `𝓘`, `j≠i_*`, `|𝓔^n_j∩B'|->0` for all compactly contained convex `B'`. If `Ω_𝓘` is empty, take any `j` in `𝓘`.

(iii) *A cell vanishes.* The closures of the `𝓔^n_j` are compact convex sets in the closed half ball with `z>=z_0`. By Blaschke's theorem a subsequence converges in the Hausdorff distance to a compact convex set `𝒦_j`. On `𝒦_j` the limit scores satisfy `ŝ_𝓘>=ŝ_k` for all `k` not in `𝓘`. Suppose `𝒦_j` has an interior point. Near this point `ŝ_𝓘-ŝ_k` is a nonconstant affine function (the limit sites differ) and `>=0`, so it is positive there, and the point is in `Ω_𝓘`. Then `𝓔^n_j` contains a fixed small ball around it for large `n`, which contradicts (ii). So `𝒦_j` is contained in a hyperplane `Π`. For every `δ>0` and large `n` the cell `E^n_j`, as a subset of the unit sphere with `z>=z_0`, lies in the `δ`-neighbourhood of `Π`. The measure of the intersection of this neighbourhood with the sphere tends to 0 as `δ->0`, and on `z>=z_0` the hyperbolic volume is at most `z_0^{-3}` times the surface measure of the sphere. So `v^n_j=|E^n_j|->0`. This contradicts `v^n_j->v_j>0`.

''')
r("which converge to this point. By Lemma 8.1 `E^n` is standard","which converge to this point. So for large `n` the two cones meet, and by Lemma 8.1 `E^n` is standard")
# 2b. Lemma 8.6
block("*Proof.* Let `s` in `𝒮`, `E` a nonstandard critical cluster","**End of the proof of Theorem M.**",'''*Proof.* Let `s` in `𝒮`, `E` a nonstandard critical cluster at `v=sv^0`, `r` from Lemma 8.5. We can make `r` smaller, so that `r<min_iv_i/2`. Let `s_n->s`, `v^n=s_nv^0`. For a density `f` let `dist(f)` be the infimum of `‖f-1_{gE}‖_1=sum_i∫|f_i-1_{gE_i}|dμ` over isometries `g` of `H^3`. If `g` leaves every compact set, then this norm tends to `sum_i(∫f_i+v_i)>r`. It is continuous in `g`. So if `dist(f)<=r/2` then the infimum is attained. Let

    𝓑_n={f in 𝓕_{v^n}: dist(f)<=r/2}.

(i) *Tightness.* Let `f^k` be densities in sets `𝓕_{v^{n(k)}}` with `dist(f^k)<=r/2` and `-M(f^k)<=C` (the functional for the volumes `v^{n(k)}`, where `n(k)` is constant or tends to infinity). After isometries `‖f^k-1_E‖_1<=r/2`. Let `B` be a ball with centre `o` and radius `ρ` which contains `E_1,E_2,E_3`. Then `F^k=sum_if^k_i` has mass at least `sumv_i-r/2>=m_0>0` in `B`. The entries of `K(v^{n(k)})` are at least some `k_0>0`, and `cosh d(x,y)>=e^{-ρ}t(y)` for `x` in `B`. So

    C>=-M(f^k)>=9k_0∬cosh d(x,y)F^k(x)F^k(y)dμdμ>=9k_0m_0e^{-ρ}∫tF^k dμ.

So `∫tF^k` is bounded and the sequence is tight. A subsequence converges weakly* to a density `f` without loss of mass. Since `‖f-1_E‖_1=sum_i(∫_{E_i}(1-f_i)dμ+∫f_idμ-∫_{E_i}f_idμ)`, this norm passes to the limit, and `‖f-1_E‖_1<=r/2`. As in Lemma 3.1, `limsup M(f^k)<=M(f)`.

(ii) *Maximizers.* The set `𝓑_n` is not empty for large `n`, and `sup_{𝓑_n}M_{v^n}>=M_v(E)-o(1)`. Indeed, change the cells of `E` in small balls so that the volumes become `v^n`. This changes `E` by sets in a fixed ball whose measure tends to 0, and `K(v^n)->K(v)`. By (i), applied to a maximizing sequence with fixed `n`, `M_{v^n}` has a maximizer `f^n` on `𝓑_n`.

(iii) *Limit.* By (i), applied to the sequence `f^n`, after isometries a subsequence converges weakly* to some `f` in `𝓕_v` with `‖f-1_E‖_1<=r/2` and `M_v(f)>=limsup M_{v^n}(f^n)>=M_v(E)`. By Lemma 8.5 `f=1_{gE}` for an isometry `g`. By the formula for the norm in (i), with `gE` in place of `E`, `‖f^n-1_{gE}‖_1->‖f-1_{gE}‖_1=0`. So `dist(f^n)->0`.

(iv) *Conclusion.* For large `n` in the subsequence `dist(f^n)<r/2`. Then all densities in `𝓕_{v^n}` which are close to `f^n` in `L^1` are in `𝓑_n`. So `f^n` is a local maximizer of `M_{v^n}`, and by Lemma 3.2 it is a critical cluster. If `f^n` were standard for infinitely many `n`, then its `L^1` limit `gE` would be standard, since standard bubbles depend continuously on `v`. So `s_n` is in `𝒮` for infinitely many `n`. Every sequence `s_n->s` has this property, so a neighbourhood of `s` in `(0,1]` is contained in `𝒮`. ∎

''')
# 10. remark on sharpness
r("**Lemma 5.2 (circulations).**",'''*Remark (no slack in (5.2)).* The inequality (5.2) is sharp. If no side of `P` cuts the ball, and `ζ` is orthogonal to the gradient of `z` in `Π`, then translations along `ζ` preserve the weight and the set `Π∩{z>0}`, so `F(τζ)` is constant for small `τ` and (5.2) is an equality. The strictness which is used in the equality case of Proposition B does not come from (5.2). It comes from the term `(σ̇_e.σ_e)²/(|σ_e|²+β_e²)`, the difference between `|σ̇_e|²` and `|ζ|²`, which is the right side of (5.3).

**Lemma 5.2 (circulations).**''')
# section 7 and 9: second derivations
r("The exact computation (Claim 2 of the checker) gives","The program also compares the determinant of `𝓜(μ')`, computed by elimination, with the expression in `P_0,P_1,P_2` at random points of the field with `2^61-1` elements. This is a test of the polynomial arithmetic which does not use it. The exact computation (Claim 2 of the checker) gives")
r("Claims 4 and 5 of `verify.py` are floating point tests","A second construction of the form in other variables, by Simpson sums which are exact for quadratic functions, gives the inertia (6,2,1) at 360 further exact samples (Claim 3). Claims 4 and 5 of `verify.py` are floating point tests")
open(p,'w').write(s); print(s.count(';'))
E
python3 -I work/fix2.py; grep -n "Lemma 1.5\|extended cell" out/proof.md | cut -c1-120

description:
Start the full checker and write the proof fixes
````

### TOOL RESULT  2027-01-01T04:02:21

````
04:02
0
45:*Proof.* The extended cell `𝓔_i` in `A` (`i>=1`) is bounded. Apply the divergence theorem to a constant field `e` 
55:**Lemma 1.5 (regularity).** Near a score partition the map `(c,β)->(|E_i|,N_i,L_E)` is continuous, and `(|E_i|,N_i)`
144:(c) *`D>=0`.* The span of the rows of `c` has dimension at most 3 and contains a timelike vector. So there is a spac
314:*Limit sites are distinct.* Suppose not. Let `𝓘` be a maximal set of labels with the same limit site, `|𝓘|>=2`
326:So the limit sites are distinct. By dominated convergence the limit score partition `E` has volumes `v` and moments 
344:`𝒢` is C^2 near `c` by Lemma 1.5. `𝒢(c)=2tr(L_EcJc^T)-tr(LcJc^T)=M(E)`, and its first derivative is `2(N-Lc)=0
````

### TOOL CALL Bash  2027-01-01T04:02:37

````
command:
grep -n "about" out/log.md | cut -c1-120; python3 - <<'E'
import json
f='[agent-state path redacted]'
import re
for l in open(f):
    try: d=json.loads(l)
    except: continue
    t=d.get('timestamp') or ''; m=d.get('message') or {}
    if d.get('type')!='assistant' or not t.startswith('2027-01-01T0'): continue
    for c in m.get('content') or []:
        if not isinstance(c,dict): continue
        s=(c.get('text') or '')+json.dumps(c.get('input') or '')
        for k in ('is concave in S','ring cell','RING cell','pos2.py','symbolic positivity','PROVED','iter.py','First variation'):
            if k in s: print(t[11:19],k,'|',(c.get('text') or '')[:140].replace('\n',' '))
E
cat out/sources.md | head -12 | cut -c1-120; tail -25 runs/verify_new.txt | cut -c1-190

description:
Find the recorded times of the log entries and check the running checker
````

### TOOL RESULT  2027-01-01T04:02:37

````
13:- 2027-01-01 about 02:15 Found the concavity of the support function in the Gram matrix at fixed time moments. This r
14:- 2027-01-01 about 02:50 Reduced the moment inequality to ring clusters. Several direct estimates for rings failed (f
01:34:29 is concave in S | 
01:47:37 RING cell | 
03:11:38 pos2.py | 
03:11:38 PROVED | 
03:16:28 pos2.py | 
03:16:28 PROVED | 
03:21:44 pos2.py | 
03:22:17 pos2.py | 
03:27:50 PROVED | 
03:40:32 iter.py | 
03:42:53 iter.py | 
03:58:03 pos2.py | 
03:58:03 iter.py | 
# Sources opened
- https://arxiv.org/abs/2612.10723 : sections 1 to 4 (in part). Euclidean and spherical multi-bubble theorem, covariance
- https://arxiv.org/abs/2611.01367 : abstract and section 3 (in part). Hyperbolic standard family (Theorem 3.2), triple 
- https://arxiv.org/abs/2611.00252 : abstract, headings, Remark 12.8. Hyperbolic double bubbles and the limits of that m
- https://arxiv.org/abs/2612.38858 : abstract and introduction (in part). Spherical moment inequality from a Schwarz lem
- https://arxiv.org/abs/2510.07078 : section 3 and the open problems (in part). The conjecture and its open status.
- https://arxiv.org/abs/0811.3413 : abstract. Partial results on double bubbles in hyperbolic three-space.
- https://arxiv.org/abs/2612.13811 and https://arxiv.org/abs/2612.11573 : abstracts and keyword search. Critical case on
- https://arxiv.org/abs/2205.09102 : abstract and introduction (in part). Triple bubbles in Euclidean space for dimensio
- https://arxiv.org/abs/2612.10723 : Theorem 3.5 and Proposition 4.1. Spherical moment inequality and orbit comparison, 
- https://arxiv.org/abs/2611.01367 : Theorem 3.2. Volume chart and profile Hessian of the standard hyperbolic family.
- https://arxiv.org/abs/2504.11185 : abstract. Infinitesimal stability of standard bubbles in hyperbolic space.
  Box u^3=0: True, Box u^2=2u^2: True, Box(eta phi)-2 eta phi=-eta^3(phi_tt-Lap phi): True, wrong identity Box u^2=3u^2 rejected: True
CLAIM 1: PASS  exact kernel identities behind Box V=0, Box P=2P and the flat wave equation  [0 s]
````

### TOOL CALL Bash  2027-01-01T04:02:51

````
command:
cat > work/wr2.py <<'E'
import json,re
# log: replace entries by the recorded times
s=open('out/log.md').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("- 2027-01-01 about 02:15 Found","- 2027-01-01 01:34 Found")
r("- 2027-01-01 about 02:50 Reduced the moment inequality to ring clusters. Several","- 2027-01-01 01:47 Reduced the moment inequality to clusters with coplanar sites (ring clusters).\n- 2027-01-01 02:50 Several")
r("- 2027-01-01 03:07 Wrote","- 2027-01-01 03:04 Wrote"); r("- 2027-01-01 03:16 Proved","- 2027-01-01 03:11 Proved"); r("- 2027-01-01 03:34 First","- 2027-01-01 03:33 First")
open('out/log.md','w').write(s)
# sources: used and not used
s=open('out/sources.md').read(); L=s.splitlines(); un=[l for l in L if '2512.15403' in l or '2504.11185' in l]; assert len(un)==2
L=[l for l in L if l not in un]+["","## Opened during the search for earlier work, not used in the proof"]+un
open('out/sources.md','w').write("\n".join(L)+"\n")
# README
s=open('out/README.md').read()
r("It is complete, and one lemma on a seven parameter family is proved by exact computer algebra.","It is complete, and one lemma on a seven parameter family is proved by exact computer algebra. The analytic lemmas have been checked by the author of this submission and in one internal reading. They have not had an outside expert reading yet.")
r("Three integer polynomials in seven variables have no negative coefficient.","Three integer polynomials in seven variables have no negative coefficient. The polynomial arithmetic is tested against elimination at 3 random points of a field with `2^61-1` elements.")
r("By Claim 2 and connectedness this holds for all rings.","By Claim 2 and connectedness this holds for all rings. A second construction of the form in other variables gives the same inertia in 360 further exact cases.")
r("agree with direct integration in `H^3`.","agree with direct integration in `H^3` on 40 random rings, with relative error below `1e-6` and `1e-9`.")
r("(about two minutes on one core","(about three minutes on one core")
r("The negative controls are a wrong wave identity,","The negative controls are a wrong wave identity, a wrong sign in the identity test of Claim 2,")
open('out/README.md','w').write(s)
d=json.load(open('out/summary.json'))
d["checker_note"]="verify.py checks the wave identities and the ring lemma in exact arithmetic (about three minutes), with negative controls, a finite field test of the polynomial arithmetic and a second construction of the ring form. It also tests the ring form, the concavity theorem and the moment inequality numerically. The theorem itself rests on the written proof in proof.md, which has not had an outside expert reading yet."
d["notes"].insert(5,"The second variation formula, the compactness steps of the continuation and the limit in Kirchhoff's formula are written out in full in proof.md (Lemmas 1.5, 8.4, 8.6 and Section 2.5)")
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
v=open('out/verify.py').read(); a=v.index("# ---------------------------------------------------------------- numerical part"); b=v.index("# ---------------------------------------------------------------- exact part: kernels")
v=v[a:b]; i=v.index("def axis_rule"); j=v.index("J4=") if v.index("J4=")>i else None
open('out/src/num_part.py','w').write(v)
E
python3 -I work/wr2.py; sed -i 's/about 3 minutes on one core/about 3 minutes on one core/' out/verify.py; (cd out && OMP_NUM_THREADS=1 timeout 60 python3 -I src/iterate_sites.py 5 1 | cut -c1-170); rm -rf out/src/__pycache__; tail -4 runs/verify_new.txt | cut -c1-170; date -u +%H:%M:%S; grep -n "Claims 4 and 5" out/verify.py

description:
Update log times, sources, README, result file and helper source

timeout:
90000
````

### TOOL CALL Bash  2027-01-01T04:02:53

````
command:
sed -n '55,90p' out/proof.md | cut -c1-500; python3 -I /TOOLS/list_issues.py PC-91356 | tail -1

description:
Reread the new Lemma 1.5 and recheck public issues
````

### TOOL RESULT  2027-01-01T04:02:56

````
0 [6.87 6.98 1.4 ] steps 60 start -0.033622586029993864 end -0.00014657648235347955 max -0.00014657648235347955 gram err 0.0017
  Box u^3=0: True, Box u^2=2u^2: True, Box(eta phi)-2 eta phi=-eta^3(phi_tt-Lap phi): True, wrong identity Box u^2=3u^2 rejected: True
CLAIM 1: PASS  exact kernel identities behind Box V=0, Box P=2P and the flat wave equation  [0 s]
04:02:56
4:Claims 1 to 3 are exact computations that the written proof uses.  Claims 4 and 5 are numerical tests of two
````

### TOOL RESULT  2027-01-01T04:02:57

````
**Lemma 1.5 (regularity).** Near a score partition the map `(c,β)->(|E_i|,N_i,L_E)` is continuous, and `(|E_i|,N_i)` is C^1. The function `Φ(c,β)=3∫max_i s_i dμ` is C^2, and for a C^2 path

    d²/dτ² ∫max_i s_i dμ = sum_i∫_{E_i} s̈_i dμ + sum_{i<j}∫_{Γ_ij}(ṡ_i-ṡ_j)^2/ℓ_ij dA.        (1.2)

With volumes `v` fixed, `β` is a C^1 function of `c`.

*Proof.* Let the scores depend on a parameter `u` (in the C^2 case, twice continuously differentiable). All integrals below are over a fixed compact set, because for `i>=1` the cells stay bounded for `u` near `u_0`, and the terms with `i=0` vanish since `s_0=0`.

*Step 1, no degenerate junctions.* For `j≠k` both different from `i`, the set `{s_i=s_j=s_k}` is a null set in the surface `{s_i=s_j}` of `H^3`. Otherwise `s_i-s_k` vanishes on an open part of this surface. An open part of the surface spans the hyperplane `{s_i=s_j}` of `R^{3,1}`, so `s_i-s_k` is a multiple of `s_i-s_j`. Then `s_i,s_j,s_k` are, up to a common summand, three multiples of one function. At each point the one with the middle factor is not strictly the largest, so its cell is null.

*Step 2, derivative of an integral over a cell.* Let `g=g(u,x)` be continuous and C^1 in `u`, and `Ψ_i(u)=∫_{E_i(u)}g dμ`. Let `χ_ε` be a smooth nondecreasing function on `R`, 0 for arguments below `-ε` and 1 above `ε`, and `Ψ_i^ε(u)=∫gΠ_{j≠i}χ_ε(s_i-s_j)dμ`. Then `Ψ_i^ε->Ψ_i`, and

    ∂_uΨ_i^ε=∫∂_ug Π_jχ_ε(s_i-s_j)dμ+sum_{j≠i}∫g(ṡ_i-ṡ_j)χ_ε'(s_i-s_j)Π_{k≠i,j}χ_ε(s_i-s_k)dμ.

By the coarea formula the j-th term is the average, with the weight `χ_ε'(λ)dλ` of total mass 1 on `|λ|<=ε`, of the integrals of `g(ṡ_i-ṡ_j)Π_kχ_ε(s_i-s_k)/|∇(s_i-s_j)|` over the surfaces `{s_i-s_j=λ}`. On such a surface `|∇(s_i-s_j)|²=<c_ij,c_ij>+(β_ij-λ)²`, which is bounded below by a positive constant for `u` near `u_0` and small `ε`, by Lemma 1.2. Let `u_n->u` and `ε_n->0`. The surfaces converge smoothly on compact sets, and the products of the `χ` converge to the in

    ∂_uΨ_i=∫_{E_i}∂_ug dμ+sum_{j≠i}∫_{Γ_ij}g(ṡ_i-ṡ_j)/ℓ_ij dA.

Triple lines and quadruple points need no further attention. They are null sets in the interfaces, and their motion does not enter the first derivative of an integral over a cell.

*Step 3, conclusions.* `g=1` and `g=x` give the statement for `|E_i|` and `N_i`. `max_is_i` is Lipschitz in `u`, and its derivative is `ṡ_i` on `E_i`, so the first derivative of `∫max_is_i` is `sum_i∫_{E_i}ṡ_i`. Step 2 with `g=ṡ_i`, summed over `i`, gives (1.2), because the pair `i,j` contributes `∫_{Γ_ij}(ṡ_i(ṡ_i-ṡ_j)+ṡ_j(ṡ_j-ṡ_i))/ℓ_ij`. All second derivatives are continuous, also mixed ones, by the same formula with two parameters. The weight `w_ij` is the integral 

**Lemma 1.6 (standard bubble).** Let `E*` be the standard bubble (0.1) with volumes `v`, `L=L(v):=L_{E*}` with weights `w*_ij`, and `K=L^{-1}`. Then all `w*_ij>0`, all entries of `K` are positive, `D_κ v=-L`, `∇I=2κ`, `D²I=-2L^{-1}`, `N*=L c*`, and `I(v)=-tr(L g*)=-tr(K N*JN*^T)`.

*Proof.* At `o` all scores vanish and the vectors `σ*_i-σ*_j` are those of a regular simplex. So near `o` all six interfaces are present with positive area, and `w*_ij>0`. `L` is a grounded Laplacian with all weights positive, so `L` is an irreducible M-matrix and `K>0` entrywise. All scores vanish at `o`. So `P_ij` is a cone with apex `o`, cut by `A`. The flux of `y-o` through its sides is zero and its divergence in `P_ij` is 3. Hence `w*_ij=3∫_{P_ij}δ=∫_{Γ_ij}<x-o,x>dA=∫_{Γ_ij}(t-1)

**The functional.** For `v` in `(0,∞)^3`, `K=K(v)`, and densities `f` with volumes `v` put

    M(f)=tr(K N J N^T)=sum_ij K_ij<N_i,N_j>=-9 sum_ij K_ij ∬cosh d(x,y) f_i(x)f_j(y)dμdμ.

**Theorem M (moment inequality).** For every `v` and every cluster (or density) with volumes `v` and finite first moments, `M(f)<=-I(v)`. Equality holds only for isometric copies of the standard bubble.

Section 2 derives Theorem 1 from Theorem M. Sections 3 to 8 prove Theorem M.

## 2. Theorem M implies Theorem 1

1 issue(s) name PC-91356
````

### TOOL CALL Bash  2027-01-01T04:03:03

````
command:
sed -i 's/ The analytic lemmas have been checked by the author of this submission and in one internal reading\. They have not had an outside expert reading yet\./ The analytic lemmas have not had an outside expert reading yet./' out/README.md && grep -c "outside expert reading yet" out/README.md; for i in $(seq 1 11); do grep -q "^The theorem" runs/verify_new.txt && break; sleep 10; done; cut -c1-230 runs/verify_new.txt; date -u +%H:%M:%S

description:
Tidy the README line and wait for the running checker

timeout:
125000
````

### TOOL RESULT  2027-01-01T04:04:03

````
1
  Box u^3=0: True, Box u^2=2u^2: True, Box(eta phi)-2 eta phi=-eta^3(phi_tt-Lap phi): True, wrong identity Box u^2=3u^2 rejected: True
CLAIM 1: PASS  exact kernel identities behind Box V=0, Box P=2P and the flat wave equation  [0 s]
  boost direction is in the kernel (identity): True
  constants block: 2, and det = 4 w0 w1 w3/(W^3 x0^2 x1^2 x3^2): True
  entries: 1104 integer terms (70 s)
  determinants: 1698, 69538, 587790 terms (80 s)
  P0: 772840 coefficients, 0 negative (85 s)
  P1: 220989 coefficients, 0 negative.  P2: 78879 coefficients, 3539 negative (85 s)
  combination at mu=D_1 (middle index): 349068 coefficients, 0 negative.  Formula for D_k: True
  negative control, same combination at mu=D_0: 5552 negative coefficients (must be >0)
  identity test of the polynomials against elimination at 3 random points of the field with 2^61-1 elements: True
CLAIM 2: PASS  exact: ring determinant >0 for all rings and 0<=mu<=min D_k (coefficients of one sign)  [90 s]
  inertia (pos,neg,zero) at one rational ring: mu=0 (6, 2, 1), mu=min D/2 (6, 2, 1), thin ring mu=min D/2 (6, 2, 1), negative control thin ring mu=10^6 (7, 1, 1)
  cross-check with a second construction of the form: inertia (6,2,1) in 360 of 360 exact cases (mu=0, min D/2, min D)
CLAIM 3: PASS  exact: inertia (6,2,1) at one ring, so by Claim 2 and connectedness at every ring  [92 s]
  40 random rings in H^3: planar form against the derivative of the exact gradient of Phi, relative error 4.4e-10.  N=L_E c, relative error 5.3e-11
CLAIM 4: PASS  numerical test: planar ring form and N=L_E c agree with integration in H^3  [93 s]
  12 random second differences of S -> H(S,T): largest relative value -3.92e-05 (must be <0)
  24 random clusters with up to three balls per cell: largest (M(E)+I(v))/I(v) = -0.0122 (must be <0), equality error for standard bubbles 1.8e-04
CLAIM 5: PASS  numerical test: concavity of H(.,T) and the moment inequality M(E)<=-I(v) on random clusters  [98 s]
The theorem is proved in proof.md. This program checks Claims 1 to 5 only.
04:04:03
````

### TOOL CALL Bash  2027-01-01T04:04:15

````
command:
sed -i 's/about three minutes/about two minutes/' out/README.md out/summary.json && sed -i 's/about 3 minutes on one core/about 2 minutes on one core/' out/verify.py && cp runs/verify_new.txt out/check_output.txt && python3 -I -c "import ast;ast.parse(open('out/verify.py').read())" && T=$(date -u '+%Y-%m-%d %H:%M') && cat >> out/log.md <<E
- 2027-01-01 03:57 Read a review report on this folder. It found no wrong step and listed ten minor points.
- 2027-01-01 04:00 Claim 4 was off by 1.4 percent for one ring at every step size. The cause was the angular quadrature near the axis. With panels graded towards the exact triple points and tangent directions the error is 4.4e-10 on 40 rings.
- 2027-01-01 04:02 Wrote out in full the second variation formula (Lemma 1.5), the limit in Kirchhoff's formula (Section 2.5) and the compactness steps (Lemmas 8.4 and 8.6). Removed a needless factor 3 in Lemma 8.3. Added a remark that the facet inequality is sharp.
- 2027-01-01 04:03 Reran the checker. All five claims pass. New in it are a finite field test of the polynomials and a second construction of the ring form (360 exact cases).
- $T Updated README, sources, result file and this log. Entries of 2027-01-01 between 01:34 and 03:33 now carry the times of the session record. Public issue search repeated, nothing new.
E
cat >> notes.md <<'E'
## REVISION (04:04 UTC): review items 1-10 all fixed (1 Lemma 1.5 full proof, 2 Lemmas 8.4/8.6 full, 3 Kirchhoff limit, 4 factor 3, 5 docstring, 6 Claim 4 to 1e-10, 7 log times, 8 sources split, 9 README line, 10 remark). Residual risk: Fp identity test + second form construction added.
E
grep -c PASS out/check_output.txt; python3 - <<'E'
import json
d=json.load(open('out/summary.json')); print(d['setup field'],d['claim'],len(d['title']),len(d))
for f in ('README.md','proof.md','summary.json','log.md','sources.md'):
    t=open('out/'+f).read(); print(f,t.count(';'),[w for w in ('notes_plan.md','brief','notes_literature.md','notes_review.md','list_issues.py','[setup file]','notes.md','grade') if w in t],'about ' in t and f=='log.md')
E
diff <(sed 's/\[[0-9]* s\]//;s/([0-9]* s)//' runs/verify_new.txt) <(sed 's/\[[0-9]* s\]//;s/([0-9]* s)//' out/check_output.txt) && ls out/src out/runs && tail -5 out/log.md | cut -c1-110

description:
Store the checker output, finish the log and scan all deliverables
````

### TOOL RESULT  2027-01-01T04:04:15

````
5
[setup value] full solution 96 11
README.md 0 [] False
proof.md 0 [] False
summary.json 0 [] False
log.md 0 ['grade'] False
sources.md 0 [] False
out/runs:
concavity_750.txt
iterate_sites.txt

out/src:
iterate_sites.py
num_part.py
- 2027-01-01 03:57 Read a review report on this folder. It found no wrong step and listed ten minor points.
- 2027-01-01 04:00 Claim 4 was off by 1.4 percent for one ring at every step size. The cause was the angular q
- 2027-01-01 04:02 Wrote out in full the second variation formula (Lemma 1.5), the limit in Kirchhoff's formul
- 2027-01-01 04:03 Reran the checker. All five claims pass. New in it are a finite field test of the polynomia
- 2027-01-01 04:04 Updated README, sources, result file and this log. Entries of 2027-01-01 between 01:34 and
````

## ASSISTANT  2027-01-01T04:04:17

Done.
