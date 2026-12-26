# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4746. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-26T06:21:38 to 2026-12-26T06:51:26.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-26T06:21:38

[Instruction text removed. It starts the work on PC-4746 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-26T06:21:40

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-4746 | head -30
````

### TOOL CALL Bash  2026-12-26T06:21:41

````
command:
cd /WORK; head -c 9000 notes_plan.md; echo; echo =====BRIEF; head -c 12000 notes_statement.md
````

### TOOL RESULT  2026-12-26T06:21:41

````
Sat Dec 26 06:21:40 UTC 2026
.:
total 112
drwxrwxr-x   7 user user  4096 Dec 26 06:21 .
drwxrwxr-x 608 user user 32768 Dec 26 06:21 ..
-rw-rw-r--   1 user user  7617 Dec 25 22:41 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 26 00:22 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
drwxrwxr-x   2 user user  4096 Dec 25 22:41 out
-rw-rw-r--   1 user user  6324 Dec 25 22:41 notes_plan.md
-rw-rw-r--   1 user user  6688 Dec 26 00:23 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 26 00:22 runs
drwxrwxr-x   2 user user  4096 Dec 26 00:22 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 19:31 .
drwxrwxr-x 7 user user 4096 Dec 26 06:21 ..
-rw-rw-r-- 1 user user    2 Dec 26 06:21 accepted_results.json
-rw-rw-r-- 1 user user 3055 Dec 26 06:21 problem.json
-rw-rw-r-- 1 user user  101 Dec 26 06:21 related_index.md
-rw-rw-r-- 1 user user    2 Dec 26 06:21 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 22:41 .
drwxrwxr-x 7 user user 4096 Dec 26 06:21 ..
-rw-rw-r-- 1 user user  833 Dec 26 00:23 log.md
-rw-rw-r-- 1 user user 1332 Dec 26 00:23 sources.md
   78  1138  6324 notes_plan.md
   75  1438  7617 notes_statement.md
   70  1103  6688 notes_literature.md
  223  3679 20629 total
0 issue(s) name PC-4746
````

### TOOL RESULT  2026-12-26T06:21:41

````
[setup line removed]

# Main target
Theorem to prove. Let d, N >= 1, Omega, w >= 0 and p be as in the problem. For every k >= 0 the set of v with E_k(v) simple and strictly
below the essential spectrum is dense, in the L^p+L^infty norm, in the set of v with E_k(v) strictly below the essential spectrum.

# What counts as settled
A complete proof for all d, all N, all k, every admissible w (singular ones included) and unbounded Omega.
Alternatively one explicit (d, N, Omega, w, k) with an open ball of potentials on which E_k is always degenerate.
A proof only for bounded w, only for bounded Omega, only for k = 0, or only for almost every coupling strength is partial.

# Routes

## Route A (best): tunable trap behind a barrier, then a rank argument
Assume the claim fails. The steps are written out in the brief.
1. There is an open ball B of potentials on which E_k has constant multiplicity m >= 2. Routine (semicontinuity of multiplicity).
2. The exact m-fold degeneracy continues along real analytic families v + t u. Known (Kato, analytic families of type B).
3. If Omega is unbounded, add C 1_{|x|>R}. Min-max sandwich keeps the level isolated, and C large pushes the continuum up. Routine.
4. Pick x0 in the support of the densities of the eigenspace, A = small ball at x0, wall beta*delta on the sphere, constant c on A.
   For d >= 2 a small ball has small capacity, so for all beta, c >= 0 the m-fold cluster stays isolated. Routine.
5. Lower c. Levels with one particle trapped in A come down and cross the m-fold level. The Schur complement on the m-dimensional
   space is an m x m matrix function of c with a pole at each crossing. Exact degeneracy forces it to vanish on the level curve, so
   each residue is 0. (A simple crossing level gives rank at most 1, and rank 1 < m is not scalar.) Routine linear algebra.
6. The crossing levels are simple for generic v, by induction on N applied to N-1 particles in v + w(. - x0). Routine, to be written.
7. Zero residues as beta -> infinity force the outside eigenfunctions to have zero normal derivative on the sphere. Extended by zero
   they are eigenfunctions of H(v) that vanish near x0. This contradicts the choice of x0. No unique continuation is needed.
   The mechanism is clear. The rigorous limit for singular w is the one HARD (open) step.
8. d = 1. A point has positive capacity, so step 4 needs a change: put A next to a Dirichlet endpoint, or next to the leftmost point s of
   the supports after inserting beta*delta_s (the eigenfunctions vanish at s, so the level does not move). Plausible, not checked.

## Route B: analyticity in the coupling plus scaling
At coupling 0 a generic v gives simple spectrum (known type of result for one-body operators, to be cited). Analyticity in (v, s) then gives
the claim for all but countably many couplings s of s*w. For Omega = R^3 and Coulomb w, dilation makes the bad set scale invariant, so it is
empty. For general w there is no scaling and the step to s = 1 is open. This is a fallback with a partial result only.

## Route C: first-order splitting
Show that some u splits the level at first order. This needs: constant density over the eigenspace is impossible (Garrigue, Cor. 1.7 ii).
Open, with no idea for the interacting case. This is where the literature stops.

# Probe
All runs are for N = 2 spinless fermions on small Dirichlet grids in a square, w = a exp(-3r)/r.
- `scripts/probe.py`. The ground level is a doublet (gap 4e-14) with and without interaction. The densities in the doublet differ
  (L1 distance 1.29, transition density 0.84), so first order already splits it. Its scan with a trap measured the wrong quantity
  (the outside doublet splits by about 19 on a coarse grid when sites are removed), so that part is not evidence for anything.
- `scripts/residue.py`. This tests step 5 exactly. Trap at the centre, where symmetry protects the doublet for every c: 36 poles, 24 of rank 0
  and 12 of rank 2, al
[... 9952 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:21:43

````
command:
cd /WORK; cat notes_literature.md; echo ====; cat input/problem.json; echo; cat out/log.md out/sources.md; ls dl scripts runs
````

### TOOL RESULT  2026-12-26T06:21:43

````
[setup line removed]
Closest earlier result: arXiv:2611.15832 (November 2026), Theorem 3 and Appendix A: generic S_N-simple spectrum for N Coulomb particles in a confining trap in R^3, but the perturbation is a general symmetric N-body function f(x_1,...,x_N), not a one-body potential

CLEAR is for the main target only. The non-interacting ingredient of the fallback is public. See Target 2. "Not found" below means not found in this search.
Teytel's 1999 paper was again not opened. It was seen only through papers that cite it.

# Target 1 (main): one-body potentials make E_k simple, all d, N, k, w, Omega

Abstract statement: let H be a semibounded operator on the antisymmetric part of an N-fold tensor product, equal to a sum of one-particle
operators plus a fixed pair term. Perturb only by sums u(x_1)+...+u(x_N). Then the perturbations that make the k-th discrete level simple are dense.

## What was found
- **arXiv:2611.15832** (cache lines 119 to 160, 505 to 511, 3016 to 3035). It is not in the plan. Theorem 2: on a closed manifold with a finite group G,
  generic smooth G-invariant potentials give irreducible eigenspaces. Theorem 3: the same for M = (R^3)^N, G = S_N, U = sum v(x_i) + sum C(|x_i-x_j|),
  v smooth and confining, C ~ 1/y near 0, perturbed by a generic smooth compactly supported G-invariant f on M.
  - Consequence (my reading): the sign representation is one-dimensional, so every antisymmetric level is simple for generic f.
  - It does not give the target. f is an N-body potential. The proof uses a cutoff near one orbit in configuration space (Appendix A), and
    a one-body u cannot be localized like that. The authors do not discuss one-body perturbations in the parts read.
  - They announce future work on generalizations (lines 162 to 170). This is a risk of being overtaken, not a result.
- **arXiv:2012.04054**, Corollary 1.7 and the text after it (lines 241 to 269). Density is stated as a belief, not proved. The first-order conjecture is separate.
- **Public issue #7882 on PC-4745** (2026-12-25, open, needs review). It claims N = 6, d >= 15, bounded v and bounded even w >= 0 with ground and
  first excited levels of multiplicity 3 that no one-body potential splits at first order. It says: "Splitting at higher order is not studied".
  Its review thread has only the automatic intake message. It does not decide density.
- **arXiv:2605.31368**, Hypothesis 2.2 and Theorem 2.14 (lines 143 to 158, 742 to 752). Residual simplicity if every multiple level splits at first
  order in some allowed direction. No match for particle, fermion, interaction or antisymmetry in the cached text.
- **arXiv:2503.18440**, Theorem 2.1. Only d = 1, k = 0. Lemma 4.3 (line 529) rests on positivity, so it does not suggest a route to k >= 1.
- **arXiv:2206.12366**, Theorem 8 and the text after it (lines 399 to 404). Finite lattices. The authors say the dimension count gives nothing at maximal
  nullity, and that degenerate potentials are "still expected to be of measure zero". This is an expectation, not a proof.
- **Personal pages.** The publication list on lgarrigue.github.io has nothing on this by title. A note on the page of Z. Tao (math.berkeley.edu/~ztao/nondeg.pdf,
  Tao and Yang) is about band edges of one-body periodic operators. No Zenodo record was found.
- Issue search for PC-4746: 0 issues.

## What would still be new
The whole theorem, for all k and d >= 2, and for d = 1 with k >= 1. Two things a write-up must do:
- Name arXiv:2611.15832 as the closest result and say in the first lines that only one-body potentials are allowed here.
- State that the question is about density at any order, so #7882 (if correct) does not contradict it.

# Target 2 (fallback, Route B): simple levels for all but countably many couplings s*w, and all s for Coulomb w on R^3

Abstract statement: in a real analytic family A + tB + sC, one point with simple spectrum forces simplicity off a small set of parameters.

## What was found
- **arXiv:0911.5650** (Mason and Sigalott
[... 8225 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:26:58

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes PC-4746 (start 2026-12-26 06:21 UTC)
## NEW ROUTE D (believed complete, replaces Route A)
V=L^p+L^inf. T=-Delta on R^{Nd}. g_R smooth confining, 0 on |x|<R.
1. If density fails: open ball where cluster k'..k'+m-1 is isolated and exactly m-fold, m>=2 (minimal multiplicity).
2. Add theta*min(g_R,n), theta in [0,2], sandwich, analytic continuation, n->inf: H(v+theta g) m-fold for v in B1. Compact resolvent.
3. HOMOGENIZATION: phi=(1+lam cos 2pi y)/sqrt(1+lam^2/2), q=phi''/phi, u=eps^-2 sum_l q(x_l/eps) bounded. psi=Phi f turns kinetic form into
   int P|grad f|^2. As eps->0 E_j -> E_j(tau T+V+W), tau=(1-lam^2)^{3/2}/(1+lam^2/2)<1. So m-fold for tau in [tau1,1], open set in (v,theta,tau).
   liminf: P*kappa_b (kappa_b=tau/phi_b^2) does not depend on X_b -> integrate by parts. limsup: f+eps sum chi(X_a/eps) d_a f.
4. Divide by tau: coupling s=1/tau of w is variable. Linear path T+(1-t)s0[v+g+W]+t(v1+g) to s=0. Rellich: m-fold eigenvalue of T+v1+g.
5. Lemma one-body: for residual v1 in C_b^inf all N-subset sums distinct. Proof: sum c_i lam_i^n phi_i^2=0 for all n by induction (second variation
   with u=chi cos(xi x), order |xi|^-4, then Laplacian of phi_i^2), Vandermonde -> contradiction.
w>=0 not needed. Corollaries: residual set with all discrete levels simple. Every degeneracy broken at finite order in dense set of directions.
E
T=/TOOLS/read_paper.py
python3 -I $T 2012.04054 --lines 39-60 | cut -c1-900; python3 -I $T 2012.04054 --lines 262-270 | cut -c1-1500
python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; python3 --version
````

### TOOL RESULT  2026-12-26T06:26:58

````
39: ### 1.1. Definitions
   40: 
   41: We consider an open connected set $\Omega\subset\mathbb{R}^{d}$ with Lipschitz boundary, in which the particles live. We consider external potentials $v\in(L^{p}+L^{\infty})(\Omega,\mathbb{R})$ and an even positive interaction potential $w\in(L^{p}+L^{\infty})(\mathbb{R}^{d},\mathbb{R})$. The exponent can be $p>\max\left(\frac{2d}{3},2\right)$ in case we need to apply unique continuation for the many-body Schrödinger operator [ 11 ] , or it can be
   42: 
   43: $\displaystyle p=1\textup{ for }d=1,\hskip 28.45274ptp>1\textup{ for }d=2,\hskip 28.45274ptp=\frac{d}{2}\textup{ for }d\geqslant 3,$
   44: 
   45: (1)
   46: 
   47: otherwise. Our space includes Coulomb-like singularities in $d=3$ involved in the physical situation. We consider the $N$-particle Schrödinger operator
   48: 
   49: $H_{N}(v)\vcentcolon=\sum_{i=1}^{N}-\Delta_{i}+\sum_{1\leqslant i<j\leqslant N}w(x_{i}-x_{j})+\sum_{i=1}^{N}v(x_{i}),$
   50: 
   51: (2)
   52: 
   53: acting on the space of antisymmetric spinless wavefunctions $L^{2}_{\textup{a}}\left(\Omega^{N}\right)\vcentcolon=\wedge^{N}L^{2}(\Omega)$, and where $-\Delta$ is the Dirichlet Laplacian. We consider its form domain $(H^{1}_{0}\cap L^{2}_{\textup{a}})(\Omega^{N})$ of antisymmetric functions vanishing on the boundaries, and also denote by $H_{N}(v)$ the associated Friedrichs operator. The results presented in this document would not depend on the boundary conditions. We denote by $\mathcal{E}_{v}(\Psi)\vcentcolon=\left<\Psi,H_{N}(v)\Psi\right>$ the energy functional, and by
   54: 
   55: $\displaystyle\rho_{\Psi}(x)\vcentcolon=N\int_{\mathbb{R}^{d(N-1)}}\left|\Psi\right|^{2}(x,x_{2},\dots,x_{N}){\rm d}x_{2}\cdots{\rm d}x_{N}$
   56: 
   57: the one-body density of a state. We recall [ 40 , Section 12.1] that the $k^{\textup{th}}$ excited energies are
   58: 
   59: $\displaystyle E^{(k)}_{N}(v)\vcentcolon=\underset{\begin{subarray}{c}A\subset H^{1}_{\textup{a}}(\Omega^{N})\\
   60: \dim A=k\end{subarray}}{\text{{sup}}}\hskip 2.84544pt\underset{\begin{subarray}{c}\Psi\in A^{\perp}\\
  262: 
  263: $\bullet$  the density $\rho_{\Psi}=:\rho$ is constant over $\Psi\in\mathcal{D}^{(k)}(v)$
  264: 
  265: $\bullet$  for any $\Psi,\Phi\in\mathcal{D}^{(k)}(v)$, $N\int_{\mathbb{R}^{d(N-1)}}\Psi\Phi=\left<\Psi,\Phi\right>\rho_{\Psi}$
  266: 
  267: ($iii-$ The energy is not differentiable when $w=0$.) Let $v\in\mathcal{V}_{N,\partial}^{(k)}\backslash\mathcal{V}_{N}^{(k)}$ be a degenerate potential, and $w=0$, let $\ell$ be the smallest $j\in\mathbb{N}$ such that $E^{(0)}_{N}(v)<E^{(j)}_{N}(v)$. If $k$ is such that $E^{(k)}_{N}(v)\in\left\{E^{(0)}_{N}(v),E^{(\ell)}_{N}(v)\right\}$, then $E^{(k)}_{N}$ is not differentiable at $v$. If $N=1$, $E^{(k)}_{N}$ is not differentiable at $v$ for any $k$.
  268: 
  269: In the case $iii)$ we have ${}^{+}\delta_{v}E^{(k)}_{N}(u)<\textup{ }^{-}\delta_{v}E^{(k)}_{N}(u)$ for at least one direction $u\in L^{p}+L^{\infty}$. We conjecture that at those degenerate potentials, $E^{(k)}_{N}$ is not differentiable in the interacting case either, that is, there is a direction in which the left and right derivatives are different. The constraints that have to be satisfied to not break degeneracy at first order are strong. We think that the ground degeneracies are generically broken at some order and even that $\mathcal{V}_{N}^{(k)}$ is dense in $\mathcal{V}_{N,\partial}^{(k)}$.
  270: 
2.3.4 1.16.3 1.14.0 1.4.1
Python 3.12.9
````

### TOOL CALL Bash  2026-12-26T06:26:59

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 0910.0155 | head -40 | cut -c1-600; python3 -I $T 0910.0155 --grep "real analytic" | head -20 | cut -c1-500
python3 -I $T 0911.5650 --lines 578-596 | cut -c1-900
````

### TOOL CALL WebSearch  2026-12-26T06:27:00

````
query:
generic simplicity eigenvalues many-body Schrödinger operator one-body potential homogenization effective mass rapidly oscillating potential interacting fermions density of non-degenerate potentials

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T06:27:01

````
query:
homogenization Schrödinger operator strong periodic potential eps^{-2} q(x/eps) factorization ground state eigenvalue convergence effective mass Allaire Capdeboscq Piatnitski norm resolvent

mode:
standard
````

### TOOL RESULT  2026-12-26T06:27:01

````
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
  578: ###### Proposition 3.2 .
  579: 
  580: Let $\Omega$ belong to $\Xi_{d}^{\infty}$.
  581: For every $K\in{\mathbf{N}}$ and
  582: $q=(q_{1},\dots,q_{K})\in{\mathbf{Q}}^{K}\setminus\{0\}$, the set
  583: 
  584: ${\cal O}_{q}(\Omega)=\left\{V\in{\cal R}_{K}(\Omega)\mid\sum_{j=1}^{K}q_{j}\lambda_{j}(\Omega,V)\neq 0\right\}$
  585: 
  586: (7)
  587: 
  588: is open and dense in ${\cal V}(\Omega)$. Hence, the
  589: spectrum $\sigma(\Omega,V)$ forms a
  590: non-resonant family generically with respect to $V$.
  591: 
  592: The proof of Proposition 3.2 is based on the following lemma.
  593: 
  594: ###### Lemma 3.3 .
  595: 
  596: Let $\Omega$ belong to $\Xi_{d}^{\infty}$
````

### TOOL RESULT  2026-12-26T06:27:07

````
Web search results for query: "generic simplicity eigenvalues many-body Schrödinger operator one-body potential homogenization effective mass rapidly oscillating potential interacting fermions density of non-degenerate potentials"

Links: [{"title":"License: CC Zero","url":"https://arxiv.org/html/2605.31368"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/BF01238435"},{"title":"Generic Simplicity of a Schr\\\"odinger-type Operator on the Torus","url":"https://arxiv.org/pdf/1706.02404"},{"title":"Genericity of simple eigenvalues for elliptic PDE’s","url":"https://www.ams.org/proc/1975-048-02/S0002-9939-1975-0385934-4/"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2312.04359v1"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/53715"},{"title":"Generic equivariant simplicity of the spectrum of Laplace-type operators with finite symmetry","url":"https://arxiv.org/pdf/2611.15832"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/53812?nt=1"},{"title":"math.berkeley.edu","url":"https://math.berkeley.edu/~ztao/nondeg.pdf"},{"title":"pv generic","url":"https://www-users.cse.umn.edu/~polacik/Publications/pv-generic.pdf"}]

The search didn't turn up a paper that combines all the threads in your query (many-body, homogenization, effective mass, rapidly oscillating potentials, interacting fermions). It did return related work on generic simplicity of eigenvalues.

- **Abstract framework:** A 2026 arXiv preprint by Bernard Helffer studies whether the eigenvalues of a semibounded self-adjoint operator with compact resolvent stay simple under a generic choice of bounded real potential perturbation. It presents this as an abstract perturbation mechanism, applicable to Schrödinger-type operators. The paper studies generic simplicity of the spectrum of self-adjoint operators under bounded potential perturbations, asking whether all eigenvalues of the perturbed operator are simple for a generic choice of potential.
- **Classical roots:** Albert's 1975 result is the classical starting point, showing that simplicity of eigenvalues is generic when varying the zeroth-order part of an elliptic operator on a compact manifold. Simplicity of eigenvalues is generic for operators obtained by varying the zeroth order part of a given operator. Uhlenbeck later extended the result to all dimensions.
- **Periodic operators:** A recent paper by Tao and Yang shows that for generic bounded periodic potentials, band edges are isolated and nondegenerate, which is relevant to the periodic/homogenization side of your question. Their abstract is about band edges, not many-body systems.
- **Many-body and related:** A 1989 paper by Agmon, Herbst and Skibsted treats perturbation of embedded eigenvalues in the generalized N-body problem, and a reference list cites N-body results of Perry, Sigal and Simon. The search didn't surface a result specifically on generic simplicity for many-body fermionic operators.

For the homogenization/effective-mass and interacting-fermion part of your query, a follow-up search on terms like "homogenization effective mass Schrödinger" or "interacting fermions generic nondegeneracy" would likely be needed.


````

### TOOL RESULT  2026-12-26T06:27:08

````
Web search results for query: "homogenization Schrödinger operator strong periodic potential eps^{-2} q(x/eps) factorization ground state eigenvalue convergence effective mass Allaire Capdeboscq Piatnitski norm resolvent"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/0910.0446"},{"title":"S00220 005 1329 2","url":"https://www.doi.org/10.1007/S00220-005-1329-2"},{"title":"Homogenization of the Schrödinger equation and effective mass theorems","url":"https://researchportal.ip-paris.fr/en/publications/homogenization-of-the-schr%C3%B6dinger-equation-and-effective-mass-the/"},{"title":"homogenization lon dok","url":"https://maths.ucd.ie/~onaraigh/homogenization_lon-dok.pdf"},{"title":"homog schro sima 43 971 2011","url":"https://www.colorado.edu/amath/sites/default/files/attached-files/homog_schro_sima_43_971_2011.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1009.0922"},{"title":"Mathematical Physics","url":"https://web3.arxiv.org/abs/1009.0922v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1009.0922v1"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10589388"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2301.05907"}]

The search turned up related work but not the exact paper you described. The closest match is Allaire and Piatnitski's 2005 paper, which the results list as "Homogenization of the Schrödinger Equation and Effective Mass Theorems," Commun. Math. Phys. 258, 1–22 (2005). Its abstract concerns a Schrödinger equation with a large periodic potential, where the potential is scaled as ε⁻². It derives effective mass theorems for well-prepared initial data concentrating on a Bloch eigenfunction, which are approximated by a slowly varying solution of a homogenized Schrödinger equation.

Other relevant results:

- **Operator-norm resolvent convergence:** Dorodnyi's 2023 preprint studies an elliptic operator Aε = −div g(x/ε)∇ + ε⁻²V(x/ε) in L²(R^d). It gives a resolvent estimate of the form ‖(Aε + I)⁻¹ − [ωε](Âhom + I)⁻¹[ωε]‖ ≤ Cε, where ω is a positive periodic solution of a cell problem and the effective operator has matrix g⁰ built from g and ω².
- **Spectral and defect-mode view:** Hoefer and Weinstein treat H_ε = −Δ + V(x) + ε²Q(εx), where the bifurcation of eigenvalues from band edges is governed by a homogenized operator −∇·A∇ + Q(y), with A the inverse effective mass matrix.
- **Asymptotic expansions:** Armstrong and Venkatraman give asymptotic expansions for eigenvalues and eigenfunctions of a related periodic operator, with corrections of arbitrarily high order.

I did not find sources confirming the factorization/ground-state approach, the Allaire–Capdeboscq–Piatnitski authorship, or a specific norm-resolvent theorem for the strong-potential ε⁻² scaling in the results. A follow-up search on the Capdeboscq paper or on "ground state representation homogenization" would be needed for those.


````

### TOOL CALL Bash  2026-12-26T06:27:17

````
command:
cd /WORK; T=/TOOLS/read_paper.py
for p in 2301.05907 math/0204060 1403.4539 1111.4475; do echo "== $p"; python3 -I $T $p 2>&1 | head -8 | cut -c1-900; done; head -20 scripts/pdftxt.py; ls /TOOLS; sed -n 25,60p $T
````

### TOOL CALL WebSearch  2026-12-26T06:27:18

````
query:
Rellich theorem real analytic family self-adjoint operators compact resolvent eigenvalues eigenvectors parametrized real analytically Kato type B arXiv

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T06:27:19

````
query:
"non-degenerate" potentials dense conjecture Garrigue interacting fermions external potential degeneracy generic proof 2026 github.io OR Zenodo

mode:
standard
````

### TOOL RESULT  2026-12-26T06:27:25

````
== 2301.05907
cache file: /PAPERS/2301.05907.txt (1280 lines)
# High-energy homogenization of a multidimensional nonstationary Schr\"{o}dinger equation

arXiv:2301.05907 (fetched 2026-12-26)

## Abstract

In $L_2(\mathbb{R}^d)$, we consider an elliptic differential operator $\mathcal{A}_\varepsilon = - \operatorname{div} g(\mathbf{x}/\varepsilon) \nabla + \varepsilon^{-2} V(\mathbf{x}/\varepsilon)$, $ \varepsilon > 0$, with periodic coefficients. For the nonstationary Schrödinger equation with the Hamiltonian $\mathcal{A}_\varepsilon$, analogs of homogenization problems related to an arbitrary point of the dispersion relation of the operator $\mathcal{A}_1$ are studied (the so called high-energy homogenization). For the solutions of the Cauchy problems for these equations with special initial data, approximations in $L_2(\mathbb{R}^d)$-norm for small $\varepsilon$ are obtained.
== math/0204060
cache file: /PAPERS/math_0204060.txt (699 lines)
# Differentiable perturbation of unbounded operators

arXiv:math/0204060 (fetched 2026-12-26)

## Abstract

If $A(t)$ is a $C^{1,\al}$-curve of unbounded self-adjoint operators with compact resolvents and common domain of definition, then the eigenvalues can be parameterized $C^1$ in $t$. If $A$ is $C^\infty$ then the eigenvalues can be parameterized twice differentiable.
== 1403.4539
cache file: /PAPERS/1403.4539.txt (311 lines)
# Occam Bound on Lowest Complexity of Elements

arXiv:1403.4539 (fetched 2026-12-26)

## Abstract

The combined universal probability M(D) of strings x in sets D is close to max_{x \in D} M({x}): their ~ logs differ by at most D's information j = I(D:H) about the halting sequence H. Thus if all x have complexity K(x) > k, D carries > i bits of information on each x where i+j ~ k. Note, there are no ways (whether natural or artificial) to generate D with significant I(D:H).
== 1111.4475
cache file: /PAPERS/1111.4475.txt (2337 lines)
# Perturbation theory for normal operators

arXiv:1111.4475 (fetched 2026-12-26)

## Abstract

Let $E \ni x\mapsto A(x)$ be a $\mathscr{C}$-mapping with values unbounded normal operators with common domain of definition and compact resolvent. Here $\mathscr{C}$ stands for $C^\infty$, $C^\omega$ (real analytic), $C^{[M]}$ (Denjoy--Carleman of Beurling or Roumieu type), $C^{0,1}$ (locally Lipschitz), or $C^{k,\alpha}$. The parameter domain $E$ is either $\mathbb R$ or $\mathbb R^n$ or an infinite dimensional convenient vector space. We completely describe the $\mathscr{C}$-dependence on $x$ of the eigenvalues and the eigenvectors of $A(x)$. Thereby we extend previously known results for self-adjoint operators to normal operators, partly improve them, and show that they are best possible. For normal matrices $A(x)$ we obtain partly stronger results.
import re,zlib,sys
d=open(sys.argv[1],'rb').read();out=[]
for m in re.finditer(rb'stream\r?\n',d):
    try:s=zlib.decompressobj().decompress(d[m.end():])
    except Exception:continue
    if b'TJ' not in s:continue
    for a in re.finditer(rb'\[(.*?)\]\s*TJ',s,re.S):
        t=''
        for p in re.finditer(rb'\(((?:\\.|[^\\)])*)\)|(-?\d+\.?\d*)',a[1],re.S):
            if p[1] is not None:t+=p[1].decode('latin1')
            elif float(p[2])<-200:t+=' '
        out.append(t)
t=' '.join(out);t=''.join(c if c.isprintable() else '~' for c in t)
print(t)
[file names of the setup removed]
    text = html.unescape(re.sub(r"<[^>]+>", " ", page))
    lines = [re.sub(r"[ \t\xa0]+", " ", l).strip() for l in text.splitlines()]
    out = []
    for l in lines:
        if l or (out and out[-1]):
            out.append(l)
    return "\n".join(out)


def fetch(aid):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, re.sub(r"[^0-9A-Za-z.]", "_", aid) + ".txt")
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return path
    absp
[... 1228 more characters cut ...]
````

### TOOL RESULT  2026-12-26T06:27:30

````
Web search results for query: "Rellich theorem real analytic family self-adjoint operators compact resolvent eigenvalues eigenvectors parametrized real analytically Kato type B arXiv"

Links: [{"title":"Little Magnetic Book","url":"https://arxiv.org/pdf/1405.7912"},{"title":"On reduced basis methods for eigenvalue problems, and on its coupling with perturbation theory","url":"https://arxiv.org/pdf/2408.11924"},{"title":"Laplace-Beltrami spectrum of ellipsoids that are close to spheres and analytic perturbation theory","url":"https://arxiv.org/pdf/2102.03579"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0204060v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0204060"},{"title":"From the Dirac Operator to Wess-Zumino Models on Spatial Lattices","url":"https://arxiv.org/pdf/hep-th/0407207"},{"title":"Generic Simplicity of Spectral Edges and Applications to Homogenization","url":"https://arxiv.org/pdf/1807.00917"},{"title":"eigenvalues perturbation 20250708","url":"https://analysis.mathematik.tu-dortmund.de/storages/analysis-mathematik/r/dokumente/Kurzskripte/eigenvalues-perturbation-20250708.pdf"},{"title":"Bloch wave spectral analysis in the class of generalized Hashin-Shtrikman micro-structures","url":"https://arxiv.org/pdf/1608.07540"},{"title":"Opuscula Mathematica (Jan 2013)","url":"https://doaj.org/article/b2b85cfcb4434f90a7583c9714718bec"}]

The search turned up several arXiv papers that cover the Rellich-type result you're after, though none is a single canonical reference.

- **Kriegl and Michor (math/0204060)** is the closest match to your phrasing. It treats a real-analytic curve of unbounded self-adjoint operators with compact resolvent on a common domain, and states that the eigenvalues and eigenvectors can be arranged to be real-analytic in the parameter. It also credits Rellich's 1940 result for the basic case.
- **Little Magnetic Book (arXiv 1405.7912, Section 8.31)** gives a Kato-Rellich theorem for a family of self-adjoint operators with compact resolvents and a fixed domain. Near a parameter value, eigenvalues split into analytic curves, with analytic eigenfunctions attached.
- **Generic Simplicity of Spectral Edges (arXiv 1807.00917)** states the Kato-Rellich theorem for a self-adjoint holomorphic family of type (B), which is the setting you asked about. It names the resulting eigenvalue branches "Rellich branches."
- **Bloch wave paper (arXiv 1608.07540)** applies the type (B) Kato-Rellich theorem to get analytic eigenvalue and eigenvector branches. It cites a reference for the theorem rather than proving it.
- **Reduced basis methods paper (arXiv 2408.11924)** cites standard texts (including Reed-Simon) for Rellich's theorem on analytic eigenmodes of parameter-dependent operators.

For the precise type (B) statement, the Kato monograph (Chapter VII) is the standard reference, and the 1807.00917 and 1608.07540 papers restate it in that form.


````

### TOOL RESULT  2026-12-26T06:27:30

````
Web search results for query: ""non-degenerate" potentials dense conjecture Garrigue interacting fermions external potential degeneracy generic proof 2026 github.io OR Zenodo"

Links: [{"title":"quantum-journal.org","url":"https://quantum-journal.org/papers/q-2023-02-09-918/pdf/"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2206.12366"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2503.18440v2"},{"title":"License: CC BY-NC-SA 4.0","url":"https://arxiv.org/html/2503.18440v2"},{"title":"jyx.jyu.fi","url":"https://jyx.jyu.fi/bitstreams/[id]/download"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2503.18440v2"},{"title":"Some properties of the","url":"https://ar5iv.labs.arxiv.org/html/2012.04054"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2101.01127"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2012.04054"},{"title":"Ground state energy of dense gases of strongly interacting fermions","url":"https://arxiv.org/pdf/2402.08490"}]

I ran one search. It did not turn up a 2026 proof of a "non-degenerate potentials dense" conjecture, and nothing from Zenodo or github.io appeared.

- **Garrigue's conjecture (2020 paper):** Garrigue's paper on the potential-to-ground-state map proposes that the non-degenerate binding potentials for N+1 particles sit inside those for N particles, which he notes would make their intersection equal the N-particle set. (We naturally conjecture that V(0)N+1,∂ ⊂ V(0)N,∂ for any N > 1 and any interaction w > 0.) This is the conjecture most directly relevant to your query, though the result I found states it, not a density-based version.
- **Penz et al. (arXiv 2206.12366):** This paper addresses a related conjecture about degeneracy regions and the failure of the Hohenberg–Kohn theorem. Its authors say this conjecture will be proven here (Section VI). It is a proof of a conjecture in the Ullrich–Kohn/Garrigue line of work, but the search snippets don't show whether it matches your "dense" wording.
- **Corso (arXiv 2503.18440, revised March 2026):** This paper proves that the ground state of interacting one-dimensional fermions is non-degenerate under local boundary conditions. It is a proof of non-degeneracy, not a density result, and it applies only in one dimension.

The snippets are partial, so I could not confirm the exact statement of any conjecture or whether a "dense" version has been proven. Searching the arXiv listing for Garrigue's 2020 paper or the Penz et al. paper directly would be the next step.


````

### TOOL CALL Bash  2026-12-26T06:27:36

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 1807.00917 --grep "type (B)" | head -12 | cut -c1-700; echo; python3 -I $T 1807.00917 --grep "ellich" | head -8 | cut -c1-600
echo ==; python3 -I $T 1405.7912 --grep "Rellich" | head -8 | cut -c1-600
echo ==; python3 -I $T 2301.05907 --grep "effective" | head -8 | cut -c1-500; python3 -I $T 2301.05907 --grep "factoriz" | head -5 | cut -c1-600
echo ==; python3 -I $T 2503.18440 --grep "dense" | cut -c1-500 | head
python3 -I $T math/0204060 --grep "analytic" | head -8 | cut -c1-500
````

### TOOL CALL WebFetch  2026-12-26T06:27:36

````
url:
https://arxiv.org/abs/2503.18440v2

prompt:
Give the abstract, version history with dates, and any mention of generic non-degeneracy, density of potentials, excited states or higher dimensions.
````

### TOOL RESULT  2026-12-26T06:27:50

````
296: We shall make use of the following theorem which asserts the existence of a sequence of eigenpairs associated with a selfadjoint holomorphic family of type $(B)$, analytic in $\tau\in(-\sigma_{0},\sigma_{0})$. The proof of this theorem dates back to Rellich, hence we shall call these eigenvalue bran
  300: (Kato-Rellich) Let $\mathcal{A}(\eta_{0})(\tau)$ be a selfadjoint holomorphic family of type $(B)$, defined for $\tau\in R$ where $R=\{z\in\mathbb{C}:|\operatorname{Re}({z})|<\sigma_{0},|\operatorname{Im}({z})|<\sigma_{0}\}$ and $\sigma_{0}\coloneqq\frac{\alpha}{2d||B||_{L^{\infty}}}$. Let $\mathcal
  322: By Kato-Rellich Theorem, an eigenvalue $\lambda(\eta_{0})$ of $\mathcal{F}(0)$ of multiplicity $h$, splits into $h$ analytic functions $(\lambda_{m}(\tau;\eta_{0}))_{m=1}^{h}$. Further, the corresponding eigenfunctions $(u_{m}(\tau;\eta_{0}))_{m=1}^{h}$ are also analytic. Let the $h$ eigenvalues and
  406: Let $A\in P_{n}$. Given $\epsilon>0$, we want to find $A^{\prime}\in P_{n+1}$ such that $||A-A^{\prime}||_{L^{\infty}}<\epsilon$. We shall construct $A^{\prime}$ in the form $A^{\prime}=A+\tau B$, where $B$ is a symmetric matrix with $L^{\infty}_{\sharp}(Y,\mathbb{R})$-entries and $\tau\in\mathbb{R}
 1560: Hence, by Kato-Rellich Theorem, there exists a complete orthonormal set of eigenvectors associated with the operator family $\mathbb{A}(\eta_{0})(\tau)$ which are analytic for the whole interval $-\sigma_{0}<\tau<\sigma_{0}$.
 1854: F. Rellich.
==
 5028: ##### 8.5.1. Kato-Rellich’s theorem
14601: F. Rellich .
==
   21: Keywords: periodic differential operators, Schrödinger-type equations, spectral bands, homogenization, effective operator, operator error estimates.
   53: The operator $\widehat{\mathcal{A}}^{\mathrm{hom}}=-\operatorname{div}g^{0}\nabla$ is called the effective operator for $\widehat{\mathcal{A}}_{\varepsilon}$. The matrix $g^{0}$ is determined by a well-known procedure (see., e.g., [ 1 , Chapter 2, § 3] , [ 4 , Chapter 3, § 1] ) that requires solving
  135: satisfying the normalization condition $\|\omega\|_{L_{2}(\Omega)}^{2}=|\Omega|$, and $\widehat{\mathcal{A}}^{\mathrm{hom}}$ is the effective operator for operator ( 0.1 ) with the matrix $g(\mathbf{x})=\check{g}(\mathbf{x})\omega^{2}(\mathbf{x})$.
  138: It turns out that the behavior of the resolvent $(\widehat{\mathcal{A}}+\varepsilon^{2}I)^{-1}$ can be described in terms of the threshold characteristics of $\widehat{\mathcal{A}}$ at the edge of the spectrum, i.e., it is sufficient to know the spectral decomposition of $\widehat{\mathcal{A}}$ only
  152: For a nonstationary Schrödinger equation results of this kind are called effective mass theorems (see, e.g., the course [ 27 ] and references therein). In the paper [ 28 ] , homogenization of the Cauchy problem for a nonstationary Schrödinger equation with well-prepared initial data concentrating on
  153: In [ 29 ] , the effective mass approximation and the $k\cdot p$ multi-band models, well known in solid-state physics, were discussed. Such homogenization asymptotics were investigated by using the envelope-function decomposition. These models were proved to be close (in the strong sense) to the exac
  170: Here $A_{\sigma}^{\mathrm{hom}}=-b_{\sigma}\frac{d^{2}}{dx^{2}}$ is the corresponding effective operator, $b_{\sigma}>0$ is the coefficient in the asymptotics of the band function $E(k)$ corresponding to the
  204: Here $u_{0}$ and $v_{0}$ are the solutions of the effective problems
  236: The paper consists of Introduction and four more sections. In Sec. 1 , a precise definition of the operator $\mathcal{A}$ is given, its factorization is described. Next, in Sec. 2 , we describe a spectral expansion of the operator $\mathcal{A}$ (partial diagonalization via the Gelfand transformation
  298: Adding an appropriate constant to $V$, we assume that $\inf\spec\mathcal{A}=0$. Under this assumption the operator $\mathcal{A}$ admits a convenient factorization (see, e.g., [ 41 ] , [ 4 , Ch. 6, Se
[... 1525 more characters cut ...]
````

### TOOL RESULT  2026-12-26T06:27:56

````
**Abstract (paraphrased):** The paper studies many-electron Schrödinger operators on a one-dimensional interval [0,1] with interaction and external potentials drawn from a broad class of distributions. It shows that the ground state for fermions with local boundary conditions is non-degenerate and nonvanishing on a set of positive measure. Periodic or anti-periodic boundary conditions give the same result for odd or even particle numbers, respectively. The author states this is new even for regular potentials. Applications include eigenvalue inequalities, strong unique continuation for eigenfunctions of one-dimensional single-particle operators, and strict inequalities between the lowest eigenvalues of different self-adjoint realizations of the many-body operator.

**Version history:**
- **v1:** Submitted Mon, 24 Mar 2025 (105 KB)
- **v2:** Revised Mon, 23 Mar 2026 (103 KB). The listing says it is a revised version "to appear in Annales Henri Poincaré."

**Other topics you asked about:**
- **Generic non-degeneracy:** Not mentioned. The page claims non-degeneracy of the ground state for the stated class of potentials, not for generic potentials.
- **Density of potentials:** Not mentioned. The page only says the potentials belong to "a large class of distributions."
- **Excited states:** Not explicitly addressed. The abstract focuses on the ground state and the lowest eigenvalues.
- **Higher dimensions:** Not mentioned. The title and setting are explicitly one-dimensional.
````

### TOOL CALL Bash  2026-12-26T06:29:19

````
command:
cd /WORK; mkdir -p out/runs; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the density theorem (one-body potentials make every discrete level simple).

Run:  python3 -I verify.py        (from inside out/, one core, a few minutes)

The theorem is proved in proof.md.  This program checks the exact identities that the
proof uses (symbolically or in rational arithmetic) and tests every analytic lemma on
concrete interacting systems with a direct discretisation that does not use the proof.
Floating point results are tests, not parts of the proof.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys, time, random, itertools
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from scipy.optimize import brentq
import sympy as sy

T0 = time.time()
OK = {}


def sub(claim, name, good, info=""):
    OK.setdefault(claim, []).append(bool(good))
    print("  [%d] %-66s %s %s" % (claim, name, "ok" if good else "FAILED", info), flush=True)


def tau(lam):
    return (1 - lam ** 2) ** 1.5 / (1 + lam ** 2 / 2)


# ------------------------------------------------------------------ discretisation
def lap1(n, h):
    """-d^2/dx^2 with Dirichlet conditions on n interior points."""
    return sp.diags([-np.ones(n - 1), 2 * np.ones(n), -np.ones(n - 1)], [-1, 0, 1]) / h ** 2


def antisym(n):
    """Isometry from pairs i<j to antisymmetric grid functions on n x n."""
    i, j = np.triu_indices(n, 1)
    m = len(i)
    c = np.arange(m)
    d = np.full(m, 1 / np.sqrt(2))
    return sp.csr_matrix((np.r_[d, -d], (np.r_[i * n + j, j * n + i], np.r_[c, c])), shape=(n * n, m))


class Two:
    """Two spinless fermions on (0,1): kin*T + v(x1)+v(x2) + amp*w(x1-x2)."""

    def __init__(self, n):
        self.n, self.h = n, 1.0 / (n + 1)
        self.x = self.h * np.arange(1, n + 1)
        self.S = antisym(n)
        I = sp.identity(n)
        K = lap1(n, self.h)
        self.K = (self.S.T @ (sp.kron(K, I) + sp.kron(I, K)) @ self.S).tocsc()
        i, j = np.triu_indices(n, 1)
        self.i, self.j = i, j
        r = np.abs(self.x[i] - self.x[j])
        self.w = np.exp(-r) / np.sqrt(r)          # singular, in L^1, not bounded

    def ham(self, kin, v, amp):
        return (kin * self.K + sp.diags(v[self.i] + v[self.j] + amp * self.w)).tocsc()

    def eig(self, kin, v, amp, k, sigma):
        e, f = sla.eigsh(self.ham(kin, v, amp), k=k, sigma=sigma, which="LM")
        o = np.argsort(e)
        return e[o], f[:, o]

    def density(self, a, b):
        """transition density int a(x,y) b(x,y) dy (grid weights, sums to 2<a,b>)"""
        r = np.zeros(self.n)
        np.add.at(r, self.i, a * b)
        np.add.at(r, self.j, a * b)
        return r


def osc(x, h, eps, lam):
    """Oscillating potential phi''/phi for phi = 1 + lam cos(2 pi x/eps), second difference
    instead of second derivative so that phi is an exact zero mode on the grid."""
    p = lambda y: 1 + lam * np.cos(2 * np.pi * y / eps)
    return (p(x + h) - 2 * p(x) + p(x - h)) / h ** 2 / p(x)


# ================================================================== claim 2
def claim2():
    print("Claim 2: effective kinetic energy from bounded oscillating potentials")
    y, L, xi = sy.symbols("y lambda xi", real=True)
    # exact integrals over one period, by the residue-free route: series in lambda compared with closed form
    order = 12
    ser = sum((-1) ** k * (k + 1) * L ** k * (sy.binomial(k, k // 2) / sy.Integer(2) ** k if k % 2 == 0 else 0)
              for k in range(order + 1))          # mean of (1+L cos)^(-2)
    closed = sy.series((1 - L ** 2) ** sy.Rational(-3, 2), L, 0, order + 1).removeO()
    sub(2, "mean of (1+lam cos)^-2 equals (1-lam^2)^(-3/2) (series to order 12)", sy.expand(ser - closed) == 0)
    t = np.arange(4096) / 4096
    bad = 0.0
    for lam in (0.1, 0.5, 0.8, 0.9):
        p = (1 + lam * np.cos(2 * np.pi * t)) / np.sqrt(1 + lam ** 2 / 2)
        bad = max(bad, abs((p ** 2).mean() - 1), abs((p ** -2).mean() * tau(lam) - 1))
    sub(2, "normalisation 1 and harmonic mean tau(lam) by quadrature", bad < 1e-12, "max error %.1e" % bad)
    # ground state substitution: |(p f)'|^2 + (p''/p)(p f)^2 = p^2 f'^2 + (p p' f^2)'
    p, f = sy.Function("p")(y), sy.Function("f")(y)
    e = sy.diff(p * f, y) ** 2 + sy.diff(p, y, 2) / p * (p * f) ** 2 - p ** 2 * sy.diff(f, y) ** 2 \
        - sy.diff(p * sy.diff(p, y) * f ** 2, y)
    sub(2, "ground state substitution identity (symbolic)", sy.simplify(e) == 0)
    # corrector: p^2 (1+chi')^2 has mean tau, and p^2 (1+chi') is the constant tau
    kap = sy.Symbol("tau") / p ** 2
    sub(2, "flux p^2*(tau/p^2) is constant (symbolic)", sy.diff(sy.simplify(p ** 2 * kap), y) == 0)

    # interacting test, N = 2, singular w, plain Schroedinger operator with the oscillating potential
    amp, lam = 6.0, 0.6
    res = {}
    for m in (4, 8, 16):                           # eps = 1/m, 32 grid steps per period
        S = Two(32 * m - 1)
        v = 30 * np.sin(2 * np.pi * S.x) + 20 * S.x
        en, _ = S.eig(1.0, v + osc(S.x, S.h, 1.0 / m, lam), amp, 4, 0.0)
        ref, _ = S.eig(tau(lam), v, amp, 4, 0.0)
        base, _ = S.eig(1.0, v, amp, 4, 0.0)
        # tau of the discrete cell problem (harmonic mean of products on edges)
        z = np.arange(32) / 32
        q = lambda s: 1 + lam * np.cos(2 * np.pi * s)
        td = 1 / np.mean(1 / (q(z) * q(z + 1 / 32))) / np.mean(q(z) ** 2)
        refd, _ = S.eig(td, v, amp, 4, 0.0)
        res[m] = (np.max(np.abs(en - refd) / np.abs(refd)), np.max(np.abs(en - ref) / np.abs(ref)),
                  np.min(np.abs(en - base) / np.abs(base)))
        print("      eps=1/%-3d relative error of E_0..E_3 against tau*T+v+W: %.2e (cell tau %.5f), %.2e (tau %.5f)"
              % (m, res[m][0], td, res[m][1], tau(lam)))
    sub(2, "E_j -> E_j(tau T+v+W), N=2, singular w", res[16][0] < 0.02 and res[16][0] < res[4][0] / 4 and res[16][1] < 0.02)
    sub(2, "negative control: tau=1 (no effective mass) is rejected", res[16][2] > 0.1, "misfit %.2f" % res[16][2])

    # d = 2, N = 1: the effective matrix is tau times the identity
    m, k = 8, 16
    n = m * k - 1
    h = 1.0 / (n + 1)
    x = h * np.arange(1, n + 1)
    I, K = sp.identity(n), lap1(n, h)
    X, Y = np.meshgrid(x, x, indexing="ij")
    V = 40 * (np.sin(3 * X + 5 * X * Y) + X * Y).ravel()
    u = osc(x, h, 1.0 / m, lam)
    U = np.add.outer(u, u).ravel()
    K2 = sp.kron(K, I) + sp.kron(I, K)
    z = np.arange(k) / k
    q = lambda s: 1 + lam * np.cos(2 * np.pi * s)
    td = 1 / np.mean(1 / (q(z) * q(z + 1 / k))) / np.mean(q(z) ** 2)
    a = np.sort(sla.eigsh((K2 + sp.diags(V + U)).tocsc(), k=4, sigma=0, which="LM")[0])
    b = np.sort(sla.eigsh((td * K2 + sp.diags(V)).tocsc(), k=4, sigma=0, which="LM")[0])
    err = np.max(np.abs(a - b) / np.abs(b))
    sub(2, "E_j -> E_j(tau T+v), d=2, N=1", err < 0.03, "relative error %.1e" % err)


# ================================================================== claim 4
def claim4():
    print("Claim 4: rational independence type statement for one-body levels")
    x, X, lam = sy.symbols("x xi lambda", real=True)
    v, b = sy.Function("v")(x), sy.Function("b")(x)
    A = lambda g: -sy.diff(g, x, 2) + (v - lam) * g
    B = [b]
    B.append(2 * sy.I * sy.diff(B[0], x))
    for _ in range(3):
        B.append(sy.expand(2 * sy.I * sy.diff(B[-1], x) - A(B[-2])))
    tot = sum(B[k] * X ** (-2 - k) for k in range(5))
    r = sy.expand(X ** 2 * tot - 2 * sy.I * X * sy.diff(tot, x) + A(tot) - b)
    powers = [sy.simplify(r.coeff(X, -k)) for k in range(0, 5)]
    sub(4, "expansion of the resolvent on exp(i xi x) b: residual O(|xi|^-5)", all(p == 0 for p in powers))
    chi, f = sy.Function("chi")(x), sy.Function("f")(x)
    f2 = (v - lam) * f
    e = (-sy.diff(chi * f, x, 2) + (v - lam) * chi * f).subs(sy.diff(f, x, 2), f2)
    e = sy.simplify(chi * f * e - sy.diff(chi, x) ** 2 * f ** 2 + sy.diff(chi * sy.diff(chi, x) * f ** 2, x))
    sub(4, "chi f (h-lam)(chi f) = |chi'|^2 f^2 + divergence", sy.simplify(e) == 0)
    e = sy.diff(f ** 2, x, 2) / 2 - sy.diff(f, x) ** 2 - f * sy.diff(f, x, 2)
    sub(4, "half Laplacian of f^2 = |f'|^2 + (v-lam) f^2", sy.simplify(e) == 0)
    # exact Vandermonde step
    rnd = random.Random(5)
    good = True
    for _ in range(50):
        n = rnd.randint(2, 6)
        nodes = rnd.sample([Fr(a, b) for a in range(-20, 21) for b in (1, 3, 7)], n)
        nodes = list(dict.fromkeys(nodes))
        M = sy.Matrix(len(nodes), len(nodes), lambda i, j: sy.Rational(nodes[j].numerator, nodes[j].denominator) ** i)
        good &= M.det() != 0
    M = sy.Matrix(3, 3, lambda i, j: sy.Integer([2, 5, 2][j]) ** i)
    sub(4, "Vandermonde invertible for distinct levels, singular for repeated ones", good and M.det() == 0)

    # numerical second variation on (0,1) in a sine basis
    P, nq = 500, 6000
    xx = (np.arange(nq) + 0.5) / nq
    Phi = np.sqrt(2) * np.sin(np.pi * np.outer(np.arange(1, P + 1), xx))
    vf = 40 * np.sin(4 * xx) + 25 * np.cos(9 * xx ** 2)
    H = np.diag((np.pi * np.arange(1, P + 1)) ** 2) + (Phi * vf) @ Phi.T / nq
    E, C = np.linalg.eigh(H)
    t = np.clip((xx - 0.2) / 0.55, 1e-9, 1 - 1e-9)
    ch = np.exp(4 - 1 / (t * (1 - t))) * ((xx > 0.2) & (xx < 0.75))
    dch = np.gradient(ch, xx)
    worst = []
    for i in (0, 2, 4):
        fi = C[:, i] @ Phi
        g = ch * fi
        dg = np.gradient(g, xx)
        for q in (60 * np.pi, 120 * np.pi):
            c = C.T @ (Phi @ (np.cos(q * xx) * g) / nq)
            d = E - E[i]
            d[i] = np.inf
            Q = np.sum(c ** 2 / d)
            lead = 0.5 * np.mean(g ** 2) / q ** 2
            nxt = 0.5 * (4 * np.mean(dg ** 2) - np.mean((dch * fi) ** 2)) / q ** 4
            worst.append(((Q - lead) / nxt, q))
    r1 = max(abs(a - 1) for a, q in worst if q < 200)
    r2 = max(abs(a - 1) for a, q in worst if q > 200)
    sub(4, "second variation: order |xi|^-4 term 4|(chi f)'|^2-|chi' f|^2", r2 < 0.03 and r2 < 0.5 * r1,
        "ratio-1: %.3f, %.3f" % (r1, r2))
    # N-subset sums: degenerate for v=0 (1^2+8^2=4^2+7^2), distinct after a small smooth potential
    sq = [k * k for k in range(1, 13)]
    s0 = sorted(a + b for a, b in itertools.combinations(sq, 2))
    dup = sum(1 for a, b in zip(s0, s0[1:]) if a == b)
    H1 = np.diag((np.pi * np.arange(1, P + 1)) ** 2) + (Phi * (0.01 * vf)) @ Phi.T / nq
    e1 = np.linalg.eigvalsh(H1)[:12]
    s1 = sorted(a + b for a, b in itertools.combinations(e1, 2))
    gap = min(b - a for a, b in zip(s1, s1[1:]))
    sub(4, "two-body sums coincide for v=0 and separate for a small v", dup > 0 and gap > 1e-6,
        "%d coincidences, then min gap %.1e" % (dup, gap))


# ================================================================== claims 1, 3, 5
def charpoly_disc(A):
    z = sy.Symbol("z")
    return sy.discriminant(A.charpoly(z).as_expr(), z)


def claim135():
    print("Claims 1, 3, 5: an interacting degenerate level, tested directly (d=1, N=2, singular w)")
    S = Two(159)
    x = S.x
    # reflection sectors
    n = S.n
    idx = -np.ones((n, n), int)
    idx[S.i, S.j] = np.arange(len(S.i))
    refl = idx[n - 1 - S.j, n - 1 - S.i]          # psi(1-x,1-y) = -psi(1-y,1-x) up to sign
    zero = np.zeros(n)

    def gap(amp, full=False):
        e, f = S.eig(1.0, zero, amp, 9, 60.0)
        par = np.array([np.sign(np.dot(f[:, a], f[refl, a])) for a in range(9)])
        ov = np.array([abs(np.dot(f[:, a], f[refl, a])) for a in range(9)])
        # levels number 5 and 6 (from 0): the ones that start as (3,4) and (1,5)
        return (e, f, par, ov) if full else (e, par)

    def signed(amp):
        e, par = gap(amp)
        a = [k for k in (5, 6)]
        p = {par[k]: e[k] for k in a}
        return p[1.0] - p[-1.0] if len(p) == 2 else np.nan
    grid = np.linspace(0.5, 24, 13)
    val = [signed(a) for a in grid]
    br = [(grid[i], grid[i + 1]) for i in range(12) if val[i] * val[i + 1] < 0]
    if not br:
        print("      no crossing found", val)
        for c in (1, 3, 5):
            sub(c, "test system", False)
        return
    amp = brentq(signed, *br[0], xtol=1e-12, rtol=1e-14)
    e, f, par, ov = gap(amp, True)
    k = 5
    sub(1, "found w=a*exp(-r)/sqrt(r) with E_5=E_6 for v=0 (interacting, N=2)",
        abs(e[6] - e[5]) < 1e-7 and e[5] - e[4] > 1 and e[7] - e[6] > 1,
        "a=%.6f, E_5=%.5f, gap %.1e" % (amp, e[5], e[6] - e[5]))
    # Claim 1: a potential of small norm makes the level simple
    small = 1e-2 * np.cos(3 * x)
    e1, _ = S.eig(1.0, small, amp, 9, 60.0)
    sub(1, "a potential of sup norm 0.01 makes E_5 and E_6 simple", e1[6] - e1[5] > 1e-5 and e1[5] - e1[4] > 1,
        "gap %.2e" % (e1[6] - e1[5]))
    # Claim 3: variable coupling through the effective mass
    S2 = Two(191)
    a2 = None
    lam = 0.5
    m = 12
    z = np.arange(16) / 16
    q = lambda s: 1 + lam * np.cos(2 * np.pi * s)
    td = 1 / np.mean(1 / (q(z) * q(z + 1 / 16))) / np.mean(q(z) ** 2)
    zero2 = np.zeros(S2.n)
    eb, _ = S2.eig(1.0, zero2, amp, 9, 60.0)
    eo, _ = S2.eig(1.0, osc(S2.x, S2.h, 1.0 / m, lam), amp, 9, 40.0)
    et, _ = S2.eig(td, zero2, amp, 9, 40.0)
    es, _ = S2.eig(1.0, zero2, amp / td, 9, 60.0)
    sub(3, "tau T + a W = tau (T + (a/tau) W): levels agree", np.max(np.abs(et[:7] - td * es[:7])) < 1e-6)
    g0, g1, g2 = eb[6] - eb[5], eo[6] - eo[5], et[6] - et[5]
    sub(3, "oscillating potential moves the coupling and splits the pair as predicted",
        g2 > 5 * g0 and abs(g1 - g2) < 0.25 * g2, "gap %.4f before, %.4f with u, %.4f predicted" % (g0, g1, g2))
    # Claim 3: persistence of exact degeneracy along analytic paths, exact arithmetic
    t = sy.Symbol("t")
    rnd = random.Random(11)
    R = lambda: rnd.randint(-3, 3)
    a = sy.Matrix([[R() + R() * t + R() * t ** 2]])
    A2 = sy.Matrix(2, 2, lambda i, j: 0)
    p, r, s = [R() + R() * t for _ in range(3)]
    A2 = sy.Matrix([[p, r], [r, s]])
    M = sy.diag(A2, A2)                            # exactly doubled spectrum on the whole path
    M2 = sy.diag(A2, A2 + sy.Matrix([[t ** 3, 0], [0, 0]]))   # doubled only at t=0
    d1, d2 = charpoly_disc(M), sy.expand(charpoly_disc(M2))
    sub(3, "discriminant: identically 0 for a persistent pair, nonzero polynomial otherwise",
        sy.expand(d1) == 0 and d2 != 0 and d2.subs(t, 0) == 0)
    # Claim 5: order at which the degeneracy is broken along a line
    A, B = f[:, 5], f[:, 6]
    if par[5] == par[6] or min(ov[5], ov[6]) < 0.999:      # rotate to reflection sectors
        s_ = A[refl]
        o1 = A + s_
        o2 = A - s_
        A, B = o1 / np.linalg.norm(o1), o2 / np.linalg.norm(o2)
    dr = S.density(A, A) - S.density(B, B)
    even = lambda g: (g(x) + g(1 - x)) / 2
    u1, u2 = even(lambda y: np.cos(3 * y)), even(lambda y: np.cos(8 * y))
    u = u1 * np.dot(dr, u2) - u2 * np.dot(dr, u1)
    u /= np.max(np.abs(u))
    first = abs(np.dot(dr, u))
    gs = []
    for tt in (2.0, 4.0):
        ee, ff = S.eig(1.0, tt * u, amp, 9, 60.0)
        gs.append(ee[6] - ee[5])
    rate = np.log2(gs[1] / gs[0])
    sub(5, "a direction with zero first-order splitting splits at second order", first < 1e-8 and abs(rate - 2) < 0.3
        and gs[0] > 1e-5, "first order %.0e, gaps %.2e %.2e, exponent %.2f" % (first, gs[0], gs[1], rate))
    gl = []
    for tt in (0.05, 0.1):
        ee, _ = S.eig(1.0, tt * np.cos(3 * x), amp, 9, 60.0)
        gl.append(ee[6] - ee[5])
    sub(5, "a generic direction splits at first order", abs(np.log2(gl[1] / gl[0]) - 1) < 0.1, "exponent %.2f" % np.log2(gl[1] / gl[0]))


def main():
    claim2()
    claim4()
    claim135()
    text = {
        1: "density theorem: proof.md Sections 1 to 6, tested here on an interacting pair",
        2: "effective kinetic energy lemma: identities exact, limit tested for N=2 with singular w",
        3: "transfer to the non-interacting operator: proof.md Section 5, mechanism tested",
        4: "one-body lemma: identities exact, second variation tested",
        5: "corollaries: proof.md Section 7, breaking order tested",
    }
    print()
    bad = False
    for c in sorted(text):
        good = bool(OK.get(c)) and all(OK[c])
        bad |= not good
        print("CLAIM %d: %s  (%s)" % (c, "PASS" if good else "FAIL", text[c]))
    print("time %.0f s" % (time.time() - T0))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
E
cd out; time python3 -I verify.py > runs/v1.log 2>&1; tail -50 runs/v1.log | cut -c1-220
````

### TOOL RESULT  2026-12-26T06:29:27

````
real	0m8.361s
user	0m7.679s
sys	0m0.676s
Claim 2: effective kinetic energy from bounded oscillating potentials
  [2] mean of (1+lam cos)^-2 equals (1-lam^2)^(-3/2) (series to order 12) ok 
  [2] normalisation 1 and harmonic mean tau(lam) by quadrature           ok max error 3.3e-16
  [2] ground state substitution identity (symbolic)                      ok 
  [2] flux p^2*(tau/p^2) is constant (symbolic)                          ok 
      eps=1/4   relative error of E_0..E_3 against tau*T+v+W: 4.30e+00 (cell tau 0.43624), 4.32e+00 (tau 0.43390)
      eps=1/8   relative error of E_0..E_3 against tau*T+v+W: 1.09e-01 (cell tau 0.43624), 1.04e-01 (tau 0.43390)
      eps=1/16  relative error of E_0..E_3 against tau*T+v+W: 2.58e-02 (cell tau 0.43624), 2.13e-02 (tau 0.43390)
  [2] E_j -> E_j(tau T+v+W), N=2, singular w                             FAILED 
  [2] negative control: tau=1 (no effective mass) is rejected            ok misfit 0.43
  [2] E_j -> E_j(tau T+v), d=2, N=1                                      FAILED relative error 7.2e-02
Claim 4: rational independence type statement for one-body levels
  [4] expansion of the resolvent on exp(i xi x) b: residual O(|xi|^-5)   ok 
  [4] chi f (h-lam)(chi f) = |chi'|^2 f^2 + divergence                   ok 
  [4] half Laplacian of f^2 = |f'|^2 + (v-lam) f^2                       ok 
  [4] Vandermonde invertible for distinct levels, singular for repeated ones ok 
  [4] second variation: order |xi|^-4 term 4|(chi f)'|^2-|chi' f|^2      ok ratio-1: 0.044, 0.010
  [4] two-body sums coincide for v=0 and separate for a small v          ok 5 coincidences, then min gap 2.0e-02
Claims 1, 3, 5: an interacting degenerate level, tested directly (d=1, N=2, singular w)
      no crossing found [np.float64(-9.964850863930167), np.float64(-10.696678407967795), np.float64(-11.428126109303065), np.float64(-12.158649279521711), np.float64(-12.887744528020391), np.float64(-13.614947270840332)
  [1] test system                                                        FAILED 
  [3] test system                                                        FAILED 
  [5] test system                                                        FAILED 

CLAIM 1: FAIL  (density theorem: proof.md Sections 1 to 6, tested here on an interacting pair)
CLAIM 2: FAIL  (effective kinetic energy lemma: identities exact, limit tested for N=2 with singular w)
CLAIM 3: FAIL  (transfer to the non-interacting operator: proof.md Section 5, mechanism tested)
CLAIM 4: PASS  (one-body lemma: identities exact, second variation tested)
CLAIM 5: FAIL  (corollaries: proof.md Section 7, breaking order tested)
time 8 s
````

## ASSISTANT  2026-12-26T06:29:35

Homogenisation converges at the expected O(ε²) rate, and my grids were simply too coarse for the tolerance I set. The crossing search has to tune an even potential instead of the coupling strength.

### TOOL CALL Bash  2026-12-26T06:29:37

````
command:
cd /WORK/out; cat > ../runs/scan.py <<'E'
import sys,importlib.util
s=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
import numpy as np
S=v.Two(159);n=S.n
idx=-np.ones((n,n),int);idx[S.i,S.j]=np.arange(len(S.i));refl=idx[n-1-S.j,n-1-S.i]
for name,g in (("cos2",lambda x:np.cos(2*np.pi*x)),("cos4",lambda x:np.cos(4*np.pi*x)),("cos6",lambda x:np.cos(6*np.pi*x))):
  for c in (-60,-40,-20,0,20,40,60):
    e,f=S.eig(1.0,c*g(S.x),6.0,8,20.0)
    p=[int(round(np.dot(f[:,a],f[refl,a]))) for a in range(8)]
    print(name,c,np.round(e,1),p)
E
python3 -I ../runs/scan.py $PWD/verify.py
````

### TOOL RESULT  2026-12-26T06:29:39

````
cos2 -60 [ 62.1 131.3 138.5 194.6 201.5 267.  282.9 289.9] [1, -1, 1, 1, -1, 1, -1, 1]
cos2 -40 [ 65.5 124.6 136.8 192.  204.  259.9 280.8 292.9] [1, -1, 1, 1, -1, 1, -1, 1]
cos2 -20 [ 63.6 116.7 136.1 186.1 205.6 255.8 275.2 294.8] [1, -1, 1, 1, -1, 1, -1, 1]
cos2 0 [ 56.7 107.5 136.  177.3 206.1 254.6 266.6 295.5] [1, -1, 1, 1, -1, 1, -1, 1]
cos2 20 [ 45.5  97.  135.6 166.6 205.7 255.3 255.7 295. ] [1, -1, 1, 1, -1, 1, -1, 1]
cos2 40 [ 30.8  85.3 134.1 154.8 204.2 243.6 257.1 293.2] [1, -1, 1, 1, -1, -1, 1, 1]
cos2 60 [ 13.4  72.4 131.1 142.3 201.8 230.6 259.3 290.3] [1, -1, 1, 1, -1, -1, 1, 1]
cos4 -60 [ 71.6 100.9 162.2 168.7 230.7 255.6 259.6 324.4] [1, -1, 1, 1, -1, -1, 1, 1]
cos4 -40 [ 70.1 104.5 157.1 170.3 223.6 257.1 261.4 315. ] [1, -1, 1, 1, -1, 1, -1, 1]
cos4 -20 [ 65.3 106.7 146.  175.6 215.4 255.2 265.3 305.4] [1, -1, 1, 1, -1, 1, -1, 1]
cos4 0 [ 56.7 107.5 136.  177.3 206.1 254.6 266.6 295.5] [1, -1, 1, 1, -1, 1, -1, 1]
cos4 20 [ 44.1 106.9 127.2 175.4 195.7 255.4 265.1 285.5] [1, -1, 1, 1, -1, 1, -1, 1]
cos4 40 [ 28.1 105.  119.5 170.  184.4 257.4 261.  275.4] [1, -1, 1, 1, -1, 1, -1, 1]
cos4 60 [  9.2 101.6 112.1 161.9 172.1 255.1 260.  265.3] [1, -1, 1, 1, -1, -1, 1, 1]
cos6 -60 [ 42.8 130.9 157.1 177.4 203.6 263.7 287.9 289.9] [1, -1, 1, 1, -1, -1, 1, 1]
cos6 -40 [ 50.5 124.6 152.3 177.3 205.  265.3 275.9 293. ] [1, -1, 1, 1, -1, -1, 1, 1]
cos6 -20 [ 55.2 116.8 145.3 177.3 205.9 264.7 266.3 294.9] [1, -1, 1, 1, -1, 1, -1, 1]
cos6 0 [ 56.7 107.5 136.  177.3 206.1 254.6 266.6 295.5] [1, -1, 1, 1, -1, 1, -1, 1]
cos6 20 [ 54.9  96.6 124.4 177.6 205.8 245.6 266.3 294.8] [1, -1, 1, 1, -1, 1, -1, 1]
cos6 40 [ 49.9  84.2 110.6 178.  204.9 237.7 265.3 292.8] [1, -1, 1, 1, -1, 1, -1, 1]
cos6 60 [ 42.   70.3  94.9 178.4 203.5 230.6 263.7 289.6] [1, -1, 1, 1, -1, 1, -1, 1]
````

### TOOL CALL Bash  2026-12-26T06:29:57

````
command:
cd /WORK/out; cat > ../runs/patch.py <<'E'
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("for m in (4, 8, 16):                           # eps = 1/m, 32 grid steps per period\n        S = Two(32 * m - 1)",
  "for m in (8, 16, 32):                          # eps = 1/m, 16 grid steps per period\n        S = Two(16 * m - 1)")
r("z = np.arange(32) / 32\n","z = np.arange(16) / 16\n")
r("td = 1 / np.mean(1 / (q(z) * q(z + 1 / 32)))","td = 1 / np.mean(1 / (q(z) * q(z + 1 / 16)))")
r("res[16][0] < 0.02 and res[16][0] < res[4][0] / 4 and res[16][1] < 0.02","res[32][0] < 0.01 and res[8][0] > 3 * res[16][0] > 9 * res[32][0]")
r('rejected", res[16][2] > 0.1, "misfit %.2f" % res[16][2]','rejected", res[32][2] > 0.1, "misfit %.2f" % res[32][2]')
r("m, k = 8, 16","m, k = 16, 16")
r("S = Two(159)","S = Two(383)")
i=s.index("    zero = np.zeros(n)\n"); j=s.index("    e, f, par, ov = gap(amp, True)")
s=s[:i]+'''    amp = 6.0

    def gap(c, full=False):
        e, f = S.eig(1.0, c * np.cos(2 * np.pi * x), amp, 9, 60.0)
        ov = np.array([np.dot(f[:, a], f[refl, a]) for a in range(9)])
        return (e, f, np.sign(ov), abs(ov)) if full else (e, np.sign(ov))

    def signed(c):                                 # difference of the levels 5 and 6, by reflection sector
        e, par = gap(c)
        p = {par[a]: e[a] for a in (5, 6)}
        return p[1.0] - p[-1.0]
    cc = brentq(signed, 10.0, 35.0, xtol=1e-10, rtol=1e-13)
    v0 = cc * np.cos(2 * np.pi * x)
'''+s[j:]
r("gap(amp, True)","gap(cc, True)")
r("    k = 5\n","")
r('"found w=a*exp(-r)/sqrt(r) with E_5=E_6 for v=0 (interacting, N=2)"','"w=6 exp(-r)/sqrt(r), v0=c cos(2 pi x): found c with E_5=E_6"')
r('"a=%.6f, E_5=%.5f, gap %.1e" % (amp,','"c=%.6f, E_5=%.5f, gap %.1e" % (cc,')
r("S.eig(1.0, small, amp","S.eig(1.0, v0 + small, amp")
i=s.index("    S2 = Two(191)\n"); j=s.index("    # Claim 3: persistence")
s=s[:i]+'''    lam, m = 0.3, 24
    z = np.arange(16) / 16
    q = lambda s: 1 + lam * np.cos(2 * np.pi * s)
    td = 1 / np.mean(1 / (q(z) * q(z + 1 / 16))) / np.mean(q(z) ** 2)
    eo, _ = S.eig(1.0, v0 + osc(x, S.h, 1.0 / m, lam), amp, 9, 40.0)
    et, _ = S.eig(td, v0, amp, 9, 40.0)
    es, _ = S.eig(1.0, v0 / td, amp / td, 9, 60.0)
    sub(3, "tau T + V + W = tau (T + V/tau + W/tau): levels agree", np.max(np.abs(et[:7] - td * es[:7])) < 1e-6)
    g0, g1, g2 = e[6] - e[5], eo[6] - eo[5], et[6] - et[5]
    sub(3, "oscillating potential moves the coupling and splits the pair as predicted",
        g2 > 0.1 and abs(g1 - g2) < 0.2 * g2, "gap %.1e before, %.4f with u, %.4f predicted" % (g0, g1, g2))
'''+s[j:]
r("S.eig(1.0, tt * u, amp","S.eig(1.0, v0 + tt * u, amp")
r("S.eig(1.0, tt * np.cos(3 * x), amp","S.eig(1.0, v0 + tt * np.cos(3 * x), amp")
r("    A2 = sy.Matrix(2, 2, lambda i, j: 0)\n","")
r("    a = sy.Matrix([[R() + R() * t + R() * t ** 2]])\n","")
r('    # reflection sectors\n','    # reflection sectors (the sign below is a label, equal to minus the reflection parity)\n')
r("          # psi(1-x,1-y) = -psi(1-y,1-x) up to sign","")
open(p,"w").write(s)
E
python3 -I ../runs/patch.py $PWD/verify.py && (time python3 -I verify.py) > runs/v1.log 2>&1; grep -v "^\[4\]" runs/v1.log | cut -c1-230
````

### TOOL CALL Bash  2026-12-26T06:29:59

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-4746 | tail -2; T=/TOOLS/read_paper.py; python3 -I $T 1807.00917 --lines 296-312 | cut -c1-1400; python3 -I $T 2301.05907 --lines 296-330 | cut -c1-500;  python3 -I $T 2611.15832 --lines 119-160 | cut -c1-500 | head -40
````

### TOOL RESULT  2026-12-26T06:30:15

````
Claim 2: effective kinetic energy from bounded oscillating potentials
  [2] mean of (1+lam cos)^-2 equals (1-lam^2)^(-3/2) (series to order 12) ok 
  [2] normalisation 1 and harmonic mean tau(lam) by quadrature           ok max error 3.3e-16
  [2] ground state substitution identity (symbolic)                      ok 
  [2] flux p^2*(tau/p^2) is constant (symbolic)                          ok 
      eps=1/8   relative error of E_0..E_3 against tau*T+v+W: 1.07e-01 (cell tau 0.44319), 9.12e-02 (tau 0.43390)
      eps=1/16  relative error of E_0..E_3 against tau*T+v+W: 2.54e-02 (cell tau 0.44319), 7.66e-03 (tau 0.43390)
      eps=1/32  relative error of E_0..E_3 against tau*T+v+W: 6.19e-03 (cell tau 0.44319), 1.27e-02 (tau 0.43390)
  [2] E_j -> E_j(tau T+v+W), N=2, singular w                             ok 
  [2] negative control: tau=1 (no effective mass) is rejected            ok misfit 0.42
  [2] E_j -> E_j(tau T+v), d=2, N=1                                      ok relative error 1.7e-02
Claim 4: rational independence type statement for one-body levels
  [4] expansion of the resolvent on exp(i xi x) b: residual O(|xi|^-5)   ok 
  [4] chi f (h-lam)(chi f) = |chi'|^2 f^2 + divergence                   ok 
  [4] half Laplacian of f^2 = |f'|^2 + (v-lam) f^2                       ok 
  [4] Vandermonde invertible for distinct levels, singular for repeated ones ok 
  [4] second variation: order |xi|^-4 term 4|(chi f)'|^2-|chi' f|^2      ok ratio-1: 0.044, 0.010
  [4] two-body sums coincide for v=0 and separate for a small v          ok 5 coincidences, then min gap 2.0e-02
Claims 1, 3, 5: an interacting degenerate level, tested directly (d=1, N=2, singular w)
  [1] w=6 exp(-r)/sqrt(r), v0=c cos(2 pi x): found c with E_5=E_6        ok c=20.840369, E_5=255.42336, gap 1.2e-12
  [1] a potential of sup norm 0.01 makes E_5 and E_6 simple              ok gap 1.55e-04
  [3] tau T + V + W = tau (T + V/tau + W/tau): levels agree              ok 
  [3] oscillating potential moves the coupling and splits the pair as predicted FAILED gap 1.2e-12 before, 2.6017 with u, 1.9044 predicted
  [3] discriminant: identically 0 for a persistent pair, nonzero polynomial otherwise ok 
  [5] a direction with zero first-order splitting splits at second order ok first order 8e-17, gaps 6.77e-05 2.72e-04, exponent 2.01
  [5] a generic direction splits at first order                          ok exponent 0.97

CLAIM 1: PASS  (density theorem: proof.md Sections 1 to 6, tested here on an interacting pair)
CLAIM 2: PASS  (effective kinetic energy lemma: identities exact, limit tested for N=2 with singular w)
CLAIM 3: FAIL  (transfer to the non-interacting operator: proof.md Section 5, mechanism tested)
CLAIM 4: PASS  (one-body lemma: identities exact, second variation tested)
CLAIM 5: PASS  (corollaries: proof.md Section 7, breaking order tested)
time 17 s

real	0m17.595s
user	0m16.489s
sys	0m1.092s
````

### TOOL RESULT  2026-12-26T06:30:16

````
0 issue(s) name PC-4746
  296: We shall make use of the following theorem which asserts the existence of a sequence of eigenpairs associated with a selfadjoint holomorphic family of type $(B)$, analytic in $\tau\in(-\sigma_{0},\sigma_{0})$. The proof of this theorem dates back to Rellich, hence we shall call these eigenvalue branches as Rellich branches.
  297: 
  298: ###### Theorem 2.13 .
  299: 
  300: (Kato-Rellich) Let $\mathcal{A}(\eta_{0})(\tau)$ be a selfadjoint holomorphic family of type $(B)$, defined for $\tau\in R$ where $R=\{z\in\mathbb{C}:|\operatorname{Re}({z})|<\sigma_{0},|\operatorname{Im}({z})|<\sigma_{0}\}$ and $\sigma_{0}\coloneqq\frac{\alpha}{2d||B||_{L^{\infty}}}$. Let $\mathcal{A}(\eta_{0})(\tau)+C_{*}I$ have compact resolvent for some $C_{*}\in\mathbb{R}$. Then, there exists a sequence of scalar-valued functions $(\lambda_{j}(\tau;\eta_{0}))_{j=1}^{\infty}$ and $L^{2}_{\sharp}(Y)$-valued functions $(u_{j}(\tau;\eta_{0}))_{j=1}^{\infty}$ defined on $I=(-\sigma_{0},\sigma_{0})$, such that
  301: 
  302: 1.
  303: 
  304: For each fixed $\tau\in I$ , the sequence $(\lambda_{j}(\tau;\eta_{0}))_{j=1}^{\infty}$ represents all the eigenvalues of $\mathcal{A}(\eta_{0})(\tau)$ counting multiplicities and the functions $(u_{j}(\tau;\eta_{0}))_{j=1}^{\infty}$ represent the corresponding eigenvectors.
  305: 
  306: 2.
  307: 
  308: For each $j\in\mathbb{N}$ , the functions $(\lambda_{j}(\tau;\eta_{0}))_{j=1}^{\infty}$ and $(u_{j}(\tau;\eta_{0}))_{j=1}^{\infty}$ are analytic on $I$ with values in $\mathbb{R}$ and $L^{2}_{\sharp}(Y)$ respectively.
  309: 
  310: 3.
  311: 
  312: The sequence $(u_{j}(\tau;\eta_{0}))_{j=1}^{\infty}$ is orthonormal in $L^{2}_{\sharp}(Y).$
  296: (1.3)
  297: 
  298: Adding an appropriate constant to $V$, we assume that $\inf\spec\mathcal{A}=0$. Under this assumption the operator $\mathcal{A}$ admits a convenient factorization (see, e.g., [ 41 ] , [ 4 , Ch. 6, Sec. 1.1] ). To describe this factorization, we consider the equation
  299: 
  300: $\mathbf{D}^{*}\check{g}(\mathbf{x})\mathbf{D}\omega(\mathbf{x})+V(\mathbf{x})\omega(\mathbf{x})=0$
  301: 
  302: (which is understood in the weak sense). There exists a (strictly) positive $\Gamma$-periodic solution $\omega\in\widetilde{H}^{1}(\Omega)$ of this equation defined up to a constant factor. This factor can be fixed so that
  303: 
  304: $\|\omega\|^{2}_{L_{2}(\Omega)}=|\Omega|.$
  305: 
  306: (1.4)
  307: 
  308: It turns out that $\omega\in C^{\kappa}$ for some $\kappa>0$. Moreover, the function $\omega$ is a multiplier in $H^{1}(\mathbb{R}^{d})$ and in $\widetilde{H}^{1}(\Omega)$.
  309: The substitution $u=\omega\psi$ transforms form ( 1.3 ) to the form
  310: 
  311: $\mathfrak{a}[u,u]=\int_{\mathbb{R}^{d}}\omega^{2}(\mathbf{x})\left\langle\check{g}(\mathbf{x})\mathbf{D}\psi,\mathbf{D}\psi\right\rangle\,d\mathbf{x},\qquad u=\omega\psi,\quad\psi\in H^{1}(\mathbb{R}^{d}).$
  312: 
  313: (1.5)
  314: 
  315: This yields the factorization
  316: 
  317: $\mathcal{A}=\omega(\mathbf{x})^{-1}\mathbf{D}^{*}g(\mathbf{x})\mathbf{D}\omega(\mathbf{x})^{-1},\qquad g=\omega^{2}(\mathbf{x})\check{g}(\mathbf{x}).$
  318: 
  319: (1.6)
  320: 
  321: We take representation ( 1.6 ) of the operator $\mathcal{A}$ as the initial definition, i.e., we assume that $\mathcal{A}$ is the operator generated by form ( 1.5 ), where $\check{g}$ and $\omega$ are $\Gamma$-periodic functions satisfying ( 1.2 ), ( 1.4 ) and the conditions $\omega(\mathbf{x})>0$; $\omega,\omega^{-1}\in L_{\infty}$. We can return to representation ( 1.1 ) putting $V=-\omega^{-1}(\mathbf{D}^{*}\check{g}\mathbf{D}\omega)$. However,
  322: the potential $V$ may be highly singular.
  323: 
  324: ## 2.  Spectral decomposition of the operator $\mathcal{A}$
  325: 
  326: We need to describe the spectrum of the operator ( 1.6 ). For this, let us introduce the objects associated with the spectral resolution of operator ( 1.6 ). Put
  327: 
  328: $\displaystyle\mathcal{H}^{1}(\mathcal{
[... 2264 more characters cut ...]
````

## ASSISTANT  2026-12-26T06:30:21

The remaining failure is a finite-ε error of about 0.7 on levels near 255. I won't loosen the tolerance. Instead I'll check that the misfit goes to zero at the O(ε²) rate.

### TOOL CALL Bash  2026-12-26T06:30:26

````
command:
cd /WORK/out; cat > ../runs/patch2.py <<'E'
import sys
p=sys.argv[1];s=open(p).read()
i=s.index("    lam, m = 0.3, 24\n"); j=s.index("    # Claim 3: persistence")
s=s[:i]+'''    lam, mis, g2 = 0.3, [], 0.0
    q = lambda s: 1 + lam * np.cos(2 * np.pi * s)
    for m in (12, 24, 48):
        k = 384 // m                               # grid steps per period
        z = np.arange(k) / k
        td = 1 / np.mean(1 / (q(z) * q(z + 1 / k))) / np.mean(q(z) ** 2)
        eo, _ = S.eig(1.0, v0 + osc(x, S.h, 1.0 / m, lam), amp, 9, 40.0)
        et, _ = S.eig(td, v0, amp, 9, 40.0)
        g1, g2 = eo[6] - eo[5], et[6] - et[5]
        mis.append(abs(g1 - g2))
        print("      eps=1/%d: gap %.4f with the oscillating potential, %.4f predicted by tau T + V + W" % (m, g1, g2))
    es, _ = S.eig(1.0, v0 / td, amp / td, 9, 60.0)
    sub(3, "tau T + V + W = tau (T + V/tau + W/tau): levels agree", np.max(np.abs(et[:7] - td * es[:7])) < 1e-6)
    sub(3, "oscillating potential splits the pair, gap tends to the prediction like eps^2",
        g2 > 0.1 and mis[2] < 0.15 * g2 and mis[0] > 3 * mis[1] > 9 * mis[2],
        "misfits %.3f %.3f %.3f" % tuple(mis))
'''+s[j:]
open(p,"w").write(s)
E
python3 -I ../runs/patch2.py $PWD/verify.py; (time python3 -I verify.py) > runs/v1.log 2>&1; tail -26 runs/v1.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T06:30:47

````
[4] half Laplacian of f^2 = |f'|^2 + (v-lam) f^2                       ok 
  [4] Vandermonde invertible for distinct levels, singular for repeated ones ok 
  [4] second variation: order |xi|^-4 term 4|(chi f)'|^2-|chi' f|^2      ok ratio-1: 0.044, 0.010
  [4] two-body sums coincide for v=0 and separate for a small v          ok 5 coincidences, then min gap 2.0e-02
Claims 1, 3, 5: an interacting degenerate level, tested directly (d=1, N=2, singular w)
  [1] w=6 exp(-r)/sqrt(r), v0=c cos(2 pi x): found c with E_5=E_6        ok c=20.840369, E_5=255.42336, gap 1.2e-12
  [1] a potential of sup norm 0.01 makes E_5 and E_6 simple              ok gap 1.55e-04
      eps=1/12: gap 5.1949 with the oscillating potential, 1.9317 predicted by tau T + V + W
      eps=1/24: gap 2.6017 with the oscillating potential, 1.9044 predicted by tau T + V + W
      eps=1/48: gap 1.9624 with the oscillating potential, 1.8003 predicted by tau T + V + W
  [3] tau T + V + W = tau (T + V/tau + W/tau): levels agree              ok 
  [3] oscillating potential splits the pair, gap tends to the prediction like eps^2 ok misfits 3.263 0.697 0.162
  [3] discriminant: identically 0 for a persistent pair, nonzero polynomial otherwise ok 
  [5] a direction with zero first-order splitting splits at second order ok first order 8e-17, gaps 6.77e-05 2.72e-04, exponent 2.01
  [5] a generic direction splits at first order                          ok exponent 0.97

CLAIM 1: PASS  (density theorem: proof.md Sections 1 to 6, tested here on an interacting pair)
CLAIM 2: PASS  (effective kinetic energy lemma: identities exact, limit tested for N=2 with singular w)
CLAIM 3: PASS  (transfer to the non-interacting operator: proof.md Section 5, mechanism tested)
CLAIM 4: PASS  (one-body lemma: identities exact, second variation tested)
CLAIM 5: PASS  (corollaries: proof.md Section 7, breaking order tested)
time 21 s

real	0m21.454s
user	0m19.926s
sys	0m1.515s
````

### TOOL CALL Bash  2026-12-26T06:33:46

````
command:
cd /WORK/out; cat > proof.md <<'E'
# One-body potentials make every discrete level of interacting fermions simple

## 0. Statement and conventions

Fix `d, N >= 1`, an open set `Omega` in `R^d`, and an even real `w` in `(L^p+L^inf)(R^d)`, with `p = 1` for `d = 1`, `p > 1` for `d = 2`, `p = d/2` for `d >= 3`.
Put `V = (L^p+L^inf)(Omega, R)` with the usual norm `||u||_V = inf{ ||a||_p + ||b||_inf : u = a + b }`. For `v` in `V`,

    H_N(v) = T + sum_i v(x_i) + W,   T = -sum_i Laplacian_i,   W = sum_{i<j} w(x_i - x_j)

acts on antisymmetric functions in `L^2(Omega^N)` with form domain `Q_0 = H^1_0(Omega^N)` (antisymmetric part). `E_0(v) <= E_1(v) <= ...` are the min-max values.
`Sigma(v) = sup_j E_j(v)` is the bottom of the essential spectrum (`+inf` if there is none).

**Theorem 1.** Let `k >= 0` and let `v` in `V` satisfy `E_k(v) < Sigma(v)`. For every `delta > 0` there is a real `b` in `L^inf(Omega)` with `||b||_inf < delta` such that
`E_k(v+b)` is a simple eigenvalue and `E_k(v+b) < Sigma(v+b)`.

Since `||b||_V <= ||b||_inf`, this gives the density asked for, for all `d, N, k, w` and `Omega` in the question. The hypotheses `w >= 0`, `Omega` connected and
`Omega` Lipschitz are not used. Only one-body potentials are changed. The pair potential `w` stays fixed.

**Idea.** If density fails, some level is exactly `m`-fold, `m >= 2`, for all potentials in an open ball. A bounded, rapidly oscillating one-body potential changes the effective
mass of the particles, from kinetic energy `T` to `tau T` with `tau < 1`. So the level is also exactly `m`-fold for `tau T + v + W` on an open set of `(v, tau)`.
Dividing by `tau` makes the coupling of `W` a free parameter. Analytic continuation in that parameter reaches coupling zero and produces an `m`-fold level
of a non-interacting operator with a potential of our choice. For a good choice all levels of that operator are simple. This is a contradiction.

**Conventions.** All functions are real (the operators are real, so multiplicities do not change). `D = Nd`, `X = (X_a)`, `a = 1..D`, are the coordinates of `R^D`. Functions on `Omega^N` are extended by 0.
`||f||_{H1}^2 = ||grad f||^2 + ||f||^2`. An inequality that contains `E_{-1}` is dropped. `C` denotes constants that may change.

## 1. Preliminaries

**Lemma 1 (form bounds).** Let `U(X) = sum_i v(x_i) + W(X)` with `v` in `V`.
(a) `int |sum_i u(x_i)| f^2 <= C ||u||_V ||f||_{H1}^2` for `u` in `V`, `f` in `Q_0`, with `C = C(d,p,N)`.
(b) For every `eta > 0` there is `C_eta` with `int |U| f^2 <= eta ||grad f||^2 + C_eta ||f||^2` for `f` in `Q_0`.
(c) If `f_n -> f` weakly in `H^1` and strongly in `L^2`, with `f_n` in `Q_0`, and if `P_n` are measurable with `0 <= P_n <= M` and `P_n -> 1` weakly-* in `L^inf(R^D)`, then `int P_n U f_n^2 -> int U f^2`.

*Proof.* (a) By the Sobolev inequality in `R^d`, `H^1(R^d)` embeds in `L^{2p'}(R^d)`, `1/p + 1/p' = 1` (for `d = 1`: `L^inf`, for `d = 2`: `2p' < inf`, for `d >= 3`: `2p' = 2d/(d-2)`).
Hölder gives `int |u| h^2 <= C ||u||_V ||h||_{H1}^2` on `R^d`. Apply this in the variable `x_i` with the others fixed and integrate. The same bound holds for `w(x_i - x_j)`, with `x_j` fixed,
by translation invariance, with `||w||` in place of `||u||_V`.
(b) Let `v^n = v 1_{|v| <= n}`, `w^n = w 1_{|w| <= n}`. Write `v = a + b`, `a` in `L^p`, `b` in `L^inf`. For `n > 2||b||_inf` we have `|v| <= 2|a|` on `{|v| > n}`, so `v - v^n -> 0` in `L^p` by dominated convergence.
The same holds for `w`. Let `U_n` be built from `v^n, w^n`. By (a), `int |U - U_n| f^2 <= eta_n ||f||_{H1}^2` with `eta_n -> 0`, and `U_n` is bounded. This is (b).
(c) `f_n` is bounded in `H^1`, so replacing `U` by `U_l` costs at most `C M eta_l`, uniformly in `n`, and at most `C eta_l` in the limit. For bounded `U_l`, `U_l f_n^2 -> U_l f^2` in `L^1`, and `int P_n U_l f^2 -> int U_l f^2`. QED

**Confining functions.** For `R > 0` let `g_R(x) = h(|x|^2 - R^2)` with `h(t) = 0` for `t <= 0` and `h(t) = t e^{-1/t}` for `t > 0`. Then `g_R` is smooth, `>= 0`, radially nondecreasing, zero for `|x| <= R`, and tends to infinity at infinity.
For fixed `g = g_R` let `Q_g = { f in Q_0 : int sum_i g(x_i) f^2 < inf }`. The antisymmetric functions in `C_c^inf(Omega^N)` are a form core both for `Q_0` and for `Q_g` (with norm `||f||_{H1}^2 + int sum g f^2`):
a cutoff `zeta(X/n) f` approximates `f`, and a function in `Q_0` with bounded support is an `H^1` limit of `C_c^inf(Omega^N)` functions supported in one fixed ball. Antisymmetrization keeps all this. For `theta > 0`, `tau > 0` put

    A(v, theta, tau) = tau T + sum_i (v + theta g)(x_i) + W   with form domain Q_g,

and write `E_j(v, theta, tau)` for its min-max values, `E_j(v + theta g) = E_j(v, theta, 1)`. By Lemma 1(b) these forms are closed and bounded below.

**Compactness (C).** A sequence bounded in `H^1` with `int sum_i min(g(x_i), n) f_n^2 <= C` is precompact in `L^2`. Indeed the mass in `{|x_i| > r}` is at most `C / min(g(r), n)`, where `g(r)` is the value of `g` at `|x| = r`,
and on bounded sets Rellich's theorem applies to the extensions by zero. In particular `A(v,theta,tau)` has compact resolvent.

**Lemma 2 (continuity).** (a) `E_j` and `Sigma` are continuous on `V`. (b) `E_j(v,theta,tau)` is continuous on `V x (0,inf) x (0,inf)`.

*Proof.* Let `a_0` be the form at a given point. By Lemma 1(b), `c(||grad f||^2 + ||f||^2 + int sum g f^2) <= a_0(f) + K||f||^2` with some `c, K > 0` (without the `g` term in case (a)). By Lemma 1(a) the form `a` at a nearby point satisfies
`|a(f) - a_0(f)| <= kappa (a_0(f) + K||f||^2)`, where `kappa -> 0` as the point tends to the given one. Hence `(1-kappa)(E_j^0 + K) <= E_j + K <= (1+kappa)(E_j^0 + K)` for all `j` at once. Taking the supremum over `j` gives the claim for `Sigma`. QED

**Lemma 3 (exact degeneracy persists in an isolated cluster).** Let `A` be self-adjoint and bounded below, `s -> B(s)`, `s` in `[0,s_1]`, a real analytic family of bounded self-adjoint operators, and `E_j(s)` the min-max values of `A + B(s)`.
Let `l >= 0`, `m >= 1` and suppose `E_{l-1}(s) < E_l(s)` and `E_{l+m-1}(s) < E_{l+m}(s)` for all `s` in `[0,s_1]`. If `E_l(s) = E_{l+m-1}(s)` for all small `s >= 0`, then this holds for all `s` in `[0,s_1]`.

*Proof.* The levels `E_l(s), ..., E_{l+m-1}(s)` lie strictly below `E_{l+m}(s)`, so below the essential spectrum. They are `m` eigenvalues, separated from the rest of the spectrum. All `E_j` are continuous in `s`. Near each `s_*` the spectral projection `P(s)` of this group is given by a Riesz
integral over a fixed contour, so `P(s)` and `(A+B(s))P(s)` are real analytic. Let `mu = m^{-1} Tr (A+B)P`. Then `F(s) = Tr[((A+B(s)-mu(s))^2 P(s)] = sum_{j=l}^{l+m-1} (E_j(s)-mu(s))^2` is real analytic on `[0,s_1]` and vanishes for small `s`. So `F = 0`. QED

**Lemma 4 (removing the truncation of g).** Let `g^n = min(g,n)`, `v` in `V`, `theta > 0`. Then `E_j(v + theta g^n) -> E_j(v + theta g)` as `n -> inf`, for every `j`.

*Proof.* The left side is nondecreasing in `n` and at most the right side. Let `a_n`, `a` be the two forms. Choose `f_n^0..f_n^j` in `Q_0`, orthonormal, with `a_n(f) <= E_j(v+theta g^n) + 1/n` for all unit vectors `f` in their span.
By Lemma 1(b) they are bounded in `H^1` and `int sum g^n (f_n^i)^2` is bounded. By (C) a subsequence converges, `f_n^i -> f^i`, strongly in `L^2` and weakly in `H^1`. The `f^i` are orthonormal and antisymmetric and lie in `H^1_0`.
Let `c` be a unit vector in `R^{j+1}`, `f_n = sum c_i f_n^i`, `f = sum c_i f^i`. The gradient term is weakly lower semicontinuous. For `n >= n'`, `int g^n(x_i) f_n^2 >= int g^{n'}(x_i) f_n^2 -> int g^{n'}(x_i) f^2`, and then `n' -> inf`.
The terms with `v` and `W` converge by Lemma 1(c) with `P_n = 1`. So `a(f) <= liminf a_n(f_n) <= lim E_j(v+theta g^n)`, in particular `f` is in `Q_g`. The span of the `f^i` has dimension `j+1`, so `E_j(v+theta g) <= lim E_j(v+theta g^n)`. QED

## 2. The effective kinetic energy

For `lambda` in `[0,1)` and `y` in `R` let

    phi(y) = phi_lambda(y) = (1 + lambda cos 2 pi y) / (1 + lambda^2/2)^{1/2},   q_lambda = phi''/phi = -4 pi^2 lambda cos(2 pi y) / (1 + lambda cos 2 pi y),
    tau(lambda) = (1-lambda^2)^{3/2} / (1 + lambda^2/2),
    u_{eps,lambda}(x) = eps^{-2} sum_{l=1}^d q_lambda(x_l/eps),   x in Omega.

`phi` is smooth, 1-periodic and positive, with mean of `phi^2` equal to 1. The mean of `(1+lambda cos 2 pi y)^{-2}` is `(1-lambda^2)^{-3/2}` (a classical integral), so the mean of `phi^{-2}` is `1/tau(lambda)`.
`tau` is continuous and strictly decreasing from 1 to 0 on `[0,1)`, since it is a product of two positive decreasing factors, one of them strictly decreasing. For fixed `eps` the function `u_{eps,lambda}` is bounded, and `lambda -> u_{eps,lambda}` is real analytic from `[0,1)` to `L^inf`, with value 0 at `lambda = 0`.

**Lemma 5.** Let `v` in `V`, `theta > 0`, `eps_n -> 0`, `lambda_n -> lambda` in `[0,1)`. Then `E_j(v + u_{eps_n,lambda_n}, theta, 1) -> E_j(v, theta, tau(lambda))` for every `j`.

*Proof.* Write `tau = tau(lambda)`, `phi_n = phi_{lambda_n}`, `tau_n = tau(lambda_n)`, `Phi_n(X) = prod_a phi_n(X_a/eps_n)`, `P_n = Phi_n^2`, `U = sum_i (v+theta g)(x_i) + W`. The `phi_n` converge uniformly to `phi_lambda` and lie between two positive constants. So `0 < c <= P_n <= M`.

*Substitution.* `Phi_n` is symmetric under particle exchange, smooth, with bounded derivatives (for fixed `n`), and so is `1/Phi_n`. Hence `f -> Phi_n f` is a bijection of `Q_g`. For `f` in `C_c^inf(Omega^N)`,
`|grad(Phi f)|^2 = Phi^2 |grad f|^2 + div(f^2 Phi grad Phi) - f^2 Phi Laplacian Phi`, and `Laplacian Phi_n / Phi_n = sum_i u_{eps_n,lambda_n}(x_i)`. So

    ||grad(Phi_n f)||^2 + int sum_i u_{eps_n,lambda_n}(x_i) (Phi_n f)^2 = int P_n |grad f|^2,

first for `C_c^inf`, then on `Q_g` by density. Therefore `E_j(n) := E_j(v+u_{eps_n,lambda_n},theta,1)` are the min-max values of the quotient
`e_n(f) / int P_n f^2`, `e_n(f) = int P_n (|grad f|^2 + U f^2)`, over `Q_g`.

*Averages.* If `F_{a,n} -> F_a` uniformly are 1-periodic continuous functions on `R`, then `prod_a F_{a,n}(X_a/eps_n)` converges weakly-* in `L^inf(R^D)` to the product of the means of the `F_a`. In particular `P_n -> 1` weakly-*.

*Upper bound.* Let `chi_n` be the 1-periodic function with mean zero and `1 + chi_n' = tau_n/phi_n^2`. It exists because the mean of `tau_n/phi_n^2` is 1. Given `eta > 0` take a `(j+1)`-dimensional space `L` of antisymmetric functions in `C_c^inf(Omega^N)` on which the form of `A(v,theta,tau)` is at most `(E_j(v,theta,tau)+eta) ||f||^2`.
For `f` in `L` put `f_n = f + eps_n sum_a chi_n(X_a/eps_n) d_a f`. This is antisymmetric (the operator `sum_a chi_n(X_a/eps_n) d_a` commutes with permutations of the particles) and lies in `C_c^inf(Omega^N)`. We have `f_n -> f` uniformly with supports in a fixed compact set, and `d_b f_n = tau_n phi_n(X_b/eps_n)^{-2} d_b f + O(eps_n)`.
The function `P_n tau_n^2 phi_n(X_b/eps_n)^{-4}` has weak-* limit `tau^2 * mean(phi^{-2}) = tau`. Hence `int P_n |d_b f_n|^2 -> tau int |d_b f|^2`. Since `U` is locally integrable on `R^D`, `int P_n U f_n^2 -> int U f^2`, and `int P_n f_n^2 -> int f^2`.
These are quadratic forms on the finite-dimensional space `L`, so the convergence is uniform on its unit sphere, and `f -> f_n` is injective on `L` for large `n`. So `limsup E_j(n) <= E_j(v,theta,tau) + eta`.

*Lower bound.* Choose `f_n^0..f_n^j` in `Q_g` with `int P_n f_n^i f_n^{i'} = delta_{ii'}` and `e_n(f) <= E_j(n) + 1/n` for all `f = sum c_i f_n^i`, `|c| = 1`. By the upper bound the right side is bounded. By Lemma 1(b) and `c <= P_n <= M` the `f_n^i` are bounded in `H^1` with bounded `int sum g (f_n^i)^2`.
By (C) a subsequence converges to `f^i`, strongly in `L^2` and weakly in `H^1`. Then `int f^i f^{i'} = lim int P_n f_n^i f_n^{i'} = delta_{ii'}`. Fix `c`, `f_n = sum c_i f_n^i`, `f = sum c_i f^i`.
The terms with `v` and `W` converge by Lemma 1(c). For the term with `g`, truncate at height `n'`, pass to the limit, and let `n' -> inf`. This gives `liminf int P_n g(x_i) f_n^2 >= int g(x_i) f^2`.
For the gradient let `kappa_n(X) = tau_n phi_n(X_b/eps_n)^{-2}` for a fixed `b`, and let `G` in `C_c^inf(R^D)`. Since `(d_b f_n - kappa_n G)^2 >= 0`,

    int P_n (d_b f_n)^2 >= 2 int P_n kappa_n G d_b f_n - int P_n kappa_n^2 G^2.

The function `P_n kappa_n = tau_n prod_{a != b} phi_n(X_a/eps_n)^2` does not depend on `X_b`. So the first integral on the right equals `- int P_n kappa_n (d_b G) f_n`, and it tends to `-tau int (d_b G) f = tau int G d_b f`, because `P_n kappa_n -> tau` weakly-* and `(d_b G) f_n -> (d_b G) f` in `L^1`.
The last integral tends to `tau int G^2`, as in the upper bound. So `liminf int P_n (d_b f_n)^2 >= tau (2 int G d_b f - int G^2)`. The supremum over `G` is `tau int (d_b f)^2`.
Together, `tau ||grad f||^2 + int U f^2 <= liminf E_j(n)` for every unit vector `c`. The `f^i` span a space of dimension `j+1` in `Q_g`, so `E_j(v,theta,tau) <= liminf E_j(n)` along the subsequence. Every subsequence has such a further subsequence. QED

## 3. A non-interacting operator with simple spectrum

Let `g = g_R` be fixed. Let `Y` be the space of smooth real functions on `R^d` with all derivatives bounded, a Fréchet space (so Baire's theorem holds). For `u` in `Y` let `h_u = -Laplacian + u + g` on `L^2(Omega)` with Dirichlet conditions, form domain `{f in H^1_0(Omega) : int g f^2 < inf}`.
It has compact resolvent. Let `lambda_0(u) <= lambda_1(u) <= ...` be its eigenvalues. They are continuous in `u` for the sup norm. Eigenfunctions are smooth in `Omega`, since `u + g` is smooth.

**Lemma 6.** For `u` in a residual subset of `Y`, all `lambda_i(u)` are simple and the numbers `sum_{i in I} lambda_i(u)`, `I` a subset of `{0,1,2,...}` with `N` elements, are pairwise different. Consequently every eigenvalue of `T + sum_i (u+g)(x_i)` on antisymmetric functions is simple.

*Proof.* *Consequence.* The normalized Slater determinants of the eigenfunctions of `h_u` are an orthonormal basis of the antisymmetric subspace. They are eigenfunctions with eigenvalues `sum_{i in I} lambda_i`. So the multiplicity of an eigenvalue is the number of sets `I` with that sum.

*Simplicity.* The set of `u` with `lambda_j(u)` simple is open. Suppose it is not dense. Then `lambda_j` is multiple on a nonempty open set. Choose a point `u` there with minimal multiplicity `m >= 2`. As the neighbouring levels stay separated, the whole group of `m` levels coincides in a neighbourhood of `u`.
Let `f_1, f_2` be orthonormal eigenfunctions at `u`. For `b` in `C_c^inf(Omega)` the levels of `h_{u+sb}` in the group coincide for small `s`, so the first-order matrix `int b f_a f_c` is a multiple of the identity. As `b` is arbitrary, `f_1 f_2 = 0` and `f_1^2 = f_2^2` in `Omega`. So `f_1^4 = 0`, a contradiction.

*Sums.* Let `I != I'` be two sets with `N` elements. The set `{u : sum_I lambda_i != sum_{I'} lambda_i}` is open. Suppose it is not dense. By the first part there is a nonempty open set `O` in `Y` on which the two sums agree and all `lambda_i`, `i <= max(I u I')`, are simple. Let `c_i = 1_I(i) - 1_{I'}(i)` and `F = {i : c_i != 0}`, a nonempty finite set. So

    sum_{i in F} c_i lambda_i(u) = 0   for all u in O.                                     (3.1)

Let `f_i` be the real normalized eigenfunction of `lambda_i(u)`. *Claim:* for all `n >= 0`,

    sum_{i in F} c_i lambda_i^n f_i^2 = 0   in Omega, for all u in O.                       (3.2)

Given the claim, fix `u` in `O` and `x` in `Omega`. The numbers `lambda_i`, `i in F`, are distinct, so the Vandermonde matrix is invertible and `c_i f_i(x)^2 = 0` for all `i in F`. As `x` is arbitrary, `f_i = 0`, a contradiction.

*Proof of the claim.* Along `u + sb`, `b` in `C_c^inf(Omega)`, simple perturbation theory gives at `s = 0`

    d/ds lambda_i = int b f_i^2,   d/ds f_i = -R_i(b f_i),   R_i = the inverse of h_u - lambda_i on the orthogonal complement of f_i, and R_i f_i = 0.

Differentiating (3.1) gives (3.2) for `n = 0`. Suppose (3.2) holds for some `n`. Multiply it by `b`, integrate, and differentiate along `u + sb` (which stays in `O` for small `s`):

    sum_F c_i [ n lambda_i^{n-1} (int b f_i^2)^2 - 2 lambda_i^n Q_i(b) ] = 0,   Q_i(b) = <b f_i, R_i(b f_i)>,        (3.3)

where the first term is absent for `n = 0`. Take `b(x) = chi(x) cos(xi.x)` with real `chi` in `C_c^inf(Omega)`, `xi = |xi| omega`, `|omega| = 1`, `|xi| -> inf`. Put `beta_i = chi f_i`, a function in `C_c^inf(Omega)`. Then `int b f_i^2 = O(|xi|^{-K})` for all `K`. We show

    Q_i(b) = (1/2)|xi|^{-2} int beta_i^2 + (1/2)|xi|^{-4} [ 4 int (omega.grad beta_i)^2 - int |grad chi|^2 f_i^2 ] + O(|xi|^{-5}).     (3.4)

Set `b_0 = beta_i`, `b_1 = 2i omega.grad b_0`, `b_k = 2i omega.grad b_{k-1} - (h_u - lambda_i) b_{k-2}` for `k = 2,3,4`, and `B = sum_{k=0}^4 |xi|^{-2-k} b_k`. These functions are in `C_c^inf(Omega)`. Since
`e^{-i xi.x}(h_u-lambda_i)(e^{i xi.x}B) = |xi|^2 B - 2i |xi| omega.grad B + (h_u-lambda_i)B`, we get `(h_u-lambda_i)(e^{i xi.x}B) = e^{i xi.x}(beta_i + r)` with `||r|| = O(|xi|^{-5})`. Apply `R_i`:

    R_i(e^{i xi.x} beta_i) = e^{i xi.x}B - f_i int f_i e^{i xi.x}B - R_i(e^{i xi.x} r).

The second term is `O(|xi|^{-K})` for all `K`, and the third is `O(|xi|^{-5})` because `R_i` is bounded. `R_i` is real and `b f_i = Re(e^{i xi.x} beta_i)`. So
`Q_i(b) = int beta_i cos(xi.x) Re(e^{i xi.x}B) + O(|xi|^{-5}) = (1/2) Re int beta_i B + (1/2) Re int beta_i e^{2i xi.x} B + O(|xi|^{-5})`. The second integral is `O(|xi|^{-K})`. The functions `b_1, b_3` are purely imaginary, and `b_4` enters with `|xi|^{-6}`.
Finally `int beta_i b_2 = 4 int (omega.grad beta_i)^2 - int beta_i (h_u-lambda_i) beta_i`, and `int beta_i (h_u-lambda_i)beta_i = int |grad chi|^2 f_i^2` because `(h_u-lambda_i) f_i = 0`. This proves (3.4).

Insert (3.4) in (3.3). By (3.2) for `n`, the terms `sum_F c_i lambda_i^n int chi^2 f_i^2` and `sum_F c_i lambda_i^n int |grad chi|^2 f_i^2` vanish. Multiply by `|xi|^4` and let `|xi| -> inf`: `sum_F c_i lambda_i^n int (omega.grad(chi f_i))^2 = 0`. Expand

    (omega.grad(chi f_i))^2 = chi^2 (omega.grad f_i)^2 + chi (omega.grad chi) omega.grad(f_i^2) + (omega.grad chi)^2 f_i^2.

The last two terms drop out of the sum, by (3.2) for `n` and its gradient. So `int chi^2 sum_F c_i lambda_i^n (omega.grad f_i)^2 = 0` for all `chi` and `omega`. Taking `omega` along the coordinate axes gives `sum_F c_i lambda_i^n |grad f_i|^2 = 0` in `Omega`.
Now `(1/2) Laplacian(f_i^2) = |grad f_i|^2 + (u + g - lambda_i) f_i^2`. Multiply by `c_i lambda_i^n` and sum. The left side, the gradient term and the term with `u + g` vanish. What remains is `sum_F c_i lambda_i^{n+1} f_i^2 = 0`, which is (3.2) for `n+1`.

There are countably many levels and pairs `(I, I')`. By Baire's theorem the intersection of these open dense sets is residual, in particular nonempty. QED

## 4. An open set of exact degeneracy

Assume Theorem 1 fails for `k`, `v_*` and `delta`. By Lemma 2(a), after decreasing `delta`, `E_k < Sigma` on `S = { v_* + b : ||b||_inf < delta }`, and `E_k(v)` is not simple for any `v` in `S`. All balls below are balls for the sup norm inside `v_* + L^inf`.

**Step 1.** Choose `v_0` in `S` for which the multiplicity `m` of the eigenvalue `E_k(v_0)` is minimal. So `m >= 2`. Let `l` be the first index with `E_l(v_0) = E_k(v_0)`. Then `E_{l-1}(v_0) < E_l(v_0) = E_{l+m-1}(v_0) < E_{l+m}(v_0)`, where `E_{l+m}(v_0)` may equal `Sigma(v_0)`.
By continuity `E_{l-1} < E_l` and `E_{l+m-1} < E_{l+m}` in a ball `S_1` in `S` around `v_0`. For `v` in `S_1` only the indices `l, ..., l+m-1` can carry the value `E_k(v)`, and by minimality at least `m` indices do. So

    E_l(v) = E_{l+m-1}(v)   for all v in S_1.                                             (4.1)

**Step 2 (confinement).** `E_j(v_0 + 2 g_R) -> E_j(v_0)` as `R -> inf`: the left side is at least the right side, and a trial space in `C_c^inf(Omega^N)` does not see `g_R` for large `R`. So we can fix `R`, and `g = g_R`, with

    E_{l-1}(v + 2g) < E_l(v),   E_{l+m-1}(v + 2g) < E_{l+m}(v)                             (4.2)

for `v = v_0`. By Lemma 2 this holds for all `v` in a ball `S_2` in `S_1` around `v_0`. Let `v` in `S_2`, `n >= 1`, `theta` in `[0,2]`. Since `0 <= theta g^n <= 2g`, (4.2) gives
`E_{l-1}(v+theta g^n) < E_l(v+theta g^n)` and `E_{l+m-1}(v+theta g^n) < E_{l+m}(v+theta g^n)`. For small `theta` the potential `v + theta g^n` is in `S_1` and (4.1) applies. Lemma 3 gives `E_l = E_{l+m-1}` at `v + theta g^n` for all `theta` in `[0,2]`. Let `n -> inf` and use Lemma 4:

    E_l(v,theta,1) = E_{l+m-1}(v,theta,1)   for all v in S_2, theta in (0,2].              (4.3)

By (4.2) and monotonicity, `E_{l-1}(v,theta,1) < E_l(v,theta,1)` and `E_{l+m-1}(v,theta,1) < E_{l+m}(v,theta,1)` for these `v, theta`.

**Step 3 (effective mass).** By Lemma 2(b) there is `rho` in `(0,1/2)` such that the ball of radius `rho` around `v_0` lies in `S_2` and `E_{l-1} < E_l`, `E_{l+m-1} < E_{l+m}` hold at all points of

    M = { (v,theta,tau) : ||v - v_0||_inf < rho, |theta - 1| < rho, 1 - rho < tau <= 1 }.

*Claim:* `E_l = E_{l+m-1}` on `M`. Let `(v,theta,tau_*)` in `M` and let `lambda_*` in `[0,1)` satisfy `tau(lambda_*) = tau_*`. Then `(v,theta,tau(lambda))` is in `M` for all `lambda` in `[0,lambda_*]`. There is `eps_0 > 0` such that for `0 < eps < eps_0` and all `lambda` in `[0,lambda_*]`

    E_{l-1} < E_l and E_{l+m-1} < E_{l+m}   at (v + u_{eps,lambda}, theta, 1).              (4.4)

Otherwise there are `eps_n -> 0` and `lambda_n` in `[0,lambda_*]` where one of the two inequalities fails, the same one for all `n`, and `lambda_n -> lambda`. By Lemma 5 it fails at `(v,theta,tau(lambda))`, a point of `M`. This is a contradiction.
Fix `eps < eps_0`. For small `lambda` we have `v + u_{eps,lambda}` in `S_2`, and (4.3) gives `E_l = E_{l+m-1}` there. By (4.4) and Lemma 3 (with `A = A(v,theta,1)` and `B(lambda) = sum_i u_{eps,lambda}(x_i)`), `E_l = E_{l+m-1}` at `(v+u_{eps,lambda},theta,1)` for all `lambda` in `[0,lambda_*]`.
Take `lambda = lambda_*` and `eps -> 0`. Lemma 5 gives `E_l = E_{l+m-1}` at `(v,theta,tau_*)`. This proves the claim.

## 5. Switching the interaction off

Take `u_1` in `Y` from Lemma 6, for the function `g` fixed in Step 2. Fix `tau_*` in `(1-rho,1)`, `s_0 = 1/tau_* > 1`, and let

    A_t = T + (1-t) s_0 [ sum_i (v_0+g)(x_i) + W ] + t sum_i (u_1+g)(x_i),   form domain Q_g.

For small `t >= 0` put `s_t = (1-t)s_0`. Then `A_t = s_t A(v_0 + (t/s_t) u_1, 1 + t/s_t, 1/s_t)`, and the argument is a point of `M` when `t` is small. So for `t` in some interval `[0,t_0)` the operator `A_t` has an eigenvalue of multiplicity exactly `m`, namely its `l`-th level.

The coefficient of `g` in `A_t` is `(1-t)s_0 + t`, which is positive on an open interval `J` containing `[0,1]`. By Lemma 1(b) the forms of `A_t`, `t` in `J`, are closed on the fixed domain `Q_g`, bounded below, and affine in `t`. So `A_t` is a self-adjoint holomorphic family of type (B) with compact resolvent.
By the Kato-Rellich theorem there are real analytic functions `mu_0, mu_1, ...` on `J` such that for every `t` the sequence `(mu_i(t))` lists the eigenvalues of `A_t` with multiplicity. For each `t` in `[0,t_0)` there is a set of `m` indices `i` with equal `mu_i(t)`. There are countably many such index sets and uncountably many `t`.
So one index set `Z` with `m` elements works for infinitely many `t` in a compact part of `[0,t_0)`. By analyticity the functions `mu_i`, `i in Z`, coincide on `J`. At `t = 1` the operator `A_1 = T + sum_i (u_1+g)(x_i)` has an eigenvalue of multiplicity at least `m >= 2`. This contradicts Lemma 6.

## 6. Conclusion

So Theorem 1 holds. For the problem as stated: given `v` with `E_k(v) < Sigma(v)` and `delta > 0`, the potential `v + b` is within `delta` of `v` in the `L^p + L^inf` norm, and its `k`-th energy is a simple eigenvalue strictly below the essential spectrum. The answer to the question is yes, for every `d, N >= 1`, every `k >= 0`, every admissible `Omega` and `w`. QED

## 7. Two corollaries

**Corollary 2.** The set of `v` in `V` for which every eigenvalue of `H_N(v)` below `Sigma(v)` is simple is residual (so dense) in `V`.

*Proof.* `V` is a Banach space. Let `G_k = {E_k < Sigma}`, open by Lemma 2(a), and `Z_k = {v in G_k : E_k(v) is not simple}`. Simplicity is an open condition in `G_k`, so `Z_k` is relatively closed in `G_k`. By Theorem 1 it has empty interior. Hence `Z_k` is nowhere dense, and the exceptional set is the countable union of the `Z_k`. QED

**Corollary 3 (every degeneracy is broken at a finite order).** Let `E_k(v) < Sigma(v)` have multiplicity `m >= 2`. There is an open dense set of directions `u` in `V` such that the `m` real analytic eigenvalue branches of `H_N(v+tu)` that start at `E_k(v)` at `t = 0` are pairwise different.
So for these `u` the Taylor series at `t = 0` separate all `m` levels at some finite order.

*Proof.* Let `l, ..., l+m-1` be the indices of `E_k(v)`. Let `S` be a ball around `v` in `V` on which these `m` levels stay separated from the others and below `Sigma`. Let `S'` be the set of points of `S` where the `m` levels are pairwise different. It is open, and dense in `S` by Corollary 2. Let `D` be the union over `t > 0` of `(S' - v)/t`. It is open.
It is dense: given `u_0`, take `t > 0` with `v + t u_0` in `S` and points of `S'` close to `v + t u_0`. Let `u` in `D`, `v + tu` in `S'`. The segment from `v` to `v + tu` lies in `S`. Along it the `m` levels are the eigenvalues of a real analytic family of symmetric `m x m` matrices (reduce the type (B) family to the range of its Riesz projection), so by Rellich's theorem they are given by `m` real analytic branches.
These are pairwise different at the end point. So they are pairwise different functions, and so are their Taylor series at 0. QED

## 8. What is used from the literature, and what is new

- Used as textbook facts: min-max, Sobolev and Rellich embedding, Riesz projections, Baire's theorem, elliptic regularity, and the Kato-Rellich theorem for type (B) families (Kato's book, Chapter VII, not opened here. The statement is quoted for a particular family as Theorem 2.13 in arXiv:1807.00917, which was opened).
- Known ingredient: factorization by the periodic ground state and homogenization of `-Laplacian + eps^{-2} V(x/eps)` (arXiv:2301.05907, Section 1). Lemma 5 is proved here directly, since it is needed for min-max values with singular `w`, on a general `Omega`, and uniformly in `lambda`.
- Known relative of Lemma 6: Proposition 3.2 of arXiv:0911.5650 (generic rational independence of one-body eigenvalues). Lemma 6 is proved here by a different argument, because the class of domains and the confining term differ.
- The question is the last sentence of Section 1.4 of arXiv:2012.04054: "We think that the ground degeneracies are generically broken at some order and even that V_N^(k) is dense in V_{N,partial}^(k)" (set names transcribed). Theorem 1 proves the second part for all `k`. Corollary 3 gives a precise form of the first part.
- Closest earlier results: arXiv:2611.15832, Theorem 3 (generic simplicity for a confined Coulomb gas, but under general symmetric N-body perturbations, not one-body potentials) and arXiv:2503.18440, Theorem 2.1 (`d = 1`, `k = 0`, always non-degenerate).
- New here, as far as the searches show: density under one-body potentials for interacting fermions, and the use of oscillating potentials to make the interaction strength a free parameter.
- First-order splitting is not claimed. Public issue #7882 (not reviewed when read) reports levels in high dimension that no one-body potential splits at first order. This does not conflict with Theorem 1, which concerns splitting at any order.
E
grep -n ";" proof.md | head
````

### TOOL RESULT  2026-12-26T06:33:46

````
(Bash completed with no output)
````

### TOOL CALL WebSearch  2026-12-26T06:33:47

````
query:
rapidly oscillating potential effective mass used to prove generic simplicity of spectrum, interacting particles, coupling constant analytic continuation to non-interacting, one-body potential generic nondegenerate many-body eigenvalues

mode:
extended
````

### TOOL CALL WebSearch  2026-12-26T06:33:48

````
query:
generic external potential many-electron Schrödinger operator all eigenvalues simple theorem "external potential" nondegenerate ground state dense set preprint 2026

mode:
extended
````

### TOOL RESULT  2026-12-26T06:33:54

````
Web search results for query: "generic external potential many-electron Schrödinger operator all eigenvalues simple theorem "external potential" nondegenerate ground state dense set preprint 2026"

Links: [{"title":"On the Original Proof by Reductio ad Absurdum of the Hohenberg-Kohn Theorem for Many-Electron Coulomb Systems","url":"https://arxiv.org/pdf/quant-ph/0504114"},{"title":"Arxiv","url":"https://arxiv.org/pdf/2604.11173"},{"title":"SCHRÖDINGER OPERATORS WITH GENERIC POTENTIALS ACHIEVE MAXIMAL RESONANCE DENSITY","url":"https://arxiv.org/html/2606.09358"},{"title":"Downloaded from www.annualreviews.org. Guest (guest) IP: 203.109.62.141 On:","url":"https://www.annualreviews.org/docserver/fulltext/physchem/74/1/annurev-physchem-062422-013259.pdf?expires=1796348488&id=id&accname=guest&checksum=900AF146267A88CC2233543B4A0C6EDB"},{"title":"Generalization of the Schrödinger Theory of Electrons","url":"https://academicworks.cuny.edu/cgi/viewcontent.cgi?article=1444&context=gc_pubs"},{"title":"Pure Point Spectrum is Generic","url":"https://arxiv.org/html/2606.12121"},{"title":"University of Rostock Department of Mathematics Dissertation","url":"https://rosdok.uni-rostock.de/file/rosdok_disshab_0000003465/rosdok_derivate_0000226312/Schwerdt_Dissertation_2026.pdf"},{"title":"Github","url":"https://laccmss.github.io/2026/assets/Lecture_Data/Roxanne_Tutchton/LACCMSS_Electronic_Structure_Determination_Tutchton.pdf"},{"title":"Barron regularity of many particle Schr\\\"odinger eigenfunctions · Pith Review","url":"https://pith.science/paper/2508.17722"}]

The search did not turn up a 2026 preprint that proves the specific theorem you described: a generic external potential making all eigenvalues of the many-electron Schrödinger operator simple. The results only touch related pieces.

- **Hohenberg-Kohn context:** A review notes that the universal density functional applies to nondegenerate electronic ground-state densities in the presence of external scalar potentials. Here, F[n] is a universal (independent of the external potential) functional for all nondegenerate electronic ground-state densities in the presence of external scalar potentials. This is the setting where nondegeneracy matters, but it isn't a genericity theorem.
- **Simplicity of the ground state:** A Rostock dissertation states that for a non-magnetic Schrödinger operator, the ground-state eigenspace is one-dimensional. the eigenspace of E0 is one-dimensional spanned by an eigenfunction ϕ that is strictly positive almost everywhere in R^n. This is a general fact for single-particle operators, not a result about generic potentials in the many-electron case.
- **Generic potentials elsewhere:** Papers on generic potentials exist for other operators. One concerns discrete Schrödinger operators on ℓ^∞(ℤ), where an assertion holds for a generic V if there is a dense G_δ set of V's for which the assertion is true. Another shows Schrödinger operators with generic potentials achieve the maximal possible density of resonances. The dense G_δ framing is likely the template a genericity-of-simple-spectrum theorem would use, but these papers do not address many-electron operators.

To find the result you want, try searching arXiv math-ph or math.SP for "generic potential" with "simple spectrum" or "Wigner–von Neumann" type genericity, and for "Hohenberg-Kohn" with "generic" or "v-representability." I can run one more search on those terms if you'd like.


````

### TOOL RESULT  2026-12-26T06:33:54

````
Web search results for query: "rapidly oscillating potential effective mass used to prove generic simplicity of spectrum, interacting particles, coupling constant analytic continuation to non-interacting, one-body potential generic nondegenerate many-body eigenvalues"

Links: [{"title":"On the spectrum of a Schroedinger operator perturbed by a fast oscillating potential","url":"https://arxiv.org/pdf/math-ph/0505068"},{"title":"Spectral asymptotics for the Schr\\\"odinger operator on the line with spreading and oscillating potentials","url":"https://arxiv.org/pdf/1609.01990"},{"title":"Asian Research Journal of Mathematics 2(1): 1-19, 2017; Article no.ARJOM.31160","url":"https://arxiv.org/pdf/1706.02404"},{"title":"Scattering resonances for highly oscillatory potentials","url":"https://arxiv.org/pdf/1509.04198"},{"title":"Discrete Schrödinger operators with decaying and oscillating potentials","url":"https://www.researchgate.net/publication/356389177_Discrete_Schrodinger_operators_with_decaying_and_oscillating_potentials"},{"title":"Spectral asymptotics for the Schrödinger operator on the line with spreading and oscillating potentials","url":"https://arxiv.org/html/1609.01990"},{"title":"Generic continuous spectrum for multi-dimensional quasiperiodic Schrödinger operators with rough potentials","url":"https://arxiv.org/html/1712.01782"},{"title":"Schrödinger Operators with Rapidly Oscillating Potentials","url":"https://link.springer.com/article/10.1007/s00020-007-1501-5"},{"title":"arXiv:2108.05083v2 [math.SP] 13 Dec 2022 DISCRETE SCHR¨ODINGER OPERATORS WITH","url":"https://arxiv.org/pdf/2108.05083"}]

The search didn't find the specific technique you described: a rapidly oscillating potential used to generate an effective mass, applied to interacting particles, with analytic continuation in the coupling constant to a non-interacting limit. The results cover related ground, mostly one-body operators.

- **Generic simplicity via perturbation:** An Asian Research Journal paper (arXiv 1706.02404) shows that a suitable perturbation potential on the n-dimensional torus can make the spectrum of a Schrödinger-type operator generically simple. It uses Rayleigh-Schrödinger perturbation theory and argues that the spectrum splits generically at first order. This is the closest match to "generic simplicity," but it concerns a single particle on a torus, not interacting particles.
- **Rapidly oscillating potentials:** Several papers study the spectra of Schrödinger operators with fast-oscillating perturbations, including arXiv math-ph/0505068 and a Springer paper (s00020-007-1501-5). Those results concern essential spectrum and negative eigenvalue bounds, not generic nondegeneracy of many-body eigenvalues.
- **Effective potentials:** An arXiv paper (1609.01990) reports that the low-lying spectrum of an oscillating-potential operator is governed by a non-trivial effective potential. This is the closest hit to the "effective mass" idea, though it is for a one-body problem.
- **Generic spectral properties:** An arXiv paper (1712.01782) discusses generic continuous spectrum for quasiperiodic operators and cites Simon's "Wonderland Theorem" for generic properties of operator families. That may be useful background for the analytic-continuation or genericity argument.

A more targeted search would likely help, for example "Schrödinger operator generic simple spectrum many-body Hellmann-Feynman" or "generic nondegeneracy eigenvalues N-body Schrödinger operator Simon." I'd also check Barry Simon's and Klaus Hornberger-style papers on generic properties of quantum spectra, though I haven't verified those are the source.


````

### TOOL CALL Bash  2026-12-26T06:34:08

````
command:
cd /WORK/out; T=/TOOLS/read_paper.py
python3 -I $T 2604.11173 2>/dev/null | head -9 | cut -c1-1300; python3 -I $T 2606.09358 2>/dev/null | head -9 | cut -c1-500
sed -i 's/F(s) = Tr\[((A+B(s)-mu(s))^2 P(s)\]/F(s) = Tr[(A+B(s)-mu(s))^2 P(s)]/' proof.md; grep -c 'Tr\[(A+B(s)' proof.md
python3 -I /TOOLS/list_issues.py PC-4746 | tail -2; python3 -I $T 1807.00917 | head -9 | cut -c1-900
python3 - <<'E'
import scipy,platform;print(scipy.__version__,platform.python_version())
E
````

### TOOL CALL WebSearch  2026-12-26T06:34:09

````
query:
github.io OR zenodo.org "non-degenerate" OR "simple spectrum" generic one-body potential interacting fermions Garrigue conjecture density of nondegenerate potentials solved

mode:
extended
````

### TOOL RESULT  2026-12-26T06:34:12

````
cache file: /PAPERS/2604.11173.txt (2116 lines)
# Sluggish quantum mechanics of noninteracting fermions with spatially varying effective mass

arXiv:2604.11173 (fetched 2026-12-26)

## Abstract

We analyze a class of one-dimensional quantum systems characterized by a position-dependent kinetic term arising as the continuum limit of an inhomogeneous tight-binding model with spatially varying hopping amplitudes. In this limit, the Schrodinger equation takes the so-called BenDaniel-Duke form with an effective mass, scaling as $m_{eff}(x) = m_{eff}|x|^{\alpha}$ with $\alpha > 0$, leading to a framework we term sluggish quantum mechanics, where particle motion is progressively suppressed at larger distances. Both without any external potential and with $V_{ext}(x)=\frac{1}{2}m_{eff}\omega^2 |x|^{\alpha+2}$, we obtain the eigenfunctions and the quantum propagators exactly. We then investigate the problem of $N$ noninteracting spinless fermions in the trap, determining the many-body ground-state wavefunction and the joint probability density function of the positions of the $N$ fermions. We show that the many-body quantum probability density in the ground state forms a determinantal point process whose correlation kernel can be computed for any $N$, giving access to the average density as well as higher order correlation functions for any finite $N$. Moreover, we analyze the scaling form of this kernel in the large $N$ limit in the bulk, near the edge, and close to the origin. 

cache file: /PAPERS/2606.09358.txt (1357 lines)
# Schroedinger operators with generic potentials achieve maximal resonance density

arXiv:2606.09358 (fetched 2026-12-26)

## Abstract

We show that for a generic real or complex-valued compactly supported potential, the corresponding Schroedinger operator achieves maximal resonance density, in the sense that its integrated resonance counting function achieves the optimal asymptotic upper bound. For odd dimensions this follows from results of Dinh-Vu once we adapt an argument of Christiansen Hislop. The proof for even dimensions constitutes the bulk of the paper, and we prove several new results on resonances which have analogue

1
0 issue(s) name PC-4746
cache file: /PAPERS/1807.00917.txt (1942 lines)
# Generic Simplicity of Spectral Edges and Applications to Homogenization

arXiv:1807.00917 (fetched 2026-12-26)

## Abstract

We consider the spectrum of a second-order elliptic operator in divergence form with periodic coefficients, which is known to be completely described by Bloch eigenvalues. We show that under small perturbations of the coefficients, a multiple Bloch eigenvalue can be made simple. The Bloch wave method of homogenization relies on the regularity of spectral edge. The spectral tools that we develop, allow us to obtain simplicity of an internal spectral edge through perturbation of the coefficients. As a consequence, we are able to establish Bloch wave homogenization at an internal edge in the presence of multiplicity by employing the perturbed Bloch eigenvalues. We show that all the crossing Bloch modes contribute to the homogenization at the internal edge and that higher and lower modes do not contribute to the homogenization process.

1.16.3 3.12.9
````

### TOOL RESULT  2026-12-26T06:34:18

````
Web search results for query: "github.io OR zenodo.org "non-degenerate" OR "simple spectrum" generic one-body potential interacting fermions Garrigue conjecture density of nondegenerate potentials solved"

Links: [{"title":"BUILDING KOHN-SHAM POTENTIALS FOR GROUND AND EXCITED STATES LOUIS GARRIGUE","url":"https://arxiv.org/pdf/2101.01127v1"},{"title":"[PC-4745] Solution: No: 3-fold ground and first excited levels of 6 fermions (d >= 15) that no potential splits at first order · Issue #7882 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/7882"},{"title":"PhD Thesis Few-Body Systems in Low-Dimensional Geometries","url":"https://phys.au.dk/fileadmin/user_upload/Phd_thesis/thesis_artem.pdf"},{"title":"arXiv:2211.16627v1 [physics.chem-ph] 29 Nov 2022","url":"https://pure.mpg.de/rest/items/item_3479534_1/component/file_3479535/content?download=true"},{"title":"arXiv:1906.03191v3 [math-ph] 14 Dec 2020 HOHENBERG-KOHN THEOREMS FOR","url":"https://arxiv.org/pdf/1906.03191"},{"title":"Non-interacting fermions at finite temperature in a $d$-dimensional trap: universal correlations","url":"https://arxiv.org/pdf/1609.04366"},{"title":"arXiv:2012.04054v2 [math-ph] 20 Jun 2021 SOME PROPERTIES OF THE","url":"https://arxiv.org/pdf/2012.04054"},{"title":"Geometry of Degeneracy in Potential and Density Space","url":"https://quantum-journal.org/papers/q-2023-02-09-918/pdf/"},{"title":"Geometry of Degeneracy in Potential and Density Space","url":"https://arxiv.org/html/2206.12366v3"}]

I ran one search, and it didn't turn up a confirmed resolution of the Garrigue conjecture. The results do cover the background and one recent claim.

- **Garrigue's conjecture (2021 arXiv preprint):** In "Building Kohn-Sham potentials for ground and excited states," Garrigue conjectures that pure-state representability holds in d = 2 but not d = 3 for the density set. [arxiv.org/pdf/2101.01127v1](https://arxiv.org/pdf/2101.01127v1) He proves non-degeneracy of one-body eigenstates in d = 1 for any potential in (L¹ + L∞)(ℝ). [arxiv.org/pdf/2101.01127v1](https://arxiv.org/pdf/2101.01127v1)
- **Related Garrigue work:** The potential-to-ground-state paper (arXiv:2012.04054) studies degeneracies and shows the ground-state energy map is singular on degenerate potentials without interactions. [arxiv.org/pdf/2012.04054](https://arxiv.org/pdf/2012.04054)
- **Recent claim of a solution:** A GitHub issue from the OpenRSI physics-commons repository (issue #7882, posted recently) claims a counterexample. It says that for N = 6 spinless fermions and every d ≥ 15, there is a configuration where ground and first excited levels are triply degenerate and no one-body potential splits them at first order. It also says d = 3 with a radial or Coulomb interaction is not decided by the example. [github.com/OpenRSI-Foundation/physics-commons/issues/7882](https://github.com/OpenRSI-Foundation/physics-commons/issues/7882) This is an unreviewed issue post, not a peer-reviewed or published result, so treat it as unverified.
- **Not found:** I found no Zenodo record and no peer-reviewed publication that formally settles the conjecture.


````

## ASSISTANT  2026-12-26T06:34:21

No prior solution has turned up and the issue list is still empty. I'll write the remaining deliverables and do the final run.

### TOOL CALL Bash  2026-12-26T06:34:52

````
command:
cd /WORK/out; sed -i 's/one core, a few minutes/one core, under one minute/' verify.py
rm -f runs/v1.log; rmdir runs; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c " ok" check_output.txt; tail -7 check_output.txt; ls
cat > README.md <<'E'
# Density of non-degenerate binding potentials for interacting fermions: yes, for all d, N, k

**Result.** Let `v` be a potential whose `k`-th energy lies strictly below the essential spectrum. For every `delta > 0` there is a bounded one-body potential `b` with sup norm below `delta`
such that `E_k(v+b)` is a simple eigenvalue strictly below the essential spectrum. This holds for all `d, N >= 1`, all `k >= 0`, all `Omega` and all `w` in the question.
So the answer to the question is yes. This proves the density statement in the last sentence of Section 1.4 of arXiv:2012.04054.

## Claims

1. **Theorem 1.** The density statement above, for the whole question. (`proof.md`, Sections 4 to 6.)
2. **Effective kinetic energy (Lemma 5).** For the bounded potentials `u = eps^-2 sum_l q(x_l/eps)`, `q = phi''/phi`, `phi = 1 + lambda cos(2 pi y)`, every min-max level of `T + sum(v+theta g+u) + W`, with `g` a fixed confining function and `theta > 0`, converges as `eps -> 0`
   to that of `tau T + sum(v+theta g) + W`, with `tau = (1-lambda^2)^{3/2}/(1+lambda^2/2)`. (Section 2.)
3. **Transfer to coupling zero.** If a discrete level were exactly `m`-fold (`m >= 2`) for all potentials in an open ball, then for every smooth bounded `u` the non-interacting operator with potential `u+g` would have an eigenvalue of multiplicity at least `m`. (Sections 4 and 5.)
4. **One-body lemma (Lemma 6).** For generic smooth bounded `u`, the one-body levels of `-Laplacian+u+g` are simple and all sums over `N` different levels are different. (Section 3.)
5. **Corollaries.** Generic potentials (a residual set) have only simple eigenvalues below the essential spectrum. Every degenerate discrete level is split completely at some finite order, for an open dense set of directions. (Section 7.)

## How to reproduce

`python3 -I verify.py` (numpy, scipy, sympy, one core, under one minute). Output: `check_output.txt`.
The program checks the exact identities of the proof symbolically and tests the lemmas on concrete systems. The main test is an interacting pair on an interval with a singular `w` and a tuned potential for which two levels coincide.
The infinite-dimensional statements are proved in `proof.md`. The floating point tests are not part of the proof. A wrong value of `tau` and a repeated Vandermonde node serve as negative controls.

## Closest earlier results

- arXiv:2503.18440, Theorem 2.1: `d = 1`, `k = 0`, the level is always simple. Nothing there on `k >= 1` or `d >= 2`.
- arXiv:2611.15832, Theorem 3: generic simplicity for a confined Coulomb gas in `R^3`, but under general symmetric N-body perturbations. Here only one-body potentials are changed.
- arXiv:2012.04054, Corollary 1.7: criteria for first-order splitting. Density is stated there as a belief.
- Homogenization with a potential of size `eps^-2` is known (for example arXiv:2301.05907). Its use to vary the interaction strength in a genericity proof was not found elsewhere.

## What stays open

Nothing in the question as stated. The separate conjecture about first-order splitting is not addressed. The proof gives no rate and no explicit `b`.
Particles with spin and a spin-independent Hamiltonian are not covered. There the spin multiplets stay degenerate for every potential.
E
cat > sources.md <<'E'
# Sources opened
- https://arxiv.org/abs/2012.04054 (Garrigue). Definitions in Section 1.1, Corollary 1.7, and the density conjecture at the end of Section 1.4.
- https://arxiv.org/abs/2503.18440 (Corso). Theorem 2.1 and Remark 2.5: the ground state is non-degenerate for d = 1. The abstract page of version 2 was also read.
- https://arxiv.org/abs/2206.12366. Abstract and section headings, Theorem 8: degeneracy geometry, finite lattice systems.
- https://arxiv.org/abs/2605.31368 (Helffer). Abstract, Section 1.3 and Section 2.1: generic simplicity under a first-order splitting hypothesis.
- https://arxiv.org/abs/2611.15832. Theorems 2 and 3 and the start of Appendix A: generic S_N-simple spectrum for a confined Coulomb gas under general symmetric N-body perturbations.
- https://arxiv.org/abs/0911.5650 (Mason and Sigalotti). Section 1, Proposition 3.2 and Lemma 3.3: generic rational independence of one-body eigenvalues.
- https://arxiv.org/abs/2301.05907 (Dorodnyi). Abstract and Section 1: factorization by the periodic ground state and effective operator for a potential of size eps^-2.
- https://arxiv.org/abs/1807.00917. Abstract and Theorem 2.13: statement of the Kato-Rellich theorem for a type (B) family.
- https://arxiv.org/abs/2604.11173 and https://arxiv.org/abs/2606.09358. Abstracts only, found in the search and not related to the claim.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7882. Claimed example (d >= 15, N = 6) of degenerate levels that no one-body potential splits at first order. Not reviewed when read.
- https://lgarrigue.github.io. Publication list: no title on generic non-degeneracy.
- https://math.berkeley.edu/~ztao/nondeg.pdf (Tao and Yang). Abstract and Theorem 1.1: band edges of periodic one-body operators, not many-body.

Not opened: Kato, Perturbation Theory for Linear Operators, Chapter VII (standard reference for the Kato-Rellich theorem).
E
D=$(date -u "+%Y-%m-%d %H:%M"); cat >> log.md <<E
- 2026-12-26 06:21 UTC. Session start. Public issue search: no submission on this problem.
- $D UTC. Entry covering the session up to here. The large-barrier route was dropped before any work on its open step. New route: oscillating one-body potentials change the effective mass, which makes the coupling of w a free parameter, and analytic continuation reaches the non-interacting operator.
- $D UTC. Checks: the first run failed because the grids were too coarse and because tuning the strength of w gave no crossing. The system was changed (tuned potential, finer grids), and one comparison at a single eps was replaced by a convergence test in eps. All checks pass now.
- $D UTC. Proof written and checked again step by step. Perturbations can be taken small in sup norm. The sign of w and the regularity of the domain are not needed.
- $D UTC. Repeated the search (web, personal pages, Zenodo, public issues). No earlier proof found.
E
cat > ../runs/mk.py <<'E'
import json,sys
d=dict([setup field],claim="full solution",
title="Yes: tiny one-body potentials make any discrete level of interacting fermions simple (all d, N, k)",
open_part="The whole question: density of potentials with a simple k-th level among those with a discrete k-th level, for all d, N, k, w and Omega. It was stated as a belief at the end of Section 1.4 of arXiv:2012.04054 and was known only for d = 1, k = 0.",
builds_on="None",
result="The answer is yes. If $E_k(v)$ lies strictly below the essential spectrum, then for every $\\delta>0$ there is a bounded one-body potential $b$ with sup norm below $\\delta$ such that $E_k(v+b)$ is a simple eigenvalue strictly below the essential spectrum. This holds for all $d,N\\ge1$, all $k\\ge0$ and every $\\Omega$ and $w$ in the question. The proof assumes a level that is exactly $m$-fold, $m\\ge2$, on an open ball of potentials. Bounded potentials that oscillate on scale $\\epsilon$ with size $\\epsilon^{-2}$ change the kinetic energy $T$ to $\\tau T$ with $\\tau<1$ in the limit, so the exact degeneracy also holds for $\\tau T+v+w$ on an open set of $(v,\\tau)$. Dividing by $\\tau$ makes the strength of $w$ a free parameter, and analytic continuation to strength zero gives an $m$-fold level of a non-interacting operator whose potential can be chosen freely. A one-body lemma shows that for a generic potential all sums of $N$ different one-body levels are different, which is a contradiction. As corollaries, generic potentials have only simple discrete levels, and every degeneracy is split completely at some finite order for an open dense set of directions.",
checker_note="The proof is written in full in proof.md. verify.py checks its exact identities symbolically and tests each lemma on concrete systems, including an interacting pair with a singular w and a tuned degenerate level, with negative controls.",
sources=["Garrigue, Some properties of the potential-to-ground state map in quantum mechanics, https://arxiv.org/abs/2012.04054, definitions, Corollary 1.7 and the conjecture at the end of Section 1.4",
"Corso, A non-degeneracy theorem for interacting fermions in one dimension, https://arxiv.org/abs/2503.18440, Theorem 2.1 and Remark 2.5",
"arXiv:2611.15832, https://arxiv.org/abs/2611.15832, Theorems 2 and 3, closest generic simplicity result (N-body perturbations)",
"Mason and Sigalotti, https://arxiv.org/abs/0911.5650, Proposition 3.2, generic rational independence of one-body eigenvalues",
"Dorodnyi, https://arxiv.org/abs/2301.05907, Section 1, factorization and effective operator for potentials of size eps^-2",
"Generic Simplicity of Spectral Edges and Applications to Homogenization, https://arxiv.org/abs/1807.00917, Theorem 2.13, statement of the Kato-Rellich theorem for type (B) families",
"Helffer, https://arxiv.org/abs/2605.31368, Theorem 2.14, generic simplicity under a first-order splitting hypothesis",
"arXiv:2206.12366, https://arxiv.org/abs/2206.12366, Theorem 8, finite lattice systems",
"Public issue #7882, https://github.com/OpenRSI-Foundation/physics-commons/issues/7882, claimed levels that do not split at first order (not reviewed when read)"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0",
notes=["Method: oscillating potentials give an effective mass, the coupling becomes a free parameter, analytic continuation to the non-interacting case",
"Hypotheses: exactly those of the question. The sign of w and the regularity and connectedness of the domain are not used",
"Open: nothing in the question as stated. First-order splitting is a separate conjecture and is not claimed. No rate and no explicit b",
"Closest earlier results: arXiv:2503.18440 (d = 1, k = 0 only) and arXiv:2611.15832 (generic N-body perturbations of a confined Coulomb gas). New: only one-body potentials are changed, for all d, N, k and all admissible w",
"The numerical tests support the lemmas but are not part of the proof",
"The Kato-Rellich theorem for type (B) families is used as a textbook fact"],
[setup field])
assert len(d["title"])<=110
json.dump(d,open(sys.argv[1],"w"),indent=1)
E
python3 -I ../runs/mk.py summary.json; grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt; grep -niE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|user" * ; cat log.md | head -8 | cut -c1-120
echo "Status: proof complete, deliverables written in out/. Remaining: none." >> ../notes.md
````

### TOOL RESULT  2026-12-26T06:35:12

````
exit 0
20

CLAIM 1: PASS  (density theorem: proof.md Sections 1 to 6, tested here on an interacting pair)
CLAIM 2: PASS  (effective kinetic energy lemma: identities exact, limit tested for N=2 with singular w)
CLAIM 3: PASS  (transfer to the non-interacting operator: proof.md Section 5, mechanism tested)
CLAIM 4: PASS  (one-body lemma: identities exact, second variation tested)
CLAIM 5: PASS  (corollaries: proof.md Section 7, breaking order tested)
time 20 s
__pycache__
check_output.txt
log.md
proof.md
sources.md
verify.py
grep: __pycache__: Is a directory
# Log
- 2026-12-25 22:30 UTC. Read the problem entry. No earlier solution is listed.
- 2026-12-25 22:35 UTC. Read the key parts of the sources and searched for newer work. No proof of the interacting case 
- 2026-12-25 22:39 UTC. First grid probe done. The symmetric doublet splits at first order. The trap scan was confounded
- 2026-12-25 22:40 UTC. Exact residue test and tunnelling gap test done. Both agree with the planned rank argument.
- 2026-12-25 22:41 UTC. Wrote the plan. One hard step remains: the large-barrier limit for singular pair potentials.
- 2026-12-26 00:23 UTC. Did the prior-work search. No proof of the one-body density statement found. Closest: arXiv:2611
- 2026-12-26 06:21 UTC. Session start. Public issue search: no submission on this problem.
````

### TOOL CALL Bash  2026-12-26T06:35:17

````
command:
cd /WORK/out; ls __pycache__ && rm -r __pycache__; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']))"; ls; python3 -I /TOOLS/list_issues.py PC-4746 | tail -1
````

### TOOL RESULT  2026-12-26T06:35:18

````
verify.cpython-312.pyc
[setup value] full solution 98
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
0 issue(s) name PC-4746
````

## ASSISTANT  2026-12-26T06:35:19

Done.

## USER  2026-12-26T06:47:31

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T06:47:33

````
command:
cd /WORK; date -u; wc notes_review.md; head -c 14000 notes_review.md; ls -la out
````

### TOOL RESULT  2026-12-26T06:47:34

````
Sat Dec 26 06:47:34 UTC 2026
  111  1924 11005 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2611.15832, Theorem 3 (generic simple spectrum for a confined Coulomb gas, but under general symmetric N-body perturbations). For one-body potentials only arXiv:2503.18440, Theorem 2.1 (d = 1, k = 0).
[setup line removed]

# Review report on the submission for PC-4746

## 1. Does it settle the whole question?

The question, part by part, from the problem entry:

| Part of the question | Status | Claim that settles it |
|---|---|---|
| All d >= 1, all N >= 1 | settled | Theorem 1 has no restriction on d or N |
| Omega open, connected, Lipschitz | settled | Theorem 1 holds for every open set (connected and Lipschitz are not used) |
| w even, nonnegative, in L^p+L^inf, with p = 1, p > 1, p = d/2 | settled | Lemma 1 uses exactly these exponents. The sign of w is not used |
| v real in L^p+L^inf, Dirichlet conditions, antisymmetric functions | settled | Section 0, form domain H^1_0, antisymmetric part |
| min-max energies from k = 0 with multiplicity, each k >= 0 | settled | Theorem 1 is for every k >= 0 |
| k-th energy a simple eigenvalue strictly below the essential spectrum | settled | Theorem 1 gives E_k(v+b) simple and E_k(v+b) < Sigma(v+b) |
| dense in the L^p+L^inf norm in {E_k below the essential spectrum} | settled | the perturbation b is bounded with sup norm below delta, and the L^p+L^inf norm is at most the sup norm |

No word of the question was narrowed. "For all" was not turned into "for large". No hypothesis was added. The norm and the model are those of the entry.
The definitions agree with arXiv:2012.04054, Section 1.1, eq. (4) and the line after it, which I read.
The claim type "full solution" is right.

## 2. What I checked and how

### Statement
The result answers the entry as stated. The open statement is quoted correctly. I read it in arXiv:2012.04054 at the end of Section 1.4:
"We think that the ground degeneracies are generically broken at some order and even that V_N^(k) is dense in V_{N,partial}^(k)."

### Proof, line by line
I read all of `proof.md`. I found no gap. Notes on each step:

- Lemma 1 (form bounds). Correct. The critical case p = d/2 is handled by truncation and dominated convergence, which gives relative bound zero.
- Lemma 2 (continuity of E_j and of Sigma). Correct. The two-sided bound is uniform in j, so the supremum is continuous too.
- Lemma 3 (exact degeneracy persists in an isolated cluster). Correct. F(s) is defined globally and is analytic near each point through the Riesz projection.
- Lemma 4 (removing the truncation of g). Correct. Monotone in n, and the compactness argument gives the reverse inequality.
- Lemma 5 (effective kinetic energy). Correct. I rederived the substitution identity and the value of tau by hand.
  tau = 1/(mean(phi^2) mean(phi^-2)) is the one-dimensional homogenized coefficient for the weight phi^2. The lower bound uses that P_n kappa_n does not depend on X_b, which makes the integration by parts exact.
  The lemma is uniform for lambda_n -> lambda, including lambda = 0. This is needed for (4.4) and I tested it (see TA2 below).
- Lemma 6 (one-body levels). Correct. I rederived the recursion b_k, the identity for int beta b_2, formula (3.3) and formula (3.4). The induction on n and the Vandermonde step are sound.
- Section 4, Step 1. Correct. Minimal multiplicity plus the two open gaps force all m indices to coincide on a ball.
- Section 4, Step 2. Correct. The sandwich E_j(v) <= E_j(v + theta g^n) <= E_j(v + 2g) keeps both gaps open on the whole path, so Lemma 3 applies.
- Section 4, Step 3. Correct. This is the new idea. For fixed eps the map lambda -> u_{eps,lambda} is analytic into L^inf and starts at 0, so the path starts inside the ball of exact degeneracy.
  The gaps stay open on the whole 
[... 7565 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:47:34

````
command:
python3 -I /TOOLS/list_issues.py PC-4746 | tail -3
````

### TOOL RESULT  2026-12-26T06:47:35

````
0 issue(s) name PC-4746
````

### TOOL CALL Bash  2026-12-26T06:48:09

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 2012.04054 --grep "epsilon" | cut -c1-500 | head -12
for p in 1807.00917 1405.7912 math/0204060 1111.4475 1608.07540; do echo "== $p"; python3 -I $T $p --grep "VII" 2>/dev/null | cut -c1-400 | head -8; done
python3 -I $T 1405.7912 --lines 5026-5050 | cut -c1-900; python3 -I $T math/0204060 --lines 60-96 | cut -c1-400
````

### TOOL CALL WebSearch  2026-12-26T06:48:10

````
query:
Kato "Perturbation Theory for Linear Operators" Chapter VII "Theorem 3.9" selfadjoint holomorphic family compact resolvent eigenvalues holomorphic functions "Remark 4.22" type (B)

mode:
standard
````

### TOOL RESULT  2026-12-26T06:48:13

````
74: $\displaystyle L^{p}+L^{\infty}_{\varepsilon}\vcentcolon=\left\{f\in(L^{p}\hskip-2.84544pt+L^{\infty})(\mathbb{R}^{d},\mathbb{R})\hskip 2.84544pt\bigr|\hskip 2.84544pt\forall\varepsilon>0,\exists g_{\varepsilon},h_{\varepsilon},\hskip 2.84544ptf\hskip-2.84544pt=g_{\varepsilon}\hskip-2.84544pt+h_{\va
   76: $\mathcal{V}=L^{p}+L^{\infty}_{\varepsilon}$ depending on the situation. When we work under the condition that $0\leqslant w\in L^{p}+L^{\infty}_{\varepsilon}$, the HVZ theorem [ 63 , 59 , 25 , 35 ] says that $E^{(0)}_{N-1}(v)=\Sigma_{N}(v)$ whenever $v\in L^{p}+L^{\infty}_{\varepsilon}$. We now int
  101: Take $\mathcal{V}=(L^{p}+L^{\infty})(\mathbb{R}^{d},\mathbb{R})$, $p$ as in ( 1 ), and take $w\in L^{p}+L^{\infty}_{\varepsilon}$ with $w\geqslant 0$. Then $\cap_{n=1}^{N}\mathcal{V}_{n,\partial}^{(0)}$ is path-connected.
  155: $(iii-\textup{Local weak-strong continuity}).$ Let $p$ be as in ( 1 ), with $p>d/2$ when $d\geqslant 3$, $w\in L^{p}+L^{\infty}_{\varepsilon}$, $w\geqslant 0$ and $\mathcal{V}=(L^{p}+L^{\infty}_{\varepsilon})(\Omega,\mathbb{R})$ in the definition ( 4 ) of $\mathcal{V}_{N}^{(0)}$. Let $\Lambda\subset
  159: resp. weakly and strongly in $(L^{p}+L^{\infty})(\Omega,\mathbb{R})$. Then $E^{(0)}_{N}(v_{n})\rightarrow E^{(0)}_{N}(v)$ and for $n$ large enough $v_{n}\in\mathcal{V}_{N,\partial}^{(0)}$. Moreover, for any sequence $\Psi_{n}$ of approximate minimizers, that is satisfying $\mathcal{E}_{v_{n}}(\Psi_{
  291: $\displaystyle v=\rho_{w=0}^{-1}\left(x\mapsto\mathds{1}_{-\Delta+v\leqslant\varepsilon_{\textup{F}}}(x,x)\right),\hskip 28.45274pt\rho=x\mapsto\mathds{1}_{-\Delta+\rho_{w=0}^{-1}(\rho)\leqslant\varepsilon_{\textup{F}}}(x,x),$
  293: where the Fermi level ${\varepsilon_{\textup{F}}\in\mathbb{R}}$ is such that only the first $N$ orbitals are taken, and $\mathds{1}_{A}$ denotes the spectral projection of a self-adjoint operator $A$.
  328: The set $L^{p}+L^{\infty}_{\varepsilon}$ is a closed subspace, it is the closure of $L^{p}$ in $L^{p}+L^{\infty}$.
  332: If in the definition of $\mathcal{V}_{N,\partial}^{(0)}$, we replace $L^{p}+L^{\infty}$ by $L^{p}+L^{\infty}_{\varepsilon}$, then $\cap_{n=1}^{N}\mathcal{V}_{n,\partial}^{(0)}$ is path-connected as well, as can be seen from our proof.
  336: As proved in [ 37 , Thm 3.11, Thm 3.12, Thm 3.13] the set of binding potentials $\mathcal{V}_{N,\partial}^{(0)}\cap L^{p}$ is dense in $L^{p}$. We can see it by approaching $v\in L^{p}$ with a sequence $v_{n}=v-\sum_{i=1}^{N}L_{n}\mathds{1}_{B_{r_{n}}(y_{i}^{n})}$ where $L_{n}$ and $r_{n}$ are chose
  646: $\displaystyle\mathbb{D}\big([\psi],[\varphi]\big)^{4}\leqslant\left({\rm Tr}\,\left|P_{\varphi}-P_{\Psi}\right|\right)^{2}\leqslant(1+\varepsilon)\mathbb{D}\big([\psi],[\varphi]\big)^{4}+\frac{4\left|\left<\psi,\varphi\right>\right|^{2}}{\varepsilon}$
  648: for any $\varepsilon>0$. Finally, for any $c>1$, and any $\psi,\varphi\in H^{k}_{\textup{p}}$,
== 1807.00917
== 1405.7912
  993: The family $(\mathcal{M}_{x,\xi})_{(x,\xi)\in\mathbb{R}^{m}\times\mathbb{R}^{m}}$ is analytic of type (B) in the sense of Kato [ 119 , Chapter VII] .
 2326: Les Essais , Livre I, Chapitre XXVIII, Montaigne
12403: Epistulae morales ad Lucilium , LXXXVIII, Seneca
== math/0204060
   52: see also [ 2 ] and [ 6 ] , VII, 3.9.
== 1111.4475
 1254: ###### 6.1 Theorem ( [ 7 ] , [ 6 , VII.4.1] ) .
 1945: This claim can be shown along the lines of the proof of [ 20 , VII Thm. 4.2] :
== 1608.07540
 5026: #### 8.5. Towards analytic families
 5027: 
 5028: ##### 8.5.1. Kato-Rellich’s theorem
 5029: 
 5030: In Section 8.4 , we proved that $(\mathfrak{L}^{[0]}_{\zeta})_{\zeta\in\mathbb{R}}$ is an “analytic family” . In fact, this comes from the general theory of Kato (see [ 119 , Chapter 7] and also the older reference [ 174 ] ).
 5031: 
 5032: ###### Theorem 8.31 .
 5033: 
 5034: Let us consider a family of self-adjoint operators with compact resolvents $(\mathfrak{L}_{\zeta})_{\zeta\in\mathbb{R}}$. We assume that
 5035: 
 5036: (1)
[... 3158 more characters cut ...]
````

### TOOL RESULT  2026-12-26T06:48:18

````
Web search results for query: "Kato "Perturbation Theory for Linear Operators" Chapter VII "Theorem 3.9" selfadjoint holomorphic family compact resolvent eigenvalues holomorphic functions "Remark 4.22" type (B)"

Links: [{"title":"Regular propagators of bilinear quantum systems","url":"https://arxiv.org/pdf/1406.7847"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/download/pdf_1/euclid.jmsj/1261415781"},{"title":"Generic Simplicity of Spectral Edges and Applications to Homogenization","url":"https://arxiv.org/pdf/1807.00917"},{"title":"Perturbation Theory for Pseudo Lapacians","url":"https://arxiv.org/pdf/2303.10424"},{"title":"Spectral perturbation bounds for selfadjoint operators","url":"https://arxiv.org/pdf/0704.0872"},{"title":"Dirac Eigenvalues of higher Multiplicity","url":"https://arxiv.org/pdf/1501.04045"},{"title":"Combined Effects of Homogenization and Singular Perturbations : A Bloch Wave Approach","url":"https://arxiv.org/pdf/2011.11137"},{"title":"Kato  PerturbationTheoryforLinearOperators","url":"https://nessie.ilab.sztaki.hu/~kornai/2023/Hopf/Resources/Kato__PerturbationTheoryforLinearOperators.pdf"},{"title":"CMAProcVol13 Chapter9 2","url":"https://maths.anu.edu.au/files/CMAProcVol13-Chapter9_2.pdf"},{"title":"Access this book","url":"https://www.springer.com/9783540586616"}]

The search turned up secondary sources that cite Theorem VII.3.9 but nothing that confirms Remark 4.22 or the type (B) material directly.

- **Theorem VII.3.9 as cited elsewhere:** One paper states it for a self-adjoint holomorphic family of type (A) on a neighborhood of a real interval, with compact resolvent, and attributes it to Kato's Chapter VII, Theorem 3.9 (arXiv 1406.7847 gives the type (A) definition and the theorem; the family satisfies T(z)* = T(z̄) and has a compact resolvent). A second source restates it for a family with compact resolvent for all ζ in the domain, again citing VII.§3.5, Thm. 3.9 (arXiv 1501.04045).
- **Type (B):** A 2011 paper defines a type (B) family as one that generates a holomorphic family of forms of type (a) (arXiv 2011.11137). Another paper says that self-adjointness together with compact resolvent makes a family self-adjoint holomorphic of type (B) and refers to Kato for the definitions (arXiv 1807.00917).
- **Eigenvalues:** A source on pseudo-Laplacians notes that, by Kato's analysis in VII §1.3, eigenvalues and eigenprojections of a holomorphic family are locally given by branches of analytic functions, holomorphic except at most at algebraic branch points (arXiv 2303.10424). This is a general statement, not a restatement of a specific theorem number.
- **Remark 4.22:** None of the results mention it, so I could not verify its content or whether it concerns type (B).
- **Source text:** The Kato book itself appeared in results as a scanned PDF hosted by a university site, but the search snippets did not include its Chapter VII text.

To verify the exact statements, check the book's Chapter VII §3 and Remark 4.22 directly, or look for a paper that cites Remark 4.22 by number.


````

### TOOL CALL Bash  2026-12-26T06:48:47

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 1406.7847 2>/dev/null | sed -n '2,5p'; python3 -I $T 1406.7847 --grep "3.9" 2>/dev/null | cut -c1-900 | head -6
echo ==; python3 -I $T 1501.04045 2>/dev/null | sed -n '2,5p'; python3 -I $T 1501.04045 --grep "Thm. 3.9" 2>/dev/null | cut -c1-900 | head -4
echo ==; python3 -I $T 1111.4475 --grep "Rellich" | cut -c1-600 | head -8; python3 -I $T math/0204060 --lines 40-53 | cut -c1-300
echo ==; python3 -I $T 2012.04054 --lines 70-80 | cut -c1-1200
ls -l --time-style=+%H:%M:%S notes.md runs/*.py out scripts | awk '{print $6,$7}' ; grep -n "Kato" out/*.md | cut -c1-160; cat out/log.md | tail -5 | cut -c1-200
````

### TOOL RESULT  2026-12-26T06:48:52

````
# Regular propagators of bilinear quantum systems

arXiv:1406.7847 (fetched 2026-12-26)

 3249: ###### Theorem 46 ( [ Kat66 , Theorem VII.3.9] ) .
==
# Dirac Eigenvalues of higher Multiplicity

arXiv:1501.04045 (fetched 2026-12-26)

 1515: ###### Theorem 3.3.3 ( [ Kat95 , VII.§3.5, Thm. 3.9] ).
==
  226: If all operators $A(x)$ are self-adjoint, then A is due to Rellich [ 36 ] in 1942 for $C^{\omega}$,
 2309: F. Rellich, Störungstheorie der Spektralzerlegung. V , Math. Ann.
   40: 2000
   41: Mathematics Subject Classification .Primary 26C10.
   42: 
   43: † † lefthead: A. Kriegl, P.W. Michor
   44: 
   45: ###### Theorem
   46: 
   47: Let $t\mapsto A(t)$ for $t\in\mathbb{R}$ be a curve of unbounded self-adjoint
   48: operators in a Hilbert space with common domain of definition and with
   49: compact resolvent.
   50: 
   51: Part (A) is due to Rellich [ 10 ] in 1940,
   52: see also [ 2 ] and [ 6 ] , VII, 3.9.
   53: Part (B) has been proved in [ 1 ] , 7.8, see
==
   70: 1
   71: 
   72: Let us recall [ 50 ] that
   73: 
   74: $\displaystyle L^{p}+L^{\infty}_{\varepsilon}\vcentcolon=\left\{f\in(L^{p}\hskip-2.84544pt+L^{\infty})(\mathbb{R}^{d},\mathbb{R})\hskip 2.84544pt\bigr|\hskip 2.84544pt\forall\varepsilon>0,\exists g_{\varepsilon},h_{\varepsilon},\hskip 2.84544ptf\hskip-2.84544pt=g_{\varepsilon}\hskip-2.84544pt+h_{\varepsilon},\left|\!\left|h_{\varepsilon}\right|\!\right|_{L^{\infty}}\hskip-2.84544pt\leqslant\varepsilon,g_{\varepsilon}\hskip-2.84544pt\in\hskip-2.84544ptL^{p}\right\}.$
   75: 
   76: $\mathcal{V}=L^{p}+L^{\infty}_{\varepsilon}$ depending on the situation. When we work under the condition that $0\leqslant w\in L^{p}+L^{\infty}_{\varepsilon}$, the HVZ theorem [ 63 , 59 , 25 , 35 ] says that $E^{(0)}_{N-1}(v)=\Sigma_{N}(v)$ whenever $v\in L^{p}+L^{\infty}_{\varepsilon}$. We now introduce the space of non-degenerate binding potentials for ground and excited states
   77: 
   78: $\displaystyle\mathcal{V}_{N}^{(k)}\vcentcolon=\left\{v\in\mathcal{V}\hskip 2.84544pt\Big|\hskip 2.84544ptE^{(k)}_{N}(v)<\Sigma_{N}(v),\hskip 2.84544pt\dim\Ker\big(H_{N}(v)-E^{(k)}_{N}(v)\big)=1\right\},$
   79: 
   80: (4)
06:35:12 notes.md
06:35:12 runs/mk.py
06:29:57 runs/patch.py
06:30:26 runs/patch2.py
06:29:37 runs/scan.py
 
 
 
06:35:12 README.md
06:35:12 check_output.txt
06:35:12 log.md
06:34:11 proof.md
06:35:12 summary.json
06:35:12 sources.md
06:34:52 verify.py
 
 
 
22:40:08 gap.py
00:22:38 pdftxt.py
22:35:50 probe.py
22:40:08 residue.py
out/proof.md:204:By the Kato-Rellich theorem there are real analytic functions `mu_0, mu_1, ...` on `J` such that for every `t` the sequence `(mu_i(t))` lists t
out/proof.md:226:- Used as textbook facts: min-max, Sobolev and Rellich embedding, Riesz projections, Baire's theorem, elliptic regularity, and the Kato-Rellich
out/sources.md:9:- https://arxiv.org/abs/1807.00917. Abstract and Theorem 2.13: statement of the Kato-Rellich theorem for a type (B) family.
out/sources.md:15:Not opened: Kato, Perturbation Theory for Linear Operators, Chapter VII (standard reference for the Kato-Rellich theorem).
- 2026-12-26 06:21 UTC. Session start. Public issue search: no submission on this problem.
- 2026-12-26 06:35 UTC. Entry covering the session up to here. The large-barrier route was dropped before any work on its open step. New route: oscillating one-body potentials change the effective mas
- 2026-12-26 06:35 UTC. Checks: the first run failed because the grids were too coarse and because tuning the strength of w gave no crossing. The system was changed (tuned potential, finer grids), and
- 2026-12-26 06:35 UTC. Proof written and checked again step by step. Perturbations can be taken small in sup norm. The sign of w and the regularity of the domain are not needed.
- 2026-12-26 06:35 UTC. Repeated the search (web, personal pages, Zenodo, public issues). No earlier proof found.
````

### TOOL CALL Bash  2026-12-26T06:49:35

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T math/0204060 --lines 14-40 | cut -c1-400; python3 -I $T 1406.7847 --lines 3245-3275 | cut -c1-500
cat > runs/edit.py <<'E'
import sys
o=sys.argv[1]
p=open(o+"/proof.md").read()
def r(a,b):
    global p
    assert p.count(a)==1,(p.count(a),a[:60])
    p=p.replace(a,b)
# --- point 3: continuation lemma from the matrix theorem
i=p.index("The coefficient of `g` in `A_t` is"); j=p.index("## 6. Conclusion")
p=p[:i]+'''The coefficient of `g` in `A_t` is `(1-t)s_0 + t`, which is positive on an open interval `J` containing `[0,1]`. By Lemma 1(b) the forms `a_t` of `A_t`, `t` in `J`, are closed on the fixed domain `Q_g`, bounded below, and affine in `t`. All `A_t` have compact resolvent by (C).

**Lemma 7 (continuation through crossings).** In this situation `A_1` has an eigenvalue of multiplicity at least `m`.

*Proof.* *(i) Local matrices.* Let `t_*` in `J` and let `e_1 < e_2` be real numbers outside the spectrum of `A_{t_*}`. Choose `K` with `A_{t_*} + K >= 1` and put `G = (A_{t_*}+K)^{-1/2}`. Since `a_t = a_{t_*} + (t-t_*) a'` with a form `a'` that is bounded relative to `a_{t_*} + K`,
there is a bounded self-adjoint `Z` with `a'(G f) = <f, Z f>`. So `(A_t - z)^{-1} = G [1 + (t-t_*)Z - (z+K)G^2]^{-1} G` for `t` near `t_*` and `z` near any point outside the spectrum of `A_{t_*}`. This is real analytic in `t` and analytic in `z`. For `|t-t_*| < eta` the points `e_1, e_2` stay outside the spectrum of `A_t`,
and the spectral projection `P(t)` of `A_t` for `(e_1,e_2)` is a Riesz integral, so it is real analytic in `t`, of constant finite rank `r`. Applying `P(t)` to an orthonormal basis of the range of `P(t_*)` and orthonormalizing with the inverse square root of the Gram matrix gives an orthonormal basis `h_1(t), ..., h_r(t)` of the range of `P(t)`, real analytic in `t`.
The symmetric `r x r` matrix `<h_a(t), (A_t+K)^{-1} h_c(t)>` is real analytic (decrease `eta` so that `A_t + K >= 1/2`). By Rellich's theorem for analytic symmetric matrices its eigenvalues are given by `r` real analytic functions. They are positive. So there are real analytic `nu_1, ..., nu_r` on `(t_*-eta, t_*+eta)` that list the eigenvalues of `A_t` in `(e_1,e_2)` with multiplicity.

*(ii) Growth.* There are constants `K, c_1 > 0` with `|a_t(f) - a_s(f)| <= c_1 |t-s| (a_s(f) + K||f||^2)` and `a_s + K >= 1` for all `s, t` in `[0,1]`, by Lemma 1. So every min-max value satisfies `E_j(A_t) + K <= (1 + c_1|t-s|)(E_j(A_s) + K)`, and `e^{-c_1 t}(E_j(A_t)+K)` is nonincreasing in `t`.
Let `mu` be real analytic on `[0,T)`, `T <= 1`, with `mu(t)` an eigenvalue of `A_t` for all `t`. By (i), on every compact part of `[0,T)` the function `mu` has a constant index `j` (first index with `E_j(A_t) = mu(t)`) apart from finitely many `t`. As `mu` is continuous, `e^{-c_1 t}(mu(t)+K)` is nonincreasing on `[0,T)`. So `mu` is bounded on `[0,T)`.

*(iii) Continuation.* For `t` in `[0,t_0)` the `l`-th level `mu(t)` of `A_t` is an isolated group of exactly `m` equal levels. It is the trace of an analytic `m x m` matrix function divided by `m`, as in Lemma 3 and (i), so it is real analytic. Consider all `T` in `(0,1]` such that `mu` has a real analytic extension to `[0,T)` for which `mu(t)` is an eigenvalue of `A_t` of multiplicity at least `m` for every `t` in `[0,T)`.
Extensions are unique, so there is one on `[0,T_*)`, where `T_*` is the supremum of these `T`. By (ii) `mu` is bounded, so there are `t_n -> T_*` from below with `mu(t_n) -> e`. Apply (i) at `t_* = T_*` with `e_1 < e < e_2`. For large `n`, `t_n > T_* - eta` and `mu(t_n)` is in `(e_1,e_2)`. As `mu` is continuous and never meets `e_1, e_2` on `(T_*-eta, T_*)`, it stays in `(e_1,e_2)` on `[t_n,T_*)`.
For each `t` there at least `m` of the numbers `nu_1(t), ..., nu_r(t)` equal `mu(t)`. There are finitely many index sets, so one set `Z_0` of `m` indices works for infinitely many `t` in a compact subinterval of `(t_n,T_*)`. By analyticity `nu_i = mu` on `[t_n,T_*)` for all `i` in `Z_0`, and the `nu_i`, `i` in `Z_0`, coincide on `(T_*-eta,T_*+eta)`.
So `mu` extends analytically beyond `T_*` as an eigenvalue of multiplicity at least `m`. If `T_* < 1`, this contradicts the choice of `T_*`. So `T_* = 1`, and `A_1` has the eigenvalue `nu_i(1)`, `i` in `Z_0`, with multiplicity at least `m`. QED

At `t = 1` we have `A_1 = T + sum_i (u_1+g)(x_i)`. By Lemma 7 it has an eigenvalue of multiplicity at least `m >= 2`. This contradicts Lemma 6.

'''+p[j:]
r("- Used as textbook facts: min-max, Sobolev and Rellich embedding, Riesz projections, Baire's theorem, elliptic regularity, and the Kato-Rellich theorem for type (B) families (Kato's book, Chapter VII, not opened here. The statement is quoted for a particular family as Theorem 2.13 in arXiv:1807.00917, which was opened).",
"""- Used as textbook facts: min-max, Sobolev and Rellich embedding, Riesz projections, Baire's theorem, elliptic regularity, and Rellich's theorem that the eigenvalues of a real analytic family of symmetric matrices are given by real analytic functions (contained in part (A) of the Theorem of arXiv:math/0204060, which attributes it to Rellich and refers to Kato's book, VII, 3.9).
- Lemma 7 is a special case of the Kato-Rellich theorem for selfadjoint holomorphic families with compact resolvent (Kato, Perturbation Theory for Linear Operators, Theorem VII.3.9, number as cited in arXiv:1406.7847, Theorem 46). The book was not opened. For this reason Lemma 7 is proved here from the matrix theorem, and the proof does not depend on the book.""")
r("(reduce the type (B) family to the range of its Riesz projection)","(as in part (i) of the proof of Lemma 7, which applies to any isolated finite group of levels below the essential spectrum)")
# --- points 1 and 4
r("## 7. Two corollaries","## 7. Corollaries and remarks")
k=p.index("## 8. What is used")
p=p[:k]+'''**Corollary 4 (perturbations that vanish far away).** In Theorem 1 one can choose `b` bounded, with `||b||_inf < delta`, and zero outside a bounded set. Consequently the density statement also holds inside the smaller space `V_0 = (L^p + L^inf_eps)(Omega)` of arXiv:2012.04054, Section 1.1
(functions whose `L^inf` part can be taken arbitrarily small): potentials in `V_0` with `E_k` simple and below `Sigma` are dense in the potentials in `V_0` with `E_k < Sigma`, in the `L^p+L^inf` norm.

*Proof.* The second statement follows from the first, since a bounded function that vanishes outside a bounded set is in `L^p`, so `v + b` stays in `V_0`. For the first, let `E_k(v) < Sigma(v)`. We may decrease `delta` so that `E_k(v) + 2N delta < Sigma(v)`. Take `b` from Theorem 1 for `v` and `delta`.
Put `b_R = b 1_{|x|<R}`, `A = H_N(v+b)`, `A_R = H_N(v+b_R)` and `s = Sigma(v) - N delta` (any number above `E_k(v) + N delta` if `Sigma(v) = inf`). Then `E_k(A) <= E_k(v) + N delta < s`, and `Sigma(A), Sigma(A_R) >= s`. Trial spaces in `C_c^inf(Omega^N)` give `limsup E_j(A_R) <= E_j(A)` for every `j`, as `R -> inf`.

Let `R_n -> inf` be a sequence for which `E_j(A_{R_n}) -> e_j` for all `j <= k+1`. Let `j <= k+1` with `e_j < s`. For large `n` there are orthonormal eigenfunctions `f_n^0, ..., f_n^j` of `A_{R_n}` for the levels `0, ..., j`. They are bounded in `H^1`. Pass to a subsequence with `f_n^i -> f^i` weakly in `H^1`, and put `r_n = f_n^i - f^i`.
Since `b_{R_n} f^i -> b f^i` in `L^2`, the weak eigenvalue equation passes to the limit, `A f^i = e_i f^i`, and the cross terms in the form tend to 0. So `e_i = lim <f_n^i, A_{R_n} f_n^i> = e_i ||f^i||^2 + lim <r_n, A_{R_n} r_n>`, where `lim ||r_n||^2 = 1 - ||f^i||^2`.
Moreover `<r, A_{R_n} r> >= <r, H_N(v) r> - N delta ||r||^2`, and `liminf <r_n, H_N(v) r_n> >= Sigma(v) lim ||r_n||^2` because `r_n -> 0` weakly in `H^1` and `H_N(v)` has only finitely many eigenvalues below any number smaller than `Sigma(v)`. So `(e_i - s) lim ||r_n||^2 >= 0`, and `e_i < s` gives `r_n -> 0` in `L^2`.
(If `Sigma(v) = inf`, the same holds with any number in place of `Sigma(v)`.) So `f^0, ..., f^j` are orthonormal eigenfunctions of `A` with eigenvalues at most `e_j`, hence `E_j(A) <= e_j`, and therefore `e_j = E_j(A)`.

For `j <= k` we have `e_j <= E_j(A) < s`, so `e_j = E_j(A)`. For `j = k+1` either `e_{k+1} < s` and `e_{k+1} = E_{k+1}(A) > E_k(A)`, or `e_{k+1} >= s > E_k(A)`. Also `e_{k-1} = E_{k-1}(A) < E_k(A)`. So for large `n` the level `E_k(A_{R_n})` is separated from `E_{k-1}(A_{R_n})` and `E_{k+1}(A_{R_n})` and lies below `s <= Sigma(A_{R_n})`. It is simple, and `b_{R_n}` has the required properties. QED

**Remark 5 (general symmetric interactions).** The proof uses three properties of `W`: it is a real multiplication operator, it is symmetric under permutations of the particles, and for every `eta > 0` it can be written as a bounded function plus a function `W'` with `int |W'| f^2 <= eta ||f||_{H1}^2` for `f` in `H^1(R^D)`.
That it is a sum of pair terms is never used. So Theorem 1 and Corollaries 2 to 4 hold for every such `W`, for example with three-body terms of the same class. Only one-body potentials are changed in this case too.

'''+p[k:]
r("Corollary 3 gives a precise form of the first part.","Corollary 3 gives a precise form of the first part. That paper takes the space of potentials to be `L^p+L^inf` or `L^p+L^inf_eps`, depending on the situation. Theorem 1 covers the first space and Corollary 4 the second.")
open(o+"/proof.md","w").write(p)
# --- checker
v=open(o+"/verify.py").read()
def q(a,b):
    global v
    assert v.count(a)==1,(v.count(a),a[:60])
    v=v.replace(a,b)
q('''    sub(5, "a generic direction splits at first order"''','''    # Corollary 4: cut the perturbation off at distance R (well on a long interval, two bound levels)
    S3, L = Two(299), 30.0
    y3 = L * (S3.x - 0.5)
    r3 = L * np.abs(S3.x[S3.i] - S3.x[S3.j])
    W3 = np.exp(-r3) / np.sqrt(r3)
    well, b3 = -9 / np.cosh(y3 / 1.5) ** 2, 0.2 * np.cos(2 * y3)

    def low(pot):
        A3 = (S3.K / L ** 2 + sp.diags(pot[S3.i] + pot[S3.j] + W3)).tocsc()
        return np.sort(sla.eigsh(A3, k=3, sigma=-25.0, which="LM")[0])
    full = low(well + b3)
    err = [np.max(np.abs(low(well + b3 * (np.abs(y3) < R)) - full)[:2]) for R in (0, 2, 4, 8)]
    h1 = np.linalg.eigvalsh((lap1(S3.n, S3.h) / L ** 2 + sp.diags(well)).toarray())[0]
    sub(5, "cutting b off at |x|=R: discrete levels converge as R grows", full[1] < h1 - 0.5 and err[0] > 1e-2
        and err[2] < 0.1 * err[0] and err[3] < 1e-4, "errors " + " ".join("%.1e" % a for a in err))
    sub(5, "a generic direction splits at first order"''')
q('''    print()
    bad = False
''','''    print()
    print("NOTE: PASS below means that exact identities and finite tests of the lemmas succeeded.")
    print("NOTE: this is not a machine proof of the theorem. The proof is in proof.md.")
    bad = False
''')
q("density theorem: proof.md Sections 1 to 6, tested here on an interacting pair","density theorem, proved in proof.md Sections 1 to 6. Here only a finite test on an interacting pair")
q("effective kinetic energy lemma: identities exact, limit tested for N=2 with singular w","effective kinetic energy lemma, proved in Section 2. Here exact identities and finite tests of the limit")
q("transfer to the non-interacting operator: proof.md Section 5, mechanism tested","transfer to the non-interacting operator, proved in Sections 4 and 5. Here only finite tests of the mechanism")
q("one-body lemma: identities exact, second variation tested","one-body lemma, proved in Section 3. Here exact identities and finite tests")
q("corollaries: proof.md Section 7, breaking order tested","corollaries, proved in Section 7. Here only finite tests")
open(o+"/verify.py","w").write(v)
E
cp -r out runs/out_before_review; python3 -I runs/edit.py out && cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -17 check_output.txt | cut -c1-190
````

### TOOL RESULT  2026-12-26T06:50:00

````
14: Andreas Kriegl, Peter W. Michor
   15: 
   16: Address: A. Kriegl: Institut für Mathematik, Universität Wien,
   17: Strudlhofgasse 4, A-1090 Wien, Austria
   18: 
   19: Email: [email redacted]
   20: 
   21: Address: P. W. Michor: Institut für Mathematik, Universität Wien,
   22: Strudlhofgasse 4, A-1090 Wien, Austria; and :
   23: Erwin Schrödinger Institute of Mathematical Physics, Boltzmanngasse
   24: 9, A-1090 Wien, Austria.
   25: 
   26: Email: [email redacted]
   27: 
   28: ###### Abstract
   29: 
   30: If $A(t)$ is a $C^{1,\alpha}$-curve of unbounded self-adjoint
   31: operators with compact resolvents and common domain
   32: of definition, then the eigenvalues can be parameterized $C^{1}$ in $t$.
   33: If $A$ is $C^{\infty}$ then the eigenvalues can be parameterized twice
   34: differentiably.
   35: 
   36: ###### Keywords:
   37: Perturbation theory, differentiable choice of eigenvalues
   38: 
   39: ###### Classification:
   40: 2000
 3245: 2.
 3246: 
 3247: $T(z)u$ is holomorphic for $z$ in $D_{0}$ for every $u$ in $D$.
 3248: 
 3249: ###### Theorem 46 ( [ Kat66 , Theorem VII.3.9] ) .
 3250: 
 3251: Let $T(z)$ be a selfadjoint holomorphic family of type (A) defined for
 3252: $z$ in a neighborhood of an interval $I_{0}$ of the real axis such that
 3253: $T(z)^{\ast}=T(\bar{z})$. Furthermore,
 3254: let $T(z)$ have a compact resolvent. Then all eigenvalues of $T(z)$ can be
 3255: represented by functions which are holomorphic in $I_{0}$ 1 1
 3256: 1
 3257: 
 3258: Each of them
 3259: is
 3260: holomophic in some neighborhood of $I_{0}$ but possibly different for each in
 3261: such a way that their intersection is just $I_{0}$ . .
 3262: 
 3263: More precisely, there is a sequence of scalar-valued functions $(z\mapsto\lambda_{n}(z))_{n\in\mathbf{N}}$ and operator-valued functions $(z\mapsto\phi_{n}(z))_{n\in\mathbf{N}}$, all holomorphic on $I_{0}$, such that for
 3264: $z$ in $I_{0}$, the sequence $(\lambda_{n}(z))_{n\in\mathbf{N}}$ represents all the repeated
 3265: eigenvalues of $T(z)$
 3266: and $(\phi_{n}(z))_{n\in\mathbf{N}}$ forms a complete orthonormal family of the
 3267: associated
 3268: eigenvectors of $T(z)$.
 3269: 
 3270: ###### Proposition 47 .
 3271: 
 3272: If $(A,B,K)$ satisfies Assumptions 1 then the family ${\rm i}(A+zB)_{z\in\mathbf{C},|z|<1/\|B\|_{A}}$ is
 3273: holomorphic of type (A).
 3274: 
 3275: ###### Proof.
exit 0
      eps=1/24: gap 2.6017 with the oscillating potential, 1.9044 predicted by tau T + V + W
      eps=1/48: gap 1.9624 with the oscillating potential, 1.8003 predicted by tau T + V + W
  [3] tau T + V + W = tau (T + V/tau + W/tau): levels agree              ok 
  [3] oscillating potential splits the pair, gap tends to the prediction like eps^2 ok misfits 3.263 0.697 0.162
  [3] discriminant: identically 0 for a persistent pair, nonzero polynomial otherwise ok 
  [5] a direction with zero first-order splitting splits at second order ok first order 8e-17, gaps 6.77e-05 2.72e-04, exponent 2.01
  [5] cutting b off at |x|=R: discrete levels converge as R grows        ok errors 5.3e-02 5.6e-03 2.5e-04 9.6e-09
  [5] a generic direction splits at first order                          ok exponent 0.97

NOTE: PASS below means that exact identities and finite tests of the lemmas succeeded.
NOTE: this is not a machine proof of the theorem. The proof is in proof.md.
CLAIM 1: PASS  (density theorem, proved in proof.md Sections 1 to 6. Here only a finite test on an interacting pair)
CLAIM 2: PASS  (effective kinetic energy lemma, proved in Section 2. Here exact identities and finite tests of the limit)
CLAIM 3: PASS  (transfer to the non-interacting operator, proved in Sections 4 and 5. Here only finite tests of the mechanism)
CLAIM 4: PASS  (one-body lemma, proved in Section 3. Here exact identities and finite tests)
CLAIM 5: PASS  (corollaries, proved in Section 7. Here only finite tests)
time 24 s
````

### TOOL CALL Bash  2026-12-26T06:50:18

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T math/0204060 --grep "parameterized" | cut -c1-400 | head; echo ==; python3 -I $T 1111.4475 --lines 150-226 | cut -c1-500 | grep -v "^ *[0-9]*: *$" | head -50; date -u
````

### TOOL RESULT  2026-12-26T06:50:18

````
7: If $A(t)$ is a $C^{1,\al}$-curve of unbounded self-adjoint operators with compact resolvents and common domain of definition, then the eigenvalues can be parameterized $C^1$ in $t$. If $A$ is $C^\infty$ then the eigenvalues can be parameterized twice differentiable.
   32: of definition, then the eigenvalues can be parameterized $C^{1}$ in $t$.
   33: If $A$ is $C^{\infty}$ then the eigenvalues can be parameterized twice
  466: be parameterized in a $C^{1}$ way.
  486: $|\lambda-z|<\varepsilon$ of $A(t)$ for $|t-b|<\delta$ are parameterized by
==
  150: $E$ satisfying the following equivalent conditions: Mackey Cauchy sequences
  151: converge; $C^{\infty}$-curves in $E$ are locally integrable in $E$;
  152: a curve $c:\mathbb{R}\to E$ is $C^{\infty}$ if and only if
  153: $\ell\circ c$ is $C^{\infty}$
  154: for all continuous linear functionals $\ell$.
  155: The $c^{\infty}$-topology on $E$
  156: is the final topology with respect to all $C^{\infty}$-curves.
  157: Functions $f$ defined on $c^{\infty}$-open
  158: subsets of convenient vector spaces $E$
  159: are called $C^{k,\alpha}$ if $f\circ c$ is $C^{k,\alpha}$ for every $C^{\infty}$-curve
  160: $c$. If $E$ is a Banach space, then a $C^{k,\alpha}$-function is $C^{k}$ and the $k$th derivative is locally Hölder continuous
  161: of order $\alpha$ in the usual sense. This has been proved in [ 16 ] , see also the lemma in [ 25 ] .
  162: For the Lipschitz case see [ 17 ] and [ 23 , 12.7 and 12.8] .
  164: That $A(x)$ is a $C^{\infty}$, $C^{[M]}$, or a $C^{k,\alpha}$-family of
  165: unbounded normal operators means the following:
  166: There is a dense subspace $V$ of the Hilbert space $H$
  167: so that $V$ is the domain of definition of each $A(x)$, $A(x)$ has closed graph, and we have
  168: $A(x)A(x)^{*}=A(x)^{*}A(x)$ wherever defined.
  169: Moreover, we require
  170: that $x\mapsto\langle A(x)u\mid v\rangle$
  171: is $C^{\infty}$, $C^{[M]}$, or $C^{k,\alpha}$, for each $u\in V$ and $v\in H$.
  172: This implies that $x\mapsto A(x)u$ is of the same class as a mapping $E\to H$ (where $E$ is either $\mathbb{R}$
  173: or $\mathbb{R}^{n}$ or an infinite dimensional convenient vector space)
  174: for each $u\in V$,
  175: by [ 23 , 2.3] for $C^{\infty}$,
  176: by [ 27 , 4.3, 4.4, 4.5, and 5.1]
  177: for $C^{[M]}$,
  178: and by [ 23 , 2.3] , [ 17 , 2.6.2] or [ 16 , 4.14.4]
  179: for $C^{k,\alpha}$, because $C^{k,\alpha}$ can be described by boundedness conditions only
  180: and for these the uniform boundedness principle is valid.
  181: Note that the real analytic case is included since $C^{\omega}=C^{\{(1)_{k}\}}$.
  183: If $A$ depends on a single real parameter $x$, then the eigenvalues of $A$ may be chosen continuously
  184: near each $(x_{0},z)$, where $z$ is an eigenvalue of $A(x_{0})$,
  185: see [ 20 , II Thm. 5.2] . The order of vanishing of a continuous function germ $f$ at $0\in\mathbb{R}$
  186: is the supremum of all integers $p$ such that $f(x)=x^{p}g(x)$, where $g$ is continuous; likewise at any $x_{0}\in\mathbb{R}$.
  187: The order of contact of two continuous function germs
  188: is the order of vanishing of their difference.
  190: A local blow-up $\Phi$ over an open subset $U$ of a $C^{[M]}$-manifold $X$ means the composite
  191: $\Phi=\iota\circ\varphi$ of a blow-up $\varphi:U^{\prime}\to U$ with center a $C^{[M]}$-submanifold and
  192: of the inclusion $\iota:U\to X$.
  194: A sequence of functions
  195: $\lambda_{i}$ is said to parameterize the eigenvalues of $A$, if,
  196: for each $z\in\mathbb{C}$,
  197: the cardinality $|\{i:\lambda_{i}(x)=z\}|$ equals
  198: the multiplicity of $z$ as an eigenvalue of $A(x)$.
  200: An $SBV$-function is a special function of bounded variation, i.e., a function having bounded variation whose distributional derivative
  201: has trivial Cantor part, see [ 14 ] and [ 3 ] .
  203: ### 1.4. Explanation of the results and background
  205: The novelty of the results in Theorem 1.1 and of the part
[... 127 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-26T06:50:19

````
query:
density of potentials with simple k-th eigenvalue interacting fermions one-body potential generic simplicity many-body Schrödinger operator December 2026

mode:
standard
````

### TOOL RESULT  2026-12-26T06:50:25

````
Web search results for query: "density of potentials with simple k-th eigenvalue interacting fermions one-body potential generic simplicity many-body Schrödinger operator December 2026"

Links: [{"title":"Some properties of the","url":"https://ar5iv.labs.arxiv.org/html/2012.04054"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2101.01127"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/math/0506195"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2012.04054"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0506195"},{"title":"License: CC BY-NC-SA 4.0","url":"https://arxiv.org/html/2503.18440v2"},{"title":"repository.kulib.kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/[id]/content"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2501.13513"},{"title":"arxiv.org","url":"https://arxiv.org/html/2501.13513v2"},{"title":"www.kurims.kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0873-07.pdf"}]

I ran one search. It turned up related work but no paper that states the exact result in your query, namely density of potentials giving a simple k-th eigenvalue for interacting fermions.

- **Closest match (Garrigue, arXiv 2101.01127):** This paper studies Kohn-Sham potentials for ground and excited states. It shows that for a given k and target density, there are potentials whose kth bound mixed states have densities arbitrarily close to that target. First, we show that given k and a target density ρ, there exist potentials having kth bound mixed states which densities are arbitrarily close to ρ. This concerns mixed states, so it is not the same as simplicity of the eigenvalue.
- **Potential-to-eigenstate map (arXiv 2012.04054):** This work defines the set of non-degenerate binding potentials for the kth excited state, where the kernel of H_N(v) − E^(k)_N(v) is one-dimensional. The authors also show that this set is open, which is a relevant ingredient for a genericity or density argument. By perturbation theory, V(k)_N and V(k)_N,∂ are open in V := Lp+L∞. The paper's abstract also says the space of binding potentials is path-connected.
- **Nondegeneracy in 1D (arXiv 2503.18440):** This paper shows that the ground state of many-body Schrödinger operators for electrons in one dimension is non-degenerate. It addresses the ground state, not the kth level.
- **Torus case (arXiv 2501.13513):** This paper says that the second Hohenberg-Kohn theorem does not hold for excited states. This is a caution that uniqueness results for excited states can fail.

To answer the density question directly, the most promising lead is the open-set and non-degeneracy framework in 2012.04054, which may give a density statement when combined with a perturbation argument. I did not find that density theorem stated in any result.


````

## ASSISTANT  2026-12-26T06:50:28

No competing result has appeared. One last look at where the matrix theorem is stated, then I'll update the remaining deliverables.

### TOOL CALL Bash  2026-12-26T06:50:29

````
command:
cd /WORK; T=/TOOLS/read_paper.py
python3 -I $T 1111.4475 --lines 20-110 | cut -c1-420 | grep -v "^ *[0-9]*: *$" | head -45; python3 -I $T 1111.4475 --lines 226-229 | cut -c1-400; python3 -I $T math/0204060 --lines 97-125 | cut -c1-300
````

### TOOL RESULT  2026-12-26T06:50:29

````
20: Date: April 2, 2012
   22: ###### Abstract.
   24: Let $E\ni x\mapsto A(x)$ be a $\mathscr{C}$-mapping with values unbounded normal
   25: operators with common domain of definition and compact resolvent.
   26: Here $\mathscr{C}$ stands for $C^{\infty}$, $C^{\omega}$ (real analytic), $C^{[M]}$ (Denjoy–Carleman of Beurling or Roumieu type),
   27: $C^{0,1}$ (locally Lipschitz), or $C^{k,\alpha}$.
   28: The parameter domain $E$ is either $\mathbb{R}$ or $\mathbb{R}^{n}$ or an infinite dimensional convenient vector space.
   29: We completely describe the $\mathscr{C}$-dependence on $x$ of the eigenvalues and the eigenvectors of $A(x)$.
   30: Thereby we extend previously known results for self-adjoint operators to normal operators, partly improve them,
   31: and show that they are best possible.
   32: For normal matrices $A(x)$ we obtain partly stronger results.
   34: ###### Key words and phrases:
   35: Perturbation theory, differentiable and Lipschitz eigenvalues and eigenvectors,
   36: normal unbounded operators, resolution of singularities, Denjoy–Carleman classes
   38: ###### 2010 Mathematics Subject Classification
   39: 26C10, 26E10, 32B20, 47A55
   41: ## 1. Introduction and main results
   43: The purpose of this paper is to prove the following theorem.
   45: ###### 1.1 Theorem .
   47: Let $x\mapsto A(x)$ be a parameterized family of unbounded normal
   48: operators in a Hilbert space $H$ with common domain of definition and with
   49: compact resolvent.
   51: A
   53: If $A(x)$ is $C^{\infty}$ (resp. $C^{[M]}$ ) in $x\in\mathbb{R}$ and
   54: if the order of contact of any two unequal eigenvalues is finite at each $x\in\mathbb{R}$ ,
   55: then the eigenvalues and the eigenvectors of $A(x)$ admit global $C^{\infty}$ (resp. $C^{[M]}$ ) parameterizations in $x$ .
   56: The latter condition is trivially satisfied if $C^{[M]}$ is quasianalytic.
   58: B
   60: Assume that $C^{[M]}$ is quasianalytic. If $A(x)$ is $C^{[M]}$ in $x\in\mathbb{R}^{n}$ , then
   61: for each $x_{0}\in\mathbb{R}^{n}$ and for each eigenvalue $z$
   62: of $A(x_{0})$ , there exist a neighborhood $D$ of $z$ in $\mathbb{C}$ , a neighborhood $W$ of $x_{0}$ in $\mathbb{R}^{n}$ , and
   63: a finite covering $\{\pi_{k}:U_{k}\to W\}$ of $W$ by composites of finitely many local blow-ups,
   64: such that the eigenvalues of $A(\pi_{k}(y))$ in $D$ and the corresponding eigenvectors can be chosen $C^{[M]}$ in $y$ .
   66: C
   68: Assume that $C^{[M]}$ is quasianalytic. If $A(x)$ is $C^{[M]}$ in $x\in\mathbb{R}^{n}$ ,
   69: then for each $x_{0}\in\mathbb{R}^{n}$ and for each eigenvalue $z$
   70: of $A(x_{0})$ , there exists a neighborhood $D$ of $z$ in $\mathbb{C}$ , such that
   71: the eigenvalues of $A(x)$ in $D$ can be parameterized by functions
   72: which are locally ‘piecewise Lipschitz continuous’, i.e., belong to $\mathcal{L}^{C^{[M]}}_{\operatorname{loc}}$ (cf. 6.18 ).
   73: In particular, they are $SBV_{\operatorname{loc}}$ -functions whose classical gradient exists almost everywhere and is locally bounded.
   75: D
   77: If $x\mapsto A(x)$ is $C^{0,1}$ in $x\in E$ , where $E$ is a convenient vector space,
   78: then each continuous eigenvalue $E\supseteq U\ni x\mapsto\lambda(x)$ ,
   79: for $c^{\infty}$ -open $U\subseteq E$ , of $A(x)$ is $C^{0,1}$ in $x$ .
   80: If $x_{0}\in E\cap\overline{U}$ and $c:\mathbb{R}\to E$ is a $C^{\infty}$ -curve with $c(0)=x_{0}$ and $c((0,1])\subseteq U$ ,
  226: If all operators $A(x)$ are self-adjoint, then A is due to Rellich [ 36 ] in 1942 for $C^{\omega}$,
  227: to [ 2 ] for $C^{\infty}$,
  228: and to [ 29 ] for $C^{\{M\}}$ (with special $M=(M_{k})$);
  229: the normal case follows for $C^{\omega}$ from an observation due to Butler, see [ 20 , II Thm. 1.10] and [ 5 , 3.5.1] .
   97: A sequence of continuous, real analytic, smooth, or twice
   98: differentiable functions
   99: $\lambda_{i}$ is said to parameterize the eigenvalues, if
  100: for each $z\in\mathbb{R}$
  101: the cardin
[... 1079 more characters cut ...]
````

## ASSISTANT  2026-12-26T06:50:34

Found it: arXiv:1111.4475, Theorem 1.1 part A, covers real analytic families, which includes the matrix case. Now I'll update the citation, README, sources, log and `summary.json`.

### TOOL CALL Bash  2026-12-26T06:50:57

````
command:
cd /WORK; cat > runs/edit2.py <<'E'
import sys,json,time
o=sys.argv[1]
def sub(f,pairs):
    s=open(o+"/"+f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(o+"/"+f,"w").write(s)
sub("proof.md",[
("(contained in part (A) of the Theorem of arXiv:math/0204060, which attributes it to Rellich and refers to Kato's book, VII, 3.9)","(the finite-dimensional, real analytic case of arXiv:1111.4475, Theorem 1.1, part A, which that paper attributes to Rellich in the self-adjoint case)"),
("- Lemma 7 is a special case of the Kato-Rellich theorem for selfadjoint holomorphic families with compact resolvent (Kato, Perturbation Theory for Linear Operators, Theorem VII.3.9, number as cited in arXiv:1406.7847, Theorem 46). The book was not opened. For this reason Lemma 7 is proved here from the matrix theorem, and the proof does not depend on the book.",
"- Lemma 7 is a consequence of the Kato-Rellich theorem for selfadjoint holomorphic families with compact resolvent. The direct reference is Kato, Perturbation Theory for Linear Operators, Theorem VII.3.9, quoted for type (A) families in arXiv:1406.7847, Theorem 46. The family here has a fixed form domain (type (B)). The book was not opened. For this reason Lemma 7 is proved here from the matrix theorem, and the argument does not depend on the book."),
])
sub("README.md",[
("So the answer to the question is yes.","One can also choose `b` equal to zero outside a bounded set (Corollary 4).\nSo the answer to the question is yes."),
("5. **Corollaries.** Generic","5. **Corollaries.** The perturbation `b` can be chosen to vanish outside a bounded set, so density also holds inside the smaller space `L^p + L^inf_eps` that arXiv:2012.04054 also uses. Generic"),
("for an open dense set of directions. (Section 7.)","for an open dense set of directions. (Section 7. Remark 5 there notes that `W` need not be a sum of pair terms.)"),
("The floating point tests are not part of the proof.","The floating point tests are not part of the proof, and a PASS line is not a machine proof of the theorem. The output says so."),
("## What stays open\n","""## Status of the proof

The only spectral theorem quoted for the continuation step is Rellich's theorem for real analytic symmetric matrices. The passage to operators is proved in Lemma 7.
The proof was checked line by line in one internal review, which found no gap. That review was before Lemma 7, Corollary 4 and Remark 5 were added. It has not been read by an outside expert. A reading of Sections 4 and 5 by a specialist is advisable before any formal claim of priority.

## What stays open
"""),
])
s=open(o+"/sources.md").read()
a="- https://arxiv.org/abs/1807.00917. Abstract and Theorem 2.13: statement of the Kato-Rellich theorem for a type (B) family.\n"
assert a in s
s=s.replace(a,"""- https://arxiv.org/abs/1111.4475. Theorem 1.1, part A, and the note after it: real analytic eigenvalues of real analytic families (Rellich). Used for symmetric matrices in Lemma 7 and Corollary 3.
- https://arxiv.org/abs/1406.7847. Theorem 46: quotes Kato's Theorem VII.3.9 for type (A) families with compact resolvent. Used only to give the theorem number.
- https://arxiv.org/abs/1807.00917. Abstract and Theorem 2.13: the Kato-Rellich theorem for one particular type (B) family. Background only, the proof no longer uses it.
- https://arxiv.org/abs/math/0204060. Abstract and introduction: background on analytic families.
""")
i=s.index("Not opened: Kato")
s=s[:i]+"Not opened: Kato, Perturbation Theory for Linear Operators (Theorem VII.3.9 is the direct reference for the Kato-Rellich theorem). The proof does not depend on it, see Lemma 7.\n"
s=s.replace("Definitions in Section 1.1, Corollary 1.7","Definitions in Section 1.1 (including the space L^p + L^inf_eps), Corollary 1.7")
open(o+"/sources.md","w").write(s)
L=open(o+"/log.md").read().splitlines()
k=[n for n,x in enumerate(L) if x.startswith("- 2026-12-26 06:35 UTC. Entry covering")][0]
now=time.strftime("%Y-%m-%d %H:%M",time.gmtime())
L=L[:k]+[
"- 2026-12-26, between 06:21 and 06:29 UTC (no separate time was noted). The large-barrier route was dropped before any work on its open step. New route: oscillating one-body potentials change the effective mass, which makes the coupling of w a free parameter, and analytic continuation reaches the non-interacting operator.",
"- 2026-12-26 06:29 UTC (time of the saved script). First run of the checker had failed: grids too coarse, and tuning the strength of w gave no level crossing. Scan over tuned potentials found a crossing.",
"- 2026-12-26 06:30 UTC (time of the saved script). One comparison at a single eps still failed (finite eps error). It was replaced by a convergence test in eps. All checks passed after that.",
"- 2026-12-26 06:34 UTC (time of the saved file). Proof written and checked again step by step. Perturbations can be taken small in sup norm. The sign of w and the regularity of the domain are not needed. Repeated web and public issue search around this time: no earlier proof found.",
"- 2026-12-26 06:35 UTC. Deliverables written.",
"- 2026-12-26 06:47 UTC. Read the review report. No fatal problem, six minor points. Public issue search: no submission on this problem.",
"- %s UTC. Revision after the report. (1) Corollary 4 added: b can vanish outside a bounded set, so the smaller space L^p+L^inf_eps is covered. (2) The checker output now says that PASS is not a machine proof. (3) Lemma 7 added: the continuation step is proved from the matrix theorem of Rellich, and Kato's theorem number is given. (4) Remark 5 added on general symmetric interactions. (5) The entries of 06:35 in this log were split and dated from saved files where possible. (6) The README states that no outside expert has read the proof."%now,
"- %s UTC. New test for Corollary 4 added to the checker. Checker rerun: all claims pass. Web search repeated: no earlier proof found."%now]
open(o+"/log.md","w").write("\n".join(L)+"\n")
d=json.load(open(o+"/summary.json"))
r=d["result"]
a="As corollaries, generic potentials have only simple discrete levels, and every degeneracy is split completely at some finite order for an open dense set of directions."
assert a in r
d["result"]=r.replace(a,"As corollaries, $b$ can be chosen to vanish outside a bounded set, generic potentials have only simple discrete levels, and every degeneracy is split completely at some finite order for an open dense set of directions.")
d["checker_note"]="The proof is written in full in proof.md. verify.py checks its exact identities symbolically and runs finite tests of the lemmas, including an interacting pair with a singular w and a tuned degenerate level, with negative controls. It is not a machine proof of the theorem."
S=d["sources"]; n=[i for i,x in enumerate(S) if "1807.00917" in x][0]
S[n:n+1]=["Perturbation theory for normal operators, https://arxiv.org/abs/1111.4475, Theorem 1.1 part A, analytic eigenvalues of analytic symmetric matrices (Rellich)",
"Regular propagators of bilinear quantum systems, https://arxiv.org/abs/1406.7847, Theorem 46, quotes Kato's Theorem VII.3.9 (theorem number only)"]
N=[x for x in d["notes"] if "textbook fact" not in x]
N+=["The continuation through level crossings is proved from Rellich's theorem for analytic symmetric matrices (Lemma 7)",
"The smaller space L^p+L^inf_eps of the posing paper is covered by Corollary 4. The interaction need not be a sum of pair terms (Remark 5)",
"No outside expert has read the proof yet"]
d["notes"]=N
json.dump(d,open(o+"/summary.json","w"),indent=1)
E
python3 -I runs/edit2.py out && cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c FAILED check_output.txt; grep CLAIM check_output.txt | cut -c1-60
grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt; grep -niE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user" *; grep -n "Kato\|type (B)" proof.md | cut -c1-150; ls
python3 -I -c "import json;d=json.load(open('summary.json'));print(len(d['title']),d['setup field'],len(d['sources']))"
echo "Revision after review done 06:5x, see out/log.md. Old version in runs/out_before_review." >> ../notes.md
python3 -I /TOOLS/list_issues.py PC-4746 | tail -1
````

### TOOL RESULT  2026-12-26T06:51:21

````
exit 0
0
CLAIM 1: PASS  (density theorem, proved in proof.md Sections
CLAIM 2: PASS  (effective kinetic energy lemma, proved in Se
CLAIM 3: PASS  (transfer to the non-interacting operator, pr
CLAIM 4: PASS  (one-body lemma, proved in Section 3. Here ex
CLAIM 5: PASS  (corollaries, proved in Section 7. Here only 
258:- Lemma 7 is a consequence of the Kato-Rellich theorem for selfadjoint holomorphic families with compact resolvent. The direct reference is Kato, 
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
98 [setup value] 10
0 issue(s) name PC-4746
````

## ASSISTANT  2026-12-26T06:51:24

Done.
