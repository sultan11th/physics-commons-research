# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4745. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T17:21:03 to 2026-12-25T17:49:00.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T17:21:03

[Instruction text removed. It starts the work on PC-4745 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T17:21:05

````
command:
cd /WORK; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -120; python3 -I /TOOLS/list_issues.py PC-4745 | head -30
````

### TOOL CALL Bash  2026-12-25T17:21:06

````
command:
cd /WORK; cat notes_statement.md | head -150; echo ------; head -100 notes_literature.md
````

### TOOL RESULT  2026-12-25T17:21:07

````
Fri Dec 25 17:21:05 UTC 2026
.:
total 120
drwxrwxr-x   6 user user  4096 Dec 25 17:21 .
drwxrwxr-x 549 user user 24576 Dec 25 17:21 ..
-rw-rw-r--   1 user user  7921 Dec 25 07:29 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 13:39 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 07:29 out
-rw-rw-r--   1 user user  6930 Dec 25 07:29 notes_plan.md
-rw-rw-r--   1 user user  6526 Dec 25 13:41 notes_literature.md
-rw-rw-r--   1 user user  1017 Dec 25 07:28 probe_embed.py
-rw-rw-r--   1 user user  4868 Dec 25 07:28 probe_group.py
-rw-rw-r--   1 user user  2494 Dec 25 07:28 probe_lattice.py
-rw-rw-r--   1 user user  3754 Dec 25 07:28 probe_lattice2.py
drwxrwxr-x   2 user user  4096 Dec 25 07:28 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 6 user user 4096 Dec 25 17:21 ..
-rw-rw-r-- 1 user user    2 Dec 25 12:57 accepted_results.json
-rw-rw-r-- 1 user user 3186 Dec 25 12:57 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 12:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 12:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 07:29 .
drwxrwxr-x 6 user user 4096 Dec 25 17:21 ..
-rw-rw-r-- 1 user user 1288 Dec 25 13:41 log.md
-rw-rw-r-- 1 user user 1704 Dec 25 13:41 sources.md
   78  1179  6930 notes_plan.md
   76  1382  7921 notes_statement.md
   62  1034  6526 notes_literature.md
  216  3595 21377 total
[setup line removed]

## Main target
The answer to the question is NO. Target theorem:

There are a cube Omega in R^24, bounded real v on Omega, and a bounded even w >= 0 on R^24, such that for N = 6 spinless fermions
the first distinct excited energy of H_N(v) is an isolated eigenvalue of multiplicity 10, and every real u in L^p + L^infinity acts on its
eigenspace as a scalar. All ten states and all their normalized combinations have the same density, and all transition densities vanish.
So E^(k) is Gateaux differentiable at v for the first and the last index k of the multiplet, and no one-body potential splits the level at first order.

Optional second target (stronger, not needed for the answer): the same for the ground energy, with N = 12 and four factors.

## What counts as settled
The conjecture (Garrigue, after Corollary 1.7) covers the ground level and the first distinct excited level. The entry asks "Must some u ...".
One admissible (Omega, v, w, N, k) where no u works refutes it as stated. The proof must be complete for the continuum operator, not only for a lattice model.

## Routes
### Route A (best): hidden permutation symmetry in product form
Write x = (x^1,...,x^6) with x^j in R^4, Omega = C^6 with C a cube in R^4, v(x) = sum_j v0(x^j), w(x) = sum_j w0(x^j).
1. H is a sum of six commuting copies of a 6-particle operator h on L^2(C^6). It commutes with S_6^6 (particle labels permuted separately
   in each factor). Fermi statistics only fixes the diagonal S_6. ROUTINE.
2. Rectangle lemma. Suppose the low eigenspace of factor j is one copy of an irrep lambda_j whose diagram is a rectangle. Then lambda_j restricted to
   S_5 is irreducible (KNOWN, branching rule). A function of particle 6 commutes with S_5, so it acts on lambda_j as a scalar (KNOWN, Schur). Hence every
   product u = prod f_j(x^j) acts as a scalar on the antisymmetric part of the tensor product, and by density so does every u. ROUTINE.
3. Take K = PGL(2,5) in S_6, order 12
[... 4915 more characters cut ...]
````

### TOOL RESULT  2026-12-25T17:21:07

````
# Brief: counterexample to first-order degeneracy breaking (PC-4745)

## Exact statement (from input/problem.json)
Omega in R^d connected Lipschitz, Dirichlet conditions, N >= 2 spinless fermions. H_N(v) = sum_i(-Delta_i + v(x_i)) + sum_{i<j} w(x_i - x_j) on
antisymmetric functions. v real and w even repulsive, w not identically 0, in L^p + L^infinity, p = 1 (d=1), p > 1 (d=2), p = d/2 (d>=3). Energies E^(k) counted from
k = 0 with multiplicity. E^(k)(v) is an isolated degenerate ground energy or first distinct excited energy, k the first or last index of the multiplet.
Question: "Must some real u in (L^p+L^infinity)(Omega) make the left and right derivatives of t -> E_N^(k)(v+tu) at zero unequal?
Equivalently, can a one-body perturbation always act as a nonscalar matrix inside such an eigenspace?"
Success: one admissible example, fully proved, where every u acts as a scalar. No tolerance is involved.

## The bar
- arXiv:2012.04054 (Garrigue, CMP 386, 2021), Section 1.4. Cache `/PAPERS/2012.04054.txt`, lines 191-269. Theorem 1.6 gives the Dini derivatives (Hellmann-Feynman,
  eigenvalues of the matrix of u). Corollary 1.7 ii: differentiable at v iff the density is constant on the eigenspace iff
  N int Psi Phi dx_2..dx_N = <Psi,Phi> rho. Part iii: not differentiable when w = 0. Line 269 holds the conjecture:
  "We conjecture that at those degenerate potentials, E is not differentiable in the interacting case either, that is, there is a direction in
  which the left and right derivatives are different." Line 41 gives the setting: Lipschitz Omega, "even positive interaction potential w".
- arXiv:2206.12366 (Penz, van Leeuwen, Quantum 7, 918), Section II. Cache line 162. Maximal nullity "is possible in principle", "which seems unlikely
  in the absence of internal degrees of freedom". It gives no example. Its lattice examples are for two non-interacting particles.

## Construction
N = 6, d = 24, x = (x^1,...,x^6), x^j in R^4, Omega = C^6, C an open cube in R^4. v(x) = sum_j v0(x^j), w(x) = sum_j w0(x^j), v0 = U on C minus D and 0 on D,
w0 = U off G and 0 on G, G = -G. Everything is bounded. So H = sum_j h_j, and each h_j is a copy of
h = -Delta + sum_i v0(y_i) + sum_{i<k} w0(y_i - y_k) on L^2(C^6), y_i in R^4.

### Puzzle (one factor)
Sites A_0..A_5, B^s_0..B^s_5, B^t_0..B^t_5. Edges A_k - B^s_k - A_{s(k)} and A_k - B^t_k - A_{t(k)}, with 6-cycles s = (5,0,4,2,1,3), t = (2,0,4,5,3,1).
Two sites are compatible if they differ and are not one B^s and one B^t. An allowed pair is (site, compatible site), or (point of
edge ab, site c) with c compatible with both a and b. Two particles are never both inside edges. A configuration is allowed if all pairs are allowed.
All 6-site configurations lie on one of the two 12-site rings. On a ring six hard-core particles keep their cyclic order and can rotate until all are on A sites.
From there the reachable relabelings are <s,t> = K = PGL(2,5), order 120. So S_6 permutes the components transitively with stabilizer K.

### Geometry (to write in full)
- Put the 18 sites at points P_a in C in R^4, edges are straight segments. D = union of balls B(P_a, rho) and tubes of radius eps << rho around the edges.
  G = union of open 3*rho-neighbourhoods of all allowed differences (a point or a segment), made symmetric.
- Injectivity: need x - y = z, with x, y on the skeleton and z an allowed difference, to imply that (x,y) is that allowed pair. Formally x - y - x' + c is a combination of
  site points with parameters in a set whose span has dimension at most 4. A generic linear map to R^4 is injective on finitely many such spans.
  A formal zero forces x = x', y = c. (The other option, x' = c, is excluded since c is not an end of the edge of x'.)
  So generic points work, and on each span the map is bounded below, which gives a quantitative version. Compactness then handles small rho.
- Extra components: near a site configuration, slide all y_i linearly toward their sites. D and G are star-shaped there 
[... 10426 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:21:11

````
command:
cd /WORK; cat input/problem.json; echo; cat probe_group.py; cat probe_embed.py; cat out/log.md out/sources.md; tail -40 runs/group.log; ls runs; sed -n 30,45p /PAPERS/2012.04054.txt | cut -c1-1800
````

### TOOL RESULT  2026-12-25T17:21:11

````
{
 "id": "PC-004745",
 "no": 4745,
 "title": "First-order degeneracy breaking and non-differentiability of eigenenergies at degenerate potentials for interacting fermions",
 "summary": "Can an external potential always be adjusted slightly to split equal energy levels of interacting fermions at the leading order?",
 "statement": "Let $\\Omega\\subset\\mathbb R^d$ be a connected Lipschitz domain and use Dirichlet boundary conditions for $N\\ge2$ spinless fermions. Their Hamiltonian is $H_N(v)=\\sum_i(-\\Delta_{x_i}+v(x_i))+\\sum_{i<j}w(x_i-x_j)$ on antisymmetric wavefunctions. The real external potential $v$ and even repulsive interaction $w\\not\\equiv0$ are in $L^p+L^\\infty$ on $\\Omega$ and $\\mathbb R^d$, respectively, with $p=1$ in $d=1$, $p>1$ in $d=2$, and $p=d/2$ in $d\\ge3$. Number the min–max energies from $k=0$ with multiplicities. Suppose $E_N^{(k)}(v)$ is an isolated degenerate ground energy or first distinct excited energy below the essential spectrum and $k$ is the first or last index of its multiplet. Must some real $u\\in (L^p+L^\\infty)(\\Omega)$ make the left and right derivatives of $t\\mapsto E_N^{(k)}(v+tu)$ at zero unequal? Equivalently, can a one-body perturbation always act as a nonscalar matrix inside such an eigenspace?",
 "field": "mathematical_physics",
 "sub": "coulomb-systems-and-atoms",
 "also": [
  "quantum_physics"
 ],
 "tags": [
  "degenerate perturbation theory",
  "Dini derivatives",
  "many-body Schrodinger operators",
  "eigenvalue bifurcations",
  "density functional theory",
  "Gateaux differentiability"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2020,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "title": "Some properties of the potential-to-ground state map in quantum mechanics",
   "venue": "Communications in Mathematical Physics 386, 1803-1844",
   "year": 2021,
   "url": "https://arxiv.org/abs/2012.04054",
   "role": "posed"
  },
  {
   "title": "Geometry of Degeneracy in Potential and Density Space",
   "venue": "Quantum 7, 918 (2023)",
   "year": 2023,
   "url": "https://arxiv.org/abs/2206.12366",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "still_open": "Equivalently, can a one-body perturbation always act as a nonscalar matrix inside such an eigenspace?",
 "settled": [
  {
   "text": "Characterizes ground-state superdifferentials D(v) as convex hulls of projected Veronese varieties and identifies Gateaux differentiability at degenerate v with maximal nullity kappa = (g+1)g/2 - 1 (singleton D(v)), noting it remains unproved that kappa < (g+1)g/2 - 1 for general spinless…",
   "url": "https://arxiv.org/abs/2206.12366",
   "locator": "Section II (Eq. 9) & Section IV"
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Study two interacting fermions in one dimension or a symmetric domain, and test whether degenerate states can share identical densities with vanishing transition densities.",
 "importance_why": "It would settle when ground-state energies are differentiable in the external potential, a basic point in the mathematical foundations of density functional theory."
}
# Finite checks behind the counterexample (N=6, K=PGL(2,5) inside S6).
# 1. two 6-cycles generating K, |K|=120, transitive.   2. Ind_K^{S6} 1 = [6]+[2,2,2].
# 3. multiplicity of sgn in [2,2,2]^{tensor k}, k=0..8. 4. [2,2,2] restricted to S5 irreducible.
import itertools, sys
from collections import Counter
from functools import lru_cache
from math import factorial
N = 6
perms = list(itertools.permutations(range(N)))
mul = lambda a, b: tuple(a[b[i]] for i in range(N))          # a after b
def inv(a):
    r = [0]*N
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def cyc(p):
    s, out = set(), []
    for i in range(len(p)):
        if i not in s:
            n = 0
            while i not in s: s.add(i); i = p[i]; n += 1
            out.append(n)
    return tuple(sorted(out, reverse=True))
def gen(
[... 10420 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:21:12

````
command:
cd /WORK/; sed -n 185,272p /PAPERS/2012.04054.txt | cut -c1-2500; ls /TOOLS/python3; nproc
````

### TOOL RESULT  2026-12-25T17:21:12

````
Let $p$ be as in ( 1 ), and choose $\mathcal{V}=L^{p}+L^{\infty}$. The ground energy $v\mapsto E^{(0)}_{N}(v)$ is Lipschitz continuous, concave and weakly upper semi-continuous on $L^{p}+L^{\infty}$. When $p>\max(2d/3,2)$, it is strictly concave and strictly increasing on $\mathcal{V}_{N,\partial}^{(0)}$. The energies $v\mapsto E^{(k)}_{N}(v)$ are $\mathcal{C}^{\infty}$ on $\mathcal{V}_{N}^{(k)}$, and for all $u\in L^{p}+L^{\infty}$,

$\displaystyle\left({\rm d}_{v}E^{(k)}_{N}\right)u=\int_{\Omega}u\rho_{\Psi^{(k)}(v)}.$

The previous expression can be formally written $\big({\rm d}_{v}E^{(k)}_{N}\big)^{*}=\rho_{\Psi^{(k)}(v)}$, where $\textup{}^{*}$ denotes the dual representation at stake in Riesz’ theorem, and this corresponds to the notation $\frac{\delta E^{(k)}_{N}}{\delta u(x)}_{\mkern 1.0mu\vrule height=6.02777pt\mkern 2.0muv}$ used in the physics litterature. The second differential is $\big({\rm d}^{2}_{v}E^{(k)}_{N}\big)(h,u)=\left<h,\big({\rm d}_{v}\big(s\mapsto\rho_{\Psi^{(k)}(s)}\big)\big)u\right>$.

### 1.4. Singularities on degenerate potentials

We want to study the map $v\mapsto E^{(k)}_{N}(v)$ on singular potentials $\mathcal{V}_{N,\partial}^{(k)}\backslash\mathcal{V}_{N}^{(k)}$, to complete our general picture. To this purpose, we use the Rayleigh-Schrödinger series, that is the power series in $\alpha\in\mathbb{R}$ of $\Psi^{(k)}(v+\alpha u)$ and $E^{(k)}_{N}(v+\alpha u)$. We need to define a slightly weaker version of Gateaux derivation, because the ground state of $H+\alpha G$ in a neighborhood of $0^{+}$ is in general different from the one at $0^{-}$. Take a manifold $X$ locally modelled on a real vector space $Y$. We say that a function $f:X\rightarrow\mathbb{R}$ is Dini differentiable at $x\in X$ if for any direction $y\in Y$,

$\displaystyle\lim_{0\leqslant t\rightarrow 0^{+}}\left(f(x+ty)-f(x)\right)/t=:\left({{}^{+}}\delta_{x}f\right)(y)$

(7)

exists, i.e. $f$ has an upper Dini derivative in every direction. We also define ${{}^{-}}\delta_{x}f(y)\vcentcolon=-\left({{}^{+}}\delta_{x}f\right)(-y)$. Higher Dini derivatives ${}^{+}\delta_{x}^{n}f(y)$ are defined similarly. For possibly degenerate potentials $v\in\mathcal{V}_{N,\partial}^{(k)}$, we consider the real sphere of real eigenstates

$\displaystyle\mathcal{D}^{(k)}(v)\vcentcolon=\left\{\Psi\in\Ker\big(H_{N}(v)-E^{(k)}_{N}(v)\big)\hskip 2.84544pt\bigr|\hskip 2.84544pt\Psi(X)\in\mathbb{R},\textstyle\int\left|\Psi\right|^{2}=1\right\}.$

(8)

We define the integers $m_{k}$ and $M_{k}$ by

$\displaystyle E^{(m_{k}-1)}_{N}(v)<E^{(m_{k})}_{N}(v)=\dots=E^{(k)}_{N}(v)=\dots=E^{(M_{k})}_{N}(v)<E^{(M_{k}+1)}_{N}(v),$

(9)

so $\dim\mathcal{D}^{(k)}(v)=M_{k}-m_{k}+1$, with $E^{(-1)}_{N}(v)\vcentcolon=-\infty$ by convention.

###### Theorem 1.6 (Degenerate Hellman-Feynman) .

Let $p$ be as in ( 1 ), $\mathcal{V}=L^{p}+L^{\infty}$, $w\in L^{p}+L^{\infty}$, take a possibly degenerate potential $v\in\mathcal{V}_{N,\partial}^{(k)}$, and consider the definitions ( 7 ), ( 8 ) and ( 9 ). The energy $E^{(k)}_{N}$ is infinitely Dini differentiable on $v$, with

${}^{+}\delta_{v}E^{(k)}_{N}(u)$
$\displaystyle=\underset{\begin{subarray}{c}\Psi_{0},\dots,\Psi_{M_{k}-k}\in\mathcal{D}^{(k)}(v)\\
\Psi_{i}\perp\Psi_{j}\\
0\leqslant i,j\leqslant M_{k}-k\end{subarray}}{\text{{max}}}\hskip 2.84544pt\underset{\begin{subarray}{c}\Psi=\sum_{i=0}^{M_{k}-k}\lambda_{i}\Psi_{i}\\
\lambda_{i}\in\mathbb{C},\sum_{i}\left|\lambda_{i}\right|^{2}=1\end{subarray}}{\text{{min}}}\hskip 2.84544pt\int\rho_{\Psi}u$

$\displaystyle=\underset{\begin{subarray}{c}\Psi_{0},\dots,\Psi_{k-m_{k}}\in\mathcal{D}^{(k)}(v)\\
\Psi_{i}\perp\Psi_{j}\\
0\leqslant i,j\leqslant k-m_{k}\end{subarray}}{\text{{min}}}\hskip 2.84544pt\underset{\begin{subarray}{c}\Psi=\sum_{i=0}^{k-m_{k}}\lambda_{i}\Psi_{i}\\
\lambda_{i}\in\mathbb{C},\sum_{i}\left|\lambda_{i}\right|^{2}=1\end{subarray}}{\text{{max}}}\hskip 2.84544pt\int\rho_{\Psi}u.$

(10)

In particular, ${{}^{+}}\delta_{v}E^{(0)}_{N}(u)=\min_{\Psi\in\mathcal{D}^
[... 4585 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:23:21

````
command:
cd /WORK; mkdir -p dev; cat > dev/tab.py <<'E'
import itertools,sys
sys.path=[p for p in sys.path if p]
from functools import lru_cache
from collections import Counter
from math import factorial
from fractions import Fraction as F
@lru_cache(None)
def mn(lam, mu):
    if not mu: return 1 if sum(lam)==0 else 0
    k,L=mu[0],len(lam); beta=[lam[i]+L-1-i for i in range(L)]; t=0
    for i,b in enumerate(beta):
        c=b-k
        if c>=0 and c not in beta:
            sg=(-1)**sum(1 for x in beta if c<x<b)
            nb=sorted(beta[:i]+[c]+beta[i+1:],reverse=True)
            t+=sg*mn(tuple(nb[j]-(L-1-j) for j in range(L)),mu[1:])
    return t
def parts(n,m=None):
    m=m or n
    if n==0: yield (); return
    for a in range(min(n,m),0,-1):
        for r in parts(n-a,a): yield (a,)+r
def z(c):
    r=1
    for a,m in Counter(c).items(): r*=a**m*factorial(m)
    return r
def smult(ls,N):
    t=F(0)
    for c in parts(N):
        p=(-1)**sum(x-1 for x in c)
        for l in ls: p*=mn(l,c)
        t+=F(p,z(c))
    return int(t)
R=(2,2,2)
for mu in parts(6):
    print(mu,mn(mu,(1,)*6),[smult([R]*k+[mu],6) for k in range(6)],[smult([R]*k+[mu]*2,6) for k in range(6)],[smult([R]*k+[(3,3),mu],6) for k in range(4)])
E
python3 -I dev/tab.py
````

### TOOL RESULT  2026-12-25T17:23:21

````
(6,) 1 [0, 0, 0, 0, 0, 1] [0, 0, 0, 0, 0, 1] [0, 1, 1, 4]
(5, 1) 5 [0, 0, 0, 1, 5, 25] [0, 0, 1, 4, 21, 105] [0, 0, 0, 2]
(4, 2) 9 [0, 0, 0, 0, 3, 24] [0, 0, 1, 9, 55, 306] [0, 1, 3, 13]
(4, 1, 1) 10 [0, 0, 1, 3, 13, 55] [0, 1, 3, 16, 81, 416] [0, 0, 1, 6]
(3, 3) 5 [0, 1, 1, 4, 11, 41] [0, 0, 0, 1, 10, 70] [0, 0, 0, 1]
(3, 2, 1) 16 [0, 0, 0, 2, 12, 66] [1, 2, 10, 46, 226, 1118] [0, 0, 2, 12]
(3, 1, 1, 1) 10 [0, 0, 0, 1, 6, 35] [0, 1, 3, 16, 81, 416] [0, 1, 3, 13]
(2, 2, 2) 5 [0, 0, 0, 0, 1, 10] [0, 0, 0, 1, 10, 70] [1, 1, 4, 11]
(2, 2, 1, 1) 9 [0, 0, 1, 3, 13, 54] [0, 0, 1, 9, 55, 306] [0, 0, 0, 3]
(2, 1, 1, 1, 1) 5 [0, 0, 0, 0, 2, 15] [0, 0, 1, 4, 21, 105] [0, 0, 1, 5]
(1, 1, 1, 1, 1, 1) 1 [1, 0, 1, 1, 4, 11] [0, 0, 0, 0, 0, 1] [0, 0, 0, 0]
````

### TOOL CALL Bash  2026-12-25T17:27:08

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (started 2026-12-25 17:21 UTC)
Better than Route A of plan: ONE operator in d=15 (any d>=15), N=6, ground level AND first excited level both 3-fold and never split at first order.
Factors x=(x^1..x^4 in R^3, x^5 in R^2, x^6 in R^{d-14}):
- 1-4: PGL(2,5) ring puzzle, low cluster [6]+[222]. In R^3 (not R^4): generic L:R^18->R^3 injective on finitely many spans of dim<=3. Leaks only for both
  particles interior to edges, separated from the allowed set, killed by deep wells -V on A balls (V>6 lambda1(ball)). Deep wells also remove need for connectedness of Q.
- 5: annulus in R^2, two antipodal clusters, w0=kappa near, 0 antipodal, U else. 3-3 split wins (6 pairs vs >=7). K=S3wrS2, Ind=[6]+[42].
- 6: two wells, w0=U unless |z_1|<1: all six in one well. Two copies of [6], split by delta>0 (ground simple).
Low sgn part: sgn in [222]^k x [6] is 0 for k<=4, in [222]^k x [42] is 0 for k<=3 and 3 for k=4. So only all-excited: mult 3, times two levels of factor 6.
Scalar: rectangles -> Schur on S5. One nonrectangular factor allowed: averaging over the diagonal S_6 gives tr/dim.
Plan: out/verify.py, out/proof.md, then prior search again.
E
cat probe_lattice2.py | head -5
P=/TOOLS/python3; $P -I -c "import numpy,scipy,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__)"; python3 -I -c "import numpy;print(numpy.__version__)"; python3 --version
grep -n "maximal nullity\|unlikely" .././/PAPERS/2206.12366.txt | cut -c1-1500 | head; grep -n "aplacian" /PAPERS/1010.2717.txt | cut -c1-900
````

### TOOL RESULT  2026-12-25T17:27:09

````
# Lattice version of one factor: 6 particles, 18 sites, hopping -1, penalty U for B^sigma/B^tau pairs.
# Lowest energies in every S6 irrep, by Young orthogonal form on (sorted set) x (irrep space).
import sys, itertools, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
s=eval(sys.argv[1]); t=eval(sys.argv[2])
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'
2.3.4
Python 3.12.9
162:Hence, the basic classification of density regions will be in $(g,\kappa)$, the degree $g\in\{2,3,\ldots\}$ and the nullity $\kappa\in\{0,\ldots,(g+1)g/2-1\}$. That $\kappa=(g+1)g/2-1$ is possible in principle, but this implies that every state in $\mathcal{U}$ is mapped to the exactly same density, which seems unlikely in the absence of internal degrees of freedom. This also implies that all $\rho_{\overline{kl}}$ must be zero, since they sum up to zero and cannot be equal to the density. The same two assertions also appear in Garrigue [11, Cor. 1.7] for the conservation of degeneracy in certain directions of potential variation. The density region is then just a single point, a singleton set , and no special geometry arises. A larger $\kappa$ cannot occur because then $\rho$ would be the zero map. We can now imagine a mapping $\deg:\rho\mapsto g$ that assigns to every element of $\mathsf{Dens}$ that is the ground-state density for some potential $v$ (“$v$-representable”) the degree of the degeneracy region it belongs to. The “rich structure” [ 25 ] of this map will become apparent in the following examples.
403:The previous result of Ullrich and Kohn [10] did not contain a reference to the nullity and implicitly assumed $\kappa=0$, so their dimension is $M-(g+1)g/2$, which is less then the possible maximal dimension of Theorem 8 if $\kappa>0$. Taking the maximal nullity, $\kappa=(g+1)g/2-1$, the maximal dimension for the potential manifold that preserves degeneracy evaluates as $M-1$, which is just the full dimensionality of the potential space (modulo constants) and thus invalidates the argument of Ullrich and Kohn [10] that degeneracy is rare in potential space. Nevertheless, the potentials that lead to degeneracy are still expected to be of measure zero in the absence of internal degrees of freedom, since they either have to obey certain symmetries or trigger accidental degeneracy, so Theorem 8 is simply not useful for the case of maximal nullity. The result also does not fit to the maximal dimension derived in Penz and van
312:The $2$-blind fermionic Hamiltonians we used to disprove Erdahl’s conjecture are quite different from fermionic Hamiltonians that physicists usually encounter, which have two-body potential terms as well as one-body terms having the form of a Laplacian. This leads to a question of fundamental importance in developing physically realizable quantum codes; can Hamiltonians with physically reasonable Laplacian and local potential terms, including realistic spin and magnetic interactions, be $2$-blind?
````

### TOOL CALL Bash  2026-12-25T17:28:26

````
command:
cd /WORK; mkdir -p out/src; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: a degenerate ground level and first excited level of six spinless fermions
that no one-body potential splits at first order.   Run: python3 -I verify.py  (needs numpy)
Exact integer arithmetic everywhere except CLAIM 6, which is an independent floating-point test."""
import itertools, json, os, sys, time
from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
from math import factorial
import numpy as np

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ALL = {}
def claim(n, ok, text):
    ALL[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f} s]", flush=True)
def info(*a): print("   ", *a, flush=True)

# ---------------------------------------------------------------- permutations and characters
N = 6
PERMS = list(itertools.permutations(range(N)))
def mul(a, b): return tuple(a[b[i]] for i in range(N))
def inverse(a):
    r = [0]*N
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def ctype(p):
    seen, out = set(), []
    for i in range(len(p)):
        n = 0
        while i not in seen: seen.add(i); i = p[i]; n += 1
        if n: out.append(n)
    return tuple(sorted(out, reverse=True))
def sign(p): return (-1)**sum(c-1 for c in ctype(p))
def generated(gens):
    e = tuple(range(N)); G = {e}; st = [e]
    while st:
        x = st.pop()
        for g in gens:
            y = mul(g, x)
            if y not in G: G.add(y); st.append(y)
    return G
@lru_cache(None)
def chi(lam, mu):                       # Murnaghan-Nakayama rule on beta numbers
    if not mu: return int(sum(lam) == 0)
    k, L = mu[0], len(lam)
    beta = [lam[i]+L-1-i for i in range(L)]; t = 0
    for i, b in enumerate(beta):
        c = b-k
        if c >= 0 and c not in beta:
            nb = sorted(beta[:i]+[c]+beta[i+1:], reverse=True)
            t += (-1)**sum(c < x < b for x in beta)*chi(tuple(nb[j]-(L-1-j) for j in range(L)), mu[1:])
    return t
def partitions(n, m=None):
    m = m or n
    if n == 0: yield (); return
    for a in range(min(n, m), 0, -1):
        for r in partitions(n-a, a): yield (a,)+r
IRREPS = list(partitions(N))
CLASSES = Counter(ctype(p) for p in PERMS)
def fixed_dim(K, lam):                  # multiplicity of lam in Ind_K 1
    q = Fr(sum(chi(lam, ctype(k)) for k in K), len(K)); assert q.denominator == 1
    return int(q)
def sgn_mult(lams):                     # multiplicity of sgn in the tensor product
    t = 0
    for c, n in CLASSES.items():
        p = n*(-1)**sum(x-1 for x in c)
        for l in lams: p *= chi(l, c)
        t += p
    assert t % 720 == 0
    return t//720
TRIV, R, M = (6,), (2, 2, 2), (4, 2)

s, t = (5, 0, 4, 2, 1, 3), (2, 0, 4, 5, 3, 1)
K1 = generated([s, t])
K2 = {p for p in PERMS if {p[0], p[1], p[2]} in ({0, 1, 2}, {3, 4, 5})}
ind1 = {l: fixed_dim(K1, l) for l in IRREPS if fixed_dim(K1, l)}
ind2 = {l: fixed_dim(K2, l) for l in IRREPS if fixed_dim(K2, l)}
info("orders", len(K1), len(K2), " Ind_K1 1 =", ind1, " Ind_K2 1 =", ind2)
info("class counts K1", dict(sorted(Counter(map(ctype, K1)).items())))
info("class counts K2", dict(sorted(Counter(map(ctype, K2)).items())))
tab_triv = [sgn_mult([R]*k) for k in range(5)]
tab_M = [sgn_mult([R]*k+[M]) for k in range(5)]
info("sgn in [222]^k, k=0..4:", tab_triv, "   sgn in [222]^k x [42], k=0..4:", tab_M)
ok = (len(K1) == 120 and len(K2) == 72 and ctype(s) == ctype(t) == (6,)
      and ind1 == {TRIV: 1, R: 1} and ind2 == {TRIV: 1, M: 1}
      and tab_triv == [0]*5 and tab_M == [0, 0, 0, 0, 3])
info("negative control, five [222] factors and no [42]: multiplicity", sgn_mult([R]*5), "(simple level, not degenerate)")
ok &= sgn_mult([R]*5) == 1
claim(1, ok, "low clusters are [6]+[222] and [6]+[42], and sgn occurs only when all five factors are excited, 3 times")

# ---------------------------------------------------------------- CLAIM 2: scalar action, exact over the integers
def specht(lam):
    """Integer matrices of S_6 on the Specht module, computed from polytabloids in the span of tabloids."""
    def rows(tab): return tuple(frozenset(r) for r in tab)
    def standard():
        out = []
        def rec(tab, k):
            if k == N: out.append([list(r) for r in tab]); return
            for i in range(len(lam)):
                if len(tab[i]) < lam[i] and (i == 0 or len(tab[i-1]) > len(tab[i])):
                    tab[i].append(k); rec(tab, k+1); tab[i].pop()
        rec([[] for _ in lam], 0)
        return out
    def polytabloid(tab):
        cols = [[tab[i][j] for i in range(len(tab)) if len(tab[i]) > j] for j in range(lam[0])]
        v = Counter()
        for ch in itertools.product(*[list(itertools.permutations(c)) for c in cols]):
            m, sg = {}, 1
            for c, d in zip(cols, ch):
                for a, b in zip(c, d): m[a] = b
            sg = sign(tuple(m[i] for i in range(N)))
            v[rows([[m[x] for x in r] for r in tab])] += sg
        return v
    st = standard(); vec = [polytabloid(x) for x in st]
    keys = sorted({k for v in vec for k in v}, key=lambda k: [sorted(r) for r in k]); ix = {k: i for i, k in enumerate(keys)}
    B = np.zeros((len(keys), len(st)), dtype=np.int64)
    for j, v in enumerate(vec):
        for k, c in v.items(): B[ix[k], j] = c
    Bf = np.linalg.pinv(B.astype(float))
    reps = {}
    for p in PERMS:
        PB = np.zeros_like(B)
        for k in keys: PB[ix[tuple(frozenset(p[x] for x in r) for r in k)]] = B[ix[k]]
        X = np.rint(Bf @ PB).astype(np.int64)
        assert (B @ X == PB).all()      # exact: X is the matrix of p
        reps[p] = X
    return reps
REP = {l: specht(l) for l in (R, M)}
S5 = [p for p in PERMS if p[5] == 5]
rng = np.random.default_rng(7)
def commuting(lam):                     # random integer operator commuting with S_5
    d = REP[lam][PERMS[0]].shape[0]; X = rng.integers(-3, 4, (d, d))
    return sum(REP[lam][p] @ X @ REP[lam][inverse(p)] for p in S5)
def is_scalar(X): return (X == X[0, 0]*np.eye(len(X), dtype=X.dtype)).all()
PR = 536870909                          # prime below 2^29
def apply(mats, v):                     # tensor product of matrices applied to a tensor, mod PR
    for j, A in enumerate(mats):
        v = np.moveaxis(np.tensordot(A % PR, v, axes=(1, j)) % PR, 0, j)
    return v
def rank_mod(A):
    A = A.copy() % PR; r = 0
    for c in range(A.shape[1]):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        A[[r, r+nz[0]]] = A[[r+nz[0], r]]
        A[r] = A[r]*pow(int(A[r, c]), -1, PR) % PR
        for i in range(len(A)):
            if i != r and A[i, c]: A[i] = (A[i]-A[i, c]*A[r]) % PR
        r += 1
        if r == len(A): break
    return r
def project(lams, v):                   # sum over S_6 of sgn(p) (tensor of rep matrices), mod PR
    out = np.zeros_like(v)
    for p in PERMS: out = (out + sign(p)*apply([REP[l][p] for l in lams], v)) % PR
    return out
def scalar_test(lams, m):
    """basis of the sgn space (dimension m), random commuting T_j: is the compression scalar, and equal to prod tr/dim?"""
    dims = [REP[l][PERMS[0]].shape[0] for l in lams]
    B = []
    while len(B) < m:
        w = project(lams, rng.integers(0, PR, dims))
        if rank_mod(np.array([b.ravel() for b in B]+[w.ravel()])) == len(B)+1: B.append(w)
    extra = project(lams, rng.integers(0, PR, dims))
    dim_ok = rank_mod(np.array([b.ravel() for b in B]+[extra.ravel()])) == m
    Ts = [commuting(l) for l in lams]
    s = 720
    for T, d in zip(Ts, dims): s = s*(int(np.trace(T)) % PR)*pow(d, -1, PR) % PR
    scalar = all((project(lams, apply(Ts, b)) == s*b % PR).all() for b in B)
    return dim_ok, scalar
hom = all((REP[l][mul(p, q)] == REP[l][p] @ REP[l][q]).all() for l in (R, M) for p in (s, t, (1, 0, 2, 3, 4, 5)) for q in PERMS)
char_ok = all(np.trace(REP[l][p]) == chi(l, ctype(p)) for l in (R, M) for p in PERMS)
schur = all(is_scalar(commuting(R)) for _ in range(20))
nonsc = not is_scalar(commuting(M))
irr = Fr(sum(chi(R, ctype(p))**2 for p in S5), 120)
res = [scalar_test([R]*4+[M], 3) for _ in range(2)]
ctrl = scalar_test([R, R, M, M], sgn_mult([R, R, M, M]))
info("reps are homomorphisms:", hom, " characters agree:", char_ok, " norm of [222] on S_5:", irr)
info("operators commuting with S_5: scalar on [222]:", schur, "  non-scalar on [42]:", nonsc)
info("sgn space of [222]^4 x [42]: (dimension 3, compression scalar) =", res)
info("negative control, two [42] factors, dimension", sgn_mult([R, R, M, M]), ": compression scalar =", ctrl[1], "(must be False)")
claim(2, hom and char_ok and irr == 1 and schur and nonsc and all(a and b for a, b in res) and ctrl[0] and not ctrl[1],
      "one-particle operators act as scalars on the 3-dimensional sgn space")

# ---------------------------------------------------------------- CLAIM 3: ring puzzle
A = list(range(6)); ring = [0]*6+[1]*6+[2]*6          # sites 0-5 = A, 6-11 = B^s, 12-17 = B^t
def edges_of(gs): return [(a, 6+6*r+k) for r, g in enumerate(gs) for k in range(6) for a in (k, g[k])]
def compat(a, b): return a != b and not (ring[a] and ring[b] and ring[a] != ring[b])
def puzzle(gs):
    nb = {i: [] for i in range(18)}
    for a, b in edges_of(gs): nb[a].append(b); nb[b].append(a)
    start = tuple(A); seen = {start}; st = [start]
    while st:
        c = st.pop()
        for i in range(6):
            for b in nb[c[i]]:
                if all(j == i or (compat(c[j], b) and compat(c[j], c[i])) for j in range(6)):
                    d = c[:i]+(b,)+c[i+1:]
                    if d not in seen: seen.add(d); st.append(d)
    return seen
E = edges_of([s, t])
comp = puzzle([s, t]); home = {c for c in comp if max(c) < 6}
nsets = sum(all(compat(a, b) for a, b in itertools.combinations(c, 2)) for c in itertools.combinations(range(18), 6))
info("distinct edges", len(set(E)), " labelled component", len(comp), " allowed unlabelled configurations", nsets, " return set", len(home))
c1 = len(set(E)) == 24 and home == K1 and len(comp) == nsets*120
g2 = (1, 2, 3, 4, 5, 0)
ctrl_home = {c for c in puzzle([g2, g2]) if max(c) < 6}
info("negative control, both rings equal: return group order", len(ctrl_home), "(6, not 120)")
claim(3, c1 and len(ctrl_home) == 6, "the ring puzzle returns to the home sites exactly with the group K1 of order 120, 6 components")

# ---------------------------------------------------------------- CLAIM 4: generic embedding in R^3
def embed_check(L):
    """L: 18 integer points in R^3. Exact test that the linear map e_a -> L[a] is injective on every span of the proof,
    and exact list of leaks (pairs not allowed upstairs whose difference is an allowed difference)."""
    I = np.eye(18, dtype=np.int64); L = np.array(L, dtype=np.int64)
    Ea = np.array(E); m = len(Ea)
    def injective(V):                   # V: (n,3,18) integer vectors, compare rank upstairs with rank of the image
        W = V @ L
        G = V @ V.transpose(0, 2, 1)
        def det3(X): return (X[:, 0, 0]*(X[:, 1, 1]*X[:, 2, 2]-X[:, 1, 2]*X[:, 2, 1])
                             - X[:, 0, 1]*(X[:, 1, 0]*X[:, 2, 2]-X[:, 1, 2]*X[:, 2, 0])
                             + X[:, 0, 2]*(X[:, 1, 0]*X[:, 2, 1]-X[:, 1, 1]*X[:, 2, 0]))
        def rank(gram, d3):
            two = np.zeros(len(gram), bool)
            for i, j in ((0, 1), (0, 2), (1, 2)): two |= gram[:, i, i]*gram[:, j, j]-gram[:, i, j]**2 != 0
            one = (gram[:, [0, 1, 2], [0, 1, 2]] != 0).any(1)
            return np.where(d3, 3, np.where(two, 2, np.where(one, 1, 0)))
        up = rank(G, det3(G) != 0); dn = rank(W @ W.transpose(0, 2, 1), det3(W) != 0)
        return bool((up == dn).all()), len(V)
    d = I[Ea[:, 1]]-I[Ea[:, 0]]; a = I[Ea[:, 0]]
    ok, cnt = True, 0
    def test(v1, v2, v3):
        nonlocal ok, cnt
        r, n = injective(np.stack([v1, v2, v3], 1)); ok &= r; cnt += n
    i, j = [x.ravel() for x in np.meshgrid(range(m), range(m), indexing="ij")]
    test(d[i], d[j], a[i]-a[j])                                               # (W1) injective on the skeleton
    for b in range(18):                                                       # (W2) one of the two particles on site b
        for c in range(18):
            test(d[i], d[j], a[i]+I[c]-I[b]-a[j]); test(d[i], d[j], a[i]+a[j]-I[b]-I[c])
    for k in range(m): test(d[i], d[j], np.broadcast_to(d[k], (m*m, 18)))     # (W3) leaks stay away
    # exact leak list by Cramer's rule: x - y = +-(x' - c), x in e_i, y in e_j, x' in e_k, c compatible with e_k
    leaks, bad, closest = 0, 0, Fr(1)
    dL, aL = d @ L, a @ L
    def det(p, q, r): return np.einsum("ni,ni->n", p, np.cross(q, r))
    for k in range(m):
        for c in range(18):
            if not (compat(c, E[k][0]) and compat(c, E[k][1])): continue
            for sg in (1, -1):
                v1, v2, v3 = dL[i], -dL[j], np.broadcast_to(-sg*dL[k], (m*m, 3)); rhs = -(aL[i]-aL[j]-sg*(aL[k]-L[c]))
                D = det(v1, v2, v3); S = det(rhs, v2, v3); T = det(v1, rhs, v3); Q = det(v1, v2, rhs)
                f = np.where(D < 0, -1, 1); D, S, T, Q = D*f, S*f, T*f, Q*f
                hit = np.nonzero((D > 0) & (S >= 0) & (S <= D) & (T >= 0) & (T <= D) & (Q >= 0) & (Q <= D))[0]
                for h in hit:
                    u, w = Fr(int(S[h]), int(D[h])), Fr(int(T[h]), int(D[h]))
                    ex, ey = E[i[h]], E[j[h]]
                    if 0 < u < 1 and 0 < w < 1: leaks += 1; closest = min(closest, u, 1-u, w, 1-w); continue
                    # a particle sits on a site: the pair must be allowed upstairs
                    px = (ex[int(u)],) if u in (0, 1) else ex; py = (ey[int(w)],) if w in (0, 1) else ey
                    if not all(compat(p, q) for p in px for q in py): bad += 1
    return ok, cnt, leaks, bad, closest
CERT = json.load(open(os.path.join(HERE, "points_R3.json")))["points"]
r4 = embed_check(CERT)
info("spans checked", r4[1], " all injective:", r4[0], "  isolated leaks (both particles inside edges):", r4[2],
     " forbidden pairs with a particle on a site:", r4[3], " closest leak parameter to an edge end: %.2e" % float(r4[4]))
flat = [[p[0], p[1], 0] for p in CERT]
r4c = embed_check(flat)
info("negative control, points flattened into a plane: injective =", r4c[0], "(must be False)")
claim(4, r4[0] and r4[3] == 0 and r4[4] > 0 and not r4c[0], "explicit integer points in R^3 carry the puzzle, leaks are isolated and away from sites")

# ---------------------------------------------------------------- CLAIM 5: annulus factor
rho = Fr(1, 100)                        # annulus 1-rho < |y| < 1+rho, near: |z| < 1/2, far: |z| > 2-tau
def annulus_ok(rho, tau, near):
    far = 2-tau
    if far <= 0: return False
    q = 4*(1+rho)**2-far**2             # far(i,k) gives |y_i+y_k|^2 < q
    return (2*near < far                # near+near is never far
            and far-near > near         # near+far is never near
            and 4*q < near**2           # far+far gives |y_i-y_l| < 2 sqrt(q) < near
            and 2*(1-rho) > far)        # antipodal points at any allowed radii are far
c5 = annulus_ok(rho, Fr(3, 100), Fr(1, 2))
pairs = {n: n*(n-1)//2+(6-n)*(5-n)//2 for n in range(4)}
c5 &= pairs[3] == 6 and min(pairs[n] for n in range(3)) == 7
info("near pairs for splits 0-6, 1-5, 2-4, 3-3:", [pairs[n] for n in range(4)])
info("negative control, wide annulus rho=3/10:", annulus_ok(Fr(3, 10), Fr(61, 100), Fr(1, 2)), "(must be False)")
rr = np.random.default_rng(3); viol = nq = 0
for _ in range(200000):                 # random triples near the allowed set
    th = rr.uniform(0, 2*np.pi)+np.pi*rr.integers(0, 2, 3)+rr.normal(0, .15, 3)
    y = rr.uniform(.99, 1.01, 3)*np.exp(1j*th)
    z = [abs(y[0]-y[1]), abs(y[1]-y[2]), abs(y[0]-y[2])]
    if all(q < .5 or q > 1.97 for q in z): nq += 1; viol += sum(q > 1.97 for q in z) % 2
info("random allowed triples", nq, " violating the two-cluster rule:", viol)
claim(5, c5 and viol == 0 and nq > 1000 and not annulus_ok(Fr(3, 10), Fr(61, 100), Fr(1, 2)),
      "near is an equivalence relation with at most two classes, 3-3 splits have the fewest near pairs")

# ---------------------------------------------------------------- CLAIM 6: independent end-to-end test on random lattice models
MS = 4                                  # one factor: six particles on 4 lattice points, random symmetric Hamiltonian
IDX = np.array(list(itertools.product(range(MS), repeat=N)))
POW = MS**np.arange(N-1, -1, -1)
PINDEX = {p: (IDX[:, list(p)] @ POW) for p in PERMS}  # (R(p) f)(y) = f(y o p)
def lattice_level(lam, rng):
    """lowest level of a random S_6-invariant lattice Hamiltonian inside the lam-isotypic part: orthonormal basis"""
    v = rng.normal(size=MS)*2; w = rng.normal(size=(MS, MS)); w = w+w.T; hop = rng.normal(size=(MS, MS)); hop = hop+hop.T
    V = v[IDX].sum(1)+sum(w[IDX[:, i], IDX[:, j]] for i, j in itertools.combinations(range(N), 2))
    def H(f):
        g = V[:, None]*f; F = f.reshape((MS,)*N+(-1,))
        for i in range(N): g = g+np.moveaxis(np.tensordot(hop, F, axes=(1, i)), 0, i).reshape(g.shape)
        return g
    dim = chi(lam, (1,)*N)
    ssyt = int(sum(n*chi(lam, c)*MS**len(c) for c, n in CLASSES.items()))//720
    f = rng.normal(size=(MS**N, dim*ssyt+5)); g = np.zeros_like(f)
    for p in PERMS: g += chi(lam, ctype(p))*f[PINDEX[p]]
    U, S, _ = np.linalg.svd(g, full_matrices=False); U = U[:, S > 1e-8*S[0]]
    assert U.shape[1] == dim*ssyt
    e, Z = np.linalg.eigh(U.T @ H(U))
    assert e[dim-1]-e[0] < 1e-9 < e[dim]-e[0]   # one copy of the irrep
    return U @ Z[:, :dim]
def end_to_end(lams, seed, trials=4):
    rng = np.random.default_rng(seed)
    F = [lattice_level(l, rng) for l in lams]; dims = [f.shape[1] for f in F]
    mats = {p: [f.T @ f[PINDEX[p]] for f in F] for p in PERMS}
    m = sgn_mult(lams)
    def ap(ms, x):
        for j, a in enumerate(ms): x = np.moveaxis(np.tensordot(a, x, axes=(1, j)), 0, j)
        return x
    vecs = []
    for _ in range(m+1):
        x = rng.normal(size=dims); vecs.append(sum(sign(p)*ap(mats[p], x) for p in PERMS).ravel()/720)
    Q, S, _ = np.linalg.svd(np.array(vecs).T, full_matrices=False)
    assert S[m] < 1e-9*S[0] < S[m-1]
    Q = Q[:, :m]; dev = 0
    for _ in range(trials):             # one-body potential u = product of random functions, acting on particle 6
        T = [f.T @ (rng.normal(size=MS)[IDX[:, 5]][:, None]*f) for f in F]
        G = np.array([Q.T @ ap(T, Q[:, b].reshape(dims)).ravel() for b in range(m)])
        G = G/np.linalg.norm([np.prod([np.linalg.norm(x, 2) for x in T])])
        dev = max(dev, np.abs(G-np.trace(G)/m*np.eye(m)).max())
    return m, dev
good = [end_to_end([R]*4+[M], sd) for sd in (11, 12)]
badc = end_to_end([R, R, M, M], 13)
info("random lattice models, [222]^4 x [42]: (multiplicity, largest deviation from a scalar) =", [(m, f"{x:.1e}") for m, x in good])
info("negative control, [222]^2 x [42]^2: multiplicity", badc[0], f" deviation {badc[1]:.1e} (must be large)")
claim(6, all(m == 3 and x < 1e-11 for m, x in good) and badc[1] > 1e-5,
      "antisymmetric states built from random lattice factors share one density and have zero transition densities")

print("ALL CLAIMS PASS" if len(ALL) == 6 and all(ALL.values()) else "SOME CLAIM FAILED")
sys.exit(0 if len(ALL) == 6 and all(ALL.values()) else 1)
E
cat > dev/mkpts.py <<'E'
import json,numpy as np,sys
rng=np.random.default_rng(int(sys.argv[1])); P=rng.integers(-60,61,(18,3)).tolist()
json.dump({"what":"integer points P_a in R^3, a=0..5 sites A, 6..11 sites B^s, 12..17 sites B^t","points":P},open(sys.argv[2],"w"))
E
python3 -I dev/mkpts.py 1 out/points_R3.json; cd out; time OMP_NUM_THREADS=1 python3 -I verify.py
````

### TOOL RESULT  2026-12-25T17:29:08

````
Exit code 1
    orders 120 72  Ind_K1 1 = {(6,): 1, (2, 2, 2): 1}  Ind_K2 1 = {(6,): 1, (4, 2): 1}
    class counts K1 {(1, 1, 1, 1, 1, 1): 1, (2, 2, 1, 1): 15, (2, 2, 2): 10, (3, 3): 20, (4, 1, 1): 30, (5, 1): 24, (6,): 20}
    class counts K2 {(1, 1, 1, 1, 1, 1): 1, (2, 1, 1, 1, 1): 6, (2, 2, 1, 1): 9, (2, 2, 2): 6, (3, 1, 1, 1): 4, (3, 2, 1): 12, (3, 3): 4, (4, 2): 18, (6,): 12}
    sgn in [222]^k, k=0..4: [0, 0, 0, 0, 0]    sgn in [222]^k x [42], k=0..4: [0, 0, 0, 0, 3]
    negative control, five [222] factors and no [42]: multiplicity 1 (simple level, not degenerate)
CLAIM 1: PASS  low clusters are [6]+[222] and [6]+[42], and sgn occurs only when all five factors are excited, 3 times  [0 s]
    reps are homomorphisms: True  characters agree: True  norm of [222] on S_5: 1
    operators commuting with S_5: scalar on [222]: True   non-scalar on [42]: True
    sgn space of [222]^4 x [42]: (dimension 3, compression scalar) = [(True, True), (True, True)]
    negative control, two [42] factors, dimension 1 : compression scalar = False (must be False)
CLAIM 2: PASS  one-particle operators act as scalars on the 3-dimensional sgn space  [3 s]
    distinct edges 24  labelled component 221640  allowed unlabelled configurations 1847  return set 120
    negative control, both rings equal: return group order 6 (6, not 120)
CLAIM 3: PASS  the ring puzzle returns to the home sites exactly with the group K1 of order 120, 6 components  [7 s]
    spans checked 387648  all injective: True   isolated leaks (both particles inside edges): 12196  forbidden pairs with a particle on a site: 0  closest leak parameter to an edge end: 5.50e-04
    negative control, points flattened into a plane: injective = False (must be False)
CLAIM 4: PASS  explicit integer points in R^3 carry the puzzle, leaks are isolated and away from sites  [8 s]
    near pairs for splits 0-6, 1-5, 2-4, 3-3: [15, 10, 7, 6]
    negative control, wide annulus rho=3/10: False (must be False)
    random allowed triples 167054  violating the two-cluster rule: 0
CLAIM 5: FAIL  near is an equivalence relation with at most two classes, 3-3 splits have the fewest near pairs  [11 s]
    random lattice models, [222]^4 x [42]: (multiplicity, largest deviation from a scalar) = [(3, '2.2e-15'), (3, '3.9e-15')]
    negative control, [222]^2 x [42]^2: multiplicity 1  deviation 0.0e+00 (must be large)
CLAIM 6: FAIL  antisymmetric states built from random lattice factors share one density and have zero transition densities  [41 s]
SOME CLAIM FAILED

real	0m41.178s
user	0m32.370s
sys	0m8.763s
````

### TOOL CALL Bash  2026-12-25T17:29:20

````
command:
cd /WORK; cat > dev/ctl.py <<'E'
import re
src=open('out/verify.py').read().split("TRIV, R, M")[0].replace('__file__','"x"')
exec(src)
R,M,S,F=(2,2,2),(4,2),(3,2,1),(5,1)
for l in ([M]*3,[R,M,S],[R,R,S,M],[R,R,R,M,M],[R,M,M,M],[F,M,M],[R,R,F,M],[F,F,M,M],[R,M,F,M]):
    import math
    print(l,sgn_mult(l),math.prod(chi(x,(1,)*6) for x in l))
E
python3 -I dev/ctl.py
python3 - <<'E'
p='out/verify.py'; x=open(p).read()
x=x.replace("            and 4*q < near**2           # far+far gives |y_i-y_l| < 2 sqrt(q) < near\n","            and 4*q < far**2            # far+far gives |y_i-y_l| < 2 sqrt(q) < 2-tau, so not far, so near\n")
open(p,'w').write(x)
E
grep -n "4\*q" out/verify.py
````

### TOOL RESULT  2026-12-25T17:29:20

````
[(4, 2), (4, 2), (4, 2)] 0 729
[(2, 2, 2), (4, 2), (3, 2, 1)] 1 720
[(2, 2, 2), (2, 2, 2), (3, 2, 1), (4, 2)] 5 3600
[(2, 2, 2), (2, 2, 2), (2, 2, 2), (4, 2), (4, 2)] 9 10125
[(2, 2, 2), (4, 2), (4, 2), (4, 2)] 4 3645
[(5, 1), (4, 2), (4, 2)] 0 405
[(2, 2, 2), (2, 2, 2), (5, 1), (4, 2)] 2 1125
[(5, 1), (5, 1), (4, 2), (4, 2)] 1 2025
[(2, 2, 2), (4, 2), (5, 1), (4, 2)] 4 2025
279:            and 4*q < far**2            # far+far gives |y_i-y_l| < 2 sqrt(q) < 2-tau, so not far, so near
````

### TOOL CALL Bash  2026-12-25T17:29:31

````
command:
cd /WORK; python3 - <<'E'
p='out/verify.py'; x=open(p).read()
def r(a,b,n=1):
    global x
    assert x.count(a)==n,(a,x.count(a)); x=x.replace(a,b)
r("TRIV, R, M = (6,), (2, 2, 2), (4, 2)","TRIV, R, M, Q5 = (6,), (2, 2, 2), (4, 2), (5, 1)")
r("REP = {l: specht(l) for l in (R, M)}","REP = {l: specht(l) for l in (R, M, Q5)}")
r("for l in (R, M) for p in (s, t","for l in REP for p in (s, t")
r("for l in (R, M) for p in PERMS)","for l in REP for p in PERMS)")
r('''    scalar = all((project(lams, apply(Ts, b)) == s*b % PR).all() for b in B)
    return dim_ok, scalar
''','''    img = [project(lams, apply(Ts, b)) for b in B]
    k = tuple(np.argwhere(B[0])[0]); lam = int(img[0][k])*pow(int(B[0][k]), -1, PR) % PR
    scalar = all((w == lam*b % PR).all() for w, b in zip(img, B))
    return dim_ok, scalar, scalar and lam == s
''')
r('"""basis of the sgn space (dimension m), random commuting T_j: is the compression scalar, and equal to prod tr/dim?"""',
  '"""sgn space of dimension m, random commuting T_j: (dimension right, compression scalar, scalar = prod tr/dim)"""')
r("ctrl = scalar_test([R, R, M, M], sgn_mult([R, R, M, M]))","CTRL = [R, R, Q5, M]                    # two factors that are not rectangles\nctrl = scalar_test(CTRL, sgn_mult(CTRL))")
r("(dimension 3, compression scalar) =","(dimension 3, compression scalar, value = product of tr/dim) =")
r('info("negative control, two [42] factors, dimension", sgn_mult([R, R, M, M])','info("negative control, [222]^2 x [51] x [42], dimension", sgn_mult(CTRL)')
r("all(a and b for a, b in res)","all(map(all, res))")
r("badc = end_to_end([R, R, M, M], 13)","badc = end_to_end(CTRL, 13)")
r("[222]^2 x [42]^2: multiplicity","[222]^2 x [51] x [42]: multiplicity")
r("badc[1] > 1e-5","badc[0] == 2 and badc[1] > 1e-5")
open(p,'w').write(x)
E
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; grep -n "CLAIM\|control\|sgn space\|random" check_output.txt
````

### TOOL CALL WebSearch  2026-12-25T17:29:32

````
query:
interacting fermions degenerate ground state all eigenstates same density "not differentiable" one-body potential cannot split degeneracy counterexample Garrigue conjecture Schrödinger operator

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T17:29:33

````
query:
github.io OR zenodo degenerate eigenspace constant density many-body Schrödinger operator external potential degeneracy never broken first order counterexample 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T17:29:34

````
query:
rectangular Young diagram irreducible restriction S_{n-1} one-particle reduced density matrix scalar on degenerate multiplet permutation symmetry one-body operator Schur lemma fermions

mode:
standard
````

### TOOL RESULT  2026-12-25T17:30:06

````
exit 0
5:    negative control, five [222] factors and no [42]: multiplicity 1 (simple level, not degenerate)
6:CLAIM 1: PASS  low clusters are [6]+[222] and [6]+[42], and sgn occurs only when all five factors are excited, 3 times  [0 s]
9:    sgn space of [222]^4 x [42]: (dimension 3, compression scalar, value = product of tr/dim) = [(True, True, True), (True, True, True)]
10:    negative control, [222]^2 x [51] x [42], dimension 2 : compression scalar = False (must be False)
11:CLAIM 2: PASS  one-particle operators act as scalars on the 3-dimensional sgn space  [3 s]
13:    negative control, both rings equal: return group order 6 (6, not 120)
14:CLAIM 3: PASS  the ring puzzle returns to the home sites exactly with the group K1 of order 120, 6 components  [7 s]
16:    negative control, points flattened into a plane: injective = False (must be False)
17:CLAIM 4: PASS  explicit integer points in R^3 carry the puzzle, leaks are isolated and away from sites  [8 s]
19:    negative control, wide annulus rho=3/10: False (must be False)
20:    random allowed triples 167054  violating the two-cluster rule: 0
21:CLAIM 5: PASS  near is an equivalence relation with at most two classes, 3-3 splits have the fewest near pairs  [11 s]
22:    random lattice models, [222]^4 x [42]: (multiplicity, largest deviation from a scalar) = [(3, '2.2e-15'), (3, '3.9e-15')]
23:    negative control, [222]^2 x [51] x [42]: multiplicity 2  deviation 2.5e-01 (must be large)
24:CLAIM 6: PASS  antisymmetric states built from random lattice factors share one density and have zero transition densities  [34 s]
25:ALL CLAIMS PASS
````

### TOOL RESULT  2026-12-25T17:30:11

````
Web search results for query: "interacting fermions degenerate ground state all eigenstates same density "not differentiable" one-body potential cannot split degeneracy counterexample Garrigue conjecture Schrödinger operator"

Links: [{"title":"A non-degeneracy theorem for interacting fermions in one dimension","url":"https://arxiv.org/pdf/2503.18440"},{"title":"BUILDING KOHN-SHAM POTENTIALS FOR GROUND AND EXCITED STATES LOUIS GARRIGUE","url":"https://arxiv.org/pdf/2101.01127v1"},{"title":"Geometry of Degeneracy in Potential and Density Space","url":"https://quantum-journal.org/papers/q-2023-02-09-918/pdf/"},{"title":"arXiv:1906.03191v3 [math-ph] 14 Dec 2020 HOHENBERG-KOHN THEOREMS FOR","url":"https://arxiv.org/pdf/1906.03191"},{"title":"Hohenberg–Kohn Theorems for Interactions, Spin and Temperature","url":"https://www.researchgate.net/publication/335726568_Hohenberg-Kohn_Theorems_for_Interactions_Spin_and_Temperature"},{"title":"Geometry of Degeneracy in Potential and Density Space Markus Penz","url":"https://arxiv.org/pdf/2206.12366"},{"title":"Optimal Upper Bound for the Correlation Energy of a Fermi Gas in the Mean-Field Regime","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7336250/"},{"title":"A quantitative Hohenberg-Kohn theorem and the unexpected regularity of density functional theory in one spatial dimension","url":"https://arxiv.org/pdf/2512.04726"},{"title":"Fermion parity gap and exponential ground state degeneracy of the one-dimensional Fermi gas with intrinsic attractive interaction","url":"https://arxiv.org/pdf/1904.03660"}]

The search did not turn up a source that states the specific counterexample you describe, so I can't confirm it from these results.

- **Garrigue's work on degeneracy:** A 2021 Garrigue paper distinguishes "essentially one-body" degeneracies, which come from a one-body level, from coincidental ones, and conjectures a related count (m_k = k) in general. When k = 0, there are only essentially one-body degeneracies. Another paper cites Garrigue [11, Cor. 1.7] for the conservation of degeneracy in potential manifold of at most dimension, which concerns keeping the degree of degeneracy fixed under potential variation.
- **Related prior work:** A 2023 Penz paper says Ullrich and Kohn studied sets in potential space that preserve a degeneracy, and notes that degeneracy is quite common in the density domain, it remains rare in potential space.
- **Non-degeneracy in 1D:** A 2025 arXiv paper shows that the ground-state of the system with Fermi statistics and local boundary conditions is non-degenerate in one dimension. This is a different setting from the degeneracy-splitting question you're asking about, but it bears on it.

I didn't find the "all eigenstates have the same density" counterexample. The Garrigue 2021 paper (arXiv 2101.01127) and the Penz paper (arXiv 2206.12366) are the most likely places to check the details of the conjecture and its status.


````

### TOOL RESULT  2026-12-25T17:30:11

````
Web search results for query: "github.io OR zenodo degenerate eigenspace constant density many-body Schrödinger operator external potential degeneracy never broken first order counterexample 2026"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2012.04054"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2012.04054"},{"title":"License: CC BY-NC-SA 4.0","url":"https://arxiv.org/html/2503.18440v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2503.18440v2"},{"title":"arxiv.org","url":"https://arxiv.org/html/2206.12366v3"},{"title":"Thermal Density Functional Theory in Context","url":"https://arxiv.org/pdf/1309.3043"},{"title":"jyx.jyu.fi","url":"https://jyx.jyu.fi/bitstreams/[id]/download"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2206.12366"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/62765355.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0204513"}]

The search didn't turn up the specific item you described. I found no github.io or Zenodo page, and no first-order counterexample involving a constant density. The results are related background on degeneracy in the potential-to-density map:

- **Penz and van Leeuwen (Quantum, 2023)** study how degenerate ground states affect the potential-density mapping. They find degeneracy is common in density space but rare in potential space, and they note that an earlier proof on this point has a gap. The paper says degeneracy is quite common in the density domain but remains rare in potential space.
- **Corso (arXiv 2503.18440)** proves that the ground state of interacting fermions in one dimension is non-degenerate, for a broad class of distributional external potentials. The paper shows that the ground state of many-body Schrödinger operators for electrons in one dimension is non-degenerate.
- **Penz, Kohn-Sham ill-posedness (arXiv 2012.04054)** argues that the potential-to-ground-state-energy map is singular at degenerate potentials when interactions are absent. That result is what implies the Kohn-Sham inverse problem is ill-posed when restricted to non-degenerate cases.
- **Garrigue-related and Ullrich–Kohn work (cond-mat/0204513)** discusses densities that can only be reproduced as weighted averages over degenerate ground states, which are called non-v-representable.

For the specific claim you asked about, such as a constant-density case where degeneracy is never broken at first order, you would need a more targeted search, perhaps for the author's preprint or a Zenodo record directly.


````

### TOOL RESULT  2026-12-25T17:30:12

````
Web search results for query: "rectangular Young diagram irreducible restriction S_{n-1} one-particle reduced density matrix scalar on degenerate multiplet permutation symmetry one-body operator Schur lemma fermions"

Links: [{"title":"Minimal output entropy for the channels that add or remove a box of a Young diagram, and a Pauli principle for every permutation symmetry","url":"https://arxiv.org/pdf/2609.33498"},{"title":"Giant Gravitons - with Strings Attached (I)","url":"https://arxiv.org/pdf/hep-th/0701066"},{"title":"Reduced density matrix and entanglement entropy of permutationally invariant quantum many-body systems","url":"https://arxiv.org/pdf/1112.6352"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/0802.0918"},{"title":"Lower bound on entanglement in subspaces defined by Young diagrams","url":"https://ar5iv.labs.arxiv.org/html/1805.00364"},{"title":"Spin adaptation of the cumulant expansions of reduced density matrices","url":"https://arxiv.org/html/2505.16989v1"},{"title":"Normal modes for N identical particles: A study of the evolution of collective behavior from few-body to many-body","url":"https://arxiv.org/pdf/1908.08100"},{"title":"N Identical Particles Under Quantum Confinement: A Many-Body Dimensional Perturbation Theory Approach II, The Lowest-Order Wave Function I","url":"https://arxiv.org/pdf/quant-ph/0603158"},{"title":"Universal purification dynamics in real non-unitary quantum processes","url":"https://arxiv.org/pdf/2603.10751"},{"title":"Exact Multi-Matrix Correlators","url":"https://arxiv.org/pdf/0801.2061"}]

The search turned up related work, but no source directly proves the specific claim in your query (that a rectangular diagram's one-body density is scalar on the multiplet).

- **Restriction to S_{N-1}:** One paper states that restricted to S_{N-1}, S_ν splits into one summand for each removable box, which follows from comparing Schur–Weyl duality for N-1 and N particles via Pieri's rule.
- **Fermionic case:** The same paper notes that for fermions, the diagram (1^N) has a single removable box, so the S_{N-1} restriction is irreducible. It also gives the corresponding eigenvalue bookkeeping, with h_(i,1) = N - i + 1.
- **Fermion bound:** Another paper states that eigenvalues of 1-particle reduced density matrices of N-fermion states are upper bounded by 1/N, and it points to Klyachko's work as the complete treatment of 1-body reduced density matrices for fermionic states with definite total spin.
- **General Young-diagram framework:** A 2026 preprint on minimal output entropy and a Pauli principle for every permutation symmetry appears to be the most directly relevant source. It treats reduced density matrices for general Young diagrams ν, including the S_{N-1} splitting and the attainable one-particle spectra. I only saw excerpts, so I could not confirm its theorems on rectangular diagrams or scalar multiplets.

For the rectangular/scalar question, the next step would be to check the 2026 preprint directly and Klyachko's original paper on fermionic 1-RDMs. The Schur-lemma argument would go through the irreducibility of the S_{N-1} restriction in the single-removable-box case, but I did not find a source that states that conclusion for rectangles.


````

### TOOL CALL Bash  2026-12-25T17:30:18

````
command:
cd /WORK; PP="python3 -I /TOOLS/read_paper.py"
$PP 2609.33498 | cut -c1-1600 | head -30; for w in rectang external scalar degenera "one-particle"; do echo "== $w"; $PP 2609.33498 --grep $w | cut -c1-500 | head -8; done
mkdir -p dl/cit; curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.semanticscholar.org/graph/v1/paper/arXiv:1010.2717/citations?fields=title,year,externalIds&limit=200" -o dl/cit/c.json; head -c 300 dl/cit/c.json; echo
python3 -I - dl/cit/c.json <<'E'
import json,sys
d=json.load(open(sys.argv[1])).get("data",[])
print(len(d))
for x in d: print(x["citingPaper"]["year"],x["citingPaper"]["title"][:120])
E
````

### TOOL CALL Bash  2026-12-25T17:30:19

````
command:
cd /WORK; grep -n -i "coincidental\|essentially one-body" /PAPERS/2101.01127.txt | cut -c1-900 | head -12; grep -n "Theorem 2.1" /PAPERS/2503.18440.txt | cut -c1-600 | head -4; python3 -I /TOOLS/list_issues.py PC-4745 | head; date -u
````

### TOOL RESULT  2026-12-25T17:30:20

````
cache file: /PAPERS/2609.33498.txt (990 lines)
# Minimal output entropy for the channels that add or remove a box of a Young diagram, and a Pauli principle for every permutation symmetry

arXiv:2609.33498 (fetched 2026-12-25)

## Abstract

Two irreducible representations of $U(d)$ whose Young diagrams differ by a single box are connected by four covariant quantum channels: the box can be removed or added, and one keeps either the new diagram or the box ($\mathbb{C}^d$ or its dual). We prove that for each of these channels the output of a coherent state majorizes every other output, so that coherent states minimize the output entropy, and we compute the optimal output explicitly in terms of hook lengths. For the two channels that keep the box we also determine all minimizers; these need not be coherent, even when they are pure. As an application we consider $N$ particles with a given permutation symmetry and find sharp bounds on the spectrum of the reduced density matrix of a single particle, as well as the exact set of spectra that mixed states can reach (for fermions these are the Pauli principle and Coleman's theorem).

Full text source: arxiv html

section headings:
   11: # Minimal output entropy for the channels
   23: ###### Abstract
   31: ## 1 Introduction
   99: ## 2 Main results
  101: ### 2.1 Notation
  119: ### 2.2 The four channels
  170: ### 2.3 Removing a box
  172: ###### Theorem 2.1 (Removing a box) .
  198: ### 2.4 Adding a box
  217: ###### Theorem 2.2 (Adding a box) .
  231: ###### Remark 2.3 (Other covariant channels) .
  237: ###### Remark 2.4 (Cartan channels) .
  241: ###### Remark 2.5 (Where these channels occur) .
  245: ###### Remark 2.6 (The two one-particle outputs) .
  249: ### 2.5 Minimal output entropy and the minimizers
  253: ###### Corollary 2.7 (Minimal output entropy) .
  265: ###### Theorem 2.8 (Minimizers) .
  273: ###### Corollary 2.9 (Coherent minimizers) .
== rectang
  200: Theorem 2.1 is equivalent to the following statement about adding a box, and it is that statement we shall actually prove. The two are linked as follows. Fix $R\geq\lambda^{+}_{1}$ and complement every diagram in a $d\times R$ rectangle,
  207: Figure 2: Duality for $\lambda^{+}=(6,6,5,5,2,1)$ and $d=R=6$. The complement of $\lambda^{+}$ in the rectangle (shaded), rotated by $180^{\circ}$, is $(\lambda^{+})^{c}=(5,4,1,1,0,0)$. Removing the box $(4,5)$ (marked $\bullet$) from $\lambda^{+}$ adds it to the complement, as the box $(3,2)$ of $\
== external
== scalar
  517: is an intertwiner, hence equal to $\theta T$ for some scalar $\theta$, and its $a$-th component is $\iota^{\dagger}(T^{\hat{\lambda}}_{a}\otimes\mathbf{1})\iota^{+}$.
  545: The vector $u:=v_{\alpha}\otimes T^{\beta}v_{\beta+e_{j}}$ in $V_{\alpha}\otimes V_{\beta+e_{j}}$ is a highest weight vector of weight $\lambda^{+}$. It therefore suffices to show $u\in V_{\lambda}\otimes\mathbb{C}^{d}$, because $V_{\lambda^{+}}$ occurs only once there, so $u$ generates it. By Lemma
  567: For a dominant integral weight $\mu$, let $\Theta_{\mu}:=\sum_{a,b}\pi_{\mu}(E_{ab})\otimes E_{ab}$ on $V_{\mu}\otimes\overline{\mathbb{C}^{d}}$, where $E_{ab}$ in the second factor is the matrix unit. Then $\Theta_{\mu}$ acts on the summand $V_{\mu-e_{r}}$ as the scalar $\mu_{r}+d-r$.
  669: For a unitary representation $V$, let $\overline{V}$ be the same space with the conjugate scalar multiplication, so that the identity map $V\to\overline{V}$ is antiunitary and equivariant, and the weights of $\overline{V}$ are those of $V$ negated. Then $\overline{V_{\mu}}\cong V_{\mu^{c}}\otimes{\d
  759: Covariance says that $T_{a}\pi_{\lambda^{+}}(U)=\pi_{\lambda}(U)\sum_{b}U_{ab}T_{b}$ for all $U\in U(d)$. For $U$ fixing $e_{1},\dots,e_{j}$ this gives $T_{a}\pi_{\lambda^{+}}(U)=\pi_{\lambda}(U)T_{a}$ for $a\leq j$, so $T_{b}^{\dagger}T_{a}$ commutes with $\pi_{\lambda^{+}}(G_{j})$ whenever $a,b\le
  770: The operator commutes with $G_{r}$, so it acts by a scalar on each 
[... 3061 more characters cut ...]
````

### TOOL RESULT  2026-12-25T17:30:22

````
529:where $\mathcal{I}_{\textup{tot}}$ is a set of $N$-tuples, and $(\wedge_{i\in I}\varphi_{i})_{I\in\mathcal{I}_{\textup{tot}}}$ is an orthonormal basis of $\mathcal{D}^{(k)}_{N}(v)$. We say that the $N$-body degeneracy has a coincidental degeneracy when several sums of energy levels “accidentally” superpose while at least one energy level is different, that is when there are $I,J\subset\mathcal{I}_{\textup{tot}}$ such that $\sum_{i\in I}E_{i}=\sum_{i\in J}E_{i}$ and there is $m\in\left\{1,\dots,N\right\}$ such that the $m^{\textup{th}}$ (order by energy) elements of $I$ and $J$, denoted by $I_{m}$ and $J_{m}$ verify $E_{I_{m}}\neq E_{J_{m}}$. We illustrate it on the left panel of Figure 1 . When there exists $j\in\mathcal{I}_{\textup{tot}}\backslash I$ such that $E_{j}=E_{i}$, there is a one-body level which is partially occupied, the $N$-body degeneracy comes from a one-body dege
531:Figure 1. Three kinds of $N$-body degeneracies: coincidental, essentially one-body, and both.
554:where $\delta_{A}=1$ if and only if the condition $A$ is satisfied. For instance when the only degeneracy is essentially one-body, and comes from a one-body level $\vect(\varphi_{\ell+i})_{1\leqslant i\leqslant D}$ with degeneracy $D$, filled with one particle, then $\mathcal{M}_{\varphi}=\begin{pmatrix}\varphi_{\ell+1}&\dots&\varphi_{\ell+D}\end{pmatrix}^{\textup{T}}\otimes\begin{pmatrix}\varphi_{\ell+1}&\dots&\varphi_{\ell+D}\end{pmatrix}$.
566:By the next lemma, we can say that coincidental degeneracies “do not correlate” the many-body eigenstates in our problem.
576:$ii)$ The matrix $\mathcal{M}_{\varphi}=\mathcal{M}_{1}\oplus\dots\oplus\mathcal{M}_{T}$ is block diagonal, where the blocks correspond to the different essentially one-body degeneracies.
578:$iii)$ In the case of only coincidental degeneracies, with $\Psi_{1},\dots,\Psi_{\dim\mathcal{D}^{(k)}_{N}(v)}$ being an orthonormal basis of $\Ker\big(H_{N}(v)-E^{(k)}(v)\big)$ composed of Slater determinants, then
582:We provide a proof in Section 6.5 . We recall that $\mu$ is defined in ( 18 ). The block-diagonalization shows that the degeneracies which complexify the problem are the essentially one-body degeneracies, not the coincidental ones. In $iii)$, the normalized direction $u^{*}$ maximizing ${{}^{+}}\delta_{v}G_{\rho}^{(k)}(u)$ over the unit ball of $L^{p}(\Omega)$ is $\left|\frac{\rho_{\Psi_{i}}-\rho}{\left|\!\left|\rho_{\Psi_{i}}-\rho\right|\!\right|_{L^{\frac{p}{p-1}}(\Omega)}}\right|^{\frac{1}{p-1}}\sgn(\rho_{\Psi_{i}}-\rho)$, for the corresponding $i$.
602:$iii)$ If $\Ker\big(H_{N}(v)-E^{(k)}(v)\big)$ has only coincidental degeneracies, then it has a $k^{\textup{th}}$ bound pure Slater state $\Psi=\wedge_{i\in I}\varphi_{i}$ such that $\rho_{\Psi}=\rho$.
606:In particular, when $k=0$, there are only essentially one-body degeneracies and $i)$ becomes
848:Based on the nature of the degeneracy (essentially one-body, coming from the spherical Laplace operator, …), and on its number, for $d=3$ and $k=0$, some densities do not have $k^{\textup{th}}$ pure states representing them and this indicates that ( 22 ) is not dense in the set of densities. However, Section 3.3.2 , suggests that given $\rho$, there exists $k$ such that $\rho$ is approximately a $k^{\textup{th}}$ bound pure state density.
1067:This result shows that the eigenspaces of $H_{N}(v)$ with $w=0$ can only have coincidental degeneracies, and we apply Proposition 4.2 $iii)$.
130:###### Theorem 2.1 (Non-degeneracy theorem with local BCs) .
141:The fact that $\Psi$ does not vanish on a set of positive Lebesgue measure is known as the strong unique continuation property or principle (UCP). While the UCP is known to hold for distributional solutions of the Schrödinger equation with a large class of multiplicative potentials, see, e.g. [ JK85 , Sog90 , Wol93 , KT01 , Hor07 , Gar18 ] , the author is not aware of similar results for many-body Schrödinger operators with distributional potentials. In fact, many of the difficultie
[... 902 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:31:14

````
command:
cd /WORK; cat > dev/tabs.py <<'E'
import itertools
src=open('out/verify.py').read().split("# ---------------------------------------------------------------- CLAIM 2")[0].replace('__file__','"x"')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src)
k1=Counter(map(ctype,K1));k2=Counter(map(ctype,K2))
for c in sorted(CLASSES): print("|",c,"|",CLASSES[c],"|",(-1)**sum(x-1 for x in c),"|",chi(R,c),"|",chi(M,c),"|",k1[c],"|",k2[c],"|")
def mob(a,b,c,d):
    r=[]
    for x in range(6):
        n,m=((a*x+b)%5,(c*x+d)%5) if x<5 else (a,c)
        r.append(5 if m==0 else n*pow(m,3,5)%5)
    return tuple(r)
for g,n in((s,'s'),(t,'t')): print(n,next(q for q in itertools.product(range(5),repeat=4) if (q[0]*q[3]-q[1]*q[2])%5 and mob(*q)==g))
E
python3 -I dev/tabs.py; cp dev/mkpts.py out/src/make_points.py; cat out/points_R3.json; cat >> notes.md <<'E'
17:32 UTC: verify.py passes 6/6 (34 s). New searches clear (2609.33498 checked: only branching/U(d) channels). Citations of 1010.2717 list read by title: nothing.
Next: write out/proof.md (hand tables from dev/tabs.py), README, summary.json, log, sources. Then attack once, rerun verify, issue search.
E
````

### TOOL RESULT  2026-12-25T17:31:14

````
| (1, 1, 1, 1, 1, 1) | 1 | 1 | 5 | 9 | 1 | 1 |
| (2, 1, 1, 1, 1) | 15 | -1 | -1 | 3 | 0 | 6 |
| (2, 2, 1, 1) | 45 | 1 | 1 | 1 | 15 | 9 |
| (2, 2, 2) | 15 | -1 | 3 | 3 | 10 | 6 |
| (3, 1, 1, 1) | 40 | 1 | -1 | 0 | 0 | 4 |
| (3, 2, 1) | 120 | -1 | -1 | 0 | 0 | 12 |
| (3, 3) | 40 | 1 | 2 | 0 | 20 | 4 |
| (4, 1, 1) | 90 | -1 | 1 | -1 | 30 | 0 |
| (4, 2) | 90 | 1 | -1 | 1 | 0 | 18 |
| (5, 1) | 144 | 1 | 0 | -1 | 24 | 0 |
| (6,) | 120 | -1 | 0 | 0 | 20 | 12 |
s (1, 4, 2, 0)
t (1, 4, 1, 2)
{"what": "integer points P_a in R^3, a=0..5 sites A, 6..11 sites B^s, 12..17 sites B^t", "points": [[-3, 1, 31], [55, -56, -43], [39, 54, -30], [-23, 45, -9], [-27, 40, -29], [-11, 17, 6], [-50, -57, 44], [31, 41, 5], [38, -21, -6], [35, -46, -24], [-45, -6, 58], [-44, -14, -12], [49, -36, 0], [-29, -58, 30], [-53, -27, 0], [-2, -46, 58], [30, 56, -49], [27, -25, 5]]}
````

### TOOL CALL Bash  2026-12-25T17:33:14

````
command:
cd /WORK; cat > out/proof.md <<'E'
# Degenerate fermionic levels that no one-body potential splits at first order

## 0. Statement

**Theorem.** Let d >= 15 and N = 6. There are an open cube Omega in R^d, a bounded real v on Omega and a bounded even w >= 0 on R^d, w not identically 0, such that
H_6(v) = sum_i (-Delta_{x_i} + v(x_i)) + sum_{i<j} w(x_i - x_j), with Dirichlet conditions on antisymmetric functions, has the following properties.

1. The ground energy has multiplicity exactly 3 and the first distinct excited energy has multiplicity exactly 3. So E^(0) = E^(1) = E^(2) < E^(3) = E^(4) = E^(5) < E^(6).
2. Let F be either of the two eigenspaces. There is one function rho >= 0 with N int conj(Psi) Phi dx_1...dx_5 = <Psi, Phi> rho(x_6) for all Psi, Phi in F.
   So all normalized states in F have the same density rho, and orthogonal states have zero transition density.
3. For every real u in (L^p + L^infinity)(Omega), the operator sum_i u(x_i) acts on F, after projection to F, as the scalar int u rho.
   For k = 0,...,5 the left and right derivatives of t -> E^(k)(v + t u) at t = 0 both exist and are equal to int u rho (with the rho of the level of k).

So the answer to the question is no, for the ground level and for the first distinct excited level, and for the first and the last index of each multiplet.
The spectrum is discrete because Omega is bounded, so both levels are isolated. Bounded functions lie in L^p + L^infinity for every p.
If strict positivity of w is wanted, replace w by w + 1. This adds the constant 15 to H and changes nothing else.

**Idea.** Split the coordinates of one particle into six blocks, x = (x^1,...,x^6), and take v and w to be sums over the blocks. Then H is a sum of six
commuting six-particle operators, each with its own permutation symmetry S_6. Fermi statistics fixes only the diagonal S_6. The blocks are designed
such that the low levels carry chosen irreducible representations of S_6. Four of them have the rectangular Young diagram [2,2,2], which stays irreducible on S_5.
By Schur's lemma an operator that sees one particle only cannot distinguish states inside such a representation.

**Conventions.** D and G below are open sets, 1_X is the indicator function of X, and S_6 acts on functions of six variables by
(R(pi) f)(y_1,...,y_6) = f(y_{pi(1)},...,y_{pi(6)}). Irreducible representations of S_6 are labelled by partitions of 6. All of them are real and absolutely irreducible.
sgn is the sign representation. For a finite-dimensional representation A, "sgn occurs m times in A" means that {a in A : pi a = sgn(pi) a for all pi} has dimension m.

## 1. Finite facts on S_6

Let s = (5,0,4,2,1,3) and t = (2,0,4,5,3,1) be permutations of {0,...,5}, given by the images of 0,1,2,3,4,5. Both are 6-cycles. With 5 read as the point at infinity they are
the maps x -> (x+4)/(2x) and x -> (x+4)/(x+2) of the projective line over F_5. Let K1 be the group generated by s and t.
Let K2 be the group of all permutations that map the partition {{0,1,2},{3,4,5}} to itself. It has order 72.

Table 1. Class sizes, sign, characters of [2,2,2] and [4,2], and the number of elements of each class in K1 and K2.

| class | size | sgn | chi[222] | chi[42] | in K1 | in K2 |
|---|---|---|---|---|---|---|
| 1^6 | 1 | 1 | 5 | 9 | 1 | 1 |
| 2 1^4 | 15 | -1 | -1 | 3 | 0 | 6 |
| 2^2 1^2 | 45 | 1 | 1 | 1 | 15 | 9 |
| 2^3 | 15 | -1 | 3 | 3 | 10 | 6 |
| 3 1^3 | 40 | 1 | -1 | 0 | 0 | 4 |
| 3 2 1 | 120 | -1 | -1 | 0 | 0 | 12 |
| 3^2 | 40 | 1 | 2 | 0 | 20 | 4 |
| 4 1^2 | 90 | -1 | 1 | -1 | 30 | 0 |
| 4 2 | 90 | 1 | -1 | 1 | 0 | 18 |
| 5 1 | 144 | 1 | 0 | -1 | 24 | 0 |
| 6 | 120 | -1 | 0 | 0 | 20 | 12 |

**Lemma 1.** (a) |K1| = 120, and Ind_{K1}^{S_6} 1 = [6] + [2,2,2]. (b) Ind_{K2}^{S_6} 1 = [6] + [4,2].
(c) sgn occurs 0 times in [2,2,2]^{(x)k} for k = 0,...,4. (d) sgn occurs 0 times in [2,2,2]^{(x)k} (x) [4,2] for k = 0,...,3, and exactly 3 times for k = 4.
(e) The restriction of [2,2,2] to S_5 is irreducible.

*Proof.* The order of K1, the last two columns and the characters are finite enumerations, done exactly by `verify.py` (claim 1).
(a) By Frobenius reciprocity the multiplicity of [2,2,2] in Ind_{K1} 1 is (5 + 15*1 + 10*3 + 20*2 + 30*1 + 24*0 + 20*0)/120 = 1. The trivial representation occurs once. The dimension is 720/120 = 6 = 1 + 5.
(b) The multiplicity of [4,2] is (9 + 6*3 + 9*1 + 6*3 + 4*0 + 12*0 + 4*0 + 18*1 + 12*0)/72 = 1, and the dimension is 720/72 = 10 = 1 + 9.
(c), (d) The multiplicity is (1/720) sum over classes of size * sgn * product of characters. For k = 4 in (d) this is (5625 - 45 + 45 - 3645 + 90 + 90)/720 = 2160/720 = 3.
For k = 3 it is (1125 + 45 + 45 - 1215 + 90 - 90)/720 = 0. The other values are computed in the same way by `verify.py` (claim 1).
(e) By the branching rule the restriction is the sum over all diagrams obtained by removing one corner box. A rectangle has one corner, so the restriction is [2,2,1]. QED

## 2. Low clusters of one block

Let C be an open cube in R^D and write y = (y_1,...,y_6) in C^6. Let a be a bounded real S_6-invariant function on C^6, let Q be a nonempty open S_6-invariant subset of C^6, and let q be a bounded
S_6-invariant function with q = 0 on Q and q >= 1 on C^6 minus Q. For U >= 0 put h_U = -Delta + a + U q on L^2(C^6) with Dirichlet conditions. Let
V(Q) = {psi in H^1_0(C^6) : psi = 0 a.e. outside Q}, and let h_infinity be the operator of the form int |grad psi|^2 + a |psi|^2 on V(Q) (in the closure of V(Q) in L^2).
V(Q) is closed in H^1_0(C^6) and infinite-dimensional, and H^1_0(C^6) embeds compactly in L^2. So all these operators have compact resolvent. All of them commute with S_6.
Let e be the lowest eigenvalue of h_infinity, let W be its eigenspace, and let e + 2g with g > 0 be the next distinct eigenvalue.

**Lemma 2.** For every eps in (0,g) there is U_0 such that for U >= U_0 the spectral subspace of h_U for (-infinity, e + g) is isomorphic to W as a representation of S_6,
and all eigenvalues of h_U below e + g lie in [e - eps, e].

*Proof.* Fix an irreducible representation Lambda and restrict everything to the Lambda-isotypic part of L^2(C^6), which reduces h_U and h_infinity. Let mu_j(U) and mu_j(infinity), j = 1, 2, ..., be the
min-max values there, with mu_j(infinity) = +infinity if the Lambda-part of V(Q) has dimension below j. Since q = 0 on Q, the forms agree on V(Q), so mu_j(U) <= mu_j(infinity). Also mu_j(U) is nondecreasing in U.
Claim: mu_j(U) -> mu_j(infinity). Suppose that mu_j(U) stays below a constant M for all U. Take orthonormal eigenfunctions psi_1^U,...,psi_j^U for mu_1(U),...,mu_j(U). The function a is bounded, so they are bounded in H^1_0,
and U int q |psi_i^U|^2 is bounded. Along a sequence U -> infinity they converge weakly in H^1_0 and strongly in L^2 to orthonormal psi_1,...,psi_j in the Lambda-part. Moreover int q |psi_i|^2 = 0, so psi_i is in V(Q).
For complex c_1,...,c_j with sum |c_i|^2 = 1 put psi = sum c_i psi_i. Weak lower semicontinuity of the Dirichlet integral and strong L^2 convergence give
int |grad psi|^2 + a |psi|^2 <= lim inf of the form of h_U at sum c_i psi_i^U <= lim mu_j(U). By min-max mu_j(infinity) <= lim mu_j(U). This proves the claim, also when mu_j(infinity) = +infinity.
Let n be the dimension of the Lambda-part of W. Then mu_j(infinity) = e for j <= n and mu_{n+1}(infinity) >= e + 2g. So for large U the values mu_1(U),...,mu_n(U) lie in [e - eps, e] and mu_{n+1}(U) >= e + g.
The number n determines how often Lambda occurs, for h_U and for W alike. There are finitely many Lambda. QED

**Lemma 3 (positivity).** Let M be a nonempty open subset of C^6 and let V(M) be defined like V(Q). Let e_M be the lowest eigenvalue of the form int |grad psi|^2 + a|psi|^2 on V(M). Assume that there is a connected component
M' of M such that a >= b on M minus M' with a number b > e_M (this condition is void if M is connected). Then e_M is a simple eigenvalue, and it has an eigenfunction that is >= 0 on M and > 0 a.e. on M'.

*Proof.* The form is real, so it is enough to look at real eigenfunctions. Let psi be one. Then psi^+ and psi^- are in V(M), and the form of psi is the sum of the forms of psi^+ and psi^-. So each of psi^+, psi^- is zero or
again an eigenfunction for e_M. Let f >= 0 be a nonzero eigenfunction for e_M. Test functions from C_c^infinity(M') lie in V(M), so -Delta f + (a - e_M) f = 0 weakly in M'. Since a is bounded and M' is connected, the strong
maximum principle gives f > 0 a.e. in M' or f = 0 a.e. in M'. In the second case f vanishes a.e. off M minus M', where a >= b, so the form at f is at least b |f|^2 > e_M |f|^2, a contradiction.
(If M is connected, the second case contradicts f not 0.) So f > 0 a.e. in M'. Consequently psi^+ and psi^- cannot both be nonzero. Every real eigenfunction for e_M therefore has one sign, and it is nonzero a.e. in M'.
Two orthogonal real eigenfunctions, both chosen >= 0, would have a strictly positive inner product. So the eigenvalue is simple. QED

**Lemma 4 (clusters).** Let Q be the disjoint union of S_6-invariant families of open sets M_1,...,M_r and M_R (M_R may be empty) with pairwise positive distances, such that
S_6 permutes M_1,...,M_r transitively, and M_R is S_6-invariant. Let K be the stabilizer of M_1. Assume that Lemma 3 applies to M_1 and that the form on V(M_R) has lowest eigenvalue above e_{M_1}. Then W is isomorphic to Ind_K^{S_6} 1.

*Proof.* The distances are positive, so there are bounded smooth functions with bounded gradient that are 1 on one of the sets and 0 on the others. Multiplication by them maps V(Q) to itself. So V(Q) is the direct sum of the spaces V(M_a) and V(M_R), and the form
is the sum of the forms. By symmetry e_{M_a} = e_{M_1} for all a. So W has the basis f_1,...,f_r, where f_a >= 0 is the normalized eigenfunction on M_a from Lemma 3. For pi in S_6 the function R(pi) f_a is a normalized nonnegative lowest
eigenfunction on another set M_b, so it equals f_b. So W is the permutation representation on {M_1,...,M_r}, which is Ind_K 1. QED

## 3. Block of type I: low cluster [6] + [2,2,2] in R^3

**Sites.** There are 18 sites: A_0,...,A_5, and B^s_k, B^t_k for k = 0,...,5. For g in {s,t} and each k there are the edges {A_k, B^g_k} and {B^g_k, A_{g(k)}}. These are 24 distinct edges. For fixed g they form one closed ring with 12 sites, in which the
A sites appear in the cyclic order 0, g(0), g^2(0), .... Two sites are *compatible* if they are different and are not one site B^s and one site B^t.

**Skeleton.** Let e_a be the unit vectors of R^18, one for each site. Let S be the union of the 24 closed segments [e_a, e_b] over all edges {a,b}. Let P be the set of all pairs (x, e_c) and (e_c, x) in S x S, where either x = e_a with a
compatible with c, or x lies in a closed edge both of whose ends are compatible with c. P is compact and symmetric, and x is not equal to e_c for (x, e_c) in P. If (x, e_c) is in P then the coefficient x_c of x is 0. Let Z = {x - y : (x,y) in P}. Then Z = -Z.

**Lemma 5 (embedding).** There is a linear map L : R^18 -> R^3 with the following properties.
(i) L is injective on S.
(ii) If x, y are in S, at least one of them is a site, and L(x - y) is in L(Z), then (x,y) is in P.
(iii) The set P' = {(x,y) in S x S : L(x-y) in L(Z)} is the disjoint union of the compact sets P and P' minus P. In every pair of P' minus P both points are interior points of edges.

*Proof.* For an edge E = {a,b} write d_E = e_b - e_a. Consider the following finite list of subspaces of R^18, each of dimension at most 3.
(W1) span(d_E, d_F, e_a - e_f) for edges E, F with ends a in E, f in F.
(W2) span(d_E, d_F, e_a + e_c - e_b - e_f) and span(d_E, d_F, e_a + e_f - e_b - e_c) for edges E, F with ends a in E, f in F and all sites b, c.
(W3) span(d_E, d_F, d_{E'}) for edges E, F, E'.
For a given subspace of dimension at most 3, the linear maps to R^3 that are not injective on it are the common zeros of a family of polynomials (minors) that are not all zero. So they form a proper algebraic subset. A finite union of proper algebraic subsets is not the whole space.
Hence there is an L that is injective on every subspace in the list. (`points_R3.json` gives an L with integer entries, and `verify.py` checks all 387648 subspaces exactly, claim 4.)

(i) If x, y are in S then x - y lies in a subspace (W1). So L(x-y) = 0 implies x = y.

(ii) Z and P are symmetric, so assume that y = e_b is a site. Let L(x - e_b) = L(z) with z = x' - e_c or z = e_c - x' and (x', e_c) in P. Then x - e_b - z lies in a subspace (W2), so x - e_b = z in R^18.
In the first case x + e_c = e_b + x'. Compare the coefficients at c. The left side is at least 1 and x'_c = 0, so b = c, and then x = x'. So (x,y) = (x', e_c) is in P.
In the second case x + x' = e_b + e_c. Since x'_c = 0 we get x_c >= 1, so x = e_c and x' = e_b. So (x,y) = (e_c, x') is in P.

(iii) P is contained in P', and P' is compact. By (ii) both points of a pair in P' minus P are not sites. It remains to show that P' minus P is closed. Suppose that (x_n, y_n) in P' minus P converges to (x,y). Then (x,y) is in P', and we must exclude that it is in P.
Suppose it is in P. One of x, y is a site, and by symmetry assume that it is y. Pass to a subsequence such that x_n is in the interior of a fixed edge E, y_n is in the interior of a fixed edge F, and L(x_n - y_n) = L(z_n), where z_n = x'_n - e_c for all n
or z_n = e_c - x'_n for all n, with a fixed site c, (x'_n, e_c) in P, all x'_n in one fixed closed edge E' and x'_n -> x'. If x'_n is a site then, for a further subsequence, it is constant. P is closed, so (x', e_c) is in P, and x'_c = 0. All (x'_n)_c = 0 as well.
By the proof of (ii), x - y = z holds in R^18 with z = lim z_n. So L(x_n - x - (y_n - y) - (z_n - z)) = 0. The three differences are multiples of d_E, d_F, d_{E'}. By (W3)
x_n - x - (y_n - y) - (z_n - z) = 0 in R^18, that is, x_n - y_n = z_n.
First case, z_n = x'_n - e_c. By (ii) y = e_c. Then x_n + e_c = x'_n + y_n. The coefficient at c is at least 1 on the left and (y_n)_c < 1 on the right, because y_n is an interior point of an edge. This is a contradiction.
Second case, z_n = e_c - x'_n. Then x_n + x'_n = e_c + y_n. The coefficient at c is (x_n)_c on the left and at least 1 on the right. So x_n = e_c is a site, a contradiction. QED

**Configurations.** Let Sigma be the set of all y in S^6 with (y_i, y_k) in P for all i not equal to k, and Sigma' the set of all y in S^6 with (y_i,y_k) in P' for all i not equal to k. Two interior points of edges never form a pair in P. So a point of Sigma is a *site configuration* (six pairwise compatible sites)
or a point where one particle is inside an edge {a,b} and the other five sit on sites that are pairwise compatible and compatible with a and b. In the second case the two configurations with the moving particle at a or at b are also in Sigma.
So Sigma is a finite graph. Its vertices are the site configurations and its edges are moves of one particle along an edge.
By Lemma 5 (iii), Sigma and Sigma' minus Sigma are both compact (the second is a finite union of sets where one given pair lies in P' minus P).

A *home configuration* is a bijection phi from {1,...,6} to {A_0,...,A_5}, with particle i at phi(i). It is in Sigma. Permutations g of the indices 0,...,5 act on home configurations by A_k -> A_{g(k)} (after phi).

**Lemma 6.** Two home configurations phi and phi' lie in the same connected component of Sigma if and only if phi' = g phi for some g in K1.

*Proof.* "If". It is enough to take g in {s,t}. From phi move the particles one after another from A_k to B^g_k, for k = 0,...,5, and then one after another from B^g_k to A_{g(k)}. In every move the other five particles sit on sites A_j or B^g_j that differ from both ends of the edge,
so they are compatible with both ends. The moves are allowed, and they end in g phi.
"Only if". Consider a path of moves from phi to phi'. Configurations without a particle on a B site are home configurations, because then six particles are on six different A sites. Cut the path at all of its home configurations. Consider one piece. Between its ends
there is always a particle on a B site. Its first move goes to some B^g_k. A move that ends on or starts from a site B^{g'}_j with g' different from g needs that no other particle is on a B^g site. While some particle is on a B^g site, a particle on an A site can therefore not move to a B^{g'} site.
So during the piece only sites A and B^g are used, that is, six particles move on the ring of g with 12 sites. Each move goes to a neighbouring site of the ring, and that site is empty. So the cyclic order of the six particles on the ring is preserved. At the end of the piece the particles
are again on the six A sites of the ring, in the same cyclic order. So the piece maps the home configuration phi_1 at its start to g^m phi_1 for some integer m. Multiplying over all pieces gives phi' = g phi with g in K1. QED

(`verify.py`, claim 3, confirms this by a full enumeration of the 221640 labelled site configurations in one component.)

By Lemma 6 there are 720/120 = 6 components Sigma_1,...,Sigma_6 of Sigma that contain home configurations. S_6 acts on configurations by permuting the particle labels. It permutes Sigma_1,...,Sigma_6 transitively.
Let Sigma_1 contain phi_0 with phi_0(i) = A_{i-1}. A relabelling maps phi_0 to phi_0 pi' with pi' = pi or its inverse, and by Lemma 6 this lies in Sigma_1 exactly if pi' is in K1. So the stabilizer of Sigma_1 is K1.
Let Rest be the union of the other components of Sigma and of Sigma' minus Sigma. It is compact and disjoint from Sigma_1,...,Sigma_6.

**Potentials.** Write P_a = L e_a, and let L act on S^6 componentwise. For rho > 0 let D = {x in R^3 : dist(x, L(S)) < rho} and G = {z in R^3 : dist(z, L(Z)) < 2 rho}. Both are open and G = -G. Let B_a be the open ball of radius rho around P_a, and let C be an open cube that contains the closure of D.
Let Q = {y in D^6 : y_i - y_k in G for all i not equal to k}.

**Lemma 7.** If rho > 0 is small enough, then Q is the disjoint union of open sets M_1,...,M_6, M_R with pairwise positive distances, such that
(a) S_6 permutes M_1,...,M_6 transitively, the stabilizer of M_1 is K1, and M_R is S_6-invariant,
(b) if y is in Q and every y_i lies in one of the balls B_{A_0},...,B_{A_5}, then there is a home configuration phi with y_i in B_{phi(i)} for all i. The product W_phi of these six balls is contained in Q, and it lies in the set M_a for which phi is in Sigma_a,
(c) all sets W_phi with phi in Sigma_a lie in one connected component M'_a of M_a.

*Proof.* The sets L(Sigma_1),...,L(Sigma_6), L(Rest) are compact and pairwise disjoint, because L is injective on S. Let 3 eta be the smallest distance between two of them. Claim: for small rho, Q lies in the open eta-neighbourhood of their union L(Sigma'). Otherwise there are rho_n -> 0 and
y^n in the corresponding sets Q at distance at least eta from L(Sigma'). A subsequence converges to some y in L(S)^6 with y_i - y_k in L(Z). By the definition of P' this y is in L(Sigma'), a contradiction. Let M_a and M_R be the intersections of Q with the eta-neighbourhoods of
L(Sigma_a) and L(Rest). Their distances are at least eta. The construction commutes with S_6, so (a) holds.
(b) L(Z) is compact and does not contain 0 by (i), since x is not equal to e_c for (x,e_c) in P. Take rho so small that dist(0, L(Z)) > 4 rho and that the balls B_a are pairwise disjoint. If y_i and y_k were in the same ball, then |y_i - y_k| < 2 rho and y_i - y_k in G,
so dist(0, L(Z)) < 4 rho, a contradiction. So the six balls are different, which defines phi. For y in W_phi we have |(y_i - y_k) - (P_{phi(i)} - P_{phi(k)})| < 2 rho, and two different A sites are compatible, so y_i - y_k is in G. Hence W_phi is contained in Q.
W_phi is connected and contains the point L(phi), so it lies in the set M_a that contains L(phi).
(c) L(Sigma_a) is connected and contained in Q, so also in M_a. It meets every W_phi with phi in Sigma_a, and these sets are connected. QED

Fix such a rho. Let lambda be the lowest Dirichlet eigenvalue of -Delta on a ball of radius rho in R^3, and fix a number V > 6 lambda. For U >= 0 define
v_I = -V on the union of the balls B_{A_k}, v_I = U on C minus D, v_I = 0 elsewhere on C, and w_I = U on R^3 minus G, w_I = 0 on G.
Both are bounded, and w_I is even and >= 0.

**Proposition 8.** The operator h^I = sum_i (-Delta_{y_i} + v_I(y_i)) + sum_{i<k} w_I(y_i - y_k) on L^2(C^6) has the form h_U of Section 2, and there W is isomorphic to [6] + [2,2,2].

*Proof.* Take a(y) = -V times the number of i with y_i in the union of the balls B_{A_k}, and q(y) = the number of i with y_i not in D plus the number of pairs i<k with y_i - y_k not in G. Then q = 0 exactly on Q. The product of the six lowest Dirichlet eigenfunctions of the balls of W_phi is in V(M_a) for
phi in Sigma_a, and its energy is 6 lambda - 6V. So e_{M_a} <= 6 lambda - 6 V < -5V. By Lemma 7 (b), (c), every point of M_R and every point of M_a minus M'_a has at least one particle outside the balls B_{A_k}. So a >= -5V there. Thus Lemma 3 applies to M_a with M'_a and b = -5V, and the lowest
eigenvalue on V(M_R) is at least -5V > e_{M_a}. Lemma 4 gives W = Ind_{K1} 1, and Lemma 1 (a) gives the claim. QED

## 4. Block of type II: low cluster [6] + [4,2] in R^2

Let D = {y in R^2 : 0.99 < |y| < 1.01} and let C be an open square that contains the closure of D. Call z in R^2 *near* if |z| < 1/2 and *far* if |z| > 1.97. Let kappa > 0, and for U >= kappa let
v_II = 0 on D and U on C minus D, w_II(z) = kappa if z is near, 0 if z is far, and U otherwise. Let Q be the set of y in D^6 such that every y_i - y_k, i not equal to k, is near or far.

**Lemma 9.** For y in Q the relation "y_i - y_k is near or i = k" is an equivalence relation with at most two classes. For a partition {T, T'} of {1,...,6} into two sets (one may be empty) let Q_T be the set of y in Q with classes T and T'. The 32 sets Q_T are open, nonempty and connected, and
their pairwise distances are positive.

*Proof.* If y_i - y_k and y_k - y_l are near, then |y_i - y_l| < 1, so y_i - y_l is not far, so it is near. If y_i - y_k is far, then |y_i + y_k|^2 = 2|y_i|^2 + 2|y_k|^2 - |y_i - y_k|^2 < 4 * 1.0201 - 3.8809 = 0.1995, so |y_i + y_k| < 0.447. If also y_k - y_l is far, then
|y_i - y_l| <= |y_i + y_k| + |y_k + y_l| < 0.9, so y_i - y_l is near. This shows that "near" is an equivalence relation with at most two classes. For two different partitions there is a pair i, k that is near in one set and far in the other, so |y_i - y_k| differs by more than 1.4. So the distances are positive.
Q_T is open, and it contains the point with y_i = (1,0) for i in T and y_i = (-1,0) for i in T'. (If T is empty, exchange T and T'.) Connectedness: let y be in Q_T, fix m in T, and let theta be the angle of y_m. Write y_i = r_i exp(i(theta + alpha_i)) for i in T and y_i = -r_i exp(i(theta + alpha_i)) for i in T' in complex notation, with
alpha_i in (-pi, pi]. For i in T we have |y_i - y_m| < 1/2, and for i in T' we have |y_i + y_m| < 0.447. Two vectors of length above 0.99 with an angle of at least pi/2 between them have distance above 1.4. So |alpha_i| < pi/2 for all i. For i, k in the same class
|y_i - y_k|^2 = (r_i - r_k)^2 + 4 r_i r_k sin^2((alpha_i - alpha_k)/2), and for i, k in different classes |y_i - y_k|^2 = (r_i + r_k)^2 - 4 r_i r_k sin^2((alpha_i - alpha_k)/2). Here |alpha_i - alpha_k| < pi. Replace all alpha_i by tau alpha_i and let tau decrease from 1 to 0. Then the first quantity does not increase
and the second does not decrease, so the path stays in Q_T. At tau = 0 the distances are |r_i - r_k| < 0.02 and r_i + r_k > 1.98, so the radii can be moved linearly to 1 inside Q_T. Finally rotate all points by the common angle -theta. The path ends in the point named above. QED

**Proposition 10.** If kappa is large enough, then h^II = sum_i (-Delta_{y_i} + v_II(y_i)) + sum_{i<k} w_II(y_i - y_k) on L^2(C^6) has the form h_U of Section 2 (for U >= kappa, up to the names of the constants), and there W is isomorphic to [6] + [4,2].

*Proof.* Take a(y) = kappa times the number of near pairs i<k, and let q(y) be the number of i with y_i not in D plus the number of pairs i<k with y_i - y_k neither near nor far. Then the potential is a + U q, and q = 0 exactly on Q. On Q_T with |T| = n the function a is the constant kappa (n(n-1)/2 + (6-n)(5-n)/2), which is
6 kappa for n = 3 and at least 7 kappa for all other n (the values for n = 0, 1, 2 are 15, 10, 7). S_6 permutes the ten sets Q_T with |T| = 3 transitively. So the lowest Dirichlet eigenvalue tau_3 of -Delta on V(Q_T) is the same for them, and it does not depend on kappa. Choose kappa > tau_3. Then the lowest eigenvalue on these ten sets is
6 kappa + tau_3 < 7 kappa, and on all other sets it is at least 7 kappa. Lemma 3 applies because Q_T is connected. The stabilizer of the partition {{1,2,3},{4,5,6}} is K2 (with labels shifted by 1). Lemma 4, with M_R the union of the other 22 sets, gives W = Ind_{K2} 1, and Lemma 1 (b) gives the claim. QED

## 5. Block of type III: low cluster [6] + [6] in R^n, n >= 1

Write z_1 for the first coordinate of z in R^n. Let I_+ and I_- be the open cubes of side 1/2 with centres (1,0,...,0) and (-1,0,...,0), let C be an open cube that contains their closures, v_III = 0 on I_+ and I_-, v_III = U elsewhere on C, w_III(z) = 0 if |z_1| < 1 and w_III(z) = U otherwise.

**Proposition 11.** h^III = sum_i (-Delta_{y_i} + v_III(y_i)) + sum_{i<k} w_III(y_i - y_k) on L^2(C^6) has the form h_U of Section 2, and there W is isomorphic to [6] + [6]. For every finite U >= 0 the lowest eigenvalue of h^III is simple.

*Proof.* Take a = 0 and let q count the particles outside I_+ and I_- and the pairs with |z_1| >= 1. Two points in the same cube have |z_1| < 1/2, and two points in different cubes have |z_1| > 3/2. So q = 0 exactly on Q = (I_+)^6 union (I_-)^6. The two parts are connected and have a positive distance. Each is mapped to itself by S_6, and the reflection
of the first coordinate of all particles exchanges them. So both have the same lowest eigenvalue. By Lemma 3 it is simple on each part with a nonnegative eigenfunction, and this function is fixed by S_6. So W is two copies of the trivial representation. For finite U the potential is bounded and C^6 is connected, so Lemma 3 with M = C^6 shows that the lowest eigenvalue is simple. QED

## 6. The full operator

Let d >= 15 and n = d - 14 >= 1. Write x in R^d as x = (x^1, x^2, x^3, x^4, x^5, x^6) with x^1,...,x^4 in R^3, x^5 in R^2 and x^6 in R^n. The cubes C in Sections 3 to 5 only have to contain given bounded sets. So choose them all centred at 0 with the same side, C_1,...,C_6. Then Omega = C_1 x ... x C_6 is an open cube in R^d.
Use type I in blocks 1 to 4, type II in block 5 and type III in block 6, all with the same U, and put

v(x) = sum_{j=1}^4 v_I(x^j) + v_II(x^5) + v_III(x^6),   w(z) = sum_{j=1}^4 w_I(z^j) + w_II(z^5) + w_III(z^6).

These are bounded, w is even and >= 0, and w is not 0. On L^2(Omega^6) = (x)_{j=1}^6 L^2(C_j^6) (six particles in every factor) we have H = sum_j h_j, where h_j is the block operator acting in factor j. A permutation pi of the particles acts as (x)_j R_j(pi). The antisymmetric functions are the sgn-part under this diagonal action.

Let e_j and g_j be the numbers e and g of Section 2 for block j, and let g = min g_j. Apply Lemma 2 with eps = g/12, and fix U such that its conclusion holds for all six blocks. Let Y_j be the spectral subspace of h_j for (-infinity, e_j + g_j). Its eigenvalues lie in [e_j - g/12, e_j]. All other eigenvalues of h_j are at least e_j + g. As representations of S_6,

Y_1, ..., Y_4 = [6] + [2,2,2],   Y_5 = [6] + [4,2],   Y_6 = [6] + [6].

h_j commutes with S_6, so on each copy in Y_1,...,Y_5 it is a scalar. Let F_j be the copy of [2,2,2] in Y_j for j <= 4, with eigenvalue b_j, and F_5 the copy of [4,2] in Y_5, with eigenvalue b_5. By Proposition 11 h_6 has two different eigenvalues b_6 < b_6' in Y_6, with one-dimensional eigenspaces F_6 and F_6', both trivial for S_6.

**Proposition 12.** The two lowest distinct eigenvalues of H on antisymmetric functions are E = b_1 + ... + b_5 + b_6 and E' = b_1 + ... + b_5 + b_6'. Both have multiplicity 3. The eigenspaces are the sgn-parts of F_1 (x) ... (x) F_5 (x) F_6 and of F_1 (x) ... (x) F_5 (x) F_6'.

*Proof.* The products of eigenfunctions of the h_j form an orthonormal basis of eigenfunctions of H. If at least one factor is not in Y_j, the eigenvalue is at least sum e_j + g - 5g/12 > sum e_j. If all factors are in Y_j, the eigenvalue is at most sum e_j. So the part of the spectrum of H up to sum e_j comes exactly from Y = Y_1 (x) ... (x) Y_6, and H and S_6 leave Y invariant.
Y is the direct sum of tensor products that take from every Y_j one irreducible copy. The factors [6] do not change the representation. So each product is isomorphic to [2,2,2]^{(x)k} or to [2,2,2]^{(x)k} (x) [4,2] with 0 <= k <= 4. By Lemma 1 (c), (d) sgn occurs only for k = 4 together with [4,2], and then 3 times. There are two such products, one with F_6 and one with F_6'.
On them H is the constant E or E'. QED

The order of the two irreducible copies inside Y_1,...,Y_5 plays no role in this proof.

## 7. One-body potentials act as scalars

Let F be one of the two eigenspaces of Proposition 12, let F_1,...,F_6 be the factors (with F_6' in place of F_6 for the second level), and write P_j for the orthogonal projection onto F_j.

**Lemma 13.** Let f_j be a bounded function on C_j for each j and let u(x) = prod_j f_j(x^j). There is a number s(u) with <Psi, u(x_6) Phi> = s(u) <Psi, Phi> for all Psi, Phi in F.

*Proof.* Let T_j = P_j f_j(y_6) P_j on F_j. Since F is contained in the product of the F_j, <Psi, u(x_6) Phi> = <Psi, (T_1 (x) ... (x) T_6) Phi>. The function f_j(y_6) of the last particle commutes with the subgroup S_5 that fixes the label 6, and so does P_j. For j <= 4 the space F_j is [2,2,2], which is irreducible on S_5
by Lemma 1 (e). By Schur's lemma T_j is a scalar t_j. T_6 is a scalar t_6 because F_6 has dimension 1. So the matrix element is t_1 t_2 t_3 t_4 t_6 <Psi, T Phi>, where T acts as T_5 in factor 5 and as the identity in the other factors.
Let R(pi) = (x)_j R_j(pi) be the diagonal action. R(pi) Psi = sgn(pi) Psi and R(pi) Phi = sgn(pi) Phi, and R(pi) is unitary. So <Psi, T Phi> = <R(pi) Psi, T R(pi) Phi> = <Psi, R(pi)^{-1} T R(pi) Phi>. The operator R(pi)^{-1} T R(pi) acts as R_5(pi)^{-1} T_5 R_5(pi) in factor 5 and as the identity in the other factors.
Take the average over all pi in S_6. The average of R_5(pi)^{-1} T_5 R_5(pi) commutes with S_6 on the irreducible space F_5, so by Schur's lemma it is the scalar tr(T_5)/9. So the claim holds with s(u) = t_1 t_2 t_3 t_4 t_6 tr(T_5)/9. QED

(`verify.py` checks this lemma exactly on integral representation matrices, claim 2, and independently on random lattice models, claim 6. If a second block that is not rectangular is used, the statement fails, as the negative controls show.)

**Proof of the theorem.** Part 1 is Proposition 12. For part 2 let Psi, Phi be in F and put r(x) = 6 int conj(Psi)(x_1,...,x_5,x) Phi(x_1,...,x_5,x) dx_1...dx_5, a function in L^1(Omega). Let Psi_0 in F be a fixed unit vector and let rho be this function for Psi = Phi = Psi_0. By Lemma 13,
int (r - <Psi,Phi> rho) u dx = 0 for all u that are products of indicator functions of boxes B_j in C_j, that is, for indicator functions of a system of boxes in Omega that generates the Borel sets and is closed under intersections. So r = <Psi,Phi> rho a.e. This is part 2. The normalization is int rho = 6.
For part 3 let first u be in L^p + L^infinity. The eigenfunctions of H are bounded, since v and w are bounded and Omega^6 is bounded (the heat semigroup of H maps L^2 to L^infinity). So rho is bounded and u rho is integrable. By antisymmetry <Psi, sum_i u(x_i) Phi> = 6 <Psi, u(x_6) Phi> = <Psi,Phi> int u rho. So the projection of sum_i u(x_i) to F is the scalar int u rho.
The operator sum_i u(x_i) is infinitesimally form bounded with respect to -Delta. By analytic perturbation theory for forms (type (B) families), the three eigenvalues of H(v + t u) that start at t = 0 from the level of F are real analytic functions of t near 0 after a suitable labelling, and their derivatives at t = 0 are the eigenvalues of the projected
operator. All three derivatives are int u rho. The level is isolated, so for small |t| the ordered energies E^(k)(v + t u) with k in the multiplet are a reordering of these three functions. Hence E^(k)(v + t u) = E^(k)(v) + t int u rho + O(t^2) for each of the three indices k. So the left and right derivatives exist and agree. The same conclusion follows from Theorem 1.6 and
Corollary 1.7 of Garrigue (arXiv:2012.04054), where property 2 above is listed as equivalent to differentiability. QED

## 8. Relation to earlier work and what stays open

- Garrigue (arXiv:2012.04054, Corollary 1.7) characterizes first-order breaking by the density, proves non-differentiability at the ground and first distinct excited level for w = 0, and conjectures it for interacting particles: "We conjecture that at those degenerate potentials, E^(k)_N is not differentiable in the interacting case either,
  that is, there is a direction in which the left and right derivatives are different." The theorem shows that this conjecture is false in the stated generality (all d, all even w >= 0 in the class), at both levels.
- Penz and van Leeuwen (arXiv:2206.12366, Section II) say about the case of one density for a whole degenerate ground space that it "is possible in principle" but "seems unlikely in the absence of internal degrees of freedom". The theorem gives a spinless example with a three-fold ground level, so with their maximal nullity 5.
- Ocko, Chen, Zeng, Yoshida, Ji, Ruskai and Chuang (arXiv:1010.2717) is the closest earlier result on the phenomenon. They build finite-dimensional fermionic Hamiltonians with degenerate ground states that no 2-body operator can distinguish. Their terms are general mode operators. They ask whether Hamiltonians with a Laplacian and local potential terms can do the same for
  2-body operators. The theorem treats a Laplacian with local potentials v(x) and w(x - y), but it gives blindness for one-body potentials only. It does not answer their 2-body question.
- The branching rule, Schur's lemma, monotone convergence of forms and Perron-Frobenius arguments are standard. New are the use of separate permutation symmetries in blocks of coordinates to make one-body potentials blind, the potentials that realize the needed representations, and the answer to the conjecture.
- Open: physical cases such as d = 3 with Coulomb or radial w, all dimensions 2 <= d <= 14, particle numbers other than 6, and the question whether first-order splitting holds for generic w. In d = 1 the ground level is never degenerate (Corso, arXiv:2503.18440, Theorem 2.1), so there only the excited level is in question.
  The interaction here is bounded but not radial, and the dimension is high. The question as stated allows both. The splitting at higher order is not studied.
E
grep -n ";" out/proof.md | head; sed -n 125,140p /PAPERS/2503.18440.txt | cut -c1-1200
````

### TOOL RESULT  2026-12-25T17:33:14

````
$\displaystyle\mathrm{H}^{1}(I_{N};\Gamma)=\{\Psi\in\mathrm{H}^{1}(I_{N}):(\gamma\Psi)\rvert_{\Gamma}=0\}.$

Then the following holds.

###### Theorem 2.1 (Non-degeneracy theorem with local BCs) .

Let $v\in\mathcal{V}$, $w\in\mathcal{W}$, $N\in\mathbb{N}$ and $\Gamma\subset\partial\Omega$.
Then the operator $H_{N}(v,w;\Gamma)$ defined as the self-adjoint realization of ( 2.1 ) with form domain

$\displaystyle\mathcal{Q}_{N}(\Gamma)\coloneqq\mathrm{H}^{1}(I_{N};\Gamma)\cap\mathcal{H}_{N}$

has a unique ground-state $\Psi$ and $\Psi\neq 0$ almost everywhere.

###### Remark 2.2 (Unique continuation) .
````

### TOOL CALL Bash  2026-12-25T17:34:08

````
command:
cd /WORK; python3 - <<'E'
import json
p='out/proof.md'; x=open(p).read()
a="In d = 1 the ground level is never degenerate (Corso, arXiv:2503.18440, Theorem 2.1), so there only the excited level is in question."
assert a in x
x=x.replace(a,"In d = 1 on an interval the ground level is never degenerate for the large class of potentials treated by Corso (arXiv:2503.18440, Theorem 2.1), so there only the excited level is in question.")
open(p,'w').write(x)
open('out/README.md','w').write('''# A degenerate fermionic level that no one-body potential splits at first order

**Result.** The answer to the question is no. For N = 6 spinless fermions and every dimension d >= 15 there are a cube Omega in R^d, a bounded potential v and a bounded even interaction w >= 0
such that the ground energy and the first distinct excited energy both have multiplicity exactly 3, and every real one-body potential u acts as a scalar on each of the two eigenspaces.
So the left and right derivatives of t -> E^(k)(v + t u) at 0 agree for every u and every k = 0,...,5. All states of a level have the same density and all transition densities vanish.
This refutes the conjecture stated after Corollary 1.7 of arXiv:2012.04054 in its stated generality, at both levels.

## Claims
1. **Theorem.** The statement above. Proof in `proof.md`. The finite part is checked by claim 1 of `verify.py`: the low clusters of the blocks are [6]+[2,2,2] and [6]+[4,2], and the sign representation occurs only when all five blocks are excited, exactly 3 times.
2. **Scalar action.** On the sgn-part of [2,2,2]^4 x [4,2] every product of operators that see one particle only is a scalar (proof.md, Lemma 13). Exact check on integral representation matrices, modulo a prime for the tensor product.
3. **Ring puzzle.** Six hard-core particles on two rings that share six home sites return home exactly with a group of order 120 (Lemma 6). Exact enumeration.
4. **Embedding in R^3.** The puzzle can be placed in R^3 such that all unwanted coincidences are isolated and have both particles inside edges (Lemma 5). Exact check of the explicit integer points in `points_R3.json`.
5. **Annulus block.** On a thin annulus in R^2 the allowed configurations are two antipodal clusters, and 3-3 splits have the fewest near pairs (Lemma 9, Proposition 10). Rational inequalities and a random test.
6. **Independent test.** Random S_6-symmetric lattice Hamiltonians in every block give 3-fold antisymmetric spaces on which random one-body potentials are scalar to rounding. The control with two non-rectangular blocks fails, as it must.

## Reproduce
`python3 -I verify.py` in this folder (needs numpy, under one minute on one core). Expected output: `check_output.txt`. `src/make_points.py` made the integer points (`python3 -I make_points.py 1 points_R3.json`).

## Closest earlier results
- arXiv:2012.04054, Corollary 1.7: the case w = 0 and the conjecture. New here: a counterexample for w >= 0 not zero.
- arXiv:1010.2717: finite-dimensional fermionic Hamiltonians whose degenerate ground states no 2-body operator can distinguish. New here: a Laplacian with local v(x) and w(x-y). The blindness here is for one-body potentials only.

## What stays open
Physical cases (d = 3, Coulomb or radial w), dimensions 2 to 14, other particle numbers, and generic interactions. The interaction here is bounded and even but not radial. Existence is proved for suitable constants (tube width, well depth, penalty), which are not computed.
''')
json.dump({
[setup field],"claim":"negative result",
"title":"No: for d >= 15 a 3-fold ground and first excited level of 6 fermions that no potential splits",
"open_part":"The whole question as stated: must some one-body potential split a degenerate ground or first distinct excited level of interacting spinless fermions at first order. The answer is no at both levels.",
"builds_on":"None",
"result":"The answer is no. For N = 6 spinless fermions and every d >= 15 there are a cube in R^d, a bounded potential v and a bounded even interaction w >= 0, not identically zero, such that the ground energy and the first distinct excited energy both have multiplicity exactly 3 and every real one-body potential u acts as a scalar on each eigenspace. Hence the left and right derivatives of $t \\mapsto E^{(k)}(v+tu)$ at 0 are equal for every u and for all k = 0,...,5, all states of a level share one density, and all transition densities vanish. This refutes the conjecture after Corollary 1.7 of arXiv:2012.04054 in its stated generality. The coordinates of a particle are split into blocks, and v and w are sums over the blocks, so each block has its own permutation symmetry. Hard-core puzzles give four blocks the low representations [6]+[2,2,2] and one block [6]+[4,2], and the sign representation first occurs when all five are excited, with multiplicity 3. The diagram [2,2,2] is a rectangle, so it stays irreducible when one particle is singled out, and Schur's lemma makes every one-body potential scalar. The case d = 3 with a radial or Coulomb interaction is not decided by this example.",
"checker_note":"The proof is written in full. A program with exact integer arithmetic checks the group theory, the scalar action, the hard-core puzzle and an explicit embedding in R^3, and an independent floating-point test on random lattice models confirms the scalar action, with negative controls that fail as required.",
"sources":[
"L. Garrigue, Some properties of the potential-to-ground state map in quantum mechanics, arXiv:2012.04054, https://arxiv.org/abs/2012.04054, setting, Theorem 1.6, Corollary 1.7 and the conjecture after it",
"M. Penz, R. van Leeuwen, Geometry of Degeneracy in Potential and Density Space, arXiv:2206.12366, https://arxiv.org/abs/2206.12366, Section II, remark on maximal nullity",
"S. A. Ocko et al., Quantum codes give counterexamples to the unique pre-image conjecture of the N-representability problem, arXiv:1010.2717, https://arxiv.org/abs/1010.2717, closest earlier phenomenon in finite dimension and the open question on Laplacian terms",
"T. C. Corso, A non-degeneracy theorem for interacting fermions in one dimension, arXiv:2503.18440, https://arxiv.org/abs/2503.18440, Theorem 2.1",
"Minimal output entropy for the channels that add or remove a box of a Young diagram, and a Pauli principle for every permutation symmetry, arXiv:2609.33498, https://arxiv.org/abs/2609.33498, abstract and word search, no statement on degenerate levels or potentials",
"L. Garrigue, Building Kohn-Sham potentials for ground and excited states, arXiv:2101.01127, https://arxiv.org/abs/2101.01127, word search on kinds of degeneracy, non-interacting case only"],
"software":"Python 3.12.9, numpy 2.3.4",
"notes":["Method: separate permutation symmetry in blocks of coordinates, rectangular Young diagrams, Schur's lemma, hard-core puzzles with prescribed stabilizer, monotone limit of large penalties",
"Hypotheses: N = 6, d >= 15, Omega a cube, v and w bounded step functions, w even and >= 0 but not radial",
"Open: d = 3 with Coulomb or radial w, dimensions 2 to 14, other N, generic w. Splitting at higher order is not studied",
"Closest earlier result on the question: arXiv:2012.04054, Corollary 1.7 (w = 0 only, the interacting case is conjectured there). New: a counterexample at both levels",
"Closest earlier result on the phenomenon: arXiv:1010.2717 (finite-dimensional, general mode operators). New: Laplacian plus local potentials, but blindness to one-body potentials only",
"The constants (tube width, well depth, penalty) exist by compactness and are not computed"],
[setup field]},open('out/summary.json','w'),indent=1)
r=json.load(open('out/summary.json')); print(len(r['title']))
E
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/2609.33498 (Minimal output entropy for the channels that add or remove a box of a Young diagram, and a Pauli principle for every permutation symmetry).
  Read the abstract and searched by word. It treats one-particle spectra for a given permutation symmetry. No statement on degenerate levels, external potentials or rectangular diagrams.
- https://arxiv.org/abs/2101.01127 (L. Garrigue, Building Kohn-Sham potentials for ground and excited states). Word search on the kinds of degeneracy. Non-interacting case only.
- Citation list of arXiv:1010.2717 at Semantic Scholar (20 entries, titles only). No title states a Laplacian or local-potential version.
E
cat >> out/log.md <<'E'
- 2026-12-25 17:21 UTC. Session start. Public issue search: 0 issues.
- 2026-12-25 17:30 UTC. Better construction than planned: four [2,2,2] blocks and one [4,2] block give a 3-fold ground level. An extra two-well block gives a 3-fold first excited level in the same operator. Dimension 15 instead of 24.
  Deep wells at the home sites remove the need to prove that the allowed region has no extra components, and allow R^3 per puzzle block instead of R^4.
- 2026-12-25 17:30 UTC. First run of the checker: two claims failed because of the check itself. The annulus check asked for a stronger inequality than the proof uses (corrected to "not far").
  The negative control had a one-dimensional space, where every operator is scalar (replaced by a control with multiplicity 2). After that all six claims pass.
- 2026-12-25 17:30 UTC. Repeated prior-work search (three web searches, one of them for personal pages and Zenodo, one for the representation argument, and the citation list of arXiv:1010.2717). No proof and no counterexample found.
- Dead end: 3-fold ground levels with rectangles only need six particles in more than five blocks or N = 12. One non-rectangular block avoids this.
E
(cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; grep CLAIM check_output.txt | cut -c1-60; OMP_NUM_THREADS=1 python3 -I src/make_points.py 1 /tmp/pc4745_pts.json; cmp /tmp/pc4745_pts.json points_R3.json && echo same)
grep -n ";" out/*.md out/summary.json | head; grep -rn "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]\|user" out | head
python3 -I /TOOLS/list_issues.py PC-4745; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Proof written and re-read line by line. Final checker run passes. Public issue search repeated: 0 issues." >> out/log.md; ls -R out; tail -3 out/log.md
````

### TOOL RESULT  2026-12-25T17:34:45

````
94
exit 0
CLAIM 1: PASS  low clusters are [6]+[222] and [6]+[42], and 
CLAIM 2: PASS  one-particle operators act as scalars on the 
CLAIM 3: PASS  the ring puzzle returns to the home sites exa
CLAIM 4: PASS  explicit integer points in R^3 carry the puzz
CLAIM 5: PASS  near is an equivalence relation with at most 
CLAIM 6: PASS  antisymmetric states built from random lattic
ALL CLAIMS PASS
same
0 issue(s) name PC-4745
out:
README.md
check_output.txt
log.md
points_R3.json
proof.md
summary.json
sources.md
src
verify.py

out/src:
make_points.py
- 2026-12-25 17:30 UTC. Repeated prior-work search (three web searches, one of them for personal pages and Zenodo, one for the representation argument, and the citation list of arXiv:1010.2717). No proof and no counterexample found.
- Dead end: 3-fold ground levels with rectangles only need six particles in more than five blocks or N = 12. One non-rectangular block avoids this.
- 2026-12-25 17:34 UTC. Proof written and re-read line by line. Final checker run passes. Public issue search repeated: 0 issues.
````

### TOOL CALL Bash  2026-12-25T17:34:53

````
command:
cd /WORK; python3 - <<'E'
import json
p='out/log.md'; x=open(p).read()
a="- Dead end: 3-fold ground levels with rectangles only need six particles in more than five blocks or N = 12. One non-rectangular block avoids this."
assert a in x
x=x.replace(a,"- Dead end: for N = 6 with [2,2,2] blocks only, sgn first occurs for five excited blocks and then only once, so the ground level is not of the wanted kind. One [4,2] block avoids this.")
x=x.replace("2026-12-25 17:30 UTC.","2026-12-25, between 17:21 and 17:34 UTC.")
open(p,'w').write(x)
p='out/summary.json'; s=open(p).read(); b="A program with exact integer arithmetic checks"; assert b in s
open(p,'w').write(s.replace(b,"A program with exact integer and modular arithmetic checks")); json.load(open(p))
E
rm -f /tmp/pc4745_pts.json; echo "DONE: deliverables final, [setup value]" >> notes.md; tail -8 out/log.md | cut -c1-160
````

### TOOL RESULT  2026-12-25T17:34:53

````
- 2026-12-25 17:21 UTC. Session start. Public issue search: 0 issues.
- 2026-12-25, between 17:21 and 17:34 UTC. Better construction than planned: four [2,2,2] blocks and one [4,2] block give a 3-fold ground level. An extra two-we
  Deep wells at the home sites remove the need to prove that the allowed region has no extra components, and allow R^3 per puzzle block instead of R^4.
- 2026-12-25, between 17:21 and 17:34 UTC. First run of the checker: two claims failed because of the check itself. The annulus check asked for a stronger inequ
  The negative control had a one-dimensional space, where every operator is scalar (replaced by a control with multiplicity 2). After that all six claims pass.
- 2026-12-25, between 17:21 and 17:34 UTC. Repeated prior-work search (three web searches, one of them for personal pages and Zenodo, one for the representation
- Dead end: for N = 6 with [2,2,2] blocks only, sgn first occurs for five excited blocks and then only once, so the ground level is not of the wanted kind. One 
- 2026-12-25 17:34 UTC. Proof written and re-read line by line. Final checker run passes. Public issue search repeated: 0 issues.
````

## ASSISTANT  2026-12-25T17:34:55

Done.

## USER  2026-12-25T17:46:21

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T17:46:24

````
command:
cd /WORK; date -u; ls -la . out; cat notes_review.md; python3 -I /TOOLS/list_issues.py PC-4745 | head
````

### TOOL RESULT  2026-12-25T17:46:26

````
Fri Dec 25 17:46:24 UTC 2026
.:
total 144
drwxrwxr-x   7 user user  4096 Dec 25 17:46 .
drwxrwxr-x 551 user user 24576 Dec 25 17:44 ..
-rw-rw-r--   1 user user  7921 Dec 25 07:29 notes_statement.md
drwxrwxr-x   2 user user  4096 Dec 25 17:31 dev
drwxrwxr-x   4 user user  4096 Dec 25 17:30 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
-rw-rw-r--   1 user user  1489 Dec 25 17:34 notes.md
drwxrwxr-x   3 user user  4096 Dec 25 17:34 out
-rw-rw-r--   1 user user  6930 Dec 25 07:29 notes_plan.md
-rw-rw-r--   1 user user  6526 Dec 25 13:41 notes_literature.md
-rw-rw-r--   1 user user  1017 Dec 25 07:28 probe_embed.py
-rw-rw-r--   1 user user  4868 Dec 25 07:28 probe_group.py
-rw-rw-r--   1 user user  2494 Dec 25 07:28 probe_lattice.py
-rw-rw-r--   1 user user  3754 Dec 25 07:28 probe_lattice2.py
-rw-rw-r--   1 user user  8917 Dec 25 17:46 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 25 07:28 runs

out:
total 96
drwxrwxr-x 3 user user  4096 Dec 25 17:34 .
drwxrwxr-x 7 user user  4096 Dec 25 17:46 ..
-rw-rw-r-- 1 user user  2995 Dec 25 17:34 README.md
-rw-rw-r-- 1 user user  2560 Dec 25 17:34 check_output.txt
-rw-rw-r-- 1 user user  2703 Dec 25 17:34 log.md
-rw-rw-r-- 1 user user   370 Dec 25 17:28 points_R3.json
-rw-rw-r-- 1 user user 35167 Dec 25 17:34 proof.md
-rw-rw-r-- 1 user user  4196 Dec 25 17:34 summary.json
-rw-rw-r-- 1 user user  2383 Dec 25 17:34 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 17:31 src
-rw-rw-r-- 1 user user 19534 Dec 25 17:29 verify.py
[setup line removed]
Closest earlier result: arXiv:2012.04054 (Garrigue, CMP 386), Corollary 1.7 iii: non-differentiability proved for w = 0 only, and the interacting case is conjectured right after it. For the phenomenon: arXiv:1010.2717 (finite-dimensional 2-blind fermionic Hamiltonians, Laplacian case left open).
[setup line removed]

# Review report on the submission for PC-4745

## 1. Does it settle the whole question?

The question, part by part.

- "Omega a connected Lipschitz domain in R^d, Dirichlet conditions, N >= 2 spinless fermions". Settled. The example uses an open cube in R^d, d >= 15, and N = 6. The question is a universal statement, so one admissible example decides it.
- "v real and w even repulsive, w not 0, in L^p + L^infinity". Settled with one reading to state. v and w are bounded step functions, w is even, w >= 0 and not zero (w + 1 gives w > 0). The posing paper says "even positive interaction potential" (arXiv:2012.04054, Section 1.1). The w of the example is not decreasing in the distance (see problem 1).
- "E^(k)(v) an isolated degenerate ground energy or first distinct excited energy below the essential spectrum". Settled for both. The ground level and the first distinct excited level both have multiplicity exactly 3 (Proposition 12). The domain is bounded, so the spectrum is discrete.
- "k the first or last index of its multiplet". Settled. The conclusion holds for all k = 0,...,5.
- "Must some real u in L^p + L^infinity make the left and right derivatives unequal?" Settled, answer no. Theorem part 3 gives equal one-sided derivatives int u
[... 7131 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:46:57

````
command:
cd /WORK; stat -c '%y %n' dev/* notes.md dl/cit/* out/* out/src/* /PAPERS/2609.33498.txt | cut -c1-19,36- | sort; grep -n "existence\|Existence\|constants" out/proof.md | cut -c1-160; grep -n "leaks, bad, closest = 0\|def det(p\|return ok, cnt\|r4\b\|r4\[" out/verify.py; cat out/log.md | tail -14 | cut -c1-260
````

### TOOL RESULT  2026-12-25T17:46:57

````
2026-12-25 17:23:21 dev/tab.py
2026-12-25 17:28:26 dev/mkpts.py
2026-12-25 17:28:26 out/points_R3.json
2026-12-25 17:29:20 dev/ctl.py
2026-12-25 17:29:31 out/verify.py
2026-12-25 17:30:19 /PAPERS/2609.33498.txt
2026-12-25 17:30:20 dl/cit/c.json
2026-12-25 17:31:14 dev/tabs.py
2026-12-25 17:31:14 out/src
2026-12-25 17:31:14 out/src/make_points.py
2026-12-25 17:34:08 out/README.md
2026-12-25 17:34:08 out/proof.md
2026-12-25 17:34:08 out/sources.md
2026-12-25 17:34:44 out/check_output.txt
2026-12-25 17:34:53 notes.md
2026-12-25 17:34:53 out/log.md
2026-12-25 17:34:53 out/summary.json
193:**Proposition 10.** If kappa is large enough, then h^II = sum_i (-Delta_{y_i} + v_II(y_i)) + sum_{i<k} w_II(y_i - y_k) on L^2(C^6) has the form h_U of Secti
246:    leaks, bad, closest = 0, 0, Fr(1)
248:    def det(p, q, r): return np.einsum("ni,ni->n", p, np.cross(q, r))
264:    return ok, cnt, leaks, bad, closest
266:r4 = embed_check(CERT)
267:info("spans checked", r4[1], " all injective:", r4[0], "  isolated leaks (both particles inside edges):", r4[2],
268:     " forbidden pairs with a particle on a site:", r4[3], " closest leak parameter to an edge end: %.2e" % float(r4[4]))
272:claim(4, r4[0] and r4[3] == 0 and r4[4] > 0 and not r4c[0], "explicit integer points in R^3 carry the puzzle, leaks are isolated and away from sites")
  lattice energies and generic embedding in R^4. All passed. A hand count of the multiplicity (7) was wrong. The computed value is 10.
- 2026-12-25 07:29 UTC. Lattice check at large penalty and of the one-body matrices. The splitting falls like 1/U and the matrices are scalar to rounding.
- 2026-12-25 07:29 UTC. Wrote the plan. Verdict: attempt, by counterexample.
- 2026-12-25 13:41 UTC. Prior-work search: web, arXiv papers, citation lists, Zenodo, GitHub and a personal page. No proof and no counterexample for operators with a Laplacian and local potentials.
  The closest result is arXiv:1010.2717 (finite-dimensional fermionic Hamiltonians blind to 2-body operators). It leaves the Laplacian case open. Public issue search: no entry.
- 2026-12-25 13:41 UTC. Dead ends: the citation list of arXiv:1010.2717 could not be loaded (rate limit). OpenAlex gave no usable result.
- 2026-12-25 17:21 UTC. Session start. Public issue search: 0 issues.
- 2026-12-25, between 17:21 and 17:34 UTC. Better construction than planned: four [2,2,2] blocks and one [4,2] block give a 3-fold ground level. An extra two-well block gives a 3-fold first excited level in the same operator. Dimension 15 instead of 24.
  Deep wells at the home sites remove the need to prove that the allowed region has no extra components, and allow R^3 per puzzle block instead of R^4.
- 2026-12-25, between 17:21 and 17:34 UTC. First run of the checker: two claims failed because of the check itself. The annulus check asked for a stronger inequality than the proof uses (corrected to "not far").
  The negative control had a one-dimensional space, where every operator is scalar (replaced by a control with multiplicity 2). After that all six claims pass.
- 2026-12-25, between 17:21 and 17:34 UTC. Repeated prior-work search (three web searches, one of them for personal pages and Zenodo, one for the representation argument, and the citation list of arXiv:1010.2717). No proof and no counterexample found.
- Dead end: for N = 6 with [2,2,2] blocks only, sgn first occurs for five excited blocks and then only once, so the ground level is not of the wanted kind. One [4,2] block avoids this.
- 2026-12-25 17:34 UTC. Proof written and re-read line by line. Final checker run passes. Public issue search repeated: 0 issues.
````

## ASSISTANT  2026-12-25T17:47:03

File timestamps pin each step to the minute, so I can correct the log honestly. Now the edits.

### TOOL CALL Bash  2026-12-25T17:47:20

````
command:
cd /WORK; python3 - <<'E'
import json
def sub(p,prs):
    x=open(p).read()
    for a,b in prs:
        assert x.count(a)==1,(p,x.count(a),a[:70]); x=x.replace(a,b)
    open(p,'w').write(x)
sub('out/verify.py',[
("    leaks, bad, closest = 0, 0, Fr(1)\n","""    if not ok: return ok, cnt, None         # flattened control: stop here
    deg = degenerate_check(E, L)
    leaks, bad, closest, regular, singular = 0, 0, Fr(1), 0, 0
"""),
("            D = det(v1, v2, v3); S =","            D = det(v1, v2, v3); regular += int((D != 0).sum()); singular += int((D == 0).sum()); S ="),
("    return ok, cnt, leaks, bad, closest\n","""    return ok, cnt, dict(leaks=leaks, bad=bad, closest=closest, regular=regular, singular=singular, **deg)
"""),
("def embed_check(L):",'''def pair_allowed(E1, u, E2, w):
    """is (x,y) in P, for x at parameter u on edge E1 and y at parameter w on edge E2"""
    px = (E1[int(u)],) if u in (0, 1) else E1; py = (E2[int(w)],) if w in (0, 1) else E2
    return (len(px) == 1 or len(py) == 1) and all(compat(p, q) for p in px for q in py)
def degenerate_check(E, L):
    """The triples (E1,E2,E3) with a repeated edge, where Cramer's rule does not apply. Exact, with fractions.
    Solve x - y = sg (x' - c) after L, with x = a1+s d1, y = a2+t d2, x' = a3+r d3 and s,t,r in [0,1].
    The solution set is empty, a point or a segment. It lies in P if its midpoint does: at the midpoint one particle
    is on a site, its parameter is affine and extremal there, hence constant, and P contains whole closed edges."""
    P = [tuple(int(z) for z in p) for p in L]
    sub = lambda p, q: tuple(x-y for x, y in zip(p, q))
    cr = lambda p, q: (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
    dot = lambda p, q: sum(x*y for x, y in zip(p, q))
    n = sols = outside = triple_equal = 0
    for i, j, k in itertools.product(range(len(E)), repeat=3):
        if i != j and i != k and j != k: continue
        d1, d2, d3 = (sub(P[e[1]], P[e[0]]) for e in (E[i], E[j], E[k]))
        for c in range(18):
            if not (compat(c, E[k][0]) and compat(c, E[k][1])): continue
            for sg in (1, -1):
                n += 1
                base = sub(sub(P[E[i][0]], P[E[j][0]]), tuple(sg*z for z in sub(P[E[k][0]], P[c])))
                rhs = tuple(-z for z in base); col = [d1, tuple(-z for z in d2), tuple(-sg*z for z in d3)]
                if i == j == k:                 # one direction only: solvable only if rhs is parallel to it
                    triple_equal += 1
                    if cr(rhs, d1) == (0, 0, 0): outside += 1      # would need a closer look, does not occur
                    continue
                if i == j: free, bas, ker = 0, (1, 2), (1, 1, 0)
                elif i == k: free, bas, ker = 0, (1, 2), (1, 0, sg)
                else: free, bas, ker = 1, (0, 2), (0, 1, -sg)
                assert all(sum(ker[m]*col[m][z] for m in range(3)) == 0 for z in range(3))
                A1, A2 = col[bas[0]], col[bas[1]]; nrm = cr(A1, A2); den = dot(nrm, nrm); assert den
                if dot(rhs, nrm): continue      # rhs not in the plane of the two directions
                p0 = [Fr(0)]*3; p0[bas[0]] = Fr(dot(cr(rhs, A2), nrm), den); p0[bas[1]] = Fr(dot(cr(A1, rhs), nrm), den)
                lo, hi = Fr(-10**9), Fr(10**9)
                for m in range(3):
                    if ker[m] == 0:
                        if not 0 <= p0[m] <= 1: lo, hi = Fr(1), Fr(0)
                    else:
                        b = sorted((-p0[m]/ker[m], (1-p0[m])/ker[m])); lo = max(lo, b[0]); hi = min(hi, b[1])
                if lo > hi: continue
                mid = [p0[m]+ker[m]*(lo+hi)/2 for m in range(3)]
                assert all(sum(mid[m]*col[m][z] for m in range(3)) == rhs[z] for z in range(3))
                sols += 1; outside += not pair_allowed(E[i], mid[0], E[j], mid[1])
    return dict(deg_systems=n, deg_solutions=sols, deg_outside=outside, deg_equal=triple_equal)
def embed_check(L):'''),
('''" all injective:", r4[0], "  isolated leaks (both particles inside edges):", r4[2],
     " forbidden pairs with a particle on a site:", r4[3], " closest leak parameter to an edge end: %.2e" % float(r4[4]))''',
'''" all injective:", r4[0])
q4 = r4[2]
info("systems x - y = +-(x' - c): regular", q4["regular"], " singular", q4["singular"], " (singular ones solved separately:", str(q4["deg_systems"])+")")
info("regular: isolated leaks (both particles inside edges):", q4["leaks"], " forbidden pairs with a particle on a site:", q4["bad"],
     " closest leak parameter to an edge end: %.2e" % float(q4["closest"]))
info("singular (repeated edge): solution sets", q4["deg_solutions"], " not inside the allowed set:", q4["deg_outside"])'''),
('claim(4, r4[0] and r4[3] == 0 and r4[4] > 0 and not r4c[0],',
 'claim(4, r4[0] and q4["bad"] == 0 and q4["closest"] > 0 and q4["singular"] == q4["deg_systems"] and q4["deg_solutions"] > 0\n      and q4["deg_outside"] == 0 and not r4c[0],'),
])
E
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > /tmp/pc4745_new.txt 2>&1; echo exit $?; sed -n '/CLAIM 3/,/CLAIM 4/p' /tmp/pc4745_new.txt; grep -c "CLAIM.*PASS" /tmp/pc4745_new.txt; tail -3 /tmp/pc4745_new.txt; date -u
````

### TOOL RESULT  2026-12-25T17:47:54

````
exit 0
CLAIM 3: PASS  the ring puzzle returns to the home sites exactly with the group K1 of order 120, 6 components  [7 s]
    spans checked 387648  all injective: True
    systems x - y = +-(x' - c): regular 242880  singular 33600  (singular ones solved separately: 33600)
    regular: isolated leaks (both particles inside edges): 12196  forbidden pairs with a particle on a site: 0  closest leak parameter to an edge end: 5.50e-04
    singular (repeated edge): solution sets 1536  not inside the allowed set: 0
    negative control, points flattened into a plane: injective = False (must be False)
CLAIM 4: PASS  explicit integer points in R^3 carry the puzzle, leaks are isolated and away from sites  [8 s]
7
    negative control, [222]^2 x [51] x [42]: multiplicity 2  deviation 2.5e-01 (must be large)
CLAIM 6: PASS  antisymmetric states built from random lattice factors share one density and have zero transition densities  [34 s]
ALL CLAIMS PASS
Fri Dec 25 17:47:54 UTC 2026
````

### TOOL CALL Bash  2026-12-25T17:48:20

````
command:
cd /WORK; cp /tmp/pc4745_new.txt out/check_output.txt; rm /tmp/pc4745_new.txt; python3 - <<'E'
import json
def sub(p,prs):
    x=open(p).read()
    for a,b in prs:
        assert x.count(a)==1,(p,x.count(a),a[:70]); x=x.replace(a,b)
    open(p,'w').write(x)
sub('out/proof.md',[
("If strict positivity of w is wanted, replace w by w + 1. This adds the constant 15 to H and changes nothing else.\n",
"""If strict positivity of w is wanted, replace w by w + 1. This adds the constant 15 to H and changes nothing else.

**Reading of "repulsive".** Repulsive means w >= 0 here. This is the hypothesis of the posing paper, which asks for an "even positive interaction potential" (arXiv:2012.04054, Section 1.1). The w of the example is not radial, and it is not repulsive in the
stronger sense of a potential that decreases with the distance. In the two-well block it is zero for |z_1| < 1 and U beyond, and in the puzzle blocks it is zero only near a set of special separations. The theorem says nothing about interactions that decrease with the distance.

**Existence only.** The proof shows that suitable constants exist (rho in Section 3 by a compactness argument, then V and kappa, then the penalty U by a limit argument). It does not compute them, so no explicit Hamiltonian is given.
The program `verify.py` checks the finite ingredients only. Lemmas 2, 3, 4, 7 and Propositions 8, 10, 11, 12 rest on the written proof.
"""),
("and `verify.py` checks all 387648 subspaces exactly, claim 4.)","and `verify.py` checks all 387648 subspaces exactly, claim 4. This span check is all that the proof uses.\nAs a cross-check the program also solves the equations L(x - y) = +-L(x' - e_c) exactly for all triples of edges, including the triples with a repeated edge, where the linear system is singular. No forbidden pair with a particle on a site occurs.)"),
("The interaction here is bounded but not radial, and the dimension is high.","The interaction here is bounded, but it is neither radial nor decreasing in the distance, and the dimension is high."),
])
sub('out/README.md',[
("This refutes the conjecture stated","""Here "repulsive" is read as w >= 0, as in the posing paper ("even positive interaction potential"). The w of the example is not radial and does not decrease with the distance.
This refutes the conjecture stated"""),
("Exact check of the explicit integer points in `points_R3.json`.","Exact check of the explicit integer points in `points_R3.json`. The list of coincidences covers all triples of edges, including those with a repeated edge."),
("The interaction here is bounded and even but not radial. Existence is proved for suitable constants (tube width, well depth, penalty), which are not computed.",
"""Interactions that decrease with the distance are also open. Splitting at second or higher order is not studied.

## What the program does not check
This is an existence proof. The constants (tube width rho, well depth V, cluster energy kappa, penalty U) are shown to exist and are not computed, so no explicit Hamiltonian is given.
`verify.py` checks the finite ingredients only. The analytic steps (Lemmas 2, 3, 4, 7 and Propositions 8, 10, 11, 12 of `proof.md`) rest on the written proof, and a reader must read it to confirm the theorem."""),
])
p='out/summary.json'; r=json.load(open(p))
r['title']="No: 3-fold ground and first excited levels of 6 fermions (d >= 15) that no potential splits at first order"
a="This refutes the conjecture after"; assert a in r['result']
r['result']=r['result'].replace(a,"Repulsive is read as w >= 0, as in the posing paper, and the w of the example does not decrease with the distance. "+a)
# keep the result at 8 sentences
a=" and v and w are sums over the blocks, so each block has its own permutation symmetry. Hard-core puzzles give"; assert a in r['result']
r['result']=r['result'].replace(a," and v and w are sums over the blocks, so each block has its own permutation symmetry, and hard-core puzzles give")
r['checker_note']="A program checks the finite ingredients with exact integer, rational and modular arithmetic (group theory, scalar action, hard-core puzzle, explicit embedding in R^3), and an independent floating-point test on random lattice models confirms the scalar action, with negative controls that fail as required. The analytic steps rest on the written proof."
n=r['notes']
i=[k for k,s in enumerate(n) if s.startswith("Hypotheses")][0]; n[i]="Hypotheses: N = 6, d >= 15, Omega a cube, v and w bounded step functions, w even and >= 0 (the posing paper's reading of repulsive), not radial and not decreasing in the distance"
i=[k for k,s in enumerate(n) if s.startswith("Open")][0]; n[i]="Open: d = 3 with Coulomb or radial w, interactions that decrease with the distance, dimensions 2 to 14, other N, generic w. Splitting at higher order is not studied"
i=[k for k,s in enumerate(n) if s.startswith("The constants")][0]; n[i]="Existence only: the constants (tube width, well depth, cluster energy, penalty) are shown to exist and are not computed, so no explicit Hamiltonian is given"
json.dump(r,open(p,'w'),indent=1)
print(len(r['title']), r['result'].count('. ')+1)
b="2026-12-25, between 17:21 and 17:34 UTC."
sub('out/log.md',[
(b+" Better","2026-12-25 17:28 UTC. Better"),(b+" First run","2026-12-25 17:29 UTC. First run"),(b+" Repeated","2026-12-25 17:30 UTC. Repeated"),
("- Dead end: for N = 6 with","- 2026-12-25 17:23 UTC. Dead end: for N = 6 with"),
])
x=open('out/log.md').read().rstrip('\n').split('\n')
i=[k for k,l in enumerate(x) if '17:23 UTC. Dead end' in l][0]; l=x.pop(i)
j=[k for k,q in enumerate(x) if '17:28 UTC. Better' in q][0]; x.insert(j,l)
open('out/log.md','w').write('\n'.join(x)+'\n')
E
cat >> out/log.md <<E
- 2026-12-25 17:46 UTC. Read a review report on this folder. It found no gap in the proof and listed six points of text and checking. Public issue search: 0 issues.
- 2026-12-25 17:47 UTC. Extended claim 4 of the checker. The list of coincidences skipped the 33600 singular systems (a repeated edge). They are now solved exactly: 1536 have solutions, and all of these lie in the allowed set. All six claims pass.
- $(date -u '+%Y-%m-%d %H:%M UTC'). Text corrections. The reading of "repulsive" as w >= 0 is stated, and that the example is not decreasing in the distance. The title now says "at first order". The scope of the program and the existence-only nature are stated.
  Three log entries that carried a time range, and one that had no time, now carry single times taken from the time stamps of the files made in those steps.
E
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; grep -c "^CLAIM.*PASS" check_output.txt; tail -1 check_output.txt
grep -n ";" *.md summary.json; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" . ; python3 -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['title']);print(r['result'])"; tail -13 log.md | cut -c1-130; python3 -I /TOOLS/list_issues.py PC-4745
````

### TOOL RESULT  2026-12-25T17:48:56

````
106 8
exit 0
6
ALL CLAIMS PASS
[setup value] No: 3-fold ground and first excited levels of 6 fermions (d >= 15) that no potential splits at first order
The answer is no. For N = 6 spinless fermions and every d >= 15 there are a cube in R^d, a bounded potential v and a bounded even interaction w >= 0, not identically zero, such that the ground energy and the first distinct excited energy both have multiplicity exactly 3 and every real one-body potential u acts as a scalar on each eigenspace. Hence the left and right derivatives of $t \mapsto E^{(k)}(v+tu)$ at 0 are equal for every u and for all k = 0,...,5, all states of a level share one density, and all transition densities vanish. Repulsive is read as w >= 0, as in the posing paper, and the w of the example does not decrease with the distance. This refutes the conjecture after Corollary 1.7 of arXiv:2012.04054 in its stated generality. The coordinates of a particle are split into blocks, and v and w are sums over the blocks, so each block has its own permutation symmetry, and hard-core puzzles give four blocks the low representations [6]+[2,2,2] and one block [6]+[4,2], and the sign representation first occurs when all five are excited, with multiplicity 3. The diagram [2,2,2] is a rectangle, so it stays irreducible when one particle is singled out, and Schur's lemma makes every one-body potential scalar. The case d = 3 with a radial or Coulomb interaction is not decided by this example.
- 2026-12-25 13:41 UTC. Dead ends: the citation list of arXiv:1010.2717 could not be loaded (rate limit). OpenAlex gave no usable 
- 2026-12-25 17:21 UTC. Session start. Public issue search: 0 issues.
- 2026-12-25 17:23 UTC. Dead end: for N = 6 with [2,2,2] blocks only, sgn first occurs for five excited blocks and then only once,
- 2026-12-25 17:28 UTC. Better construction than planned: four [2,2,2] blocks and one [4,2] block give a 3-fold ground level. An e
  Deep wells at the home sites remove the need to prove that the allowed region has no extra components, and allow R^3 per puzzle 
- 2026-12-25 17:29 UTC. First run of the checker: two claims failed because of the check itself. The annulus check asked for a str
  The negative control had a one-dimensional space, where every operator is scalar (replaced by a control with multiplicity 2). Af
- 2026-12-25 17:30 UTC. Repeated prior-work search (three web searches, one of them for personal pages and Zenodo, one for the rep
- 2026-12-25 17:34 UTC. Proof written and re-read line by line. Final checker run passes. Public issue search repeated: 0 issues.
- 2026-12-25 17:46 UTC. Read a review report on this folder. It found no gap in the proof and listed six points of text and check
- 2026-12-25 17:47 UTC. Extended claim 4 of the checker. The list of coincidences skipped the 33600 singular systems (a repeated e
- 2026-12-25 17:48 UTC. Text corrections. The reading of "repulsive" as w >= 0 is stated, and that the example is not decreasing i
  Three log entries that carried a time range, and one that had no time, now carry single times taken from the time stamps of the 
0 issue(s) name PC-4745
````

## ASSISTANT  2026-12-25T17:48:58

Done.
