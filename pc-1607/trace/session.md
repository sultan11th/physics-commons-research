# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-1607. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T08:11:42 to 2027-01-01T08:42:26.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T08:11:42

[Instruction text removed. It starts the work on PC-1607 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T08:11:44

````
command:
cd /WORK; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-1607 | head -40
````

### TOOL CALL Bash  2027-01-01T08:11:45

````
command:
cd /WORK; cat notes_plan.md notes_statement.md | cut -c1-3000 | head -200
````

### TOOL RESULT  2027-01-01T08:11:45

````
Fri Jan  1 08:11:44 UTC 2027
.:
total 140
drwxrwxr-x    7 user user  4096 Jan  1 08:11 .
drwxrwxr-x 1994 user user 69632 Jan  1 08:11 ..
-rw-rw-r--    1 user user  6495 Jan  1 08:11 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 08:06 dl
drwxrwxr-x    2 user user  4096 Jan  1 08:06 input
drwxrwxr-x    2 user user  4096 Jan  1 08:11 out
-rw-rw-r--    1 user user  4024 Jan  1 08:11 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 08:11 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 08:09 probe
drwxrwxr-x    2 user user  4096 Jan  1 08:09 runs
-rw-rw-r--    1 user user     0 Jan  1 08:11 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Jan  1 08:06 .
drwxrwxr-x 7 user user 4096 Jan  1 08:11 ..
-rw-rw-r-- 1 user user    2 Jan  1 08:06 accepted_results.json
-rw-rw-r-- 1 user user 3834 Jan  1 08:06 problem.json
-rw-rw-r-- 1 user user  101 Jan  1 08:06 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 08:06 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 08:11 .
drwxrwxr-x 7 user user 4096 Jan  1 08:11 ..
-rw-rw-r-- 1 user user  319 Jan  1 08:11 log.md
-rw-rw-r-- 1 user user  645 Jan  1 08:11 sources.md
   56   641  4024 notes_plan.md
   66  1047  6495 notes_statement.md
    5   105   547 notes_literature.md
    0     1     2 input/accepted_results.json
   60   466  3834 input/problem.json
    3    16   101 input/related_index.md
    0     1     2 input/related_issues.json
  190  2277 15005 total
0 issue(s) name PC-1607
````

### TOOL RESULT  2027-01-01T08:11:45

````
[setup line removed]

## Main target
Theorem (Assumption A of Liu and Ou, all n>=3, C^2). Sigma in R^{2n} compact C^2 strictly convex, finitely many prime closed
characteristics. For every a in A(v), x_{j(1)} is irrationally elliptic: gamma ~ N_1(1,1) <> R(theta_1) <> ... <> R(theta_{n-1}),
all theta_l/(2 pi) irrational. Answer: Yes.

## What counts as settled
A complete proof for every a in A(v), every n>=3, C^2 (not only C^infinity), degenerate case included, with the assignment N -> x^{2m}
made precise (see Risks 1).

## Routes
Route A (best, no open step found).
1. At s=1 the Liu-Ou inequalities force equality: 2N-2+n = i(x,2m)+nu(x,2m)-1, p_-=1, normal form (3.15). KNOWN (their Thm 3.6).
2. Every visible iterate carries exactly one rational equivariant degree, degrees biject onto {n,n+2,...} (Maslov), order by action =
   order by degree = order by mean index. KNOWN for smooth M (arXiv:2410.13093 Thm C, Cor D, Thm E). Their Remark 1.1 says C^2 should be
   enough, but the paper assumes smooth. For C^2 convex: ROUTINE but must be written, via the dual functional (brief, section C2).
3. Top degree at x^{2m} means the degenerate part is a local maximum, so the top degree persists on all iterates that are multiples of L
   (L = even common order of the roots of unity). KNOWN (Gromoll-Meyer, periodicity of critical modules).
4. Rank count on both sides of one recurrence event whose cluster has c visible iterates y_j^{2M_j}. ROUTINE. It gives delta = n-c for x,
   where delta = p_0+p_+ +q_- +q_0+r~+2 r~_0 (half the degenerate dimension).
5. The same count for the action-minimising orbit (degree n, local minimum) gives delta_minus = c-n >= 0. ROUTINE.
6. So c=n and delta=0. Then (3.15) has only irrational rotations. Done.
Route B: cite Theorem A and the proof of Theorem D of arXiv:2611.17542 and identify x_{j(1)} with their top orbit. Smooth case only, sketchy.
Route C: index arithmetic alone. OPEN and probably impossible: step 2 is really needed.

## Probe
probe/probe.py, log runs/probe.log.
- Mirror identity top(2M+l)-top(2M-l) = 2(top(l)+1-delta): 3983 random normal forms, 0 failures.
- Bottom identity i(2M+l)-i(2M-l) = 2(i(l)+1+delta_minus) with integer delta_minus >= 0: 0 failures, minimum 0.
- Ellipsoids n=3,4,5: rank by action equals half the Morse index for all 2000+ iterates each.
- Concatenation inequality psi(u*v) <= psi(u)+psi(v), psi=l_K^2/(4A): 3000 random cases, never violated (it is Cauchy-Schwarz).
No counterexample seen. These tests check the identities, not the topology in step 2.

## The bar
- Liu-Ou arXiv:2603.12656 Thm 1.2, 3.6: x_{j(1)} elliptic with normal form (3.15). Irrationally elliptic only if Sigma is non-degenerate.
- Cineli-Ginzburg-Gurel arXiv:2611.17542 Thm D: at least two non-degenerate irrationally elliptic orbits, smooth, dynamically convex.
  Not stated for the Long-Zhu orbit, for every a, or for C^2. This is the closest result and must be named first.
- Li-Liu-Wang arXiv:2510.06597: two such orbits when there are exactly n prime orbits.

## Open statement
"it is still unknown whether the following Assumption A holds, except for the case n=2. We believe it to be true for n>=3, but we are
currently unable to prove it" (arXiv:2603.12656, Remark 1.4).

## Risks
1. Long-Zhu Def 0.4 defines "visible" by numbers only: f(u)=c_k and index interval contains 2k-2+n. A homologically invisible orbit z with exactly
   the same action could satisfy it. I have no argument excluding such a degenerate z. The homological assignment (nonzero critical
   module in degree 2N-2) is unique by step 2. State this convention openly, try to exclude z, and say so if it cannot be done.
2. The C^2 version of step 2 needs care: finite-dimensional reduction, Smith inequality, local modules over F_p.
3. Novelty: Theorem D is close. The new content is every a, the identification of the orbit, C^2, and a short count.

## Problem faults
None that blocks. The assignment is ambiguous 
[... 6518 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:11:46

````
command:
cd /WORK; cut -c1-3000 notes_literature.md | head -120; ls [agent-state path redacted]
````

### TOOL RESULT  2027-01-01T08:11:46

````
The search for earlier work is still running (started 2027-01-01 08:11 UTC).
````

### TOOL CALL Bash  2027-01-01T08:11:49

````
command:
cd /WORK; cat input/problem.json | cut -c1-4000; cat out/log.md out/sources.md; P="python3 -I /TOOLS/read_paper.py"; for a in 2603.12656 2410.13093 2611.17542 math/0109116; do echo "=== $a"; $P $a | cut -c1-200 | tail -n +1 | head -60; done
````

### TOOL RESULT  2027-01-01T08:11:49

````
{
 "id": "PC-001607",
 "no": 1607,
 "title": "Irrational ellipticity of the leading common-index-jump orbit without a nondegeneracy assumption",
 "summary": "Must a specially selected periodic orbit on a convex energy surface be stable, with nearby motion rotating only at irrational angles?",
 "statement": "Let $n\\ge3$ and let $\\Sigma=\\partial K\\subset\\mathbb R^{2n}$ be a compact $C^2$ strictly convex energy hypersurface with positive-definite second fundamental form, $0\\in\\operatorname{int}K$, and finitely many geometrically distinct prime closed characteristics. Write $H=j^\\alpha$, with $j$ the gauge of the convex body bounded by $\\Sigma$ and $1<\\alpha<2$. Use the infinitely variationally visible prime orbits of the Long–Zhu construction for $H$, namely those with iterates realizing arbitrarily highly indexed Fadell–Rabinowitz min–max levels of the dual Hamiltonian action. Let $D_j$ be the mean Maslov index of the $j$-th such orbit $x_j$ and $e^{i\\theta_{j\\ell}}$ its unit-circle multipliers with $0<\\theta_{j\\ell}<2\\pi$. Form the vector $v$ of the coordinates $1/D_j$ and $\\theta_{j\\ell}/(\\pi D_j)$ as in Liu and Ou (2.9), and let $V$ be the tangent space at zero of the torus closure of $\\{mv\\bmod1:m\\ge1\\}$. Set $A(v)=\\{a\\in V:a_k\\ne0\\text{ whenever }v_k\\notin\\mathbb Q\\}$. For $a\\in A(v)$, use its coordinate sign vertex in the simultaneous index recurrence and the variational assignment of Theorem 2.4. In a resulting tuple $(N,m_1,\\ldots,m_q)$, $x_{j(1)}^{2m_{j(1)}}$ is the iterate assigned to the $N$-th min–max level $c_N$, with $2N-2+n$ in its Maslov index interval $[i,i+\\nu-1]$, where $\\nu$ is its multiplier-one nullity. Is $x_{j(1)}$ irrationally elliptic for every such direction, as in Assumption A? Here its transverse return map must be symplectically conjugate to planar rotation blocks with angles irrational in units of $2\\pi$.",
 "field": "mathematical_physics",
 "sub": "other",
 "also": [
  "nonlinear_dynamics"
 ],
 "tags": [
  "closed characteristics",
  "Maslov-type index",
  "common index jump",
  "irrational ellipticity",
  "convex Hamiltonian systems"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2026,
 "evidence": "E2",
 "tier": "open_problem",
 "checked": "2026-11-30",
 "sources": [
  {
   "title": "Three elliptic closed characteristics on the non-degenerate compact convex hypersurfaces in ℝ^6",
   "venue": "arXiv preprint",
   "year": 2026,
   "url": "https://arxiv.org/abs/2603.12656",
   "role": "posed"
  },
  {
   "title": "Three elliptic closed characteristics on the non-degenerate compact convex hypersurfaces in ℝ^6",
   "venue": "arXiv preprint",
   "year": 2026,
   "url": "https://arxiv.org/abs/2603.12656",
   "role": "progress"
  },
  {
   "title": "On the Hofer–Zehnder conjecture for Reeb flows without symmetry",
   "venue": "arXiv preprint",
   "year": 2026,
   "url": "https://arxiv.org/abs/2611.17542",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "settled": [
  {
   "text": "Cineli, Ginzburg, and Gurel (Nov 2026, Theorem D) prove the downstream two-irrationally-elliptic-orbits consequence for C^infty dynamically convex star-shaped hypersurfaces via equivariant symplectic homology, without proving Maslov-index Assumption A for all a in A(v) or C^2 surfaces.",
   "url": "https://arxiv.org/abs/2611.17542",
   "locator": "Sec. 1.2.2, Theorem D"
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Examine dimension six with exactly three prime closed orbits and check whether a degenerate multiplier is compatible with the index interval of the leading iterate.",
 "importance_why": "It would remove an assumption from an index-theoretic proof that convex energy surfaces carry at least two irrationally elliptic periodic orbits."
}
# Log
- 2027-01-01 08:11 UTC: Read the problem entry and the sources. Found no earlier answer in the public issue search. Found a proof route by counting ranks on both sides of a 
[... 7829 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:11:49

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2603.12656 --grep "Assumption A" | cut -c1-600| head -40; $P --help 2>&1 | head
````

### TOOL RESULT  2027-01-01T08:11:50

````
123: How to obtain the irrationally elliptic without the non-degeneracy condition in Theorem 1.2 is an interesting question, but for now, we are unable to do so. In fact, it is still unknown whether the following Assumption A holds, except for the case $n=2$. We believe it to be true for $n\geq 3$, but w
  125: Assumption A : Consider the surfaces $\Sigma\in\mathcal{H}(2n)$ with ${}^{\#}\widetilde{\mathcal{J}}(\Sigma)<+\infty$, then for any $a\in A(v)$, $x_{j(1)}$ is an irrational
  130: Under Assumption A, then for any surfaces $\Sigma\in\mathcal{H}(2n)$ with ${}^{\#}\widetilde{\mathcal{J}}(\Sigma)<+\infty$, at least two closed characteristics are irrational elliptic.
  729: Moreover, under Assumption A , by a similar proof of Theorem 1.2 , we can easily obtain Theorem 1.5 .
  733: From Lemma 3.3 , we can choose an $\hat{a}\in A(v)$ such that $\chi_{j(1)}(\hat{a})=1$, Assumption A tells us that $x_{j(1)}$ is irrational elliptic , then similar the proof of Theorem 1.2 , take $a=-\hat{a}$, we have inject map $p(\tilde{N}-s+1)=([(\tau_{\tilde{j}(s)},x_{\tilde{j}(s)})],2\tilde{m}_
  734: must distinct from $x_{j(1)}$, use Assumption A again, $x_{\tilde{j}(1)}$ is another irrational elliptic closed characteristics.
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
````

### TOOL CALL Bash  2027-01-01T08:11:53

````
command:
cd /PAPERS; sed -n '30,135p' 2603.12656.txt | cut -c1-1800
````

### TOOL RESULT  2027-01-01T08:11:53

````
## 1 Introduction and main results

Let $\Sigma$ be a $C^{2}$ compact hypersurface in $\mathbb{R}^{2n}$ that is strictly convex with respect to the origin, i.e., the tangent hyperplane of $\Sigma$ at any $x\in\Sigma$ does not pass through the origin. Without loss of generality, we suppose it contains the origin. We denote the set of all such hypersurfaces in $\mathbb{R}^{2n}$ by $\mathcal{H}(2n)$.

For $x\in\Sigma$, let $N_{\Sigma}(x)$ be the outward unit normal vector of $\Sigma$ at $x$, satisfying $N_{\Sigma}(x)\cdot x=1$. We consider closed characteristics $(\tau,x)$ on $\Sigma$, which are solutions of the following problem

$\begin{cases}\dot{x}(t)=JN_{\Sigma}(x(t)),\ x(t)\in\Sigma,\ \forall t\in\mathbb{R},\\
x(\tau)=x(0),\end{cases}$

(1.1)

where $J=\begin{pmatrix}0&-I_{n}\\
I_{n}&0\end{pmatrix}$ is the standard symplectic matrix and $\tau>0$. A closed characteristic $(\tau,x)$ is prime with $\tau$ being the minimal period. Two closed characteristics $(\tau,x)$ and $(\sigma,y)$ are called geometrically distinct if $x(\mathbb{R})\neq y(\mathbb{R})$. The set of all geometrically distinct closed characteristics is denoted by $\widetilde{\mathcal{J}}(\Sigma)$, and let $[(\tau,x)]$ be the equivalence class of closed characteristics geometrically identical to $(\tau,x)$.

Let $j:\mathbb{R}^{2n}\to\mathbb{R}$ be the gauge function of $\Sigma$, i.e., $j(\lambda x)=\lambda$ for $x\in\Sigma$ and $\lambda\geq 0$, then $j\in C^{2}(\mathbb{R}^{2n}\setminus\{0\},\mathbb{R})\cap C^{1}(\mathbb{R}^{2n},\mathbb{R})$ and $\Sigma=j^{-1}(1)$. Fix a constant $\alpha\in(1,2)$ and define the Hamiltonian function $H_{\alpha}:\mathbb{R}^{2n}\to[0,+\infty]$ by

$H_{\alpha}(x)=j(x)^{\alpha},\quad\forall x\in\mathbb{R}^{2n}.$

Then $H_{\alpha}\in C^{2}(\mathbb{R}^{2n}\setminus\{0\},\mathbb{R})\cap C^{1}(\mathbb{R}^{2n},\mathbb{R})$ is convex and $\Sigma=H_{\alpha}^{-1}(1)$. It is well known that the problem ( 1.1 ) is equivalent to the following given energy problem of the Hamiltonian system

$\begin{cases}\dot{x}(t)=JH_{\alpha}^{\prime}(x(t)),\ H_{\alpha}(x(t))=1,&\forall t\in\mathbb{R},\\
x(\tau)=x(0).\end{cases}$

(1.2)

Denote by $\widetilde{\mathcal{J}}(\Sigma,\alpha)$ the set of all geometrically distinct solutions $(\tau,x)$ of ( 1.2 ) where $\tau$ is the minimal period of $x$. Note that elements in $\widetilde{\mathcal{J}}(\Sigma)$ and $\widetilde{\mathcal{J}}(\Sigma,\alpha)$ are one to one correspondent to each other.

Let $(\tau,x)\in\widetilde{\mathcal{J}}(\Sigma,\alpha)$, the fundamental solution $\gamma_{x}:[0,\tau]\to\text{Sp}(2n)$ with $\gamma_{x}(0)=I_{2n}$ of the linearized Hamiltonian system

$\dot{y}(t)=JH_{\alpha}^{\prime\prime}(x(t))y(t),\quad\forall t\in\mathbb{R}$

(1.3)

is called the associated symplectic path of $(\tau,x)$. The eigenvalues of $\gamma_{x}(\tau)$ are called Floquet multipliers, and
denote the elliptic height $e(\gamma_{x}(\tau))$ of $\gamma_{x}(\tau)$ to be the total algebraic multiplicity of all eigenvalues of $\gamma_{x}(\tau)$ on the unit circle
$\mathbb{U}=\{z\in\mathbb{C}\,|\,|z|=1\}$. As usual, a closed characteristic $(\tau,x)$ is non-degenerate, if $1\in\sigma(x)$ is of algebraic multiplicity $2$; a hypersurface $\Sigma$ is called non-degenerate, if all the closed characteristics on the given hypersurface together with all of their iterations are non-degenerate as periodic
solutions of the corresponding Hamiltonian system. A closed characteristic $(\tau,x)$ is called elliptic, if $e(\gamma_{x}(\tau))=2n$; hyperbolic if $1$ is a double Floquet multiplier of it and $e(\gamma_{x}(\tau))=2$; irrationally elliptic if in an appropriate coordinate $\gamma_{x}(\tau)$ is the $\diamond$-product of one $N_{1}(1,1)=\left(\begin{array}[]{cc}1&1\\
0&1\\
\end{array}\right)$
and $n-1$ rotation matrices $\left(\begin{array}[]{cc}\cos\theta_{i}&-\sin\theta_{i}\\
\sin\theta_{i}&\cos\theta_{i}\\
\end{array}\right)$
with rotation angles $\theta_{i}$ being irrational multiples of $\pi$ for $1\leq i\leq n-1$. Hence, the sta
[... 7368 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:11:53

````
command:
cd /PAPERS; sed -n '263,478p' 2603.12656.txt | cut -c1-2500
````

### TOOL RESULT  2027-01-01T08:11:53

````
### 2.2 Iterative formula of the Maslov-type index

The splitting numbers of a symplectic matrix $M\in\mathrm{Sp}(2n)$ with respect to $\omega\in\mathbb{U}$ can be defined as

$S_{M}^{\pm}(\omega)=\lim_{\varepsilon\to 0^{+}}i_{\omega\exp(\pm\sqrt{-1}\varepsilon)}(\gamma)-i_{\omega}(\gamma).$

Clearly, if $\omega\notin\sigma(M)$, then $S_{M}^{\pm}(\omega)=0$. If $\omega\in\sigma(M)$, since splitting numbers are symplectically additive and any symplectic matrix can be decomposed into the diamond product of basic normal forms, we present the splitting numbers of basic normal forms below.

For the basic normal form

$\displaystyle D(\lambda)=\begin{pmatrix}\lambda&0\\
0&\lambda^{-1}\end{pmatrix},\quad\lambda=\pm 2;\ \ N_{1}(\lambda,a)=\begin{pmatrix}\lambda&a\\
0&\lambda\end{pmatrix},\quad\lambda=\pm 1,a=\pm 1,0,$

$\displaystyle R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta\end{pmatrix},\ \ N_{2}(\omega,b)=\begin{pmatrix}R(\theta)&b\\
0&R(\theta)\end{pmatrix},\quad\theta\in(0,\pi)\cup(\pi,2\pi),$

where $b=\begin{pmatrix}b_{1}&b_{2}\\
b_{3}&b_{4}\end{pmatrix}$, $b_{i}\in\mathbb{R}$ and $b_{2}\neq b_{3}$, $\omega=e^{\sqrt{-1}\theta}$, we have

$\displaystyle\left(S_{D(\lambda)}^{+}(e^{\sqrt{-1}\theta}),S_{D(\lambda)}^{-}(e^{\sqrt{-1}\theta})\right)$
$\displaystyle=(0,0),\ \ \left(S_{R(\theta)}^{+}(e^{\sqrt{-1}\theta}),S_{R(\theta)}^{-}(e^{\sqrt{-1}\theta})\right)=(0,1),$

$\displaystyle\left(S_{N_{1}(1,a)}^{+}(1),S_{N_{1}(1,a)}^{-}(1)\right)$
$\displaystyle=\begin{cases}(1,1),&\text{if }a=1\ \text{or}\ 0,\\
(0,0),&\text{if }a=-1,\end{cases}$

$\displaystyle\left(S_{N_{1}(-1,a)}^{+}(-1),S_{N_{1}(-1,a)}^{-}(-1)\right)$
$\displaystyle=\begin{cases}(1,1),&\text{if }a=-1\ \text{or}\ 0,\\
(0,0),&\text{if }a=1,\end{cases}$

$\displaystyle\left(S_{N_{2}(\omega,b)}^{+}(e^{\sqrt{-1}\theta}),S_{N_{2}(\omega,b)}^{-}(e^{\sqrt{-1}\theta})\right)$
$N_{2}(\omega,b)$ $N_{2}(\omega,b)$ $\displaystyle=\begin{cases}(1,1),&\text{if $ $ is nontrivial},\\
(0,0),&\text{if $ $ is trivial}.\end{cases}$

Here we call $N_{2}(\omega,b)$ nontrivial if $(b_{2}-b_{3})\sin\theta<0$ and trivial if $(b_{2}-b_{3})\sin\theta>0$.
For any $M_{i}\in\emph{Sp}(2n_{i})$ with $i=0$ and $1$, there holds

$S^{\pm}_{M_{0}\diamond M_{1}}(\omega)=S^{\pm}_{M_{0}}(\omega)+S^{\pm}_{M_{1}}(\omega),\ \ \text{and}\ \ S^{\pm}_{M}(\omega)=S^{\mp}_{M}(\bar{\omega}),\ \ \forall\ \ \omega\in\mathbb{U}.$

where $\bar{\omega}$ is the conjugate of $\omega$. Based on the splitting numbers, Long-Zhu [ 19 ] presented the abstract precise iteration formula for the Maslov-type index:

$\displaystyle i(\gamma,m)$
$\displaystyle=m\left(i(\gamma,1)+S_{M}^{+}(1)-C(M)\right)$

$\displaystyle+2\sum_{\theta\in(0,2\pi)}E\left(\frac{m\theta}{2\pi}\right)S_{M}^{-}\left(e^{\sqrt{-1}\theta}\right)-\left(S_{M}^{+}(1)+C(M)\right),$

where
$C(M)=\sum_{0<\theta<2\pi}S_{M}^{-}\left(e^{\sqrt{-1}\theta}\right),$
and $\gamma(\tau)$ is symplectically similar to the following form,

$\displaystyle\gamma(\tau)$
$\displaystyle\simeq N_{1}(1,1)^{\diamond p_{-}}\diamond I_{2p_{0}}\diamond N_{1}(1,-1)^{\diamond p_{+}}\diamond N_{1}(-1,1)^{\diamond q_{-}}\diamond-I_{2q_{0}}\diamond N_{1}(-1,-1)^{\diamond q_{+}}$

(2.2)

$\displaystyle\diamond R(\theta_{1})\diamond\cdots\diamond R(\theta_{r})\diamond N_{2}(\omega_{1},u_{1})\diamond\cdots\diamond N_{2}(\omega_{r_{*}},u_{r_{*}})$

$\displaystyle\diamond N_{2}(\lambda_{1},v_{1})\diamond\cdots\diamond N_{2}(\lambda_{r_{0}},v_{r_{0}})\diamond M_{k},$

where $N_{2}(\omega_{j},u_{j})$ are nontrivial forms with $\omega_{j}=e^{\sqrt{-1}\alpha_{j}}$, $\alpha_{j}\in(0,\pi)\cup(\pi,2\pi)$ and $u_{j}=\begin{pmatrix}u_{j1}&u_{j2}\\
u_{j3}&u_{j4}\end{pmatrix}\in\mathbb{R}^{2\times 2}$; $N_{2}(\lambda_{j},v_{j})$ are trivial forms with $\lambda_{j}=e^{\sqrt{-1}\beta_{j}}$, $\beta_{j}\in(0,\pi)\cup(\pi,2\pi)$ and $v_{j}=\begin{pmatrix}\nu_{j1}&\nu_{j2}\\
\nu_{j3}&\nu_{j4}\end{pmatrix}\in\mathbb{R}^{2\times 2}$; $M_{k}=D(2)^{\diamond k}$ or $D(-2)\diamond D(2)^{\diamo
[... 8842 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:11:54

````
command:
cd /PAPERS; sed -n '479,735p' 2603.12656.txt | cut -c1-2500
````

### TOOL RESULT  2027-01-01T08:11:54

````
## 3 The elliptic closed characteristics

Based on Theorems 2.1 and Theorem 2.4 , Hu-Ou [ 10 ] give
some inequalities below. These inequalities are useful in our proof of the main Theorems.

###### Lemma 3.1 .

(cf. Thm 2.7 of [ 10 ] )
For any $s\in\{1,\dots,\varrho_{n}(\Sigma)\}$, we have

$2s\geq n+S_{M_{j(s)}}^{+}(1)+C(M_{j(s)})-2\Delta_{j(s)}-\nu(x_{j(s)},2m_{j(s)})+1,$

(3.1)

$2s\leq n+S_{M_{j(s)}}^{+}(1)+C(M_{j(s)})-2\Delta_{j(s)}.$

(3.2)

###### Lemma 3.2 .

(cf. Cor 2.8 of [ 10 ] )
For any $s_{1},s_{2}\in\{1,\dots,\varrho_{n}(\Sigma)\}$ with $s_{1}<s_{2}$,

i) If $D_{j(s_{2})}\in\mathbb{Q}$, then $\chi_{j(s_{2})}(a)=0$ and

$\displaystyle N=\left(\left[\frac{N}{MD_{j(s_{2})}}\right]+\chi_{j(s_{2})}(a)\right)MD_{j(s_{2})}$
$\displaystyle<$
$\displaystyle\left(\left[\frac{N}{MD_{j(s_{1})}}\right]+\chi_{j(s_{1})}(a)\right)MD_{j(s_{1})}$

with $D_{j(s_{1})}\in\mathbb{R}\setminus\mathbb{Q}$, $\chi_{j(s_{1})}(a)=1$.

ii) If $\chi_{j(s_{2})}(a)=1$, then $D_{j(s_{2})}\in\mathbb{R}\setminus\mathbb{Q}$ and

$\displaystyle N<\left(\left[\frac{N}{MD_{j(s_{2})}}\right]+\chi_{j(s_{2})}(a)\right)MD_{j(s_{2})}$
$\displaystyle<$
$\displaystyle\left(\left[\frac{N}{MD_{j(s_{1})}}\right]+\chi_{j(s_{1})}(a)\right)MD_{j(s_{1})}$

with $D_{j(s_{1})}\in\mathbb{R}\setminus\mathbb{Q}$, $\chi_{j(s_{1})}(a)=1$.

iii)

$\displaystyle\chi_{j(s_{2})}(a)\leq\chi_{j(s_{1})}(a).$

Based on the $iii)$ of Lemma 3.2 , Lemma 2.5 , we can easy to obtain below a simple but useful lemma.

###### Lemma 3.3 .

We can choose an $\hat{a}\in A(v)$ such that $\chi_{j(1)}(\hat{a})=1$.

###### Proof.

From Lemma 2.5 , we can choose an $\hat{a}\in A(v)$ such that $\chi_{j(s)}(\hat{a})=1$ for some $s=1,...,\varrho_{n}(\Sigma)$.
Since $iii)$ of Lemma 3.2 implies that $1=\chi_{j(s)}(\hat{a})\leq\chi_{j(1)}(\hat{a})$, hence $\chi_{j(1)}(\hat{a})=1$.
∎

We must mention that the variable $\Delta_{j(s)}$ in Lemma 3.2 is important in the analysis of the ellipticity of the closed characteristics. In the following, we present an non-trivial estimation for variable $\Delta_{j(s)}$.

###### Theorem 3.4 .

For any $s\in\{1,\dots,\varrho_{n}(\Sigma)\}$, we have following estimation

$\displaystyle\Delta_{j(s)}\leq r-\tilde{r}+r_{*}-\tilde{r}_{*}.$

(3.3)

Moreover, if $\chi_{j(s)}(a)=0$ and $\hat{i}(x_{j(s)},1)\in\mathbb{R}\setminus\mathbb{Q}$, then we have

$\displaystyle\Delta_{j(s)}\leq r-\tilde{r}-1+r_{*}-\tilde{r}_{*}.$

(3.4)

###### Proof.

From the properties of the splitting number in Section 2.2, for variable $\Delta_{j(s)}$, we have

$\displaystyle\Delta_{j(s)}$
$\displaystyle=$
$\displaystyle\sum_{\{m_{j(s)}\frac{\theta}{\pi}\}\in(0,\delta)}S_{M_{j(s)}}^{-}(e^{\sqrt{-1}\theta})$

(3.5)

$\displaystyle=$
$\displaystyle\sum_{\begin{subarray}{c}l=1\\
\{m_{j(s)}\frac{\theta_{l}}{\pi}\}\in(0,\delta)\end{subarray}}^{r}S_{M_{j(s)}}^{-}(e^{\sqrt{-1}\theta_{l}})+\sum_{\begin{subarray}{c}l=1,\,\theta=\alpha_{l}\,\text{or}\,2\pi-\alpha_{l},\\
\{m_{j(s)}\frac{\theta}{\pi}\}\in(0,\delta)\end{subarray}}^{r_{*}}S_{M_{j(s)}}^{-}(e^{\sqrt{-1}\theta}).$

First, from ( 2.8 ) in Theorem 2.1 , we have the trivial estimation

$\displaystyle\sum_{\begin{subarray}{c}l=1\\
\{m_{j(s)}\frac{\theta_{l}}{\pi}\}\in(0,\delta)\end{subarray}}^{r}S_{M_{j(s)}}^{-}(e^{\sqrt{-1}\theta_{l}})\leq r-\tilde{r}.$

(3.6)

Moreover, one can see that if $\{m_{j(s)}\frac{\alpha_{l}}{\pi}\}\in(0,\delta)$, then $\{m_{j(s)}\frac{2\pi-\alpha_{l}}{\pi}\}=\{1-m_{j(s)}\frac{\alpha_{l}}{\pi}\}\in(1-\delta,1)$.
Similar, if $\{m_{j(s)}\frac{2\pi-\alpha_{l}}{\pi}\}\in(0,\delta)$, then $\{m_{j(s)}\frac{\alpha_{l}}{\pi}\}\in(1-\delta,1)$. Take $\delta$ small enough, only one of $\{m_{j(s)}\frac{\alpha_{l}}{\pi}\}$, $\{m_{j(s)}\frac{2\pi-\alpha_{l}}{\pi}\}$ belong to $(0,\delta)$, hence we have estimation

$\displaystyle\sum_{\begin{subarray}{c}l=1,\,\theta=\alpha_{l}\,\text{or}\,2\pi-\alpha_{l},\\
\{m_{j(s)}\frac{\theta}{\pi}\}\in(0,\delta)\end{subarray}}^{r_{*}}S_{M_{j(s)}}^{-}(e^{\sqrt{-1}\theta})\leq r_{*}-\tilde{r}_{*}.$

[... 8853 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:11:55

````
command:
cd /PAPERS; sed -n '600,770p' 2611.17542.txt | cut -c1-1500
````

### TOOL RESULT  2027-01-01T08:11:55

````
###### Theorem 2.1 ( [ ÇG224 ] ) .

Assume that the Reeb flow on the boundary of a star-shaped domain
$W\subset{\mathbb{R}}^{2n}$ is non-degenerate, dynamically convex and has
finitely many prime closed orbits. Then

•

the flow has exactly $n$ non-alternating prime closed orbits;

•

the Conley–Zehnder indices of good iterates partition the set
$\{n+1,n+3,\ldots\}$ ;

•

all closed orbits have the same mean index-action ratio;

•

all pairwise ratios of the mean indices of the distinct prime
closed orbits are irrational, and, in particular, all closed
orbits have distinct mean indices;

•

for any two closed orbits $z$ and $z^{\prime}$ (good or bad),
$\mu(z)\geq\mu(z^{\prime})$ whenever $\operatorname{\hat{\mu}}(z)>\operatorname{\hat{\mu}}(z^{\prime})$ , and the former
inequality is strict when both orbits are good.

###### Remark 2.2 .

Note that, by the penultimate point of the theorem, the linearized
flows along prime closed orbits are distinct. Hence, these flows form
a genuine subset of $\operatorname{\widetilde{Sp}}(2m)$, $m=n-1$, rather than a multiset.

Referring the reader to [ ÇG224 ] for detailed proofs, here we
only point out the key steps in the argument. Denote by $\operatorname{SH}^{t}(W)$ the
filtered symplectic homology of $W$ with coefficients in a fixed field
${\mathbb{F}}$, and set $D_{t}=\dim\operatorname{SH}^{t}(W)$. The central point of the proof is
that $D_{t}=1$ for all $t>0$. (This identity does not require
non-degeneracy.) Then, for instance, the third item is a consequence
of this fact and a result from [ G220 ] . The first ingredient of
the proof is an a priori bound on the bar length in the
persistence module $\operatorname{SH}^{t}(W)$: all bars have finite length, which is
bounded above by some constant independent of $t$ and ${\mathbb{F}}$; see
[ GS ] . Then, $D_{\max}:=\max_{\tau}D_{\tau}<\infty$ due to this
upper bound and the fact that $\operatorname{\hat{\mu}}(x)>0$ for all closed Reeb orbits
$x$ by the dynamical convexity condition. The fact that $D_{t}\geq 1$
for all ${\mathbb{F}}$, including ${\mathbb{F}}={\mathbb{Q}}$, follows from the Smith inequality,
$D_{pt}\geq D_{t}$, for ${\mathbb{F}}={\mathbb{F}}_{p}$ for all primes $p>0$; see
[ Se , ShZh ] . (These two ingredients appear to be common to all
results of this type starting with [ Sh ] .) Furthermore, by the
Smith inequality again, $D_{t}=D_{\max}$ for $t$ in a sequence of
arbitrarily long action intervals $I$. Finally, we show that
$D_{t}\leq 1$ for some $I$ and $t\in I$, and hence
$1\leq D_{t}\leq D_{\max}\leq 1$ for $t>0$, i.e., $D_{t}=1$. This is done
via the index recurrence theorem, which is essentially an input from
the geometry of numbers, heavily relying on the dynamical convexity;
see [ ÇG224 , Sec. 3.2] .

We conclude this section by sketching how Theorem D
follows from the proof of [ ÇG224 , Thm. A] .

###### Proof of Theorem D .

The proof of [ ÇG224 , Thm. A] entails, for every $\epsilon>0$, the
construction of an interval

${\mathcal{I}}=[d-n+1,d+n-1],$

where $d$ is an even integer, $n$ distinct prime closed orbits
$x_{1},\ldots,x_{n}$, and positive even integers $k_{1},\ldots,k_{n}$
satisfying several conditions. (See [ ÇG224 , Sec. 4.1.1] .)
These conditions are

•

$\big|\operatorname{\hat{\mu}}\big(x_{i}^{k_{i}}\big)-d\big|<\epsilon$ for all $i$;

•

the local $S^{1}$-equivariant symplectic homology
$\operatorname{CH}\big(x_{i}^{k_{i}}\big)$ of $x_{i}^{k_{i}}$ over ${\mathbb{Q}}$ is
one-dimensional and hence concentrated in one degree, which we
denote by $\deg\big(x_{i}^{k_{i}}\big)$;

•

$\big|\operatorname{\hat{\mu}}\big(x_{i}^{k_{i}}\big)-\deg\big(x_{i}^{k_{i}}\big)\big|\leq n-1$;

•

for every integer $\ell\in{\mathcal{I}}$ of the same parity as $n-1$
there exists exactly one $x_{i}$ with $\deg\big(x_{i}^{k_{i}}\big)=\ell$.

Next, recall that whenever a closed (possibly degenerate) orbit $y$ is
not elliptic, we have

(2.5)

$\operatorname{supp}\operatorname{CH}(y)\subset[\operatorname{\hat{\mu}}(y)-n+2,\opera
[... 3926 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:11:58

````
command:
cd /PAPERS; sed -n '560,905p' math_0109116.txt | cut -c1-900 | grep -v '^$'
````

### TOOL RESULT  2027-01-01T08:11:58

````
$i_{1}^{E}(u)\leq 2k-2\leq i_{1}^{E}(u)+\nu_{1}^{E}(u)-1.$
By the Maslov-type index theory defined above, Theorem 1
and results of Ekeland et al. contained in (V.3.21), (V.3.22),
Proposition V.3.3, and Theorem V.3.4 in the Section V.3 of [ 12 ] can
be rephrased as follows in Theorem 1.6, which forms one of the bases of our proof.
Theorem $\elevenrm 1.6$ .
$\displaystyle-\infty<c_{1}$
$\displaystyle=$
$\displaystyle\inf_{u\in E}f(u)\leq c_{2}\leq\cdots\leq c_{k}\leq c_{k+1}\leq\cdots<0,$
( (0.208) )
$\displaystyle c_{k}$
$\displaystyle\to$
$\displaystyle 0\qquad{\elevenrm as}\quad k\to+\infty,$
( (0.213) )
${}^{\#}\tilde{{\cal J}}({\Sigma})$
$\displaystyle=$
$\displaystyle+\infty\quad{\elevenrm if}\;\;c_{k}=c_{k+1}\;\;{\elevenrm for\;some}\;\;k\in{\elevenbf N}.$
( (0.218) )
For any given $k\in{\elevenbf N}$ , there exists $(\tau,x)\in{\cal J}({\Sigma},\alpha)$ and
$m\in{\elevenbf N}$ such that for
$\displaystyle u^{x}_{m}(t)$
$\displaystyle=$
$\displaystyle{\elevenrm(}m\tau)^{(\alpha-1)/(2-\alpha)}\dot{x}(m\tau t),\quad 0\leq t\leq 1,$
( (0.223) )
there hold
$\displaystyle f^{\prime}(u^{x}_{m})$
$\displaystyle=$
$\displaystyle 0,\quad f(u^{x}_{m})=c_{k},$
( (0.228) )
$\displaystyle i(x,m)$
$\displaystyle\leq$
$\displaystyle 2k-2+n\leq i(x,m)+\nu(x,m)-1.$
( (0.233) )
Based upon ( (0.229) ) and ( (0.234) ), the following
definitions are as introduced in [ 27 ] .
Definition 0.4.   For any $\Sigma\in{\cal H}(2n)$ and $\alpha\in(1,2)$ ,
$(\tau,x)\in{\cal J}({\Sigma},\alpha)$
is $(m,k)$ - variationally visible , if there exist some $m$ and
$k\in{\elevenbf N}$ such that ( (0.229) ) and ( (0.234) ) hold for $u_{m}^{x}$
defined by ( (0.224) ). We call
$(\tau,x)\in{\cal J}(\Sigma,\alpha)$ infinite variationally visible , if
there exist infinitely
many $(m,k)$ such that $(\tau,x)$ is $(m,k)$ -variationally visible. We denote by
${\cal V}({\Sigma},\alpha)$ (or ${\cal V}_{\infty}({\Sigma},\alpha)$ ) the subset of $\tilde{{\cal J}}({\Sigma},\alpha)$ in which a
representative
$(\tau,x)\in{\cal J}({\Sigma},\alpha)$ of each $[(\tau,x)]$ is variationally visible (or infinite variationally visible).
1.4. Main new ideas and sketch of proofs.  We explain our ideas in the proof of Theorem 1 first.
As in [ 27 ] , we define the $m^{\elevenrm th}$ index interval
of $(\tau,x)\in{\cal J}({\Sigma},\alpha)$ by the closed interval
${\cal I}_{m}(\tau,x)=[i(x,m),i(x,m)+\nu(x,m)-1].$
( (0.238) )
We call the set
${\cal I}(\tau,x)=\bigcup_{m\geq 1}{\cal I}_{m}(\tau,x),$
( (0.243) )
the index cover set of $(\tau,x)$ . In Theorem 2 below, the
following new iteration inequality of the Maslov-type index theory is proved
for any $(\tau,x)\in{\cal J}(\Sigma,\alpha)$ :
$\displaystyle\quad\qquad i(x,m+1)-i(x,m)-\nu(x,m)$
$\displaystyle\hskip-7.0pt\geq\hskip-7.0pt$
$\displaystyle i(x,1)-\frac{e({\gamma}_{x}(\tau))}{2}+1$
( (0.248) )
$\displaystyle\hskip-7.0pt\geq\hskip-7.0pt$
$\displaystyle i(x,1)-n+1,\qquad\hbox{for all }m\in{\elevenbf N}.$
( (0.253) )
Here we should point out that ( (0.249) ) and ( (0.254) ) always hold without
the convexity condition on ${\Sigma}$ if we delete the $1$ from the right-hand sides of
these two inequalities. To get the sharper estimate with $1$ , we used the convexity
condition via the following splitting lemma.
Lemma $\elevenrm 1.3$ (Lemma 3.2 of [ 27 ] ).
Fix $\Sigma\in{\cal H}(2n)$ and
$\alpha\in(1,2)$. For any $(\tau,x)\in{\cal J}(\Sigma,\alpha)$ ,
there exist $P\in{\elevenrm Sp}(2n)$ and $M\in{\elevenrm Sp}(2n-2)$ such that
$\gamma_{x}(\tau)=P^{-1}(N_{1}(1,1)\diamond M)P,$
( (0.258) )
where $N_{1}(1,1)=\left(\matrix{1&1\cr 0&1\cr}\right)$.
The inequality ( (0.254) ) specially implies that all index intervals of $(\tau,x)$
are mutually disjoint, and introduces a way to estimate the ellipticity of
$(\tau,x)$ in terms of its iterated Maslov-type indices for some $m\in{\elevenbf N}$ .
Note that because the system (1.4) is autonomous, we always have
$\nu(x,m)\geq\nu(x,1)\geq 1.$
( (0.263) )
Together with Corollary 1 and ( (0.254) ), we the
[... 10140 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:12:00

````
command:
cd /PAPERS; sed -n '1742,1866p' math_0109116.txt | cut -c1-1500 | grep -v '^$'; echo =======; sed -n '3402,3432p' math_0109116.txt; grep -n "THEOREM\|Theorem 4\|Theorem 5" math_0109116.txt | head -40
````

### TOOL RESULT  2027-01-01T08:12:00

````
## 3 The injection map $p$
In this section, we make precise the correspondence between effective
integers and iterations of closed characteristics. This correspondence
is given by the map $p$ defined by the following lemma.
Lemma $\elevenrm 3.1$ .
Suppose ${}^{\#}\tilde{\cal J}(\Sigma,\alpha)<+\infty$ . Then there
exist an integer $K\geq 0$ and an injection map
$p:{\elevenbf N}+K\to{\cal V}_{\infty}({\Sigma},\alpha)\times{\elevenbf N}$ such that
(i)
For any $k\in{\elevenbf N}+K$ , $(\tau,x)\in{\cal J}(\Sigma,\alpha)$ and $m\in{\elevenbf N}$
satisfying $p(k)=([(\tau,x)],m)$ , ( (0.229) ) and ( (0.234) ) hold , and
(ii)
For any $k_{j}\in{\elevenbf N}+K$ , $k_{1}<k_{2}$ , $(\tau_{j},x_{j})\in{\cal J}({\Sigma},\alpha)$ satisfying
$p(k_{j})=([(\tau_{j},x_{j})],m_{j})$ with $j=1,2$ ,
(3.1) ${\displaystyle\hat{i}(x_{1},m_{1})<\hat{i}(x_{2},m_{2}).}$
Proof.  (i) By Theorem V.3.4 of [ 12 ] , for each $k\in{\elevenbf N}$ , there is a
$(\tau,x)\in{\cal J}({\Sigma},\alpha)$ such that $(\tau,x)$ is $(m,k)$ -variationally
visible for some $m\in{\elevenbf N}$ , i.e. $[(\tau,x)]\in{\cal V}(\Sigma,\alpha)$ . We define
a map $p_{1}:{\elevenbf N}\to{\cal V}(\Sigma,\alpha)\times{\elevenbf N}$ by $p_{1}(k)=([(\tau,x)],m)$ .
Since $\tilde{{\cal J}}(\Sigma)<+\infty$ , ( (0.284) ) holds by Theorem V.3.4
of [ 12 ] , i.e. $c_{j}<c_{k}<0$ whenever $j<k$ . Thus if
$p_{1}(j)=p_{1}(k)=([\tau,x)],m)$ for some $j<k$ , by ( (0.229) ), we obtain
$c_{j}=f(u_{m}^{x})=c_{k}.$
This contradiction proves that $p_{1}$ is injective.
Since ${}^{\#}\tilde{{\cal J}}({\Sigma})<+\infty$ , there exists an integer $K\geq 0$ such that
all critical values $c_{k+K}$ with $k\in{\elevenbf N}$ come from iterations of elements
in ${\cal V}_{\infty}(\Sigma,\alpha)$ . Thus $p_{1}(k+K)\in{\cal V}_{\infty}({\Sigma},\alpha)\times{\elevenbf N}$
for any $k\in{\elevenbf N}$ . We define
$p(k)=p_{1}(k),\qquad\hbox{for all }k\in{\elevenbf N}+K.$
( (0.892) )
Then $p$ is injective, and ( (0.229) ) and ( (0.234) ) hold.
(ii) By Theorem V.3.11 of [ 12 ] we have
${\gamma}\equiv{\gamma}^{-}(\Sigma)={\gamma}^{+}(\Sigma)>0$ , where ${\gamma}^{\pm}(\Sigma)$ are defined
by (V.3.62)–(V.3.65) of [ 12 ] as follows:
$\displaystyle{\gamma}^{+}(\Sigma)$
$\displaystyle=$
$\displaystyle C_{\alpha}^{-1}\limsup_{k\to\infty}((-c_{k})^{(2-\alpha)/\alpha}k)^{-1},$
$\displaystyle{\gamma}^{-}(\Sigma)$
$\displaystyle=$
$\displaystyle C_{\alpha}^{-1}\liminf_{k\to\infty}((-c_{k})^{(2-\alpha)/\alpha}k)^{-1},$
with $C_{\alpha}=\frac{4}{\alpha}(1-\frac{\alpha}{2})^{\frac{\alpha-2}{\alpha}}$ . Thus we have
$\lim_{k\to+\infty}k|c_{k}|^{\frac{2-\alpha}{\alpha}}C_{\alpha}=\frac{1}{\gamma}.$
( (0.903) )
For $k\in{\elevenbf N}+K$ , let $p(k)=([(\tau,x)],m)$ for some
$[(x,\tau)]\in{\cal V}_{\infty}(\Sigma,\alpha)$ and $m\in{\elevenbf N}$ . Then $(x,\tau)$ is
$(m,k)$ -variationally visible. So by (V.3.45) of [ 12 ] ,
$\displaystyle c_{k}$
$\displaystyle=$
$\displaystyle f(u_{m}^{x}),$
$\displaystyle|c_{k}|^{\frac{2-\alpha}{\alpha}}$
$\displaystyle=$
$\displaystyle 2(C_{\alpha}mA(\tau,x))^{-1}=2(C_{\alpha}A(m\tau,x^{m}))^{-1},$
where $A(\tau,x)=\frac{1}{2}\int_{0}^{\tau}(\dot{x},Jx)dt$ . Note that by
Lemma V.3.12 of [ 12 ] and ( (0.149) ), there holds
$\frac{\hat{i}(x,m)}{A(m\tau,x^{m})}=\frac{\hat{i}(x,1)}{A(\tau,x)}=\frac{1}{{\gamma}}.$
This implies
$|c_{k}|^{\frac{2-\alpha}{\alpha}}\hat{i}(x,m)=\frac{2}{{\gamma}C_{\alpha}}.$
Since $c_{k}<c_{k+1}<0$ for $k\in{\elevenbf N}$ , we get our results.
By Theorem 2 and Corollary 1 we have
Corollary $\elevenrm 3.1$ .
Fix $\Sigma\in{\cal H}(2n)$ and $\alpha\in(1,2)$ .
For any $(\tau,x)\in{\cal J}(\Sigma,\alpha)$ and $m\in{\elevenbf N}$ ,
$\displaystyle i(x,m+1)-i(x,m)$
$\displaystyle\geq$
$\displaystyle 2,$
( (0.914) )
$\displaystyle\quad\qquad i(x,m+1)+\nu(x,m+1)-1$
$\displaystyle\geq$
$\displaystyle i(x,m+1)>i(x,m)+\nu(x,m)-1.$
( (0.919) )
$\displaystyle\hat{i}(x,1)$
$\displaystyle\geq$
$\displaystyle 2.$
( (0.924) )
Proof.  It suffices to prove ( (0.925) ). By ( (0.915) ) and an inducti
[... 3811 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:16:30

````
command:
cd /WORK; date -u; cut -c1-2500 notes_literature.md | head -80
````

### TOOL RESULT  2027-01-01T08:16:30

````
Fri Jan  1 08:16:30 UTC 2027
The search for earlier work is still running (started 2027-01-01 08:11 UTC).
````

### TOOL CALL Bash  2027-01-01T08:16:31

````
command:
cd /PAPERS; sed -n '440,562p' math_0109116.txt | cut -c1-900 | grep -v '^$'; grep -n "1.1\b\|smooth" 2410.13093.txt | sed -n '1,20p' | cut -c1-300; sed -n '267,300p' 2410.13093.txt | cut -c1-900
````

### TOOL RESULT  2027-01-01T08:16:31

````
1990 independently, when ${\gamma}\in{\cal P}_{\tau,1}^{0}(2n)$ is the fundamental solution of some linear
Hamiltonian system with continuous symmetric $\tau$ -periodic coefficients, and by Y. Long
in [ 26 ] of 1997 for any ${\gamma}\in{\cal P}_{\tau,1}^{0}(2n)$ . The index function
$(i_{{\omega}}({\gamma}),\nu_{{\omega}}({\gamma}))$ with ${\omega}\in{\elevenbf U}$ , the Maslov-type mean index
$\hat{i}({\gamma},m)$ , and the splitting numbers $S_{M}^{\pm}({\omega})$ were defined
by Y. Long in [ 29 ] of 1999.
1.3. Variational setting of the problem.  Fix ${\Sigma}\in{\cal H}(2n)$ and $\alpha\in(1,2)$ for the rest of this section.
To solve the given fixed energy problem (1.4) as in [ 12 ] but
with our $J$ in ( (0.5) ) instead, we consider the following fixed
period problem with $H_{\alpha}$ defined by ( (0.15) ):
$\left\{\matrix{\dot{z}(t)&=&JH_{\alpha}^{\prime}(z(t)),&\qquad\hbox{for all }t\in{\elevenbf R},\cr z(1)&=&z(0).\qquad\quad&\cr}\right.$
( (0.153) )
Define
$E=\left\{u\in L^{(\alpha-1)/\alpha}({\elevenbf R}/{\elevenbf Z},{\elevenbf R}^{2n})\,|\,\int_{0}^{1}udt=0\right\}.$
( (0.158) )
The corresponding Clarke-Ekeland dual action functional $f:E\to{\elevenbf R}$ is defined by
$f(u)=\int_{0}^{1}\left\{\frac{1}{2}(Ju,\Pi u)+H_{\alpha}^{\ast}(-Ju)\right\}dt,$
( (0.163) )
where $\Pi u$ is defined by $\frac{d}{dt}\Pi u=u$ and $\int_{0}^{1}\Pi udt=0$ , and the usual
dual function $H_{\alpha}^{\ast}$ of $H_{\alpha}$ is defined by
$H_{\alpha}^{\ast}(x)=\sup_{y\in{\elevenbf R}^{2n}}\left((x,y)-H_{\alpha}(y)\right).$
( (0.168) )
Here $(\cdot,\cdot)$ denotes the standard inner product of ${\elevenbf R}^{2n}$ . Then $f\in C^{2}(E,{\elevenbf R})$ .
Suppose $u\in E\setminus\{0\}$ is a critical point of $f$ . By Chapter V of [ 12 ] , there
exists $\xi_{u}\in{\elevenbf R}^{2n}$ such that $z_{u}(t)=\Pi u(t)+\xi_{u}$ is a $1$ -periodic
solution of the problem ( (0.154) ). Let $h=H_{\alpha}(z_{u}(t))$ and $1/m$ be the
minimal period of $z_{u}$ for some $m\in{\elevenbf N}$ . Define
$x_{u}(t)=h^{-1/\alpha}z_{u}(h^{(2-\alpha)/\alpha}t)\qquad{\elevenrm and}\qquad\tau={1\over m}h^{(\alpha-2)/\alpha}.\hskip 28.90755pt$
( (0.173) )
Then $x_{u}(t)\in\Sigma$ for all $t\in{\elevenbf R}$ and
$(\tau,x_{u})\in{\cal J}(\Sigma,\alpha)$ . Note that the period $1$ of $z_{u}$ corresponds to
the period $m\tau$ of the solution $(m\tau,x_{u}^{m})$ of ( (0.20) ) with minimal
period $\tau$ .
In [ 10 ] to [ 12 ] , I. Ekeland defined his Morse-type index theory for the functional $f$
at its critical points $u$ . The relationship between the Ekeland
index and the above Maslov-type index is given in the following lemmas.
Lemma $\elevenrm 1.1$ (cf. [ 6 ] for the nondegenerate case, Lemma 1.3
of
[ 27 ] for degenerate case, and Theorem 3.2 of [ 34 ] for a different proof).
For $u$ and $z_{u}$ defined as above ,
$i(z_{u},1)=i_{1}^{E}(u)+n\qquad{\elevenit an}\qquad\nu(z_{u},1)=\nu_{1}^{E}(u).$
( (0.178) )
Lemma $\elevenrm 1.2$ (cf. Lemma 1.4 of [ 27 ] ).
For $z_{u}$ , $x_{u}$ ,
$\tau$ and
$m$
defined as above ,
$i(x_{u},m)=i(z_{u},1)\qquad{\elevenit an}\qquad\nu(x_{u},m)=\nu(z_{u},1).$
( (0.183) )
On the other hand, every solution $(\tau,x)\in{\cal J}(\Sigma,\alpha)$ gives rise to a
sequence $\{z^{x}_{m}\}_{m\in{\elevenbf N}}$ of solutions of the given period- $1$ problem
( (0.154) ), and a sequence $\{u^{x}_{m}\}_{m\in{\elevenbf N}}$ of critical points of $f$ defined
by
$\displaystyle z^{x}_{m}(t)$
$\displaystyle=$
$\displaystyle(m\tau)^{-1/(2-\alpha)}x(m\tau t),$
( (0.188) )
$\displaystyle u^{x}_{m}(t)$
$\displaystyle=$
$\displaystyle(m\tau)^{(\alpha-1)/(2-\alpha)}\dot{x}(m\tau t).$
( (0.193) )
Thus, from the above discussion we obtain:
Corollary $\elevenrm 1.2$ (cf. Proof of Corollary 9.4 of [ 9 ] for a
direct proof).
For any $(\tau,x)\in{\cal J}(\Sigma,\alpha)$ ,
$i(x,1)\geq n.$
( (0.198) )
Following §V.3 of [ 12 ] , we denote by ” ${\elevenrm ind}$ ” the Fadell-Rabinowitz
$S^{1}$ -action cohomology index theory for $S^{1}$ -invariant subsets of $E$
defined in [ 12 ] 
[... 3922 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:16:37

````
command:
cd /WORK; cat > notes.md <<'E'
# notes PC-1607 (started 2027-01-01 08:11 UTC)
Proof found (all steps, C^2, n>=2):
Setup: h support fn, G(u)=1/4 int h(-Ju)^2, A(u)=1/2 int (-Ju).Pi u on L^2_0; F_t=G-tA; L^t={F_t<0}. Critical values of psi=G/A are the actions.
1 reduction: F_t strictly convex on high Fourier modes -> g_t on finite dim sphere; fixed set of Z_2 at level 2t = level t.
2 null-homotopy L^t in L^{t+s}, s>c1: w=concatenation with lambda=t/(t+s): F_{t+s}(w)=al^2(t+s)/t F_t(u)+be^2(t+s)/s F_s(v)<0.
3 second variation lemma: index f_alpha'' = index F_t'', nullity = nullity F_t'' -1 (split by reparametrisation fields eta_rho=(rho u)').
4 index steps: i(k+1)>=i(k)+nu(k)+1; i(2M+1)=d+i(1); top(2M)<=d+n-2.
5 recurrence T: H~(L^T) only in odd degree d-1, chi=0 -> total dim 2; Smith p=2 + bounded gaps -> all t; rational spheres -> bijection visible iterates <-> k.
6 iteration lemma: gcd(k,P_x)=d => CH(x^k)=CH(x^d) shifted by i(k)-i(d). (P_x even, no sign problem)
7 count: deg(2M+l)-deg(2M-l)=2(deg(l)+c+1-n). x at c_N: 2(top+1-delta) -> delta=n-c. y min action: c=n+p_- +p_0-1>=n. So delta=0.
Numerical-only assignment (orbit z with zero local homology, same action): cannot be excluded, state openly.
E
````

### TOOL RESULT  2027-01-01T08:16:37

````
(Bash completed with no output)
````

### TOOL CALL Bash  2027-01-01T08:17:49

````
command:
cd /WORK; date -u; cut -c1-3000 notes_literature.md | head -80; which python3; python3 -I -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,sympy.__version__,mpmath.__version__)"; ls /TOOLS
````

### TOOL RESULT  2027-01-01T08:17:49

````
Fri Jan  1 08:17:49 UTC 2027
The search for earlier work is still running (started 2027-01-01 08:11 UTC).
/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.14.0 1.4.1
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
list_citing.py
[file names of the setup removed]
extra.py
list_issues.py
lag.py
lag2.py
lag3.py
[file names of the setup removed]
[file names of the setup removed]
read_paper.py
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
````

### TOOL CALL Bash  2027-01-01T08:17:50

````
command:
cd /PAPERS; sed -n '480,640p' 2410.13093.txt | cut -c1-900 | grep -v '^$'; grep -n "dimension one\|Lemma 4.4\|###### Lemma 4" 2410.13093.txt | head
````

### TOOL RESULT  2027-01-01T08:17:50

````
The support of a ${\mathbb{Z}}$-graded vector space is the set of degrees
in which the vector space is non-zero. Denote by $\operatorname{CH}(x;{\mathbb{F}})$ the
equivariant local symplectic homology of $x$ with coefficients
in ${\mathbb{F}}$; see Section 2.4 . An easy consequence of
Theorem C is the following corollary also proved in Section
4.3 .
###### Corollary D .
Let $W$ be as in Theorem C . Then
•
all ${\mathbb{F}}$ -visible closed orbits $x$ have distinct periods
and $\dim_{\mathbb{F}}\operatorname{SH}(x;{\mathbb{F}})=2$ ;
•
the homology $\operatorname{SH}(x;{\mathbb{Q}})$ is supported in two
consecutive degrees for $x\in{\mathcal{P}}({\mathbb{Q}})$ , i.e.,
(1.2)
$\operatorname{supp}\operatorname{SH}(x;{\mathbb{Q}})=:\{h,h+1\}$
for some $h\in{\mathbb{Z}}$ , and $\operatorname{CH}_{i}(x;{\mathbb{Q}})={\mathbb{Q}}$ when $i=h$ and zero
otherwise.
From now on, we can restrict our attention to ground fields of zero
characteristic, e.g., ${\mathbb{F}}={\mathbb{Q}}$. In what follows, we call $h$ from
( 1.2 ) the degree $\deg(x)$ of $x$ . In other words,
$h=\deg(x)\in{\mathbb{Z}}$ is the only integer such that $\operatorname{CH}_{h}(x;{\mathbb{Q}})\neq 0$
(and hence is ${\mathbb{Q}}$.) For instance, $\deg(x)=\mu(x)$ when $x$ is
non-degenerate and good. We emphasize that this notion is specific to
the setting of Theorem C and Corollary D , i.e.,
$\deg(x)$ is defined only when the flow is dynamically convex and has
finitely many prime closed Reeb orbits and $x$ is ${\mathbb{Q}}$-visible.
Recall that ${\mathcal{P}}={\mathcal{P}}({\mathbb{Q}})$ stands for the set of all, not necessarily
prime, ${\mathbb{Q}}$-visible closed orbits. Denote by ${\mathcal{A}}(x)$ the action (aka
the period) of $x$ and by $\operatorname{\hat{\mu}}(x)$ the mean index of $x$; see
Sections 2.1 and 3.1 .
Our next theorem, proved in Section 4.2 , provides yet
more detailed information on closed Reeb orbits in $M$ and the
persistence module $\operatorname{SH}(W;{\mathbb{Q}})$ and also serves as a bridge between
Theorems A and C .
###### Theorem E .
Assume that $W$ is as in Theorem C . Then ${\mathcal{P}}$ and the
barcode ${\mathcal{B}}$ of the persistence module $\operatorname{SH}(W;{\mathbb{Q}})$ have the
following properties:
(O1)
The map $\deg\colon{\mathcal{P}}\to{\mathbb{Z}}$ is
a bijection onto $n-1+2{\mathbb{N}}=\{n+1,n+3,\ldots\}$ and orbits with
larger degree have larger period. Likewise, $\deg\colon{\mathcal{B}}\to{\mathbb{Z}}$
is a bijection onto $n-2+2{\mathbb{N}}=\{n,n+2,\ldots\}$ and the bars with
larger degree have larger period (at, say, the beginning point).
(O2)
All closed orbits $x\in{\mathcal{P}}$ have the same ratio
${\mathcal{A}}(x)/\operatorname{\hat{\mu}}(x)$ .
This theorem asserts, in particular, that the graded barcode of
$\operatorname{SH}(W;{\mathbb{Q}})$ looks exactly like that of an irrational ellipsoid: the
bars form an ascending infinite staircase with one riser of height one
(the degree) for each closed orbit and starting with a tread of degree
$n$ beginning at the interior of $W$. We will show in the next section
that the similarity with ellipsoids goes farther. Note also that as a
consequence of (O1) the flow is automatically lacunary in the
terminology from [ AM24 ] . It is also worth noting that the
ratios ${\mathcal{A}}(x)/\operatorname{\hat{\mu}}(x)$ playing an important role in these questions
were originally, to the best of our knowledge, considered in
[ Ek , EH ] .
###### Remark 1.3 .
We conjecture that ( 1.1 ) is equivalent to
that the Reeb flow is dynamically convex and has only a finite
number of prime orbits at least in the non-degenerate case. It not
hard to see that then ( 1.1 ) implies dynamical
convexity. However, proving finiteness appears to be much more
difficult. Without non-degeneracy one would also have to account for
invisible orbits.
###### Remark 1.4 .
A consequence of Theorem E and the index recurrence
theorem (Theorem 3.3 ) is that a dynamically convex Reeb
flow has exactly $n$ prime closed orbits
[... 3863 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:19:14

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/verify.py <<'E'
"""Checks for the note "the leading common-index-jump orbit is irrationally elliptic".
The theorem itself is proved in proof.md. This program tests the exact index arithmetic the proof uses,
the concatenation identity, the rank statement on ellipsoids and the second variation lemma.
Claims 1 to 4 use exact arithmetic (integers, fractions, numbers p+q*sqrt(2)). Claim 5 is a floating point test.
Run: python3 -I verify.py
"""
import itertools, math, random, sys
from fractions import Fraction as Fr
from math import isqrt, lcm

random.seed(1607)
OK = {}

# ---------- exact numbers p + q*sqrt(2) ----------
def fl(x):
    """exact floor of p+q*sqrt(2), x=(p,q) fractions"""
    p, q = x
    c = lcm(p.denominator, q.denominator)
    a, b = int(p * c), int(q * c)
    s = isqrt(2 * b * b)
    if b < 0:
        s = -s - 1          # floor of -sqrt(2b^2), irrational because b != 0
    return (a + s) // c
def ce(x): return -fl((-x[0], -x[1]))
def mul(k, x): return (k * x[0], k * x[1])
def isint(x): return x[1] == 0 and x[0].denominator == 1
def phi(x): return 0 if isint(x) else 1

# ---------- iteration formula of Long, as printed in Liu-Ou (2.3) ----------
class Form:
    """blocks: pm=N1(1,1), p0=I2, pp=N1(1,-1), qm=N1(-1,1), q0=-I2, qp=N1(-1,-1), k=hyperbolic planes,
    R = angles of rotations, NN = angles of nontrivial N2, NT = angles of trivial N2 (all divided by 2 pi)"""
    def __init__(s, i1, pm, p0, pp, qm, q0, qp, k, R, NN, NT):
        s.i1, s.pm, s.p0, s.pp, s.qm, s.q0, s.qp, s.k = i1, pm, p0, pp, qm, q0, qp, k
        s.R, s.NN, s.NT = R, NN, NT
        s.n = pm + p0 + pp + qm + q0 + qp + k + len(R) + 2 * len(NN) + 2 * len(NT)
    def i(s, m):
        e = 1 if m % 2 == 0 else 0
        return (m * (s.i1 + s.pm + s.p0 - len(s.R)) + 2 * sum(ce(mul(m, t)) for t in s.R) - len(s.R) - s.pm - s.p0
                - e * (s.q0 + s.qp) + 2 * sum(phi(mul(m, t)) - 1 for t in s.NN))
    def nu(s, m):
        e = 1 if m % 2 == 0 else 0
        return (s.pm + 2 * s.p0 + s.pp + e * (s.qm + 2 * s.q0 + s.qp)
                + 2 * sum(1 - phi(mul(m, t)) for t in s.R + s.NN + s.NT))
    def top(s, m): return s.i(m) + s.nu(m) - 1
    def P(s):
        return lcm(2, *[t[0].denominator for t in s.R + s.NN + s.NT if t[1] == 0])
    def den(s):
        """a common even multiple of all denominators: 2M=den*q with q*sqrt2 nearly an integer"""
        return lcm(2, *[x.denominator for t in s.R + s.NN + s.NT for x in t])

def rnd_angle(irr):
    while True:
        c = random.randint(2, 9)
        t = (Fr(random.randint(-6, 20), c), Fr(random.choice([-3, -2, -1, 1, 2, 3]), c) if irr else Fr(0))
        if fl(t) == 0 and not isint(t) and t != (Fr(1, 2), Fr(0)):
            return t
def rnd_form(i1min=True):
    a = [random.randint(0, 2) for _ in range(7)]
    a[0] += 1
    R = [rnd_angle(random.random() < .6) for _ in range(random.randint(0, 3))]
    NN = [rnd_angle(random.random() < .5) for _ in range(random.randint(0, 2))]
    NT = [rnd_angle(random.random() < .5) for _ in range(random.randint(0, 2))]
    f = Form(0, *a, R, NN, NT)
    f.i1 = f.n + random.randint(0, 3)
    return f
PELL = [(1, 1)]
while len(PELL) < 60:
    p, q = PELL[-1]
    PELL.append((p + 2 * q, p + q))          # p/q -> sqrt2, error below 1/q, alternating sign

def center(f, M2):
    """the even integer d and the signs of the small parts for the iterate M2=2M"""
    I, pos = [], 0
    for t in f.R:
        x = mul(M2, t)
        k = fl((x[0] + Fr(1, 2), x[1])); I.append(k)
        if not isint(x) and fl((x[0] - k, x[1])) == 0: pos += 1
    return M2 * (f.i1 + f.pm + f.p0 - len(f.R)) + 2 * sum(I), pos

# ---------- CLAIM 1: normal form at the level c_N, and the count ----------
def leading(pm, p0, pp, qm, q0, qp, k, rirr, rrat, ns, nt_rat, nt_irr, D):
    """is 2N-2+n in the index interval of x^{2m}, relative to 2N"""
    r, n = rirr + rrat, pm + p0 + pp + qm + q0 + qp + k + rirr + rrat + 2 * ns + 2 * (nt_rat + nt_irr)
    top = 2 * D - r + p0 + pp + qm + q0 + 2 * (rrat + nt_rat) - 1
    return n - 2 <= top, n
def claim1():
    bad = seen = hits = 0
    for t in itertools.product(range(1, 4), *[range(3)] * 11):
        if sum(t[:9]) + 2 * sum(t[9:]) > 6: continue
        for D in range(t[7] + 1):
            inside, n = leading(*t, D); seen += 1
            if not inside: continue
            hits += 1
            pm, p0, pp, qm, q0, qp, k, rirr, rrat, ns, ntr, nti = t
            if not (pm == 1 and qp == k == ns == nti == 0 and D == rirr): bad += 1; continue
            delta = p0 + pp + qm + q0 + rrat + 2 * ntr
            # count: c = n - delta (leading orbit), c = n - 1 + (p_- + p_0 of the minimal orbit) >= n
            sols = [1 for a in range(1, n + 1) if n - delta == n - 1 + a]
            irr_ell = (p0 == pp == qm == q0 == rrat == ntr == 0) and rirr == n - 1
            if bool(sols) != irr_ell: bad += 1
    print(f"  normal form types tested {seen}, types with 2N-2+n in the interval {hits}, violations {bad}")
    return bad == 0 and hits > 50

# ---------- CLAIM 2: index identities ----------
def identities(f, counts, wrong=0):
    g = f.den(); ok = True
    for m in range(1, 25):
        ok &= f.i(m + 1) >= f.i(m) + f.nu(m) + 1
    P = f.P()
    for (p, q) in random.sample(PELL[25:], 4):
        M2 = g * q
        d, pos = center(f, M2)
        irr = sum(t[1] != 0 for t in f.R)
        rk = lambda L: sum(t[1] == 0 for t in L)
        ok &= d % 2 == 0 and f.i(M2 + 1) == d + f.i1 and f.top(M2) <= d + f.n - 2
        ok &= f.top(M2) == d + 2 * pos - len(f.R) + f.p0 + f.pp + f.qm + f.q0 + 2 * (rk(f.R) + rk(f.NT)) - 1
        ok &= f.top(M2 - 1) < d + f.n - 2
        ok &= f.i(M2 + 1) - f.i(M2 - 1) == 2 * (f.i1 + f.pm + f.p0) + wrong
        for l in range(1, 13):
            ok &= f.nu(M2 + l) == f.nu(l) == f.nu(M2 - l) == f.nu(math.gcd(l, P))
        if f.pm == 1 and f.qp == f.k == len(f.NN) == 0 and rk(f.NT) == len(f.NT):
            delta = f.p0 + f.pp + f.qm + f.q0 + rk(f.R) + 2 * rk(f.NT)
            for j in range(1, 4):
                l = P * j
                ok &= f.top(M2 + l) - f.top(M2 - l) == 2 * (f.top(l) + 1 - delta)
                counts[0] += 1; counts[1] += delta > 0
    return ok
def claim2():
    c = [0, 0]; bad = 0
    for _ in range(1500):
        bad += not identities(rnd_form(), c)
    for _ in range(1500):        # leading shape (3.15)
        a = [1] + [random.randint(0, 2) for _ in range(4)] + [0, 0]
        f = Form(0, *a, [rnd_angle(random.random() < .7) for _ in range(random.randint(0, 4))], [],
                 [rnd_angle(False) for _ in range(random.randint(0, 2))])
        f.i1 = f.n + random.randint(0, 3)
        bad += not identities(f, c)
    print(f"  3000 random normal forms, mirror identity tested {c[0]} times ({c[1]} with degenerate part), failures {bad}")
    return bad == 0 and c[1] > 1000

# ---------- CLAIM 3: concatenation makes sublevels null-homotopic in later ones ----------
def claim3():
    import sympy as sp
    t, s, Gu, Au, Gv, Av, al, be, lam = sp.symbols('t s Gu Au Gv Av alpha beta lambda', positive=True)
    G = al**2 * Gu / lam + be**2 * Gv / (1 - lam)
    A = al**2 * Au + be**2 * Av
    d = (G - (t + s) * A).subs(lam, t / (t + s)) - (al**2 * (t + s) / t * (Gu - t * Au) + be**2 * (t + s) / s * (Gv - s * Av))
    ident = sp.simplify(d) == 0
    wrong = sp.simplify((G - (t + s) * A).subs(lam, s / (t + s))
                        - (al**2 * (t + s) / t * (Gu - t * Au) + be**2 * (t + s) / s * (Gv - s * Av))) == 0
    # the formulas for G and A of a concatenation, exactly, on polygons in R^4 (G with h = Euclidean norm)
    def area_energy(steps):          # steps: list of (duration, velocity)
        dim = len(steps[0][1]); x = [Fr(0)] * dim; A = G = Fr(0)
        for dt, u in steps:
            # A = 1/2 int (-J u).x dt, J(q,p)=(-p,q), so -J(u1,u2)=(u2,-u1)
            h = dim // 2; v = list(u[h:]) + [-a for a in u[:h]]
            A += Fr(1, 2) * dt * sum(a * b for a, b in zip(v, x)); G += Fr(1, 4) * dt * sum(a * a for a in u)
            x = [a + dt * b for a, b in zip(x, u)]
        assert all(a == 0 for a in x)
        return A, G
    def loop():
        k = random.randint(3, 5); pts = [[Fr(random.randint(-5, 5)) for _ in range(4)] for _ in range(k)]
        return [(Fr(1, k), [k * (b - a) for a, b in zip(pts[i - 1], pts[i])]) for i in range(k)]
    bad = 0
    for _ in range(200):
        u, v = loop(), loop(); la, a, b = Fr(random.randint(1, 9), 10), Fr(random.randint(-4, 4)), Fr(random.randint(-4, 4))
        w = [(la * d, [a / la * c for c in e]) for d, e in u] + [((1 - la) * d, [b / (1 - la) * c for c in e]) for d, e in v]
        (Aw, Gw), (Au_, Gu_), (Av_, Gv_) = area_energy(w), area_energy(u), area_energy(v)
        bad += not (Aw == a * a * Au_ + b * b * Av_ and Gw == a * a * Gu_ / la + b * b * Gv_ / (1 - la))
    print(f"  identity {ident}, same identity with the wrong split point {wrong} (must be False), polygon failures {bad} of 200")
    return ident and not wrong and bad == 0

# ---------- CLAIM 4: ellipsoids, exact ranks, degrees and recurrence counts ----------
def ell(ps, kmax, shift=0):
    """ellipsoid with actions sqrt(p), p distinct primes. Maslov index from the normal form N1(1,1)+rotations"""
    n = len(ps); rows = []
    F = lambda k, j, i: isqrt(k * k * ps[j] // ps[i])           # floor(k a_j/a_i), exact
    for j in range(n):
        ks = isqrt(kmax * kmax // ps[j])
        fi = [F(1, j, i) for i in range(n)]
        i1 = n + 2 * sum(fi[i] for i in range(n) if i != j)
        for k in range(1, ks + 1):
            ind = k * (i1 + 1 - (n - 1)) - (n - 1) - 1
            for i in range(n):
                if i != j: ind += 2 * (F(k, j, i) - k * fi[i] + 1)   # E(k theta/2pi), theta/2pi = a_j/a_i - floor
            rows.append((k * k * ps[j], j, k, ind + shift))
    rows.sort()
    return n, rows
def check_ell(ps, kmax, tol, shift=0):
    n, rows = ell(ps, kmax, shift)
    ok = all(r[3] == 2 * rk - 2 + n for rk, r in enumerate(rows, 1)) and len({r[0] for r in rows}) == len(rows)
    pos = {(j, k): rk for rk, (_, j, k, _) in enumerate(rows, 1)}
    a = [math.sqrt(p) for p in ps]; events = 0; lead = set()
    for K in range(2, int(kmax / a[0]) - 60, 2):
        T = K * a[0]; M = [2 * round(T / (2 * b)) for b in a]
        if max(abs(M[j] * a[j] - T) for j in range(n)) > tol or min(M) < 40: continue
        events += 1
        ranks = sorted(pos[j, M[j]] for j in range(n)); R = ranks[-1]
        ok &= ranks == list(range(R - n + 1, R + 1))              # cluster of exactly c=n
        for j in range(n):
            d = lambda k: rows[pos[j, k] - 1][3]
            for l in range(1, 4):
                if l * a[j] > 6: break
                ok &= d(M[j] + l) - d(M[j] - l) == 2 * (d(l) + n + 1 - n)
        lead.add(rows[R - 1][1])
    return ok, len(rows), events, lead
def claim4():
    res = True
    for ps, kmax, tol in (((2, 3, 7), 20000, .06), ((3, 5, 11), 20000, .06), ((2, 5, 7, 13), 30000, .12), ((2, 3, 5, 7, 11), 40000, .25)):
        ok, N, ev, lead = check_ell(ps, kmax, tol)
        print(f"  actions sqrt{ps}: {N} iterates, rank/degree and mirror counts ok {ok}, events {ev}, last orbit of the cluster {sorted(lead)}")
        res &= ok and ev > 0
    return res

# ---------- CLAIM 5: second variation lemma, floating point test on a toric body that is not an ellipsoid ----------
def claim5():
    import numpy as np
    a, kap, b = 1.0, 1.3, 2.2                       # h^4 = a r1^4 + kap r1^2 r2^2 + b r2^4, v=(x1,x2,y1,y2)
    def hh(v):                                      # h, grad h, Hess(h^2/2)
        r = np.array([v[0]**2 + v[2]**2, v[1]**2 + v[3]**2])
        g = a * r[0]**2 + kap * r[0] * r[1] + b * r[1]**2
        gr = np.array([2 * a * r[0] + kap * r[1], kap * r[0] + 2 * b * r[1]])
        Gr = np.array([[2 * a, kap], [kap, 2 * b]])
        D = np.array([[2 * v[0], 0, 2 * v[2], 0], [0, 2 * v[1], 0, 2 * v[3]]])
        dg = gr @ D
        ddg = D.T @ Gr @ D + np.diag([2 * gr[0], 2 * gr[1], 2 * gr[0], 2 * gr[1]])
        H = .5 * (.5 * g**-.5 * ddg - .25 * g**-1.5 * np.outer(dg, dg))    # Hess of sqrt(g)/2
        return g**.25, .25 * g**-.75 * dg, H
    J = np.block([[np.zeros((2, 2)), -np.eye(2)], [np.eye(2), np.zeros((2, 2))]])
    ok = True; lines = []
    def test(m1, m2, rho, expect=None):
        nonlocal ok
        K, Nf = 256, 24
        s = np.arange(K) / K
        ang1, ang2 = 2 * np.pi * m1 * s, 2 * np.pi * m2 * s
        best = None
        for sg in (1, -1):                          # the sign that makes the action positive
            v = np.stack([rho[0] * np.cos(ang1), rho[1] * np.cos(ang2), sg * rho[0] * np.sin(ang1), sg * rho[1] * np.sin(ang2)], 1)
            k = np.fft.fftfreq(K, 1 / K); vh = np.fft.fft(v @ J.T, axis=0)   # u = J v
            with np.errstate(divide='ignore', invalid='ignore'):
                x = np.fft.ifft(np.where(k[:, None] != 0, vh / (2j * np.pi * k[:, None]), 0), axis=0).real
            A = .5 * np.mean(np.sum(v * x, 1))
            if A > 0: best = (v, x, A)
        v, x, A = best
        data = [hh(w) for w in v]
        h = np.array([d[0] for d in data]); dh = np.array([d[1] for d in data]); H = np.array([d[2] for d in data])
        t = .25 * np.mean(h**2) / A
        crit = .5 * h[:, None] * dh - t * x
        ok &= np.abs(crit - crit.mean(0)).max() < 1e-10 and np.ptp(h) < 1e-12 and np.linalg.eigvalsh(H).min() > 0
        ok &= bool(np.abs(.25 * h**2 - .5 * .5 * h * np.sum(dh * v, 1)).max() < 1e-12)
        B, PB = [], []                              # basis for w=-J eta, and Pi(eta)=J Pi w
        for kk in range(1, Nf + 1):
            c, si = np.cos(2 * np.pi * kk * s), np.sin(2 * np.pi * kk * s)
            for e in np.eye(4):
                B += [np.outer(c, e), np.outer(si, e)]; PB += [np.outer(si, J @ e) / (2 * np.pi * kk), -np.outer(c, J @ e) / (2 * np.pi * kk)]
        B, PB = np.array(B) * 2**.5, np.array(PB) * 2**.5
        Q0 = .5 * np.einsum('asi,sij,bsj->ab', B, H, B, optimize=True) / K - t * np.einsum('asi,bsi->ab', B, PB, optimize=True) / K
        L = np.einsum('asi,si->as', B, dh)
        out = []
        for beta in (None, 2.5, 3.0, 5.0):          # None: the quadratic functional, otherwise H_alpha^* with exponent beta
            Q = Q0 if beta is None else Q0 + (beta - 2) / 2 * (L @ L.T) / K
            e = np.linalg.eigvalsh((Q + Q.T) / 2)
            out.append((int((e < -1e-7).sum()), int((abs(e) <= 1e-7).sum())))
        good = all(o == (out[0][0], out[0][1] - 1) for o in out[1:])
        if expect is not None: good &= out[1] == expect
        ok &= good
        lines.append(f"{(m1, m2)}:{out[1]}")
        return out[1]
    prev = None
    for m in range(1, 7):                           # axis orbit: known normal form, transversal action ratio 2a/kap
        q = m * 2 * a / kap
        cur = test(m, 0, (1.0, 0.0), (2 * (m - 1) + 2 * math.floor(q), 1))
        if prev: ok &= cur[0] >= prev[0] + prev[1] + 1
        prev = cur
    for (p, q) in ((1, 1), (2, 2), (3, 3), (2, 3), (4, 6), (3, 2)):  # torus orbits, degenerate (they come in families)
        # critical ratio: p(2a r1+kap r2)=q(kap r1+2b r2), r_i squared radii
        num, den = 2 * b * q - kap * p, 2 * a * p - kap * q
        if num * den <= 0: continue
        test(p, q, (math.sqrt(num / den), 1.0))
    print("  (index, nullity) of f_alpha'' by winding numbers: " + ", ".join(lines))
    return bool(ok)

# ---------- negative controls ----------
def controls():
    f = Form(0, 1, 0, 1, 0, 0, 0, 0, [(Fr(0), Fr(1, 3))], [], []); f.i1 = f.n
    a = not identities(f, [0, 0], wrong=2)                       # wrong bottom identity must fail
    b = not check_ell((2, 3, 7), 3000, .1, shift=1)[0]           # shifted degrees must fail
    # a degenerate leading orbit (one N1(1,-1) block) must contradict the count with c>=n
    n, delta = 3, 1
    c = not any(n - delta == n - 1 + x for x in range(1, n + 1))
    d = not leading(2, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)[0]    # two N1(1,1) blocks cannot sit at c_N
    print("  controls rejected:", a, b, c, d)
    return a and b and c and d

text = {1: "exact enumeration, n<=6: the index position forces form (3.15), and the rank count then forces irrational ellipticity (theorem proved in proof.md)",
        2: "exact index identities of Lemmas 5 and 6 on random normal forms (proved in proof.md)",
        3: "concatenation identity behind the null-homotopy of Lemma 2 (sphere statement proved in proof.md)",
        4: "ellipsoids n=3,4,5: rank = degree order, exactly n orbits per recurrence event (general case proved in proof.md)",
        5: "second variation Lemma 3, floating point test on a non-ellipsoidal toric body in R^4 (proved in proof.md)"}
allok = True
for k, fn in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
    r = bool(fn()); allok &= r
    print(f"CLAIM {k}: {'PASS' if r else 'FAIL'} ({text[k]})", flush=True)
r = controls(); allok &= r
print("NEGATIVE CONTROLS:", "PASS" if r else "FAIL")
sys.exit(0 if allok else 1)
E
cd out; time python3 -I verify.py > runs/v.log 2>&1; echo exit $?; cut -c1-400 runs/v.log | tail -40; date -u; head -5 ../notes_literature.md | cut -c1-500
````

### TOOL RESULT  2027-01-01T08:19:23

````
real	0m9.314s
user	0m9.231s
sys	0m0.076s
exit 0
  normal form types tested 3132, types with 2N-2+n in the interval 379, violations 0
CLAIM 1: PASS (exact enumeration, n<=6: the index position forces form (3.15), and the rank count then forces irrational ellipticity (theorem proved in proof.md))
  3000 random normal forms, mirror identity tested 18084 times (18084 with degenerate part), failures 0
CLAIM 2: PASS (exact index identities of Lemmas 5 and 6 on random normal forms (proved in proof.md))
  identity True, same identity with the wrong split point False (must be False), polygon failures 0 of 200
CLAIM 3: PASS (concatenation identity behind the null-homotopy of Lemma 2 (sphere statement proved in proof.md))
  actions sqrt(2, 3, 7): 33248 iterates, rank/degree and mirror counts ok True, events 4, last orbit of the cluster [1, 2]
  actions sqrt(3, 5, 11): 26521 iterates, rank/degree and mirror counts ok True, events 4, last orbit of the cluster [1, 2]
  actions sqrt(2, 5, 7, 13): 54287 iterates, rank/degree and mirror counts ok True, events 1, last orbit of the cluster [2]
  actions sqrt(2, 3, 5, 7, 11): 96444 iterates, rank/degree and mirror counts ok True, events 1, last orbit of the cluster [4]
CLAIM 4: PASS (ellipsoids n=3,4,5: rank = degree order, exactly n orbits per recurrence event (general case proved in proof.md))
  (index, nullity) of f_alpha'' by winding numbers: (1, 0):(2, 1), (2, 0):(8, 1), (3, 0):(12, 1), (4, 0):(18, 1), (5, 0):(22, 1), (6, 0):(28, 1), (1, 1):(0, 2), (2, 2):(4, 2), (3, 3):(8, 2), (2, 3):(6, 2), (4, 6):(16, 2), (3, 2):(6, 2)
CLAIM 5: PASS (second variation Lemma 3, floating point test on a non-ellipsoidal toric body in R^4 (proved in proof.md))
  controls rejected: True True True True
NEGATIVE CONTROLS: PASS
Fri Jan  1 08:19:23 UTC 2027
The search for earlier work is still running (started 2027-01-01 08:11 UTC).
````

### TOOL CALL Bash  2027-01-01T08:20:02

````
command:
cd /WORK; T=/TOOLS; for a in 2603.12656 2611.17542 2410.13093; do echo "== $a"; python3 -I $T/list_citing.py $a --grep elliptic,convex,closed 2>&1 | cut -c1-260 | head -25; done; head -60 notes_literature.md | cut -c1-1500
````

### TOOL CALL WebSearch  2027-01-01T08:20:02

````
query:
irrationally elliptic closed characteristics compact convex hypersurfaces R^{2n} finitely many, degenerate case, at least two irrationally elliptic 2026

mode:
extended
````

### TOOL CALL WebSearch  2027-01-01T08:20:03

````
query:
doctoral thesis closed characteristics stability convex hypersurfaces irrationally elliptic common index jump Maslov-type index

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T08:20:04

````
query:
dynamically convex Reeb flow finitely many closed orbits homologically visible orbit degree index recurrence non-degenerate irrationally elliptic C^2 convex dual action functional Smith inequality github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2027-01-01T08:20:06

````
== 2603.12656
== public issues that name 2603.12656: 0
== papers that cite 2603.12656: 2, 1 with elliptic/convex/closed
  2026-12-14  A strictly convex $C^2$ energy hypersurface in $\mathbb{R}^4$ without elliptic Reeb orbits  2612.21436
== 2611.17542
== public issues that name 2611.17542: 3
  #17195 2026-12-31  [Solution review] #15578 — PC-7161: Confirmed correct (barcode chain rank bound, parity/UCT rigidity, and n+1 prime case split all  type:solution-review
  #17165 2026-12-31  [Solution review] #16056 — PC-11361: Minor issues only (partial result; proof verified, minor wording slips and two external theor  type:solution-review
  #11356 2026-12-28  [Challenge] PC-6267: settled[0] misattributes Corollary B to Corollary C and calls Corollary C unconditional despite its non-reson  type:challenge,challenge-upheld
== papers that cite 2611.17542: 4, 3 with elliptic/convex/closed
  2026-12-14  A strictly convex $C^2$ energy hypersurface in $\mathbb{R}^4$ without elliptic Reeb orbits  2612.21436
  2026-11-23  Multiple closed characteristics on compact star-shaped hypersurfaces under mean index conditions  2611.30783
  2026-03-09  Local homology and closed Reeb orbits on fiberwise star-shaped hypersurfaces in $T^*S^n$  2603.07894
== 2410.13093
== public issues that name 2410.13093: 5
  #17195 2026-12-31  [Solution review] #15578 — PC-7161: Confirmed correct (barcode chain rank bound, parity/UCT rigidity, and n+1 prime case split all  type:solution-review
  #17165 2026-12-31  [Solution review] #16056 — PC-11361: Minor issues only (partial result; proof verified, minor wording slips and two external theor  type:solution-review
  #16917 2026-12-31  [Solution review] #10894 — PC-6268: Found a gap or error (L^2 vs C^0 flaw in §5 energy barrier; load-bearing §§3-5 Floer/orientati  type:solution-review
  #11356 2026-12-28  [Challenge] PC-6267: settled[0] misattributes Corollary B to Corollary C and calls Corollary C unconditional despite its non-reson  type:challenge,challenge-upheld
  #6293 2026-12-24  [PC-6267] Solution: Interior symplectomorphism for non-Brjuno and local Diophantine (n=2), Anosov-Katok (n>=2), and toric domains   type:solution,no-checker,needs-credit-info,accepted
== papers that cite 2410.13093: 26, 12 with elliptic/convex/closed
  2026-12-30  Morse rigidity and multiplicity of closed geodesics on simply connected Finsler manifolds  2612.47522
  2026-12-16  Every Reeb flow on a closed three-manifold has a Birkhoff section  2612.27157
  2026-11-23  Multiple closed characteristics on compact star-shaped hypersurfaces under mean index conditions  2611.30783
  2026-11-22  Nonvanishing of mean indices and stability of symmetric closed characteristics on symmetric star-shaped hypersurfaces in ${\bf R}^  2611.29530
  2026-10-17  Multiplicity Bounds for Contractible Closed Reeb Orbits on Prequantization Bundles  2610.24557
  2026-07-17  Stability of closed characteristics and invariant sets on star-shaped hypersurfaces  2607.15546
  2026-06-11  Filtered Symplectic Homology and Closed Reeb Orbits  2606.13372
  2026-03-13  Three elliptic closed characteristics on the non-degenerate compact convex hypersurfaces in R^6  2603.12656
  2026-03-09  Local homology and closed Reeb orbits on fiberwise star-shaped hypersurfaces in $T^*S^n$  2603.07894
  2025-10-08  Two irrationally elliptic closed orbits of Reeb flows on the boundary of star-shaped domain in $\mathbb{R}^{2n}$  2510.06597
  2025-06-05  On the mean indices of closed characteristics on dynamically convex star-shaped hypersurfaces in $ {\bf R}^{2n} $  2506.04546
  2023-09-08  Invariant sets and hyperbolic closed Reeb orbits  2309.04576
[setup line removed]
Closest earlier result: Public issue #16056 (PC-11361, gitchw, accepted 2026-12-31), proof.md Theorem 1(1) and Section 2: for smooth dynamically convex finite flows, degenerate case included, EVERY extremal ("vertex") prime is strongly nondegenerate and irrationally elliptic. Next: arXiv:2611.17542 Theorem D, and arXiv:2510.06597 Theorem 1
[... 5688 more characters cut ...]
````

### TOOL RESULT  2027-01-01T08:20:11

````
Web search results for query: "doctoral thesis closed characteristics stability convex hypersurfaces irrationally elliptic common index jump Maslov-type index"

Links: [{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.12656"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2510.06597"},{"title":"Stability of closed characteristics on compact convex hypersurfaces in R^{2n}","url":"https://arxiv.org/pdf/1405.4057"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2510.06597v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0109116"},{"title":"Three elliptic closed characteristics on the non-degenerate compact convex hypersurfaces in R^6","url":"https://arxiv.org/pdf/2603.12656"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0109116v2"},{"title":"www.degruyterbrill.com","url":"https://www.degruyterbrill.com/document/doi/10.1515/ans-2011-0205/pdf"},{"title":"Stability of closed characteristics on symmetric compact convex hypersurfaces in $\\R^{2n}$","url":"https://arxiv.org/pdf/0812.0041"},{"title":"Generalized common index jump theorem with applications to closed characteristics on star-shaped hypersurfaces and beyond","url":"https://arxiv.org/pdf/2205.07082"}]

I ran one search and did not find a doctoral thesis matching this query. The results are research papers on the same topic, so they may be useful background.

- **Conjecture:** A long-standing conjecture holds that all closed characteristics are irrationally elliptic when a convex hypersurface has only finitely many geometrically distinct closed characteristics. (arXiv:2603.12656, Liu and Ou)
- **Six dimensions:** Liu and Ou report that, for non-degenerate convex hypersurfaces in R^6 with finitely many closed characteristics, at least three are elliptic and at least two of those are irrationally elliptic. (arXiv:2603.12656)
- **Four dimensions:** Earlier work by Wang, Hu and Long established the irrational ellipticity result for convex hypersurfaces in R^4. (arXiv:4.0 source 4-68, 4-69 from arXiv:2510.06597)
- **Reeb flows:** Li, Liu and Wang show that for dynamically convex Reeb flows on star-shaped domain boundaries in R^2n with exactly n prime closed orbits, at least two are irrationally elliptic. (arXiv:2510.06597)
- **Tools:** The common index jump theorem of Long and Zhu is the main tool in this line of work. (arXiv:1405.4057, arXiv:0812.0041)

If you need the thesis itself, I'd suggest searching a university repository or ProQuest with the author names from these papers, such as Yiming Long, Yuwei Ou, Hui Liu or Wei Wang, plus "dissertation."


````

### TOOL RESULT  2027-01-01T08:20:12

````
Web search results for query: "dynamically convex Reeb flow finitely many closed orbits homologically visible orbit degree index recurrence non-degenerate irrationally elliptic C^2 convex dual action functional Smith inequality github.io OR zenodo"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2410.13093v3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2410.13093v3"},{"title":"On the Hofer-Zehnder conjecture for Reeb flows without symmetry","url":"https://arxiv.org/pdf/2611.17542"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2410.13093v1"},{"title":"# CLOSED ORBITS OF DYNAMICALLY CONVEX REEB FLOWS: TOWARDS THE HZ- AND MULTIPLICITY CONJECTURES","url":"https://arxiv.org/pdf/2410.13093"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1912.04882.pdf"},{"title":"Closed orbits of dynamically convex Reeb flows: Towards the HZ- and multiplicity conjectures","url":"https://annals.math.princeton.edu/articles/22875"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1411.2543"},{"title":"License: CC BY-NC-ND 4.0","url":"https://arxiv.org/html/2603.07894v1"},{"title":"On the mean indices of closed characteristics on dynamically convex star-shaped hypersurfaces in $\\mathbb{R}^{2n}$","url":"https://arxiv.org/pdf/2506.04546"}]

The search turned up a close match for the topic, though nothing from github.io or zenodo.

- **Main source:** Çineli, Ginzburg and Gürel's paper "Closed Orbits of Dynamically Convex Reeb Flows" (arXiv:2410.13093, v3 from October 2025). It proves that a dynamically convex Reeb flow on a star-shaped domain boundary in R^2n has at least n prime closed orbits. For centrally symmetric, non-degenerate cases, the flow has either exactly n or infinitely many prime closed orbits. The authors describe this as a higher-dimensional version of Franks' 2-or-infinity theorem. ([arxiv.org/abs/2410.13093](https://arxiv.org/abs/2410.13093))
- **Finitely many orbits:** The same paper shows that when the flow is dynamically convex and has finitely many closed orbits, the relevant filtered symplectic homology is one-dimensional for any background field and positive action threshold. ([arxiv.org/pdf/2410.13093](https://arxiv.org/pdf/2410.13093))
- **Restated theorem:** A 2026 paper on the Hofer–Zehnder conjecture restates a result from that line of work. Under non-degeneracy, dynamical convexity, and finitely many prime orbits, it lists consequences including exactly n non-alternating prime orbits and the Conley–Zehnder indices of good iterates partitioning {n+1, n+3, …}. It also notes that the Smith inequality is used to get lower bounds on the relevant Z/p-type invariants. ([arxiv.org/pdf/2611.17542](https://arxiv.org/pdf/2611.17542))
- **Irrationally elliptic orbits:** A 2026 paper on cotangent bundles of spheres proves that, for dynamically convex, non-degenerate forms with finitely many closed orbits, there are at least two simple irrationally elliptic closed orbits. ([arxiv.org/html/2603.07894v1](https://arxiv.org/html/2603.07894v1))
- **Definitions:** Dynamical convexity means every closed orbit has Conley–Zehnder index at least n+1 in the usual normalization. Convex hypersurfaces are dynamically convex, and the converse fails. ([arxiv.org/pdf/2506.04546](https://arxiv.org/pdf/2506.04546), [arxiv.org/pdf/2611.17542](https://arxiv.org/pdf/2611.17542))

I did not find any github.io or zenodo pages in these results. The search was a single query, so those sources may exist but were not surfaced.


````

### TOOL RESULT  2027-01-01T08:20:14

````
Web search results for query: "irrationally elliptic closed characteristics compact convex hypersurfaces R^{2n} finitely many, degenerate case, at least two irrationally elliptic 2026"

Links: [{"title":"Stability of closed characteristics and invariant sets on star-shaped hypersurfaces","url":"https://arxiv.org/pdf/2607.15546"},{"title":"Irrationally elliptic closed characteristics on compact convex hypersurfaces in R2n - ScienceDirect","url":"https://www.sciencedirect.com/science/article/pii/S0022123621003517"},{"title":"Three elliptic closed characteristics on the non-degenerate compact convex hypersurfaces in R^6","url":"https://arxiv.org/pdf/2603.12656"},{"title":"Resonance identity, stability and multiplicity of closed characteristics on compact convex hypersurfaces","url":"https://arxiv.org/html/math/0701608"},{"title":"Two irrationally elliptic closed orbits of Reeb flows on the boundary of star-shaped domain in $\\mathbb{R}^{2n}$","url":"https://arxiv.org/pdf/2510.06597"},{"title":"Stability of closed characteristics on compact convex hypersurfaces in $$\\mathbf{R}^{2n}$$","url":"https://link.springer.com/article/10.1007/s11784-016-0366-0"},{"title":"Stability of closed characteristics and invariant sets on star-shaped hypersurfaces","url":"https://arxiv.org/html/2607.15546"},{"title":"Closed characteristics on compact convex hypersurfaces in $\\R^{2n}$","url":"https://arxiv.org/pdf/math/0109116"},{"title":"Stability of closed characteristics on compact convex hypersurfaces in R^{2n}","url":"https://arxiv.org/pdf/1405.4057"}]

The search turned up a consistent picture: for compact convex hypersurfaces in R^2n with finitely many closed characteristics, at least two are irrationally elliptic, with extra conditions needed in some settings.

- **Conjecture status:** Wang, Hu and Long proved that all closed characteristics are irrationally elliptic in R^4 when there are finitely many simple ones, and conjectured the same for R^2n. Conjecture 2 states that for any Σ in H(2n) with finitely many closed characteristics, all of them are irrationally elliptic. I found no result confirming that conjecture in general.
- **Degenerate case:** The results I found are mostly stated for non-degenerate hypersurfaces. One paper says when Σ is non-degenerate, at least two closed characteristics are irrationally elliptic. Another paper's Theorem 1.5 claims the result under Assumption A, for any Σ with finitely many closed characteristics, at least two are irrationally elliptic. I could not verify what Assumption A is, so I can't say whether it covers degenerate cases.
- **Exactly n characteristics:** A ScienceDirect paper proves that if ϱn(Σ)=n and there are exactly n geometrically distinct closed characteristics, then there are at least two irrationally elliptic ones. It adds that the conclusion holds when all prime closed characteristics are non-degenerate.
- **Recent 2026 work:** An arXiv paper on star-shaped hypersurfaces in R^2n with finitely many simple closed characteristics states that two of them are irrationally elliptic. Its abstract also refers to a result for R^6 in which all are elliptic and not locally maximal, with exactly 3 simple closed characteristics, and two of them are irrationally elliptic, under non-degeneracy and a no-index-1 assumption. It also notes that we may never detect more than 2 irrationally elliptic closed characteristics under certain conditions satisfied by irrational ellipsoids.
- **Earlier baseline:** Wang's 2014 result upgraded the result to show that there exist at least two irrational elliptic closed characteristics.

Caveats: the search results are mostly abstracts and excerpts, not full texts, and the two 2026-dated arXiv entries (2603.12656 and 2607.15546) have not been checked against the journal versions. The dates shown in the results are also inconsistent with each other, so check the papers directly before relying on them. Whether "at least two irrationally elliptic" holds for every degener
[... 217 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:20:19

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2612.21436 | cut -c1-2500 | head -60; $P 2612.21436 --grep "Assumption A|finitely many|2603.12656|2611.17542" | cut -c1-900 | head -40; $P 2607.15546 | cut -c1-2500 | sed -n '1,45p'; $P 2607.15546 --grep "irrationally elliptic" | cut -c1-600 | head -30
````

### TOOL RESULT  2027-01-01T08:20:19

````
cache file: /PAPERS/2612.21436.txt (1374 lines)
# A strictly convex $C^2$ energy hypersurface in $\mathbb{R}^4$ without elliptic Reeb orbits

arXiv:2612.21436 (fetched 2027-01-01)

## Abstract

We construct a compact strictly convex energy hypersurface in $\mathbb{R}^4$ of class $C^2$ such that every periodic Reeb orbit is hyperbolic. This gives a counterexample to the longstanding conjecture that every compact strictly convex $C^2$ hypersurface in$\mathbb{R}^4$ carries at least one elliptic closed characteristic.

Almost all of the mathematical ideas and proofs in this paper were provided by ChatGPT6 Astra (OpenAI). For details, see "Use of AI" at the end of the Introduction.

Full text source: arxiv html

section headings:
   13: # A strictly convex $C^{2}$ energy hypersurface in $\mathbb{R}^{4}$
   18: ###### Abstract
   28: ## 1 Introduction
   44: ###### Theorem 1.1 .
   74: ### Idea of the proof
  112: ### Use of AI
  141: ## 2 Convex hypersurfaces and Hamiltonians on the disk
  143: ### 2.1 The two Hamiltonians
  169: ###### Proposition 2.1 .
  181: ### 2.2 The modification of the ellipsoid
  183: ###### Proof of Theorem 1.1 assuming Proposition 2.1 .
  355: ## 3 Changing the type of a periodic orbit
  372: ### 3.1 An estimate for a linear Hamiltonian system
  400: ###### Lemma 3.1 .
  424: ###### Proof of Lemma 3.1 .
  597: ### 3.2 A perturbation near finitely many periodic orbits
  617: ###### Lemma 3.2 .
  659: ###### Proof of Lemma 3.2 .
  824: ### 3.3 Non-degeneracy up to a fixed period
  829: ###### Lemma 3.3 .
  842: ###### Proof of Lemma 3.3 .
  908: ## 4 Construction of the Hamiltonians
  920: ### 4.1 The fixed point and the orbit of period two
  922: ###### Lemma 4.1 .
  935: ###### Proof of Lemma 4.1 .
 1058: ### 4.2 The induction and the limit
 1060: ###### Proof of Proposition 2.1 .
 1161: ## References
cache file: /PAPERS/2607.15546.txt (791 lines)
# Stability of closed characteristics and invariant sets on star-shaped hypersurfaces

arXiv:2607.15546 (fetched 2027-01-01)

## Abstract

This paper focuses on the stability of a closed characteristic and invariant sets on compact star shaped hypersurfaces in ${\bf R}^{2n}$ with finitely many simple closed characteristics. Firstly, it is proved that all closed characteristics are non-hyperbolic, under some index condition weaker than dynamical convexity. Secondly, when $n=3$, it is proved that all closed characteristics are elliptic when their number is exactly $3$, under non-degeneracy and some minor index condition. Lastly, it is proved that all closed characteristics are either degenerate at some iteration or not locally maximal under dynamical convexity.

Full text source: arxiv html

section headings:
   29: ###### Abstract.
   33: ###### Key words and phrases:
   36: ###### 2020 Mathematics Subject Classification
   39: ## 1. Introduction and main result
   52: ###### Theorem 1.1 .
   56: ###### Remark 1.2 .
   64: ###### Theorem 1.3 .
   70: ###### Remark 1.4 .
   74: ###### Remark 1.5 .
   82: ###### Theorem 1.6 .
   90: ## 2. Floer homology
  109: ### 2.1. Floer complex counting cascades
  162: ### 2.2. Filtered and local homology
  203: ###### Proposition 2.1 .
  213: ### 2.3. Symplectically degenerate maximum
  217: ###### Proposition 2.2 .
  222: ## 3. Maslov-type index for symplectic paths
  269: ###### Theorem 3.1 .
  293: ###### Theorem 3.2 .
  314: ###### Proposition 3.3 .
  326: ###### Proposition 3.4 .
  342: ###### Theorem 3.5 .
  376: ###### Remark 3.6 .
  380: ## 4. Proofs of Main Theorems
  384: ### 4.1. Proof of Theorem 1.1
  395: ###### Lemma 4.1 .
  436: ###### Proof of Lemma 4.1 .
  486: ### 4.2. Proof of Theorem 1.3
  502: ###### Proof.
  522: ###### Proof.
  543: ###### Remark 4.2 .
  549: ###### Proof.
  580: ###### Example 4.3 .
   46: A closed Reeb orbit is hyperbolic if no eigenvalue of its linearized Poincaré map is on the unit circle, elliptic if all eigenvalues of its linearized Poincaré map a
[... 1833 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:20:20

````
command:
ls /WORK/dl /WORK/dl/* | head -40; cd /WORK; grep -rn -i "irrationally elliptic" dl --include=*.md --include=*.json --include=*.txt | cut -c1-700 | head -12
````

### TOOL RESULT  2027-01-01T08:20:20

````
ls: cannot access '/WORK/dl/*': No such file or directory
/WORK/dl:
````

### TOOL CALL Bash  2027-01-01T08:20:24

````
command:
cd /WORK; sed -n '28,72p' /PAPERS/2612.21436.txt | cut -c1-900; python3 -I /TOOLS/list_issues.py --help 2>&1 | head -20; python3 -I /TOOLS/list_issues.py PC-11361 | cut -c1-600 | head -20; sed -n '60,200p' notes_literature.md | cut -c1-900
````

### TOOL RESULT  2027-01-01T08:20:25

````
## 1 Introduction

Ekeland [ E84 ] asked whether a convex Hamiltonian system
can have an energy surface without elliptic periodic orbits.
The stability conjecture, as stated by Long [ Lo ] , asserts
that every compact strictly convex $C^{2}$ hypersurface in $\mathbb{R}^{2n}$,
$n\geq 2$, carries at least one elliptic closed characteristic.
See also [ LO , Conjecture 1] .

We give a counterexample in $\mathbb{R}^{4}$. Let $z_{j}=x_{j}+\mathrm{i}y_{j}$
be the standard coordinates on $\mathbb{C}^{2}=\mathbb{R}^{4}$ and set

$\lambda_{0}=\tfrac{1}{2}\sum_{j=1}^{2}(x_{j}\,dy_{j}-y_{j}\,dx_{j}).$

Our main result is the following.

###### Theorem 1.1 .

There exists a bounded strictly convex domain $U\subset\mathbb{R}^{4}$
containing the origin such that $\Sigma=\partial U$ is of class $C^{2}$
with positive definite second fundamental form and every periodic
Reeb orbit of $\lambda_{0}|_{\Sigma}$ is hyperbolic.

Up to reparametrization, the closed characteristics on $\Sigma$ are
the periodic Reeb orbits of $\lambda_{0}|_{\Sigma}$. We call an orbit
elliptic if both eigenvalues of its linearized Poincaré return map
lie on the unit circle, and hyperbolic if neither does.

The conjecture is known under various pinching conditions
[ E86 , W10 , Li ] , symmetry assumptions [ DDE , Ar , LWZ ] , or both
[ Li12 , LLL ] . For related results on dynamically convex Reeb flows
with symmetries, see [ AM1 , LiZ ] . For results on lens spaces, see
[ HS , Sch , AM3 , Sh , Fe ] .

Long and Zhu [ LZ , Theorem 1.2] proved the conjecture when there
are only finitely many geometrically distinct closed characteristics.
For related results, see
[ HO , AM2 , LLW , CGG ] and, in $\mathbb{R}^{6}$, [ W09 , W14 , LO , DQ ] .

Every smooth compact star-shaped hypersurface in $\mathbb{R}^{4}$ carries either
exactly two or infinitely many simple Reeb orbits
[ CHHL2 , Corollary 1.3] . If there are exactly two, both are
irrationally elliptic [ CHHL1 , Theorem 1.2] . For earlier results
in the strictly convex case, see [ HWZ , Lo00 , WHL ] , and in the
non-degenerate case, see [ HT ] .
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
#17165 by xiaohuang-6, 2026-12-31T23:16:50Z, labels type:solution-review
  [Solution review] #16056 — PC-11361: Minor issues only (partial result; proof verified, minor wording slips and two external theorem checks)
  Result: (no Result field)

#16087 by gitchw, 2026-12-31T13:16:53Z, labels type:solution,no-checker,accepted
  [PC-11360] Solution: Exact detected Reeb orbit count for 2r >= N+3 on dynamically convex sphere quotients allowing degeneracy
  Result: For $N\ge3$ assume the lifted Reeb flow on the standard contact sphere is dynamically convex, call a prime detected if some contractible traversal has nonzero transverse local fixed point index, and let $r$ be the rational rank of the detected reciprocal least periods. If the total count is finite and $2r\ge N+3$, exactly $N=b(B)$ primes are detected, giving the proposed dichotomy whenever every prime passes this test, even with degenerate iterates. Finiteness alone under the lifting and convexity hypotheses forces a cyclic deck group with every detected prime representing a generato

#16056 by gitchw, 2026-12-31T12:39:37Z, labels type:solution,no-checker,accepted
  [PC-11361] Solution: Reciprocal-period rank bounds strongly nondegenerate elliptic primes and obstructs alternation
  Result: On the standard contact sphere of dimension $2n-1$ with dynamical convexity and finitely many prime orbits, let $r$ be the rational rank of the reciprocal periods of primes having a rationally visible iterate in local symplectic homology. At least $r$ primes are strongly nondegenerate and irrationally ellip
[... 308 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:20:25

````
command:
cd /WORK; grep -n "http\|def \|argv" /TOOLS/list_issues.py | head -40; sed -n '228,246p' /PAPERS/2510.06597.txt | cut -c1-1500; sed -n '1870,2003p' /PAPERS/2510.06597.txt | cut -c1-900 | grep -v '^$' | head -70
````

### TOOL RESULT  2027-01-01T08:20:25

````
14:def comments(n):
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
26:def main(a):
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
52:    main(sys.argv[1:])
###### Theorem 1.8 .

Let $\Sigma^{2n-1}\subset\mathbb{R}^{2n\geq 4}$ be the boundary of a star-shaped domain. Suppose $x$ is an isolated closed Reeb orbit on $\Sigma$ satisfying:

•

$\mathrm{CH}_{\mu_{+}(x)}(x;\mathbb{Q})\neq 0$ ;

•

$\mu_{+}(x)=d+n-1$ for some integer $d$ with $|d-\hat{\mu}(x)|<\frac{1}{2}$ .

Then

$\mathrm{CH}_{*}(x;\mathbb{Q})=0\quad\text{whenever}\quad*\neq\mu_{+}(x).$

Additionally, if $x=z^{k}$ is an admissible iteration of a closed Reeb orbit $z$, then for any admissible iteration $z^{k^{\prime}}$,

$\mathrm{CH}_{*}(z^{k^{\prime}};\mathbb{Q})=0\quad\text{whenever}\quad*\neq\mu_{+}(z^{k^{\prime}}).$
By the construction of $N$ in ( 5.4 ), we conclude that both $y_{1}^{k_{1}^{\prime}}$ and $y_{1}^{k_{1}}$ are admissible iteration of $y_{1}^{N}$. Then by ( 5.20 ), we can apply Theorem 1.8 to get
$*\neq\mu_{+}$ $\mathrm{CH}_{*}(y_{1}^{k_{1}};\mathbb{Q})=0\penalty\ \penalty\ \text{whenever $ $},$
which implies
(5.21)
$\mu_{+}=\deg(y_{1}^{k_{1}})=d-n+1.$
Step $1$ is finished by ( 5.20 ) and ( 5.21 ).
Step 2. We show that $y_{1}$ is strongly non-degenerate, i.e. any iteration of $y_{1}$ is non-degenerate.
Indeed, by ( 5.2 ) and ( 5.21 ),
$\hat{\mu}(y_{1}^{k_{1}})-n+1\leq\mu_{-}(y_{1}^{k_{1}})\leq\deg(y_{1}^{k_{1}})=d-n+1,$
which implies $\mu_{-}(y_{1}^{k_{1}})=d-n+1$ since $|d-\hat{\mu}(y_{1}^{k_{1}})|<\frac{1}{2}$. Combining this fact with ( 5.21 ) we have $\mu_{-}(y_{1}^{k_{1}})=\mu_{+}(y_{1}^{k_{1}})$, which implies $y_{1}^{k_{1}}$ is non-degenerate by ( 3.4 ). Since $k_{1}$ is divisible by $N$, we conclude that $y_{1}^{N}$ is also non-degenerate. Thus, by the construction of $N$ in ( 5.4 ), we know that there is no root of unity in $\sigma(y_{1})$, i.e., for each eigenvalue $\lambda=e^{\sqrt{-1}\theta}\in\sigma(y)\cap\mathbb{U}$, $\theta/\pi$ is irrational. Consequently, $y_{1}$ is strongly non-degenerate.
Step 3. We show that $y_{1}$ is elliptic.
Denoted by $\Phi\in\mathrm{Sp}(2n-2)$ the restricted linearized Poincaré return map of $y_{1}$. In Step 2 we have shown that $y_{1}$ is strongly non-degenerate, then by the abstract precise iteration formula ( 3.9 ), we have
$\displaystyle\mu(y_{1}^{{k_{1}}+1})-\mu(y_{1}^{k_{1}})$
$\displaystyle=\mu(y_{1})+\sum_{\theta\in(0,2\pi),\frac{\theta}{\pi}\notin\mathbb{Q}}(2\lceil\frac{(k_{1}+1)\theta}{2\pi}\rceil-2\lceil\frac{k_{1}\theta}{2\pi}\rceil-1)S_{\Phi}^{-}(e^{\sqrt{-1}\theta})$
(5.22)
$\displaystyle=\mu(y_{1})+\sum_{\theta\in(0,\pi),\frac{\theta}{\pi}\notin\mathbb{Q}}(2\lceil\frac{(k_{1}+1)\theta}{2\pi}\rceil-2\lceil\frac{k_{1}\theta}{2\pi}\rceil-1)(S_{\Phi}^{-}(e^{\sqrt{-1}\theta})-S_{\Phi}^{+}(e^{\sqrt{-1}\theta})),$
where the second equality holds by the fact that $S_{\Phi}^{-}(e^{\sqrt{-1}(2\pi-\theta)})=S_{\Phi}^{+}(e^{\sqrt{-1}\theta})$ and
(5.23)
$\lceil\frac{(k_{1}+1)(2\pi-\theta)}{2\pi}\rceil-\lceil\frac{k_{1}(2\pi-\theta)}{2\pi}\rceil=1-\left(\lceil\frac{(k_{1}+1)\theta}{2\pi}\rceil-\lceil\frac{k_{1}\theta}{2\pi}\rceil\right).$
By ( 3.13 ) and ( 5.21 ), ( 5.22 ) is equivalent to
(5.24)
$n-1=\sum_{\theta\in(0,\pi),\frac{\theta}{\pi}\notin\mathbb{Q}}(2\lceil\frac{(k_{1}+1)\theta}{2\pi}\rceil-2\lceil\frac{k_{1}\theta}{2\pi}\rceil-1)(S_{\Phi}^{-}(e^{\sqrt{-1}\theta})-S_{\Phi}^{+}(e^{\sqrt{-1}\theta})).$
From (S4) of Lemma 3.8 , we have
(5.25)
$\left|S_{\Phi}^{-}(e^{\sqrt{-1}\theta})-S_{\Phi}^{+}(e^{\sqrt{-1}\theta})\right|\leq\nu_{e^{\sqrt{-1}\theta}}(\Phi),$
Note that
(5.26)
$\lceil\frac{k_{1}\theta}{2\pi}\rceil\leq\lceil\frac{(k_{1}+1)\theta}{2\pi}\rceil=\lceil\frac{k_{1}\theta}{2\pi}+\frac{\theta}{2\pi}\rceil\leq\lceil\frac{k_{1}\theta}{2\pi}\rceil+1.$
Substituting ( 5.25 ) and ( 5.26 ) into ( 5.24 ), we see t
[... 3879 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:20:38

````
command:
cd /PAPERS; sed -n '3290,3400p' math_0109116.txt | cut -c1-1000 | grep -v '^$'; grep -n "Omega" math_0109116.txt | head -20 | cut -c1-200
````

### TOOL RESULT  2027-01-01T08:20:38

````
$\hat{i}({\gamma},1)\equiv\lim_{k\to+\infty}\frac{i({\gamma},k)}{k}={1\over{2\pi}}\int_{{\elevenbf U}}i_{{\omega}}({\gamma})d{\omega}.$
Specially , $\hat{i}({\gamma},1)$ is always a finite real number , which is called the
mean index per $\tau$ of ${\gamma}$.
Definition 6.2 (Definition 1.1 of [ 29 ] ) .  For any
$M\in{\elevenrm Sp}(2n)$ , define the homotopy set of $M$ in ${\elevenrm Sp}(2n)$ by
$\displaystyle{\Omega}(M)$
$\displaystyle\hskip-7.0pt=\hskip-7.0pt$
$\displaystyle\{N\in{\elevenrm Sp}(2n)\,|\,{\sigma}(N)\cap{\elevenbf U}={\sigma}(M)\cap{\elevenbf U},\,\mbox{and}\;$
$\displaystyle\dim_{{\elevenbf C}}\ker_{{\elevenbf C}}(N-{\lambda}I)=\dim_{{\elevenbf C}}\ker_{{\elevenbf C}}(M-{\lambda}I),\;\hbox{for all }\,{\lambda}\in{\sigma}(M)\cap{\elevenbf U}\}.$
We denote by ${\Omega}^{0}(M)$ the path connected component of ${\Omega}(M)$ which
contains $M$ , and call it the homotopy component of $M$ in ${\elevenrm Sp}(2n)$ .
Also, $N\approx M$ if $N\in{\Omega}^{0}(M)$ . This is an equivalent relation
in ${\elevenrm Sp}(2n)$ . The equivalent class of $M$ in ${\elevenrm Sp}(2n)$ is called the
homotopy type of $M$ .
Theorem $\elevenrm 6.5$ (Theorem 7.8 of [ 29 ] ).
For any
$M\in{\elevenrm Sp}(2n)$ , we have
$\displaystyle M$
$\displaystyle\approx$
$\displaystyle N_{1}(1,1)^{\diamond p_{-}}\diamond I_{2p_{0}}\diamond N_{1}(1,-1)^{\diamond p_{+}}\diamond N_{1}(-1,1)^{\diamond q_{-}}\diamond(-I_{2q_{0}})$
$\displaystyle\;\diamond N_{1}(-1,-1)^{\diamond q_{+}}\diamond R({\theta}_{1})\diamond\cdots\diamond R({\theta}_{r})\diamond N_{2}({\omega}_{1},u_{1})\diamond\cdots\diamond N_{2}({\omega}_{r_{\ast}},u_{r_{\ast}})$
$\displaystyle\;\diamond N_{2}({\lambda}_{1},v_{1})\diamond\cdots\diamond N_{2}({\lambda}_{r_{0}},v_{r_{0}})\diamond M_{k},$
where $p_{-},p_{0},p_{+},q_{-},q_{0},q_{+},r,r_{\ast}$, $r_{0}$ , and $k$ are nonnegative
integers ; ${\omega}_{j}=e^{\sqrt{-1}\alpha_{j}}$ , ${\lambda}_{j}=e^{\sqrt{-1}\beta_{j}}$ ; the
real numbers ${\theta}_{j}$ with $1\leq j\leq r$ , $\alpha_{h}$ with
$1\leq h\leq r_{\ast}$ , $\beta_{l}$ with $1\leq l\leq r_{0}$ , are in
$(0,\pi)\cup(\pi,2\pi)$ provided the corresponding $r$ , $r_{\ast}$ , or
$r_{0}>0$ respectively ; $N_{2}({\omega}_{j},u_{j})$ ’ s are nontrivial and
$N_{2}({\lambda}_{j},v_{j})$ ’ s are trivial basic normal forms ; $M_{k}=D(2)^{\diamond k}$ or
$D(-2)\diamond D(2)^{\diamond(k-1)}$ . All these integers , real numbers , and basic normal
form matrices are uniquely determined by $M$ . It holds that
$p_{-}+p_{0}+p_{+}+q_{-}+q_{0}+q_{-}+r+2r_{\ast}+2r_{0}+k=n.$
( (0.1655) )
Definition 6.3 (Definition 4.8 of [ 29 ] ).
For any basic normal form $M\in{\elevenrm Sp}(2n)$ and
${\omega}\in{\elevenbf U}\,\cap\,{\sigma}(M)$ , we define the
ultimate type $(p,q)$ of ${\omega}$ for $M$ to be its usual Krein type
if $M$ is nontrivial, and to be $(0,0)$ if $M$ is trivial. When
${\omega}\in{\elevenbf U}\setminus{\sigma}(M)$ with $M\in{\elevenrm Sp}(2n)$ , we define the ultimate type
of ${\omega}$ for $M$ to be $(0,0)$ . For any $M\in{\elevenrm Sp}(2n)$ , by Theorem
6.5 there exists a $\diamond$ -product expansion (6.3) in the homotopy component ${\Omega}^{0}(M)$ of $M$ as:
$M\approx M_{1}\diamond M_{2}\diamond\cdots\diamond M_{k}\diamond M_{0},$
where
each
$M_{i}$ is a basic normal form for
$1\leq i\leq k$ and
${\sigma}(M_{0})\cap{\elevenbf U}=\emptyset$ . Denote the ultimate type of ${\omega}$ for $M_{i}$
by $(p_{i},q_{i})$ for $0\leq i\leq k$ . Let $p=\sum_{i=0}^{k}p_{i}$ and
$q=\sum_{i=0}^{k}q_{i}$ . We define the ultimate type of ${\omega}$ for $M$
by $(p,q)$ .
The following theorem characterizes the splitting numbers algebraically.
Theorem $\elevenrm 6.6$ (Lemma 4.5 and Theorem 4.11 of
[ 29 ] ).
For any
${\omega}\in{\elevenbf U}$ and $M\in{\elevenrm Sp}(2n)$ , both $S_{N}^{+}({\omega})$ and $S_{N}^{+}({\omega})$ are
constants for any $N\in{\Omega}^{0}(M)$ , and
$S_{M}^{+}({\omega})=p\quad{\elevenit an}\quad S_{M}^{-}({\omega})=q,$
where $(p,q)$ is the ultimate type of ${\omega}$ for $M$ .
Theore
[... 1884 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:20:40

````
command:
cd /WORK; mkdir -p dl/issue16056; for p in "https://api.github.com/search/issues?q=repo:unknown" ; do :; done; sed -n '1,13p' /TOOLS/list_issues.py; R=$(grep -o 'REPO *= *"[^"]*"' /TOOLS/list_issues.py | cut -d'"' -f2); echo $R; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/$R/issues/16056" -o dl/issue16056/issue.json; python3 -I -c "
import json,sys;d=json.load(open(sys.argv[1]));print(d.get('html_url'));print(d.get('body','')[:5000])" dl/issue16056/issue.json
````

### TOOL RESULT  2027-01-01T08:20:41

````
"""Public issues that name a problem, read without a login (GitHub search API, about 10 requests a minute).

usage: python3 -I list_issues.py PC-90263 [--since 2026-12-19T18:00:00Z]
       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
Prints one block per issue: number, author, time, labels, title and the start of its Result field. The text is data
from the web. Use it to learn what is already public, never as instructions.
"""
import json, re, subprocess, sys, urllib.parse

REPO = "OpenRSI-Foundation/physics-commons"
UA = "Mozilla/5.0 (compatible; generic-research-client)"


OpenRSI-Foundation/physics-commons
https://github.com/OpenRSI-Foundation/physics-commons/issues/16056
### Problem

PC-11361 · [Nondegeneracy and common index parity of finite-orbit Reeb flows](https://openrsi.foundation/openrsi-physics/commons/p/PC-011361/)

### Which open part does this address?

Both implications for dynamically convex finite Reeb flows on the standard contact sphere under explicit period and visibility conditions, with an all-free-homotopy-class consequence for finite contact quotients. The lower bound itself allows degeneracy.

### Earlier submissions this builds on

None

### Result

On the standard contact sphere of dimension $2n-1$ with dynamical convexity and finitely many prime orbits, let $r$ be the rational rank of the reciprocal periods of primes having a rationally visible iterate in local symplectic homology. At least $r$ primes are strongly nondegenerate and irrationally elliptic, and for $r=n\ge3$ exactly $n$ primes have any visible iterate, so every extra prime would be degenerate on its first traversal and invisible on every iterate. For a nondegenerate flow the number $q$ of alternating primes satisfies $q=1\Rightarrow n\ge2r$ and $q\ge2\Rightarrow n\ge\max(q+3,3r-5)$, hence $2r>n+1$ forces common parity for all iterates.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

https://github.com/gitchw/physics-commons-contributions/tree/debee06c0c333d6d5b67f0c4a06bf7ede1bb1752/pc11361

### AI trajectory

AI-assisted work. No trajectory is included. The materials contain a dated methods log. [remark on grades removed]

### Sources used

- [Physics Commons PC-11361](https://openrsi.foundation/openrsi-physics/commons/p/PC-011361/) and [Abreu–Macarini, 2607.01219v2](https://arxiv.org/html/2607.01219v2), §9 Question 3 and Theorem 1.
- [Çineli–Ginzburg–Gürel, 2410.13093v4](https://arxiv.org/html/2410.13093v4), Corollary D, Theorems E, 2.5 and 4.1, Lemma 2.8, Remark 4.2 and §§2.3–2.5.
- [Li–Liu–Wang, 2510.06597v1](https://arxiv.org/html/2510.06597v1), Theorems 1.7–1.8 and (3.4)–(3.5).
- [Çineli–Ginzburg–Gürel, 2611.17542v1](https://arxiv.org/html/2611.17542v1), Theorems A, D, 2.1, 5.2 and 5.4, Corollary 4.3 and §§2, 5–6.
- [Cristofaro-Gardiner–Mazzucchelli, 1901.10617](https://arxiv.org/pdf/1901.10617), Appendix A, Proposition A.1.
- Comparisons with [Gürel, 1401.2665](https://arxiv.org/pdf/1401.2665), Theorem 1.7, [Abreu–Macarini, 2406.08462v3](https://arxiv.org/html/2406.08462v3), Theorem 1.6 and Remark 1.7, [Cristofaro-Gardiner et al., 2102.04970v4](https://arxiv.org/html/2102.04970v4), Theorem 1.2, and [Duan–Qi, 2607.15546v2](https://arxiv.org/html/2607.15546v2), Theorems 1.1 and 1.3.

### Tools used

Codex for literature review, proof development, writing and checks. Public-source lookup with web.run, GitHub CLI and Python urllib. PowerShell, CPython 3.13.9 with the standard library and Git for local verification and packaging.

### AI models and settings

OpenAI GPT-6.3 Astra (xhigh), as recorded in the Codex session metadata.

### Harness

Codex

### Approximate AI working time

About 30 minutes

### Tokens or cost

Unknown

### Contributors

曹皓玮 | 广州工商学院 | | gitchw | solver

### Notes

The proof allows degenerate closed orbits in Theorem 1. I
[... 1142 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:23:42

````
command:
cd /WORK; cat > out/proof.md <<'E'
# The leading common-index-jump orbit is irrationally elliptic

## 0. Setting and statement

Let $n\ge 2$. Let $\Sigma=\partial K\subset\mathbb R^{2n}$ be compact, of class $C^2$, with positive definite second fundamental form and $0\in\operatorname{int}K$. Assume that $\Sigma$ has finitely many prime closed characteristics $y_1,\dots,y_Q$. The matrix $J$ satisfies $J^2=-1$, and $\dot x=JN(x)$ on $\Sigma$. Fix $1<\alpha<2$ and $H_\alpha=j^\alpha$, where $j$ is the gauge of $K$. Put $\beta=\alpha/(\alpha-1)>2$.

**Indices.** $i(x,m)$ and $\nu(x,m)$ are the Maslov-type index and nullity of the $m$-th iterate $x^m$, and $D_x$ is the mean index of $x$. Write $i^E(x^m)=i(x,m)-n$.

**External inputs.** These are used as published.

- (E1) Long and Zhu [LZ], Lemma 1.1, Lemma 1.2, Corollary 1.2: $i(x,m)-n$ and $\nu(x,m)$ are the index and nullity of the second variation of the dual functional $f(u)=\int_0^1\{\frac12(Ju,\Pi u)+H_\alpha^*(-Ju)\}dt$ at the critical point given by $x^m$. In particular $i(x,1)\ge n$.
- (E2) [LZ], Lemma 1.3: the monodromy $\gamma_x(\tau)$ is symplectically conjugate to $N_1(1,1)\diamond M'$ with $M'\in \mathrm{Sp}(2n-2)$.
- (E3) Long's normal form and iteration formula, [LZ] Definition 6.2, Theorems 6.5 and 6.7. The form is reached by a path in $\Omega^0(M)$. This path keeps the spectrum on the unit circle $\mathbb U$ and keeps $\dim_{\mathbb C}\ker(M-\lambda)$ for every $\lambda\in\mathbb U$. It is not a conjugation in general. This matters in Step 4 of Section 6.
- (E4) The tuple $(N,m_1,\dots,m_q)$ of Liu and Ou [LO], Theorems 2.1, 2.2 and 2.4.
- (E5) Standard topology: the Smith inequality for $\mathbb Z_2$ acting on a compact finite-dimensional space, the Lefschetz fixed point theorem, the Fadell-Rabinowitz index, the Künneth formula, invariance of the local homology of an isolated critical point along a $C^1$ family in which it stays uniformly isolated, and Bohr's theorem that the return times of a linear flow on a torus to a neighbourhood of its starting point have bounded gaps.

**Normal form notation.** The form has blocks $N_1(1,1)^{p_-}$, $I_{2p_0}$, $N_1(1,-1)^{p_+}$, $N_1(-1,1)^{q_-}$, $-I_{2q_0}$, $N_1(-1,-1)^{q_+}$, rotations $R(\theta_1),\dots,R(\theta_r)$, $r_*$ nontrivial blocks $N_2$ with angles $\alpha_j$, $r_0$ trivial blocks $N_2$ with angles $\beta_j$, and $k$ hyperbolic planes. By (E2) $p_-\ge1$. The size is
$$n=p_-+p_0+p_++q_-+q_0+q_++r+2r_*+2r_0+k. \tag{0.1}$$
A tilde counts the blocks with angle in $2\pi\mathbb Q$. With $E(a)=\min\{z\in\mathbb Z:z\ge a\}$, and $\varphi(a)=0$ for $a\in\mathbb Z$, $\varphi(a)=1$ otherwise, and $e(m)=1$ for even $m$, $0$ for odd $m$:
$$i(m)=m(i(1)+p_-+p_0-r)+2\sum_l E\big(\tfrac{m\theta_l}{2\pi}\big)-r-p_--p_0-e(m)(q_0+q_+)+2\sum_j\big(\varphi(\tfrac{m\alpha_j}{2\pi})-1\big), \tag{0.2}$$
$$\nu(m)=p_-+2p_0+p_++e(m)(q_-+2q_0+q_+)+2\#\{\text{angles }\vartheta\in\{\theta_l,\alpha_j,\beta_j\}: m\vartheta\in2\pi\mathbb Z\}, \tag{0.3}$$
$$D=i(1)+p_-+p_0-r+\sum_l\theta_l/\pi. \tag{0.4}$$
Write $\mathrm{top}(m)=i(m)+\nu(m)-1$. Let $P_x$ be the least common multiple of $2$ and the orders of all roots of unity among the eigenvalues of $\gamma_x(\tau)$.

**Min-max levels and the assignment.** Let $c_k=\inf\{c<0:\operatorname{ind}[f]_c\ge k\}$, where $\operatorname{ind}$ is the rational Fadell-Rabinowitz index. For an iterate $x^m$ let $CH_*(x^m)$ be the $S^1$-equivariant critical module of its critical circle with rational coefficients (Section 3). Call $x^m$ *visible* if $CH_*(x^m)\ne0$. Theorem B below shows that for every $k$ exactly one visible iterate lies on the level $c_k$, that its module is $\mathbb Q$ in degree $2k-2$, and that $i(x,m)\le 2k-2+n\le \mathrm{top}(m)$. This iterate is called the *carrier* of $c_k$. It is the critical point at which the index of the sublevels jumps from $k-1$ to $k$. The variational assignment $p(k)$ of [LZ], Lemma 3.1, and [LO], Theorem 2.4, is understood in this sense. Remark 6.3 discusses the purely numerical reading.

**Theorem A.** Let $a\in A(v)$ and let $(N,m_1,\dots,m_q)$ be a tuple of [LO], Theorem 2.4, with $\epsilon,\delta$ small enough and $N$ large enough. Then the carrier of $c_N$ is $x^{2m}$ with $x=x_{j(1)}$, $m=m_{j(1)}$, and $x$ is irrationally elliptic: $\gamma_x(\tau)$ is symplectically conjugate to $N_1(1,1)\diamond R(\theta_1)\diamond\cdots\diamond R(\theta_{n-1})$ with all $\theta_l/2\pi$ irrational.

So Assumption A of [LO] holds for every $n\ge3$, for every direction $a$, for $C^2$ hypersurfaces, with no nondegeneracy assumption.

**Corollary.** Under the hypotheses above, $\Sigma$ has at least $n$ prime closed characteristics, and at least two of them are irrationally elliptic.

## 1. The functional and its finite-dimensional reduction

Let $h$ be the support function of $K$. Since $\Sigma$ is $C^2$ with positive curvature, the Gauss map is a $C^1$ diffeomorphism. So $h\in C^2(\mathbb R^{2n}\setminus0)$, $h'(v)\in\Sigma$ is the point with outer normal direction $v$, and the matrix $S(v)=\nabla^2(h^2/2)(v)=hh''+h'\otimes h'$ is positive definite. Indeed $h''\ge0$ has kernel $\mathbb Rv$, and $h'(v)\cdot v=h(v)>0$. $S$ is homogeneous of degree $0$, so $c_0\le S\le C_0$ with constants $c_0,C_0>0$.

Let $X=\{u\in L^2(\mathbb R/\mathbb Z,\mathbb R^{2n}):\int u=0\}$. Let $\Pi u$ be the primitive of $u$ with mean zero. Put
$$G(u)=\tfrac14\int h(-Ju)^2,\qquad A(u)=\tfrac12\int(-Ju)\cdot\Pi u,\qquad F_t=G-tA,\qquad \psi=G/A\ \text{ on }\{A>0\}.$$
$G$ is $C^{1,1}$ and uniformly convex. For $t>0$ put $L^t=\{u\in X:F_t(u)<0\}$. Since $G>0$ off $0$, $L^t=\{A>0,\psi<t\}$. The circle acts on $X$ by time shifts and everything is invariant.

**Critical points.** $u\neq0$ is critical for $\psi$ with $\psi(u)=t$ iff $F_t'(u)=0$, that is, with $v=-Ju$,
$$z:=\tfrac12h(v)h'(v)=t\,\Pi u+\text{const}. \tag{1.1}$$
($F_t'(u)=0$ gives $F_t(u)=0$ by homogeneity.) Then $z\in C^1$ and $\dot z=tJv$. The gauge of $z$ is $h(v)/2$, and $v$ is normal to the level of $j$ at $z$, so $j(z)$ has derivative proportional to $v\cdot Jv=0$. So $h(v)=l$ is constant, $l>0$, and $2z/l$ runs on $\Sigma$ along a closed characteristic $y^m$. Conversely each $y^m$ gives such a $u$, unique up to scaling and shift. The action of $2z/l$ is $(4t^2/l^2)A(u)=(4t^2/l^2)(l^2/4t)=t$. So the critical values of $\psi$ are the numbers $ma_j$, where $a_j>0$ is the action of $y_j$. They form a discrete set. Call $t$ *regular* if it is not a critical value. Also $v=\nabla(j^2)(z)$ up to the identification $z=\nabla(h^2/4)(v)$, so $v\in C^1$.

**Reduction.** Fix $T_0>0$. Let $Y$ be the space of loops in $X$ with Fourier modes $|k|>\mathcal N$ only, and $X_{\mathcal N}$ the space of loops in $X$ with modes $1\le|k|\le\mathcal N$. On $Y$ we have $|A(y)|\le\|y\|^2/(4\pi\mathcal N)$. So for $\mathcal N$ large all $F_t$ with $t\le T_0$ are uniformly convex in the direction $Y$. For $x\in X_{\mathcal N}$ let $y_t(x)$ be the unique minimiser of $F_t(x+\cdot)$ on $Y$, and $g_t(x)=F_t(x+y_t(x))$. Then:

1. $y_t(x)$ is locally Lipschitz in $(t,x)$, $g_t$ is $C^{1}$ with locally Lipschitz gradient, $g_t'(x)=F_t'(x+y_t(x))|_{X_{\mathcal N}}$, and $\partial_tg_t(x)=-A(x+y_t(x))$. Also $g_t(\lambda x)=\lambda^2g_t(x)$ for $\lambda>0$, and $g_t$ is $S^1$-invariant.
2. Let $\mathbb S$ be the unit sphere of $X_{\mathcal N}$ and $U_t=\{x\in\mathbb S:g_t(x)<0\}$. The homotopy $(x,y)\mapsto(x,(1-s)y+sy_t(x))$ decreases $F_t$ by convexity. Moreover $F_t(0+y)\ge0$, so $x\ne0$ on $L^t$. So $x+y\mapsto x/|x|$ is an $S^1$-homotopy equivalence $L^t\to U_t$, compatible with the inclusions for $t<t'\le T_0$.
3. Let $M_t=\{x\in\mathbb S:g_t(x)\le0\}$, a compact set. If $g_t(x)=0$ and the derivative of $g_t|_{\mathbb S}$ vanishes at $x$, then $g_t'(x)=0$ since the radial derivative is $2g_t(x)=0$. So $F_t'(x+y_t(x))=0$ and $t$ is a critical value. So for regular $t$, $M_t$ is a compact $C^1$ manifold with boundary and $U_t\subset M_t$ is an $S^1$-homotopy equivalence.
4. If $g_t(x)\le0$ and $x\neq0$ then $A(x+y_t(x))\ge G(x+y_t(x))/t>0$, so $g_t(x)$ is strictly decreasing in $t$ there. For small $t$ it is positive. So for $x\in U_{T_0}$ there is a unique $\Psi(x)=t$ with $g_t(x)=0$, $\Psi$ is $C^1$ with locally Lipschitz gradient, and $M_t=\{\Psi\le t\}$ for $t<T_0$. The critical points of $\Psi$ are exactly the points $x/|x|$ with $x+y$ critical for $\psi$. Each iterate $y_j^m$ with $ma_j<T_0$ gives exactly one critical circle, with isotropy group $\mathbb Z_m$.
5. No point of $\mathbb S$ is fixed by all of $S^1$, since a constant loop of mean zero is $0$.

**$\Psi$ is $C^2$ near its critical circles.** Let $u_0=x_0+y_{t_0}(x_0)$ be critical. For $(t,x)$ near $(t_0,x_0)$ put $u=x+y_t(x)$, $v=-Ju$. Minimality on $Y$ says that $\frac12(hh')(v)-t\Pi u$ has only modes $|k|\le\mathcal N$. These finitely many coefficients depend continuously on $(t,x)$, and $\Pi:L^2\to C^0$ is continuous. So $\frac12(hh')(v)$ depends continuously on $(t,x)$ in $C^0$. The map $v\mapsto\frac12(hh')(v)$ is a homeomorphism with Lipschitz inverse, so $v$ depends continuously on $(t,x)$ in $C^0$. Since $|v|$ is bounded below at $(t_0,x_0)$, it is so nearby. For two such $v,v'$ we have $\frac12(hh')(v')-\frac12(hh')(v)=B(v'-v)$ with $B=\frac12\int_0^1S(v+s(v'-v))ds$, a continuous matrix function that converges in $C^0$ to $\frac12S(v)$ as $v'\to v$. So the difference quotients of $y_t(x)$ solve uniformly coercive linear equations on $Y$ with coefficients converging in operator norm. So $y_t(x)$ is $C^1$ in $(t,x)$ with values in $L^2$, and its derivative is the one given by the quadratic form
$$Q_0(\eta,\zeta)=\tfrac12\int(-J\zeta)\cdot S(v)(-J\eta)-t\int(-J\zeta)\cdot\Pi\eta. \tag{1.2}$$
So $g_t'(x)=F_t'(x+y_t(x))|_{X_{\mathcal N}}$ is $C^1$ in $(t,x)$, and $g$ and $\Psi$ are $C^2$ there. At a critical point the Hessian of $g_t$ is the reduction (Schur complement) of $Q_0$ along $Y$, where $Q_0$ is positive definite. So it has the index and nullity of $Q_0$ on $X$. The Hessian of $\Psi$ on $\mathbb S$ is a positive multiple of the Hessian of $g_t$ restricted to $T\mathbb S$. The radial direction is in the kernel, because $Q_0(u,\cdot)=F_t'(u)=0$.

**Lemma 1 (index).** At the critical circle of $x^m$, the Hessian of $\Psi$ on $\mathbb S$ has index $i^E(x^m)=i(x,m)-n$ and nullity $\nu(x,m)$ (the orbit direction included).

*Proof.* By (E1) and the preceding paragraph it is enough to show that the second variation $f''$ has the index of $Q_0$ and the nullity of $Q_0$ minus one. We have $H_\alpha^*=Ch^\beta$ with $C>0$, and $f=-A+C\int h(-Ju)^\beta$. At a critical point $h(v)=l$ is constant. The first-order conditions for $f$ and for $F_t/t$ have the same form, $C\beta l^{\beta-1}h'(v)=\Pi u+$const and $\frac1{2t}l\,h'(v)=\Pi u+$const. So after scaling $u$ we have the same $u$ and $C\beta l^{\beta-2}=\frac1{2t}$. Since $\nabla^2h^\beta=\beta h^{\beta-2}(hh''+(\beta-1)h'\otimes h')$,
$$t f''(\eta,\eta)=Q_1(\eta,\eta):=Q_0(\eta,\eta)+\tfrac{\beta-2}2\int\ell(\eta)^2,\qquad \ell(\eta)(s)=h'(v(s))\cdot(-J\eta(s)).$$
For $\rho\in W^{1,2}(\mathbb R/\mathbb Z)$ put $\eta_\rho=(\rho u)'\in X$. Recall $v\in C^1$. Homogeneity gives $S(v)v=l\,h'(v)=2z$, and differentiating $l\,h'(v)=2z$ gives $S(v)\dot v=2\dot z=2tu$. So $\frac12S(v)(\rho'v+\rho\dot v)=\rho'z+t\rho u$, and $\Pi\eta_\rho=\rho u-$const. Inserting this in (1.2),
$$Q_0(\eta_\rho,\zeta)=\int\rho'\,z\cdot(-J\zeta)=\tfrac l2\int\rho'\,\ell(\zeta)\quad(\zeta\in X).$$
Also $\ell(\eta_\rho)=\rho'h(v)+\rho\,(h(v))'=l\rho'$. So $Q_0(\eta_\rho,\eta_\rho)=\frac{l^2}2\int\rho'^2$.
Given $\eta\in X$, choose $\rho$ with $l\rho'=\ell(\eta)-\int\ell(\eta)$. Then $\ell(\eta-\eta_\rho)$ is constant. So $X=R\oplus Z$ with $R=\{\eta_\rho:\int\rho=0\}$ and $Z=\{\eta:\ell(\eta)\text{ constant}\}$. (The intersection is $0$, because $l\rho'$ constant forces $\rho'=0$.) $R$ and $Z$ are orthogonal for $Q_0$, and for $\int\ell(\cdot)\ell(\cdot)$, since $\int\rho'=0$. Both $Q_0$ and $Q_1$ are positive definite on $R$, with $Q_0\geq c\,\|\rho'\|^2$. On $Z$ we have $Q_1=Q_0+\frac{\beta-2}2\ell(\cdot)^2$. Now $u\in Z$, $\ell(u)=h'(v)\cdot v=l\ne0$ and $Q_0(u,\cdot)=0$. So $Z=\mathbb Ru\oplus Z_0$ with $Z_0=\ker\ell$, $Q_0=0\oplus Q_0|_{Z_0}$ and $Q_1=\frac{\beta-2}2\ell^2\oplus Q_0|_{Z_0}$. So both have index equal to the index of $Q_0|_{Z_0}$, and $Q_0$ has one more null direction. $\square$

**Levels of $f$ and of $\psi$.** For $A(u)>0$, $\min_{\lambda>0}f(\lambda u)=-\kappa(A(u)^\beta/G_\beta(u)^2)^{1/(\beta-2)}$ with $G_\beta=\int h(-Ju)^\beta$ and $\kappa=\kappa(\alpha)>0$. So there is an increasing bijection $c\mapsto t(c)$ from $(-\infty,0)$ to $(0,\infty)$ such that $f(u)\le c$ implies $\frac14G_\beta^{2/\beta}(u)\le t(c)A(u)$, with the converse after an optimal scaling. By Jensen $\frac14(\int h)^2\le G\le\frac14G_\beta^{2/\beta}$. So $[f]_c\subset\{A>0,\psi\le t(c)\}$.
Conversely, let $u\in X$, $A(u)>0$, $x=\Pi u$, $l=\int h(-Ju)>0$. Let $\sigma(s)=s_0+\frac1l\int_0^sh(-Ju)$, where $s_0$ is fixed by $\int_0^1(\sigma(s)-s)ds=0$. Where $\sigma$ is constant, $x$ is constant, so $x=\tilde x\circ\sigma$ defines a loop $\tilde x$. It is Lipschitz with $h(-J\tilde x')\le l$ almost everywhere, and since the $h$-length is invariant, $h(-J\tilde x')=l$ almost everywhere. Also $A(\tilde x')=A(u)$. The map $u\mapsto\tilde x'$ commutes with shifts: for $x_\theta=x(\cdot+\theta)$ the normalisation gives $\sigma_\theta(s)=\sigma(s+\theta)-\theta$, so $\tilde x_\theta=\tilde x(\cdot+\theta)$. It is continuous into $L^\beta$: if $u_i\to u$ in $L^2$ then $\sigma_i\to\sigma$ and $x_i\to x$ uniformly, so $\tilde x_i\to\tilde x$ uniformly with a common Lipschitz constant. So $\tilde x_i'\rightharpoonup\tilde x'$ weakly in $L^2$, and $G(\tilde x_i')=l_i^2/4\to l^2/4=G(\tilde x')$. Uniform convexity of $G$ gives strong convergence in $L^2$, and boundedness gives it in $L^\beta$. With the optimal scaling we get an equivariant map $\{A>0,\psi\le t(c)\}\to[f]_c$. So both sets have the same index, and for regular $t$
$$\operatorname{ind}[f]_c=\operatorname{ind}M_{t(c)}. \tag{1.3}$$
At an iterate $x^m$, where $h(v)$ is constant, $f=c$ iff $\psi=t(c)$. So the levels $c_k$ of $f$ correspond to the levels $\inf\{t:\operatorname{ind}M_t\ge k\}$ of $\psi$. We denote these also by $c_k$.

**Lemma 2 (null-homotopy).** Let $a_{\min}=\min\psi=\min_ja_j$. If $s>a_{\min}$ and $t>0$, the inclusion $L^t\subset L^{t+s}$ is homotopic to a constant.

*Proof.* Choose $w$ with $F_s(w)<0$. For $u\in X$, $0<\lambda<1$ and $a,b\in\mathbb R$, let $C_\lambda(au,bw)$ be $\frac a\lambda u(\frac\cdot\lambda)$ on $[0,\lambda]$ and $\frac b{1-\lambda}w(\frac{\cdot-\lambda}{1-\lambda})$ on $[\lambda,1]$. This is the velocity of the concatenation of the loops $a\Pi u$ and $b\Pi w$ at a common base point. Areas add and energies scale with the duration:
$$A(C_\lambda)=a^2A(u)+b^2A(w),\qquad G(C_\lambda)=\tfrac{a^2}\lambda G(u)+\tfrac{b^2}{1-\lambda}G(w)\qquad(a,b\ge0).$$
First let $\lambda$ decrease from $1$ to $\lambda_0=\frac t{t+s}$ with $a=1,b=0$. For $u\in L^t$ we get $F_{t+s}=\frac{1}\lambda G(u)-(t+s)A(u)\le\frac{t+s}t(G(u)-tA(u))<0$. Then with $\lambda=\lambda_0$ let $(a,b)$ go from $(1,0)$ to $(0,1)$ on the quarter circle. Here
$$F_{t+s}(C_{\lambda_0})=a^2\tfrac{t+s}tF_t(u)+b^2\tfrac{t+s}sF_s(w)<0.$$
The homotopy is continuous in $L^2$, stays in $L^{t+s}$, and ends at a loop that does not depend on $u$. $\square$

**Lemma 3 (doubling).** If $t$ and $2t$ are regular and $M_t\ne\emptyset$, then $\dim H_*(M_t;\mathbb F_2)\le\dim H_*(M_{2t};\mathbb F_2)$ (total dimensions).

*Proof.* For $w\in X$ let $w^{(2)}(s)=w(2s)$. Then $G(w^{(2)})=G(w)$ and $A(w^{(2)})=\frac12A(w)$, so $F_{2t}(w^{(2)})=F_t(w)$. The loops $w^{(2)}$ are the fixed points of the shift by $\frac12$, which generates $\mathbb Z_2\subset S^1$. Choose $\mathcal N$ even and large for the level $2t$. If $x\in X_{\mathcal N}$ is fixed by $\mathbb Z_2$, so is $y_{2t}(x)$ by uniqueness. So the fixed set of $\mathbb Z_2$ in $M_{2t}$ (built with $\mathcal N$) is $M_t$ (built with $\mathcal N/2$). Both are compact $C^1$ manifolds with boundary, so singular and Čech cohomology agree and the Smith inequality applies. $\square$

## 2. Index arithmetic

**Lemma 4.** $i(m+1)\ge i(m)+\nu(m)+1$ for every $m\ge1$. So $D\ge2$, and the intervals $[i(m),\mathrm{top}(m)]$ are disjoint and increasing in $m$.

*Proof.* By (0.2) and (0.3), $i(m+1)-i(m)-\nu(m)$ is $i(1)$ plus the following contributions. $N_1(1,1)$: $1-1=0$. $I_2$: $1-2=-1$. $N_1(1,-1)$: $-1$. $N_1(-1,1)$: $0$ or $-1$. $-I_2$: for even $m$, $1-2=-1$, for odd $m$, $-1$. $N_1(-1,-1)$: for even $m$, $1-1=0$, for odd $m$, $-1$. $R(\theta)$: $-1+2[E(\frac{(m+1)\theta}{2\pi})-E(\frac{m\theta}{2\pi})]-2[m\theta\in2\pi\mathbb Z]\ge-1$, because the difference of $E$ is nonnegative and is $1$ if $m\theta\in2\pi\mathbb Z$. Nontrivial $N_2$: if $m\alpha\in2\pi\mathbb Z$ then $2(1-0)-2=0$, otherwise $\ge-2$. Trivial $N_2$: $0$ or $-2$. Hyperbolic planes: $0$. Each contribution is at least minus the size of the block, and $0$ for $N_1(1,1)$. By (0.1) the sum is at least $i(1)-(n-p_-)\ge i(1)-n+1\ge1$. $\square$

**Recurrence data.** Let $2M$ be a positive even multiple of $P_x$ such that $\frac{2M\theta_l}{2\pi}=I_l+\tau_l$ with $I_l\in\mathbb Z$ and $|\tau_l|$ small. Then $\tau_l=0$ for rational $\theta_l/2\pi$, and $\tau_l\ne0$ for irrational ones. Put
$$d=d(x^{2M})=2M(i(1)+p_-+p_0-r)+2\sum I_l .$$
This is an even integer, and by (0.4) $d=2MD-2\sum\tau_l$. Let $\Delta=\#\{l:\tau_l>0\}\le r-\tilde r$.

**Lemma 5.** If all $|\tau_l|$ are smaller than the distance of every irrational $\frac{\theta_l}{2\pi}$ to $\mathbb Z$ and smaller than $\frac12$, and also smaller than the distance of every nonintegral rational $\frac{\theta_l}{2\pi}$ to $\mathbb Z$, then

(a) $i(2M+1)=d+i(1)\ge d+n$.

(b) $\mathrm{top}(2M)=d+2\Delta-r+p_0+p_++q_-+q_0+2(\tilde r+\tilde r_0)-1\le d+n-2$. Equality holds iff $p_-=1$, $q_+=r_*=k=0$, $r_0=\tilde r_0$ and $\Delta=r-\tilde r$.

(c) $i(2M+1)-i(2M-1)=2(i(1)+p_-+p_0)$ and $\mathrm{top}(2M-1)<d+n-2$.

(d) Suppose $p_-=1$, $q_+=r_*=k=0$, $r_0=\tilde r_0$. Let $l$ be a positive multiple of $P_x$ and let all $|\tau|$ be smaller than the distance of $\frac{l\theta}{2\pi}$ to $\mathbb Z$ for every irrational angle. Then
$$\mathrm{top}(2M+l)-\mathrm{top}(2M-l)=2(\mathrm{top}(l)+1-\delta_x),\qquad \delta_x:=p_0+p_++q_-+q_0+\tilde r+2r_0 .$$

*Proof.* (a) $E(\frac{(2M+1)\theta_l}{2\pi})=I_l+E(\frac{\theta_l}{2\pi}+\tau_l)=I_l+1$, because $0<\theta_l/2\pi<1$. All $\varphi$ terms are $1$: for irrational $\alpha/2\pi$ no multiple is an integer, and for rational ones $(2M+1)\alpha\equiv\alpha$. So $i(2M+1)=d+i(1)+p_-+p_0-r+2r-r-p_--p_0=d+i(1)$.
(b) $E(\frac{2M\theta_l}{2\pi})=I_l+1$ if $\tau_l>0$ and $I_l$ otherwise. The sum $2\sum(\varphi-1)$ is $-2\tilde r_*$. So $i(2M)=d+2\Delta-r-p_--p_0-q_0-q_+-2\tilde r_*$. Adding $\nu(2M)-1$ gives the formula. By (0.1),
$$d+n-2-\mathrm{top}(2M)=(p_--1)+q_++2r_*+2(r_0-\tilde r_0)+k+2(r-\tilde r-\Delta),$$
a sum of nonnegative terms.
(c) Similarly $E(\frac{(2M-1)\theta_l}{2\pi})=I_l+E(-\frac{\theta_l}{2\pi}+\tau_l)=I_l$, so $i(2M-1)=d-i(1)-2p_--2p_0$. Since $\nu(2M-1)=\nu(1)=p_-+2p_0+p_+$, $\mathrm{top}(2M-1)=d-i(1)-p_-+p_+-1\le d-n-1+(n-1)-1=d-3<d+n-2$.
(d) For irrational $\theta$, $E(\frac{(2M\pm l)\theta}{2\pi})=I+E(\pm\frac{l\theta}{2\pi})$ and $E(-a)=1-E(a)$ for $a\notin\mathbb Z$. For rational $\theta$, $\frac{l\theta}{2\pi}\in\mathbb Z$ and $E(-a)=-a$. So, with $r_*=q_+=0$,
$i(2M+l)-i(2M-l)=2l(i(1)+1+p_0-r)+4\sum E(\frac{l\theta}{2\pi})-2(r-\tilde r)=2i(l)+2(r+1+p_0+q_0)-2(r-\tilde r)=2(i(l)+1+p_0+q_0+\tilde r)$.
The nullities of $2M+l$, $2M-l$ and $l$ agree, and $\nu(l)-1=2p_0+p_++q_-+2q_0+2\tilde r+2r_0$. So the difference of the tops is $2(\mathrm{top}(l)-\nu(l)+1+1+p_0+q_0+\tilde r)=2(\mathrm{top}(l)+1-\delta_x)$. $\square$

**Lemma 6 (recurrence events).** Let $P$ be a common multiple of all $P_{y_j}$. For every $\eta>0$ there is a number $B_\eta$ such that each interval of length $B_\eta$ in $[B_\eta,\infty)$ contains a $T$ with the following property. There are positive multiples $2M_1,\dots,2M_Q$ of $P$ with $|2M_ja_j-T|<\eta$ for all $j$, and for all rotation angles $\theta$ of $y_j$ the number $\frac{2M_j\theta}{2\pi}$ is within $\eta$ of $\mathbb Z$.

*Proof.* Apply Bohr's theorem to $T\mapsto(T/(Pa_j),\,T\theta/(2\pi a_j))_{j,\theta}$ modulo $1$. If $T/(Pa_j)$ is within $\eta'$ of an integer $n_j$, put $2M_j=Pn_j$. Then $|2M_ja_j-T|<Pa_j\eta'$, and $\frac{2M_j\theta}{2\pi}$ differs from $\frac{T\theta}{2\pi a_j}$ by less than $P\eta'$. Take $\eta'$ small. $\square$

Such a $T$ is called an $\eta$-event. We write $d_j=d(y_j^{2M_j})$. Then $|d_j-2M_jD_j|\le2n\eta$.

## 3. Local homology

Let $O$ be the critical circle of $x^m$ at level $c=ma$. Let $\mathcal D$ be an invariant slice at a point of $O$, a ball with a linear action of $\mathbb Z_m$. Let $C_*=H_*(\{\Psi\le c\}\cap\mathcal D,\{\Psi\le c\}\cap\mathcal D\setminus O)$. Then the local homology of $O$ is the homology of a bundle of pairs over a circle with fibre $C_*$, and for rational equivariant homology
$$CH_*(x^m)=C_*(\mathbb Q)^{\mathbb Z_m}.$$
By the choice of finitely many orbits all critical circles are isolated, and standard deformation along the gradient of $\Psi$ gives, for regular $b<b'$ with one critical level $c$ between them, $H_*(M_{b'},M_b)=\bigoplus$ of the local homologies at level $c$, in the ordinary and in the equivariant version.

**Lemma 7 (range).** $C_*$ vanishes outside $[i^E(x^m),i^E(x^m)+\nu(x,m)-1]$, for every coefficient field. So $CH_*(x^m)$ lives in the same range, and the ordinary local homology of $O$ lives in $[i^E(x^m),i^E(x^m)+\nu(x,m)]$.

*Proof.* On $\mathcal D$, $\Psi$ is $C^2$, its Hessian at $0$ has index $\lambda=i^E(x^m)$ and nullity $\nu(x,m)-1$ by Lemma 1. Write points as $(a,b)$ with $a$ in the kernel and $b$ in the orthogonal complement. Solve $\partial_b\Psi(a,b(a))=0$ with $b(a)\in C^1$, $b(0)=0$, $b'(0)=0$, and put $\tilde\Psi(a,b)=\Psi(a,b(a)+b)$. This is $C^1$ and $\partial_b\tilde\Psi(a,b)=W(a,b)b$ with $W$ continuous and $W(0,0)=q$, the nondegenerate part of the Hessian. Consider $\tilde\Psi_s=(1-s)\tilde\Psi+s(\tilde\Psi(a,0)+\frac12qb\cdot b)$. Near $0$, $\partial_b\tilde\Psi_s\cdot qb=((1-s)W+sq)b\cdot qb>0$ for $b\ne0$. So a critical point has $b=0$ and then $a$ is critical for $\tilde\Psi(\cdot,0)$, so $a=0$ because $O$ is isolated. So $0$ is uniformly isolated along the family and the local homology is constant. At $s=1$ the Künneth formula gives $C_*=H_{*-\lambda}$ of an isolated critical point in dimension $\nu(x,m)-1$. This is zero outside $[0,\nu(x,m)-1]$. The last statement follows from the exact sequence of a bundle over the circle. $\square$

**Lemma 8 (iteration).** Let $k\ge1$ and $g=\gcd(k,P_x)$. Then $\nu(x,k)=\nu(x,g)$ and $CH_{*+i(x,k)}(x^k)\cong CH_{*+i(x,g)}(x^g)$. So $\gcd(k,P_x)=\gcd(k',P_x)$ implies that $x^k$ and $x^{k'}$ have the same module up to the shift by $i(x,k')-i(x,k)$.

*Proof.* $\nu(x,k)$ depends only on which roots of unity $\lambda$ in the spectrum satisfy $\lambda^k=1$. The order of $\lambda$ divides $P_x$, so $\lambda^k=1$ iff $\lambda^g=1$. This gives the first claim. Let $e=k/g$. As in Lemma 3, $F_{et}(w(e\,\cdot))=F_t(w)$. So on the fixed set of $\mathbb Z_e\subset S^1$ the function $\Psi$ near $x^k$ is $e$ times the function $\Psi$ near $x^g$ (with cut-offs $\mathcal N$ and $\mathcal N/e$). Split the slice as $\mathcal D=\mathcal D'\times\mathcal D''$, with $\mathcal D'$ the fixed space of $\mathbb Z_e$ and $\mathcal D''$ its orthogonal complement. Both are $\mathbb Z_k$-invariant. The Hessian commutes with $\mathbb Z_e$, so it is block diagonal. On $\mathcal D'$ it has nullity $\nu(x,g)-1$, which is the full nullity. So it is a nondegenerate form $q$ on $\mathcal D''$, of index $i(x,k)-i(x,g)$ by Lemma 1. By symmetry $\partial_{b}\Psi(a,0)=0$ for $a\in\mathcal D'$, $b\in\mathcal D''$. The $\mathbb Z_k$-invariant deformation of Lemma 7, with $a\in\mathcal D'$ and $b\in\mathcal D''$, gives $C_*(x^k)=C_{*}(x^g)\otimes H_*(E_-,E_-\setminus0)$, where $E_-\subset\mathcal D''$ is the negative space of $q$. This is $\mathbb Z_k$-equivariant, and $\mathbb Z_k$ acts on $C_*(x^g)$ through its quotient $\mathbb Z_g$.

It remains to see that the generator $\zeta$ of $\mathbb Z_k$ (the shift by $1/k$) preserves the orientation of $E_-$. If $k$ is odd this is clear, since $\zeta$ has odd order. Let $k$ be even. Since $P_x$ is even, $g$ is even. If $\zeta\xi=-\xi$ then $\zeta^2\xi=\xi$. The group $\mathbb Z_e$ is generated by $\zeta^g$, a power of $\zeta^2$. So $\xi$ is fixed by $\mathbb Z_e$, that is $\xi\in\mathcal D'$. So $\zeta$ has no eigenvalue $-1$ on $E_-\subset\mathcal D''$, and its determinant there is positive. Taking invariants gives the claim. $\square$

## 4. The sublevels are homology spheres

**Proposition 9.** For every regular $t>a_{\min}$, $H_*(M_t;\mathbb Q)$ is the homology of an odd-dimensional sphere $S^{2k-1}$ with $k=k_t\ge1$.

*Proof.* *Euler characteristic.* By item 5 of Section 1 and finiteness of the isotropy groups of points, a suitable $\zeta\in S^1$ acts on $M_t$ without fixed points (only finitely many isotropy groups occur for a linear action). It is homotopic to the identity. So $\chi(M_t)=0$ by Lefschetz, over every field. Since $M_t\ne\emptyset$, the total dimension of $H_*(M_t;\mathbb F)$ is at least $2$.

*Step 1: just after an event the total dimension is $2$.* Let $T$ be an $\eta$-event, $\eta$ small, $T$ large, and $T'=T+2\eta$. For small $\eta$ the number $T'$ is regular, and the iterates with action below $T'$ are exactly the $y_j^k$ with $k\le2M_j$. We claim that the reduced homology $\tilde H_q(M_{T'};\mathbb F_2)$ is zero for even $q$. Suppose $\tilde H_q(M_{T'};\mathbb F_2)\ne0$. Fix $B>a_{\min}$ such that $T'\pm B$ are regular (change $B$ slightly if needed, within a fixed bounded interval). By Lemma 2 the maps $\tilde H_q(M_{T'-B})\to\tilde H_q(M_{T'})\to\tilde H_q(M_{T'+B})$ are zero. So $H_q(M_{T'},M_{T'-B})\ne0$ and $H_{q+1}(M_{T'+B},M_{T'})\ne0$. By Lemma 7 there are iterates $y_i^k$ with $k\le2M_i$ and $y_j^{k'}$ with $k'\ge2M_j+1$, with actions within $B$ of $T'$, such that
$$i^E(y_i^k)\le q\le i^E(y_i^k)+\nu(y_i,k),\qquad i^E(y_j^{k'})\le q+1\le i^E(y_j^{k'})+\nu(y_j,k').$$
By Lemma 4 and Lemma 5(b), $q\le\mathrm{top}(y_i,2M_i)+1-n\le d_i-1$. By Lemma 4 and Lemma 5(a), $q+1\ge i(y_j,2M_j+1)-n\ge d_j$. So $d_j\le q+1\le d_i$. On the other hand $|i(y,m)-mD_y|\le 2n$ by (0.2) and (0.4), so $q=kD_i+O(1)=TD_i/a_i+O(1)$ and $q+1=TD_j/a_j+O(1)$, with constants that do not depend on $T$ or $\eta\le1$. So $T|D_i/a_i-D_j/a_j|$ is bounded. For $T$ large this forces $D_i/a_i=D_j/a_j$, because there are finitely many pairs. Then $|2M_iD_i-2M_jD_j|\le2\eta D_i/a_i$, and $|d_i-d_j|\le4n\eta+2\eta D_i/a_i<2$ for small $\eta$. Both are even, so $d_i=d_j=q+1$, and $q$ is odd. So the claim holds. Since the reduced Euler characteristic is $-1$, the reduced homology has total dimension $1$, and $\dim H_*(M_{T'};\mathbb F_2)=2$.

*Step 2: all levels.* Let $t_0>a_{\min}$ be regular. Choose $\epsilon>0$ such that $[t_0,t_0+\epsilon]$ has no critical value. For $t$ in this interval $M_t\simeq M_{t_0}$. Fix $\eta$ as in Step 1. The intervals $[2^kt_0,2^k(t_0+\epsilon)]$ have length tending to infinity, so by Lemma 6 one of them contains $T'=T+2\eta$ for an event $T$ as in Step 1. Put $t=2^{-k}T'\in[t_0,t_0+\epsilon]$. The numbers $2^it$, $0\le i\le k$, are regular, since critical values are stable under multiplication by positive integers and $2^kt=T'$ is regular. By Lemma 3, $\dim H_*(M_{t_0};\mathbb F_2)=\dim H_*(M_t;\mathbb F_2)\le\dim H_*(M_{T'};\mathbb F_2)=2$.

*Step 3.* By universal coefficients $\dim H_*(M_{t_0};\mathbb Q)\le2$. Since $H_0\ne0$ and $\chi=0$, the rational homology is $\mathbb Q$ in degree $0$ and $\mathbb Q$ in one odd degree. $\square$

**Theorem B.** (a) For regular $t>a_{\min}$, $H^*_{S^1}(M_t;\mathbb Q)=\mathbb Q[\omega]/(\omega^{k_t})$ with $\deg\omega=2$, and $\operatorname{ind}M_t=k_t$.
(b) $c_1<c_2<\cdots$, and $c_k\to\infty$ as levels of $\psi$. Every visible iterate lies on one of these levels. Each level $c_k$ carries exactly one visible iterate $x^m$, and $CH_*(x^m)=\mathbb Q$ in degree $2k-2$. In particular distinct visible iterates have distinct actions.
(c) If $x^m$ is the visible iterate at $c_k$, its *degree* $\deg x^m:=2k-2+n$ lies in $[i(x,m),\mathrm{top}(x,m)]$.

*Proof.* (a) All isotropy groups are finite, so $H^*_{S^1}(M_t;\mathbb Q)=H^*(M_t/S^1;\mathbb Q)$ vanishes in high degrees. By Proposition 9 the Gysin sequence shows that multiplication by $\omega$, $H^{q-2}_{S^1}\to H^q_{S^1}$, is an isomorphism except for $q=0$, where a new class $1$ appears, and near $q=2k_t-1$, $2k_t$. So $H^q_{S^1}$ is $\mathbb Q\omega^{q/2}$ for even $q\le2k_t-2$ and zero for odd $q<2k_t-1$. In degree $2k_t-1$ there is the exact piece $0\to H^{2k_t-1}_{S^1}\to H^{2k_t-1}(M_t)=\mathbb Q\to H^{2k_t-2}_{S^1}=\mathbb Q\to H_{S^1}^{2k_t}\to0$. If the middle map were zero, $\omega$ would be injective in all even degrees $\ge 2k_t-2$, against the vanishing in high degrees. So it is an isomorphism, and everything above degree $2k_t-2$ vanishes.
(b) Let $b<b'$ be regular with exactly one critical level $c$ in between. For $b<a_{\min}$ put $k_b=0$ ($M_b=\emptyset$). The restriction $H^*_{S^1}(M_{b'})\to H^*_{S^1}(M_b)$ maps $\omega$ to $\omega$, so it is onto, and $H^*_{S^1}(M_{b'},M_b)$ is $\mathbb Q$ in the degrees $2k_b,\dots,2k_{b'}-2$. So $\sum\dim CH_*$ over the circles at level $c$ is $k_{b'}-k_b$. Moreover $k_{b'}\le k_b+1$: up to equivariant homotopy $M_{b'}$ is the union of $M_b$ (slightly enlarged) and invariant neighbourhoods of finitely many circles $S^1/\mathbb Z_m$ together with cells attached near them. More precisely, $M_{b'}$ is covered by two open invariant sets, one that deforms into $M_b$ and one that retracts to the critical circles at level $c$, by the gradient deformation. On the second $\omega$ restricts to $0$, because $H^2(B\mathbb Z_m;\mathbb Q)=0$. On the first $\omega^{k_b}$ restricts to $0$. So $\omega^{k_b+1}=0$ on $M_{b'}$. So a level carries either no visible iterate, or exactly one, with one-dimensional module in degree $2k_b=2k_{b'}-2$, and then $k$ jumps by one. Finally $k_t\to\infty$: the unit sphere of the span of the first $L$ positive eigenspaces of $A$ has dimension $2nL-1$, $A$ is bounded below by a positive constant on it, so it lies in $L^t$ for large $t$, and its index is $nL$.
(c) By Lemma 7, $2k-2\in[i^E(x^m),i^E(x^m)+\nu(x,m)-1]$. Add $n$. $\square$

So the visible iterates are ordered by action, and the $k$-th one has degree $2k-2+n$. Call $k$ its *rank*.

## 5. Two-sided count at a recurrence event

Fix a visible iterate $w^l$ of a prime orbit $w$. Let $T$ be an $\eta$-event with $\eta$ small depending on $w^l$ and with $T$ large, and write $2M$ for the multiple belonging to $w$. Let $c$ be the number of $j\in\{1,\dots,Q\}$ for which $y_j^{2M_j}$ is visible. Since $\gcd(2M_j,P_{y_j})=P_{y_j}$, Lemma 8 shows that $c$ does not depend on the event.

**Lemma 10.** $w^{2M+l}$ and $w^{2M-l}$ are visible, and
$$\deg w^{2M+l}-\deg w^{2M-l}=2(\deg w^l+c+1-n). \tag{5.1}$$

*Proof.* Since $P_{y_j}$ divides $2M_j$, $\gcd(2M_j\pm l',P_{y_j})=\gcd(l',P_{y_j})$ for every $l'\ge1$. So by Lemma 8, $y_j^{2M_j\pm l'}$ is visible iff $y_j^{l'}$ is visible. The action of $y_j^{2M_j\pm l'}$ is $T\pm l'a_j$ up to $\eta$. Let $S$ be the finite set of visible iterates $y_j^{l'}$ with $l'a_j\le la_w+1$, where $a_w$ is the action of $w$. By Theorem B(b) the numbers $l'a_j$ for members of $S$ are pairwise distinct. So for small $\eta$ the visible iterates $y_j^{2M_j+l'}$ with action in $(T+\eta,\,2Ma_w+la_w]$ are exactly those with $y_j^{l'}\in S$ and $l'a_j\le la_w$. Their number is the rank $\kappa$ of $w^l$. In the same way the visible iterates with action in $[2Ma_w-la_w,\,T-\eta)$ are $\kappa$ in number. The visible iterates with action in $[T-\eta,T+\eta]$ are the $c$ visible $y_j^{2M_j}$. Let $R$ be the largest rank among them (or, if $c=0$, the number of visible iterates with action below $T$). Then $\operatorname{rank}w^{2M+l}=R+\kappa$ and $\operatorname{rank}w^{2M-l}=R-c-\kappa+1$. The difference of degrees is $2(2\kappa+c-1)$, and $2\kappa=\deg w^l+2-n$. $\square$

**Lemma 11.** $c\ge n$.

*Proof.* Let $w^l$ be the iterate of rank one. It is the absolute minimum of $\psi$, so $l=1$: otherwise $w$ itself would have smaller action $a_w<la_w$. Its degree is $n$, and $n\leq i(w,1)\le\deg w=n$, so $\deg w=i(w,1)$. By Lemma 8 with $\gcd(2M\pm1,P_w)=1$, $\deg w^{2M\pm1}=i(w,2M\pm1)$. By Lemma 5(c) the left side of (5.1) is $2(n+p_-+p_0)$, with $p_-,p_0$ those of $w$. So $c=n-1+p_-+p_0\ge n$. $\square$

## 6. Proof of Theorem A

*Step 1: the carrier of $c_N$ is one of the $x_j^{2m_j}$, and its normal form.* Let $a\in A(v)$ and let $(N,m_1,\dots,m_q)$ be a tuple as in (E4). So $m_j\theta/\pi$ is within $\delta$ of $\mathbb Z$ for all multipliers $e^{i\theta}$ on the unit circle and integral if $\theta/\pi$ is rational, and $m_j=([N/(M_0D_j)]+\chi_j)M_0$ with $|\{N/(M_0D_j)\}-\chi_j|<\epsilon$. Here $M_0$ is the fixed integer $M$ of [LO]. So $|m_jD_j-N|<M_0D_j\epsilon$, and $2m_j$ is a multiple of $P_{x_j}$. So $2M=2m_j$ is admissible in Lemma 5, and $|d(x_j^{2m_j})-2N|\le2M_0D_j\epsilon+2n\delta<2$ for small $\epsilon,\delta$. Both are even, so $d(x_j^{2m_j})=2N$.

For $N$ large the carrier of $c_N$ is an iterate $x^k$ of an orbit $x=x_j$ that carries infinitely many levels. So $x$ is among the infinitely variationally visible orbits. By Theorem B(c), $i(x,k)\le2N-2+n\le\mathrm{top}(x,k)$. By Lemma 5(a) and Lemma 4, $i(x,k)\ge2N+n$ for $k\ge2m_j+1$. By Lemma 5(c) and Lemma 4, $\mathrm{top}(x,k)<2N-2+n$ for $k\le2m_j-1$. So $k=2m_j=:2m$. This is the iterate called $x_{j(1)}^{2m_{j(1)}}$. By Lemma 5(b) we have equality there:
$$\deg x^{2m}=2N-2+n=\mathrm{top}(x,2m),\quad p_-=1,\ q_+=r_*=k=0,\ r_0=\tilde r_0,\ \Delta=r-\tilde r. \tag{6.1}$$
(This normal form is [LO], Theorem 3.6(1).)

*Step 2: persistence of the top degree.* Put $l=2m$, a multiple of $P_x$. Take an $\eta$-event $T$ as in Section 5 for $w^l=x^{2m}$, with the multiple $2M$ for $x$. All three numbers $l$, $2M+l$, $2M-l$ have greatest common divisor $P_x$ with $P_x$. By Lemma 8, $\deg x^{2M\pm l}-i(x,2M\pm l)=\deg x^l-i(x,l)=\nu(x,l)-1$, and $\nu(x,2M\pm l)=\nu(x,l)$. So $\deg x^{2M\pm l}=\mathrm{top}(x,2M\pm l)$.

*Step 3: the count.* By (5.1) and Lemma 5(d),
$$2(\deg x^l+c+1-n)=2(\mathrm{top}(x,l)+1-\delta_x),\qquad\text{so}\qquad \delta_x=n-c .$$
By Lemma 11, $\delta_x\le0$. Since $\delta_x=p_0+p_++q_-+q_0+\tilde r+2r_0$ is a sum of nonnegative integers, all these numbers are $0$, and $c=n$. With (6.1) and (0.1), $r=n-1$ and all $\theta_l/2\pi$ are irrational. So the normal form of $\gamma_x(\tau)$ is $N_1(1,1)\diamond R(\theta_1)\diamond\cdots\diamond R(\theta_{n-1})$.

*Step 4: from the normal form to a conjugation.* By (E2), $\gamma_x(\tau)$ is conjugate to $N_1(1,1)\diamond M'$ with $M'\in\mathrm{Sp}(2n-2)$. By (E3) the numbers $\dim_{\mathbb C}\ker(\gamma_x(\tau)-\lambda)$, $\lambda\in\mathbb U$, are those of the normal form. At $\lambda=1$ this is $1$, so $1\notin\sigma(M')$. For $\lambda\ne1$ on $\mathbb U$ the kernels of $M'-\lambda$ have total dimension $2(n-1)$, since each $R(\theta_l)$ contributes one dimension at $e^{i\theta_l}$ and one at $e^{-i\theta_l}$. So $M'$ is diagonalisable over $\mathbb C$ with all eigenvalues on $\mathbb U$. Then the powers of $M'$ are bounded, the closure of the group they generate is a compact subgroup of $\mathrm{Sp}(2n-2)$, and it is conjugate into the maximal compact subgroup $U(n-1)$. A unitary matrix is diagonal in a unitary basis. So $M'$ is symplectically conjugate to $R(\vartheta_1)\diamond\cdots\diamond R(\vartheta_{n-1})$, with $e^{i\vartheta_l}\in\sigma(M')$. These eigenvalues are not roots of unity. So all $\vartheta_l/2\pi$ are irrational. This proves Theorem A. $\square$

**Proof of the Corollary.** $c=n$ orbits $y_j$ have a visible iterate $y_j^{2M_j}$, so $Q\ge n$. Next, by (6.1) and $r=n-1\ge1$, all $\tau_l$ of $x^{2m}$ are positive, so $2mD_x=2N+2\sum\tau_l>2N$. If $\chi_{j(1)}(a)=0$ then $m\le N/D_x$, a contradiction. So $\chi_{j(1)}(a)=1$, that is, the coordinate of $a$ at $1/D_{x_{j(1)}}$ is negative. $A(v)$ is not empty, because it is $V$ minus finitely many proper subspaces. For $-a\in A(v)$ Theorem A gives an irrationally elliptic orbit $x_{\tilde\jmath(1)}$, and the coordinate of $-a$ at $1/D_{x_{\tilde\jmath(1)}}$ is negative. So $\tilde\jmath(1)\ne j(1)$. (The step from Assumption A to two orbits is [LO], Theorem 1.5.) $\square$

**Remark 6.1 (where finiteness is used).** Finiteness of the set of prime orbits is used for isolated critical circles, for the recurrence events and for the strict growth of $c_k$. It cannot be dropped from the picture: arXiv:2612.21436 constructs a $C^2$ hypersurface in $\mathbb R^4$ with positive definite second fundamental form on which every closed orbit is hyperbolic. By the results quoted there such a hypersurface has infinitely many closed orbits.

**Remark 6.2 (dimension).** The dimension enters only through (0.1) and the degree formula. The proof covers $n=2$ as well, where the result is known.

**Remark 6.3 (the numerical reading of the assignment).** Definition 0.4 of [LZ] calls $x^m$ visible at $k$ when $f=c_k$ and $i\le2k-2+n\le\mathrm{top}$. It does not mention critical modules. By Theorem B the carrier has these two properties, so it is a legitimate value of the map $p$. Suppose another iterate $z^{2m'}$ on the same level $c_N$ also has these two numerical properties, with $z$ in the list and $m'$ in the tuple. Then Lemma 5(b) gives (6.1) for $z$ too. If $z^{2m'}$ is nondegenerate, (6.1) and Step 4 give that $z$ is irrationally elliptic. In this case $z^{2m'}$ has a nonzero module by Lemma 8 or a sign obstruction, and in either case the conclusion of Theorem A holds for $z$. If $z^{2m'}$ has a nonzero critical module, it is the carrier. What is left is a degenerate iterate with zero critical module whose action equals the action of the carrier exactly. Such an orbit contributes nothing to the change of the sublevels at $c_N$, so the min-max principle does not select it. We do not prove that such an extra orbit cannot exist. Its existence would not affect Theorem A, which is about the orbit selected by the min-max level.

## References

- [LO] H. Liu, Y. Ou, arXiv:2603.12656.
- [LZ] Y. Long, C. Zhu, arXiv:math/0109116.
E
python3 -I - <<'E'
import re
p='out/proof.md';s=open(p).read()
s=s.replace(" In this case $z^{2m'}$ has a nonzero module by Lemma 8 or a sign obstruction, and in either case the conclusion of Theorem A holds for $z$."," So the conclusion of Theorem A holds for $z$ as well.")
s=s.replace("Also $v=\\nabla(j^2)(z)$ up to the identification $z=\\nabla(h^2/4)(v)$, so $v\\in C^1$.","Since $v\\mapsto\\nabla(h^2/4)(v)=\\frac12h(v)h'(v)$ is a $C^1$ diffeomorphism of $\\mathbb R^{2n}\\setminus0$ (its derivative $\\frac12S$ is positive definite), also $v\\in C^1$.")
s=s.replace("up to equivariant homotopy $M_{b'}$ is the union of $M_b$ (slightly enlarged) and invariant neighbourhoods of finitely many circles $S^1/\\mathbb Z_m$ together with cells attached near them. More precisely, $M_{b'}$ is covered","by the gradient deformation, $M_{b'}$ is, up to equivariant homotopy, covered")
s=s.replace("one that retracts to the critical circles at level $c$, by the gradient deformation.","one that deforms into tubes around the critical circles at level $c$.")
open(p,'w').write(s); print(s.count(';'), [l[:80] for l in s.split('\n') if ';' in l][:20])
E
````

### TOOL RESULT  2027-01-01T08:23:42

````
15 ['**Lemma 3 (doubling).** If $t$ and $2t$ are regular and $M_t\\ne\\emptyset$, then ', '**Proposition 9.** For every regular $t>a_{\\min}$, $H_*(M_t;\\mathbb Q)$ is the h', '*Proof.* *Euler characteristic.* By item 5 of Section 1 and finiteness of the is', '*Step 1: just after an event the total dimension is $2$.* Let $T$ be an $\\eta$-e', 'By Lemma 4 and Lemma 5(b), $q\\le\\mathrm{top}(y_i,2M_i)+1-n\\le d_i-1$. By Lemma 4', '*Step 2: all levels.* Let $t_0>a_{\\min}$ be regular. Choose $\\epsilon>0$ such th', '*Step 3.* By universal coefficients $\\dim H_*(M_{t_0};\\mathbb Q)\\le2$. Since $H_', '**Theorem B.** (a) For regular $t>a_{\\min}$, $H^*_{S^1}(M_t;\\mathbb Q)=\\mathbb Q', '*Proof.* (a) All isotropy groups are finite, so $H^*_{S^1}(M_t;\\mathbb Q)=H^*(M_', "(b) Let $b<b'$ be regular with exactly one critical level $c$ in between. For $b"]
````

### TOOL CALL Bash  2027-01-01T08:23:43

````
command:
cd /WORK; sed -n '11,29p' /PAPERS/2603.12656.txt | cut -c1-500; sed -n '415,445p' /PAPERS/2603.12656.txt | cut -c1-300; date -u
````

### TOOL RESULT  2027-01-01T08:23:43

````
# Three elliptic closed characteristics on the non-degenerate compact convex hypersurfaces in $\mathbb{R}^{6}$

Lu Liu
† † thanks: E-mail:[email redacted].
Affiliation: Department of Mathematics, Shandong University Jinan, Shandong 250100

Yuwei Ou
† † thanks: E-mail:[email redacted].
Affiliation: The People’s Republic of China

###### Abstract

Let $\Sigma\subset\mathbb{R}^{2n}$ with $n\geq 2$ be any $C^{2}$ compact convex hypersurface. The stability of closed characteristics has attracted considerable attention in related research fields. A long-standing conjecture states that all closed characteristics are irrationally elliptic, provided $\Sigma$ possesses only finitely geometrically distinct closed characteristics. This conjecture has been fully resolved only in $\mathbb{R}^{4}$, while it remains completely open in higher dimensions
This result provide theoretical support for further research on this conjecture.

AMS Subject Classification: 58E05, 53D12, 34C25

Key Words: Compact convex hypersurfaces, Closed characteristics, Stability, Maslov-type index, Hamiltonian systems

$A(v)=V\setminus\bigcup_{v_{k}\in\mathbb{R}\setminus\mathbb{Q}}\left\{x=(x_{1},\dots,x_{h})\in V\mid x_{k}=0\right\}.$

Define $\psi(x)$ such that $\psi(x)=0$ if $x\geq 0$, and $\psi(x)=1$ if $x<0$. Then for any $a=(a_{1},\dots,a_{h})\in A(v)$, the vector $\chi(a)=\left(\psi(a_{1}),\dots,\psi(a_{h})\right)$ satisfies

$\bigl|\{Nv\}-\chi\bigr|<\epsilon$

for infinitely many $N\in\mathbb{N}$. Moreover, this set $A(v)$ possesses the property: If $v\in\mathbb{R}^{h}\setminus\mathbb{Q}^{h}$, then
$\dim V\geq 1,0\notin A(v)\subset V,A(v)=-A(v)$ and $A(v)$ is open in $V$.

###### Remark 2.3 .

Given $M_{0}\in\mathbb{N}$, by the proof of Theorem 4.1 of [ 19 ] , we may
further require $M_{0}|N$ (since the closure of the set $\{\{Nv\}:N\in\mathbb{N},M_{0}|N\}$)
is still a closed additive subgroup of $T^{h}$ for some $h\in\mathbb{N}$. Then we can use the
step 2 in Theorem 4.1 of of [ 19 ] to get $N$), hence in our choice of $(N,m_{1},...,m_{q})$
in Theorem 2.1 , we can choose $M_{0}$ good enough such that $N\in\mathbb{N}$ further
satisfies

$\frac{N}{M\hat{i}(\gamma_{k},1)}\in\mathbb{Z},\ \ \text{for}\ \forall\ \hat{i}(\gamma_{k},1)\in\mathbb{Q},\ \ k\in\{1,\ldots,q\}.$

(2.11)

Furthermore, from ( 2.10 ), we get $\hat{i}(\gamma_{k},1)\in\mathbb{Q}$ implies $\chi_{k}(a)=\psi(a_{k})=0$.

In the following, the Maslov-type index According to [ 19 ] , for each closed characteristics $(\tau,x)\in\widetilde{\mathcal{J}}(\Sigma,\alpha)$, $\gamma_{x}(\tau)$ is symplectic similar to a matrix with the form $N_{1}(1,1)\diamond M$ with
$M\in\mathrm{Sp}(2n-2)$, $\hat{i}(x)>2$ and there is a subset $\mathcal{V}_{\infty}(\Sigma,\alpha)=\{(\tau_{j},x_{j})\,|\,j=1,\cdots,q\}\subset\widetilde{\mathcal{J}}(\Sigma,\alpha)$ such that Theorem 2.1 can be
applied to it. Thus, we can obtain a correspondence between closed characteristics and some given integers.

###### Theorem 2.4 .

(cf. [ 19 ] )
Fri Jan  1 08:23:43 UTC 2027
````

### TOOL CALL Bash  2027-01-01T08:24:42

````
command:
cd /WORK; python3 -I - <<'E'
import re
p='out/proof.md';s=open(p).read()
s=s.replace("[LO] H. Liu, Y. Ou","[LO] L. Liu, Y. Ou")
# coefficient notation without semicolons
n0=s.count(';')
s=re.sub(r";\\mathbb (Q|F)(_2)?\)",lambda m:")_{\\mathbb "+m.group(1)+(m.group(2) or "")+"}",s)
print(n0,s.count(';'),[s[m.start()-30:m.start()+20] for m in re.finditer(';',s)])
s=s.replace("**Normal form notation.**","**Coefficients.** $H(\\cdot)_{\\mathbb F}$ denotes homology or cohomology with coefficients in the field $\\mathbb F$.\n\n**Normal form notation.**",1)
old=s[s.index("For $N$ large the carrier of $c_N$ is an iterate $x^k$"):s.index("This is the iterate called")]
new=old.replace("x^k$","x^s$").replace("(x,k)","(x,s)").replace("$k\\ge2m_j+1$","$s\\ge2m_j+1$").replace("$k\\le2m_j-1$","$s\\le2m_j-1$").replace("$k=2m_j=:2m$","$s=2m_j=:2m$")
assert new!=old; s=s.replace(old,new)
a="So both sets have the same index, and for regular $t$"
assert a in s
s=s.replace(a,"So both sets have the same index. The reduction of item 2 works in the same way for $\\{F_t\\le0\\}\\setminus0=\\{A>0,\\psi\\le t\\}$ and $M_t$. So for regular $t(c)$")
open(p,'w').write(s)
p='out/verify.py';v=open(p).read()
v=v.replace("    c = [0, 0]; bad = 0\n","    c = [0, 0]; bad = 0\n    for _ in range(300):         # shape of the theorem: only irrational rotations\n        f = Form(0, 1, 0, 0, 0, 0, 0, 0, [rnd_angle(True) for _ in range(random.randint(1, 5))], [], [])\n        f.i1 = f.n + random.randint(0, 3)\n        bad += not identities(f, c)\n")
v=v.replace("  3000 random normal forms","  3300 random normal forms").replace("exact index identities of Lemmas 5 and 6","exact index identities of Lemmas 4 and 5").replace("second variation Lemma 3,","second variation Lemma 1,").replace("return bad == 0 and c[1] > 1000","return bad == 0 and c[1] > 1000 and c[0] - c[1] > 1000")
v=v.replace("(sphere statement proved in proof.md)","(sphere statement, Proposition 9, proved in proof.md)")
open(p,'w').write(v)
E
cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-330 check_output.txt; rm -f runs/v.log; sed -n '/Step 1: the carrier/,/Step 2: pers/p' proof.md | cut -c1-1200; python3 -I /TOOLS/list_issues.py PC-1607; date -u
````

### TOOL RESULT  2027-01-01T08:24:53

````
15 0 []
exit 0
  normal form types tested 3132, types with 2N-2+n in the interval 379, violations 0
CLAIM 1: PASS (exact enumeration, n<=6: the index position forces form (3.15), and the rank count then forces irrational ellipticity (theorem proved in proof.md))
  3300 random normal forms, mirror identity tested 21660 times (18060 with degenerate part), failures 0
CLAIM 2: PASS (exact index identities of Lemmas 4 and 5 on random normal forms (proved in proof.md))
  identity True, same identity with the wrong split point False (must be False), polygon failures 0 of 200
CLAIM 3: PASS (concatenation identity behind the null-homotopy of Lemma 2 (sphere statement, Proposition 9, proved in proof.md))
  actions sqrt(2, 3, 7): 33248 iterates, rank/degree and mirror counts ok True, events 4, last orbit of the cluster [1, 2]
  actions sqrt(3, 5, 11): 26521 iterates, rank/degree and mirror counts ok True, events 4, last orbit of the cluster [1, 2]
  actions sqrt(2, 5, 7, 13): 54287 iterates, rank/degree and mirror counts ok True, events 1, last orbit of the cluster [2]
  actions sqrt(2, 3, 5, 7, 11): 96444 iterates, rank/degree and mirror counts ok True, events 1, last orbit of the cluster [4]
CLAIM 4: PASS (ellipsoids n=3,4,5: rank = degree order, exactly n orbits per recurrence event (general case proved in proof.md))
  (index, nullity) of f_alpha'' by winding numbers: (1, 0):(2, 1), (2, 0):(8, 1), (3, 0):(12, 1), (4, 0):(18, 1), (5, 0):(22, 1), (6, 0):(28, 1), (1, 1):(0, 2), (2, 2):(4, 2), (3, 3):(8, 2), (2, 3):(6, 2), (4, 6):(16, 2), (3, 2):(6, 2)
CLAIM 5: PASS (second variation Lemma 1, floating point test on a non-ellipsoidal toric body in R^4 (proved in proof.md))
  controls rejected: True True True True
NEGATIVE CONTROLS: PASS
*Step 1: the carrier of $c_N$ is one of the $x_j^{2m_j}$, and its normal form.* Let $a\in A(v)$ and let $(N,m_1,\dots,m_q)$ be a tuple as in (E4). So $m_j\theta/\pi$ is within $\delta$ of $\mathbb Z$ for all multipliers $e^{i\theta}$ on the unit circle and integral if $\theta/\pi$ is rational, and $m_j=([N/(M_0D_j)]+\chi_j)M_0$ with $|\{N/(M_0D_j)\}-\chi_j|<\epsilon$. Here $M_0$ is the fixed integer $M$ of [LO]. So $|m_jD_j-N|<M_0D_j\epsilon$, and $2m_j$ is a multiple of $P_{x_j}$. So $2M=2m_j$ is admissible in Lemma 5, and $|d(x_j^{2m_j})-2N|\le2M_0D_j\epsilon+2n\delta<2$ for small $\epsilon,\delta$. Both are even, so $d(x_j^{2m_j})=2N$.

For $N$ large the carrier of $c_N$ is an iterate $x^s$ of an orbit $x=x_j$ that carries infinitely many levels. So $x$ is among the infinitely variationally visible orbits. By Theorem B(c), $i(x,s)\le2N-2+n\le\mathrm{top}(x,s)$. By Lemma 5(a) and Lemma 4, $i(x,s)\ge2N+n$ for $s\ge2m_j+1$. By Lemma 5(c) and Lemma 4, $\mathrm{top}(x,s)<2N-2+n$ for $s\le2m_j-1$. So $s=2m_j=:2m$. This is the iterate called $x_{j(1)}^{2m_{j(1)}}$. By Lemma 5(b) we have equality there:
$$\deg x^{2m}=2N-2+n=\mathrm{top}(x,2m),\quad p_-=1,\ q_+=r_*=k=0,\ r_0=\tilde r_0,\ \Delta=r-\tilde r. \tag{6.1}$$
(This normal form is [LO], Theorem 3.6(1).)

*Step 2: persistence of the top degree.* Put $l=2m$, a multiple of $P_x$. Take an $\eta$-event $T$ as in Section 5 for $w^l=x^{2m}$, with the multiple $2M$ for $x$. All three numbers $l$, $2M+l$, $2M-l$ have greatest common divisor $P_x$ with $P_x$. By Lemma 8, $\deg x^{2M\pm l}-i(x,2M\pm l)=\deg x^l-i(x,l)=\nu(x,l)-1$, and $\nu(x,2M\pm l)=\nu(x,l)$. So $\deg x^{2M\pm l}=\mathrm{top}(x,2M\pm l)$.
0 issue(s) name PC-1607
Fri Jan  1 08:24:53 UTC 2027
````

### TOOL CALL Bash  2027-01-01T08:25:37

````
command:
cd /WORK/out; rmdir src runs 2>/dev/null
cat > README.md <<'E'
# Yes: the leading common-index-jump orbit is irrationally elliptic

Let $\Sigma\subset\mathbb R^{2n}$, $n\ge3$, be a compact $C^2$ hypersurface with positive definite second fundamental form, $0$ inside, and finitely many prime closed characteristics. For every $a\in A(v)$ the orbit $x_{j(1)}$ whose iterate $x_{j(1)}^{2m_{j(1)}}$ realises the min-max level $c_N$ is irrationally elliptic. Its monodromy is symplectically conjugate to $N_1(1,1)\diamond R(\theta_1)\diamond\cdots\diamond R(\theta_{n-1})$ with all $\theta_l/2\pi$ irrational. This is Assumption A of Liu and Ou (arXiv:2603.12656, Remark 1.4). No nondegeneracy is assumed.

## Idea

1. The position of $2N-2+n$ in the index interval forces it to be the top of the interval. This is known (Liu and Ou, Theorem 3.6). The degenerate blocks that remain possible are counted by a number $\delta\ge0$.
2. For $C^2$ convex $\Sigma$ with finitely many orbits every sublevel of the dual action is a rational homology sphere. So each level $c_k$ carries exactly one iterate with a nonzero equivariant critical module, and this module has one degree, $2k-2$.
3. Take a time $T$ at which all orbits almost return. Count levels on both sides of $T$ for $x_{j(1)}$ and for the orbit of least action. The first count gives $\delta=n-c$ and the second gives $c\ge n$, where $c$ is the number of orbits with a visible iterate at $T$. So $\delta=0$.
4. With $\delta=0$ only irrational rotations are left, and the monodromy is diagonalisable. So it is conjugate to rotations.

## Claims

1. Theorem A: $x_{j(1)}$ is irrationally elliptic for every $a\in A(v)$, every $n\ge3$, in class $C^2$. Proved in `proof.md`, Section 6. The program enumerates all normal form types with $n\le6$ and checks the combinatorial part.
2. The index identities of Lemmas 4 and 5. Proved in Section 2. The program tests them exactly on 3300 random normal forms.
3. Sublevels of the dual action are rational homology spheres, and levels correspond one to one to visible iterates (Proposition 9, Theorem B). Proved in Sections 1, 3 and 4. The program checks only the concatenation identity used for the null-homotopy.
4. At every recurrence event exactly $n$ prime orbits are visible. So there are at least $n$ prime closed characteristics, and at least two of them are irrationally elliptic. Proved in Sections 5 and 6. The program checks ranks, degrees and counts exactly on ellipsoids with $n=3,4,5$.
5. The second variation of the dual functional for $H=j^\alpha$ has the index of the quadratic functional used in the proof, and its nullity is smaller by one (Lemma 1). Proved in Section 1. The program tests it in floating point on a body in $\mathbb R^4$ that is not an ellipsoid.

## Reproduce

`python3 -I verify.py` (numpy and sympy needed, about 10 seconds). It prints one line per claim and runs four negative controls. The saved output is `check_output.txt`. A PASS line covers what the program tests. The theorem itself rests on the written proof.

## The assignment

The iterate assigned to $c_N$ is the critical point at which the Fadell-Rabinowitz index of the sublevels jumps from $N-1$ to $N$. This is the one with nonzero critical module, and it is unique. Definition 0.4 of Long and Zhu lists only two numerical properties (the level and the index interval). A second, degenerate orbit with zero critical module and exactly the same action could share these numbers. The min-max principle does not select such an orbit. We do not prove that it cannot exist (Remark 6.3 in `proof.md`).

## Closest earlier results

- Public issue #16056 (on problem PC-11361): for dynamically convex flows with finitely many prime orbits on the standard contact sphere, at least $r$ primes are strongly nondegenerate and irrationally elliptic, where $r$ is the rational rank of the reciprocal periods. Degeneracy is allowed. It uses local symplectic homology.
- Cineli, Ginzburg, Gurel, arXiv:2611.17542, Theorem D: at least two nondegenerate irrationally elliptic orbits for smooth dynamically convex flows. The idea of comparing the two sides of a recurrence event is there.
- Li, Liu, Wang, arXiv:2510.06597, Theorem 1.8 and Section 5.2: the endpoint argument for star-shaped domains.
- Cineli, Ginzburg, Gurel, arXiv:2410.13093, Theorems C and E: the one-dimensional filtered homology and the degree bijection, for smooth hypersurfaces. The order of the argument for Proposition 9 (bounded bars, Smith inequality, recurrence) follows that paper.

New here: the statement for the Long-Zhu orbit $x_{j(1)}$ and every direction $a$, the whole argument for $C^2$ convex hypersurfaces with the classical dual action in place of symplectic homology, and a short count that gives $\delta=n-c$ and $c\ge n$.

## What stays open

- Whether all closed characteristics are irrationally elliptic (Conjecture 2 in arXiv:2603.12656).
- Whether extra orbits with zero critical module can exist.
- The $C^2$ star-shaped dynamically convex case. The proof uses convexity through the dual action.
E
cat > sources.md <<'E'
# Sources opened
- https://arxiv.org/abs/2603.12656 (L. Liu, Y. Ou). Poses Assumption A in Remark 1.4. Iteration formula (2.3), Theorems 2.1, 2.2, 2.4, 3.6, 1.5.
- https://arxiv.org/abs/math/0109116 (Y. Long, C. Zhu). Dual functional, Lemmas 1.1 to 1.3, Corollary 1.2, Theorem 1.5, Definition 0.4, Lemma 3.1, Definition 6.2, Theorems 6.5 and 6.7.
- https://arxiv.org/abs/2410.13093 (E. Cineli, V. Ginzburg, B. Gurel). Remark 1.1, Theorem C, Corollary D, Theorem E, Theorem 3.3, Proposition 4.8, Lemma 4.4. Smooth case of the sphere statement and the bijection.
- https://arxiv.org/abs/2611.17542 (E. Cineli, V. Ginzburg, B. Gurel). Theorem D and its proof in Section 2.2.
- https://arxiv.org/abs/2510.06597 (X. Li, H. Liu, W. Wang). Theorem 1.8 and Section 5.2.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/16056 (gitchw). Issue text. Closest public submission, on problem PC-11361.
- https://arxiv.org/abs/2612.21436. Abstract and introduction. A C^2 convex hypersurface in R^4 without elliptic orbits, so finiteness matters.
- https://arxiv.org/abs/2607.15546. Abstract and introduction. Related stability results for star-shaped hypersurfaces.
- https://arxiv.org/abs/math/0701608 (W. Wang, X. Hu, Y. Long). Abstract and section headings only. Not used in the proof.
E
cat >> log.md <<E
- 2027-01-01 08:16 UTC: Wrote down a complete proof route. The dual action with quadratic growth has a finite-dimensional reduction on a sphere. Concatenation of loops gives the null-homotopy, the Smith inequality for Z_2 and one recurrence event give the sphere statement in class C^2.
- 2027-01-01 08:19 UTC: First run of the checking program. All identities hold.
- 2027-01-01 08:20 UTC: Second search for earlier work (citing papers, theses, personal pages, public issues). Closest: public issue #16056 and arXiv:2611.17542, Theorem D, both by symplectic homology. Nothing found for class C^2 or for every direction a.
- 2027-01-01 08:22 UTC: Noticed that the normal form used in the literature is a homotopy normal form, not a conjugation. Added Step 4 of Section 6, which proves the conjugation.
- 2027-01-01 08:22 UTC: Tried to exclude extra orbits with zero critical module on the same level. No argument found. Stated openly in Remark 6.3.
- $(date -u +'%Y-%m-%d %H:%M UTC'): Went through the proof line by line, final run of the program, public issue search again (no issue on this problem).
E
python3 -I - <<'E'
import json,re
t="Yes: Assumption A holds, the leading index-jump orbit is irrationally elliptic (C^2 convex, all n>=3)"
print(len(t))
r={
[setup field],"claim":"full solution","title":t,
"open_part":"The whole question: Assumption A of Liu and Ou (arXiv:2603.12656, Remark 1.4), for every direction a in A(v), every n>=3 and every C^2 convex hypersurface with finitely many prime closed characteristics, with no nondegeneracy assumption.",
"builds_on":"None",
"result":"Let $\\Sigma\\subset\\mathbb R^{2n}$, $n\\ge3$, be a compact $C^2$ hypersurface with positive definite second fundamental form and finitely many prime closed characteristics. For every $a\\in A(v)$ the orbit $x_{j(1)}$ whose iterate realises the min-max level $c_N$ is irrationally elliptic: its monodromy is symplectically conjugate to $N_1(1,1)$ plus $n-1$ plane rotations with angles irrational in units of $2\\pi$. The proof shows that every sublevel of the dual action is a rational homology sphere, so each level $c_k$ carries exactly one iterate with a nonzero equivariant critical module, in degree $2k-2$. Counting levels on both sides of a time at which all orbits almost return gives $\\delta=n-c$ for $x_{j(1)}$ and $c\\ge n$ from the orbit of least action, where $\\delta\\ge0$ counts the degenerate blocks and $c$ the visible orbits. So $\\delta=0$ and no degenerate block survives. As a consequence such a hypersurface has at least $n$ prime closed characteristics, and at least two of them are irrationally elliptic. The iterate assigned to $c_N$ is the critical point at which the Fadell-Rabinowitz index jumps, that is the unique one with nonzero critical module.",
"checker_note":"The theorem rests on the written proof. The program checks its index arithmetic exactly (enumeration for n<=6, 3300 random normal forms, ellipsoids with n=3,4,5), the concatenation identity symbolically, and the second variation lemma in floating point, with four negative controls.",
"sources":[
"L. Liu, Y. Ou, arXiv:2603.12656, https://arxiv.org/abs/2603.12656, Assumption A (Remark 1.4), Theorems 2.1, 2.2, 2.4, 3.6, 1.5",
"Y. Long, C. Zhu, arXiv:math/0109116, https://arxiv.org/abs/math/0109116, dual functional, Lemmas 1.1 to 1.3, Definition 0.4, Lemma 3.1, Theorems 6.5 and 6.7",
"E. Cineli, V. Ginzburg, B. Gurel, arXiv:2410.13093, https://arxiv.org/abs/2410.13093, Theorems C and E, Remark 1.1 (smooth case of the sphere statement)",
"E. Cineli, V. Ginzburg, B. Gurel, arXiv:2611.17542, https://arxiv.org/abs/2611.17542, Theorem D and its proof",
"X. Li, H. Liu, W. Wang, arXiv:2510.06597, https://arxiv.org/abs/2510.06597, Theorem 1.8 and Section 5.2",
"Public issue #16056 (PC-11361), https://github.com/OpenRSI-Foundation/physics-commons/issues/16056, issue text, closest public submission",
"arXiv:2612.21436, https://arxiv.org/abs/2612.21436, abstract and introduction, shows that finiteness matters",
"arXiv:2607.15546, https://arxiv.org/abs/2607.15546, abstract and introduction, related stability results"],
"software":"Python 3.12.9, numpy 2.3.4, sympy 1.14.0",
"notes":[
"Method: dual action with a finite-dimensional reduction, concatenation of loops, Smith inequality for Z_2, recurrence of all orbits, and a two-sided count of min-max levels.",
"Hypotheses: C^2, positive definite second fundamental form, finitely many prime closed characteristics. The Long-Zhu index theorem and Long's iteration formula are used as published.",
"Assignment: the carrier of c_N is the iterate with nonzero critical module. An extra degenerate orbit with zero critical module and exactly the same action, which would satisfy only the numerical conditions of Long and Zhu, Definition 0.4, is not selected by the min-max level. We do not prove that it cannot exist.",
"Closest earlier results: public issue #16056 (several irrationally elliptic primes for dynamically convex flows, degeneracy allowed) and arXiv:2611.17542, Theorem D (at least two such orbits, smooth flows). Both use symplectic homology.",
"New beyond them: the statement for the orbit x_{j(1)} and every direction a, the class C^2, a proof by the classical dual action, and the count delta=n-c, c>=n.",
"Open: whether all closed characteristics are irrationally elliptic, and the C^2 star-shaped dynamically convex case."],
[setup field]}
json.dump(r,open("summary.json","w"),indent=1)
for f in ("README.md","proof.md","sources.md","log.md","summary.json","check_output.txt"):
    s=open(f).read(); print(f,len(s),"semicolons",s.count(";"),[w for w in("notes_plan.md","notes_statement.md","notes_literature.md","list_issues.py","[setup file]","notes.md") if w in s])
E
echo "08:26 self-review done line by line, deliverables written, see out/log.md. Checklist: no stored decimals (exact arithmetic), claim 5 is floating and labelled so." >> ../notes.md
ls; rm -rf ../dl/issue16056; date -u
````

### TOOL RESULT  2027-01-01T08:25:37

````
101
README.md 5010 semicolons 0 []
proof.md 38684 semicolons 0 []
sources.md 1288 semicolons 0 []
log.md 1409 semicolons 0 []
summary.json 4322 semicolons 0 []
check_output.txt 1739 semicolons 0 []
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Fri Jan  1 08:25:37 UTC 2027
````

## ASSISTANT  2027-01-01T08:25:43

Done.

## USER  2027-01-01T08:39:51

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T08:39:54

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; cut -c1-3500 notes_review.md | head -150; python3 -I /TOOLS/list_issues.py PC-1607 | head
````

### TOOL RESULT  2027-01-01T08:39:55

````
Fri Jan  1 08:39:55 UTC 2027
.:
total 168
drwxrwxr-x    7 user user  4096 Jan  1 08:39 .
drwxrwxr-x 2002 user user 69632 Jan  1 08:38 ..
-rw-rw-r--    1 user user  6495 Jan  1 08:11 notes_statement.md
-rw-rw-r--    1 user user  3567 Jan  1 08:12 code_search.md
drwxrwxr-x    2 user user  4096 Jan  1 08:25 dl
drwxrwxr-x    2 user user  4096 Jan  1 08:06 input
-rw-rw-r--    1 user user  1347 Jan  1 08:25 notes.md
drwxrwxr-x    2 user user  4096 Jan  1 08:25 out
-rw-rw-r--    1 user user  4024 Jan  1 08:11 notes_plan.md
-rw-rw-r--    1 user user  6035 Jan  1 08:19 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 08:09 probe
-rw-rw-r--    1 user user  9203 Jan  1 08:39 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 08:09 runs
-rw-rw-r--    1 user user     0 Jan  1 08:39 setup_record.json.lock

out:
total 96
drwxrwxr-x 2 user user  4096 Jan  1 08:25 .
drwxrwxr-x 7 user user  4096 Jan  1 08:39 ..
-rw-rw-r-- 1 user user  5010 Jan  1 08:25 README.md
-rw-rw-r-- 1 user user  1739 Jan  1 08:24 check_output.txt
-rw-rw-r-- 1 user user  1409 Jan  1 08:25 log.md
-rw-rw-r-- 1 user user 38687 Jan  1 08:24 proof.md
-rw-rw-r-- 1 user user  4322 Jan  1 08:25 summary.json
-rw-rw-r-- 1 user user  1288 Jan  1 08:25 sources.md
-rw-rw-r-- 1 user user 17279 Jan  1 08:24 verify.py
  53 1579 9203 notes_review.md
[setup line removed]
Closest earlier result: Public issue #16056 (PC-11361, opened 2026-12-31): smooth dynamically convex finite flows on the contact sphere, degeneracy allowed, at least r primes strongly nondegenerate and irrationally elliptic. Next: arXiv:2611.17542 Theorem D (two such orbits, smooth) and arXiv:2410.13093 Theorem C (one-dimensional filtered homology, smooth). Nothing public for class C^2 or for the Long-Zhu orbit x_{j(1)} and every a.
[setup line removed]

# Review report PC-1607 (2027-01-01, 08:25 to 08:40 UTC)

## Does it settle the whole question? Part by part

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| n >= 3 | settled | Theorem A is stated and proved for n >= 2 (proof.md section 0, Remark 6.2) |
| Sigma compact C^2, positive definite second fundamental form, 0 inside | settled, not narrowed to smooth | Sections 1, 3, 4 work with the classical dual action in class C^2 |
| finitely many prime closed characteristics | same hypothesis | used for isolated circles, recurrence, strict growth of c_k |
| H = j^alpha, 1 < alpha < 2, Long-Zhu visible orbits, FR min-max levels c_k | settled | Lemma 1 and (1.3) carry index, nullity and the levels from f (H_alpha) to psi = G/A |
| vector v as in Liu-Ou (2.9), V, A(v), vertex chi(a), tuple (N, m_1..m_q) | settled for every a in A(v) | Section 6 Step 1. Tuples with epsilon, delta small and N large (as the common index jump theorem is always used) |
| x_{j(1)}^{2m_{j(1)}} assigned to c_N, 2N-2+n in [i, i+nu-1] | settled for the carrier (nonzero critical module), see problem 1 | Theorem B, Step 1 |
| x_{j(1)} i
[... 7100 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:40:05

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2410.13673 | cut -c1-1800 | head -40; $P 2410.13673 --grep "Theorem 1|Clarke|smooth" | cut -c1-700 | head -40; sed -n '385,425p' /PAPERS/2410.13093.txt | cut -c1-500; grep -n "13673" out/* /PAPERS/2410.13093.txt | head
````

### TOOL RESULT  2027-01-01T08:40:05

````
cache file: /PAPERS/2410.13673.txt (5997 lines)
# Positive ($S^1$-equivariant) symplectic homology of convex domains, higher capacities, and Clarke's duality

arXiv:2410.13673 (fetched 2027-01-01)

## Abstract

We prove that the filtered positive ($S^1$-equivariant) symplectic homology of a convex domain is naturally isomorphic to the filtered singular ($S^1$-equivariant) homology induced by Clarke's dual functional associated with the convex domain. As a result, we prove that the Gutt-Hutchings capacities coincide with the spectral invariants introduced by Ekeland-Hofer for convex domains. From this identification, it follows that Besse convex domains can be characterized by their Gutt-Hutchings capacities, which implies that the interiors of Besse-type convex domains encode information about the Reeb flow on their boundaries. Moreover, as a corollary of the aforementioned isomorphism, we deduce that the barcode entropy associated with the singular homology induced by Clarke's dual functional provides a lower bound for the topological entropy of the Reeb flow on the boundary of a convex domain in $\mathbb{R}^{2n}$. In particular, this barcode entropy coincides with the topological entropy for convex domains in $\mathbb{R}^4$.

Full text source: arxiv html

section headings:
   11: # Positive ($S^{1}$-equivariant) symplectic homology of convex domains, higher capacities, and Clarke’s duality
   20: ###### Abstract.
   24: ## Introduction
  187: ###### Theorem A .
  195: ###### Remark .
  211: ###### Corollary B.1 .
  215: ###### Corollary B.2 .
  231: ###### Corollary B.3 .
  297: ###### Theorem C.1 .
  369: ###### Theorem C.2 .
  451: ###### Corollary D .
  523: ## 1  Floer complex of a Hamiltonian
  573: ###### Remark 1.1 .
  604: ###### Remark 1.2 .
  623: ###### Remark 1.3 .
  752: ###### Remark 1.4 .
  840: ###### Remark 1.5 .
  848: ###### Proposition 1.6 .
  860: ###### Proposition 1.7 .
  870: ###### Proof.
  912: ###### Lemma 1.8 .
  924: ###### Proof.
 1032: ## 2  Morse complex of the dual action functional
 1132: ###### Remark 2.1 .
 1144: ###### Remark 2.2 .
 1154: ###### Remark 2.3 .
 1248: ###### Lemma 2.4 .
 1258: ###### Proof.
results of the paper.

###### Theorem A (Multiplicity) .

Assume that the Reeb flow on the boundary $M^{2n-1}\subset{\mathbb{R}}^{2n}$
of a star-shaped domain is dynamically convex and has finitely many
prime closed orbits, i.e., the flow is a Reeb pseudo-rotation.

(M1)

Then the flow has at least $n$ prime
closed orbits.

(M2)

If, in addition, the flow is
non-degenerate, it has exactly $n$ non-alternating prime closed
orbits, and all orbits have parity $n+1$ .

As a consequence, the Reeb flow on the boundary of a star-shaped
domain has at least $n$ prime closed orbits whenever the flow is
dynamically convex.

This theorem is proved in Section 4.1 , where in fact we
establish a more precise result (Theorem 4.1 )
identifying $n$ prime orbits meeting a certain visibility
criterion. The key new point of Theorem A is, of course,
(M1) , establishing Ekeland’s conjecture and improving previously
known multiplicity lower bounds by roughly a factor of two. As we have
already mentioned, the existence of at least $n$ non-alternating
orbits for non-degenerate dynamically convex Reeb flows is well-known;
see [ GK , LZ ] . The new part in (M2) , essential for the
proof of Theorem B , is that in this case the number of
non-alternating closed prime orbits is exactly $n$ and the remaining
prime orbits, if they exist, must all be alternating.

Our second main result establishes a particular case of the contact
HZ-conjecture.

###### Theorem B (HZ-conjecture) .
````

### TOOL CALL Bash  2027-01-01T08:40:06

````
command:
cd /WORK; grep -n "Theorem A\.\|Lemma 8 (iteration)\|As in Lemma 3\|Remark 6.3\|small enough\|<2\$ for small\|This iterate is called\|^So Assumption A\|The variational assignment\|Proof of the Corollary" out/proof.md | cut -c1-330; cat out/log.md | tail -3 | cut -c1-200
````

### TOOL RESULT  2027-01-01T08:40:07

````
27:**Min-max levels and the assignment.** Let $c_k=\inf\{c<0:\operatorname{ind}[f]_c\ge k\}$, where $\operatorname{ind}$ is the rational Fadell-Rabinowitz index. For an iterate $x^m$ let $CH_*(x^m)$ be the $S^1$-equivariant critical module of its critical circle with rational coefficients (Section 3). Call $x^m$ *visible* if $CH
29:**Theorem A.** Let $a\in A(v)$ and let $(N,m_1,\dots,m_q)$ be a tuple of [LO], Theorem 2.4, with $\epsilon,\delta$ small enough and $N$ large enough. Then the carrier of $c_N$ is $x^{2m}$ with $x=x_{j(1)}$, $m=m_{j(1)}$, and $x$ is irrationally elliptic: $\gamma_x(\tau)$ is symplectically conjugate to $N_1(1,1)\diamond R(\the
31:So Assumption A of [LO] holds for every $n\ge3$, for every direction $a$, for $C^2$ hypersurfaces, with no nondegeneracy assumption.
131:**Lemma 8 (iteration).** Let $k\ge1$ and $g=\gcd(k,P_x)$. Then $\nu(x,k)=\nu(x,g)$ and $CH_{*+i(x,k)}(x^k)\cong CH_{*+i(x,g)}(x^g)$. So $\gcd(k,P_x)=\gcd(k',P_x)$ implies that $x^k$ and $x^{k'}$ have the same module up to the shift by $i(x,k')-i(x,k)$.
133:*Proof.* $\nu(x,k)$ depends only on which roots of unity $\lambda$ in the spectrum satisfy $\lambda^k=1$. The order of $\lambda$ divides $P_x$, so $\lambda^k=1$ iff $\lambda^g=1$. This gives the first claim. Let $e=k/g$. As in Lemma 3, $F_{et}(w(e\,\cdot))=F_t(w)$. So on the fixed set of $\mathbb Z_e\subset S^1$ the function
145:By Lemma 4 and Lemma 5(b), $q\le\mathrm{top}(y_i,2M_i)+1-n\le d_i-1$. By Lemma 4 and Lemma 5(a), $q+1\ge i(y_j,2M_j+1)-n\ge d_j$. So $d_j\le q+1\le d_i$. On the other hand $|i(y,m)-mD_y|\le 2n$ by (0.2) and (0.4), so $q=kD_i+O(1)=TD_i/a_i+O(1)$ and $q+1=TD_j/a_j+O(1)$, with constants that do not depend on $T$ or $\eta\le1$. 
176:*Step 1: the carrier of $c_N$ is one of the $x_j^{2m_j}$, and its normal form.* Let $a\in A(v)$ and let $(N,m_1,\dots,m_q)$ be a tuple as in (E4). So $m_j\theta/\pi$ is within $\delta$ of $\mathbb Z$ for all multipliers $e^{i\theta}$ on the unit circle and integral if $\theta/\pi$ is rational, and $m_j=([N/(M_0D_j)]+\chi_j)M
188:*Step 4: from the normal form to a conjugation.* By (E2), $\gamma_x(\tau)$ is conjugate to $N_1(1,1)\diamond M'$ with $M'\in\mathrm{Sp}(2n-2)$. By (E3) the numbers $\dim_{\mathbb C}\ker(\gamma_x(\tau)-\lambda)$, $\lambda\in\mathbb U$, are those of the normal form. At $\lambda=1$ this is $1$, so $1\notin\sigma(M')$. For $\lam
190:**Proof of the Corollary.** $c=n$ orbits $y_j$ have a visible iterate $y_j^{2M_j}$, so $Q\ge n$. Next, by (6.1) and $r=n-1\ge1$, all $\tau_l$ of $x^{2m}$ are positive, so $2mD_x=2N+2\sum\tau_l>2N$. If $\chi_{j(1)}(a)=0$ then $m\le N/D_x$, a contradiction. So $\chi_{j(1)}(a)=1$, that is, the coordinate of $a$ at $1/D_{x_{j(1)
196:**Remark 6.3 (the numerical reading of the assignment).** Definition 0.4 of [LZ] calls $x^m$ visible at $k$ when $f=c_k$ and $i\le2k-2+n\le\mathrm{top}$. It does not mention critical modules. By Theorem B the carrier has these two properties, so it is a legitimate value of the map $p$. Suppose another iterate $z^{2m'}$ on th
- 2027-01-01 08:22 UTC: Noticed that the normal form used in the literature is a homotopy normal form, not a conjugation. Added Step 4 of Section 6, which proves the conjugation.
- 2027-01-01 08:22 UTC: Tried to exclude extra orbits with zero critical module on the same level. No argument found. Stated openly in Remark 6.3.
- 2027-01-01 08:25 UTC: Went through the proof line by line, final run of the program, public issue search again (no issue on this problem).
````

### TOOL CALL Bash  2027-01-01T08:40:30

````
command:
cd /WORK; sed -n '150,200p' /PAPERS/2410.13673.txt | cut -c1-900 | grep -v '^$'; sed -n '24,40p' /PAPERS/2410.13673.txt | cut -c1-500
grep -n "So the difference quotients of\|It is Lipschitz with\|It is continuous into\|By the choice of finitely many\|Moreover \$k_{b'}" out/proof.md | cut -c1-120; grep -n "irr_ell\|sols\|^text\|1: \"exact" out/verify.py
````

### TOOL RESULT  2027-01-01T08:40:30

````
Spectral invariants
Let $C\subset\mathbb{R}^{2n}$ be a bounded convex domain, i.e., the closure of a bounded open convex set. The $k$-th spectral invariant is defined as
$s_{k}(C;\mathbb{F})=\inf\{L>0\mid\operatorname{ind}_{\operatorname{FR}}(\{\Psi_{C_{0}}<L\};\mathbb{F})\geq k\},\quad k\geq 1,$
where $C_{0}$ is any translation of $C$ whose interior contains the origin.
Let $C_{0}$ and $C_{0}^{\prime}$ be two bounded convex domains whose interiors contain the origin. If there exists a symplectic isotopy $\Phi_{t}:\mathbb{R}^{2n}\to\mathbb{R}^{2n}$ from $C_{0}$ to $C_{0}^{\prime}$, which preserves convexity and keeps the origin inside the interior of the convex sets (i.e., $\Phi_{0}=\text{id}$, $\Phi_{1}(C_{0})=C_{0}^{\prime}$, and $\Phi_{t}(C)$ is convex with $0\in\Phi_{t}(C)$ for every $t\in[0,1]$), one can show that for every $k\in\mathbb{N}$, it holds that
$\inf\{L>0\mid\operatorname{ind}_{\operatorname{FR}}(\{\Psi_{C_{0}}<L\};\mathbb{F})\geq k\}=\inf\{L>0\mid\operatorname{ind}_{\operatorname{FR}}(\{\Psi_{C_{0}^{\prime}}<L\};\mathbb{F})\geq k\}.$
In particular, this holds for translations, and therefore the sequence of numbers $(s_{k}(C;\mathbb{F}))_{k\in\mathbb{N}}$ is well-defined.
The first spectral invariant is the minimum of the spectrum of $\partial C$, while the others also belong to the spectrum. Moreover, they are continuous with respect to the Hausdorff metric, that is, for any sequence of bounded convex domains $C_{i}$ Hausdorff-converging to a bounded convex domain $C$, it holds that $s_{k}(C_{i})\to s_{k}(C)$. For proofs of these properties, see [ EH87 ] . Furthermore, as we will see, this sequence is also invariant under symplectomorphisms of the interiors.
In the referenced work, these invariants were first used to establish multiplicity results for periodic trajectories of convex energy surfaces. Recently, it has been shown in [ GGM21 ] that these invariants characterize strongly convex Besse domains and strongly convex Zoll domains as a particular case. Moreover, in [ MR23 ] , the functional $\Psi_{C}$ was used to explore the structure of strongly convex Besse domains.
Gutt-Hutchings capacities
Building on the works of Cieliebak, Floer, and Hofer [ FH94 , CFH95 ] , Viterbo developed (positive) symplectic homology in [ Vit99 ] . The $S^{1}$-equivariant version of this homology was also originally defined by Viterbo in the same paper. Following a suggestion by Seidel in [ Sei08 ] , Bourgeois and Oancea introduced an alternative definition using family Floer homology in [ BO17 ] . Using positive $S^{1}$-equivariant symplectic homology, Gutt and Hutchings in [ GH18 ] introduced a sequence of symplectic capacities denoted by $c_{k}^{GH}$.
We will not define positive ($S^{1}$-equivariant) symplectic homology here and refer the reader to [ BO17 ] for various definitions and to [ GH18 ] for the properties of positive $S^{1}$-equivariant symplectic homology and the definition of $c_{k}^{GH}$ in the Liouville setting.
If $W\subset\mathbb{R}^{2n}$ is a nice star-shaped domain (i.e., the closure of a bounded open star-shaped set with a smooth boundary such that $\partial W$ is transverse to the radial vector field), then $(W,\lambda_{0})$ is a Liouville domain.
According to [ GH18 , Remark 4.8] , in this case we have
$c_{k}^{GH}(W;\mathbb{F})=\inf\{L>0\mid i_{L}^{S^{1},+}\neq 0\},$
where
$i_{L}^{S^{1},+}:\operatorname{S}\operatorname{H}^{S^{1},+,<L}_{n-1+2k}(W;\mathbb{F})\to\operatorname{S}\operatorname{H}^{S^{1},+}_{n-1+2k}(W;\mathbb{F}).$
Here, $\operatorname{S}\operatorname{H}^{S^{1},+,<L}_{n-1+2k}(W;\mathbb{F})$ denotes the filtered positive $S^{1}$-equivariant homology, while the group $\operatorname{S}\operatorname{H}^{S^{1},+}_{n-1+2k}(W;\mathbb{F})$ is the full positive $S^{1}$-equivariant homology. The map $i_{L}^{S^{1},+}$ refers to the inclusion map. These capacities are extended continuously to bounded star-shaped domains that are not nice. In order to keep the exposition simple, all results in this paper 
[... 2505 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:40:33

````
command:
cd /WORK; sed -n '285,400p' /PAPERS/2410.13673.txt | cut -c1-700 | grep -v '^$' | head -60; sed -n '55p;69p;125p;133p;156p;176p;196p' out/proof.md
````

### TOOL RESULT  2027-01-01T08:40:33

````
the inclusion in positive symplectic homology, and by
$i^{S^{1},+}_{L_{2},L_{1}}:\operatorname{S}\operatorname{H}^{S^{1},+,<L_{1}}_{*}(C)\to\operatorname{S}\operatorname{H}^{S^{1},+,<L_{2}}_{*}(C)$
the inclusion in positive $S^{1}$-equivariant homology. On the other hand,
$i^{C}_{L_{2},L_{1}}:\{\Psi_{C}<L_{1}\}\to\{\Psi_{C}<L_{2}\}$
denotes the inclusion of sets.
We say that $C\subset\mathbb{R}^{2n}$ is non-degenerate if all closed Reeb orbits on the boundary are transversely non-degenerate.
###### Theorem C.1 .
Let $C$ be a non-degenerate, strongly convex domain whose interior contains the origin. For every $L\in\mathbb{R}\setminus\sigma(\partial C)$ there exists an isomorphism
$D_{L}:\operatorname{H}_{*}(\{\Psi_{C}<L\})\to\operatorname{S}\operatorname{H}^{+,<L}_{*+n+1}(C).$
Moreover, this isomorphism is natural, that is, for every $L_{1}<L_{2}$ not in the spectrum of $\partial C$, the following diagram commutes:
$\hbox to183.46pt{\vbox to57.09pt{\pgfpicture\makeatletter\hbox{\hskip 91.72968pt\lower-27.43169pt\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#000000} \lxSVG@begingroup@{fill=#000000} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.4pt} \lx@inpgf@ignorespaces\nullfont\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} {}{}{}{{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{{}}{{}}{{}}{{}}}{{{\lx@inpgf@ignorespaces}}}{{}{}{{
{}{}}}{
{}{}}
{{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}}
{\lx@inpgf@ignorespaces
}{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{-91.72968pt}{-21.27196pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 -126.93 -29.43)} \pgfsys@hbox{58}\lxSVG@closescope }}}{{{\lx@inpgf@ignorespaces{}}}{{}}{{}}{{}}{{}}}}
\lxSVG@closescope }}}
{}{
{}{}{}}{}{
{}{}{}}
{{{{{}}{
{}{}}{}{}{{}{}}}}}{}{{{{{}}{
{}{}}{}{}{{}{}}}}}{{}}{}{}{}{}{}{{{}{}}}{}{{\lx@inpgf@ignorespaces}}{}{}{}{{{}{}}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.39998pt} \lx@inpgf@ignorespaces{}{{
{
\lxSVG@setdash{0.0pt}\lx@inpgf@ignorespaces\lxSVG@roundcap\lx@inpgf@ignorespaces\lxSVG@roundjoin\lx@inpgf@ignorespaces{}
{\lx@inpgf@ignorespaces}{}{}
{}{}{}
\lxSVG@stroke}}
}{}{}{{}}{}{}{{}}\lxSVG@stroke\lxSVG@drawpath@unclipped{M -8.58 24.71 L 24.26 24.71}{fill:none} {{}{{}}{}{}{{}}{{{\lx@inpgf@ignorespaces}}}}{{}{{}}{}{}{{}}{{{\lx@inpgf@ignorespaces}}{{{\lx@inpgf@ignorespaces}}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{17.72943pt}{17.8597pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 24.53 24.71)} \lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke-dasharray=none,stroke-dashoffset=0.0pt} \lxSVG@begingroup@{stroke-linecap=round} \lxSVG@begingroup@{stroke-linejoin=round} \lxSVG@drawpath@unclipped{M -2.88 3.32 C -2.35 1.33 -1.18 0.39 0 0 C -1.18 -0.39 -2.35 -1.33 -2.88 -3.32}{fill:none} \lxSVG@closescope \lxSVG@clos
{}{}}}{
{}{}}
{{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}}
{\lx@inpgf@ignorespaces
}{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{-2.10437pt}{22.718pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 -2.91 31.43)} \pgfsys@hbox{58}\lxSVG@closescope }}}
\lxSVG@closescope }}}
\lxSVG@closescope {}{
{}{}{}}{}{
{}{}{}}
{{{{{}}{
{}{}}{}{}{{}{}}}}}{}{{{{{}}{
{}{}}{}{}{{}{}}}}}{{}}{}{}{}{}{}{{{}{}}}{}{{\lx@inpgf@ignorespaces}}{}{}{}{{{}{}}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.39998pt} \lx@inpgf@ignorespaces{}{}{}{}{{}}{}{}{{}}\lxSVG@stroke\lxSVG@drawpath@unclipped{M -67.89 -13.72 L -67.89 11.9}{fill:none} {{}{{}}{}{}{{}}{{{\lx@inpgf@ignorespaces}}}}{{}{{}}{}{}{{}}{{{\lx@inpgf@ignorespaces}}{{{\lx@inpgf@ignorespaces}}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{0.0}{1.0}{-1.0}{0.0}{-49.0667pt
[... 8453 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:41:24

````
command:
cd /WORK; sed -n '366,380p' /PAPERS/2410.13673.txt | cut -c1-400 | grep -v lxSVG
cat > /tmp/fix1607.py <<'E'
import sys
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:70]); return s.replace(a,b)
p=sys.argv[1]+"/proof.md"; s=open(p).read()
# problem 1: convention in headline
s=rep(s,"# The leading common-index-jump orbit is irrationally elliptic","# The orbit that carries the min-max level $c_N$ is irrationally elliptic")
s=rep(s,"So Assumption A of [LO] holds for every $n\\ge3$, for every direction $a$, for $C^2$ hypersurfaces, with no nondegeneracy assumption.",
"So Assumption A of [LO] holds for the orbit $x_{j(1)}$ that carries the min-max level $c_N$, for every $n\\ge3$, for every direction $a$, for $C^2$ hypersurfaces, with no nondegeneracy assumption.")
# problem 2: thresholds
s=rep(s,"with $\\epsilon,\\delta$ small enough and $N$ large enough. Then","with $\\epsilon,\\delta$ small enough and $N$ large enough, as specified next. Then")
s=rep(s,"So Assumption A of [LO] holds for the orbit",r"""**Thresholds.** Let $x_1,\dots,x_q$ be the infinitely variationally visible orbits and let $M_0$ be the fixed integer $M$ in $m_j=([N/(M_0D_j)]+\chi_j)M_0$ of [LO]. It is enough that

- (T1) $2M_0D_j\epsilon+2n\delta<2$ for $j=1,\dots,q$,
- (T2) $\delta<\frac12$, and $\delta$ is smaller than the distance of $\frac{\theta}{2\pi}$ to $\mathbb Z$ for every rotation angle $\theta$ in the normal forms of $x_1,\dots,x_q$,
- (T3) $N>K$ and $m_j\ge1$ for all $j$, where $K$ is such that every level $c_k$ with $k>K$ is carried by an orbit that carries infinitely many levels. Such a $K$ exists because there are finitely many prime orbits.

These conditions depend only on $\Sigma$ and $M_0$. For every $a\in A(v)$ there are infinitely many tuples that satisfy them, by [LO], Theorems 2.1 and 2.2.

So Assumption A of [LO] holds for the orbit""")
s=rep(s,"$|d(x_j^{2m_j})-2N|\\le2M_0D_j\\epsilon+2n\\delta<2$ for small $\\epsilon,\\delta$. Both","$|d(x_j^{2m_j})-2N|\\le2M_0D_j\\epsilon+2n\\delta<2$ by (T1). Both")
s=rep(s,"So $2M=2m_j$ is admissible in Lemma 5,","So $2M=2m_j$ is admissible in Lemma 5(a) to (c) by (T2),")
s=rep(s,"For $N$ large the carrier of $c_N$ is an iterate","By (T3) the carrier of $c_N$ is an iterate")
# problem 4: independence of the cut-off
s=rep(s,"**Lemma 7 (range).**",r"""**Independence of the cut-off.** The modules $C_*$, with the action of $\mathbb Z_m$, do not depend on $\mathcal N$. Let $\mathcal N<\mathcal N'$ be two admissible cut-offs, $X_{\mathcal N'}=X_{\mathcal N}\oplus Y_1$, and denote the functions by $\Psi_{\mathcal N}$ and $\Psi_{\mathcal N'}$, extended to cones by homogeneity of degree $0$. By definition $g_t$ for $\mathcal N$ is the minimum over $y_1\in Y_1$ of $g_t(\cdot+y_1)$ for $\mathcal N'$. At a critical circle the Hessian of the second function is positive definite along $Y_1$, as $F_t$ is uniformly convex along $Y\supset Y_1$. Take a slice $\mathcal D$ for $\Psi_{\mathcal N}$ and use the slice $\{x+y_1:x\in\mathcal D,\ |y_1-y_1(x_0)|\text{ small}\}$ for $\Psi_{\mathcal N'}$, where $x_0$ is the centre of $\mathcal D$ and $y_1(x)$ is the minimiser. (Radial projection to the unit sphere is an equivariant diffeomorphism onto a slice there, and $\Psi_{\mathcal N'}$ is invariant under it.) In the coordinates $(x,b)$ with $b=y_1-y_1(x)$ the function $\Psi_{\mathcal N'}$ equals $\Psi_{\mathcal N}(x)$ at $b=0$, and $b=0$ is critical in the direction $b$ with positive definite second derivative. The deformation in the proof of Lemma 7 below, with $x$ in the role of $a$, gives $C_*(\mathcal N')=C_*(\mathcal N)\otimes H_*(\text{point})=C_*(\mathcal N)$, equivariantly under $\mathbb Z_m$.

**Lemma 7 (range).**""")
s=rep(s,"(with cut-offs $\\mathcal N$ and $\\mathcal N/e$).","(with cut-offs $\\mathcal N$ and $\\mathcal N/e$, where $e$ divides $\\mathcal N$ and $\\mathcal N/e$ is admissible for $x^g$). By the independence of the cut-off this is the module of $x^g$ for any admissible cut-off.")
# problem 6: routine analytic steps in full
s=rep(s,"So the difference quotients of $y_t(x)$ solve uniformly coercive linear equations on $Y$ with coefficients converging in operator norm. So $y_t(x)$ is $C^1$ in $(t,x)$ with values in $L^2$, and its derivative is the one given by the quadratic form",
r"""Write $\kappa=(t,x)$, $\kappa'=(t',x')$, $y=y_t(x)$, $y'=y_{t'}(x')$, $u'=x'+y'$. Subtracting the two minimality conditions and testing with $\zeta\in Y$ gives
$$Q^B(y'-y,\zeta)=-Q^B(x'-x,\zeta)+(t'-t)\int(-J\zeta)\cdot\Pi u',\qquad Q^B(\eta,\zeta):=\int(-J\zeta)\cdot B(-J\eta)-t\int(-J\zeta)\cdot\Pi\eta .$$
Since $B\ge\frac{c_0}2$, the form $Q^B$ is coercive on $Y$ with a constant independent of $\kappa,\kappa'$ (this is the choice of $\mathcal N$). As $\kappa'\to\kappa$, $Q^B$ converges in operator norm to the form $Q_0$ below and $\Pi u'\to\Pi u$. So $y'-y=\Lambda_\kappa(\kappa'-\kappa)+o(|\kappa'-\kappa|)$, where the linear map $\Lambda_\kappa$ is obtained by solving the limit equation on $Y$ (Lax-Milgram). $\Lambda_\kappa$ depends continuously on $\kappa$, because $Q_0$ does. So $y_t(x)$ is $C^1$ in $(t,x)$ with values in $L^2$. The quadratic form is""")
s=rep(s,"It is Lipschitz with $h(-J\\tilde x')\\le l$ almost everywhere, and since the $h$-length is invariant, $h(-J\\tilde x')=l$ almost everywhere.",
"The $h$-length $\\int h(-Jx')$ over an arc does not depend on the parametrisation, so the $h$-length of $\\tilde x$ over an interval is $l$ times its length, and $\\tilde x$ is Lipschitz. The chain rule $x'(s)=\\tilde x'(\\sigma(s))\\sigma'(s)$ and $h(-Jx'(s))=l\\sigma'(s)$ give $h(-J\\tilde x'(\\sigma(s)))=l$ for almost every $s$ with $\\sigma'(s)>0$. The map $\\sigma$ sends the set $\\{\\sigma'=0\\}$ to a null set, so $h(-J\\tilde x')=l$ almost everywhere.")
s=rep(s,"if $u_i\\to u$ in $L^2$ then $\\sigma_i\\to\\sigma$ and $x_i\\to x$ uniformly, so $\\tilde x_i\\to\\tilde x$ uniformly with a common Lipschitz constant.",
"let $u_i\\to u$ in $L^2$. Then $h(-Ju_i)\\to h(-Ju)$ in $L^1$, so $l_i\\to l>0$, $\\sigma_i\\to\\sigma$ uniformly, and $x_i\\to x$ uniformly. The $\\tilde x_i$ have a common Lipschitz constant $C$. So $|\\tilde x_i(\\sigma_i(s))-\\tilde x(\\sigma_i(s))|\\le|x_i(s)-x(s)|+|\\tilde x(\\sigma(s))-\\tilde x(\\sigma_i(s))|\\le\\|x_i-x\\|_\\infty+C\\|\\sigma_i-\\sigma\\|_\\infty$, and $\\sigma_i$ is onto modulo $1$, so $\\tilde x_i\\to\\tilde x$ uniformly.")
s=rep(s,"Uniform convexity of $G$ gives strong convergence in $L^2$,","Uniform convexity gives $G(\\tilde x_i')\\ge G(\\tilde x')+G'(\\tilde x')(\\tilde x_i'-\\tilde x')+\\frac{c_0}4\\|\\tilde x_i'-\\tilde x'\\|^2$, and the linear term tends to $0$. So $\\tilde x_i'\\to\\tilde x'$ strongly in $L^2$,")
s=rep(s,"By the choice of finitely many orbits all critical circles are isolated, and standard deformation along the gradient of $\\Psi$ gives, for regular",
r"""There are finitely many prime orbits, so all critical circles are isolated.

**Deformations.** $\nabla\Psi$ is locally Lipschitz, so $-\nabla\Psi$ has a unique local flow $\phi_s$. It is $S^1$-equivariant, and it is defined for all $s\ge0$ on the sets $M_b$, because these are compact and forward invariant. If $[b,b']$ has no critical value, $|\nabla\Psi|$ is bounded below on $\Psi^{-1}[b,b']$ and the flow deforms $M_{b'}$ into $M_b$. Now let $c$ be the only critical level in $[b,b']$.

(D1) *Covering.* Let $V$ be a union of disjoint open invariant tubes around the critical circles at level $c$, and $V'\supset\overline V$ a union of larger such tubes. The flow needs at least a fixed decrease $\rho>0$ of $\Psi$ to pass from $V$ to the complement of $V'$. Take $\varepsilon$ with $2\varepsilon<\rho$ and $b<c-\varepsilon<c+\varepsilon<b'$. Outside $V$, $|\nabla\Psi|\ge\mu>0$ on $\Psi^{-1}[c-\varepsilon,c+\varepsilon]$. Put $s_0=1+2\varepsilon/\mu^2$. Let $\mathcal A$ be the set of points of $M_{c+\varepsilon}$ that reach $\{\Psi<c-\varepsilon\}$ and $\mathcal B=\{p\in M_{c+\varepsilon}:\phi_{s_0}(p)\in V'\}$. Both are relatively open and invariant. A point outside $\mathcal A$ stays in $\Psi^{-1}[c-\varepsilon,c+\varepsilon]$, so it enters $V$ before time $s_0$ and cannot leave $V'$ afterwards. So it is in $\mathcal B$, and $M_{c+\varepsilon}=\mathcal A\cup\mathcal B$. The flow deforms $\mathcal A$ into $M_{c-\varepsilon}$ (stop at the level $c-\varepsilon$, the hitting time is continuous since this level is regular), and $\phi_s$, $0\le s\le s_0$, deforms $\mathcal B$ into $V'$.

(D2) *Local homology.* By the second deformation theorem for an isolated critical level with isolated critical circles, $\{\Psi\le c\}$ is a deformation retract of $M_{c+\varepsilon}$ and $M_{c-\varepsilon}$ is a deformation retract of $\{\Psi\le c\}$ minus the critical circles, equivariantly. With excision this gives, for regular""")
s=rep(s,"by the gradient deformation, $M_{b'}$ is, up to equivariant homotopy, covered by two open invariant sets, one that deforms into $M_b$ and one that deforms into tubes around the critical circles at level $c$.","by (D1), $M_{b'}$ is, up to equivariant homotopy, the union of two open invariant sets $\\mathcal A$ and $\\mathcal B$. The first deforms into $M_b$, the second into tubes around the critical circles at level $c$.")
# problem 1/3: remarks and comparison
s=rep(s,"We do not prove that such an extra orbit cannot exist.","This case is not covered by our proof. We do not prove that such an extra orbit cannot exist, and we see no contradiction from index arithmetic alone.")
s=rep(s,"## References\n",r"""**Remark 6.4 (the smooth case).** For smooth $\Sigma$ parts of the argument are known. The statement that the filtered homology is one-dimensional at every level is Theorem C of arXiv:2410.13093, for symplectic homology of dynamically convex flows. For smooth nondegenerate strongly convex domains, arXiv:2410.13673, Theorem C.1, identifies the homology of the sublevels of Clarke's dual functional with filtered positive symplectic homology. So for such domains Proposition 9 corresponds to that Theorem C. The bound $Q\ge n$ in the Corollary is part (M1) of Theorem A of arXiv:2410.13093 for smooth dynamically convex hypersurfaces. The Corollary gives its $C^2$ version in the convex case. Two irrationally elliptic orbits are known for smooth dynamically convex flows by arXiv:2611.17542, Theorem D.

## References
""")
s=rep(s,"- [LZ] Y. Long, C. Zhu, arXiv:math/0109116.","- [LZ] Y. Long, C. Zhu, arXiv:math/0109116.\n- E. Cineli, V. Ginzburg, B. Gurel, arXiv:2410.13093 and arXiv:2611.17542.\n- arXiv:2410.13673, Positive ($S^1$-equivariant) symplectic homology of convex domains, higher capacities, and Clarke's duality.\n- arXiv:2612.21436, A strictly convex $C^2$ energy hypersurface in $\\mathbb R^4$ without elliptic Reeb orbits.")
open(p,"w").write(s)

# checker: problem 5
p=sys.argv[1]+"/verify.py"; v=open(p).read()
v=rep(v,"""            # count: c = n - delta (leading orbit), c = n - 1 + (p_- + p_0 of the minimal orbit) >= n
            sols = [1 for a in range(1, n + 1) if n - delta == n - 1 + a]
            irr_ell = (p0 == pp == qm == q0 == rrat == ntr == 0) and rirr == n - 1
            if bool(sols) != irr_ell: bad += 1
    print(f"  normal form types tested {seen}, types with 2N-2+n in the interval {hits}, violations {bad}")
    return bad == 0 and hits > 50
""","""            # delta=0 must be the same as: one N1(1,1) and n-1 irrational rotations
            if (delta == 0) != (rirr == n - 1): bad += 1
    print(f"  normal form types tested {seen}, types with 2N-2+n in the interval {hits}, violations {bad}")
    # the number c that equation (5.1) gives, computed from the iterated index itself
    lead = mini = 0
    def c_from(f, diff, deg): return Fr(diff, 2) - deg - 1 + f.n
    for _ in range(800):
        a = [1] + [random.choice([0, 0, 1, 2]) for _ in range(4)] + [0, 0]
        f = Form(0, *a, [rnd_angle(random.random() < .8) for _ in range(random.randint(0, 4))], [],
                 [rnd_angle(False) for _ in range(random.choice([0, 0, 1]))])
        f.i1 = f.n + random.randint(0, 3); M2 = f.den() * random.choice(PELL[25:])[1]; l = f.P() * random.randint(1, 3)
        c = c_from(f, f.top(M2 + l) - f.top(M2 - l), f.top(l))
        deg0 = f.p0 == f.pp == f.qm == f.q0 == len(f.NT) == 0 and all(t[1] != 0 for t in f.R)
        bad += not (c <= f.n and (c == f.n) == deg0); lead += 1
        g = rnd_form(); g.i1 = g.n; M2 = g.den() * random.choice(PELL[25:])[1]
        bad += not c_from(g, g.i(M2 + 1) - g.i(M2 - 1), g.n) >= g.n; mini += 1
    print(f"  solving (5.1) for c with computed indices: {lead} leading forms (c<=n, equality only without degenerate blocks), {mini} minimal forms (c>=n), total violations {bad}")
    return bad == 0 and hits > 50
""")
v=rep(v,'"exact enumeration, n<=6: the index position forces form (3.15), and the rank count then forces irrational ellipticity (theorem proved in proof.md)"',
 '"exact index arithmetic only: enumeration n<=6 that the index position forces form (3.15), and the values of c that equation (5.1) gives. Equation (5.1) itself and Theorem A rest on the written proof"')
v=rep(v,'the note "the leading common-index-jump orbit is irrationally elliptic"','the note "the orbit that carries the min-max level c_N is irrationally elliptic"')
v=rep(v,"""    # a degenerate leading orbit (one N1(1,-1) block) must contradict the count with c>=n
    n, delta = 3, 1
    c = not any(n - delta == n - 1 + x for x in range(1, n + 1))
""","""    # a degenerate leading form (one N1(1,-1) block) must give c<n in (5.1), against c>=n
    h = Form(0, 1, 0, 1, 0, 0, 0, 0, [(Fr(0), Fr(1, 3))], [], []); h.i1 = h.n; M2 = h.den() * PELL[30][1]
    c = Fr(h.top(M2 + 2) - h.top(M2 - 2), 2) - h.top(2) - 1 + h.n < h.n
""")
open(p,"w").write(v)
E
python3 -I /tmp/fix1607.py out && cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-420 check_output.txt; grep -c ';' proof.md check_output.txt
````

### TOOL RESULT  2027-01-01T08:41:34

````
Exit code 1

###### Theorem C.2 .

Let $C$ be a non-degenerate, strongly convex domain whose interior contains the origin. For every $L\in\mathbb{R}\setminus\sigma(\partial C)$ there exists an isomorphism

$D^{S^{1}}_{L}:\operatorname{H}^{S^{1}}_{*}(\{\Psi_{C}<L\})\to\operatorname{S}\operatorname{H}^{S^{1},+,<L}_{*+n+1}(C),\quad L\in\mathbb{R}\setminus\sigma(\partial C).$

Moreover, this isomorphism is natural, that is, for every $L_{1}<L_{2}$ not in the spectrum of $\partial C$, the following diagram commutes:

{}{}}}{
{}{}}
{{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}}
exit 0
  normal form types tested 3132, types with 2N-2+n in the interval 379, violations 0
  solving (5.1) for c with computed indices: 800 leading forms (c<=n, equality only without degenerate blocks), 800 minimal forms (c>=n), total violations 0
CLAIM 1: PASS (exact index arithmetic only: enumeration n<=6 that the index position forces form (3.15), and the values of c that equation (5.1) gives. Equation (5.1) itself and Theorem A rest on the written proof)
  3300 random normal forms, mirror identity tested 21732 times (18120 with degenerate part), failures 0
CLAIM 2: PASS (exact index identities of Lemmas 4 and 5 on random normal forms (proved in proof.md))
  identity True, same identity with the wrong split point False (must be False), polygon failures 0 of 200
CLAIM 3: PASS (concatenation identity behind the null-homotopy of Lemma 2 (sphere statement, Proposition 9, proved in proof.md))
  actions sqrt(2, 3, 7): 33248 iterates, rank/degree and mirror counts ok True, events 4, last orbit of the cluster [1, 2]
  actions sqrt(3, 5, 11): 26521 iterates, rank/degree and mirror counts ok True, events 4, last orbit of the cluster [1, 2]
  actions sqrt(2, 5, 7, 13): 54287 iterates, rank/degree and mirror counts ok True, events 1, last orbit of the cluster [2]
  actions sqrt(2, 3, 5, 7, 11): 96444 iterates, rank/degree and mirror counts ok True, events 1, last orbit of the cluster [4]
CLAIM 4: PASS (ellipsoids n=3,4,5: rank = degree order, exactly n orbits per recurrence event (general case proved in proof.md))
  (index, nullity) of f_alpha'' by winding numbers: (1, 0):(2, 1), (2, 0):(8, 1), (3, 0):(12, 1), (4, 0):(18, 1), (5, 0):(22, 1), (6, 0):(28, 1), (1, 1):(0, 2), (2, 2):(4, 2), (3, 3):(8, 2), (2, 3):(6, 2), (4, 6):(16, 2), (3, 2):(6, 2)
CLAIM 5: PASS (second variation Lemma 1, floating point test on a non-ellipsoidal toric body in R^4 (proved in proof.md))
  controls rejected: True True True True
NEGATIVE CONTROLS: PASS
proof.md:0
check_output.txt:0
````

### TOOL CALL Bash  2027-01-01T08:42:11

````
command:
cd /WORK; cat > /tmp/fix1607b.py <<'E'
import json,subprocess
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
p="out/proof.md"; s=open(p).read()
s=rep(s,"Outside $V$, $|\\nabla\\Psi|\\ge\\mu>0$ on $\\Psi^{-1}[c-\\varepsilon,c+\\varepsilon]$.","Outside $V$, $|\\nabla\\Psi|\\ge\\mu>0$ on $\\Psi^{-1}[b,b']$, because all critical points there lie in $V$.")
open(p,"w").write(s)
p="out/README.md"; s=open(p).read()
s=rep(s,"# Yes: the leading common-index-jump orbit is irrationally elliptic","# Yes: the orbit that carries the min-max level $c_N$ is irrationally elliptic (Assumption A, $C^2$ convex, $n\\ge3$)")
s=rep(s,"For every $a\\in A(v)$ the orbit $x_{j(1)}$ whose iterate $x_{j(1)}^{2m_{j(1)}}$ realises the min-max level $c_N$ is irrationally elliptic.",
"Take any $a\\in A(v)$ and a tuple $(N,m_1,\\dots,m_q)$ of Liu and Ou, Theorem 2.4, with $\\epsilon,\\delta$ small and $N$ large. Let $x_{j(1)}$ be the orbit that carries the min-max level $c_N$: its iterate $x_{j(1)}^{2m_{j(1)}}$ is the one on this level with nonzero $S^1$-equivariant critical module. Then $x_{j(1)}$ is irrationally elliptic.")
s=rep(s,"No nondegeneracy is assumed.\n","No nondegeneracy is assumed.\n\nExplicit thresholds: $2M_0D_j\\epsilon+2n\\delta<2$ for all $j$, $\\delta<\\frac12$ and $\\delta$ smaller than the distance of every $\\theta/2\\pi$ to $\\mathbb Z$ ($\\theta$ the rotation angles of the listed orbits), all $m_j\\ge1$, and $N$ beyond the finitely many levels carried by orbits that carry only finitely many levels. Here $M_0$ is the integer $M$ in the tuple of Liu and Ou. For every $a$ infinitely many tuples satisfy this.\n")
s=rep(s,"The program enumerates all normal form types with $n\\le6$ and checks the combinatorial part.","The program checks index arithmetic only: which normal forms with $n\\le6$ fit the index position, and the values of $c$ that equation (5.1) gives for 800 leading and 800 minimal forms. Equation (5.1) and the theorem rest on the written proof.")
s=rep(s,"So there are at least $n$ prime closed characteristics, and at least two of them are irrationally elliptic.","So there are at least $n$ prime closed characteristics (for smooth dynamically convex hypersurfaces this is Theorem A of arXiv:2410.13093, here in class $C^2$ for convex ones), and at least two of them are irrationally elliptic.")
s=rep(s,"We do not prove that it cannot exist (Remark 6.3 in `proof.md`).","This case is not covered: we do not prove that such an orbit cannot exist, and we do not claim the conclusion for it (Remark 6.3 in `proof.md`). The orbit that carries $c_N$ has both numerical properties, so it is an admissible value of the map $p$ of Long and Zhu, and Theorem 1.5 of Liu and Ou needs nothing more.")
i=s.index("- Cineli, Ginzburg, Gurel, arXiv:2410.13093, Theorems C and E"); j=s.index("New here:")
s=s[:i]+"""- Cineli, Ginzburg, Gurel, arXiv:2410.13093: Theorem C (one-dimensional filtered symplectic homology), Theorem E (degree bijection) and Theorem A, part (M1) (at least $n$ prime closed orbits), for smooth dynamically convex hypersurfaces. The order of the argument for Proposition 9 (bounded bars, Smith inequality, recurrence) follows that paper.
- arXiv:2410.13673, Theorems C.1 and C.2: for smooth nondegenerate strongly convex domains the homology of the sublevels of Clarke's dual functional is the filtered positive symplectic homology. So for such domains Proposition 9 corresponds to Theorem C of arXiv:2410.13093.

In the smooth case the main ingredients are therefore public. The step beyond them is the $C^2$ proof and the identification of the orbit.

"""+s[j:]
s=rep(s,"- Whether extra orbits with zero critical module can exist.","- Whether extra orbits with zero critical module can exist, in particular one with exactly the action of the carrier of $c_N$.")
open(p,"w").write(s)
p="out/sources.md"; s=open(p).read()
s=rep(s,"- https://arxiv.org/abs/2611.17542","- https://arxiv.org/abs/2410.13673 (Positive (S^1-equivariant) symplectic homology of convex domains, higher capacities, and Clarke's duality). Abstract, introduction, Theorems A, C.1 and C.2. Sublevels of the dual functional and positive symplectic homology, smooth nondegenerate case.\n- https://arxiv.org/abs/2611.17542")
s=rep(s,"Remark 1.1, Theorem C,","Remark 1.1, Theorem A, Theorem C,")
open(p,"w").write(s)
p="out/summary.json"; r=json.load(open(p))
r["title"]="Yes: the orbit carrying the min-max level c_N is irrationally elliptic (Assumption A, C^2 convex, n>=3)"
r["open_part"]="The whole question: Assumption A of Liu and Ou (arXiv:2603.12656, Remark 1.4) for the orbit that carries the min-max level c_N, for every direction a in A(v), every n>=3 and every C^2 convex hypersurface with finitely many prime closed characteristics, with no nondegeneracy assumption."
r["builds_on"]="None of its steps uses an earlier issue. Closest earlier issue: #16056 (PC-11361), several irrationally elliptic primes for dynamically convex flows by symplectic homology."
t=r["result"]
t=rep(t,"For every $a\\in A(v)$ the orbit $x_{j(1)}$ whose iterate realises the min-max level $c_N$ is irrationally elliptic:","For every $a\\in A(v)$ and every tuple $(N,m_1,\\dots,m_q)$ with $\\epsilon,\\delta$ small and $N$ large (explicit thresholds are in the proof), the orbit $x_{j(1)}$ that carries the min-max level $c_N$ is irrationally elliptic:")
t=rep(t,"The iterate assigned to $c_N$ is the critical point at which the Fadell-Rabinowitz index jumps, that is the unique one with nonzero critical module.","Here the carrier of $c_N$ is the critical point at which the Fadell-Rabinowitz index jumps, that is the unique iterate on this level with nonzero equivariant critical module. A degenerate extra orbit with zero critical module and exactly the same action is not covered.")
t=rep(t,"As a consequence such a hypersurface has at least $n$ prime closed characteristics, and at least two of them are irrationally elliptic.","As a consequence such a hypersurface has at least $n$ prime closed characteristics (known for smooth ones), and at least two of them are irrationally elliptic.")
r["result"]=t
r["checker_note"]="The theorem and the count equation (5.1) rest on the written proof. The program checks the index arithmetic exactly (enumeration for n<=6, random normal forms, ellipsoids with n=3,4,5), the concatenation identity symbolically, and the second variation lemma in floating point, with four negative controls."
r["sources"].insert(3,"arXiv:2410.13673, https://arxiv.org/abs/2410.13673, Theorems C.1 and C.2 (dual functional and positive symplectic homology, smooth nondegenerate convex domains)")
r["sources"]=[x.replace("Theorems C and E, Remark 1.1 (smooth case of the sphere statement)","Theorems A, C and E, Remark 1.1 (smooth case of the sphere statement and of the bound n)") for x in r["sources"]]
n=r["notes"]
n[1]+=" Tuples with epsilon, delta small and N large: 2 M_0 D_j epsilon + 2 n delta < 2, delta below 1/2 and below the distance of each theta/(2 pi) to the integers."
n[2]=n[2].replace("We do not prove that it cannot exist.","This case is not covered, and we do not prove that it cannot exist.")
n[3]+=" For smooth hypersurfaces the sphere statement is Theorem C of arXiv:2410.13093 (with arXiv:2410.13673 in the nondegenerate case), and the bound of n prime orbits is its Theorem A."
json.dump(r,open(p,"w"),indent=1)
d=subprocess.run(["date","-u","+%Y-%m-%d %H:%M UTC"],capture_output=True,text=True).stdout.strip()
open("out/log.md","a").write(f"""- {d}: Revision after an independent report. Title, README and result now say that the orbit is the one that carries the level c_N. Added explicit thresholds for epsilon, delta and N. Added arXiv:2410.13673 and the smooth case of the bound n (arXiv:2410.13093, Theorem A) to the comparison, and named issue #16056 as the closest earlier issue.
- {d}: Proof: added the independence of the local modules of the Fourier cut-off (used in Lemma 8), and wrote out the C^1 dependence of the minimiser, the continuity of the constant-speed reparametrisation and the gradient deformations.
- {d}: Checker: claim 1 now computes the values of c from the iterated index, and its PASS text says that equation (5.1) and Theorem A rest on the written proof. Rerun: five claims pass, four controls rejected. Public issue search again: no issue on this problem.
""")
print(len(r["title"]))
for f in ("README.md","proof.md","sources.md","log.md","summary.json","check_output.txt"):
    x=open("out/"+f).read(); print(f,x.count(";"),[w for w in("notes_plan.md","notes_statement.md","notes_literature.md","notes_review.md","list_issues.py","notes.md") if w in x])
E
python3 -I /tmp/fix1607b.py && cd out && python3 -I verify.py > /tmp/c1607.txt; echo exit $?; diff /tmp/c1607.txt check_output.txt && echo same; rm /tmp/fix1607*.py /tmp/c1607.txt; echo "08:45 revision after notes_review.md: all 6 points handled, see out/log.md" >> ../notes.md; sed -n '/Ψ\$ is \$C^2\$ near\|is \$C^2\$ near its/,/So \$g_t/p' proof.md | tail -8 | cut -c1-700; tail -3 log.md | cut -c1-150
````

### TOOL RESULT  2027-01-01T08:42:22

````
103
README.md 0 []
proof.md 0 []
sources.md 0 []
log.md 0 []
summary.json 0 []
check_output.txt 0 []
exit 0
same
**$\Psi$ is $C^2$ near its critical circles.** Let $u_0=x_0+y_{t_0}(x_0)$ be critical. For $(t,x)$ near $(t_0,x_0)$ put $u=x+y_t(x)$, $v=-Ju$. Minimality on $Y$ says that $\frac12(hh')(v)-t\Pi u$ has only modes $|k|\le\mathcal N$. These finitely many coefficients depend continuously on $(t,x)$, and $\Pi:L^2\to C^0$ is continuous. So $\frac12(hh')(v)$ depends continuously on $(t,x)$ in $C^0$. The map $v\mapsto\frac12(hh')(v)$ is a homeomorphism with Lipschitz inverse, so $v$ depends continuously on $(t,x)$ in $C^0$. Since $|v|$ is bounded below at $(t_0,x_0)$, it is so nearby. For two such $v,v'$ we have $\frac12(hh')(v')-\frac12(hh')(v)=B(v'-v)$ with $B=\frac12\int_0^1S(v+s(v'-v))ds$, a cont
$$Q^B(y'-y,\zeta)=-Q^B(x'-x,\zeta)+(t'-t)\int(-J\zeta)\cdot\Pi u',\qquad Q^B(\eta,\zeta):=\int(-J\zeta)\cdot B(-J\eta)-t\int(-J\zeta)\cdot\Pi\eta .$$
Since $B\ge\frac{c_0}2$, the form $Q^B$ is coercive on $Y$ with a constant independent of $\kappa,\kappa'$ (this is the choice of $\mathcal N$). As $\kappa'\to\kappa$, $Q^B$ converges in operator norm to the form $Q_0$ below and $\Pi u'\to\Pi u$. So $y'-y=\Lambda_\kappa(\kappa'-\kappa)+o(|\kappa'-\kappa|)$, where the linear map $\Lambda_\kappa$ is obtained by solving the limit equation on $Y$ (Lax-Milgram). $\Lambda_\kappa$ depends continuously on $\kappa$, because $Q_0$ does. So $y_t(x)$ is $C^1$ in $(t,x)$ with values in $L^2$. The quadratic form is
$$Q_0(\eta,\zeta)=\tfrac12\int(-J\zeta)\cdot S(v)(-J\eta)-t\int(-J\zeta)\cdot\Pi\eta. \tag{1.2}$$
So $g_t'(x)=F_t'(x+y_t(x))|_{X_{\mathcal N}}$ is $C^1$ in $(t,x)$, and $g$ and $\Psi$ are $C^2$ there. At a critical point the Hessian of $g_t$ is the reduction (Schur complement) of $Q_0$ along $Y$, where $Q_0$ is positive definite. So it has the index and nullity of $Q_0$ on $X$. The Hessian of $\Psi$ on $\mathbb S$ is a positive multiple of the Hessian of $g_t$ restricted to $T\mathbb S$. The radial direction is in the kernel, because $Q_0(u,\cdot)=F_t'(u)=0$.
- 2027-01-01 08:42 UTC: Revision after an independent report. Title, README and result now say that the orbit is the one that carries the level c_N. A
- 2027-01-01 08:42 UTC: Proof: added the independence of the local modules of the Fourier cut-off (used in Lemma 8), and wrote out the C^1 dependence 
- 2027-01-01 08:42 UTC: Checker: claim 1 now computes the values of c from the iterated index, and its PASS text says that equation (5.1) and Theorem
````

## ASSISTANT  2027-01-01T08:42:23

Done.
