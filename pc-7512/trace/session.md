# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-7512. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T06:25:58 to 2026-12-28T08:02:18.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T06:25:59

[Instruction text removed. It starts the work on PC-7512 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T06:26:01

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-7512 | head -40; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-28T06:26:02

````
Mon Dec 28 06:26:01 UTC 2026
.:
total 172
drwxrwxr-x   7 user user  4096 Dec 28 06:25 .
drwxrwxr-x 985 user user 36864 Dec 28 06:25 ..
drwxrwxr-x   2 user user  4096 Dec 27 07:09 __pycache__
-rw-rw-r--   1 user user  5221 Dec 27 07:11 notes_statement.md
-rw-rw-r--   1 user user  3048 Dec 27 07:09 cert.py
-rw-rw-r--   1 user user   816 Dec 27 07:09 chk3.py
-rw-rw-r--   1 user user 11301 Dec 27 07:15 code_search.md
drwxrwxr-x   8 user user  4096 Dec 28 06:23 dl
drwxrwxr-x   2 user user  4096 Dec 27 07:00 input
-rw-rw-r--   1 user user  5692 Dec 27 07:09 jet.py
-rw-rw-r--   1 user user  3324 Dec 27 07:07 lp.py
-rw-rw-r--   1 user user  3976 Dec 27 07:07 lp2.py
drwxrwxr-x   2 user user  4096 Dec 28 06:25 out
-rw-rw-r--   1 user user  4249 Dec 27 07:11 notes_plan.md
-rw-rw-r--   1 user user  5934 Dec 28 06:25 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 28 06:24 runs
-rw-rw-r--   1 user user  1197 Dec 27 07:03 scalar.py
-rw-rw-r--   1 user user  1094 Dec 27 07:04 t1.py
-rw-rw-r--   1 user user  1474 Dec 27 07:05 t2.py
-rw-rw-r--   1 user user  1486 Dec 27 07:09 t3.py

input:
total 28
drwxrwxr-x 2 user user 4096 Dec 27 07:00 .
drwxrwxr-x 7 user user 4096 Dec 28 06:25 ..
-rw-rw-r-- 1 user user    2 Dec 27 07:00 accepted_results.json
-rw-rw-r-- 1 user user 4174 Dec 27 07:00 problem.json
-rw-rw-r-- 1 user user  101 Dec 27 07:00 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 07:00 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 06:25 .
drwxrwxr-x 7 user user 4096 Dec 28 06:25 ..
-rw-rw-r-- 1 user user 1017 Dec 28 06:25 log.md
-rw-rw-r-- 1 user user 1519 Dec 28 06:25 sources.md
   57   759  4249 notes_plan.md
   65   798  5221 notes_statement.md
   55   992  5934 notes_literature.md
  177  2549 15404 total
0 issue(s) name PC-7512
[setup line removed]

## Main target
Theorem. For every d >= 5 and every psi in L^q with D psi in L^p (p=2d/(d+1), q=2d/(d-1)), ||D psi||_p >= S_d ||psi||_q, where
S_d is the scalar Sobolev constant for W^{1,p} into L^q. So C_d = S_d = d ( |S^{d-1}|/q * Beta((d-1)/2,(d+1)/2) )^{1/d}, and the
scalar value does hold for general spinors.

## What counts as settled
A complete proof for ALL d >= 5. A proof for d = 5, 6, 7 only is a partial result (very likely reachable, see Probe).
Scripts must certify every elementary inequality used (interval or exact arithmetic), and large d needs an analytic argument.

## Routes
Route A (best): extend Seo, arXiv:2611.37607.
1. Minimiser exists, Euler-Lagrange pair (U,V), regularity, decay. KNOWN (Seo Sec. 2, 4.1).
2. Volume identity (4.17), flux identities (4.14), mass identity (4.25), all d >= 3. KNOWN (Seo Sec. 4, Remark 5.8).
3. Control of the bad term P = a(1-a)-|B|^2 >= 0, the only stated obstruction for d >= 5. New current Y = grad(P)/2 - 4 gamma P B
   with a closed pointwise formula S1 for div Y in every d. DERIVED here, agrees with Seo (5.3) at d=3 to 4e-16. Write-up is routine.
4. Pointwise signs E0 + S1/2 >= 0 and E1 + kappa E0 + m S1 >= 0. Numerically true. Proof by hand or intervals: routine for fixed d.
5. Scalar inequality f(s) = (1+kappa)s^{d-2} - kappa s^d - 1 >= 0 on 1 <= s^d <= omega_d. True for d = 5, 6, 7. FAILS for d >= 8.
6. For d >= 8 replace step 5 by s-dependent multipliers h_s(a), k_s(a), kappa_s,
[... 2723 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:26:02

````
command:
cd /WORK; cat notes_statement.md | head -150; echo ======; cat notes_literature.md | head -120; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-28T06:26:02

````
# Brief: sharp Dirac-Sobolev constant, all d >= 5

## Statement
D = -i sum gamma_j d_j on R^d, spinors with 2^floor(d/2) components, p=2d/(d+1), q=2d/(d-1). Find the largest C_d with
||D psi||_p >= C_d ||psi||_q for all psi in L^q with D psi in L^p. Decide whether C_d = S_d (scalar Sobolev). Success = proof for ALL d>=5.
S_d = d( |S^{d-1}|/q * Beta((d-1)/2,(d+1)/2) )^{1/d}, attained by (1+r^q)^{-(d-1)/2} times a fixed spinor (Seo eq. 1.1).

## Bar
Seo arXiv:2611.37607 Theorem 1.1 settles d=2,3,4. Cache: /PAPERS/2611.37607.txt. Lines 500-885 identities, 887-930 mass bounds,
931-1025 d=3, 1026-1130 d=4 and Remark 5.8 (why d>=5 stops), 1132-1235 equality cases.

## Set-up (Seo Sec. 4, valid for all d>=3, c_j skew, c_j c_k + c_k c_j = -2 delta)
DU=|V|^{q-2}V, DV=|U|^{q-2}U, I=int|U|^q=int|V|^q=Q^d. Goal I >= S_d^d.
rho^2=|U|^2+|V|^2, a=|U|^2/rho^2, lambda=(|U|^q+|V|^q)/rho^2, dmu=lambda^d dx, V0=(d/2)^d |S^d|, s^d=mu/V0.
w(a)=(a^{d/(d-1)}+(1-a)^{d/(d-1)})^{1-d}, gamma=w'/(2 d w), omega_d=2 S_d^d/V0, 2I=int w dmu, so 1<=s^d<=omega_d if I<=S_d^d.
B_j=<c_j V,U>/rho^2, X=grad a+(2/d)B (gradients in the metric lambda^2 dx^2), T=T_H+T_J twistor terms.
P := a(1-a)-|B|^2 >= 0, Theta=|X|^2+4P/d^2, E0=T-d(d-1)gamma^2 Theta.
Identities:
 (V)  (d-1)/d mu = (d-1)/(d-2) int|grad lambda^{(d-2)/2}|^2 + int E0 dmu. With Sobolev: int E0 <= (d-1)/d (1-s^-2) mu.
 (B)  div B = -(1-2a+4a(1-a)gamma) - 2 d gamma grad a.B
 (X)  div X = 2((1-a)T_H - a T_J) - 2 d gamma grad a.X
 E1 and h_d as in Seo (4.22), (4.24). Seo (5.1) with kappa needs f(s)=(1+kappa)s^{d-2}-kappa s^d-1>=0.
Bounds: T_H >= d(1+2a gamma)^2|X|^2/(4(d-1)a), T_J >= d(1-2(1-a)gamma)^2|X|^2/(4(d-1)(1-a)).
The zero-divergence lemma for L^2(dmu) fields is Seo Lemma 4.4.

## New ingredient found in the probe
Rescaled spinors A=lambda^{1/2}H, C=lambda^{1/2}J with |A|^2=a, |C|^2=1-a. In the metric g=lambda^2dx^2:
 DA=-d gamma c(grad a)A+(1+2a gamma)C =: G_A,  DC=-d gamma c(grad a)C+(1-2(1-a)gamma)A =: G_C,
 grad_k A = T_kA-(1/d)c_k G_A (same for C),  Scal/4=(d-1)/d-E0+div(d gamma X).
P is the biquadratic F(A,C)=|A|^2|C|^2-sum_j<c_jC,A>^2. F_A=2|C|^2A-2B_j c_jC, F_C=2|A|^2C+2B_j c_jA.
Current Y=grad(P)/2-4 gamma P B. Its divergence is algebraic in the jets, for every d:
 S1 = div Y = 2P((d-1)/d-E0) - 2 d gamma grad P.X + (1/2)sum_k[<grad_k F_A,c_k G_A>+<grad_k F_C,c_k G_C>]
      + (1/2)sum_k[<grad_k F_A,grad_k A>+<grad_k F_C,grad_k C>].
Derivation: Laplacian of F, D^2A=-Lap A+Scal/4 A, move D onto F_A. The flux <F_A,c_kG_A>+<F_C,c_kG_C> equals 4 d gamma P grad_k a.
At T=0 the value S1/P is positive and exceeds |E0|/P in d=5,6,7,9 (runs in t1.py). At d=3 it reproduces Seo (5.3).

## Scheme for d=5,6,7
Show E0+S1/2>=0 (gives s>=1) and E1+kappa E0+m S1>=0, m=1/2. Windows for kappa with f>0: d=5 [0.795,1.117], d=6 [1.287,1.481],
d=7 [1.782,1.844]. Tested kappa 0.876, 1.334, 1.797. Min of the second form over P: 0.334, 0.284, 0.102 (runs/t3a.log).
At larger kappa m=1/2 is too small (d=8, kappa 2.637 gives a negative value), so raise m with kappa.
In d=5 the complement of span{c_jC} is 3-dimensional, in d=6 (real R^8) it is 2-dimensional, in d=7 (real R^8) 1-dimensional, so P is a
sum of squares of scalar pairings. In d=8 use real chiral pairs, then P=0. Real reduction works as in Seo Lemma 5.5 (Minkowski).

## Scheme for d>=8 (the open step)
For each s in [1,omega^{1/d}] find odd h,k and kappa,m>=0 with, at every jet,
 w - rho - kappa[(d-1)/d(1-s^-2)-E0] + div(hB) + div(kX) + div(mY) >= 0 and rho s^d >= omega_d.
Then 2I=int w dmu >= rho s^d V0 >= 2 S_d^d. Near s=1 use h=c h_d, k=0. For larger s a non-constant k/w is allowed because w-rho has slack.
Start from the dual variables of lp2.py (P=0) and the bases in cert.py (h_d, odd powers of 1-2a, gamma, h_d/w).
First jobs: (1) print k_s, h_s for d=8,20,40 and guess a formula, (2) prove s near 1, (3) d->infinity limit, w -> exp(entropy(a)).

## What was run
scalar.py (constants), jet.py (jet algebra), chk3.py (check against 5.3), t1.py, t2.py, t3.py (po
[... 7134 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:26:14

````
command:
cd /WORK; python3 -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:1500])"; cat out/log.md out/sources.md; P=/PAPERS/2611.37607.txt; wc $P; sed -n 70,200p $P
````

### TOOL RESULT  2026-12-28T06:26:14

````
id : PC-007512
no : 7512
title : Sharp constant in the free Dirac–Sobolev inequality in dimensions five and higher
summary : What is the best constant in an inequality bounding the size of a spinor field by its derivative in five or more dimensions?
statement : Fix an integer d ≥ 5. On ℝᵈ consider the free massless Dirac operator D = −i∑ⱼ γⱼ∂ⱼ acting on complex spinors with 2^⌊d/2⌋ components. The Hermitian matrices satisfy γⱼγₖ + γₖγⱼ = 2δⱼₖI. Put p = 2d/(d+1) and q = 2d/(d−1), and use Lebesgue measure and the Euclidean norm on the spinor components. Determine the largest C_d for which the L^p norm of Dψ is at least C_d times the L^q norm of ψ, for every ψ in L^q whose distributional Dirac derivative belongs to L^p. For a real scalar profile times a fixed unit spinor the quotient reduces to the scalar Sobolev quotient. Determine whether its sharp value also holds for general spinors.
field : mathematical_physics
sub : other
also : ['quantum_physics']
tags : ['Dirac operator', 'sharp Sobolev inequality', 'variational methods', 'spinors']
type : numerical_bound
status : partially_resolved
recently_solved : False
year : 2022
evidence : E3
tier : open_problem
checked : 2026-12-19
sources : [{'title': 'A sharp criterion for zero modes of the Dirac equation', 'year': 2022, 'url': 'https://arxiv.org/abs/2201.03610', 'role': 'posed'}, {'title': 'Sharp Dirac--Sobolev inequalities in low dimensions', 'venue': 'arXiv preprint', 'year': 2026, 'url': 'https://arxiv.org/abs/2611.37607', 'role': 'progress'}, {'venue': 'AIM Open Applied Problems manuscript', 'year': 2026, 'url': 'https://raw.githubusercontent.com/MColbrook/AIM/main/research/solutions/911-dirac-radial-bounds-stability/aim911.pdf', 'role': 'progress'}, {'venue': 'arXiv preprint', 'year': 2025, 'url': 'https://arxiv.org/abs/2508.09047', 'role': 'restated as open'}, {'title': 'Sharp Dirac--Sobolev inequalities in low dimensions', 'venue': 'arXiv preprint', 'year': 2026, 'url': 'https://arxiv.org/abs/2611.37607', 'role': 'restated as open'}, {'title': 'OP-01341: The sharp constant in the critical Dirac norm inequality, clopen.solutions', 'venue': 'clopen.solutions', 'year': 2026, 'url': 'https://clopen.solutions/OP-01341/', 'role': 'restated as open'}, {'title': 'GitHub - MColbrook/AIM: AI for Mathematical Problems: An Invitation for Mathematicians · GitHub', 'year': 2026, 'url': 'https://github.com/MColbrook/AIM', 'role': 'survey'}]
verification : expert
settled : [{'text': 'Wang and Zhang show the conformal Killing-spinor family is unstable for the norm-quotient problem, distinct from their spinorial Yamabe stability result.', 'url': 'https://arxiv.org/abs/2508.09047', 'locator': ''}, {'text': 'Bieganowski and Mederski give scalar Aubin–Talenti profiles times a constant spinor with strictly smaller quotients than the Frank–Loss profiles in every dimension.', 'url': 'https://arxiv.org/abs/2610.15787', 'locator': ''}, {'text': 'The sharp comparison is restricted to real two-channel radial profiles. The second-variation result gives stability information and leaves the global comparison open.', 'url': 'https://raw.githubusercontent.com/MColbrook/AIM/main/research/solutions/911-dirac-radial-bounds-stability/aim911.pdf', 'locator': 'Theorem 1.1, p. 2'}, {'text': 'Seo proves the unrestricted sharp result for d = 2, 3, 4. The sign estimates cited in §1.1 do not cover d ≥ 5.', 'url': 'https://arxiv.org/abs/2611.37607', 'locator': '§1.1, paragraph before Theorem 1.1'}]
difficulty : 2
importance : 1
entry_point : Test the second variation of the quotient around the scalar-profile spinor in dimension five for directions that lower its value.
importance_why : It would complete the sharp form of a conformally invariant inequality for spinors, relevant to zero modes and nonlinear Dirac equations.
# Log
- 2026-12-27 07:01 UTC. Read the problem entry. No related issues, no earlier solution.
- 2026-12-27 07:03 UTC. Read the sources. Two web searches found no result for d >= 5. Tabulated the sca
[... 11388 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:26:15

````
command:
cd /WORK; P=/PAPERS/2611.37607.txt; sed -n 500,930p $P
````

### TOOL RESULT  2026-12-28T06:26:15

````
## 4. Integral identities

Throughout this section we fix a dimension $d\geq 3$, write $p=p_{d}$, $q=q_{d}$, and $\nu=q_{d}-2=2/(d-1)$, and let $(U,V)\in\mathcal{X}_{d}^{2}$ be a nontrivial solution of ( 1.10 ) on $\mathbb{R}^{d}$. We derive the integral identities ( 4.17 ) and ( 4.25 ). Since $\lambda$ vanishes where $U=V=0$, we first establish the regularity and weighted gradient bound needed to integrate the divergences.

### 4.1. The weighted identity

For any weakly differentiable spinor $\varphi$ on an open subset of $\mathbb{R}^{d}$, the twistor operator is defined by

$\mathcal{T}_{j}\varphi=\partial_{j}\varphi+\frac{1}{d}c_{j}D_{d}\varphi\qquad(j=1,\dots,d).$

From the Clifford relations, $\sum_{j=1}^{d}c_{j}\mathcal{T}_{j}\varphi=0$ and

(4.1)

$|\mathcal{T}\varphi|^{2}=\sum_{j=1}^{d}|\mathcal{T}_{j}\varphi|^{2}=|\nabla\varphi|^{2}-\frac{1}{d}|D_{d}\varphi|^{2}.$

We first prove a weighted Schrödinger–Lichnerowicz identity. We apply it with a regularized weight to control derivatives near the zero set of $(U,V)$, and then with the conformal factor $\lambda$.

###### Lemma 4.1 .

Let $d\geq 3$ and let $O\subset\mathbb{R}^{d}$ be open. Let $\Phi\in C^{2}(O;\mathbb{C}^{N_{d}})$ and let $u\in C^{2}(O)$ be positive. Write $\zeta=u^{(d-2)/2}$ and $\langle c\,W,Z\rangle=(\langle c_{j}W,Z\rangle)_{j=1}^{d}$. Then on $O$,

(4.2)

$\displaystyle u^{d-1}\bigl|\mathcal{T}(u^{-d/2}\Phi)\bigr|^{2}-\frac{d-1}{d}u^{-1}|D_{d}\Phi|^{2}$
$\displaystyle=\frac{d-1}{d-2}\bigl(u^{1-d}|\Phi|^{2}\bigr)\zeta\Delta\zeta$

$\displaystyle+\operatorname{div}\Bigl(u^{-1}\langle c\,D_{d}\Phi,\Phi\rangle+\frac{1}{2}u^{d-2}\nabla\bigl(u^{1-d}|\Phi|^{2}\bigr)\Bigr).$

###### Proof.

With $\varphi=u^{-d/2}\Phi$, we have

$\partial_{j}\varphi=u^{-d/2}\Bigl(\partial_{j}\Phi-\frac{d}{2}u^{-1}(\partial_{j}u)\Phi\Bigr),\qquad D_{d}\varphi=u^{-d/2}\Bigl(D_{d}\Phi-\frac{d}{2}u^{-1}c(\nabla u)\Phi\Bigr).$

Inserting both expressions into ( 4.1 ) and using $c_{j}^{*}=-c_{j}$, we find

$\displaystyle u^{d-1}|\mathcal{T}\varphi|^{2}-\frac{d-1}{d}u^{-1}|D_{d}\Phi|^{2}$
$\displaystyle=u^{-1}\bigl(|\nabla\Phi|^{2}-|D_{d}\Phi|^{2}\bigr)-u^{-2}\langle c(\nabla u)D_{d}\Phi,\Phi\rangle$

$\displaystyle\quad-\frac{d}{2}u^{-2}\nabla u\cdot\nabla|\Phi|^{2}+\frac{d(d-1)}{4}u^{-3}|\nabla u|^{2}|\Phi|^{2}.$

On the other hand, since $D_{d}^{2}=-\Delta$ and $-\langle\Delta\Phi,\Phi\rangle=|\nabla\Phi|^{2}-\frac{1}{2}\Delta|\Phi|^{2}$, we compute

$\operatorname{div}\bigl(u^{-1}\langle c\,D_{d}\Phi,\Phi\rangle\bigr)=-u^{-2}\langle c(\nabla u)D_{d}\Phi,\Phi\rangle+u^{-1}\Bigl(|\nabla\Phi|^{2}-|D_{d}\Phi|^{2}-\frac{1}{2}\Delta|\Phi|^{2}\Bigr).$

Subtracting this divergence from the previous display, we are left with the scalar expression, written in terms of $f=u^{1-d}|\Phi|^{2}$,

$\frac{1}{2}u^{-1}\Delta(u^{d-1}f)-\frac{d}{2}u^{-2}\nabla u\cdot\nabla(u^{d-1}f)+\frac{d(d-1)}{4}u^{d-4}|\nabla u|^{2}f.$

Using the product rule and the identity

$\zeta\Delta\zeta=\frac{d-2}{2}u^{d-3}\Bigl(\Delta u+\frac{d-4}{2}u^{-1}|\nabla u|^{2}\Bigr),$

we obtain $\frac{1}{2}\operatorname{div}(u^{d-2}\nabla f)+\frac{d-1}{d-2}f\,\zeta\Delta\zeta$. This proves ( 4.2 ).
∎

Next we establish local $C^{2,\alpha}$ regularity and decay at infinity for solutions of ( 1.10 ). Set $Z=(U,V)$ and $\rho=|Z|=(|U|^{2}+|V|^{2})^{1/2}$.

###### Lemma 4.2 .

Let $d\geq 3$. Every solution $Z=(U,V)\in\mathcal{X}_{d}^{2}$ of ( 1.10 ) belongs to $C^{2,\alpha}_{\mathrm{loc}}(\mathbb{R}^{d};\mathbb{C}^{2N_{d}})$ for all $0<\alpha<\nu$, and there exists a constant $C>0$ such that, for all $x\in\mathbb{R}^{d}$,

(4.3)

$|Z(x)|\leq C(1+|x|)^{1-d},\qquad|\nabla Z(x)|\leq C(1+|x|)^{-d}.$

###### Proof.

Set $\widetilde{T}(f,g)=(T_{d}g,T_{d}f)$ and $M=\operatorname{diag}(|U|^{\nu}I_{N_{d}},|V|^{\nu}I_{N_{d}})$. Then $Z=\widetilde{T}(MZ)$ and $|M|\leq\rho^{\nu}\in L^{d}(\mathbb{R}^{d})$. Suppose $Z\in L^{r}$, starting with $r=q$, and choose a finite $s>r$ with $1/s+1/d\geq 1/r$. Split $M=M_{b}+M_{s}$, with $M_{b}$ bounded and
[... 23031 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:29:03

````
command:
cd /WORK; mkdir -p work; cat > notes.md <<'E'
# notes (session 2026-12-28, start 06:26 UTC)
Metric g=lambda^2dx^2, A,C rescaled spinors |A|^2=a,|C|^2=c=1-a, y=grad a, X=y+(2/d)B, t=1-2a, e=t+4ac gam, u=1+2a gam, v=1-2c gam,
al_k=T_kA, be_k=T_kC. R:=grad P+4 gam P y = eX-2Lam(B,.), |R|^2<=4 P T.
KEY closed form (derived by hand, to test numerically): S1=div Y, Y=grad P/2-4 gam P B:
S1 = 2P[(d-1)/d(2 gam t+4ac gam^2) -(d^2-d+2)gam^2|y|^2 - E0] -2d gam gradP.X+(d-2)gam y.gradP + (1/2) sum_k Q(T_k,T_k)
Q(al,be)=2c|al|^2+2a|be|^2+8<A,al><C,be>-2 sum_j(<c_j be,A>+<c_j C,al>)^2-4<c_B be,al>
Scheme: (i) E0+S1/2>= chi|X|^2 all d. (ii) regime 1 (s near 1): Seo f(s) with kappa near kappa_min + m S1.
(iii) regime 2 (larger s): exact: avg w = omega + avg G (X.B+(2/d)P), G=|h'-2d gam h| (h=h_d). Cauchy-Schwarz with avg chi|X|^2<=(d-1)/d(1-s^-2).
Large d: regime 1 good for log(s^d)<=3/d, regime 2 for >=1/(2d). So overlap.
E
cat > work/scal.py <<'E'
import numpy as np
from scipy.special import betainc, beta
def setup(d,n=4000):
    # nodes in x: a = via logit grid to resolve tails
    b=1/(d-1)
    from numpy.polynomial.legendre import leggauss
    # logistic variable z=log(c/a) , a=1/(1+e^z)
    zz=np.linspace(0,60+0*d,200001)
    a=1/(1+np.exp(zz)); c=1-a
    N=a**(1+b)+c**(1+b)
    w=N**(1-d); gam=(c**b-a**b)/(2*N)
    # weight (ac)^{d/2-1} da, da=-ac dz
    W=(a*c)**(d/2)/( .25**(d/2))
    om=np.trapezoid(W*w,zz)/np.trapezoid(W,zz)
    # h = d/(2 (ac)^{d/2}) int_0^a (ac)^{d/2-1}(om-w) ds = d/2 int_z^inf W(om-w)/W(z)
    f=(om-w)
    # stable backward recursion
    dz=zz[1]-zz[0]
    h=np.zeros_like(zz); h[-1]=om-1
    lac=np.log(a*c)
    r=np.exp(d/2*(lac[1:]-lac[:-1]))
    H=2/d*h[-1]
    out=np.zeros_like(zz); out[-1]=H
    for i in range(len(zz)-2,-1,-1):
        H=H*r[i]+dz*.5*(f[i]+r[i]*f[i+1]); out[i]=H
    h=out*d/2
    hp=(om-w-(1-2*a)*h)*d/(2*a*c)
    return a,c,w,gam,om,h,hp
if __name__=="__main__":
    print("d om kmin(1+k) d/2 | M1 reg1 max logM*d | S | reg2 min logM*d, logom*d, max(ch)-(om-1)")
    for d in [3,4,5,6,7,8,9,10,12,15,20,30,50,100,300,1000,3000]:
        a,c,w,g,om,h,hp=setup(d)
        k1=(d-1)/om*np.max(c*h)
        den=1-4*d*(d-2)*a*c*g**2
        G=np.abs(hp-2*d*g*h)
        S=(d-1)/d*np.max(G**2*(a*c)**2/den)
        dl=np.linspace(0,np.log(om),200001)[1:]
        r1=k1*(-np.expm1(-2*dl/d))<= -np.expm1(-dl)
        r2=om*(-np.expm1(-dl))>=2*np.sqrt(S*(d-1)/d*(-np.expm1(-2*dl/d)))
        m1=dl[np.argmin(r1)] if not r1.all() else dl[-1]
        m2=dl[np.argmax(r2)] if r2.any() else 9e9
        print(d,round(om,5),round(k1,4),d/2,'|',round(m1*d,4),'|',round(S,5),round(min(den),3),'|',round(m2*d,4),r2[-1],round(np.log(om)*d,3),np.max(c*h)-om+1, np.max(hp-0*h), np.min(G))
E
/TOOLS/python3 -I work/scal.py
````

### TOOL CALL Bash  2026-12-28T06:29:03

````
command:
cd /WORK; cat jet.py; cat chk3.py
````

### TOOL RESULT  2026-12-28T06:29:05

````
/WORK/work/scal.py:13: RuntimeWarning: invalid value encountered in divide
  W=(a*c)**(d/2)/( .25**(d/2))
d om kmin(1+k) d/2 | M1 reg1 max logM*d | S | reg2 min logM*d, logom*d, max(ch)-(om-1)
3 1.69765 0.8219 1.5 | 1.5877 | 0.13712 0.845 | 0.2693 True 1.588 1.1772933850018319e-08 0.0 1.8140836421186965
4 1.76715 1.3023 2.0 | 2.2775 | 0.16288 0.774 | 0.3329 True 2.277 2.3014432248835703e-08 0.0 1.8628330588459292
5 1.81083 1.7911 2.5 | 2.9689 | 0.18021 0.731 | 0.3732 True 2.969 3.8007616054436255e-08 0.0 1.891704252655475
6 1.84078 2.2838 3.0 | 3.6611 | 0.19271 0.703 | 0.4007 True 3.661 5.675243586189538e-08 38036486953.96348 1.9106766544467702
7 1.86257 2.7786 3.5 | 4.3537 | 0.20213 0.683 | 0.4205 True 4.354 7.924843115070246e-08 0.0 1.9240541238238706
8 1.87913 3.2749 4.0 | 4.534 | 0.20948 0.668 | 0.4354 True 5.046 1.0549516704649875e-07 0.0 1.9339765574414258
9 1.89213 3.772 4.5 | 4.2924 | 0.21537 0.656 | 0.447 True 5.739 1.3549263333523243e-07 0.0 1.9416217127495403
10 1.90262 4.2697 5.0 | 4.1168 | 0.2202 0.647 | 0.4563 True 6.432 1.6924045076471828e-07 -1.6115146189113743 1.9476890805118252
12 1.91847 5.2663 6.0 | 3.8784 | 0.22764 0.633 | 0.4701 True 7.818 2.4798715558826956e-07 76072973907.92696 1.9567037874192685
15 1.93448 6.7629 7.5 | 3.6655 | 0.23533 0.619 | 0.4839 True 9.898 3.942336358475629e-07 95091217384.90869 1.9656085824259906
20 1.95064 9.2596 10.0 | 3.4742 | 0.24329 0.604 | 0.4976 True 13.363 7.129800431160405e-07 -1.7384404138079388 1.9743966952921
30 1.96695 14.2564 15.0 | 3.301 | 0.25152 0.59 | 0.5111 True 20.295 1.631725954687191e-06 190182434769.81738 1.9830617761958402
50 1.9801 24.2539 25.0 | 3.1736 | 0.25833 0.578 | 0.5219 True 34.157 4.59421926879422e-06 0.0 1.9899013067644855
100 1.99003 49.2528 50.0 | 3.0812 | 0.26361 0.57 | 0.5302 True 68.815 1.8562901901608697e-05 0.0 1.9949751598197896
300 1.99667 149.2758 150.0 | 2.926 | 0.26909 0.564 | 0.5394 True 207.444 0.00016818229484938385 0.0 1.998330561395889
1000 1.999 500.1859 500.0 | 0.0035 | 1.15499 0.562 | 2.3169 True 692.647 0.001872423427667913 0.0 1.9994997499424016
3000 nan nan 1500.0 | nan | nan 0.561 | 27000000000000.0 False nan nan nan nan
````

### TOOL RESULT  2026-12-28T06:29:05

````
# Pointwise jet algebra in metric g=lambda^2 dx^2. A=lam^{1/2}H, C=lam^{1/2}J, |A|^2=a, |C|^2=1-a.
# DA=-d g c(da)A+(1+2ag)C, DC=-d g c(da)C+(1-2(1-a)g)A, grad_k = T_k -(1/d)c_k D, da = X-(2/d)B
# Y = 1/2 grad P - 4 g P B, P=a(1-a)-|B|^2. Returns quadratic polynomials in z=(TA,TC) on the constraint space.
import numpy as np
from scalar import gam
from scipy.linalg import null_space
def octL():
    T=[(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]
    M=np.zeros((8,8,8))
    for j in range(8): M[0,j,j]=1; M[j,j,0]=1
    for j in range(1,8): M[j,0,j]=-1
    for (i,j,k) in T:
        for (x,y,z) in ((i,j,k),(j,k,i),(k,i,j)): M[x,z,y]=1; M[y,z,x]=-1
    return [M[i] for i in range(1,8)]
def cliff(d):
    """real skew c_j, plus projections (SA,SC) onto the subspaces for A and C"""
    L=octL()
    if d==3:
        i=np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0.]]);j=np.array([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0.]])
        return [i,j,i@j],None
    if d in(5,6,7): return L[:d],None
    if d==4: return L[:4],None
    J2=np.array([[0,-1],[1,0.]])
    c8=[np.block([[np.zeros((8,8)),-l.T],[l,np.zeros((8,8))]]) for l in L]+[np.block([[np.zeros((8,8)),-np.eye(8)],[np.eye(8),np.zeros((8,8))]])]
    # l skew: -l.T=l ; block [[0,l],[l,0]] squares to l^2=-1 and anticommutes with last
    G=np.diag([1.]*8+[-1.]*8)
    if d==8: return c8,(G,1)
    if d==9: return [np.kron(J2,G)]+[np.kron(np.eye(2),c) for c in c8],None
    if d in(10,11):
        q,_=cliff(3); return [np.kron(q[i],G) for i in range(d-8)]+[np.kron(np.eye(4),c) for c in c8],None
    raise ValueError
class Jet:
    def __init__(s,d,rng=None):
        s.d=d; s.c,ch=cliff(d); s.n=s.c[0].shape[0]; s.CC=np.array(s.c)
        for i in range(d):
            for j in range(d): assert np.allclose(s.c[i]@s.c[j]+s.c[j]@s.c[i],-2*(i==j)*np.eye(s.n))
        s.PA=s.PC=np.eye(s.n)
        if ch is not None: s.PA=(np.eye(s.n)+ch[0])/2; s.PC=(np.eye(s.n)-ch[0])/2
    def build(s,A,C):
        d,n,c=s.d,s.n,s.CC
        a=A@A; b=C@C; assert abs(a+b-1)<1e-12
        g=gam(d,a); e1=1+2*a*g; e2=1-2*b*g
        cC=np.einsum('kij,j->ki',c,C); cA=np.einsum('kij,j->ki',c,A)
        B=cC@A; P=a*b-B@B
        N=2*d*n; iA=lambda k:slice(k*n,(k+1)*n); iC=lambda k:slice((d+k)*n,(d+k+1)*n)
        rows=[]
        tA=np.zeros((n,N)); tC=np.zeros((n,N))
        for k in range(d): tA[:,iA(k)]=c[k]; tC[:,iC(k)]=c[k]
        cons=[tA,tC]
        R=np.zeros((d,N))
        for k in range(d): R[k,iA(k)]=A*e2; R[k,iC(k)]=C*e1
        cons.append(R)
        if not np.allclose(s.PA,np.eye(n)):
            cons.append(np.kron(np.eye(d),np.eye(n)-s.PA)@np.eye(N)[:d*n]); cons.append(np.kron(np.eye(d),np.eye(n)-s.PC)@np.eye(N)[d*n:])
        Z=null_space(np.vstack(cons)); m=Z.shape[1]
        # affine maps in y: arrays (...,m+1), last=const
        def aff(M): return np.concatenate([M@Z,np.zeros((M.shape[0],1))],1)
        TA=np.stack([aff(np.eye(N)[iA(k)]) for k in range(d)]); TC=np.stack([aff(np.eye(N)[iC(k)]) for k in range(d)])
        X=(2/e1)*np.einsum('i,kim->km',A,TA) if a>.01 else -(2/e2)*np.einsum('i,kim->km',C,TC)
        da=X.copy(); da[:,-1]-=2/d*B
        GA=-d*g*np.einsum('ki,km->im',cA,da); GA[:,-1]+=e1*C
        GC=-d*g*np.einsum('ki,km->im',cC,da); GC[:,-1]+=e2*A
        cGA=np.einsum('kij,jm->kim',c,GA); cGC=np.einsum('kij,jm->kim',c,GC)
        dA=TA-cGA/d; dC=TC-cGC/d
        assert np.allclose(2*np.einsum('i,kim->km',A,dA),da)
        assert np.allclose(-2*np.einsum('i,kim->km',C,dC),da)
        dB=np.einsum('jim,ki->kjm' if 0 else 'ji,kim->kjm',cC,dA)+np.einsum('ji,kim->kjm',-cA,dC) # d_k B_j ; <c_j dC,A>=-<dC,c_j A>
        dP=(1-2*a)*da-2*np.einsum('j,kjm->km',B,dB)
        q=lambda U,V:(lambda M:(M+M.T)/2)(np.tensordot(U,V,axes=(list(range(U.ndim-1)),list(range(V.ndim-1)))))
        one=np.zeros((m+1,m+1)); one[-1,-1]=1
        Tq=q(TA,TA)+q(TC,TC); XX=q(X,X)
        E0=Tq-d*(d-1)*g*g*(XX+4*P/d**2*one)
        # F_A=2|C|^2A-2B_j c_jC ; F_C=2|A|^2C+2B_j c_jA
        BcC=B@cC; Bc
[... 2507 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:30:28

````
command:
cd /WORK; cat > work/tS1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from jet import *
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def Qf(c,A,C,B,al,be):
    a=A@A;cc=C@C
    L=np.array([(ck@be)@A+(ck@C)@al for ck in c]); cB=sum(B[j]*c[j] for j in range(len(c)))
    return 2*cc*al@al+2*a*be@be+8*(A@al)*(C@be)-2*L@L-4*(cB@be)@al, L
for d in (3,4,5,6,7,8,9,10):
    J=Jet(d); e1=0;e2=0;e3=0;e4=-9
    for _ in range(12):
        a=rng.uniform(.02,.98); A,C=J.sample(rng,a); r=J.build(A,C); g=r['g'];P=r['P'];m=r['m'];c=1-a;t=1-2*a
        y=np.append(rng.normal(size=m)*rng.uniform(.1,3),1)
        TA,TC,X,da,dA,dC=[np.tensordot(M,y,1) for M in r['jets']]
        B=np.einsum('kij,j->ki',J.CC,C)@A
        Q=0;R=np.zeros(d);uv=(1+2*a*g)*(1-2*c*g);e=t+4*a*c*g
        for k in range(d):
            q,L=Qf(J.c,A,C,B,TA[k],TC[k]); Q+=q; R[k]=-2*(B@L)
        R+=e*X
        E0=y@r['E0']@y
        S=2*P*((d-1)/d*(1-uv)-(d-1)*(d+2)*g*g*da@da-E0)-2*d*g*(R-4*g*P*da)@X+(d-2)*g*da@R+.5*Q
        S1=y@r['S1']@y
        e1=max(e1,abs(S-S1)/(1+abs(S1)))
        bd=2*np.sqrt(P)*(np.sqrt(c)*np.sqrt((TA**2).sum())+np.sqrt(a)*np.sqrt((TC**2).sum()))
        e4=max(e4,np.linalg.norm(R)/bd)
    # mu : min of Q/(sqrt(P)|al||be|)
    best=0
    n=J.n
    for tr in range(25):
        a=rng.uniform(.02,.98); A,C=J.sample(rng,a,frac=[None,.01,.1,.5,.9,1][tr%6]); B=np.einsum('kij,j->ki',J.CC,C)@A; P=a*(1-a)-B@B
        if P<1e-9: continue
        E=np.eye(2*n); 
        M=np.array([[0.]*(2*n)]*(2*n))
        f=lambda v:Qf(J.c,A,C,B,v[:n],v[n:])[0]
        dg=np.array([f(E[i]) for i in range(2*n)])
        for i in range(2*n):
            for j in range(i): M[i,j]=M[j,i]=(f(E[i]+E[j])-dg[i]-dg[j])/2
        M+=np.diag(dg)
        # want smallest mu: M+ mu sqrtP |al||be|>=0 <=> for some... min over scale s: M + mu sqrtP/2 (s|al|^2+|be|^2/s) psd for all s
        for s in np.exp(np.linspace(-5,5,41)):
            W=np.concatenate([np.full(n,s**-.5),np.full(n,s**.5)])
            ev=np.linalg.eigvalsh(M*W[:,None]*W[None,:])[0]
            best=min(best,2*ev/np.sqrt(P))
    print(d,'S1 err',e1,'R ratio',e4,'mu',best,flush=True)
E
/TOOLS/python3 -I work/tS1.py $PWD
````

### TOOL RESULT  2026-12-28T06:31:03

````
3 S1 err 7.221685957756944e-16 R ratio 0.6012113581046058 mu -4.000000000005047
4 S1 err 3.216616077591544e-15 R ratio 0.37054503246172027 mu -4.000000000009172
5 S1 err 3.9051131881076334e-15 R ratio 0.29727243306030016 mu -4.000000000002424
6 S1 err 1.5919066320010195e-15 R ratio 0.26668957829594747 mu -4.000000000003015
7 S1 err 4.796068999271544e-15 R ratio 0.41550395720603955 mu -4.000000000035127
/WORK/work/tS1.py:25: RuntimeWarning: invalid value encountered in sqrt
  bd=2*np.sqrt(P)*(np.sqrt(c)*np.sqrt((TA**2).sum())+np.sqrt(a)*np.sqrt((TC**2).sum()))
/WORK/work/tS1.py:26: RuntimeWarning: divide by zero encountered in scalar divide
  e4=max(e4,np.linalg.norm(R)/bd)
8 S1 err 1.170943428789569e-14 R ratio inf mu 0
9 S1 err 4.544439556686034e-15 R ratio 0.14307740225139776 mu -4.000000000012309
10 S1 err 1.1871459930665756e-14 R ratio 0.11943119245198187 mu -4.000000000021134
````

### TOOL CALL Bash  2026-12-28T06:31:29

````
command:
cd /WORK; cat > work/lb.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/work')
import numpy as np, itertools
from scal import setup
def forms(d,K,mr,NP=40,sub=None):
    a,c,w,g,om,h,hp=setup(d)
    idx=np.unique(np.concatenate([np.linspace(1,30000,150).astype(int),np.linspace(30000,150000,120).astype(int)]))
    a,c,w,g,h,hp=[v[idx][:,None] for v in (a,c,w,g,h,hp)]
    ph=np.sin(np.linspace(0,1,NP+1)*np.pi/2)[None,:]**2; P=a*c*ph; b=np.sqrt(a*c-P)
    t=1-2*a; G=-(hp-2*d*g*h); u=1+2*a*g; v=1-2*c*g
    kH=np.sqrt(d/(4*(d-1)*a))*u; kJ=np.sqrt(d/(4*(d-1)*c))*v
    def lb(LH,LJ,CT,m):   # LH p^2+LJ q^2 - CT*(x^2+4P/d^2)+ m S1lower ; variables (w=sqrtP,p,q,x)
        o=np.ones_like(P); sP=np.sqrt(P); m=m*o
        M=np.zeros(P.shape+(4,4))
        CP=-4*CT/d**2+m*(2*(d-1)/d)*(2*g*t-8*a*c*g*g/d+8*g*g*P*(d+1)/d)
        M[...,0,0]=CP
        M[...,1,1]=LH-2*m*P; M[...,2,2]=LJ-2*m*P
        M[...,3,3]=-CT+m*4*(d+1)*g*g*P
        M[...,1,2]=-m*sP
        RX=m*(d+2)*g; RB=m*(2*(d-2)/d)*g*b
        M[...,1,3]=-RX*sP*np.sqrt(c); M[...,2,3]=-RX*sP*np.sqrt(a)
        M[...,0,1]=-RB*np.sqrt(c); M[...,0,2]=-RB*np.sqrt(a)
        M[...,0,3]=-m*(4/d)*(d-2)*(d+1)*g*g*b*sP
        M=(M+np.swapaxes(np.triu(M,1),-1,-2))
        # substitute p=kH x+p', q=kJ x+q'
        Tm=np.zeros(P.shape+(4,4)); 
        for i in range(4): Tm[...,i,i]=1
        Tm[...,1,3]=kH; Tm[...,2,3]=kJ
        N=np.swapaxes(Tm,-1,-2)@M@Tm
        D=np.sqrt(np.maximum(np.abs(np.diagonal(N,axis1=-2,axis2=-1)),1e-300))
        return N/(D[...,:,None]*D[...,None,:])
    al=(d-1)/om
    N2=lb(K-al*c*h,K+al*a*h,-al/2*G+K*d*(d-1)*g*g,mr*K)
    N1=lb(1.,1.,d*(d-1)*g*g,.5)
    return a[:,0],P,N1,N2
def cop(N):
    best=np.full(N.shape[:2],9.)
    for r in (1,2,3,4):
        for S in itertools.combinations(range(4),r):
            s=N[...,S,:][...,:,S]; ev,V=np.linalg.eigh(s)
            pos=(V>=-1e-12).all(-2)|(V<=1e-12).all(-2)
            best=np.minimum(best,np.where(pos,ev,9.).min(-1))
    return best
if __name__=="__main__":
    d=int(sys.argv[2])
    out=[]
    for k0 in (.1,.2,.3,.4,.5):
        for mr in (.5,.4,.3,.6):
            a,P,N1,N2=forms(d,d/2-k0,mr); m2=cop(N2); i=np.unravel_index(m2.argmin(),m2.shape)
            out.append(f"{k0},{mr}:{m2.min():.3f}@a={a[i[0]]:.3g},P/ac={P[i]/(a[i[0]]*(1-a[i[0]])):.2f}")
    m1=cop(N1);i=np.unravel_index(m1.argmin(),m1.shape)
    print(d,'I1',m1.min(),a[i[0]],P[i],'\n  ','\n   '.join('  '.join(out[j:j+4]) for j in range(0,len(out),4)))
E
for d in 5 6 8 12 20 50 200; do OMP_NUM_THREADS=1 timeout 110 /TOOLS/python3 -I work/lb.py $PWD $d > work/lb_$d.log 2>&1 & done; wait; cat work/lb_*.log | grep -v Warn
````

### TOOL RESULT  2026-12-28T06:31:34

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 /TOOLS/python3 -I work/lb.py $PWD $d > work/lb_$d.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 /TOOLS/python3 -I work/lb.py $PWD $d > work/lb_$d.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 110 /TOOLS/python3 -I work/lb.py $PWD $d > work/lb_$d.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 timeout 110 /TOOLS/python3 -I work/lb.py $PWD $d > work/lb_$d.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 /TOOLS/python3 -I work/lb.py $PWD $d > work/lb_$d.log 2>&1
[6]-  Done                    OMP_NUM_THREADS=1 timeout 110 /TOOLS/python3 -I work/lb.py $PWD $d > work/lb_$d.log 2>&1
[7]+  Done                    OMP_NUM_THREADS=1 timeout 110 /TOOLS/python3 -I work/lb.py $PWD $d > work/lb_$d.log 2>&1
12 I1 0.6666666729166664 0.4999250000005625 0.2499999943750001 
   0.1,0.5:0.667@a=0.47,P/ac=1.00  0.1,0.4:0.750@a=0.381,P/ac=1.00  0.1,0.3:0.823@a=0.326,P/ac=1.00  0.1,0.6:0.571@a=0.5,P/ac=1.00
   0.2,0.5:0.666@a=0.381,P/ac=1.00  0.2,0.4:0.749@a=0.34,P/ac=1.00  0.2,0.3:0.823@a=0.3,P/ac=1.00  0.2,0.6:-2.609@a=0.031,P/ac=0.95
   0.3,0.5:0.666@a=0.326,P/ac=1.00  0.3,0.4:0.749@a=0.3,P/ac=1.00  0.3,0.3:0.822@a=0.264,P/ac=1.00  0.3,0.6:-2.793@a=0.0276,P/ac=0.85
   0.4,0.5:0.665@a=0.288,P/ac=1.00  0.4,0.4:0.748@a=0.264,P/ac=1.00  0.4,0.3:0.821@a=0.241,P/ac=1.00  0.4,0.6:-2.178@a=0.0328,P/ac=0.79
   0.5,0.5:-4.819@a=0.0162,P/ac=0.79  0.5,0.4:0.746@a=0.23,P/ac=1.00  0.5,0.3:0.820@a=0.209,P/ac=1.00  0.5,0.6:-2.900@a=0.0369,P/ac=0.76
20 I1 0.6666666729166664 0.4999250000005625 0.2499999943750001 
   0.1,0.5:-1.121@a=0.0205,P/ac=0.90  0.1,0.4:0.749@a=0.313,P/ac=1.00  0.1,0.3:0.822@a=0.276,P/ac=1.00  0.1,0.6:-3.964@a=0.0205,P/ac=0.65
   0.2,0.5:-1.473@a=0.00791,P/ac=0.96  0.2,0.4:0.749@a=0.288,P/ac=1.00  0.2,0.3:0.822@a=0.252,P/ac=1.00  0.2,0.6:-2.834@a=0.0193,P/ac=0.58
   0.3,0.5:-1.860@a=0.00745,P/ac=0.73  0.3,0.4:-1.143@a=0.0144,P/ac=0.95  0.3,0.3:0.821@a=0.241,P/ac=1.00  0.3,0.6:-3.386@a=0.0465,P/ac=0.85
   0.4,0.5:-5.264@a=0.00946,P/ac=0.46  0.4,0.4:-6.384@a=0.00839,P/ac=0.69  0.4,0.3:0.821@a=0.219,P/ac=1.00  0.4,0.6:-12.116@a=0.012,P/ac=0.35
   0.5,0.5:-5.181@a=0.00302,P/ac=0.46  0.5,0.4:-4.616@a=0.0182,P/ac=0.73  0.5,0.3:-1.431@a=0.00791,P/ac=0.69  0.5,0.6:-36.714@a=0.0522,P/ac=0.88
200 I1 0.6666666729166664 0.4999250000005625 0.2499999943750001 
   0.1,0.5:-6.335@a=0.0013,P/ac=0.15  0.1,0.4:-1.399@a=0.00211,P/ac=0.01  0.1,0.3:-1.293@a=0.00187,P/ac=0.04  0.1,0.6:-1.291@a=0.00147,P/ac=0.05
   0.2,0.5:-3.145@a=0.012,P/ac=0.12  0.2,0.4:-1.225@a=0.00791,P/ac=0.04  0.2,0.3:-2.888@a=0.00198,P/ac=0.00  0.2,0.6:-2.093@a=0.0162,P/ac=0.18
   0.3,0.5:-4.893@a=0.00165,P/ac=0.00  0.3,0.4:-2.667@a=0.00138,P/ac=0.04  0.3,0.3:-1.409@a=0.00552,P/ac=0.00  0.3,0.6:-2.628@a=0.0328,P/ac=0.54
   0.4,0.5:-1.529@a=0.0144,P/ac=0.18  0.4,0.4:-4.314@a=0.00745,P/ac=0.01  0.4,0.3:-1.504@a=0.00745,P/ac=0.02  0.4,0.6:-1.267@a=0.0193,P/ac=0.24
   0.5,0.5:-7.048@a=0.0128,P/ac=0.12  0.5,0.4:-1.733@a=0.00122,P/ac=0.01  0.5,0.3:-2.973@a=0.00108,P/ac=0.07  0.5,0.6:-4.799@a=0.0465,P/ac=0.79
5 I1 0.6666666729166664 0.4999250000005625 0.2499999943750001 
   0.1,0.5:0.667@a=0.5,P/ac=1.00  0.1,0.4:0.750@a=0.5,P/ac=1.00  0.1,0.3:0.824@a=0.5,P/ac=1.00  0.1,0.6:0.571@a=0.5,P/ac=1.00
   0.2,0.5:0.667@a=0.5,P/ac=1.00  0.2,0.4:0.750@a=0.5,P/ac=1.00  0.2,0.3:0.824@a=0.485,P/ac=1.00  0.2,0.6:0.571@a=0.5,P/ac=1.00
   0.3,0.5:0.667@a=0.5,P/ac=1.00  0.3,0.4:0.750@a=0.396,P/ac=1.00  0.3,0.3:0.823@a=0.353,P/ac=1.00  0.3,0.6:0.571@a=0.5,P/ac=1.00
   0.4,0.5:0.666@a=0.34,P/ac=1.00  0.4,0.4:0.749@a=0.313,P/ac=1.00  0.4,0.3:0.822@a=0.288,P/ac=1.00  0.4,0.6:0.571@a=0.367,P/ac=1.00
   0.5,0.5:0.662@a=0.264,P/ac=1.00  0.5,0.4:0.746@a=0.252,P/ac=1.00  0.5,0.3:0.820@a=0.23,P/ac=1.00  0.5,0.6:0.567@a=0.288,P/ac=1.00
50 I1 0.6666666729166664 0.4999250000005625 0.2499999943750001 
   0.1,0.5:-3.568@a=0.0182,P/ac
[... 2124 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:47:32

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## Findings by ~07:00 UTC
- S1 closed form VERIFIED numerically d=3..10 (1e-15). Sharp bound Q>=-4 sqrt(P)|al||be| (numerically exact, mu=4). |R|<=2sqrtP(sqrt c|al|+sqrt a|be|).
- Regime 1 + regime 2 overlap for all d (work/scal.py). E0+S1/2>=0 has wide margin for all d.
- Regime 1 pointwise form is OK for d<=~20 with constant K=1+kappa=d/2-0.3, m=0.3K. FAILS for large d (d>~25) already at P=0, X||B, T minimal,
  g=d*gam>2.3: X^2 coefficient (d/2)(2+g t-g^2)-like + slack/(4a). Near s=1 h,k are forced, extra Yamabe test functions zeta_sigma have the wrong sign
  (T_H coefficient at a->0 becomes 1-sum nu cosh). So pointwise certificates cannot reach s=1 for large d. With a cutoff they give deficit <= C(4a*)^{d/2}.
- New closed quadratic field: q(a)[(X.B)X-|X|^2B/2] (div X and dX=(2/d)dB are first order). Gives +q t/2|X|^2 but cubic terms need sup T <= c. No sup bound known.
E
cat > work/dstar.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/work')
import numpy as np
from scal import setup
for d in map(int,sys.argv[2:]):
    a,c,w,g,om,h,hp=setup(d); t=1-2*a; G=-(hp-2*d*g*h); al=(d-1)/om; u=1+2*a*g; v=1-2*c*g
    ok=(a>1e-12); out=[]
    for dl in (1e-9,.2,.4,.55):
        K=-np.expm1(-dl/d)/-np.expm1(-2*dl/d**2)
        q=(K-al*c*h)*d*u*u/(4*(d-1)*a)+(K+al*a*h)*d*v*v/(4*(d-1)*c)+al/2*G-K*d*(d-1)*g*g
        i=np.argmin(np.where(ok,q,9e9)); out.append((dl,round(q[i]/d,4),round(d*g[i],2),float('%.3g'%a[i])))
    print(d,out,flush=True)
E
/TOOLS/python3 -I work/dstar.py $PWD 15 20 23 26 28 30 33 36 40 2>/dev/null
````

### TOOL RESULT  2026-12-28T06:47:33

````
Mon Dec 28 06:47:32 UTC 2026
15 [(1e-09, np.float64(0.805), np.float64(1.46), 0.0477), (0.2, np.float64(0.7933), np.float64(1.49), 0.0448), (0.4, np.float64(0.7809), np.float64(1.52), 0.0419), (0.55, np.float64(0.7709), np.float64(1.54), 0.0397)]
20 [(1e-09, np.float64(0.7354), np.float64(1.69), 0.0296), (0.2, np.float64(0.7202), np.float64(1.72), 0.0275), (0.4, np.float64(0.7038), np.float64(1.75), 0.0254), (0.55, np.float64(0.6906), np.float64(1.78), 0.0239)]
23 [(1e-09, np.float64(0.6915), np.float64(1.8), 0.0233), (0.2, np.float64(0.6742), np.float64(1.84), 0.0216), (0.4, np.float64(0.6553), np.float64(1.87), 0.0198), (0.55, np.float64(0.6399), np.float64(1.9), 0.0186)]
26 [(1e-09, np.float64(0.6471), np.float64(1.91), 0.0189), (0.2, np.float64(0.6275), np.float64(1.94), 0.0174), (0.4, np.float64(0.6061), np.float64(1.98), 0.016), (0.55, np.float64(0.5886), np.float64(2.01), 0.0149)]
28 [(1e-09, np.float64(0.6173), np.float64(1.97), 0.0166), (0.2, np.float64(0.5963), np.float64(2.01), 0.0153), (0.4, np.float64(0.5732), np.float64(2.04), 0.014), (0.55, np.float64(0.5543), np.float64(2.08), 0.0131)]
30 [(1e-09, np.float64(0.5876), np.float64(2.03), 0.0148), (0.2, np.float64(0.5651), np.float64(2.06), 0.0136), (0.4, np.float64(0.5405), np.float64(2.1), 0.0124), (0.55, np.float64(0.5203), np.float64(2.14), 0.0116)]
33 [(1e-09, np.float64(0.5434), np.float64(2.11), 0.0126), (0.2, np.float64(0.5188), np.float64(2.15), 0.0115), (0.4, np.float64(0.4918), np.float64(2.19), 0.0106), (0.55, np.float64(0.4698), np.float64(2.22), 0.00984)]
36 [(1e-09, np.float64(0.4998), np.float64(2.18), 0.0109), (0.2, np.float64(0.4732), np.float64(2.22), 0.00997), (0.4, np.float64(0.444), np.float64(2.26), 0.00911), (0.55, np.float64(0.4202), np.float64(2.29), 0.00848)]
40 [(1e-09, np.float64(0.4428), np.float64(2.27), 0.00912), (0.2, np.float64(0.4138), np.float64(2.31), 0.00838), (0.4, np.float64(0.3819), np.float64(2.35), 0.00765), (0.55, np.float64(0.3558), np.float64(2.38), 0.00712)]
````

### TOOL CALL Bash  2026-12-28T06:47:45

````
command:
cd /WORK; PY=/TOOLS/python3
for x in "50 60" "70 80" "90 100" "120 150" "200 300"; do OMP_NUM_THREADS=1 $PY -I work/dstar.py $PWD $x 2>/dev/null | sed 's/np.float64//g' > work/ds_${x// /_}.log & done; wait; cat work/ds_*.log
````

### TOOL RESULT  2026-12-28T06:47:46

````
[1]   Done                    OMP_NUM_THREADS=1 $PY -I work/dstar.py $PWD $x 2> /dev/null | sed 's/np.float64//g' > work/ds_${x// /_}.log
[2]   Done                    OMP_NUM_THREADS=1 $PY -I work/dstar.py $PWD $x 2> /dev/null | sed 's/np.float64//g' > work/ds_${x// /_}.log
[3]   Done                    OMP_NUM_THREADS=1 $PY -I work/dstar.py $PWD $x 2> /dev/null | sed 's/np.float64//g' > work/ds_${x// /_}.log
[4]-  Done                    OMP_NUM_THREADS=1 $PY -I work/dstar.py $PWD $x 2> /dev/null | sed 's/np.float64//g' > work/ds_${x// /_}.log
[5]+  Done                    OMP_NUM_THREADS=1 $PY -I work/dstar.py $PWD $x 2> /dev/null | sed 's/np.float64//g' > work/ds_${x// /_}.log
120 [(1e-09, (-0.2373), (2.98), 0.00231), (0.2, (-0.28), (3.02), 0.00215), (0.4, (-0.3261), (3.05), 0.002), (0.55, (-0.363), (3.08), 0.00189)]
150 [(1e-09, (-0.2273), (2.98), 0.00236), (0.2, (-0.2604), (3.01), 0.00224), (0.4, (-0.2955), (3.04), 0.00212), (0.55, (-0.3232), (3.06), 0.00203)]
200 [(1e-09, (0.0118), (2.79), 0.00354), (0.2, (-0.0041), (2.81), 0.00344), (0.4, (-0.0205), (2.82), 0.00334), (0.55, (-0.0332), (2.83), 0.00326)]
300 [(1e-09, (0.5692), (2.16), 0.0128), (0.2, (0.5667), (2.17), 0.0127), (0.4, (0.5641), (2.17), 0.0126), (0.55, (0.5622), (2.18), 0.0125)]
50 [(1e-09, (0.3081), (2.45), 0.0064), (0.2, (0.2736), (2.49), 0.00587), (0.4, (0.2358), (2.53), 0.00536), (0.55, (0.2048), (2.56), 0.00498)]
60 [(1e-09, (0.1857), (2.59), 0.00486), (0.2, (0.1469), (2.63), 0.00446), (0.4, (0.1044), (2.67), 0.00407), (0.55, (0.0696), (2.7), 0.00379)]
70 [(1e-09, (0.0767), (2.7), 0.00391), (0.2, (0.0346), (2.74), 0.00359), (0.4, (-0.0114), (2.78), 0.00328), (0.55, (-0.049), (2.82), 0.00306)]
80 [(1e-09, (-0.0181), (2.79), 0.00329), (0.2, (-0.0624), (2.83), 0.00303), (0.4, (-0.1108), (2.87), 0.00277), (0.55, (-0.1503), (2.91), 0.00258)]
90 [(1e-09, (-0.0977), (2.86), 0.00287), (0.2, (-0.1432), (2.9), 0.00265), (0.4, (-0.1928), (2.94), 0.00243), (0.55, (-0.233), (2.97), 0.00227)]
100 [(1e-09, (-0.1612), (2.92), 0.00259), (0.2, (-0.2068), (2.96), 0.0024), (0.4, (-0.2563), (2.99), 0.00221), (0.55, (-0.2964), (3.03), 0.00207)]
````

### TOOL CALL Bash  2026-12-28T06:50:48

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## Simplification (07:00 UTC): NO need for Y/S1. Use field j(a) P B, j odd:
 -div(jPB) = jeP - j R.B - P(j'-(2d+4) gam j)(X.B-(2/d)|B|^2), R=grad P+4 gam P y = eX-2Lam(B,.), |R|<=2sqrtP(sqrt c|TA|+sqrt a|TC|)
 And M=mu/V0 >= 1-small is automatic: E0>=-(4(d-1)/d) gam^2 P. For M in [M0,1) use K slightly above d/2. So theorem = E1+(K-1)E0-div(jPB)>=0 for K near d/2
 (range K(M)=(1-1/M)/(1-M^{-2/d})) + regime 2 for larger M. X^2 form at P=0 is >=0 up to d~65-75 only.
E
cat > work/setup2.py <<'E'
import numpy as np
def setup(d,zmax=None,n=1500):
    """high accuracy h_d on grid z=log(c/a) by Gauss-Legendre panels; returns a,c,w,g,om,h,hp"""
    if zmax is None: zmax=60+6*d
    b=1/(d-1)
    # panels: fine near 0..20, coarser after
    ed=np.unique(np.concatenate([np.linspace(0,12,n),np.linspace(12,40,n//3),np.linspace(40,zmax,n//3)]))
    x,wt=np.polynomial.legendre.leggauss(8)
    def fn(z):
        a=1/(1+np.exp(z)); lc=-np.log1p(np.exp(-z)); la=-z+lc
        S=np.exp((1+b)*la)+np.exp((1+b)*lc)
        N1=np.expm1(np.log(S))
        lw=(1-d)*np.log(S)
        return a,la,lc,lw,(np.exp(b*lc)-np.exp(b*la))/(2*S)
    hh=(ed[1:]-ed[:-1])/2; mid=(ed[1:]+ed[:-1])/2
    Z=mid[:,None]+hh[:,None]*x[None,:]
    a,la,lc,lw,g=fn(Z); lW=(la+lc)*d/2
    a0,la0,lc0,lw0,g0=fn(ed); lW0=(la0+lc0)*d/2
    om=1+ (np.exp(lW-lW0[0])*np.expm1(lw)*wt).sum(1)@hh/((np.exp(lW-lW0[0])*wt).sum(1)@hh)
    f=(om-1)-np.expm1(lw)
    I=(np.exp(lW-lW0[:-1,None])*f*wt).sum(1)*hh
    H=np.zeros(len(ed)); H[-1]=2/d*(om-1)
    for i in range(len(ed)-2,-1,-1): H[i]=I[i]+H[i+1]*np.exp(lW0[i+1]-lW0[i])
    h=H*d/2; c0=1-a0
    hp=(om-1-np.expm1(lw0)-(1-2*a0)*h)*d/(2*a0*c0)
    # small a: use direct series limit when cancellation is bad
    bad=a0<1e-7
    if bad.any():
        # h'(a) = [om-w-t h] d/(2ac); expand: h' solves h'(1+2/d)=2h-w' at leading order
        hp[bad]=(2*h[bad]-2*d*g0[bad]*np.exp(lw0[bad]))/(1+2/d)
    return a0,c0,np.exp(lw0),g0,om,h,hp
E
cat > work/ek.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/work')
import numpy as np, itertools
from setup2 import setup
from lb import cop
def EK(d,K,kj,S,sub,NP=24,parts=False):
    a,c,w,g,om,h,hp=[v[sub][:,None] if np.ndim(v) else v for v in S]
    t=1-2*a; al=(d-1)/om; G=-(hp-2*d*g*h); u=1+2*a*g; v=1-2*c*g; e=t+4*a*c*g
    LH=K-al*c*h; LJ=K+al*a*h; CT=K*d*(d-1)*g*g-al/2*G
    gp=None
    # gamma' : gamma=(c^b-a^b)/(2S), S'=(1+b)(a^b-c^b) = -2(1+b) gamma S -> gamma' = -(b/2)(c^{b-1}+a^{b-1})/S + 2(1+b)gamma^2
    b_=1/(d-1); SS=a**(1+b_)+c**(1+b_)
    gp=-(b_/2)*(c**(b_-1)+a**(b_-1))/SS+2*(1+b_)*g*g
    j=4*kj*g*g; jp=8*kj*g*gp
    ph=(np.linspace(0,1,NP+1)[None,:])**2; P=a*c*ph; B=np.sqrt(np.maximum(a*c-P,0)); sP=np.sqrt(P)
    D=jp-(2*d+4)*g*j
    M=np.zeros(P.shape+(4,4))
    M[...,0,0]=-4*CT/d**2+j*e+D*(2/d)*B*B
    M[...,1,1]=LH; M[...,2,2]=LJ; M[...,3,3]=-CT
    M[...,0,1]=-j*B*np.sqrt(c); M[...,0,2]=-j*B*np.sqrt(a); M[...,0,3]=-np.abs(D)*sP*B/2
    M=M+np.swapaxes(np.triu(M,1),-1,-2)
    kH=np.sqrt(d/(4*(d-1)*a))*u; kJ=np.sqrt(d/(4*(d-1)*c))*v
    Tm=np.zeros(P.shape+(4,4)); 
    for i in range(4): Tm[...,i,i]=1
    Tm[...,1,3]=kH; Tm[...,2,3]=kJ
    N=np.swapaxes(Tm,-1,-2)@M@Tm
    Dg=np.sqrt(np.maximum(np.abs(np.diagonal(N,axis1=-2,axis2=-1)),1e-300))
    return a[:,0],P,N/(Dg[...,:,None]*Dg[...,None,:])
def Kof(d,x): # x = d*log M
    if abs(x)<1e-9: return d/2
    return np.expm1(-x/d)/np.expm1(-2*x/d**2)
if __name__=="__main__":
    for d in map(int,sys.argv[2:]):
        S=setup(d); a=S[0]; n=len(a); sub=np.unique(np.concatenate([np.arange(1,n,6),[n-1]])); sub=sub[a[sub]>1e-300]
        for x in (-.3,0,.3,.55):
            K=Kof(d,x); r=[]
            for s in (1.,.9,.8,.6,.4):
                kj=s*(K-1.5); A,P,N=EK(d,K,kj,S,sub); m=cop(N); i=np.unravel_index(m.argmin(),m.shape)
                r.append(f"{s}:{m.min():.3f}@g{d*S[3][sub][i[0]]:.2f},{P[i]/A[i[0]]:.2f}")
            print(d,x,round(K-d/2,3),'  '.join(r),flush=True)
E
PY=/TOOLS/python3
for x in "5 6" "8 12" "20 30" "40 50" "60 66" "70 75"; do OMP_NUM_THREADS=1 timeout 100 $PY -I work/ek.py $PWD $x > work/ek_${x// /_}.log 2>&1 & done; wait; cat work/ek_5_6.log work/ek_8_12.log work/ek_20_30.log work/ek_40_50.log work/ek_6*.log work/ek_7*.log | grep -v Warn
````

### TOOL RESULT  2026-12-28T06:50:52

````
Mon Dec 28 06:50:48 UTC 2026
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/ek.py $PWD $x > work/ek_${x// /_}.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/ek.py $PWD $x > work/ek_${x// /_}.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/ek.py $PWD $x > work/ek_${x// /_}.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/ek.py $PWD $x > work/ek_${x// /_}.log 2>&1
[5]-  Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/ek.py $PWD $x > work/ek_${x// /_}.log 2>&1
[6]+  Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/ek.py $PWD $x > work/ek_${x// /_}.log 2>&1
5 -0.3 0.046 1.0:0.847@g1.39,0.08  0.9:0.853@g1.41,0.08  0.8:-1.147@g2.33,0.03  0.6:-5.252@g1.91,0.34  0.4:-2.668@g1.64,0.49
5 0 0.0 1.0:0.850@g1.40,0.08  0.9:0.857@g1.43,0.08  0.8:-2.305@g2.34,0.25  0.6:-4.874@g1.91,0.08  0.4:-2.193@g1.66,0.44
5 0.3 -0.044 1.0:0.854@g1.41,0.08  0.9:0.861@g1.44,0.08  0.8:-1.335@g2.34,0.01  0.6:-3.499@g1.92,0.00  0.4:-4.530@g1.66,0.04
5 0.55 -0.08 1.0:0.857@g1.43,0.08  0.9:0.864@g1.45,0.08  0.8:-1.423@g2.34,0.11  0.6:-8.881@g1.95,0.17  0.4:-5.440@g1.68,0.03
6 -0.3 0.051 1.0:0.848@g1.45,0.11  0.9:0.854@g1.50,0.08  0.8:-1.028@g2.84,0.17  0.6:-4.077@g2.20,0.63  0.4:-2.287@g1.77,0.44
6 0 0.0 1.0:0.850@g1.48,0.08  0.9:0.856@g1.51,0.08  0.8:-1.001@g2.85,0.34  0.6:-1.842@g2.21,0.44  0.4:-2.470@g1.80,0.39
6 0.3 -0.049 1.0:0.852@g1.50,0.08  0.9:0.858@g1.52,0.08  0.8:-1.001@g2.85,0.11  0.6:-1.877@g2.20,0.06  0.4:-3.964@g1.82,0.34
6 0.55 -0.089 1.0:0.853@g1.50,0.08  0.9:0.860@g1.52,0.08  0.8:-1.000@g2.86,0.34  0.6:-3.021@g2.21,0.02  0.4:-5.447@g1.82,0.02
8 -0.3 0.057 1.0:0.859@g1.60,0.11  0.9:0.865@g1.63,0.11  0.8:-1.001@g3.66,0.21  0.6:-2.620@g2.54,0.08  0.4:-7.194@g1.96,0.25
8 0 0.0 1.0:0.859@g1.61,0.11  0.9:0.865@g1.64,0.11  0.8:-1.000@g3.67,0.25  0.6:-2.727@g2.56,0.01  0.4:-5.705@g1.98,0.25
8 0.3 -0.056 1.0:0.859@g1.63,0.11  0.9:0.865@g1.66,0.08  0.8:-1.000@g3.69,0.29  0.6:-2.163@g2.59,0.03  0.4:-2.948@g2.01,0.25
8 0.55 -0.101 1.0:0.859@g1.64,0.11  0.9:0.864@g1.68,0.08  0.8:-1.005@g3.70,0.44  0.6:-4.382@g2.62,0.09  0.4:-3.196@g2.04,0.29
12 -0.3 0.063 1.0:0.880@g1.80,0.11  0.9:0.884@g1.84,0.11  0.8:-1.000@g4.78,0.06  0.6:-2.709@g3.03,0.17  0.4:-3.183@g2.20,0.50
12 0 0.0 1.0:0.879@g1.84,0.11  0.9:0.883@g1.86,0.11  0.8:-1.001@g4.81,0.25  0.6:-2.124@g3.12,0.77  0.4:-2.616@g2.20,0.17
12 0.3 -0.062 1.0:0.877@g1.86,0.11  0.9:0.881@g1.87,0.11  0.8:-1.000@g4.85,0.39  0.6:-4.970@g3.13,0.63  0.4:-10.339@g2.23,0.29
12 0.55 -0.113 1.0:0.875@g1.87,0.11  0.9:0.879@g1.89,0.11  0.8:-1.000@g4.85,0.17  0.6:-1.993@g3.10,0.03  0.4:-10.522@g2.23,0.02
20 -0.3 0.068 1.0:0.903@g2.08,0.11  0.9:-1.000@g9.29,0.01  0.8:-1.000@g6.09,0.17  0.6:-1.585@g3.50,0.09  0.4:-3.364@g2.38,0.14
20 0 0.0 1.0:0.901@g2.10,0.11  0.9:-1.000@g9.29,0.00  0.8:-1.000@g6.16,0.50  0.6:-1.695@g3.51,0.02  0.4:-2.544@g2.40,0.14
20 0.3 -0.067 1.0:0.898@g2.14,0.11  0.9:-1.000@g9.29,0.01  0.8:-1.000@g6.16,0.29  0.6:-1.720@g3.56,0.29  0.4:-1.909@g2.41,0.14
20 0.55 -0.123 1.0:0.895@g2.16,0.08  0.9:-1.000@g9.35,0.02  0.8:-1.000@g6.16,0.11  0.6:-11.153@g3.59,0.44  0.4:-2.164@g2.43,0.21
30 -0.3 0.07 1.0:0.916@g2.30,0.11  0.9:-1.000@g11.57,0.00  0.8:-1.001@g6.98,0.39  0.6:-1.658@g3.80,0.39  0.4:-1.451@g2.50,0.39
30 0 0.0 1.0:0.913@g2.32,0.11  0.9:-1.000@g11.57,0.09  0.8:-1.000@g6.98,0.17  0.6:-1.365@g3.81,0.39  0.4:-2.095@g2.50,0.11
30 0.3 -0.07 1.0:0.909@g2.36,0.08  0.9:-1.000@g11.57,0.09  0.8:-1.000@g7.08,0.77  0.6:-1.273@g3.83,0.39  0.4:-2.581@g2.52,0.29
30 0.55 -0.128 1.0:0.904@g2.38,0.08  0.9:-1.000@g11.57,0.01  0.8:-1.000@g7.08,0.56  0.6:-23.107@g3.83,0.21  0.4:-4.668@g2.52,0.03
40 -0.3 0.071 1.0:0.921@g2.43,0.08  0.9:-1.000@g12.78,0.50  0.8:-1.000@g7.56,0.92  0.6:-1.948@g3.92,0.04  0.4:-1.938@g2.56,0.39
40 0 0.0 1.0:0.916@g2.47,0.08  0.9:-1.000@g12.78,0.29  0.8:-1.000@g7.56,0.69  0.6:-1.383@g3.94,0.11  0.4:-10.128@g2.56,0.11
40 0.3 -0.071 1.0:0.910@g2.5
[... 2776 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:54:37

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## Final scheme (07:20 UTC) for 5<=d<=64 (pointwise certificates checked numerically OK, copositive test work/ek.py)
M=mu/V0, kap(M)=(1-1/M)/(1-M^{-2/d}). I/S^d >= M-K(M-M^{1-2/d})+pos*int E_K. E_K affine in K, j FIXED, so check at K_hi=kap(M0),K_lo=kap(M1).
(I0) M0=(1+4 sup gam^2 ac)^{-d/2}. (I) E_K>=0. (II) G(X.B+2P/d)+K2 E0-div(j2PB)+eta2>=0, single K2~d/2 covers [M1,omega]. M>omega trivial.
1-D reduction: b<=sqrt(ac), sqrtP*b<=ac/2. Form in (sqrtP,p=|TA|,q=|TC|,x=|X|) with p>=kH x, q>=kJ x.
Rigorous h: h=(om-1)(1+d A1)-(d/2)W1, positive recursions in z=log(c/a); G=2d gam h+[(d/2)W2-(om-1)d A2]/(ac).
Equality: T=X=P=0 => Killing pair => orbit (max a=1,min a=0 argument).
d>=65: only near-sharp bound: h=t field gives I>=S^d(1-~1/(7d)), so C_d>=S_d(1-~1/(7d^2)). Open: d>=65 exact (rigid regime: obstruction radial jets g in(2.3,.5log 9d)).
E
cat > work/one.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/work')
import numpy as np
from setup2 import setup
from ek import Kof
def data(d):
    a,c,w,g,om,h,hp=setup(d); s=a>1e-290
    a,c,w,g,h,hp=[v[s] for v in(a,c,w,g,h,hp)]
    t=1-2*a; b_=1/(d-1); SS=a**(1+b_)+c**(1+b_)
    gp=-(b_/2)*(c**(b_-1)+a**(b_-1))/SS+2*(1+b_)*g*g
    return dict(d=d,a=a,c=c,w=w,g=g,om=om,h=h,G=2*d*g*h-hp,t=t,gp=gp,e=t+4*a*c*g,u=1+2*a*g,v=1-2*c*g,al=(d-1)/om)
def I(D,K,kj):
    d,a,c,g,G,e,al,h=[D[k] for k in('d','a','c','g','G','e','al','h')]
    LH=K-al*c*h; LJ=K+al*a*h; CT=K*d*(d-1)*g*g-al/2*G
    j=4*kj*g*g; Dd=np.abs(8*kj*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    CP=-4*CT/d**2+j*e-(2/d)*Dd*a*c
    best=np.full(a.shape,-9e9)
    for f in np.geomspace(.003,.9,40):
        for fJ in (.03,.2):
            cx=(1-f)*LH*kH2+(1-fJ)*LJ*kJ2-CT
            r=CP-j*j*c*c*a/(f*LH)-j*j*a*a*c/(fJ*LJ)-(Dd*a*c)**2/(16*np.maximum(cx,1e-300))
            r=np.where((cx>0)&(LH>0),r,-9e9); best=np.maximum(best,r)
    return best*d, LH
def II(D,K2,kj2):
    d,a,c,g,G,e=[D[k] for k in('d','a','c','g','G','e')]
    j=4*kj2*K2*g*g; Dd=np.abs(8*kj2*K2*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    f=.02; res=[]
    c0=(1-f)*K2*(kH2+kJ2)-K2*d*(d-1)*g*g; c1=.98*c0; c2=.02*c0
    eta=G*G*a*c/(4*c1)
    CP=(2/d)*G-4*K2*(d-1)/d*g*g+j*e-(2/d)*Dd*a*c+G*G/(4*c1)-j*j*c*c*a/(f*K2)-j*j*a*a*c/(f*K2)-(Dd*a*c)**2/(16*c2)
    return c0.min(), eta.max(), (CP*d)
if __name__=="__main__":
    for d in map(int,sys.argv[2:]):
        D=data(d); s0=np.max(D['g']**2*D['a']*D['c']); M0=(1+4*s0)**(-d/2); x0=d*np.log(M0); Khi=Kof(d,x0)
        o=[f"{d} x0={x0:.3f}"]
        for x1 in (.48,.55,.6):
            Klo=Kof(d,x1); r1=[]
            for kj in (d/2-1.5,d/2-1.2,d/2-1,d/2-.5):
                r1.append("%.3f/%.3f"%(I(D,Khi,kj)[0].min(),I(D,Klo,kj)[0].min()))
            o.append(f"x1={x1}: "+' '.join(r1)+" LHmin %.3f"%I(D,Klo,1)[1].min())
        for k2 in (.45,.5,.55):
            for kk in (1.,1.2):
                c0,eta,CP=II(D,k2*d,kk); 
                F=lambda M: D['om']*(1-1/M)-eta-k2*d*(d-1)/d*(1-M**(-2/d))
                xs=np.linspace(.3,1.5,1201); ok=xs[[F(np.exp(x/d))>0 for x in xs]]
                o.append(f"  K2={k2}d kj2={kk}: eta*d={eta*d:.4f} CPmin={CP.min():.3f} x-start={ok[0] if len(ok) else None} F(om)={F(D['om']):.3f}")
        print('\n'.join(o),flush=True)
E
PY=/TOOLS/python3
for x in "5 6" "7 8" "10 20" "30 40" "50 60" "64 66" "68 70"; do OMP_NUM_THREADS=1 timeout 100 $PY -I work/one.py $PWD $x > work/one_${x// /_}.log 2>&1 & done; wait; cat work/one_5_6.log work/one_7_8.log work/one_10*.log work/one_30*.log work/one_50*.log work/one_6*.log | grep -v Warn|cut -c1-170
````

### TOOL RESULT  2026-12-28T06:54:38

````
Mon Dec 28 06:54:37 UTC 2026
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/one.py $PWD $x > work/one_${x// /_}.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/one.py $PWD $x > work/one_${x// /_}.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/one.py $PWD $x > work/one_${x// /_}.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/one.py $PWD $x > work/one_${x// /_}.log 2>&1
[6]-  Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/one.py $PWD $x > work/one_${x// /_}.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/one.py $PWD $x > work/one_${x// /_}.log 2>&1
[7]+  Done                    OMP_NUM_THREADS=1 timeout 100 $PY -I work/one.py $PWD $x > work/one_${x// /_}.log 2>&1
5 x0=-0.222
x1=0.48: 0.580/0.995 1.115/1.169 1.139/1.183 1.142/1.174 LHmin 0.639
x1=0.55: 0.580/1.035 1.115/1.174 1.139/1.187 1.142/1.177 LHmin 0.629
x1=0.6: 0.580/1.063 1.115/1.177 1.139/1.190 1.142/1.179 LHmin 0.622
  K2=0.45d kj2=1.0: eta*d=0.4176 CPmin=4.501 x-start=0.40599999999999997 F(om)=0.347
  K2=0.45d kj2=1.2: eta*d=0.4176 CPmin=3.687 x-start=0.40599999999999997 F(om)=0.347
  K2=0.5d kj2=1.0: eta*d=0.3758 CPmin=3.979 x-start=0.395 F(om)=0.313
  K2=0.5d kj2=1.2: eta*d=0.3758 CPmin=3.075 x-start=0.395 F(om)=0.313
  K2=0.55d kj2=1.0: eta*d=0.3416 CPmin=3.493 x-start=0.391 F(om)=0.277
  K2=0.55d kj2=1.2: eta*d=0.3416 CPmin=2.498 x-start=0.391 F(om)=0.277
6 x0=-0.221
x1=0.48: 1.253/1.309 1.299/1.340 1.312/1.347 1.318/1.345 LHmin 0.638
x1=0.55: 1.253/1.314 1.299/1.343 1.312/1.350 1.318/1.347 LHmin 0.627
x1=0.6: 1.253/1.317 1.299/1.346 1.312/1.352 1.318/1.349 LHmin 0.619
  K2=0.45d kj2=1.0: eta*d=0.4468 CPmin=5.484 x-start=0.432 F(om)=0.352
  K2=0.45d kj2=1.2: eta*d=0.4468 CPmin=5.180 x-start=0.432 F(om)=0.352
  K2=0.5d kj2=1.0: eta*d=0.4021 CPmin=5.190 x-start=0.422 F(om)=0.314
  K2=0.5d kj2=1.2: eta*d=0.4021 CPmin=4.645 x-start=0.422 F(om)=0.314
  K2=0.55d kj2=1.0: eta*d=0.3655 CPmin=4.763 x-start=0.42 F(om)=0.274
  K2=0.55d kj2=1.2: eta*d=0.3655 CPmin=4.150 x-start=0.42 F(om)=0.274
7 x0=-0.221
x1=0.48: 1.403/1.442 1.427/1.458 1.435/1.462 1.440/1.462 LHmin 0.637
x1=0.55: 1.403/1.446 1.427/1.461 1.435/1.465 1.440/1.464 LHmin 0.625
x1=0.6: 1.403/1.448 1.427/1.463 1.435/1.467 1.440/1.466 LHmin 0.617
  K2=0.45d kj2=1.0: eta*d=0.4688 CPmin=5.635 x-start=0.45199999999999996 F(om)=0.356
  K2=0.45d kj2=1.2: eta*d=0.4688 CPmin=5.607 x-start=0.45199999999999996 F(om)=0.356
  K2=0.5d kj2=1.0: eta*d=0.4219 CPmin=5.427 x-start=0.442 F(om)=0.314
  K2=0.5d kj2=1.2: eta*d=0.4219 CPmin=5.380 x-start=0.442 F(om)=0.314
  K2=0.55d kj2=1.0: eta*d=0.3836 CPmin=5.240 x-start=0.441 F(om)=0.271
  K2=0.55d kj2=1.2: eta*d=0.3836 CPmin=5.138 x-start=0.441 F(om)=0.271
8 x0=-0.221
x1=0.48: 1.505/1.534 1.519/1.543 1.524/1.546 1.528/1.547 LHmin 0.637
x1=0.55: 1.505/1.537 1.519/1.545 1.524/1.548 1.528/1.548 LHmin 0.624
x1=0.6: 1.505/1.539 1.519/1.547 1.524/1.549 1.528/1.549 LHmin 0.615
  K2=0.45d kj2=1.0: eta*d=0.4861 CPmin=5.731 x-start=0.46599999999999997 F(om)=0.359
  K2=0.45d kj2=1.2: eta*d=0.4861 CPmin=5.716 x-start=0.46599999999999997 F(om)=0.359
  K2=0.5d kj2=1.0: eta*d=0.4375 CPmin=5.528 x-start=0.45699999999999996 F(om)=0.314
  K2=0.5d kj2=1.2: eta*d=0.4375 CPmin=5.505 x-start=0.45699999999999996 F(om)=0.314
  K2=0.55d kj2=1.0: eta*d=0.3977 CPmin=5.354 x-start=0.45699999999999996 F(om)=0.268
  K2=0.55d kj2=1.2: eta*d=0.3977 CPmin=5.319 x-start=0.45699999999999996 F(om)=0.268
10 x0=-0.220
x1=0.48: 1.633/1.651 1.640/1.655 1.642/1.657 1.645/1.658 LHmin 0.636
x1=0.55: 1.633/1.653 1.640/1.657 1.642/1.658 1.645/1.659 LHmin 0.622
x1=0.6: 1.633/1.654 1.640/1.658 1.642/1.659 1.645/1.660 LHmin 0.612
  K2=0.45d kj2=1.0: eta*d=0.5112 CPmin=5.856 x-start=0.487 F(om)=0.363
  K2=0.45d kj2=1.2: eta*d=0.5112 CPmin=5.849 x-start=0.487 F(om)=0.363
  K2=0.5d kj2=1.0: eta*d=0.4601 CPmin=5.652 x-start=0.479 F(om)=0.313
  K2=0.5d kj2=1
[... 6791 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:58:46

````
command:
cd /WORK; date -u; mkdir -p out/src out/runs; cat >> notes.md <<'E'
## Proof of grad P formula (done by hand): F(A,C)=|A|^2|C|^2-sum<c_jC,A>^2, F_A=2cA-2B_j c_jC, F_C=2aC+2B_j c_jA, |F_A|^2=4cP,|F_C|^2=4aP,
 u<F_A,c_kC>+v<F_C,c_kA>=0, c_l c_k c_j+c_j c_k c_l=2(-d_lk c_j-d_kj c_l+d_lj c_k) => grad P=R-4 gam P y, R_k=<F_A,al_k>+<F_C,be_k>.
Choice: x1=0.56 (M1=e^{x1/d}), kj=d/2-1, K2=d/2, j2=4 K2 gam|gam|. u=c^b/S, v=a^b/S, e=(c^{1+b}-a^{1+b})/S, b=1/(d-1).
## Idea for d>=65 (rigid regime, after partial is written): 
 S1 cutoff certificate => dlt<=e^{-cd}. S2 Moebius balance + test f(1+s x_i) in Sobolev => |grad f|^2 <= C sqrt(deficit) (explicit stability!).
 S3 |phi|_2^2<=C int T. S4 near pole: weighted L2 estimate for D (Hardy type, r^{-m} weights), critical potential small. S5 spike set {a small, a0 not} by LSI and k-modification with cutoff in a0.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: C_d = S_d for 5 <= d <= 64 (sharp free Dirac-Sobolev inequality).
Run: python3 -I verify.py      (needs numpy; mpmath is used only in the self-tests)
All pointwise inequalities are checked with outward rounded interval arithmetic on cells covering a in [0,1/2]."""
import sys, time
from fractions import Fraction
from math import comb
import numpy as np
try:
    import mpmath as mp
except ImportError:
    mp = None
np.seterr(all="ignore")
DMIN, DMAX = 5, 64
INF = np.inf

# ---------------------------------------------------------------- interval arithmetic (numpy arrays lo, hi)
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)
class I:
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __neg__(s): return I(-s.hi, -s.lo)
    def __add__(s, o): o = iv(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o)
        p = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]
        p = [np.where(np.isnan(q), 0.0, q) for q in p]          # 0*inf = 0 for bounds
        return I(dn(np.minimum.reduce(p)), up(np.maximum.reduce(p)))
    __rmul__ = __mul__
    def inv(s):                                                 # only for intervals inside [0, inf]
        assert np.all(s.lo >= 0)
        return I(dn(1.0 / s.hi), up(1.0 / s.lo))
    def __truediv__(s, o): return s * iv(o).inv()
    def __rtruediv__(s, o): return iv(o) * s.inv()
    def sq(s):
        m = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.minimum(np.abs(s.lo), np.abs(s.hi)))
        M = np.maximum(np.abs(s.lo), np.abs(s.hi))
        return I(np.maximum(dn(m * m), 0.0), up(M * M))
def iv(x): return x if isinstance(x, I) else I(x)
def frac(q):
    q = Fraction(q); f = q.numerator / q.denominator
    return I(f) if Fraction(f) == q else I(dn(f), up(f))
REL = 4e-15                                                     # allowance for numpy elementary functions
def widen(lo, hi): return I(lo - np.abs(lo) * REL - 1e-320, hi + np.abs(hi) * REL + 1e-320)
def iexp(x): r = widen(np.exp(x.lo), np.exp(x.hi)); return I(np.maximum(r.lo, 0.0), r.hi)
def iexpm1(x): return widen(np.expm1(x.lo), np.expm1(x.hi))
def ilog1p(x): return widen(np.log1p(x.lo), np.log1p(x.hi))
def pos(x): return I(np.maximum(x.lo, 0.0), x.hi)

# ---------------------------------------------------------------- constants
PI = I(3.141592653589793, up(np.float64(3.141592653589793)))
def omega(d):
    """omega_d = 2 S_d^d / V_0 = 2^{d+1} |S^{d-1}| B((d-1)/2,(d+1)/2) / (q |S^d|), q=2d/(d-1).
    With Gamma(n)=(n-1)!, Gamma(n+1/2)=(2n)! sqrt(pi)/(4^n n!) this is a rational times a power of pi."""
    def G(two):                                                 # Gamma(two/2) = r * pi^(e/2)
        if two % 2 == 0:
            r = Fraction(1)
            for k in range(1, two // 2): r *= k
            return r, 0
        n = (two - 1) // 2; r = Fraction(1)
        for k in range(n): r *= Fraction(2 * k + 1, 2)
        return r, 1
    num = [G(d + 1), G(d - 1), G(d + 1)]; den = [G(d), G(2 * d)]
    r = Fraction(2 ** (d + 1) * (d - 1), 2 * d); e = -1         # 1/sqrt(pi)
    for x, k in num: r *= x; e += k
    for x, k in den: r /= x; e -= k
    assert e % 2 == 0
    e //= 2; v = frac(r)
    for _ in range(abs(e)): v = v * PI if e > 0 else v / PI
    return v

# ---------------------------------------------------------------- grid in z = log((1-a)/a)
ZMAX = 600.0
GRID = np.concatenate([np.arange(0, 12 * 512) / 512.0, 12 + np.arange(0, 28 * 64) / 64.0, 40 + np.arange(0, 560 * 8 + 1) / 8.0])

class Fun:
    """a, c=1-a, S, w-1, gamma, u, v, e ... as intervals on z-intervals Z, for b=1/(d-1)"""
    def __init__(s, d, Z):
        b = frac(Fraction(1, d - 1)); s.d = d
        s.a = 1.0 / (1.0 + iexp(Z)); s.c = 1.0 / (1.0 + iexp(-Z))
        lc = -ilog1p(iexp(-Z))
        s.cb = iexp(b * lc); s.ab = iexp(b * (lc - Z))                       # c^b, a^b
        s.S = s.a * s.ab + s.c * s.cb
        Sm1 = s.a * s.ab + iexpm1((1.0 + b) * lc)
        s.wm1 = pos(iexpm1(-(float(d - 1) * ilog1p(Sm1)))); s.w = 1.0 + s.wm1
        s.dcb = pos(s.cb * (-iexpm1(-(b * Z))))                              # c^b - a^b >= 0
        s.gam = s.dcb / (2.0 * s.S)
        s.u = s.cb / s.S; s.v = s.ab / s.S; s.e = pos(s.c * s.cb - s.a * s.ab) / s.S
        s.ac = s.a * s.c
        # a c gamma'(a) = -(b/2)(c^b a + a^b c)/S + 2(1+b) gamma^2 a c
        s.acgp = 2.0 * (1.0 + b) * s.gam.sq() * s.ac - (b * 0.5) * (s.cb * s.a + s.ab * s.c) / s.S

def recursions(ds):
    """Enclosures at the grid points and on the cells of the positive integrals (weight W=(ac)^{d/2}):
       A1=int a, W1=int (w-1), A2=-A1', W2=-W1'  (derivatives in z), each int_z^inf W(zeta)/W(z) ... dzeta."""
    n = len(GRID) - 1; m = len(ds); D2 = np.array(ds) / 2.0
    lo, hi = GRID[:-1], GRID[1:]; dz = hi - lo                               # exact dyadic numbers
    P = Fun(ds[0], I(GRID)); ag = P.a
    dt = 2.0 * (I(ag.lo[:-1], ag.hi[:-1]) - I(ag.lo[1:], ag.hi[1:])); dt = pos(dt)
    t = pos(1.0 - 2.0 * ag)
    F = [Fun(d, I(lo, hi)) for d in ds]
    acell = F[0].a; accell = F[0].ac
    wm = I(np.array([f.wm1.lo for f in F]), np.array([f.wm1.hi for f in F]))
    wz = [2.0 * f.d * f.gam * f.ac * f.w for f in F]
    wz = I(np.array([x.lo for x in wz]), np.array([x.hi for x in wz]))
    L = {k: np.zeros((m, n + 1)) for k in ("A1", "W1", "A2", "W2")}; U = {k: np.zeros((m, n + 1)) for k in L}
    CL = {k: np.zeros((m, n)) for k in L}; CU = {k: np.zeros((m, n)) for k in L}
    # tail z >= ZMAX: see proof.md, Lemma 9. eta covers all factors 1+O(e^{-ZMAX})
    eta = 1e-12; aend = ag; gl = np.array([f.gam.lo[-1] for f in F])
    h1 = D2 + 1.0
    L["A1"][:, n] = aend.lo[-1] / h1 * (1 - eta); U["A1"][:, n] = aend.hi[-1] / h1 * (1 + eta)
    L["A2"][:, n] = aend.lo[-1] / h1 * (1 - eta); U["A2"][:, n] = aend.hi[-1] / h1 * (1 + eta)
    L["W2"][:, n] = 4 * D2 * gl * aend.lo[-1] / h1 * (1 - eta); U["W2"][:, n] = 2 * D2 * aend.hi[-1] / h1 * (1 + eta)
    L["W1"][:, n] = 0.0; U["W1"][:, n] = 2 * D2 * aend.hi[-1] / h1 * (1 + eta)
    r0, r1 = 1 - 3e-15, 1 + 3e-15
    def mm(kap, s): return np.where(kap * s < 1e-9, s, -np.expm1(-kap * s) / np.maximum(kap, 1e-300))
    for i in range(n - 1, -1, -1):
        s = dz[i]; k0 = D2 * t.lo[i] * r0; k1 = D2 * t.hi[i + 1] * r1        # slope of -log W on the cell
        mL = mm(k1, s) * r0 * (1 - 1e-9 * (k1 * s < 1e-9)); mU = mm(k0, s) * r1
        eL = np.exp(-k1 * s) * r0; eU = np.exp(-k0 * s) * r1
        q = D2 * dt.hi[i] * r1; ql = D2 * dt.lo[i] * r0
        f = {"A1": (acell.lo[i], acell.hi[i]), "W1": (wm.lo[:, i], wm.hi[:, i]),
             "A2": (accell.lo[i], accell.hi[i] + q * acell.hi[i]), "W2": (wz.lo[:, i], wz.hi[:, i] + q * wm.hi[:, i])}
        nx = {"A1": (L["A1"][:, i + 1], U["A1"][:, i + 1]), "W1": (L["W1"][:, i + 1], U["W1"][:, i + 1])}
        for k in ("A1", "W1", "A2", "W2"):
            nL, nU = L[k][:, i + 1], U[k][:, i + 1]
            jl, ju = (0.0, 0.0) if k in nx else (ql * nx[k[0] + "1"][0], q * nx[k[0] + "1"][1])
            L[k][:, i] = (mL * f[k][0] + eL * (nL + jl)) * r0
            U[k][:, i] = (mU * f[k][1] * r1 + eU * (nU + ju)) * r1
            CL[k][:, i] = np.minimum(L[k][:, i], np.minimum(nL, (mL * f[k][0] + eL * nL) * r0))
            CU[k][:, i] = np.maximum(U[k][:, i], np.maximum(nU + ju, nU) * r1)
    return L, U, CL, CU, F

def dataset(d, idx, CL, CU, Fc):
    """all coefficient functions on the cells plus the last box a in [0, a(ZMAX)]"""
    om = omega(d); D = float(d)
    def ap(lo, hi, l, h): return I(np.append(lo, l), np.append(hi, h))
    ftail = Fun(d, I(np.array([ZMAX]), np.array([ZMAX])))
    aend = ftail.a.hi[0]; g0 = ftail.gam.lo[0]; ab = ftail.ab.hi[0]; h1 = d / 2 + 1; eta = 1e-12
    # last box (Lemma 9)
    a = ap(Fc.a.lo, Fc.a.hi, 0.0, aend); c = ap(Fc.c.lo, Fc.c.hi, 1 - eta, 1.0)
    gam = ap(Fc.gam.lo, Fc.gam.hi, g0 * (1 - eta), 0.5); u = ap(Fc.u.lo, Fc.u.hi, 1 - eta, 1 + eta)
    v = ap(Fc.v.lo, Fc.v.hi, 0.0, ab * (1 + eta)); e = ap(Fc.e.lo, Fc.e.hi, 1 - eta, 1.0)
    ac = ap(Fc.ac.lo, Fc.ac.hi, 0.0, aend)
    acgp = ap(Fc.acgp.lo, Fc.acgp.hi, -ab / (2 * (d - 1)) * (1 + eta), eta)
    A1 = ap(CL["A1"][idx], CU["A1"][idx], 0.0, 2 * aend); W1 = ap(CL["W1"][idx], CU["W1"][idx], 0.0, 4 * D * aend)
    A2r = I(CL["A2"][idx], CU["A2"][idx]) / Fc.ac; W2r = I(CL["W2"][idx], CU["W2"][idx]) / Fc.ac
    A2r = ap(A2r.lo, A2r.hi, (1 - eta) / h1, (1 + eta) / h1)
    W2r = ap(W2r.lo, W2r.hi, 2 * D * g0 / h1 * (1 - eta), D / h1 * (1 + eta))
    h = (om - 1.0) * (1.0 + D * A1) - (D / 2) * W1                           # h_d
    G = 2.0 * D * gam * h + (D / 2) * W2r - (om - 1.0) * D * A2r             # G = 2 d gamma h - h'
    al = (D - 1.0) / om
    kH = frac(Fraction(d, 4 * (d - 1))) * u.sq() / a; kJ = frac(Fraction(d, 4 * (d - 1))) * v.sq() / c
    # 1 - c h (needed with small error): h - c h etc. are formed below from h
    return dict(d=d, D=D, om=om, al=al, a=a, c=c, ac=ac, gam=gam, u=u, v=v, e=e, acgp=acgp, h=h, G=G, kH=kH, kJ=kJ)

def P_terms(Q, kj):
    """j = 4 kj gamma|gamma|.  returns j and an upper bound (interval) of a c |j' - (2d+4) gamma j|"""
    D = Q["D"]; g = Q["gam"]
    j = 4.0 * kj * g.sq()
    acD = 8.0 * kj * g * Q["acgp"] - (2 * D + 4.0) * g * j * Q["ac"]
    return j, I(np.zeros_like(acD.lo), np.maximum(np.abs(acD.lo), np.abs(acD.hi)))
FS = [0.5, 0.2, 0.05, 0.02, 0.01, 0.005, 0.002]
def cert_I(Q, K, kj):
    """lower bounds of the margins of E_K >= 0: returns best lower bound over the splittings"""
    D = Q["D"]; g2 = Q["gam"].sq(); a, c, al, h, G = (Q[k] for k in ("a", "c", "al", "h", "G"))
    LH = K - al * c * h; LJ = K + al * a * h
    CT = K * (D * (D - 1)) * g2 - 0.5 * al * G
    j, acD = P_terms(Q, kj)
    CP = -4.0 / (D * D) * CT + j * Q["e"] - (2.0 / D) * acD if False else (I(-4.0) / (D * D)) * CT + j * Q["e"] - (I(2.0) / D) * acD
    best = np.full(a.lo.shape, -INF); ok = (LH.lo > 0) & (LJ.lo > 0)
    for f in FS:
        for fJ in (0.03, 0.2):
            cx = (1.0 - iv(f)) * LH * Q["kH"] + (1.0 - iv(fJ)) * LJ * Q["kJ"] - CT
            good = ok & (cx.lo > 0)
            cxp = I(np.where(good, cx.lo, 1.0), np.where(good, cx.hi, 1.0))
            l1 = I(np.where(ok, LH.lo, 1.0), np.where(ok, LH.hi, 1.0)); l2 = I(np.where(ok, LJ.lo, 1.0), np.where(ok, LJ.hi, 1.0))
            r = CP - j.sq() * c.sq() * a / (iv(f) * l1) - j.sq() * a.sq() * c / (iv(fJ) * l2) - acD.sq() / (16.0 * cxp)
            best = np.maximum(best, np.where(good, r.lo, -INF))
    return best, LH.lo
def cert_II(Q, K2):
    D = Q["D"]; g2 = Q["gam"].sq(); a, c, G = Q["a"], Q["c"], Q["G"]
    j, acD = P_terms(Q, K2); f = 0.02
    c0 = (1.0 - iv(f)) * K2 * (Q["kH"] + Q["kJ"]) - K2 * (D * (D - 1)) * g2
    ok = c0.lo > 0; c0 = I(np.where(ok, c0.lo, 1.0), np.where(ok, c0.hi, 1.0))
    # G^2 a c/(4 c1) with c1 = 0.98 c0, c2 = 0.02 c0
    eta = G.sq() * Q["ac"] / (4.0 * (iv(0.98) * c0))
    CP = (I(2.0) / D) * G - (I(4.0) * K2 * (D - 1) / D) * g2 + j * Q["e"] - (I(2.0) / D) * acD
    CP = CP - j.sq() * c.sq() * a / (iv(f) * K2) - j.sq() * a.sq() * c / (iv(f) * K2) - acD.sq() / (16.0 * (iv(0.01) * c0))
    return ok, CP.lo, eta.hi

X1 = Fraction(56, 100)
def kappa(x, d):
    """(1-e^{-x/d})/(1-e^{-2x/d^2}) for an interval x not containing 0"""
    n = -iexpm1(-(x / float(d))); m = -iexpm1(-(2.0 * x / float(d * d)))
    if np.all(n.lo > 0): return n / m
    return (-n) / (-m)

def check_dim(d, idx, CL, CU, Fc, bad=None):
    Q = dataset(d, idx, CL, CU, Fc); D = float(d); out = {}
    if bad == "K": pass
    g2ac = Q["gam"].sq() * Q["ac"]
    out["hardy"] = 1 - float(np.max((4.0 * D * (D - 2) * g2ac).hi))          # 1 - 4 d(d-2) a c gamma^2 > 0
    s0 = float(np.max(g2ac.hi))
    x0 = -(iv(D * D / 2) * ilog1p(4.0 * iv(s0)))                             # d log M_0, a lower bound for d log M
    x0 = I(x0.lo)
    Khi = I(kappa(x0, d).hi); x1 = frac(X1); Klo = I(kappa(x1, d).lo)
    kj = D / 2 - 1.0
    if bad == "K": Klo = I(Q["al"].lo * (Q["om"].lo - 1) - 0.05)              # negative control: K too small
    r1, L1 = cert_I(Q, Khi, iv(kj)); r2, L2 = cert_I(Q, Klo, iv(kj))
    out["x0"] = float(x0.lo); out["Khi"] = float(Khi.hi); out["Klo"] = float(Klo.lo)
    out["Ihi"] = float(np.min(r1)); out["Ilo"] = float(np.min(r2)); out["LH"] = float(min(np.min(L1), np.min(L2)))
    K2 = iv(D / 2); ok, cp, eta = cert_II(Q, K2)
    out["IIok"] = bool(np.all(ok)); out["IIcp"] = float(np.min(cp)); et = float(np.max(eta)); out["eta"] = et
    def Fm(Minv, Mpow):                                                      # omega(1-1/M) - eta - K2 (d-1)/d (1-M^{-2/d})
        return Q["om"] * (1.0 - Minv) - et - K2 * (D - 1) / D * (1.0 - Mpow)
    F1 = Fm(iexp(-(x1 / D)), iexp(-(2.0 * x1 / (D * D))))
    lom = ilog1p(Q["om"] - 1.0)
    F2 = Fm(1.0 / Q["om"], iexp(-(2.0 * lom / D)))
    out["F1"] = float(F1.lo); out["F2"] = float(F2.lo); out["om"] = (float(Q["om"].lo), float(Q["om"].hi))
    out["ok0"] = out["hardy"] > 0; out["okI"] = min(out["Ihi"], out["Ilo"], out["LH"]) > 0
    out["okII"] = out["IIok"] and out["IIcp"] > 0 and out["F1"] > 0 and out["F2"] > 0
    return out

if __name__ == "__main__":
    t0 = time.time(); ds = list(range(DMIN, DMAX + 1)); res = {}
    L, U, CL, CU, F = recursions(ds)
    print("recursions", round(time.time() - t0, 1), "s")
    for i, d in enumerate(ds):
        r = check_dim(d, i, CL, CU, F[i]); res[d] = r
        if d in (5, 6, 7, 8, 16, 32, 48, 60, 62, 63, 64) or not (r["ok0"] and r["okI"] and r["okII"]):
            print(d, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})
    print(all(r["ok0"] and r["okI"] and r["okII"] for r in res.values()), round(time.time() - t0, 1), "s")
E
cd out && time /TOOLS/python3 -I verify.py 2>&1 | tail -40 | cut -c1-420
````

### TOOL RESULT  2026-12-28T06:58:58

````
Mon Dec 28 06:58:46 UTC 2026
26 {'hardy': 0.59341, 'x0': -0.22016, 'Khi': 13.05095, 'Klo': 12.87166, 'Ihi': -0.01051, 'Ilo': -0.01051, 'LH': 0.61431, 'IIok': True, 'IIcp': -0.02144, 'eta': 0.08841, 'F1': -0.06729, 'F2': 0.24202, 'om': (1.9619152103153272, 1.961915210315328), 'ok0': True, 'okI': False, 'okII': False}
27 {'hardy': 0.59218, 'x0': -0.22016, 'Khi': 13.5511, 'Klo': 13.37123, 'Ihi': -0.01582, 'Ilo': -0.01582, 'LH': 0.61416, 'IIok': True, 'IIcp': -0.03225, 'eta': 0.09186, 'F1': -0.07151, 'F2': 0.23777, 'om': (1.96331208994132, 1.9633120899413221), 'ok0': True, 'okI': False, 'okII': False}
28 {'hardy': 0.59103, 'x0': -0.22015, 'Khi': 14.05124, 'Klo': 13.87083, 'Ihi': -0.02093, 'Ilo': -0.02093, 'LH': 0.61402, 'IIok': True, 'IIcp': -0.04264, 'eta': 0.09552, 'F1': -0.07589, 'F2': 0.23337, 'om': (1.964610148791035, 1.9646101487910357), 'ok0': True, 'okI': False, 'okII': False}
29 {'hardy': 0.58996, 'x0': -0.22015, 'Khi': 14.55137, 'Klo': 14.37046, 'Ihi': -0.02586, 'Ilo': -0.02586, 'LH': 0.61389, 'IIok': True, 'IIcp': -0.05264, 'eta': 0.09938, 'F1': -0.08042, 'F2': 0.22881, 'om': (1.9658195127892655, 1.9658195127892675), 'ok0': True, 'okI': False, 'okII': False}
30 {'hardy': 0.58897, 'x0': -0.22014, 'Khi': 15.05149, 'Klo': 14.87012, 'Ihi': -0.03062, 'Ilo': -0.03062, 'LH': 0.61376, 'IIok': True, 'IIcp': -0.0623, 'eta': 0.10346, 'F1': -0.08512, 'F2': 0.22408, 'om': (1.9669489703967387, 1.9669489703967393), 'ok0': True, 'okI': False, 'okII': False}
31 {'hardy': 0.58803, 'x0': -0.22014, 'Khi': 15.5516, 'Klo': 15.36979, 'Ihi': -0.03523, 'Ilo': -0.03523, 'LH': 0.61365, 'IIok': True, 'IIcp': -0.07164, 'eta': 0.10776, 'F1': -0.09, 'F2': 0.21917, 'om': (1.9680061863296316, 1.9680061863296336), 'ok0': True, 'okI': False, 'okII': False}
32 {'hardy': 0.58716, 'x0': -0.22013, 'Khi': 16.05171, 'Klo': 15.86949, 'Ihi': -0.03971, 'Ilo': -0.03971, 'LH': 0.61354, 'IIok': True, 'IIcp': -0.0807, 'eta': 0.11226, 'F1': -0.09505, 'F2': 0.21408, 'om': (1.968997875574235, 1.9689978755742366), 'ok0': True, 'okI': False, 'okII': False}
33 {'hardy': 0.58634, 'x0': -0.22013, 'Khi': 16.55181, 'Klo': 16.3692, 'Ihi': -0.04405, 'Ilo': -0.04405, 'LH': 0.61344, 'IIok': True, 'IIcp': -0.08949, 'eta': 0.11699, 'F1': -0.10029, 'F2': 0.20881, 'om': (1.9699299460425639, 1.969929946042566), 'ok0': True, 'okI': False, 'okII': False}
34 {'hardy': 0.58556, 'x0': -0.22013, 'Khi': 17.0519, 'Klo': 16.86893, 'Ihi': -0.04829, 'Ilo': -0.04829, 'LH': 0.61334, 'IIok': True, 'IIcp': -0.09805, 'eta': 0.12193, 'F1': -0.10572, 'F2': 0.20335, 'om': (1.9708076162686963, 1.9708076162686978), 'ok0': True, 'okI': False, 'okII': False}
35 {'hardy': 0.58483, 'x0': -0.22012, 'Khi': 17.55199, 'Klo': 17.36868, 'Ihi': -inf, 'Ilo': -inf, 'LH': 0.61325, 'IIok': True, 'IIcp': -0.10638, 'eta': 0.1271, 'F1': -0.11134, 'F2': 0.1977, 'om': (1.9716355130954146, 1.9716355130954166), 'ok0': True, 'okI': False, 'okII': False}
36 {'hardy': 0.58414, 'x0': -0.22012, 'Khi': 18.05208, 'Klo': 17.86844, 'Ihi': -inf, 'Ilo': -inf, 'LH': 0.61316, 'IIok': True, 'IIcp': -0.11451, 'eta': 0.13249, 'F1': -0.11716, 'F2': 0.19184, 'om': (1.9724177532100924, 1.972417753210094), 'ok0': True, 'okI': False, 'okII': False}
37 {'hardy': 0.58349, 'x0': -0.22012, 'Khi': 18.55216, 'Klo': 18.36822, 'Ihi': -inf, 'Ilo': -inf, 'LH': 0.61308, 'IIok': True, 'IIcp': -0.12245, 'eta': 0.13811, 'F1': -0.12319, 'F2': 0.18578, 'om': (1.9731580115611254, 1.9731580115611274), 'ok0': True, 'okI': False, 'okII': False}
38 {'hardy': 0.58287, 'x0': -0.22012, 'Khi': 19.05223, 'Klo': 18.868, 'Ihi': -inf, 'Ilo': -inf, 'LH': 0.613, 'IIok': True, 'IIcp': -0.13021, 'eta': 0.14396, 'F1': -0.12943, 'F2': 0.17951, 'om': (1.9738595790530824, 1.9738595790530837), 'ok0': True, 'okI': False, 'okII': False}
39 {'hardy': 0.58229, 'x0': -0.22011, 'Khi': 19.5523, 'Klo': 19.3678, 'Ihi': -inf, 'Ilo': -inf, 'LH': 0.61293, 'IIok': True, 'IIcp': -0.13782, 'eta': 0.15005, 'F1': -0.13588, 'F2': 0.17302, 'om': (1.9745254114305373, 1.9745254114305393), 'ok0': True, 'okI
[... 7099 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:00:10

````
command:
cd /WORK; date -u; sed -n 1,60p work/one.py; cat > work/diag.py <<'E'
import sys; sys.path.insert(0,'out'); sys.path.insert(0,'work')
import numpy as np, verify as V
ds=[5,20,30,40,60,64]
L,U,CL,CU,F=V.recursions(ds)
for i,d in enumerate(ds):
    Q=V.dataset(d,i,CL,CU,F[i]); D=float(d)
    x1=V.frac(V.X1); K=V.I(V.kappa(x1,d).lo)
    r,_=V.cert_I(Q,K,V.iv(D/2-1)); k=int(np.argmin(r)); ok,cp,eta=V.cert_II(Q,V.iv(D/2)); k2=int(np.argmin(cp)); k3=int(np.argmax(eta.hi))
    G=lambda i: float(V.GRID[min(i,len(V.GRID)-1)])
    print(d,'I min %.4f at z=%.4f'%(r[k],G(k)),'II %.4f z=%.4f'%(cp[k2],G(k2)),'eta %.4f z=%.4f'%(eta.hi[k3],G(k3)))
    for kk in (0,1,512,1024,2048,k,k2,k3):
        print('   z=%.3f'%G(kk),*['%s[%.5g,%.5g]'%(n,Q[n].lo[kk],Q[n].hi[kk]) for n in ('gam','h','G','acgp')], 'I %.4f II %.4f eta %.4f'%(r[kk],cp[kk],eta.hi[kk]))
E
/TOOLS/python3 work/diag.py > work/diag.log 2>&1; head -60 work/diag.log | cut -c1-230
````

### TOOL RESULT  2026-12-28T07:00:11

````
Mon Dec 28 07:00:10 UTC 2026
import sys; sys.path.insert(0,sys.argv[1]+'/work')
import numpy as np
from setup2 import setup
from ek import Kof
def data(d):
    a,c,w,g,om,h,hp=setup(d); s=a>1e-290
    a,c,w,g,h,hp=[v[s] for v in(a,c,w,g,h,hp)]
    t=1-2*a; b_=1/(d-1); SS=a**(1+b_)+c**(1+b_)
    gp=-(b_/2)*(c**(b_-1)+a**(b_-1))/SS+2*(1+b_)*g*g
    return dict(d=d,a=a,c=c,w=w,g=g,om=om,h=h,G=2*d*g*h-hp,t=t,gp=gp,e=t+4*a*c*g,u=1+2*a*g,v=1-2*c*g,al=(d-1)/om)
def I(D,K,kj):
    d,a,c,g,G,e,al,h=[D[k] for k in('d','a','c','g','G','e','al','h')]
    LH=K-al*c*h; LJ=K+al*a*h; CT=K*d*(d-1)*g*g-al/2*G
    j=4*kj*g*g; Dd=np.abs(8*kj*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    CP=-4*CT/d**2+j*e-(2/d)*Dd*a*c
    best=np.full(a.shape,-9e9)
    for f in np.geomspace(.003,.9,40):
        for fJ in (.03,.2):
            cx=(1-f)*LH*kH2+(1-fJ)*LJ*kJ2-CT
            r=CP-j*j*c*c*a/(f*LH)-j*j*a*a*c/(fJ*LJ)-(Dd*a*c)**2/(16*np.maximum(cx,1e-300))
            r=np.where((cx>0)&(LH>0),r,-9e9); best=np.maximum(best,r)
    return best*d, LH
def II(D,K2,kj2):
    d,a,c,g,G,e=[D[k] for k in('d','a','c','g','G','e')]
    j=4*kj2*K2*g*g; Dd=np.abs(8*kj2*K2*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    f=.02; res=[]
    c0=(1-f)*K2*(kH2+kJ2)-K2*d*(d-1)*g*g; c1=.98*c0; c2=.02*c0
    eta=G*G*a*c/(4*c1)
    CP=(2/d)*G-4*K2*(d-1)/d*g*g+j*e-(2/d)*Dd*a*c+G*G/(4*c1)-j*j*c*c*a/(f*K2)-j*j*a*a*c/(f*K2)-(Dd*a*c)**2/(16*c2)
    return c0.min(), eta.max(), (CP*d)
if __name__=="__main__":
    for d in map(int,sys.argv[2:]):
        D=data(d); s0=np.max(D['g']**2*D['a']*D['c']); M0=(1+4*s0)**(-d/2); x0=d*np.log(M0); Khi=Kof(d,x0)
        o=[f"{d} x0={x0:.3f}"]
        for x1 in (.48,.55,.6):
            Klo=Kof(d,x1); r1=[]
            for kj in (d/2-1.5,d/2-1.2,d/2-1,d/2-.5):
                r1.append("%.3f/%.3f"%(I(D,Khi,kj)[0].min(),I(D,Klo,kj)[0].min()))
            o.append(f"x1={x1}: "+' '.join(r1)+" LHmin %.3f"%I(D,Klo,1)[1].min())
        for k2 in (.45,.5,.55):
            for kk in (1.,1.2):
                c0,eta,CP=II(D,k2*d,kk); 
                F=lambda M: D['om']*(1-1/M)-eta-k2*d*(d-1)/d*(1-M**(-2/d))
                xs=np.linspace(.3,1.5,1201); ok=xs[[F(np.exp(x/d))>0 for x in xs]]
                o.append(f"  K2={k2}d kj2={kk}: eta*d={eta*d:.4f} CPmin={CP.min():.3f} x-start={ok[0] if len(ok) else None} F(om)={F(D['om']):.3f}")
        print('\n'.join(o),flush=True)
Traceback (most recent call last):
  File "/WORK/work/diag.py", line 8, in <module>
    r,_=V.cert_I(Q,K,V.iv(D/2-1)); k=int(np.argmin(r)); ok,cp,eta=V.cert_II(Q,V.iv(D/2)); k2=int(np.argmin(cp)); k3=int(np.argmax(eta.hi))
                                                                                                                                  ^^^^^^
AttributeError: 'numpy.ndarray' object has no attribute 'hi'
````

### TOOL CALL Bash  2026-12-28T07:00:16

````
command:
cd /WORK; sed -i 's/eta\.hi/eta/g' work/diag.py; /TOOLS/python3 work/diag.py > work/diag.log 2>&1; cut -c1-200 work/diag.log | head -56; cat > work/cmp.py <<'E'
import sys; sys.path.insert(0,'work')
from one import data
import numpy as np
for d in (30,64):
    D=data(d); z=np.log(D['c']/D['a'])
    for zz in (.002,1,2,4,8,12,20):
        i=int(np.argmin(abs(z-zz))); print(d,'z=%.4f g=%.6g h=%.6g G=%.6g acgp=%.6g'%(z[i],D['g'][i],D['h'][i],D['G'][i],D['gp'][i]*D['a'][i]*D['c'][i]))
E
/TOOLS/python3 work/cmp.py .
````

### TOOL RESULT  2026-12-28T07:00:18

````
5 I min 0.2291 at z=1.4297 II 0.2881 z=1.7324 eta 0.0854 z=0.0000
   z=0.000 gam[-4.9407e-324,0.00024432] h[-0.019663,0.020511] G[1.7624,2.0215] acgp[-0.12518,-0.12482] I 0.3113 II 0.7047 eta 0.0854
   z=0.002 gam[0.00024396,0.00048864] h[-0.018688,0.021383] G[1.7627,2.0212] acgp[-0.12518,-0.12482] I 0.3112 II 0.7046 eta 0.0854
   z=1.000 gam[0.11753,0.11786] h[0.41381,0.42506] G[2.1121,2.2078] acgp[-0.10474,-0.10443] I 0.2392 II 0.4529 eta 0.0756
   z=2.000 gam[0.20636,0.20662] h[0.64587,0.64916] G[2.6954,2.744] acgp[-0.074576,-0.074406] I 0.2439 II 0.3130 eta 0.0382
   z=4.000 gam[0.31968,0.31979] h[0.78278,0.78314] G[3.8936,3.9199] acgp[-0.04345,-0.043407] I 0.3965 II 1.2137 eta 0.0018
   z=1.430 gam[0.15945,0.15976] h[0.53702,0.5436] G[2.3501,2.4194] acgp[-0.090702,-0.090458] I 0.2291 II 0.3206 eta 0.0628
   z=1.732 gam[0.18549,0.18578] h[0.60146,0.606] G[2.5311,2.5879] acgp[-0.081636,-0.081433] I 0.2336 II 0.2881 eta 0.0499
   z=0.000 gam[-4.9407e-324,0.00024432] h[-0.019663,0.020511] G[1.7624,2.0215] acgp[-0.12518,-0.12482] I 0.3113 II 0.7047 eta 0.0854
20 I min 0.0271 at z=0.0000 II 0.0557 z=0.0000 eta 0.0721 z=0.0000
   z=0.000 gam[-4.9407e-324,5.1426e-05] h[-0.14402,0.14317] G[0.55737,3.4113] acgp[-0.026344,-0.026287] I 0.0271 II 0.0557 eta 0.0721
   z=0.002 gam[5.137e-05,0.00010285] h[-0.14245,0.14353] G[0.56461,3.4033] acgp[-0.026344,-0.026287] I 0.0275 II 0.0564 eta 0.0718
   z=1.000 gam[0.025983,0.026054] h[0.41893,0.47397] G[2.0522,2.5813] acgp[-0.025425,-0.02538] I 0.0808 II 0.1837 eta 0.0318
   z=2.000 gam[0.050547,0.050616] h[0.70605,0.72107] G[3.0889,3.2764] acgp[-0.023735,-0.02371] I 0.1149 II 0.2679 eta 0.0194
   z=4.000 gam[0.095243,0.095291] h[0.89958,0.90112] G[5.6539,5.7082] acgp[-0.021148,-0.021142] I 0.2313 II 0.5401 eta 0.0013
   z=0.000 gam[-4.9407e-324,5.1426e-05] h[-0.14402,0.14317] G[0.55737,3.4113] acgp[-0.026344,-0.026287] I 0.0271 II 0.0557 eta 0.0721
   z=0.000 gam[-4.9407e-324,5.1426e-05] h[-0.14402,0.14317] G[0.55737,3.4113] acgp[-0.026344,-0.026287] I 0.0271 II 0.0557 eta 0.0721
   z=0.000 gam[-4.9407e-324,5.1426e-05] h[-0.14402,0.14317] G[0.55737,3.4113] acgp[-0.026344,-0.026287] I 0.0271 II 0.0557 eta 0.0721
30 I min -0.0306 at z=0.0000 II -0.0623 z=0.0000 eta 0.1035 z=0.0000
   z=0.000 gam[-4.9407e-324,3.3692e-05] h[-0.25586,0.25218] G[-0.93446,4.9606] acgp[-0.017259,-0.017223] I -0.0306 II -0.0623 eta 0.1035
   z=0.002 gam[3.3657e-05,6.7384e-05] h[-0.25361,0.2519] G[-0.91608,4.9402] acgp[-0.017259,-0.017223] I -0.0300 II -0.0611 eta 0.1026
   z=1.000 gam[0.017096,0.017143] h[0.4068,0.4914] G[1.9074,2.7626] acgp[-0.016864,-0.016835] I 0.0510 II 0.1151 eta 0.0247
   z=2.000 gam[0.03358,0.033626] h[0.70909,0.73189] G[3.0874,3.3762] acgp[-0.016122,-0.016106] I 0.0799 II 0.1839 eta 0.0142
   z=4.000 gam[0.064568,0.064602] h[0.91227,0.9146] G[5.8672,5.9338] acgp[-0.014944,-0.01494] I 0.1686 II 0.3780 eta 0.0010
   z=0.000 gam[-4.9407e-324,3.3692e-05] h[-0.25586,0.25218] G[-0.93446,4.9606] acgp[-0.017259,-0.017223] I -0.0306 II -0.0623 eta 0.1035
   z=0.000 gam[-4.9407e-324,3.3692e-05] h[-0.25586,0.25218] G[-0.93446,4.9606] acgp[-0.017259,-0.017223] I -0.0306 II -0.0623 eta 0.1035
   z=0.000 gam[-4.9407e-324,3.3692e-05] h[-0.25586,0.25218] G[-0.93446,4.9606] acgp[-0.017259,-0.017223] I -0.0306 II -0.0623 eta 0.1035
40 I min -inf at z=0.0000 II -0.1453 z=0.0000 eta 0.1564 z=0.0000
   z=0.000 gam[-4.9407e-324,2.5053e-05] h[-0.38537,0.37727] G[-2.9053,7.0118] acgp[-0.012834,-0.012807] I -inf II -0.1453 eta 0.1564
   z=0.002 gam[2.5027e-05,5.0106e-05] h[-0.38224,0.37613] G[-2.8695,6.9722] acgp[-0.012834,-0.012807] I -inf II -0.1435 eta 0.1546
   z=1.000 gam[0.012739,0.012774] h[0.39316,0.50738] G[1.751,2.9418] acgp[-0.012614,-0.012593] I 0.0350 II 0.0792 eta 0.0212
   z=2.000 gam[0.025139,0.025174] h[0.70862,0.73919] G[3.0615,3.452] acgp[-0.012199,-0.012187] I 0.0606 II 0.1382 eta 0.0114
   z=4.000 gam[0.048824,0.04885] h[0.91842,0.92153] G[5.9728,6.0508] acgp[-0.011528,-0.011526] I 0.1321 II 0.2
[... 3490 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:01:05

````
command:
cd /WORK; cat > work/patch1.py <<'E'
s=open('out/verify.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
rep('GRID = np.concatenate([np.arange(0, 12 * 512) / 512.0,','GRID = np.concatenate([np.arange(0, 3 * 2048) / 2048.0, 3 + np.arange(0, 9 * 512) / 512.0,')
rep('    return L, U, CL, CU, F\n','''    # direct recursions for h: backward h = (d/2) int_z^inf W/W(z) (omega-w), forward from h(z=0)=0
    om = [omega(d) for d in ds]; oL = np.array([x.lo for x in om]); oU = np.array([x.hi for x in om])
    fL = D2[:, None] * r0 * (oL[:, None] - 1.0 - wm.hi); fL = fL - np.abs(fL) * 1e-15 - 1e-15 * D2[:, None]
    fU = D2[:, None] * r0 * (oU[:, None] - 1.0 - wm.lo); fU = fU + np.abs(fU) * 1e-14 + 1e-15 * D2[:, None]
    HL = np.full((m, n), -INF); HU = np.full((m, n), INF); GL = np.full((m, n), -INF); GU = np.full((m, n), INF)
    D = 2 * D2; hl = (oL - 1) * (1 + D * L["A1"][:, n]) - D2 * U["W1"][:, n] - 1e-13; hu = (oU - 1) * (1 + D * U["A1"][:, n]) + 1e-13
    def sm(x, p, q): return np.minimum(x * p, x * q)
    def bg(x, p, q): return np.maximum(x * p, x * q)
    for i in range(n - 1, -1, -1):
        s = dz[i]; k0 = D2 * t.lo[i] * r0; k1 = D2 * t.hi[i + 1] * r1
        mL = mm(k1, s) * r0 * (1 - 1e-9 * (k1 * s < 1e-9)); mU = mm(k0, s) * r1
        eL = np.exp(-k1 * s) * r0; eU = np.exp(-k0 * s) * r1; a0, a1 = fL[:, i], fU[:, i]
        HL[:, i] = sm(hl, eL, 1.0) + np.minimum(0, a0 * mU); HU[:, i] = bg(hu, eL, 1.0) + np.maximum(0, a1 * mU)
        hl = sm(hl, eL, eU) + sm(a0, mL, mU); hu = bg(hu, eL, eU) + bg(a1, mL, mU)
        hl = hl - 4e-16 * (np.abs(hl) + 1); hu = hu + 4e-16 * (np.abs(hu) + 1)
        HL[:, i] -= 1e-15 * (1 + np.abs(HL[:, i])); HU[:, i] += 1e-15 * (1 + np.abs(HU[:, i]))
    hl = np.zeros(m); hu = np.zeros(m)
    for i in range(int(np.searchsorted(GRID, 3.0))):
        s = dz[i]; k0 = D2 * t.lo[i] * r0; k1 = D2 * t.hi[i + 1] * r1
        eL = np.exp(k0 * s) * r0; eU = np.exp(k1 * s) * r1; mU = s * eU * r1; mL = s * r0; a0, a1 = -fU[:, i], -fL[:, i]
        l = sm(hl, 1.0, eU) + np.minimum(0, a0 * mU); u = bg(hu, 1.0, eU) + np.maximum(0, a1 * mU)
        HL[:, i] = np.maximum(HL[:, i], l - 1e-15 * (1 + np.abs(l))); HU[:, i] = np.minimum(HU[:, i], u + 1e-15 * (1 + np.abs(u)))
        hl = sm(hl, eL, eU) + sm(a0, mL, mU); hu = bg(hu, eL, eU) + bg(a1, mL, mU)
        hl = hl - 4e-16 * (np.abs(hl) + 1); hu = hu + 4e-16 * (np.abs(hu) + 1)
    assert np.all(HL <= HU)
    CL["h"] = HL; CU["h"] = HU
    return L, U, CL, CU, F
''')
rep('''    G = 2.0 * D * gam * h + (D / 2) * W2r''','''    h = meet(h, ap(CL["h"][idx], CU["h"][idx], -INF, INF))
    G = 2.0 * D * gam * h + (D / 2) * W2r''')
rep('''    al = (D - 1.0) / om\n''','''    wm = ap(Fc.wm1.lo, Fc.wm1.hi, 0.0, 2 * D * aend)                          # second enclosure: h' from the equation
    G = meet(G, D * (2.0 * gam * h + ((1.0 - 2.0 * a) * h + 1.0 + wm - om) / (2.0 * ac)))
    al = (D - 1.0) / om\n''')
rep('X1 = Fraction(56, 100)','''X1 = Fraction(56, 100)''')
rep('def pos(x)','''def meet(x, y):
    r = I(np.maximum(x.lo, y.lo), np.minimum(x.hi, y.hi)); assert np.all(r.lo <= r.hi); return r
def pos(x)''')
rep('acD.sq() / (16.0 * (iv(0.01) * c0))','acD.sq() / (16.0 * (iv(0.019) * c0))')
rep('    CP = CP - j.sq() * c.sq() * a / (iv(f) * K2)','    CP = CP + G.sq() / (4.0 * (iv(0.98) * c0))\n    CP = CP - j.sq() * c.sq() * a / (iv(f) * K2)')
rep('CP = -4.0 / (D * D) * CT + j * Q["e"] - (2.0 / D) * acD if False else (I(-4.0)','CP = (I(-4.0)')
rep('for fJ in (0.03, 0.2)','for fJ in (0.005, 0.03, 0.2)')
open('out/verify.py','w').write(s)
E
python3 -I work/patch1.py; P=/TOOLS/python3; ($P work/diag.py > work/diag.log 2>&1; grep -A9 -E "^(5|30|64) " work/diag.log | cut -c1-190) & (cd out; $P -I verify.py > ../work/v1.log 2>&1); wait; tail -12 work/v1.log | cut -c1-330
````

### TOOL RESULT  2026-12-28T07:01:09

````
[1]+  Done                    ( $P work/diag.py > work/diag.log 2>&1; grep -A9 -E "^(5|30|64) " work/diag.log | cut -c1-190 )
    Q = dataset(d, idx, CL, CU, Fc); D = float(d); out = {}
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 187, in dataset
    G = meet(G, D * (2.0 * gam * h + ((1.0 - 2.0 * a) * h + 1.0 + wm - om) / (2.0 * ac)))
                                     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~
  File "/WORK/out/verify.py", line 38, in __truediv__
    def __truediv__(s, o): return s * iv(o).inv()
                                      ^^^^^^^^^^^
  File "/WORK/out/verify.py", line 36, in inv
    assert np.all(s.lo >= 0)
           ^^^^^^^^^^^^^^^^^
AssertionError
````

### TOOL CALL Bash  2026-12-28T07:01:13

````
command:
cd /WORK; sed -i 's|/ (2.0 \* ac)))$|/ pos(2.0 * ac)))|' out/verify.py; P=/TOOLS/python3; ($P work/diag.py > work/diag.log 2>&1) & (cd out; $P -I verify.py > ../work/v1.log 2>&1); wait;  grep -A9 -E "^(5|30|64) " work/diag.log | cut -c1-190; tail -12 work/v1.log | cut -c1-330
````

### TOOL RESULT  2026-12-28T07:01:37

````
[1]+  Done                    ( $P work/diag.py > work/diag.log 2>&1 )
5 I min 0.2344 at z=1.4580 II 0.7845 z=2.0000 eta 0.0767 z=0.4565
   z=0.000 gam[-4.9407e-324,6.1046e-05] h[-1e-15,0.00023271] G[1.8766,1.9068] acgp[-0.12505,-0.12495] I 0.3316 II 1.0437 eta 0.0758
   z=0.000 gam[6.1024e-05,0.00012209] h[0.00022913,0.00046542] G[1.8766,1.9068] acgp[-0.12505,-0.12495] I 0.3316 II 1.0437 eta 0.0758
   z=0.250 gam[0.031113,0.031185] h[0.11633,0.1184] G[1.8944,1.9267] acgp[-0.12348,-0.12339] I 0.3094 II 1.0118 eta 0.0761
   z=0.500 gam[0.061469,0.061547] h[0.22717,0.2308] G[1.9467,1.9836] acgp[-0.11905,-0.11897] I 0.2842 II 0.9796 eta 0.0766
   z=1.000 gam[0.11758,0.11766] h[0.41812,0.42029] G[2.1479,2.1712] acgp[-0.10465,-0.10457] I 0.2462 II 0.9097 eta 0.0729
   z=1.458 gam[0.16206,0.16213] h[0.54597,0.54759] G[2.3916,2.4089] acgp[-0.089745,-0.089685] I 0.2344 II 0.8305 eta 0.0602
   z=2.000 gam[0.2064,0.20647] h[0.64697,0.64786] G[2.7127,2.7257] acgp[-0.07453,-0.074488] I 0.2479 II 0.7845 eta 0.0376
   z=0.457 gam[0.056277,0.056354] h[0.20836,0.21205] G[1.934,1.9725] acgp[-0.12,-0.11991] I 0.2884 II 0.9844 eta 0.0767
20 I min 0.0837 at z=0.1680 II 0.2489 z=0.1680 eta 0.0303 z=0.1680
--
30 I min 0.0480 at z=0.1230 II 0.1350 z=0.1230 eta 0.0261 z=0.1230
   z=0.000 gam[-4.9407e-324,8.4197e-06] h[-1e-15,0.00029761] G[1.5295,2.4386] acgp[-0.017246,-0.017237] I 0.0501 II 0.1412 eta 0.0250
   z=0.000 gam[8.4175e-06,1.6839e-05] h[0.00018675,0.00059523] G[1.5295,2.4386] acgp[-0.017246,-0.017237] I 0.0501 II 0.1412 eta 0.0250
   z=0.250 gam[0.0043075,0.004317] h[0.093313,0.15303] G[1.6324,2.3813] acgp[-0.017218,-0.017209] I 0.0520 II 0.1520 eta 0.0234
   z=0.500 gam[0.0086013,0.0086117] h[0.22177,0.26131] G[1.8483,2.2991] acgp[-0.017137,-0.017128] I 0.0562 II 0.1760 eta 0.0208
   z=1.000 gam[0.017102,0.017113] h[0.43851,0.45968] G[2.2234,2.4378] acgp[-0.016853,-0.016846] I 0.0614 II 0.2177 eta 0.0192
   z=0.123 gam[0.0021209,0.0021299] h[0.046466,0.075704] G[1.4815,2.4984] acgp[-0.017239,-0.01723] I 0.0480 II 0.1350 eta 0.0261
   z=0.123 gam[0.0021209,0.0021299] h[0.046466,0.075704] G[1.4815,2.4984] acgp[-0.017239,-0.01723] I 0.0480 II 0.1350 eta 0.0261
   z=0.123 gam[0.0021209,0.0021299] h[0.046466,0.075704] G[1.4815,2.4984] acgp[-0.017239,-0.01723] I 0.0480 II 0.1350 eta 0.0261
40 I min 0.0272 at z=0.0977 II 0.0711 z=0.0977 eta 0.0262 z=0.0981
--
64 I min -inf at z=5.3516 II -0.0055 z=0.0664 eta 0.0350 z=0.0664
   z=0.000 gam[-4.9407e-324,3.8757e-06] h[-3.7792e-06,0.00049214] G[-0.030967,4.0326] acgp[-0.0079385,-0.0079345] I -0.0005 II -0.0010 eta 0.0326
   z=0.000 gam[3.8748e-06,7.7515e-06] h[-7.5584e-06,0.00098428] G[-0.030967,4.0326] acgp[-0.0079385,-0.0079345] I -0.0005 II -0.0010 eta 0.0326
   z=0.250 gam[0.0019834,0.0019878] h[0.044404,0.20284] G[0.87622,3.1669] acgp[-0.0079326,-0.0079286] I 0.0130 II 0.0330 eta 0.0198
   z=0.500 gam[0.0039639,0.0039687] h[0.1942,0.29141] G[1.4874,2.6869] acgp[-0.0079155,-0.0079117] I 0.0213 II 0.0624 eta 0.0136
   z=1.000 gam[0.0079066,0.007912] h[0.42876,0.47516] G[2.0955,2.6009] acgp[-0.0078551,-0.0078519] I 0.0277 II 0.0952 eta 0.0105
   z=5.352 gam[0.040734,0.040749] h[0.96408,0.9653] G[8.3879,8.4518] acgp[-0.0072804,-0.0072798] I -inf II 0.2726 eta 0.0001
   z=0.066 gam[0.00052696,0.00053097] h[-0.0013161,0.068213] G[-0.17538,4.184] acgp[-0.0079381,-0.0079341] I -0.0028 II -0.0055 eta 0.0350
   z=0.066 gam[0.00052696,0.00053097] h[-0.0013161,0.068213] G[-0.17538,4.184] acgp[-0.0079381,-0.0079341] I -0.0028 II -0.0055 eta 0.0350
54 {'hardy': 0.57675, 'x0': -0.21975, 'Khi': 27.05297, 'Klo': 26.86564, 'Ihi': 0.00779, 'Ilo': 0.00779, 'LH': 0.61214, 'IIok': True, 'IIcp': 0.01759, 'eta': 0.03011, 'F1': -0.01984, 'F2': 0.28866, 'om': (1.9815679996211457, 1.9815679996211473), 'ok0': True, 'okI': True, 'okII': False}
55 {'hardy': 0.57645, 'x0': -0.21975, 'Khi': 27.55301, 'Klo': 27.36554, 'Ihi': 0.00664, 'Ilo': 0.00664, 'LH': 0.6121, 'IIok': True, 'IIcp': 0.01482, 'eta': 0.03052, 'F1': -0.02044, '
[... 2673 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:01:46

The remaining width comes from evaluating w on whole cells. w and S are monotone in z, so endpoint evaluation removes that loss.

### TOOL CALL Bash  2026-12-28T07:01:49

````
command:
cd /WORK; cat > work/patch2.py <<'E'
s=open('out/verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''        s.wm1 = pos(iexpm1(-(float(d - 1) * ilog1p(Sm1)))); s.w = 1.0 + s.wm1
''','''        s.wm1 = pos(iexpm1(-(float(d - 1) * ilog1p(Sm1))))
        if np.any(Z.lo < Z.hi):                                              # S increases and w decreases in z
            p, q = Fun(d, I(Z.lo)), Fun(d, I(Z.hi))
            s.S = I(p.S.lo, q.S.hi); s.wm1 = I(q.wm1.lo, p.wm1.hi)
        s.w = 1.0 + s.wm1
''')
open('out/verify.py','w').write(s)
E
python3 -I work/patch2.py; P=/TOOLS/python3; ($P work/diag.py > work/diag.log 2>&1) & (cd out; $P -I verify.py > ../work/v1.log 2>&1); wait;  grep -A9 -E "^(5|64) " work/diag.log | cut -c1-190; tail -12 work/v1.log | cut -c1-330; date -u
````

### TOOL RESULT  2026-12-28T07:02:14

````
[1]+  Done                    ( $P work/diag.py > work/diag.log 2>&1 )
5 I min 0.2348 at z=1.4609 II 0.7855 z=2.0029 eta 0.0754 z=0.5566
   z=0.000 gam[-4.9407e-324,6.1035e-05] h[-1e-15,0.00023092] G[1.8912,1.8922] acgp[-0.12502,-0.12498] I 0.3342 II 1.0543 eta 0.0746
   z=0.000 gam[6.1035e-05,0.00012207] h[0.00023092,0.00046184] G[1.8912,1.8922] acgp[-0.12502,-0.12498] I 0.3341 II 1.0542 eta 0.0746
   z=0.250 gam[0.031119,0.03118] h[0.11723,0.1175] G[1.9093,1.9118] acgp[-0.12346,-0.12341] I 0.3120 II 1.0226 eta 0.0749
   z=0.500 gam[0.061478,0.061538] h[0.2288,0.22917] G[1.963,1.9673] acgp[-0.11903,-0.11898] I 0.2871 II 0.9916 eta 0.0754
   z=1.000 gam[0.11759,0.11765] h[0.41885,0.41957] G[2.1547,2.1644] acgp[-0.10463,-0.10458] I 0.2474 II 0.9150 eta 0.0724
   z=1.461 gam[0.16233,0.16239] h[0.54704,0.54788] G[2.3952,2.4086] acgp[-0.089645,-0.089602] I 0.2348 II 0.8318 eta 0.0600
   z=2.003 gam[0.20663,0.20668] h[0.64758,0.64809] G[2.7156,2.7263] acgp[-0.074454,-0.07442] I 0.2483 II 0.7855 eta 0.0375
   z=0.557 gam[0.068181,0.068242] h[0.25279,0.2532] G[1.9796,1.9843] acgp[-0.1177,-0.11765] I 0.2817 II 0.9842 eta 0.0754
20 I min 0.0915 at z=0.8140 II 0.2934 z=0.0840 eta 0.0263 z=1.0142
--
64 I min -inf at z=5.4727 II 0.0939 z=0.0903 eta 0.0097 z=0.8403
   z=0.000 gam[-4.9407e-324,3.8752e-06] h[-1e-15,0.00024318] G[1.9916,1.9926] acgp[-0.0079375,-0.0079355] I 0.0309 II 0.0940 eta 0.0080
   z=0.000 gam[3.8752e-06,7.7505e-06] h[0.00024318,0.00048636] G[1.9916,1.9926] acgp[-0.0079375,-0.0079355] I 0.0309 II 0.0940 eta 0.0080
   z=0.250 gam[0.0019836,0.0019875] h[0.12341,0.12421] G[2.0023,2.0282] acgp[-0.0079316,-0.0079296] I 0.0305 II 0.0941 eta 0.0081
   z=0.500 gam[0.0039644,0.0039682] h[0.24161,0.24391] G[2.0328,2.1347] acgp[-0.0079145,-0.0079126] I 0.0298 II 0.0949 eta 0.0086
   z=1.000 gam[0.0079073,0.0079112] h[0.45036,0.45371] G[2.2181,2.4758] acgp[-0.0078543,-0.0078527] I 0.0296 II 0.1033 eta 0.0095
   z=5.473 gam[0.041615,0.041629] h[0.96647,0.96659] G[8.6046,8.6549] acgp[-0.0072669,-0.0072665] I -inf II 0.2788 eta 0.0000
   z=0.090 gam[0.0007169,0.00072077] h[0.044917,0.045225] G[1.9916,1.9987] acgp[-0.0079367,-0.0079347] I 0.0308 II 0.0939 eta 0.0080
   z=0.840 gam[0.0066516,0.0066554] h[0.38795,0.39245] G[2.089,2.4024] acgp[-0.0078765,-0.0078748] I 0.0286 II 0.0962 eta 0.0097
54 {'hardy': 0.57678, 'x0': -0.21973, 'Khi': 27.05297, 'Klo': 26.86564, 'Ihi': 0.03413, 'Ilo': 0.03418, 'LH': 0.61214, 'IIok': True, 'IIcp': 0.11108, 'eta': 0.01113, 'F1': -0.00086, 'F2': 0.30764, 'om': (1.9815679996211457, 1.9815679996211473), 'ok0': True, 'okI': True, 'okII': False}
55 {'hardy': 0.57649, 'x0': -0.21973, 'Khi': 27.553, 'Klo': 27.36554, 'Ihi': 0.03347, 'Ilo': 0.03352, 'LH': 0.6121, 'IIok': True, 'IIcp': 0.10908, 'eta': 0.01096, 'F1': -0.00088, 'F2': 0.30761, 'om': (1.9819015688704986, 1.9819015688705006), 'ok0': True, 'okI': True, 'okII': False}
56 {'hardy': 0.5762, 'x0': -0.21973, 'Khi': 28.05304, 'Klo': 27.86544, 'Ihi': 0.03284, 'Ilo': 0.03288, 'LH': 0.61206, 'IIok': True, 'IIcp': 0.10716, 'eta': 0.0108, 'F1': -0.00089, 'F2': 0.30757, 'om': (1.982223280044301, 1.9822232800443025), 'ok0': True, 'okI': True, 'okII': False}
57 {'hardy': 0.57593, 'x0': -0.21973, 'Khi': 28.55307, 'Klo': 28.36535, 'Ihi': 0.03222, 'Ilo': 0.03226, 'LH': 0.61203, 'IIok': True, 'IIcp': 0.1053, 'eta': 0.01064, 'F1': -0.0009, 'F2': 0.30754, 'om': (1.98253375437891, 1.982533754378912), 'ok0': True, 'okI': True, 'okII': False}
58 {'hardy': 0.57567, 'x0': -0.21973, 'Khi': 29.0531, 'Klo': 28.86525, 'Ihi': 0.03163, 'Ilo': 0.03166, 'LH': 0.61199, 'IIok': True, 'IIcp': 0.1035, 'eta': 0.01048, 'F1': -0.00092, 'F2': 0.3075, 'om': (1.9828335704630335, 1.9828335704630349), 'ok0': True, 'okI': True, 'okII': False}
59 {'hardy': 0.57541, 'x0': -0.21973, 'Khi': 29.55314, 'Klo': 29.36517, 'Ihi': 0.03105, 'Ilo': 0.03109, 'LH': 0.61196, 'IIok': True, 'IIcp': 0.10176, 'eta': 0.01033, 'F1': -0.00093, 'F2': 0.30747, 'om': (1.9831232678354604, 1.9831232678354624), 'ok0': True, '
[... 1487 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:02:20

Both main conditions now pass rigorously up to d=62, with one small failure left (F1 about −0.001 at x1=0.56). Next I'm tuning the splittings to find the true limit of this argument.

### TOOL CALL Bash  2026-12-28T07:02:29

````
command:
cd /WORK; cat > work/tune.py <<'E'
import sys; sys.path.insert(0,'work')
import numpy as np
from one import data
from ek import Kof
from concurrent.futures import ProcessPoolExecutor
FJ=(.0003,.001,.003,.01,.03,.1,.3)
def I(D,K,kj):
    d,a,c,g,G,e,al,h=[D[k] for k in('d','a','c','g','G','e','al','h')]
    LH=K-al*c*h; LJ=K+al*a*h; CT=K*d*(d-1)*g*g-al/2*G
    j=4*kj*g*g; Dd=np.abs(8*kj*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    CP=-4*CT/d**2+j*e-(2/d)*Dd*a*c; best=np.full(a.shape,-9.)
    for f in np.geomspace(3e-4,.9,50):
        for fJ in FJ:
            cx=(1-f)*LH*kH2+(1-fJ)*LJ*kJ2-CT
            r=CP-j*j*c*c*a/(f*LH)-j*j*a*a*c/(fJ*LJ)-(Dd*a*c)**2/(16*np.maximum(cx,1e-300))
            best=np.maximum(best,np.where((cx>0)&(LH>0),r,-9.))
    return best.min()*d
def IIx(D,k2,f,c2f):
    d,a,c,g,G,e=[D[k] for k in('d','a','c','g','G','e')]; K2=k2*d
    j=4*K2*g*g; Dd=np.abs(8*K2*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    c0=(1-f)*K2*(kH2+kJ2)-K2*d*(d-1)*g*g; c1=(1-c2f)*c0; c2=c2f*c0
    if c0.min()<=0: return None
    eta=(G*G*a*c/(4*c1)).max()
    CP=(2/d)*G-4*K2*(d-1)/d*g*g+j*e-(2/d)*Dd*a*c+G*G/(4*c1)-j*j*c*c*a/(f*K2)-j*j*a*a*c/(f*K2)-(Dd*a*c)**2/(16*c2)
    if CP.min()<=0: return None
    F=lambda M: D['om']*(1-1/M)-eta-K2*(d-1)/d*(1-M**(-2/d))
    xs=np.linspace(.3,.7,801); ok=[x for x in xs if F(np.exp(x/d))>0]
    return ok[0] if ok and F(D['om'])>0 else None
def job(d):
    D=data(d); s0=np.max(D['g']**2*D['a']*D['c']); x0=-d*d/2*np.log(1+4*s0)
    best=min((v,k2,f,q) for k2 in (.3,.35,.4,.45,.5) for f in (.003,.005,.01,.02,.04) for q in (.005,.02) if (v:=IIx(D,k2,f,q)) is not None)
    r=[(k,round(I(D,Kof(d,best[0]+.003),d/2-k),3),round(I(D,Kof(d,x0),d/2-k),3)) for k in (.5,.8,1,1.3)]
    return d,best,r
with ProcessPoolExecutor(11) as ex:
    for x in ex.map(job,[60,62,63,64,65,66,67,68,69,70,71,72,74]): print(x,flush=True)
E
/TOOLS/python3 work/tune.py; sed -n 1,200p notes.md | grep -n "" | tail -80 | cut -c1-400
````

### TOOL RESULT  2026-12-28T07:02:29

````
Traceback (most recent call last):
  File "/WORK/work/tune.py", line 3, in <module>
    from one import data
  File "/WORK/work/one.py", line 1, in <module>
    import sys; sys.path.insert(0,sys.argv[1]+'/work')
                                  ~~~~~~~~^^^
IndexError: list index out of range
1:# notes (session 2026-12-28, start 06:26 UTC)
2:Metric g=lambda^2dx^2, A,C rescaled spinors |A|^2=a,|C|^2=c=1-a, y=grad a, X=y+(2/d)B, t=1-2a, e=t+4ac gam, u=1+2a gam, v=1-2c gam,
3:al_k=T_kA, be_k=T_kC. R:=grad P+4 gam P y = eX-2Lam(B,.), |R|^2<=4 P T.
4:KEY closed form (derived by hand, to test numerically): S1=div Y, Y=grad P/2-4 gam P B:
5:S1 = 2P[(d-1)/d(2 gam t+4ac gam^2) -(d^2-d+2)gam^2|y|^2 - E0] -2d gam gradP.X+(d-2)gam y.gradP + (1/2) sum_k Q(T_k,T_k)
6:Q(al,be)=2c|al|^2+2a|be|^2+8<A,al><C,be>-2 sum_j(<c_j be,A>+<c_j C,al>)^2-4<c_B be,al>
7:Scheme: (i) E0+S1/2>= chi|X|^2 all d. (ii) regime 1 (s near 1): Seo f(s) with kappa near kappa_min + m S1.
8:(iii) regime 2 (larger s): exact: avg w = omega + avg G (X.B+(2/d)P), G=|h'-2d gam h| (h=h_d). Cauchy-Schwarz with avg chi|X|^2<=(d-1)/d(1-s^-2).
9:Large d: regime 1 good for log(s^d)<=3/d, regime 2 for >=1/(2d). So overlap.
10:## Findings by ~07:00 UTC
11:- S1 closed form VERIFIED numerically d=3..10 (1e-15). Sharp bound Q>=-4 sqrt(P)|al||be| (numerically exact, mu=4). |R|<=2sqrtP(sqrt c|al|+sqrt a|be|).
12:- Regime 1 + regime 2 overlap for all d (work/scal.py). E0+S1/2>=0 has wide margin for all d.
13:- Regime 1 pointwise form is OK for d<=~20 with constant K=1+kappa=d/2-0.3, m=0.3K. FAILS for large d (d>~25) already at P=0, X||B, T minimal,
14:  g=d*gam>2.3: X^2 coefficient (d/2)(2+g t-g^2)-like + slack/(4a). Near s=1 h,k are forced, extra Yamabe test functions zeta_sigma have the wrong sign
15:  (T_H coefficient at a->0 becomes 1-sum nu cosh). So pointwise certificates cannot reach s=1 for large d. With a cutoff they give deficit <= C(4a*)^{d/2}.
16:- New closed quadratic field: q(a)[(X.B)X-|X|^2B/2] (div X and dX=(2/d)dB are first order). Gives +q t/2|X|^2 but cubic terms need sup T <= c. No sup bound known.
17:## Simplification (07:00 UTC): NO need for Y/S1. Use field j(a) P B, j odd:
18: -div(jPB) = jeP - j R.B - P(j'-(2d+4) gam j)(X.B-(2/d)|B|^2), R=grad P+4 gam P y = eX-2Lam(B,.), |R|<=2sqrtP(sqrt c|TA|+sqrt a|TC|)
19: And M=mu/V0 >= 1-small is automatic: E0>=-(4(d-1)/d) gam^2 P. For M in [M0,1) use K slightly above d/2. So theorem = E1+(K-1)E0-div(jPB)>=0 for K near d/2
20: (range K(M)=(1-1/M)/(1-M^{-2/d})) + regime 2 for larger M. X^2 form at P=0 is >=0 up to d~65-75 only.
21:## Final scheme (07:20 UTC) for 5<=d<=64 (pointwise certificates checked numerically OK, copositive test work/ek.py)
22:M=mu/V0, kap(M)=(1-1/M)/(1-M^{-2/d}). I/S^d >= M-K(M-M^{1-2/d})+pos*int E_K. E_K affine in K, j FIXED, so check at K_hi=kap(M0),K_lo=kap(M1).
23:(I0) M0=(1+4 sup gam^2 ac)^{-d/2}. (I) E_K>=0. (II) G(X.B+2P/d)+K2 E0-div(j2PB)+eta2>=0, single K2~d/2 covers [M1,omega]. M>omega trivial.
24:1-D reduction: b<=sqrt(ac), sqrtP*b<=ac/2. Form in (sqrtP,p=|TA|,q=|TC|,x=|X|) with p>=kH x, q>=kJ x.
25:Rigorous h: h=(om-1)(1+d A1)-(d/2)W1, positive recursions in z=log(c/a); G=2d gam h+[(d/2)W2-(om-1)d A2]/(ac).
26:Equality: T=X=P=0 => Killing pair => orbit (max a=1,min a=0 argument).
27:d>=65: only near-sharp bound: h=t field gives I>=S^d(1-~1/(7d)), so C_d>=S_d(1-~1/(7d^2)). Open: d>=65 exact (rigid regime: obstruction radial jets g in(2.3,.5log 9d)).
28:## Proof of grad P formula (done by hand): F(A,C)=|A|^2|C|^2-sum<c_jC,A>^2, F_A=2cA-2B_j c_jC, F_C=2aC+2B_j c_jA, |F_A|^2=4cP,|F_C|^2=4aP,
29: u<F_A,c_kC>+v<F_C,c_kA>=0, c_l c_k c_j+c_j c_k c_l=2(-d_lk c_j-d_kj c_l+d_lj c_k) => grad P=R-4 gam P y, R_k=<F_A,al_k>+<F_C,be_k>.
30:Choice: x1=0.56 (M1=e^{x1/d}), kj=d/2-1, K2=d/2, j2=4 K2 gam|gam|. u=c^b/S, v=a^b/S, e=(c^{1+b}-a^{1+b})/S, b=1/(d-1).
31:## Idea for d>=65 (rigid regime, after partial is written): 
32: S1 cutoff certificate => dlt<=e^{-cd}. S2 Moebius
[... 293 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:02:31

````
command:
cd /WORK; time /TOOLS/python3 work/tune.py . ; date -u
````

### TOOL RESULT  2026-12-28T07:02:32

````
(60, (np.float64(0.5295), 0.5, 0.003, 0.005), [(0.5, np.float64(1.953), np.float64(1.952)), (0.8, np.float64(1.953), np.float64(1.952)), (1, np.float64(1.953), np.float64(1.952)), (1.3, np.float64(1.953), np.float64(1.952))])
(62, (np.float64(0.53), 0.5, 0.003, 0.005), [(0.5, np.float64(1.955), np.float64(1.954)), (0.8, np.float64(1.955), np.float64(1.954)), (1, np.float64(1.954), np.float64(1.954)), (1.3, np.float64(1.954), np.float64(1.954))])
(63, (np.float64(0.53), 0.5, 0.003, 0.005), [(0.5, np.float64(1.955), np.float64(1.955)), (0.8, np.float64(1.955), np.float64(1.955)), (1, np.float64(1.955), np.float64(1.954)), (1.3, np.float64(1.955), np.float64(1.954))])
(64, (np.float64(0.5305), 0.5, 0.003, 0.005), [(0.5, np.float64(1.956), np.float64(1.955)), (0.8, np.float64(1.956), np.float64(1.955)), (1, np.float64(1.956), np.float64(1.955)), (1.3, np.float64(1.956), np.float64(1.955))])
(65, (np.float64(0.5305), 0.5, 0.003, 0.005), [(0.5, np.float64(-585.0), np.float64(1.956)), (0.8, np.float64(-585.0), np.float64(1.956)), (1, np.float64(-585.0), np.float64(1.956)), (1.3, np.float64(-585.0), np.float64(1.956))])
(66, (np.float64(0.5305), 0.5, 0.003, 0.005), [(0.5, np.float64(-594.0), np.float64(1.957)), (0.8, np.float64(-594.0), np.float64(1.957)), (1, np.float64(-594.0), np.float64(1.956)), (1.3, np.float64(-594.0), np.float64(1.956))])
(67, (np.float64(0.531), 0.5, 0.003, 0.005), [(0.5, np.float64(-603.0), np.float64(1.957)), (0.8, np.float64(-603.0), np.float64(1.957)), (1, np.float64(-603.0), np.float64(1.957)), (1.3, np.float64(-603.0), np.float64(1.957))])
(68, (np.float64(0.531), 0.5, 0.003, 0.005), [(0.5, np.float64(-612.0), np.float64(1.958)), (0.8, np.float64(-612.0), np.float64(1.958)), (1, np.float64(-612.0), np.float64(1.958)), (1.3, np.float64(-612.0), np.float64(1.958))])
(69, (np.float64(0.531), 0.5, 0.003, 0.005), [(0.5, np.float64(-621.0), np.float64(1.958)), (0.8, np.float64(-621.0), np.float64(1.958)), (1, np.float64(-621.0), np.float64(1.958)), (1.3, np.float64(-621.0), np.float64(1.958))])
(70, (np.float64(0.5315), 0.5, 0.003, 0.005), [(0.5, np.float64(-630.0), np.float64(1.959)), (0.8, np.float64(-630.0), np.float64(1.959)), (1, np.float64(-630.0), np.float64(1.959)), (1.3, np.float64(-630.0), np.float64(1.959))])
(71, (np.float64(0.5315), 0.5, 0.003, 0.005), [(0.5, np.float64(-639.0), np.float64(1.96)), (0.8, np.float64(-639.0), np.float64(1.959)), (1, np.float64(-639.0), np.float64(1.959)), (1.3, np.float64(-639.0), np.float64(1.959))])
(72, (np.float64(0.5315), 0.5, 0.003, 0.005), [(0.5, np.float64(-648.0), np.float64(1.96)), (0.8, np.float64(-648.0), np.float64(1.96)), (1, np.float64(-648.0), np.float64(1.96)), (1.3, np.float64(-648.0), np.float64(1.96))])
(74, (np.float64(0.532), 0.5, 0.003, 0.005), [(0.5, np.float64(-666.0), np.float64(1.961)), (0.8, np.float64(-666.0), np.float64(1.961)), (1, np.float64(-666.0), np.float64(1.961)), (1.3, np.float64(-666.0), np.float64(1.961))])

real	0m0.511s
user	0m1.952s
sys	0m0.152s
Mon Dec 28 07:02:32 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:09:50

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 07:20 D*=64 fixed: K2=d/2, f=.003, c2 frac .005, x1 = .5355 (start .5305). d=65 fails at K_lo.
## Theorem 2 (all d>=65): C_d >= (1-0.27/d^3) S_d. Proof scheme (uniform in beta=1/d in [0,1/65]):
 Lemma w: w>=2-(1+b)t^2 (series coeff sign n[(1+2b)(3+b)-(1-b)n], one sign change, L(0)=0,L(1)>0).
 h~=th t, th=d^2/(d^2-1), om~=2-d/(d^2-1). omega=((d-1)^2/d)(Gam((d-1)/2)/Gam(d/2))^2 <= 4(d-1)^2/(d(2d-3)) (Watson y+1/4).
 field hB gives avg w>=om~+avg slack+avg G_h(X.B+2P/d). field kX, k=th t-sig(z): div(kX)=2k(cT_H-aT_J)-G_k(|X|^2-(2/d)X.B). leftover (G_h-G_k)X.B=(2g sig+sig_z/(ac))X.B absorbed by slack w-w~.
 L_H=(d/2)(3a-2a^2)-kap'+dal c k-(d/2)(th-1)ct+(d/2)c sig, K=d/2-kap', alpha=d/2-dal, dal in[(1-2B^2)/(2(2-B-2B^2)), 1/(4(1-B))]
 k_H^2+k_J^2=(d/(4(d-1)))(1/(ac)+4gam^2). g=d gam<=.5134 z for d>=65.
 Regime II: K1=d/2, no jPB. eta=G^2ac/(4c)+(2ac/d)(g^2-G)_+.
E
cat > work/unif.py <<'E'
import sys; sys.path.insert(0,'out')
import numpy as np
from verify import *
def phi1(y):            # (1-e^{-y})/y decreasing, y>=0
    def p(x): return np.where(x<1e-12,1.0,-np.expm1(-x)/np.maximum(x,1e-300))
    return I(p(y.hi)*(1-1e-14)-1e-12*(y.hi<1e-12)*0-1e-12, p(y.lo)*(1+1e-14)+1e-15)
def unif(z,be,x1,sig,sz,f=.02,fJ=.03,split=.5):
    b=be/(1.0-be)
    a=1.0/(1.0+iexp(z)); c=1.0/(1.0+iexp(-z)); ac=a*c
    lc=ilog1p(iexp(-z))                          # -log c >=0
    la=lc+z
    cb=iexp(-(b*lc)); ab=iexp(-(b*la))
    S=a*ab+c*cb
    S1=a*la*phi1(b*la)+c*lc*phi1(b*lc)           # (1-S)/b
    y=b*S1; q=I(np.ones_like(y.lo), up(1.0/(1.0-y.hi)))   # -log(1-y)/y in [1,1/(1-y)]
    H=S1*q
    w=iexp(H)
    g=cb*z*phi1(b*z)/(2.0*(1.0-be)*S)
    gam=be*g
    t=pos(1.0-2.0*a); th=1.0/(1.0-be*be); e=t+4.0*ac*gam; e=I(e.lo,np.minimum(e.hi,1.0))
    Gh=th*(2.0*g*t+2.0)
    k=th*t-sig; Gk=Gh-(2.0*g*sig+sz/ac)
    om=I((2.0-be/(1.0-be*be)).lo,(4.0*(1.0-be).sq()/(2.0-3.0*be)).hi)
    al=(1.0-be)/om                               # alpha/d
    dal=I(((1.0-2.0*be*be)/(2.0*(2.0-be-2.0*be*be))).lo,(1.0/(4.0*(1.0-be))).hi)
    Nw=(1.0-be)/om
    y0=0.2316
    r={}
    for nm,kp in (('lo',I(x1/4*(1+1e-15))),('hi',I(-y0/4*np.exp(y0/65)*(1+1e-14)))):
        lH=0.5*a*(3.0-2.0*a)+0.5*c*sig+be*(dal*c*k-kp)-0.5*be*be*th*c*t
        lJ=0.5-be*kp+al*a*k
        u=1.0+2.0*a*gam; v=1.0-2.0*c*gam
        kH=u.sq()/(4.0*(1.0-be)*a); kJ=v.sq()/(4.0*(1.0-be)*c)
        CT=(0.5-be*kp)*(1.0-be)*g.sq()-0.5*al*Gk
        cx=(1-f)*(0.5*(3.0-2.0*a)+0.5*c*sig/a+(be*(dal*c*k-kp)-0.5*be*be*th*c*t)/a)*(u.sq()/(4.0*(1.0-be)))+(1-fJ)*lJ*kJ-CT
        G1=2.0*(1.0+b)*be*g.sq()*ac-(cb*a+ab*c)/(2.0*(1.0-be)*S)
        acD=be*(4.0*g*G1-(4.0+8.0*be)*g*g.sq()*ac)
        aD=I(np.maximum(abs(acD.lo),abs(acD.hi)))
        CP=2.0*g.sq()*(e-(1.0-2.0*be*kp)*(1.0-be))+2.0*al*Gh-2.0*aD
        ok=(lH.lo>0)&(cx.lo>0)&(lJ.lo>0)
        lh=I(np.where(ok,lH.lo,1)); lj=I(np.where(ok,lJ.lo,1)); cc=I(np.where(ok,cx.lo,1))
        P=CP-4.0*be*be*g.sq().sq()*c.sq()*ac/c/(f*lh)-4.0*be*be*g.sq().sq()*a*ac/(fJ*lj)-aD.sq()/(16.0*(1-split)*cc)
        lam=(2.0*g*sig+sz/ac)
        slack=w-2.0+(1.0+b)*t.sq()
        lin=np.where(lam.hi>0,(slack-Nw*lam.sq()*ac*be/(4.0*split*cc)).lo,0.0)
        r[nm]=(np.where(ok,P.lo,-9),lH.lo,cx.lo,lin)
    # regime II (K1=d/2): coefficient of X^2 over d
    c0=0.5*((1.0/ac+4.0*gam.sq())/(4.0*(1.0-be))-(1.0-be)*g.sq())
    pp=g.sq()-Gh
    eta=Gh.sq()*ac/(4.0*I(np.maximum(c0.lo,1e-9)))+2.0*ac*I(np.maximum(pp.lo,0),np.maximum(pp.hi,0))
    return r,c0.lo,eta.hi,(g.hi/np.maximum(z.hi,1e-9)),(g.sq()*ac).hi
if __name__=="__main__":
    n=2560; zg=np.arange(n+1)/64.0
    z1,z2,s0,x1=[float(v) for v in sys.argv[1:5]]; nb=8
    for ib in range(nb):
        be=I(np.array(dn(ib/nb/65)) if ib else 0.0, up((ib+1)/nb/65))
        lo,hi=zg[:-1],zg[1:]
        s=lambda z:s0*np.clip((z-z1)/(z2-z1),0,1)
        sig=I(dn(s(lo)),up(s(hi))); sig=I(np.where(hi<=z1,0,sig.lo),np.where(hi<=z1,0,sig.hi)); act=(lo>=z1)&(hi<=z2); sz=I(np.where(act,s0/(z2-z1),0.0))
        r,c0,eta,gz,s0m=unif(I(lo,hi),be,x1,sig,sz)
        print(ib,*['%s P %.3f@%.2f lH %.4g cx %.3f@%.2f lin %.4f@%.2f |'%(nm,v[0].min(),lo[v[0].argmin()],v[1].min(),v[2].min(),lo[v[2].argmin()],v[3].min(),lo[v[3].argmin()]) for nm,v in r.items()],'II c0 %.3f eta %.4f@%.2f g/z %.4f s0 %.4f'%(c0.min(),eta.max(),lo[eta.argmax()],gz.max(),s0m.max()))
E
P=/TOOLS/python3; for a in "3 4.5 .05 .6" "2.5 4.5 .08 .6" "2.5 4.5 .15 .6"; do echo "== $a"; $P work/unif.py $a 2>&1 | tail -8; done
````

### TOOL RESULT  2026-12-28T07:09:51

````
Mon Dec 28 07:09:51 UTC 2026
== 3 4.5 .05 .6
0 lo P -9.000@3.52 lH 0.025 cx -0.755@4.48 lin -0.0217@0.00 | hi P -9.000@3.52 lH 0.025 cx -0.755@4.48 lin -0.0217@0.00 | II c0 0.495 eta 0.6182@1.28 g/z 0.5036 s0 0.1122
1 lo P -9.000@3.52 lH 0.02516 cx -0.737@4.48 lin -0.0226@0.00 | hi P -9.000@3.53 lH 0.02556 cx -0.730@4.48 lin -0.0226@0.00 | II c0 0.496 eta 0.6171@1.28 g/z 0.5046 s0 0.1122
2 lo P -9.000@3.53 lH 0.02532 cx -0.719@4.48 lin -0.0236@0.00 | hi P -9.000@3.53 lH 0.02612 cx -0.706@4.48 lin -0.0236@0.00 | II c0 0.497 eta 0.6160@1.28 g/z 0.5056 s0 0.1122
3 lo P -9.000@3.55 lH 0.02548 cx -0.701@4.48 lin -0.0245@0.00 | hi P -9.000@3.55 lH 0.02668 cx -0.681@4.48 lin -0.0245@0.00 | II c0 0.498 eta 0.6149@1.27 g/z 0.5066 s0 0.1122
4 lo P -9.000@3.55 lH 0.02563 cx -0.683@4.48 lin -0.0254@0.00 | hi P -9.000@3.56 lH 0.02723 cx -0.656@4.48 lin -0.0254@0.00 | II c0 0.499 eta 0.6138@1.27 g/z 0.5076 s0 0.1122
5 lo P -9.000@3.56 lH 0.02579 cx -0.665@4.48 lin -0.0263@0.00 | hi P -9.000@3.58 lH 0.02779 cx -0.631@4.48 lin -0.0263@0.00 | II c0 0.500 eta 0.6128@1.27 g/z 0.5086 s0 0.1122
6 lo P -9.000@3.58 lH 0.02593 cx -0.648@4.48 lin -0.1525@3.56 | hi P -9.000@3.59 lH 0.02834 cx -0.606@4.48 lin -0.0272@0.00 | II c0 0.501 eta 0.6117@1.27 g/z 0.5096 s0 0.1123
7 lo P -9.000@3.58 lH 0.02608 cx -0.630@4.48 lin -0.0282@0.00 | hi P -9.000@3.61 lH 0.02888 cx -0.581@4.48 lin -0.0282@0.00 | II c0 0.502 eta 0.6106@1.27 g/z 0.5106 s0 0.1123
== 2.5 4.5 .08 .6
0 lo P -9.000@3.53 lH 0.04 cx -0.617@4.48 lin -0.0217@0.00 | hi P -9.000@3.53 lH 0.04 cx -0.617@4.48 lin -0.0217@0.00 | II c0 0.495 eta 0.6182@1.28 g/z 0.5036 s0 0.1122
1 lo P -9.000@3.55 lH 0.04015 cx -0.598@4.48 lin -0.0226@0.00 | hi P -9.000@3.55 lH 0.04055 cx -0.592@4.48 lin -0.0226@0.00 | II c0 0.496 eta 0.6171@1.28 g/z 0.5046 s0 0.1122
2 lo P -9.000@3.56 lH 0.04029 cx -0.579@4.48 lin -0.0236@0.00 | hi P -9.000@3.56 lH 0.04109 cx -0.566@4.48 lin -0.0236@0.00 | II c0 0.497 eta 0.6160@1.28 g/z 0.5056 s0 0.1122
3 lo P -9.000@3.56 lH 0.04044 cx -0.561@4.48 lin -0.0245@0.00 | hi P -9.000@3.58 lH 0.04164 cx -0.541@4.48 lin -0.0245@0.00 | II c0 0.498 eta 0.6149@1.27 g/z 0.5066 s0 0.1122
4 lo P -9.000@3.58 lH 0.04058 cx -0.542@4.48 lin -0.0254@0.00 | hi P -9.000@3.59 lH 0.04218 cx -0.515@4.48 lin -0.0254@0.00 | II c0 0.499 eta 0.6138@1.27 g/z 0.5076 s0 0.1122
5 lo P -9.000@3.59 lH 0.04071 cx -0.524@4.48 lin -0.0263@0.00 | hi P -9.000@3.61 lH 0.04271 cx -0.490@4.48 lin -0.0263@0.00 | II c0 0.500 eta 0.6128@1.27 g/z 0.5086 s0 0.1122
6 lo P -9.000@3.61 lH 0.04085 cx -0.506@4.48 lin -0.1287@3.59 | hi P -9.000@3.62 lH 0.04325 cx -0.464@4.48 lin -0.0272@0.00 | II c0 0.501 eta 0.6117@1.27 g/z 0.5096 s0 0.1123
7 lo P -9.000@3.61 lH 0.04098 cx -0.488@4.48 lin -0.0282@0.00 | hi P -9.000@3.64 lH 0.04378 cx -0.439@4.48 lin -0.0282@0.00 | II c0 0.502 eta 0.6106@1.27 g/z 0.5106 s0 0.1123
== 2.5 4.5 .15 .6
0 lo P -9.000@3.25 lH 0.075 cx -0.745@4.48 lin -0.0217@0.00 | hi P -9.000@3.25 lH 0.075 cx -0.745@4.48 lin -0.0217@0.00 | II c0 0.495 eta 0.6182@1.28 g/z 0.5036 s0 0.1122
1 lo P -9.000@3.25 lH 0.07511 cx -0.724@4.48 lin -0.0226@0.00 | hi P -9.000@3.25 lH 0.07551 cx -0.718@4.48 lin -0.0226@0.00 | II c0 0.496 eta 0.6171@1.28 g/z 0.5046 s0 0.1122
2 lo P -9.000@3.27 lH 0.07523 cx -0.704@4.48 lin -0.0563@3.25 | hi P -9.000@3.27 lH 0.07603 cx -0.690@4.48 lin -0.0236@0.00 | II c0 0.497 eta 0.6160@1.28 g/z 0.5056 s0 0.1122
3 lo P -9.000@3.27 lH 0.07533 cx -0.683@4.48 lin -0.0245@0.00 | hi P -9.000@3.28 lH 0.07654 cx -0.663@4.48 lin -0.0934@3.27 | II c0 0.498 eta 0.6149@1.27 g/z 0.5066 s0 0.1122
4 lo P -9.000@3.28 lH 0.07544 cx -0.663@4.48 lin -0.1048@3.27 | hi P -9.000@3.28 lH 0.07704 cx -0.635@4.48 lin -0.0254@0.00 | II c0 0.499 eta 0.6138@1.27 g/z 0.5076 s0 0.1122
5 lo P -9.000@3.28 lH 0.07554 cx -0.643@4.48 lin -0.0320@3.27 | hi P -9.000@3.30 lH 0.07755 cx -0.608@4.48 lin -0.0471@3.28 | II c0 0.500 eta 0.6128@1.27 g/z 0.5086 s0 0.1122
6 lo P -9.000@3.30 lH 0.07564 cx -0.622@4.48 lin -0.1313@3.28 | hi P -9.000@3.31 lH
[... 266 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:09:54

````
command:
cd /WORK; cat > work/patch3.py <<'E'
s=open('out/verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('X1 = Fraction(56, 100)','X1 = Fraction(5355, 10000)')
rep('j, acD = P_terms(Q, K2); f = 0.02','j, acD = P_terms(Q, K2); f = 0.003')
rep('# G^2 a c/(4 c1) with c1 = 0.98 c0, c2 = 0.02 c0','# G^2 a c/(4 c1) with c1 = 0.995 c0, c2 = 0.0049 c0')
s=s.replace('iv(0.98) * c0','iv(0.995) * c0'); rep('iv(0.019) * c0','iv(0.0049) * c0')
rep('FS = [0.5, 0.2, 0.05, 0.02, 0.01, 0.005, 0.002]','FS = [0.5, 0.2, 0.05, 0.02, 0.01, 0.005, 0.002, 0.0007]')
rep('for fJ in (0.005, 0.03, 0.2)','for fJ in (0.001, 0.005, 0.03, 0.2)')
open('out/verify.py','w').write(s)
E
python3 -I work/patch3.py; cd out; /TOOLS/python3 -I verify.py > ../work/v2.log 2>&1; tail -14 ../work/v2.log | cut -c1-330; date -u
````

### TOOL RESULT  2026-12-28T07:10:29

````
52 {'hardy': 0.5774, 'x0': -0.21973, 'Khi': 26.05289, 'Klo': 25.87171, 'Ihi': 0.03553, 'Ilo': 0.03557, 'LH': 0.61807, 'IIok': True, 'IIcp': 0.11406, 'eta': 0.01109, 'F1': -0.00089, 'F2': 0.30812, 'om': (1.9808625642350224, 1.9808625642350237), 'ok0': True, 'okI': True, 'okII': False}
53 {'hardy': 0.57708, 'x0': -0.21973, 'Khi': 26.55293, 'Klo': 26.3716, 'Ihi': 0.03482, 'Ilo': 0.03486, 'LH': 0.61803, 'IIok': True, 'IIcp': 0.11193, 'eta': 0.01091, 'F1': -0.00091, 'F2': 0.30808, 'om': (1.9812219044092945, 1.9812219044092965), 'ok0': True, 'okI': True, 'okII': False}
54 {'hardy': 0.57678, 'x0': -0.21973, 'Khi': 27.05297, 'Klo': 26.8715, 'Ihi': 0.03413, 'Ilo': 0.03418, 'LH': 0.618, 'IIok': True, 'IIcp': 0.10988, 'eta': 0.01074, 'F1': -0.00092, 'F2': 0.30803, 'om': (1.9815679996211457, 1.9815679996211473), 'ok0': True, 'okI': True, 'okII': False}
55 {'hardy': 0.57649, 'x0': -0.21973, 'Khi': 27.553, 'Klo': 27.3714, 'Ihi': 0.03347, 'Ilo': 0.03352, 'LH': 0.61796, 'IIok': True, 'IIcp': 0.10791, 'eta': 0.01058, 'F1': -0.00093, 'F2': 0.30799, 'om': (1.9819015688704986, 1.9819015688705006), 'ok0': True, 'okI': True, 'okII': False}
56 {'hardy': 0.5762, 'x0': -0.21973, 'Khi': 28.05304, 'Klo': 27.87131, 'Ihi': 0.03284, 'Ilo': 0.03288, 'LH': 0.61793, 'IIok': True, 'IIcp': 0.106, 'eta': 0.01042, 'F1': -0.00094, 'F2': 0.30795, 'om': (1.982223280044301, 1.9822232800443025), 'ok0': True, 'okI': True, 'okII': False}
57 {'hardy': 0.57593, 'x0': -0.21973, 'Khi': 28.55307, 'Klo': 28.37122, 'Ihi': 0.03222, 'Ilo': 0.03226, 'LH': 0.6179, 'IIok': True, 'IIcp': 0.10416, 'eta': 0.01026, 'F1': -0.00095, 'F2': 0.30791, 'om': (1.98253375437891, 1.982533754378912), 'ok0': True, 'okI': True, 'okII': False}
58 {'hardy': 0.57567, 'x0': -0.21973, 'Khi': 29.0531, 'Klo': 28.87113, 'Ihi': 0.03163, 'Ilo': 0.03166, 'LH': 0.61787, 'IIok': True, 'IIcp': 0.10238, 'eta': 0.01012, 'F1': -0.00096, 'F2': 0.30787, 'om': (1.9828335704630335, 1.9828335704630349), 'ok0': True, 'okI': True, 'okII': False}
59 {'hardy': 0.57541, 'x0': -0.21973, 'Khi': 29.55314, 'Klo': 29.37105, 'Ihi': 0.03105, 'Ilo': 0.03109, 'LH': 0.61784, 'IIok': True, 'IIcp': 0.10067, 'eta': 0.00997, 'F1': -0.00098, 'F2': 0.30783, 'om': (1.9831232678354604, 1.9831232678354624), 'ok0': True, 'okI': True, 'okII': False}
60 {'hardy': 0.57516, 'x0': -0.21973, 'Khi': 30.05316, 'Klo': 29.87097, 'Ihi': 0.03049, 'Ilo': 0.03053, 'LH': 0.61781, 'IIok': True, 'IIcp': 0.09901, 'eta': 0.00983, 'F1': -0.00099, 'F2': 0.3078, 'om': (1.983403350224661, 1.9834033502246624), 'ok0': True, 'okI': True, 'okII': False}
61 {'hardy': 0.57493, 'x0': -0.21973, 'Khi': 30.55319, 'Klo': 30.37089, 'Ihi': 0.02995, 'Ilo': 0.02999, 'LH': 0.61779, 'IIok': True, 'IIcp': 0.0974, 'eta': 0.0097, 'F1': -0.001, 'F2': 0.30776, 'om': (1.983674288471147, 1.983674288471149), 'ok0': True, 'okI': True, 'okII': False}
62 {'hardy': 0.5747, 'x0': -0.21973, 'Khi': 31.05322, 'Klo': 30.87081, 'Ihi': 0.02943, 'Ilo': 0.02946, 'LH': 0.61776, 'IIok': True, 'IIcp': 0.09584, 'eta': 0.00957, 'F1': -0.00101, 'F2': 0.30773, 'om': (1.9839365231682697, 1.9839365231682713), 'ok0': True, 'okI': True, 'okII': False}
63 {'hardy': 0.57447, 'x0': -0.21973, 'Khi': 31.55325, 'Klo': 31.37074, 'Ihi': 0.02892, 'Ilo': 0.02895, 'LH': 0.61774, 'IIok': True, 'IIcp': 0.09434, 'eta': 0.00945, 'F1': -0.00102, 'F2': 0.30769, 'om': (1.9841904670525863, 1.9841904670525883), 'ok0': True, 'okI': True, 'okII': False}
64 {'hardy': 0.57426, 'x0': -0.21973, 'Khi': 32.05328, 'Klo': 31.87066, 'Ihi': 0.02843, 'Ilo': -inf, 'LH': 0.61771, 'IIok': True, 'IIcp': 0.09287, 'eta': 0.00932, 'F1': -0.00102, 'F2': 0.30766, 'om': (1.9844365071710843, 1.9844365071710857), 'ok0': True, 'okI': False, 'okII': False}
False 34.2 s
Mon Dec 28 07:10:29 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:11:06

````
command:
cd /WORK; cat > work/patch4.py <<'E'
s=open('out/verify.py').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a); s=s.replace(a,b)
rep('''    HL = np.full((m, n), -INF)''','''    # mean value of f on a cell: trapezoid rule, error <= s^2/12 sup|f''|, |f''| <= 3 d/2 (proof.md, Lemma 9)
    wp = [Fun(d, I(GRID)).wm1 for d in ds]
    pL = D2[:, None] * (oL[:, None] - 1.0 - np.array([x.hi for x in wp])); pU = D2[:, None] * (oU[:, None] - 1.0 - np.array([x.lo for x in wp]))
    tr = (dz * dz)[None, :] * D2[:, None] / 4.0 + 1e-14 * D2[:, None]
    bL = np.maximum((pL[:, :-1] + pL[:, 1:]) / 2 - tr, fL); bU = np.minimum((pU[:, :-1] + pU[:, 1:]) / 2 + tr, fU); osc = (fU - fL) / 4 * (1 + 1e-14)
    HL = np.full((m, n), -INF)''')
rep('hl = sm(hl, eL, eU) + sm(a0, mL, mU); hu = bg(hu, eL, eU) + bg(a1, mL, mU)','cv = osc[:, i] * s * RR; hl = sm(hl, eL, eU) + sm(b0, mL, mU) - cv; hu = bg(hu, eL, eU) + bg(b1, mL, mU) + cv',2)
rep('a0, a1 = fL[:, i], fU[:, i]\n','a0, a1 = fL[:, i], fU[:, i]; b0, b1 = bL[:, i], bU[:, i]\n')
rep('a0, a1 = -fU[:, i], -fL[:, i]\n','a0, a1 = -fU[:, i], -fL[:, i]; b0, b1 = -bU[:, i], -bL[:, i]\n')
i=s.index('cv = osc'); s=s[:i]+s[i:].replace('RR','(1.001 - eL)',1); i=s.rindex('cv = osc'); s=s[:i]+s[i:].replace('RR','(eU - 0.999)',1)
rep('FS = [0.5, 0.2, 0.05, 0.02, 0.01, 0.005, 0.002, 0.0007]','FS = [0.5, 0.2, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001, 0.0005, 0.00025]')
rep('for fJ in (0.001, 0.005, 0.03, 0.2)','for fJ in (0.0003, 0.001, 0.005, 0.03, 0.2)')
open('out/verify.py','w').write(s)
E
python3 -I work/patch4.py; P=/TOOLS/python3; (cd out; time $P -I verify.py > ../work/v2.log 2>&1; grep -E "^(5|6|10|20|40|61|62|63|64|Fal|Tru|Trac|Ass)" ../work/v2.log | cut -c1-330) & 
for a in "1.5 3.5 .16 .7" "1.2 3.2 .16 .7" "1.5 3.5 .3 .7"; do echo "== $a"; $P work/unif.py $a 2>&1 | tail -8 | sed -n '1p;8p'; done; wait; date -u
````

### TOOL RESULT  2026-12-28T07:11:56

````
== 1.5 3.5 .16 .7
0 lo P 1.988@0.17 lH 0.08 cx 0.051@3.48 lin -0.0217@0.00 | hi P 1.988@0.17 lH 0.08 cx 0.051@3.48 lin -0.0217@0.00 | II c0 0.495 eta 0.6182@1.28 g/z 0.5036 s0 0.1122
7 lo P 1.968@0.27 lH 0.08037 cx 0.103@3.48 lin -0.0282@0.00 | hi P 1.968@0.27 lH 0.08351 cx 0.120@3.48 lin -0.0282@0.00 | II c0 0.502 eta 0.6106@1.27 g/z 0.5106 s0 0.1123
== 1.2 3.2 .16 .7
0 lo P 1.988@0.17 lH 0.08 cx 0.241@3.17 lin -0.0217@0.00 | hi P 1.988@0.17 lH 0.08 cx 0.240@3.17 lin -0.0217@0.00 | II c0 0.495 eta 0.6182@1.28 g/z 0.5036 s0 0.1122
7 lo P 1.968@0.27 lH 0.08037 cx 0.277@3.17 lin -0.0282@0.00 | hi P 1.968@0.27 lH 0.08351 cx 0.289@3.17 lin -0.0282@0.00 | II c0 0.502 eta 0.6106@1.27 g/z 0.5106 s0 0.1123
== 1.5 3.5 .3 .7
0 lo P -9.000@3.12 lH 0.15 cx -0.131@3.48 lin -0.0365@3.11 | hi P -9.000@3.12 lH 0.15 cx -0.131@3.48 lin -0.0368@3.11 | II c0 0.495 eta 0.6182@1.28 g/z 0.5036 s0 0.1122
7 lo P -9.000@3.23 lH 0.1499 cx -0.068@3.48 lin -0.6376@3.22 | hi P -9.000@3.28 lH 0.153 cx -0.050@3.48 lin -1.2068@3.27 | II c0 0.502 eta 0.6106@1.27 g/z 0.5106 s0 0.1123

real	0m49.283s
user	0m48.298s
sys	0m0.964s
5 {'hardy': 0.73117, 'x0': -0.22204, 'Khi': 2.5337, 'Klo': 2.42192, 'Ihi': 0.22503, 'Ilo': 0.23456, 'LH': 0.63086, 'IIok': True, 'IIcp': -2.08485, 'eta': 0.07287, 'F1': 0.02717, 'F2': 0.31513, 'om': (1.8108295747344527, 1.8108295747344545), 'ok0': True, 'okI': True, 'okII': False}
6 {'hardy': 0.70308, 'x0': -0.22132, 'Khi': 3.03727, 'Klo': 2.91292, 'Ihi': 0.21661, 'Ilo': 0.2229, 'LH': 0.62917, 'IIok': True, 'IIcp': -0.90076, 'eta': 0.06499, 'F1': 0.01891, 'F2': 0.31568, 'om': (1.8407769454627692, 1.8407769454627698), 'ok0': True, 'okI': True, 'okII': False}
40 {'hardy': 0.58242, 'x0': -0.21975, 'Khi': 20.05228, 'Klo': 19.87337, 'Ihi': 0.04682, 'Ilo': 0.04692, 'LH': 0.61862, 'IIok': True, 'IIcp': 0.14772, 'eta': 0.01388, 'F1': -0.00066, 'F2': 0.30881, 'om': (1.9751581708814068, 1.9751581708814083), 'ok0': True, 'okI': True, 'okII': False}
50 {'hardy': 0.57807, 'x0': -0.21974, 'Khi': 25.05281, 'Klo': 24.87193, 'Ihi': 0.03713, 'Ilo': 0.03719, 'LH': 0.61814, 'IIok': True, 'IIcp': 0.11856, 'eta': 0.01147, 'F1': -0.00087, 'F2': 0.30821, 'om': (1.9801009869323558, 1.9801009869323574), 'ok0': True, 'okI': True, 'okII': False}
51 {'hardy': 0.57773, 'x0': -0.21974, 'Khi': 25.55285, 'Klo': 25.37182, 'Ihi': 0.03636, 'Ilo': 0.03642, 'LH': 0.6181, 'IIok': True, 'IIcp': 0.11627, 'eta': 0.01128, 'F1': -0.00088, 'F2': 0.30817, 'om': (1.980489204000859, 1.980489204000861), 'ok0': True, 'okI': True, 'okII': False}
52 {'hardy': 0.5774, 'x0': -0.21973, 'Khi': 26.05289, 'Klo': 25.87171, 'Ihi': 0.03562, 'Ilo': 0.03567, 'LH': 0.61807, 'IIok': True, 'IIcp': 0.11406, 'eta': 0.01109, 'F1': -0.00089, 'F2': 0.30812, 'om': (1.9808625642350224, 1.9808625642350237), 'ok0': True, 'okI': True, 'okII': False}
53 {'hardy': 0.57708, 'x0': -0.21973, 'Khi': 26.55293, 'Klo': 26.3716, 'Ihi': 0.03491, 'Ilo': 0.03496, 'LH': 0.61803, 'IIok': True, 'IIcp': 0.11193, 'eta': 0.01091, 'F1': -0.00091, 'F2': 0.30808, 'om': (1.9812219044092945, 1.9812219044092965), 'ok0': True, 'okI': True, 'okII': False}
54 {'hardy': 0.57678, 'x0': -0.21973, 'Khi': 27.05297, 'Klo': 26.8715, 'Ihi': 0.03422, 'Ilo': 0.03427, 'LH': 0.618, 'IIok': True, 'IIcp': 0.10989, 'eta': 0.01074, 'F1': -0.00092, 'F2': 0.30803, 'om': (1.9815679996211457, 1.9815679996211473), 'ok0': True, 'okI': True, 'okII': False}
55 {'hardy': 0.57649, 'x0': -0.21973, 'Khi': 27.553, 'Klo': 27.3714, 'Ihi': 0.03356, 'Ilo': 0.03361, 'LH': 0.61796, 'IIok': True, 'IIcp': 0.10791, 'eta': 0.01058, 'F1': -0.00093, 'F2': 0.30799, 'om': (1.9819015688704986, 1.9819015688705006), 'ok0': True, 'okI': True, 'okII': False}
56 {'hardy': 0.5762, 'x0': -0.21973, 'Khi': 28.05304, 'Klo': 27.87131, 'Ihi': 0.03292, 'Ilo': 0.03296, 'LH': 0.61793, 'IIok': True, 'IIcp': 0.10601, 'eta': 0.01042, 'F1': -0.00094, 'F2': 0.30795, 'om': (1.982223280044301, 1.9822232800443025), 'ok0': True, 'okI': True, 'okII': False}
57 {'hardy': 0.57593, 'x0': -0.21973, 'Khi': 28.553
[... 2428 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:12:06

````
command:
cd /WORK; cat > work/cmp2.py <<'E'
import sys; sys.path.insert(0,'work'); sys.path.insert(0,'out')
import numpy as np
from one import data
import verify as V
d=64; D=data(d); K2=d/2; f=.003
a,c,g,G=[D[k] for k in 'acgG']
kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
c0=(1-f)*K2*(kH2+kJ2)-K2*d*(d-1)*g*g; et=G*G*a*c/(4*.995*c0); z=np.log(c/a)
i=et.argmax(); print('float eta*d %.5f at z=%.4f G=%.5f c0=%.5f'%(et[i]*d,z[i],G[i],c0[i]))
F=lambda x,e: D['om']*(1-np.exp(-x/d))-e-K2*(d-1)/d*(1-np.exp(-2*x/d/d))
for x in (.5305,.5355,.56,.6): print(x,F(x,et[i])*d)
L,U,CL,CU,FF=V.recursions([d]); Q=V.dataset(d,0,CL,CU,FF[0]); ok,cp,eta=V.cert_II(Q,V.iv(K2)); k=int(eta.argmax())
print('int eta*d %.5f z=%.4f'%(eta[k]*d,V.GRID[k]),Q['G'].lo[k],Q['G'].hi[k],Q['h'].lo[k],Q['h'].hi[k])
for zz in (.2,.5,.8,1.,1.2,1.5,2):
    k=int(np.searchsorted(V.GRID,zz)); i=int(abs(z-zz).argmin()); print(zz,'G int [%.4f,%.4f] float %.4f  h [%.5f,%.5f] %.5f eta %.4f %.4f'%(Q['G'].lo[k],Q['G'].hi[k],G[i],Q['h'].lo[k],Q['h'].hi[k],D['h'][i],eta[k]*d,et[i]*d))
E
/TOOLS/python3 work/cmp2.py .
````

### TOOL RESULT  2026-12-28T07:12:08

````
float eta*d 0.52583 at z=1.0727 G=2.39777 c0=33.39181
0.5305 0.0004237725810926074
0.5355 0.005343070850086895
0.56 0.029436695420169134
0.6 0.06873419806446679
int eta*d 0.59669 z=0.8232 2.0782115404441037 2.393366557134149 0.3809602845138846 0.38561632268961615
0.2 G int [1.9991,2.0148] float 2.0069  h [0.09920,0.09960] 0.09925 eta 0.4987 0.4946
0.5 G int [2.0403,2.1271] float 2.0823  h [0.24183,0.24369] 0.24096 eta 0.5271 0.5054
0.8 G int [2.0768,2.3688] float 2.2227  h [0.37170,0.37613] 0.37392 eta 0.5903 0.5195
1.0 G int [2.2181,2.4758] float 2.3472  h [0.45036,0.45371] 0.45219 eta 0.5849 0.5253
1.2 G int [2.3942,2.5952] float 2.4949  h [0.52114,0.52354] 0.52246 eta 0.5674 0.5239
1.5 G int [2.6839,2.8269] float 2.7523  h [0.61193,0.61349] 0.61182 eta 0.5279 0.5016
2 G int [3.2378,3.3237] float 3.2820  h [0.72727,0.72811] 0.72790 eta 0.4105 0.3994
````

### TOOL CALL Bash  2026-12-28T07:12:24

````
command:
cd /WORK; cat > work/patch5.py <<'E'
s=open('out/verify.py').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a); s=s.replace(a,b)
rep('''    r0, r1 = 1 - 3e-15, 1 + 3e-15
''','''    r0, r1 = 1 - 3e-15, 1 + 3e-15
    # exact ratio W(z_{i+1})/W(z_i) = exp(-(d/2) rho_i), rho_i = dz_i + 2 log1p(e^{-z_{i+1}}) - 2 log1p(e^{-z_i})
    lq = ilog1p(iexp(-I(GRID))); rho = I(dz) + 2.0 * (I(lq.lo[1:], lq.hi[1:]) - I(lq.lo[:-1], lq.hi[:-1]))
''')
rep('eL = np.exp(-k1 * s) * r0; eU = np.exp(-k0 * s) * r1\n','eL = np.exp(-D2 * rho.hi[i] * r1) * r0; eU = np.exp(-D2 * max(rho.lo[i], 0.0) * r0) * r1\n')
rep('eL = np.exp(-k1 * s) * r0; eU = np.exp(-k0 * s) * r1; a0','eL = np.exp(-D2 * rho.hi[i] * r1) * r0; eU = np.exp(-D2 * max(rho.lo[i], 0.0) * r0) * r1; a0')
rep('eL = np.exp(k0 * s) * r0; eU = np.exp(k1 * s) * r1; mU = s * eU * r1','eL = np.exp(D2 * rho.lo[i] * r0) * r0; eU = np.exp(D2 * rho.hi[i] * r1) * r1; mU = s * eU * r1')
rep('X1 = Fraction(5355, 10000)','''def parameters(d):
    """x1 and the splitting parameter of condition (II)"""
    return Fraction(56, 100), (0.02 if d < 20 else 0.003)''')
s=s.replace('frac(X1)','frac(X1)')
rep('def cert_II(Q, K2):','def cert_II(Q, K2, f):'); rep('j, acD = P_terms(Q, K2); f = 0.003','j, acD = P_terms(Q, K2)')
rep('ok, cp, eta = cert_II(Q, K2)','ok, cp, eta = cert_II(Q, K2, ff)')
rep('    Q = dataset(d, idx, CL, CU, Fc); D = float(d); out = {}\n','    Q = dataset(d, idx, CL, CU, Fc); D = float(d); out = {}; X1, ff = parameters(d)\n')
rep('    t0 = time.time(); ds = list(range(DMIN, DMAX + 1)); res = {}','    t0 = time.time(); ds = [int(x) for x in sys.argv[1:]] or list(range(DMIN, DMAX + 1)); res = {}')
open('out/verify.py','w').write(s)
E
python3 -I work/patch5.py; sed -i 's/V.iv(K2))/V.iv(K2),f)/' work/cmp2.py; P=/TOOLS/python3; $P work/cmp2.py . | tail -8 & (cd out; time $P -I verify.py 5 6 7 8 10 16 19 20 24 32 48 60 62 64 65 > ../work/v2.log 2>&1); wait; grep -vE "^(rec)" work/v2.log | cut -c1-330; date -u
````

### TOOL RESULT  2026-12-28T07:12:39

````
int eta*d 0.57789 z=1.0044 2.235969929529878 2.4638835607624054 0.4524635948017816 0.45486580955231753
0.2 G int [2.0002,2.0138] float 2.0069  h [0.09928,0.09952] 0.09925 eta 0.4982 0.4946
0.5 G int [2.0440,2.1234] float 2.0823  h [0.24194,0.24358] 0.24096 eta 0.5253 0.5054
0.8 G int [2.1085,2.3370] float 2.2227  h [0.37225,0.37558] 0.37392 eta 0.5746 0.5195
1.0 G int [2.2330,2.4609] float 2.3472  h [0.45083,0.45324] 0.45219 eta 0.5779 0.5253
1.2 G int [2.3974,2.5920] float 2.4949  h [0.52143,0.52326] 0.52246 eta 0.5660 0.5239
1.5 G int [2.6856,2.8252] float 2.7523  h [0.61207,0.61334] 0.61182 eta 0.5273 0.5016
2 G int [3.2386,3.3230] float 3.2820  h [0.72732,0.72806] 0.72790 eta 0.4104 0.3994

real	0m14.295s
user	0m14.032s
sys	0m0.256s
[1]+  Done                    $P work/cmp2.py . | tail -8
5 {'hardy': 0.73117, 'x0': -0.22204, 'Khi': 2.5337, 'Klo': 2.41846, 'Ihi': 0.2251, 'Ilo': 0.23491, 'LH': 0.62739, 'IIok': True, 'IIcp': 0.41576, 'eta': 0.07421, 'F1': 0.03003, 'F2': 0.31379, 'om': (1.8108295747344527, 1.8108295747344545), 'ok0': True, 'okI': True, 'okII': True}
6 {'hardy': 0.70308, 'x0': -0.22132, 'Khi': 3.03727, 'Klo': 2.90904, 'Ihi': 0.21669, 'Ilo': 0.22318, 'LH': 0.62529, 'IIok': True, 'IIcp': 0.6127, 'eta': 0.06621, 'F1': 0.02125, 'F2': 0.31446, 'om': (1.8407769454627692, 1.8407769454627698), 'ok0': True, 'okI': True, 'okII': True}
7 {'hardy': 0.68301, 'x0': -0.22089, 'Khi': 3.5398, 'Klo': 3.40225, 'Ihi': 0.20331, 'Ilo': 0.20782, 'LH': 0.62361, 'IIok': True, 'IIcp': 0.67702, 'eta': 0.05958, 'F1': 0.01583, 'F2': 0.31457, 'om': (1.8625675625840084, 1.8625675625840103), 'ok0': True, 'okI': True, 'okII': True}
8 {'hardy': 0.66793, 'x0': -0.22061, 'Khi': 4.0417, 'Klo': 3.89711, 'Ihi': 0.18909, 'Ilo': 0.1923, 'LH': 0.62225, 'IIok': True, 'IIcp': 0.67097, 'eta': 0.05409, 'F1': 0.01223, 'F2': 0.3144, 'om': (1.8791264651599102, 1.8791264651599109), 'ok0': True, 'okI': True, 'okII': True}
16 {'hardy': 0.61478, 'x0': -0.21994, 'Khi': 8.04832, 'Klo': 7.87883, 'Ihi': 0.11163, 'Ilo': 0.11214, 'LH': 0.61675, 'IIok': True, 'IIcp': 0.36156, 'eta': 0.03111, 'F1': 0.00282, 'F2': 0.31183, 'om': (1.9385057248301325, 1.9385057248301332), 'ok0': True, 'okI': True, 'okII': True}
32 {'hardy': 0.58784, 'x0': -0.21977, 'Khi': 16.05162, 'Klo': 15.86949, 'Ihi': 0.0587, 'Ilo': 0.05884, 'LH': 0.61354, 'IIok': True, 'IIcp': 0.18386, 'eta': 0.01667, 'F1': 0.00055, 'F2': 0.30968, 'om': (1.968997875574235, 1.9689978755742366), 'ok0': True, 'okI': True, 'okII': True}
48 {'hardy': 0.5788, 'x0': -0.21974, 'Khi': 24.05272, 'Klo': 23.86634, 'Ihi': 0.03908, 'Ilo': 0.03913, 'LH': 0.6124, 'IIok': True, 'IIcp': 0.12344, 'eta': 0.01163, 'F1': -9e-05, 'F2': 0.30856, 'om': (1.9792762884788229, 1.9792762884788242), 'ok0': True, 'okI': True, 'okII': False}
60 {'hardy': 0.57516, 'x0': -0.21973, 'Khi': 30.05316, 'Klo': 29.86508, 'Ihi': 0.03102, 'Ilo': 0.03105, 'LH': 0.61193, 'IIok': True, 'IIcp': 0.09901, 'eta': 0.00955, 'F1': -0.0003, 'F2': 0.30808, 'om': (1.983403350224661, 1.9834033502246624), 'ok0': True, 'okI': True, 'okII': False}
62 {'hardy': 0.5747, 'x0': -0.21973, 'Khi': 31.05322, 'Klo': 30.86492, 'Ihi': 0.02997, 'Ilo': 0.03, 'LH': 0.61187, 'IIok': True, 'IIcp': 0.09585, 'eta': 0.00928, 'F1': -0.00033, 'F2': 0.30801, 'om': (1.9839365231682697, 1.9839365231682713), 'ok0': True, 'okI': True, 'okII': False}
64 {'hardy': 0.57426, 'x0': -0.21973, 'Khi': 32.05328, 'Klo': 31.86476, 'Ihi': 0.02899, 'Ilo': -inf, 'LH': 0.61181, 'IIok': True, 'IIcp': 0.09288, 'eta': 0.00903, 'F1': -0.00035, 'F2': 0.30795, 'om': (1.9844365071710843, 1.9844365071710857), 'ok0': True, 'okI': False, 'okII': False}
65 {'hardy': 0.57405, 'x0': -0.21973, 'Khi': 32.5533, 'Klo': 32.36469, 'Ihi': 0.02852, 'Ilo': -inf, 'LH': 0.61178, 'IIok': True, 'IIcp': 0.09147, 'eta': 0.00891, 'F1': -0.00036, 'F2': 0.30792, 'om': (1.9846750068491803, 1.9846750068491823), 'ok0': True, 'okI': False, 'okII': False}
False 14.2 s
Mon Dec 28 07:12:39 UTC 2026
````

## ASSISTANT  2026-12-28T07:12:47

The interval G is still about ±0.1 wide near z=1 because I evaluate it over whole cells. A mean-value form, using the differentiated ODE for h, should bring that down to about 0.002.

### TOOL CALL Bash  2026-12-28T07:12:55

````
command:
cd /WORK; cat > work/patch6.py <<'E'
s=open('out/verify.py').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a); s=s.replace(a,b)
# store point values
rep("    D = 2 * D2; hl = (oL - 1)","    PL = np.zeros((m, n + 1)); PU = np.zeros((m, n + 1))\n    D = 2 * D2; hl = (oL - 1)")
rep("    def sm(x, p, q)","    PL[:, n], PU[:, n] = hl, hu\n    def sm(x, p, q)")
rep("        HL[:, i] -= 1e-15","        PL[:, i], PU[:, i] = hl, hu\n        HL[:, i] -= 1e-15")
j=s.index("    assert np.all(HL <= HU)")
s=s[:j]+"        PL[:, i + 1] = np.maximum(PL[:, i + 1], hl); PU[:, i + 1] = np.minimum(PU[:, i + 1], hu)\n    PL[:, 0] = PU[:, 0] = 0.0\n    assert np.all(PL <= PU)\n"+s[j:]
rep('    CL["h"] = HL; CU["h"] = HU\n','    CL["h"] = HL; CU["h"] = HU; CL["hp"] = PL; CU["hp"] = PU\n')
rep('''    al = (D - 1.0) / om\n''','''    # third enclosure: mean value form G(z) in G(z_i) + [0, s] G_z(cell), with h'' from the differentiated equation
    Fp = Fun(d, I(GRID[:-1])); hp = I(CL["hp"][idx][:-1], CU["hp"][idx][:-1])
    dh = lambda t_, h_, wm_, ac_: (D / 2) * (om - 1.0 - wm_ - t_ * h_) / ac_  # h'(a)
    Gp = 2.0 * D * Fp.gam * hp - dh(1.0 - 2.0 * Fp.a, hp, Fp.wm1, Fp.ac)
    tc = 1.0 - 2.0 * Fc.a; hc = I(h.lo[:-1], h.hi[:-1]); Gc = I(G.lo[:-1], G.hi[:-1]); h1c = 2.0 * D * Fc.gam * hc - Gc
    Gz = (D / 2) * (2.0 * hc - (1.0 + frac(Fraction(2, d))) * tc * h1c - 2.0 * D * Fc.gam * Fc.w) - 2.0 * D * Fc.acgp * hc - 2.0 * D * Fc.gam * Fc.ac * h1c
    Gm = Gp + I(0.0, np.diff(GRID)) * Gz
    G = meet(G, ap(Gm.lo, Gm.hi, -INF, INF))
    al = (D - 1.0) / om\n''')
open('out/verify.py','w').write(s)
E
python3 -I work/patch6.py; P=/TOOLS/python3; $P work/cmp2.py . | tail -8 & (cd out;  $P -I verify.py 5 6  10 19 20  32 48 60 62 64 65 > ../work/v2.log 2>&1); wait; grep -vE "^(rec)" work/v2.log | cut -c1-330; date -u
````

### TOOL RESULT  2026-12-28T07:13:07

````
int eta*d 0.52668 z=1.0723 2.396743046464459 2.398873006403832 0.47725911523192605 0.4794368938233056
0.2 G int [2.0069,2.0070] float 2.0069  h [0.09928,0.09952] 0.09925 eta 0.4949 0.4946
0.5 G int [2.0835,2.0840] float 2.0823  h [0.24194,0.24358] 0.24096 eta 0.5059 0.5054
0.8 G int [2.2220,2.2237] float 2.2227  h [0.37225,0.37558] 0.37392 eta 0.5202 0.5195
1.0 G int [2.3460,2.3481] float 2.3472  h [0.45083,0.45324] 0.45219 eta 0.5261 0.5253
1.2 G int [2.4938,2.4959] float 2.4949  h [0.52143,0.52326] 0.52246 eta 0.5248 0.5239
1.5 G int [2.7546,2.7565] float 2.7523  h [0.61207,0.61334] 0.61182 eta 0.5020 0.5016
2 G int [3.2802,3.2818] float 3.2820  h [0.72732,0.72806] 0.72790 eta 0.4003 0.3994
[1]+  Done                    $P work/cmp2.py . | tail -8
5 {'hardy': 0.73117, 'x0': -0.22204, 'Khi': 2.5337, 'Klo': 2.41846, 'Ihi': 0.22614, 'Ilo': 0.236, 'LH': 0.62739, 'IIok': True, 'IIcp': 0.41947, 'eta': 0.07407, 'F1': 0.03017, 'F2': 0.31393, 'om': (1.8108295747344527, 1.8108295747344545), 'ok0': True, 'okI': True, 'okII': True}
6 {'hardy': 0.70308, 'x0': -0.22132, 'Khi': 3.03727, 'Klo': 2.90904, 'Ihi': 0.21777, 'Ilo': 0.22429, 'LH': 0.62529, 'IIok': True, 'IIcp': 0.61635, 'eta': 0.06605, 'F1': 0.0214, 'F2': 0.31462, 'om': (1.8407769454627692, 1.8407769454627698), 'ok0': True, 'okI': True, 'okII': True}
32 {'hardy': 0.58784, 'x0': -0.21977, 'Khi': 16.05162, 'Klo': 15.86949, 'Ihi': 0.05964, 'Ilo': 0.05971, 'LH': 0.61354, 'IIok': True, 'IIcp': 0.18403, 'eta': 0.01594, 'F1': 0.00127, 'F2': 0.31041, 'om': (1.968997875574235, 1.9689978755742366), 'ok0': True, 'okI': True, 'okII': True}
48 {'hardy': 0.5788, 'x0': -0.21974, 'Khi': 24.05272, 'Klo': 23.86634, 'Ihi': 0.04042, 'Ilo': 0.04044, 'LH': 0.6124, 'IIok': True, 'IIcp': 0.12357, 'eta': 0.01085, 'F1': 0.00068, 'F2': 0.30933, 'om': (1.9792762884788229, 1.9792762884788242), 'ok0': True, 'okI': True, 'okII': True}
60 {'hardy': 0.57516, 'x0': -0.21973, 'Khi': 30.05316, 'Klo': 29.86508, 'Ihi': 0.03253, 'Ilo': 0.03255, 'LH': 0.61193, 'IIok': True, 'IIcp': 0.09914, 'eta': 0.00876, 'F1': 0.00049, 'F2': 0.30887, 'om': (1.983403350224661, 1.9834033502246624), 'ok0': True, 'okI': True, 'okII': True}
62 {'hardy': 0.5747, 'x0': -0.21973, 'Khi': 31.05322, 'Klo': 30.86492, 'Ihi': 0.03151, 'Ilo': 0.03152, 'LH': 0.61187, 'IIok': True, 'IIcp': 0.09598, 'eta': 0.00849, 'F1': 0.00047, 'F2': 0.30881, 'om': (1.9839365231682697, 1.9839365231682713), 'ok0': True, 'okI': True, 'okII': True}
64 {'hardy': 0.57426, 'x0': -0.21973, 'Khi': 32.05328, 'Klo': 31.86476, 'Ihi': 0.03054, 'Ilo': -inf, 'LH': 0.61181, 'IIok': True, 'IIcp': 0.09301, 'eta': 0.00823, 'F1': 0.00045, 'F2': 0.30875, 'om': (1.9844365071710843, 1.9844365071710857), 'ok0': True, 'okI': False, 'okII': True}
65 {'hardy': 0.57405, 'x0': -0.21973, 'Khi': 32.5533, 'Klo': 32.36469, 'Ihi': 0.03008, 'Ilo': -inf, 'LH': 0.61178, 'IIok': True, 'IIcp': 0.09159, 'eta': 0.00811, 'F1': 0.00044, 'F2': 0.30873, 'om': (1.9846750068491803, 1.9846750068491823), 'ok0': True, 'okI': False, 'okII': True}
False 11.6 s
Mon Dec 28 07:13:07 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:13:47

````
command:
cd /WORK; sed -i 's/return Fraction(56, 100), (0.02 if d < 20 else 0.003)/return (Fraction(56, 100) if d < 60 else Fraction(54, 100)), (0.02 if d < 20 else 0.003)/' out/verify.py
P=/TOOLS/python3; (cd out; $P -I verify.py $(seq 5 24) > ../work/v3a.log 2>&1 & $P -I verify.py $(seq 25 44) > ../work/v3b.log 2>&1 & $P -I verify.py $(seq 45 65) > ../work/v3c.log 2>&1 & wait); tail -qn 1 work/v3?.log; grep -E "^(59|60|63|64|65)" work/v3c.log | cut -c1-300
python3 - <<'E'
import re
s=open('work/unif.py').read()
s=s.replace("slack=w-2.0+(1.0+b)*t.sq()","slack=pos(iexpm1(H))+b-4.0*(1.0+b)*ac")
s=s.replace("lin=np.where(lam.hi>0,","lin=np.where(lam.hi>1e-300,").replace(",0.0)\n        r[nm]",",9.0)\n        r[nm]")
open('work/unif.py','w').write(s)
E
for a in "1.2 3.2 .16 .7" "1.3 3.3 .16 .7"; do $P work/unif.py $a 2>&1 | tail -8 | sed -n '1p;4p;8p'; done; date -u; sed -n 500,640p /PAPERS/2611.37607.txt | cut -c1-260
````

### TOOL CALL Bash  2026-12-28T07:13:48

````
command:
cd /WORK; sed -n 641,800p /PAPERS/2611.37607.txt | cut -c1-260
````

### TOOL RESULT  2026-12-28T07:14:07

````
True 18.6 s
True 18.7 s
False 19.6 s
60 {'hardy': 0.57516, 'x0': -0.21973, 'Khi': 30.05316, 'Klo': 29.86988, 'Ihi': 0.03253, 'Ilo': 0.03255, 'LH': 0.61673, 'IIok': True, 'IIcp': 0.09914, 'eta': 0.00876, 'F1': 0.00016, 'F2': 0.30887, 'om': (1.983403350224661, 1.9834033502246624), 'ok0': True, 'okI': True, 'okII': True}
63 {'hardy': 0.57447, 'x0': -0.21973, 'Khi': 31.55325, 'Klo': 31.36965, 'Ihi': 0.03102, 'Ilo': 0.03103, 'LH': 0.61665, 'IIok': True, 'IIcp': 0.09447, 'eta': 0.00836, 'F1': 0.00014, 'F2': 0.30878, 'om': (1.9841904670525863, 1.9841904670525883), 'ok0': True, 'okI': True, 'okII': True}
64 {'hardy': 0.57426, 'x0': -0.21973, 'Khi': 32.05328, 'Klo': 31.86958, 'Ihi': 0.03054, 'Ilo': -inf, 'LH': 0.61663, 'IIok': True, 'IIcp': 0.09301, 'eta': 0.00823, 'F1': 0.00014, 'F2': 0.30875, 'om': (1.9844365071710843, 1.9844365071710857), 'ok0': True, 'okI': False, 'okII': True}
65 {'hardy': 0.57405, 'x0': -0.21973, 'Khi': 32.5533, 'Klo': 32.36951, 'Ihi': 0.03008, 'Ilo': -inf, 'LH': 0.6166, 'IIok': True, 'IIcp': 0.09159, 'eta': 0.00811, 'F1': 0.00013, 'F2': 0.30873, 'om': (1.9846750068491803, 1.9846750068491823), 'ok0': True, 'okI': False, 'okII': True}
0 lo P 1.988@0.17 lH 0.08 cx 0.241@3.17 lin -0.0120@1.19 | hi P 1.988@0.17 lH 0.08 cx 0.240@3.17 lin -0.0120@1.19 | II c0 0.495 eta 0.6182@1.28 g/z 0.5036 s0 0.1122
3 lo P 1.980@0.22 lH 0.08018 cx 0.256@3.17 lin -0.0131@1.19 | hi P 1.980@0.22 lH 0.08152 cx 0.261@3.17 lin -0.0131@1.19 | II c0 0.498 eta 0.6149@1.27 g/z 0.5066 s0 0.1122
7 lo P 1.968@0.27 lH 0.08037 cx 0.277@3.17 lin -0.0145@1.19 | hi P 1.968@0.27 lH 0.08351 cx 0.289@3.17 lin -0.0145@1.19 | II c0 0.502 eta 0.6106@1.27 g/z 0.5106 s0 0.1123
0 lo P 1.988@0.17 lH 0.08 cx 0.178@3.28 lin -0.0090@1.30 | hi P 1.988@0.17 lH 0.08 cx 0.178@3.28 lin -0.0090@1.30 | II c0 0.495 eta 0.6182@1.28 g/z 0.5036 s0 0.1122
3 lo P 1.980@0.22 lH 0.08018 cx 0.196@3.28 lin -0.0098@1.30 | hi P 1.980@0.22 lH 0.08152 cx 0.202@3.28 lin -0.0098@1.30 | II c0 0.498 eta 0.6149@1.27 g/z 0.5066 s0 0.1122
7 lo P 1.968@0.27 lH 0.08037 cx 0.219@3.28 lin -0.0108@1.30 | hi P 1.968@0.27 lH 0.08351 cx 0.233@3.28 lin -0.0108@1.30 | II c0 0.502 eta 0.6106@1.27 g/z 0.5106 s0 0.1123
Mon Dec 28 07:14:07 UTC 2026
## 4. Integral identities

Throughout this section we fix a dimension $d\geq 3$, write $p=p_{d}$, $q=q_{d}$, and $\nu=q_{d}-2=2/(d-1)$, and let $(U,V)\in\mathcal{X}_{d}^{2}$ be a nontrivial solution of ( 1.10 ) on $\mathbb{R}^{d}$. We derive the integral identities ( 4.17 ) and ( 4.25 )

### 4.1. The weighted identity

For any weakly differentiable spinor $\varphi$ on an open subset of $\mathbb{R}^{d}$, the twistor operator is defined by

$\mathcal{T}_{j}\varphi=\partial_{j}\varphi+\frac{1}{d}c_{j}D_{d}\varphi\qquad(j=1,\dots,d).$

From the Clifford relations, $\sum_{j=1}^{d}c_{j}\mathcal{T}_{j}\varphi=0$ and

(4.1)

$|\mathcal{T}\varphi|^{2}=\sum_{j=1}^{d}|\mathcal{T}_{j}\varphi|^{2}=|\nabla\varphi|^{2}-\frac{1}{d}|D_{d}\varphi|^{2}.$

We first prove a weighted Schrödinger–Lichnerowicz identity. We apply it with a regularized weight to control derivatives near the zero set of $(U,V)$, and then with the conformal factor $\lambda$.

###### Lemma 4.1 .

Let $d\geq 3$ and let $O\subset\mathbb{R}^{d}$ be open. Let $\Phi\in C^{2}(O;\mathbb{C}^{N_{d}})$ and let $u\in C^{2}(O)$ be positive. Write $\zeta=u^{(d-2)/2}$ and $\langle c\,W,Z\rangle=(\langle c_{j}W,Z\rangle)_{j=1}^{d}$. Then on $O$,

(4.2)

$\displaystyle u^{d-1}\bigl|\mathcal{T}(u^{-d/2}\Phi)\bigr|^{2}-\frac{d-1}{d}u^{-1}|D_{d}\Phi|^{2}$
$\displaystyle=\frac{d-1}{d-2}\bigl(u^{1-d}|\Phi|^{2}\bigr)\zeta\Delta\zeta$

$\displaystyle+\operatorname{div}\Bigl(u^{-1}\langle c\,D_{d}\Phi,\Phi\rangle+\frac{1}{2}u^{d-2}\nabla\bigl(u^{1-d}|\Phi|^{2}\bigr)\Bigr).$

###### Proof.

With $\varphi=u^{-d/2}\Phi$, we have

$\partial_{j}\varphi=u^{-d/2}\Bigl(\partial_{j}\Phi-\frac{d}{2}u^{-1}(\partial_{j}u)\Phi\Bigr),\qquad D_{d}\varphi=u^{-d/2}\Bigl(D_{d}\Phi-\frac{d}{2}u^{-1}c(\nabla u)\Phi\Bigr).$

Inserting both expression
[... 7012 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:14:08

````
$\displaystyle\rho_{\varepsilon}^{-\nu}|\nabla U|^{2}\leq 2\rho_{\varepsilon}^{2}|\nabla\varphi_{U}|^{2}+\frac{2d^{2}}{(d-1)^{2}}\frac{|U|^{2}}{\rho_{\varepsilon}^{2}}\rho_{\varepsilon}^{-\nu}|\nabla\rho_{\varepsilon}|^{2},$

$\displaystyle\rho_{\varepsilon}^{2}|D_{d}\varphi_{U}|^{2}\leq 2\rho_{\varepsilon}^{-\nu}|D_{d}U|^{2}+\frac{2d^{2}}{(d-1)^{2}}\frac{|U|^{2}}{\rho_{\varepsilon}^{2}}\rho_{\varepsilon}^{-\nu}|\nabla\rho_{\varepsilon}|^{2}.$

We add the analogous bounds for $V$, integrate over $\mathbb{R}^{d}$ using ( 4.8 ), and let $\varepsilon\downarrow 0$ by monotone convergence to obtain ( 4.6 ).

By ( 4.5 ) and ( 4.6 ), $\chi_{\Omega}\nabla\lambda^{(d-2)/2}\in L^{2}(\mathbb{R}^{d})$. For each $\delta>0$, the truncation $(\lambda^{(d-2)/2}-\delta)_{+}$ is Lipschitz and compactly supported in $\Omega$ by ( 4.3 ); letting $\delta\downarrow 0$ shows that $

$\int_{\Omega}\bigl|\nabla\lambda^{(d-2)/2}\bigr|^{2}\,dx\geq\frac{d(d-2)}{4}|\mathbb{S}^{d}|^{2/d}\mu(\Omega)^{(d-2)/d},$

and ( 4.7 ) follows since $|\mathbb{S}^{d}|^{2/d}=(2/d)^{2}V_{0}^{2/d}$.
∎

For the components $Y$ of a $C^{1}$ vector field in the orthonormal frame $(\lambda^{-1}\partial_{j})_{j=1}^{d}$ on $\Omega$, write

$\operatorname{div}_{\mu}Y=\lambda^{-d}\operatorname{div}\bigl(\lambda^{d-1}Y\bigr),\qquad\lVert Y\rVert_{L^{2}(\Omega,d\mu)}^{2}=\int_{\Omega}|Y|^{2}\,d\mu.$

###### Lemma 4.4 .

Let $d\geq 3$. Every vector field $Y\in C^{1}(\Omega;\mathbb{R}^{d})\cap L^{2}(\Omega,d\mu)$ with $\operatorname{div}_{\mu}Y\in L^{1}(\Omega,d\mu)$ satisfies

(4.9)

$\int_{\Omega}\operatorname{div}_{\mu}Y\,d\mu=0.$

###### Proof.

Fix $\chi\in C^{\infty}(\mathbb{R};[0,1])$ equal to $1$ on $(-\infty,1]$ and $0$ on $[2,\infty)$, and put $\theta_{\varepsilon}(x)=1-\chi(\rho(x)/\varepsilon)$ and $\chi_{R}(x)=\chi(|x|/R)$ for $\varepsilon>0$ and $R>1$. Since $\theta_{\varepsilon}\chi_{R}\in 

$\int_{\Omega}\theta_{\varepsilon}\chi_{R}\,\operatorname{div}_{\mu}Y\,d\mu=-\int_{\Omega}\chi_{R}(\lambda^{-1}\nabla\theta_{\varepsilon})\cdot Y\,d\mu-\int_{\Omega}\theta_{\varepsilon}(\lambda^{-1}\nabla\chi_{R})\cdot Y\,d\mu.$

On $\{\varepsilon<\rho<2\varepsilon\}$, we have $|\nabla\theta_{\varepsilon}|\leq C\rho^{-1}|\nabla Z|$ and $\lambda^{d-2}\rho^{-2}\leq\rho^{-\nu}$, so by ( 4.6 ),

$\int_{\Omega}|\lambda^{-1}\nabla\theta_{\varepsilon}|^{2}\,d\mu\leq C\int_{\{\varepsilon<\rho<2\varepsilon\}}\rho^{-\nu}|\nabla Z|^{2}\,dx\longrightarrow 0\qquad\text{as }\varepsilon\downarrow 0.$

On $A_{R}=\{R<|x|<2R\}\cap\Omega$, Lemma 4.2 implies $\lambda\leq\rho^{\nu}\leq CR^{-2}$, and hence

$\int_{A_{R}}|\lambda^{-1}\nabla\chi_{R}|^{2}\,d\mu\leq CR^{-2}\int_{A_{R}}\lambda^{d-2}\,dx\leq CR^{2-d}\longrightarrow 0\qquad\text{as }R\to\infty.$

By Cauchy–Schwarz in $L^{2}(\Omega,d\mu)$, letting $\varepsilon\downarrow 0$ and then $R\to\infty$ proves ( 4.9 ).
∎

### 4.2. Volume and mass identities

On $\Omega$, we introduce the rescaled spinors $(H,J)$ and the auxiliary $C^{2,\alpha}(\Omega)$ spinors $(\Phi_{1},\Phi_{2})$ by

$\begin{gathered}H=\lambda^{-1/2}\frac{U}{\rho},\qquad J=\lambda^{-1/2}\frac{V}{\rho},\\
\Phi_{1}=w(a)^{-1/2}U=\lambda^{d/2}H,\qquad\Phi_{2}=w(a)^{-1/2}V=\lambda^{d/2}J.\end{gathered}$

Define $B,X,T,\Theta$ by

$\begin{gathered}B_{j}=\frac{\langle c_{j}V,U\rangle}{\rho^{2}}=\lambda\langle c_{j}J,H\rangle,\qquad X=\lambda^{-1}\nabla a+\frac{2}{d}B,\\
T=\lambda^{-1}\bigl(|\mathcal{T}H|^{2}+|\mathcal{T}J|^{2}\bigr),\qquad\Theta=|X|^{2}+\frac{4}{d^{2}}\bigl(a(1-a)-|B|^{2}\bigr).\end{gathered}$

Set

(4.10)

$\gamma(a)=\gamma_{d}(a)=\frac{w^{\prime}(a)}{2d\,w(a)}=\frac{(1-a)^{1/(d-1)}-a^{1/(d-1)}}{2\bigl(a^{d/(d-1)}+(1-a)^{d/(d-1)}\bigr)}\qquad(a\in[0,1]).$

Note that $|H|^{2}=a\lambda^{-1}$, $|J|^{2}=(1-a)\lambda^{-1}$, and $2d\gamma(a)\nabla a=w(a)^{-1}\nabla(w(a))\in C^{1,\alpha}(\Omega)$. Wherever $J\neq 0$, the spinors $J,c_{1}J,\dots,c_{d}J$ are pairwise orthogonal of squared norm $(1-a)\lambda^{-1}$, so Bes

(4.11)

$|B|^{2}+\lambda^{2}\langle H,J\rangle^{2}\leq a(1-a)\q
[... 4395 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:14:15

````
command:
cd /WORK; F=/PAPERS/2611.37607.txt; sed -n 800,850p $F | cut -c1-420; echo =====; grep -nE "^#|Theorem|Proposition|Lemma [0-9]" $F | cut -c1-160 | head -70
````

### TOOL RESULT  2026-12-28T07:14:15

````
∎

To relate $\mu(\Omega)$ to $2I=\int_{\Omega}w(a)\,d\mu$, use

$(\lambda^{-1}\nabla a)\cdot\Bigl(B+\frac{d}{2}X\Bigr)=\frac{d}{2}\Theta-\frac{2}{d}a(1-a).$

For any $h\in C^{1}[0,1]$, writing $h(a)(B+\frac{d}{2}X)=(h(a)/w(a))\,w(a)(B+\frac{d}{2}X)$ and using ( 4.14 ), we compute on $\Omega$

(4.19)

$\displaystyle\operatorname{div}_{\mu}\biggl(h(a)\Bigl(B+\frac{d}{2}X\Bigr)\biggr)$
$\displaystyle=\Bigl(-(1-2a)h(a)-\frac{2}{d}a(1-a)h^{\prime}(a)\Bigr)$

$\displaystyle+d\,h(a)\lambda^{-1}\bigl((1-a)|\mathcal{T}H|^{2}-a|\mathcal{T}J|^{2}\bigr)+\frac{d}{2}\bigl(h^{\prime}-2d\gamma h\bigr)(a)\Theta.$

We choose $h$ so that the first line on the right is $w(a)$ minus a constant. The requirement that $h$ be bounded at both endpoints determines the constant.

###### Lemma 4.7 .

For every $d\geq 3$, the ratio $\omega_{d}=2S_{d}^{d}/V_{0}$ satisfies $1<\omega_{d}<2$ and

(4.20)

$\omega_{d}=\frac{\int_{0}^{1}[s(1-s)]^{d/2-1}w(s)\,ds}{\int_{0}^{1}[s(1-s)]^{d/2-1}\,ds},$

with $\omega_{3}=16/(3\pi)$ and $\omega_{4}=9\pi/16$. Consequently, the linear equation

(4.21)

$-(1-2a)h_{d}(a)-\frac{2}{d}a(1-a)h_{d}^{\prime}(a)=w(a)-\omega_{d}$

admits a unique bounded solution $h_{d}$ on $(0,1)$, given by

(4.22)

$h_{d}(a)=\frac{d}{2[a(1-a)]^{d/2}}\int_{0}^{a}[s(1-s)]^{d/2-1}\bigl(\omega_{d}-w(s)\bigr)\,ds,$

which extends to $h_{d}\in C^{1,1/(d-1)}[0,1]$ and satisfies $h_{d}(1-a)=-h_{d}(a)$ and $h_{d}(0)=\omega_{d}-1$. Moreover, if $w$ is concave on $[0,1]$, then $h_{d}^{\prime}<0$ on $(0,1/2]$ and $0<h_{d}<\omega_{d}-1$ on $(0,1/2)$.

###### Proof.

On the pair $(U_{\eta},V_{\eta})$ from Lemma 2.5 , we have $\lambda(x)=d/(1+|x|^{2})$, $a(x)=(1+|x|^{2})^{-1}$, $\mu(\mathbb{R}^{d})=V_{0}$, and $I=S_{d}^{d}$. Passing to polar coordinates and substituting $s=(1+r^{2})^{-1}$ in $\mu(\mathbb{R}^{d})$ and in $2I=\int_{\mathbb{R}^{d}}w(a)\,d\mu$, we obtain ( 4.20 ). Since $1\leq w\leq 2$ and $w$ is nonconstant, $1<\omega_{d}<2$. The values of $\omega_{3}$ and $\omega_{4

Multiplying ( 4.21 ) by $[a(1-a)]^{d/2-1}$ turns the left-hand side into $-\frac{2}{d}\frac{\mathrm{d}}{\mathrm{d}a}\bigl([a(1-a)]^{d/2}h_{d}(a)\bigr)$. By ( 4.20 ), the integral in ( 4.22 ) vanishes at $a=1$, so ( 4.22 ) is the unique solution bounded near $0$ and $1$. Symmetry $w(1-s)=w(s)$ implies $h_{d}(1-a)=-h_{d}(a)$. Substituting $s=a\tau$ in ( 4.22 ) on $(0,1/2]$, we write

$h_{d}(a)=\frac{d}{2(1-a)^{d/2}}\int_{0}^{1}\tau^{d/2-1}(1-a\tau)^{d/2-1}\bigl(\omega_{d}-w(a\tau)\bigr)\,d\tau.$

Since $w\in C^{1,1/(d-1)}[0,1/2]$ with $w(0)=1$, differentiating under the integral sign shows that $h_{d}\in C^{1,1/(d-1)}[0,1]$ and $h_{d}(0)=\omega_{d}-1$.

Finally, since $[a(1-a)]^{d/2}=\frac{d}{2}\int_{0}^{a}[s(1-s)]^{d/2-1}(1-2s)\,ds$, combining ( 4.21 ) and ( 4.22 ) we obtain, for $a\in(0,1)$,

=====
1:# Sharp Dirac--Sobolev inequalities in low dimensions
5:## Abstract
15:# Sharp Dirac–Sobolev inequalities in low dimensions Thanks: This research was supported by Global - Learning & Academic research institution for Master’
24:###### Abstract.
32:###### Key words and phrases:
35:###### 2020 Mathematics Subject Classification
38:## 1. Introduction
40:### 1.1. Problem and main result
72:Dirac–Sobolev estimates in dimension three were studied in [ 2 , 3 ] . Frank and Loss posed the sharp problem in that dimension [ 12 ] . In every dimension
82:###### Theorem 1.1 .
108:### 1.2. Consequences
114:inverts $\bar{\partial}$ on $L^{4/3}(\mathbb{C})$ and maps $L^{4/3}(\mathbb{C})$ boundedly into $L^{4}(\mathbb{C})$ [ 20 , Lemma 3.1(a)] . As a corollary of
116:###### Corollary 1.2 .
134:For a real-valued function $u$ on $\mathbb{R}^{d}$ and a unit spinor $\eta$, the spinor $\psi=c(\nabla u)\eta$ satisfies $|\psi|=|\nabla u|$ and $D_{d}\psi=
136:###### Corollary 1.3 .
152:### 1.3. The coupled Euler–Lagrange system
174:with $I=Q_{d}(U)^{d}=Q_{d}(V)^{d}$ whenever $(U,V)\neq(0,0)$ (Lemma 2.3 ).
182:solves ( 1.10 ) with $I=S_{d}^{d}$ (Lemma 2.5 ). Let $\mathcal{O}_{d}$ denote the orbit of $\{(U_{\eta},
[... 3954 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:14:19

````
command:
cd /WORK; sed -i 's/(Fraction(56, 100) if d < 60 else Fraction(54, 100))/(Fraction(56, 100) if d < 60 else Fraction(535, 1000))/' out/verify.py
sed -i 's/n=2560; zg=np.arange(n+1)\/64.0/zg=np.concatenate([np.arange(1024)\/256.0,4+np.arange(36*64+1)\/64.0])/' work/unif.py
P=/TOOLS/python3
(cd out; $P -I verify.py 60 61 62 63 64 65 66 > ../work/v4.log 2>&1) & for a in "1.2 3.2 .16 .7" "1.4 3.2 .16 .7"; do $P work/unif.py $a 2>&1 | tail -8 | sed -n '1p;4p;8p'; done; wait; grep -E "^6" work/v4.log | cut -c1-280
cat > work/d3.py <<'E'
import sys; sys.path.insert(0,'out')
import numpy as np, verify as V
L,U,CL,CU,F=V.recursions([64]); Q=V.dataset(64,0,CL,CU,F[0])
for x in (.535,.54):
    K=V.I(V.kappa(V.I(V.dn(x),V.up(x)),64).lo); r,_=V.cert_I(Q,K,V.iv(31.)); b=np.where(r<0)[0]; print(x,float(K.lo),len(b),V.GRID[b[[0,-1]]] if len(b) else '')
E
$P work/d3.py
````

### TOOL RESULT  2026-12-28T07:14:31

````
0 lo P 1.990@0.11 lH 0.08 cx 0.250@3.20 lin 0.0000@39.98 | hi P 1.990@0.11 lH 0.08 cx 0.249@3.20 lin 0.0000@39.98 | II c0 0.499 eta 0.6031@1.27 g/z 0.5021 s0 0.1108
3 lo P 1.982@0.17 lH 0.08018 cx 0.265@3.20 lin -0.0011@1.20 | hi P 1.982@0.18 lH 0.08152 cx 0.270@3.20 lin -0.0011@1.20 | II c0 0.502 eta 0.5999@1.27 g/z 0.5051 s0 0.1108
7 lo P 1.971@0.23 lH 0.08037 cx 0.286@3.20 lin -0.0025@1.20 | hi P 1.971@0.23 lH 0.08351 cx 0.299@3.20 lin -0.0025@1.20 | II c0 0.506 eta 0.5958@1.26 g/z 0.5090 s0 0.1108
0 lo P 1.990@0.11 lH 0.08 cx 0.191@3.20 lin 0.0000@39.98 | hi P 1.990@0.11 lH 0.08 cx 0.190@3.20 lin 0.0000@39.98 | II c0 0.499 eta 0.6031@1.27 g/z 0.5021 s0 0.1108
3 lo P 1.982@0.17 lH 0.08018 cx 0.207@3.20 lin 0.0035@1.40 | hi P 1.982@0.18 lH 0.08152 cx 0.212@3.20 lin 0.0035@1.40 | II c0 0.502 eta 0.5999@1.27 g/z 0.5051 s0 0.1108
7 lo P 1.971@0.23 lH 0.08037 cx 0.228@3.20 lin 0.0027@1.40 | hi P 1.971@0.23 lH 0.08351 cx 0.240@3.20 lin 0.0027@1.40 | II c0 0.506 eta 0.5958@1.26 g/z 0.5090 s0 0.1108
[1]+  Done                    ( cd out; $P -I verify.py 60 61 62 63 64 65 66 > ../work/v4.log 2>&1 )
60 {'hardy': 0.57516, 'x0': -0.21973, 'Khi': 30.05316, 'Klo': 29.87109, 'Ihi': 0.03253, 'Ilo': 0.03255, 'LH': 0.61793, 'IIok': True, 'IIcp': 0.09914, 'eta': 0.00876, 'F1': 8e-05, 'F2': 0.30887, 'om': (1.983403350224661, 1.9834033502246624), 'ok0': True, 'okI': True, 'okII': True}
62 {'hardy': 0.5747, 'x0': -0.21973, 'Khi': 31.05322, 'Klo': 30.87093, 'Ihi': 0.03151, 'Ilo': 0.03152, 'LH': 0.61788, 'IIok': True, 'IIcp': 0.09598, 'eta': 0.00849, 'F1': 7e-05, 'F2': 0.30881, 'om': (1.9839365231682697, 1.9839365231682713), 'ok0': True, 'okI': True, 'okII': True}
63 {'hardy': 0.57447, 'x0': -0.21973, 'Khi': 31.55325, 'Klo': 31.37086, 'Ihi': 0.03102, 'Ilo': 0.03103, 'LH': 0.61786, 'IIok': True, 'IIcp': 0.09447, 'eta': 0.00836, 'F1': 7e-05, 'F2': 0.30878, 'om': (1.9841904670525863, 1.9841904670525883), 'ok0': True, 'okI': True, 'okII': True
64 {'hardy': 0.57426, 'x0': -0.21973, 'Khi': 32.05328, 'Klo': 31.87078, 'Ihi': 0.03054, 'Ilo': -inf, 'LH': 0.61783, 'IIok': True, 'IIcp': 0.09301, 'eta': 0.00823, 'F1': 6e-05, 'F2': 0.30875, 'om': (1.9844365071710843, 1.9844365071710857), 'ok0': True, 'okI': False, 'okII': True}
65 {'hardy': 0.57405, 'x0': -0.21973, 'Khi': 32.5533, 'Klo': 32.37071, 'Ihi': 0.03008, 'Ilo': -inf, 'LH': 0.61781, 'IIok': True, 'IIcp': 0.09159, 'eta': 0.00811, 'F1': 6e-05, 'F2': 0.30873, 'om': (1.9846750068491803, 1.9846750068491823), 'ok0': True, 'okI': False, 'okII': True}
66 {'hardy': 0.57384, 'x0': -0.21973, 'Khi': 33.05333, 'Klo': 32.87065, 'Ihi': 0.02964, 'Ilo': -inf, 'LH': 0.61779, 'IIok': True, 'IIcp': 0.09022, 'eta': 0.00799, 'F1': 5e-05, 'F2': 0.3087, 'om': (1.9849063074805473, 1.9849063074805489), 'ok0': True, 'okI': False, 'okII': True}
0.535 31.870784358748896 133 [5.56445312 5.82226562]
0.54 31.86958007465984 150 [5.54882812 5.83984375]
````

## ASSISTANT  2026-12-28T07:14:36

d=64 fails only on z∈[5.56,5.82], where the true margin is small, so I'm refining the grid there. The uniform check for d≥65 now passes with σ ramping on [1.4,3.2].

### TOOL CALL Bash  2026-12-28T07:14:40

````
command:
cd /WORK; cat > work/patch7.py <<'E'
s=open('out/verify.py').read()
a='3 + np.arange(0, 9 * 512) / 512.0,'; assert s.count(a)==1
s=s.replace(a,'3 + np.arange(0, 5 * 512) / 1024.0, 5.5 + np.arange(0, 2048) / 4096.0,\n                       6 + np.arange(0, 6 * 512) / 512.0,')
s=s.replace('0.0005, 0.00025]','0.0005, 0.00025, 0.0001]').replace('for fJ in (0.0003,','for fJ in (0.0001, 0.0005,').replace('0.0005, 0.001, 0.005, 0.03, 0.2)','0.0005, 0.005, 0.03, 0.2)')
open('out/verify.py','w').write(s)
E
python3 -I work/patch7.py; P=/TOOLS/python3
(cd out; for r in "5 14" "15 24" "25 34" "35 44" "45 54" "55 65"; do set -- $r; $P -I verify.py $(seq $1 $2) > ../work/v5_$1.log 2>&1 & done; wait); tail -qn1 work/v5_*.log; grep -E "^6[45]" work/v5_55.log | cut -c1-280; $P work/d3.py
F=/PAPERS/2611.37607.txt; sed -n 82,107p $F | cut -c1-600; sed -n 152,206p $F | cut -c1-700
````

### TOOL CALL Bash  2026-12-28T07:14:42

````
command:
cd /WORK; F=/PAPERS/2611.37607.txt; sed -n 214,222p $F | cut -c1-500; sed -n 237,240p $F| cut -c1-400; sed -n 280,356p $F | cut -c1-700; grep -nE "twistor|affine|\\\\mathcal\{O\}_\{d\}" $F | sed -n 1,40p | cut -c1-260
````

### TOOL RESULT  2026-12-28T07:14:58

````
True 13.0 s
True 13.0 s
True 13.0 s
True 13.1 s
True 12.9 s
False 14.1 s
64 {'hardy': 0.57426, 'x0': -0.21973, 'Khi': 32.05328, 'Klo': 31.87078, 'Ihi': 0.03054, 'Ilo': 0.03056, 'LH': 0.61783, 'IIok': True, 'IIcp': 0.09301, 'eta': 0.00823, 'F1': 6e-05, 'F2': 0.30875, 'om': (1.9844365071710843, 1.9844365071710857), 'ok0': True, 'okI': True, 'okII': True
65 {'hardy': 0.57405, 'x0': -0.21973, 'Khi': 32.5533, 'Klo': 32.37071, 'Ihi': 0.03008, 'Ilo': -inf, 'LH': 0.61781, 'IIok': True, 'IIcp': 0.09159, 'eta': 0.00811, 'F1': 6e-05, 'F2': 0.30873, 'om': (1.9846750068491803, 1.9846750068491823), 'ok0': True, 'okI': False, 'okII': True}
0.535 31.870784358748896 0 
0.54 31.86958007465984 0 
###### Theorem 1.1 .

Let $d\in\{2,3,4\}$. For every $\psi\in\mathcal{X}_{d}$,

(1.2)

$\lVert D_{d}\psi\rVert_{p_{d}}\geq S_{d}\,\lVert\psi\rVert_{q_{d}},$

and the constant $S_{d}$ is sharp, with $S_{2}=\pi$, $S_{3}=(18\pi)^{1/3}$, and $S_{4}=(12\pi^{3})^{1/4}$. Equality holds in ( 1.2 ) for $\psi\neq 0$ if and only if, for some $\eta\in\mathbb{C}^{N_{d}}\setminus\{0\}$,

(1.3)

$\psi(x)=\frac{\eta}{\bigl(\sigma^{q_{d}}+|x-x_{0}|^{q_{d}}\bigr)^{(d-1)/2}}\qquad\text{or}\qquad\psi(x)=\frac{c(x-x_{1})\eta}{\bigl(|x-x_{1}|^{q_{d}}+|\alpha x+\beta|^{q_{d}}\bigr)^{(d-1)/2}},$

where $\sigma>0$ and $x_{0}\in\mathbb{R}^{d}$ in the first family, and $x_{1}\in\mathbb{R}^{d}$, $\alpha\geq 0$, and $\beta\in\mathbb{R}^{d}$ with $\alpha x_{1}+\beta\neq 0$ in the second.

For $d\geq 5$, the sign estimates in this paper do not determine the sharp constant.

The spinorial Kelvin transform [ 6 , Section 4]

(1.4)

$\psi_{\mathcal{K}}(x)=|x|^{-d}c(x)\,\psi\bigl(x/|x|^{2}\bigr),\qquad(\psi_{\mathcal{K}})_{\mathcal{K}}=-\psi,$

preserves $\lVert D_{d}\cdot\rVert_{p_{d}}$ and $\lVert\cdot\rVert_{q_{d}}$ and maps $f_{d}(|x|)\eta$ to $c(x)\eta\,(1+|x|^{q_{d}})^{-(d-1)/2}$. Together with translations and scaling $\psi(x)\mapsto\sigma^{-(d-1)/2}\psi(x/\sigma)$ ($\sigma>0$), the Kelvin transform ( 1.4 ) generates the entire family ( 1.3 ) from $f_{d}(|x|)\eta$.

### 1.3. The coupled Euler–Lagrange system

Any critical point $\psi\in\mathcal{X}_{d}\setminus\{0\}$ of $Q_{d}$ satisfies the Euler–Lagrange equation

(1.9)

$D_{d}\bigl(|D_{d}\psi|^{p_{d}-2}D_{d}\psi\bigr)=\Lambda\,|\psi|^{q_{d}-2}\psi,\qquad\Lambda=\frac{\lVert D_{d}\psi\rVert_{p_{d}}^{p_{d}}}{\lVert\psi\rVert_{q_{d}}^{q_{d}}}>0.$

With the normalization

$U=\Lambda^{(d^{2}-1)/(4d)}\psi,\qquad V=\Lambda^{(d-1)^{2}/(4d)}|D_{d}\psi|^{p_{d}-2}D_{d}\psi,$

equation ( 1.9 ) becomes the first-order system

(1.10)

$D_{d}U=|V|^{q_{d}-2}V,\qquad D_{d}V=|U|^{q_{d}-2}U\qquad(U,V\in\mathcal{X}_{d}).$

Writing $\mathcal{X}_{d}^{2}=\mathcal{X}_{d}\times\mathcal{X}_{d}$, every solution $(U,V)\in\mathcal{X}_{d}^{2}$ of ( 1.10 ) has common $L^{q_{d}}$ mass

$I=\int_{\mathbb{R}^{d}}|U|^{q_{d}}\,dx=\int_{\mathbb{R}^{d}}|V|^{q_{d}}\,dx,$

with $I=Q_{d}(U)^{d}=Q_{d}(V)^{d}$ whenever $(U,V)\neq(0,0)$ (Lemma 2.3 ).

For $d\geq 3$ and each unit spinor $\eta\in\mathbb{C}^{N_{d}}$, the trial spinor $f_{d}(|x|)\eta$ is itself a critical point: since $D_{d}(c(x)\eta)=-d\eta$, the pair

(1.11)

$U_{\eta}(x)=d^{(d-1)/2}f_{d}(|x|)\,\eta,\qquad V_{\eta}(x)=-c(x)\,U_{\eta}(x)$

solves ( 1.10 ) with $I=S_{d}^{d}$ (Lemma 2.5 ). Let $\mathcal{O}_{d}$ denote the orbit of $\{(U_{\eta},V_{\eta}):|\eta|=1\}$ under translations, dilations, and the Kelvin transform $(U,V)\mapsto(U_{\mathcal{K}},-V_{\mathcal{K}})$. In dimensions three and four we bound $I$ from below for every nontrivial solution of the system and classify the solutions attaining the minimum.

###### Theorem 1.4 .

Let $d\in\{3,4\}$. Every nontrivial solution $(U,V)\in\mathcal{X}_{d}^{2}$ of ( 1.10 ) satisfies $I\geq S_{d}^{d}$, with equality if and only if $(U,V)\in\mathcal{O}_{d}$.

In particular, no critical point of $Q_{d}$ has quotient smaller than $S_{d}$ when $d\in\{3,4\}$, and the nontrivial solutions of ( 1.10 ) with minimal $I$ are precisely the elements of $\mathcal{O}_{d}$. Toget
[... 2702 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:14:58

````
###### Lemma 2.1 .

Let $d\geq 2$, and write $(T,\mathcal{X},p,q)=(T_{2},\dot{W}^{1,4/3}(\mathbb{C}),4/3,4)$ for $d=2$ and $(T_{d},\mathcal{X}_{d},p_{d},q_{d})$ for $d\geq 3$. Then $T$ maps $L^{p}$ boundedly onto $\mathcal{X}$ as the two-sided inverse of $2\bar{\partial}$ or $D_{d}$, one has

(2.1)

$\lVert\nabla Tg\rVert_{p}+\lVert\nabla T^{*}g\rVert_{p}\leq C_{d}\lVert g\rVert_{p}\qquad(g\in L^{p}),$

the space $\mathcal{X}_{d}$ coincides with $\dot{W}^{1,p_{d}}(\mathbb{R}^{d};\mathbb{C}^{N_{d}})$ for $d\geq 3$, and a function $u\in L^{4}(\mathbb{C})$ has $\bar{\partial}u\in L^{4/3}(\mathbb{C})$ distributionally if and only if $u\in\dot{W}^{1,4/3}(\mathbb{C})$. Moreover, $C_{c}^{\infty}$ is dense in $\mathcal{X}$ under $\lVert\psi\rVert_{q}+\lVert\nabla\psi\rVert_{p}$.
###### Proposition 2.2 .

The operators $T_{2}\colon L^{4/3}(\mathbb{C})\to L^{4}(\mathbb{C})$ and $T_{d}\colon L^{p_{d}}\to L^{q_{d}}$ for $d\geq 3$ attain their norms. Consequently, $\inf_{0\neq u\in\dot{W}^{1,4/3}(\mathbb{C})}\lVert 2\bar{\partial}u\rVert_{4/3}/\lVert u\rVert_{4}$ is attained, as is $\inf_{\mathcal{X}_{d}\setminus\{0\}}Q_{d}$ for every $d\geq 2$, using Lemma 3.1 for $d=2$.

###### Lemma 2.3 .

Let $d\geq 2$.

(i)

Every critical point $\psi\in\mathcal{X}_{d}\setminus\{0\}$ of $Q_{d}$ solves ( 1.9 ), and the rescaled spinors

(2.3)

$U=\Lambda^{(d^{2}-1)/(4d)}\psi,\qquad V=\Lambda^{(d-1)^{2}/(4d)}|D_{d}\psi|^{p-2}D_{d}\psi$

solve ( 1.10 ) in $\mathcal{X}_{d}^{2}$ with $\lVert U\rVert_{q}^{q}=\lVert V\rVert_{q}^{q}=Q_{d}(\psi)^{d}$ .

(ii)

Conversely, every solution $(U,V)\in\mathcal{X}_{d}^{2}$ of ( 1.10 ) satisfies

(2.4)

$I=\int_{\mathbb{R}^{d}}|U|^{q}\,dx=\int_{\mathbb{R}^{d}}|V|^{q}\,dx,$

with $I=Q_{d}(U)^{d}=Q_{d}(V)^{d}$ whenever $(U,V)\neq(0,0)$ . If one component vanishes identically, so does the other.

###### Proof.

(i) Since $z^{\prime}\mapsto|z^{\prime}|^{p}/p$ belongs to $C^{1}(\mathbb{C}^{N_{d}})$ with differential $\langle|z^{\prime}|^{p-2}z^{\prime},\cdot\rangle$, real variations of $Q_{d}$ at $\psi$ lead to ( 1.9 ) [ 25 , (5.2), (C.1)] , and direct scaling shows that $(U,V)$ in ( 2.3 ) solves ( 1.10 ) with $\lVert U\rVert_{q}^{q}=\lVert V\rVert_{q}^{q}=Q_{d}(\psi)^{d}$.

(ii) Let $(U,V)\in\mathcal{X}_{d}^{2}$ solve ( 1.10 ), and set $j_{k}=\langle c_{k}V,U\rangle\in L^{d/(d-1)}(\mathbb{R}^{d})$. Choose $\chi\in C_{c}^{\infty}(\mathbb{R})$ equal to $1$ on $[-1,1]$ and $0$ outside $(-2,2)$, and put $\chi_{R}(x)=\chi(|x|/R)$. Approximating $U$ and $V$ in $\mathcal{X}_{d}$ by $C_{c}^{\infty}$ spinors (Lemma 2.1 ) and using $c_{k}^{*}=-c_{k}$, we find

$-\int_{\mathbb{R}^{d}}\nabla\chi_{R}\cdot j\,dx=\int_{\mathbb{R}^{d}}\chi_{R}\bigl(\langle D_{d}V,U\rangle-\langle V,D_{d}U\rangle\bigr)\,dx=\int_{\mathbb{R}^{d}}\chi_{R}\bigl(|U|^{q}-|V|^{q}\bigr)\,dx.$

On $A_{R}=\{R<|x|<2R\}$, Hölder’s inequality bounds the left-hand side by $C\lVert j\rVert_{L^{d/(d-1)}(A_{R})}$, which tends to $0$ as $R\to\infty$. This proves ( 2.4 ), and the remaining assertions follow from $|D_{d}U|^{p}=|V|^{q}$ and $|D_{d}V|^{p}=|U|^{q}$.
∎

###### Lemma 2.4 .

Let $d\geq 2$, $x_{0}\in\mathbb{R}^{d}$, and $L=2\bar{\partial}$ for $d=2$ or $L=D_{d}$ for $d\geq 3$. If $W\in L^{q_{d}}_{\mathrm{loc}}(\mathbb{R}^{d})$ satisfies $LW=f$ distributionally on $\mathbb{R}^{d}\setminus\{x_{0}\}$ with $f\in L^{p_{d}}_{\mathrm{loc}}(\mathbb{R}^{d})$, then $LW=f$ distributionally on $\mathbb{R}^{d}$.

###### Proof.

Testing against $\bigl(1-\chi(|x-x_{0}|/\varepsilon)\bigr)\varphi$ for $\varphi\in C_{c}^{\infty}(\mathbb{R}^{d})$, with $\chi$ as above, and using $d/p_{d}-1=(d-1)/2>0$, we see by Hölder’s inequality that the cutoff commutator is $O\bigl(\varepsilon^{(d-1)/2}\lVert W\rVert_{L^{q_{d}}(B_{2\varepsilon}(x_{0}))}\bigr)$, which tends to $0$ as $\varepsilon\downarrow 0$ (cf. [ 6 , (49)] ).
∎

###### Lemma 2.5 .

Let $d\geq 3$. For every unit spinor $\eta\in\mathbb{C}^{N_{d}}$, the pair $(U_{\eta},V_{\eta})$ in ( 1.11 ) belongs to $\mathcal{X}_{d}^{2}$ and solv
[... 5648 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:15:06

````
command:
cd /WORK; F=/PAPERS/2611.37607.txt; sed -n 850,935p $F | cut -c1-700; sed -n 1138,1152p $F | cut -c1-500; python3 -c "
import json;d=json.load(open('input/problem.json'));print(json.dumps(d)[:2500])"; tail -15 out/log.md; tail -5 out/sources.md; grep -n "TODO\|parity" notes.md | head
````

### TOOL RESULT  2026-12-28T07:15:06

````
(4.23)

$\displaystyle-\frac{4}{d^{2}}[a(1-a)]^{d/2+1}h_{d}^{\prime}(a)$
$\displaystyle=\int_{0}^{a}[s(1-s)]^{d/2-1}\Bigl[2(a-s)\bigl(w(a)-\omega_{d}\bigr)$

$\displaystyle+(1-2a)\bigl(w(a)-w(s)\bigr)\Bigr]\,ds.$

If $w$ is concave on $[0,1]$, then $w(a)-w(s)\geq 2d\gamma(a)w(a)(a-s)$ for $0\leq s\leq a\leq 1/2$, while concavity at $a\leq 1/2$ also implies $w(a)[1+d(1-2a)\gamma(a)]=w(a)+w^{\prime}(a)(\frac{1}{2}-a)\geq w(1/2)=2>\omega_{d}$. By ( 4.23 ), $h_{d}^{\prime}<0$ on $(0,1/2]$, and since $h_{d}(1/2)=0$ we have $0<h_{d}<\omega_{d}-1$ on $(0,1/2)$.
∎

With $h_{d}$ defined by Lemma 4.7 , set on $\Omega$

(4.24)

$\displaystyle\mathcal{E}_{1}$
$\displaystyle=\lambda^{-1}\Bigl(1-\frac{d-1}{\omega_{d}}(1-a)h_{d}(a)\Bigr)|\mathcal{T}H|^{2}+\lambda^{-1}\Bigl(1+\frac{d-1}{\omega_{d}}a\,h_{d}(a)\Bigr)|\mathcal{T}J|^{2}$

$\displaystyle-\Bigl[\frac{d-1}{2\omega_{d}}\bigl(h_{d}^{\prime}-2d\gamma h_{d}\bigr)(a)+d(d-1)\gamma(a)^{2}\Bigr]\Theta.$

###### Proposition 4.8 .

Let $d\geq 3$. Every nontrivial solution $(U,V)\in\mathcal{X}_{d}^{2}$ of ( 1.10 ) satisfies

(4.25)

$\frac{d-1}{d}\Bigl(\frac{I}{S_{d}^{d}}V_{0}-\mu(\Omega)\Bigr)=\int_{\Omega}(\mathcal{E}_{1}-\mathcal{E}_{0})\,d\mu.$

###### Proof.

Since $X\in L^{2}(d\mu)$, $B,h_{d}$ are bounded and $\mu(\Omega)<\infty$, the field $Y=h_{d}(a)(B+\frac{d}{2}X)$ belongs to $C^{1}(\Omega;\mathbb{R}^{d})\cap L^{2}(d\mu)$. As $T,\Theta\in L^{1}(d\mu)$, ( 4.19 ) gives $\operatorname{div}_{\mu}Y\in L^{1}(d\mu)$. Integrating by Lemma 4.4 and using ( 4.21 ) gives

$\int_{\Omega}(\mathcal{E}_{1}-\mathcal{E}_{0})\,d\mu=\frac{d-1}{d\omega_{d}}\int_{\Omega}\bigl(w(a)-\omega_{d}\bigr)\,d\mu.$

Substituting $\int_{\Omega}w(a)\,d\mu=2I$ and $\omega_{d}V_{0}=2S_{d}^{d}$ gives ( 4.25 ).
∎

## 5. Mass bounds

We combine the volume and mass identities with the sharp Sobolev inequality, and then bound the twistor terms in terms of $|X|^{2}$.

###### Proposition 5.1 .

Let $d\geq 3$ and let $(U,V)\in\mathcal{X}_{d}^{2}$ be a nontrivial solution of ( 1.10 ) with $\int_{\Omega}\mathcal{E}_{0}\,d\mu\geq 0$. Then $s=(\mu(\Omega)/V_{0})^{1/d}\geq 1$ and for every $\kappa\geq 0$ we have

(5.1)

$\frac{d-1}{d}\Bigl(\frac{I}{S_{d}^{d}}-1\Bigr)V_{0}\geq\frac{d-1}{d}\Bigl((1+\kappa)s^{d-2}-\kappa s^{d}-1\Bigr)V_{0}+\int_{\Omega}\bigl(\mathcal{E}_{1}+\kappa\mathcal{E}_{0}\bigr)\,d\mu.$

Moreover, if $I\leq S_{d}^{d}$, then $1\leq s^{d}\leq\omega_{d}<2$.

###### Proof.

By ( 4.17 ) and ( 4.7 ),

$0\leq\int_{\Omega}\mathcal{E}_{0}\,d\mu\leq\frac{d-1}{d}V_{0}(s^{d}-s^{d-2}).$

Since $s>0$ by ( 4.4 ), we have $s\geq 1$. In ( 4.25 ), write $\mathcal{E}_{1}-\mathcal{E}_{0}=(\mathcal{E}_{1}+\kappa\mathcal{E}_{0})-(1+\kappa)\mathcal{E}_{0}$ and apply the upper bound just obtained. This gives ( 5.1 ). If $I\leq S_{d}^{d}$, then $\mu(\Omega)\leq 2I\leq 2S_{d}^{d}=\omega_{d}V_{0}$ by ( 4.4 ), so $s^{d}\leq\omega_{d}<2$.
∎

###### Lemma 5.2 .

Let $d\geq 3$. On $\{0<a<1\}\subset\Omega$, for every $\tau\in\mathbb{R}$ satisfying $1-(1-a)\tau\geq 0$ and $1+a\tau\geq 0$,

(5.2)

$\displaystyle\lambda^{-1}\Bigl[\bigl(1-(1-a)\tau\bigr)|\mathcal{T}H|^{2}+(1+a\tau)|\mathcal{T}J|^{2}\Bigr]$

$\displaystyle\geq\frac{d}{4(d-1)}\Bigl(\frac{1-(1-2a)\tau}{a(1-a)}-4\tau\gamma(a)+4\gamma(a)^{2}\Bigr)|X|^{2}.$

In particular, at $\tau=0$ we have $T\geq\frac{d}{4(d-1)}\bigl(\frac{1}{a(1-a)}+4\gamma(a)^{2}\bigr)|X|^{2}$.

###### Proof.

For $\varphi\in\mathbb{C}^{N_{d}}$ and $1\leq j\leq d$, define $\Pi^{(j)}(\varphi)\in(\mathbb{C}^{N_{d}})^{d}$ by $\Pi^{(j)}(\varphi)_{k}=\delta_{jk}\varphi+\frac{1}{d}c_{k}c_{j}\varphi$, so that $\langle\Pi^{(j)}(\varphi),\Pi^{(\ell)}(\varphi)\rangle=\frac{d-1}{d}\delta_{j\ell}|\varphi|^{2}$. Since $\sum_{k=1}^{d}c_{k}\mathcal{T}_{k}H=0$, we have $\langle\mathcal{T}H,\Pi^{(j)}(H)\rangle=\langle\mathcal{T}_{j}H,H\rangle$. By Bessel’s inequality along $\{\Pi^{(j)}(H)\}_{j=1}^{d}$ and along $\{\Pi^{(j)}(J)\}_{j=1}^{d}$ together with ( 4.13 ),

$\lambda^{-1}|\mathcal{T}H|^{2}\geq\frac{d\bigl(1+2a\gamma(a)\bigr)^
[... 5795 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:17:15

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 07:20 Rigorous checker passes for d=5..64 (out/verify.py, x1=.56 (d<60), .535 (60..64), f=.02/.003). Uniform Theorem 2 check passes (work/unif.py 1.4 3.2 .16 .7).
 Seo Prop 6.1: T=Theta=0 on Omega iff in O_d, all d>=3 -> equality case is cited.
## NEW IDEA for d>=65: minimizer => second variation>=0. Test phi=kap(a)U with kap=dilation generator kap=(d-1)/2-d c u: Q(phi) quadratic in jets, zero on extremals.
E
cat > work/sv.py <<'E'
import sys; sys.path.insert(0,'work')
import numpy as np
from numpy.polynomial.legendre import leggauss
def run(d):
    b=1/(d-1); n=8; xg,wg=leggauss(n)
    e=np.linspace(-14,14,5601); H=e[1]-e[0]
    Z=(e[:-1,None]+H*(xg+1)/2); w_=wg*H/2
    def fun(z):
        a=1/(1+np.exp(z)); c=1/(1+np.exp(-z)); S=a**(1+b)+c**(1+b); w=np.exp((1-d)*np.log(S)); g=(c**b-a**b)/(2*S)
        u=c**b/S; v=a**b/S; return a,c,S,w,g,u,v
    def kapU(a,c,S,g,u,v):
        k=(d-1)/2-d*c*u
        # k' = -d d/da(c^{1+b}/S) ; d/da = -(1+b)c^b/S - c^{1+b}(1+b)(a^b-c^b)/S^2
        kp=-d*(-(1+b)*c**b/S-c**(1+b)*(1+b)*(a**b-c**b)/S**2); return k,kp
    def Zl(z):
        a,c,S,w,g,u,v=fun(z); p1=(d-1)/(d+1); q1=(d+1)/(d-1)
        def one(a,c,u,v):
            k,kp=kapU(a,c,S,g,u,v); s=k*u+(2/d)*a*kp
            return w*(p1*c/u*s**2-q1*v*a*k**2), -2*(w/u)*p1*kp*s, (w/u)*p1*kp**2*a
        x=one(a,c,u,v); y=one(c,a,v,u)
        return x,y
    lW=lambda z:-(d/2)*np.log(4*np.cosh(z/2)**2)
    (r1,l1,q1),(r2,l2,q2)=Zl(Z); r=r1+r2
    WW=np.exp(lW(Z)-lW(0)); print(d,'avg check',(WW*r1*w_).sum()/(WW*np.abs(r1)*w_).sum(),(WW*r2*w_).sum()/(WW*np.abs(r2)*w_).sum())
    N=len(e)-1; mid=N//2
    # dh at nodes e[i], i>=mid by backward from +inf
    I=np.zeros(N+1)
    # tail beyond 14 : r const approx
    rt=(lambda x:(x[0][0]+x[1][0]))(Zl(np.array([e[-1]])))[0]; I[N]=rt*2/d
    for i in range(N-1,mid-1,-1):
        rat=np.exp(lW(Z[i])-lW(e[i])); I[i]=(rat*r[i]*w_).sum()+np.exp(lW(e[i+1])-lW(e[i]))*I[i+1]
    dh=-(d/2)*I
    # at GL nodes need G_dh: use interpolation at nodes e, then cumulative by trapz (fine grid)
    z=e[mid:]; a,c,S,w,g,u,v=fun(z); (x1,x2,x3),(y1,y2,y3)=Zl(z); R=x1+y1; L=x2+y2; Q=x3+y3; t=c-a
    h=dh[mid:]; hp=-(d/(2*a*c))*(R+t*h); G=2*d*g*h-hp
    f=a*c*(G+L)/w; k=w*np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)*H]); Gk=G+L
    al=(d-1)/2/ (1-1/(2*d)); Nw=(d-1)/(2*d)
    gain=al*c*k*(u**2/(4*a)*d/(d-1))-al*a*k*(v**2/(4*c)*d/(d-1))-(al/2)*Gk-Nw*Q
    for zz in (0.5,1,2,3,4,4.6,5,6,7,8,9): 
        i=int(round(zz/H)); print('  z=%.1f dh=%.4g dk=%.4g Gk=%.4g q2=%.4g gain/d=%.4g'%(zz,h[i],k[i],Gk[i],Q[i],gain[i]/d))
for d in map(int,sys.argv[1:]): run(d)
E
/TOOLS/python3 work/sv.py 80 300
````

### TOOL RESULT  2026-12-28T07:17:15

````
Mon Dec 28 07:17:15 UTC 2026
80 avg check -1.1174526653521369e-17 4.2874894370616207e-16
  z=0.5 dh=-2.186e-13 dk=-38.46 Gk=-313.8 q2=1.24e+04 gain/d=-3.66
  z=1.0 dh=-4.504e-13 dk=-66.8 Gk=-288 q2=1.138e+04 gain/d=-18.64
  z=2.0 dh=-2.806e-13 dk=-88.17 Gk=-228.4 q2=9023 gain/d=-79.95
  z=3.0 dh=-3.645e-13 dk=-87.74 Gk=-189 q2=7466 gain/d=-221.1
  z=4.0 dh=-1.537e-13 dk=-84.4 Gk=-168.5 q2=6659 gain/d=-579.7
  z=4.6 dh=-1.085e-13 dk=-82.89 Gk=-161.6 q2=6384 gain/d=-1038
  z=5.0 dh=-1.159e-14 dk=-82.15 Gk=-158.3 q2=6253 gain/d=-1534
  z=6.0 dh=-1.233e-13 dk=-80.98 Gk=-152.8 q2=6035 gain/d=-4110
  z=7.0 dh=2.259e-14 dk=-80.43 Gk=-149.4 q2=5900 gain/d=-1.11e+04
  z=8.0 dh=-3.004e-13 dk=-80.18 Gk=-146.9 q2=5802 gain/d=-3.007e+04
  z=9.0 dh=-9.876e-15 dk=-80.08 Gk=-144.8 q2=5719 gain/d=-8.162e+04
300 avg check -1.22235637771955e-15 4.659681420608019e-16
  z=0.5 dh=4.067e-13 dk=-143 Gk=-1167 q2=1.745e+05 gain/d=-17.27
  z=1.0 dh=9.506e-14 dk=-248.8 Gk=-1076 q2=1.608e+05 gain/d=-72.08
  z=2.0 dh=-2.653e-12 dk=-329.6 Gk=-862.5 q2=1.289e+05 gain/d=-298.8
  z=3.0 dh=-1.23e-12 dk=-328.8 Gk=-721.5 q2=1.079e+05 gain/d=-824.7
  z=4.0 dh=1.903e-12 dk=-316.5 Gk=-650 q2=9.718e+04 gain/d=-2163
  z=4.6 dh=-2.822e-12 dk=-310.9 Gk=-626.8 q2=9.371e+04 gain/d=-3872
  z=5.0 dh=1.336e-12 dk=-308.1 Gk=-616.3 q2=9.213e+04 gain/d=-5726
  z=6.0 dh=4.435e-12 dk=-303.7 Gk=-600.3 q2=8.975e+04 gain/d=-1.534e+04
  z=7.0 dh=1.119e-12 dk=-301.6 Gk=-592.4 q2=8.856e+04 gain/d=-4.142e+04
  z=8.0 dh=-2.655e-13 dk=-300.7 Gk=-587.9 q2=8.789e+04 gain/d=-1.122e+05
  z=9.0 dh=4.405e-12 dk=-300.3 Gk=-584.9 q2=8.744e+04 gain/d=-3.047e+05
````

### TOOL CALL Bash  2026-12-28T07:18:15

````
command:
cd /WORK; cat >> notes.md <<'E'
- 07:20 SECOND VARIATION ROUTE CLOSED: zero order density vanishes identically (dh=0), dk<0, X^2 gain negative for every z (work/sv.py). Q>=0 is automatic, no new info.
- 07:25 theta-family: k=theta h, leftover (1-theta)G X.B, K^=(d/2)(1+theta): F d ~ (1-theta)[x-.526(1-theta)..], L_H ~ (d/4)(1-theta). Covers x>= ~8/d for ALL d. M<=1: any K>=kappa(M) allowed, so M<=1 solved for all d.
  Remaining window for large d: M in (1,1+C/d^2). There quadratic form E_K with K<=d/2 is negative on radial jets. 
E
cat > work/theta.py <<'E'
import sys; sys.path.insert(0,'work')
import numpy as np
from one import data
from ek import Kof
from tune import I
from concurrent.futures import ProcessPoolExecutor
def form(D,th,K2):
    """w-scale form: K2 E0 + theta*(d/2)(G X^2-2h(cTH-aTJ)) + (1-theta) G X.B + (2/d) G P - div(jPB); returns eta needed or None"""
    d,a,c,g,G,e,h=[D[k] for k in('d','a','c','g','G','e','h')]
    LH=K2-d*th*c*h; LJ=K2+d*th*a*h; CT=K2*d*(d-1)*g*g-th*(d/2)*G
    if LH.min()<=0: return None
    j=4*K2*g*g; Dd=np.abs(8*K2*g*D['gp']-(2*d+4)*g*j)
    kH2=d/(4*(d-1)*a)*D['u']**2; kJ2=d/(4*(d-1)*c)*D['v']**2
    CP0=(2/d)*G-4*K2*(d-1)/d*g*g+j*e-(2/d)*Dd*a*c
    best=np.full(a.shape,np.inf)
    for f in (.0005,.002,.008,.03,.1,.3):
        for fJ in (.0005,.005,.05):
            c0=(1-f)*LH*kH2+(1-fJ)*LJ*kJ2-CT
            for q in (.003,.03):
                c1=np.maximum((1-q)*c0,1e-300); c2=np.maximum(q*c0,1e-300)
                cp=CP0-j*j*c*c*a/(f*LH)-j*j*a*a*c/(fJ*LJ)-(Dd*a*c)**2/(16*c2)+((1-th)*G)**2/(4*c1)
                best=np.minimum(best,np.where((c0>0)&(cp>0),((1-th)*G)**2*a*c/(4*c1),np.inf))
    return best.max()
def start(D,th,k):
    d=D['d']; K2=k*d; eta=form(D,th,K2)
    if eta is None or not np.isfinite(eta): return None
    F=lambda x: D['om']*(1-np.exp(-x/d))-eta-K2*(d-1)/d*(1-np.exp(-2*x/d/d))
    xs=np.linspace(0.002,.8,800); ok=F(xs)>0
    return (xs[ok][0],xs[ok][-1]) if ok.any() else None
def job(d):
    D=data(d); xs=np.arange(-.02,.6,.02); ok=[x for x in xs if I(D,Kof(d,x+1e-9),d/2-1)>0]
    out=[]
    for th in (.3,.5,.6,.7,.75,.8,.85,.9):
        b=[(s[0],s[1],k) for k in (np.array([.96,.98,1.,1.02,1.05])*(1+th)/2) if (s:=start(D,th,k))]
        if b: m=min(b); out.append((th,round(m[0],3),round(m[1],2),round(m[2],3)))
    return d,(ok[-1] if ok else None),out
if __name__=="__main__":
    with ProcessPoolExecutor(10) as ex:
        for r in ex.map(job,[64,66,68,70,72,73,74,75,76,78]): print(*r,flush=True)
E
sed -i 's/^with ProcessPoolExecutor(11)/if __name__=="__main__":\n  with ProcessPoolExecutor(11)/' work/tune.py
/TOOLS/python3 work/theta.py . 2>&1 | tail -14; date -u
````

### TOOL RESULT  2026-12-28T07:18:16

````
64 0.54 [(0.3, np.float64(0.201), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np.float64(0.8), np.float64(0.816)), (0.75, np.float64(0.039), np.float64(0.8), np.float64(0.84)), (0.8, np.float64(0.028), np.float64(0.8), np.float64(0.864)), (0.85, np.float64(0.019), np.float64(0.8), np.float64(0.888)), (0.9, np.float64(0.013), np.float64(0.8), np.float64(0.912))]
66 0.44 [(0.3, np.float64(0.201), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np.float64(0.8), np.float64(0.816)), (0.75, np.float64(0.039), np.float64(0.8), np.float64(0.84)), (0.8, np.float64(0.028), np.float64(0.8), np.float64(0.864)), (0.85, np.float64(0.019), np.float64(0.8), np.float64(0.888)), (0.9, np.float64(0.013), np.float64(0.8), np.float64(0.912))]
68 0.33999999999999997 [(0.3, np.float64(0.201), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np.float64(0.8), np.float64(0.816)), (0.75, np.float64(0.039), np.float64(0.8), np.float64(0.84)), (0.8, np.float64(0.028), np.float64(0.8), np.float64(0.864)), (0.85, np.float64(0.019), np.float64(0.8), np.float64(0.888)), (0.9, np.float64(0.013), np.float64(0.8), np.float64(0.931))]
70 0.24000000000000002 [(0.3, np.float64(0.201), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np.float64(0.8), np.float64(0.816)), (0.75, np.float64(0.039), np.float64(0.8), np.float64(0.84)), (0.8, np.float64(0.028), np.float64(0.8), np.float64(0.864)), (0.85, np.float64(0.019), np.float64(0.8), np.float64(0.888)), (0.9, np.float64(0.013), np.float64(0.8), np.float64(0.931))]
72 0.14 [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np.float64(0.8), np.float64(0.816)), (0.75, np.float64(0.039), np.float64(0.8), np.float64(0.84)), (0.8, np.float64(0.029), np.float64(0.8), np.float64(0.864)), (0.85, np.float64(0.019), np.float64(0.8), np.float64(0.888)), (0.9, np.float64(0.013), np.float64(0.8), np.float64(0.931))]
73 0.08 [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np.float64(0.8), np.float64(0.816)), (0.75, np.float64(0.039), np.float64(0.8), np.float64(0.84)), (0.8, np.float64(0.029), np.float64(0.8), np.float64(0.864)), (0.85, np.float64(0.019), np.float64(0.8), np.float64(0.888)), (0.9, np.float64(0.013), np.float64(0.8), np.float64(0.931))]
74 0.039999999999999994 [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.051), np.float64(0.8), np.float64(0.816)), (0.75, np.float64(0.039), np.float64(0.8), np.float64(0.84)), (0.8, np.float64(0.029), np.float64(0.8), np.float64(0.864)), (0.85, np.float64(0.019), np.float64(0.8), np.float64(0.888)), (0.9, np.float64(0.013), np.float64(0.8), np.float64(0.931))]
75 -0.02 [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.051), np.float64(0.8), np.float64(0.816)), (0.75, np.float64(0.039), np.float64(0.8), np.float64(0.84)), (0.8, np.float64(0.029), np.float64(0.8), np.float64(0.864)), (0.85, np.float64(0.019), np.float64(0.8), n
[... 1118 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:18:47

````
command:
cd /WORK; cat > work/patch8.py <<'E'
s=open('out/verify.py').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a); s=s.replace(a,b)
i=s.index('def cert_II('); j=s.index('def parameters(d)')
s=s[:i]+'''def cert_II(Q, K2, th):
    """condition (II): returns per cell the smallest eta over the splittings (inf if no splitting works)"""
    D = Q["D"]; g2 = Q["gam"].sq(); a, c, G, h = Q["a"], Q["c"], Q["G"], Q["h"]
    LH = K2 - th * D * c * h; LJ = K2 + th * D * a * h; CT = K2 * (D * (D - 1)) * g2 - th * (D / 2) * G
    j, acD = P_terms(Q, K2)
    CP0 = (I(2.0) / D) * G - (I(4.0) * K2 * (D - 1) / D) * g2 + j * Q["e"] - (I(2.0) / D) * acD
    ok = (LH.lo > 0) & (LJ.lo > 0); best = np.full(a.lo.shape, INF)
    l1 = I(np.where(ok, LH.lo, 1.0)); l2 = I(np.where(ok, LJ.lo, 1.0)); j2 = j.sq(); lin2 = ((1.0 - th) * G).sq()
    t1 = j2 * c.sq() * a / l1; t2 = j2 * a.sq() * c / l2; aD2 = acD.sq()
    for f in (0.0005, 0.002, 0.008, 0.03, 0.1, 0.3):
        for fJ in (0.0005, 0.005, 0.05):
            c0 = (1.0 - iv(f)) * LH * Q["kH"] + (1.0 - iv(fJ)) * LJ * Q["kJ"] - CT
            good = ok & (c0.lo > 0); cc = I(np.where(good, c0.lo, 1.0))
            for q in (0.003, 0.03):
                c1 = (1.0 - iv(q)) * cc; c2 = iv(q) * cc
                cp = CP0 - t1 / iv(f) - t2 / iv(fJ) - aD2 / (16.0 * c2) + lin2 / (4.0 * c1)
                eta = lin2 * Q["ac"] / (4.0 * c1)
                best = np.minimum(best, np.where(good & (cp.lo > 0), eta.hi, INF))
    return best, LH.lo

'''+s[j:]
i=s.index('    """x1 and the splitting parameter of condition (II)"""'); j=s.index('def kappa(x, d)')
s=s[:i]+'''    """x1, theta, K2/d"""
    if d <= 72: return Fraction(12, 100), Fraction(1, 2), Fraction(72, 100)
    if d == 73: return Fraction(6, 100), Fraction(7, 10), Fraction(816, 1000)
    return Fraction(25, 1000), Fraction(85, 100), Fraction(888, 1000)
'''+s[j:]
rep('X1, ff = parameters(d)','X1, th, k2 = parameters(d)')
rep('    K2 = iv(D / 2); ok, cp, eta = cert_II(Q, K2, ff)\n    out["IIok"] = bool(np.all(ok)); out["IIcp"] = float(np.min(cp)); et = float(np.max(eta)); out["eta"] = et',
    '    K2 = frac(k2 * d); eta, L3 = cert_II(Q, K2, frac(th))\n    out["LH2"] = float(np.min(L3)); et = float(np.max(eta)); out["eta*d"] = et * d')
rep('out["okII"] = out["IIok"] and out["IIcp"] > 0 and','out["okII"] = np.isfinite(et) and out["LH2"] > 0 and')
rep('DMIN, DMAX = 5, 64','DMIN, DMAX = 5, 74')
open('out/verify.py','w').write(s)
E
python3 -I work/patch8.py; P=/TOOLS/python3
(cd out; for r in "5 14" "15 24" "25 34" "35 44" "45 54" "55 64" "65 70" "71 76"; do set -- $r; $P -I verify.py $(seq $1 $2) > ../work/v6_$1.log 2>&1 & done; wait); tail -qn1 work/v6_*.log; grep -hE "^(5|6|7|8|16|32|64|7[0-6]) " work/v6_*.log | cut -c1-330
````

### TOOL RESULT  2026-12-28T07:19:02

````
True 15.6 s
True 15.3 s
True 15.2 s
True 15.4 s
True 15.3 s
True 15.2 s
True 10.2 s
False 10.2 s
16 {'hardy': 0.61478, 'x0': -0.21994, 'Khi': 8.04832, 'Klo': 7.97381, 'Ihi': 0.11244, 'Ilo': 0.11263, 'LH': 0.71173, 'LH2': 4.01195, 'eta*d': 0.05609, 'F1': 0.00086, 'F2': 0.07738, 'om': (1.9385057248301325, 1.9385057248301332), 'ok0': True, 'okI': True, 'okII': True}
32 {'hardy': 0.58784, 'x0': -0.21977, 'Khi': 16.05162, 'Klo': 15.97191, 'Ihi': 0.05964, 'Ilo': 0.05967, 'LH': 0.71596, 'LH2': 7.53603, 'eta*d': 0.05939, 'F1': 0.00028, 'F2': 0.04173, 'om': (1.968997875574235, 1.9689978755742366), 'ok0': True, 'okI': True, 'okII': True}
5 {'hardy': 0.73117, 'x0': -0.22204, 'Khi': 2.5337, 'Klo': 2.48211, 'Ihi': 0.22614, 'Ilo': 0.23068, 'LH': 0.69105, 'LH2': 1.57293, 'eta*d': 0.04543, 'F1': 0.00634, 'F2': 0.19287, 'om': (1.8108295747344527, 1.8108295747344545), 'ok0': True, 'okI': True, 'okII': True}
6 {'hardy': 0.70308, 'x0': -0.22132, 'Khi': 3.03727, 'Klo': 2.98011, 'Ihi': 0.21777, 'Ilo': 0.22076, 'LH': 0.69636, 'LH2': 1.79767, 'eta*d': 0.04765, 'F1': 0.00459, 'F2': 0.17027, 'om': (1.8407769454627692, 1.8407769454627698), 'ok0': True, 'okI': True, 'okII': True}
7 {'hardy': 0.68301, 'x0': -0.22089, 'Khi': 3.5398, 'Klo': 3.47868, 'Ihi': 0.20446, 'Ilo': 0.20647, 'LH': 0.70004, 'LH2': 2.02101, 'eta*d': 0.04925, 'F1': 0.00351, 'F2': 0.1522, 'om': (1.8625675625840084, 1.8625675625840103), 'ok0': True, 'okI': True, 'okII': True}
8 {'hardy': 0.66793, 'x0': -0.22061, 'Khi': 4.0417, 'Klo': 3.9776, 'Ihi': 0.19019, 'Ilo': 0.19159, 'LH': 0.70273, 'LH2': 2.24349, 'eta*d': 0.05037, 'F1': 0.00282, 'F2': 0.13752, 'om': (1.8791264651599102, 1.8791264651599109), 'ok0': True, 'okI': True, 'okII': True}
64 {'hardy': 0.57426, 'x0': -0.21973, 'Khi': 32.05328, 'Klo': 31.97096, 'Ihi': 0.03054, 'Ilo': 0.03055, 'LH': 0.718, 'LH2': 14.57803, 'eta*d': 0.06121, 'F1': 0.0001, 'F2': 0.02235, 'om': (1.9844365071710843, 1.9844365071710857), 'ok0': True, 'okI': True, 'okII': True}
73 {'hardy': 0.57257, 'x0': -0.21972, 'Khi': 36.55348, 'Klo': 36.48541, 'Ihi': 0.02685, 'Ilo': 0.02685, 'LH': 0.73283, 'LH2': 9.16559, 'eta*d': 0.0188, 'F1': 5e-05, 'F2': -0.10828, 'om': (1.9863486014656468, 1.986348601465649), 'ok0': True, 'okI': True, 'okII': False}
74 {'hardy': 0.57241, 'x0': -0.21972, 'Khi': 37.0535, 'Klo': 36.99392, 'Ihi': 0.02649, 'Ilo': 0.0265, 'LH': 0.74137, 'LH2': 3.65911, 'eta*d': 0.00438, 'F1': 2e-05, 'F2': -0.205, 'om': (1.9865324460340883, 1.9865324460340896), 'ok0': True, 'okI': True, 'okII': False}
75 {'hardy': 0.57226, 'x0': -0.21972, 'Khi': 37.55352, 'Klo': 37.49392, 'Ihi': 0.02615, 'Ilo': -inf, 'LH': 0.7414, 'LH2': 3.69715, 'eta*d': 0.00439, 'F1': 2e-05, 'F2': -0.20534, 'om': (1.986711404863175, 1.986711404863177), 'ok0': True, 'okI': False, 'okII': False}
76 {'hardy': 0.5721, 'x0': -0.21972, 'Khi': 38.05354, 'Klo': 37.99392, 'Ihi': 0.02581, 'Ilo': -inf, 'LH': 0.74143, 'LH2': 3.73519, 'eta*d': 0.00439, 'F1': 2e-05, 'F2': -0.20567, 'om': (1.9868856701532267, 1.9868856701532283), 'ok0': True, 'okI': False, 'okII': False}
````

### TOOL CALL Bash  2026-12-28T07:22:30

````
command:
cd /WORK; date -u; cat > work/build.py <<'E'
s=open('out/verify.py').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)
# header
i=s.index('import sys, time')
s='''#!/usr/bin/env python3
"""Checker for the sharp free Dirac-Sobolev inequality in dimensions d >= 5.
   Theorem 1: C_d = S_d for 5 <= d <= 74.    Theorem 2: (1 - 0.27/d^3) S_d <= C_d <= S_d for d >= 75.
Run: python3 -I verify.py            (numpy, and mpmath for the self-tests of the enclosures)
The pointwise conditions of proof.md are checked with outward rounded interval arithmetic on cells that cover
all amplitudes a in (0,1/2].  With arguments (python3 -I verify.py 5 6 7) only the listed dimensions are run."""
'''+s[i:]
rep('import mpmath as mp\nexcept ImportError:\n    mp = None','import mpmath as mp\nexcept ImportError:\n    mp = None')
# guards of h recursion
rep('fL = D2[:, None] * r0 * (oL[:, None] - 1.0 - wm.hi); fL = fL - np.abs(fL) * 1e-15 - 1e-15 * D2[:, None]','fL = D2[:, None] * (oL[:, None] - 1.0 - wm.hi) - 1e-14 * D2[:, None]')
rep('fU = D2[:, None] * r0 * (oU[:, None] - 1.0 - wm.lo); fU = fU + np.abs(fU) * 1e-14 + 1e-15 * D2[:, None]','fU = D2[:, None] * (oU[:, None] - 1.0 - wm.lo) + 1e-14 * D2[:, None]')
rep('hl = hl - 4e-16 * (np.abs(hl) + 1); hu = hu + 4e-16 * (np.abs(hu) + 1)','hl = hl - 1e-15 * (np.abs(hl) + 1); hu = hu + 1e-15 * (np.abs(hu) + 1)',2)
# replace everything from P_terms to end
i=s.index('def P_terms(Q, kj):')
s=s[:i]+open('work/tail.py').read()
s=s.replace('    # 1 - c h (needed with small error): h - c h etc. are formed below from h\n','')
open('out/verify.py','w').write(s)
E
cat > work/tail.py <<'E'
def lower_form(Q, K, th, kj):
    """Lemma 6 of proof.md.  Form Phi with parameters K, theta and j = 4 kj gamma|gamma|.
    For every cell: smallest eta such that Phi >= -eta is certified (inf if no splitting works)."""
    D = Q["D"]; g = Q["gam"]; g2 = g.sq(); a, c, ac, G, h = Q["a"], Q["c"], Q["ac"], Q["G"], Q["h"]
    LH = K - th * D * c * h; LJ = K + th * D * a * h; CT = K * (D * (D - 1)) * g2 - th * (D / 2) * G
    j = 4.0 * kj * g2
    acD = 8.0 * kj * g * Q["acgp"] - (2 * D + 4.0) * g * j * ac                # a c D, D = j' - (2d+4) gamma j
    acD = I(np.zeros_like(acD.lo), np.maximum(np.abs(acD.lo), np.abs(acD.hi)))
    CP = (I(2.0) / D) * G - (I(4.0) * K * (D - 1) / D) * g2 + j * Q["e"] - (I(2.0) / D) * acD
    ok = (LH.lo > 0) & (LJ.lo > 0); best = np.full(a.lo.shape, INF); exact = float(np.max(np.abs((1.0 - th).hi))) < 1e-15
    lin2 = I(0.0) if exact else ((1.0 - th) * G).sq()                         # leftover linear term (1-theta) G X.B
    l1 = I(np.where(ok, LH.lo, 1.0)); l2 = I(np.where(ok, LJ.lo, 1.0)); j2 = j.sq()
    t1 = j2 * c.sq() * a / l1; t2 = j2 * a.sq() * c / l2; aD2 = acD.sq(); HH = LH * Q["kH"]; JJ = LJ * Q["kJ"]
    for f in (0.0001, 0.0005, 0.002, 0.008, 0.03, 0.1, 0.3):
        for fJ in (0.0001, 0.0005, 0.005, 0.05, 0.2):
            c0 = (1.0 - iv(f)) * HH + (1.0 - iv(fJ)) * JJ - CT
            good = ok & (c0.lo > 0); cc = I(np.where(good, c0.lo, 1.0))
            for q in ((1.0,) if exact else (0.003, 0.03)):
                cp = CP - t1 / iv(f) - t2 / iv(fJ) - aD2 / (16.0 * (iv(q) * cc)); eta = I(0.0)
                if not exact:
                    c1 = (1.0 - iv(q)) * cc; cp = cp + lin2 / (4.0 * c1); eta = lin2 * ac / (4.0 * c1)
                best = np.minimum(best, np.where(good & (cp.lo > 0), eta.hi, INF))
    return best

def steps(d):
    """list of (x, theta, K/d): the step is used for M from e^{x/d} to the next start (the last one to omega)"""
    last = (Fraction(12, 100), Fraction(1, 2), Fraction(72, 100))
    if d <= 72: return [last]
    if d == 73: return [(Fraction(6, 100), Fraction(7, 10), Fraction(816, 1000)), last]
    return [(Fraction(25, 1000), Fraction(85, 100), Fraction(888, 1000)), last]
def kappa(x, d):
    """kappa(M) = (1-1/M)/(1-M^{-2/d}), M = e^{x/d}, for an interval x not containing 0"""
    n = -iexpm1(-(x / float(d))); m = -iexpm1(-(2.0 * x / float(d * d)))
    return n / m if np.all(n.lo > 0) else (-n) / (-m)

def check_dim(d, idx, CL, CU, Fc, noj=False):
    Q = dataset(d, idx, CL, CU, Fc); D = float(d); out = {}; om = Q["om"]
    g2ac = Q["gam"].sq() * Q["ac"]; s0 = iv(float(np.max(g2ac.hi)))
    out["I0"] = float((1.0 - 4.0 * D * (D - 2) * s0).lo)                     # 1/(ac) > 4 d (d-2) gamma^2
    x0 = I((-(iv(D * D / 2) * ilog1p(4.0 * s0))).lo); out["x0"] = float(x0.lo)  # d log M_0
    st = steps(d); xs = [frac(s[0]) for s in st]
    # condition (I): theta = 1, K = omega d/(d-1) kappa(M) at the two ends of [M_0, e^{x1/d}]
    fac = om * D / (D - 1.0); kj = iv(0.0 if noj else D - 2.0); one = iv(1.0)
    out["I_hi"] = bool(np.all(lower_form(Q, I((fac * kappa(x0, d)).hi), one, kj) == 0))
    out["I_lo"] = bool(np.all(lower_form(Q, I((fac * kappa(xs[0], d)).lo), one, kj) == 0))
    # condition (II)
    F = []; etas = []
    for i, (x, th, k2) in enumerate(st):
        K = frac(k2 * d); et = float(np.max(lower_form(Q, K, frac(th), K))); etas.append(et * d)
        xe = xs[i + 1] if i + 1 < len(st) else D * ilog1p(om - 1.0)
        for y in (xs[i], xe):                                                # F(1/M) at both ends of the step
            F.append(float((om * (-iexpm1(-(y / D))) - et - K * (D - 1.0) / D * (-iexpm1(-(2.0 * y / (D * D))))).lo))
    out["eta*d"] = max(etas); out["F*d"] = min(F) * d
    out["okI"] = out["I0"] > 0 and out["I_hi"] and out["I_lo"]; out["okII"] = min(F) > 0
    return out

# ---------------------------------------------------------------- uniform part, all d >= 75, beta = 1/d in [0, 1/75]
def phi1(y):
    """(1-e^{-y})/y, decreasing on y >= 0"""
    def p(x): return np.where(x < 1e-9, 1.0, -np.expm1(-x) / np.maximum(x, 1e-300))
    return I(p(y.hi) - 2e-9, p(y.lo) + 1e-14)
Y0 = 0.2316; UX1 = 0.7; UZ1, UZ2, USIG = 1.4, 3.2, 0.16
def uniform(be, z):
    """checks conditions (U0), (U1), (U2) of proof.md on cells z (interval array) and beta (interval)"""
    f, fJ = 0.02, 0.03; b = be / (1.0 - be); a = 1.0 / (1.0 + iexp(z)); c = 1.0 / (1.0 + iexp(-z)); ac = a * c
    lc = ilog1p(iexp(-z)); la = lc + z; cb = iexp(-(b * lc)); ab = iexp(-(b * la)); S = a * ab + c * cb
    S1 = a * la * phi1(b * la) + c * lc * phi1(b * lc); y = b * S1           # S = 1 - b S1
    H = S1 * I(np.ones_like(y.lo), up(1.0 / dn(1.0 - y.hi)))                 # log w = -log(1-y)/b
    g = cb * z * phi1(b * z) / (2.0 * (1.0 - be) * S); gam = be * g; g2 = g.sq()
    t = pos(1.0 - 2.0 * a); th = 1.0 / (1.0 - be * be); e = t + 4.0 * ac * gam; e = I(e.lo, np.minimum(e.hi, 1.0))
    s = lambda x: USIG * np.clip((x - UZ1) / (UZ2 - UZ1), 0, 1)
    sig = I(np.where(z.hi <= UZ1, 0, s(z.lo) - 1e-15), np.where(z.hi <= UZ1, 0, s(z.hi) + 1e-15))
    act = (z.hi > UZ1) & (z.lo < UZ2); sz = I(np.zeros_like(z.lo), np.where(act, up(USIG / (UZ2 - UZ1) + 1e-15), 0.0))
    Gh = th * (2.0 * g * t + 2.0); k = th * t - sig; lam = 2.0 * g * sig + sz / ac; Gk = Gh - lam
    om = I((2.0 - be / (1.0 - be * be)).lo, (4.0 * (1.0 - be).sq() / (2.0 - 3.0 * be)).hi)
    al = (1.0 - be) / om; Nw = al
    dal = I(((1.0 - 2.0 * be * be) / (2.0 * (2.0 - be - 2.0 * be * be))).lo, (1.0 / (4.0 * (1.0 - be))).hi)
    u = 1.0 + 2.0 * a * gam; v = 1.0 - 2.0 * c * gam; q4 = 4.0 * (1.0 - be)
    G1 = 2.0 * (1.0 + b) * be * g2 * ac - (cb * a + ab * c) / (2.0 * (1.0 - be) * S)
    acD = be * (4.0 * g * G1 - (4.0 + 8.0 * be) * g * g2 * ac); aD = I(np.maximum(np.abs(acD.lo), np.abs(acD.hi)))
    slack = pos(iexpm1(H)) + b - 4.0 * (1.0 + b) * ac                        # w - 2 + (1+b) t^2
    res = {}; m = []
    for kp in (I(UX1 / 4 * (1 - 1e-15), UX1 / 4 * (1 + 1e-15)), I(-Y0 / 4 * np.exp(Y0 / 75) * (1 + 1e-14))):
        rest = be * (dal * c * k - kp) - 0.5 * be * be * th * c * t
        lH = 0.5 * a * (3.0 - 2.0 * a) + 0.5 * c * sig + rest; lJ = 0.5 - be * kp + al * a * k
        CT = (0.5 - be * kp) * (1.0 - be) * g2 - 0.5 * al * Gk
        cx = (1.0 - iv(f)) * (0.5 * (3.0 - 2.0 * a) + 0.5 * c * sig / a + rest / a) * u.sq() / q4 + (1.0 - iv(fJ)) * lJ * v.sq() / (q4 * c) - CT
        ok = (lH.lo > 0) & (cx.lo > 0) & (lJ.lo > 0)
        l1, l2, cc = (I(np.where(ok, x.lo, 1.0)) for x in (lH, lJ, cx)); g4 = g2.sq()
        CP = 2.0 * g2 * (e - (1.0 - 2.0 * be * kp) * (1.0 - be)) + 2.0 * al * Gh - 2.0 * aD
        CP = CP - 4.0 * be.sq() * g4 * c.sq() * a / (iv(f) * l1) - 4.0 * be.sq() * g4 * a.sq() * c / (iv(fJ) * l2) - aD.sq() / (8.0 * cc)
        act2 = z.hi > UZ1; lin = slack - Nw * lam.sq() * ac * be / (2.0 * cc)
        m += [np.where(ok, CP.lo, -INF).min(), cx.lo.min(), np.where(act2, lin.lo, INF).min()]
    res["U1"] = min(m[0], m[3]); res["U1x"] = min(m[1], m[4]); res["U1s"] = min(m[2], m[5])
    res["U0"] = float((g2 * ac).hi.max())                                     # sup g^2 a c
    c0 = 0.5 * ((1.0 / ac + 4.0 * gam.sq()) / q4 - (1.0 - be) * g2); pp = g2 - Gh; res["U2c"] = c0.lo.min()
    eta = float((Gh.sq() * ac / (4.0 * I(np.maximum(c0.lo, 1e-9))) + 2.0 * ac * I(np.maximum(pp.lo, 0), np.maximum(pp.hi, 0))).hi.max())
    omt = 2.0 - be / (1.0 - be * be); x1 = iv(UX1); A = be * (1.0 + 2.0 * be - 4.0 * be.sq()) / ((2.0 - 3.0 * be) * (1.0 - be * be))
    res["eta*d"] = eta; res["F1*d"] = float((x1 * (omt - (1.0 - be)) - A - 0.5 * om * x1.sq() * be - eta).lo)
    res["F2"] = float((omt - 1.0 - be * eta - (1.0 - be) * ilog1p(om - 1.0)).lo)
    return res

# ---------------------------------------------------------------- algebra of Lemma 3 and Lemma 6 with explicit Clifford matrices
def clifford(d):
    X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1.0 + 0j, -1]); E = np.eye(2)
    n = d // 2; gs = []
    def kron(l):
        m = np.eye(1)
        for x in l: m = np.kron(m, x)
        return m
    for i in range(n):
        for s in (X, Y): gs.append(kron([Z] * i + [s] + [E] * (n - 1 - i)))
    if d % 2: gs.append(kron([Z] * n))
    return [-1j * g for g in gs[:d]]                                          # c_j = -i gamma_j, c_j^* = -c_j, c_j^2 = -1
def ip(x, y): return float(np.real(np.vdot(x, y)))
def jet_test(d, rng, Qd, trials):
    """random first jets: worst relative error of the formula for grad P, worst |R|/bound, worst (Phi+eta)/scale"""
    cs = clifford(d); N = cs[0].shape[0]; b = 1.0 / (d - 1); err = 0.0; ratio = 0.0; low = INF
    zz, hq, Gq, omq = Qd; K = 0.72 * d; th = 0.5
    rs = lambda: rng.normal(size=N) + 1j * rng.normal(size=N)
    for it in range(trials):
        z = rng.uniform(-12, 12); i = int(np.argmin(np.abs(zz - abs(z)))); sg = 1.0 if z >= 0 else -1.0; z = sg * zz[i]
        a = 1 / (1 + np.exp(z)); c = 1 - a; h = sg * hq[i]; G = Gq[i]; w = (a ** (1 + b) + c ** (1 + b)) ** (1 - d)
        S = a ** (1 + b) + c ** (1 + b); gam = (c ** b - a ** b) / (2 * S); u = c ** b / S; v = a ** b / S
        A = rs(); C = rs()
        if it % 2: C = cs[rng.integers(d)] @ A + rng.uniform(0, 0.5) * C      # close to P = 0
        A *= np.sqrt(a / ip(A, A)); C *= np.sqrt(c / ip(C, C))
        B = np.array([ip(cj @ C, A) for cj in cs]); X = rng.normal(size=d) * 10 ** rng.uniform(-2, 0) * np.sqrt(a * c)
        if it % 3 == 0: X = B * rng.uniform(-4, 4)
        def traceless(W, val):                                               # random T_k with sum c_k T_k = 0, <T_k,W> = val_k
            R = [rs() for _ in range(d)]; tr = sum(cj @ r for cj, r in zip(cs, R)); R = [r + cj @ tr / d for cj, r in zip(cs, R)]
            pi = lambda j: [(W if k == j else 0 * W) + cs[k] @ cs[j] @ W / d for k in range(d)]
            f = d / ((d - 1) * ip(W, W)); T0 = [0 * W for _ in range(d)]
            for j in range(d):
                p = pi(j); co = f * ip(R[j], W)
                R = [r - co * q for r, q in zip(R, p)]; T0 = [r + f * val[j] * q for r, q in zip(T0, p)]
            s = 10 ** rng.uniform(-3, 0) * (it % 5 != 0)
            return [x + s * r for x, r in zip(T0, R)]
        al = traceless(A, u * X / 2); be = traceless(C, -v * X / 2)
        y = X - 2 * B / d; cy = sum(yk * ck for yk, ck in zip(y, cs))
        GA = -d * gam * cy @ A + u * C; GC = -d * gam * cy @ C + v * A        # Dirac derivatives in the metric lambda^2 dx^2
        dA = [x - ck @ GA / d for x, ck in zip(al, cs)]; dC = [x - ck @ GC / d for x, ck in zip(be, cs)]
        assert max(abs(2 * ip(x, A) - yk) for x, yk in zip(dA, y)) < 1e-9     # grad |A|^2 = y
        P = a * c - B @ B
        dB = np.array([[ip(cj @ dC[k], A) + ip(cj @ C, dA[k]) for cj in cs] for k in range(d)])
        dP = np.array([(c - a) * y[k] - 2 * B @ dB[k] for k in range(d)]); R = dP + 4 * gam * P * y
        TH = sum(ip(x, x) for x in al); TJ = sum(ip(x, x) for x in be)
        FA = 2 * c * A - 2 * sum(Bj * cj @ C for Bj, cj in zip(B, cs)); FC = 2 * a * C + 2 * sum(Bj * cj @ A for Bj, cj in zip(B, cs))
        R2 = np.array([ip(FA, x) + ip(FC, r) for x, r in zip(al, be)])
        err = max(err, np.abs(R - R2).max() / (np.sqrt(TH + TJ) + 1e-3))
        ratio = max(ratio, np.linalg.norm(R) / (2 * np.sqrt(max(P, 0)) * (np.sqrt(c * TH) + np.sqrt(a * TJ)) + 1e-9))
        gp = -(b / 2) * (c ** (b - 1) + a ** (b - 1)) / S + 2 * (1 + b) * gam ** 2
        jj = 4 * K * gam * abs(gam); jp = 8 * K * abs(gam) * gp; e = c - a + 4 * a * c * gam
        divB = sum(dB[k][k] for k in range(d))
        err = max(err, abs(divB + e + 2 * d * gam * y @ B) / (np.sqrt(TH + TJ) + 1e-3)) # flat gauge: the connection terms cancel
        mdiv = -(jp * P * y @ B + jj * dP @ B - jj * P * (e + 2 * d * gam * y @ B))
        Phi = K * (TH + TJ - d * (d - 1) * gam ** 2 * (X @ X + 4 * P / d ** 2)) + th * d / 2 * (G * X @ X - 2 * h * (c * TH - a * TJ)) + (1 - th) * G * X @ B + 2 / d * G * P + mdiv
        low = min(low, Phi + 0.07 / d)
    return err, ratio, low

def self_test(rng):
    """every elementary enclosure and the enclosures of h and G against mpmath with 50 digits"""
    mp.mp.dps = 50; bad = 0
    xs = np.concatenate([rng.uniform(-700, 700, 400), rng.normal(size=400), 10 ** rng.uniform(-300, 2, 400), -10 ** rng.uniform(-300, 2, 400), [0.0, 700.0, -740.0]])
    for fn, mf, X in ((iexp, mp.exp, xs), (iexpm1, mp.expm1, xs), (ilog1p, mp.log1p, xs[xs > -0.999])):
        r = fn(I(X))
        for x, l, h in zip(X, r.lo, r.hi):
            y = mf(mp.mpf(float(x))); bad += not (mp.mpf(float(l)) <= y <= mp.mpf(float(h)))
    for _ in range(400):                                                      # ring operations and division
        x, y = rng.normal(size=2) * 10 ** rng.uniform(-150, 150, 2); X, Y = mp.mpf(float(x)), mp.mpf(float(y))
        for r, t in ((I(x) + y, X + Y), (I(x) * y, X * Y), (I(x) - y, X - Y), (I(x) / abs(y), X / abs(Y)), (I(x).sq(), X * X)):
            bad += not (mp.mpf(float(r.lo)) <= t <= mp.mpf(float(r.hi)))
    for d in (5, 6, 37, 74, 75, 200):                                         # omega_d by the Gamma formula
        D = mp.mpf(d); w = (D - 1) ** 2 / D * (mp.gamma((D - 1) / 2) / mp.gamma(D / 2)) ** 2; r = omega(d)
        bad += not (mp.mpf(float(r.lo)) <= w <= mp.mpf(float(r.hi)))
    return bad
def hG_test(d, Q, zs):
    """h and G from the integral formula (quadrature with 30 digits) must lie in the stored enclosures"""
    mp.mp.dps = 30; D = mp.mpf(d); b = 1 / (D - 1); bad = 0
    om = (D - 1) ** 2 / D * (mp.gamma((D - 1) / 2) / mp.gamma(D / 2)) ** 2
    wf = lambda s: (s ** (1 + b) + (1 - s) ** (1 + b)) ** (1 - D)
    for z in zs:
        i = int(np.searchsorted(GRID, z)); zz = mp.mpf(float((GRID[i] + GRID[i + 1]) / 2)); a = 1 / (1 + mp.exp(zz)); c = 1 - a
        lcos = lambda x: 2 * mp.log(2 * mp.cosh(x / 2))
        F = lambda x: mp.exp(-D / 2 * (lcos(x) - lcos(zz))) * (om - wf(1 / (1 + mp.exp(x))))
        h = D / 2 * mp.quad(F, [zz, zz + mp.mpf(1) / 4, zz + 1, zz + 3, zz + 8, zz + 40])
        hp = D / (2 * a * c) * (om - wf(a) - (c - a) * h); S = a ** (1 + b) + c ** (1 + b); G = D * (c ** b - a ** b) / S * h - hp
        for n, x in (("h", h), ("G", G)): bad += not (mp.mpf(float(Q[n].lo[i])) <= x <= mp.mpf(float(Q[n].hi[i])))
    return bad

def main():
    t0 = time.time(); ds = [int(x) for x in sys.argv[1:]] or list(range(DMIN, DMAX + 1)); full = not sys.argv[1:]
    run = ds + ([DMAX + 1] if full else []); L, U, CL, CU, F = recursions(run); res = {}; rng = np.random.default_rng(7512); ok = {}
    print("recursions for h_d done, %.0f s" % (time.time() - t0), flush=True)
    for i, d in enumerate(ds):
        r = res[d] = check_dim(d, i, CL, CU, F[i])
        if d <= 8 or d % 8 == 0 or d >= 72 or not (r["okI"] and r["okII"]):
            print("  d=%d" % d, {k: (float("%.5g" % x) if isinstance(x, float) else x) for k, x in r.items()}, flush=True)
    name = "%d <= d <= %d" % (min(ds), max(ds))
    # claim 1: closed form of omega_d and S_d
    lo5 = []
    for d in range(5, 401):
        w = omega(d); W = omega_exact(d); lo5.append(W[0] and W[1])
    s5 = Sd(5); ok[1] = all(lo5) and 3.6 < s5.lo and True
    for d, (l, h) in S_PRINTED.items(): ok[1] = ok[1] and Fraction(l) < Fraction(float(Sd(d).lo)) and Fraction(float(Sd(d).hi)) < Fraction(h)
    print("CLAIM 1: %s  omega_d = 2 S_d^d/V_0 = ((d-1)^2/d)(Gamma((d-1)/2)/Gamma(d/2))^2 exactly for 5 <= d <= 400, printed values of S_d" % ("PASS" if ok[1] else "FAIL"))
    ok[2] = all(r["okI"] for r in res.values())
    print("CLAIM 2: %s  conditions (I0) and (I) hold for %s" % ("PASS" if ok[2] else "FAIL", name))
    ok[3] = all(r["okII"] for r in res.values())
    print("CLAIM 3: %s  condition (II) holds for %s (with claim 2 and proof.md: C_d = S_d)" % ("PASS" if ok[3] else "FAIL", name), flush=True)
    # claim 4: uniform part
    zg = np.concatenate([np.arange(1024) / 256.0, 4 + np.arange(36 * 64 + 1) / 64.0]); z = I(zg[:-1], zg[1:]); nb = 8; rs = []
    for i in range(nb):
        be = I(dn(i / nb / 75) if i else 0.0, up(up((i + 1) / nb / 75))); rs.append(uniform(be, z))
    tot = {k: (max if k in ("U0", "eta*d") else min)(float(r[k]) for r in rs) for k in rs[0]}
    print("  uniform part:", {k: float("%.4g" % x) for k, x in tot.items()})
    be = I(up(1.0 / 75)); A = (1.0 + 2.0 * be) / ((2.0 - 3.0 * be) * (1.0 - be * be)) / (2.0 - be / (1.0 - be * be)) * iexp(iv(UX1) * be)
    eps = A * be.sq(); const = float((A / (1.0 - eps)).hi)                    # 1-(1-eps)^{1/d} <= eps/(d (1-eps))
    ok[4] = min(tot[k] for k in ("U1", "U1x", "U1s", "U2c", "F1*d", "F2")) > 0 and tot["U0"] <= Y0 / 2 and const < 0.27
    print("CLAIM 4: %s  uniform conditions (U0)-(U2) for all d >= 75 on 0 <= z <= 40, and the constant %.4f < 0.27 (with proof.md: C_d >= (1-0.27/d^3) S_d)" % ("PASS" if ok[4] else "FAIL", const), flush=True)
    # claim 5: Clifford algebra on random jets
    ok[5] = True
    for d in ([5, 6, 7, 8, 9] if full else [x for x in ds if x < 10]):
        i = run.index(d); Q = dataset(d, i, CL, CU, F[i]); mid = lambda x: ((x.lo + x.hi) / 2)[:-1]
        e, r, l = jet_test(d, rng, ((GRID[:-1] + GRID[1:]) / 2, mid(Q["h"]), mid(Q["G"]), 0), 400)
        print("  jets d=%d: error %.1e, |R|/bound %.4f, min(Phi+eta) %.2e" % (d, e, r, l)); ok[5] = ok[5] and e < 1e-9 and r <= 1 + 1e-9 and l > 0
    print("CLAIM 5: %s  random jet test of Lemma 3 (gradient of P, divergence of B) and of Phi >= -eta with explicit Clifford matrices (floating point)" % ("PASS" if ok[5] else "FAIL"), flush=True)
    # claim 6: self-tests and negative controls
    if full:
        bad = self_test(rng) if mp else -1; hb = 0
        for d in (5, 20, 74): i = run.index(d); hb += hG_test(d, dataset(d, i, CL, CU, F[i]), [0.01, 0.3, 1.0, 2.9, 5.7, 9.0, 20.0]) if mp else 1
        n1 = check_dim(75, len(ds), CL, CU, F[-1]); n2 = check_dim(8, run.index(8), CL, CU, F[run.index(8)], noj=True)
        print("  enclosure tests: %s failures, h and G against quadrature: %s failures" % (bad, hb))
        print("  negative controls: d=75 condition (I) %s, d=8 without the new field j %s" % (("holds" if n1["okI"] else "fails"), ("holds" if n2["okI"] else "fails")))
        ok[6] = bad == 0 and hb == 0 and not n1["okI"] and not n2["okI"]
        print("CLAIM 6: %s  enclosures contain the 50 digit values, and the two wrong inputs are rejected" % ("PASS" if ok[6] else "FAIL"))
    print("time %.0f s" % (time.time() - t0)); sys.exit(0 if all(ok.values()) else 1)

def gam_half(two):
    """Gamma(two/2) = r pi^{e/2}, e in {0,1}"""
    r = Fraction(1)
    if two % 2 == 0:
        for k in range(1, two // 2): r *= k
        return r, 0
    for k in range((two - 1) // 2): r *= Fraction(2 * k + 1, 2)
    return r, 1
def omega_exact(d):
    """both closed forms of omega_d as (rational, power of sqrt(pi)); also the bounds 2-d/(d^2-1) <= omega <= 4(d-1)^2/(d(2d-3))"""
    g = gam_half; num = [g(d + 1), g(d - 1), g(d + 1)]; den = [g(d), g(2 * d)]
    r1 = Fraction(2 ** (d + 1) * (d - 1), 2 * d); e1 = -1
    for x, k in num: r1 *= x; e1 += k
    for x, k in den: r1 /= x; e1 -= k
    a, b = g(d - 1), g(d); r2 = Fraction((d - 1) ** 2, d) * (a[0] / b[0]) ** 2; e2 = 2 * (a[1] - b[1])
    w = omega(d); lo = I(2.0) - frac(Fraction(d, d * d - 1)); hi = frac(Fraction(4 * (d - 1) ** 2, d * (2 * d - 3)))
    return (r1, e1) == (r2, e2), bool(w.lo > lo.hi and w.hi < hi.lo)
def ilog(x):
    """log of a positive interval through log1p"""
    return ilog1p(x - 1.0)
def Sd(d):
    """S_d = (omega V_0/2)^{1/d}, V_0 = (d/2)^d |S^d|, |S^d| = 2 pi^{(d+1)/2}/Gamma((d+1)/2)"""
    r, e = gam_half(d + 1); p = d + 1 - e; assert p % 2 == 0
    v = frac(Fraction(d, 2) ** d / r) * omega(d)
    return iexp((ilog(v) + (p / 2) * ilog(PI)) / float(d))
S_PRINTED = {5: ("0", "100")}
if __name__ == "__main__":
    main()
E
python3 -I work/build.py; P=/TOOLS/python3
(cd out; for r in "5 14" "15 26" "27 38" "39 50" "51 62" "63 74"; do set -- $r; $P -I verify.py $(seq $1 $2) > ../work/v7_$1.log 2>&1 & done; wait); tail -qn 9 work/v7_5.log | cut -c1-260; grep -h -E "CLAIM [23]|Error|time" work/v7_*.log | cut -c1-120
cat > work/sd.py <<'E'
import sys; sys.path.insert(0,'out'); import verify as V
for d in (5,6,7,8,10,20,50,74,75,100): s=V.Sd(d); print(d,repr(float(s.lo)),repr(float(s.hi)))
E
$P work/sd.py; date -u
````

### TOOL RESULT  2026-12-28T07:22:46

````
Mon Dec 28 07:22:30 UTC 2026
  uniform part: {'U1': 1.975, 'U1x': 0.1907, 'U1s': 1.513e-16, 'U0': 0.1108, 'U2c': 0.4989, 'eta*d': 0.6028, 'F1*d': 0.0889, 'F2': 0.2969}
CLAIM 4: PASS  uniform conditions (U0)-(U2) for all d >= 75 on 0 <= z <= 40, and the constant 0.2662 < 0.27 (with proof.md: C_d >= (1-0.27/d^3) S_d)
  jets d=5: error 2.6e-14, |R|/bound 0.8004, min(Phi+eta) 1.41e-02
  jets d=6: error 2.6e-14, |R|/bound 0.8808, min(Phi+eta) 1.21e-02
  jets d=7: error 1.3e-14, |R|/bound 0.8677, min(Phi+eta) 1.03e-02
  jets d=8: error 3.7e-14, |R|/bound 0.8973, min(Phi+eta) 9.14e-03
  jets d=9: error 1.8e-14, |R|/bound 0.9049, min(Phi+eta) 8.78e-03
CLAIM 5: PASS  random jet test of Lemma 3 (gradient of P, divergence of B) and of Phi >= -eta with explicit Clifford matrices (floating point)
time 15 s
CLAIM 2: PASS  conditions (I0) and (I) hold for 15 <= d <= 26
CLAIM 3: PASS  condition (II) holds for 15 <= d <= 26 (with claim 2 and proof.md: C_d = S_d)
time 14 s
CLAIM 2: PASS  conditions (I0) and (I) hold for 27 <= d <= 38
CLAIM 3: PASS  condition (II) holds for 27 <= d <= 38 (with claim 2 and proof.md: C_d = S_d)
time 14 s
CLAIM 2: PASS  conditions (I0) and (I) hold for 39 <= d <= 50
CLAIM 3: PASS  condition (II) holds for 39 <= d <= 50 (with claim 2 and proof.md: C_d = S_d)
time 14 s
CLAIM 2: PASS  conditions (I0) and (I) hold for 5 <= d <= 14
CLAIM 3: PASS  condition (II) holds for 5 <= d <= 14 (with claim 2 and proof.md: C_d = S_d)
time 15 s
CLAIM 2: PASS  conditions (I0) and (I) hold for 51 <= d <= 62
CLAIM 3: PASS  condition (II) holds for 51 <= d <= 62 (with claim 2 and proof.md: C_d = S_d)
time 14 s
CLAIM 2: PASS  conditions (I0) and (I) hold for 63 <= d <= 74
CLAIM 3: PASS  condition (II) holds for 63 <= d <= 74 (with claim 2 and proof.md: C_d = S_d)
time 14 s
5 4.870790484380552 4.870790484380664
6 5.301061468602377 5.301061468602503
7 5.696087540621772 5.69608754062191
8 6.063812504312154 6.0638125043123035
10 6.736772193393146 6.736772193393319
20 9.39281373295464 9.39281373295491
50 14.71059041390546 14.710590413905951
74 17.857636621513695 17.8576366215143
75 17.976805049427128 17.976805049427732
100 20.73453184662648 20.734531846627217
Mon Dec 28 07:22:46 UTC 2026
````

## ASSISTANT  2026-12-28T07:23:55

All conditions pass, including the uniform part and the Clifford-algebra jet tests. I'm starting the full single-core run in the background and writing the proof while it runs.

### TOOL CALL Bash  2026-12-28T07:25:15

````
command:
cd /WORK; cat >> notes.md <<'E'
## 07:25 out/verify.py final form (built by work/build.py + work/tail.py): Theorem 1 exact 5..74 via (I) x1=.12 + (II) theta=1/2,K=.72d (73: +theta .7; 74: +theta .85). d=75 fails (I) at M=1+. Theorem 2 d>=75, .27/d^3. All claims pass. Next: write proof.md, README, summary.json. Then try rigid regime for d>=75.
E
python3 - <<'E'
s=open('work/tail.py').read()
s=s.replace('S_PRINTED = {5: ("0", "100")}','S_PRINTED = {5: ("4.87079048", "4.87079049"), 6: ("5.30106146", "5.30106147"), 7: ("5.69608754", "5.69608755"), 8: ("6.06381250", "6.06381251"),\n             10: ("6.73677219", "6.73677220"), 20: ("9.39281373", "9.39281374"), 74: ("17.85763662", "17.85763663")}')
s=s.replace('''    s5 = Sd(5); ok[1] = all(lo5) and 3.6 < s5.lo and True
''','''    ok[1] = all(lo5)
''')
open('work/tail.py','w').write(s)
# rebuild from the pre-tail version kept in the current file
t=open('out/verify.py').read(); i=t.index('def lower_form(Q, K, th, kj):'); open('out/verify.py','w').write(t[:i]+s)
E
cd out; (/usr/bin/time -v /TOOLS/python3 -I verify.py > check_output.txt 2> ../work/time.log; echo "exit $?" >> ../work/time.log) &
sleep 1; cat > proof.md <<'E'
# Proof

## 0. Setting and results

Let $d\ge 5$, $p=2d/(d+1)$, $q=2d/(d-1)$, $\nu=q-2=2/(d-1)$ and $b=1/(d-1)$. Put $c_j=-i\gamma_j$, so that $c_j^*=-c_j$,
$c_jc_k+c_kc_j=-2\delta_{jk}$ and $D=\sum_j c_j\partial_j$. Write $c(v)=\sum_j v_jc_j$ and let $\langle\cdot,\cdot\rangle$ be the real part of the
Hermitian product. $\mathcal X_d$ is the space of spinors $\psi\in L^q$ with $D\psi\in L^p$, and $C_d=\inf\|D\psi\|_p/\|\psi\|_q$. The scalar value is
$$S_d=d\Bigl(\frac{|S^{d-1}|}{q}\,\mathrm{Beta}\bigl(\tfrac{d-1}2,\tfrac{d+1}2\bigr)\Bigr)^{1/d}.$$

**Theorem 1.** For every integer $5\le d\le 74$ one has $C_d=S_d$. Equality holds for $\psi\ne0$ exactly for the spinors
$$\psi(x)=\frac{\eta}{(\sigma^q+|x-x_0|^q)^{(d-1)/2}}\quad\text{or}\quad \psi(x)=\frac{c(x-x_1)\eta}{(|x-x_1|^q+|\alpha x+\beta|^q)^{(d-1)/2}}$$
with $\eta\neq0$, $\sigma>0$, $x_0,x_1,\beta\in\mathbb R^d$, $\alpha\ge0$ and $\alpha x_1+\beta\ne0$.

**Theorem 2.** For every integer $d\ge 75$ one has $(1-0.27/d^3)\,S_d\le C_d\le S_d$.

The question of equality $C_d=S_d$ for $d\ge75$ stays open.

**What is computed.** Theorem 1 uses the conditions (I0), (I), (II) of Section 4. They are inequalities between explicit functions of one variable
$a\in(0,1/2]$, one set for each of the 70 dimensions. Theorem 2 uses the conditions (U0), (U1), (U2) of Section 6 in two variables. All of them are
checked by `verify.py` with outward rounded interval arithmetic. Everything else is proved here.

**What is taken from the literature.** We use the following results of J. Seo, *Sharp Dirac-Sobolev inequalities in low dimensions*, arXiv:2611.37607.
They are stated and proved there for every $d\ge3$. The numbers are those of that paper.

* (S1) Proposition 2.2 and Lemma 2.3. The infimum $C_d$ is attained. A minimizer, suitably scaled, is the first component of a pair $(U,V)$,
  $U,V\in\mathcal X_d$, $(U,V)\neq0$, with $DU=|V|^{\nu}V$ and $DV=|U|^{\nu}U$, and $I:=\int|U|^q=\int|V|^q=C_d^{\,d}$.
* (S2) Lemma 2.5. The spinor $(1+|x|^q)^{-(d-1)/2}\eta$ has quotient $S_d$. So $C_d\le S_d$.
* (S3) Lemma 4.2. $U,V\in C^{2,\alpha}_{loc}$. Hence $\Omega=\{\rho>0\}$ with $\rho^2=|U|^2+|V|^2$ is open.
* (S4) Lemma 4.4 (zero divergence), Lemma 4.5 (first order equations and the divergences of $B$ and $X$), Proposition 4.6 with inequality (4.7)
  (volume identity and Sobolev inequality), the Bessel bounds in the proof of Lemma 5.2. They are restated in Section 1.
* (S5) Proposition 6.1. If $T=0$ and $\Theta=0$ on $\Omega$ (notation of Section 1), then the first component $U$ is one of the spinors listed in Theorem 1,
  and all these spinors have quotient $S_d$.

By (S1) and (S2) Theorem 1 follows from: *every nontrivial solution pair satisfies $I\ge S_d^{\,d}$, with equality only if $T=\Theta=0$*.

## 1. Notation and known identities

On $\Omega$ put
$$a=\frac{|U|^2}{\rho^2},\quad c=1-a,\quad t=1-2a,\quad \lambda=\frac{|U|^q+|V|^q}{\rho^2},\quad d\mu=\lambda^d\,dx,\quad S(a)=a^{1+b}+c^{1+b},\quad w=S^{1-d},$$
$$\gamma=\frac{w'}{2dw}=\frac{c^b-a^b}{2S},\qquad u=\frac{c^b}{S}=1+2a\gamma,\qquad v=\frac{a^b}{S}=1-2c\gamma,\qquad e=t+4ac\gamma .$$
Then $1\le w\le2$ and $2I=\int_\Omega w\,d\mu$. The functions $w$ and $S$ are symmetric under $a\leftrightarrow c$, and $\gamma,t,e$ are odd. Let
$$H=\lambda^{-1/2}U/\rho,\quad J=\lambda^{-1/2}V/\rho,\quad |H|^2=a/\lambda,\quad |J|^2=c/\lambda,\quad \mathcal T_k\varphi=\partial_k\varphi+\tfrac1dc_kD\varphi,$$
$$T_H=\lambda^{-1}\sum_k|\mathcal T_kH|^2,\quad T_J=\lambda^{-1}\sum_k|\mathcal T_kJ|^2,\quad T=T_H+T_J,\quad B_j=\lambda\langle c_jJ,H\rangle,\quad y=\lambda^{-1}\nabla a,\quad X=y+\tfrac2dB,$$
$$P=ac-|B|^2,\qquad \Theta=|X|^2+\tfrac4{d^2}P,\qquad E_0=T-d(d-1)\gamma^2\Theta .$$
By Bessel's inequality $P\ge0$. Put $V_0=(d/2)^d|S^d|$, $M=\mu(\Omega)/V_0$ and $\omega=2S_d^{\,d}/V_0$. For an integrable $f$ write
$\langle f\rangle=\mu(\Omega)^{-1}\int_\Omega f\,d\mu$. For a vector field $Y$ write $\operatorname{div}_\mu Y=\lambda^{-d}\operatorname{div}(\lambda^{d-1}Y)$. Then
$$\frac{I}{S_d^{\,d}}=\frac{M\langle w\rangle}{\omega}.\tag{1.1}$$

Known facts (S4), with $M<\infty$, $T\in L^1(\mu)$ and $X,y\in L^2(\mu)$:

* (1.2) If $Y$ is a $C^1$ field on $\Omega$, $Y\in L^2(\mu)$ and $\operatorname{div}_\mu Y\in L^1(\mu)$, then $\int_\Omega\operatorname{div}_\mu Y\,d\mu=0$. The proof in the
  source integrates $\operatorname{div}$ of $\lambda^{d-1}Y$ times a compactly supported Lipschitz cut-off. The divergence theorem holds for Lipschitz fields, so
  (1.2) also holds when $Y$ is only locally Lipschitz.
* (1.3) $\operatorname{div}_\mu B=-e-2d\gamma\,y\cdot B$ and $\operatorname{div}_\mu X=2(cT_H-aT_J)-2d\gamma\,y\cdot X$. (These are (4.14) of the source after division by $w$.)
* (1.4) With $\xi=d\gamma\nabla a+\frac d2\lambda^{-1}\nabla\lambda$ one has $DH=-c(\xi)H+\lambda uJ$ and $DJ=-c(\xi)J+\lambda vH$.
  (This is (4.12) for $\Phi_1=\lambda^{d/2}H$, $\Phi_2=\lambda^{d/2}J$.)
* (1.5) $\langle E_0\rangle\le\frac{d-1}d\bigl(1-M^{-2/d}\bigr)$. (This is (4.17) with (4.7), divided by $\mu(\Omega)$.)
* (1.6) $T_H\ge k_H^2|X|^2$ and $T_J\ge k_J^2|X|^2$ with $k_H^2=\frac{d\,u^2}{4(d-1)a}$ and $k_J^2=\frac{d\,v^2}{4(d-1)c}$. Since $u^2/a+v^2/c=\frac1{ac}+4\gamma^2$,
  one gets $k_H^2+k_J^2=\frac d{4(d-1)}\bigl(\frac1{ac}+4\gamma^2\bigr)$.

The sets $\{U=0\}\cap\Omega$ and $\{V=0\}\cap\Omega$ have measure zero. Indeed $\nabla U=0$ almost everywhere on $\{U=0\}$, so $|V|^\nu V=DU=0$ almost everywhere there,
and then $\rho=0$. So pointwise inequalities are needed only for $0<a<1$.

**Lemma 1 (the constant $\omega$).** $\omega=\frac{(d-1)^2}{d}\Bigl(\frac{\Gamma((d-1)/2)}{\Gamma(d/2)}\Bigr)^2$, it is the mean of $w$ with weight $W/(ac)$, $W:=(ac)^{d/2}$, on $(0,1)$, and
$$2-\frac{d}{d^2-1}\le\omega\le\frac{4(d-1)^2}{d(2d-3)} .$$

*Proof.* From the definition of $S_d$ and $|S^{d-1}|=2\pi^{d/2}/\Gamma(d/2)$, $|S^d|=2\pi^{(d+1)/2}/\Gamma((d+1)/2)$ we get
$\omega=\frac{2^{d+1}(d-1)}{2d}\cdot\frac{\Gamma(\frac{d+1}2)\,\Gamma(\frac{d-1}2)\Gamma(\frac{d+1}2)}{\sqrt\pi\,\Gamma(\frac d2)\Gamma(d)}$. The duplication formula
$\Gamma(d)=2^{d-1}\pi^{-1/2}\Gamma(\frac d2)\Gamma(\frac{d+1}2)$ and $\Gamma(\frac{d+1}2)=\frac{d-1}2\Gamma(\frac{d-1}2)$ give the closed form. For the mean, substitute $r=a/c$.
Then $S=(1+r^{1+b})(1+r)^{-1-b}$, and since $(1+b)(d-1)=d$,
$$\int_0^1(ac)^{\frac d2-1}w\,da=\int_0^\infty r^{\frac d2-1}(1+r^{1+b})^{1-d}dr=\tfrac{d-1}d\mathrm{Beta}\bigl(\tfrac{d-1}2,\tfrac{d-1}2\bigr),$$
by $r^{1+b}=\tau$ and $\frac d2\cdot\frac{d-1}d=\frac{d-1}2$. Division by $\mathrm{Beta}(\frac d2,\frac d2)$ gives
$\frac{d-1}d\cdot\frac{\Gamma(\frac{d-1}2)^2}{\Gamma(d-1)}\cdot\frac{\Gamma(d)}{\Gamma(\frac d2)^2}=\omega$. The lower bound follows from Lemma 7 below and
$\int W/(ac)\,t^2da=\frac1{d+1}\int W/(ac)\,da$, because $2-(1+b)\frac1{d+1}=2-\frac d{d^2-1}$. For the upper bound let $R(y)=\frac{\Gamma(y+1)^2}{\Gamma(y+1/2)^2(y+1/4)}$. Then
$\frac{R(y+1)}{R(y)}=\frac{(y+1)^2(y+1/4)}{(y+1/2)^2(y+5/4)}<1$, since the numerator is $y^3+\frac94y^2+\frac32y+\frac14$ and the denominator is $y^3+\frac94y^2+\frac32y+\frac5{16}$.
Also $R(y)\to1$ as $y\to\infty$. So $R>1$ for $y\ge0$. With $y=\frac d2-1$ this reads $\Gamma(\frac d2)^2/\Gamma(\frac{d-1}2)^2\ge\frac{2d-3}4$, which gives the bound. $\square$

## 2. Three fields

**Lemma 2.** Let $h,k$ be locally Lipschitz functions on $[0,1]$ and $G_h=2d\gamma h-h'$. Then
$$\Bigl\langle -th-\tfrac2dac\,h'\Bigr\rangle=\Bigl\langle G_h\bigl(X\cdot B+\tfrac2dP\bigr)\Bigr\rangle,\qquad
\bigl\langle G_kX\cdot B\bigr\rangle=\Bigl\langle\tfrac d2\bigl(G_k|X|^2-2k(cT_H-aT_J)\bigr)\Bigr\rangle .$$

*Proof.* By (1.3), $\operatorname{div}_\mu(hB)=-eh-G_h\,y\cdot B$. Insert $y\cdot B=X\cdot B-\frac2d(ac-P)$ and $e=t+4ac\gamma$. The terms $4ac\gamma h$ cancel and
$\operatorname{div}_\mu(hB)=-th-\frac2dac\,h'-G_h(X\cdot B+\frac2dP)$. Also $\operatorname{div}_\mu(kX)=2k(cT_H-aT_J)-G_k\,y\cdot X$ and $y\cdot X=|X|^2-\frac2dX\cdot B$. The fields are bounded
or in $L^2(\mu)$ and their divergences are in $L^1(\mu)$. Apply (1.2). $\square$

**Lemma 3 (the new field).** Put $R_k=\lambda\bigl(\langle F_H,\mathcal T_kH\rangle+\langle F_J,\mathcal T_kJ\rangle\bigr)$ with $\beta_j=\langle c_jJ,H\rangle$,
$F_H=2|J|^2H-2\sum_j\beta_jc_jJ$ and $F_J=2|H|^2J+2\sum_j\beta_jc_jH$. Then
$$\lambda^{-1}\nabla P=R-4\gamma P\,y,\qquad |R|\le2\sqrt P\bigl(\sqrt{c\,T_H}+\sqrt{a\,T_J}\bigr).$$
Let $j=4\kappa\gamma|\gamma|$ with a constant $\kappa\ge0$, and $\mathcal D=j'-(2d+4)\gamma j$. Then
$$-\operatorname{div}_\mu(jPB)=e\,j\,P-j\,R\cdot B-P\,\mathcal D\bigl(X\cdot B-\tfrac2d|B|^2\bigr)\quad\text{and}\quad\langle\operatorname{div}_\mu(jPB)\rangle=0 .$$

*Proof.* Let $F=|H|^2|J|^2-|\beta|^2$, so $P=\lambda^2F$. Since $\langle c_jJ,H\rangle=-\langle J,c_jH\rangle$, we have $\partial_kF=\langle F_H,\partial_kH\rangle+\langle F_J,\partial_kJ\rangle$. Insert
$\partial_k=\mathcal T_k-\frac1dc_kD$ and (1.4). The terms with $\lambda u$ and $\lambda v$ vanish, because $\langle c_jJ,c_kJ\rangle=\delta_{jk}|J|^2$ gives
$\langle F_H,c_kJ\rangle=2|J|^2\beta_k-2|J|^2\beta_k=0$, and in the same way $\langle F_J,c_kH\rangle=-2|H|^2\beta_k+2|H|^2\beta_k=0$. The terms with $\xi$ are
$\frac1d\sum_l\xi_l\bigl(\langle F_H,c_kc_lH\rangle+\langle F_J,c_kc_lJ\rangle\bigr)$. We have $\langle H,c_kc_lH\rangle=-\delta_{kl}|H|^2$, and the same for $J$. Further
$\langle c_jJ,c_kc_lH\rangle=\langle c_lc_kc_jJ,H\rangle$ and $\langle c_jH,c_kc_lJ\rangle=-\langle c_jc_kc_lJ,H\rangle$. The Clifford relations give
$c_lc_kc_j+c_jc_kc_l=2(-\delta_{kl}c_j-\delta_{kj}c_l+\delta_{lj}c_k)$. So the bracket equals
$$-4\delta_{kl}|H|^2|J|^2-4\sum_j\beta_j(-\delta_{kl}\beta_j-\delta_{kj}\beta_l+\delta_{lj}\beta_k)=-4\delta_{kl}|H|^2|J|^2+4\delta_{kl}|\beta|^2=-4\delta_{kl}F .$$
Hence $\partial_kF=\langle F_H,\mathcal T_kH\rangle+\langle F_J,\mathcal T_kJ\rangle-\frac4dF\xi_k$. Since $\frac4d\xi=4\gamma\nabla a+2\lambda^{-1}\nabla\lambda$, the derivative of $\lambda^2$ in $P=\lambda^2F$ cancels and the first formula
follows. Moreover $|F_H|^2=4|J|^4|H|^2-8|J|^2|\beta|^2+4|J|^2|\beta|^2=4|J|^2F$ and $|F_J|^2=4|H|^2F$. With $|J|^2=c/\lambda$, $F=P/\lambda^2$ and $\sum_k|\mathcal T_kH|^2=\lambda T_H$ the bound on $R$
follows from the Cauchy-Schwarz and the triangle inequality.

For the divergence use (1.3): $\operatorname{div}_\mu(jPB)=jP(-e-2d\gamma y\cdot B)+j'P\,y\cdot B+jB\cdot(R-4\gamma Py)$, and $y\cdot B=X\cdot B-\frac2d|B|^2$.

Regularity. $P$ is $C^1$ on $\Omega$, and $j$ is $C^1$ on $(0,1)$ with $|j'|\le C(ac)^{b-1}$. (At $a=1/2$, $\gamma|\gamma|$ is $C^1$.) At a point $x_0\in\Omega$ with $a(x_0)=0$ we have $0\le P\le ac\le C|x-x_0|^2$ and, since $a=|U|^2/\rho^2$,
$|\nabla a|\le C\sqrt a$ nearby. So $|j'P\nabla a|\le Ca^{b+1/2}\to0$, and $jP$ is $C^1$ near $x_0$ with zero gradient there. The case $a=1$ is the same. So $jPB\in C^1(\Omega)$. The field is bounded. Its divergence is
in $L^1(\mu)$, since $ac|\mathcal D|$ is bounded, $P\le ac$, $R\cdot B\in L^2(\mu)$ and $X\in L^2(\mu)$. Apply (1.2). $\square$

## 3. The basic inequality

Let $h$ be the bounded solution on $[0,1]$ of
$$-th-\tfrac2dac\,h'=w-\omega,\qquad h(a)=\frac d{2W(a)}\int_0^a\frac{W(s)}{s(1-s)}\bigl(\omega-w(s)\bigr)ds .\tag{3.1}$$
By Lemma 1 it is odd under $a\leftrightarrow c$ and $h(1/2)=0$. By Lemma 4.7 of the source it is $C^1$ on $[0,1]$. Let $G=G_h$, which is even. For constants $K\ge0$, $\theta\in[0,1]$, $\kappa\ge0$ define
$$\Phi=KE_0+\theta\tfrac d2\bigl(G|X|^2-2h(cT_H-aT_J)\bigr)+(1-\theta)G\,X\cdot B+\tfrac2dG\,P-\operatorname{div}_\mu(jPB),\qquad j=4\kappa\gamma|\gamma| .$$

**Lemma 4.** If $\Phi\ge-\eta$ almost everywhere on $\Omega$ with a constant $\eta\ge0$, then
$$\langle w\rangle\ \ge\ \omega-\eta-K\tfrac{d-1}d\bigl(1-M^{-2/d}\bigr)+\langle\Phi+\eta\rangle .$$

*Proof.* Lemma 2 for $h$ gives $\langle w\rangle-\omega=\langle G(X\cdot B+\frac2dP)\rangle$. Replace the part $\theta\langle G\,X\cdot B\rangle$ by the second identity of Lemma 2 with $k=h$. Subtract $\langle\operatorname{div}_\mu(jPB)\rangle=0$.
So $\langle w\rangle-\omega=\langle\Phi\rangle-K\langle E_0\rangle$. Use (1.5). $\square$

**Lemma 5 (pointwise lower bound).** Put for $a\in(0,\frac12]$
$$L_H=K-\theta d\,c\,h,\quad L_J=K+\theta d\,a\,h,\quad C_T=Kd(d-1)\gamma^2-\theta\tfrac d2G .$$
Let $f,f'\in(0,1)$ and $q\in(0,1]$, with $q<1$ if $\theta<1$. Suppose that at $a$ the numbers $L_H$, $L_J$ and
$c_0=(1-f)L_Hk_H^2+(1-f')L_Jk_J^2-C_T$ are positive, and that, with $c_1=(1-q)c_0$ and $c_2=qc_0$,
$$\tfrac2dG-4K\tfrac{d-1}d\gamma^2+ej-\tfrac2dac|\mathcal D|-\frac{j^2c^2a}{fL_H}-\frac{j^2a^2c}{f'L_J}-\frac{(ac\mathcal D)^2}{16c_2}+\frac{(1-\theta)^2G^2}{4c_1}>0 .\tag{3.2}$$
Then $\Phi\ge-\eta$ at every point of $\Omega$ where $a$ takes this value or the value $1-a$, with $\eta=\frac{(1-\theta)^2G^2ac}{4c_1}$. (For $\theta=1$ the terms with $c_1$ are absent and $\eta=0$.) If $\theta=1$ and $\Phi=0$ at the
point, then $T=0$ and $\Theta=0$ there.

*Proof.* The exchange $(H,J)\to(-J,H)$, $a\leftrightarrow c$, keeps $B$ and $P$, and it changes $y,X$... see the remark below. So let $a\le\frac12$. Then $\gamma,j\ge0$. Put $\varpi=\sqrt P$, $p_1=\sqrt{T_H}$, $p_2=\sqrt{T_J}$, $x=|X|$. From $P+|B|^2=ac$ we get $|B|\le\sqrt{ac}$ and $\varpi|B|\le\frac{ac}2$.
By Lemma 3, $|jR\cdot B|\le2j\varpi\bigl(c\sqrt a\,p_1+a\sqrt c\,p_2\bigr)$, $|P\mathcal D\,X\cdot B|\le\frac{ac}2|\mathcal D|\varpi x$ and $\frac2dP|\mathcal D||B|^2\le\frac2dac|\mathcal D|\varpi^2$. Collecting terms,
$$\Phi\ge L_Hp_1^2+L_Jp_2^2-C_Tx^2+C\varpi^2-2jc\sqrt a\,\varpi p_1-2ja\sqrt c\,\varpi p_2-\tfrac{ac}2|\mathcal D|\varpi x-(1-\theta)|G|\,|B|\,x,$$
where $C=\frac2dG-4K\frac{d-1}d\gamma^2+ej-\frac2dac|\mathcal D|$. By (1.6), $L_Hp_1^2\ge(1-f)L_Hk_H^2x^2+fL_Hp_1^2$, and the same for $L_J$ with $f'$. Complete the squares: $fL_Hp_1^2-2jc\sqrt a\varpi p_1\ge-\frac{j^2c^2a}{fL_H}\varpi^2$,
$f'L_Jp_2^2-2ja\sqrt c\varpi p_2\ge-\frac{j^2a^2c}{f'L_J}\varpi^2$, $c_2x^2-\frac{ac}2|\mathcal D|\varpi x\ge-\frac{(ac\mathcal D)^2}{16c_2}\varpi^2$ and
$c_1x^2-(1-\theta)|G||B|x\ge-\frac{(1-\theta)^2G^2}{4c_1}(ac-\varpi^2)$. The sum is at least $-\eta$ plus the left side of (3.2) times $\varpi^2$. If $\theta=1$ and $\Phi=0$, then (3.2) forces $\varpi=0$, and then
$0\ge L_Hp_1^2+L_Jp_2^2-C_Tx^2\ge fL_Hp_1^2+f'L_Jp_2^2+c_0x^2$, so $p_1=p_2=x=0$. $\square$

SYMMETRY

## 4. The conditions and the proof of Theorem 1

Let $\kappa_*(M)=\dfrac{1-M^{-1}}{1-M^{-2/d}}$ for $M\ne1$ and $\kappa_*(1)=\frac d2$. This function is decreasing in $M>0$. Indeed, with $\tau=\log M$ and $\varepsilon=2/d<1$,
$\frac{d}{d\tau}\log\kappa_*=g(1)-g(\varepsilon)$ with $g(s)=\frac s{e^{s\tau}-1}=\frac1\tau\psi(s\tau)$, and $\psi(r)=\frac r{e^r-1}$ is decreasing on $\mathbb R$, so $g$ is decreasing in $s$ for $\tau>0$ and for $\tau<0$.

For each $d$ the program uses numbers $0<x_1<\dots<x_m$ and pairs $(\theta_i,K_i)$, namely
$(x,\theta,K/d)=(0.12,\,0.5,\,0.72)$ for $5\le d\le72$, the two steps $(0.06,0.7,0.816)$, $(0.12,0.5,0.72)$ for $d=73$, and $(0.025,0.85,0.888)$, $(0.12,0.5,0.72)$ for $d=74$. Let $s_0=\sup\gamma^2ac$ and $M_0=(1+4s_0)^{-d/2}$.

* **(I0)** $4d(d-2)\,s_0<1$.
* **(I)** For $\theta=1$, $\kappa=d-2$ and for both values $K=\frac{\omega d}{d-1}\kappa_*(M_0)$ and $K=\frac{\omega d}{d-1}\kappa_*(e^{x_1/d})$ the hypotheses of Lemma 5 hold for every $a\in(0,\frac12]$, with $f,f'$ that may depend on $a$ and $K$.
* **(II)** For each $i$, with $\theta=\theta_i$, $K=\kappa=K_i$, the hypotheses of Lemma 5 hold for every $a\in(0,\frac12]$ with $\eta\le\eta_i$, and
  $F_i(m)=\omega(1-m)-\eta_i-K_i\frac{d-1}d(1-m^{2/d})$ is positive at $m=e^{-x_i/d}$ and at $m=e^{-x_{i+1}/d}$, where $e^{x_{m+1}/d}$ is replaced by $\omega$ for the last $i$.

**Proposition 6 (computer assisted).** The conditions (I0), (I) and (II) hold for every $5\le d\le74$. (Section 5 and claims 2 and 3 of `verify.py`.)

**Proof of Theorem 1.** Let $(U,V)$ be a nontrivial solution pair.

*Step 0, $M\ge M_0$.* By (I0) and (1.6), $T\ge\frac d{4(d-1)}\bigl(\frac1{ac}+4\gamma^2\bigr)|X|^2\ge d(d-1)\gamma^2|X|^2$, because this is the same as $\frac1{ac}\ge4d(d-2)\gamma^2$. So $E_0\ge-4\frac{d-1}d\gamma^2P\ge-4\frac{d-1}ds_0$, since $P\le ac$. With (1.5),
$-4s_0\le1-M^{-2/d}$, which is $M\ge M_0$.

*Step 1, $M_0\le M\le e^{x_1/d}$.* Use $\theta=1$, $\kappa=d-2$ and $K=\frac{\omega d}{d-1}\kappa_*(M)$. For fixed $\theta$ and $\kappa$ the function $\Phi$ is affine in $K$ at every point, and $K$ lies between the two values of (I), as $\kappa_*$ is monotone. So $\Phi\ge0$, and at a point with $\Phi=0$ the
value at one of the two ends is $0$, so $T=\Theta=0$ there. By Lemma 4 with $\eta=0$ and $K\frac{d-1}d(1-M^{-2/d})=\omega(1-\frac1M)$ we get $\langle w\rangle\ge\frac\omega M+\langle\Phi\rangle$. By (1.1), $I/S_d^{\,d}\ge1+\frac M\omega\langle\Phi\rangle\ge1$. If $I=S_d^{\,d}$, then $\Phi=0$ and $T=\Theta=0$ almost
everywhere, and by continuity everywhere on $\Omega$.

*Step 2, $e^{x_i/d}\le M\le e^{x_{i+1}/d}$ (or $\le\omega$ for the last $i$).* By (II) and Lemma 4, $\langle w\rangle-\frac\omega M\ge F_i(1/M)$. The function $F_i$ is concave on $(0,\infty)$ since $m^{2/d}$ is concave. So it is positive between the two points of (II), and $I>S_d^{\,d}$.

*Step 3, $M>\omega$.* As $w\ge1$, $2I\ge\mu(\Omega)=MV_0>\omega V_0=2S_d^{\,d}$.

So $I\ge S_d^{\,d}$ always, with equality only if $T=\Theta=0$. By (S1), (S2) and (S5) Theorem 1 follows. $\square$
E
sleep 45; tail -5 check_output.txt | cut -c1-200
````

### TOOL RESULT  2026-12-28T07:26:01

````
d=16 {'I0': 0.61478, 'x0': -0.21994, 'I_hi': True, 'I_lo': True, 'eta*d': 0.056093, 'F*d': 0.013734, 'okI': True, 'okII': True}
  d=24 {'I0': 0.59686, 'x0': -0.21981, 'I_hi': True, 'I_lo': True, 'eta*d': 0.058236, 'F*d': 0.010665, 'okI': True, 'okII': True}
  d=32 {'I0': 0.58784, 'x0': -0.21977, 'I_hi': True, 'I_lo': True, 'eta*d': 0.059383, 'F*d': 0.0090736, 'okI': True, 'okII': True}
  d=40 {'I0': 0.58242, 'x0': -0.21975, 'I_hi': True, 'I_lo': True, 'eta*d': 0.060096, 'F*d': 0.0081005, 'okI': True, 'okII': True}
  d=48 {'I0': 0.5788, 'x0': -0.21974, 'I_hi': True, 'I_lo': True, 'eta*d': 0.060572, 'F*d': 0.0074538, 'okI': True, 'okII': True}
````

### TOOL CALL Bash  2026-12-28T07:27:19

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-7512 | tail -5; sleep 40; cut -c1-260 out/check_output.txt | tail -40; tail -25 work/time.log | grep -E "Elapsed|Maximum|exit|Error|error"
````

### TOOL CALL Bash  2026-12-28T07:27:20

````
command:
cd /WORK/out; wc -l verify.py; grep -n "^def \|^class " verify.py; python3 -c "import numpy,mpmath;print(numpy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-28T07:28:00

````
Mon Dec 28 07:27:19 UTC 2026
0 issue(s) name PC-7512
recursions for h_d done, 8 s
  d=5 {'I0': 0.73117, 'x0': -0.22204, 'I_hi': True, 'I_lo': True, 'eta*d': 0.045434, 'F*d': 0.0317, 'okI': True, 'okII': True}
  d=6 {'I0': 0.70308, 'x0': -0.22132, 'I_hi': True, 'I_lo': True, 'eta*d': 0.047654, 'F*d': 0.027524, 'okI': True, 'okII': True}
  d=7 {'I0': 0.68301, 'x0': -0.22089, 'I_hi': True, 'I_lo': True, 'eta*d': 0.049251, 'F*d': 0.0246, 'okI': True, 'okII': True}
  d=8 {'I0': 0.66793, 'x0': -0.22061, 'I_hi': True, 'I_lo': True, 'eta*d': 0.050366, 'F*d': 0.022529, 'okI': True, 'okII': True}
  d=16 {'I0': 0.61478, 'x0': -0.21994, 'I_hi': True, 'I_lo': True, 'eta*d': 0.056093, 'F*d': 0.013734, 'okI': True, 'okII': True}
  d=24 {'I0': 0.59686, 'x0': -0.21981, 'I_hi': True, 'I_lo': True, 'eta*d': 0.058236, 'F*d': 0.010665, 'okI': True, 'okII': True}
  d=32 {'I0': 0.58784, 'x0': -0.21977, 'I_hi': True, 'I_lo': True, 'eta*d': 0.059383, 'F*d': 0.0090736, 'okI': True, 'okII': True}
  d=40 {'I0': 0.58242, 'x0': -0.21975, 'I_hi': True, 'I_lo': True, 'eta*d': 0.060096, 'F*d': 0.0081005, 'okI': True, 'okII': True}
  d=48 {'I0': 0.5788, 'x0': -0.21974, 'I_hi': True, 'I_lo': True, 'eta*d': 0.060572, 'F*d': 0.0074538, 'okI': True, 'okII': True}
  d=56 {'I0': 0.5762, 'x0': -0.21973, 'I_hi': True, 'I_lo': True, 'eta*d': 0.060921, 'F*d': 0.0069831, 'okI': True, 'okII': True}
  d=64 {'I0': 0.57426, 'x0': -0.21973, 'I_hi': True, 'I_lo': True, 'eta*d': 0.061194, 'F*d': 0.0066202, 'okI': True, 'okII': True}
  d=72 {'I0': 0.57274, 'x0': -0.21972, 'I_hi': True, 'I_lo': True, 'eta*d': 0.061411, 'F*d': 0.0063332, 'okI': True, 'okII': True}
  d=73 {'I0': 0.57257, 'x0': -0.21972, 'I_hi': True, 'I_lo': True, 'eta*d': 0.061436, 'F*d': 0.0037519, 'okI': True, 'okII': True}
  d=74 {'I0': 0.57241, 'x0': -0.21972, 'I_hi': True, 'I_lo': True, 'eta*d': 0.061459, 'F*d': 0.001473, 'okI': True, 'okII': True}
CLAIM 1: PASS  omega_d = 2 S_d^d/V_0 = ((d-1)^2/d)(Gamma((d-1)/2)/Gamma(d/2))^2 exactly for 5 <= d <= 400, printed values of S_d
CLAIM 2: PASS  conditions (I0) and (I) hold for 5 <= d <= 74
CLAIM 3: PASS  condition (II) holds for 5 <= d <= 74 (with claim 2 and proof.md: C_d = S_d)
  uniform part: {'U1': 1.975, 'U1x': 0.1907, 'U1s': 1.513e-16, 'U0': 0.1108, 'U2c': 0.4989, 'eta*d': 0.6028, 'F1*d': 0.0889, 'F2': 0.2969}
CLAIM 4: PASS  uniform conditions (U0)-(U2) for all d >= 75 on 0 <= z <= 40, and the constant 0.2662 < 0.27 (with proof.md: C_d >= (1-0.27/d^3) S_d)
  jets d=5: error 2.6e-14, |R|/bound 0.8004, min(Phi+eta) 1.41e-02
  jets d=6: error 2.6e-14, |R|/bound 0.8808, min(Phi+eta) 1.21e-02
  jets d=7: error 1.3e-14, |R|/bound 0.8677, min(Phi+eta) 1.03e-02
  jets d=8: error 3.7e-14, |R|/bound 0.8973, min(Phi+eta) 9.14e-03
  jets d=9: error 1.8e-14, |R|/bound 0.9049, min(Phi+eta) 8.78e-03
CLAIM 5: PASS  random jet test of Lemma 3 (gradient of P, divergence of B) and of Phi >= -eta with explicit Clifford matrices (floating point)
  enclosure tests: -1 failures, h and G against quadrature: 3 failures
  negative controls: d=75 condition (I) fails, d=8 without the new field j fails
CLAIM 6: FAIL  enclosures contain the 50 digit values, and the two wrong inputs are rejected
time 68 s
Command exited with non-zero status 1
	Elapsed (wall clock) time (h:mm:ss or m:ss): 1:08.55
	Maximum resident set size (kbytes): 754112
exit 1
````

### TOOL RESULT  2026-12-28T07:28:00

````
486 verify.py
20:def dn(x): return np.nextafter(x, -INF)
21:def up(x): return np.nextafter(x, INF)
22:class I:
46:def iv(x): return x if isinstance(x, I) else I(x)
47:def frac(q):
51:def widen(lo, hi): return I(lo - np.abs(lo) * REL - 1e-320, hi + np.abs(hi) * REL + 1e-320)
52:def iexp(x): r = widen(np.exp(x.lo), np.exp(x.hi)); return I(np.maximum(r.lo, 0.0), r.hi)
53:def iexpm1(x): return widen(np.expm1(x.lo), np.expm1(x.hi))
54:def ilog1p(x): return widen(np.log1p(x.lo), np.log1p(x.hi))
55:def meet(x, y):
57:def pos(x): return I(np.maximum(x.lo, 0.0), x.hi)
61:def omega(d):
86:class Fun:
107:def recursions(ds):
187:def dataset(d, idx, CL, CU, Fc):
220:def lower_form(Q, K, th, kj):
244:def steps(d):
250:def kappa(x, d):
255:def check_dim(d, idx, CL, CU, Fc, noj=False):
277:def phi1(y):
282:def uniform(be, z):
323:def clifford(d):
334:def ip(x, y): return float(np.real(np.vdot(x, y)))
335:def jet_test(d, rng, Qd, trials):
380:def self_test(rng):
396:def hG_test(d, Q, zs):
410:def main():
458:def gam_half(two):
466:def omega_exact(d):
475:def ilog(x):
478:def Sd(d):
2.3.4 1.4.1
````

### TOOL CALL Bash  2026-12-28T07:28:02

````
command:
cd /WORK/out; sed -n 277,322p verify.py; sed -n 380,484p verify.py
````

### TOOL RESULT  2026-12-28T07:28:02

````
def phi1(y):
    """(1-e^{-y})/y, decreasing on y >= 0"""
    def p(x): return np.where(x < 1e-9, 1.0, -np.expm1(-x) / np.maximum(x, 1e-300))
    return I(p(y.hi) - 2e-9, p(y.lo) + 1e-14)
Y0 = 0.2316; UX1 = 0.7; UZ1, UZ2, USIG = 1.4, 3.2, 0.16
def uniform(be, z):
    """checks conditions (U0), (U1), (U2) of proof.md on cells z (interval array) and beta (interval)"""
    f, fJ = 0.02, 0.03; b = be / (1.0 - be); a = 1.0 / (1.0 + iexp(z)); c = 1.0 / (1.0 + iexp(-z)); ac = a * c
    lc = ilog1p(iexp(-z)); la = lc + z; cb = iexp(-(b * lc)); ab = iexp(-(b * la)); S = a * ab + c * cb
    S1 = a * la * phi1(b * la) + c * lc * phi1(b * lc); y = b * S1           # S = 1 - b S1
    H = S1 * I(np.ones_like(y.lo), up(1.0 / dn(1.0 - y.hi)))                 # log w = -log(1-y)/b
    g = cb * z * phi1(b * z) / (2.0 * (1.0 - be) * S); gam = be * g; g2 = g.sq()
    t = pos(1.0 - 2.0 * a); th = 1.0 / (1.0 - be * be); e = t + 4.0 * ac * gam; e = I(e.lo, np.minimum(e.hi, 1.0))
    s = lambda x: USIG * np.clip((x - UZ1) / (UZ2 - UZ1), 0, 1)
    sig = I(np.where(z.hi <= UZ1, 0, s(z.lo) - 1e-15), np.where(z.hi <= UZ1, 0, s(z.hi) + 1e-15))
    act = (z.hi > UZ1) & (z.lo < UZ2); sz = I(np.zeros_like(z.lo), np.where(act, up(USIG / (UZ2 - UZ1) + 1e-15), 0.0))
    Gh = th * (2.0 * g * t + 2.0); k = th * t - sig; lam = 2.0 * g * sig + sz / ac; Gk = Gh - lam
    om = I((2.0 - be / (1.0 - be * be)).lo, (4.0 * (1.0 - be).sq() / (2.0 - 3.0 * be)).hi)
    al = (1.0 - be) / om; Nw = al
    dal = I(((1.0 - 2.0 * be * be) / (2.0 * (2.0 - be - 2.0 * be * be))).lo, (1.0 / (4.0 * (1.0 - be))).hi)
    u = 1.0 + 2.0 * a * gam; v = 1.0 - 2.0 * c * gam; q4 = 4.0 * (1.0 - be)
    G1 = 2.0 * (1.0 + b) * be * g2 * ac - (cb * a + ab * c) / (2.0 * (1.0 - be) * S)
    acD = be * (4.0 * g * G1 - (4.0 + 8.0 * be) * g * g2 * ac); aD = I(np.maximum(np.abs(acD.lo), np.abs(acD.hi)))
    slack = pos(iexpm1(H)) + b - 4.0 * (1.0 + b) * ac                        # w - 2 + (1+b) t^2
    res = {}; m = []
    for kp in (I(UX1 / 4 * (1 - 1e-15), UX1 / 4 * (1 + 1e-15)), I(-Y0 / 4 * np.exp(Y0 / 75) * (1 + 1e-14))):
        rest = be * (dal * c * k - kp) - 0.5 * be * be * th * c * t
        lH = 0.5 * a * (3.0 - 2.0 * a) + 0.5 * c * sig + rest; lJ = 0.5 - be * kp + al * a * k
        CT = (0.5 - be * kp) * (1.0 - be) * g2 - 0.5 * al * Gk
        cx = (1.0 - iv(f)) * (0.5 * (3.0 - 2.0 * a) + 0.5 * c * sig / a + rest / a) * u.sq() / q4 + (1.0 - iv(fJ)) * lJ * v.sq() / (q4 * c) - CT
        ok = (lH.lo > 0) & (cx.lo > 0) & (lJ.lo > 0)
        l1, l2, cc = (I(np.where(ok, x.lo, 1.0)) for x in (lH, lJ, cx)); g4 = g2.sq()
        CP = 2.0 * g2 * (e - (1.0 - 2.0 * be * kp) * (1.0 - be)) + 2.0 * al * Gh - 2.0 * aD
        CP = CP - 4.0 * be.sq() * g4 * c.sq() * a / (iv(f) * l1) - 4.0 * be.sq() * g4 * a.sq() * c / (iv(fJ) * l2) - aD.sq() / (8.0 * cc)
        act2 = z.hi > UZ1; lin = slack - Nw * lam.sq() * ac * be / (2.0 * cc)
        m += [np.where(ok, CP.lo, -INF).min(), cx.lo.min(), np.where(act2, lin.lo, INF).min()]
    res["U1"] = min(m[0], m[3]); res["U1x"] = min(m[1], m[4]); res["U1s"] = min(m[2], m[5])
    res["U0"] = float((g2 * ac).hi.max())                                     # sup g^2 a c
    c0 = 0.5 * ((1.0 / ac + 4.0 * gam.sq()) / q4 - (1.0 - be) * g2); pp = g2 - Gh; res["U2c"] = c0.lo.min()
    eta = float((Gh.sq() * ac / (4.0 * I(np.maximum(c0.lo, 1e-9))) + 2.0 * ac * I(np.maximum(pp.lo, 0), np.maximum(pp.hi, 0))).hi.max())
    omt = 2.0 - be / (1.0 - be * be); x1 = iv(UX1); A = be * (1.0 + 2.0 * be - 4.0 * be.sq()) / ((2.0 - 3.0 * be) * (1.0 - be * be))
    res["eta*d"] = eta; res["F1*d"] = float((x1 * (omt - (1.0 - be)) - A - 0.5 * om * x1.sq() * be - eta).lo)
    res["F2"] = float((omt - 1.0 - be * eta - (1.0 - be) * ilog1p(om - 1.0)).lo)
    return res

# ---------------------------------------------------------------- algebra of Lemma 3 and Lemma 6 with explicit Clifford matrices
def self_test(rng):
    """every elementary enclosure and the enclosures of h and G against mpmath wit
[... 7855 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:28:03

````
command:
cd /WORK/out; sed -n 1,276p verify.py
````

### TOOL RESULT  2026-12-28T07:28:03

````
#!/usr/bin/env python3
"""Checker for the sharp free Dirac-Sobolev inequality in dimensions d >= 5.
   Theorem 1: C_d = S_d for 5 <= d <= 74.    Theorem 2: (1 - 0.27/d^3) S_d <= C_d <= S_d for d >= 75.
Run: python3 -I verify.py            (numpy, and mpmath for the self-tests of the enclosures)
The pointwise conditions of proof.md are checked with outward rounded interval arithmetic on cells that cover
all amplitudes a in (0,1/2].  With arguments (python3 -I verify.py 5 6 7) only the listed dimensions are run."""
import sys, time
from fractions import Fraction
from math import comb
import numpy as np
try:
    import mpmath as mp
except ImportError:
    mp = None
np.seterr(all="ignore")
DMIN, DMAX = 5, 74
INF = np.inf

# ---------------------------------------------------------------- interval arithmetic (numpy arrays lo, hi)
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)
class I:
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __neg__(s): return I(-s.hi, -s.lo)
    def __add__(s, o): o = iv(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o)
        p = [s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi]
        p = [np.where(np.isnan(q), 0.0, q) for q in p]          # 0*inf = 0 for bounds
        return I(dn(np.minimum.reduce(p)), up(np.maximum.reduce(p)))
    __rmul__ = __mul__
    def inv(s):                                                 # only for intervals inside [0, inf]
        assert np.all(s.lo >= 0)
        return I(dn(1.0 / s.hi), up(1.0 / s.lo))
    def __truediv__(s, o): return s * iv(o).inv()
    def __rtruediv__(s, o): return iv(o) * s.inv()
    def sq(s):
        m = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.minimum(np.abs(s.lo), np.abs(s.hi)))
        M = np.maximum(np.abs(s.lo), np.abs(s.hi))
        return I(np.maximum(dn(m * m), 0.0), up(M * M))
def iv(x): return x if isinstance(x, I) else I(x)
def frac(q):
    q = Fraction(q); f = q.numerator / q.denominator
    return I(f) if Fraction(f) == q else I(dn(f), up(f))
REL = 4e-15                                                     # allowance for numpy elementary functions
def widen(lo, hi): return I(lo - np.abs(lo) * REL - 1e-320, hi + np.abs(hi) * REL + 1e-320)
def iexp(x): r = widen(np.exp(x.lo), np.exp(x.hi)); return I(np.maximum(r.lo, 0.0), r.hi)
def iexpm1(x): return widen(np.expm1(x.lo), np.expm1(x.hi))
def ilog1p(x): return widen(np.log1p(x.lo), np.log1p(x.hi))
def meet(x, y):
    r = I(np.maximum(x.lo, y.lo), np.minimum(x.hi, y.hi)); assert np.all(r.lo <= r.hi); return r
def pos(x): return I(np.maximum(x.lo, 0.0), x.hi)

# ---------------------------------------------------------------- constants
PI = I(3.141592653589793, up(np.float64(3.141592653589793)))
def omega(d):
    """omega_d = 2 S_d^d / V_0 = 2^{d+1} |S^{d-1}| B((d-1)/2,(d+1)/2) / (q |S^d|), q=2d/(d-1).
    With Gamma(n)=(n-1)!, Gamma(n+1/2)=(2n)! sqrt(pi)/(4^n n!) this is a rational times a power of pi."""
    def G(two):                                                 # Gamma(two/2) = r * pi^(e/2)
        if two % 2 == 0:
            r = Fraction(1)
            for k in range(1, two // 2): r *= k
            return r, 0
        n = (two - 1) // 2; r = Fraction(1)
        for k in range(n): r *= Fraction(2 * k + 1, 2)
        return r, 1
    num = [G(d + 1), G(d - 1), G(d + 1)]; den = [G(d), G(2 * d)]
    r = Fraction(2 ** (d + 1) * (d - 1), 2 * d); e = -1         # 1/sqrt(pi)
    for x, k in num: r *= x; e += k
    for x, k in den: r /= x; e -= k
    assert e % 2 == 0
    e //= 2; v = frac(r)
    for _ in range(abs(e)): v = v * PI if e > 0 else v / PI
    return v

# ---------------------------------------------------------------- grid in z = log((1-a)/a)
ZMAX = 600.0
GRID = np.concatenate([np.aran
[... 14176 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:30:07

````
command:
cd /WORK; wc notes.md; grep -n -i "current\|dead\|variation\|stress\|cubic\|tensor" notes.md | cut -c1-300 | head -40; grep -n -i "stress\|second var" notes_statement.md notes_plan.md notes_literature.md | cut -c1-300 | head -20
````

### TOOL RESULT  2026-12-28T07:30:07

````
48  842 5975 notes.md
16:- New closed quadratic field: q(a)[(X.B)X-|X|^2B/2] (div X and dX=(2/d)dB are first order). Gives +q t/2|X|^2 but cubic terms need sup T <= c. No sup bound known.
44:## NEW IDEA for d>=65: minimizer => second variation>=0. Test phi=kap(a)U with kap=dilation generator kap=(d-1)/2-d c u: Q(phi) quadratic in jets, zero on extremals.
45:- 07:20 SECOND VARIATION ROUTE CLOSED: zero order density vanishes identically (dh=0), dk<0, X^2 gain negative for every z (work/sv.py). Q>=0 is automatic, no new info.
notes_statement.md:64:- AIM manuscript 911 (dl/aim/aim911.txt): radial two-channel sharp bound (Thm 1.1), second variation >= 0 (Thm 2.1). Skimmed by search.
notes_plan.md:43:nonnegative second variation at the scalar spinor and a sharp radial two-channel result (AIM manuscript 911, Theorems 1.1 and 2.1).
notes_literature.md:34:- AIM manuscript 911 (dl/aim/aim911.txt, matching lines). Theorem 1.1 is a restricted two-channel radial class. Theorem 2.1 is nonnegative second variation.
````

### TOOL CALL Bash  2026-12-28T07:30:08

````
command:
cd /WORK; sed -i 's/ifelse//' /dev/null 2>/dev/null; python3 -c "import mpmath,sys;print(sys.version)"; (cd out; /usr/bin/time -v python3 -I verify.py > check_output.txt 2> ../work/time.log; echo "exit $?"; tail -5 check_output.txt | cut -c1-200)
````

### TOOL RESULT  2026-12-28T07:31:15

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
exit 0
CLAIM 5: PASS  random jet test of Lemma 3 (gradient of P, divergence of B) and of Phi >= -eta with explicit Clifford matrices (floating point)
  enclosure tests: 0 failures, h and G against quadrature: 0 failures
  negative controls: d=75 condition (I) fails, d=8 without the new field j fails
CLAIM 6: PASS  enclosures contain the 50 digit values, and the two wrong inputs are rejected
time 67 s
````

### TOOL CALL Bash  2026-12-28T07:35:53

````
command:
cd /WORK; cat >> notes.md <<'E'
## 07:45 full checker: 6 PASS, exit 0, 67 s with system python3 (other-env has no mpmath).
Stress tensor idea for d>=75: sigma_jk=sym(<H,c_j T_kJ>-<T_kH,c_jJ>)/2 is conserved, sigma(B,B)=-X.B/4+B.(R^H-R^J)/4, sigma:N=(|sym r|^2-|sym p|^2)/2.
Identity equals the kX identity with k=-wf on radial jets with P=0, so no gain on the bad jets. DEAD END. Local identities cannot see regularity at the centre.
E
python3 - <<'E'
p='out/proof.md'; s=open(p).read()
s=s.replace("""*Proof.* The exchange $(H,J)\\to(-J,H)$, $a\\leftrightarrow c$, keeps $B$ and $P$, and it changes $y,X$... see the remark below. So let $a\\le\\frac12$.""",
"""*Proof.* The system is symmetric under the exchange of $U$ and $V$. The exchange maps $a\\to c$, $H\\leftrightarrow J$, $T_H\\leftrightarrow T_J$, $B\\to-B$, $y\\to-y$, $X\\to-X$, and it keeps $\\lambda$, $P$ and $R$. Since $h,\\gamma,j$ are odd and $G$ is even, $\\Phi$ keeps its value.
So let $a\\le\\frac12$.""")
s=s.replace("\nSYMMETRY\n","")
s=s.replace("**Lemma 5 (pointwise lower bound).** Put","**Lemma 5 (pointwise lower bound).** Let $0<a<1$. Put")
s+=r'''
## 5. How the conditions of Section 4 are verified

Use the variable $z=\log(c/a)\in[0,\infty)$ for $a\in(0,\frac12]$. Then $a_z=-ac$, $(\log W)_z=-\frac d2t$, $w_z=-2d\gamma ac\,w$, $S$ increases and $w$ decreases in $z$. The program covers $[0,600]$ by cells with dyadic end points and treats $z\ge600$ as one last box. On each
cell all functions of $a$ are enclosed by intervals. For $S$ and $w$ the values at the two end points are used (monotonicity). In Lemma 5 the numbers $f,f',q$ are taken from a finite list, separately for each cell.

**Lemma 6 (formulas for $h$ and $G$).** With $r(z,\zeta)=W(\zeta)/W(z)$ and integrals over $\zeta\in(z,\infty)$ put
$$A_1=\int ra,\quad W_1=\int r(w-1),\quad A_2=\int r\bigl[\tfrac d2(t(\zeta)-t(z))a+ac\bigr],\quad W_2=\int r\bigl[\tfrac d2(t(\zeta)-t(z))(w-1)+2d\gamma acw\bigr],$$
where $a,c,w,\gamma$ inside the integrals are taken at $\zeta$. Then
$$h=\tfrac d2\int r(\omega-w)=(\omega-1)(1+dA_1)-\tfrac d2W_1,\qquad G=2d\gamma h+\frac{\frac d2W_2-(\omega-1)dA_2}{ac},$$
$$h'=\frac d{2ac}(\omega-w-th),\qquad G_z=-2d(ac\gamma')h-2d\gamma\,ac\,h'+\tfrac d2\bigl(2h-(1+\tfrac2d)th'-2d\gamma w\bigr),$$
$$ac\gamma'=-\frac b2\cdot\frac{c^ba+a^bc}{S}+2(1+b)\gamma^2ac .$$

*Proof.* The first formula is (3.1) with $da=-ac\,dz$. Since $\frac d2\int rt=1$ and $1=t+2a$, we get $\frac d2\int r=1+dA_1$. Write $\zeta=z+\tau$ and differentiate under the integral. As $\partial_z\log r(z,z+\tau)=-\frac d2(t(z+\tau)-t(z))$, we get $A_2=-\partial_zA_1$ and
$W_2=-\partial_zW_1$. With $-h'=h_z/(ac)$ the formula for $G$ follows. The next one is (3.1). Its derivative gives $ac\,h''=\frac d2(2h-(1+\frac2d)th'-w')$ with $w'=2d\gamma w$, and $G_z=-acG'$. The last one follows from $(c^b-a^b)'=-b(c^{b-1}+a^{b-1})$ and $S'=-2(1+b)\gamma S$. $\square$

*Recursions.* From $z_{i+1}$ to $z_i$ each integral is the cell part plus the factor $E_i=W(z_{i+1})/W(z_i)$ times the value at $z_{i+1}$. For $A_2$ and $W_2$ one adds $E_i\frac d2(t(z_{i+1})-t(z_i))$ times $A_1(z_{i+1})$ or $W_1(z_{i+1})$. The factor is computed from the exact formula
$E_i=\exp\bigl(-\frac d2[z_{i+1}-z_i+2\log(1+e^{-z_{i+1}})-2\log(1+e^{-z_i})]\bigr)$. The integral of $r$ over a cell of length $s$ lies between $(1-e^{-k_1s})/k_1$ and $(1-e^{-k_0s})/k_0$, where $k_0\le\frac d2t\le k_1$ on the cell. Inside a cell a value is between the bounds at the two ends, since with constant slope and constant
integrand it is a convex combination of the end value and the quotient of integrand and slope. The function $h$ is computed three times: by the first formula, by the backward recursion for $\int r(\omega-w)$, and for $z\le3$ by the forward recursion from $h(z=0)=0$. The intersection is used. In the last two the integral over a cell is
(mean of $f=\frac d2(\omega-w)$) times (integral of the weight $r$), with an error at most $\frac s4\operatorname{osc}(r)\operatorname{osc}(f)$ (Grüss inequality). The mean of $f$ is $\frac12(f(z_i)+f(z_{i+1}))$ with an error at most $\frac{s^2}{12}\sup|f_{zz}|\le\frac{s^2d}8$ by Lemma 7. The function $G$ is also computed three
times: by the formula of Lemma 6, by $2d\gamma h-h'$, and by the mean value form $G(z)\in G(z_i)+[0,s]\cdot G_z(\text{cell})$.

**Lemma 7.** For $d\ge5$ and $z\ge0$ one has $|w_{zz}|\le3$.

*Proof.* Put $g=d\gamma$. Then $w_{zz}=2w\,[\,2(gac)^2+g\,t\,ac-g_z\,ac\,]$. Here $c^b-a^b\le bz\,c^b$, $c^b\le1$ and $S\ge2^{-b}$ give $\gamma\le\frac b22^bz\le0.149z$ and $g\le\frac{db}22^bz\le0.744z$. By Lemma 6, $g_z=\frac{db}2\cdot\frac{c^ba+a^bc}S-2(1+b)\gamma g\,ac$, and $c^ba+a^bc\le S$, so
$-0.28z^2ac\le g_z\le0.625$. From $ac=\frac1{4\cosh^2(z/2)}\le\frac1{4+z^2}$ we get $z\,ac\le\frac14$. So the bracket is at most $2\cdot0.0346+0.186+0.0175<0.28$ and at least $-0.16$. With $w\le2$, $|w_{zz}|\le1.12$. $\square$

**Lemma 8 (the last box).** Let $5\le d\le75$, $z\ge Z=600$ and $\epsilon=10^{-12}$. With $n=\frac d2+1$ one has $A_1=\frac an(1\pm\epsilon)$, $\frac{A_2}{ac}=\frac1n(1\pm\epsilon)$, $0\le W_1\le\frac{da}n(1+\epsilon)$, $\frac{2d\gamma(Z)}n(1-\epsilon)\le\frac{W_2}{ac}\le\frac dn(1+\epsilon)$, $\gamma(Z)\le\gamma\le\frac12(1+\epsilon)$,
$1\le u\le1+\epsilon$, $0\le v\le a(Z)^b(1+\epsilon)$, $1-\epsilon\le e\le1$, $0\le w-1\le2da$ and $-\frac b2a(Z)^b(1+\epsilon)\le ac\gamma'\le\epsilon$.

*Proof.* Here $a\le e^{-600}<10^{-260}$. We have $r=e^{-\frac d2\tau}\bigl(\frac{1+e^{-z}}{1+e^{-\zeta}}\bigr)^d$ and $a(\zeta)=a(z)e^{-\tau}\frac{1+e^{-z}}{1+e^{-\zeta}}$ with $\tau=\zeta-z$, and all these quotients lie in $[1,1+10^{-250}]$ also after the power $d$. This gives $A_1$. In $A_2$ and $W_2$ the terms with
$t(\zeta)-t(z)\le2a(z)$ have a relative size below $10^{-250}$. From $S\ge c^{1+b}$ we get $w\le c^{-d}$ and $w-1\le da(1+\epsilon)$. This gives $W_1$. From $c^{1+b}\le S\le c^b$ we get $1\le u\le1/c$, $v\le(a/c)^b/c$ and $\gamma\le u/2$. Moreover $\gamma_z=-ac\gamma'\ge\frac b2a^bc-2(1+b)\gamma^2a>0$, since
$a^{1-b}\le e^{-450}$. So $\gamma\ge\gamma(Z)$, and the integrand $2d\gamma acw$ of $W_2$ is between $2d\gamma(Z)ac$ and $d\,ac(1+\epsilon)$. The bounds for $e=cu-av$ and $ac\gamma'$ follow from the same estimates. $\square$

*Rounding.* Every interval operation is rounded outward by one unit in the last place. For $\exp$, $\operatorname{expm1}$ and $\operatorname{log1p}$ of numpy a relative allowance $4\cdot10^{-15}$ (about 18 units in the last place) is added. The recursions use plain floating point numbers with the factors $1\pm3\cdot10^{-15}$ in each of the few products and,
in the recursions for $h$, an additional allowance $10^{-15}(1+|h|)$ per step and $10^{-14}\frac d2$ on $f$. These exceed the rounding errors of the at most ten operations involved, each at most $1.2\cdot10^{-16}$ relative. The accuracy of the three elementary functions is an assumption on the library. Claim 6 tests it at random and extreme arguments with 50 digits.

*Monotone parameters.* Condition (I) is tested at an upper bound of the larger value and at a lower bound of the smaller value of $K$, so the tested interval contains all values needed in Step 1. In (II) the number $\eta_i$ is the largest value over all cells.

The verified margins are printed by the program. For $d=75$ condition (I) fails at the lower value of $K$. This is a limit of the method: on radial jets with $P=0$ the form $\Phi$ then takes negative values for $z$ slightly larger than $4.5$. It says nothing about $C_{75}$.

## 6. Proof of Theorem 2

Let $d\ge75$, $\beta=1/d\in(0,\frac1{75}]$, $g=d\gamma$, $\theta_h=\frac1{1-\beta^2}$ and $\tilde\omega=2-\frac d{d^2-1}$.

**Lemma 9.** For $0<b<1$ and $0\le a\le1$ one has $s:=w-2+(1+b)t^2\ge0$.

*Proof.* By symmetry let $0\le t\le1$. Then $2-(1+b)t^2\ge1-b>0$. Put $L(t)=\log w-\log(2-(1+b)t^2)$. As $\log w=-\frac1b\log S$ and $S_t=\frac{1+b}2(c^b-a^b)$, the sign of $L_t$ is that of $4btS-(c^b-a^b)(2-(1+b)t^2)$. Multiply by $2^{1+b}$ and insert $c=\frac{1+t}2$, $a=\frac{1-t}2$. The result is
$$4bt\bigl[(1+t)^{1+b}+(1-t)^{1+b}\bigr]-2\bigl(2-(1+b)t^2\bigr)\bigl[(1+t)^b-(1-t)^b\bigr]=\sum_{n\ge2\text{ even}}\frac{4\binom b{n-1}}{n+1}\bigl[(3+b)(1+2b)-(1-b)n\bigr]t^{n+1}.$$
(The coefficient of $t$ is $8b-8b=0$. For even $n\ge2$ use $\binom{1+b}n=\frac{1+b}n\binom b{n-1}$ and $\binom b{n+1}=\frac{(n-1-b)(n-b)}{n(n+1)}\binom b{n-1}$.) For even $n\ge2$ the number $\binom b{n-1}$ is positive. The bracket is positive for $n=2$, it decreases in $n$ and it is negative for large $n$. So the coefficients change sign
exactly once, from plus to minus. Division by the power of $t$ at the last positive coefficient gives a strictly decreasing function. So $L$ first increases and then may decrease on $(0,1)$. Since $L(0)=0$ and $L(1)=-\log(1-b)>0$, $L\ge0$. $\square$

**The fields.** Let $\tilde h=\theta_ht$. Because $\theta_h(1+\frac1d)=1+b$, we have $-t\tilde h-\frac2dac\tilde h'=2-(1+b)t^2-\tilde\omega=w-s-\tilde\omega$. Here $G_{\tilde h}=\theta_h(2gt+2)$. Let $k=\tilde h-\sigma$, where $\sigma$ is odd in $t$ and, for $z\ge0$, $\sigma=0.16\min(1,\max(0,\frac{z-1.4}{1.8}))$. Then
$\ell:=G_{\tilde h}-G_k=2g\sigma+\sigma_z/(ac)$. As in Lemma 4, Lemma 2 for $\tilde h$ and $k$ and Lemma 3 give for all constants $K$ and $\kappa$
$$\langle w\rangle-\tilde\omega=\Bigl\langle s+\ell X\cdot B+\tfrac d2\bigl(G_k|X|^2-2k(cT_H-aT_J)\bigr)+\tfrac2dG_{\tilde h}P-\operatorname{div}_\mu(jPB)\Bigr\rangle .\tag{6.1}$$

**Bounds for the constants.** By Lemma 1, $\tilde\omega\le\omega\le\frac{4(1-\beta)^2}{2-3\beta}$, so $\omega-\tilde\omega\le\beta^2A_1$ with $A_1=\frac{1+2\beta-4\beta^2}{(2-3\beta)(1-\beta^2)}$. Let $\alpha=(d-1)/\omega=\frac d2-\delta$. The same bounds give $\frac{1-2\beta^2}{2(2-\beta-2\beta^2)}\le\delta\le\frac1{4(1-\beta)}$.

**Condition (U0).** $g^2ac\le Y_0/2$ for all $z\ge0$, with $Y_0=0.2316$. Then $4d(d-2)\gamma^2ac\le4g^2ac<1$, so Step 0 of Section 4 applies and $d\log M\ge-\frac{d^2}2\log(1+4\sup\gamma^2ac)\ge-2\sup g^2ac\ge-Y_0$.

**Window 1: $-Y_0\le d\log M\le x_1:=0.7$.** Take $K=\frac{\omega d}{d-1}\kappa_*(M)$ and $\kappa=\frac{d^2}{2\alpha}$. Write $\kappa_*(M)=\frac d2-\kappa'$. For $x=d\log M\ge0$ the inequalities $1-e^{-\tau}\ge\tau-\frac{\tau^2}2$ and $1-e^{-\tau}\le\tau$ give $\kappa_*\ge\frac d2-\frac x4$, and for $x=-y<0$ the inequalities $e^\tau-1\le\tau+\frac{\tau^2}2e^\tau$ and $e^\tau-1\ge\tau$ give
$\kappa_*\le\frac d2+\frac y4e^{y/d}$. As $\kappa_*$ is decreasing with $\kappa_*(1)=\frac d2$, we get $-\frac{Y_0}4e^{Y_0/75}\le\kappa'\le\frac{x_1}4$. Multiply the form by $\alpha/d^2$. The numbers of Lemma 5 become (with $f=0.02$, $f'=0.03$)
$$l_H=\tfrac12a(3-2a)+\tfrac12c\sigma+\beta(\delta ck-\kappa')-\tfrac12\beta^2\theta_hct,\qquad l_J=\tfrac12-\beta\kappa'+\tfrac{1-\beta}\omega ak,$$
$$c_x=\frac{(1-f)\,l_Hu^2}{4(1-\beta)a}+\frac{(1-f')\,l_Jv^2}{4(1-\beta)c}-\bigl(\tfrac12-\beta\kappa'\bigr)(1-\beta)g^2+\tfrac{1-\beta}{2\omega}G_k .$$
Put $D_*=\beta\bigl|4g\,G_1-(4+8\beta)g^3ac\bigr|$ with $G_1=d\,ac\gamma'$. This is $\frac{\alpha}{d}ac|\mathcal D|$. One half of $c_x$ is used for the term with $\mathcal D$ and the other half for $\ell X\cdot B$. The proof of Lemma 5 then shows: if $l_H,l_J,c_x>0$,
$$C_*:=2g^2\bigl(e-(1-2\beta\kappa')(1-\beta)\bigr)+\tfrac{2(1-\beta)}\omega G_{\tilde h}-2D_*-\frac{4\beta^2g^4c^2a}{f\,l_H}-\frac{4\beta^2g^4a^2c}{f'\,l_J}-\frac{D_*^2}{8c_x}>0\quad\text{and}\quad s\ge\frac{1-\beta}\omega\cdot\frac{\beta\,\ell^2ac}{2c_x},\tag{U1}$$
then the function in (6.1) plus $KE_0$ is nonnegative. ($C_*$ is $\alpha$ times the coefficient of $P$.) All numbers are affine in $\kappa'$ before the squares are completed, so it is enough to have (U1) at the two ends of the range of $\kappa'$. For $z\le1.4$ we have $\ell=0$, and the last inequality is Lemma 9. With (1.5) and $K\frac{d-1}d(1-M^{-2/d})=\omega(1-\frac1M)$ we obtain
$\langle w\rangle\ge\tilde\omega-\omega+\frac\omega M$, so
$$\frac I{S_d^{\,d}}\ge1-\frac{M(\omega-\tilde\omega)}\omega\ge1-\varepsilon,\qquad\varepsilon=\beta^2\,\frac{e^{0.7\beta}(1+2\beta)}{(2-3\beta)(1-\beta^2)\tilde\omega} .$$

**Window 2: $x_1/d\le\log M\le\log\omega$.** Take $\sigma=\tilde h$, that is $k=0$, and $\kappa=0$, $K=\frac d2$ in (6.1). With $c_0=\frac12\bigl[\frac1{4(1-\beta)}(\frac1{ac}+4\gamma^2)-(1-\beta)g^2\bigr]$, assumed positive, (1.6) gives $\frac d2E_0+G_{\tilde h}X\cdot B+\frac2dG_{\tilde h}P\ge-\frac{\eta_*}d$ if
$$\frac{G_{\tilde h}^2ac}{4c_0}+2ac\,(g^2-G_{\tilde h})_+\le\eta_*\quad\text{for all }z\ge0.\tag{U2}$$
So $\langle w\rangle-\frac\omega M\ge F(\tfrac1M)$ with $F(m)=\tilde\omega-\omega m-\frac{\eta_*}d-\frac{d-1}2(1-m^{2/d})$, a concave function. At $m=e^{-x_1/d}$ we use $e^{-x}\le1-x+\frac{x^2}2$ and $1-e^{-x}\le x$ and get
$dF\ge x_1(\tilde\omega-1+\beta)-\beta A_1-\frac12\omega x_1^2\beta-\eta_*$. At $m=1/\omega$ we get $F\ge\tilde\omega-1-\beta\eta_*-(1-\beta)\log\omega$. Both lower bounds are checked to be positive. So $I>S_d^{\,d}$ in this window. For $M>\omega$ Step 3 of Section 4 applies.

**Verification for $0\le z\le40$.** `verify.py` (claim 4) checks (U0), (U1), (U2) and the two bounds for $F$ on cells that cover $[0,40]\times[0,\frac1{75}]$ in $(z,\beta)$. The functions of $b=\frac\beta{1-\beta}$ are written with $\phi(y)=(1-e^{-y})/y$ so that they are regular at $\beta=0$: $g=\frac{c^bz\phi(bz)}{2(1-\beta)S}$ and
$1-S=b\,[a|\log a|\phi(b|\log a|)+c|\log c|\phi(b|\log c|)]$. The function $\phi$ is decreasing, and the program widens its values by $2\cdot10^{-9}$ downward and $10^{-14}$ upward.

**Verification for $z\ge40$.** Here $a\le e^{-40}<4.3\cdot10^{-18}$, $b\le\frac1{74}$, and $z^me^{-z}$ decreases for $m\le4$, so $z^2a<10^{-14}$ and $z^4a<1.2\cdot10^{-11}$. From $c^{1+b}\le S\le c^b$ we get $1\le u\le\frac1c$ and $0\le g\le\frac{z}{2(1-\beta)c}\le0.507z$, so $g^2\le0.2571z^2$. Also $\sigma=0.16$, $\ell=0.32g$ and $0.83\le k\le0.85$.

* (U0): $g^2ac\le0.2571z^2a<10^{-14}$.
* $l_H\ge0.0799-\frac{0.175}{75}-0.0001\ge0.07$ and $l_J\ge0.49$. As $G_k=\theta_h(2gt+2)-0.32g>0$, $c_x\ge\frac{0.98\cdot0.07}{4a}-0.51g^2\ge\frac1a(0.01715-0.132z^2a)\ge\frac{0.017}a$.
* Since $\kappa'\ge-0.06$, $(1-2\beta\kappa')(1-\beta)\le1$. With $e\ge t=1-2a$ the first term of $C_*$ is at least $-4ag^2\ge-2\cdot10^{-14}$. From $\frac{1-\beta}\omega\ge\frac{2-3\beta}{4(1-\beta)}\ge0.49$ and $G_{\tilde h}\ge2$ the second term is at least $1.96$. By Lemma 6,
  $|G_1|\le2(1+b)\beta g^2a+\frac1{2(1-\beta)}\bigl(\frac ac+e^{-bz}\bigr)$, because $\frac{a^bc}S\le(\frac ac)^b=e^{-bz}$. Here $\frac{\beta}{1-\beta}=b$, so $D_*\le2bg\,e^{-bz}+10^{-9}\le1.014\,bz\,e^{-bz}+10^{-9}\le\frac{1.014}{\mathrm e}+10^{-9}<0.374$ with $\mathrm e=\exp(1)$.
  The next two terms are at most $\frac{4\beta^2g^4a}{0.02\cdot0.07}+\frac{4\beta^2g^4a^2}{0.03\cdot0.49}<10^{-11}$, and the last one is at most $\frac{0.14\,a}{0.136}<10^{-16}$. So $C_*\ge1.96-0.748-10^{-10}>1.2$.
* $w-1\ge\log w\ge\frac{1-S}b\ge a\,\frac{1-a^b}b$. With $|\log a|\ge40$ and $b\le\frac1{74}$ this is at least $74(1-e^{-40/74})a\ge30a$, since $(1-e^{-by})/b$ decreases in $b$. So $s=w-1+b-4(1+b)ac\ge30a-4.1a\ge25a$. The right side of the last inequality in (U1) is at most $0.51\cdot\frac1{75}\cdot\frac{0.1024\,g^2a^2}{0.034}\le0.006z^2a^2<a$.
* (U2): $c_0\ge\frac12(\frac1{4a}-g^2)\ge\frac1{9a}$ and $G_{\tilde h}\le1.1z$. The left side is at most $\frac{9\cdot1.21}4z^2a^2+0.52z^2a<10^{-13}$, which is below the value $\eta_*$ found for $z\le40$.

**Conclusion.** For every nontrivial solution pair $I\ge(1-\varepsilon)S_d^{\,d}$. With (S1), $C_d\ge(1-\varepsilon)^{1/d}S_d$, and $1-(1-\varepsilon)^{1/d}\le-\frac1d\log(1-\varepsilon)\le\frac\varepsilon{d(1-\varepsilon)}$. The number $d^2\varepsilon/(1-\varepsilon)$ increases in $\beta$, and at $\beta=\frac1{75}$ it is below $0.27$ (claim 4). This proves Theorem 2. $\square$

## 7. What stays open

For $d\ge75$ the proof excludes $C_d<S_d$ except when the normalized volume $M$ of the minimizer lies strictly between $1$ and $e^{0.7/d}$. For $M\le1$ one may use any $K\ge\frac{\omega d}{d-1}\kappa_*(M)$, but this extra freedom is not used here and is not claimed. In that window the
form $\Phi$ is negative on some radial jets, and every pointwise argument with the fields of Section 2 stops there. A proof for all $d\ge75$ needs an estimate that is not pointwise. We do not know a counterexample.
'''
s=s.replace("Then $S=(1+r^{1+b})(1+r)^{-1-b}$","Then $S=(1+r^{1+b})(1+r)^{-1-b}$").replace("follows from Lemma 7 below and","follows from Lemma 9 below (its proof does not use this lemma) and")
s=s.replace("**Proposition 6 (computer assisted).**","**Proposition 1 (computer assisted).**")
s=s.replace("""the program uses numbers $0<x_1<\\dots<x_m$ and pairs $(\\theta_i,K_i)$, namely""","""the program uses numbers $0<x_1<\\dots<x_m$ and pairs $(\\theta_i,K_i)$, namely""")
open(p,'w').write(s)
v=open('out/verify.py').read()
for a,b in (("Lemma 6 of proof.md.  Form","Lemma 5 of proof.md.  Form"),("algebra of Lemma 3 and Lemma 6","algebra of Lemma 3 and Lemma 5"),("tail z >= ZMAX: see proof.md, Lemma 9. eta","tail z >= ZMAX: see proof.md, Lemma 8. eta"),("(proof.md, Lemma 9)","(proof.md, Lemma 7)"),("# last box (Lemma 9)","# last box (Lemma 8)"),("from math import comb\n","")):
    assert a in v,a; v=v.replace(a,b)
open('out/verify.py','w').write(v)
E
grep -n "comb(\|Lemma" out/verify.py | cut -c1-150; grep -n "SYMMETRY\|see the remark" out/proof.md
mkdir -p out/src out/runs
cat > out/src/quotient_test.py <<'E'
"""Independent floating point test of |D psi|_p >= S_d |psi|_q on random two-channel spinors psi = (f(r) + g(r) c(x)) eta.
|psi|^2 = f^2 + r^2 g^2 and |D psi|^2 = f'^2 + (d g + r g')^2. It shares no code with verify.py."""
import numpy as np
from math import lgamma, log, pi, exp
rng = np.random.default_rng(1)
s = np.linspace(-12, 12, 6001); r = np.exp(s); ds = s[1] - s[0]
def S(d):
    q = 2 * d / (d - 1); lb = lgamma((d - 1) / 2) + lgamma((d + 1) / 2) - lgamma(d)
    return d * exp((log(2) + d / 2 * log(pi) - lgamma(d / 2) - log(q) + lb) / d)
def quot(d, f, fp, g, gp):
    """logarithmic integrals of r^d |.|^p ds"""
    p, q = 2 * d / (d + 1), 2 * d / (d - 1); la = lgamma(d / 2); L = log(2) + d / 2 * log(pi) - la
    def norm(m2, e):
        v = d * s + e / 2 * np.log(m2 + 1e-300); m = v.max(); return (L + m + log(np.exp(v - m).sum() * ds)) / e
    return exp(norm(fp ** 2 + (d * g + r * gp) ** 2, p) - norm(f ** 2 + (r * g) ** 2, q))
for d in (5, 6, 10, 20, 74, 75, 150, 400):
    q = 2 * d / (d - 1); n = (d - 1) / 2; u = (1 + r ** q) ** (-n); best = 9.0
    up = -n * q * r ** (q - 1) * (1 + r ** q) ** (-n - 1); base = quot(d, u, up, 0 * r, 0 * r) / S(d)
    for t in range(3000):
        e = 10 ** rng.uniform(-4, 0.5) * (rng.random() < 0.95)
        def pert():
            c, w, a = rng.uniform(-2, 2), rng.uniform(0.1, 2), rng.normal(); x = (s - c) / w; b = a * np.exp(-x * x / 2)
            return b, b * (-x / w) / r
        b1, b1p = pert(); b2, b2p = pert()
        f = u * (1 + e * b1); fp = up * (1 + e * b1) + u * e * b1p
        g = u * e * b2; gp = up * e * b2 + u * e * b2p
        best = min(best, quot(d, f, fp, g, gp) / S(d))
    print("d=%d extremal quotient/S_d %.10f, smallest random quotient/S_d %.10f" % (d, base, best))
E
(python3 -I out/src/quotient_test.py > out/runs/quotient_test.log 2>&1; cat out/runs/quotient_test.log) & 
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep CLAIM check_output.txt | cut -c1-60) & wait; date -u
````

### TOOL CALL Bash  2026-12-28T07:35:55

````
command:
cd /WORK; T=/TOOLS; (python3 -I $T/list_citing.py 2611.37607 --grep Dirac,Sobolev 2>&1 | cut -c1-250| tail -25) ; echo ----; (python3 -I $T/list_citing.py 2201.03610 --grep Dirac,spinor,Sobolev 2>&1 | cut -c1-200 | tail -40); echo; cat out/sources.md | cut -c1-220 | head -40; head -30 notes_literature.md | cut -c1-300
````

### TOOL CALL WebSearch  2026-12-28T07:35:55

````
query:
sharp Dirac-Sobolev inequality zero modes "d \geq 5" optimal constant spinor L^{2d/(d+1)} Dirac operator extremals 2026

mode:
extended
````

### TOOL CALL WebSearch  2026-12-28T07:35:56

````
query:
doctoral thesis conformal Dirac operator spinorial Yamabe sharp Sobolev inequality Euclidean space ground states classification critical Dirac equation

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:35:57

````
query:
github.io OR zenodo sharp constant Dirac-Sobolev inequality free Dirac operator all dimensions proof Seo Frank Loss zero modes

mode:
standard
````

### TOOL RESULT  2026-12-28T07:36:59

````
121:    # tail z >= ZMAX: see proof.md, Lemma 8. eta covers all factors 1+O(e^{-ZMAX})
151:    # mean value of f on a cell: trapezoid rule, error <= s^2/12 sup|f''|, |f''| <= 3 d/2 (proof.md, Lemma 7)
192:    # last box (Lemma 8)
220:    """Lemma 5 of proof.md.  Form Phi with parameters K, theta and j = 4 kj gamma|gamma|.
321:# ---------------------------------------------------------------- algebra of Lemma 3 and Lemma 5 with explicit Clifford matrices
445:    print("CLAIM 5: %s  random jet test of Lemma 3 (gradient of P, divergence of B) and of Phi >= -eta with explicit Clifford matrices (floating p
d=5 extremal quotient/S_d 1.0000000000, smallest random quotient/S_d 1.0000000000
d=6 extremal quotient/S_d 1.0000000000, smallest random quotient/S_d 1.0000000000
d=10 extremal quotient/S_d 1.0000000000, smallest random quotient/S_d 1.0000000000
d=20 extremal quotient/S_d 1.0000000000, smallest random quotient/S_d 1.0000000000
d=74 extremal quotient/S_d 4228.3995064776, smallest random quotient/S_d 9.0000000000
d=75 extremal quotient/S_d 4173.9486271191, smallest random quotient/S_d 9.0000000000
d=150 extremal quotient/S_d 2125.1441646696, smallest random quotient/S_d 9.0000000000
d=400 extremal quotient/S_d 807.2523498284, smallest random quotient/S_d 9.0000000000
[1]-  Done                    ( python3 -I out/src/quotient_test.py > out/runs/quotient_test.log 2>&1; cat out/runs/quotient_test.log )
exit 0
CLAIM 1: PASS  omega_d = 2 S_d^d/V_0 = ((d-1)^2/d)(Gamma((d-
CLAIM 2: PASS  conditions (I0) and (I) hold for 5 <= d <= 74
CLAIM 3: PASS  condition (II) holds for 5 <= d <= 74 (with c
CLAIM 4: PASS  uniform conditions (U0)-(U2) for all d >= 75 
CLAIM 5: PASS  random jet test of Lemma 3 (gradient of P, di
CLAIM 6: PASS  enclosures contain the 50 digit values, and t
[2]+  Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep CLAIM check_output.txt | cut -c1-60 )
Mon Dec 28 07:36:59 UTC 2026
````

### TOOL RESULT  2026-12-28T07:37:06

````
== public issues that name 2611.37607: 0
== papers that cite 2611.37607: 0, 0 with dirac/sobolev
----
== public issues that name 2201.03610: 0
== papers that cite 2201.03610: 19, 13 with dirac/spinor/sobolev
  2026-11-27  Sharp Dirac--Sobolev inequalities in low dimensions  2611.37607
  2026-10-11  Explicit counterexamples to Frank-Loss optimizer conjectures for critical Dirac and vector Sobolev inequalities  2610.15787
  2026-09-28  Another sharp criterion for Dirac zero modes  2609.34958
  2026-07-26  The sharp curl-Sobolev inequality  2607.23827
  2026-07-21  On the sharp constants in curl-Sobolev inequalities on $\mathbb{S}^n$  2607.19091
  2026-04-01  On the point spectrum of electromagnetic Dirac operators  10.1007/s00526-026-03304-6
  2026-03-24  Spinor inequality for magnetic fields on spin manifolds  2603.23218
  2026-03-11  A conformal lower bound of weighted Dirac eigenvalues on manifolds with boundary  2603.10875
  2025-11-03  Optimizers in Sobolev-curl inequalities  2511.01432
  2025-09-03  On the point spectrum of electromagnetic Dirac operators  2509.03627
  2025-08-12  Stability of spinorial Sobolev inequalities on Sn  2508.09047
  2025-06-10  Symmetry and symmetry breaking in interpolation inequalities for two-dimensional spinors -- Preliminary results  2506.08318
  2023-12-01  Absence of embedded eigenvalues of Pauli and Dirac operators  2312.04995

# Sources opened
- https://arxiv.org/abs/2611.37607 : sharp constant for d = 2, 3, 4, the integral identities for all d >= 3, and the statement that d >= 5 is left open.
- https://arxiv.org/abs/2201.03610 : the inequality (8) and the sentence that its optimal constant is an open problem.
- https://arxiv.org/abs/2508.09047 : abstract. The Killing spinor family is not optimal.
- https://arxiv.org/abs/2610.15787 : abstract. The scalar profile has a smaller quotient than the Killing family.
- https://raw.githubusercontent.com/MColbrook/AIM/main/research/solutions/911-dirac-radial-bounds-stability/aim911.pdf : radial two-channel bound and nonnegative second variation, statements only.
- https://clopen.solutions/OP-01341/ : status page, partial resolutions only.
- https://arxiv.org/abs/2508.09047 : introduction, (1.15) and Theorem 1.5. The best constant of this inequality is called an open problem.
- https://arxiv.org/abs/2610.15787 : Sections 1 and 4 in part. Constant spinors give the upper bound. The exact constant is not determined.
- https://arxiv.org/abs/2609.34958 : abstract. Sharp criterion for zero modes in terms of dA, a different inequality.
- https://arxiv.org/abs/2611.16355 : introduction in part. Energy gaps for the single critical Dirac equation, a different variational problem.
- https://arxiv.org/abs/2611.38828 : abstract. Blow-up for the spinorial Yamabe equation, a different problem.
- https://arxiv.org/abs/2607.23827 : abstract. Sharp curl-Sobolev inequality, a different operator.
[setup line removed]
Closest earlier result: J. Seo, "Sharp Dirac-Sobolev inequalities in low dimensions", arXiv:2611.37607v1 (27 Nov 2026), Theorem 1.1 (C_d = S_d for d = 2, 3, 4 only) and Remark 5.8 (why the method stops at d >= 5)

Search run 2026-12-28, 06:20 to 06:26 UTC, on top of files downloaded by an unfinished search on 2026-12-27.

- Papers: 13 web searches and two arXiv listings sorted by date (all: Dirac, Sobolev, sharp. abs: spinor, Sobolev). No paper gives C_d for any d >= 5. No arXiv follow-up to Seo appears in either listing.
- Citing papers: lists for 2201.03610 (19 papers) and 2508.09047 (12) come from the 2026-12-27 logs. 2610.15787 (2) was repeated today. The only one on this constant after October is Seo. Seo itself: 0 citing papers found today (yesterday the service FAILED). Today 2201.03610 and 2609.34958 FAILED, 
- Public issues: the issue script returned 0 issues for PC-7512 on 2026-12-27 and again today (06:25 UTC, after one rate-limited try). A direct GitHub search in the commons repository for "Dirac Sobolev" today gave 10 issues, none on this inequality by title. #113
[... 2610 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:37:12

````
Web search results for query: "doctoral thesis conformal Dirac operator spinorial Yamabe sharp Sobolev inequality Euclidean space ground states classification critical Dirac equation"

Links: [{"title":"A Sobolev-like Inequality for the Dirac operator","url":"https://ar5iv.arxiv.org/html/0804.1024"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2003.03949v3"},{"title":"A note on the existence of nontrivial zero modes on Riemannian manifolds","url":"https://arxiv.org/html/2503.01602v2"},{"title":"# A Variational Problem in Conformal Spin Geometry","url":"https://www.uni-regensburg.de/Fakultaeten/nat_Fak_I/ammann/preprints/habil/habil.pdf"},{"title":"Stability of spinorial Sobolev inequalities on π•Šn\\mathbb{S}^{n}","url":"https://arxiv.org/html/2508.09047v2"},{"title":"On the B\\\"ar-Hijazi-Lott invariant for the Dirac operator and a spinorial proof of the Yamabe problem","url":"https://arxiv.org/pdf/2112.03640"},{"title":"Conformal invariants for the zero mode equation","url":"https://arxiv.org/html/2512.17854v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2512.17854v2"},{"title":"A Conformally Invariant Dirac-type Equation on Compact Spin Manifolds: the Effect of the Geometry","url":"https://arxiv.org/pdf/2604.08738"},{"title":"Conformal Fractional Dirac Operator and Spinorial Q-curvature","url":"https://arxiv.org/pdf/2505.05706"}]

I didn't find a doctoral thesis in these results, but several papers cover the same ground, and the most relevant one is a classification paper.

- **Classification of ground states:** Borrelli, Malchiodi and Wu prove a classification for ground state solutions of the critical Dirac equation on R^n for n > 2. By exploiting its conformal covariance, the equation can be posed on the round sphere, and the non-zero ground-level solutions are given by Killing spinors, up to conformal diffeomorphisms.
- **Link to the spinorial Yamabe problem:** For µ = 0 the equation is usually referred to as the spinorial Yamabe equation, and the same paper notes that these bubbles are the spinorial counterpart of the Brézis–Nirenberg setting.
- **Sharp Sobolev-type inequality:** Raulot's paper proves a Sobolev-type inequality for the Dirac operator on compact spin manifolds with a nearly optimal constant, and uses it to get existence criteria for critical Dirac equations. A 2025 paper by Wang and Zhang studies the sharp spinorial Sobolev inequality on the sphere and its stability.
- **Zero modes and Frank–Loss:** Frank and Loss proved a sharp necessary condition for nontrivial solutions of the Dirac equation on R^n. Wang and Zhang's 2025 paper (arXiv 2512.17854) gives a simpler proof of that inequality and completes the equality case.

The search did not surface a thesis that covers all of these topics together. The Borrelli–Malchiodi–Wu paper is the closest match for the classification question, and the Wang–Zhang and Frank–Loss line of work covers the sharp inequality side. If you need a thesis specifically, I'd search a university repository or the Mathematics Genealogy listing for Ammann, Große or Malchiodi students.


````

### TOOL RESULT  2026-12-28T07:37:12

````
Web search results for query: "github.io OR zenodo sharp constant Dirac-Sobolev inequality free Dirac operator all dimensions proof Seo Frank Loss zero modes"

Links: [{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10628069"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/47806?nt=1"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/52154?nt=1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2201.03610v1"},{"title":"A sharp criterion for zero modes of the Dirac equation","url":"https://ems.press/journals/jems/articles/14297875"},{"title":"A note on the existence of nontrivial zero modes on Riemannian manifolds","url":"https://arxiv.org/pdf/2503.01602"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10348430"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2012.13646v2"},{"title":"Conformal invariants for the zero mode equation","url":"https://arxiv.org/html/2512.17854v2"},{"title":"The sharp curl-Sobolev inequality","url":"https://arxiv.org/pdf/2607.23827"}]

I ran one search. It found the Frank–Loss papers on the sharp zero-mode criterion but no github.io or Zenodo pages, so nothing from those sources is covered.

- **Core result:** Frank and Loss show that a norm bound on the vector potential, tied to the sharp Sobolev constant, is necessary for a nontrivial zero mode in d dimensions. It is shown that kAk2 Ld ≤ d/(d−2) Sd is a necessary condition for the existence of a nontrivial solution of the Dirac equation in d dimensions. The paper is in the Journal of the European Mathematical Society, and an arXiv preprint (2201.03610) is also listed.
- **Equality case:** For odd d, the bound can be attained. If d is odd and the norm equals d/(d−2) Sd, then there exist vector potentials that allow for zero modes. A complete classification of these vector potentials and their corresponding zero modes is given.
- **Sharp constant:** The Sobolev constant is given as S_n = n(n−2)/4 · |S^n|^{2/n}, per a later arXiv note citing Talenti and Aubin.
- **Later generalizations:** A Riemannian-manifold version replaces the Sobolev constant with the Yamabe invariant. If n is odd, the criterion is shown to be sharp on the sphere. A 2025 preprint says the Frank–Loss result was generalized very recently by J. Reuß to general spin manifolds, and it gives a sharp inequality of the form ‖A‖ₙ² ≥ n/(4(n−1)) · Y(M,[g]), where Y is the Yamabe constant.

I did not find a source for a "Dirac-Sobolev inequality, free Dirac operator, all dimensions" proof as such, so that framing is not confirmed by these results. The search also did not turn up a proof of a sharp Dirac–Sobolev inequality for the free Dirac operator in every dimension.


````

### TOOL RESULT  2026-12-28T07:37:13

````
Web search results for query: "sharp Dirac-Sobolev inequality zero modes "d \geq 5" optimal constant spinor L^{2d/(d+1)} Dirac operator extremals 2026"

Links: [{"title":"A SHARP CRITERION FOR ZERO MODES OF THE DIRAC EQUATION RUPERT L. FRANK AND","url":"https://par.nsf.gov/servlets/purl/10628069"},{"title":"arXiv:2201.03610v1 [math-ph] 10 Jan 2022 A SHARP CRITERION FOR ZERO MODES OF","url":"https://arxiv.org/pdf/2201.03610"},{"title":"Sharp Dirac--Sobolev inequalities in low dimensions","url":"https://arxiv.org/pdf/2611.37607"},{"title":"Another sharp criterion for Dirac zero modes","url":"https://arxiv.org/pdf/2609.34958"},{"title":"Stability of spinorial Sobolev inequalities on $\\mathbb{S}^n$","url":"https://arxiv.org/pdf/2508.09047"},{"title":"[2611.37607] Sharp Dirac--Sobolev inequalities in low dimensions","url":"https://arxiv.org/abs/2611.37607"},{"title":"A Sobolev-like inequality for the Dirac operator - ScienceDirect","url":"https://www.sciencedirect.com/science/article/pii/S0022123608004989"},{"title":"On the sharp constants in curl-Sobolev inequalities on $\\mathbb{S}^n$","url":"https://arxiv.org/pdf/2607.19091"},{"title":"Stability of spinorial Sobolev inequalities on Sn","url":"https://storage.freidok.ub.uni-freiburg.de/publications/288288/xCnbPKdkAQpSy20I/Stability%20of%20spinorial%20Sobolev%20inequalities%20on%20Sn.pdf?response-content-disposition=attachment%3B+filename%3D%22Stability+of+spinorial+Sobolev+inequalities+on+Sn.pdf%22&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=gYUBrnhfGJEZyIT0Fc7R%2F20261204%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261204T221411Z&X-Amz-SignedHeaders=host&X-Amz-Expires=600&X-Amz-Signature=ec158d3d091930537e9700050aa15d02fcb401a875744f35c5638e24e456de04"}]

The search turned up no direct answer for d ≥ 5. The sharp constant appears to be known only in low dimensions, and the higher-dimensional case looks open.

- **Low dimensions are settled.** A recent paper by Juneyoung Seo classifies the optimizers of the Dirac–Sobolev inequality in d = 2, 3, 4, with the exponents p_d = 2d/(d+1) and q_d = 2d/(d−1) you mention. The paper states that in dimensions d=2,3,4 the sharp constant is the best Sobolev constant for the relevant W^{1,p_d} embedding, and the optimizers are classified. Its listed values are S_2 = π, S_3 = (18π)^{1/3}, and S_4 = (12π^3)^{1/4}.
- **Dimension five and up is the gap.** The same paper says for d ≥ 5, the sign estimates in this paper do not determine the sharp constant.
- **Known bounds for general d.** Bieganowski and Mederski showed that the constant-direction trial spinor has quotient S_d < (d/2)|S^d|^{1/d}. The paper also notes that all optimizers are obtained from the constant-direction profiles by translation, dilation, and the spinorial Kelvin transform.
- **Zero-mode connection.** Frank and Loss's zero-mode work uses the same optimal constant. In their paper, the sharp constant is written S_d and the zero-mode criterion is a necessary condition involving the Sobolev constant. Their own framing is that finding the optimal constants for the spinor and vector field Sobolev inequalities remains an open problem.
- **Newer work.** A 2026 paper on a sharp criterion for Dirac zero modes exists, but the results I saw covered the curl-based criterion in dimension three and general n, not a sharp d ≥ 5 spinor constant.

I did not find a result that fixes the sharp constant for d ≥ 5. If you need that case, the low-dimensional result above is the closest, and it does not extend to d ≥ 5.


````

### TOOL CALL Bash  2026-12-28T07:38:21

````
command:
cd /WORK; cat > out/src/quotient_test.py <<'E'
"""Independent floating point test of |D psi|_p >= S_d |psi|_q on random two-channel spinors psi = (f(r) + g(r) c(x)) eta.
|psi|^2 = f^2 + r^2 g^2 and |D psi|^2 = f'^2 + (d g + r g')^2. All functions are divided by the extremal profile
u = (1+r^q)^{-(d-1)/2} and log u is kept apart, so that nothing underflows for large d. No code is shared with verify.py."""
import numpy as np
from math import lgamma, log, pi, exp
rng = np.random.default_rng(1)
s = np.linspace(-12, 12, 6001); r = np.exp(s); ds = s[1] - s[0]
def S(d):
    q = 2 * d / (d - 1); lb = lgamma((d - 1) / 2) + lgamma((d + 1) / 2) - lgamma(d)
    return d * exp((log(2) + d / 2 * log(pi) - lgamma(d / 2) - log(q) + lb) / d)
def quot(d, lu, f, fp, g, gp):
    p, q = 2 * d / (d + 1), 2 * d / (d - 1); L = log(2) + d / 2 * log(pi) - lgamma(d / 2)
    def norm(m2, e):
        with np.errstate(divide="ignore"): v = d * s + e * lu + e / 2 * np.log(m2)
        m = v.max(); return (L + m + log(np.exp(v - m).sum() * ds)) / e
    return exp(norm(fp ** 2 + (d * g + r * gp) ** 2, p) - norm(f ** 2 + (r * g) ** 2, q))
for d in (5, 6, 10, 20, 74, 75, 150, 400):
    q = 2 * d / (d - 1); n = (d - 1) / 2; lu = -n * np.log1p(r ** q); lp = -n * q * r ** (q - 1) / (1 + r ** q); o = 0 * r
    base = quot(d, lu, 1 + o, lp, o, o) / S(d); best = 9.0
    for t in range(2000):
        e = 10 ** rng.uniform(-2, 0.7); w0 = rng.uniform(0.1, 2) if t % 2 else rng.uniform(0.5, 4) / d ** 0.5
        def bump():
            c, w, a = rng.uniform(-2, 2) * min(1, 5 * w0), w0, rng.normal(); x = (s - c) / w; b = a * np.exp(-x * x / 2)
            return e * b, e * b * (-x / w) / r
        b1, b1p = bump(); b2, b2p = bump()
        best = min(best, quot(d, lu, 1 + b1, lp * (1 + b1) + b1p, b2 / r, lp * b2 / r + b2p / r - b2 / r ** 2) / S(d))
    print("d=%d  extremal profile: quotient/S_d - 1 = %.1e   2000 random spinors: smallest quotient/S_d - 1 = %.3e" % (d, base - 1, best - 1))
E
python3 -I out/src/quotient_test.py > out/runs/quotient_test.log 2>&1; cat out/runs/quotient_test.log
python3 - <<'E'
p='out/proof.md'; s=open(p).read()
i=s.index("## 7. What stays open"); s=s[:i]+r'''## 7. What stays open

Let $d\ge75$. The proof shows $I>S_d^{\,d}$ unless $e^{-Y_0/d}\le M\le e^{0.7/d}$. In that window it only gives $I\ge(1-\varepsilon)S_d^{\,d}$. The exact conditions of Section 4 fail there for $M$ slightly above $1$: then $K$ cannot be larger than about $\frac d2$, and $\Phi$ is negative on some radial jets with $P=0$.
So a proof for all $d\ge75$ seems to need an estimate that is not pointwise. We do not know a counterexample.
'''
s=s.replace("then takes negative values for $z$ slightly larger than $4.5$","then takes negative values for some $z$ above $4$ (seen in floating point)")
open(p,'w').write(s)
v=open('out/verify.py').read()
a='''    print("CLAIM 1: %s'''; assert v.count(a)==1
v=v.replace(a,'''    print("  " + ", ".join("%s < S_%d < %s" % (l, d, h) for d, (l, h) in S_PRINTED.items()))\n'''+a)
open('out/verify.py','w').write(v)
E
grep -n ";" out/proof.md | head; head -30 out/log.md | cut -c1-200; ls work out out/src; head -12 work/theta.py work/unif.py; grep -n "notes\|notes_plan.md\|brief" work/*.py | head
````

### TOOL CALL Bash  2026-12-28T07:38:23

````
command:
cd /WORK; T=/TOOLS; for w in "Proposition 2.2" "Lemma 2.3" "Lemma 2.5" "Lemma 4.2" "Lemma 4.4" "Lemma 4.5" "Proposition 4.6" "Lemma 4.7" "Lemma 5.2" "Proposition 6.1"; do python3 -I $T/read_paper.py 2611.37607 --grep "$w" | cut -c1-230 | head -3; done; python3 -I $T/read_paper.py 2611.37607 --grep "4.17" | cut -c1-300 | head -6; python3 -I $T/read_paper.py 2611.37607 --grep "4.7)" | cut -c1-300 | head -4;  python3 -I $T/read_paper.py 2611.37607 --grep "4.14" | cut -c1-300 | head -4
````

### TOOL RESULT  2026-12-28T07:38:24

````
d=5  extremal profile: quotient/S_d - 1 = -2.2e-14   2000 random spinors: smallest quotient/S_d - 1 = 3.782e-10
d=6  extremal profile: quotient/S_d - 1 = -1.8e-14   2000 random spinors: smallest quotient/S_d - 1 = 2.780e-09
d=10  extremal profile: quotient/S_d - 1 = -1.1e-14   2000 random spinors: smallest quotient/S_d - 1 = 3.262e-10
d=20  extremal profile: quotient/S_d - 1 = -4.6e-15   2000 random spinors: smallest quotient/S_d - 1 = 1.492e-13
d=74  extremal profile: quotient/S_d - 1 = 9.8e-15   2000 random spinors: smallest quotient/S_d - 1 = -1.155e-14
d=75  extremal profile: quotient/S_d - 1 = -1.0e-15   2000 random spinors: smallest quotient/S_d - 1 = -1.521e-14
d=150  extremal profile: quotient/S_d - 1 = 1.3e-15   2000 random spinors: smallest quotient/S_d - 1 = -5.551e-14
d=400  extremal profile: quotient/S_d - 1 = 7.6e-14   2000 random spinors: smallest quotient/S_d - 1 = -3.730e-14
# Log
- 2026-12-27 07:01 UTC. Read the problem entry. No related issues, no earlier solution.
- 2026-12-27 07:03 UTC. Read the sources. Two web searches found no result for d >= 5. Tabulated the scalar constants.
- 2026-12-27 07:05 UTC. Derived a new current for the term a(1-a)-|B|^2. Pointwise signs hold on samples for d = 5 to 10.
- 2026-12-27 07:07 UTC. The volume inequality of the known scheme fails for d >= 8. A convex relaxation with one more identity repairs it numerically.
- 2026-12-27 07:09 UTC. The current agrees with the published d = 3 identity to rounding error.
- 2026-12-27 07:10 UTC. Relaxation passes at d = 100 on a fine grid. At d = 200 it gave 0.989 at the one point tested, which is unresolved.
- 2026-12-27 07:11 UTC. Wrote the plan.
- 2026-12-28 06:25 UTC. Prior-work search (arXiv listings, citing papers, theses, GitHub, Zenodo, web). No result found for any d >= 5. The closest is arXiv:2611.37607, Theorem 1.1, for d = 2, 3, 4. T
out:
__pycache__
check_output.txt
log.md
proof.md
runs
sources.md
src
verify.py

out/src:
quotient_test.py

work:
__pycache__
build.py
cmp.py
cmp2.py
d3.py
diag.log
diag.py
ds_120_150.log
ds_200_300.log
ds_50_60.log
ds_70_80.log
ds_90_100.log
dstar.py
ek.py
ek_20_30.log
ek_40_50.log
ek_5_6.log
ek_60_66.log
ek_70_75.log
ek_8_12.log
lb.py
lb_12.log
lb_20.log
lb_200.log
lb_5.log
lb_50.log
lb_6.log
lb_8.log
one.py
one_10_20.log
one_30_40.log
one_50_60.log
one_5_6.log
one_64_66.log
one_68_70.log
one_7_8.log
patch1.py
patch2.py
patch3.py
patch4.py
patch5.py
patch6.py
patch7.py
patch8.py
scal.py
sd.py
setup2.py
sv.py
tS1.py
tail.py
theta.py
time.log
tune.py
unif.py
v1.log
v2.log
v3a.log
v3b.log
v3c.log
v4.log
v5_15.log
v5_25.log
v5_35.log
v5_45.log
v5_5.log
v5_55.log
v6_15.log
v6_25.log
v6_35.log
v6_45.log
v6_5.log
v6_55.log
v6_65.log
v6_71.log
v7_15.log
v7_27.log
v7_39.log
v7_5.log
v7_51.log
v7_63.log
==> work/theta.py <==
import sys; sys.path.insert(0,'work')
import numpy as np
from one import data
from ek import Kof
from tune import I
from concurrent.futures import ProcessPoolExecutor
def form(D,th,K2):
    """w-scale form: K2 E0 + theta*(d/2)(G X^2-2h(cTH-aTJ)) + (1-theta) G X.B + (2/d) G P - div(jPB); returns eta needed or None"""
    d,a,c,g,G,e,h=[D[k] for k in('d','a','c','g','G','e','h')]
    LH=K2-d*th*c*h; LJ=K2+d*th*a*h; CT=K2*d*(d-1)*g*g-th*(d/2)*G
    if LH.min()<=0: return None
    j=4*K2*g*g; Dd=np.abs(8*K2*g*D['gp']-(2*d+4)*g*j)

==> work/unif.py <==
import sys; sys.path.insert(0,'out')
import numpy as np
from verify import *
def phi1(y):            # (1-e^{-y})/y decreasing, y>=0
    def p(x): return np.where(x<1e-12,1.0,-np.expm1(-x)/np.maximum(x,1e-300))
    return I(p(y.hi)*(1-1e-14)-1e-12*(y.hi<1e-12)*0-1e-12, p(y.lo)*(1+1e-14)+1e-15)
def unif(z,be,x1,sig,sz,f=.02,fJ=.03,split=.5):
    b=be/(1.0-be)
    a=1.0/(1.0+iexp(z)); c=1.0/(1.0+iexp(-z)); ac=a*c
    lc=ilog1p(iexp(-z))                          # -log c >=0
    la=lc+z
    cb=iexp(-(b*lc)); ab=iexp(-(b*la))
````

### TOOL RESULT  2026-12-28T07:38:24

````
188: In particular, no critical point of $Q_{d}$ has quotient smaller than $S_{d}$ when $d\in\{3,4\}$, and the nontrivial solutions of ( 1.10 ) with minimal $I$ are precisely the elements of $\mathcal{O}_{d}$. Together with Prop
  237: ###### Proposition 2.2 .
  416: Let $u$ be any normalized minimizer for $S_{*}$, which exists by Proposition 2.2 , and let $(P,Q)$ be as in Lemma 3.2 . By Lemma 2.1 , $\partial P,\partial Q\in L^{4/3}(\mathbb{C})$, so $P\partial Q-Q\partial P\in L^{1}(\ma
  174: with $I=Q_{d}(U)^{d}=Q_{d}(V)^{d}$ whenever $(U,V)\neq(0,0)$ (Lemma 2.3 ).
  280: ###### Lemma 2.3 .
  182: solves ( 1.10 ) with $I=S_{d}^{d}$ (Lemma 2.5 ). Let $\mathcal{O}_{d}$ denote the orbit of $\{(U_{\eta},V_{\eta}):|\eta|=1\}$ under translations, dilations, and the Kelvin transform $(U,V)\mapsto(U_{\mathcal{K}},-V_{\mathca
  324: ###### Lemma 2.5 .
  841: On the pair $(U_{\eta},V_{\eta})$ from Lemma 2.5 , we have $\lambda(x)=d/(1+|x|^{2})$, $a(x)=(1+|x|^{2})^{-1}$, $\mu(\mathbb{R}^{d})=V_{0}$, and $I=S_{d}^{d}$. Passing to polar coordinates and substituting $s=(1+r^{2})^{-1}
  559: ###### Lemma 4.2 .
  578: By Lemma 4.2 , the nonvanishing set
  593: Since $q=2+\nu>2$, the function $z\mapsto|z|^{q}$ belongs to $C^{2,\nu}(\mathbb{C}^{N_{d}})$. On $\Omega$, where $\rho>0$ and $|U|^{q}+|V|^{q}>0$, Lemma 4.2 implies that both $\lambda$ and the composite function $w(a)=\rho^
  658: ###### Lemma 4.4 .
  799: By ( 4.15 ), $\lambda^{d-1}Y=\frac{d-1}{d-2}\zeta\nabla\zeta+\lambda^{-1}(\langle c\,D_{d}\Phi_{1},\Phi_{1}\rangle+\langle c\,D_{d}\Phi_{2},\Phi_{2}\rangle)$ belongs to $C^{1,\alpha}(\Omega;\mathbb{R}^{d})$. Since $\nabla\z
  880: Since $X\in L^{2}(d\mu)$, $B,h_{d}$ are bounded and $\mu(\Omega)<\infty$, the field $Y=h_{d}(a)(B+\frac{d}{2}X)$ belongs to $C^{1}(\Omega;\mathbb{R}^{d})\cap L^{2}(d\mu)$. As $T,\Theta\in L^{1}(d\mu)$, ( 4.19 ) gives $\oper
  707: ###### Lemma 4.5 .
  783: ###### Proposition 4.6 .
  817: ###### Lemma 4.7 .
  861: With $h_{d}$ defined by Lemma 4.7 , set on $\Omega$
 1007: Thus $w_{3}$ is concave on $[0,1]$ and $|\gamma_{3}(a)|\leq\frac{1}{2}|1-2a|$, and Lemma 4.7 implies $0<h_{3}<\omega_{3}-1$ on $(0,1/2)$.
  910: ###### Lemma 5.2 .
  974: We claim that the right-hand side of ( 5.3 ) is nonnegative on $\Omega$. On $\{a(1-a)=0\}$, we have $t=0$ and $X=0$, so the right-hand side equals $3T+2|\lambda^{-1}\nabla t|^{2}\geq 0$. On $\{0<a<1\}$, put $m=\sqrt{a(1-a)}
 1069: and Lemma 5.2 at $\tau=0$ implies $6a(1-a)\mathcal{E}_{0}\geq|X|^{2}\geq 0$.
 1145: ###### Proposition 6.1 .
 1224: Thus $(U,V)$ has the same $\rho>0$, $a$, and $\lambda$ on $\mathbb{R}^{4}$ as $(U_{\pm},V_{\pm})$. By linearity of $\mathcal{T}$, we have $\mathcal{T}H=\mathcal{T}J=0$ ($T=0$). Since $\max\{1+2a\gamma_{4},\,1-2(1-a)\gamma_{
 1234: Section 3 proves Theorem 1.1 for $d=2$. Let $d\in\{3,4\}$. By Proposition 2.2 , $Q_{d}$ has a global minimizer $\psi\in\mathcal{X}_{d}\setminus\{0\}$; its normalization ( 2.3 ) satisfies $I=Q_{d}(\psi)^{d}\geq S_{d}^{d}$ by
  502: Throughout this section we fix a dimension $d\geq 3$, write $p=p_{d}$, $q=q_{d}$, and $\nu=q_{d}-2=2/(d-1)$, and let $(U,V)\in\mathcal{X}_{d}^{2}$ be a nontrivial solution of ( 1.10 ) on $\mathbb{R}^{d}$. We derive the integral identities ( 4.17 ) and ( 4.25 ). Since $\lambda$ vanishes where 
  787: (4.17)
  799: By ( 4.15 ), $\lambda^{d-1}Y=\frac{d-1}{d-2}\zeta\nabla\zeta+\lambda^{-1}(\langle c\,D_{d}\Phi_{1},\Phi_{1}\rangle+\langle c\,D_{d}\Phi_{2},\Phi_{2}\rangle)$ belongs to $C^{1,\alpha}(\Omega;\mathbb{R}^{d})$. Since $\nabla\zeta\in L^{2}(dx)$ and $X\in L^{2}(d\mu)$, we have $Y\in L^{2}(d\mu)$, 
  903: By ( 4.17 ) and ( 4.7 ),
  611: (4.7)
  727: (4.14)
  744: which is the first identity in ( 4.14 ). From ( 4.12 ), we compute
  770: Multiplying by $w(a)$, we obtain the second identity in ( 4.14 ).
  806: For any $h\in C^{1}[0,1]$, writing $h(a)(B+\frac{d}{2}X)=(h(a)/w(a))\,w(a)(B+\frac{d}{2}X)$ and using ( 4.14 ), we compute on $\Omega$
````

### TOOL CALL Bash  2026-12-28T07:38:51

````
command:
cd /WORK; rm -rf out/__pycache__
python3 -I /TOOLS/read_paper.py 2611.37607 --lines 1145-1156 | cut -c1-900
python3 - <<'E'
src=open('work/theta.py').read()
print(len(src))
E
cp work/theta.py out/src/search_theta.py; cp work/ek.py work/one.py work/tune.py out/src/; grep -n "import" out/src/{ek,one,tune,search_theta}.py | head -20; gcc --version | head -1; ls out/runs; grep -rn "notes\|plan\b" out/src | head
cat > out/README.md <<'E'
# Sharp Dirac-Sobolev inequality in dimensions d >= 5

Let D be the free Dirac operator on R^d, p = 2d/(d+1), q = 2d/(d-1), let C_d be the largest constant in ||D psi||_p >= C_d ||psi||_q, and
let S_d be the scalar value, which is the quotient of psi = (1+|x|^q)^{-(d-1)/2} eta with a constant spinor eta.

**Theorem 1.** C_d = S_d for every integer 5 <= d <= 74. The equality cases are exactly the constant-direction spinors
eta/(s^q+|x-x0|^q)^{(d-1)/2} and their Kelvin transforms (formula in `proof.md`).

**Theorem 2.** (1 - 0.27/d^3) S_d <= C_d <= S_d for every integer d >= 75.

**This is a partial result.** The question asks for the exact constant for every d >= 5. It is answered here for d = 5, ..., 74.
For d >= 75 the exact constant stays open. No counterexample is known to us.

Some values (S_d is a closed formula, so C_d is explicit): 4.87079048 < C_5 < 4.87079049, 5.30106146 < C_6 < 5.30106147,
5.69608754 < C_7 < 5.69608755, 6.06381250 < C_8 < 6.06381251, 17.85763662 < C_74 < 17.85763663.

## Claims

1. omega_d = 2 S_d^d/V_0 with V_0 = (d/2)^d |S^d| equals ((d-1)^2/d) (Gamma((d-1)/2)/Gamma(d/2))^2. Proved in `proof.md` for all d. The program
   checks the identity in exact arithmetic for 5 <= d <= 400, and it checks the printed values of S_d.
2. The one-variable conditions (I0) and (I) of `proof.md` hold for 5 <= d <= 74 (interval arithmetic).
3. The one-variable condition (II) holds for 5 <= d <= 74 (interval arithmetic). With claim 2 and the written proof this gives Theorem 1.
4. The two-variable conditions (U0), (U1), (U2) hold for all d >= 75 at once on 0 <= z <= 40, and the constant is below 0.27 (interval arithmetic). The
   range z >= 40 is done by hand in Section 6. With the written proof this gives Theorem 2.
5. The new divergence identity (Lemma 3) and the pointwise lower bound (Lemma 5) agree with explicit Clifford matrices on random jets
   (d = 5, ..., 9, floating point). The proof is written, this is only a test.
6. The interval functions contain the 50 digit mpmath values, h and G agree with quadrature, and two wrong inputs are rejected:
   d = 75 in condition (I), and d = 8 without the new field.

A PASS of claims 2 to 4 means that the inequalities hold. The step from them to the theorems is the written proof.

## Method

The minimizer is a component of a solution pair (U,V) of a critical first order system. Seo proved for all d >= 3 an identity for the ratio of energies in the
metric lambda^2 |dx|^2 and used it for d = 3 and 4. New here:

- the divergence identity of the field j(a) P B, P = a(1-a)-|B|^2. It repairs the sign of the P term, for which the known argument needs d <= 4,
- a choice of the weight K that depends on the normalized volume M, together with a one-parameter family (theta) of quadratic forms. This treats all M,
- a computer-assisted check of the resulting one-variable inequalities for 70 dimensions, and one uniform check for all d >= 75.

## Closest earlier result

J. Seo, *Sharp Dirac-Sobolev inequalities in low dimensions*, arXiv:2611.37607, Theorem 1.1: C_d = S_d for d = 2, 3, 4. The paper says: "For $d\geq 5$, the
sign estimates in this paper do not determine the sharp constant." The existence of minimizers, the identities of its Section 4 and the final classification step (Proposition 6.1), all
stated there for d >= 3, are used here.

## How to reproduce

    cd out
    python3 -I verify.py            (about 70 s on one core, needs numpy and mpmath)
    python3 -I src/quotient_test.py (optional, a floating point test of the inequality itself on random spinors)

`check_output.txt` is the saved output. `src/` also has the floating point search for the parameters. That search is not part of the proof.
The interval code adds an allowance of 4e-15 relative to exp, expm1 and log1p of numpy. This accuracy is an assumption on the library, tested in claim 6.
E
cat >> out/log.md <<'E'
- 2026-12-28 06:26 UTC. Session start. Public issue search: 0 issues on this problem.
- 2026-12-28 06:26 to 07:22 UTC. Main work, in this order. (a) New divergence identity for the field j P B (Lemma 3), tested on random jets with Clifford matrices. (b) A volume dependent
  weight K gives condition (I) near M = 1. (c) First version of condition (II) reaches d = 64. (d) The family in theta extends it to d = 74. (e) Interval checker. The first version had negative margins for d >= 26,
  because h was a difference of large integrals. Direct recursions and a mean value form for G repaired this. (f) Uniform argument for d >= 75 with the bound 0.27/d^3.
- Dead ends for d >= 75. (1) Another current for the P term gives nothing beyond Lemma 3. (2) Other test functions in the Sobolev inequality gain only at second order. (3) A quadratic field built from X has cubic
  error terms that need a pointwise bound on X, which is not available. (4) The second variation at a minimizer gives no new information near the known solutions. (5) 2026-12-28 07:35 UTC: the conserved stress tensor gives one more
  identity, but it is the same as the one for k(a) X on radial jets, and these are the bad jets.
- 2026-12-28 07:25 UTC. Full checker run. Claim 6 failed only because that Python had no mpmath. With a Python that has numpy and mpmath all six claims pass.
- 2026-12-28 07:27 UTC. Public issue search: 0 issues.
- 2026-12-28 07:36 UTC. Prior-work search repeated (citing papers of 2611.37607 and 2201.03610, three web searches on the claim, theses, personal pages and Zenodo). Nothing on d >= 5.
- 2026-12-28 07:36 UTC. First version of the independent quotient test gave wrong values for d >= 74 because the profile underflows. Rewritten with the logarithm of the profile kept apart. No random spinor is below S_d up to rounding (1e-13).
E
python3 - <<'E'
s=open('out/sources.md').read()
s=s.replace("the integral identities for all d >= 3, and the statement that d >= 5 is left open.","the statement that d >= 5 is left open. Read and used: Proposition 2.2, Lemmas 2.3, 2.5, 2.6, 4.2 to 4.7, Proposition 4.6, Lemma 5.2, Remark 5.8, Proposition 6.1 (all stated for d >= 3).")
open('out/sources.md','w').write(s)
E
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"); grep "CLAIM\|S_5" out/check_output.txt | cut -c1-130; rm -rf out/__pycache__ out/src/__pycache__; date -u
````

### TOOL RESULT  2026-12-28T07:39:58

````
1145: ###### Proposition 6.1 .
 1146: 
 1147: Let $d\geq 3$. A nontrivial solution $(U,V)\in\mathcal{X}_{d}^{2}$ of ( 1.10 ) satisfies $T=0$ and $\Theta=0$ everywhere on $\Omega$ if and only if $(U,V)\in\mathcal{O}_{d}$. Moreover, every pair $(U,V)\in\mathcal{O}_{d}$ satisfies $\Omega=\mathbb{R}^{d}$ and $\langle U,V\rangle=0$ on $\mathbb{R}^{d}$, and $\{\kappa U:\kappa>0,\ (U,V)\in\mathcal{O}_{d}\}$ coincides with the family ( 1.3 ).
 1148: 
 1149: ###### Proof.
 1150: 
 1151: Step 1: Twistor spinors and $\Omega=\mathbb{R}^{d}$. Assume $T=0$ and $\Theta=0$ on $\Omega$, so that $\mathcal{T}H=\mathcal{T}J=0$, $X=0$, and $|B|^{2}=a(1-a)$ on $\Omega$. Let $O$ be a connected component of $\Omega$.
 1152: 
 1153: We first recall (cf. [ 13 , Theorem 10] ) why any $\varphi\in C^{2}(O;\mathbb{C}^{N_{d}})$ solving $\partial_{j}\varphi=-\frac{1}{d}c_{j}D_{d}\varphi$ ($1\leq j\leq d$) has the form $\varphi(x)=A+c(x)C$ on $O$. Differentiating the $j$th equation in $x_{j}$ and summing over $j$, we find $\Delta\varphi=\frac{1}{d}\Delta\varphi$, so $\Delta\varphi=0$ and $\varphi\in C^{\infty}(O;\mathbb{C}^{N_{d}})$. Differentiating the twistor equation in $x_{k}$, multiplying on the left by $c_{j}$, and summing over $j\neq k$ using $D_{d}^{2}\varphi=0$, we obtain
 1154: 
 1155: $c_{j}\partial_{k}D_{d}\varphi=c_{k}\partial_{j}D_{d}\varphi,\qquad(d-2)\partial_{k}D_{d}\varphi=0\qquad(1\leq j,k\leq d).$
 1156: 
1946
out/src/ek.py:1:import sys; sys.path.insert(0,sys.argv[1]+'/work')
out/src/ek.py:2:import numpy as np, itertools
out/src/ek.py:3:from setup2 import setup
out/src/ek.py:4:from lb import cop
out/src/one.py:1:import sys; sys.path.insert(0,sys.argv[1]+'/work')
out/src/one.py:2:import numpy as np
out/src/one.py:3:from setup2 import setup
out/src/one.py:4:from ek import Kof
out/src/tune.py:1:import sys; sys.path.insert(0,'work')
out/src/tune.py:2:import numpy as np
out/src/tune.py:3:from one import data
out/src/tune.py:4:from ek import Kof
out/src/tune.py:5:from concurrent.futures import ProcessPoolExecutor
out/src/search_theta.py:1:import sys; sys.path.insert(0,'work')
out/src/search_theta.py:2:import numpy as np
out/src/search_theta.py:3:from one import data
out/src/search_theta.py:4:from ek import Kof
out/src/search_theta.py:5:from tune import I
out/src/search_theta.py:6:from concurrent.futures import ProcessPoolExecutor
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
quotient_test.log
exit 0
  4.87079048 < S_5 < 4.87079049, 5.30106146 < S_6 < 5.30106147, 5.69608754 < S_7 < 5.69608755, 6.06381250 < S_8 < 6.06381251, 6.73
CLAIM 1: PASS  omega_d = 2 S_d^d/V_0 = ((d-1)^2/d)(Gamma((d-1)/2)/Gamma(d/2))^2 exactly for 5 <= d <= 400, printed values of S_d
CLAIM 2: PASS  conditions (I0) and (I) hold for 5 <= d <= 74
CLAIM 3: PASS  condition (II) holds for 5 <= d <= 74 (with claim 2 and proof.md: C_d = S_d)
CLAIM 4: PASS  uniform conditions (U0)-(U2) for all d >= 75 on 0 <= z <= 40, and the constant 0.2662 < 0.27 (with proof.md: C_d >=
CLAIM 5: PASS  random jet test of Lemma 3 (gradient of P, divergence of B) and of Phi >= -eta with explicit Clifford matrices (flo
CLAIM 6: PASS  enclosures contain the 50 digit values, and the two wrong inputs are rejected
Mon Dec 28 07:39:58 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:40:13

````
command:
cd /WORK; cp work/setup2.py work/lb.py out/src/; cd out/src
for f in ek one tune search_theta setup2 lb; do sed -i -E "s#sys\.path\.insert\(0,[^)]*\)#sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))#" $f.py; done
grep -n "sys.argv\|^if __name\|work\|^import\|^from" ek.py one.py tune.py setup2.py lb.py search_theta.py | cut -c1-170; sed -n 25,60p search_theta.py; cd ../..; (time timeout 170 python3 -I out/src/search_theta.py . > work/st.log 2>&1); tail -12 work/st.log | cut -c1-200; rm -rf out/src/__pycache__
````

### TOOL RESULT  2026-12-28T07:40:13

````
ek.py:1:import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
ek.py:2:import numpy as np, itertools
ek.py:3:from setup2 import setup
ek.py:4:from lb import cop
ek.py:31:if __name__=="__main__":
ek.py:32:    for d in map(int,sys.argv[2:]):
one.py:1:import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
one.py:2:import numpy as np
one.py:3:from setup2 import setup
one.py:4:from ek import Kof
one.py:33:if __name__=="__main__":
one.py:34:    for d in map(int,sys.argv[2:]):
tune.py:1:import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
tune.py:2:import numpy as np
tune.py:3:from one import data
tune.py:4:from ek import Kof
tune.py:5:from concurrent.futures import ProcessPoolExecutor
tune.py:36:if __name__=="__main__":
setup2.py:1:import numpy as np
lb.py:1:import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
lb.py:2:import numpy as np, itertools
lb.py:3:from scal import setup
lb.py:43:if __name__=="__main__":
lb.py:44:    d=int(sys.argv[2])
search_theta.py:1:import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
search_theta.py:2:import numpy as np
search_theta.py:3:from one import data
search_theta.py:4:from ek import Kof
search_theta.py:5:from tune import I
search_theta.py:6:from concurrent.futures import ProcessPoolExecutor
search_theta.py:37:if __name__=="__main__":
    d=D['d']; K2=k*d; eta=form(D,th,K2)
    if eta is None or not np.isfinite(eta): return None
    F=lambda x: D['om']*(1-np.exp(-x/d))-eta-K2*(d-1)/d*(1-np.exp(-2*x/d/d))
    xs=np.linspace(0.002,.8,800); ok=F(xs)>0
    return (xs[ok][0],xs[ok][-1]) if ok.any() else None
def job(d):
    D=data(d); xs=np.arange(-.02,.6,.02); ok=[x for x in xs if I(D,Kof(d,x+1e-9),d/2-1)>0]
    out=[]
    for th in (.3,.5,.6,.7,.75,.8,.85,.9):
        b=[(s[0],s[1],k) for k in (np.array([.96,.98,1.,1.02,1.05])*(1+th)/2) if (s:=start(D,th,k))]
        if b: m=min(b); out.append((th,round(m[0],3),round(m[1],2),round(m[2],3)))
    return d,(ok[-1] if ok else None),out
if __name__=="__main__":
    with ProcessPoolExecutor(10) as ex:
        for r in ex.map(job,[64,66,68,70,72,73,74,75,76,78]): print(*r,flush=True)

real	0m0.074s
user	0m0.042s
sys	0m0.031s
Traceback (most recent call last):
  File "/WORK/out/src/search_theta.py", line 3, in <module>
    from one import data
  File "/WORK/out/src/one.py", line 4, in <module>
    from ek import Kof
  File "/WORK/out/src/ek.py", line 4, in <module>
    from lb import cop
  File "/WORK/out/src/lb.py", line 3, in <module>
    from scal import setup
ModuleNotFoundError: No module named 'scal'
````

### TOOL CALL Bash  2026-12-28T07:40:32

````
command:
cd /WORK; cat > out/summary.json <<'E'
{
 [setup field],
 "claim": "partial result",
 "title": "C_d = S_d (scalar value) for 5 <= d <= 74, and C_d >= (1-0.27/d^3) S_d for all d >= 75",
 "open_part": "The question asks for the sharp constant of the free Dirac-Sobolev inequality for every d >= 5. This settles it, with all equality cases, for d = 5 to 74 and gives a near-sharp bound for every d >= 75, where the exact constant stays open.",
 "builds_on": "None",
 "result": "Let D be the free Dirac operator on $\\mathbb{R}^d$, $p=2d/(d+1)$, $q=2d/(d-1)$, and let $C_d$ be the largest constant in $\\|D\\psi\\|_p\\ge C_d\\|\\psi\\|_q$. Let $S_d$ be the scalar value, the quotient of $(1+|x|^q)^{-(d-1)/2}\\eta$ with a constant spinor $\\eta$. Theorem 1: $C_d=S_d$ for every integer $5\\le d\\le 74$, and equality holds exactly for the constant-direction spinors $\\eta/(\\sigma^q+|x-x_0|^q)^{(d-1)/2}$ and their Kelvin transforms. For example $4.87079048<C_5<4.87079049$ and $17.85763662<C_{74}<17.85763663$. Theorem 2: $(1-0.27/d^3)S_d\\le C_d\\le S_d$ for every integer $d\\ge 75$. The proof adds a new divergence identity and a volume dependent family of quadratic forms to Seo's integral identities. It then reduces the claim to explicit inequalities in one variable (two variables for $d\\ge 75$), which are checked with interval arithmetic. This is a partial result: whether $C_d=S_d$ for $d\\ge 75$ stays open.",
 "checker_note": "verify.py checks the one-variable inequalities for d = 5 to 74 and the uniform inequalities for all d >= 75 (0 <= z <= 40, the rest by hand) with outward rounded interval arithmetic in about 70 seconds. It also tests the new identity on random jets with explicit Clifford matrices, tests the enclosures against mpmath, and rejects two wrong inputs. The reduction to these inequalities is a written proof.",
 "sources": [
  "J. Seo, Sharp Dirac-Sobolev inequalities in low dimensions, arXiv:2611.37607, https://arxiv.org/abs/2611.37607. Theorem 1.1 (d = 2, 3, 4), the statement that d >= 5 is open, Proposition 2.2, Lemmas 2.3, 2.5, 4.2 to 4.7, Proposition 4.6, Lemma 5.2 and Proposition 6.1 (stated for d >= 3) are used.",
  "R. L. Frank and M. Loss, A sharp criterion for zero modes of the Dirac equation, arXiv:2201.03610, https://arxiv.org/abs/2201.03610. The inequality and the remark that its optimal constant is open.",
  "Stability of spinorial Sobolev inequalities on S^n, arXiv:2508.09047, https://arxiv.org/abs/2508.09047. Introduction and Theorem 1.5, the Killing spinor family is not optimal and the best constant is called open.",
  "Explicit counterexamples to Frank-Loss optimizer conjectures for critical Dirac and vector Sobolev inequalities, arXiv:2610.15787, https://arxiv.org/abs/2610.15787. Constant spinors give the upper bound, the exact constant is not determined."
 ],
 "software": "Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
 "notes": [
  "Method: integral identities for the critical first order system in a conformal metric, a new divergence identity for the field j(a) P B, a volume dependent weight, and interval arithmetic for the remaining explicit inequalities.",
  "Hypotheses: none beyond those of the question. The existence of minimizers and the classification of the equality case are taken from arXiv:2611.37607, where they are stated for every d >= 3.",
  "Computer-assisted: the accuracy of numpy exp, expm1 and log1p is assumed to be within a relative 4e-15 and is tested against 50 digit values.",
  "Open: the exact constant for d >= 75. There the pointwise inequality fails for normalized volumes slightly above 1, so another idea is needed. No counterexample is known.",
  "Closest earlier result: J. Seo, arXiv:2611.37607, Theorem 1.1, the same equality for d = 2, 3, 4 only. New here: d = 5 to 74 with all equality cases, and the bound with relative error 0.27/d^3 for all d >= 75."
 ],
 [setup field]
}
E
python3 - <<'E'
import json,re
r=json.load(open('out/summary.json')); print(len(r['title']), ';' in json.dumps(r), len(re.findall(r'\. [A-Z]',r['result']))+1)
for f in ('README.md','proof.md','log.md','sources.md'):
    t=open('out/'+f).read(); print(f, t.count(';'), [w for w in('notes_plan.md','notes_statement.md','notes_literature.md','notes_review.md','list_issues.py','[setup file]','notes.md') if w in t])
E
grep -n ";" out/sources.md out/README.md | cut -c1-200; cat >> notes.md <<'E'
## 07:45 Checklist (step 3)
- Directions: REL allowance outward; r0/r1 factors: L* multiplied by r0, U* by r1; exponent of E: lower uses rho.hi*r1, upper rho.lo*r0. phi1 decreasing: lo from y.hi-2e-9, hi from y.lo+1e-14. Y0/2 is an upper bound for g^2 ac (tested <=). al,delta intervals from Lemma 1 (both ends). kappa': lower end -(Y0/4)e^{Y0/75}, upper x1/4. M0 lower bound -> K upper end. eta_i upper, F lower. OK.
- mpmath 50 digits: omega, exp, expm1, log1p, ring ops (claim 6), Sd by independent lgamma formula in quotient_test (1e-14).
- Printed numbers: S_PRINTED tested as strict rational inequalities; 0.27 tested > .2662; z>=40 numbers derived in Sec 6.
- PASS meaning: README says inequalities only; reduction is written proof; claim 5 only test.
- Range ends: z=0 (h=0, gamma=0, t=0: L_H=K>0), z->inf (Lemma 8, Sec 6), beta=0 (phi regular), beta=1/75 included, d=5 lowest, theta=1 (c1 absent), M=1 (kappa=d/2), M=omega.
- Model: C_d over X_d same as Seo (1.1), same p,q.
- Claim type: partial (d<=74 exact, d>=75 near-sharp). Closest: Seo Thm 1.1.
E
````

### TOOL RESULT  2026-12-28T07:40:32

````
86 False 8
README.md 0 []
proof.md 0 []
log.md 0 []
sources.md 0 []
````

### TOOL CALL Bash  2026-12-28T07:40:54

````
command:
cd /WORK; cp work/scal.py out/src/; (time timeout 170 python3 -I out/src/search_theta.py . > out/runs/search_theta.log 2>&1) 2>&1 | grep real; tail -11 out/runs/search_theta.log | cut -c1-220; rm -rf out/src/__pycache__; sed -i 's#^    python3 -I src/quotient_test.py (optional.*#&\n    python3 -I src/search_theta.py  (optional, the floating point parameter search)#' out/README.md; grep -n "search_theta" out/README.md; for f in out/src/*.py; do python3 - $f <<'E'
import ast,sys; ast.parse(open(sys.argv[1]).read())
E
done; grep -ln "user\|notes.md\|notes_plan.md" -r out; du -sh out
sed -n 95,130p out/proof.md | cut -c1-400
````

### TOOL RESULT  2026-12-28T07:40:55

````
real	0m0.745s
64 0.54 [(0.3, np.float64(0.201), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np
66 0.44 [(0.3, np.float64(0.201), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np
68 0.33999999999999997 [(0.3, np.float64(0.201), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.fl
70 0.24000000000000002 [(0.3, np.float64(0.201), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.fl
72 0.14 [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np
73 0.08 [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.05), np
74 0.039999999999999994 [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.f
75 -0.02 [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.051), 
76 None [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.109), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.051), n
78 None [(0.3, np.float64(0.202), np.float64(0.8), np.float64(0.624)), (0.5, np.float64(0.11), np.float64(0.8), np.float64(0.72)), (0.6, np.float64(0.077), np.float64(0.8), np.float64(0.768)), (0.7, np.float64(0.051), np
52:    python3 -I src/search_theta.py  (optional, the floating point parameter search)
148K	out
$\partial_k=\mathcal T_k-\frac1dc_kD$ and (1.4). The terms with $\lambda u$ and $\lambda v$ vanish, because $\langle c_jJ,c_kJ\rangle=\delta_{jk}|J|^2$ gives
$\langle F_H,c_kJ\rangle=2|J|^2\beta_k-2|J|^2\beta_k=0$, and in the same way $\langle F_J,c_kH\rangle=-2|H|^2\beta_k+2|H|^2\beta_k=0$. The terms with $\xi$ are
$\frac1d\sum_l\xi_l\bigl(\langle F_H,c_kc_lH\rangle+\langle F_J,c_kc_lJ\rangle\bigr)$. We have $\langle H,c_kc_lH\rangle=-\delta_{kl}|H|^2$, and the same for $J$. Further
$\langle c_jJ,c_kc_lH\rangle=\langle c_lc_kc_jJ,H\rangle$ and $\langle c_jH,c_kc_lJ\rangle=-\langle c_jc_kc_lJ,H\rangle$. The Clifford relations give
$c_lc_kc_j+c_jc_kc_l=2(-\delta_{kl}c_j-\delta_{kj}c_l+\delta_{lj}c_k)$. So the bracket equals
$$-4\delta_{kl}|H|^2|J|^2-4\sum_j\beta_j(-\delta_{kl}\beta_j-\delta_{kj}\beta_l+\delta_{lj}\beta_k)=-4\delta_{kl}|H|^2|J|^2+4\delta_{kl}|\beta|^2=-4\delta_{kl}F .$$
Hence $\partial_kF=\langle F_H,\mathcal T_kH\rangle+\langle F_J,\mathcal T_kJ\rangle-\frac4dF\xi_k$. Since $\frac4d\xi=4\gamma\nabla a+2\lambda^{-1}\nabla\lambda$, the derivative of $\lambda^2$ in $P=\lambda^2F$ cancels and the first formula
follows. Moreover $|F_H|^2=4|J|^4|H|^2-8|J|^2|\beta|^2+4|J|^2|\beta|^2=4|J|^2F$ and $|F_J|^2=4|H|^2F$. With $|J|^2=c/\lambda$, $F=P/\lambda^2$ and $\sum_k|\mathcal T_kH|^2=\lambda T_H$ the bound on $R$
follows from the Cauchy-Schwarz and the triangle inequality.

For the divergence use (1.3): $\operatorname{div}_\mu(jPB)=jP(-e-2d\gamma y\cdot B)+j'P\,y\cdot B+jB\cdot(R-4\gamma Py)$, and $y\cdot B=X\cdot B-\frac2d|B|^2$.

Regularity. $P$ is $C^1$ on $\Omega$, and $j$ is $C^1$ on $(0,1)$ with $|j'|\le C(ac)^{b-1}$. (At $a=1/2$, $\gamma|
[... 2406 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:41:06

````
command:
cd /WORK; cat > work/indep.py <<'E'
# independent mpmath check of conditions (I),(II),(U1),(U2) at sample points straight from proof.md formulas
import mpmath as mp, random
mp.mp.dps=25; random.seed(3)
def base(d,z):
    b=mp.mpf(1)/(d-1); a=1/(1+mp.exp(z)); c=1-a; S=a**(1+b)+c**(1+b); w=S**(1-d); gm=(c**b-a**b)/(2*S)
    acgp=-(b/2)*(c**b*a+a**b*c)/S+2*(1+b)*gm**2*a*c
    return b,a,c,S,w,gm,acgp
def om(d): return mp.mpf(d-1)**2/d*(mp.gamma(mp.mpf(d-1)/2)/mp.gamma(mp.mpf(d)/2))**2
def hG(d,z):
    o=om(d); b,a,c,S,w,gm,_=base(d,z); L=lambda x:2*mp.log(2*mp.cosh(x/2))
    F=lambda x: mp.exp(-mp.mpf(d)/2*(L(x)-L(z)))*(o-base(d,x)[4])
    h=mp.mpf(d)/2*mp.quad(F,[z,z+.1,z+.4,z+1,z+3,z+10,z+40]); hp=d/(2*a*c)*(o-w-(1-2*a)*h); return h,2*d*gm*h-hp
def test(d,z,K,th,kap):
    b,a,c,S,w,gm,acgp=base(d,z); h,G=hG(d,z); u=c**b/S; v=a**b/S; e=c*u-a*v; j=4*kap*gm**2
    acD=8*kap*gm*acgp-(2*d+4)*gm*j*a*c; LH=K-th*d*c*h; LJ=K+th*d*a*h; CT=K*d*(d-1)*gm**2-th*mp.mpf(d)/2*G
    if LH<=0: return None
    kH=d*u*u/(4*(d-1)*a); kJ=d*v*v/(4*(d-1)*c); best=None
    for f in (.0001,.001,.01,.05,.2):
        for f2 in (.0001,.003,.05,.2):
            c0=(1-f)*LH*kH+(1-f2)*LJ*kJ-CT
            if c0<=0: continue
            for q in ((1,) if th==1 else (.003,.03)):
                l=0 if th==1 else ((1-th)*G)**2/(4*(1-q)*c0)
                cp=2*G/d-4*K*(d-1)/mp.mpf(d)*gm**2+e*j-2*abs(acD)/d-j*j*c*c*a/(f*LH)-j*j*a*a*c/(f2*LJ)-acD**2/(16*q*c0)+l
                if cp>0: best=min(best,l*a*c) if best is not None else l*a*c
    return best
kst=lambda d,x: (1-mp.exp(-x/d))/(1-mp.exp(-2*x/d**2))
for d in (5,9,23,48,72,73,74,75):
    x1={73:.06,74:.025,75:.02}.get(d,.12); st=[(x1,{73:.7,74:.85,75:.9}.get(d,.5),{73:.816,74:.888,75:.95}.get(d,.72))]+([(.12,.5,.72)] if d>72 else [])
    zs=[random.uniform(0,9) for _ in range(25)]+[4.8,5.2,5.6,6]; o=om(d); fac=o*d/(d-1)
    r1=all(test(d,mp.mpf(z),fac*kst(d,mp.mpf(x)),1,d-2)==0 for z in zs for x in (-.2199,x1)); out=[]
    for i,(x,th,k) in enumerate(st):
        es=[test(d,mp.mpf(z),mp.mpf(k)*d,mp.mpf(th),mp.mpf(k)*d) for z in zs]; bad=None in es; eta=max(q for q in es if q is not None)
        xe=st[i+1][0] if i+1<len(st) else d*mp.log(o)
        out.append((bad,mp.nstr(min(d*(o*(1-mp.exp(-y/d))-eta-k*(d-1)*(1-mp.exp(-2*mp.mpf(y)/d**2))) for y in (x,xe)),4)))
    print(d,'(I)',r1,'(II) failures/min dF',out,flush=True)
E
(time python3 -I work/indep.py) 2>&1 | grep -v "^$\|user\|sys"; python3 -I /TOOLS/list_issues.py PC-7512 | tail -3; date -u
````

### TOOL RESULT  2026-12-28T07:41:55

````
5 (I) True (II) failures/min dF [(False, '0.03242')]
9 (I) True (II) failures/min dF [(False, '0.02074')]
23 (I) True (II) failures/min dF [(False, '0.01125')]
48 (I) True (II) failures/min dF [(False, '0.00753')]
72 (I) True (II) failures/min dF [(False, '0.008039')]
73 (I) True (II) failures/min dF [(False, '0.003786'), (False, '0.006496')]
74 (I) True (II) failures/min dF [(False, '0.00149'), (False, '0.006423')]
75 (I) False (II) failures/min dF [(False, '0.0004273'), (False, '0.006937')]
real	0m48.709s
0 issue(s) name PC-7512
Mon Dec 28 07:41:55 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:42:04

````
command:
cd /WORK; cp work/indep.py out/src/independent_check.py
cat > out/runs/independent_check.log <<'E'
E
python3 -I out/src/independent_check.py > out/runs/independent_check.log 2>&1; tail -2 out/runs/independent_check.log
sed -i 's#^    python3 -I src/search_theta.py .*#&\n    python3 -I src/independent_check.py  (optional, conditions (I) and (II) at random points with separate mpmath code)#' out/README.md
cat >> out/log.md <<'E'
- 2026-12-28 07:41 UTC. Conditions (I) and (II) were recomputed at 29 points for d = 5, 9, 23, 48, 72, 73, 74 and 75 with separate mpmath code (quadrature for h). They hold up to d = 74. Condition (I) fails at d = 75, as expected.
- 2026-12-28 07:41 UTC. Public issue search: 0 issues. All deliverables written. Exact constant for d >= 75 stays open.
E
python3 -m json.tool out/summary.json > /dev/null && ls out out/src out/runs; grep -c ";" out/README.md out/log.md; tail -1 out/check_output.txt; echo "07:43 done, verdict [setup value] partial result" >> notes.md
````

### TOOL RESULT  2026-12-28T07:42:54

````
74 (I) True (II) failures/min dF [(False, '0.00149'), (False, '0.006423')]
75 (I) False (II) failures/min dF [(False, '0.0004273'), (False, '0.006937')]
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
independent_check.log
quotient_test.log
search_theta.log

out/src:
ek.py
independent_check.py
lb.py
one.py
quotient_test.py
scal.py
search_theta.py
setup2.py
tune.py
out/README.md:0
out/log.md:0
time 67 s
````

## ASSISTANT  2026-12-28T07:42:55

Done.

## USER  2026-12-28T07:59:59

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T08:00:03

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; sed -n 1,140p notes_review.md | cut -c1-1500
````

### TOOL RESULT  2026-12-28T08:00:03

````
Mon Dec 28 08:00:03 UTC 2026
.:
total 204
drwxrwxr-x    8 user user  4096 Dec 28 07:59 .
drwxrwxr-x 1029 user user 36864 Dec 28 07:59 ..
drwxrwxr-x    2 user user  4096 Dec 27 07:09 __pycache__
-rw-rw-r--    1 user user  5221 Dec 27 07:11 notes_statement.md
-rw-rw-r--    1 user user  3048 Dec 27 07:09 cert.py
-rw-rw-r--    1 user user   816 Dec 27 07:09 chk3.py
-rw-rw-r--    1 user user 11301 Dec 27 07:15 code_search.md
drwxrwxr-x    8 user user  4096 Dec 28 06:23 dl
drwxrwxr-x    2 user user  4096 Dec 27 07:00 input
-rw-rw-r--    1 user user  5692 Dec 27 07:09 jet.py
-rw-rw-r--    1 user user  3324 Dec 27 07:07 lp.py
-rw-rw-r--    1 user user  3976 Dec 27 07:07 lp2.py
-rw-rw-r--    1 user user  7480 Dec 28 07:42 notes.md
drwxrwxr-x    4 user user  4096 Dec 28 07:42 out
-rw-rw-r--    1 user user  4249 Dec 27 07:11 notes_plan.md
-rw-rw-r--    1 user user  5934 Dec 28 06:25 notes_literature.md
-rw-rw-r--    1 user user 12722 Dec 28 07:59 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 28 06:24 runs
-rw-rw-r--    1 user user  1197 Dec 27 07:03 scalar.py
-rw-rw-r--    1 user user  1094 Dec 27 07:04 t1.py
-rw-rw-r--    1 user user  1474 Dec 27 07:05 t2.py
-rw-rw-r--    1 user user  1486 Dec 27 07:09 t3.py
drwxrwxr-x    3 user user  4096 Dec 28 07:41 work

out:
total 108
drwxrwxr-x 4 user user  4096 Dec 28 07:42 .
drwxrwxr-x 8 user user  4096 Dec 28 07:59 ..
-rw-rw-r-- 1 user user  4070 Dec 28 07:42 README.md
-rw-rw-r-- 1 user user  3371 Dec 28 07:39 check_output.txt
-rw-rw-r-- 1 user user  3206 Dec 28 07:42 log.md
-rw-rw-r-- 1 user user 32799 Dec 28 07:38 proof.md
-rw-rw-r-- 1 user user  3871 Dec 28 07:40 summary.json
drwxrwxr-x 2 user user  4096 Dec 28 07:42 runs
-rw-rw-r-- 1 user user  1622 Dec 28 07:38 sources.md
drwxrwxr-x 2 user user  4096 Dec 28 07:42 src
-rw-rw-r-- 1 user user 34356 Dec 28 07:38 verify.py
  144  2287 12722 notes_review.md
[setup line removed]
Closest earlier result: J. Seo, "Sharp Dirac-Sobolev inequalities in low dimensions", arXiv:2611.37607, Theorem 1.1: C_d = S_d for d = 2, 3, 4 only, and "For d >= 5, the sign estimates in this paper do not determine the sharp constant."
[setup line removed]

Review run 2026-12-28, 07:43 to 07:59 UTC. Own code and logs are in `ref/`.

## Does it settle the whole question?

Question, part by part (input/problem.json):

1. "Fix an integer d >= 5 ... Determine the largest C_d for which ||D psi||_p >= C_d ||psi||_q for every psi in L^q whose distributional
   Dirac derivative belongs to L^p."
   - 5 <= d <= 74: settled. Theorem 1, C_d = S_d, with all equality cases.
   - d >= 75: partly settled. Theorem 2 gives (1 - 0.27/d^3) S_d <= C_d <= S_d. The exact value is not determined.
2. "Determine whether its sharp value [the scalar Sobolev quotient] also holds for general spinors."
   - 5 <= d <= 74: settled, yes.
   - d >= 75: not settled (the answer is yes up to a relative error 0.27/d^3).

Nothi
[... 11216 more characters cut ...]
````

## ASSISTANT  2026-12-28T08:00:17

The reviewer found no fatal errors. The real point is no. 1, the cell bounds: their note covers only the lower bound, but the upper bound in the next line has the same flaw, so I'll fix both.

### TOOL CALL Bash  2026-12-28T08:00:20

````
command:
cd /WORK; cp out/check_output.txt work/check_before_review.txt
sed -n 128,147p out/verify.py; grep -n "comparison\|convex combination\|kink\|locally Lipschitz\|c_1=(1-q)\|w_{zz}\|What is taken\|Hypotheses\|Lemma 8 (the\|let \$k=\|Let \$k=" out/proof.md | cut -c1-260; cat out/sources.md; head -16 out/README.md; python3 -I /TOOLS/list_issues.py PC-7512 | tail -3
````

### TOOL RESULT  2026-12-28T08:00:20

````
r0, r1 = 1 - 3e-15, 1 + 3e-15
    # exact ratio W(z_{i+1})/W(z_i) = exp(-(d/2) rho_i), rho_i = dz_i + 2 log1p(e^{-z_{i+1}}) - 2 log1p(e^{-z_i})
    lq = ilog1p(iexp(-I(GRID))); rho = I(dz) + 2.0 * (I(lq.lo[1:], lq.hi[1:]) - I(lq.lo[:-1], lq.hi[:-1]))
    def mm(kap, s): return np.where(kap * s < 1e-9, s, -np.expm1(-kap * s) / np.maximum(kap, 1e-300))
    for i in range(n - 1, -1, -1):
        s = dz[i]; k0 = D2 * t.lo[i] * r0; k1 = D2 * t.hi[i + 1] * r1        # slope of -log W on the cell
        mL = mm(k1, s) * r0 * (1 - 1e-9 * (k1 * s < 1e-9)); mU = mm(k0, s) * r1
        eL = np.exp(-D2 * rho.hi[i] * r1) * r0; eU = np.exp(-D2 * max(rho.lo[i], 0.0) * r0) * r1
        q = D2 * dt.hi[i] * r1; ql = D2 * dt.lo[i] * r0
        f = {"A1": (acell.lo[i], acell.hi[i]), "W1": (wm.lo[:, i], wm.hi[:, i]),
             "A2": (accell.lo[i], accell.hi[i] + q * acell.hi[i]), "W2": (wz.lo[:, i], wz.hi[:, i] + q * wm.hi[:, i])}
        nx = {"A1": (L["A1"][:, i + 1], U["A1"][:, i + 1]), "W1": (L["W1"][:, i + 1], U["W1"][:, i + 1])}
        for k in ("A1", "W1", "A2", "W2"):
            nL, nU = L[k][:, i + 1], U[k][:, i + 1]
            jl, ju = (0.0, 0.0) if k in nx else (ql * nx[k[0] + "1"][0], q * nx[k[0] + "1"][1])
            L[k][:, i] = (mL * f[k][0] + eL * (nL + jl)) * r0
            U[k][:, i] = (mU * f[k][1] * r1 + eU * (nU + ju)) * r1
            CL[k][:, i] = np.minimum(L[k][:, i], np.minimum(nL, (mL * f[k][0] + eL * nL) * r0))
            CU[k][:, i] = np.maximum(U[k][:, i], np.maximum(nU + ju, nU) * r1)
    # direct recursions for h: backward h = (d/2) int_z^inf W/W(z) (omega-w), forward from h(z=0)=0
22:**What is taken from the literature.** We use the following results of J. Seo, *Sharp Dirac-Sobolev inequalities in low dimensions*, arXiv:2611.37607.
53:  (1.2) also holds when $Y$ is only locally Lipschitz.
80:**Lemma 2.** Let $h,k$ be locally Lipschitz functions on $[0,1]$ and $G_h=2d\gamma h-h'$. Then
127:$c_0=(1-f)L_Hk_H^2+(1-f')L_Jk_J^2-C_T$ are positive, and that, with $c_1=(1-q)c_0$ and $c_2=qc_0$,
188:integrand it is a convex combination of the end value and the quotient of integrand and slope. The function $h$ is computed three times: by the first formula, by the backward recursion for $\int r(\omega-w)$, and for $z\le3$ by the forward recursion from $
192:**Lemma 7.** For $d\ge5$ and $z\ge0$ one has $|w_{zz}|\le3$.
194:*Proof.* Put $g=d\gamma$. Then $w_{zz}=2w\,[\,2(gac)^2+g\,t\,ac-g_z\,ac\,]$. Here $c^b-a^b\le bz\,c^b$, $c^b\le1$ and $S\ge2^{-b}$ give $\gamma\le\frac b22^bz\le0.149z$ and $g\le\frac{db}22^bz\le0.744z$. By Lemma 6, $g_z=\frac{db}2\cdot\frac{c^ba+a^bc}S-2(
195:$-0.28z^2ac\le g_z\le0.625$. From $ac=\frac1{4\cosh^2(z/2)}\le\frac1{4+z^2}$ we get $z\,ac\le\frac14$. So the bracket is at most $2\cdot0.0346+0.186+0.0175<0.28$ and at least $-0.16$. With $w\le2$, $|w_{zz}|\le1.12$. $\square$
197:**Lemma 8 (the last box).** Let $5\le d\le75$, $z\ge Z=600$ and $\epsilon=10^{-12}$. With $n=\frac d2+1$ one has $A_1=\frac an(1\pm\epsilon)$, $\frac{A_2}{ac}=\frac1n(1\pm\epsilon)$, $0\le W_1\le\frac{da}n(1+\epsilon)$, $\frac{2d\gamma(Z)}n(1-\epsilon)\le\
222:**The fields.** Let $\tilde h=\theta_ht$. Because $\theta_h(1+\frac1d)=1+b$, we have $-t\tilde h-\frac2dac\tilde h'=2-(1+b)t^2-\tilde\omega=w-s-\tilde\omega$. Here $G_{\tilde h}=\theta_h(2gt+2)$. Let $k=\tilde h-\sigma$, where $\sigma$ is odd in $t$ and, f
# Sources opened
- https://arxiv.org/abs/2611.37607 : sharp constant for d = 2, 3, 4, the statement that d >= 5 is left open. Read and used: Proposition 2.2, Lemmas 2.3, 2.5, 2.6, 4.2 to 4.7, Proposition 4.6, Lemma 5.2, Remark 5.8, Proposition 6.1 (all stated for d >= 3).
- https://arxiv.org/abs/2201.03610 : the inequality (8) and the sentence that its optimal constant is an open problem.
- https://arxiv.org/abs/2508.09047 : abstract. The Killing spinor family is not optimal.
- https://arxiv.org/abs/2610.15787 : abstract. The scalar profile has a smaller quotient than the Killing family.
- https://raw.githubuse
[... 2037 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:00:54

````
command:
cd /WORK; python3 - <<'E'
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/verify.py',[
("        eL = np.exp(-D2 * rho.hi[i] * r1) * r0; eU = np.exp(-D2 * max(rho.lo[i], 0.0) * r0) * r1\n        q = D2",
 "        eL = np.exp(-D2 * rho.hi[i] * r1) * r0; eU = np.exp(-D2 * max(rho.lo[i], 0.0) * r0) * r1\n        xL = np.exp(-k1 * s) * r0; xU = np.exp(-k0 * s) * r1                 # factors of the comparison functions with constant slope\n        q = D2"),
("            CL[k][:, i] = np.minimum(L[k][:, i], np.minimum(nL, (mL * f[k][0] + eL * nL) * r0))\n            CU[k][:, i] = np.maximum(U[k][:, i], np.maximum(nU + ju, nU) * r1)\n",
 "            # inside the cell: comparison function with slope k1 (lower) or k0 (upper), monotone, so its two end values suffice\n            CL[k][:, i] = np.minimum(nL, (mL * f[k][0] + xL * nL) * r0)\n            CU[k][:, i] = np.maximum((nU + ju) * r1, (mU * f[k][1] * r1 + xU * (nU + ju) * r1) * r1)\n"),
('    t0 = time.time(); ds =','    if mp is None: print("mpmath is missing: claims 1 to 5 run without it, claim 6 needs it and cannot be tested", flush=True)\n    t0 = time.time(); ds ='),
('''        bad = self_test(rng) if mp else -1; hb = 0
        for d in (5, 20, 74): i = run.index(d); hb += hG_test(d, dataset(d, i, CL, CU, F[i]), [0.01, 0.3, 1.0, 2.9, 5.7, 9.0, 20.0]) if mp else 1
''','''        bad = hb = None
        if mp:
            bad = self_test(rng); hb = 0
            for d in (5, 20, 74): i = run.index(d); hb += hG_test(d, dataset(d, i, CL, CU, F[i]), [0.01, 0.3, 1.0, 2.9, 5.7, 9.0, 20.0])
'''),
('''        print("  enclosure tests: %s failures, h and G against quadrature: %s failures" % (bad, hb))
''','''        if mp: print("  enclosure tests: %s failures, h and G against quadrature: %s failures" % (bad, hb))
        else: print("  enclosure tests: NOT RUN, mpmath is missing")
'''),
('''        print("CLAIM 6: %s  enclosures contain the 50 digit values, and the two wrong inputs are rejected" % ("PASS" if ok[6] else "FAIL"))''',
'''        print("CLAIM 6: %s  enclosures contain the 50 digit values, and the two wrong inputs are rejected" % ("PASS" if ok[6] else "FAIL" if mp else "FAIL (not tested, mpmath is missing)"))'''),
])
s=open('out/proof.md').read()
i=s.index("Inside a cell a value is between the bounds at the two ends"); j=s.index("The function $h$ is computed three times",i)
s=s[:i]+r'''Inside a cell a comparison function is used. Let $z\in[z_i,z_{i+1}]$ and $\tau=z_{i+1}-z\in[0,s]$. Let $f_0\le f\le f_1$ bound the integrand on the cell,
and let $n_0$, $n_1$ be bounds for the value at $z_{i+1}$ (for $A_2$ and $W_2$ the number $n_1$ includes the largest possible added term $\frac d2(t(z_{i+1})-t(z))A_1(z_{i+1})$ or its analogue with $W_1$). All terms are nonnegative. Since $e^{-k_1\sigma}\le W(z+\sigma)/W(z)\le e^{-k_0\sigma}$ in the cell, the value at $z$ is at least
$v_0(\tau)=f_0\frac{1-e^{-k_1\tau}}{k_1}+n_0e^{-k_1\tau}$ and at most $v_1(\tau)=f_1\frac{1-e^{-k_0\tau}}{k_0}+n_1e^{-k_0\tau}$ (for $k_0=0$ the first term is $f_1\tau$). Each of these functions is monotone in $\tau$, because it is a constant plus a multiple of an exponential, or it is affine. So it lies between its values at $\tau=0$ and $\tau=s$. The program takes
$\min(v_0(0),v_0(s))$ and $\max(v_1(0),v_1(s))$, with the factors $e^{-k_1s}$ and $e^{-k_0s}$ and not with $E_i$. '''+s[j:]
open('out/proof.md','w').write(s)
sub('out/proof.md',[
("$c_0=(1-f)L_Hk_H^2+(1-f')L_Jk_J^2-C_T$ are positive, and that, with $c_1=(1-q)c_0$ and $c_2=qc_0$,",
 "$c_0=(1-f)L_Hk_H^2+(1-f')L_Jk_J^2-C_T$ are positive, and that for some numbers $c_1,c_2>0$ with $c_1+c_2\\le c_0$ (for $\\theta=1$ only $c_2>0$ with $c_2\\le c_0$)"),
("Let $f,f'\\in(0,1)$ and $q\\in(0,1]$, with $q<1$ if $\\theta<1$. Suppose","Let $f,f'\\in(0,1)$. Suppose"),
("In Lemma 5 the numbers $f,f',q$ are taken from a finite list, separately for each cell.",
 "In Lemma 5 the program takes $c_1=(1-q)\\underline c_0$ and $c_2=q\\underline c_0$, where $\\underline c_0$ is the lower end of the enclosure of $c_0$ on the cell ($c_2=\\underline c_0$ for $\\theta=1$). The numbers $f,f',q$ are taken from a finite list, separately for each cell."),
("one has $|w_{zz}|\\le3$.","one has $|w_{zz}|\\le1.12$. (The program uses the larger number $3$.)"),
("*Proof.* By (1.3), $\\operatorname{div}_\\mu(hB)","*Proof.* The chain rule $\\nabla(h(a))=h'(a)\\nabla a$ holds almost everywhere. On a level set of $a$ the gradient $\\nabla a$ vanishes almost everywhere, so the value given to $h'$ or $k'$ at a point where the function is not differentiable does not matter.\n(The functions used below have at most finitely many such points.) By (1.3), $\\operatorname{div}_\\mu(hB)"),
("$\\ell:=G_{\\tilde h}-G_k=2g\\sigma+\\sigma_z/(ac)$.","$\\ell:=G_{\\tilde h}-G_k=2g\\sigma+\\sigma_z/(ac)$. The function $\\sigma$ is Lipschitz with kinks at $z=1.4$ and $z=3.2$. By the remark in the proof of Lemma 2 the value of $\\sigma_z$ at the kinks does not matter, and the program allows every value in $[0,\\frac{0.16}{1.8}]$ on cells that touch $[1.4,3.2]$."),
("The question of equality $C_d=S_d$ for $d\\ge75$ stays open.","The question of equality $C_d=S_d$ for $d\\ge75$ stays open.\n\n**Dependence on a preprint.** Both theorems are conditional on the results (S1) to (S5) below. They come from the preprint arXiv:2611.37607v1 (27 November 2026), which is not refereed as far as we know. We did not reprove them."),
])
sub('out/README.md',[
("# Sharp Dirac-Sobolev inequality in dimensions d >= 5\n","# Sharp Dirac-Sobolev inequality in dimensions d >= 5\n\n**Both theorems are conditional on the preprint arXiv:2611.37607v1 (J. Seo, 27 Nov 2026, not refereed as far as we know).** From it we take the existence of minimizers, the\nintegral identities of its Section 4, the Bessel bounds of its Lemma 5.2 and the classification in its Proposition 6.1. All are stated there for every d >= 3. We did not reprove them.\n"),
("tested in claim 6.\n","tested in claim 6.\nWithout mpmath the program says so, claims 1 to 5 still run, claim 6 counts as not tested and the exit code is 1.\n\nThe quotient test uses only two-channel radial spinors. It is no evidence for general spinors, and values of size -1e-14 in its log are rounding.\n\nThe margins are thin at the top of the range. For d = 74 the smallest value of d F in condition (II) is only about 0.00147, and for d = 75 condition (I) fails.\n"),
])
s=open('out/sources.md').read().split('\n')
s=[l for l in s if not (l.endswith('2508.09047 : abstract. The Killing spinor family is not optimal.') or l.endswith('2610.15787 : abstract. The scalar profile has a smaller quotient than the Killing family.'))]
s='\n'.join(s).replace("introduction, (1.15) and Theorem 1.5. The best","abstract, introduction, (1.15) and Theorem 1.5. The Killing spinor family is not optimal. The best").replace("Sections 1 and 4 in part. Constant","abstract, Sections 1 and 4 in part. The scalar profile has a smaller quotient than the Killing family. Constant")
open('out/sources.md','w').write(s)
import json
r=json.load(open('out/summary.json'))
r['result']=r['result'].replace("The proof adds a new","Both theorems are conditional on the preprint arXiv:2611.37607v1, whose existence, identity and classification results for every $d\\ge 3$ are used. The proof adds a new").replace(" It then reduces the claim to explicit"," and reduces the claim to explicit").replace("integral identities. and","integral identities and")
r['notes'][1]="Hypotheses: none beyond those of the question, but the theorems are conditional on the preprint arXiv:2611.37607v1 (not refereed as far as we know). The existence of minimizers, the integral identities, the Bessel bounds and the classification of the equality case are taken from it, where they are stated for every d >= 3."
r['notes'].insert(4,"Margins are thin at the top of the range: for d = 74 the smallest value of d F in condition (II) is about 0.00147, and for d = 75 condition (I) fails.")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
import re; print(r['result']); print(len(re.findall(r'[.] (?=[A-Z])',r['result']))+1)
E
grep -rn "2508.09047\|2610.15787" out/sources.md | wc -l
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo "exit $?") &
(mkdir -p work/nomp; cp out/verify.py work/nomp/; cd work/nomp; /TOOLS/python3 -I verify.py > o.txt 2>&1; echo "no-mpmath exit $?"; grep "mpmath\|CLAIM" o.txt | cut -c1-110) & wait
diff work/check_before_review.txt out/check_output.txt | cut -c1-200; grep CLAIM out/check_output.txt | cut -c1-60; date -u
````

### TOOL RESULT  2026-12-28T08:02:03

````
Let D be the free Dirac operator on $\mathbb{R}^d$, $p=2d/(d+1)$, $q=2d/(d-1)$, and let $C_d$ be the largest constant in $\|D\psi\|_p\ge C_d\|\psi\|_q$. Let $S_d$ be the scalar value, the quotient of $(1+|x|^q)^{-(d-1)/2}\eta$ with a constant spinor $\eta$. Theorem 1: $C_d=S_d$ for every integer $5\le d\le 74$, and equality holds exactly for the constant-direction spinors $\eta/(\sigma^q+|x-x_0|^q)^{(d-1)/2}$ and their Kelvin transforms. For example $4.87079048<C_5<4.87079049$ and $17.85763662<C_{74}<17.85763663$. Theorem 2: $(1-0.27/d^3)S_d\le C_d\le S_d$ for every integer $d\ge 75$. Both theorems are conditional on the preprint arXiv:2611.37607v1, whose existence, identity and classification results for every $d\ge 3$ are used. The proof adds a new divergence identity and a volume dependent family of quadratic forms to Seo's integral identities and reduces the claim to explicit inequalities in one variable (two variables for $d\ge 75$), which are checked with interval arithmetic. This is a partial result: whether $C_d=S_d$ for $d\ge 75$ stays open.
8
2
exit 0
[1]-  Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" )
no-mpmath exit 1
mpmath is missing: claims 1 to 5 run without it, claim 6 needs it and cannot be tested
CLAIM 1: PASS  omega_d = 2 S_d^d/V_0 = ((d-1)^2/d)(Gamma((d-1)/2)/Gamma(d/2))^2 exactly for 5 <= d <= 400, pri
CLAIM 2: PASS  conditions (I0) and (I) hold for 5 <= d <= 74
CLAIM 3: PASS  condition (II) holds for 5 <= d <= 74 (with claim 2 and proof.md: C_d = S_d)
CLAIM 4: PASS  uniform conditions (U0)-(U2) for all d >= 75 on 0 <= z <= 40, and the constant 0.2662 < 0.27 (w
CLAIM 5: PASS  random jet test of Lemma 3 (gradient of P, divergence of B) and of Phi >= -eta with explicit Cl
  enclosure tests: NOT RUN, mpmath is missing
CLAIM 6: FAIL (not tested, mpmath is missing)  enclosures contain the 50 digit values, and the two wrong input
[2]+  Done                    ( mkdir -p work/nomp; cp out/verify.py work/nomp/; cd work/nomp; /TOOLS/python3 -I verify.py > o.txt 2>&1; echo "no-mpmath exit $?"; grep "mpmath\|CLAIM" o.txt | cut -c1-110 )
10c10
<   d=48 {'I0': 0.5788, 'x0': -0.21974, 'I_hi': True, 'I_lo': True, 'eta*d': 0.060572, 'F*d': 0.0074538, 'okI': True, 'okII': True}
---
>   d=48 {'I0': 0.5788, 'x0': -0.21974, 'I_hi': True, 'I_lo': True, 'eta*d': 0.060572, 'F*d': 0.0074537, 'okI': True, 'okII': True}
31c31
< time 67 s
---
> time 66 s
CLAIM 1: PASS  omega_d = 2 S_d^d/V_0 = ((d-1)^2/d)(Gamma((d-
CLAIM 2: PASS  conditions (I0) and (I) hold for 5 <= d <= 74
CLAIM 3: PASS  condition (II) holds for 5 <= d <= 74 (with c
CLAIM 4: PASS  uniform conditions (U0)-(U2) for all d >= 75 
CLAIM 5: PASS  random jet test of Lemma 3 (gradient of P, di
CLAIM 6: PASS  enclosures contain the 50 digit values, and t
Mon Dec 28 08:02:03 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:02:13

````
command:
cd /WORK; cat >> out/log.md <<'E'
- 2026-12-28 08:02 UTC. Revision after a review report that found no error in the mathematics. Changes: (1) The bounds inside a cell for the integrals A1, W1, A2, W2 were justified by a wrong sentence (constant slope). The report named the lower bound. The upper bound had the
  same gap. Both now use comparison functions with constant slope, in the program and in Section 5. (2) Lemma 5 allows any c_1 + c_2 <= c_0, which is what the program uses. (3) A remark on the kinks of the Lipschitz functions was added in Lemma 2 and Section 6. (4) The README, the proof
  and the result file say at the start or in the notes that both theorems are conditional on arXiv:2611.37607v1. (5) The program says when mpmath is missing. This was tested with a Python without mpmath: claims 1 to 5 pass, claim 6 is reported as not tested, exit code 1. (6) Lemma 7 states the bound 1.12 that
  it proves. (7) The README says what the quotient test does not show. (8) Double entries in the source list were merged. (9) The thin margins at d = 74 are stated.
- 2026-12-28 08:02 UTC. Checker rerun: all six claims pass, exit code 0. The only changed number is the margin d F at d = 48, now 0.0074537 (before 0.0074538). Public issue search: 0 issues.
E
echo "## 08:03 notes_review.md points 1-9 fixed (10 = remark, already stated); checker 6 PASS; still partial result" >> notes.md
python3 -m json.tool out/summary.json >/dev/null && echo json ok
grep -c ";" out/README.md out/proof.md out/log.md out/sources.md; grep -c ";" out/summary.json; grep -rln "notes_review.md\|notes.md\|notes_plan.md\|notes_statement.md\|notes_literature.md\|[setup file]" out; ls out; sed -n '/^\*Recursions/,/^\*\*Lemma 7/p' out/proof.md | cut -c1-330; grep -n "c_1\|c_2" out/proof.md | cut -c1-260
````

### TOOL RESULT  2026-12-28T08:02:13

````
json ok
out/README.md:0
out/proof.md:0
out/log.md:0
out/sources.md:0
0
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
*Recursions.* From $z_{i+1}$ to $z_i$ each integral is the cell part plus the factor $E_i=W(z_{i+1})/W(z_i)$ times the value at $z_{i+1}$. For $A_2$ and $W_2$ one adds $E_i\frac d2(t(z_{i+1})-t(z_i))$ times $A_1(z_{i+1})$ or $W_1(z_{i+1})$. The factor is computed from the exact formula
$E_i=\exp\bigl(-\frac d2[z_{i+1}-z_i+2\log(1+e^{-z_{i+1}})-2\log(1+e^{-z_i})]\bigr)$. The integral of $r$ over a cell of length $s$ lies between $(1-e^{-k_1s})/k_1$ and $(1-e^{-k_0s})/k_0$, where $k_0\le\frac d2t\le k_1$ on the cell. Inside a cell a comparison function is used. Let $z\in[z_i,z_{i+1}]$ and $\tau=z_{i+1}-z\in[0,s]
and let $n_0$, $n_1$ be bounds for the value at $z_{i+1}$ (for $A_2$ and $W_2$ the number $n_1$ includes the largest possible added term $\frac d2(t(z_{i+1})-t(z))A_1(z_{i+1})$ or its analogue with $W_1$). All terms are nonnegative. Since $e^{-k_1\sigma}\le W(z+\sigma)/W(z)\le e^{-k_0\sigma}$ in the cell, the value at $z$ is at 
$v_0(\tau)=f_0\frac{1-e^{-k_1\tau}}{k_1}+n_0e^{-k_1\tau}$ and at most $v_1(\tau)=f_1\frac{1-e^{-k_0\tau}}{k_0}+n_1e^{-k_0\tau}$ (for $k_0=0$ the first term is $f_1\tau$). Each of these functions is monotone in $\tau$, because it is a constant plus a multiple of an exponential, or it is affine. So it lies between its values at $\
$\min(v_0(0),v_0(s))$ and $\max(v_1(0),v_1(s))$, with the factors $e^{-k_1s}$ and $e^{-k_0s}$ and not with $E_i$. The function $h$ is computed three times: by the first formula, by the backward recursion for $\int r(\omega-w)$, and for $z\le3$ by the forward recursion from $h(z=0)=0$. The intersection is used. In the last two th
(mean of $f=\frac d2(\omega-w)$) times (integral of the weight $r$), with an error at most $\frac s4\operatorname{osc}(r)\operatorname{osc}(f)$ (Grüss inequality). The mean of $f$ is $\frac12(f(z_i)+f(z_{i+1}))$ with an error at most $\frac{s^2}{12}\sup|f_{zz}|\le\frac{s^2d}8$ by Lemma 7. The function $G$ is also computed three
times: by the formula of Lemma 6, by $2d\gamma h-h'$, and by the mean value form $G(z)\in G(z_i)+[0,s]\cdot G_z(\text{cell})$.

**Lemma 7.** For $d\ge5$ and $z\ge0$ one has $|w_{zz}|\le1.12$. (The program uses the larger number $3$.)
130:$c_0=(1-f)L_Hk_H^2+(1-f')L_Jk_J^2-C_T$ are positive, and that for some numbers $c_1,c_2>0$ with $c_1+c_2\le c_0$ (for $\theta=1$ only $c_2>0$ with $c_2\le c_0$)
131:$$\tfrac2dG-4K\tfrac{d-1}d\gamma^2+ej-\tfrac2dac|\mathcal D|-\frac{j^2c^2a}{fL_H}-\frac{j^2a^2c}{f'L_J}-\frac{(ac\mathcal D)^2}{16c_2}+\frac{(1-\theta)^2G^2}{4c_1}>0 .\tag{3.2}$$
132:Then $\Phi\ge-\eta$ at every point of $\Omega$ where $a$ takes this value or the value $1-a$, with $\eta=\frac{(1-\theta)^2G^2ac}{4c_1}$. (For $\theta=1$ the terms with $c_1$ are absent and $\eta=0$.) If $\theta=1$ and $\Phi=0$ at the
140:$f'L_Jp_2^2-2ja\sqrt c\varpi p_2\ge-\frac{j^2a^2c}{f'L_J}\varpi^2$, $c_2x^2-\frac{ac}2|\mathcal D|\varpi x\ge-\frac{(ac\mathcal D)^2}{16c_2}\varpi^2$ and
141:$c_1x^2-(1-\theta)|G||B|x\ge-\frac{(1-\theta)^2G^2}{4c_1}(ac-\varpi^2)$. The sum is at least $-\eta$ plus the left side of (3.2) times $\varpi^2$. If $\theta=1$ and $\Phi=0$, then (3.2) forces $\varpi=0$, and then
177:cell all functions of $a$ are enclosed by intervals. For $S$ and $w$ the values at the two end points are used (monotonicity). In Lemma 5 the program takes $c_1=(1-q)\underline c_0$ and $c_2=q\underline c_0$, where $\underline c_0$ is the lower end of the
````

## ASSISTANT  2026-12-28T08:02:15

Done.
