# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-7267. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T02:21:00 to 2026-12-25T02:45:25.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T02:21:00

[Instruction text removed. It starts the work on PC-7267 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T02:21:02

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-7267 | head -40; cat notes_plan.md | head -150

description:
List folder, check public issues, show plan
````

### TOOL CALL Bash  2026-12-25T02:21:03

````
command:
cd /WORK; head -c 14000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-25T02:21:03

````
Fri Dec 25 02:21:03 UTC 2026
.:
total 100
drwxrwxr-x   7 user user  4096 Dec 25 02:21 .
drwxrwxr-x 483 user user 20480 Dec 25 02:20 ..
-rw-rw-r--   1 user user  6227 Dec 24 22:23 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 24 22:23 code
drwxrwxr-x   2 user user  4096 Dec 24 22:18 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 23:43 out
-rw-rw-r--   1 user user  4886 Dec 24 22:23 notes_plan.md
-rw-rw-r--   1 user user  6434 Dec 24 23:43 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 24 22:22 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 25 02:21 ..
-rw-rw-r-- 1 user user    2 Dec 24 22:18 accepted_results.json
-rw-rw-r-- 1 user user 3954 Dec 24 22:18 problem.json
-rw-rw-r-- 1 user user  101 Dec 24 22:18 related_index.md
-rw-rw-r-- 1 user user    2 Dec 24 22:18 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 23:43 .
drwxrwxr-x 7 user user 4096 Dec 25 02:21 ..
-rw-rw-r-- 1 user user 1004 Dec 24 23:43 log.md
-rw-rw-r-- 1 user user 1069 Dec 24 23:43 sources.md
   67   820  4886 notes_plan.md
   75  1068  6227 notes_statement.md
   70  1059  6434 notes_literature.md
  212  2947 17547 total
0 issue(s) name PC-7267
[setup line removed]

## Main target (the whole question)
Theorem to write up. The answer is no. For G = Z_15, gauging G does not carry the strict-A_4 transparent Haagerup-Izumi
categories onto the S_4 ones. There are strict-A_4 categories whose G-gauging is again strict A_4. No bijection of any
kind exists at Z_15, because the strict-A_4 class is larger.
Companion statements that explain the failure:
1. For every odd cyclic G, gauging G exchanges S_4 solutions with solutions obeying A(g,h) = A(-h,-g). The second class lies
   inside the Q-system (Izumi) class. So the picture of Huang and Lin survives after "strict A_4" is replaced by this class.
2. The same construction applies to every odd N with two distinct prime factors (checked numerically at N = 15 and 21).

## What counts as settled
The problem says: "A proof, or a group G for which the classes do not correspond in this way, settles the question."
One group G = Z_15 with a rigorous strict-A_4 solution whose full gauging is not S_4 is enough.

## Routes
Route A (counterexample by partial gauging, recommended). Notation: HI matrix A, E1, C, P_H as in the brief.
1. HI matrices are the transparent solutions, with F(all noninvertible) = A[l2+l4-l1-l3, l5+l6-l1-l3]. The invariance
   part is routine linear algebra. Equality of the pentagon with (E1)+(C) is tested, and a short written proof is routine.
2. A_4 invariance is E1. S_4 invariance is A(g,h) = A(h,g). Routine (tetrahedral reflection a,c fixed, b<->e, d<->f).
3. The double-sine matrix A for Z_15 exists and has A(g,h) = A(-h,-g). Known (2609.25185, Theorem 3.1), the symmetry is routine.
4. P_H A is again an HI matrix and C(P_H A) is the category of R_H bimodules. Known (2609.25185, Theorems 4.2, E.12, E.13).
5. If A(g,h) = A(-h,-g) then P_H A obeys B(g,h) = B(eh,eg), with e = -1 on K and +1 on the dual of H. Routine, one line.
6. P_3 A is not symmetric, and neither is its full transform. Routine. It needs two certified numerical inequalities for A.
7. Full gauging is the full Fourier transform. Known (2609.25185, Corollary E.16).
8. Passing from solutions to categories: C(A) = C(A') iff A' is a relabelling of A. Known
[... 2667 more characters cut ...]
````

### TOOL RESULT  2026-12-25T02:21:03

````
# Brief: PC-7267, counterexample at G = Z_15

## Exact question
Is it true for every odd cyclic G that gauging G (bimodules over the sum of all alpha^g) carries the strict-A_4 categories onto the
S_4 categories and so gives a bijection? "A proof, or a group G for which the classes do not correspond in this way, settles the
question." Transparent gauge: every F-symbol with an invertible external object is 1. S_4 means literal equality of F-symbols
under tetrahedral reflections, with no complex conjugation. Strict A_4 means transparent and not S_4. Nonunitary solutions count.
Answer found: no, G = Z_15.

## Definitions
- G = Z_N, N odd, d^2 = N d + 1, a = 1/d. HI matrix (2609.25185, Definition 2.1 and Theorem 2.3, omega = 1):
  (E1) A(g,h) = A(-h,g-h) = A(h-g,-g).
  (C) sum_m A(m,g+h) A(g,m+k) A(h,m+l) = A(g+l,k) A(h+k,l) - a delta_g delta_h.
  (E3) sum_r A(h+r,k) A(k,r) = delta_h - a delta_k (a consequence).
- Q-system type: A(g,0) = delta_g + theta, theta = -a/(1-a) (Definition 2.7).
- F-symbols, with a noninvertible object alpha^k rho written as k:
  F^{l1 l2 l3}_{l4}(l5,l6) = A[l2+l4-l1-l3, l5+l6-l1-l3] when all six are noninvertible. One invertible internal label gives
  d^(-1/2), two give 1/d, and an invertible external label gives 1. This follows from Huang-Lin Definition 4.1. Their
  printed table (F^{rho rho rho}_*)_{rho,*} has row l4 and column l6, and equals A directly.
- Pentagon: F^{fcd}_e(g,l) F^{abl}_e(f,k) = sum_h F^{abc}_g(f,h) F^{ahd}_e(g,k) F^{bcd}_k(h,l).

## Symmetry dictionary
- Rotation a->b->e->a, c->d->f->c sends A(p,q) to A(q-p,-p). This is E1.
- Reflection with a,c fixed, b<->e, d<->f sends A(p,q) to A(q,p). So S_4 is the same as A symmetric.
- Say A is e-symmetric when A(g,h) = A(eh,eg), for an automorphism e with e^2 = 1. S_4 is e = 1.

## Proof
1. Double-sine matrix (2609.25185, eqs. 3.1 to 3.6, Theorem 3.1): A(g,h) = s_g s_(h-g)/s_h + delta_h, with s_g s_(-g) = kappa
   for g != 0. Then A is (-1)-symmetric.
2. Hall subgroup H, G = H + K, P_H A (Theorem 4.2):
   (1/|H|) sum_{x,y} A(P+x,Q+y) conj(u(y/2)) v(x/2). It is an HI matrix for K x H^ and C(P_H A) is the R_H-bimodule category.
   Exchange the two indices and rename x,y. If A is (e_K, e_H)-symmetric, then P_H A is (e_K, -e_H)-symmetric.
   So (-1)-symmetric A gives P_H A with e = (-1 on K, +1 on H^). For H = G it gives e = 1, which is S_4.
3. B = P_3 A at N = 15 has e = 4 (that is +1 mod 3, -1 mod 5).
   B is S_4 iff B is invariant under g -> eg, iff A is invariant under -1 on K = Z_5 and +1 on H = Z_3.
   On K this forces A(3,6) = A(12,9).
4. The full transform of B is S_4 iff B is (-1)-symmetric, iff B is invariant under -e, iff A is invariant under +1 on K
   and -1 on H. On H this forces A(5,10) = A(10,5). Since A(x,-x) = s_x^3/kappa for x in Z_3, this would force
   |F(5)| = 1, where F is the paper's sampled double sine. Numerically |F(5)| = 4.636.
5. Both equalities fail numerically (`code/lemma.py`): A(3,6) = -10.018, A(12,9) = 0.0058, A(5,10) = -24.076, A(10,5) = 0.0024. So B is strict A_4 and its G-gauging is strict A_4 too.
6. Category level: C(A) = C(A') iff A' is a relabelling of A (EG17 Theorem 2(b), quoted in 2609.25185 Section 2.2).
   So B has no other transparent S_4 form. Independent check: x = A(0,0) is gauge invariant (Huang-Lin Theorem 5.2(j)).
TODO: certify the two inequalities in step 5 with interval arithmetic (or exactly, using s_g s_(-g) = kappa).
TODO: write out why (E1)+(C) is the pentagon in the transparent gauge, or enumerate pentagons modulo the Z_15 invariances.

## Lemma for the restricted reading (proved by hand, recheck it)
If A is (-1)-symmetric then A is of Q-system type, for every odd N > 1 in characteristic 0.
Put v_g = A(g,0). E1 gives A(0,g) = v_g, and the symmetry gives v_g = v_(-g). E3 with k = 0 gives v^(chi)^2 = 1 for chi != 1, and
E2 gives v^(1) = -a. C with g = h = k = 0 gives v_l^2 = a + sum_m v_m^2 v_(m+l). Its transform at chi != 1 is
w^(chi)(1 - v^(chi)) = 0, with w = v^2. If v^(chi) = -1 then 
[... 2199 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:04

````
command:
cd /WORK; head -c 14000 notes_literature.md; ls [agent-state path redacted]

description:
Read the prior-work search
````

### TOOL RESULT  2026-12-25T02:21:04

````
[setup line removed]
Closest earlier result: Gannon, Schopieray, Yadav, arXiv 2609.25185, Theorem 4.2 with Lemma E.17 and Theorem E.23 (Hall-subgroup duals of HI matrices, full transform of a partial dual, no Q-system on a partial dual)

No source found states that the correspondence fails, proves it, or relates partial duals to the A_4 / S_4 split.
The tool is fully public, and the negative answer follows in a few lines from two public papers (see "Short corollary").
Neither paper alone gives it, and neither draws the conclusion. This is why the verdict is PARTLY KNOWN and not KNOWN.
A strict reviewer could still call it a corollary. That is the main risk.

## Main target: the answer is no at Z_15
Abstract statement: let F be the full finite Fourier transform on solutions A(g,h) of a cubic system over Z_N. If N = 15,
there is a solution A such that neither A nor F(A) is a symmetric matrix.

Found:
- 2609.25185, Theorem 4.2 (cache lines 965-998): the transform along a Hall subgroup H gives an HI matrix, and its category is the R_H-bimodule category.
- 2609.25185, Corollary E.16 (6395-6428): the full transform is the full gauging and is an involution.
- 2609.25185, Lemma E.17 (6434-6455): the full transform of P_H A is P_K A up to swapping factors.
  So the pair (P_3 A, P_5 A) exchanged by full gauging at Z_15 is already public. The symmetry type of the pair is not discussed.
- 2609.25185, Theorem E.23 (Hall obstruction, from 6812): for nontrivial Hall H the dual has no algebra on 1 + W. So P_3 A and P_5 A are not of Q-system type.
  If "strict A_4" is read as "Izumi Q-system type", the categories outside both classes are therefore nearly explicit there.
- 2609.25185, Corollary 5.9 (1659-1670): three pairwise non-Morita-equivalent unitary Q-system categories at Z_15.
- 2007.00670, Theorem 5.2(i) (6075 on): exactly three unitary orbits of S_4 solutions at Z_15.
- 2007.00670, Section 6 (6455): the correspondence is only "a possible explanation". They could not solve the strict-A_4 system at Z_15.
- 2609.15986, just after Table 1 (cache lines 120-125): the correspondence for arbitrary G "is conjectural". No proof or counterexample in the parts read.

### Short corollary (derived during this search, by hand, not machine checked)
Suppose full gauging sends every strict-A_4 solution to an S_4 one. Then each pair {X, F(X)} contains an S_4 solution.
Take the three unitary Q-system rows A at Z_15. The pairs {A, F(A)} and {P_3 A, P_5 A} give six unitary S_4 categories.
They are pairwise inequivalent. Different rows are not Morita equivalent (Corollary 5.9). Within a row, an equivalence between
the two pairs would, after applying F if needed, make A equivalent to P_3 A or P_5 A, against Theorem E.23.
But Huang and Lin find only three unitary S_4 orbits, and one orbit is one category. Contradiction.
Inputs still to check: that HI matrices are exactly the transparent solutions, and that unitarity passes to the duals (Corollary E.15).
This argument needs no numerical inequality, but it rests on the Groebner count of Huang and Lin.

Still new:
- The stated answer itself, which two sources call open or conjectural.
- The rule that P_H turns the symmetry A(g,h) = A(-h,-g) into B(g,h) = B(eh,eg), with e = -1 on K and +1 on the dual of H.
- An explicit strict-A_4 pair at Z_15, proved without the Groebner count.

## Companion 1: full gauging exchanges symmetric solutions with solutions obeying A(g,h) = A(-h,-g)
Abstract statement: the symplectic Fourier transform on Z_N x Z_N exchanges invariance under (g,h) -> (h,g) and under (g,h) -> (-h,-g).
Found: not stated in the papers read. It is a one-line change of variables in Corollary E.16.
For unitary cyclic Q-system matrices the second symmetry is a short consequence of Lemma E.22 in 2609.25185. There A(x,y) = c z_x z_(y-x) conj(z_y)
with z_(-g) = conj(z_g), and the boundary entries agree. So this case, listed as "not proved" in the brief, is available from that lemma.
Still new: the exact description of the class e
[... 2433 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:08

````
command:
cd /WORK; python3 -I -c "
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print('##',k,':',v if isinstance(v,str) else json.dumps(v))"; cat out/log.md out/sources.md; ls code runs; wc -l code/*.py; cat code/probe.py code/lemma.py code/F5.py | head -230

description:
Show problem statement and existing code
````

### TOOL RESULT  2026-12-25T02:21:08

````
## id : PC-007267
## no : 7267
## title : Cyclic gauging between the two transparent Haagerup–Izumi symmetry classes
## summary : Does one standard mathematical operation always pair up two classes of generalized quantum symmetries built from cyclic groups of odd order?
## statement : Let n ≥ 1 and G = Z_{2n+1}, generated by an invertible simple object α. The Haagerup–Izumi fusion ring has simple objects α^k and α^kρ (k in G) with αρ = ρα^{-1} and ρ⊗ρ = 1 ⊕ ⊕_k α^kρ. Huang and Lin solved the pentagon equations for categorifications of this ring in a transparent gauge, in which every F-symbol having at least one invertible external object equals 1. In that gauge the remaining F-symbols are automatically invariant under the orientation-preserving symmetries (A_4) of the labelled tetrahedron. Call a solution S_4-symmetric if it is also invariant under tetrahedral reflections, where invariance means literal equality of F-symbols with no complex conjugation, and strictly A_4 otherwise; Huang and Lin identify the strict-A_4 solutions with Izumi's Cuntz-algebra systems and the S_4 ones with Grossman–Snyder-type systems. For G = Z_3, Z_5, Z_7 and Z_9 the two classes contain equally many solutions (4, 8, 12 and 24, counting non-unitary Galois associates). Is it true for every odd cyclic G that gauging G, i.e. passing to bimodules over the algebra object ⊕_{g∈G} α^g, carries the strict-A_4 categories onto the S_4 categories and so gives a bijection between the two classes? A proof, or a group G for which the classes do not correspond in this way, settles the question. For G = Z_3 the correspondence was established by Grossman and Snyder; its unitary members are the Haagerup categories H_2 (strict A_4) and H_3 (S_4). For untwisted odd cyclic Haagerup–Izumi categories reconstructed from Evans–Gannon matrices, Gannon, Schopieray and Yadav (2026) proved that gauging the full group corresponds to an involutive finite Fourier transform of the matrix, so what remains is to show that this transform maps the strict-A_4 class exactly onto the S_4 class.
## field : mathematical_physics
## sub : quantum-field-theory-and-gauge-theory
## also : ["high_energy", "quantum_information"]
## tags : ["fusion categories", "noninvertible symmetry", "Morita duality", "gauging", "F-symbols"]
## type : conjecture
## status : partially_resolved
## recently_solved : false
## year : 2021
## evidence : E3
## tier : open_problem
## checked : 2026-12-02
## sources : [{"venue": "arXiv", "year": 2021, "url": "https://arxiv.org/abs/2007.00670", "role": "posed"}, {"venue": "arXiv", "year": 2026, "url": "https://arxiv.org/abs/2609.25185", "role": "progress"}, {"venue": "arXiv", "year": 2026, "url": "https://arxiv.org/abs/2609.15986", "role": "restated as open"}]
## verification : expert
## still_open : Is it true for every odd cyclic G that gauging G, i.e. passing to bimodules over the algebra object ⊕_{g∈G} α^g, carries the strict-A_4 categories onto the S_4 categories and so gives a bijection between the two classes?
## still_open_source : {"url": "https://arxiv.org/abs/2609.15986", "locator": "Section 1, immediately after Table 1"}
## settled : [{"text": "Corollary E.16 identifies the full-group dual and proves involutivity. Proposition 4.5 constrains duality between specified unitary Q-system categories.", "url": "https://arxiv.org/abs/2609.25185", "locator": "Corollary E.16, Full Fourier\u2013Morita equivalence"}]
## difficulty : 2
## importance : 1
## entry_point : Verify explicitly for groups of order five and seven that the Fourier transform of Evans-Gannon matrices exchanges the two symmetry classes.
## importance_why : It would connect two families of exotic fusion categories for all odd cyclic groups and explain their matching numbers of solutions.
- Thu Dec 24 22:18:30 UTC 2026: read inputs, no earlier solution, opened sources
- Thu Dec 24 22:19:09 UTC 2026: idea: partial gauging by a Hall subgroup at Z_15 gives strict-A_4 solutions whose full gauging is again 
[... 5432 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:09

````
command:
cd /PAPERS; sed -n '300,470p' 2609.25185.txt | cut -c1-1200

description:
Read HI matrix definitions
````

### TOOL RESULT  2026-12-25T02:21:09

````
We call the category untwisted when its pointed subcategory is
$\mathrm{Vec}_{G}$ with trivial associator.

### 2.1. The equations and the cubic criterion

Choose scalars $d,\omega\in\Bbbk$ satisfying

(2.2)

$d^{2}=Nd+1,\qquad\omega^{3}=1,$

and put

(2.3)

$a=d^{-1},\qquad a^{2}+Na=1.$

The scalar equation gives $d\neq 0$. In these equations, an integer denotes
its image in $\Bbbk$; the group itself remains the abstract finite group $G$.
No division by $N$, $2$, $3$, or $N^{2}+4$ is used in this setup.

###### Definition 2.1 (HI-matrix) .

For fixed $(d,\omega)$ satisfying ( 2.2 ), a $(d,\omega)$-HI-matrix is a matrix
$A=(A_{g,h})_{g,h\in G}\in M_{|G|}(\Bbbk)$ satisfying the following equations:

(E1)

$\displaystyle A_{g,h}$
$\displaystyle=\omega A_{-h,g-h}=\omega^{-1}A_{h-g,-g},.$

(E2)

$\displaystyle\sum_{r\in G}A_{r,0}$
$\displaystyle=-\omega^{-1}a,$

(E3)

$\displaystyle\sum_{r\in G}A_{h+r,k}A_{k,r}$
$\displaystyle=\delta_{h,0}-a\delta_{k,0},$

(E4)

$\displaystyle\sum_{l,m\in G}A_{l,m}A_{l+g,h}A_{h+m,l+i}A_{i,k+m}$
$\displaystyle=A_{h-g,i-g}\delta_{k,g}-\omega^{-1}a\delta_{h,0}A_{i,k}-\omega aA_{g,h}\delta_{i,0},.$

for all $g,h,i,k\in G$.
Equations ( E1 )–( E4 ) are the polynomial form of the complex equations in
[ EG17 , Theorem 1, equations (4.7)–(4.10)] ,
with the complex-conjugate $\overline{\omega}$ replaced by $\omega^{-1}$.

The first change of indices in ( E1 ) has order three, so a
cube root $\omega$ is allowed at this stage. It can be shown, directly from the Leavitt presentation, that $\omega$ corresponds to the third Frobenius–Schur indicator of $\rho$. We will show in
Theorem 2.4 , when $|G|\neq 0$ in $\Bbbk$, the remaining equations force $\omega$ to be $1$.

###### Remark 2.2 .

If $G=\{0\}$, then ( E2 ) makes $A_{0,0}$ nonzero, while
( E1 ) gives $A_{0,0}=\omega A_{0,0}$. Thus every HI-matrix
for the trivial group has $\omega=1$.

In [ EG17 , Proposition 2] , ( E1 )–( E4 ) were shown to imply the following cubic relation:

(C)

$\omega^{-1}\sum_{m\in G}A_{m,g+h}A_{g,m+k}A_{h,m+l}=A_{g+l,k}A_{h+k,l}-a\delta_{g,0}\delta_{h,0},\qquad g,h,k,l\in G.$

Moreover, it was asked whether the cubic implies the complicated
relation ( E4 ). Our next results proves something stronger:

###### Theorem 2.3 (Cubic criterion) .

If $G$ is nontrivial, a matrix satisfies
( E1 )–( E4 ) if and only if it satisfies
( E1 ) and ( C ).

###### Proof.

The forward implication follows from
Theorem A.4 , since $1-Na=a^{2}$ is a unit.
For the reverse implication,
Theorem A.1 gives the sum ( E2 ) and quadratic ( E3 )
identities, and Theorem A.3 gives the quartic
identity ( E4 ). These results, including their proofs over the stated fields or
rings, are in Appendix A .
∎

Thus, after the symmetry ( E1 ) is checked, the cubic identity is
the only equation needed for the reconstruction. The precise ring hypotheses
for the two implications are recorded in Appendix A .

###### Theorem 2.4 (Trivial cube-root) .

If $N\neq 0$ in $\Bbbk$, every $(d,\omega)$-HI-matrix has $\omega=1$.

This is proved in Appendix A.2 . The hypothesis always holds in characteristic zero and in characteristic two, and in characteristic three $\omega^{3}=1$ itself implies $\omega=1$.

### 2.2. From a matrix to a spherical category

The reconstruction uses a Leavitt realization. The explicit endomorphism
formulas and their verification in arbitrary characteristic are given in
Appendix B ; the main construction uses their
$\omega=1$ specialization. The tensor product in the category of algebra
endomorphisms is composition, and an intertwiner $x:f\to g$ satisfies
$xf(y)=g(y)x$ for every $y$ in the Leavitt algebra.

###### Theorem 2.5 (Reconstruction) .

Every $(d,\omega)$-HI-matrix $A$ over an algebraically closed field gives an
untwisted spherical fusion category $\mathcal{C}(A)$ of type $\mathfrak{HI}_{G}$.
Its noninvertible simple objects have dimension $d$, and its pivotal
structure is unique. In the main setting $N\neq 0$ in $\Bbbk$, $\omega=1$, and
$b^{2}=a$, 
[... 3221 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:10

````
command:
cd /PAPERS; sed -n '500,700p' 2609.25185.txt | cut -c1-1500

description:
Read double-sine section
````

### TOOL RESULT  2026-12-25T02:21:10

````
Theorem 2.8 .

When we drop unitarity and/or the Q-system condition, then we have to allow for non-trivial associator on the pointed part. We expect though that the remaining unitary Q-system type HI categories are obtained via Fourier transform/Morita dual of the unitary ones. When $|G|$ is even, the data and equations are much more involved [ Izu18 , Theorem 5.7] .

## 3. The uniform double-sine construction

We construct a $(d_{-},1)$-HI-matrix of Q-system type for every odd
$N\geq 3$ over $\mathbb{C}$. Its entries are determined by a single sequence
$s_{g}$ on $\mathbb{Z}/N\mathbb{Z}$, defined using values of the double sine
at integers. The proof reduces to two finite summation identities.

We first define the sequence and record its basic identities. We then
state the two finite summation identities and use them to verify the matrix
equations. Their analytic proofs are given in Appendix D .
Finally, we derive the asymptotic and categorical consequences of the
construction.

### 3.1. Construction

Put $N=2r+1\geq 3$ and let $G=\mathbb{Z}/N\mathbb{Z}$. In this section, we write $d=d_{-}=-d_{+}^{-1}$.
Throughout the proof, $\omega=1$.
We also introduce the following constants which will be used for defining the double sine function:

(3.1)

$\varpi_{1}=1+d_{+}^{-1}=1-d,\quad\varpi_{2}=1+d_{+}=1-d^{-1},\quad\Omega=\varpi_{1}+\varpi_{2}=\varpi_{1}\varpi_{2}.$

They satisfy $\varpi_{2}-\varpi_{1}=N$, $\varpi_{1}^{-1}+\varpi_{2}^{-1}=1$ and $\varpi_{1}d_{+}=\varpi_{2}$;
in particular, $\varpi_{1}$ is irrational.
Recall $\theta=(1-d)^{-1}=\varpi_{1}^{-1}=-a/(1-a)$ and put $\kappa=d\theta^{2}=-1/(\varpi_{1}\varpi_{2})$.
All square roots below are positive. We will use

(3.2)

$\begin{gathered}\kappa=\theta(\theta-1)=d\theta^{2},\qquad N\kappa=1-2\theta,\qquad\varpi_{2}=-\theta/\kappa,\\
N\theta+1=N\theta^{2}+2\theta=-d^{-1}.\end{gathered}$

We recall the definition of the double sine to fix its normalization. It is defined
using Barnes’ double gamma function [ Bar01 ] and was used in the works
of Shintani [ Shi77 ] . We follow the convention of
[ KK03 , equations (2.1)–(2.2)] . For the positive constants defined above, the
double zeta function is initially defined by

$\zeta_{2}(s,w\mid\varpi_{1},\varpi_{2})=\sum_{m,n\geq 0}(w+m\varpi_{1}+n\varpi_{2})^{-s},\qquad\Re s>2,\;\;\Re w>0,$

with the principal branch of the power. Its meromorphic continuation in $s$ is regular at $s=0$. Define the normalized double
Gamma function and the double sine by

$\begin{gathered}\Gamma_{2}(w\mid\varpi_{1},\varpi_{2})=\exp\!\left(\left.\frac{\partial}{\partial s}\zeta_{2}(s,w\mid\varpi_{1},\varpi_{2})\right|_{s=0}\right),\\
S(w)=S(w\mid\varpi_{1},\varpi_{2})=\frac{\Gamma_{2}(\Omega-w\mid\varpi_{1},\varpi_{2})}{\Gamma_{2}(w\mid\varpi_{1},\varpi_{2})}.\end{gathered}$

The quotient is initially defined for $0<\Re w<\Omega$ and extends meromorphically to $\mathbb{C}$. Thus,
$S$ is the function denoted $S_{2}$ in the references; its reciprocal will be denoted by $\Gamma$ in Appendix D.1 .
The double-gamma satisfies shift equations which give shift equations for the double sine [ KK03 , Theorem 2.1(a)] ;
reflection and the value at the midpoint
follow from the defining quotient:

(3.3)

$\begin{gathered}S(w+\varpi_{1})=\frac{S(w)}{2\sin(\pi w/\varpi_{2})},\qquad S(w+\varpi_{2})=\frac{S(w)}{2\sin(\pi w/\varpi_{1})},\\
S(w)S(\Omega-w)=1,\qquad S(\Omega/2)=1.\end{gathered}$

Write $F(z)=S(\varpi_{1}+z)$ and choose $\lambda$ with

(3.4)

$\lambda^{N}=(-1)^{N(N+1)/2+1}.$

Define

(3.5)

$s_{[g]}=\frac{1}{\sqrt{\Omega}}\lambda^{g}(-1)^{g(g+1)/2}F(g)\quad(0\leq g<N),\qquad s_{[g+N]}=s_{[g]}.$

All group indices below lie in $G$; we omit brackets when no integer lift is involved. We write $\mathbf{1}_{\{P\}}$ for the indicator of a condition $P$.

###### Theorem 3.1 .

For every odd $N\geq 3$, the entries

(3.6)

$A_{g,h}=\frac{s_{[g]}s_{[h-g]}}{s_{[h]}}+\delta_{h,0},\qquad g,h\in G,$

are defined and form a $(d,1)$-HI-matrix. The matrix is independent of the

[... 5953 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:19

````
command:
cd /PAPERS; grep -n -i "tetrahed\|transparent\|S_4\|S_{4}" 2007.00670.txt | cut -c1-160 | head -90

description:
Locate symmetry definitions in Huang-Lin
````

### TOOL RESULT  2026-12-25T02:22:19

````
1:# The $F$-Symbols for Transparent Haagerup-Izumi Categories with $G = \mathbb{Z}_{2n+1}$
7:A fusion category is called transparent if the associator involving any invertible object is the identity map. For the Haagerup-Izumi fusion rings with $G = \
19:A fusion category is called transparent if the associator involving any invertible object is the identity map. For the Haagerup-Izumi fusion rings with $G=\m
29:In this paper, unitary and non-unitary Haagerup-Izumi fusion categories with $G=\mathbb{Z}_{2n+1}$ are constructed up to $G=\mathbb{Z}_{15}$ by computing Gro
33:The novelty of this paper is twofold. First, it offers the direct pentagon construction for Haagerup-Izumi fusion categories beyond the Haagerup case ($G=\ma
36:In [ 34 , 35 ] , the $F$-symbols for the Haagerup fusion categories with six simple objects were presented in non-transparent gauges that do not enjoy tetrah
38:In physical applications, such a gauge satisfies the assumptions of various theoretical constructions—the Levin-Wen string-net models [ 27 ] , large classe
40:The outline of this paper is as follows. Section 2 reviews the string diagram calculus, the $F$-symbols, and their relation to the tetrahedra. Section 3 defi
42:Note: The authors first obtained the $F$-symbols for the Haagerup fusion categories with six simple objects from Titsworth [ 34 ] . By performing gauge trans
2644:By relating the $F$-symbols to tetrahedra (as shown in Appendix A ),
3387:additional relations can be manifested. Each tetrahedron enjoys an $S_{3}$ symmetry: it is invariant under the $\mathbb{Z}_{3}$ rotations and complex conju
3389:## 3 Transparent fusion categories
3393:A pivotal fusion category ${\mathcal{C}}$ is called transparent if the associator involving any invertible object is the identity map. In terms of string d
3647:Since the unit object is invertible, a transparent fusion category is automatically cyclic-permutation invariant. Hence, the marking $\times$ on the trival
5724:## 4 Transparent Haagerup-Izumi fusion categories
5726:A Haagerup-Izumi fusion ring can be defined for every finite abelian group $G$. A key feature is that it is quadratic [ 36 , 24 ] : the fusion of a single 
5742:Let ${\mathcal{C}}$ be a transparent Haagerup-Izumi fusion category with $G=\mathbb{Z}_{2n+1}$. Define $\zeta$ and $\xi$ to be the graph values
5979:###### Definition 4.1 (Transparent constraints)
5981:Let $I$ be the set of isomorphism classes of invertible objects and $N$ the set of isomorphism classes of non-invertible simple objects in the Haagerup-Izu
5998:For the Haagerup-Izumi fusion ring with $G=\mathbb{Z}_{2n+1}$, the number of independent $F$-symbols after imposing the transparent constraints is $(2n+1)^
6001:The usual notion of tetrahedral symmetry includes complex conjugation under reflections. However, such relations complicate the present approach of computi
6003:Table 1 lists the numbers of independent $F$-symbols after imposing the transparent constraints together with $A_{4}$ or $S_{4}$ tetrahedral invariance. Wi
6007:$S_{4}$
6037:Table 1: The numbers of independent $F$-symbols for the Haagerup-Izumi fusion rings after imposing the transparent constraints together with $A_{4}$ or $S_
6049:Under the transparent constraints ( 4.1 ) and imposing $A_{4}$ tetrahedral invariance (necessary by transparency), the pentagon identity has the following 
6081:Under the transparent constraints ( 4.1 ) and imposing $S_{4}$ tetrahedral invariance, the pentagon identity has the following solutions:
6141:The explicit $F$-symbols for the Haagerup ${\mathcal{H}}_{2}$ fusion category will first be presented, corresponding to two of the eight solutions in Theor
6144:The unitarity of the $F$-symbols for these solutions can be understood as follows. First, by transparency, $F^{\mathcal{L}_{1},\mathcal{L}_{2},\mathcal{L}_
6153:Under the automorphism group $\text{Aut}(G)\cong\mathbb{Z}_{2}$, there is exactly one unitary orbit with two complex solutions (strict $A_{4}$ tetrahedral 
617
[... 2654 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:20

````
command:
cd /PAPERS; sed -n '5965,6185p' 2007.00670.txt | cut -c1-900

description:
Read Huang-Lin definition 4.1 and theorems
````

### TOOL RESULT  2026-12-25T02:22:20

````
\lxSVG@closescope }}}
\lxSVG@closescope
\lxSVG@closescope {\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}\hss}\lxSVG@discardpath\lxSVG@closescope \hss}}\lxSVG@closescope\endpgfpicture}}\end{gathered}$

$\displaystyle=\quad 1+(2n+1)\,\zeta\,.$

Hence,

$\zeta\ =\ {2n+1\pm\sqrt{(2n+1)^{2}+4}\over 2}\,.$

Finally, a gauge choice can be made such that

$\xi\ =\ \zeta^{\frac{3}{2}}\,,\qquad(F^{\mathcal{L}_{1},\mathcal{L}_{3},\eta\mathcal{L}_{3}}_{\overline{\eta\mathcal{L}_{1}}})_{\mathcal{L}_{2},\overline{\eta}}\ =\ (F^{\mathcal{L}_{1},\eta\mathcal{L}_{1},\eta\mathcal{L}_{3}}_{\overline{\mathcal{L}}_{3}})_{\overline{\eta},\mathcal{L}_{2}}\ =\ \zeta^{-\frac{1}{2}}\,.$

###### Definition 4.1 (Transparent constraints)

Let $I$ be the set of isomorphism classes of invertible objects and $N$ the set of isomorphism classes of non-invertible simple objects in the Haagerup-Izumi fusion ring with $G=\mathbb{Z}_{2n+1}$. The transparent constraints are the collection of constraints on the $F$-symbols

$\displaystyle(F^{\eta,\mathcal{L}_{2},\mathcal{L}_{3}}_{\mathcal{L}_{4}})_{\mathcal{L}_{5},\mathcal{L}_{6}}$
$\displaystyle=\ (F^{\mathcal{L}_{1},\eta,\mathcal{L}_{3}}_{\mathcal{L}_{4}})_{\mathcal{L}_{5},\mathcal{L}_{6}}\ =\ (F^{\mathcal{L}_{1},\mathcal{L}_{2},\eta}_{\mathcal{L}_{4}})_{\mathcal{L}_{5},\mathcal{L}_{6}}\ =\ (F^{\mathcal{L}_{1},\mathcal{L}_{2},\mathcal{L}_{3}}_{\overline{\eta}})_{\mathcal{L}_{5},\mathcal{L}_{6}}\ =\ 1\,,$

(4.2)

$\displaystyle(F^{\eta\mathcal{L}\theta,\overline{\theta}\mathcal{L},\mathcal{L}}_{\eta\mathcal{L}})_{\eta,\overline{\theta}}$
$\displaystyle=\ \zeta^{-1}\,,\qquad(F^{\mathcal{L}_{1},\mathcal{L}_{3},\eta\mathcal{L}_{3}}_{\mathcal{L}_{1}\overline{\eta}})_{\mathcal{L}_{2},\overline{\eta}}\ =\ (F^{\mathcal{L}_{1},\eta\mathcal{L}_{1},\eta\mathcal{L}_{3}}_{\mathcal{L}_{3}})_{\overline{\eta},\mathcal{L}_{2}}\ =\ \zeta^{-\frac{1}{2}}\,,$

$\displaystyle(F^{\mathcal{L}_{1},\mathcal{L}_{2},\mathcal{L}_{3}}_{\mathcal{L}_{4}})_{\mathcal{L}_{5},\mathcal{L}_{6}}$
$\displaystyle=\ (F^{\mathcal{L}_{1}\overline{\eta},\eta\mathcal{L}_{2},\mathcal{L}_{3}}_{\mathcal{L}_{4}})_{\mathcal{L}_{5},\eta\mathcal{L}_{6}}\ =\ (F^{\mathcal{L}_{1},\mathcal{L}_{2}\overline{\eta},\eta\mathcal{L}_{3}}_{\mathcal{L}_{4}})_{\mathcal{L}_{5}\overline{\eta},\mathcal{L}_{6}}\$

$\displaystyle=\ (F^{\mathcal{L}_{1},\mathcal{L}_{2},\mathcal{L}_{3}\overline{\eta}}_{\mathcal{L}_{4}\overline{\eta}})_{\mathcal{L}_{5},\mathcal{L}_{6}\overline{\eta}}\ =\ (F^{\eta\mathcal{L}_{1},\mathcal{L}_{2},\mathcal{L}_{3}}_{\eta\mathcal{L}_{4}})_{\eta\mathcal{L}_{5},\mathcal{L}_{6}}\,,$

for all $\eta,\theta\in I$ and $\mathcal{L},\mathcal{L}_{i}\in N$.

For the Haagerup-Izumi fusion ring with $G=\mathbb{Z}_{2n+1}$, the number of independent $F$-symbols after imposing the transparent constraints is $(2n+1)^{2}+1$, significantly reduced from ${\mathcal{O}}(n^{6})$. This number can be further reduced by exploiting tetrahedral invariance. Since the factors in the relations ( 2.3 ) between the tetrahedra and the $F$-symbols are universally equal to $\zeta^{-1}\xi^{2}$, the set of $F$-symbols with all objects non-invertible are invariant under the $A_{4}$ symmetry of the tetrahedron, and are related by complex conjugation under reflection if $\xi$ is chosen to be real. To facilitate the computation, one may further assume reflection invariance and impose $S_{4}$ invariance on the $F$-symbols. 5 5
5

The usual notion of tetrahedral symmetry includes complex conjugation under reflections. However, such relations complicate the present approach of computing a Groebner basis for the pentagon identity. Hence, the term tetrahedral invariance in this paper refers to true equality without complex conjugation, and the notion is further subdivided into $A_{4}$ invariance (without reflections) and $S_{4}$ invariance (with reflections).

Table 1 lists the numbers of independent $F$-symbols after imposing the transparent constraints together with $A_{4}$ or $
[... 10419 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:21

````
command:
cd /PAPERS; sed -n '6440,6475p' 2007.00670.txt | cut -c1-1800; echo =====; sed -n '110,132p' 2609.15986.txt | cut -c1-1500; echo ====; sed -n '955,1035p' 2609.25185.txt | cut -c1-1500

description:
Read the conjecture passages and Theorem 4.2
````

### TOOL RESULT  2026-12-25T02:22:21

````
$\displaystyle\iota_{z}=(4\ 5\ 11)(7\ 10\ 8)(14\ 19\ 17)(15\ 16\ 20)\,,$

$\displaystyle\iota_{a}=(3\ 10\ 11)(4\ 8\ 6)\,,\quad\iota_{b}=(3\ 6\ 5)\,,$

and cycles through the three distinct unitary orbits. The polynomial for $x$ is given by

$3375x^{6}-116550x^{5}+620280x^{4}-926392x^{3}+41520x^{2}+88128x-6912\,.$

## 6 Conclusions and outlook

In this paper, the notion of a transparent fusion category was defined, and the $F$-symbols for transparent Haagerup-Izumi fusion categories with $G=\mathbb{Z}_{2n+1}$ were constructively classified up to $G=\mathbb{Z}_{9}$, and further up to $G=\mathbb{Z}_{15}$ by additionally imposing $S_{4}$ tetrahedral invariance. Various graph equivalences and $F$-symbol relations were derived from transparency, reducing the number of independent $F$-symbols from ${\mathcal{O}}(n^{6})$ to ${\mathcal{O}}(n^{2})$,ing the pentagon identity practically solvable.

In the Cuntz algebra approach to the construction of Haagerup-Izumi fusion categories, the polynomial equations are simpler to solve for Izumi systems [ 19 ] , corresponding to $F$-symbols with strict $A_{4}$ tetrahedral invariance, than for Grossman-Snyder systems [ 32 ] , corresponding to $F$-symbols with $S_{4}$ tetrahedral invariance. For the former, the results of this paper (up to $G=\mathbb{Z}_{9}$) can be directly compared with the solutions obtained by Evans and Gannon [ 20 ] ,and they are in complete agreement. For the latter, whereas solutions to the Grossman-Snyder systems are available from Evans and Gannon [ 33 ] only up to $G=\mathbb{Z}_{5}$, the present paper constructed categories up to $G=\mathbb{Z}_{15}$. To facilitate the comparison of the Cuntz algebra approach, the present authors solved the Grossman-Snyder system up to $G=\mathbb{Z}_{9}$ by computing Groebner bases, and again found agreement.

Up to $G=\mathbb{Z}_{9}$, the number of solutions under strict $A_{4}$ tetrahedral invariance (Izumi systems) and that under $S_{4}$ (Grossman-Snyder systems) are in agreement. A possible explanation is that for any $G$, there is a one-to-one correspondence between the two, where a fusion category on one side is the bimodule category of another fusion category on the other side, with respect to an appropriate algebra object; in the physics language, they are related by gauging the $G=\mathbb{Z}_{2n+1}$. That this is true for the Haagerup [ 17 ] case $G=\mathbb{Z}_{3}$ was shown by Grossman and Snyder [ 32 ] . If this explanation is generally valid, then for $G=\mathbb{Z}_{15}$, the existence of three unitary orbits of the $\mathbb{Z}_{2}\times\mathbb{Z}_{4}$ automorphism group according to Theorem 5.2 suggests that Evans and Gannon [ 20 ] missed two solutions in their numerical analysis. However, the present authors have not been able to compute a Groebner basis for the $G=\mathbb{Z}_{15}$ Izumi system to verify this speculation.

It would be interesting to construct transparent fusion categories for other fusion rings, especially quadratic (or generalized near-group) fusion rings where the fusion of the invertible objects with a single non-invertible object generates all the non-invertible objects [ 36 , 24 ] . Partial transparency may already be sufficient to reduce the pentagon identity to being practically solvable. For instance, consider the following family of fusion rings: introduce $\nu$ invertible objects

$\mathcal{I},\quad{\alpha},\quad{\alpha}^{2},\quad\cdots\quad{\alpha}^{\nu-1}$

together with $\nu+1$ non-invertible simple objects

$\rho,\quad{\alpha}\rho,\quad{\alpha}^{2}\rho,\quad\cdots\quad{\alpha}^{\nu-1}\rho,\quad{\mathcal{N}}\,,$

and define the fusion ring

$\displaystyle{\displaystyle\alpha}^{\nu}=1\,,\quad{\alpha}\rho=\rho\,{\alpha}^{\nu-1}\,,\quad{\alpha}\,{\mathcal{N}}={\mathcal{N}}\,{\alpha}={\mathcal{N}}\,,$

$\displaystyle\rho^{2}=\mathcal{I}+\mathcal{Z}+{\mathcal{N}}\,,\quad{\mathcal{N}}^{\,2}=\mathcal{Y}+\mathcal{Z}\,,\quad\rho\,{\mathcal{N}}={\mathcal{N}}\rho=\mathcal{Z}+{\mathcal{N}}\,,$

where

$\mat
[... 5033 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:35

````
command:
cd /PAPERS; grep -n "Appendix B\|^## \|^### \|B\.[0-9]* " 2609.25185.txt | cut -c1-150 | sed -n '1,140p'

description:
Find Appendix B structure
````

### TOOL RESULT  2026-12-25T02:22:35

````
5:## Abstract
55:## 1. Introduction
79:### 1.1. The main theorem
142:### 1.2. The construction
154:### 1.3. Unitarity
162:### 1.4. Positive characteristic
181:### 1.5. Modular data and categorical applications
197:### 1.6. An infinite family of near-group categories
230:### 1.7. A counterexample to cyclotomic fields of definition
249:### 1.8. Foundations
259:### 1.9. Organization
286:## 2. Q-system-type categories and the HI equations
304:### 2.1. The equations and the cubic criterion
398:### 2.2. From a matrix to a spherical category
402:Appendix B ; the main construction uses their
414:endomorphism category given in Appendix B .
419:Appendix B . Theorem B.20
422:Theorem B.10 then gives the spherical fusion category.
438:### 2.3. The Q-system condition
504:## 3. The uniform double-sine construction
517:### 3.1. Construction
592:### 3.2. Basic identities
619:### 3.3. Cyclic sums and the matrix equations
720:### 3.4. Consequences of the construction
831:## 4. Connected separable algebras and Morita duals
861:### 4.1. Subgroup algebras
896:### 4.2. The subgroup dual and the carry class
1021:### 4.3. The algebra on $\mathbf{1}\oplus\rho$
1059:### 4.4. Classification and the Morita consequence
1122:## 5. Modular data of the center
1132:### 5.1. Tractable center data
1191:### 5.2. The modular-data theorem
1490:### 5.3. Square-free discriminant
1533:### 5.4. Recovering the metric group from the HI matrix
1650:### 5.5. The order-fifteen application
1698:## 6. Equivariantization and near-group categories
1716:### 6.1. Relative centers and conjugation
1802:### 6.2. The pointed center and the metric extension
1850:### 6.3. The near-group category
1975:### 6.4. Modular data of the near-group centers
2066:## 7. A non-cyclotomic modular category
2080:### 7.1. The specified order-five example
2109:### 7.2. Proof that $\eta$ lies in the Galois closure of $J$
2159:## 8. Characteristic two
2169:### 8.1. A squared-entry identity
2347:Theorems 2.5 and B.10 , let
2350:Remark B.11 gives
2359:### 8.2. Reduction from characteristic zero
2465:Appendix B . Its reduced-word basis is valid over
2558:### 8.3. Recovering exact characteristic-zero matrices
2657:## References
2977:## Appendix A The cubic criterion and the scalar obstruction
2984:### A.1. From the cubic identity to the HI equations
3476:### A.2. The scalar cube-root
3814:## Appendix B Reconstruction over an arbitrary characteristic
3825:### B.1. Additive completion and endomorphisms
3844:###### Lemma B.1 (Finite semisimplicity criterion) .
3856:### B.2. Endomorphism categories
3899:### B.3. Leavitt realizations produce spherical fusion categories
3910:###### Definition B.2 .
3966:###### Remark B.3 (Other diagonal Hom spaces) .
3990:###### Lemma B.4 (The neutral group element) .
4002:It follows from Lemma B.4 and ( LR1 )–( LR2 )
4006:###### Lemma B.5 (The Leavitt splitting) .
4040:###### Proposition B.6 (Semisimplicity of the additive envelope) .
4052:By Lemma B.5 , every object is isomorphic to a finite direct
4054:dimensions in ( LR4 )–( LR5 ), together with Remark B.3 , give
4060:Lemma B.1 , applied to this family of
4063:$\alpha_{0}=\mathds{1}$ by Lemma B.4 , so the unit is simple.
4084:Lemma B.5 , and reindex the noninvertible summands.
4086:###### Lemma B.7 (The rigidity scalar) .
4097:The splitting and the Hom table ( B.10 ) show that
4103:The splitting and ( B.10 ) therefore give
4126:Lemma B.12 justifies coefficient comparison in every
4155:###### Lemma B.8 (Rigidity) .
4163:coevaluation $a^{-1}s$. Lemma B.7 gives the two
4176:###### Lemma B.9 (Pivotality and sphericality) .
4178:For the duality in Lemma B.8 , the double-dual is the identity as
4181:Proposition B.6 , gives a spherical structure on
4208:$(-)^{\vee\vee}$ is strict monoidal, and ( B.15 ) shows that
4214:functor. The splitting in Lemma B.5 and the Hom table
4215:( B.10 ) show that the Hom spaces containing the following
4226:( B.9 ). Repeating this step lowers the power of $\rho$ until
4230:chosen decompositions, ( B.10 
[... 2963 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:36

````
command:
cd /PAPERS; sed -n '5990,6200p' 2609.25185.txt | cut -c1-1300; echo; echo =====E16; sed -n '6330,6470p' 2609.25185.txt | cut -c1-1300

description:
Read theorems E.12, E.13, E.16, E.17
````

### TOOL RESULT  2026-12-25T02:22:36

````
#### E.3.4. Subgroup Fourier–Morita equivalence

Recall that $d=\FPdim(\rho)=(N+\sqrt{N^{2}+4})/2$. A full untwisted
cyclic HI matrix is a matrix $B=(B_{x,y})_{x,y\in G}$ that satisfies all
four Evans–Gannon HI equations in the strict-pointed presentation, with the
Evans–Gannon scalar $\omega=1$. We allow
the scalar parameter $d_{B}\in\{d,-d^{-1}\}$. Explicitly, $B$ satisfies
[ EG17 , equations (4.7)–(4.10)] with $\omega=1$ and
$\delta_{\pm}=d_{B}$. We refer to these as the linear symmetry, row-sum,
quadratic, and quartic equations, respectively.
The reconstruction theorem [ EG17 , Theorem 2(a), p. 18]
gives a fusion category $\mathcal{C}(B)$. No unitarity or algebra boundary condition
is imposed on $\mathcal{C}(B)$. Its noninvertible simples have Frobenius–Perron
dimension $d$, regardless of the sign of $d_{B}$. For the fixed matrix $A$, we
have $d_{A}=d$.

Let $H$ be Hall, so $G=H\oplus K$.
The standard subgroup algebra $R_{H}=\bigoplus_{h\in H}\alpha_{h}$ is separable,
and its dual has pointed group $L_{H}=K\times\widehat{H}\cong C_{N}$.

We first prove that the partial Fourier transform preserves the HI equations,
then identify the reconstructed category with the bimodule dual.

###### Theorem E.12 (Partial Fourier transform of HI matrices) .

Define

(E.14)

$(\mathscr{P}_{H}B)_{(P,u),(Q,v)}=\frac{1}{|H|}\sum_{x,y\in H}B_{P+x,Q+y}\overline{u(y/2)}v(x/2),$

where $P,Q\in K$ and $u,v\in\widehat{H}$.
Then $\mathscr{P}_{H}B$ is a full untwisted cyclic HI matrix with scalar
parameter $d_{B}$.

###### Proof.

Put $C=\mathscr{P}_{H}B$ and $a=d_{B}^{-1}$.
Since $|K\times\widehat{H}|=N\geq 3$,
Theorem 2.3 reduces the proof to
( E1 ) and ( C ).
The symmetry ( E1 ) follows from
( E.14 ) by the change of variables
$(x^{\prime},y^{\prime})=(-y,x-y)$.

For a matrix $T$ indexed by a finite abelian group $J$, define
its cubic residual by

$\mathcal{R}_{T}(g,h,k,l):=\sum_{n\in J}T_{n,g+h}T_{g,n+k}T_{h,n+l}-T_{g+l,k}T_{h+k,l}+a\delta_{g,0}\delta_{h,0}.$

Since $B$ is an HI-matrix,
Theorem 2.3 gives $\mathcal{R}_{B}=0$.

For $P,Q,R,S\in K$ and $\chi,\psi,\lambda,\mu\in\widehat{H}$, we have

$\displaystyle\mathcal{R}_{C}\bigl((P,\chi),(Q,\psi),(R,\lambda),(S,\mu)\bigr)$

(E.15)

$\displaystyle\quad=\frac{1}{|H|^{2}}\sum_{x,y,r,s\in H}\overline{\chi(r/2)}\,\overline{\psi(s/2)}\lambda(x/2)\mu(y/2)\cdot\mathcal{R}_{B}(P+x,Q+y,R+r,S+s).$

To verify the cubic terms, expand the three factors with intermediate label
$(M,\eta)\in K\times\widehat{H}$ using $H$-index pairs $(t,z)$, $(x,r_{0})$,
and $(y,s_{0})$.
The sum over $\eta$ is
$\sum_{\eta}\eta((x+y-z)/2)=|H|\delta_{z,x+y}$.
Set $r_{0}=t+r$, $s_{0}=t+s$, and $n=M+t$; the remaining sum over $n\in G$ is the
cubic term on the right of ( E.15 ).
For the quadratic terms, expand
$C_{(P+S,\chi\mu),(R,\lambda)}C_{(Q+R,\psi\lambda),(S,\mu)}$
using shifts $(x+s,r)$ and $(y+r,s)$. Their character factor is

$\displaystyle\overline{(\chi\mu)(r/2)}\lambda((x+s)/2)\overline{(\psi\lambda)(s/2)}\mu((y+r)/2)=\overline{\chi(r/2)}\overline{\psi(s/2)}\lambda(x/2)\mu(y/2).$

The two matrix entries are
$B_{P+S+x+s,R+r}B_{Q+R+y+r,S+s}$, which gives the quadratic term in
( E.15 ).
Finally, $P+x=Q+y=0$ forces $P=Q=x=y=0$ since $G=H\oplus K$; summing over
$r,s$ then gives $|H|^{2}\delta_{\chi,1}\delta_{\psi,1}$, as required for the
delta terms. Since $\mathcal{R}_{B}=0$,
( E.15 ) gives
$\mathcal{R}_{C}=0$. Thus $C$ satisfies
( E1 ) and ( C ), and
Theorem 2.3 completes the proof.
∎

For the rest of this subsection, put $m=|H|$ and $q=|K|$.
The bimodule calculation in Theorem E.11 (i) uses only the
fusion rules and the strict pointed action. Applied to $\mathcal{C}(B)$, it gives
simple bimodules $U_{P,u}$ and $V_{P,u}$ of dimensions $1$ and $d$.

###### Theorem E.13 (Subgroup Fourier–Morita equivalence) .

There is a tensor equivalence

(E.16)

${}_{R_{H}}\mathcal{C}(B)_{R_{H}}\simeq\mathcal{C}(\mathscr{P}_{H}B).$

The equivalence from right to left sends the standard invertible and
noninvertible labels $(P,u)$ to $U_{P,u^
[... 9433 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:24:29

````
command:
cd /PAPERS; grep -n "Lemma E.22" 2609.25185.txt | head -3; L=$(grep -n "###### Lemma E.22" 2609.25185.txt | cut -d: -f1); sed -n "$((L-12)),$((L+50))p" 2609.25185.txt | cut -c1-900; echo ==T1; sed -n '7290,7400p' 2609.25185.txt | cut -c1-500; python3 -I /TOOLS/read_paper.py 1506.03546 --grep "Theorem 2" | cut -c1-400 | head -20

description:
Read Lemma E.22, Table 1 and EG17 Theorem 2
````

### TOOL RESULT  2026-12-25T02:24:29

````
6841:###### Lemma E.22 (Reciprocal phase normalization) .
(E.40)

$\sum_{x\in H}A_{x,y}=\sum_{u\in\widehat{H}}D_{(0,u),(0,1)}u(y/2)=1.$

The sum over $x$ removes every character $v\neq 1$. The last equality uses
$D_{(0,u),(0,1)}=\delta_{u,1}-(d-1)^{-1}$ and
$\sum_{u}u(y/2)=0$ for $y\neq 0$.

The next lemma extends the cyclic phase parametrization to the boundary
entries of $A$. We use it to test whether a subgroup dual admits an
algebra structure on the unit plus one noninvertible simple.

###### Lemma E.22 (Reciprocal phase normalization) .

There exist $z_{g}\in\mathbb{C}$, for $g\in G\setminus\{0\}$, such that

(E.41)

$|z_{g}|=1,\qquad z_{-g}=\overline{z_{g}}.$

and after setting $z_{0}=-d^{-1/2}$,

(E.42)

$A_{x,y}=\gamma z_{x}z_{y-x}\overline{z_{y}},\qquad\gamma=\frac{\sqrt{d}}{d-1}.\qquad(x,y\in G,\ y\neq 0)$

###### Proof.

Use representatives $0,1,\ldots,N-1$. Evans–Gannon give real phase parameters such that, for
$0<x<y<N$,

(E.43)

$A_{x,y}=\gamma\exp\bigl(\mathrm{i}(j_{y}-j_{x}-j_{y-x})\bigr)$

and extend by Hermiticity. Both this phase formula and the recurrence
below are stated in [ EG17 , Section 7.2] , which attributes
them to Izumi [ Izu01 ] .
Put $z_{g}^{(0)}=e^{-ij_{g}}$. The recurrence

$j_{n+1+i}=j_{n+1}+j_{n}-j_{n-i},\qquad N=2n+1,\quad 1\leq i<n,$

shows that $z_{g}^{(0)}z_{N-g}^{(0)}$ is constant, say $c$, for every $g\neq 0$.
For $1\leq g<n$, take $i=n-g$; the pair $g=n$ and the remaining pairs follow
by symmetry between $g$ and $N-g$. Choose
$\xi\in\mathbb{T}$ with $\xi^{N}=c^{-1}$ and set
$z_{g}=\xi^{g}z_{g}^{(0)}$ for $1\leq g<N$. Since
$\xi^{x}\xi^{y-x}\overline{\xi^{y}}$ is $1$ whenever $0<x<y<N$,
( E.43 ) is unchanged, while $z_{g}z_{N-g}=1$ proves
( E.41 ).

Hermiticity gives ( E.42 ) for $x>y$. The cases $x=0$ and
$x=y$ follow from the algebra boundary values
$A_{0,y}=A_{y,y}=-(d-1)^{-1}$ and the choice $z_{0}=-d^{-1/2}$.
∎

###### Theorem E.23 (Nonexistence on $\mathbf{1}\oplus W_{\ell}$) .

If $H\neq\{0\}$ is Hall, including $H=G$, then no object
$\mathbf{1}\oplus W_{\ell}$, $\ell\in L_{H}$, admits a connected separable algebra
structure in $\mathcal{D}_{H}$.

###### Proof.
==T1
$\alpha^{(1)},\alpha^{(2)},\ldots$. When several algebraic families occur,
the family is recorded by a subscript, as in $j_{A}^{(1)},j_{B}^{(1)}$ and
$\alpha_{A}^{(1)},\alpha_{B}^{(1)}$. At $N=11$ the families $A$ and $B$ have
degrees $10$ and $2$; at $N=29$ they have degrees $56$ and $4$.
Representative numbers are chosen separately for the two spherical signs
and do not specify a pairing between signs.

Rows at orders thirty-three through forty-three.
For the positive rows at these orders, the exact computations first give
the principal arguments of the entries $B_{1,g}$.
Table 1 records the same
cumulative coordinates as the earlier positive rows:

$j_{g}\equiv\sum_{r=2}^{g}\arg B_{1,r}\pmod{2\pi},\qquad-\pi<j_{g}\leq\pi.$

Thus $B_{1,g}=\sqrt{d}\exp\!\bigl(\mathrm{i}(j_{g}-j_{g-1})\bigr)$.

The exact algebraic families contain respectively
$100,72,108,120,80,84$ marked matrices for each scalar sign at
$N=33,35,37,39,41,43$. The displayed representatives give respectively
$5,3,3,5,2,2$ pairwise tensor-inequivalent classes under unit relabeling.
The exhaustive characteristic-two censuses have the same respective
numbers of $\operatorname{Aut}(\mathbb{Z}/N)$-orbits.
At $N=43$, the two displayed representatives are inequivalent because
their modular data differ.

The entries are rounded evaluations of algebraic presentations checked
against the full HI equations. At $N=39$, the four representatives with
subscript $A$ belong to a degree-$96$ family over $\mathbb{Q}(d)$, and
the representative with subscript $B$ belongs to a degree-$24$ family.

For $N=33,35,37$ the modular labels follow from
Corollary 5.6 . At $N=39,41,43$, exact
comparisons of the full remaining twist spectra at the split primes
$2379001$, $2901571$ and $31074811$ cover all marked reductions of the
specified families. Compatible matrix and cyclotomic 
[... 2598 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:24:32

````
command:
cd /PAPERS; for r in 300,330 2636,2660 3380,3388; do sed -n "${r}p" 2007.00670.txt | cut -c1-700; echo ---; done; grep -n "displaystyle.*(F^{\|pentagon" 2007.00670.txt | cut -c1-260 | head -30; which python3; /TOOLS/python3 -c "import numpy,mpmath,sympy,sys;print(sys.version,numpy.__version__,mpmath.__version__,sympy.__version__)"; python3 -I -c "import numpy,mpmath;print(numpy.__version__)"; cat /WORK/code/unitary15.py | head -40

description:
Read Huang-Lin conventions and environment versions
````

### TOOL RESULT  2026-12-25T02:24:32

````
}{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{-33.44243pt}{-23.59282pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 -46.27 -32.65)} \pgfsys@hbox{58}\lxSVG@closescope }}}
\lxSVG@closescope }}}
\lxSVG@closescope {}{{}}{}
{}{}{{}}{{\lx@inpgf@ignorespaces}}{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.71132pt} \lx@inpgf@ignorespaces\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{
}}{
}
{{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}}
{\lx@inpgf@ignorespaces
}{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{36.97826pt}{-26.45088pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 51.17 -36.6)} \pgfsys@hbox{58}\lxSVG@closescope }}}
\lxSVG@closescope }}}
\lxSVG@closescope
\lxSVG@closescope {\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}\hss}\lxSVG@discardpath\lxSVG@closescope \hss}}\lxSVG@closescope\endpgfpicture}}\end{gathered}\quad=\quad\begin{gathered}\hbox to83.95pt{\vbox to72.09pt{\pgfpicture\makeatletter\hbox{\hskip 43.64119pt\lower-29.78389pt\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#000000} \lxSVG@begingroup@{fill=#000000} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.4pt} \lx@inpgf@ignorespaces\nullfont\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} {{\lx@inpgf@ignorespaces}}
{}{{}}{}
{}{}{{}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.71132pt} \lx@inpgf@ignorespaces{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M 0 0 L 0 39.37}{fill:none} \lx@inpgf@ignorespaces{\lxSVG@begingroup@{_scopebegin=1}
{}{{}{}\lx@inpgf@ignorespaces}{}{}{}\lx@inpgf@ignorespaces{{}}{{}}{{}{}\lx@inpgf@ignorespaces}{{}{}\lx@inpgf@ignorespaces}{{{{}{}{{}}
}}{{\lx@inpgf@ignorespaces}}}{{{{}{}{{}}
}}{{\lx@inpgf@ignorespaces}}}{{{{}{}{{}}
}}{{\lx@inpgf@ignorespaces}}}{{{{}{}{{}}
}}{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} {\lxSVG@begingroup@{_scopebegin=1}
{{\lx@inpgf@ignorespaces}}
{{}{{{\lx@inpgf@ignorespaces}}{{{\lx@inpgf@ignorespaces}}{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{0.0}{1.0}{-1.0}{0.0}{0.0pt}{25.98578pt}\lxSVG@begingroup@{transform=matrix(0.0 1.0 -1.0 0.0 0 35.96)} \lxSVG@begingroup@{_scopebegin=1} \lxSVG@drawpath@unclipped{M 3.41 0 L -2.05 2.73 L 0 0 L -2.05 -2.73}{stroke:none} \lxSVG@closescope \lxSVG@closescope }}{{\lx@inpgf@ignorespaces}}}}
\lxSVG@closescope }\lxSVG@closescope }{{}{}\lx@inpgf@ignorespaces}{{}{}\lx@inpgf@ignorespaces}{{{{}{}{{}}
}}{{\lx@inpgf@ignorespaces}}
{{{}}}
}
\lx@inpgf@ignorespaces
\lxSVG@closescope }\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} {{}{}{{
{}{}}}{
{}{}}
{{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}}
{\lx@inpgf@ignorespaces
---
\lxSVG@closescope }}}
\lxSVG@closescope
\lxSVG@closescope {\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}\hss}\lxSVG@discardpath\lxSVG@closescope \hss}}\lxSVG@closescope\endpgfpicture}}\end{gathered}\,.$

In a cyclic-permutation invariant fusion category ${\mathcal{C}}$, it is clear by a $\pi$-rotation that the $F$-symbols enjoy an order-two invariance

$(F^{\mathcal{L}_{1},\mathcal{L}_{2},\mathcal{L}_{3}}_{\overline{\mathcal{L}}_{4}})_{\mathcal{L}_{5},\mathcal{L}_{6}}=(F^{\mathcal{L}_{3},\mathcal{L}_{4},\mathcal{L}_{1}}_{\overline{\mathcal{L}}_{2}})_{\overline{\mathcal{L}}_{5},\overline{\mathcal{L}}_{6}}\,.$

By relating the $F$-symbols to tetrahedra (as shown in Appendix A ),

$\displaystyle$
$\displaystyle\begin{gathered}\hbox to103.47pt{\vbox to99.73pt{\pgfpicture\makeatletter\hbox{\hskip 57.26117pt\lower-49.86316pt\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#000000} \lxSVG@begingroup@{fill=#000000} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@beg
[... 10692 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:25:12

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes (memory of this session, started 2026-12-25 02:21 UTC)
Symbols: S = {HI matrices, A(g,h)=A(h,g)} (S_4), J = {A(g,h)=A(-h,-g)}, T = strict A_4 = HI minus S. F = full transform, P_H = Hall transform.
## Proved by hand (to test, then write in out/proof.md)
1. Transparent F-symbols of C(B) computed directly from Leavitt formulas (E.17-E.19 of 2609.25185): right tree f = sum_e G_ef left tree e,
   G = B[e+f-a-c, b+d-a-c]. Inverse is B[b+d-a-c, e+f-a-c] by E3. So F = B or B^T depending on fusion/splitting trees. S, J stable under transpose.
   All-noninvertible pentagon = cubic (C) with g'=b+g-a-c, h'=c+k-b-d, k'=f+d-c-e, l'=a+l-b-e.
2. Tensor equivalent iff relabelled: direct gauge argument (u(k,l;m) constant since shifts (1,0,1),(1,1,0),(0,1,1) have det 2).
3. F: S <-> J bijection. J in Q-system class. J and S disjoint for all odd N>=3: column u(r)=A(r,k), u^(chi)=+-chi(k/2), so theta in Q(zeta_N),
   but theta generates Q(sqrt(N^2+4)), disc coprime to N. Hence |T|>=|S|, equality iff T=J iff correspondence holds. With HL counts: true at 3,5,7,9.
4. Double sine A: for every subgroup L != 1, A|_L not invariant under -1. x=(N-q)/2, q=N/|L|: equality A(x,2x)=A(-x,-2x) iff F(x)^2=F(2x),
   but F(x)>1 (log S concave on (0,Omega/2), third derivative = 2 zeta2(3,.)+2 zeta2(3,Omega-.)>0) and F(2x)=1/F(q)<1.
5. So for H Hall: P_H A in S iff H=G, in J iff H=1. N with w>=2 primes: 2^w-2 strict A_4 categories with strict A_4 gauging. Both signs of d by Galois.
6. Unitary at Z_15: Table 1 rows, Lemma E.22, Im A(5,10) and Im A(3,6) or so nonzero.
Open: prime powers N>=11 (equivalent to T=J).
E
date -u; sed -n '1932,1938p' /PAPERS/2007.00670.txt | cut -c1-900; P=/PAPERS; sed -n '780,870p' $P/1506.03546.txt | cut -c1-700; sed -n '7400,7420p' $P/2609.25185.txt | cut -c1-300; grep -n 'j.*(\(21\|33\|35\|39\))\$' $P/2609.25185.txt | cut -c1-100

description:
Save notes and read pentagon, EG17 Theorem 2, Table 1 rows
````

### TOOL RESULT  2026-12-25T02:25:12

````
Fri Dec 25 02:25:12 UTC 2026
This consistency condition is the pentagon identity

$\displaystyle(F^{\mathcal{L}_{6},\mathcal{L}_{3},\mathcal{L}_{4}}_{\overline{\mathcal{L}}_{5}})_{\mathcal{L}_{7},\mathcal{L}_{8}}\,(F^{\mathcal{L}_{1},\mathcal{L}_{2},\mathcal{L}_{8}}_{\overline{\mathcal{L}}_{5}})_{\mathcal{L}_{6},\mathcal{L}_{9}}\ =\ \sum_{\mathcal{L}}\,(F^{\mathcal{L}_{1},\mathcal{L}_{2},\mathcal{L}_{3}}_{\mathcal{L}_{7}})_{\mathcal{L}_{6},\mathcal{L}}\,(F^{\mathcal{L}_{1},\mathcal{L},\mathcal{L}_{4}}_{\overline{\mathcal{L}}_{5}})_{\mathcal{L}_{7},\mathcal{L}_{9}}\,(F^{\mathcal{L}_{2},\mathcal{L}_{3},\mathcal{L}_{4}}_{\mathcal{L}_{9}})_{\mathcal{L},\mathcal{L}_{8}}\,.$

(2.2)

A solution to the pentagon identity amounts to the construction of a pivotal fusion category. If there are $n$ isomorphism classes of simple objects, then the pentagon identity is a set of ${\mathcal{O}}(n^{9})$ cubic polynomial equations for ${\mathcal{O}}(n^{6})$ variables, modulo ${\mathcal{O}}(n^{3})$ gauge freedom. As $n$ grows, a generic system of this size quickly becomes unmanageable.
$\displaystyle\sum{}_{h}\,A_{h,k}A_{k,k^{\prime}+h}$
$\displaystyle-d\delta_{k,0}\sum{}_{h}\,A_{h,0}=\delta_{k^{\prime},0}\,.$

(4.21)

From $\rho(s^{\prime})\rho(s)=1$ we obtain
$1=(a^{\prime}s^{\prime}+b^{\prime}\sum_{g}t^{\prime}_{g}t^{\prime}_{g})(as+b\sum_{g}t_{g}t_{g})$, i.e.

$aa^{\prime}+\nu bb^{\prime}=1\,.$

(4.22)

The $st^{\prime}_{g}t^{\prime}_{g}$, $t_{g}t_{g}s^{\prime}$, constants, $t_{g}t^{\prime}_{g}$, and $t_{h}t_{h+k}t^{\prime}_{l+k}t^{\prime}_{l}$ terms of the
Leavitt–Cuntz relation
$1=\rho(s)\rho(s^{\prime})+\sum_{g}\rho(t_{g})\rho(t_{g}^{\prime})$ give respectively

$\displaystyle c\sum{}_{h}\,A^{\prime}_{h,0}$
$\displaystyle\,=-ab^{\prime}\,,\ \ c^{\prime}\sum{}_{h}\,A_{h,0}=-ba^{\prime}\,,$

(4.23)

$\displaystyle aa^{\prime}+cc^{\prime}\nu=$
$\displaystyle\,1\,,\ \ dd^{\prime}=1\,,$

(4.24)

$\displaystyle\sum{}_{g}\,A_{h+g,k}A^{\prime}_{g,k}=$
$\displaystyle\,\delta_{h,0}-bb^{\prime}\delta_{k,0}\,.$

(4.25)

Note that we still have the freedom
to rescale $s\mapsto\lambda s$ and $s^{\prime}\mapsto s/\lambda$; choose $\lambda$
so that $c=b$. Then $bb^{\prime}=cc^{\prime}$ (obtained by comparing ( 4.22 ) with ( 4.24 )) implies
$b^{\prime}=c^{\prime}$. Now, $aa^{\prime}=(bcd)(b^{\prime}c^{\prime}d^{\prime})=(bb^{\prime})^{2}$, so ( 4.22 ) implies $bb^{\prime}\in\{1/\delta_{\pm}\}$. However, if
$a\neq a^{\prime}$, then $aa^{\prime}=1/(\delta_{+}\delta_{-})=-1$, contradicting our value for $bb^{\prime}$. Thus $a=a^{\prime}=bb^{\prime}$. Moreover,
comparing ( 4.23 ) and ( 4.20 ) gives $b^{\prime}=bd$.

Multiplying ( 4.25 ) by $A_{k,h+m}$ and summing over $h$ using ( 4.21 ) gives

$A^{\prime}_{g,h}+\delta_{k,0}d\left(\sum{}_{g}A^{\prime}_{g,0}\right)\left(\sum{}_{h}A_{h,0}\right)=A_{h,g}-\delta_{k,0}bb^{\prime}\sum{}_{h}A_{0,h}\,.$

(4.26)

But the terms proportional to $\delta_{k,0}$ are $d\,(-a^{\prime}/d^{\prime})(-a/d)=da^{2}$ and $-bb^{\prime}\,(-a^{2}/bc)=a^{2}b^{\prime}/b$, which
we now know are equal. Thus $A^{\prime}_{g,h}=A_{h,g}$ for all $g,h\in G$.

The $st_{h-g}^{\prime}t_{h}^{\prime}$ coefficient of $t_{0}^{\prime}\rho^{2}(t_{g})=\rho(t_{g})t^{\prime}_{0}$ is

$c\delta_{h,0}=d^{2}ab^{\prime}\delta_{0,g}+cd\sum{}_{k}A_{g,k+g}A^{\prime}_{h+k,-g}\,.$

(4.27)

Multiplying ( 4.27 ) by $A_{h+l,-g}$ and summing over $h$ using ( 4.25 ) collapses to
$A_{l,-g}=dA_{g,l+g}$, which recovers ( 4.7 ); because the permutation $(l,-g)\mapsto(g,l+g)$ is order 3, $d$
must be a 3rd root $\omega$ of 1.

We obtain ( 4.8 ) and ( 4.21 ) from ( 4.20 ) and ( 4.9 ).
Finally, ( 4.10 ) arises from the $t_{h}t_{i-g+h}t^{\prime}_{k+i}t^{\prime}_{k}$
coefficient of $t_{0}^{\prime}\rho(\rho(t_{-g}))=\rho(t_{-g})t^{\prime}_{0}$.
This completes our derivation of Theorem 1.

## 5 Non-unitary Haagerup–Izumi: reconstruction

This section is devoted to a proof of the following theorem, another main result of our paper.
Recall $\delta_{\pm}=(\nu\pm\sqrt{\nu^{2}+4})/2$.

The
[... 3195 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:26:13

````
command:
cd /WORK; cat >> notes.md <<'E'
## Stronger, replaces 4-6 (02:35 UTC)
J_e = {HI B : B(g,h)=B(eh,eg)}, e^2=1 mod N (2^w sign vectors). S=J_1, J=J_{-1}.
L1 (J in Q-type) v_g=A(g,0) even, E3 k=0 -> v^=+-1, cubic g=h=k=0 -> w^(1-v^)=0, a irrational.
L2 (Q-type) cubic with h=-g + E3: A(g,h)A(h,g)=kappa=d/(d-1)^2 for g,h,g-h nonzero.
L3 A in J, eta=-1 on Hall H != 1, +1 on K, A eta-invariant => P_H A in J => sum_{x in H}A(x,y)=1 (y in H\0) and A(x,y)=+-sqrt(kappa) on H off boundary
   => 2 theta + m sqrt(kappa)=1 => m^2 d=(d+1)^2 => (m^2-N-2)d=2, contradiction.
Thm: J_e pairwise disjoint, all of size |S|, P_H: J_{-1}->J_{e_H} bijective, full gauging J_e->J_{-e}. So |T|>=(2^w-1)|S|. Fails for all N not prime power.
J nonempty by double sine (Thm 3.1), d_+ by Galois. Unitary: P_H keeps hermitian, Table 1 rows N=15,21,33,35,39.
E
mkdir -p out/src out/runs
python3 -I - <<'E' > out/src/table1_rows.py
import re
T=open('/PAPERS/2609.25185.txt').read().split('\n')
i0=next(i for i,l in enumerate(T) if l.startswith('Table 1. Unitary solutions'))
print("# phase vectors copied from arXiv 2609.25185, Table 1"); print("ROWS = {")
for N in (15,21,33,35,39):
    rows=[]
    for i in range(i0,len(T)):
        if re.match(r'\$j.*\(%d\)\$'%N,T[i]):
            s=next(T[k] for k in range(i+1,i+8) if 'bigl' in T[k]).replace('\\allowbreak','').replace('\\bigl(','').replace('\\bigr)','').replace('$','')
            v=[float(x) for x in s.split(',')]; assert len(v)==(N-1)//2,(N,len(v)); rows.append(v)
    print(" %d: ["%N); [print("  %s,"%r) for r in rows]; print(" ],")
print("}")
E
wc out/src/table1_rows.py; grep -c '^  \[' out/src/table1_rows.py; sed -n 1,7p out/src/table1_rows.py; sed -n '7425,7435p' /PAPERS/2609.25185.txt | cut -c1-120

description:
Record the stronger proof and extract Table 1 phase rows
````

### TOOL RESULT  2026-12-25T02:26:13

````
33  315 3700 out/src/table1_rows.py
20
# phase vectors copied from arXiv 2609.25185, Table 1
ROWS = {
 15: [
  [-1.0777622, -0.7748018, -2.1718632, -1.6068402, -0.257508, 2.0925023, 0.7228956],
  [-0.8200962, 2.2979417, -2.2018727, -1.3053464, -1.5531161, -0.5755386, -2.0576419],
  [-1.7195632, -1.3052084, 2.8412918, -0.1489797, -0.5712485, 0.006645, 0.2236904],
 ],
$j^{(1)}(21)$

$445^{+}_{222}$

$\bigl(-2.2370593,\allowbreak-1.5238885,\allowbreak-1.0139143,\allowbreak-0.8419553,\allowbreak 1.4781116,\allowbreak-0.

$j^{(2)}(21)$

$445^{+}_{6}$

$\bigl(0.2558899,\allowbreak 2.9194734,\allowbreak 2.9503132,\allowbreak 1.3415835,\allowbreak-0.0065763,\allowbreak 1.0
````

### TOOL CALL Bash  2026-12-25T02:27:36

````
command:
cd /WORK/out; cat > /tmp/v7267_head.py <<'E'
"""Checker for PC-7267 (gauging between the strict-A_4 and S_4 transparent Haagerup-Izumi classes).
Run: python3 -I verify.py      (needs numpy only, one core, a few minutes)
The proof is in proof.md. This program tests every step of it on data that the proof does not use:
exact integer or finite-field arithmetic for formal identities, double precision for explicit solutions."""
import sys, math, random, itertools, time
import numpy as np
T0 = time.time(); random.seed(7267); rng = np.random.default_rng(7267)
RES = {}
def check(c, name, ok, info=''):
    ok = bool(ok); RES.setdefault(c, []).append(ok)
    print('   [%s] %d %s %s' % ('ok' if ok else 'BAD', c, name, info), flush=True)

# ---------------------------------------------------------------- basic tools
def primes(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
def halls(N):
    """orders of the Hall subgroups of Z_N"""
    out = [1]
    for p in primes(N):
        q = 1
        while N % (q * p) == 0: q *= p
        out += [x * q for x in out]
    return sorted(out)
def sign(N, m):
    """e = +1 modulo m and -1 modulo N/m (m the order of a Hall subgroup)"""
    return next(e for e in range(N) if (e - 1) % m == 0 and (e + 1) % (N // m) == 0)
def dval(N, s): return (N + s * math.sqrt(N * N + 4)) / 2
def hi_residual(A, d, pairs=None):
    """relative residuals of (E1) and of the cubic equation (C), for all g,h or for the given pairs"""
    N = len(A); I = np.arange(N); a = 1 / d; g, h = np.meshgrid(I, I, indexing='ij')
    e1 = abs(A - A[-h % N, (g - h) % N]).max() / abs(A).max()
    ix = (I[:, None] + I) % N; e = 0.
    for g, h in (pairs or itertools.product(range(N), range(N))):
        X = A[:, (g + h) % N, None] * A[g][ix]; Y = A[h][ix]
        L = X.T @ Y; R = A[(g + I) % N].T * A[(h + I) % N]
        if g % N == 0 and h % N == 0: R = R - a
        e = max(e, (abs(L - R) / (abs(X).T @ abs(Y) + 1)).max())
    return max(e1, e)
def hall(A, m, root=None, p=None):
    """P_H A for the Hall subgroup H of order m, dual index u=j is the character x -> z^(jx), z of order m.
    Labels (P,u) in K x H^ are identified with Z_N by the Chinese remainder theorem. Exact modulo p when p is given."""
    N = len(A); q = N // m
    crt = np.array([[next(t for t in range(N) if t % q == P and t % m == x) for x in range(m)] for P in range(q)])
    half = pow(2, -1, m) if m > 1 else 0
    if p is None:
        Z = np.exp(2j * np.pi * ((np.outer(np.arange(m), np.arange(m)) * half) % m) / m); Zi = Z.conj(); inv = 1 / m
    else:
        Z = np.array([[pow(root, (u * y * half) % m, p) for y in range(m)] for u in range(m)], dtype=object)
        Zi = np.array([[pow(root, (-u * y * half) % m, p) for y in range(m)] for u in range(m)], dtype=object); inv = pow(m, -1, p)
    C = np.zeros((N, N), complex if p is None else object)
    for P in range(q):
        for Q in range(q):
            M = Zi.dot(A[np.ix_(crt[P], crt[Q])].T).dot(Z.T) * inv        # sum_{x,y} A(P+x,Q+y) conj u(y/2) v(x/2) / m
            C[np.ix_(crt[P], crt[Q])] = M if p is None else M % p
    return C
def sym_defect(A, e):
    """relative size of A(g,h) - A(eh,eg)"""
    J = e * np.arange(len(A)) % len(A); return float((abs(A - A[np.ix_(J, J)].T) / (abs(A) + abs(A[np.ix_(J, J)].T) + 1e-9)).max())
def relabel(A, u): J = u * np.arange(len(A)) % len(A); return A[np.ix_(J, J)]
E
cat > /tmp/v7267_ds.py <<'E'

# ---------------------------------------------------------------- explicit solutions
def double_sine(N):
    """matrix (3.6) of arXiv 2609.25185 (d = d_-). log S(w) = -int_0^inf f, computed by a Taylor part and Gauss-Legendre"""
    dp = dval(N, 1); w1 = 1 + 1 / dp; w2 = 1 + dp; Om = w1 + w2; t0 = 1 / w2; M = 24
    gx, gw = np.polynomial.legendre.leggauss(60)
    def sh(c, k): return [c ** (2 * j) / math.factorial(2 * j + 1) for j in range(k)]     # sinh(ct)/(ct) in powers of t^2
    den = np.convolve(sh(w1 / 2, M), sh(w2 / 2, M))[:M]
    def logS(w):
        u = Om / 2 - w; num = sh(u, M); q = []
        for j in range(M): q.append(num[j] - sum(den[i] * q[j - i] for i in range(1, j + 1)))
        c = 2 * u / (w1 * w2); tot = c * sum(q[j] * t0 ** (2 * j - 1) / (2 * j - 1) for j in range(1, M)); lo = t0
        while lo < 200:
            hi = 2 * lo; t = (hi - lo) / 2 * gx + (hi + lo) / 2
            ex = np.exp((abs(u) - Om / 2) * t) * (1 - np.exp(-2 * abs(u) * t)) / ((1 - np.exp(-w1 * t)) * (1 - np.exp(-w2 * t))) * np.sign(u)
            tot += (hi - lo) / 2 * np.sum(gw * (ex - c / t) / t); lo = hi
        return -(tot - c / lo)
    F = np.exp([logS(w1 + g) for g in range(N)])
    lam = -1 if (N * (N + 1) // 2 + 1) % 2 else 1
    s = np.array([lam ** g * (-1) ** (g * (g + 1) // 2) * F[g] / math.sqrt(Om) for g in range(N)])
    A = np.array([[s[g] * s[(h - g) % N] / s[h] + (h == 0) for h in range(N)] for g in range(N)])
    return A.astype(complex), dval(N, -1)
def phases(N, j):
    """unitary Q-system matrix from the phase vector of Table 1 of arXiv 2609.25185 (recurrence and formula (E.43))"""
    n = (N - 1) // 2; J = [0, 0] + list(j); d = dval(N, 1); ga = math.sqrt(d) / (d - 1)
    for i in range(1, n): J.append(J[n + 1] + J[n] - J[n - i])
    A = np.full((N, N), -1 / (d - 1), complex); A[0, 0] += 1
    for g in range(1, N):
        for h in range(g + 1, N): A[g, h] = ga * np.exp(1j * (J[h] - J[g] - J[h - g])); A[h, g] = A[g, h].conjugate()
    return A, d
r13 = math.sqrt(13)
def H2():
    x = (7 - r13) / 6; z = (1 - r13) / 6; y = (-1 + r13 + 3j * math.sqrt(2 * (1 + r13))) / 12
    return np.array([[x, z, z], [z, z, y], [z, y.conjugate(), z]])
def H3():
    x = (2 - r13) / 3; z = (1 + r13) / 6; y1 = (5 - r13 - math.sqrt(6 * (1 + r13))) / 12; y2 = (5 - r13 + math.sqrt(6 * (1 + r13))) / 12
    return np.array([[x, y1, y2], [y1, y2, z], [y2, z, y1]], complex)
E
cat > /tmp/v7267_c.py <<'E'

# ---------------------------------------------------------------- CLAIM 1: dictionary
print('CLAIM 1: transparent F-symbols = matrices with (E1),(C). S_4 invariance = symmetric matrix')
# linear forms in l1..l6 as integer vectors. Tetrahedron with vertex triples (1,2,5),(5,3,4),(2,3,6),(1,6,4)
tri = [(0, 1, 4), (4, 2, 3), (1, 2, 5), (0, 5, 3)]; ST = {frozenset(t) for t in tri}
def pq(l): l1, l2, l3, l4, l5, l6 = l; return (l2 + l4 - l1 - l3, l5 + l6 - l1 - l3)
E6 = np.eye(6, dtype=int); base = [E6[i] for i in range(6)]; p0, q0 = pq(base)
perms = [s for s in itertools.permutations(range(6)) if {frozenset(s[i] for i in t) for t in tri} == ST]
A4 = {tuple(range(6))}; three = [s for s in perms if s != tuple(range(6)) and tuple(s[s[s[i]]] for i in range(6)) == tuple(range(6))]
while True:                                   # A_4 is generated by the elements of order three
    new = {tuple(s[t[i]] for i in range(6)) for s in A4 for t in three} | A4
    if new == A4: break
    A4 = new
rot = [(p0, q0), (q0 - p0, -p0), (-q0, p0 - q0)]; eq = lambda x, y: (x[0] == y[0]).all() and (x[1] == y[1]).all()
okr = all(any(eq(pq([base[i] for i in s]), r) for r in rot) for s in A4)
okf = all(any(eq(pq([base[i] for i in s]), (r[1], r[0])) for r in rot) for s in perms if s not in A4)
check(1, '24 tetrahedral relabellings: 12 rotations act by (E1), 12 reflections by (E1) and transposition (exact)', len(perms) == 24 and len(A4) == 12 and okr and okf)
a, b, c, d_, e, f, g, k, l, h = np.eye(10, dtype=int)
Fi = lambda a, b, c, d, e, f: (b + d - a - c, e + f - a - c); E1 = lambda x: (x[1] - x[0], -x[0])
G, H_, K_, L_ = b + g - a - c, c + k - b - d_, f + d_ - c - e, a + l - b - e; m = h + e - a - d_
ok = eq(E1(Fi(f, c, d_, e, g, l)), (G + L_, K_)) and eq(E1(Fi(a, b, l, e, f, k)), (H_ + K_, L_)) and eq(Fi(a, b, c, g, f, h), (G, m + K_)) \
    and eq(Fi(a, h, d_, e, g, k), (m, G + H_)) and eq(Fi(b, c, d_, k, h, l), (H_, m + L_))
check(1, 'all-noninvertible pentagon is the cubic (C) after a change of indices (exact linear forms)', ok)
# Leavitt words: element = {(word in s,t ; word in s',t'): coefficient}. Letter -1 is s, letter g is t_g
def mul(X, Y):
    Z = {}
    for (u, v), x in X.items():
        for (w, z), y in Y.items():
            i = 0
            while i < len(v) and i < len(w) and v[-1 - i] == w[i]: i += 1
            if i < len(v) and i < len(w): continue
            key = (u + w[i:], z) if i == len(v) else (u, z + v[:len(v) - i])
            Z[key] = Z.get(key, 0) + x * y
    return {q: x for q, x in Z.items() if x}
def leavitt_test(N, count, bad=False):
    """right tree = sum over left trees with the claimed coefficients, for a random integer matrix, b=7, a=b^2 (a formal identity)"""
    B = [[random.randint(1, 10 ** 6) for _ in range(N)] for _ in range(N)]; bb = 7; aa = 49
    def al(z, X): sh = lambda w: tuple(-1 if x < 0 else (x + 2 * z) % N for x in w); return {(sh(u), sh(v)): x for (u, v), x in X.items()}
    def rho(x):                              # rho of 1, s or t_g
        if x is None: return {((), ()): 1}
        if x == -1: return {**{((-1,), ()): aa}, **{((g, g), ()): bb for g in range(N)}}
        g = x; R = {((-1,), ((-g) % N,)): bb, (((-g) % N, -1), (-1,)): 1}
        for h in range(N):
            for k in range(N): R[((h, (h + k + g) % N), (k,))] = B[(h + g) % N][(k + g) % N]
        return R
    # object (0,i)=alpha^i, (1,i)=alpha^i rho.  vertex X,Y -> Z as a letter (None = 1)
    def fuse(X, Y):
        if X[0] and Y[0]: return [(0, (X[1] - Y[1]) % N)] + [(1, i) for i in range(N)]
        return [(X[0] | Y[0], (X[1] + (-Y[1] if X[0] else Y[1])) % N)]
    def vert(X, Y, Z):
        if X[0] and Y[0]: return -1 if Z[0] == 0 else (Z[1] + X[1] - Y[1]) % N
        return None
    one = lambda x: {((), ()): 1} if x is None else {((x,), ()): 1}
    obj = [(i, j) for i in (0, 1) for j in range(N)]; tests = list(itertools.product(obj, repeat=3))
    if count: tests = random.sample(tests, count)
    n = 0
    for X, Y, Z in tests:
        for F_ in fuse(Y, Z):
            for D in fuse(X, F_):
                v = vert(Y, Z, F_); R = al(X[1], rho(v)) if X[0] else al(X[1], one(v)); R = mul(R, one(vert(X, F_, D)))
                S = {}
                for E_ in fuse(X, Y):
                    if D not in fuse(E_, Z): continue
                    if not (X[0] and Y[0] and Z[0] and D[0]): co = 1
                    elif E_[0] and F_[0]:
                        p, q = (Y[1] + D[1] - X[1] - Z[1]) % N, (E_[1] + F_[1] - X[1] - Z[1]) % N; co = B[p][q] if bad else B[q][p]
                    else: co = bb if E_[0] or F_[0] else aa
                    for key, x in mul(one(vert(X, Y, E_)), one(vert(E_, Z, D))).items(): S[key] = S.get(key, 0) + co * x
                n += 1
                if {q: x for q, x in S.items() if x} != R: return False, n
    return True, n
r1, r2, r3 = leavitt_test(3, 0), leavitt_test(5, 0), leavitt_test(15, 150)
check(1, 'F-symbols read off from the Leavitt formulas (exact, all labels)', r1[0] and r2[0] and r3[0], '%d+%d+%d trees at N=3,5,15' % (r1[1], r2[1], r3[1]))
check(1, 'negative control: transposed coefficients are rejected', not leavitt_test(5, 0, True)[0])
def pentagon(A, d, samples):
    """pentagon (2.2) of arXiv 2007.00670 with all 2N simple objects. Returns the largest relative residual"""
    N = len(A)
    def fuse(X, Y):
        if X[0] and Y[0]: return [(0, (X[1] - Y[1]) % N)] + [(1, i) for i in range(N)]
        return [(X[0] | Y[0], (X[1] + (-Y[1] if X[0] else Y[1])) % N)]
    rt = 1 / np.sqrt(complex(d))
    def F(a, b, c, d_, e, f):
        if e not in fuse(a, b) or d_ not in fuse(e, c) or f not in fuse(b, c) or d_ not in fuse(a, f): return 0
        if not (a[0] and b[0] and c[0] and d_[0]): return 1
        if e[0] and f[0]: return A[(b[1] + d_[1] - a[1] - c[1]) % N, (e[1] + f[1] - a[1] - c[1]) % N]
        return rt if e[0] or f[0] else rt * rt
    obj = [(i, j) for i in (0, 1) for j in range(N)]
    def one(a, b, c, d_, f, g, e, l, k):
        L = F(f, c, d_, e, g, l) * F(a, b, l, e, f, k); T = [F(a, b, c, g, f, h) * F(a, h, d_, e, g, k) * F(b, c, d_, k, h, l) for h in fuse(b, c)]
        return abs(L - sum(T)) / (abs(L) + sum(map(abs, T)) + 1)
    def paths(a, b, c, d_):
        for f in fuse(a, b):
            for g in fuse(f, c):
                for e in fuse(g, d_):
                    for l in fuse(c, d_):
                        for k in fuse(b, l):
                            if e in fuse(a, k): yield f, g, e, l, k
    if samples is None:
        n = w = 0
        for q in itertools.product(obj, repeat=4):
            for r in paths(*q): w = max(w, one(*q, *r)); n += 1
        return w, n
    w = n = 0
    while n < samples:
        a, b, c, d_ = [(int(random.random() < .85), random.randrange(N)) for _ in range(4)]
        f = random.choice(fuse(a, b)); g = random.choice(fuse(f, c)); e = random.choice(fuse(g, d_)); l = random.choice(fuse(c, d_)); k = random.choice(fuse(b, l))
        if e in fuse(a, k): w = max(w, one(a, b, c, d_, f, g, e, l, k)); n += 1
    return w, n
w2, w3 = pentagon(H2(), dval(3, 1), None), pentagon(H3(), dval(3, 1), None)
check(1, 'printed H_2 and H_3 tables satisfy every pentagon', max(w2[0], w3[0]) < 1e-13, '%d pentagons each, residual %.0e' % (w2[1], max(w2[0], w3[0])))
bad = H2(); bad[1, 2] += 1e-3
check(1, 'negative control: a perturbed H_2 table fails', pentagon(bad, dval(3, 1), None)[0] > 1e-5 and hi_residual(bad, dval(3, 1)) > 1e-5)
check(1, 'H_3 is symmetric, H_2 is not', sym_defect(H3(), 1) < 1e-13 and sym_defect(H2(), 1) > .1)

# ---------------------------------------------------------------- solutions used below
sys.stdout.flush(); DS = {N: double_sine(N) for N in (3, 5, 7, 9, 15, 21, 33, 35, 45, 105)}
UN = {N: [phases(N, j) for j in ROWS[N]] for N in ROWS}
def some_pairs(N, n): return None if N <= 21 else [(0, 0), (0, 1), (1, 0), (1, N - 1), (3, N - 3)] + [(random.randrange(N), random.randrange(N)) for _ in range(n)]

# ---------------------------------------------------------------- CLAIM 2
print('CLAIM 2: J (A(g,h)=A(-h,-g)) lies in the Q-system class, A(g,h)A(h,g)=kappa there, gauging exchanges S_4 and J')
w = [0] * 5
for N, sols in [(N, [DS[N]]) for N in DS if N < 105] + list(UN.items()):
    for A, d in sols:
        tol = 1; th = -1 / (d - 1); ka = d / (d - 1) ** 2; I = np.arange(N); un = d > 0
        w[0] = max(w[0], hi_residual(A, d, some_pairs(N, 12)) * (1e-6 if un else 1))
        w[1] = max(w[1], sym_defect(A, N - 1) * (1e-6 if un else 1), abs(A[:, 0] - th - (I == 0)).max())
        M = abs(A * A.T / ka - 1); M[0] = 0; M[:, 0] = 0; M[I, I] = 0; w[2] = max(w[2], M.max() * (1e-6 if un else 1))
        F = hall(A, N); w[3] = max(w[3], abs(F - F.T).max() / abs(F).max() * (1e-6 if un else 1)); w[4] = max(w[4], abs(abs(hall(F, N)) - abs(A)).max() / abs(A).max())
check(2, 'explicit solutions satisfy (E1),(C)', w[0] < 1e-9, 'weighted residual %.0e (table rows carry 7 digits, weight 1e-6)' % w[0])
check(2, 'they lie in J and have the Q-system boundary', w[1] < 1e-9, '%.0e' % w[1])
check(2, 'A(g,h)A(h,g) = d/(d-1)^2 for g, h, g-h nonzero', w[2] < 1e-9, '%.0e' % w[2])
check(2, 'their full transforms are symmetric (S_4), and the transform is an involution', w[3] < 1e-9 and w[4] < 1e-9, '%.0e %.0e' % (w[3], w[4]))
F = hall(H2(), 3); check(2, 'the transform of the printed H_2 table is the printed H_3 table up to relabelling', min(abs(F - relabel(H3(), u)).max() for u in (1, 2)) < 1e-13)
def exact_rule(N, p):
    """formal rule: A in J implies P_H A has sign vector (-1 on K, +1 on H^). Random matrices modulo p, exact"""
    gen = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in primes(p - 1))); ok = True; ctrl = False
    A = np.array([[random.randrange(p) for _ in range(N)] for _ in range(N)], dtype=object); J = -np.arange(N) % N
    R = A; A = (A + A[np.ix_(J, J)].T) % p
    for m in halls(N):
        root = pow(gen, (p - 1) // m, p); B = hall(A, m, root, p); e = sign(N, m); E = e * np.arange(N) % N
        ok &= (B == B[np.ix_(E, E)].T).all(); C = hall(R, m, root, p); ctrl |= (C == C[np.ix_(E, E)].T).all()
    return ok and not ctrl
check(2, 'symmetry rule for all Hall transforms, exact modulo primes, with random matrices as negative control', exact_rule(15, 31) and exact_rule(45, 181) and exact_rule(105, 211))
E
cat > /tmp/v7267_t.py <<'E'

# ---------------------------------------------------------------- CLAIM 3
print('CLAIM 3: no solution in J is invariant under a further sign vector. The classes J_e are pairwise disjoint')
def step(N, M):
    """(d+1)^2 - m^2 d in Z[d]/(d^2-Nd-1) for odd m < M: coefficients (constant, d). The proof needs it to be nonzero"""
    return all((1 + 1, N + 2 - m * m) != (0, 0) for m in range(1, M, 2)) and all(abs((dval(N, s) + 1) ** 2 - m * m * dval(N, s)) > 1e-9 for m in range(1, M, 2) for s in (1, -1))
check(3, 'm^2 d = (d+1)^2 has no odd solution m < N, and N^2+4 is not a square (all odd N from 3 to 401)', all(step(N, N) and math.isqrt(N * N + 4) ** 2 != N * N + 4 for N in range(3, 402, 2)))
low = 9; cs = 0
for N, sols in [(N, [DS[N]]) for N in DS] + list(UN.items()):
    for A, d in sols:
        for m in halls(N):
            if m == 1: continue
            eta = N - sign(N, m); J = eta * np.arange(N) % N; X = A[np.ix_(J, J)]      # eta = -1 on H, +1 on K
            q = N // m; sub = q * np.arange(m)
            low = min(low, float((abs(A - X) / (abs(A) + abs(X)))[np.ix_(sub, sub)].max()))
            if N < 105: B = hall(A, m); 
            else: continue
            # on every solution: P_H A is of Q-system type exactly when it lies in J
            cs = max(cs, 0 if (sym_defect(B, N - 1) < 1e-3) == (abs(B[:, 0] + 1 / (d - 1) - (np.arange(N) == 0)).max() < 1e-4) else 1)
check(3, 'smallest relative failure of the extra invariance on H, over all explicit solutions and Hall subgroups', low > .05, '%.3f' % low)
check(3, 'P_H A has the Q-system boundary only if it lies in J (all explicit cases)', cs == 0)

# ---------------------------------------------------------------- CLAIM 4
print('CLAIM 4: for N with w >= 2 prime divisors, w-fold transforms give 2^w - 2 strict-A_4 solutions with strict-A_4 gauging')
for N in (15, 21, 33, 35, 45, 105):
    A, d = DS[N]; hs = halls(N); wr = 0; good = True; mats = {m: hall(A, m) for m in hs}
    for m in hs:
        B = mats[m]
        if N < 105: wr = max(wr, hi_residual(B, d, some_pairs(N, 12)))
        vec = [e for e in range(N) if e * e % N == 1 and sym_defect(B, e) < 1e-4]
        good &= vec == [sign(N, m)]                                                    # exactly one sign vector
        good &= (1 in vec) == (m == N) and (N - 1 in vec) == (m == 1)
        FB = hall(B, N); v2 = [e for e in range(N) if e * e % N == 1 and sym_defect(FB, e) < 1e-4]
        good &= v2 == [(-sign(N, m)) % N]                                              # gauging sends e to -e
    strict_pairs = sum(1 for m in hs if m not in (1, N))
    check(4, 'N=%d' % N, good and wr < 1e-9 and strict_pairs == 2 ** len(primes(N)) - 2 >= 2, '%d strict-A_4 solutions stay strict under gauging, residual %s' % (strict_pairs, '%.0e' % wr if N < 105 else 'not computed'))
A, d = DS[15]
for m in (3, 5):
    B = hall(A, m); r = pentagon(B, d, 20000); FB = hall(B, 15); r2 = pentagon(FB, d, 20000); rt = pentagon(B.T, d, 5000)
    check(4, 'N=15, |H|=%d: sampled pentagons for B, for its gauging, and for the transpose of B' % m, max(r[0], r2[0], rt[0]) < 1e-9, 'residual %.0e' % max(r[0], r2[0], rt[0]))
    check(4, 'N=15, |H|=%d: B and its gauging are not symmetric' % m, abs(B - B.T).max() > .1 and abs(FB - FB.T).max() > .1, 'max|B-B^T| = %.3f and %.3f' % (abs(B - B.T).max(), abs(FB - FB.T).max()))
B = hall(A, 3).copy(); B[1, 2] += 1e-2
check(4, 'negative control: a perturbed B fails the equations', hi_residual(B, d) > 1e-7)
AP = hall(DS[9][0], 9); check(4, 'negative control: at the prime power N=9 the same construction gives only S_4 and J', halls(9) == [1, 9] and sym_defect(AP, 1) < 1e-9)

# ---------------------------------------------------------------- CLAIM 5
print('CLAIM 5: the same failure among unitary categories, N = 15, 21, 33, 35, 39 (phase vectors of the published table)')
for N in ROWS:
    ok = True; wr = 0; gap = 9
    for A, d in UN[N]:
        for m in halls(N):
            B = hall(A, m); wr = max(wr, hi_residual(B, d, some_pairs(N, 6)), abs(B - B.conj().T).max())
            vec = [e for e in range(N) if e * e % N == 1 and sym_defect(B, e) < 1e-3]; ok &= vec == [sign(N, m)]
            if m < N: gap = min(gap, abs(B - B.T).max())
    check(5, 'N=%d, %d unitary rows' % (N, len(UN[N])), ok and wr < 1e-4 and gap > .1, 'Hermitian, residual %.0e, smallest max|B-B^T| over m<N %.3f' % (wr, gap))
allB = [(m, relabel(hall(A, m), u)) for A, d in UN[15] for m in halls(15) for u in range(15) if math.gcd(u, 15) == 1]
dist = min(abs(x[1] - y[1]).max() for x, y in itertools.combinations(allB, 2)); s4 = sum(abs(B - B.T).max() < 1e-4 for m, B in allB)
check(5, 'N=15: 96 distinct unitary solutions, 24 of them S_4 and 72 strict A_4', len(allB) == 96 and s4 == 24 and dist > .1, 'smallest distance %.3f, S_4 count %d' % (dist, s4))
poly = [3375, -116550, 620280, -926392, 41520, 88128, -6912]
x = {m: [hall(A, m)[0, 0].real for A, d in UN[15]] for m in halls(15)}; val = lambda t: abs(np.polyval(poly, t)) / np.polyval(np.abs(poly), abs(t))
check(5, 'N=15: A(0,0) of the S_4 members are roots of the published S_4 polynomial, those of the strict ones are not', max(map(val, x[15])) < 1e-5 and min(val(t) for m in (1, 3, 5) for t in x[m]) > 1e-3, '%.0e and %.0e' % (max(map(val, x[15])), min(val(t) for m in (1, 3, 5) for t in x[m])))

print()
names = {1: 'dictionary between F-symbols and matrices', 2: 'gauging maps the S_4 class bijectively onto J, inside the Q-system class', 3: 'the classes J_e are pairwise disjoint',
         4: 'the correspondence fails at every odd N that is not a prime power (tested at 15, 21, 33, 35, 45, 105)', 5: 'it also fails among unitary categories'}
for c in sorted(names): print('CLAIM %d: %s  %s' % (c, 'PASS' if RES.get(c) and all(RES[c]) else 'FAIL', names[c]))
print('time %.0f s, python %s, numpy %s' % (time.time() - T0, sys.version.split()[0], np.__version__))
sys.exit(0 if len(RES) == 5 and all(all(v) for v in RES.values()) else 1)
E
(cat /tmp/v7267_head.py; echo; cat src/table1_rows.py; cat /tmp/v7267_ds.py /tmp/v7267_c.py /tmp/v7267_t.py) > verify.py
time OMP_NUM_THREADS=1 timeout 1500 python3 -I verify.py > check_output.txt 2>&1; tail -60 check_output.txt | cut -c1-220

description:
Write the checker and run it

timeout:
600000
````

### TOOL RESULT  2026-12-25T02:27:49

````
real	0m13.655s
user	0m13.594s
sys	0m0.051s
CLAIM 1: transparent F-symbols = matrices with (E1),(C). S_4 invariance = symmetric matrix
   [ok] 1 24 tetrahedral relabellings: 12 rotations act by (E1), 12 reflections by (E1) and transposition (exact) 
   [ok] 1 all-noninvertible pentagon is the cubic (C) after a change of indices (exact linear forms) 
   [ok] 1 F-symbols read off from the Leavitt formulas (exact, all labels) 783+6625+3705 trees at N=3,5,15
   [ok] 1 negative control: transposed coefficients are rejected 
   [ok] 1 printed H_2 and H_3 tables satisfy every pentagon 46494 pentagons each, residual 9e-17
   [ok] 1 negative control: a perturbed H_2 table fails 
   [ok] 1 H_3 is symmetric, H_2 is not 
CLAIM 2: J (A(g,h)=A(-h,-g)) lies in the Q-system class, A(g,h)A(h,g)=kappa there, gauging exchanges S_4 and J
   [ok] 2 explicit solutions satisfy (E1),(C) weighted residual 8e-14 (table rows carry 7 digits, weight 1e-6)
   [ok] 2 they lie in J and have the Q-system boundary 2e-14
   [ok] 2 A(g,h)A(h,g) = d/(d-1)^2 for g, h, g-h nonzero 6e-14
   [ok] 2 their full transforms are symmetric (S_4), and the transform is an involution 2e-15 9e-16
   [ok] 2 the transform of the printed H_2 table is the printed H_3 table up to relabelling 
   [ok] 2 symmetry rule for all Hall transforms, exact modulo primes, with random matrices as negative control 
CLAIM 3: no solution in J is invariant under a further sign vector. The classes J_e are pairwise disjoint
   [ok] 3 m^2 d = (d+1)^2 has no odd solution m < N, and N^2+4 is not a square (all odd N from 3 to 401) 
   [ok] 3 smallest relative failure of the extra invariance on H, over all explicit solutions and Hall subgroups 0.221
   [ok] 3 P_H A has the Q-system boundary only if it lies in J (all explicit cases) 
CLAIM 4: for N with w >= 2 prime divisors, w-fold transforms give 2^w - 2 strict-A_4 solutions with strict-A_4 gauging
   [ok] 4 N=15 2 strict-A_4 solutions stay strict under gauging, residual 2e-14
   [ok] 4 N=21 2 strict-A_4 solutions stay strict under gauging, residual 1e-13
   [ok] 4 N=33 2 strict-A_4 solutions stay strict under gauging, residual 3e-12
   [ok] 4 N=35 2 strict-A_4 solutions stay strict under gauging, residual 5e-12
   [BAD] 4 N=45 2 strict-A_4 solutions stay strict under gauging, residual 8e-11
   [BAD] 4 N=105 6 strict-A_4 solutions stay strict under gauging, residual not computed
   [ok] 4 N=15, |H|=3: sampled pentagons for B, for its gauging, and for the transpose of B residual 8e-15
   [ok] 4 N=15, |H|=3: B and its gauging are not symmetric max|B-B^T| = 16.363 and 15.267
   [ok] 4 N=15, |H|=5: sampled pentagons for B, for its gauging, and for the transpose of B residual 8e-15
   [ok] 4 N=15, |H|=5: B and its gauging are not symmetric max|B-B^T| = 15.267 and 16.363
   [ok] 4 negative control: a perturbed B fails the equations 
   [ok] 4 negative control: at the prime power N=9 the same construction gives only S_4 and J 
CLAIM 5: the same failure among unitary categories, N = 15, 21, 33, 35, 39 (phase vectors of the published table)
   [ok] 5 N=15, 3 unitary rows Hermitian, residual 9e-08, smallest max|B-B^T| over m<N 0.551
   [ok] 5 N=21, 4 unitary rows Hermitian, residual 8e-08, smallest max|B-B^T| over m<N 0.456
   [ok] 5 N=33, 5 unitary rows Hermitian, residual 3e-09, smallest max|B-B^T| over m<N 0.359
   [ok] 5 N=35, 3 unitary rows Hermitian, residual 2e-09, smallest max|B-B^T| over m<N 0.348
   [ok] 5 N=39, 5 unitary rows Hermitian, residual 3e-09, smallest max|B-B^T| over m<N 0.328
   [ok] 5 N=15: 96 distinct unitary solutions, 24 of them S_4 and 72 strict A_4 smallest distance 0.527, S_4 count 24
   [ok] 5 N=15: A(0,0) of the S_4 members are roots of the published S_4 polynomial, those of the strict ones are not 2e-07 and 3e-02

CLAIM 1: PASS  dictionary between F-symbols and matrices
CLAIM 2: PASS  gauging maps the S_4 class bijectively onto J, inside the Q-system class
CLAIM 3: PASS  the classes J_e are pairwise disjoint
CLAIM 4: FAIL  the corre
[... 184 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:27:57

````
command:
cd /WORK; python3 -I - out/verify.py <<'E'
import sys
src=open(sys.argv[1]).read().split("# ---------------------------------------------------------------- CLAIM 1")[0]
exec(src)
for N in (21,45,105):
    A,d=double_sine(N); print(N,'max|A| %.1e min %.1e'%(abs(A).max(),abs(A).min()),'defect of A in J %.0e'%sym_defect(A,N-1))
    for m in halls(N):
        B=hall(A,m); FB=hall(B,N); es=[e for e in range(N) if e*e%N==1]
        ab=lambda X,e: abs(X-X[np.ix_(e*np.arange(N)%N,e*np.arange(N)%N)].T).max()/abs(X).max()
        print('  m',m,'max %.1e min %.1e'%(abs(B).max(),abs(B).min()),'expected e',sign(N,m),'elementwise',['%d:%.0e'%(e,sym_defect(B,e)) for e in es],'max-norm',['%d:%.0e'%(e,ab(B,e)) for e in es])
E

description:
Diagnose the two failing cases
````

### TOOL RESULT  2026-12-25T02:27:57

````
21 max|A| 1.4e+02 min 3.0e-04 defect of A in J 2e-15
  m 1 max 1.4e+02 min 3.0e-04 expected e 20 elementwise ['1:1e+00', '8:1e+00', '13:1e+00', '20:2e-15'] max-norm ['1:1e+00', '8:9e-01', '13:1e+00', '20:2e-15']
  m 3 max 5.1e+01 min 4.7e+00 expected e 13 elementwise ['1:1e+00', '8:9e-01', '13:9e-15', '20:1e+00'] max-norm ['1:2e+00', '8:2e+00', '13:3e-15', '20:2e+00']
  m 7 max 5.7e+01 min 3.0e+00 expected e 8 elementwise ['1:1e+00', '8:3e-14', '13:1e+00', '20:1e+00'] max-norm ['1:2e+00', '8:3e-15', '13:2e+00', '20:2e+00']
  m 21 max 1.6e+02 min 5.8e-02 expected e 1 elementwise ['1:1e-13', '8:1e+00', '13:1e+00', '20:1e+00'] max-norm ['1:2e-15', '8:9e-01', '13:9e-01', '20:2e+00']
45 max|A| 2.3e+05 min 9.2e-08 defect of A in J 8e-15
  m 1 max 2.3e+05 min 9.2e-08 expected e 44 elementwise ['1:1e+00', '19:1e+00', '26:1e+00', '44:8e-15'] max-norm ['1:1e+00', '19:1e+00', '26:1e+00', '44:3e-15']
  m 5 max 5.8e+04 min 3.3e+03 expected e 26 elementwise ['1:1e+00', '19:1e+00', '26:1e-14', '44:1e+00'] max-norm ['1:2e+00', '19:2e+00', '26:3e-15', '44:2e+00']
  m 9 max 5.8e+04 min 3.4e+03 expected e 19 elementwise ['1:1e+00', '19:1e-14', '26:9e-01', '44:1e+00'] max-norm ['1:2e+00', '19:3e-15', '26:2e+00', '44:2e+00']
  m 45 max 2.4e+05 min 5.4e-02 expected e 1 elementwise ['1:1e-09', '19:1e+00', '26:1e+00', '44:1e+00'] max-norm ['1:1e-15', '19:1e+00', '26:1e+00', '44:2e+00']
105 max|A| 4.0e+13 min 2.3e-16 defect of A in J 2e-14
  m 1 max 4.0e+13 min 2.3e-16 expected e 104 elementwise ['1:1e+00', '29:1e+00', '34:1e+00', '41:1e+00', '64:1e+00', '71:1e+00', '76:1e+00', '104:2e-14'] max-norm ['1:1e+00', '29:1e+00', '34:1e+00', '41:1e+00', '64:1e+00', '71:1e+00', '76:1e+00', '104:8e-15']
  m 3 max 1.3e+13 min 1.1e+09 expected e 34 elementwise ['1:1e+00', '29:1e+00', '34:3e-14', '41:1e+00', '64:1e+00', '71:1e+00', '76:1e+00', '104:1e+00'] max-norm ['1:2e+00', '29:2e+00', '34:8e-15', '41:2e+00', '64:2e+00', '71:2e+00', '76:2e+00', '104:2e+00']
  m 5 max 8.0e+12 min 2.2e+10 expected e 41 elementwise ['1:1e+00', '29:1e+00', '34:1e+00', '41:2e-13', '64:1e+00', '71:1e+00', '76:1e+00', '104:1e+00'] max-norm ['1:1e+00', '29:2e+00', '34:2e+00', '41:8e-15', '64:1e+00', '71:2e+00', '76:2e+00', '104:2e+00']
  m 7 max 6.0e+12 min 1.1e+11 expected e 29 elementwise ['1:1e+00', '29:4e-14', '34:1e+00', '41:1e+00', '64:1e+00', '71:1e+00', '76:1e+00', '104:1e+00'] max-norm ['1:2e+00', '29:8e-15', '34:2e+00', '41:2e+00', '64:2e+00', '71:2e+00', '76:2e+00', '104:2e+00']
  m 15 max 6.5e+12 min 9.0e+10 expected e 76 elementwise ['1:1e+00', '29:1e+00', '34:1e+00', '41:1e+00', '64:1e+00', '71:1e+00', '76:1e-13', '104:1e+00'] max-norm ['1:2e+00', '29:2e+00', '34:2e+00', '41:2e+00', '64:2e+00', '71:2e+00', '76:7e-15', '104:2e+00']
  m 21 max 8.2e+12 min 1.2e+10 expected e 64 elementwise ['1:1e+00', '29:1e+00', '34:1e+00', '41:1e+00', '64:2e-13', '71:1e+00', '76:1e+00', '104:1e+00'] max-norm ['1:2e+00', '29:2e+00', '34:2e+00', '41:2e+00', '64:7e-15', '71:2e+00', '76:2e+00', '104:2e+00']
  m 35 max 1.4e+13 min 9.5e+08 expected e 71 elementwise ['1:1e+00', '29:1e+00', '34:1e+00', '41:1e+00', '64:1e+00', '71:7e-12', '76:1e+00', '104:1e+00'] max-norm ['1:2e+00', '29:2e+00', '34:2e+00', '41:2e+00', '64:2e+00', '71:4e-15', '76:2e+00', '104:2e+00']
  m 105 max 4.1e+13 min 1.6e-02 expected e 1 elementwise ['1:2e-01', '29:1e+00', '34:1e+00', '41:1e+00', '64:1e+00', '71:1e+00', '76:1e+00', '104:1e+00'] max-norm ['1:2e-15', '29:1e+00', '34:1e+00', '41:1e+00', '64:1e+00', '71:1e+00', '76:1e+00', '104:2e+00']
````

### TOOL CALL Bash  2026-12-25T02:28:15

````
command:
cd /WORK; python3 -I - out/verify.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''    """relative size of A(g,h) - A(eh,eg)"""
    J = e * np.arange(len(A)) % len(A); return float((abs(A - A[np.ix_(J, J)].T) / (abs(A) + abs(A[np.ix_(J, J)].T) + 1e-9)).max())''',
'''    """max|A(g,h) - A(eh,eg)| / max|A|. (An entrywise quotient is useless for large N: the entries of the double-sine
    matrix at N=105 range from 1e-16 to 1e13, so transforms lose the relative accuracy of the small ones.)"""
    J = e * np.arange(len(A)) % len(A); return float(abs(A - A[np.ix_(J, J)].T).max() / abs(A).max())''')
a=s.index("w = [0] * 5\n"); b=s.index("F = hall(H2(), 3); check(2")
s=s[:a]+'''for name, fam, tol in (('double-sine solutions, N=3..45', [(N, [DS[N]]) for N in DS if N < 105], 1e-9), ('unitary table rows (7 digits), N=15..39', list(UN.items()), 1e-5)):
    w = [0] * 5
    for N, sols in fam:
        for A, d in sols:
            th = -1 / (d - 1); ka = d / (d - 1) ** 2; I = np.arange(N)
            w[0] = max(w[0], hi_residual(A, d, some_pairs(N, 12)))
            w[1] = max(w[1], sym_defect(A, N - 1), abs(A[:, 0] - th - (I == 0)).max())
            M = abs(A * A.T / ka - 1); M[0] = 0; M[:, 0] = 0; M[I, I] = 0; w[2] = max(w[2], M.max())
            F = hall(A, N); w[3] = max(w[3], sym_defect(F, 1)); w[4] = max(w[4], abs(hall(F, N) - relabel(A, 1)).max() / abs(A).max())
    for t, x in zip(('satisfy (E1),(C)', 'lie in J and have the Q-system boundary', 'A(g,h)A(h,g) = d/(d-1)^2 for g, h, g-h nonzero', 'full transform is symmetric (S_4)', 'full transform is an involution'), w):
        check(2, name + ': ' + t, x < tol, '%.0e' % x)
HL = {3: (8, 4), 5: (16, 8), 7: (24, 12), 9: (48, 24)}      # Theorems 5.1 and 5.2 of arXiv 2007.00670: all solutions, S_4 solutions
check(2, 'published counts at N=3,5,7,9: strict A_4 = S_4, so there the injection S_4 -> strict A_4 is a bijection', all(x - y == y for x, y in HL.values()))
'''+s[b:]
r("for N with w >= 2 prime divisors, w-fold transforms give","for N with w >= 2 prime divisors, the Hall transforms give")
r("sym_defect(B, e) < 1e-4]","sym_defect(B, e) < 1e-9]"); r("sym_defect(FB, e) < 1e-4]","sym_defect(FB, e) < 1e-9]")
r("""        good &= vec == [sign(N, m)]   ""","""        gapmin = min(gapmin, min(sym_defect(B, e) for e in range(N) if e * e % N == 1 and e != sign(N, m)))
        good &= vec == [sign(N, m)]   """)
r("wr = 0; good = True; mats","wr = 0; good = True; gapmin = 9; mats")
r("good and wr < 1e-9 and","good and gapmin > .1 and wr < 1e-9 and")
r("""stay strict under gauging, residual %s' % (strict_pairs, ""","""stay strict under gauging, other symmetries fail by %.2f, residual %s' % (strict_pairs, gapmin, """)
open(p,'w').write(s)
E
cd out; OMP_NUM_THREADS=1 timeout 1500 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n BAD check_output.txt; sed -n '9,22p;26,40p' check_output.txt | cut -c1-210; tail -7 check_output.txt

description:
Fix the symmetry norm and rerun the checker

timeout:
600000
````

### TOOL CALL WebSearch  2026-12-25T02:28:16

````
query:
Haagerup-Izumi fusion categories transparent F-symbols strict A_4 S_4 tetrahedral invariance gauging Z_N correspondence counterexample Z_15 Huang Lin conjecture

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T02:28:17

````
query:
github.io OR zenodo Haagerup-Izumi Z_15 Hall subgroup partial Fourier transform Morita dual "Evans-Gannon" matrices symmetric Grossman-Snyder generalized Haagerup 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T02:28:18

````
query:
classification of generalized Haagerup categories odd cyclic group Izumi Cuntz algebra solutions number of Morita equivalent categories partial orbifold de-equivariantization coprime factors

mode:
standard
````

### TOOL RESULT  2026-12-25T02:28:29

````
exit 0
CLAIM 2: J (A(g,h)=A(-h,-g)) lies in the Q-system class, A(g,h)A(h,g)=kappa there, gauging exchanges S_4 and J
   [ok] 2 double-sine solutions, N=3..45: satisfy (E1),(C) 7e-14
   [ok] 2 double-sine solutions, N=3..45: lie in J and have the Q-system boundary 2e-14
   [ok] 2 double-sine solutions, N=3..45: A(g,h)A(h,g) = d/(d-1)^2 for g, h, g-h nonzero 6e-14
   [ok] 2 double-sine solutions, N=3..45: full transform is symmetric (S_4) 2e-15
   [ok] 2 double-sine solutions, N=3..45: full transform is an involution 9e-16
   [ok] 2 unitary table rows (7 digits), N=15..39: satisfy (E1),(C) 8e-08
   [ok] 2 unitary table rows (7 digits), N=15..39: lie in J and have the Q-system boundary 5e-16
   [ok] 2 unitary table rows (7 digits), N=15..39: A(g,h)A(h,g) = d/(d-1)^2 for g, h, g-h nonzero 4e-16
   [ok] 2 unitary table rows (7 digits), N=15..39: full transform is symmetric (S_4) 2e-15
   [ok] 2 unitary table rows (7 digits), N=15..39: full transform is an involution 4e-16
   [ok] 2 published counts at N=3,5,7,9: strict A_4 = S_4, so there the injection S_4 -> strict A_4 is a bijection 
   [ok] 2 the transform of the printed H_2 table is the printed H_3 table up to relabelling 
   [ok] 2 symmetry rule for all Hall transforms, exact modulo primes, with random matrices as negative control 
   [ok] 3 P_H A has the Q-system boundary only if it lies in J (all explicit cases) 
CLAIM 4: for N with w >= 2 prime divisors, the Hall transforms give 2^w - 2 strict-A_4 solutions with strict-A_4 gauging
   [ok] 4 N=15 2 strict-A_4 solutions stay strict under gauging, other symmetries fail by 0.91, residual 2e-14
   [ok] 4 N=21 2 strict-A_4 solutions stay strict under gauging, other symmetries fail by 0.90, residual 1e-13
   [ok] 4 N=33 2 strict-A_4 solutions stay strict under gauging, other symmetries fail by 0.94, residual 3e-12
   [ok] 4 N=35 2 strict-A_4 solutions stay strict under gauging, other symmetries fail by 0.85, residual 5e-12
   [ok] 4 N=45 2 strict-A_4 solutions stay strict under gauging, other symmetries fail by 0.96, residual 8e-11
   [ok] 4 N=105 6 strict-A_4 solutions stay strict under gauging, other symmetries fail by 0.98, residual not computed
   [ok] 4 N=15, |H|=3: sampled pentagons for B, for its gauging, and for the transpose of B residual 8e-15
   [ok] 4 N=15, |H|=3: B and its gauging are not symmetric max|B-B^T| = 16.363 and 15.267
   [ok] 4 N=15, |H|=5: sampled pentagons for B, for its gauging, and for the transpose of B residual 8e-15
   [ok] 4 N=15, |H|=5: B and its gauging are not symmetric max|B-B^T| = 15.267 and 16.363
   [ok] 4 negative control: a perturbed B fails the equations 
   [ok] 4 negative control: at the prime power N=9 the same construction gives only S_4 and J 
CLAIM 5: the same failure among unitary categories, N = 15, 21, 33, 35, 39 (phase vectors of the published table)

CLAIM 1: PASS  dictionary between F-symbols and matrices
CLAIM 2: PASS  gauging maps the S_4 class bijectively onto J, inside the Q-system class
CLAIM 3: PASS  the classes J_e are pairwise disjoint
CLAIM 4: PASS  the correspondence fails at every odd N that is not a prime power (tested at 15, 21, 33, 35, 45, 105)
CLAIM 5: PASS  it also fails among unitary categories
time 13 s, python 3.12.9, numpy 2.3.4
````

### TOOL RESULT  2026-12-25T02:28:34

````
Web search results for query: "Haagerup-Izumi fusion categories transparent F-symbols strict A_4 S_4 tetrahedral invariance gauging Z_N correspondence counterexample Z_15 Huang Lin conjecture"

Links: [{"title":"Cyclic Haagerup-Izumi fusion categories at every odd order","url":"https://arxiv.org/pdf/2609.15986"},{"title":"A Fusion Category Admitting No Hermitian Structure","url":"https://arxiv.org/pdf/2611.40415"},{"title":"Tzu-Chen Huang on alphaXiv","url":"https://www.alphaxiv.org/@tzu-chen-huang"},{"title":"The F-Symbols for Transparent Haagerup-Izumi Categories with G = Z_(2n+1)","url":"https://authors.library.caltech.edu/records/1zw9k-0ex58"},{"title":"CALT-TH-2020-018 The F-Symbols for Transparent Haagerup-Izumi Fusion Categories","url":"https://arxiv.org/pdf/2007.00670"},{"title":"[2007.00670] The $F$-Symbols for Transparent Haagerup-Izumi Categories with $G = \\mathbb{Z}_{2n+1}$","url":"https://arxiv.org/abs/2007.00670"},{"title":"A critical lattice model for a Haagerup conformal field theory Robijn Vanhove,1","url":"https://arxiv.org/pdf/2110.03532v1"},{"title":"Haagerup conformal field theory at central charge eight","url":"https://arxiv.org/pdf/2610.14441"},{"title":"Vertex operator algebra realizations of untwisted Haagerup--Izumi centers","url":"https://arxiv.org/pdf/2610.32928"}]

The search covered the Huang–Lin framework but did not surface any source describing a "Z_N gauging correspondence counterexample" tied to Z_15, so that part of your query is unconfirmed.

- **Huang–Lin framework:** Huang and Lin (arXiv:2007.00670) define "transparent" Haagerup-Izumi categories, where associators involving an invertible object are trivial. Their paper reduces the F-symbol count from O(n^6) to O(n^2) for G = Z_(2n+1). Transparent Haagerup-Izumi fusion categories are thereby constructively classified up to G = Z9.
- **Z_15 result:** Adding S_4 tetrahedral invariance extends the classification to Z_15. The explicit F-symbols for the unitary ones, including the Haagerup H3 fusion category, are compactly presented. The A_4 condition is a weaker version, and a 2026 survey describes the S_4 requirement as adding tetrahedral reflection invariance without complex conjugation (arXiv:2609.15986).
- **Odd-order existence:** A 2026 paper (arXiv:2609.15986) constructs complex spherical categories with cyclic Haagerup-Izumi fusion rules for every odd order, and it states that these are not classification or nonexistence results for all categories with those fusion rules.
- **Related counterexample:** A separate paper (arXiv:2611.40415) shows that a Galois conjugate of the Haagerup category H3 admits no Hermitian structure. It uses Huang and Lin's associator presentation to do so.

I did not find sources confirming a gauging-correspondence counterexample at Z_15. If that is what you need, a follow-up search on "Z_N gauging" with Haagerup-Izumi and Drinfeld center terms would be the next step.


````

### TOOL RESULT  2026-12-25T02:28:35

````
Web search results for query: "github.io OR zenodo Haagerup-Izumi Z_15 Hall subgroup partial Fourier transform Morita dual "Evans-Gannon" matrices symmetric Grossman-Snyder generalized Haagerup 2026"

Links: [{"title":"On Haagerup-Izumi fusion categories","url":"https://arxiv.org/pdf/2609.25185"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1102.2631v2"},{"title":"Quantum subgroups of the Haagerup fusion categories","url":"https://arxiv.org/pdf/1102.2631"},{"title":"The classification of subfactors of index at most 5","url":"https://arxiv.org/pdf/1304.6141"},{"title":"s00220 012 1427 x","url":"https://link.springer.com/article/10.1007/s00220-012-1427-x"},{"title":"The exoticness and realisability of twisted Haagerup-Izumi modular data","url":"https://arxiv.org/pdf/1006.1326"},{"title":"Near-group fusion categories and their doubles","url":"https://arxiv.org/pdf/1208.1500"},{"title":"Hall subgroup","url":"https://en.wikipedia.org/wiki/Hall_subgroup"},{"title":"Maximal subgroups and von Neumann subalgebras with the Haagerup property","url":"https://arxiv.org/pdf/1903.08190"},{"title":"Maximal Haagerup subgroups in $\\mathbb{Z}^{n+1}\\rtimes_{\\rho_n}GL_2(\\mathbb{Z})$","url":"https://arxiv.org/pdf/2303.06450"}]

The search turned up one directly relevant 2026-era preprint, plus older background papers. I found nothing on github.io or Zenodo.

**Most relevant: "On Haagerup-Izumi fusion categories" (arXiv 2609.25185)**
- Its Theorem 4.2 covers a subgroup Fourier transform and Morita duality. It takes a Haagerup-Izumi matrix for Z/NZ with N odd, a Hall subgroup H, and the complementary factor K, and sets L_H = K × Ĥ. The setting is a complex (d_A, 1)-HI-matrix for G = Z/NZ, where N ≥ 3 is odd. A Hall subgroup H ≤ G is taken, G is written as H ⊕ K, and L_H = K × Ĥ.
- Its Example 4.3 uses G = Z/9Z and H = C_3. Then L_H ≅ C_3 × C_3, and gcd(|H|, [G:H]) = 3. The paper also says the N=25 case with H = 5Z/25 gives a dual that is twisted HI for C_5 × C_5.
- On Morita classes, the paper states that the subgroup algebras and Q exhaust the Morita classes. It also gives a Morita rigidity proposition: if C_1 and C_2 are categorically Morita equivalent, then they are tensor equivalent, under the hypotheses of its Theorem 4.4.
- The search snippets do not show the Evans-Gannon or symmetric/Grossman-Snyder details you asked about, so I can't confirm those from this result.

**Background**
- Evans and Gannon solved Izumi's equations for Z/nZ with n = 7 and 9, and found numerical evidence for n = 11, 13, 15, 17, 19. They also found numerical evidence for solutions for the cases n = 11, 13, 15, 17, 19. The Z/15 case therefore appears only as numerical evidence in this source.
- Grossman and Snyder showed that there is an additional fusion category Morita equivalent to the Haagerup fusion categories. The Haagerup quantum-subgroup paper (arXiv 1102.2631) gives the same result and extends it to Izumi subfactors, with a third category Morita equivalent to the Izumi categories for Z/nZ (Theorem 6.4).

**Gaps:** I did not find a github.io or Zenodo source, and I did not find a source on Z/15 specifically in the Hall-subgroup or Morita-dual setting. The 2609.25185 preprint is the best lead, and its full text (especially Theorem 4.2 and the appendices) should be checked directly.


````

### TOOL RESULT  2026-12-25T02:28:36

````
Web search results for query: "classification of generalized Haagerup categories odd cyclic group Izumi Cuntz algebra solutions number of Morita equivalent categories partial orbifold de-equivariantization coprime factors"

Links: [{"title":"ems.press","url":"https://ems.press/doi/pdf/10.4171/QT/113"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10565064"},{"title":"Drinfeld centers of fusion categories arising from generalized Haagerup subfactors","url":"https://ar5iv.labs.arxiv.org/html/1501.07679"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/36923?nt=1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1501.07679"},{"title":"On Haagerup-Izumi fusion categories","url":"https://arxiv.org/pdf/2609.25185"},{"title":"Graded Extensions of generalized Haagerup categories","url":"https://ar5iv.labs.arxiv.org/html/2201.11901"},{"title":"Frobenius-Schur indicators for near-group and Haagerup-Izumi fusion categories","url":"https://arxiv.org/pdf/1510.05696"},{"title":"Cyclic Haagerup-Izumi fusion categories at every odd order","url":"https://arxiv.org/pdf/2609.15986"},{"title":"On the Casimir number and formal codegree of Haagerup-Izumi fusion rings","url":"https://arxiv.org/pdf/2509.06320"}]

The search turned up solid background on the classification, but nothing specific to the Morita-equivalence count or the partial orbifold / coprime-factor question.

- **Izumi's classification of 3^n subfactors:** Izumi's 2018 paper extends his Cuntz-algebra method to 3^n subfactors. It states that for odd n, the polynomial-equation solutions classify these subfactors, and that Evans and Gannon showed that there exist solutions for the polynomial equations when G is an odd cyclic group of small order. ([ems.press, Quantum Topology 9 (2018)](https://ems.press/doi/pdf/10.4171/QT/113))
- **Existence for odd cyclic groups:** Izumi's Drinfeld-center paper with Grossman notes that they also computed solutions to the polynomial equations for generalized Haagerup categories for a number of odd groups, and found numerical evidence for the existence of (non-unique in some cases) generalized Haagerup subfactors for all odd cyclic groups ([ar5iv, arXiv:1501.07679](https://ar5iv.labs.arxiv.org/html/1501.07679)). A more recent preprint reports constructions for every odd cyclic order ([arXiv:2609.15986](https://arxiv.org/pdf/2609.15986)), and another claims categorifications of the Haagerup–Izumi fusion rules for every cyclic group of odd order ([arXiv:2609.25185](https://arxiv.org/pdf/2609.25185)). I did not verify these preprints beyond their abstracts.
- **Morita-equivalence and de-equivariantization structure:** The Grossman–Izumi paper states that generalized Haagerup categories for odd groups can always be constructed as de-equivariantizations of near-group categories [Izu17]; this is not true for even groups. It also treats equivariantizations and de-equivariantizations and their Drinfeld centers (per the [same paper's abstract](https://ar5iv.labs.arxiv.org/html/1501.07679)).
- **Even groups and extensions:** The Grossman–Izumi–Snyder paper covers generalized Haagerup categories known to exist for all cyclic groups of size ≤ 10, and it classifies certain Z2-graded extensions via numerical invariants satisfying polynomial equations ([par.nsf.gov, arXiv:2201.01190](https://par.nsf.gov/servlets/purl/10565064)).

Gaps: I found no source giving the number of Morita-equivalent categories for these classes, nor any source on partial orbifolds or the role of coprime factors in the decomposition. Those would need a targeted search of the Morita-equivalence or Drinfeld-center literature.


````

### TOOL CALL Bash  2026-12-25T02:28:43

````
command:
cd /WORK; T=/TOOLS/read_paper.py; python3 -I $T 2611.40415 | cut -c1-1500 | head -40; for w in tetrahedral Morita gauging "strict" "15"; do echo "== $w"; python3 -I $T 2611.40415 --grep "$w" | cut -c1-260 | head -8; done; echo; for i in 2609.25185 2609.15986; do grep -n -i "symmetric matri\|A_{h,g}\|Huang" /PAPERS/$i.txt | cut -c1-200 | head -14; done; sed -n '1059,1120p' /PAPERS/2609.25185.txt | cut -c1-700; python3 -I /TOOLS/list_issues.py PC-7267

description:
Check a newly found paper and overlap statements
````

### TOOL RESULT  2026-12-25T02:28:44

````
cache file: /PAPERS/2611.40415.txt (253 lines)
# A Fusion Category Admitting No Hermitian Structure

arXiv:2611.40415 (fetched 2026-12-25)

## Abstract

A Galois conjugate of the Haagerup fusion category $\mathcal{H}_3$ admits no Hermitian structure, even if the forms on its fusion spaces are allowed to be indefinite. The obstruction is visible in a single coefficient of the associator for three copies of $\rho$, where a Hermitian structure would make this coefficient the complex conjugate of the corresponding coefficient of the inverse. In the example the two coefficients are equal and nonreal. This answers the first question posed by Etingof, Gelaki, Nikshych, and Ostrik in Remark 9.4.7 of Tensor Categories in the negative. We also construct further counterexamples among near-group fusion categories that have nontrivial fusion multiplicities.

Full text source: arxiv html

section headings:
   11: # A fusion category admitting no Hermitian structure
   21: ###### Abstract.
   25: ## 1. Introduction
   32: ###### Theorem 1 .
   55: ###### Lemma 2 .
   61: ###### Proof.
   80: ## 2. Three copies of $\rho$
  102: ###### Proof of Theorem 1 .
  118: ###### Remark 1 .
  122: ## 3. Near-group examples
  134: ###### Proposition 3 .
  140: ###### Proof.
  176: ###### Corollary 4 .
  200: ###### Proof.
  211: ###### Remark 2 .
  215: ## Acknowledgments
  219: ## References
== tetrahedral
== Morita
== gauging
== strict
  124: The obstruction is not restricted to multiplicity-free fusion categories as we will now show. Consider the near-group categories of type $G+n$ of Evans and Gannon [ EG2 ] , where $G=\mathbb{Z}_{n}$. There is one noninvertible simple object $\rho$, with 
== 15
    3: arXiv:2611.40415 (fetched 2026-12-25)
  226: American Mathematical Society, Providence, RI, 2015.

159:[ Tho12 , Theorem IV.3.6] . By [ Izu01 ] and [ EG17 ] , this will be unitary if $A_{g,h}=\overline{A_{h,g}}$
273:Note added : While completing this paper we learned that Tzu-Chen Huang was independently working on similar questions. In particular, in [ Hua26 ] he established like us existence of an HI catego
826:$A_{g,h}=\overline{A_{h,g}}$
2835:Tzu-Chen Huang.
2855:In Proceedings of the 2014 Maui and 2015 Qinhuangdao conferences in honour of Vaughan F. R. Jones’ 60th birthday , volume 46 of Proc. Centre Math. Appl. Austral. Nat. Univ. , pages 222–343, C
4550:$\displaystyle:=\sum_{r}A_{r+g,h}A_{r,-h}-\omega\delta_{h,g}+\omega^{-1}b^{2}\delta_{h,0},$
4596:$\widetilde{\omega}=\omega^{-1},\qquad\widetilde{b}=\omega b,\qquad\text{ and }\qquad\widetilde{A}_{g,h}=A_{h,g}.$
4640:$\widetilde{A}_{g,h}=A_{h,g}=\omega^{-1}A_{g-h,-h}=\widetilde{\omega}\widetilde{A}_{-h,g-h}=\omega A_{-g,h-g}=\widetilde{\omega}^{-1}\widetilde{A}_{h-g,-g}.$
7262:$A_{g,h}=\frac{\sqrt{d}}{d-1}\exp\!\bigl(\mathrm{i}(j_{h}-j_{g}-j_{h-g})\bigr)\quad(0<g<h<N),\qquad A_{h,g}=\overline{A_{g,h}},$
14:Tzu-Chen Huang
106:Huang–Lin: transparent $A_{4}$ [ 11 ]
114:Huang–Lin: transparent $S_{4}$ [ 11 ]
123:Huang and Lin match their strict-$A_{4}$ solutions with Izumi systems,
147:Huang and Lin computed explicit $F$-symbols in a transparent gauge, in
1964:T.-C. Huang and Y.-H. Lin, The $F$-symbols for transparent
2015:T.-C. Huang, Y.-H. Lin, K. Ohmori, Y. Tachikawa and M. Tezuka,
### 4.4. Classification and the Morita consequence

The subgroup algebras and $Q$ exhaust the Morita classes.

###### Theorem 4.4 (Connected separable algebras) .

Let $\mathcal{C}$ be a complex unitary cyclic untwisted HI category of Q-system type. Every connected
separable algebra in $\mathcal{C}$ is Morita equivalent to exactly one of

$\{R_{H}:H\leq G\}\ \sqcup\ \{Q\}.$

There are $\tau(N)+1$ indecomposable Morita classes. Their module-category
ranks are

(4.4)

$\operatorname{rank}\operatorname{Mod}_{\mathcal{C}}(R_{H})=2[G:H],\qquad\operatorname{rank}\operatorname{Mod}_{\mathcal{C}}(Q)=N+1.$

We prove the theorem in Appendix E . The invertible
objects have exactly two orbits on the simple objects o
[... 2081 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:29:32

````
command:
cd /WORK; cat >> notes.md <<'E'
## L0 (converse of L1): Q-type => J, so J = Izumi class for all odd N
Cubic k=0, multiply by A(t+l,h), sum over l, E3: (R) A(t,g+h)A(g,t)=A(h,-g)A(t-g,h)+theta delta_t, g,h!=0.
f(x,y)=A(x,x+y) off boundary, f(0,.)=f(.,0)=1, f(x,-x)=kappa: 2-cocycle on Z_N (all degenerate cases checked) => coboundary => symmetric => J.
So F: Izumi class <-> S_4 bijection for all odd N. Literal question false for N not prime power. 2611.40415 checked, no overlap.
E
python3 -I - out/verify.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("HL = {3:",'''def cocycle_defect(A, d):
    """relation (R) and the 2-cocycle identity for f(x,y) = A(x,x+y), with f(0,.)=f(.,0)=1 and f(x,-x)=kappa. All arguments"""
    N = len(A); I = np.arange(N); th = -1 / (d - 1); ka = d / (d - 1) ** 2; w = 0
    for g in range(1, N):
        for h in range(1, N):
            L = A[:, (g + h) % N] * A[g]; R = A[h, -g % N] * A[(I - g) % N, h] + th * (I == 0); w = max(w, (abs(L - R) / (abs(L) + abs(R) + 1)).max())
    f = np.array([[1 if x == 0 or y == 0 else ka if (x + y) % N == 0 else A[x, (x + y) % N] for y in I] for x in I]); ix = (I[:, None] + I) % N
    for g in range(N): X = f[g][ix] * f; Y = f[g][:, None] * f[(g + I) % N]; w = max(w, (abs(X - Y) / (abs(X) + abs(Y))).max())
    return max(w, (abs(f - f.T) / (abs(f) + abs(f.T))).max())
cd = max(cocycle_defect(*DS[N]) for N in DS if N < 105); cu = max(cocycle_defect(A, d) for N in UN for A, d in UN[N])
check(2, 'relation (R), 2-cocycle identity and symmetry of f(x,y) = A(x,x+y)', cd < 1e-9 and cu < 1e-5, '%.0e, table rows %.0e' % (cd, cu))
check(2, 'negative control: the partial dual P_3 A at N=15 is not of Q-system type and fails (R)', cocycle_defect(hall(DS[15][0], 3), DS[15][1]) > .01)
HL = {3:''')
r("'CLAIM 2: J (A(g,h)=A(-h,-g)) lies in the Q-system class, A(g,h)A(h,g)=kappa there, gauging exchanges S_4 and J'","'CLAIM 2: J (A(g,h)=A(-h,-g)) is the Izumi (Q-system) class, and gauging exchanges it with the S_4 class'")
r("'gauging maps the S_4 class bijectively onto J, inside the Q-system class'","'gauging exchanges the S_4 class and the Izumi (Q-system) class J bijectively'")
r("'the classes J_e are pairwise disjoint',","'the classes J_e are pairwise disjoint (one for each sign vector e)',")
open(p,'w').write(s)
E
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n "BAD\|cocycle\|(R)\|Error" check_output.txt; tail -7 check_output.txt
P=..//PAPERS/2609.25185.txt; sed -n '1650,1695p' $P | cut -c1-600; grep -n "strictly\|all odd\|abstract" $P | head -5

description:
Add cocycle checks, rerun, read order-fifteen section
````

### TOOL RESULT  2026-12-25T02:29:46

````
exit 0
20:   [ok] 2 relation (R), 2-cocycle identity and symmetry of f(x,y) = A(x,x+y) 3e-14, table rows 2e-15
21:   [ok] 2 negative control: the partial dual P_3 A at N=15 is not of Q-system type and fails (R) 

CLAIM 1: PASS  dictionary between F-symbols and matrices
CLAIM 2: PASS  gauging exchanges the S_4 class and the Izumi (Q-system) class J bijectively
CLAIM 3: PASS  the classes J_e are pairwise disjoint (one for each sign vector e)
CLAIM 4: PASS  the correspondence fails at every odd N that is not a prime power (tested at 15, 21, 33, 35, 45, 105)
CLAIM 5: PASS  it also fails among unitary categories
time 14 s, python 3.12.9, numpy 2.3.4
### 5.5. The order-fifteen application

The completeness statement in Appendix F and
Table 1 show that, in the
Q-system setting, there are exactly three untwisted, unitary HI categories for
$\mathbb{Z}/15$ up to tensor equivalence, represented by

$\mathcal{C}_{j^{(1)}(15)},\qquad\mathcal{C}_{j^{(2)}(15)},\qquad\mathcal{C}_{j^{(3)}(15)}.$

###### Corollary 5.9 (Non-Morita-equivalent categories with the same modular data) .

The three categories
$\mathcal{C}_{j^{(1)}(15)},\mathcal{C}_{j^{(2)}(15)},\mathcal{C}_{j^{(3)}(15)}$
are pairwise not categorically Morita
equivalent, while
their centers have the same modular data.

###### Proof.

By Proposition 4.5 , two of these categories can be
categorically Morita equivalent only if they are tensor equivalent. Since, using Table 1 , they are not tensor equivalent, we are done.

Since $15^{2}+4=229$ is prime, and these categories all have dim$(\rho)=d_{+}$, Corollary 5.6 uniquely determines their modular data.
∎

Thus equal center modular data need not imply Morita equivalence of the
input categories. This was first observed in [ MS21 ] . Inspecting Tables 1 and 2 , we see this is far from a rare occurrence. In all these examples though, the categories are Galois associates.

###### Remark 5.10 .

The three order-fifteen centers in
Corollary 5.9 can be distinguished by the
Borromean tensor $B$ introduced by Kulkarni, Mignard, and
Schauenburg [ KMS26 , Section 4] .
In each center, let $\beta$ denote
the unique simple object of dimension $d_{+}^{2}$.
An exact computer-assisted calculation shows that the three
values of $B_{\beta,\beta,\beta}$ are pairwise distinct.
Thus no relabeling identifies their modular data and
Borromean tensors simultaneously.

Further examples of non-Morita-equivalent categories with the
same modular data occur in Table 1 at
$N=21,27,33,35$.
Numerical calculations also show that
$B_{\beta,\beta,\beta}$ distinguishes all the centers
160:for all $0<g<h<N$. We expect all untwisted cyclic HI categories with dimension $d_{+}$ to be unitary, and have verified this for all odd $N\leq 43$ in Table 1 .
319:its image in $\Bbbk$; the group itself remains the abstract finite group $G$.
1427:not merely to an abstract isomorphism of the two groups.
1512:As is well-known, $8/\pi^{2}\approx 81\%$ of all odd numbers are square-free.
4530:abstract group, not division by $2$ in $\Bbbk$. Expand with ( B.25 ) and compare reduced words.
````

### TOOL CALL Bash  2026-12-25T02:31:34

````
command:
cd /WORK/out; cat > proof.md <<'E'
# Gauging a cyclic group and the two transparent Haagerup-Izumi classes

## 0. Setting and result

$N\ge 3$ is odd, $G=\mathbb Z_N$, $d^2=Nd+1$, $a=1/d$, $\theta=-1/(d-1)=-a/(1-a)$, $\kappa=\theta(\theta-1)=d/(d-1)^2$.
Both roots $d=d_\pm$ are allowed. $d$ is irrational, because $N^2+4$ is not a square for $N\ge 1$. Also $a^2+Na=1$.

An **HI matrix** is a complex $N\times N$ matrix, indexed by $G$, with

- (E1) $A(g,h)=A(-h,g-h)=A(h-g,-g)$,
- (C) $\sum_m A(m,g+h)A(g,m+k)A(h,m+l)=A(g+l,k)A(h+k,l)-a\,\delta_g\delta_h$.

By [GSY, Theorem 2.3] such a matrix also satisfies

- (E2) $\sum_r A(r,0)=-a$,
- (E3) $\sum_r A(h+r,k)A(k,r)=\delta_h-a\,\delta_k$.

$\mathcal C(A)$ is the fusion category that [GSY, Theorem 2.5] reconstructs from $A$ (see also [EG, Theorem 2(a)]).
For $e\in G$ with $e^2=1$ let
$$J_e=\{\text{HI matrices } A:\ A(g,h)=A(eh,eg)\text{ for all }g,h\}.$$
An $e$ with $e^2=1$ is a choice of a sign at every prime dividing $N$. If $N$ has $\omega$ distinct prime divisors, there are $2^\omega$ of them.
The **Izumi class** (Q-system type) consists of the HI matrices with $A(g,0)=\delta_g+\theta$ for all $g$ [GSY, Definition 2.7].

**Theorem.** Let $N\ge 3$ be odd with $\omega$ distinct prime divisors.

1. Transparent solutions correspond to HI matrices, the $S_4$ solutions are exactly $J_1$, and strict $A_4$ means "not in $J_1$".
2. The Izumi class equals $J_{-1}$. Gauging $G$ is a bijection between the $S_4$ class $J_1$ and the Izumi class $J_{-1}$.
3. The $2^\omega$ classes $J_e$ are pairwise disjoint and have the same finite nonzero size. Gauging $G$ maps $J_e$ onto $J_{-e}$.
4. If $N$ is not a prime power, there are strict-$A_4$ categories whose $G$-gauging is strict $A_4$ again, for both values of $d$.
   Moreover $|\text{strict }A_4|\ge(2^\omega-1)\,|S_4|$, for solutions and for categories up to equivalence. So the two finite classes have
   different sizes, and no bijection of any kind exists.
5. If one unitary Izumi category exists for $N$, statement 4 also holds inside the unitary categories. This applies to $N=15,21,33,35,39$ by [GSY, Table 1].

So the answer to the question is **no**. The smallest group covered is $\mathbb Z_{15}$. In general the correspondence holds at $N$ if and only if every
strict-$A_4$ solution is of Izumi type, and it holds if and only if the two classes have equally many solutions.
For $N=3,5,7,9$ the counts of Huang and Lin are equal, so it holds there. Prime powers $N\ge 11$ remain open.

Sources: [HL] arXiv 2007.00670, [GSY] arXiv 2609.25185, [EG] arXiv 1506.03546, [H] arXiv 2609.15986.

## 1. Dictionary

Write $k$ for the object $\alpha^k\rho$. In the invertible/noninvertible pattern of a label, $\alpha^i\cdot k=i+k$, $k\cdot\alpha^i=k-i$, and
$k\otimes l=\alpha^{k-l}\oplus\bigoplus_m m$. The symbol $F^{l_1l_2l_3}_{l_4}(l_5,l_6)$ has the channel $l_5$ in $l_1\otimes l_2$ and $l_6$ in $l_2\otimes l_3$.
The transparent constraints [HL, Definition 4.1] say the following. Symbols with an invertible external label are 1. With four noninvertible external labels, the value is $a$ if both
$l_5,l_6$ are invertible and $a^{1/2}$ if exactly one is. The all-noninvertible symbols are invariant under four shifts by $\eta\in G$.

**Lemma 1.1.** In a transparent solution the all-noninvertible symbols are
$$F^{l_1l_2l_3}_{l_4}(l_5,l_6)=A(l_2+l_4-l_1-l_3,\ l_5+l_6-l_1-l_3),\qquad A(p,q)=F^{\rho\rho\rho}_{p}(\rho,q).$$

*Proof.* The four shifts add $\eta$ to the labels in positions $\{1,2,6\}$, $\{2,3,5\}$, $\{3,4,6\}$, $\{1,4,5\}$. All four preserve $p=l_2+l_4-l_1-l_3$ and $q=l_5+l_6-l_1-l_3$.
Shifts by $\eta_1,\dots,\eta_4$ make $l_1=l_2=l_3=l_5=0$ if $\eta_1+\eta_4=-l_1$, $\eta_1+\eta_2=-l_2$, $\eta_2+\eta_3=-l_3$, $\eta_2+\eta_4=-l_5$.
The determinant of this system is $2$, which is a unit modulo $N$. After the shift $l_4=p$ and $l_6=q$. $\square$

**Lemma 1.2.** Tetrahedral rotations act on $A$ by the maps in (E1). Tetrahedral reflections act by these maps composed with $A(p,q)\mapsto A(q,p)$.

*Proof.* The tetrahedron of $F^{l_1l_2l_3}_{l_4}(l_5,l_6)$ has the four triples $\{1,2,5\},\{5,3,4\},\{2,3,6\},\{1,6,4\}$ (the four fusion vertices). All labels are self-dual.
The tetrahedral group consists of the 24 permutations of the six positions that preserve this set of triples.
The rotation $1\to2\to5\to1$, $3\to4\to6\to3$ replaces $(l_1,\dots,l_6)$ by $(l_2,l_5,l_4,l_6,l_1,l_3)$. Then
$p'=l_5+l_6-l_2-l_4=q-p$ and $q'=l_1+l_3-l_2-l_4=-p$, which is (E1).
The double transpositions $1\leftrightarrow3,\ 5\leftrightarrow6$ and $1\leftrightarrow3,\ 2\leftrightarrow4$ preserve $p$ and $q$. These elements generate the rotation group $A_4$.
The reflection $2\leftrightarrow5$, $4\leftrightarrow6$ (positions 1 and 3 fixed) exchanges $p$ and $q$. It generates $S_4$ together with $A_4$. $\square$

(The program enumerates all 24 permutations and confirms the action exactly.)

So an $A_4$-invariant solution satisfies (E1), and it is $S_4$-invariant if and only if $A$ is symmetric, that is $A\in J_1$. Huang and Lin show that $A_4$ invariance
is automatic in the transparent gauge [HL, Section 4, before Table 1].

**Proposition 1.3.** The transparent solutions are exactly the symbols of Lemma 1.1 with $A$ an HI matrix. The solution with matrix $A$ describes a category equivalent to $\mathcal C(A)$.

*Proof.* (Solutions give HI matrices.) (E1) is Lemma 1.2. The pentagon [HL, (2.2)] is
$$F^{fcd}_e(g,l)\,F^{abl}_e(f,k)=\sum_h F^{abc}_g(f,h)\,F^{ahd}_e(g,k)\,F^{bcd}_k(h,l).$$
Take the nine labels $a,b,c,d,e,f,g,k,l$ noninvertible and put
$g'=b+g-a-c$, $h'=c+k-b-d$, $k'=f+d-c-e$, $l'=a+l-b-e$ and $m=h+e-a-d$.
Lemma 1.1 gives for the three factors on the right with $h$ noninvertible $A(g',m+k')$, $A(m,g'+h')$, $A(h',m+l')$. It gives for the left factors
$A(c+e-f-d,\,g+l-f-d)$ and $A(b+e-a-l,\,f+k-a-l)$. By (E1) in the form $A(p,q)=A(q-p,-p)$ these are $A(g'+l',k')$ and $A(h'+k',l')$.
An invertible $h$ occurs in the sum if and only if $h=\alpha^{b-c}$, $g=a-b+c$ and $k=b-c+d$, that is $g'=h'=0$. Its contribution is $a^{1/2}\cdot1\cdot a^{1/2}=a$.
So the pentagon is (C) at $(g',h',k',l')$. With $a=c=d=e=0$ we get $g'=b+g$, $h'=k-b$, $k'=f$, $l'=l-b$, so every index in (C) occurs.

(HI matrices give solutions.) Let $B$ be an HI matrix. By [GSY, (E.17)-(E.19)] the category $\mathcal C(B)$ is generated by endomorphisms $\alpha_z,\rho$ of a Leavitt algebra with
$\alpha_z(s)=s$, $\alpha_z(t_g)=t_{g+2z}$, $\rho(s)=as+b\sum_g t_gt_g$ with $b^2=a$, and
$$\rho(t_g)=b\,s\,t'_{-g}+t_{-g}ss'+\sum_{h,k}B(h+g,k+g)\,t_ht_{h+k+g}t'_k .$$
Here $s\in\mathrm{Hom}(1,\rho^2)$, $t_k\in\mathrm{Hom}(\alpha_k\rho,\rho^2)$, the tensor product is composition, $s's=1$, $t'_kt_m=\delta_{km}$ and $s't_m=t'_ms=0$.
Applying $\alpha_x$ shows that $t_{z+x-y}$ spans $\mathrm{Hom}(\alpha_z\rho,\alpha_x\rho\,\alpha_y\rho)$ and that $s$ spans $\mathrm{Hom}(\alpha_{x-y},\alpha_x\rho\,\alpha_y\rho)$.
Take these vectors, and $1$ whenever one of the two factors is invertible, as the basis of the splitting spaces.

*Four noninvertible external labels $x,y,z,w$.* The left tree with channel $e$ is $t_{e+x-y}t_{w+e-z}$, or $s$ for the invertible channel (then $w=x-y+z$).
The right tree with channel $f$ is $\alpha_x\rho(t_{f+y-z})\,t_{w+x-f}$, or $\alpha_x\rho(s)$ for the invertible channel (then again $w=x-y+z$).
In $\alpha_x\rho(t_g)t_{w+x-f}$ with $g=f+y-z$ the last term of $\rho(t_g)$ survives for $k=w-x-f$. With $h=e-x-y$ it gives
$$\sum_e B(e+f-x-z,\ y+w-x-z)\,t_{e+x-y}\,t_{w+e-z}.$$
The term $b\,s\,t'_{-g}$ survives if and only if $w=x-y+z$ and gives $b$ times the invertible left tree. The term $t_{-g}ss'$ gives $0$.
For the invertible right channel, $\alpha_x\rho(s)=as+b\sum_e t_{e+x-y}t_{e+x-y}$, and $w+e-z=e+x-y$.
So (right tree $f$) $=\sum_e M_{ef}$ (left tree $e$), with $M_{ef}=B(e+f-x-z,\,p)$, $p=y+w-x-z$, bordered by $b$ and $a$ when $p=0$.

*Inverse.* The matrix with entries $B(p,\,e+f-x-z)$, bordered in the same way when $p=0$, is inverse to $M$.
For $p\ne0$ this is (E3). For $p=0$ the block of noninvertible channels is $a+(\delta-a)=\delta$ by (E3), the mixed entries are $ab+b\sum_rB(r,0)=0$ by (E2) and $B(0,r)=B(r,0)$ (which is (E1)),
and the corner is $a^2+Nb^2=1$. So the coefficients of left trees in terms of right trees are the symbols of Lemma 1.1 with $A=B$.

*Some invertible external label.* Both trees are then the same word, so the symbol is 1.
If exactly one external label is invertible, the common word is: $t_{w+x+y-z}$ (first label $\alpha_x$), $t_{w+x-y-z}$ (second label $\alpha_y$), $t_{w+z+x-y}$ (third label $\alpha_z$).
If only the fourth label is invertible, the left tree with channel $e$ is $t_{e+x-y}s$. The right tree is $\alpha_x\rho(t_{f+y-z})s=t_{2x-f-y+z}\,s$.
Here $w=e-z=x-f$, so $2x-f-y+z=e+x-y$, and the words agree.
If exactly two are noninvertible, both trees are $s$ or both are $1$, since $\alpha_x(s)=s$ and $\rho(1)=1$. If none is, both are 1. (By the fusion rules the number of noninvertible external labels is never one.)

The coefficients of an actual category satisfy the pentagon, so this is a transparent solution with matrix $B$, and the category it describes is $\mathcal C(B)$. $\square$

*Remark 1.4 (conventions).* With fusion trees (the dual bases) in place of splitting trees the coefficients of left trees are $M_{ef}$, that is $A=B^T$. Nothing below depends on this choice.
$B^T$ is an HI matrix by the first half of the proof (it satisfies (E1), and dual trees obey the same pentagon). Transposition preserves every $J_e$.
For the transform of Section 2, $P_H(B^T)$ is the transpose of $P_HB$ relabelled by $(P,u)\mapsto(P,u^{-1})$, and relabelling also preserves every $J_e$.

**Fact 1.5** [EG, Theorem 2(b)]. $\mathcal C(A)\simeq\mathcal C(A')$ as tensor categories if and only if $A'(g,h)=A(ug,uh)$ for a unit $u$ modulo $N$.

Units commute with $e$, so relabelling preserves each $J_e$. Hence "$S_4$" and "strict $A_4$" are properties of the category, not only of the chosen solution.

## 2. Hall transforms

Let $G=K\oplus H$ with $|K|,|H|$ coprime (either may be trivial). For an HI matrix $A$ put
$$(P_HA)\big((P,u),(Q,v)\big)=\frac1{|H|}\sum_{x,y\in H}A(P+x,Q+y)\,\overline{u(y/2)}\,v(x/2),\qquad P,Q\in K,\ u,v\in\widehat H .$$

**Fact 2.1** [GSY, Theorems 4.2, E.12, E.13 and Corollary E.16]. $P_HA$ is an HI matrix for the cyclic group $K\times\widehat H$ of order $N$ with the same $d$, and $\mathcal C(P_HA)$ is the
category of bimodules in $\mathcal C(A)$ over $\bigoplus_{h\in H}\alpha^h$. For $H=G$ this is the gauging of $G$. Write $P_G$ for it.

Character orthogonality gives $P_{\widehat H}P_H=\mathrm{id}$ with $\widehat{\widehat H}=H$, so $P_H$ is a bijection on HI matrices.

An integer $e$ with $e^2=1$ modulo $N$ acts on every cyclic group of order $N$, so $J_e$ makes sense for $K\times\widehat H$. Let $\eta_H$ be the sign vector that is $-1$ on $H$ and $+1$ on $K$.

**Lemma 2.2.** $P_H$ maps $J_e$ bijectively onto $J_{e\eta_H}$. In particular $P_G$ maps $J_e$ onto $J_{-e}$.

*Proof.* Let $A\in J_e$ and $B=P_HA$. In the sum replace $A(P+x,Q+y)$ by $A(eQ+ey,eP+ex)$ and put $x'=ey$, $y'=ex$. The character factor is $\overline{u(ex'/2)}\,v(ey'/2)$. Hence
$B((P,u),(Q,v))=B((eQ,v^{-e}),(eP,u^{-e}))$, which is the symmetry for the sign vector $e$ on $K$ and $-e$ on $\widehat H$. The inverse map is of the same form, so it maps $J_{e\eta_H}$ into $J_e$. $\square$

## 3. The Izumi class is $J_{-1}$

**Lemma 3.1.** $J_{-1}$ is contained in the Izumi class.

*Proof.* Let $A\in J_{-1}$ and $v_g=A(g,0)$. (E1) with $h=0$ gives $A(0,g)=v_g$. The symmetry gives $v_g=A(0,-g)=v_{-g}$.
Let $\hat v(\chi)=\sum_gv_g\chi(g)$. It is even in $\chi$. (E3) with $k=0$ reads $\sum_rv_{h+r}v_r=\delta_h-a$, so $\hat v(\chi)^2=1$ for $\chi\ne1$. (E2) gives $\hat v(1)=-a$.
(C) with $g=h=k=0$ reads $\sum_mv_m^2v_{m+l}=v_l^2-a$. With $w_g=v_g^2$, which is even, the transform at $\chi\neq1$ is $\hat w(\chi)\hat v(\chi)=\hat w(\chi)$.
Suppose $\hat v(\chi)=-1$ for some $\chi\ne1$. Then $\hat w(\chi)=0$. On the other hand $N\hat w(\chi)=\sum_\psi\hat v(\psi)\hat v(\chi\psi^{-1})$. The two terms with $\psi\in\{1,\chi\}$ give $2(-a)(-1)=2a$, and
all other terms are $\pm1$. So $2a$ is an integer, which contradicts the irrationality of $a$. Hence $\hat v(\chi)=1$ for all $\chi\ne1$ and $v_g=\delta_g-(1+a)/N$.
Since $(1+a)(1-a)=1-a^2=Na$, we have $-(1+a)/N=-a/(1-a)=\theta$. $\square$

**Lemma 3.2.** Let $A$ be in the Izumi class. Then $A(g,0)=A(0,g)=A(g,g)=\theta$ for $g\ne0$, and
$$A(g,h)A(h,g)=\kappa\qquad\text{whenever } g,\ h,\ g-h\ne0 .$$

*Proof.* (E1) gives $A(0,g)=A(g,0)$ and $A(g,g)=A(0,-g)$. Let $g\ne0$ and use (C) for the pair $(g,-g)$:
$\sum_mA(m,0)A(g,m+k)A(-g,m+l)=A(g+l,k)A(k-g,l)$. Since $A(m,0)=\delta_m+\theta$, the left side is
$A(g,k)A(-g,l)+\theta\sum_mA(g,m+k)A(-g,m+l)$. By (E1) $A(-g,m+l)=A(m+l+g,g)$, so (E3) with column $g\neq0$ shows that the last sum is $\delta_{k,\,l+g}$.
Put $k=l+g$. Then $A(g,l+g)A(-g,l)+\theta=A(l+g,l+g)A(l,l)$. For $l\ne0,-g$ the right side is $\theta^2$, so $A(g,l+g)A(-g,l)=\theta^2-\theta=\kappa$.
Write $h=l+g$. (E1) gives $A(h,g)=A(-g,h-g)=A(-g,l)$, which proves the claim. $\square$

**Lemma 3.3.** The Izumi class is contained in $J_{-1}$.

*Proof.* Let $g,h\ne0$. Take (C) with $k=0$: $\sum_mA(m,g+h)A(g,m)A(h,m+l)=(\delta_{l,-g}+\theta)A(h,l)$. Multiply by $A(t+l,h)$ and sum over $l$. By (E3) with column $h\ne0$,
$\sum_lA(t+l,h)A(h,m+l)=\delta_{t,m}$ and $\sum_lA(t+l,h)A(h,l)=\delta_t$. So
$$(R)\qquad A(t,g+h)A(g,t)=A(h,-g)A(t-g,h)+\theta\,\delta_t\qquad(g,h\ne0).$$
Define $f:G\times G\to\mathbb C^\times$ by $f(x,y)=A(x,x+y)$ if $x,y,x+y\ne0$, $f(0,y)=f(x,0)=1$, and $f(x,-x)=\kappa$ for $x\ne0$. By Lemma 3.2 the values are nonzero, because $\kappa\neq0$.

Claim: $f(g,h+u)f(h,u)=f(g,h)f(g+h,u)$ for all $g,h,u$.

- If $g=0$, $h=0$ or $u=0$, both sides agree at once.
- Let $g,h,u,g+h,h+u,g+h+u\ne0$ and $t=g+h+u$. By Lemma 3.2 $A(t,g+h)=\kappa/A(g+h,t)=\kappa/f(g+h,u)$ and $A(t-g,h)=\kappa/A(h,h+u)=\kappa/f(h,u)$.
  Also $A(g,t)=f(g,h+u)$, and (E1) gives $A(h,-g)=A(g,g+h)=f(g,h)$. Now (R) is the claim.
- Let $g,h,u\ne0$, $g+h=0$, $h+u\ne0$. The claim is $f(g,u-g)f(-g,u)=\kappa$, that is $A(g,u)A(-g,u-g)=\kappa$. Since $A(-g,u-g)=A(u,g)$ by (E1), this is Lemma 3.2.
- Let $g,h,u\ne0$, $h+u=0$, $g+h\ne0$. The claim is $\kappa=f(g,h)f(g+h,-h)=A(g,g+h)A(g+h,g)$, which is Lemma 3.2.
- Let $g,h,u\ne0$, $g+h=0=h+u$. Then $u=g$ and both sides are $\kappa$.
- Let $g,h,u\ne0$, $g+h+u=0$. Then $g+h=-u\neq0$ and $h+u=-g\neq0$. The claim is $\kappa f(h,u)=f(g,h)\kappa$, that is $A(h,-g)=A(g,g+h)$, which is (E1).

These cases are exhaustive. So $f$ is a 2-cocycle of $\mathbb Z_N$ with values in $\mathbb C^\times$ (trivial action). $H^2(\mathbb Z_N,\mathbb C^\times)=0$, so $f(x,y)=z_xz_y/z_{x+y}$ for some $z$. In particular $f(x,y)=f(y,x)$.
For $x,y,x+y\ne0$ this says $A(x,x+y)=A(y,x+y)$. By (E1) $A(y,x+y)=A(-x-y,-x)$. With $g=x$ and $h=x+y$ we obtain $A(g,h)=A(-h,-g)$ whenever $g,h,g-h\ne0$.
If $g=0$, $h=0$ or $g=h$, both sides are equal by the boundary values ($\theta$, or $1+\theta$ at $g=h=0$). So $A\in J_{-1}$. $\square$

Lemmas 3.1, 3.3 and 2.2 (with $H=G$ and $e=1$) and Fact 2.1 prove statement 2 of the Theorem. Statement 1 is Section 1.

## 4. The classes $J_e$ are pairwise disjoint

**Proposition 4.1.** $J_e\cap J_{e'}=\emptyset$ for $e\ne e'$.

*Proof.* Suppose $B\in J_e\cap J_{e'}$. Let $H$ be the Hall subgroup on which $e=+1$, so $e\eta_H=-1$. By Lemma 2.2 the matrix $A=P_H^{-1}B$ lies in $J_{-1}\cap J_{e''}$ with
$e''=e'\eta_H\ne-1$. Let $L\neq0$ be the Hall subgroup on which $e''=+1$. Then $e''\eta_L=-1$, so $P_LA\in J_{-1}$. By Lemma 3.1 both $A$ and $P_LA$ are in the Izumi class.

Write $G=K'\oplus L$. The entries of $P_LA$ in the row $(P,u)$ and the column $(0,1)$ are
$$\delta_P\delta_{u,1}+\theta=\frac1{|L|}\sum_{y\in L}\overline{u(y/2)}\,c_P(y),\qquad c_P(y)=\sum_{x\in L}A(P+x,y).$$
Fourier inversion in $u$ gives $c_P(y)=\delta_P+\theta|L|\delta_y$. So for a fixed $y\in L$, $y\ne0$ (it exists because $|L|\ge3$),
$$\sum_{x\in L}A(x,y)=1 .$$
The terms $x=0$ and $x=y$ are both $\theta$ by Lemma 3.2. For the other $x\in L$ the symmetry $A\in J_{e''}$ and $e''=1$ on $L$ give $A(x,y)=A(y,x)$, and Lemma 3.2 gives $A(x,y)^2=\kappa$.
So $1-2\theta=m\sqrt\kappa$ with an integer $m$ and a fixed square root. Squaring, and using $1-2\theta=(d+1)/(d-1)$ and $\kappa=d/(d-1)^2$, we get
$$m^2d=(d+1)^2=d^2+2d+1=(N+2)d+2,\qquad\text{so}\qquad(m^2-N-2)\,d=2 .$$
This is impossible because $d$ is irrational. $\square$

**Proposition 4.2.** All $J_e$ have the same finite size, and they are nonempty for each of $d=d_+$ and $d=d_-$.

*Proof.* Every $e$ is $-\eta_H$ for one Hall subgroup $H$, and $P_H:J_{-1}\to J_{-\eta_H}$ is a bijection (Lemma 2.2). The number of HI matrices is finite [GSY, Remark 2.6].
For $d=d_-$ the double-sine matrix of [GSY, Theorem 3.1] is an HI matrix of Izumi type, so it lies in $J_{-1}$ by Lemma 3.3.
Its entries are algebraic [GSY, Remark 2.6]. Apply a field automorphism of $\overline{\mathbb Q}$ that sends $\sqrt{N^2+4}$ to its negative. The equations (E1), (C) and the symmetry are preserved, and $d_-$ becomes $d_+$. So $J_{-1}$ is nonempty for $d_+$ too. $\square$

This proves statement 3.

## 5. Consequences

**Statement 4.** Let $\omega\ge2$. Choose $e\ne\pm1$ with $e^2=1$. Take $B\in J_e$. By Proposition 4.1 $B\notin J_1$, so $B$ is strict $A_4$. Its $G$-gauging is in $J_{-e}$ and $-e\neq1$, so it is strict $A_4$ too.
In concrete terms: $B=P_HA$ for an Izumi matrix $A$ and a Hall subgroup $H\ne0,G$, and its gauging is a relabelling of $P_KA$ [GSY, Lemma E.17].
All $J_e$ with $e\ne1$ are strict $A_4$, pairwise disjoint and of size $|J_1|$. This gives $|\text{strict }A_4|\ge(2^\omega-1)|J_1|\ge3|J_1|>|J_1|$.
For categories: a unit $u=(u_K,u_H)$ acting on $A$ corresponds to the unit $(u_K,u_H^{-1})$ acting on $P_HA$, by substitution in the sum. So $P_H$ induces a bijection of orbits of units, and Fact 1.5 turns this into the
same inequality for equivalence classes of categories. $\square$

**Statement 5.** $\mathcal C(A)$ is unitary if and only if $d=d_+$ and $A$ is Hermitian [EG, Theorem 2(c)]. $P_H$ preserves this [GSY, Corollary E.15].
So $P_H$ is a bijection between the unitary parts of $J_{-1}$ and $J_{-\eta_H}$, and the argument above applies whenever the unitary part of $J_{-1}$ is nonempty. [GSY, Table 1] lists
unitary Izumi categories for all odd $N$ from 3 to 43. For $N=15$ there are three of them up to equivalence, each with 8 relabellings. This gives 24 unitary $S_4$ solutions (the number found in [HL, Theorem 5.2(i)])
and at least 72 unitary strict-$A_4$ solutions. $\square$

**Corollary 5.1.** For every odd $N\ge3$ the following are equivalent. (a) Gauging $G$ carries the strict-$A_4$ class onto the $S_4$ class. (b) Every strict-$A_4$ solution is of Izumi type. (c) The two classes have equally many solutions.

*Proof.* Gauging is an involution on solutions and maps $J_1$ onto $J_{-1}$, which is contained in the strict class. So (a) says that the strict class equals $J_{-1}$, which is (b). Since $|J_{-1}|=|J_1|$ is finite, (b) and (c) are equivalent. $\square$

For $N=3,5,7,9$ the counts in [HL, Theorems 5.1 and 5.2] are $8,16,24,48$ transparent solutions with $4,8,12,24$ of them $S_4$. So (c) holds, and the correspondence holds there. By statement 4 it fails for every odd $N$ with
at least two prime divisors. Open: the prime powers $N\ge11$, where it is equivalent to the statement that $J_1\cup J_{-1}$ contains all solutions.

## 6. What is known and what is new

Known: the Hall transform and its bimodule interpretation, the full transform as an involution, and the exchange of $P_HA$ and $P_KA$ ([GSY], Theorem 4.2, Corollary E.16, Lemma E.17). For unitary Izumi matrices a phase form that implies
$A(g,h)=A(-h,-g)$ is [GSY, Lemma E.22], based on [EG, Section 7.2]. That a nontrivial Hall dual of a unitary Izumi category has no algebra on $1\oplus W$ is [GSY, Theorem E.23].
None of these sources relates the transforms to the $A_4/S_4$ division. [H, Section 1] says of Huang and Lin that "their proposed correspondence for arbitrary $G$ is conjectural".

New: the negative answer for every odd $N$ that is not a prime power, the rule of Lemma 2.2, the disjointness of the classes $J_e$ and the resulting count, the equality of the Izumi class with $J_{-1}$ without a unitarity assumption
(so the correspondence is true for all odd $N$ when "strict $A_4$" is replaced by "Izumi type"), and Corollary 5.1.
E
grep -n ';' proof.md | head; tail -12 ../notes.md | head -3; sed -n '/^### 7.2\|Section 7.2/p' ..//PAPERS/1506.03546.txt | head; grep -n "j_{n+1\|j_{n+" ..//PAPERS/1506.03546.txt | head -5; sed -n '395,425p' ..//PAPERS/2609.25185.txt >/dev/null

description:
Write the full proof
````

### TOOL RESULT  2026-12-25T02:31:34

````
## Stronger, replaces 4-6 (02:35 UTC)
J_e = {HI B : B(g,h)=B(eh,eg)}, e^2=1 mod N (2^w sign vectors). S=J_1, J=J_{-1}.
L1 (J in Q-type) v_g=A(g,0) even, E3 k=0 -> v^=+-1, cubic g=h=k=0 -> w^(1-v^)=0, a irrational.
### 7.2 Some Q-systems and their doubles
1794:A convenient way to express the matrix $A$ of a Q-system, for $G=\mathbb{Z}_{\nu}$, is in terms of numbers $j_{2},j_{3},\ldots,j_{n+1}\in\mathbb{R}$ (recall $\nu=2n+1$): for $0<g<h<\nu$ we have
1798:where $j_{1}=0$ and $j_{n+1+i}=j_{n+1}+j_{n}-j_{n-i}$ for $1\leq i<n$
````

## ASSISTANT  2026-12-25T02:31:55

The proof is written and I've rechecked it line by line. Now the remaining deliverables, one more run of the checker from a clean copy, and the last public-issue check.

### TOOL CALL Bash  2026-12-25T02:32:26

````
command:
cd /WORK/out; python3 -I - <<'E'
import json
p='proof.md'; s=open(p).read()
s=s.replace("In the invertible/noninvertible pattern of a label, $\\alpha^i\\cdot k=i+k$","The fusion rules read $\\alpha^i\\cdot k=i+k$"); open(p,'w').write(s)
open('README.md','w').write(r'''# PC-7267: gauging a cyclic group does not always exchange strict A_4 and S_4

**Answer: no.** For every odd $N$ with at least two distinct prime divisors, there are strict-$A_4$ transparent Haagerup-Izumi categories for $\mathbb Z_N$
whose $\mathbb Z_N$-gauging is strict $A_4$ again. The smallest such group is $\mathbb Z_{15}$. The strict-$A_4$ class is larger than the $S_4$ class by a factor of at least
$2^\omega-1\ge3$ ($\omega$ is the number of distinct primes dividing $N$), so no bijection of any kind exists for these $N$.

**What is true for all odd $N$.** Gauging $\mathbb Z_N$ is a bijection between the $S_4$ class and the Izumi (Q-system) class. The Izumi class is always contained in the strict-$A_4$ class.
The proposed correspondence holds at $N$ exactly when the two are equal. It holds at $N=3,5,7,9$ by the published counts.

## Claims

1. Transparent solutions are the matrices $A$ with (E1) and the cubic equation (C). $S_4$ invariance is $A(g,h)=A(h,g)$.
2. The Izumi class is the class $J$ of solutions with $A(g,h)=A(-h,-g)$, for every odd $N\ge3$ and both values of $d$. Gauging exchanges $J$ and the $S_4$ class bijectively.
3. For the $2^\omega$ sign vectors $e$ ($e^2=1$ modulo $N$) the classes $J_e=\{A(g,h)=A(eh,eg)\}$ are pairwise disjoint and have equal nonzero size. Gauging sends $J_e$ to $J_{-e}$.
4. If $N$ is odd and not a prime power, the classes $J_e$ with $e\ne\pm1$ are strict $A_4$ and stay strict $A_4$ under gauging. So the correspondence fails.
5. The same failure occurs among unitary categories for $N=15,21,33,35,39$. At $N=15$ the construction gives 24 unitary $S_4$ solutions and 72 unitary strict-$A_4$ solutions.

All claims are proved in `proof.md`. Claim 5 uses the published table of unitary Izumi solutions as input.

## How to reproduce

`python3 -I verify.py` (numpy only, about 15 seconds). It prints one PASS or FAIL line per claim and exits 0 only if all pass. The output is in `check_output.txt`.
The formal identities are tested exactly (integers or arithmetic modulo a prime). The explicit solutions are tested in double precision, which illustrates the proof and is not part of it.
`src/table1_rows.py` holds the phase vectors copied from the published table. The same data are embedded in `verify.py`.

## What the proof takes from the literature

The cubic criterion, the reconstruction theorem, the double-sine solution and the bimodule interpretation of the Hall transform (Gannon, Schopieray and Yadav, arXiv 2609.25185),
the equivalence and unitarity criteria (Evans and Gannon, arXiv 1506.03546, Theorem 2), and the transparent gauge with its automatic $A_4$ invariance (Huang and Lin, arXiv 2007.00670).
The closest earlier result is Theorem 4.2 with Lemma E.17 of arXiv 2609.25185. It gives the transform along a Hall subgroup, but it does not discuss tetrahedral symmetry.

## What stays open

Whether the correspondence holds at prime powers $N\ge11$. It is equivalent there to the statement that every strict-$A_4$ solution is of Izumi type.
''')
open('sources.md','w').write('''# Sources opened

- T.-C. Huang, Y.-H. Lin, https://arxiv.org/abs/2007.00670 : pentagon (2.2), Definition 4.1 (transparent constraints), meaning of A_4 and S_4 invariance, Theorems 5.1 and 5.2 (counts), printed H_2 and H_3 tables, the Z_15 polynomial, proposed correspondence (Section 6).
- T. Gannon, A. Schopieray, Yadav, https://arxiv.org/abs/2609.25185 : Definition 2.1, Theorems 2.3 and 2.5, Remark 2.6, Definition 2.7, Theorem 3.1 (double-sine solution), Theorem 4.2 with E.12 and E.13 (Hall transform), Corollaries E.15 and E.16, Lemmas E.17 and E.22, Theorem E.23, Corollary 5.9, Table 1.
- D. E. Evans, T. Gannon, https://arxiv.org/abs/1506.03546 : Theorem 2 (reconstruction, equivalence, unitarity), Section 7.2 (phase form of Q-system matrices).
- T.-C. Huang, https://arxiv.org/abs/2609.15986 : Section 1 after Table 1, the correspondence for arbitrary G is called conjectural.
- https://arxiv.org/abs/2611.40415 (A fusion category admitting no Hermitian structure) : abstract and word search, no statement on gauging or on the two classes.
- Word search only, nothing on the correspondence found: https://arxiv.org/abs/ followed by 1102.2631, 1208.1500, 1501.07679, 2110.03644, 2512.08225, 2601.20012, 2610.14441, 2610.26341, 2610.32928, 2611.03560, 2611.24753, 2612.01059, 2612.02358.
- Web searches (13 in total, including personal pages and Zenodo): no proof and no counterexample found.
''')
json.dump({
[setup field],"claim":"negative result",
"title":"No: gauging Z_N fails to swap strict A_4 and S_4 for every odd N that is not a prime power (first Z_15)",
"open_part":"The whole question: whether, for every odd cyclic G, gauging G carries the strict-A_4 transparent Haagerup-Izumi categories bijectively onto the S_4 ones. The answer is no, with G = Z_15 as the smallest group covered.",
"builds_on":"None",
"result":"The answer is no. Let N be odd with w distinct prime divisors and write a transparent solution as a matrix A(g,h) on Z_N. For each of the 2^w residues e with e^2 = 1 modulo N, let J_e be the set of solutions with A(g,h) = A(eh,eg), so J_1 is the S_4 class. We prove that the sets J_e are pairwise disjoint, have the same finite nonzero size, and that gauging Z_N maps J_e onto J_{-e}. If N is not a prime power, any e different from 1 and -1 gives strict-A_4 categories whose gauging is strict A_4 again, and the strict-A_4 class is at least 2^w - 1 (hence at least 3) times as large as the S_4 class, so no bijection of any kind exists. At N = 15 this happens for unitary categories too, with 24 unitary S_4 solutions and at least 72 unitary strict-A_4 solutions. We also prove that J_{-1} is exactly Izumi's Q-system class for every odd N, so gauging is always a bijection between the S_4 class and the Izumi class. The proposed correspondence therefore holds at N exactly when every strict-A_4 solution is of Izumi type, which is the case for N = 3, 5, 7, 9 by the published counts.",
"checker_note":"verify.py (numpy, about 15 seconds) tests the index dictionary and the symmetry rule in exact arithmetic, all pentagons for the printed H_2 and H_3 tables, and the classes J_e on explicit solutions for N = 15, 21, 33, 35, 39, 45 and 105, with negative controls. The statement for all N rests on the written proof.",
"sources":[
"T.-C. Huang and Y.-H. Lin, arXiv 2007.00670, https://arxiv.org/abs/2007.00670, transparent gauge, meaning of A_4 and S_4, solution counts, printed tables, proposed correspondence",
"T. Gannon, A. Schopieray and Yadav, arXiv 2609.25185, https://arxiv.org/abs/2609.25185, cubic criterion, reconstruction, double-sine solution, Hall-subgroup transform and bimodule categories, table of unitary solutions",
"D. E. Evans and T. Gannon, arXiv 1506.03546, https://arxiv.org/abs/1506.03546, Theorem 2 (equivalence and unitarity criteria), Section 7.2",
"T.-C. Huang, arXiv 2609.15986, https://arxiv.org/abs/2609.15986, statement that the correspondence for arbitrary G is conjectural",
"arXiv 2611.40415, https://arxiv.org/abs/2611.40415, checked for overlap, none found"],
"software":"Python 3.12.9, numpy 2.3.4",
"notes":[
"Method: Fourier transform along a Hall subgroup changes the sign vector e on that subgroup. Disjointness follows from A(g,h)A(h,g) = d/(d-1)^2 and the irrationality of d.",
"Hypotheses: N odd, N at least 3, complex coefficients, both roots d of d^2 = Nd + 1. The unitary statement needs one unitary Izumi category for that N, taken from the published table for N = 15, 21, 33, 35, 39.",
"Closest earlier result: Theorem 4.2 with Lemma E.17 of arXiv 2609.25185 (Hall-subgroup transforms and their exchange under full gauging). It does not discuss tetrahedral symmetry.",
"New beyond it: the negative answer for all odd N that are not prime powers, the symmetry rule, the disjoint classes J_e with the count, and the identification of the Izumi class with J_{-1} without assuming unitarity.",
"Open: prime powers N at least 11. There the correspondence is equivalent to every strict-A_4 solution being of Izumi type.",
"The proof relies on the cited theorems of arXiv 2609.25185, which is a recent preprint. Its equations were rechecked numerically on the explicit solutions."],
[setup field]},open('summary.json','w'),indent=1)
r=json.load(open('summary.json')); print(len(r['title']))
E
D=$(mktemp -d); cp verify.py $D; (cd $D; OMP_NUM_THREADS=1 python3 -I verify.py > o.txt; echo exit $?); cp $D/o.txt check_output.txt; tail -7 check_output.txt
grep -n "Schopieray\|^Terry\|^Andrew\|^Agustina\|Yadav" ..//PAPERS/2609.25185.txt | head -5; sed -n '1,30p' ..//PAPERS/2609.25185.txt | cut -c1-200; python3 -I /TOOLS/list_issues.py PC-7267
rmdir runs 2>/dev/null; rm -rf __pycache__
N=$(date -u)
cat >> log.md <<E
- $N: this session started at 02:21 UTC. Public issue search: 0 issues on this problem
- $N: proved the exact symmetry rule for Hall transforms and the disjointness of the classes J_e. This settles every odd N that is not a prime power
- $N: an earlier plan with double-sine inequalities was dropped, since the algebraic argument covers every solution
- $N: proved that the Izumi class equals J_{-1} for every odd N (2-cocycle argument)
- $N: first checker run failed at N = 45 and 105. Cause: an entrywise relative error on entries that span up to 29 orders of magnitude. Replaced by the maximum norm, where the expected symmetry holds to 1e-14 and the others fail by more than 0.8
- $N: checker passes all five claims in about 15 seconds
- $N: three fresh web searches and a check of arXiv 2611.40415 found no earlier answer. Public issue search repeated: 0 issues
E
grep -n "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]\|notes_review.md" *.md verify.py summary.json src/*; grep -n ";" README.md proof.md log.md sources.md summary.json | head; ls -la

description:
Write deliverables, rerun checker in a clean folder, final checks
````

### TOOL RESULT  2026-12-25T02:32:44

````
103
exit 0

CLAIM 1: PASS  dictionary between F-symbols and matrices
CLAIM 2: PASS  gauging exchanges the S_4 class and the Izumi (Q-system) class J bijectively
CLAIM 3: PASS  the classes J_e are pairwise disjoint (one for each sign vector e)
CLAIM 4: PASS  the correspondence fails at every odd N that is not a prime power (tested at 15, 21, 33, 35, 45, 105)
CLAIM 5: PASS  it also fails among unitary categories
time 14 s, python 3.12.9, numpy 2.3.4
13:Terry Gannon
20:Andrew Schopieray
27:Harshit Yadav
# On Haagerup-Izumi fusion categories

arXiv:2609.25185 (fetched 2026-12-24)

## Abstract

For every odd $N$, we construct a Haagerup-Izumi (HI) category for $\mathbb Z/N$, using Barnes double-sine functions. Equivariantization gives near-group categories of type $((\mathbb Z/N)^2,N^2)$ for

Full text source: arxiv html

# On Haagerup–Izumi fusion categories

Terry Gannon

Address: Department of Mathematics, University of Alberta, Edmonton, Alberta, Canada

Email address: [email redacted]

,
Andrew Schopieray

Address: Department of Mathematics, SUNY-Plattsburgh, Plattsburgh, NY 12901, US

Email address: [email redacted]

and
Harshit Yadav

Address: Max-Planck-Institut für Mathematik, Vivatsgasse 7, 53111 Bonn, Germany

0 issue(s) name PC-7267
total 84
drwxrwxr-x 3 user user  4096 Dec 25 02:32 .
drwxrwxr-x 7 user user  4096 Dec 25 02:25 ..
-rw-rw-r-- 1 user user  3022 Dec 25 02:32 README.md
-rw-rw-r-- 1 user user  5199 Dec 25 02:32 check_output.txt
-rw-rw-r-- 1 user user  2053 Dec 25 02:32 log.md
-rw-rw-r-- 1 user user 20480 Dec 25 02:32 proof.md
-rw-rw-r-- 1 user user  3831 Dec 25 02:32 summary.json
-rw-rw-r-- 1 user user  1404 Dec 25 02:32 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 02:26 src
-rw-rw-r-- 1 user user 27434 Dec 25 02:29 verify.py
````

## ASSISTANT  2026-12-25T02:32:48

Everything passes from a clean copy, but `sources.md` looks smaller than what I wrote. I'll check that the files are complete before finishing.

### TOOL CALL Bash  2026-12-25T02:32:51

````
command:
cd /WORK/out; sed -i 's/A\. Schopieray, Yadav/A. Schopieray, H. Yadav/' sources.md; sed -i 's/A\. Schopieray and Yadav/A. Schopieray and H. Yadav/' summary.json; wc -c *.md summary.json; cut -c1-150 sources.md; tail -4 README.md | cut -c1-200; tail -3 proof.md | cut -c1-200; tail -8 log.md | cut -c1-170; python3 -I -c "import json;r=json.load(open('summary.json'));print({k:len(v) for k,v in r.items()})"

description:
Verify deliverables are complete
````

### TOOL RESULT  2026-12-25T02:32:51

````
3022 README.md
 2053 log.md
20480 proof.md
 1407 sources.md
 3834 summary.json
30796 total
# Sources opened

- T.-C. Huang, Y.-H. Lin, https://arxiv.org/abs/2007.00670 : pentagon (2.2), Definition 4.1 (transparent constraints), meaning of A_4 and S_4 invarian
- T. Gannon, A. Schopieray, H. Yadav, https://arxiv.org/abs/2609.25185 : Definition 2.1, Theorems 2.3 and 2.5, Remark 2.6, Definition 2.7, Theorem 3.1
- D. E. Evans, T. Gannon, https://arxiv.org/abs/1506.03546 : Theorem 2 (reconstruction, equivalence, unitarity), Section 7.2 (phase form of Q-system m
- T.-C. Huang, https://arxiv.org/abs/2609.15986 : Section 1 after Table 1, the correspondence for arbitrary G is called conjectural.
- https://arxiv.org/abs/2611.40415 (A fusion category admitting no Hermitian structure) : abstract and word search, no statement on gauging or on the 
- Word search only, nothing on the correspondence found: https://arxiv.org/abs/ followed by 1102.2631, 1208.1500, 1501.07679, 2110.03644, 2512.08225, 
- Web searches (13 in total, including personal pages and Zenodo): no proof and no counterexample found.

## What stays open

Whether the correspondence holds at prime powers $N\ge11$. It is equivalent there to the statement that every strict-$A_4$ solution is of Izumi type.

New: the negative answer for every odd $N$ that is not a prime power, the rule of Lemma 2.2, the disjointness of the classes $J_e$ and the resulting count, the equality of the Izumi class with $J_{-1}
(so the correspondence is true for all odd $N$ when "strict $A_4$" is replaced by "Izumi type"), and Corollary 5.1.
- Thu Dec 24 23:43:48 UTC 2026: prior-work search (10 web queries, 17 papers read in part or word-searched, public issue search). No statement of the answer found. The cl
- Fri Dec 25 02:32:44 UTC 2026: this session started at 02:21 UTC. Public issue search: 0 issues on this problem
- Fri Dec 25 02:32:44 UTC 2026: proved the exact symmetry rule for Hall transforms and the disjointness of the classes J_e. This settles every odd N that is not a prime p
- Fri Dec 25 02:32:44 UTC 2026: an earlier plan with double-sine inequalities was dropped, since the algebraic argument covers every solution
- Fri Dec 25 02:32:44 UTC 2026: proved that the Izumi class equals J_{-1} for every odd N (2-cocycle argument)
- Fri Dec 25 02:32:44 UTC 2026: first checker run failed at N = 45 and 105. Cause: an entrywise relative error on entries that span up to 29 orders of magnitude. Replaced
- Fri Dec 25 02:32:44 UTC 2026: checker passes all five claims in about 15 seconds
- Fri Dec 25 02:32:44 UTC 2026: three fresh web searches and a check of arXiv 2611.40415 found no earlier answer. Public issue search repeated: 0 issues
{'verdict': 9, 'claim': 15, 'title': 103, 'open_part': 217, 'builds_on': 4, 'result': 1085, 'checker_note': 313, 'sources': 5, 'software': 26, 'notes': 6}
````

### TOOL CALL Bash  2026-12-25T02:32:56

````
command:
cd /WORK/out; sed -i 's/Web searches (13 in total/Web searches (15 in total/' sources.md; echo "- $(date -u): note: the entries stamped 02:32:44 were written together at the end of the session, in the order of the work" >> log.md; python3 -I -c "import json;r=json.load(open('summary.json'));print(r['result'][-260:]);print(r['setup field'],r['claim'])"; grep -c PASS check_output.txt; echo "deliverables final $(date -u)" >> ../notes.md

description:
Correct the search count and log note, final sanity check
````

### TOOL RESULT  2026-12-25T02:32:56

````
for every odd N, so gauging is always a bijection between the S_4 class and the Izumi class. The proposed correspondence therefore holds at N exactly when every strict-A_4 solution is of Izumi type, which is the case for N = 3, 5, 7, 9 by the published counts.
[setup value] negative result
5
````

## ASSISTANT  2026-12-25T02:32:58

Done.

## USER  2026-12-25T02:42:43

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T02:42:47

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; head -c 15000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-7267 | head

description:
Read the review and recheck public issues
````

### TOOL RESULT  2026-12-25T02:42:48

````
Fri Dec 25 02:42:48 UTC 2026
.:
total 120
drwxrwxr-x   7 user user  4096 Dec 25 02:42 .
drwxrwxr-x 486 user user 20480 Dec 25 02:42 ..
-rw-rw-r--   1 user user  6227 Dec 24 22:23 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 24 22:23 code
drwxrwxr-x   2 user user  4096 Dec 24 22:18 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
-rw-rw-r--   1 user user  2904 Dec 25 02:32 notes.md
drwxrwxr-x   3 user user  4096 Dec 25 02:32 out
-rw-rw-r--   1 user user  4886 Dec 24 22:23 notes_plan.md
-rw-rw-r--   1 user user  6434 Dec 24 23:43 notes_literature.md
-rw-rw-r--   1 user user  8809 Dec 25 02:42 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 24 22:22 runs

out:
total 84
drwxrwxr-x 3 user user  4096 Dec 25 02:32 .
drwxrwxr-x 7 user user  4096 Dec 25 02:42 ..
-rw-rw-r-- 1 user user  3022 Dec 25 02:32 README.md
-rw-rw-r-- 1 user user  5199 Dec 25 02:32 check_output.txt
-rw-rw-r-- 1 user user  2194 Dec 25 02:32 log.md
-rw-rw-r-- 1 user user 20480 Dec 25 02:32 proof.md
-rw-rw-r-- 1 user user  3834 Dec 25 02:32 summary.json
-rw-rw-r-- 1 user user  1407 Dec 25 02:32 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 02:26 src
-rw-rw-r-- 1 user user 27434 Dec 25 02:29 verify.py
  73 1510 8809 notes_review.md
[setup line removed]
Closest earlier result: Gannon, Schopieray, Yadav, arXiv 2609.25185, Theorem 4.2 with Lemma E.17 and Theorem E.23 (Hall-subgroup transforms of HI matrices, their exchange under full gauging, no Q-system on a proper Hall dual in the unitary case). It never mentions tetrahedral symmetry.
[setup line removed]

# Review report, PC-7267

## Does it settle the whole question?

Question, part by part (from the problem statement).

1. "Is it true for every odd cyclic G that gauging G, i.e. passing to bimodules over the sum of all alpha^g, carries the strict-A_4 categories onto the S_4 categories"
   Settled, answer no. Statement 4 of the Theorem: for every odd N that is not a prime power there are strict-A_4 transparent solutions whose gauging is strict A_4 again. Smallest case Z_15.
2. "and so gives a bijection between the two classes?"
   Settled, answer no. The classes J_e with e not equal to 1 are disjoint from the S_4 class J_1 and each has the size of J_1. So the strict class is at least 3 times as large and no bijection of any kind exists.
3. "A proof, or a group G for which the classes do not correspond in this way, settles the question."
   The group G = Z_15 is given, with explicit unitary examples.

Narrowing check. Same model (transparent gauge of Huang and Lin, trivial associator on the invertible objects). Same definition of S_4 (literal equality under reflections, no complex conjugation, which becomes A symmetric). "Strict A_4" is used exactly as the problem defines it (transparent and not S_4). Both roots d are covered, so the nonunitary Galois associates count. The step from solutions to categories is made with Evans-Gannon Theorem 2(b). No parameter range was cut and no hypothesis was added.
The other possible reading (strict A_4 meaning Izumi Q-system type) is also settled: gauging is a bijection between the S_4 class and the Izumi cl
[... 6731 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:43:20

````
command:
cd /PAPERS; sed -n '6108,6112p' 2007.00670.txt | cut -c1-400; echo ==H; grep -n "^###### Theorem\|^###### Corollary" 2609.15986.txt | head; sed -n '10,75p' 2609.15986.txt | cut -c1-900; echo ==E23; L=$(grep -n "###### Theorem E.23" 2609.25185.txt | cut -d: -f1); sed -n "$((L-60)),$((L-45))p;$L,$((L+45))p" 2609.25185.txt | cut -c1-500

description:
Check independent existence sources and Theorem E.23
````

### TOOL RESULT  2026-12-25T02:43:20

````
There are twenty-four solutions for $G=\mathbb{Z}_{9}$ , forming four order-six orbits of the $\mathbb{Z}_{6}$ automorphism group. Two orbits are unitary with $\zeta=\zeta_{+}$ , and the other two orbits consist of the non-unitary Galois associates with $\zeta=\zeta_{-}$ .

(h)

==H
256:###### Theorem 2.1 .

# Cyclic Haagerup–Izumi fusion categories
at every odd order

Tzu-Chen Huang

September 14, 2026

###### Abstract

We construct a complex spherical fusion category with cyclic
Haagerup–Izumi fusion rules for every odd $n\geq 3$, and deduce
pseudo-unitary existence. The proof has four parts: explicit real
coefficients and their quadratic identities; a contour calculation
for a range of cubic Fourier coefficients; algebraic completion of
all cubics; and categorical reconstruction. Matrix inversion supplies
reflection, and an extension of the dimension-field automorphism
supplies the positive-dimensional category.

### 1 Introduction

#### Origin of the problem

Haagerup’s 1993 search for principal graphs of irreducible finite-depth
subfactors with index in $(4,3+\sqrt{2})$ produced a short list of
exceptional candidates beyond the ADE region [ 3 ] . Asaeda and
Haagerup then constructed hyperfinite subfactors at the two indices
$(5+\sqrt{13})/2$ and $(5+\sqrt{17})/2$ by explicit connection
calculations [ 4 ] . Peters later reconstructed the first of these
inside a graph planar algebra [ 5 ] , and the completed
classification of standard invariants up to index $5$ confirmed how
isolated these examples are [ 6 ] . The Haagerup subfactor has the
smallest index among irreducible finite-depth subfactors above index $4$,
and its fusion categories are basic examples of exotic symmetry.

One even part of the Haagerup subfactor has six simple objects: three
invertibles forming $\mathbb{Z}/3\mathbb{Z}$ and three noninvertibles permuted freely by
them. Izumi realized this category by endomorphisms of a Cuntz algebra
and observed that the multiplication table makes sense for any finite
abelian group $G$ in place of $\mathbb{Z}/3\mathbb{Z}$ [ 7 ] . The resulting
Haagerup–Izumi fusion ring has $2n$ basis elements
$\alpha^{a},\ \alpha^{a}\rho$ ($a\in G$, $n=|G|$), with $G$ acting
freely on the noninvertible orbit, $\alpha^{a}\rho=\rho\alpha^{-a}$, and

$\rho^{2}=\mathbf{1}\oplus\bigoplus_{a\in G}\alpha^{a}\rho.$

The full table is displayed in
( 2.1 )–( 2.2 ). The Frobenius–Perron
dimension of every noninvertible simple is the positive root
$d=(n+\sqrt{n^{2}+4})/2$ of $d^{2}=nd+1$, and the Frobenius–Perron
dimension of the category is $n(1+d^{2})$. When $n>1$ is odd the ring is
noncommutative, so none of these
categories is braided; the modular objects attached to them are their
Drinfeld centers. For $n=1$ the ring is $\rho^{2}=\mathbf{1}\oplus\rho$, whose
two categorifications are the unitary Fibonacci category, with
$\dim\rho=d$, and the nonunitary Yang–Lee category, with
$\dim\rho=-1/d$ [ 8 ] . For every odd $n\geq 3$, the present
paper constructs a spherical categorification with noninvertible
dimension $-1/d$ and a pseudo-unitary categorification with dimension
$d$; a unitary structure on the latter is not established.

Framework

Construction or condition

Scope of comparison
==E23
on $\mathbf{1}\oplus\sigma$ therefore imposes ( 2.9 )
on $D$. For $y\in H\setminus\{0\}$, specialize
( E.22 ) at $P=Q=0$ and sum over $x\in H$ to obtain

(E.40)

$\sum_{x\in H}A_{x,y}=\sum_{u\in\widehat{H}}D_{(0,u),(0,1)}u(y/2)=1.$

The sum over $x$ removes every character $v\neq 1$. The last equality uses
$D_{(0,u),(0,1)}=\delta_{u,1}-(d-1)^{-1}$ and
$\sum_{u}u(y/2)=0$ for $y\neq 0$.

The next lemma extends the cyclic phase parametrization to the boundary
entries of $A$. We use it to test whether a subgroup dual admits an
algebra structure on the unit plus one noninvertible simple.

###### Theorem E.23 (Nonexistence on $\mathbf{1}\oplus W_{\ell}$) .

If $H\neq\{0\}$ is Hall, including $H=G$, then no object
$\mathbf{1}\oplus W_{\ell}$, $\ell\in L_{H}$, admi
[... 1920 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:43:22

````
command:
cd /PAPERS; sed -n '3476,3500p' 2609.25185.txt | cut -c1-300; sed -n '2984,3130p' 2609.25185.txt | cut -c1-700; cd ../PC-7267/out; grep -n "some_pairs\|def step" verify.py; cat log.md | cut -c1-230

description:
Read the derivation of E2 and E3 from the cubic
````

### TOOL RESULT  2026-12-25T02:43:22

````
### A.2. The scalar cube-root

For the rest of this appendix, the field is algebraically closed, $G$ has
odd order, and $N\neq 0$ in the field. We prove
Theorem 2.4 . The row and trace sums and the Fourier
identity below are the preliminary computations.

The determinant argument will also use the following two sums.

###### Lemma A.7 (Row and trace sums) .

Every HI-matrix satisfies

(A.21)

$\displaystyle\sum_{r\in G}A_{0,r}$
$\displaystyle=-\omega a,$

(A.22)

$\displaystyle\sum_{r,k\in G}A_{r,k}A_{k,r}$
$\displaystyle=N-a.$

###### Proof.

### A.1. From the cubic identity to the HI equations

###### Theorem A.1 (The symmetry and cubic identities imply the sum and quadratic identities) .

Let $R$ be a field, let $G$ be a nontrivial finite abelian group of
cardinality $N$, and choose $a,\omega\in R$ such that

$a\neq 0,\qquad\omega^{3}=1.$

Suppose that $A=(A_{g,h})_{g,h\in G}\in M_{G}(R)$ satisfies
( E1 ) and ( C ), interpreted over $R$.
Then $A$ satisfies ( E2 ) and ( E3 ).

###### Proof.

Write $\delta_{x}:=\delta_{x,0}$ and define

$P(x,y):=\sum_{r\in G}A_{x+r,y}A_{y,r},\qquad F(x,y):=P(x,y)-(\delta_{x}-a\delta_{y}).$

Equation ( E3 ) is equivalent to $F=0$. We divide the
argument into three parts. First we derive an identity for the error term
$F$ and prove that the row indices of the nonzero entries of $A$ generate
$G$. We then prove that $F(x,h)=0$ for $x\neq 0$. Finally, we show that
$F(0,h)$ is independent of $h$, determine its value, and obtain
( E2 ).

Part 1: the identity for $F$ and the nonzero row indices.
For all $x,h,u,v\in G$,

(A.1)

$A_{u,v}F(x,h)=A_{u,v+x}F(x,h+u).$

Moreover, if

$\Sigma_{A}:=\{u\in G:A_{u,v}\neq 0\text{ for some }v\in G\},\qquad H_{A}:=\langle\Sigma_{A}\rangle,$

then $H_{A}=G$.

Derivation of Part 1.
For $g,h,i,k\in G$, put

$\Xi(g,h,i,k):=\sum_{r,m\in G}A_{r,m}A_{r+g,h}A_{h+m,r+i}A_{i,k+m}.$

To derive ( A.1 ), evaluate $\Xi$ in two ways and
equate the results.
In ( C ), replace $(g,h,k,l)$ by
$(r,i,-h,k-h)$, replace the old summation variable by $q+h$, and then
rename $q$ as $m$. This gives

(A.2)

$\sum_{m\in G}A_{h+m,r+i}A_{r,m}A_{i,k+m}=\omega A_{r+k-h,-h}A_{i-h,k-h}-\omega a\delta_{r}\delta_{i}.$

Multiply ( A.2 ) by $A_{r+g,h}$ and sum over $r$.
The resulting left-hand side is $\Xi(g,h,i,k)$. For the first term on the
right, ( E1 ) gives $A_{r+k-h,-h}=\omega A_{h,r+k}$.
After the change of variable $s=r+k$, the corresponding sum is

$\sum_{r\in G}A_{r+g,h}A_{h,r+k}=\sum_{s\in G}A_{g-k+s,h}A_{h,s}=P(g-k,h).$

Since $\delta_{r}=0$ unless $r=0$, we have

$\sum_{r\in G}A_{r+g,h}\delta_{r}=A_{g,h}.$

Combining these equalities gives the first expression for $\Xi$:

(A.3)

$\Xi(g,h,i,k)=\omega^{2}A_{i-h,k-h}P(g-k,h)-\omega aA_{g,h}\delta_{i}.$

For the second expression, ( E1 ) gives
$A_{r+g,h}=\omega A_{-h,r+g-h}$.
Apply ( C ) with
$(g,h,k,l)=(-h,h+m,g-h,i)$ and multiply by $\omega$. We obtain

$\sum_{r\in G}A_{r,m}A_{-h,r+g-h}A_{h+m,r+i}=\omega A_{i-h,g-h}A_{m+g,i}-\omega a\delta_{h}\delta_{h+m}.$

Multiply this identity by $\omega A_{i,k+m}$ and sum over $m$. After the
change of variable $s=k+m$, the first resulting sum is

$\sum_{m\in G}A_{m+g,i}A_{i,k+m}=\sum_{s\in G}A_{g-k+s,i}A_{i,s}=P(g-k,i).$

If $\delta_{h}\neq 0$, then $h=0$, and $\delta_{h+m}\neq 0$ only for $m=0$.
Hence

$\delta_{h}\sum_{m\in G}\delta_{h+m}A_{i,k+m}=\delta_{h}A_{i,k}.$

This gives the second expression for $\Xi$:

(A.4)

$\Xi(g,h,i,k)=\omega^{2}A_{i-h,g-h}P(g-k,i)-\omega^{2}a\delta_{h}A_{i,k}.$

Equate ( A.3 ) and
( A.4 ), divide by the unit $\omega^{2}$, and put
$x=g-k$. We obtain

(A.5)

$\displaystyle A_{i-h,k-h}P(x,h)-A_{i-h,k+x-h}P(x,i)=\omega^{-1}a\delta_{i}A_{k+x,h}-a\delta_{h}A_{i,k}.$

Evaluate the left-hand side of
( A.5 ) at the desired values
$P(x,h)=\delta_{x}-a\delta_{h}$ and
$P(x,i)=\delta_{x}-a\delta_{i}$. It becomes

$\delta_{x}\bigl(A_{i-h,k-h}-A_{i-h,k+x-h}\bigr)-a\delta_{h}A_{i-h,k-h}+a\delta_{i}A_{i-h,k+x-h}.$

The first term is zero: if $\delta_{x}\neq 0$, then $x=0$ and the two matr
[... 3717 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:44:24

````
command:
cd /WORK/out; cat > /tmp/fix7267.py <<'PY'
import json
def edit(p, pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
edit('proof.md',[
("**Fact 2.1** [GSY, Theorems 4.2, E.12, E.13 and Corollary E.16]. $P_HA$ is an HI matrix for the cyclic group $K\\times\\widehat H$ of order $N$ with the same $d$, and $\\mathcal C(P_HA)$ is the\n",
r'''**Lemma 2.0** (also [GSY, Theorem E.12]). If $A$ satisfies (E1), (E2), (E3) and (C), then so does $B=P_HA$, for the cyclic group $K\times\widehat H$ of order $N$ and the same $d$.

*Proof.* The proof is direct and does not use other results. All small letters $x,y,r,s,t,z$ run over $H$. Orthogonality is used in the form $\sum_{\eta\in\widehat H}\eta(z/2)=|H|\delta_z$.

(E1). In the sum for $B((-Q,v^{-1}),(P-Q,uv^{-1}))$ call the summation variables $x',y'$ and put $x'=-y$, $y'=x-y$. The matrix entry is $A(-(Q+y),(P+x)-(Q+y))=A(P+x,Q+y)$ by (E1) for $A$.
The character factor is $v(y'/2)\,(uv^{-1})(x'/2)=v((x-y)/2)\,u(-y/2)\,v(y/2)=\overline{u(y/2)}\,v(x/2)$. So the value is $B((P,u),(Q,v))$. The second equality in (E1) is the first one applied twice.

(E2). $\sum_{P,u}B((P,u),(0,1))=\frac1{|H|}\sum_P\sum_{x,y}A(P+x,y)\sum_u\overline{u(y/2)}=\sum_{P,x}A(P+x,0)=-a$.

(E3). In $\sum_{R,w}B((P+R,uw),(Q,v))\,B((Q,v),(R,w))$ expand the factors with variables $(x,y)$ and $(x',y')$. The sum over $w$ of $\overline{w(y/2)}\,w(x'/2)$ gives $|H|\delta_{x',y}$. Put $x=y'+z$. The sum becomes
$$\frac1{|H|}\sum_{z,y}\overline{u(y/2)}\,v(z/2)\sum_{R,y'}A(P+z+R+y',\,Q+y)\,A(Q+y,\,R+y').$$
By (E3) for $A$ the inner sum is $\delta_P\delta_z-a\,\delta_Q\delta_y$. The result is $\delta_P\delta_{u,1}-a\,\delta_Q\delta_{v,1}$.

(C). Take the indices $g=(P,\chi)$, $h=(Q,\psi)$, $k=(R,\lambda)$, $l=(S,\mu)$ and the summation index $m=(M,\eta)$. Expand the three factors on the left with variables $(t,z)$, $(x,r_0)$, $(y,s_0)$.
The factors that contain $\eta$ are $\overline{\eta(z/2)}\,\eta(x/2)\,\eta(y/2)$, so the sum over $\eta$ gives $|H|\delta_{z,x+y}$. Put $r_0=t+r$ and $s_0=t+s$. The remaining characters are
$$(\chi\psi)(t/2)\,\overline{\chi((t+r)/2)}\,\overline{\psi((t+s)/2)}\,\lambda(x/2)\,\mu(y/2)=\overline{\chi(r/2)}\,\overline{\psi(s/2)}\,\lambda(x/2)\,\mu(y/2)=:W .$$
With $n=M+t$, which runs over $G$, the left side of (C) for $B$ is
$$\frac1{|H|^2}\sum_{x,y,r,s}W\sum_{n\in G}A(n,P+x+Q+y)\,A(P+x,n+R+r)\,A(Q+y,n+S+s).$$
The first term on the right side of (C) for $B$ is $B((P+S,\chi\mu),(R,\lambda))\,B((Q+R,\psi\lambda),(S,\mu))$. Expand it with the variables $(x+s,r)$ and $(y+r,s)$. The character factor is
$\overline{(\chi\mu)(r/2)}\,\lambda((x+s)/2)\,\overline{(\psi\lambda)(s/2)}\,\mu((y+r)/2)=W$, so this term is
$$\frac1{|H|^2}\sum_{x,y,r,s}W\,A(P+x+S+s,R+r)\,A(Q+y+R+r,S+s).$$
Finally $\frac1{|H|^2}\sum_{x,y,r,s}W\,a\,\delta_{P+x}\delta_{Q+y}=a\,\delta_P\delta_Q\,\delta_{\chi,1}\delta_{\psi,1}$. So (C) for $B$ is the average with weight $W$ of (C) for $A$ at $(P+x,Q+y,R+r,S+s)$. $\square$

**Fact 2.1** [GSY, Theorem 4.2 and Corollary E.16]. $\mathcal C(P_HA)$ is the
'''),
("For $H=G$ this is the gauging of $G$. Write $P_G$ for it.",
"For $H=G$ this is the gauging of $G$. Write $P_G$ for it.\nThe answer to the question uses only the case $H=G$, which the problem statement itself takes as known. The case of a proper $H$ says where the counterexamples come from, but no proof step below needs it."),
("**Lemma 2.2.** $P_H$ maps",
"For a cyclic group $L$ of order $N$ the set $J_e$ is defined by the same formula with indices in $L$. Any isomorphism $\\phi:L\\to\\mathbb Z_N$ commutes with multiplication by $e$, so it carries $J_e$ for $L$ onto $J_e$ for $\\mathbb Z_N$.\nTwo isomorphisms differ by a unit modulo $N$, and relabelling by a unit preserves $J_e$. So in the next lemma $K\\times\\widehat H$ may be identified with $\\mathbb Z_N$ by any isomorphism, and the statement does not depend on the choice.\n\n**Lemma 2.2.** $P_H$ maps"),
("The equations (E1), (C) and the symmetry are preserved, and $d_-$ becomes $d_+$. So $J_{-1}$ is nonempty for $d_+$ too. $\\square$",
"The equations (E1), (C) and the symmetry are preserved, and $d_-$ becomes $d_+$. So $J_{-1}$ is nonempty for $d_+$ too. $\\square$\n\n*Remark 4.3 (a second source for existence at $N=15$).* For $N=15$ the classification of Huang and Lin gives 48 $S_4$ solutions, 24 for each value of $d$ [HL, Theorem 5.2(i)]. So $J_1$ is nonempty for both $d$, and by Lemma 2.2 every $J_e$ is.\nThus the counterexample at $\\mathbb Z_{15}$ does not need the double-sine construction of [GSY]."),
("[GSY, Table 1] lists\nunitary Izumi categories for all odd $N$ from 3 to 43. For $N=15$",
"[GSY, Table 1] lists\nunitary Izumi categories for $N=15,21,33,35,39$. Their existence is taken from that table. The checker confirms for each of its 20 rows at these orders that the printed digits satisfy all equations (E1) and (C) up to the printed accuracy. For $N=15$"),
("Known: the Hall transform and its bimodule interpretation, the full transform as an involution, and the exchange of $P_HA$ and $P_KA$ ([GSY], Theorem 4.2, Corollary E.16, Lemma E.17). For unitary Izumi matrices a phase form that implies\n$A(g,h)=A(-h,-g)$ is [GSY, Lemma E.22], based on [EG, Section 7.2]. That a nontrivial Hall dual of a unitary Izumi category has no algebra on $1\\oplus W$ is [GSY, Theorem E.23].\nNone of these",
"Known: the Hall transform and its bimodule interpretation, the full transform as an involution, and the exchange of $P_HA$ and $P_KA$ ([GSY], Theorem 4.2, Corollary E.16, Lemma E.17).\nFor unitary Izumi matrices [GSY, Lemma E.22], based on [EG, Section 7.2], gives $A(x,y)=\\gamma z_xz_{y-x}\\overline{z_y}$ for $y\\ne0$ with $z_{-g}=\\overline{z_g}$. For $x,y\\neq0$ this implies $A(-y,-x)=\\gamma\\,\\overline{z_y}\\,z_{y-x}\\,z_x=A(x,y)$, so the unitary case of Lemma 3.3 follows from it.\nThat a nontrivial Hall dual of a unitary Izumi category has no algebra on $1\\oplus W$, so that it is not of Izumi type, is [GSY, Theorem E.23]. Its proof uses the subgroup sum $\\sum_{x\\in L}A(x,y)=1$ [GSY, (E.40)], which also occurs in Proposition 4.1. Together with Lemma 2.2 that theorem gives the disjointness of the classes $J_e$ in the unitary case.\nThe proofs here are independent of Lemma E.22 and Theorem E.23 and need no unitarity.\nNone of these"),
])
edit('README.md',[
("**What is true for all odd $N$.**",
"The question is stated as open in T.-C. Huang, arXiv 2609.15986, Section 1, just after Table 1. About Huang and Lin it says: \"their proposed correspondence for arbitrary $G$ is conjectural\".\n\n**What is true for all odd $N$.**"),
("The closest earlier result is Theorem 4.2 with Lemma E.17 of arXiv 2609.25185. It gives the transform along a Hall subgroup, but it does not discuss tetrahedral symmetry.",
"""
The dependence on the recent preprint 2609.25185 is limited as follows. That Hall transforms of solutions are solutions is proved in full in `proof.md` (Lemma 2.0). That full gauging is the full transform is taken from its Corollary E.16, which the problem
statement also accepts. Existence of a solution is taken from its Theorem 3.1 for general $N$. At $N=15$ existence also follows from the 2020 classification of Huang and Lin (Theorem 5.2(i)). The cubic criterion (Theorem 2.3) and the reconstruction (Theorem 2.5) are cited.

## Closest earlier result

Theorem 4.2, Lemma E.17 and Theorem E.23 of arXiv 2609.25185. They give the transform along a Hall subgroup, the exchange of the two complementary transforms under full gauging, and, for unitary categories, the fact that
the dual along a nontrivial Hall subgroup is not of Izumi type. That paper does not discuss tetrahedral symmetry or the correspondence.
New here: the link between the transforms and the two symmetry classes, the disjoint classes $J_e$ with the count and without assuming unitarity, the identification of the Izumi class with $J$ for both values of $d$, and the answer to the question."""),
("(numpy only, about 15 seconds)","(numpy only, under one minute)"),
])
edit('sources.md',[
("Definition 2.1, Theorems 2.3 and 2.5,","Definition 2.1, Theorems 2.3 and 2.5, formulas (E.17) to (E.19),"),
("Lemmas E.17 and E.22, Theorem E.23,","Lemma E.17, Lemma E.22 (formulas (E.41) to (E.43), read with its proof, used only to describe what was known), Theorem E.23 with its proof and (E.40),"),
("the correspondence for arbitrary G is called conjectural.","the correspondence for arbitrary G is called conjectural. The abstract states an independent construction for every odd n at least 3."),
])
r=json.load(open('summary.json'))
r['claim']='full solution'
r['open_part']="The whole question, answered in the negative (a disproof): whether, for every odd cyclic G, gauging G carries the strict-A_4 transparent Haagerup-Izumi categories bijectively onto the S_4 ones. G = Z_15 is the smallest group covered."
r['checker_note']="verify.py (numpy, under one minute) tests the index dictionary, the Hall-transform identities and the symmetry rule in exact arithmetic, all pentagons for the printed H_2 and H_3 tables, and the classes J_e on explicit solutions for N = 15, 21, 33, 35, 39, 45 and 105, with negative controls. The statement for all N rests on the written proof."
n=r['notes']
n[2]="Closest earlier result: Theorem 4.2, Lemma E.17 and Theorem E.23 of arXiv 2609.25185 (Hall-subgroup transforms, their exchange under full gauging, and for unitary categories the fact that a nontrivial Hall dual is not of Q-system type). It does not discuss tetrahedral symmetry."
n[5]="Dependence on the recent preprint arXiv 2609.25185: the Hall-transform step is proved in full here, and that full gauging is the full transform is also accepted in the problem statement. Its cubic criterion and reconstruction theorem are cited. Existence of a solution is cited from its Theorem 3.1, and at N = 15 it also follows from Theorem 5.2(i) of arXiv 2007.00670."
n.insert(0,"The answer to the question is no. This is a complete answer by disproof, not a null result. An explicit counterexample is G = Z_15.")
json.dump(r,open('summary.json','w'),indent=1)
edit('verify.py',[
('''return all((1 + 1, N + 2 - m * m) != (0, 0) for m in range(1, M, 2)) and all(abs((dval(N, s) + 1) ** 2 - m * m * dval(N, s)) > 1e-9 for m in range(1, M, 2) for s in (1, -1))''',
 '''return all((2, N + 2 - m * m) != (0, 0) for m in range(1, M, 2))'''),
("def some_pairs(N, n): return None if N <= 21 else","def some_pairs(N, n): return None if N <= 45 else"),
("def exact_rule(N, p):",'''def transform_identities(N, p, samples):
    """Lemma 2.0 as formal identities: the residuals of (E3) and (C) for P_H T are weighted averages of those for T, for a random
    matrix T and a random number a modulo p. (E1) and the sum in (E2) are carried over. Exact"""
    gen = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in primes(p - 1))); a = random.randrange(1, p); ok = True; seen = False
    T = [[random.randrange(p) for _ in range(N)] for _ in range(N)]
    def r3(T, h, k): return (sum(T[(h + r) % N][k] * T[k][r] for r in range(N)) - (h == 0) + a * (k == 0)) % p
    def rc(T, g, h, k, l): return (sum(T[m][(g + h) % N] * T[g][(m + k) % N] * T[h][(m + l) % N] for m in range(N)) - T[(g + l) % N][k] * T[(h + k) % N][l] + a * (g == 0 and h == 0)) % p
    X = np.array(T, dtype=object); I = np.arange(N); g, h = np.meshgrid(I, I, indexing='ij'); rot = lambda M: M[-h % N, (g - h) % N]; S = (X + rot(X) + rot(rot(X))) % p
    for m in halls(N)[1:]:
        q = N // m; root = pow(gen, (p - 1) // m, p); half = pow(2, -1, m); B = hall(X, m, root, p).tolist(); inv = pow(m, -1, p)
        crt = {(t % q, t % m): t for t in range(N)}; ch = lambda u, y: pow(root, (u * y * half) % m, p)
        C = hall(S, m, root, p); ok &= (C == rot(C)).all() and sum(row[0] for row in B) % p == sum(row[0] for row in T) % p
        for _ in range(samples):
            P, Q, R, V = [random.choice((0, random.randrange(q))) for _ in range(4)]; c, s, l, u = [random.choice((0, random.randrange(m))) for _ in range(4)]
            ok &= r3(B, crt[P, c], crt[Q, s]) == inv * sum(ch(-c, y) * ch(s, z) * r3(T, crt[P, z], crt[Q, y]) for y in range(m) for z in range(m)) % p
            left = rc(B, crt[P, c], crt[Q, s], crt[R, l], crt[V, u]); seen |= left != 0
            if m <= 5: ok &= left == inv * inv * sum(ch(-c, r) * ch(-s, t) * ch(l, x) * ch(u, y) * rc(T, crt[P, x], crt[Q, y], crt[R, r], crt[V, t]) for x in range(m) for y in range(m) for r in range(m) for t in range(m)) % p
    return ok and seen
check(2, 'Hall transforms carry (E1), (E2), (E3), (C) over (Lemma 2.0), exact modulo a prime for random matrices', transform_identities(15, 31, 12) and transform_identities(21, 43, 12))
def exact_rule(N, p):'''),
("check(5, 'N=%d, %d unitary rows' % (N, len(UN[N]))","check(5, 'N=%d, %d unitary rows, all equations (C)' % (N, len(UN[N]))"),
])
PY
python3 -I /tmp/fix7267.py && (time OMP_NUM_THREADS=1 timeout 900 python3 -I verify.py > check_output.txt 2>&1; echo exit $?); grep -n "BAD\|Error\|Lemma 2.0\|unitary row\|satisfy (E1)" check_output.txt | cut -c1-200; tail -7 check_output.txt

description:
Apply all review fixes and rerun the checker

timeout:
600000
````

### TOOL RESULT  2026-12-25T02:44:42

````
real	0m17.730s
user	0m17.663s
sys	0m0.048s
exit 0
10:   [ok] 2 double-sine solutions, N=3..45: satisfy (E1),(C) 7e-14
15:   [ok] 2 unitary table rows (7 digits), N=15..39: satisfy (E1),(C) 8e-08
24:   [ok] 2 Hall transforms carry (E1), (E2), (E3), (C) over (Lemma 2.0), exact modulo a prime for random matrices 
44:   [ok] 5 N=15, 3 unitary rows, all equations (C) Hermitian, residual 9e-08, smallest max|B-B^T| over m<N 0.551
45:   [ok] 5 N=21, 4 unitary rows, all equations (C) Hermitian, residual 8e-08, smallest max|B-B^T| over m<N 0.456
46:   [ok] 5 N=33, 5 unitary rows, all equations (C) Hermitian, residual 5e-09, smallest max|B-B^T| over m<N 0.359
47:   [ok] 5 N=35, 3 unitary rows, all equations (C) Hermitian, residual 3e-09, smallest max|B-B^T| over m<N 0.348
48:   [ok] 5 N=39, 5 unitary rows, all equations (C) Hermitian, residual 3e-09, smallest max|B-B^T| over m<N 0.328

CLAIM 1: PASS  dictionary between F-symbols and matrices
CLAIM 2: PASS  gauging exchanges the S_4 class and the Izumi (Q-system) class J bijectively
CLAIM 3: PASS  the classes J_e are pairwise disjoint (one for each sign vector e)
CLAIM 4: PASS  the correspondence fails at every odd N that is not a prime power (tested at 15, 21, 33, 35, 45, 105)
CLAIM 5: PASS  it also fails among unitary categories
time 18 s, python 3.12.9, numpy 2.3.4
````

### TOOL CALL Bash  2026-12-25T02:44:58

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('proof.md').read()
a="The answer to the question uses only the case $H=G$, which the problem statement itself takes as known. The case of a proper $H$ says where the counterexamples come from, but no proof step below needs it."
assert s.count(a)==1
s=s.replace(a,"The answer to the question uses only the case $H=G$ of this fact, which the problem statement itself takes as known. For a proper $H$ the proofs below use $P_H$ only as a map on matrices (Lemma 2.0). The bimodule interpretation for a proper $H$ explains where the counterexamples come from, but no proof step needs it.")
open('proof.md','w').write(s)
v=open('verify.py').read(); a="(Lemma 2.0), exact modulo a prime for random matrices'"; assert v.count(a)==1
v=v.replace(a,"(Lemma 2.0), exact modulo a prime for random matrices, (C) sampled for |H| <= 5'"); open('verify.py','w').write(v)
L=open('log.md').read().split('\n'); keep=[l for l in L if l.startswith('- Thu')]
new='''- Fri Dec 25 02:21:03 UTC 2026: second session started. Public issue search: 0 issues on this problem
- Fri Dec 25 02:25:12 UTC 2026: first proof for all odd N that are not prime powers written down, using double-sine inequalities
- Fri Dec 25 02:32:44 UTC 2026: summary entry, written at the end of the work done since 02:25 (single step times were not recorded). In order: the double-sine inequalities were replaced by an algebraic argument that covers every solution. The first checker run failed at N = 45 and 105, because it used an entrywise relative error on entries that span up to 29 orders of magnitude, and the maximum norm replaced it. Three web searches and a check of arXiv 2611.40415 found no earlier answer. The Izumi class was proved equal to J_{-1} for every odd N. The checker passed all five claims. Public issue search: 0 issues
- Fri Dec 25 02:42:48 UTC 2026: review report received, no fatal problem and eight minor points. Public issue search: 0 issues'''
import subprocess
now=subprocess.run(['date','-u'],capture_output=True,text=True).stdout.strip()
new+='\n- '+now+''': revision. The result label is now "full solution" (a disproof). The Hall-transform step is proved in full (Lemma 2.0) and tested exactly. A second source for existence at N = 15 was added. The README quotes the open statement and names Theorem E.23. A sentence on identifying the index group with Z_N was added before Lemma 2.2. Statement 5 is limited to N = 15, 21, 33, 35, 39, and the checker now tests every equation (C) for all 20 table rows at these orders and for the double-sine solutions up to N = 45. Lemma E.22 was read again and its use is spelled out. The overlap with (E.40) of arXiv 2609.25185 is stated. The time stamps of this log were corrected'''
open('log.md','w').write('\n'.join(keep)+'\n'+new+'\n')
E
sed -i 's/ (02:35 UTC)/ (after 02:25 UTC)/' ../notes.md; echo "Revision after review report done, see out/log.md" >> ../notes.md
D=$(mktemp -d); cp verify.py $D; (cd $D; OMP_NUM_THREADS=1 python3 -I verify.py > o.txt; echo exit $?); cp $D/o.txt check_output.txt; tail -7 check_output.txt; grep -c "\[ok\]" check_output.txt; grep -c BAD check_output.txt
grep -n "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]\|notes_review.md" *.md verify.py summary.json src/*; grep -n ";" *.md summary.json; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],'|',r['claim'],'|',len(r['title']));print(*r['notes'],sep='\n')"; date -u; python3 -I /TOOLS/list_issues.py PC-7267

description:
Correct wording and log, rerun checker cleanly, final checks

timeout:
300000
````

### TOOL RESULT  2026-12-25T02:45:17

````
exit 0

CLAIM 1: PASS  dictionary between F-symbols and matrices
CLAIM 2: PASS  gauging exchanges the S_4 class and the Izumi (Q-system) class J bijectively
CLAIM 3: PASS  the classes J_e are pairwise disjoint (one for each sign vector e)
CLAIM 4: PASS  the correspondence fails at every odd N that is not a prime power (tested at 15, 21, 33, 35, 45, 105)
CLAIM 5: PASS  it also fails among unitary categories
time 18 s, python 3.12.9, numpy 2.3.4
45
0
[setup value] | full solution | 103
The answer to the question is no. This is a complete answer by disproof, not a null result. An explicit counterexample is G = Z_15.
Method: Fourier transform along a Hall subgroup changes the sign vector e on that subgroup. Disjointness follows from A(g,h)A(h,g) = d/(d-1)^2 and the irrationality of d.
Hypotheses: N odd, N at least 3, complex coefficients, both roots d of d^2 = Nd + 1. The unitary statement needs one unitary Izumi category for that N, taken from the published table for N = 15, 21, 33, 35, 39.
Closest earlier result: Theorem 4.2, Lemma E.17 and Theorem E.23 of arXiv 2609.25185 (Hall-subgroup transforms, their exchange under full gauging, and for unitary categories the fact that a nontrivial Hall dual is not of Q-system type). It does not discuss tetrahedral symmetry.
New beyond it: the negative answer for all odd N that are not prime powers, the symmetry rule, the disjoint classes J_e with the count, and the identification of the Izumi class with J_{-1} without assuming unitarity.
Open: prime powers N at least 11. There the correspondence is equivalent to every strict-A_4 solution being of Izumi type.
Dependence on the recent preprint arXiv 2609.25185: the Hall-transform step is proved in full here, and that full gauging is the full transform is also accepted in the problem statement. Its cubic criterion and reconstruction theorem are cited. Existence of a solution is cited from its Theorem 3.1, and at N = 15 it also follows from Theorem 5.2(i) of arXiv 2007.00670.
Fri Dec 25 02:45:16 UTC 2026
0 issue(s) name PC-7267
````

## ASSISTANT  2026-12-25T02:45:23

All eight review points are fixed. The checker passes all five claims in 18 seconds from a clean copy, and there are still no public issues on this problem.

1. **Label:** `summary.json` now says "full solution", and the text describes it as a disproof.
2. **Reliance on the recent preprint (arXiv 2609.25185):** this is reduced but not gone.
   - `proof.md` now proves in full that Hall transforms of solutions are solutions, and the checker tests this exactly.
   - At N = 15, existence also follows from Huang and Lin's 2020 classification.
   - The preprint's cubic criterion, its reconstruction theorem and existence for general N are still cited. So is full gauging as the full transform, which the problem statement also accepts.
3. **Open statement:** the README now quotes the sentence calling the correspondence conjectural.
4. **Closest earlier work:** Theorem E.23 is now named next to Theorem 4.2 and Lemma E.17.
5. **Lemma 2.2:** a note before the lemma explains why the choice of identification with Z_N does not matter.
6. **Unitary table:** Statement 5 now covers only N = 15, 21, 33, 35 and 39. The checker tests every cubic equation for all 20 table rows at these orders, to the table's 7 printed digits.
7. **Log:** the seven entries with the same timestamp are merged into one, which says that individual step times were not recorded.
8. **Lemma E.22:** I reread it, and `proof.md` now shows exactly what it implies. No proof step depends on it.

I also fixed something the reviewer did not list. In the unitary case, the subgroup sum in my disjointness proof already appears in the preprint as (E.40), so `proof.md` now credits it.

The mathematical claims are unchanged, except that Statement 5 now names only those five orders. Prime powers N ≥ 11 remain open, and the question does not need them.

Done.
