# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-141. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T08:45:41 to 2026-12-31T09:36:37.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-31T08:45:41

[Instruction text removed. It starts the work on PC-141 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T08:45:44

````
command:
cd /WORK/PC-8100228; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>&1; python3 -I /TOOLS/list_issues.py PC-8100228 | head -40

description:
List folder, file sizes and public issues
````

### TOOL RESULT  2026-12-31T08:45:44

````
Thu Dec 31 08:45:44 UTC 2026
.:
total 144
drwxrwxr-x    6 user user  4096 Dec 31 08:45 .
drwxrwxr-x 1769 user user 69632 Dec 31 08:45 ..
-rw-rw-r--    1 user user 10706 Dec 31 08:43 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 31 08:43 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:43 input
drwxrwxr-x    2 user user  4096 Dec 31 08:43 out
-rw-rw-r--    1 user user 14135 Dec 31 08:43 notes_plan.md
-rw-rw-r--    1 user user  3008 Dec 31 08:43 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 08:43 probe

input:
total 88
drwxrwxr-x 2 user user  4096 Dec 31 08:43 .
drwxrwxr-x 6 user user  4096 Dec 31 08:45 ..
-rw-rw-r-- 1 user user     2 Dec 31 08:43 accepted_results.json
-rw-rw-r-- 1 user user  2964 Dec 31 08:43 problem.json
-rw-rw-r-- 1 user user  6784 Dec 31 08:43 related_index.md
-rw-rw-r-- 1 user user 62299 Dec 31 08:43 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 31 08:43 .
drwxrwxr-x 6 user user 4096 Dec 31 08:45 ..
  117  2457 14135 notes_plan.md
   67  1847 10706 notes_statement.md
   30   482  3008 notes_literature.md
wc: notes.md: No such file or directory
  214  4786 27849 total
0 issue(s) name PC-8100228
````

### TOOL CALL Bash  2026-12-31T08:45:45

````
command:
cd /WORK/PC-8100228; cat notes_plan.md | cut -c1-3000 | head -120

description:
Read the plan
````

### TOOL RESULT  2026-12-31T08:45:45

````
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan by another model is running at the same time. Its report
> will appear in this folder as `notes_plan_review.md`, about 30 to 60 minutes after your start. Look for it every 15 minutes, read it as soon as it is there, follow its advice, and answer its most serious objection in the deliverables. Do not finish before it is there, unless 100 minutes have passed.
> For the public issue search use the parent number PC-141 and look for YM-B18 in the titles. Several people post on this collection every day.
> [setup lines removed]

## Main target (complete statement)

One theorem that contains both YM-B18 and YM-B13, with a better exponent than both readers' summaries (4.494, not 6.989).

Setting. Free finite box of Z^3, each plaquette once, U(1) weight exp(b sum_p cos theta_p), b>0. v(0)=0.2527310098... is the Green function of -Delta on Z^3 at 0.

**Theorem 1 (U(1), every coupling).** For every b>0, every free finite box, every coordinate rectangle in it with integer sides R,T>=1:
0 <= <cos theta_C> <= exp(-sigma_*(b) R T), sigma_*(b) = artanh( e^{-2b}/(1+b) ) exp( -pi^2 v(0) S(b) ),
S(b) = max over theta of minus the second derivative of log( e^{b cos theta} - t e^{-b cos theta} ), t = tanh( (1/2) artanh( e^{-2b}
[... 10107 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:45:47

````
command:
cd /WORK/PC-8100228; cat notes_statement.md; echo; echo =====; cat notes_literature.md; ls -la probe dl; cat setup_record.json

description:
Read brief and prior work notes
````

### TOOL RESULT  2026-12-31T08:45:47

````
# Brief for the worker

## 1. Definitions
Free box B in Z^3, plaquettes P(B), weight prod_p exp(b cos theta_p). I_n = I_n(b). Dual sites are the unit cubes of B. Heights h: cubes to Z, h=0 on everything outside B.
Each plaquette p is a dual bond e=(x,y) (one end may be outside, both ends are outside if B is flat there). n_e = h_y-h_x.
Z_0 = sum_h prod_e I_{n_e}. For a horizontal rectangle C let Q be its plaquettes (vertical dual bonds, oriented up). J_e = 1 on Q and 0 elsewhere. Z_C = sum_h prod_e I_{n_e}, n_e = (dh)_e+J_e. Then <cos theta_C> = Z_C/Z_0 (Fourier series of the weight, integrate over the links).
Bond weight with parity factor: w_K(n) = I_n e^{K(-1)^n}. Expectations <.>_0 (no sheet) and <.>_C (sheet) at given K. s_e = (-1)^{n_e}, where n_e contains J_e. S_x is the product of s_e along the column from below up to x. So S_x = (-1)^{h_x} below the sheet, and in the C system S_x = -(-1)^{h_x} above the sheet inside the loop. Outside above the loop S = -1 in the C system and +1 in the 0 system.

## 2. Two copies (Lemma 1)
Let h (no sheet), h' (sheet), n=dh, n'=dh'+J. Put u=h+h', v=h'-h, A=n+n'=du+J, D=n'-n=dv+J. The sheet enters A and D in the same way. u_x and v_x have the same parity for each x, and every such pair (u,v) comes from one (h,h'). Both are 0 outside.
**Kernel.** I_n I_n' = sum_k (2b)^k/k! c_k(A) c_k(D), with c_k(A) = average over p of cos^k(p) cos(Ap) (from cos a+cos a' = 2 cos p cos q, a=p-q, a'=p+q). c_k(A)=0 unless k and A have the same parity. So on A,D of equal parity I_n I_n' is a positive kernel in (A,D), a sum of a_k c_k(A) c_k(D) with a_k>=0. (If one averages over the full (p,q) torus a factor 2 appears on allowed pairs. Fix the normalization, it does not matter for ratios.)
**Claim.** If on each bond w_K(n)w_K(n') is a positive kernel in (A,D) on each parity class, then for every real function F: sum over (h,h') of F(u)F(v) prod_e w_K w_K >= 0, where F(u) may use du+J and F(v) is the same function of dv+J.
Proof. Expand each bond. For a fixed term the weight is g(u)g(v). Sum over the common parity class c of u and v: sum_c (sum_{u in c} F(u)g(u))^2 >= 0. Absolute convergence is clear because I_n decays like (b/2)^n/n!.

## 3. Range of K (Lemma 2)
**Lemma 2.** The kernel is positive for K>=-K0, tanh 2K0 = e^{-2b}/(1+b).
Odd A,D: n and n' have different parity, the factor is 1. Even: s=s' and (-1)^n = X_A X_D with X_A=(-1)^{A/2}. Factor e^{2K X_A X_D} = cosh 2K + X_A X_D sinh 2K. For K>=0 clear. For K<0 one needs M - tanh(2|K|) XMX >= 0, M the even block.
In p-space M is sum_k a_k x^k y^k with x=cos^2 p, y=cos^2 q, a_k=(2b)^{2k}/(2k)!, and X maps x to 1-x. So XMX has the coefficient matrix (-1)^{i+j} sum_k a_k C(k,i)C(k,j) in the monomials x^i y^j. Condition: tanh(2|K|) |N| <= 1 with N_ij = (-1)^{i+j} sum_k a_k C(k,i)C(k,j)/sqrt(a_i a_j).
Schur test with w_j = sqrt(a_j) j! b^{-j}:
 sum_j C(k,j) j! b^{-j} = k! b^{-k} sum_{m<=k} b^m/m! <= k! b^{-k} e^b.
 sum_{k>=i} a_k C(k,i) k! b^{-k}/(a_i i! b^{-i}) = sum_m prod_{l=1..m} 2b (i+l)/(l(2i+2l-1)). Each factor decreases in i. At i=0: sum_m (2b)^m/(2m-1)!! = 1+sqrt(pi b) e^b erf(sqrt b).
 So |N| <= e^b(1+sqrt(pi b)e^b erf(sqrt b)) <= (1+b)e^{2b}. Last step: f(b)=1+b-e^{-b}-sqrt(pi b)erf(sqrt b), f(0)=0, f'(b)=1-(sqrt(pi)/(2 sqrt b))erf(sqrt b) >= 0.
Necessary: tanh 2K0 <= e^{-2b} (look at p=q=pi/2). Exact norms are in runs/kernA.log to kernC.log.
Note 2K0 = artanh(e^{-2b}/(1+b)) >= e^{-2b}/(1+b).

## 4. Inequalities for parities (Lemma 3), all for K in [-K0, infinity)
For a path or set of bonds write X = pi sum n_e over it (J included). cos X - cos X' = 2 sin((X+X')/2) sin((X'-X)/2) = 2 F(u)F(v). cos Y+cos Y' = 2 cos cos = 2G(u)G(v). Here X is in the 0 copy and X' in the C copy.
(a) <cos X>_0 >= <cos X>_C. Also d/dK Z_C/Z_0 <= 0, and Z_C <= Z_0 for K in [-K0,0] (the bond weight has the nonnegative transform e^{b cos}cosh K0 - sinh K0 e^{-b cos}, since tanh K0 <= e^{-2b}).
(b) With no sheet in both copies: <cos X cos Y>_0 - <cos X>_0<cos Y>_0 >= 0. So <
[... 12660 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:45:49

````
command:
cd /WORK/PC-8100228; cat input/problem.json; echo; cat input/related_index.md; python3 -I /TOOLS/list_issues.py PC-141 | grep -n -E "B18|B13|issue\(s\)" | cut -c1-260 | head -50; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; ls /TOOLS

description:
Read problem and issue index, search parent issues
````

### TOOL RESULT  2026-12-31T08:45:51

````
{
 "no": 8100228,
 "id": "PC-8100228",
 "title": "YM-B18: 3D U(1) Wilson-action confinement at every coupling",
 "type": "block of a collection",
 "field": "Yang-Mills",
 "status": "open",
 "parent": "PC-141",
 "block": "YM-B18",
 "statement": "site_difficulty: research problem / verification of claimed proof\n\nstatement: For compact $U(1)$ on the three-dimensional Wilson lattice, prove that there is an absolute $c$ such that for every $b>0$ there are $\\sigma(b)>0$ and $R_1(b)$ with $\\langle\\cos\\theta_{C_{R,T}}\\rangle_{\\Lambda,b}\\le\\exp[-\\sigma(b)RT+c(R+T)]$ whenever $\\min(R,T)\\ge R_1(b)$, for coordinate rectangles, uniformly in free finite boxes containing the loop.\n\nopen: Tomar (arXiv:2611.38488v1, Theorem 1.2; corrected Zenodo doi:10.5281/zenodo.23749879) claims this estimate. The formalization companion (doi:10.5281/zenodo.24628711) reports Lean checks and documents errors, gaps and missing hypotheses in the original version. Independent verification of the proof, encodings and physical correspondence is open.\n\ncontributions_wanted: [\"Reproduce the formal checks or sharpen the string-tension bound\"]\n\nsetting: [[\"Dimension\", \"3\"], [\"Group\", \"$U(1)$\"], [\"Action\", \"Wilson\"], [\"Observable\", \"Rectangular Wilson loops\"], [\"Coupling\", \"Every $b>0$\"], [\"Geometry and state\", \"Free finite boxes, uniformly in the box\"], [\"Spacing and limits\", \"Fixed spacing\"]]\n\ndepends_on: [\"YM-A1\", \"YM-A2\"]\n\nrefs: [{\"title\": \"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling\", \"venue\": \"arXiv:2611.38488v1\", \"year\": 2026, \"url\": \"https://arxiv.org/pdf/2611.38488v1\"}, {\"title\": \"Lean formalization of the 3D Wilson U(1) area law\", \"venue\": \"Author GitHub repository\", \"year\": 2026, \"url\": \"https://github.com/tejasvi/u1-wilson-area-law-lean\"}, {\"title\": \"A Lean 4 formalization of the area law for three-dimensional U(1) lattice gauge theory with the Wilson action\", \"venue\": \"Companion preprint, Zenodo DOI 10.5281/zenodo.23480809\", \"year\": 2026, \"url\": \"https://www.mefyi.com/papers/u1-wilson-area-law-lean/u1-wilson-area-law-lean.pdf\"}, {\"title\": \"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling\", \"venue\": \"Zenodo corrected version 4, doi:10.5281/zenodo.23749879\", \"year\": 2026, \"url\": \"https://zenodo.org/records/23749879\"}, {\"title\": \"A Lean 4 formalization of the area law for three-dimensional U(1) lattice gauge theory with the Wilson action\", \"venue\": \"Zenodo version 5 of the companion preprint (concept DOI 10.5281/zenodo.23480809), doi:10.5281/zenodo.24628711\", \"year\": 2026, \"url\": \"https://zenodo.org/records/24628711\"}]",
 [setup line removed]
}
# Public posts on block YM-B18 of PC-141 (full bodies in related_issues.json)

- #4338 by itsalissonsilva, 2026-12-20, accepted: [PC-141] Solution: YM-B18 — independent verification of the Lean proof of 3D U(1) Wilson-action confinement at every coupling
  Result: Independent verification of Tejasvi Singh Tomar's claimed proof (arXiv:2611.38488v1, Theorem 1.2; Zenodo doi:10.5281/zenodo.23749879) through its Lean 4 formalization (github.com/tejasvi/u1-wilson-area-law-lean, commit 9f8ec8a). On a clean build here, Lean 4.35.0-rc3 / Mathlib c55e6e78, `lake build` succeeds (4291 jobs; the only `sorry` are the 25 deliberate placeholders in the statement file Challenge.lean). All 17 main theorems use only propext, Classical.choice and Quot.sound. `lake comparator`, run sandboxed with bubblewrap, reports "Your solution is okay!": the nanoda kernel and Lean's kernel both accept the proofs, and the statements match the challenge. A clause-by-clause audit shows that `U1.Main.thm_1_2 : U1.AreaLaw` states exactly the block'
[... 6464 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:45:57

````
command:
cd /WORK/PC-8100228; python3 -I /TOOLS/list_issues.py PC-141 | sed -n '1,30p' | cut -c1-240
UA="Mozilla/5.0 (compatible; generic-research-client)"
for q in '"string tension" AND "Wilson action" AND "U(1)"' '"area law" AND "three-dimensional" AND "parity"' '"dual heights" AND parity' '"area law" AND "every coupling"' '"Lebowitz" AND "lattice gauge"' 'Tomar AND "area law"' '"integer heights" AND "string tension"'; do
 echo "== $q"; curl -s -A "$UA" -G "https://zenodo.org/api/records" --data-urlencode "q=$q" --data-urlencode "sort=mostrecent" --data-urlencode "size=10" > dl/z.json; python3 -I -c "
import json,sys
d=json.load(open('dl/z.json'))
h=d.get('hits',{}).get('hits',[])
print(d.get('hits',{}).get('total'))
for x in h[:8]: print(x['id'],x['metadata'].get('publication_date'),x['metadata']['title'][:130])
"; sleep 1; done

description:
Search public issues and Zenodo for the claim
````

### TOOL CALL WebSearch  2026-12-31T08:45:58

````
query:
three-dimensional U(1) lattice gauge theory Wilson action area law explicit string tension every coupling short proof parity dual heights Lebowitz inequality

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T08:45:59

````
query:
string tension bound 3D compact U(1) lattice gauge theory duplicate variables correlation inequality "integer-valued" height function even odd Ising step free energy lower bound

mode:
standard
````

### TOOL RESULT  2026-12-31T08:46:33

````
#15725 by sultan11th, 2026-12-31T06:42:39Z, labels type:solution,needs-review,no-checker
  [PC-141] Solution: YM-R16, partial: the 2D O(3) continuum limit is the same for all boundary spins and all Gibbs states
  Result: Take the nearest-neighbour O(3) model on the square lattice at $`\beta\ge1`$, let $`m(\beta)`$ be the mass of the periodic state, and put $`X=2+1/m(\beta)`$. The only hypothesis is $`m(\beta)\gt 0`$, and we show that it follows fr

#15724 by sultan11th, 2026-12-31T06:42:02Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-C2, partial: plain Wilson loops of equal centre class have one string tension at every coupling, d>=3
  Result: Take lattice gauge theory in dimension $`d\ge3`$ with the Wilson action of any compact connected semisimple group and any coupling, or the heat kernel action of any compact connected group. In every limit of even tori (time to inf

#15556 by AIdevsmartdata, 2026-12-30T23:12:11Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-E1, partial: a pinning inequality for walls in SU(2) blocks at every coupling and every boundary field (Lean 4), and in two dimensions at 
  Result: Write $p_\omega(B)$ for the density, with respect to Haar measure, of the field on a set of walls under the boundary field $\omega$, all links between the walls being integrated. **Spins.** For $SU(2)$-valued ($O(4)$) spins on any

#15538 by fykuang02, 2026-12-30T21:50:07Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-C11 — 四维 SU(3) Wilson 元方格的双侧区间 [0.477543, 0.658674]
  Result: 在每张无向面只计一次、作用量指数为 2 Σₚ Re Tr Uₚ 的四维周期 SU(3) Wilson 系统中，对每个整数边长 L ≥ 7，得到 0.477543 < E[Re Tr Uₚ / 3] < 0.658674，且下界单独对 L ≥ 3 成立。�

#15533 by AIdevsmartdata, 2026-12-30T21:30:41Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-E1, partial: the first doubling of a scale-invariant flux response in 4D SU(2) at every coupling (Lean 4), and the comparison a loss at al
  Result: Pure $SU(2)$ Wilson theory in four dimensions on a cylinder $[0,a]\times[0,b]\times T$, $T$ a two-dimensional torus, with frozen flat lateral wall of holonomy $h$. Let $K=-\partial_\Theta^2\log Z(e^{\Theta X})|_0$ and $\widetilde 

#15513 by AIdevsmartdata, 2026-12-30T20:40:16Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-E1, partial: elastic walls, an exact formula for the change of flux response under doubling, and its sign at the first doubling in 4D SU(2
  Result: Pure $SU(2)$ Wilson theory in four dimensions, box $\{0,\dots,L\}^4$ with all faces fixed at an abelian background of uniform flux $t$, free energy $F_L(t)$, and $\widetilde J_L=F_L''(0)/L^4$, so that $\widetilde J_1=\beta$. **For

#15510 by AIdevsmartdata, 2026-12-30T20:13:00Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-E1, partial: an explicit loss of stiffness at every scale in the hierarchical SU(2) model, and one step in a Wilson block
  Result: Let $f>0$ be a smooth class function on $SU(2)$, seen as the unit three-sphere, and $J(f)=\sup(-D_X^2\log f)$ over unit left-invariant directions. **Hierarchical model.** For $Tf=(f^4/\int f^4)^{*4}$, $J(Tf)\le J-J/(12+6J)$ at eve

#15503 by AIdevsmartdata, 2026-12-30T18:56:50Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-R11, conditional: few Fisher zeros near the axis at sparse sizes imply a volume-uniform lattice gap in 4D SU(2)
== "string tension" AND "Wilson action" AND "U(1)"
5
25637924 2026-12-25 Finite-depth corrections, variational plane shifts, and restricted-strip spectrum for Ising Wilson sheets
23850893 2026-01-05 AREA LAW FOR THREE-DIMENSIONAL LATTICE GAUGE THEORIES WITH A CENTRAL U(1) AND VILLAIN ACTION
25628341 2026-12-25 A small-box criterion for SU(2) lattice Yang–Mills theory in four dimensions: a Lean 4 file
23749879 2026-10-28 Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling
23741899 2026-10-28 QCD confinement test battery: two independent lattice codes with pre-
[... 2534 more characters cut ...]
````

### TOOL RESULT  2026-12-31T08:46:38

````
Web search results for query: "string tension bound 3D compact U(1) lattice gauge theory duplicate variables correlation inequality "integer-valued" height function even odd Ising step free energy lower bound"

Links: [{"title":"Compact three-dimensional U(1) gauge theory reexamined","url":"https://lup.lub.lu.se/search/publication/[id]"},{"title":"a3808a87 007f 437f a52e 623081537c37","url":"https://lup.lub.lu.se/record/[id]"},{"title":"Critical behavior of the compact 3d U(1) gauge theory on isotropic lattices","url":"https://arxiv.org/pdf/1001.4979"},{"title":"Effective string description of the interquark potential in the 3D U(1) lattice gauge theory","url":"https://arxiv.org/pdf/1410.7436"},{"title":"Compact three-dimensional U(1) gauge theory reexamined","url":"https://www.osti.gov/biblio/5509957"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.00436"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP02(2016)180"},{"title":"a3808a87 007f 437f a52e 623081537c37","url":"https://cec.lu.se/carsten-peterson/publication/[id]"},{"title":"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling","url":"https://arxiv.org/pdf/2611.38488"},{"title":"A different kind of continuum limit for the three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/2608.27976"}]

I ran one search, shortened from your full query, which was too long to be effective. The results cover the string tension bound for 3D compact U(1) but say nothing about the duplicate-variable, correlation-inequality, or Ising step free energy approach you named.

- **Semi-classical bound:** A 2014 proceedings paper on the 3D U(1) lattice theory gives a lower bound on the string tension of the form σa² ≥ c_σ/√(2π²β) · e^(−π²β ν(0)). It reports that the numerical string tension saturates this bound. [arxiv.org/pdf/1410.7436]
- **Rigorous lower bound:** A 2026 arXiv paper states a rigorous inequality for the string tension in the weak-coupling regime, σa² ≥ c_σ · a m₀/(4π²β), which relates it to the glueball mass. [arxiv.org/pdf/2608.27976]
- **Area law at every coupling:** A separate arXiv paper claims an area law for the 3D U(1) Wilson action at every coupling. Its search snippet is only a fragment about the slit-domain tension and does not state the result. [arxiv.org/pdf/2611.38488]
- **Confinement proofs:** Göpfert and Mack proved confinement for the 3D U(1) theory with the Villain action. [arxiv.org/pdf/2602.00436]

For the duplicate-variable or height-function route specifically, a follow-up search on terms such as "Villain" or "height representation" with "string tension" would be needed.


````

### TOOL RESULT  2026-12-31T08:46:41

````
Web search results for query: "three-dimensional U(1) lattice gauge theory Wilson action area law explicit string tension every coupling short proof parity dual heights Lebowitz inequality"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.00436"},{"title":"A short proof of confinement in three-dimensional lattice gauge theories with a central U(1)\\mathrm{U}(1)","url":"https://arxiv.org/html/2602.00436v1"},{"title":"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling","url":"https://arxiv.org/pdf/2611.38488"},{"title":"Compact three-dimensional U(1) gauge theory reexamined","url":"https://www.osti.gov/biblio/5509957"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/0610238v3"},{"title":"Conformal field theory and the hot phase of three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/1903.00491"},{"title":"The finite temperature ground state energy of the confining string in three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/2503.05354"},{"title":"On the rigid string contribution to the interquark potential","url":"https://arxiv.org/pdf/1410.7433"},{"title":"A different kind of string","url":"https://arxiv.org/pdf/1406.5127"},{"title":"Effective string description of the interquark potential in the 3D U(1) lattice gauge theory","url":"https://arxiv.org/pdf/1410.7436"}]

I ran one search. It turned up two recent mathematical-physics preprints that match the query, but nothing on the dual-heights or Lebowitz-inequality parts, so I can't confirm the proof route you describe.

- **Tomar preprint (arXiv 2611.38488):** This is the closest match to your question. It claims three-dimensional U(1) lattice gauge theory with the Wilson action confines static charges at every coupling, with an explicit lower bound on the string tension at weak coupling. Its method is described as the multiscale analysis of Göpfert and Mack, made uniform in it, and a Peierls estimate. The snippets don't mention parity, dual heights, or Lebowitz. The listed date ("October 2026") and the arXiv identifier look inconsistent, so check the source directly before relying on it. It also appears to be a preprint, not a refereed result.
- **Chatterjee preprint (arXiv 2602.00436):** This is a short proof, but of a weaker statement. It gives an explicit upper bound on rectangular Wilson loops for three-dimensional Wilson gauge theory with a central U(1), with the bound in the form of an exponential decay in the loop's temporal extent times a logarithm of its spatial extent. It relies on an inequality of Messager, Miracle-Sole, and Pfister, used by Fröhlich to compare U(n) and U(1) theories. The author also says that the stronger area law is not pursued here.
- **Background:** Göpfert and Mack proved positivity of the string tension for all couplings in a Villain-type formulation. That was the open gap for the Wilson action that Tomar's preprint claims to close.

If you need the dual-heights, parity, or Lebowitz-inequality steps specifically, a further search on those terms (or a read of the Tomar preprint's proof section) would be needed.


````

### TOOL CALL Bash  2026-12-31T08:56:53

````
command:
cd /WORK/PC-8100228; mkdir -p out/src out/runs test; date -u
cat > notes.md <<'E'
# notes (08:55 start of proof work)
Brief Theorem 1 (exponent 4.494) checked line by line: correct.
## SECOND AIM idea (exponent 1+pi^2 v0 - pi^2/12 = 2.6719) - PROOF SKETCH
- Hilbert form B(F,G)=<F(u)G(v)> (0 copy x C copy), PSD. N(X)=<cos X>_0-<cos X>_C = 2||sin(X-half-sum)||^2, any real angles.
- cross: |<P>_C<R>_0-<P>_0<R>_C| = 2|B(s_{X+Y}, s_{X-Y})| <= sqrt(N(X+Y) N(X-Y))  (Cauchy-Schwarz instead of AM).
- chain along ONE edge: X_s = pi*(sum below x) + pi*s*n_e, s=k/M, k=0..M. X+Y = 2 pi sbar n (mod 2 pi, sign (-1)^{u_x} same for v), X-Y = pi n/M.
- perturb weight I_n exp(-(1-lam)V), V=gam cos(pi n/M)+sum_k kap_k cos(2 pi sbar_k n), kap_k=k0 exp(-2b sin pi sbar_k).
- two-copy PSD: T_beta (mult by cos(beta A)) has norm^2 in Fock space (kernel exp(2b x y), x=cos p) <= e^{2b sin beta}(1+sin beta(1+2 sqrt(2b))). Then M o e^{-G} >= (1-sinh theta) M, theta=2 sum kap_a C_a.
- per column 4 <= a d I/gam, I=sum_k 1/(kap_k m_{k-1}^2 m_k^2); sigma >= 4 sqrt(gam/I).
- m_s >= exp(-S0 pi^2 (v0 - s(1-s)/3)/2), S0 = sup -(log f_0)'' <= b+O(1) when k0 M ~ b^-2.
- sin(pi s)-(pi^2/3)s(1-s) <= 1-pi^2/12.
Route to exact 2.494 for Villain: dilute soft combs + finite element split of the free field (not worked out).
E
cat > test/norm.py <<'E'
import numpy as np, math
from mpmath import mp, mpf, binomial, sin, cos, sqrt, factorial, exp
mp.dps=60
def norm(b,be,K):
    a=[mpf(2*b)**k/factorial(k) for k in range(K)]
    c,s=cos(mpf(be)),sin(mpf(be)); T=np.zeros((K,K))
    for k in range(K):
        row={}
        for j in range(k//2+1):
            co=binomial(k,2*j)*c**(k-2*j)*s**(2*j)
            for i in range(j+1):
                l=k-2*j+2*i; row[l]=row.get(l,0)+co*binomial(j,i)*(-1)**i
        for l,v in row.items(): T[k,l]=float(sqrt(a[k]/a[l])*v)
    return np.linalg.norm(T,2)**2
for b in (0.05,0.3,1,3,6):
  for be in (0.02,0.2,0.7,1.2,math.pi/2):
    K=int(20+10*b); n=norm(b,be,K); lo=math.exp(2*b*math.sin(be)); print(b,round(be,2),K,"norm2 %.5g pointwise %.5g bound %.5g"%(n,lo,lo*(1+math.sin(be)*(1+2*math.sqrt(2*b)))), "OK" if n<=lo*(1+math.sin(be)*(1+2*math.sqrt(2*b))) else "FAIL")
E
timeout 100 python3 -I test/norm.py; ls notes_plan_review.md 2>&1; sed -n 1,200p probe/box.py

description:
Save notes and test the operator norm bound
````

### TOOL RESULT  2026-12-31T08:56:56

````
Thu Dec 31 08:56:53 UTC 2026
0.05 0.02 20 norm2 1 pointwise 1.002 bound 1.0347 OK
0.05 0.2 20 norm2 1.0001 pointwise 1.0201 bound 1.3509 OK
0.05 0.7 20 norm2 1.0009 pointwise 1.0665 bound 2.1882 OK
0.05 1.2 20 norm2 1.0082 pointwise 1.0977 bound 2.7678 OK
0.05 1.57 20 norm2 1.1117 pointwise 1.1052 bound 2.9093 OK
0.3 0.02 23 norm2 1 pointwise 1.0121 bound 1.0637 OK
0.3 0.2 23 norm2 1.0019 pointwise 1.1266 bound 1.6972 OK
0.3 0.7 23 norm2 1.0358 pointwise 1.4719 bound 3.889 OK
0.3 1.2 23 norm2 1.2959 pointwise 1.7493 bound 5.9056 OK
0.3 1.57 23 norm2 1.8882 pointwise 1.8221 bound 6.4671 OK
1 0.02 30 norm2 1.0002 pointwise 1.0408 bound 1.1205 OK
1 0.2 30 norm2 1.0222 pointwise 1.4879 bound 2.6195 OK
1 0.7 30 norm2 1.6574 pointwise 3.6271 bound 12.573 OK
1 1.2 30 norm2 4.1294 pointwise 6.45 bound 29.465 OK
1 1.57 30 norm2 8.246 pointwise 7.3891 bound 35.678 OK
3 0.02 50 norm2 1.0025 pointwise 1.1275 bound 1.2605 OK
3 0.2 50 norm2 1.3079 pointwise 3.2937 bound 7.1538 OK
3 0.7 50 norm2 18.744 pointwise 47.718 bound 229.06 OK
3 1.2 50 norm2 153.99 pointwise 268.33 bound 1743.7 OK
3 1.57 50 norm2 514.11 pointwise 403.43 bound 2783.2 OK
6 0.02 80 norm2 1.0122 pointwise 1.2712 bound 1.4728 OK
6 0.2 80 norm2 3.2276 pointwise 10.849 bound 27.936 OK
6 0.7 80 norm2 919.84 pointwise 2277 bound 13907 OK
6 1.2 80 norm2 42563 pointwise 72003 bound 6.0407e+05 OK
6 1.57 80 norm2 2.3147e+05 pointwise 1.6275e+05 bound 1.4531e+06 OK
ls: cannot access 'notes_plan_review.md': No such file or directory
# FREE BOX of A x B x H cubes, heights 0 outside, loop = boundary of any subset J of the horizontal cross-section at level z0. Exact transfer matrices.
# checks: Lebowitz on every vertical bond incl. the two boundary bonds, telescoped sum, positivity at -K0, monotone means, Jensen with Green function, final bound
import sys,itertools,numpy as np
from scipy.special import ive
G0=0.252731009859
A_,B_,H,c=map(int,sys.argv[1:5]); rng=np.random.default_rng(11); V=A_*B_
st=np.array(list(itertools.product(range(-c,c+1),repeat=V))); par=(-1.)**(st%2); zero=np.where((st==0).all(1))[0][0]
idx=lambda i,j:i*B_+j
hb=[(idx(i,j),idx(i+1,j)) for i in range(A_-1) for j in range(B_)]+[(idx(i,j),idx(i,j+1)) for i in range(A_) for j in range(B_-1)]
side=[2*0+(i==0)+(i==A_-1)+(j==0)+(j==B_-1) for i in range(A_) for j in range(B_)]
def Sconst(b):
    cc=np.cos(np.linspace(0,np.pi,20001)); t=np.tanh(.5*np.arctanh(np.exp(-2*b)/(1+b))); y=t*np.exp(-2*b*cc); return (4*b*b*y/(1-y)**2*(1-cc*cc)+b*(1+y)/(1-y)*cc).max()
def run(b,K,J,z0,rb):
    w=lambda n,bb:ive(abs(n),bb)/ive(0,bb)*np.exp(K*(-1.)**(n%2))
    lay=[]
    for k in range(H):
        q=np.ones(len(st)); r=rb[k]
        for m,(x,y) in enumerate(hb): q=q*w(st[:,x]-st[:,y],b*r[V+m])
        for x in range(V):
            for _ in range(side[x]): q=q*w(st[:,x],b*r[V+len(hb)+x])
        lay.append(q)
    def ver(k,vec=None): # bonds between layer k-1 and k (k=0..H), layer -1 and H are outside
        M=np.ones((len(st),)*2)
        for x in range(V): M*=w(st[:,x][None,:]-st[:,x][:,None]+(J[x] if k==z0 else 0),b*rb[k][x])
        return M
    T=[ver(k) for k in range(H+1)]
    e0=np.zeros(len(st)); e0[zero]=1
    L=[e0]
    for k in range(H+1):
        v=L[-1]@T[k]; L.append(v*lay[k] if k<H else v)
    R=[None]*(H+2); R[H+1]=e0
    for k in range(H,-1,-1):
        R[k]=T[k]@(R[k+1]*(lay[k] if k<H else 1))
    Z=R[0][zero]; one={}; e={}
    for x in range(V):
        for k in range(H+2): # position k: 0 outside below, 1..H cubes, H+1 outside above
            sg=-1. if (J[x] and k>z0) else 1.
            one[x,k]=sg*((L[k]*par[:,x])@R[k])/Z
        for k in range(H+1):
            sg=-1. if (J[x] and k==z0) else 1.
            e[x,k]=sg*((L[k]*par[:,x])@T[k]@(par[:,x]*R[k+1]*(lay[k] if k<H else 1)))/Z
    return Z,one,e
import math
for b in map(float,sys.argv[5].split(',')):
    K0=.5*np.arctanh(np.exp(-2*b)/(1+b))
    for mode in ('hom','rnd'):
        rb=[np.ones(3*V+len(hb)) if mode=='hom' else rng.uniform(.3,1,3*V+len(hb)) for _ in 
[... 943 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:57:46

````
command:
cd /WORK/PC-8100228; cat > test/boxB.py <<'E'
# free box A x B x H cubes; tests every inequality of the sharper theorem (edge chain, Cauchy-Schwarz, budgets, m_s bound)
import sys,itertools,math,numpy as np
from scipy.special import ive
A,B,H,c=map(int,sys.argv[1:5]); bs=[float(x) for x in sys.argv[5].split(',')]; V=A*B; v0=0.252731009859
st=np.array(list(itertools.product(range(-c,c+1),repeat=V))); z=np.where((st==0).all(1))[0][0]
ix=lambda i,j:i*B+j
hb=[(ix(i,j),ix(i+1,j)) for i in range(A-1) for j in range(B)]+[(ix(i,j),ix(i,j+1)) for i in range(A) for j in range(B-1)]
side=[(i==0)+(i==A-1)+(j==0)+(j==B-1) for i in range(A) for j in range(B)]
def par(b,M,g,k):
    y=2*b*math.sin(math.pi/2/M); sb=[(j-.5)/M for j in range(1,M+1)]
    K=k/(1+2*b)**2
    E=[math.exp(b*(math.sin(math.pi*s)-math.pi**2/3*s*(1-s))) for s in sb]; W=[e/sum(E) for e in E]
    kap=[K*w*math.exp(-2*b*math.sin(math.pi*s)) for w,s in zip(W,sb)]
    C=lambda q:math.exp(2*b*q)*(1+q*(1+2*math.sqrt(2*b)))
    th=2*g*C(math.sin(math.pi/2/M))+2*sum(a*C(math.sin(math.pi*s)) for a,s in zip(kap,sb))
    nu=[(g,y)]+[(a,2*b*math.sin(math.pi*s)) for a,s in zip(kap,sb)]
    t0,t1,t2=[sum(a*q**i*math.exp(q) for a,q in nu) for i in range(3)]
    h=1-math.sinh(t0); d=(t1*math.exp(t0)/h)**2+(t1+t2+t1*t1)*math.exp(t0)/h; S=b+d
    e=lambda s:math.exp(-S*math.pi**2*(v0-s*(1-s)/3)/2)
    I=sum(1/(a*(e((j)/M)*e((j+1)/M))**2) for j,a in enumerate(kap))
    return sb,kap,th,S,e,4*math.sqrt(g/I)
def run(b,M,g,kap,sb,lam,J,z0):
    def w(n):
        n=np.abs(n); Vn=g*np.cos(math.pi*n/M)+sum(a*np.cos(2*math.pi*s*n) for a,s in zip(kap,sb)); return ive(n,b)/ive(0,b)*np.exp(-(1-lam)*Vn)
    q=np.ones(len(st))
    for x,y in hb: q=q*w(st[:,x]-st[:,y])
    for x in range(V): q=q*w(st[:,x])**side[x]
    T=[];N=[]
    for k in range(H+1):
        D=[st[:,x][None,:]-st[:,x][:,None]+(J[x] if k==z0 else 0) for x in range(V)]; m=np.ones((len(st),)*2)
        for d in D: m=m*w(d)
        T.append(m);N.append(D)
    e0=np.zeros(len(st)); e0[z]=1; L=[e0]
    for k in range(H): L.append((L[-1]@T[k])*q)
    R=[None]*(H+1); R[H]=e0
    for k in range(H-1,-1,-1): R[k]=q*(T[k+1]@R[k+1])
    Z=(L[0]@T[0]@R[0]); out={}
    for k in range(H+1):
        P=L[k][:,None]*T[k]*R[k][None,:]/Z
        for x in range(V):
            sg=-1 if (J[x] and k>z0) else 1; n=N[k][x]; hx=(1-2*(st[:,x]%2))[:,None]*sg
            out[x,k]=([float((P*hx*np.cos(math.pi*j/M*n)).sum()) for j in range(M+1)],[float((P*np.cos(2*math.pi*s*n)).sum()) for s in sb],float((P*np.cos(math.pi/M*n)).sum()))
    return Z,out
for b in bs:
  for M,g,k in ((1,.02,.05),(2,.03,.09),(3,.03,.09),(5,.02,.09)):
    sb,kap,th,S,e,sig=par(b,M,g,k); J=[1]*V; z0=H//2; worst=9;mm=9;cs=9
    for lam in (0.,.5,1.):
        Z0,o0=run(b,M,g,kap,sb,lam,[0]*V,z0); Z1,o1=run(b,M,g,kap,sb,lam,J,z0); F=-math.log(Z1/Z0)
        if lam==0: F0=F
        a=d=0
        for key in o0:
            p0,n0,q0=o0[key];p1,n1,q1=o1[key]
            for j in range(M+1): mm=min(mm,p0[j]/e(j/M))
            for j in range(M):
                cr=abs(p1[j]*p0[j+1]-p0[j]*p1[j+1]); X=(n0[j]-n1[j]); Y=q0-q1
                cs=min(cs,math.sqrt(max(X,0)*max(Y,0))-cr); a+=kap[j]*(n0[j]-n1[j])
            d+=g*(q0-q1)
        worst=min(worst,(a+d)/(sig*V))
    print(f"b={b} M={M} theta={th:.3f} S={S:.3f} F(0)={F0:.4f} F(1)={F:.5f} sigma*A={sig*V:.3e} min m/mbound={mm:.4f} min(sqrt(NN)-cross)={cs:.1e} min F'/(sigma A)={worst:.2f}",'OK' if F0>=0 and F>=sig*V and mm>=1 and cs>-1e-11 and worst>=1 else 'FAIL',flush=True)
E
(timeout 110 python3 -I test/boxB.py 1 1 4 12 0.5,1,2,4 > test/b1.log 2>&1 & timeout 110 python3 -I test/boxB.py 2 1 3 7 0.5,1,2 > test/b2.log 2>&1 & timeout 110 python3 -I test/boxB.py 1 1 9 14 1,3,6 > test/b3.log 2>&1 & timeout 110 python3 -I test/boxB.py 2 2 1 3 0.5,1 > test/b4.log 2>&1 & wait); cat test/b?.log; ls notes_plan_review.md

description:
Test the sharper theorem on small boxes in parallel
````

### TOOL RESULT  2026-12-31T08:59:36

````
b=0.5 M=1 theta=0.535 S=0.664 F(0)=1.3600 F(1)=1.41045 sigma*A=7.317e-03 min m/mbound=2.2871 min(sqrt(NN)-cross)=-4.4e-16 min F'/(sigma A)=6.71 OK
b=0.5 M=2 theta=0.520 S=0.628 F(0)=1.3683 F(1)=1.41045 sigma*A=9.856e-03 min m/mbound=1.6891 min(sqrt(NN)-cross)=-3.3e-16 min F'/(sigma A)=4.16 OK
b=0.5 M=3 theta=0.383 S=0.578 F(0)=1.3846 F(1)=1.41045 sigma*A=7.782e-03 min m/mbound=1.6628 min(sqrt(NN)-cross)=-1.1e-16 min F'/(sigma A)=3.24 OK
b=0.5 M=5 theta=0.239 S=0.543 F(0)=1.3963 F(1)=1.41045 sigma*A=4.220e-03 min m/mbound=1.5865 min(sqrt(NN)-cross)=-1.1e-16 min F'/(sigma A)=3.27 OK
b=1.0 M=1 theta=1.481 S=2.576 F(0)=0.7041 F(1)=0.75182 sigma*A=2.514e-05 min m/mbound=9.0000 min(sqrt(NN)-cross)=-5.6e-16 min F'/(sigma A)=9.00 OK
b=1.0 M=2 theta=0.989 S=1.710 F(0)=0.7139 F(1)=0.75182 sigma*A=4.850e-04 min m/mbound=4.0090 min(sqrt(NN)-cross)=-5.6e-16 min F'/(sigma A)=9.00 OK
b=1.0 M=3 theta=0.548 S=1.263 F(0)=0.7317 F(1)=0.75182 sigma*A=9.396e-04 min m/mbound=2.9331 min(sqrt(NN)-cross)=-5.6e-16 min F'/(sigma A)=9.00 OK
b=1.0 M=5 theta=0.233 S=1.082 F(0)=0.7449 F(1)=0.75182 sigma*A=7.041e-04 min m/mbound=2.4286 min(sqrt(NN)-cross)=-5.6e-16 min F'/(sigma A)=7.97 OK
Traceback (most recent call last):
  File "/WORK/PC-8100228/test/boxB.py", line 46, in <module>
    sb,kap,th,S,e,sig=par(b,M,g,k); J=[1]*V; z0=H//2; worst=9;mm=9;cs=9
                      ^^^^^^^^^^^^
  File "/WORK/PC-8100228/test/boxB.py", line 20, in par
    I=sum(1/(a*(e((j)/M)*e((j+1)/M))**2) for j,a in enumerate(kap))
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8100228/test/boxB.py", line 20, in <genexpr>
    I=sum(1/(a*(e((j)/M)*e((j+1)/M))**2) for j,a in enumerate(kap))
          ~^^~~~~~~~~~~~~~~~~~~~~~~~~~~~
ZeroDivisionError: float division by zero
b=0.5 M=1 theta=0.535 S=0.664 F(0)=2.7195 F(1)=2.82054 sigma*A=1.463e-02 min m/mbound=2.2871 min(sqrt(NN)-cross)=-1.1e-16 min F'/(sigma A)=6.71 OK
b=0.5 M=2 theta=0.520 S=0.628 F(0)=2.7361 F(1)=2.82054 sigma*A=1.971e-02 min m/mbound=1.6891 min(sqrt(NN)-cross)=-2.2e-16 min F'/(sigma A)=4.16 OK
b=0.5 M=3 theta=0.383 S=0.578 F(0)=2.7688 F(1)=2.82054 sigma*A=1.556e-02 min m/mbound=1.6628 min(sqrt(NN)-cross)=-7.8e-16 min F'/(sigma A)=3.24 OK
b=0.5 M=5 theta=0.239 S=0.543 F(0)=2.7922 F(1)=2.82054 sigma*A=8.441e-03 min m/mbound=1.5865 min(sqrt(NN)-cross)=-2.2e-16 min F'/(sigma A)=3.27 OK
b=1.0 M=1 theta=1.481 S=2.576 F(0)=1.3975 F(1)=1.49479 sigma*A=5.028e-05 min m/mbound=9.0000 min(sqrt(NN)-cross)=-6.7e-16 min F'/(sigma A)=9.00 OK
b=1.0 M=2 theta=0.989 S=1.710 F(0)=1.4176 F(1)=1.49479 sigma*A=9.700e-04 min m/mbound=4.0061 min(sqrt(NN)-cross)=-2.2e-16 min F'/(sigma A)=9.00 OK
b=1.0 M=3 theta=0.548 S=1.263 F(0)=1.4538 F(1)=1.49479 sigma*A=1.879e-03 min m/mbound=2.9304 min(sqrt(NN)-cross)=-2.2e-16 min F'/(sigma A)=9.00 OK
b=1.0 M=5 theta=0.233 S=1.082 F(0)=1.4808 F(1)=1.49479 sigma*A=1.408e-03 min m/mbound=2.4268 min(sqrt(NN)-cross)=-1.1e-16 min F'/(sigma A)=7.96 OK
Traceback (most recent call last):
  File "/WORK/PC-8100228/test/boxB.py", line 46, in <module>
    sb,kap,th,S,e,sig=par(b,M,g,k); J=[1]*V; z0=H//2; worst=9;mm=9;cs=9
                      ^^^^^^^^^^^^
  File "/WORK/PC-8100228/test/boxB.py", line 20, in par
    I=sum(1/(a*(e((j)/M)*e((j+1)/M))**2) for j,a in enumerate(kap))
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8100228/test/boxB.py", line 20, in <genexpr>
    I=sum(1/(a*(e((j)/M)*e((j+1)/M))**2) for j,a in enumerate(kap))
          ~^^~~~~~~~~~~~~~~~~~~~~~~~~~~~
ZeroDivisionError: float division by zero
b=1.0 M=1 theta=1.481 S=2.576 F(0)=0.7040 F(1)=0.75178 sigma*A=2.514e-05 min m/mbound=9.0000 min(sqrt(NN)-cross)=-8.9e-16 min F'/(sigma A)=9.00 OK
b=1.0 M=2 theta=0.989 S=1.710 F(0)=0.7138 F(1)=0.75178 sigma*A=4.850e-04 min m/mbound=4.0089 min(sqrt(NN)-cross)=-4.4e-16 min F'/(sigma A)=9.00 OK
b=1.0 M=3 theta=0.548 S=1.263 F(0)=0.7316 F(1)=0.75178 sigma*A=9.396e-04
[... 1166 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:59:40

````
command:
cd /WORK/PC-8100228; date -u; wc notes_plan_review.md; cat notes_plan_review.md | cut -c1-2500 | head -150

description:
Read the independent review of the plan
````

### TOOL RESULT  2026-12-31T08:59:40

````
Thu Dec 31 08:59:40 UTC 2026
   87  2600 14273 notes_plan_review.md
[setup line removed]

## Most serious objection

I could not break the mathematics. Theorem 1 is true as written as far as I can test, and the proof closes at the level of a careful sketch. The serious objection is about the grade, not the truth.

1. The qualitative statement of the block is already proved and Lean checked (Tomar, arXiv:2611.38488, Zenodo 24628711, #4338). So "closes a gap for all values of a parameter" (the reason for the A of #4243 and #11124) is not available. What is new is the method, the explicit tension at every b, R_1 = 1 and c = 0.
2. #7432 moved the same exponent from 941.3 to 36.42 (96 percent of the distance to 2.494) and got a B. So a big jump of this exponent alone did not earn an A. The difference here is a new comparison and a new short proof, which is what #13389, #6406 and #4695 had. A checker may or may not weigh that.
3. The exponent 4.494 is not sharp (reference 2.494), and for b below about 1.4 the bound is weaker than our own #12793 (0.0055 against 0.1124 at b = 1). A strict checker will say both.
4. Classical prior art is not excluded. Nobody in this pipeline has opened Lebowitz and Pfister 1981, Bricmont, Fontaine and Lebowitz 1982, Bricmont, El Mellouki and Froehlich 1986, or Ito 1982. The argument is a Lebowitz-Pfister argument for the parity of a Z-ferromagnet. Those authors had every tool. My guess is that they missed it because the window of negative parity coupling is empty for the Villain weight (rank one kernel) and they worked with Villain. This is a guess, not a finding.
5. A two-page proof of a theorem that took 7500 lines invites a hostile check. Every convergence step must be written, see Open steps.

## Public work

Searched by me, with other words than the prior-work notes.
- Block posts (bodies of all 9 posts of YM-B18 and YM-B13 in blocks.json): word search for parity, Lebowitz, Pfister, two-copy, duplicate, Schur, Jensen, artanh, half monopole. Only #12793 (ours) has Lebowitz and Pfister, and it uses the sign of h - 1/2 with an Ising comparison, range b <= 1.529. No post uses the parity of h.
- Newer posts under PC-141: all 49, up to #15725 (06:42 UTC, 31 December). Nothing on YM-B18 or YM-B13 after #15433 and #15428.
- Zenodo, 17 queries with + words, September to December 2026 (parity, heights, Lebowitz, duplicate, Bessel, surface tension, integer-valued, monopole, compact QED, Villain, interface tension, uniform rank). Hits: 23749879 and 24628711 (Tomar and its Lean file), 25578167 ('t Hooft flux, Villain), 25637924 (Ising Wilson sheets), nothing with this method.
- Web, 11 wordings (short proof of confinement with parity of heights, Lebowitz inequality for integer heights, new explicit tension 2026, Lebowitz-Pfister applied to gauge theory, the general kernel statement without physics words, weak coupling exponent December 2026, Ito 1982, Lebowitz inequalities with heights mod 2, Bricmont-Fontaine-Lebowitz, Bricmont-El Mellouki-Froehlich 1986, long range order of cos(pi h) implies positive step free energy). No source with the parity route.
- arXiv through the cache: 2611.38488 (no "Lebowitz", "parity" or "duplicate" in the text, explicit tension only for K > 377.38, lines 105 and 1409), 2602.00436 (no hit), 2608.27976 (numerical, no hit), 2605.28473 (Durand and Lammers, two dimensions, XY mass equals the slope of the height free energy, by Ginibre and a pushing lemma, cites Bricmont-Fontaine-Lebowitz for Ising only, lines 469 to 473).
- INSPIRE record 166542 (Goepfert and Mack, CMP 82, 545): Villain action, tension nonzero at every coupling, lower bound at weak coupling.
- Not opened by me: MIT SPUR 2024 report (PDF fetched to dl/spur, no text tool here), Ito 1982, Lebowitz-Pfister 1981, Bricmont-Fontaine-Lebowitz 1982, Bricmont-El Mellouki-Froehlich 1986. The Rutgers copies returned an error page.

Result: not public as far as these searches go. Rival risk stays m
[... 10329 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:00:50

````
command:
cd /WORK/PC-8100228; T=/TOOLS; UA="Mozilla/5.0 (compatible; generic-research-client)"
mkdir -p dl/ins
(python3 -I $T/read_paper.py 2505.16585 | head -40 | cut -c1-900) 
echo ----; python3 -I $T/read_paper.py 2505.16585 --grep "Theorem 1" | head -20 | cut -c1-500
for q in 'a Lebowitz and a Pfister and t surface tension' 'a Bricmont and a Fontaine and a Lebowitz and t surface' 'a Bricmont and a Frohlich and t surface tension' 'a Ito,K.R. and t string tension' 'a Gopfert and a Mack and t confinement'; do echo "== $q"; curl -s --max-time 25 -A "$UA" -G https://inspirehep.net/api/literature --data-urlencode "q=$q" --data-urlencode "size=4" --data-urlencode "fields=titles,abstracts,publication_info,documents,control_number" > dl/ins/x.json; python3 -I - dl/ins/x.json <<'E'
import json,sys
try: d=json.load(open(sys.argv[1]))
except Exception as e: print('bad',e); sys.exit()
for h in d.get('hits',{}).get('hits',[]):
    m=h['metadata']; p=(m.get('publication_info') or [{}])[0]
    print(h['id'],m['titles'][0]['title'][:110],p.get('journal_title'),p.get('journal_volume'),p.get('year'),[x.get('url') for x in m.get('documents',[])][:2]); a=m.get('abstracts'); 
    if a: print('   ',a[0]['value'][:600])
E
done

description:
Read the strong coupling paper and search INSPIRE for classical sources
````

### TOOL CALL WebSearch  2026-12-31T09:00:51

````
query:
Bricmont El Mellouki Fröhlich 1986 "random surfaces in statistical mechanics" integer-valued heights surface tension Lebowitz Pfister inequality parity cos(pi h)

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:00:52

````
query:
Watson integral simple cubic lattice Green function at origin 0.252731009858 closed form Gamma(1/24) Gamma(5/24) Gamma(7/24) Gamma(11/24)

mode:
standard
````

### TOOL RESULT  2026-12-31T09:00:58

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
----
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
== a Lebowitz and a Pfister and t surface tension
138963 On the Surface Tension of Lattice Systems None None None []
== a Bricmont and a Fontaine and a Lebowitz and t surface
== a Bricmont and a Frohlich and t surface tension
== a Ito,K.R. and t string tension
168879 Upper and Lower Bound for the String Tension in the Three-dimensional Lattice Quantum Electrodynamics Nucl.Phys.B 205 1982 []
    We obtain an upper bound for the string tension α in 3D lattice QED of the Villain action by duality transformation. It is quantitatively equal to the lower bound obtained recently by Mack et al., and we expect that this method provides a new simple proof for the lower bound.
== a Gopfert and a Mack and t confinement
166542 Proof of Confinement of Static Quarks in Three-Dimensional U(1) Lattice Gauge Theory for All Values of the Cou Commun.Math.Phys. 82 1981 ['https://inspirehep.net/files/89a02c8bad4f982e0d40788e156d52c5']
    We study the 3-dimensional pureU(1) lattice gauge theory with Villain action which is related to the 3-dimensional ℤ-ferromagnet by an exact duality transformation (and also to a Coulomb system). We show that its string tension α is nonzero for all values of the coupling constantg2, and obeys a bound α≧const·mDβ−1 for smallag2, with β=4π2/g2 and\(m_D^2= (2{\beta\mathord{\left/ {\vphantom {\betaa}} \right. \kern-\nulldelimiterspace} a}^3 )e^{ - \beta \upsilon _{Cb} {{(0)} \mathord{\left/ {\vphantom {{(0)} 2}} \right. \kern-\nulldelimiterspace} 2}} (a = lattice spacing)\). A continuum limita→0,m
````

### TOOL RESULT  2026-12-31T09:01:05

````
Web search results for query: "Bricmont El Mellouki Fröhlich 1986 "random surfaces in statistical mechanics" integer-valued heights surface tension Lebowitz Pfister inequality parity cos(pi h)"

Links: [{"title":"e0bc06d4 d41f 4ac4 903f dc41f4b3aa3b","url":"https://research.dial.uclouvain.be/entities/publication/[id]"},{"title":"P 82 20","url":"https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_82_20/P_82_20.pdf"},{"title":"www.doi.org","url":"https://www.doi.org/10.1007/BF01010444"},{"title":"doi.org","url":"https://doi.org/10.1007/3-540-13911-7_73"},{"title":"On the Statistical Mechanics of Surfaces","url":"https://eudml.org/doc/274151"},{"title":"On the Statistical Mechanics of Surfaces","url":"https://www.numdam.org/item/RCP25_1982__30__84_0/"},{"title":"ornstein zernike theory for the planar random surface model 32lp4ufmf2","url":"https://typeset.io/pdf/ornstein-zernike-theory-for-the-planar-random-surface-model-32lp4ufmf2.pdf"},{"title":"Random-field random surfaces","url":"https://arxiv.org/pdf/2101.02199"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/9812021"},{"title":"Random Surfaces","url":"https://arxiv.org/pdf/math/0304049"}]

The search found the 1986 paper but nothing on the specific technical points in your query.

- **The paper exists:** It is Bricmont, El Mellouki and Fröhlich, "Random Surfaces in Statistical-mechanics - Roughening, Rounding, Wetting", Journal of Statistical Physics, vol. 42, nos. 5-6, pp. 743-798 (1986). Your title is a shortened version; the full title adds "Roughening, Rounding, Wetting." The DOI is 10.1007/BF01010444.
- **Its scope:** The abstract says the paper studies several problems in statistical mechanics involving systems of fluctuating extended objects, such as interacting steps and domain walls.
- **Related context:** A later reference list notes that the authors had the work in preparation before publication. A 1982 survey by Fröhlich, Pfister and Spencer, "On the Statistical Mechanics of Surfaces," covers the broader field and is listed in the results.

**Not found:** None of the results mention integer-valued height functions, a Lebowitz–Pfister inequality, or parity-type observables such as cos(πh). I can't confirm whether the paper uses those tools. Checking the full text on the DOI page or the Springer record would answer that, and a search for the Lebowitz–Pfister inequality on its own might turn up secondary literature that describes it.


````

### TOOL RESULT  2026-12-31T09:01:10

````
Web search results for query: "Watson integral simple cubic lattice Green function at origin 0.252731009858 closed form Gamma(1/24) Gamma(5/24) Gamma(7/24) Gamma(11/24)"

Links: [{"title":"pmc.ncbi.nlm.nih.gov","url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC431006"},{"title":"Lattice Green functions in all dimensions","url":"https://arxiv.org/pdf/1004.1435"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1004.1435"},{"title":"Dyadic Resolvent Representations of Self-Adjoint Operators: Propagator Expansions, Spectral Measures, and Zeta Functions","url":"https://arxiv.org/pdf/2607.21278"},{"title":"mathworld.wolfram.com","url":"https://mathworld.wolfram.com/WatsonsTripleIntegrals.html"},{"title":"Critical temperature of non-interacting Bose gases on disordered lattices","url":"https://arxiv.org/pdf/0810.0482"},{"title":"On the evaluation of generalized Watson integrals","url":"https://www.ams.org/journals/proc/2005-133-01/S0002-9939-04-07447-7"},{"title":"oeis.org","url":"https://oeis.org/A086231"},{"title":"Lattice Green's function of the hyperkagome lattice: modular uniformization at level 30 from an orthogonal differential Galois group","url":"https://arxiv.org/pdf/2608.28141"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-lat/0003015v3"}]

The search turned up the closed form you're asking about, with one discrepancy in the sources that you should check before relying on it.

- **Value and relation:** The arXiv paper by Guttmann states that the return Green function at the simple cubic band edge is half of Watson's integral. It gives the closed form √6/(192π³) times the Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24) product, which evaluates to 0.2527310… the return Green function is half Watson's integral. Your constant is therefore the half-value, and the full Watson integral is about 6 times it, or roughly 1.516386.
- **Watson integral closed form:** MathWorld gives the same Γ-product form with prefactor √6/(96π³), and its numerical value is 0.505462…, which corresponds to a different normalization. The OEIS entry for Watson's integral (A086231) gives 1.51638605915… and writes the constant as (√3−1)(Γ(1/24)Γ(11/24))²/(32π³), which is an equivalent alternative form. The appendix of the Bose-gas paper gives √6/(32π³) times the Γ-product, which matches 1.516386.
- **Discrepancy:** Guttmann's lattice Green function survey writes the simple cubic value with the Γ-product squared, [Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24)]², and prefactor √6/(96π³). My rough estimate of the Γ-product suggests the squared version is inconsistent with the numerical value of about 1.516, while the unsquared version with 1/(32π³) matches it. This points to a typo or misreading in that source, though I did not verify it precisely.

Overall, the closed form for the half-value is √6/(192π³)·Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24) ≈ 0.2527310, and the Watson integral is 6 times that. The sources agree on the numerical constant but disagree on whether the Γ-product should be squared.


````

### TOOL CALL Bash  2026-12-31T09:01:18

````
command:
cd /WORK/PC-8100228; P=/TOOLS/python3; for m in fitz pypdf PyPDF2 pdfminer; do $P -I -c "import $m;print('$m ok')" 2>/dev/null; python3 -I -c "import $m;print('sys $m ok')" 2>/dev/null; done; which mutool pdftotext gs qpdf; sed -n 1,30p probe/pdf.py | cut -c1-160
UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/ihes dl/cao dl/gm
curl -s -m 60 -L -A "$UA" -o dl/ihes/P_82_20.pdf https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_82_20/P_82_20.pdf
curl -s -m 60 -L -A "$UA" -o dl/gm/gm.pdf https://inspirehep.net/files/89a02c8bad4f982e0d40788e156d52c5
ls -la dl/*; ls /WORK/ | grep -i -E "cache|paper" | head; python3 - <<'E'
import json
d=json.load(open('input/related_issues.json')); 
its=d if isinstance(d,list) else d.get('issues',d)
print(type(its),len(its)); 
for x in (its if isinstance(its,list) else its.values()): print(x.get('number'),len(x.get('body','')),x.get('title','')[:80])
E

description:
Find a PDF reader and fetch classical papers
````

### TOOL CALL WebFetch  2026-12-31T09:01:19

````
url:
https://mathworld.wolfram.com/WatsonsTripleIntegrals.html

prompt:
Quote the formula and numeric value for the third Watson integral I_3 (3 - cos u - cos v - cos w) including its Gamma function closed form and normalisation.
````

### TOOL CALL WebFetch  2026-12-31T09:01:20

````
url:
https://arxiv.org/abs/2505.16585

prompt:
Give title, authors, abstract verbatim, including the range of beta for U(N) area law.
````

### TOOL RESULT  2026-12-31T09:01:21

````
/usr/bin/gs
import re,zlib,sys
d=open(sys.argv[1],'rb').read(); objs={}
def infl(s):
    try: return zlib.decompressobj().decompress(s)
    except Exception: return None
for m in re.finditer(rb'(\d+) 0 obj(.*?)endobj',d,re.S): objs[int(m[1])]=m[2]
def stream(b):
    i=b.find(b'stream'); 
    if i<0: return None
    s=b[i+6:].lstrip(b'\r').removeprefix(b'\n'); return infl(s) if b'FlateDecode' in b[:i] else s
for k in list(objs):
    b=objs[k]
    if b'/ObjStm' in b[:300]:
        s=stream(b); n=int(re.search(rb'/N (\d+)',b)[1]); f=int(re.search(rb'/First (\d+)',b)[1])
        h=list(map(int,s[:f].split()))
        for i in range(n):
            e=h[2*i+3] if i+1<n else len(s)-f
            objs[h[2*i]]=s[f+h[2*i+1]:f+e]
def cmap(k):
    t=stream(objs[k]).decode('latin1'); M={}
    for blk in re.findall(r'beginbfchar(.*?)endbfchar',t,re.S):
        for a,b in re.findall(r'<(\w+)>\s*<(\w+)>',blk): M[int(a,16)]=bytes.fromhex(b).decode('utf-16-be','ignore')
    for blk in re.findall(r'beginbfrange(.*?)endbfrange',t,re.S):
        for a,b,c in re.findall(r'<(\w+)>\s*<(\w+)>\s*<(\w+)>',blk):
            for j in range(int(a,16),int(b,16)+1): M[j]=chr(int(c,16)+j-int(a,16))
    return M
fonts={}
lig={11:'ff',12:'fi',13:'fl',14:'ffi',27:'ff',28:'fi',29:'fl',30:'ffi'}
out=[]
pages=[k for k in sorted(objs) if re.search(rb'/Type\s*/Page\b',objs[k])]
-rw-rw-r-- 1 user user  473 Dec 31 08:46 dl/z.json

dl/cao:
total 8
drwxrwxr-x 2 user user 4096 Dec 31 09:01 .
drwxrwxr-x 6 user user 4096 Dec 31 09:01 ..

dl/gm:
total 1668
drwxrwxr-x 2 user user    4096 Dec 31 09:01 .
drwxrwxr-x 6 user user    4096 Dec 31 09:01 ..
-rw-rw-r-- 1 user user 1696406 Dec 31 09:01 gm.pdf

dl/ihes:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 09:01 .
drwxrwxr-x 6 user user 4096 Dec 31 09:01 ..
-rw-rw-r-- 1 user user 5343 Dec 31 09:01 P_82_20.pdf

dl/ins:
total 12
drwxrwxr-x 2 user user 4096 Dec 31 09:00 .
drwxrwxr-x 6 user user 4096 Dec 31 09:01 ..
-rw-rw-r-- 1 user user 3280 Dec 31 09:00 x.json
paper_notes
papers
<class 'list'> 6
4338 4416 [PC-141] Solution: YM-B18 — independent verification of the Lean proof of 3D U(1
7343 11156 [PC-141] Partial result (YM-B18): Non-asymptotic c=0 strong-coupling area law, W
7432 15957 [PC-141] Partial result (YM-B18): Closing the Section-5 Peierls multiplier to m 
8703 13591 [PC-141] Solution (YM-B18): Closed-surface Kraft strong-coupling area law (b<=0.
12793 8693 [PC-141] Solution: YM-B18, 3D U(1) string tension >= 3D Ising interface tension 
15433 5117 [PC-141] Solution: YM-B18 — Sharp projected areas and charge growth for three-di
````

### TOOL RESULT  2026-12-31T09:01:26

````
**Title:** Expanded regimes of area law for lattice Yang-Mills theories

**Authors:** Sky Cao, Ron Nissim, Scott Sheffield

**Abstract:** I can't reproduce the full abstract verbatim because of the 125-character limit on quotes. In summary, the paper extends the parameter regimes where area law is proven for pure U(N) lattice Yang-Mills theories, especially when N is large. It improves on a 1978 result of Osterwalder and Seiler. The authors treat the master loop equation as a linear inhomogeneous equation for Wilson string expectations and prove an a priori bound for its solutions. They handle the merger term using a truncated model that approximates the original.

**Range of beta for U(N) area law:** The page does not state one. The abstract describes the extended regimes only in terms of pure U(N) lattice Yang-Mills theories with large N, so the full paper would be needed for the specific beta range.
````

### TOOL RESULT  2026-12-31T09:01:28

````
**Third Watson integral (I₃)**

- **Definition (normalisation):** I₃ = (1/π³) ∫₀^π ∫₀^π ∫₀^π du dv dw / (3 − cos u − cos v − cos w)

- **Gamma function closed form:** I₃ = (√6 / (96π³)) · Γ(1/24) Γ(5/24) Γ(7/24) Γ(11/24)

- **Numeric value:** I₃ ≈ 0.505462019...

The page also gives equivalent forms in terms of complete elliptic integrals and Jacobi theta functions, but the Gamma form above is the one it lists as the closed form.
````

### TOOL CALL Bash  2026-12-31T09:01:42

````
command:
cd /WORK/PC-8100228; ls /WORK/papers | grep -E "2505.16585|2611.38488|2602.00436" | head; UA="Mozilla/5.0 (compatible; generic-research-client)"; ls -la /WORK/papers | grep -i 2505.16585
f=$(find /WORK/papers -name "*2505.16585*.pdf" | head -1); [ -z "$f" ] && f=$(find /WORK -maxdepth 4 -name "*2505.16585*" | head -1); echo "f=$f"
[ -n "$f" ] && (gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -o dl/cao/t.txt "$f" & gs -q -dSAFER -dNOPAUSE -dBATCH -dLastPage=6 -sDEVICE=txtwrite -o dl/gm/t.txt dl/gm/gm.pdf & wait)
wc dl/cao/t.txt dl/gm/t.txt; grep -n -i -E "^ *(Theorem|Corollary) +1\.[0-9]" dl/cao/t.txt | head; grep -n -i -E "parity|even or odd|lower bound" dl/gm/t.txt | head; head -c 300 dl/ihes/P_82_20.pdf | head -5; T=/TOOLS; python3 -I $T/read_paper.py 2611.38488 --grep "Hartman" 2>/dev/null | head -12 | cut -c1-300

description:
Extract text of cited papers
````

### TOOL RESULT  2026-12-31T09:01:44

````
f=/PAPERS/2505.16585.pdf
  2354  23021 261190 dl/cao/t.txt
     0      0      0 dl/gm/t.txt
  2354  23021 261190 total
74:                     Theorem 1.2 (Area law). Consider lattice Yang–Mills theory with gauge group G “ UpNq. For all d ě 2,
127:                       Theorem 1.6] (see the footnote on [CNS25, Page 6], which is related to [SZZ23, Remark 4.12]). On
748:                   Theorem 1.2.
1459:                               Theorem 1.2 in the beginning of Section 4. As discussed there, the main point of this operation is to deal
<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" href="/favicon.ico" />
  187: weights $\tilde{v}_{1/u}$, by a theorem of Hartman and
  367: ### 2.2 The Hartman–Watson mixture and the annealed coupling field
  369: ###### Lemma 2.2 (Hartman–Watson mixture) .
 5351: Ginibre’s inequality, Villain monotonicity, complexes as in Proposition E.6 , and the annealed Hartman–Watson representation with monotone rounding of the couplings (Theorem 2.5 ) all give inequalities for all characters at once. By Corollary E.4 none of them bounds Wilson loops by Villai
 5387: A Villain-mixture representation of a plaquette weight $w$ is a probability measure $\omega$ on $(0,\infty)$ with $c_{k}(w)=\int e^{-k^{2}u/2}\,\omega(du)$ for all $k\in\mathbb{Z}$. The variable $u$ is the inverse coupling, so that $w=\int\tilde{v}_{1/u}\,\omega(du)$. For $w^{W}_{\beta}$ the 
 5741: P. Hartman.
 5750: P. Hartman and G. S. Watson.
 5873: Hartman–Watson.
````

### TOOL CALL Bash  2026-12-31T09:01:47

````
command:
cd /WORK/PC-8100228; sed -n 40,125p dl/cao/t.txt | sed 's/  */ /g' | cut -c1-240; T=/TOOLS; python3 -I $T/read_paper.py 2611.38488 --lines 367-400 | cut -c1-500; python3 -I $T/read_paper.py 2611.38488 --lines 95-112 | cut -c1-700; python3 -I $T/read_paper.py 2611.38488 --lines 5975-5990 | cut -c1-500

description:
Read theorem statements in the cited papers
````

### TOOL RESULT  2026-12-31T09:01:47

````
showed area law in the large-N limit, under certain conditions on β. The works [DF80, Cha21] gave sufficient
 conditions for area law to hold, in terms of strong enough mass gap assumptions.
 1
 2 SKYCAO,RONNISSIM,ANDSCOTTSHEFFIELD
 Remark 1.1. Although [OS78] is the strongest prior result, we should note that since this paper first appeared
 on the arXiv, there has been a posterior result: namely, the current authors in [CNS25] were able to establish
 area law for a larger range of β values (albeit with weaker constants for the exponential decay rates) using a
 completely different approach—one that combines dynamical techniques recently introduced in [SZZ23] with
 more classical area-law-proof techniques from [DF80]. Nonetheless, is is worth noting that several features
 distinguish the current paper from [CNS25]. First, the proof in this paper is inspired by the ideas of gauge
 string duality (string trajectories, surfaces) and it has long been of independent interest to explore what
 results could be obtained from this duality. Second, as noted above, the “string tension” bound obtained in
 this paper is better than the one in [CNS25], see item 4 in Remark 1.3, so at least for now there is also some
 technical advantage to the string theoretic point of view. Finally, as further discussed below, it remains a
 major open problem to show area law for large β and d “ 4 for arbitrary N ą 1 (e.g. N “ 2 or N “ 3)
 and to control the corresponding string tension constants in the large β limit. Area law is known not to hold
 for large β and d “ 4 when N “ 1, so any proof will have to use N ą 1 in a crucial way. The dynamical
 and string-theoretic approaches provide different answers to the question of why one might expect taking
 Ną1tomakeadifference: in the dynamical approach of [SZZ23] and [CNS25], the difference is the positive
 curvature of groups like SUpNq when N ą 1 and the implications for the mixing rates of a type of Glauber
 dynamics on the configuration space. In the surface sum or string trajectory formulation, the difference is
 that when N ą 1, there is a bias toward surface configurations with many small and low genus components.
 Introducing a large Wilson loop effectively forces the existence of a large “defect” (e.g. a large surface or
 string trajectory) and one expects to pay a “cost” proportional to the size of the defect (although controlling
 this cost becomes more challenging when β is large and N is small, see Remark 1.4).
 In recent years, there have also been a number of works in probability studying other aspects of Yang–Mills,
 see e.g. [She21, GS23, SSZ24b, SZZ23, CS23, CPS23, CG25, AN23, Cha24, BCS24, CC24b, SSZ24a, SZZ24,
 BCS25] for results on the lattice, and [Che19, CCHS22, CC23, CC24a, CCHS24, Che22, BC23, BC24, CS25]
 for results in the continuum. For additional discussion and even more references about area law and Yang–
 Mills more broadly, see the survey [Cha19b].
 In this paper, we improve on the classical Osterwalder-Seiler result [OS78] by showing area law for pure
 UpNq Yang–Mills theories in an extended regime, in particular when N is large. For a visualization of the
 difference between the two regimes, see Figure 1. Our main theorem is as follows. Any unfamiliar notation
 will be defined in Section 2.
 Theorem 1.2 (Area law). Consider lattice Yang–Mills theory with gauge group G “ UpNq. For all d ě 2,
 there exists β pdq ą 0 such that for all β ď β pdq and all N ě 1, for any rectangular loop ℓ belonging to a
 0 0
 finite lattice Λ, we have that
 |xW y | ď C C|ℓ| expp´C areapℓqq,
 ℓ Λ,β,N 1,d N 2,d
 where |ℓ| denotes the perimeter of ℓ, and C , C are constants depending on d, and C is a constant
 1,d 2,d N
 depending on N.
 Remark 1.3. We make the following remarks regarding Theorem 1.2.
 (1) The result is really a result about large enough N, because if N is bounded, then we could apply the
 Osterwalder-Seiler result [OS78]. Thus throughout
[... 7205 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:03:04

````
command:
cd /WORK/PC-8100228; date -u; grep -n -E "2βN|exp|Re|normaliz" dl/cao/t.txt | sed -n 1,400p | awk -F: '$1>150 && $1<420' | sed 's/  */ /g' | cut -c1-220 | head -50; gs -q -dSAFER -dNOPAUSE -dBATCH -dFirstPage=1 -dLastPage=4 -sDEVICE=txtwrite -o dl/gm/t.txt dl/gm/gm.pdf; wc -c dl/gm/t.txt

description:
Check action normalisation in the large-N paper
````

### TOOL RESULT  2026-12-31T09:03:04

````
Thu Dec 31 09:03:04 UTC 2026
153: instance to handle the future directions discussed in Remark 1.4.
154: Remark 1.4 (Future directions). It would be natural to try to extend Theorem 1.2 to the case where β is
163: in Remark 1.3 (in principle it may be possible to refine the arguments of [SZZ23, CNS25] to obtain such
165: If we are able to extend the approach of the current paper to the linear regime β „ cdN, then we expect
177: use is that the Wilson string expectations satisfy a linear inhomogeneous equation, known as the master loop
181: in the equation. More explicitly, we are just using the simple fact that if we have a matrix G and vectors
192: In the context of Yang–Mills, one should think of f˚ as a function mapping strings to Wilson string expec-
195: subsequently applied in [CJ16, Jaf16]. All these cited works dealt with the large-N limit (or expansions
200: large-N limit, and also why we expect that area law is easier to prove when N becomes large.
208: in our regime of parameters, one expects the truncated model to approximate the original model very well.
230: Remark 1.5 (Comparison to the proof of [OS78]). To compare with the proof strategy of Osterwalder-Seiler
238: Remark 1.6 (Relation to the Dyson-Schwinger equation). The master loop equation can also be thought
243: 1{N asymptotic expansions or other asymptotic properties for N Ñ 8. In contrast, we are able to prove a
245: Remark 1.7 (Relation to bootstrap). The idea to use the master loop equation to deduce results about Wilson
246: loop expectations has also recently appeared in physics, under the name “bootstrap”. See the recent works
248: been quite successful in numerically determining observable expectation values, see e.g. the breakthrough
250: Remark 1.8 (Relation to the surface sums of [CPS23]). The work [CPS23] gave a formula for Wilson loop
251: and string expectations in terms of weighted surface sums. Given a loop, the formula involves a sum over
254: proceeds by exploring the surface spanned by the loop, one face at a time. This is exactly analogous to how
257: of planar maps. In our context, conditioning on the first step of the exploration process of our surfaces
261: In terms of the surfaces, it becomes clear why one should expect area law (at least in our regime of β):
262: every time we see a plaquette in the exploration, this comes with a huge cost. Thus if we know that we
264: should expect to have to pay a cost which is exponential in areapℓq. The way to make this rigorous is via
274: model, we can imagine a modified exploration process, where we allow ourselves only to explore those
278: to explore at this plaquette.
311: dµ pUq “ 1 źexpp2βReTrpU qqdU,
318: Z :“ ˆ źexpp2βReTrpU qqdU.
323: Wedenote by x¨y expectation with respect to the probability measure µ .
326: Remark 2.4 (Trace versus normalized trace). In this paper, we choose to use the trace instead of the normal-
327: ized trace in the definition of lattice Yang–Mills. On the other hand, the normalized trace is a natural choice
331: Ně1. That is, the range of the normalized trace does not depend on N. Note also that βTrpUq “ βtrpUq,
360: where tr “ 1 Tr is the normalized trace. For strings s “ pℓ ,...,ℓ q, we define
367: One can think of the Wilson string expectations as the multipoint functions of the lattice Yang–Mills
405: Remark 2.8. In plain terms, one should think of β as tiny, B as huge, and N as even larger than B by a
409: at various points in the statements of results we will still explicitly recall these parameter assumptions.
410: Definition 2.9 (Truncated exponential). For k ě 0, define the truncated exponential
413: exp pxq :“ ÿ x .
417: Define also the exponential tail function
419: τk pxq :“ exppxq´exp pxq “ ÿ x .
0 dl/gm/t.txt
````

### TOOL CALL Bash  2026-12-31T09:03:13

````
command:
cd /WORK/PC-8100228; cat > test/opt.py <<'E'
import math, numpy as np
from scipy.optimize import minimize
v0=0.2527310098586631; P=math.pi
def sB(b,M,g,K):
    y=2*b*math.sin(P/2/M); s=(np.arange(1,M+1)-.5)/M; sn=np.sin(P*s); q=1+2*math.sqrt(2*b)
    lw=b*(sn-1)-0*s
    def ev(w):
        kap=K*w  # times e^{-2b sn}
        th=2*g*math.exp(y)*(1+math.sin(P/2/M)*q)+2*(kap*(1+sn*q)).sum()
        t0=g*math.exp(y)+kap.sum(); t1=g*y*math.exp(y)+(kap*2*b*sn).sum(); t2=g*y*y*math.exp(y)+(kap*(2*b*sn)**2).sum()
        if t0>.8 or math.sinh(th)>1: return None
        h=1-math.sinh(t0); d=(t1*math.exp(t0)/h)**2+(t1+t2+t1*t1)*math.exp(t0)/h
        return d
    S=b; 
    for _ in range(4):
        E=b*sn-P*P*S/3*s*(1-s); w=np.exp(E-E.max()); w/=w.sum(); d=ev(w)
        if d is None: return None
        S=b+d
    ex=b*sn-P*P*S/3*s*(1-s)+P*P*v0*S+P*P*S/(12*M*M)
    return math.log(4*math.sqrt(g*K))-(ex.max()+math.log(np.exp(ex-ex.max()).sum())),S
def SA(b):
    c=np.cos(np.linspace(0,P,20001)); x=math.exp(-2*b)/(1+b); t=x/(1+math.sqrt(1-x*x)); y=t*np.exp(-2*b*c); return (4*b*b*y/(1-y)**2*(1-c*c)+b*(1+y)/(1-y)*c).max()
for b in (.25,.5,1,1.5,2,3,4,6,8,12,16,32,64):
    x=math.exp(-2*b)/(1+b); A=math.log(math.atanh(x))-P*P*v0*SA(b); best=(-1e9,)
    for M in sorted(set([1,2,3,4,5,6,8]+[max(1,int(round(r*math.sqrt(b)))) for r in (1,1.5,2,3,4)]+[int(b)+1,int(P*b)+1])):
        for g in np.geomspace(.002,.3,16):
            for K in np.geomspace(1e-7,.2,40):
                r=sB(b,M,g,K)
                if r and r[0]>best[0]: best=(r[0],M,g,K,r[1]-b)
    cl=math.log(.003)-1.5*math.log(1+b)-(1+P*P*v0-P*P/12)*b
    print(b,"lnA %.3f lnB %.3f"%(A,best[0]),"A %.3e B %.3e"%(math.exp(A),math.exp(best[0])),"M %d g %.3g K %.3g del %.3f"%best[1:],"closedB %.3f"%cl, "exp: %.3f %.3f"%(-A/b,-best[0]/b))
E
timeout 100 python3 -I test/opt.py

description:
Optimise the parameters of the sharper bound
````

### TOOL RESULT  2026-12-31T09:03:16

````
0.25 lnA -1.491 lnB -2.912 A 2.251e-01 B 5.439e-02 M 1 g 0.0289 K 0.0655 del 0.116 closedB -6.812 exp: 5.965 11.647
0.5 lnA -2.752 lnB -4.288 A 6.381e-02 B 1.374e-02 M 2 g 0.0289 K 0.0655 del 0.217 closedB -7.753 exp: 5.504 8.575
1 lnA -5.209 lnB -6.572 A 5.467e-03 B 1.399e-03 M 4 g 0.0404 K 0.0452 del 0.397 closedB -9.521 exp: 5.209 6.572
1.5 lnA -7.661 lnB -8.546 A 4.706e-04 B 1.944e-04 M 6 g 0.0404 K 0.0215 del 0.361 closedB -11.191 exp: 5.108 5.697
2 lnA -10.088 lnB -10.342 A 4.158e-05 B 3.226e-05 M 7 g 0.0289 K 0.0148 del 0.360 closedB -12.801 exp: 5.044 5.171
3 lnA -14.869 lnB -13.675 A 3.486e-07 B 1.150e-06 M 10 g 0.0289 K 0.0102 del 0.471 closedB -15.904 exp: 4.956 4.558
4 lnA -19.587 lnB -16.815 A 3.116e-09 B 4.980e-08 M 13 g 0.0289 K 0.00485 del 0.430 closedB -18.911 exp: 4.897 4.204
6 lnA -28.912 lnB -22.815 A 2.778e-13 B 1.235e-10 M 19 g 0.0289 K 0.0023 del 0.462 closedB -24.759 exp: 4.819 3.803
8 lnA -38.152 lnB -27.804 A 2.696e-17 B 8.409e-13 M 26 g 0.0148 K 0.0452 del 0.797 closedB -30.480 exp: 4.769 3.476
12 lnA -56.497 lnB -37.905 A 2.908e-25 B 3.451e-17 M 38 g 0.0289 K 0.0311 del 0.483 closedB -41.719 exp: 4.708 3.159
16 lnA -74.743 lnB -48.527 A 3.464e-33 B 8.411e-22 M 51 g 0.0207 K 0.0311 del 0.290 closedB -52.809 exp: 4.671 3.033
32 lnA -147.316 lnB -91.583 A 1.051e-64 B 1.683e-40 M 101 g 0.0207 K 0.0215 del 0.208 closedB -96.554 exp: 4.604 2.862
64 lnA -291.813 lnB -177.532 A 1.850e-127 B 7.925e-78 M 202 g 0.0207 K 0.0148 del 0.177 closedB -183.072 exp: 4.560 2.774
````

## ASSISTANT  2026-12-31T09:03:23

The optimiser has a bug: at large b the self-consistent step for S doesn't converge, so the listed B values there aren't valid. I'm fixing the weights in advance and evaluating the bound exactly.

### TOOL CALL Bash  2026-12-31T09:03:25

````
command:
cd /WORK/PC-8100228; python3 - <<'E'
s=open('test/opt.py').read()
a=s.index("    S=b; \n"); e=s.index("def SA(b)")
s=s[:a]+'''    E=b*(sn-P*P/3*s*(1-s)); w=np.exp(E-E.max()); w/=w.sum(); d=ev(w)
    if d is None: return None
    S=b+d; lm=2*b*sn-2*P*P*S/3*s*(1-s)+2*P*P*v0*S+P*P*S/(6*M*M)-np.log(K*w)   # log 1/(kappa m^2 m^2)
    lI=lm.max()+math.log(np.exp(lm-lm.max()).sum())
    return math.log(4)+.5*(math.log(g)-lI),S
'''+s[e:]
open('test/opt.py','w').write(s)
E
timeout 110 python3 -I test/opt.py

description:
Rerun the corrected parameter optimisation
````

### TOOL RESULT  2026-12-31T09:03:28

````
0.25 lnA -1.491 lnB -2.912 A 2.251e-01 B 5.439e-02 M 1 g 0.0289 K 0.0655 del 0.116 closedB -6.812 exp: 5.965 11.647
0.5 lnA -2.752 lnB -4.288 A 6.381e-02 B 1.374e-02 M 2 g 0.0289 K 0.0655 del 0.217 closedB -7.753 exp: 5.504 8.575
1 lnA -5.209 lnB -6.597 A 5.467e-03 B 1.364e-03 M 4 g 0.0404 K 0.0452 del 0.408 closedB -9.521 exp: 5.209 6.597
1.5 lnA -7.661 lnB -8.568 A 4.706e-04 B 1.900e-04 M 6 g 0.0404 K 0.0215 del 0.370 closedB -11.191 exp: 5.108 5.712
2 lnA -10.088 lnB -10.366 A 4.158e-05 B 3.149e-05 M 7 g 0.0289 K 0.0148 del 0.370 closedB -12.801 exp: 5.044 5.183
3 lnA -14.869 lnB -13.706 A 3.486e-07 B 1.116e-06 M 10 g 0.0289 K 0.00703 del 0.388 closedB -15.904 exp: 4.956 4.569
4 lnA -19.587 lnB -16.848 A 3.116e-09 B 4.821e-08 M 13 g 0.0289 K 0.00485 del 0.444 closedB -18.911 exp: 4.897 4.212
6 lnA -28.912 lnB -22.848 A 2.778e-13 B 1.194e-10 M 19 g 0.0289 K 0.0023 del 0.477 closedB -24.759 exp: 4.819 3.808
8 lnA -38.152 lnB -28.638 A 2.696e-17 B 3.653e-13 M 26 g 0.0289 K 0.00109 del 0.424 closedB -30.480 exp: 4.769 3.580
12 lnA -56.497 lnB -39.935 A 2.908e-25 B 4.535e-18 M 38 g 0.0289 K 0.00052 del 0.472 closedB -41.719 exp: 4.708 3.328
16 lnA -74.743 lnB -51.044 A 3.464e-33 B 6.791e-23 M 51 g 0.0289 K 0.000247 del 0.438 closedB -52.809 exp: 4.671 3.190
32 lnA -147.316 lnB -94.798 A 1.051e-64 B 6.760e-42 M 101 g 0.0289 K 5.58e-05 del 0.444 closedB -96.554 exp: 4.604 2.962
64 lnA -291.813 lnB -181.319 A 1.850e-127 B 1.795e-79 M 202 g 0.0289 K 1.83e-05 del 0.536 closedB -183.072 exp: 4.560 2.833
````

### TOOL CALL Bash  2026-12-31T09:03:44

````
command:
cd /WORK/PC-8100228; sed -n 125,175p dl/cao/t.txt | sed 's/  */ /g' | cut -c1-230; grep -n "CNS25\]" dl/cao/t.txt | tail -2; grep -n -A3 "^ *\[CNS25" dl/cao/t.txt | cut -c1-250

description:
Read the coupling range in the cited paper
````

### TOOL RESULT  2026-12-31T09:03:44

````
1.6] at present exhibits poor dependence on the parameter N. That is, the analog of the constant
 C2,d (which governs the rate of area law decay) from Theorem 1.2 actually decays with N in [CNS25,
 Theorem 1.6] (see the footnote on [CNS25, Page 6], which is related to [SZZ23, Remark 4.12]). On
 the other hand, the constant C in Theorem 1.2 does not decay with N. Thus, in the regime
 2,d
 β ď β pdq of the current paper, the upper bound of Theorem 1.2 is better than the corresponding
 0
 upper bound of [CNS25, Theorem 1.6].
 (5) Weexpectthat our proof approach should work for various other groups such as SUpNq, and perhaps
 even SOpNq, after various minor adjustments. In this paper, we focus on the most concrete case of
 UpNq, where the master loop equation (to be discussed soon) is the simplest.
 In order to prove Theorem 1.2, we introduce new techniques for analyzing lattice Yang–Mills theory. In
 particular, we develop a way of analyzing the finite-N Master loop equation, which is a recursive equation
 satisfied by Wilson string expectations. In the past, this equation has only been understood in the large
 N-limit, see [Cha19a, Jaf16, CJ16]. In this limit, the solution to the equation may be expressed as an
 absolutely convergent expansion (essentially by Picard iteration), while at finite N, the same does not hold,
 which forms an immediate barrier to understanding the finite-N equation.
 To circumvent this issue, we compare the lattice Yang-Mills theory to a “truncated model” for which
 solutions to the “truncated Master loop equation” may indeed be expressed as a convergent expansion. We
 then extend this argument back to the original model, by essentially showing that the truncated model very
 well approximates the original model. We sketch the argument in more detail in the paragraphs following
 the next two remarks.
 As discussed more thoroughly in Remark 1.8, one can interpret our approach as implementing a “surface
 exploration process” for the surfaces constructed in [CPS23]. In particular, our argument can be thought
 of as analyzing lattice Yang–Mills theory via a geometric representation for its correlation functions (i.e.
 Wilson string expectations). For more discussion on this general approach towards understanding statistical
 4 SKYCAO,RONNISSIM,ANDSCOTTSHEFFIELD
 mechanical models, see [BCS25, Section 1.1]. We hope that our approach can be further developed, for
 instance to handle the future directions discussed in Remark 1.4.
 Remark 1.4 (Future directions). It would be natural to try to extend Theorem 1.2 to the case where β is
 allowed to depend linearly in N, e.g. β „ c N, where c is a small dimensional constant. In other words,
 d d
 the natural next step is to further develop the approach of the present paper to reprove the main result of
 [CNS25]. This is the regime of the large-N limit, in that upon sending N to infinity, we obtain the limiting
 theory described in [Cha19a, Jaf16, BCS24]. While much is known about the limiting N Ñ 8 theory,
 comparatively less is known about more quantitative questions related to rates of convergence to the limit.
 We remark that while the result [CNS25] covers the regime β „ cdN, at present it does not imply such
 quantitative statements, due the poor dependence on N of certain constants, which was discussed in item 4
 in Remark 1.3 (in principle it may be possible to refine the arguments of [SZZ23, CNS25] to obtain such
 quantitative statements, but so far this has not yet been done).
 If we are able to extend the approach of the current paper to the linear regime β „ cdN, then we expect
 that by necessity, we will be able to obtain quantitative estimates on rates of convergence. In order to obtain
 the extension, it appears that new ideas are needed even for the truncated model. If one wants to still
 perform some type of contraction mapping argument, then the main question is in finding an ansatz for the
 norm appearin
[... 2598 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-31T09:03:45

````
query:
Cao Nissim Sheffield "Dynamical approach to area law for lattice Yang-Mills" U(N) beta 't Hooft regime area law theorem

mode:
standard
````

### TOOL RESULT  2026-12-31T09:03:51

````
Web search results for query: "Cao Nissim Sheffield "Dynamical approach to area law for lattice Yang-Mills" U(N) beta 't Hooft regime area law theorem"

Links: [{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2505.16585"},{"title":"Surface sums in two-dimensional large-$N$ lattice Yang--Mills: Cancellations and explicit computations for general loops","url":"https://arxiv.org/pdf/2508.13827"},{"title":"Makeenko-Migdal equations for lattice Yang-Mills-Higgs","url":"https://arxiv.org/pdf/2512.00570"},{"title":"api.emergentmind.com","url":"https://api.emergentmind.com/papers/2509.04688"},{"title":"www.emergentmind.com","url":"https://www.emergentmind.com/papers/2509.04688"},{"title":"Makeenko-Migdal equations for 2D Yang-Mills: from lattice to continuum","url":"https://arxiv.org/pdf/2412.15422"},{"title":"Construction of the 2D non-Abelian Yang-Mills-Higgs measure via stochastic quantisation","url":"https://arxiv.org/pdf/2611.03640"},{"title":"Lattice study of area law for double-winding Wilson loops","url":"https://arxiv.org/pdf/1712.03034"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2006.16229v3"},{"title":"Entanglement entropy and the large $N$ expansion of two-dimensional Yang-Mills theory","url":"https://arxiv.org/pdf/1911.09302"}]

The search turned up the paper's abstract and citing references, but not its full theorem statement, so I can't confirm the exact U(N) 't Hooft-regime conditions.

- **The paper:** Cao, Nissim, and Sheffield, "Dynamical approach to area law for lattice Yang-Mills," arXiv:2509.04688, posted September 2025 in math.PR, math-ph, and math.MP. One listing describes it as a short note that applies the dynamical approach of Shen, Zhu, and Zhu (SZZ23) to prove Wilson's area law in the 't Hooft regime of parameters. [emergentmind.com abstract listing]
- **Main mechanism:** A summary of the paper says its central step is verifying a mass gap condition from Dimock and Fröhlich (DF80), from which the area law follows directly. [api.emergentmind.com]
- **Related U(N) work:** A separate paper by the same authors, "Expanded regimes of area law for lattice Yang–Mills theories" (arXiv:2505.16585), extends the parameter regimes where area law is proven for pure U(N) lattice Yang–Mills, especially for large N. It improves on a classical Osterwalder–Seiler result. [arxiv.org/pdf/2505.16585]
- **Context:** Other sources cite the 2509.04688 paper as a reference. Its exact U(N) and 't Hooft-scaling hypotheses would need to be checked in the full text at arxiv.org/abs/2509.04688.


````

### TOOL CALL Bash  2026-12-31T09:06:53

````
command:
cd /WORK/PC-8100228; cat > out/proof.md <<'E'
# An explicit string tension for three-dimensional U(1) lattice gauge theory at every coupling

## 0. Setting and results

**Model.** A free box $B$ is a product of three intervals with integer ends in $\mathbb Z^3$ (a side may have length 0). Each link $l$ carries an angle $\theta_l$. The weight is $\prod_p \exp(b\cos\theta_p)$ with $b>0$, each plaquette counted once, times the uniform measure of the angles. $C$ is the boundary of a rectangle with integer sides $R,T\ge1$ in a coordinate plane, inside $B$. We write $W=\langle\cos\theta_C\rangle_{B,b}$. $I_n=I_{|n|}(b)$ is the modified Bessel function. $v(0)$ is the value at the origin of the Green function of $-\Delta=6-(\text{sum over the 6 neighbours})$ on $\mathbb Z^3$. It is half of the third Watson integral, $v(0)=\frac{\sqrt6}{192\pi^3}\Gamma(\frac1{24})\Gamma(\frac5{24})\Gamma(\frac7{24})\Gamma(\frac{11}{24})=0.2527310\ldots$. Only the upper bound $v(0)\le0.252732$ is used, and `verify.py` proves it from the heat kernel.

**Theorem 1.** For every $b>0$, every free box and all $R,T\ge1$,
$$0\le W\le \exp(-\sigma_1(b)RT),\qquad \sigma_1(b)=\operatorname{artanh}\Big(\frac{e^{-2b}}{1+b}\Big)e^{-\pi^2v(0)S(b)}\ \ge\ \frac{0.73}{1+b}\,e^{-(2+\pi^2v(0))b},$$
where $S(b)=\sup_\theta\{-\partial_\theta^2\log(e^{b\cos\theta}-t e^{-b\cos\theta})\}$, $t=\tanh(\frac12\operatorname{artanh}\frac{e^{-2b}}{1+b})$. Here $2+\pi^2v(0)<4.4944$.

**Theorem 2 (better exponent).** For every $b>0$, every free box and all $R,T\ge1$,
$$W\le\exp(-\sigma_2(b)RT),\qquad \sigma_2(b)=0.003\,(1+b)^{-3/2}\,e^{-\lambda b},\qquad \lambda=1-\frac{\pi^2}{12}+\pi^2v(0)<2.6720 .$$
A formula with free parameters that is better at finite $b$ is (5.6).

**Corollary 3.** Let $G$ be a closed subgroup of $U(n)$ that contains all scalars $e^{i\alpha}$, with weight $\exp(\beta'\sum_p\mathrm{Re\,Tr}\,U_p)$. Then $|\langle\frac1n\mathrm{Tr}\,U_C\rangle|\le\exp(-\max(\sigma_1,\sigma_2)(n\beta')\,RT)$ in every free box.

**Theorem 4 (other direction).** Let $W_\infty(r,r)$ be the limit of the loop over growing free boxes (it exists by Lemma 9) and $\sigma(b)=\limsup_{r\to\infty}-r^{-2}\log W_\infty(r,r)$. Then
$$0.3215\le\liminf_{b\to\infty}\frac{-\log\sigma(b)}{b}\le\limsup_{b\to\infty}\frac{-\log\sigma(b)}{b}\le\lambda<2.6720 .$$

There is no perimeter factor and no least size in Theorems 1 and 2. In the notation of the question $c=0$ and $R_1(b)=1$. Theorems 1 and 2 hold with the same proof for the boundary of any finite set $Q$ of plaquettes in one coordinate plane, with $RT$ replaced by $|Q|$, and for $\langle\cos k\theta_C\rangle$ with odd $k$ (put $J=k$ on $Q$ below).

## 1. Heights

The Fourier series $e^{b\cos\theta}=\sum_nI_ne^{in\theta}$ and the integration over the links give
$$W=Z_C/Z_0,\qquad Z_0=\sum_h\prod_eI_{(dh)_e},\qquad Z_C=\sum_h\prod_eI_{(dh)_e+J_e}.$$
The sum is over $h:\{\text{unit cubes of }B\}\to\mathbb Z$, with $h=0$ outside $B$. Proof: integration over the links leaves the integer 2-chains $n$ on plaquettes with $\partial n=0$ (for $Z_0$) or $\partial n=C$ (for $Z_C$, after a choice of orientation, which does not matter since $W$ is even). A box has no second homology, so a 2-cycle is the boundary of a 3-chain $h$, and $h$ is unique because a 3-cycle in a box is 0. A plaquette $p$ is a dual bond $e=(x,y)$ between two cubes, or between a cube and the outside, or it has both ends outside (if $B$ is flat there). $(dh)_e=h_y-h_x$. $J$ is 1 on the plaquettes $Q$ of the rectangle, oriented along the third axis, which we call up, and 0 elsewhere. All sums converge absolutely, also with polynomial factors, since $0<I_n\le(b/2)^{|n|}e^{b^2/4}/|n|!$.

More general bond weights $w(n)>0$, even in $n$ and with $w(n)\le \mathrm{const}\cdot I_n$, will be used. $\langle\cdot\rangle_0$ and $\langle\cdot\rangle_C$ are the averages without and with $J$. In the second case $n_e=(dh)_e+J_e$.

## 2. Two copies

**The bond kernel.** For integers $A,D$ of equal parity put $M(A,D)=I_{(A-D)/2}I_{(A+D)/2}$. With $a=p-q$, $a'=p+q$ and $\cos a+\cos a'=2\cos p\cos q$, averaging over the torus gives
$$M(A,D)=\sum_{k\ge0}a_kc_k(A)c_k(D),\quad a_k=\frac{(2b)^k}{k!},\quad c_k(A)=\frac1{2\pi}\int_0^{2\pi}\cos^kp\,\cos(Ap)\,dp. \tag{2.1}$$
(The map $(p,q)\mapsto(a,a')$ of the torus onto itself preserves the uniform measure. The integrand $e^{2b\cos p\cos q}\cos(Ap+Dq)$ is a function of $(a,a')$ because $A\equiv D$. The terms with $\sin$ vanish by symmetry.) So $M$ is a positive kernel on even integers and on odd integers.

We call a bond weight $w$ *admissible* if $M_w(A,D)=w(\frac{A-D}2)w(\frac{A+D}2)$ is a positive kernel on the even integers and on the odd integers, that is $\sum F(A)F(D)M_w(A,D)\ge0$ for finitely supported real $F$ on one parity class.

**The form.** Let $h$ be a configuration without $J$ and $h'$ one with $J$. Put $n=dh$, $n'=dh'+J$, $u=h+h'$, $v=h'-h$. Then
$$A:=n+n'=du+J,\qquad D:=n'-n=dv+J .$$
The sheet enters $A$ and $D$ in the same way. The map $(h,h')\mapsto(u,v)$ is a bijection onto the pairs with $u_x\equiv v_x$ mod 2 for each cube. For real functions $F,G$ of polynomial growth put
$$\mathcal B(F,G)=\frac1{Z_0Z_C}\sum_{(u,v)}F(u)G(v)\prod_ew(n_e)w(n'_e)=\langle F(h+h')\,G(h'-h)\rangle ,$$
the average over independent copies, $h$ without and $h'$ with the sheet.

**Lemma 1.** If the bond weights are admissible, $\mathcal B$ is a symmetric positive semidefinite form. Hence $|\mathcal B(F,G)|\le\|F\|\,\|G\|$ with $\|F\|^2=\mathcal B(F,F)$. The same holds with $J=0$ in both copies.

*Proof.* Fix the parity class $\epsilon\in\{0,1\}^{\text{cubes}}$ of $u$ and $v$. On this class $A_e(u)\equiv A_e(v)$ mod 2, and the weight is $\prod_eM_w(A_e(u),A_e(v))$, because $D_e=A_e(v)$ as a function of $v$. Each factor is the pull-back of a positive kernel, so it is a positive kernel in $(u,v)$. A product of positive kernels is positive (Schur). So the sum over $u,v$ in the class with $F$ cut off to a finite set is nonnegative. Let the cut-off go to infinity (absolute convergence) and add the classes. Symmetry holds because $M_w(A,D)=M_w(D,A)$. $\square$

**Characters.** For a real vector $\xi$ on bonds put $X_\xi=\sum_e\xi_en_e$ and $s_\xi(u)=\sin(\frac12\sum_e\xi_eA_e)$. Put $N(\xi)=\langle\cos X_\xi\rangle_0-\langle\cos X_\xi\rangle_C$.

**Lemma 2.** Let the weights be admissible. For all real $\xi,\eta$:

(a) $N(\xi)=2\|s_\xi\|^2\ge0$, and $\langle n_e^2\rangle_C-\langle n_e^2\rangle_0=\|A_e\|^2\ge0$.

(b) $\langle\cos X_\xi\cos X_\eta\rangle_0\ge\langle\cos X_\xi\rangle_0\langle\cos X_\eta\rangle_0$.

(c) $\big|\langle\cos X_\xi\rangle_C\langle\cos X_\eta\rangle_0-\langle\cos X_\xi\rangle_0\langle\cos X_\eta\rangle_C\big|\le\sqrt{N(\xi+\eta)\,N(\xi-\eta)}$.

*Proof.* Write $X,Y$ for the characters of $\xi,\eta$ in the first copy and $X',Y'$ in the second one. $X+X'=\sum\xi_eA_e$ and $X'-X=\sum\xi_eD_e$.
(a) $\cos X-\cos X'=2\sin\frac{X+X'}2\sin\frac{X'-X}2=2s_\xi(u)s_\xi(v)$. Also $n'^2-n^2=AD$.
(b) Take $J=0$ in both copies. The difference of the two sides is $\frac12\langle(\cos X-\cos X')(\cos Y-\cos Y')\rangle=2\mathcal B(s_\xi s_\eta,s_\xi s_\eta)\ge0$.
(c) $\cos X\cos Y'-\cos X'\cos Y=\frac12[\cos(X+Y')-\cos(X'+Y)]+\frac12[\cos(X-Y')-\cos(X'-Y)]$. The first bracket is $2\sin(\frac12\sum(\xi+\eta)A)\sin(\frac12\sum(\xi-\eta)D)$ and the second one is $2\sin(\frac12\sum(\xi-\eta)A)\sin(\frac12\sum(\xi+\eta)D)$. The average is $2\mathcal B(s_{\xi+\eta},s_{\xi-\eta})$ by symmetry. Now use Lemma 1 and (a). $\square$

For one bond $e$ and an angle $\alpha$ write $N_e(\alpha)=\langle\cos\alpha n_e\rangle_0-\langle\cos\alpha n_e\rangle_C$.

## 3. The chain of half charges along a column

Fix a column of cubes through a plaquette of $Q$: $x_0$ (outside, below), $x_1,\dots,x_m$ (cubes), $x_{m+1}$ (outside, above), with vertical bonds $e_j=(x_j,x_{j+1})$, $j=0,\dots,m$. ($m=0$ is possible.) Let $M\ge1$ be an integer. For $0\le k\le M$ put
$$X_{j,k}=\pi\sum_{i<j}n_{e_i}+\pi\tfrac kM\,n_{e_j},\qquad m_{j,k}=\langle\cos X_{j,k}\rangle_0,\qquad r_{j,k}=\langle\cos X_{j,k}\rangle_C/m_{j,k}.$$
We assume $m_{j,k}>0$, which is shown in Sections 4 and 5. Then $X_{j,M}=X_{j+1,0}$. At the start $X_{0,0}=0$ and $r=1$. At the end $X_{m,M}=\pi\sum_in_{e_i}$, which is 0 without the sheet and $\pi$ (or $\pi k$ with odd $k$) with it, because the heights vanish outside. So $r=-1$ there.

Two neighbours in the chain have the sum $X_{j,k-1}+X_{j,k}=2\pi(\text{integer})+2\pi\bar s_kn_{e_j}$, $\bar s_k=(k-\frac12)/M$, and the difference $\pi n_{e_j}/M$. So Lemma 2(c), divided by $m_{j,k-1}m_{j,k}$, gives
$$|r_{j,k}-r_{j,k-1}|\le\frac{\sqrt{N_{e_j}(2\pi\bar s_k)\,N_{e_j}(\pi/M)}}{m_{j,k-1}\,m_{j,k}},\qquad\text{and}\qquad 2\le\sum_{j,k}|r_{j,k}-r_{j,k-1}| . \tag{3.1}$$

## 4. Proof of Theorem 1

**Lemma 3 (range of negative parity coupling).** Let $\tanh2K_0=e^{-2b}/(1+b)$, $K_0>0$. Then $w_K(n)=I_ne^{K(-1)^n}$ is admissible for $-K_0\le K\le0$.

*Proof.* If $A,D$ are odd, $n=\frac{A-D}2$ and $n'=\frac{A+D}2$ have different parity and the extra factor is 1. If $A,D$ are even, $(-1)^n=(-1)^{n'}=X_AX_D$ with $X_A=(-1)^{A/2}$, and the factor is $\cosh2K+X_AX_D\sinh2K$. So we need $M-\tau XMX\ge0$ on even integers for $\tau=\tanh2|K|\le\tanh2K_0$. Only even $k$ count in (2.1). Write $k=2i$, $\alpha_i=(2b)^{2i}/(2i)!$. For finitely supported $F$ on even integers let $f_i=\sum_AF(A)c_{2i}(A)$. The shift $p\to p+\pi/2$ gives $(-1)^{A/2}c_{2i}(A)=\frac1{2\pi}\int\sin^{2i}p\,\cos(Ap)\,dp$. Expand $\sin^{2i}p=(1-\cos^2p)^i$. So $F$ replaced by $XF$ gives $f_k\to\sum_i(-1)^i\binom kif_i$, and with $g_i=\sqrt{\alpha_i}f_i$
$$\sum XFMXF=\sum_{i,j}\mathcal N_{ij}g_ig_j,\qquad \mathcal N_{ij}=(-1)^{i+j}\frac{\sum_k\alpha_k\binom ki\binom kj}{\sqrt{\alpha_i\alpha_j}},\qquad \sum FMF=\sum_ig_i^2 .$$
Here $g\in\ell^2$ since $f_i$ is bounded. The Schur test with $\omega_j=\sqrt{\alpha_j}\,j!\,b^{-j}$ bounds the norm of $\mathcal N$ on $\ell^2$: a symmetric matrix with $\sum_j|\mathcal N_{ij}|\omega_j\le\Lambda\omega_i$, $\omega>0$, has norm at most $\Lambda$ (this holds for finite sections and passes to the limit). First $\sum_{j\le k}\binom kjj!\,b^{-j}=k!\,b^{-k}\sum_{m\le k}b^m/m!\le k!\,b^{-k}e^b$. Then
$$\frac{\sum_j|\mathcal N_{ij}|\omega_j}{\omega_i}\le e^b\sum_{m\ge0}\frac{\alpha_{i+m}\binom{i+m}i(i+m)!\,b^{-m}}{\alpha_i\,i!}=e^b\sum_{m\ge0}\prod_{l=1}^m\frac{2b(i+l)}{l(2i+2l-1)} .$$
Each factor decreases in $i$. At $i=0$ the sum is $\sum_m(2b)^m/(2m-1)!!=1+\sqrt{\pi b}\,e^b\operatorname{erf}\sqrt b$. So $\|\mathcal N\|\le e^b(1+\sqrt{\pi b}e^b\operatorname{erf}\sqrt b)$. This is at most $(1+b)e^{2b}$: the function $f(b)=1+b-e^{-b}-\sqrt{\pi b}\operatorname{erf}\sqrt b$ has $f(0)=0$ and $f'(b)=1-\frac{\sqrt\pi}{2\sqrt b}\operatorname{erf}\sqrt b\ge0$, since $\operatorname{erf}z\le2z/\sqrt\pi$. So $\tau\|\mathcal N\|\le1$. $\square$

**Lemma 4 (parity mean).** For the weight $w_{-K_0}$ and every cube $x$, $\langle(-1)^{h_x}\rangle_0\ge\exp(-\frac12\pi^2v(0)S(b))$.

*Proof.* This is the case $s=0$ of Lemma 7 below with $f(\theta)=\sum_nw_{-K_0}(n)e^{in\theta}=\cosh K_0\,e^{b\cos\theta}-\sinh K_0\,e^{-b\cos\theta}$. This $f$ is positive, because $\tanh K_0<\tanh2K_0<e^{-2b}$. $\square$

*Proof of Theorem 1.* Let $\Phi(K)=-\log(Z_C/Z_0)$ for the weight $w_K$. At $K=-K_0$ the function $f$ is positive, so $Z_C$, the integral of $\cos\theta_C\prod f(\theta_p)$, is at most $Z_0$, and $\Phi(-K_0)\ge0$. $Z_C>0$ since all bond weights are positive. This also gives $W\ge0$. Differentiation under the absolutely convergent sums gives $\Phi'(K)=\sum_eN_e(\pi)$, and all terms are $\ge0$ by Lemma 2(a). Take (3.1) with $M=1$. Then $\bar s_1=\frac12$ and both $N$'s are $N_e(\pi)$. The numbers $m_{j,k}$ are means $\langle(-1)^{h_x}\rangle_0$ or 1. By Lemma 2(b) they do not decrease in $K$, because their derivative is $\sum_e(\langle(-1)^{h_x}\cos\pi n_e\rangle_0-\langle(-1)^{h_x}\rangle_0\langle\cos\pi n_e\rangle_0)$. So they are at least $\mu=\exp(-\frac12\pi^2v(0)S(b))$, and $2\le\mu^{-2}\sum_jN_{e_j}(\pi)$ for each of the $RT$ columns. Hence $\Phi'\ge2\mu^2RT$ on $[-K_0,0]$ and $\Phi(0)\ge2K_0\mu^2RT$. This is the bound with $\sigma_1$.

For the closed form we use $\operatorname{artanh}x\ge x$, Lemma 5 and $e^{-\pi^2v(0)/8}\ge0.73$. $\square$

**Lemma 5.** $S(b)\le b+\frac18$ for all $b>0$.

*Proof.* Put $c=\cos\theta$, $z=bc+z_0$, $e^{-2z_0}=t$. Differentiation gives, with $y=te^{-2bc}=e^{-2z}$,
$$-\partial_\theta^2\log f=bc\,\coth z+b^2(1-c^2)/\sinh^2z .$$
With $x=e^{-2b}/(1+b)=\tanh2K_0$ and $t=\tanh K_0$ we have $\tanh z_0=\frac{1-t}{1+t}=e^{-2K_0}=\sqrt{(1-x)/(1+x)}$.

*Case $b\le0.01$.* $1/x\ge1+3b$, so $\tanh z_0\ge\sqrt{(1-x)/2}\ge\sqrt{1.5b/(1+3b)}\ge1.206\sqrt b$, and $z\ge z_0-b\ge1.206\sqrt b-0.1\sqrt b=1.106\sqrt b$. With $\coth z\le1+1/z$ and $\sinh z\ge z$ the expression is at most $b+\sqrt b/1.106+b/1.106^2\le b+0.0905+0.0082$.

*Case $b\ge4$.* $x\le e^{-8}/5$ and $t=x/(1+\sqrt{1-x^2})\le0.5001x$. If $c\ge0$ then $y\le t\le x$, so $\coth z=1+\frac{2y}{1-y}\le1+2.01x$, and $1/\sinh^2z=4y/(1-y)^2\le4.01x$. The excess over $b$ is at most $2.01bx+4.01b^2x\le(2.01+4.01b)e^{-2b}\le0.0061$. If $c<0$ put $\eta=1+c$. Then $y\le0.5001e^{-2b\eta}/(1+b)\le0.1001$, so $z>0$ and the first term is $\le0$. With $1-c^2\le2\eta$ and $\eta e^{-2b\eta}\le1/(2eb)$ the second term is at most $\frac{4b^2\cdot0.5001\cdot2}{(1+b)(0.8999)^2}\cdot\frac1{2eb}\le0.91\frac b{1+b}<b$.

*Case $0.01\le b\le4$.* `verify.py` covers the rectangle $(b,c)\in[0.01,4]\times[-1,1]$ by small rectangles and bounds the expression on each by interval arithmetic with outward rounding (Claim 1). $\square$

## 5. Proof of Theorem 2

The loss $e^{-2b}$ in Theorem 1 comes from moving the half charge from $x$ to $y$ in one step. Now it moves in $M$ small steps, and Cauchy-Schwarz in Lemma 2(c) replaces $e^{-2b}$ by its square root.

**Lemma 6 (multiplication by a cosine).** Let $0\le\beta\le\pi/2$ and $C_\beta=e^{2b\sin\beta}\big(1+(1+2\sqrt{2b})\sin\beta\big)$. For finitely supported real $F$ on one parity class,
$$\sum_{A,D}F(A)\cos(\beta A)\,F(D)\cos(\beta D)\,M(A,D)\le C_\beta\sum_{A,D}F(A)F(D)M(A,D).$$

*Proof.* Let $\mu_k=\sum_AF(A)c_k(A)$. The right sum is $\sum_ka_k\mu_k^2$. Since $A$ is an integer, a shift of $p$ gives
$$\cos(\beta A)c_k(A)=\frac1{2\pi}\int\cos(Ap)\,\tfrac12[\cos^k(p+\beta)+\cos^k(p-\beta)]\,dp .$$
The bracket with the factor $\frac12$ is a polynomial in $\cos p$, say $\sum_lT_{kl}\cos^lp$. So the left sum is $\sum_ka_k(\sum_lT_{kl}\mu_l)^2$. It is at most $\|R\|^2\sum_la_l\mu_l^2$ with $R_{kl}=\sqrt{a_k/a_l}\,T_{kl}$.

Let $\mathcal F$ be the Hilbert space of entire functions with $\|f\|^2=\frac{2b}\pi\int_{\mathbb C}|f(z)|^2e^{-2b|z|^2}d^2z$. The functions $\sqrt{a_k}z^k$ are an orthonormal basis, and $|f(z)|^2\le e^{2b|z|^2}\|f\|^2$. Define $T$ on polynomials by $(Tf)(\cos\zeta)=\frac12[f(\cos(\zeta+\beta))+f(\cos(\zeta-\beta))]$. Then $T\sqrt{a_k}z^k=\sum_lR_{kl}\sqrt{a_l}z^l$, so $\|R\|$ is the norm of $T$, and we show $\|Tf\|^2\le C_\beta\|f\|^2$ for polynomials.

Write $\zeta=p+iy$. The map $\zeta\mapsto\cos\zeta$ is a bijection of $\{-\pi<p\le\pi,\ y>0\}$ onto $\mathbb C\setminus[-1,1]$, with $|\cos\zeta|^2=\cos^2p+\sinh^2y$ and $d^2z=|\sin\zeta|^2dp\,dy$, $|\sin\zeta|^2=\sin^2p+\sinh^2y=|1-z^2|$. Use $|Tf|^2\le\frac12\sum_\pm|f(\cos(\zeta\pm\beta))|^2$ and shift $p$ by $\mp\beta$ in each term. This gives
$$\|Tf\|^2\le\frac{2b}\pi\int|f(\cos\zeta)|^2\,\tfrac12\sum_\pm e^{-2b(\cos^2(p\mp\beta)+\sinh^2y)}\big(\sin^2(p\mp\beta)+\sinh^2y\big)dp\,dy .$$
Now $\cos^2(p\mp\beta)-\cos^2p=\sin^2p-\sin^2(p\mp\beta)=\pm\sin(2p\mp\beta)\sin\beta$ has absolute value at most $\sin\beta$. So
$$\|Tf\|^2\le e^{2b\sin\beta}\Big(\|f\|^2+\sin\beta\cdot\frac{2b}\pi\int_{\mathbb C}|f(z)|^2e^{-2b|z|^2}\frac{d^2z}{|1-z^2|}\Big).$$
Let $0<r<1$. Where $|1-z^2|\ge r$ the last integral with its prefactor is at most $\|f\|^2/r$. Where $|1-z^2|<r$ use $|f|^2e^{-2b|z|^2}\le\|f\|^2$ and the variable $w=1-z^2$, $d^2w=4|z|^2d^2z$, $|z|^2\ge1-r$, with two preimages: $\int_{|1-z^2|<r}\frac{d^2z}{|1-z^2|}\le\frac2{4(1-r)}\int_{|w|<r}\frac{d^2w}{|w|}=\frac{\pi r}{1-r}$. With $r=1/(1+\sqrt{2b})$ the sum of the two parts is $\frac1r+\frac{2br}{1-r}=1+2\sqrt{2b}$ times $\|f\|^2$. $\square$

**Perturbed weights.** Let $M\ge1$, $\gamma>0$, $\kappa_1,\dots,\kappa_M>0$ and
$$V(n)=\gamma\cos\frac{\pi n}M+\sum_{k=1}^M\kappa_k\cos(2\pi\bar s_kn),\qquad w_\lambda(n)=I_ne^{-(1-\lambda)V(n)},\quad0\le\lambda\le1 .$$
Write $\varsigma=\sin\frac\pi{2M}$, $\varsigma_k=\sin\pi\bar s_k$. Put
$$\vartheta=2\gamma C(\varsigma)+2\sum_k\kappa_kC(\varsigma_k),\quad C(q)=e^{2bq}(1+(1+2\sqrt{2b})q),\qquad \tau_i=\gamma(2b\varsigma)^ie^{2b\varsigma}+\sum_k\kappa_k(2b\varsigma_k)^ie^{2b\varsigma_k}.$$
Assume $\sinh\vartheta\le1$. Note $\tau_0\le\vartheta/2$.

*(i) $w_\lambda$ is admissible.* With $n,n'=\frac{A\mp D}2$ we have $\cos\alpha n+\cos\alpha n'=2\cos\frac{\alpha A}2\cos\frac{\alpha D}2$. So $M_{w_\lambda}=M\,e^{-(1-\lambda)G}$ with $G=2\sum_\alpha c_\alpha\cos\frac{\alpha A}2\cos\frac{\alpha D}2$, where $\alpha$ runs over the angles of $V$ and $c_\alpha$ are its coefficients. If $\alpha=2\pi\bar s_k>\pi$ replace it by $2\pi-\alpha$, which does not change $\cos\alpha n$. Then Lemma 6 with $\beta=\alpha/2$ applies, and $0\le MG^k\le\vartheta^kM$ in the order of positive kernels, by induction. Hence $Me^{-(1-\lambda)G}\ge M-\sum_{k\text{ odd}}\frac{\vartheta^k}{k!}M=(1-\sinh\vartheta)M\ge0$.

*(ii) The dual weight at $\lambda=0$.* Let $f_0(\theta)=\sum_nI_ne^{-V(n)}e^{in\theta}$. Let $\nu$ be the measure on angles with $V(n)=\int\nu(d\omega)e^{i\omega n}$, that is mass $c_\alpha/2$ at $\pm\alpha$. Then $f_0=e^{b\cos\theta}H(\theta)$,
$$H(\theta)=\sum_{j\ge0}\frac{(-1)^j}{j!}\int\nu(d\omega_1)\cdots\nu(d\omega_j)\,e^{\psi},\qquad\psi=b\cos(\theta+\omega_1+\dots+\omega_j)-b\cos\theta .$$
By $|\cos(\theta'+\omega)-\cos\theta'|\le2|\sin\frac\omega2|$ and the same bound for the sine, $|\psi|$ and $|\psi'|$ are at most $Y=\sum_i2b|\sin\frac{\omega_i}2|$, and $\psi''=-\psi$. So the $j$-th term is at most $\tau_0^j/j!$ in absolute value, and it has the sign $(-1)^j$. This gives $H\ge1-\sinh\tau_0>0$, since $\sinh\tau_0<\sinh\vartheta\le1$. Also $|H'|\le\sum_j\frac1{j!}\int Ye^Y=\tau_1e^{\tau_0}$ and $|H''|\le\sum_j\frac1{j!}\int(Y+Y^2)e^Y=(\tau_1+\tau_2+\tau_1^2)e^{\tau_0}$. Therefore
$$-(\log f_0)''\le S_0:=b+\delta,\qquad\delta=\Big(\frac{\tau_1e^{\tau_0}}{1-\sinh\tau_0}\Big)^2+\frac{(\tau_1+\tau_2+\tau_1^2)e^{\tau_0}}{1-\sinh\tau_0}. \tag{5.1}$$

**Lemma 7 (fractional half charges).** Let $w>0$ be even with $w(n)\le\mathrm{const}\,I_n$, let $f(\theta)=\sum_nw(n)e^{in\theta}$ be positive and $-(\log f)''\le S$. For a bond $e=(x,y)$ and $0\le s\le1$ let $X_s=\pi[(1-s)h_x+sh_y]$, with $h=0$ outside. Then
$$\langle\cos X_s\rangle_0\ge\exp\Big(-\frac{\pi^2S}2\Big(v(0)-\frac{s(1-s)}3\Big)\Big).$$

*Proof.* Let $\rho=\pi[(1-s)\delta_x+s\delta_y]$ on $\mathbb Z^3$ (if an end lies outside, take the lattice site there). Let $\Lambda$ be the set of cubes of $B$, $-\Delta_\Lambda$ the operator $6-(\text{neighbours in }\Lambda)$, $G_\Lambda$ its inverse, $\psi=G_\Lambda\rho$ on $\Lambda$ and $\psi=0$ outside, $\mathsf B=d\psi$. Every cube has six faces in $B$, so $\sum_e\mathsf B_e(dh)_e=\sum_{\Lambda}\rho_zh_z=X_s$ for every $h$. Hence $\sum_h\prod_ew((dh)_e)e^{iX_s}=\int\prod_pf(\theta_p+\mathsf B_p)$, and
$$\langle\cos X_s\rangle_0=\mathbb E\exp\sum_p[\log f(\theta_p+\mathsf B_p)-\log f(\theta_p)],$$
where $\mathbb E$ is the average with the positive weight $\prod f(\theta_p)$. Use Jensen's inequality and the symmetry $\theta\to-\theta$. The exponent becomes the average of $\sum_p\{\frac12[\log f(\theta_p+\mathsf B_p)+\log f(\theta_p-\mathsf B_p)]-\log f(\theta_p)\}\ge-\frac S2\sum_p\mathsf B_p^2$. Finally $\sum\mathsf B^2=\langle\rho,G_\Lambda\rho\rangle\le\langle\rho,G\rho\rangle$, where $G$ is the Green function on $\mathbb Z^3$. (Both are the supremum of $2\langle\rho,g\rangle-\sum(dg)^2$, over $g$ supported in $\Lambda$ or over all finitely supported $g$.) With $G(x,y)=v(0)-\frac16$ for neighbours, $\langle\rho,G\rho\rangle=\pi^2[(1-s)^2v(0)+s^2v(0)+2s(1-s)(v(0)-\frac16)]=\pi^2[v(0)-\frac{s(1-s)}3]$. $\square$

*(iii) The differential inequality.* Let $\Phi(\lambda)=-\log(Z_C/Z_0)$ for $w_\lambda$. $f_0>0$ gives $\Phi(0)\ge0$. As in Section 4,
$$\Phi'(\lambda)=\sum_e\Big[\gamma N_e(\tfrac\pi M)+\sum_k\kappa_kN_e(2\pi\bar s_k)\Big],$$
with all terms $\ge0$. The numbers $m_{j,k}$ do not decrease in $\lambda$ by Lemma 2(b). At $\lambda=0$ Lemma 7 with $S=S_0$ gives $m_{j,k}\ge\underline m_k:=\exp(-\frac{\pi^2S_0}2(v(0)-\frac{s_k(1-s_k)}3))$, $s_k=k/M$. (If both ends of the bond are outside, $m_{j,k}=1$.) For one column put $a=\sum_{j,k}\kappa_kN_{e_j}(2\pi\bar s_k)$ and $d=\gamma\sum_jN_{e_j}(\pi/M)$. By (3.1) and the Cauchy-Schwarz inequality
$$4\le a\cdot\sum_{j,k}\frac{N_{e_j}(\pi/M)}{\kappa_k\underline m_{k-1}^2\underline m_k^2}=\frac{ad\,I}\gamma,\qquad I=\sum_{k=1}^M\frac1{\kappa_k\underline m_{k-1}^2\underline m_k^2}. \tag{5.2}$$
So $a+d\ge2\sqrt{ad}\ge4\sqrt{\gamma/I}$ for each of the $RT$ columns and each $\lambda$, and
$$W\le\exp\big(-4\sqrt{\gamma/I}\;RT\big)\qquad\text{whenever }\sinh\vartheta\le1. \tag{5.6}$$

*(iv) The choice of the parameters.* Let $M=\lceil\pi b\rceil$, $\gamma=0.02$, $K=0.09/(1+2b)^2$, and
$$\kappa_k=K\,\frac{E_k}{\sum_iE_i}\,e^{-2b\varsigma_k},\qquad E_k=\exp\Big(b\big[\sin\pi\bar s_k-\tfrac{\pi^2}3\bar s_k(1-\bar s_k)\big]\Big).$$
Since $M\ge\pi b$ and $M\ge1$ we have $2b\varsigma\le1$ and $\varsigma\le1$, so $(1+2\sqrt{2b})\varsigma\le3$ (if $2b\le1$ use $\varsigma\le1$, if $2b\ge1$ use $\varsigma\le1/(2b)$). So $C(\varsigma)\le4e$. For the other terms $\sum\kappa_kC(\varsigma_k)\le K(2+2\sqrt{2b})$ and $\frac{1+\sqrt x}{(1+x)^2}\le1.2$ for $x=2b\ge0$. (Indeed $1.2(1+x)^2\ge1.2+2.4x\ge1+\sqrt x$, since $2.4q^2-q+0.2$ has discriminant $-0.92$.) So $\vartheta\le0.16e+0.432<0.868$ and $\sinh\vartheta<1$. Next, with $x/(1+x)^2\le\frac14$ and $x^2/(1+x)^2\le1$,
$$\tau_0\le0.02e+0.09,\qquad\tau_1\le0.02e+0.0225,\qquad\tau_2\le0.02e+0.09,$$
and (5.1) gives $\delta\le0.32$. We may use $S_0=b+0.32$ in Lemma 7. In (5.2), $s_{k-1}(1-s_{k-1})+s_k(1-s_k)=2\bar s_k(1-\bar s_k)-\frac1{2M^2}$, so
$$\frac1{\underline m_{k-1}\underline m_k}=\exp\Big(\pi^2S_0\Big[v(0)-\frac{\bar s_k(1-\bar s_k)}3+\frac1{12M^2}\Big]\Big).$$
Replace $S_0$ by $b$ in the negative term. Then
$$I\le\frac1K\Big(\sum_kE_k\Big)^2\exp\Big(2\pi^2S_0\Big[v(0)+\frac1{12M^2}\Big]\Big).$$
*The sum of the $E_k$.* With $x_k=\bar s_k-\frac12$ the bracket in $E_k$ is $1-\frac{\pi^2}{12}-[(1-\cos\pi x_k)-\frac{\pi^2}3x_k^2]$. For $|x|\le\frac12$ the function $(1-\cos\pi x)/x^2$ decreases in $|x|$ and equals 4 at the end, so the last bracket is at least $(4-\frac{\pi^2}3)x_k^2\ge0.71x_k^2$. The $x_k$ have spacing $1/M$. So
$$\sum_kE_k\le e^{b(1-\pi^2/12)}\min\Big(M,\ 1+M\sqrt{\tfrac{\pi}{0.71b}}\Big)\le7\sqrt{1+b}\;e^{b(1-\pi^2/12)}.$$
The last step: for $b\le4$, $M<1+\pi b\le7\sqrt{1+b}$, because $(1+\pi b)^2-49(1+b)$ is convex in $b$ and negative at 0 and 4. For $b\ge4$, $1+(1+\pi b)\frac{2.1036}{\sqrt b}\le1+1.0518+6.6087\sqrt b$, and $7\sqrt{1+b}-6.6087\sqrt b\ge\sqrt{49-6.6087^2}>2.30$.

*The constant.* $M\ge\max(1,\pi b)$ gives $S_0/M^2\le\frac1\pi+0.32$. So with $\sqrt K=0.3/(1+2b)\ge0.15/(1+b)$,
$$4\sqrt{\gamma/I}\ \ge\ \frac{4\sqrt{0.02}\cdot0.15}{7(1+b)^{3/2}}\exp\Big(-0.32\,\pi^2v(0)-\frac{\pi^2}{12}\Big(\frac1\pi+0.32\Big)\Big)e^{-\lambda b}\ \ge\ \frac{0.003}{(1+b)^{3/2}}e^{-\lambda b}. \qquad\square$$

## 6. Corollary 3

**Lemma 8 (Ginibre's inequality with phases).** On a finite set of links and plaquettes let $0\le J_p\le b_p$ and $\delta_p,c\in\mathbb R$. Then for every integer 1-chain $C$, $\langle\cos(\theta_C+c)\rangle_{J,\delta}\le\langle\cos\theta_C\rangle_{b,0}$, where the weights are $\exp\sum_pJ_p\cos(\theta_p+\delta_p)$ and $\exp\sum_pb_p\cos\theta_p$.

*Proof.* Take $\theta$ with the second weight and an independent $\theta'$ with the first one. Then $b_p\cos\theta_p+J_p\cos(\theta'_p+\delta_p)=\frac{b_p+J_p}2(\cos\theta_p+\cos(\theta'_p+\delta_p))+\frac{b_p-J_p}2(\cos\theta_p-\cos(\theta'_p+\delta_p))$. Put $\theta=x-y$, $\theta'=x+y$ on each link with $x,y$ independent and uniform (this map of the torus preserves the measure). Then $\cos\theta_p+\cos(\theta'_p+\delta_p)=2\cos(x_p+\frac{\delta_p}2)\cos(y_p+\frac{\delta_p}2)$ and $\cos\theta_p-\cos(\theta'_p+\delta_p)=2\sin(x_p+\frac{\delta_p}2)\sin(y_p+\frac{\delta_p}2)$, and the same for $C$ and $c$. Expand the exponential. Each term of the average of $(\cos\theta_C-\cos(\theta'_C+c))\exp(\dots)$ is a nonnegative constant times $\int g(x)g(y)=(\int g)^2\ge0$. $\square$

*Proof of Corollary 3.* Write $U_l=e^{i\alpha_l}V_l$ with $\alpha_l$ uniform and $V_l$ Haar distributed in $G$, independent. This has the Haar law. Given $V$, the weight is $\exp\sum_p\beta'|\mathrm{Tr}V_p|\cos(\alpha_p+\delta_p)$ with $|\mathrm{Tr}V_p|\le n$, and $\mathrm{Tr}U_C=e^{i\alpha_C}\mathrm{Tr}V_C$. By Lemma 8 with $b=n\beta'$ and all $c$, $|\langle e^{i\alpha_C}\rangle_V|\le\langle\cos\alpha_C\rangle_{n\beta'}$. Since $|\frac1n\mathrm{Tr}V_C|\le1$, the claim follows from Theorems 1 and 2. $\square$

**Lemma 9.** $\langle\cos\theta_C\rangle_{B,b}$ does not decrease when the box grows. (Lemma 8 with $J_p=0$ on the plaquettes outside the smaller box.) So the limit over free boxes exists.

## 7. Theorem 4

The upper bound $\lambda$ follows from Theorem 2, which holds in every box and for every $r$. For the lower bound fix $\kappa=0.391$ and let $J=\max_\varphi[1-\cos\varphi-\frac\kappa2\varphi^2]$. The value at $\varphi=2.196$ gives $J\ge0.6434$. Put $g=\min(\frac J2,\frac{\pi^2\kappa}{12})\ge0.3215$.

*Step 1, mixture.* By Hartman and Watson there is a probability measure $\mu$ on $(0,\infty)$ with $I_n(b)/I_0(b)=\int e^{-n^2\tau/2}\mu(d\tau)$. So $W=\int\prod_p\mu(d\tau_p)Z(\tau)W^V(\tau)/\int\prod_p\mu(d\tau_p)Z(\tau)$. Here $Z(\tau)$ is $Z_0$ and $W^V(\tau)$ is $Z_C/Z_0$ for the Villain weights $e^{-\tau_pn_p^2/2}$. These weights are admissible, since $n^2+n'^2=\frac12(A^2+D^2)$ makes the kernel a product. By Lemma 2(a), $\partial_{\tau_p}(-\log W^V)=\frac12\|A_p\|^2\ge0$, so $W^V$ does not increase in any $\tau_p$. $Z(\tau)$ does not increase in any $\tau_p$ either.

*Step 2, all $\tau_p$ small.* Let $a=1/(\kappa b)$. Under the law with density proportional to $Z(\tau)$ relative to $\prod\mu$, the conditional law of one $\tau_p$ given the others has a non-increasing density relative to $\mu$. So $P(\tau_p\le a\,|\,\text{others})\ge\mu(\tau\le a)$, and $P(\text{all }\tau_p\le a)\ge(1-\epsilon_b)^{\#p}$, $\epsilon_b=\mu(\tau>a)$. Hence $W\ge(1-\epsilon_b)^{\#p}\,W^V(a,\dots,a)$.

*Step 3, the tail.* Poisson summation gives $e^{b\cos\varphi}=I_0(b)\int\mu(d\tau)\sum_ne^{-n^2\tau/2+in\varphi}$ with $\sum_ne^{-n^2\tau/2+in\varphi}=\sqrt{2\pi/\tau}\sum_ke^{-(\varphi+2\pi k)^2/(2\tau)}$. For $a<\tau\le1$ the term $k=0$ is at least $\sqrt{2\pi}e^{-\kappa b\varphi^2/2}$. So $\mu(a<\tau\le1)\le e^{b\cos\varphi+\kappa b\varphi^2/2}/(\sqrt{2\pi}I_0(b))$ for every $\varphi$. For $\tau>1$ take $\varphi=\pi$. The function $\sum_n(-1)^ne^{-n^2\tau/2}=\prod_{m\ge1}(1-q^{2m})(1-q^{2m-1})^2$, $q=e^{-\tau/2}$, increases in $\tau$ and is at least $0.036$ at $\tau=1$. So $\mu(\tau>1)\le e^{-b}/(0.036I_0(b))$. For $b\ge1$, $\cos\theta\ge1-\theta^2/2$ on $|\theta|\le b^{-1/2}$ gives $I_0(b)\ge\frac1\pi b^{-1/2}e^{b-1/2}$. Since $J<2$, $\epsilon_b\le C\sqrt b\,e^{-Jb}$ with an absolute constant $C$.

*Step 4, Villain in a slab.* Let $l\ge1$ be an integer and let the box have $r\times r\times2l$ cubes with the $r\times r$ sheet in the middle. Let $\beta=1/a=\kappa b$, so the weights are $e^{-n^2/(2\beta)}$. Poisson summation over the heights and completing the square with the minimiser $\varphi^*$ of $E=\min_\varphi\sum_e((d\varphi)_e+J_e)^2$ over real $\varphi$ give
$$W^V=e^{-E/(2\beta)}\,\frac{\sum_q\cos(2\pi q\cdot\varphi^*)e^{-2\pi^2\beta q\cdot G_\Lambda q}}{\sum_qe^{-2\pi^2\beta q\cdot G_\Lambda q}},$$
with sums over integer charges $q$ on the cubes. For the trial field with $\varphi+1_{\text{above the sheet}}$ linear in the vertical direction, from 0 below to 1 above the slab, the vertical bonds give $r^2/(2l+1)$ and each of the $8rl$ lateral boundary bonds gives at most 1. So $E\le\frac{r^2}{2l+1}+8rl$. The operator $-\Delta_\Lambda$ is at most 12, so $G_\Lambda-\frac1{12}\ge0$. Hence $e^{-2\pi^2\beta q(G_\Lambda-1/12)q}=\mathbb E_\psi e^{iq\cdot\psi}$ for a centred Gaussian field $\psi$. The ratio is $\mathbb E_\psi\prod_z\Theta(2\pi\varphi^*_z+\psi_z)/\mathbb E_\psi\prod_z\Theta(\psi_z)$ with $\Theta(y)=\sum_{m}\hat q^{m^2}\cos(my)$, $\hat q=e^{-\pi^2\beta/6}$. (In the numerator $\psi\to-\psi$ and $q\to-q$ make the sum real.) By the product formula $0<\Theta(\pi)\le\Theta(y)\le\Theta(0)$. So the ratio is at least $(\Theta(\pi)/\Theta(0))^{2lr^2}\ge e^{-10\hat q\,lr^2}$ for small $\hat q$, because $\Theta(\pi)/\Theta(0)=1-4\hat q+O(\hat q^2)$.

*Step 5, conclusion.* The box has $r^2(6l+1)+4rl$ plaquettes. By Lemma 9, $W_\infty(r,r)\ge W$ in this box. Divide $-\log W$ by $r^2$ and let $r\to\infty$ with $l$ fixed. For large $b$
$$\sigma(b)\le\frac1{2\kappa b(2l+1)}+10\,l\,e^{-\pi^2\kappa b/6}+2(6l+1)\epsilon_b .$$
Take $l=\lceil e^{gb}\rceil$. The first term is at most $e^{-gb}$ for large $b$. The other two are at most a constant times $\sqrt b\,e^{gb-2gb}$. So $\liminf-\log\sigma(b)/b\ge g$. $\square$

## 8. What is known and what is new

- The area law at every $b$ for this model, with sizes $\ge R_1(b)$ and a perimeter term, is due to Tomar (arXiv:2611.38488, Theorem 1.2), by the multiscale expansion of Goepfert and Mack. The tension there is explicit for large $b$ only, with exponent $2.49436\,K$, $K>377.38$. Public issue #7432 lowers $K$ to 14.60, which is exponent 36.42. Theorem 2 has exponent 2.672, for every $b$, with an explicit constant.
- For the Villain action Goepfert and Mack (Commun. Math. Phys. 82, 545) proved a lower bound with rate $\pi^2v(0)=2.4944$ per unit coupling. No proof of the rate for the Wilson action is known to us. $\lambda$ is larger than this reference by $1-\pi^2/12=0.178$.
- Public issue #12793 bounds the tension from below by the Ising interface tension. It is better than both theorems here for small $b$ (0.5861 at $b=0.5$, 0.1124 at $b=1$, 0.0183 at $b=1.3$), but it stops at $b=1.529$.
- The use of a duplicated system and of a differential inequality for an interface free energy goes back to Ginibre and to Lebowitz and Pfister (Phys. Rev. Lett. 46, 1031). We could not open the second paper or later papers on random surfaces of the 1980s, so an earlier parity argument cannot be excluded.

**Open.** The exact exponent for the Wilson action. A tension that is uniform in $N$ for $U(N)$ at fixed coupling of $\mathrm{Re\,Tr}$: Corollary 3 has $b=n\beta'$ and is not uniform.
E
grep -n ";" out/proof.md | head; date -u

description:
Write the full proof document
````

### TOOL RESULT  2026-12-31T09:06:53

````
148:$$W\le\exp\big(-4\sqrt{\gamma/I}\;RT\big)\qquad\text{whenever }\sinh\vartheta\le1. \tag{5.6}$$
159:$$\sum_kE_k\le e^{b(1-\pi^2/12)}\min\Big(M,\ 1+M\sqrt{\tfrac{\pi}{0.71b}}\Big)\le7\sqrt{1+b}\;e^{b(1-\pi^2/12)}.$$
Thu Dec 31 09:06:53 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:08:48

````
command:
cd /WORK/PC-8100228; sed -i 's/tag{5.6}/tag{5.3}/; s/formula with free parameters that is better at finite $b$ is (5.6)/formula with free parameters that is better at finite $b$ is (5.3)/; s/\\sqrt{\\gamma\/I}\\;RT/\\sqrt{\\gamma\/I}\\,RT/; s/\\sqrt{1+b}\\;e/\\sqrt{1+b}\\,e/; s/Here $g\\in\\ell^2$ since $f_i$ is bounded\./Here $g\\in\\ell^2$ since $f_i$ is bounded, and the sums may be rearranged since $\\sum_k\\alpha_k4^k<\\infty$./' out/proof.md; grep -n ";" out/proof.md; grep -c "5.6)" out/proof.md
cat > out/verify.py <<'E'
"""Checker for the explicit string tension of 3D U(1) lattice gauge theory.  Run: python3 -I verify.py
Interval parts: numpy with outward rounding, mpmath.iv, and exact Bessel series bounds.  Box tests: floating point, labelled as tests."""
import sys, math, time, itertools
import numpy as np
import mpmath as mp
from mpmath import iv
from scipy.special import ive, i0e
iv.dps = 40
mp.mp.dps = 50
T0 = time.time()
FAILED = []
def claim(k, ok, text):
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
    if not ok: FAILED.append(k)
def note(ok, text):
    print(f"   [{'ok' if ok else 'BAD'}] {text}", flush=True)
    return bool(ok)
lo = lambda x: mp.mpf(x.a)
hi = lambda x: mp.mpf(x.b)
PI = iv.pi

# ---------------------------------------------------------------- v(0), upper and lower bound from the heat kernel
def v0_bounds():
    # v(0) = int_0^inf p(t) dt, p(t) = (exp(-2t) I_0(2t))^3 is completely monotone, so convex and decreasing.
    # trapezoid sum >= integral over the grid, midpoint sum <= integral.
    # tail: exp(-s)I_0(s) <= sqrt(pi/(8 s)) from 1-cos x >= 2x^2/pi^2, so int_T^inf p <= (pi/16)^1.5 * 2/sqrt(T).
    t = np.concatenate([[0.0], np.geomspace(1e-4, 1e14, 120001)])
    pad = 1e-13                                   # relative allowance for i0e, products and sums (tested below)
    p = i0e(2 * t) ** 3
    d = np.diff(t)
    up = math.fsum(0.5 * (p[1:] + p[:-1]) * d) * (1 + pad)
    m = 0.5 * (t[1:] + t[:-1])
    dn = math.fsum(i0e(2 * m) ** 3 * d) * (1 - pad)
    tail = (math.pi / 16) ** 1.5 * 2 / math.sqrt(1e14) * (1 + 1e-12)
    rng = np.random.default_rng(1); worst = 0
    for s in list(10 ** rng.uniform(-4, 14, 60)) + [2e-4, 2e14, 7.99, 8.0, 8.01]:
        ex = mp.besseli(0, mp.mpf(float(s))) * mp.exp(-mp.mpf(float(s))) if s < 1e4 else mp.hyp2f0(.5, .5, 1 / (2 * mp.mpf(float(s)))) / mp.sqrt(2 * mp.pi * mp.mpf(float(s)))
        worst = max(worst, abs(float(mp.mpf(float(i0e(s))) / ex - 1)))
    return dn, up + tail, worst

dn, up, wi = v0_bounds()
closed = mp.sqrt(6) / (192 * mp.pi ** 3) * mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(5) / 24) * mp.gamma(mp.mpf(7) / 24) * mp.gamma(mp.mpf(11) / 24)
print(f"v(0): heat kernel bounds {dn:.9f} .. {up:.9f}, closed form {mp.nstr(closed, 13)}, worst relative error of i0e {wi:.1e}")
OKV = note(up <= 0.252732 and dn >= 0.25273 and dn <= closed <= up and wi < 2e-14, "v(0) <= 0.252732")
V0 = iv.mpf(['0.25273', '0.252732'])

# ---------------------------------------------------------------- numpy intervals with outward rounding
dnx = lambda x: np.nextafter(x, -np.inf)
upx = lambda x: np.nextafter(x, np.inf)
def imul(a, b):
    c = np.stack([a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]); return dnx(c.min(0)), upx(c.max(0))
def iadd(a, b): return dnx(a[0] + b[0]), upx(a[1] + b[1])
def isub(a, b): return dnx(a[0] - b[1]), upx(a[1] - b[0])
def iinv(a):
    assert (a[0] > 0).all(); return dnx(1 / a[1]), upx(1 / a[0])
EP = 4e-15
def iexp(a): return np.exp(a[0]) * (1 - EP), np.exp(a[1]) * (1 + EP)
def isqrt(a): return dnx(np.sqrt(np.maximum(a[0], 0))), upx(np.sqrt(np.maximum(a[1], 0)))

def S_excess_upper(b, c):
    """upper bound of  b c coth z + b^2 (1-c^2)/sinh^2 z - b  on boxes, y = exp(-2z) = t exp(-2bc), t = x/(1+sqrt(1-x^2))"""
    one = (np.ones_like(b[0]), np.ones_like(b[0]))
    two = (2 * one[0], 2 * one[0])
    m2b = (-2 * b[1], -2 * b[0])
    x = imul(iexp(m2b), iinv(iadd(one, b)))
    # t is increasing in x
    def t_of(xx):
        X = (xx, xx); return imul(X, iinv(iadd(one, isqrt(isub(one, imul(X, X))))))
    t = (t_of(x[0])[0], t_of(x[1])[1])
    y = imul(t, iexp(imul(m2b, c)))
    good = y[1] < 1
    y = (np.where(good, y[0], 0.), np.where(good, y[1], .5))
    r = iinv(isub(one, y))
    coth = imul(iadd(one, y), r)
    csch2 = imul((4 * y[0], 4 * y[1]), imul(r, r))
    c2 = imul(c, c)
    first = imul(imul(b, c), coth)
    sec = imul(imul(imul(b, b), (np.maximum(isub(one, c2)[0], 0), np.maximum(isub(one, c2)[1], 0))), csch2)
    e = isub(iadd(first, sec), b)
    return np.where(good, e[1], np.inf)

def test_enclosure():
    rng = np.random.default_rng(3); bad = 0
    pts = [(float(rng.uniform(.01, 4)), float(rng.uniform(-1, 1))) for _ in range(300)] + [(.01, -1.), (4., -1.), (.01, 1.), (4., 1.), (.1, -.2)]
    for b, c in pts:
        B, C = mp.mpf(b), mp.mpf(c); x = mp.exp(-2 * B) / (1 + B); z = B * C - mp.log(mp.tanh(mp.atanh(x) / 2)) / 2
        ex = B * C * mp.coth(z) + B * B * (1 - C * C) / mp.sinh(z) ** 2 - B
        u = S_excess_upper((np.array([b]),) * 2, (np.array([c]),) * 2)[0]
        bad += not (ex <= u <= ex + 1e-9)
    xs = np.concatenate([rng.uniform(-9, 9, 2000), [0., -8., 8.]]); er = max(abs(float(mp.mpf(float(np.exp(v))) / mp.exp(mp.mpf(float(v))) - 1)) for v in xs)
    return bad == 0 and er < EP / 4
def certify_S(limit):
    n = 200
    be = np.concatenate([[.01], np.geomspace(.01, 4, n + 1)[1:-1], [4.]]); ce = np.linspace(-1, 1, n + 1)
    b0, c0 = [a.ravel() for a in np.meshgrid(be[:-1], ce[:-1], indexing='ij')]; b1, c1 = [a.ravel() for a in np.meshgrid(be[1:], ce[1:], indexing='ij')]
    tot = 0; worst = -9.
    for depth in range(14):
        e = S_excess_upper((b0, b1), (c0, c1)); tot += len(e); ok = e <= limit
        if ok.any(): worst = max(worst, e[ok].max())
        b0, b1, c0, c1 = [a[~ok] for a in (b0, b1, c0, c1)]
        if len(b0) == 0: return True, tot, worst
        if len(b0) > 400000: return False, tot, worst
        bm, cm = (b0 + b1) / 2, (c0 + c1) / 2
        b0, b1, c0, c1 = (np.concatenate(q) for q in ([b0, b0, bm, bm], [bm, bm, b1, b1], [c0, cm, c0, cm], [cm, c1, cm, c1]))
    return False, tot, worst

ok1 = OKV & note(test_enclosure(), "enclosure of S(b)-b tested against mpmath with 50 digits")
r = certify_S(0.125)
ok1 &= note(r[0], f"S(b) - b <= 1/8 on [0.01,4] x [-1,1], {r[1]} rectangles (the cases b < 0.01 and b > 4 are in proof.md, Lemma 5)")
rn = certify_S(0.11)
ok1 &= note(not rn[0], "negative control: the same program does not certify the false bound S(b) - b <= 0.11")
ex1 = 2 + PI ** 2 * V0
pre = iv.exp(-PI ** 2 * V0 / 8)
ok1 &= note(hi(ex1) < mp.mpf('4.4944') and lo(pre) >= mp.mpf('0.73'), f"2+pi^2 v(0) <= {mp.nstr(hi(ex1), 9)} < 4.4944 and exp(-pi^2 v(0)/8) >= {mp.nstr(lo(pre), 6)} >= 0.73")
# constants in the two analytic cases of Lemma 5
b = iv.mpf('0.01')
q1 = iv.sqrt(iv.mpf('1.5') / iv.mpf('1.03')); c1 = 1 / iv.mpf('1.106') * iv.mpf('0.1') + b / iv.mpf('1.106') ** 2
q2 = (iv.mpf('2.01') + iv.mpf('4.01') * 4) * iv.exp(-8)
q3 = 4 * iv.mpf('0.5001') * 2 / iv.mpf('0.8999') ** 2 / (2 * iv.e)
ok1 &= note(lo(q1) >= mp.mpf('1.206') and hi(c1) < mp.mpf('0.0987') and hi(q2) < mp.mpf('0.0061') and hi(q3) <= mp.mpf('0.91'), "constants of the cases b < 0.01 and b > 4")
# Schur bound of Lemma 3 against the exact finite section
def parity_norm(b, n=60):
    a = [mp.mpf(2 * b) ** (2 * k) / mp.factorial(2 * k) for k in range(2 * n)]
    N = np.array([[float(sum(a[k] * mp.binomial(k, i) * mp.binomial(k, j) for k in range(max(i, j), 2 * n)) / mp.sqrt(a[i] * a[j])) for j in range(n)] for i in range(n)])
    return np.linalg.eigvalsh(N)[-1]
pn = [(b, parity_norm(b, 26)) for b in (.1, .5, 1., 2.)]
ok1 &= note(all(math.exp(2 * b) * .999 <= x <= (1 + b) * math.exp(2 * b) for b, x in pn), "test of Lemma 3: norm of the parity matrix " + ", ".join(f"{x:.3f} at b={b}" for b, x in pn) + " between exp(2b) and (1+b)exp(2b)")

# ---------------------------------------------------------------- Theorem 2 constants
ok2 = OKV
lam = 1 - PI ** 2 / 12 + PI ** 2 * V0
ok2 &= note(hi(lam) < mp.mpf('2.6720'), f"lambda <= {mp.nstr(hi(lam), 9)} < 2.6720")
th = iv.mpf('0.16') * iv.e + iv.mpf('0.432'); sinh = lambda x: (iv.exp(x) - iv.exp(-x)) / 2
ok2 &= note(hi(sinh(th)) < 1, f"sinh(theta) <= {mp.nstr(hi(sinh(th)), 6)} < 1")
t0 = iv.mpf('0.02') * iv.e + iv.mpf('0.09'); t1 = iv.mpf('0.02') * iv.e + iv.mpf('0.0225'); den = 1 - sinh(t0)
dl = (t1 * iv.exp(t0) / den) ** 2 + (t1 + t0 + t1 ** 2) * iv.exp(t0) / den
ok2 &= note(hi(dl) <= mp.mpf('0.32'), f"delta <= {mp.nstr(hi(dl), 6)} <= 0.32")
cc = 4 * iv.sqrt(iv.mpf('0.02')) * iv.mpf('0.15') / 7 * iv.exp(-iv.mpf('0.32') * PI ** 2 * V0 - PI ** 2 / 12 * (1 / PI + iv.mpf('0.32')))
ok2 &= note(lo(cc) >= mp.mpf('0.003'), f"prefactor >= {mp.nstr(lo(cc), 6)} >= 0.003")
s1 = iv.sqrt(PI / iv.mpf('0.71')); g7 = iv.sqrt(49 - iv.mpf('6.6087') ** 2)
ok2 &= note(lo(4 - PI ** 2 / 3) >= mp.mpf('0.71') and hi(s1) <= mp.mpf('2.1036') and hi(PI * iv.mpf('2.1036')) <= mp.mpf('6.6087') and lo(g7) > mp.mpf('2.30') and hi((1 + 4 * PI) ** 2) < 245, "constants of the sum of the E_k")

def fock_norm2(b, be, K):
    a = [mp.mpf(2 * b) ** k / mp.factorial(k) for k in range(K)]; c, s = mp.cos(be), mp.sin(be); R = np.zeros((K, K))
    for k in range(K):
        row = {}
        for j in range(k // 2 + 1):
            co = mp.binomial(k, 2 * j) * c ** (k - 2 * j) * s ** (2 * j)
            for i in range(j + 1): row[k - 2 * j + 2 * i] = row.get(k - 2 * j + 2 * i, 0) + co * mp.binomial(j, i) * (-1) ** i
        for l, x in row.items(): R[k, l] = float(mp.sqrt(a[k] / a[l]) * x)
    return np.linalg.norm(R, 2) ** 2
Cq = lambda b, q: math.exp(2 * b * q) * (1 + (1 + 2 * math.sqrt(2 * b)) * q)
fn = [(b, be, fock_norm2(b, be, int(20 + 10 * b))) for b in (.05, .5, 1.5, 3.) for be in (.05, .4, 1., math.pi / 2)]
ok2 &= note(all(x <= Cq(b, math.sin(be)) for b, be, x in fn), f"test of Lemma 6: finite sections of the operator, largest ratio to C_beta {max(x / Cq(b, math.sin(be)) for b, be, x in fn):.3f}")
ok2 &= note(fn[-1][2] > math.exp(6.), "negative control: at beta=pi/2, b=3 the norm is above exp(2b), so the factor beyond exp(2b sin beta) cannot be dropped")

def params(b, M=None, g=.02, K=None):
    M = M or max(1, math.ceil(math.pi * b)); K = K or .09 / (1 + 2 * b) ** 2
    s = (np.arange(1, M + 1) - .5) / M; sn = np.sin(math.pi * s); q0 = math.sin(math.pi / 2 / M)
    E = b * (sn - math.pi ** 2 / 3 * s * (1 - s)); w = np.exp(E - E.max()); w /= w.sum(); kap = K * w * np.exp(-2 * b * sn)
    th = 2 * g * Cq(b, q0) + 2 * sum(k * Cq(b, x) for k, x in zip(kap, sn))
    tau = [g * (2 * b * q0) ** i * math.exp(2 * b * q0) + float((K * w * (2 * b * sn) ** i).sum()) for i in range(3)]
    h = 1 - math.sinh(tau[0]); e = math.exp(tau[0]); S = b + (tau[1] * e / h) ** 2 + (tau[1] + tau[2] + tau[1] ** 2) * e / h
    lm = lambda x: -S * math.pi ** 2 / 2 * (.252732 - x * (1 - x) / 3)
    L = np.array([-math.log(K * w[k]) + 2 * b * sn[k] - 2 * lm(k / M) - 2 * lm((k + 1) / M) for k in range(M)])
    lI = L.max() + math.log(np.exp(L - L.max()).sum())
    return dict(M=M, g=g, s=s, kap=kap, th=th, S=S, lm=lm, ls=math.log(4) + .5 * (math.log(g) - lI))
ls2 = lambda b: math.log(.003) - 1.5 * math.log(1 + b) - 2.6720 * b
grid = np.concatenate([np.geomspace(1e-3, 60, 400), np.arange(1, 60) / math.pi, np.arange(1, 60) / math.pi + 1e-9])
pr = [(b, params(b)) for b in grid]
ok2 &= note(all(p['th'] < .868 and p['S'] <= b + .32 and p['ls'] >= ls2(b) for b, p in pr), "test of step (iv): formula (5.3) with the stated parameters is above the closed form at 518 values of b")

# ---------------------------------------------------------------- small boxes, exact transfer matrices, floating point
def box(A, B, H, cut, wv, J, z0):
    """returns Z and, for each vertical bond, a function giving <cos(pi h_below + phi n)> and <cos(alpha n)>"""
    st = np.array(list(itertools.product(range(-cut, cut + 1), repeat=A * B))); V = A * B; z = int(np.where((st == 0).all(1))[0][0]); ix = lambda i, j: i * B + j
    q = np.ones(len(st))
    for i in range(A):
        for j in range(B):
            x = ix(i, j)
            if i + 1 < A: q = q * wv(st[:, x] - st[:, ix(i + 1, j)])
            if j + 1 < B: q = q * wv(st[:, x] - st[:, ix(i, j + 1)])
            q = q * wv(st[:, x]) ** ((i == 0) + (i == A - 1) + (j == 0) + (j == B - 1))
    N = [[st[None, :, x] - st[:, None, x] + (J[x] if k == z0 else 0) for x in range(V)] for k in range(H + 1)]
    T = [np.prod([wv(n) for n in Nk], axis=0) for Nk in N]
    e0 = np.zeros(len(st)); e0[z] = 1; L = [e0]; R = [e0]
    for k in range(H): L.append((L[-1] @ T[k]) * q)
    for k in range(H, 0, -1): R.insert(0, q * (T[k] @ R[0]))
    Z = float(L[0] @ T[0] @ R[0])
    def mean(k, x, phi, alpha=None):
        P = L[k][:, None] * T[k] * R[k][None, :] / Z
        if alpha is not None: return float((P * np.cos(alpha * N[k][x])).sum())
        sg = -1 if (J[x] and k > z0) else 1
        return float((P * sg * (1 - 2 * (st[:, x] % 2))[:, None] * np.cos(phi * N[k][x])).sum())
    return Z, mean
tol = 1e-11
def bess(b, extra=None):
    def w(n):
        n = np.abs(n); x = ive(n, b) / ive(0, b); return x * np.exp(extra(n)) if extra else x
    return w
def test_thm1(A, B, H, cut, b, z0, K=None):
    V = A * B; J = [1] * V; K0 = .5 * math.atanh(math.exp(-2 * b) / (1 + b)); th = np.linspace(0, math.pi, 4001)
    tt = math.tanh(K0); zz = b * np.cos(th) - .5 * math.log(tt); S = (b * np.cos(th) / np.tanh(zz) + (b * np.sin(th) / np.sinh(zz)) ** 2).max()
    mu = math.exp(-math.pi ** 2 * .25273 * S / 2); ok = True; F = {}; cs = 9
    for k in ((-K0, 0.) if K is None else (K,)):
        w = bess(b, lambda n: k * (1. - 2 * (n % 2))); Z0, m0 = box(A, B, H, cut, w, [0] * V, z0); Z1, m1 = box(A, B, H, cut, w, J, z0); F[k] = -math.log(Z1 / Z0) if Z1 > 0 else -9
        tot = 0
        for x in range(V):
            for j in range(H + 1):
                a0, a1, c0, c1 = m0(j, x, 0), m0(j, x, math.pi), m1(j, x, 0), m1(j, x, math.pi); N = m0(j, x, 0, math.pi) - m1(j, x, 0, math.pi); tot += N
                cs = min(cs, N - abs(c0 * a1 - a0 * c1)); ok &= min(a0, a1) >= mu
        ok &= tot >= 2 * mu * mu * V - tol
    ok &= cs >= -tol and min(F.values()) >= -tol
    if K is None: ok &= F[0.] >= 2 * K0 * mu * mu * V
    return ok, F, cs
def test_thm2(A, B, H, cut, b, z0, M):
    p = params(b, M, .02, .05 / (1 + 2 * b) ** 2)
    if math.sinh(p['th']) > 1: return None
    V = A * B; J = [1] * V; ok = True; F = {}
    for lam in (0., .5, 1.):
        w = bess(b, lambda n: -(1 - lam) * (p['g'] * np.cos(math.pi * n / M) + sum(k * np.cos(2 * math.pi * s * n) for k, s in zip(p['kap'], p['s']))))
        Z0, m0 = box(A, B, H, cut, w, [0] * V, z0); Z1, m1 = box(A, B, H, cut, w, J, z0); F[lam] = -math.log(Z1 / Z0); der = 0
        for x in range(V):
            for j in range(H + 1):
                a = [m0(j, x, math.pi * k / M) for k in range(M + 1)]; c = [m1(j, x, math.pi * k / M) for k in range(M + 1)]
                ok &= all(a[k] >= math.exp(p['lm'](k / M)) for k in range(M + 1)); d = m0(j, x, 0, math.pi / M) - m1(j, x, 0, math.pi / M); der += p['g'] * d
                for k in range(M):
                    N = m0(j, x, 0, 2 * math.pi * p['s'][k]) - m1(j, x, 0, 2 * math.pi * p['s'][k]); der += p['kap'][k] * N
                    ok &= N >= -tol and d >= -tol and (N + tol) * (d + tol) >= max(abs(c[k] * a[k + 1] - a[k] * c[k + 1]) - tol, 0) ** 2
        ok &= der >= math.exp(p['ls']) * V
    return ok and F[0.] >= -tol and F[1.] >= math.exp(p['ls']) * V, F, p
print("small boxes (floating point tests of all inequalities, not part of the proof)")
B1 = [(1, 1, 5, 12, .5, 2), (1, 1, 5, 14, 2., 0), (1, 1, 8, 18, 4., 4), (2, 1, 3, 7, 1., 1), (2, 1, 2, 8, 2., 2), (2, 2, 1, 3, .7, 0)]
r1 = [test_thm1(*a) for a in B1]
for a, r in zip(B1, r1): print(f"   box {a[0]}x{a[1]}x{a[2]} b={a[4]}: -log W = {r[1][0.]:.6f}, at -K0 {r[1][min(r[1])]:.6f}, least margin of Lemma 2(c) {r[2]:.1e}, {'ok' if r[0] else 'BAD'}")
ok1 &= all(r[0] for r in r1)
nc = test_thm1(1, 1, 5, 12, 2., 2, K=-.3)
ok1 &= note(not nc[0], f"negative control: at parity coupling -0.3 and b=2, outside the range of Lemma 3, the inequalities fail (margin {nc[2]:.2f})")
claim(1, ok1, "constants and Lemma 5 for b in [0.01,4] certified, box tests hold. The theorem W <= exp(-sigma_1 RT) itself is proved in proof.md")
B2 = [(1, 1, 5, 12, .5, 2, 2), (1, 1, 5, 14, 2., 1, 7), (1, 1, 8, 18, 4., 4, 13), (2, 1, 3, 7, 1., 1, 4), (2, 1, 2, 8, 2., 2, 7), (2, 2, 1, 3, .7, 0, 3)]
r2 = [test_thm2(*a) for a in B2]
for a, r in zip(B2, r2): print(f"   box {a[0]}x{a[1]}x{a[2]} b={a[4]} M={a[6]}: " + ("parameters not allowed" if r is None else f"theta={r[2]['th']:.3f}, -log W = {r[1][1.]:.6f}, bound per plaquette {math.exp(r[2]['ls']):.3e}, {'ok' if r[0] else 'BAD'}"))
ok2 &= all(r is not None and r[0] for r in r2)
claim(2, ok2, "constants of Theorem 2 certified with intervals, Lemma 6 and all steps tested. The theorem itself is proved in proof.md")

# ---------------------------------------------------------------- Corollary 3: Lemma 8 on one cube and on two cubes
def two_cubes(J, d, b=None):
    # heights h1,h2 of two stacked cubes, 11 faces, loop = common face (index 0)
    R = range(-14, 15); I = [np.array([ive(abs(n), x) * np.exp(x) for n in range(-30, 31)]) * np.exp(1j * np.arange(-30, 31) * y) for x, y in zip(J, d)]
    out = []
    for s in (0, 1): out.append(sum(I[0][30 + h2 - h1 + s] * np.prod([I[f][30 + h1] for f in range(1, 6)]) * np.prod([I[f][30 + h2] for f in range(6, 11)]) for h1 in R for h2 in R))
    return out[1] / out[0]
rng = np.random.default_rng(5); ok3 = True; mx = 0
for _ in range(40):
    b = float(rng.uniform(.2, 3)); ref = two_cubes([b] * 11, [0] * 11).real; x = abs(two_cubes(rng.uniform(.0, 1, 11) ** .3 * b, rng.uniform(-3.1, 3.1, 11))); mx = max(mx, x / ref); ok3 &= x <= ref + 1e-12
ok3 &= note(ok3, f"40 random couplings J_p <= b with random phases on two cubes: largest ratio to the reference {mx:.4f} <= 1")
bigger = abs(two_cubes([1.5] * 11, [0] * 11)) > two_cubes([1.] * 11, [0] * 11).real
ok3 &= note(bigger, "negative control: with J_p > b the inequality fails")
claim(3, ok3, "Lemma 8 (Ginibre with phases) holds in the tests. Corollary 3 is proved in proof.md from Lemma 8 and Theorems 1 and 2")

# ---------------------------------------------------------------- Theorem 4
kap = iv.mpf('0.391'); ph = iv.mpf('2.196'); J = 1 - iv.cos(ph) - kap * ph ** 2 / 2; g2 = PI ** 2 * kap / 12
ok4 = note(lo(J) >= mp.mpf('0.6434') and lo(g2) >= mp.mpf('0.3215') and lo(J / 2) >= mp.mpf('0.3215') and hi(J) < 2, f"J >= {mp.nstr(lo(J), 7)}, J/2 and pi^2 kappa/12 >= {mp.nstr(min(lo(J / 2), lo(g2)), 7)} >= 0.3215")
alt = 1 - 2 * iv.exp(-iv.mpf(1) / 2) + 2 * iv.exp(-iv.mpf(2)) - 2 * iv.exp(-iv.mpf(9) / 2)   # partial sum that ends with a negative term: a lower bound
ok4 &= note(lo(alt) >= mp.mpf('0.036'), f"alternating theta sum at tau=1 is >= {mp.nstr(lo(alt), 6)} >= 0.036")
def villain(m, beta):   # one column of 2l=m cubes, sheet in the middle
    w = lambda n: np.exp(-np.asarray(n, float) ** 2 / (2 * beta)); Z0, _ = box(1, 1, m, 30, w, [0], m // 2); Z1, _ = box(1, 1, m, 30, w, [1], m // 2)
    q = math.exp(-math.pi ** 2 * beta / 6); th = [1 + 2 * sum(q ** (k * k) * s ** k for k in range(1, 40)) for s in (1, -1)]
    return Z1 / Z0, math.exp(-(1 / (m + 1) + 4 * m) / (2 * beta)) * (th[1] / th[0]) ** m
vt = [(m, be) + villain(m, be) for m in (2, 4, 6) for be in (.5, 1., 2., 5.)]
ok4 &= note(all(x[2] >= x[3] for x in vt), f"test of step 4: Villain loop above its lower bound in {len(vt)} slabs with r=1")
def hw(b, a):   # tail of the mixing law through its bound, compared with the moments I_n/I_0 <= P(tau<=a) + exp(-n^2 a/2)
    J = max(1 - math.cos(p) - .391 * p * p / 2 for p in np.linspace(0, 3.14, 2000)); I0e = float(i0e(b))
    return math.exp(-J * b) / (math.sqrt(2 * math.pi) * I0e) + math.exp(-2 * b) / (.036 * I0e)
mom = all(1 - ive(1, b) / ive(0, b) <= (1 - math.exp(-1 / (2 * .391 * b))) + hw(b, 1 / (.391 * b)) for b in (4., 8., 16., 32., 64.))
ok4 &= note(mom, "test of step 3: the tail bound is consistent with I_1/I_0 at b = 4 to 64")
claim(4, ok4, "constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proof.md")

print("table: b, sigma_1 with S(b)=b+1/8, best of a few parameters in (5.3), closed form of Theorem 2")
for b in (.5, 1., 2., 3., 4., 8., 16., 32.):
    s1 = math.log(math.atanh(math.exp(-2 * b) / (1 + b))) - math.pi ** 2 * .252732 * (b + .125)
    best = max((p['ls'] for M in {max(1, int(f * math.pi * b)) for f in (.6, .8, 1., 1.3)} for g in (.015, .02, .03, .04) for K in (.03, .06, .1, .2, .3, .5) for p in [params(b, M, g, K / (1 + 2 * b) ** 2)] if p['th'] < .88), default=-1e9)
    print(f"   {b:5.1f}  {math.exp(s1):.3e}  {math.exp(best):.3e}  {math.exp(ls2(b)):.3e}")
print(f"time {time.time() - T0:.0f} s"); print("ALL CLAIMS PASS" if not FAILED else f"FAILED: {FAILED}")
sys.exit(1 if FAILED else 0)
E
cd out && (time timeout 300 python3 -I verify.py) > ../test/v.log 2>&1; echo exit $?; cut -c1-260 ../test/v.log | tail -70

description:
Write the checker and run it

timeout:
320000
````

### TOOL RESULT  2026-12-31T09:10:41

````
0
exit 1
v(0): heat kernel bounds 0.252731003 .. 0.252731028, closed form 0.2527310098587, worst relative error of i0e 3.8e-16
   [ok] v(0) <= 0.252732
   [ok] enclosure of S(b)-b tested against mpmath with 50 digits
   [ok] S(b) - b <= 1/8 on [0.01,4] x [-1,1], 40000 rectangles (the cases b < 0.01 and b > 4 are in proof.md, Lemma 5)
   [ok] negative control: the same program does not certify the false bound S(b) - b <= 0.11
   [ok] 2+pi^2 v(0) <= 4.49436486 < 4.4944 and exp(-pi^2 v(0)/8) >= 0.732131 >= 0.73
   [ok] constants of the cases b < 0.01 and b > 4
   [ok] test of Lemma 3: norm of the parity matrix 1.236 at b=0.1, 2.883 at b=0.5, 8.249 at b=1.0, 65.825 at b=2.0 between exp(2b) and (1+b)exp(2b)
   [ok] lambda <= 2.67189783 < 2.6720
   [ok] sinh(theta) <= 0.97967 < 1
   [ok] delta <= 0.317656 <= 0.32
   [ok] prefactor >= 0.00322787 >= 0.003
   [ok] constants of the sum of the E_k
   [ok] test of Lemma 6: finite sections of the operator, largest ratio to C_beta 0.920
   [ok] negative control: at beta=pi/2, b=3 the norm is above exp(2b), so the factor beyond exp(2b sin beta) cannot be dropped
   [ok] test of step (iv): formula (5.3) with the stated parameters is above the closed form at 518 values of b
small boxes (floating point tests of all inequalities, not part of the proof)
   box 1x1x5 b=0.5: -log W = 1.410449, at -K0 1.150711, least margin of Lemma 2(c) -3.3e-16, ok
   box 1x1x5 b=2.0: -log W = 0.294193, at -K0 0.289392, least margin of Lemma 2(c) -2.2e-16, ok
   box 1x1x8 b=4.0: -log W = 0.098406, at -K0 0.098402, least margin of Lemma 2(c) -2.8e-17, ok
   box 2x1x3 b=1.0: -log W = 1.494786, at -K0 1.335605, least margin of Lemma 2(c) -1.1e-16, ok
   box 2x1x2 b=2.0: -log W = 0.566966, at -K0 0.557442, least margin of Lemma 2(c) 0.0e+00, ok
   box 2x2x1 b=0.7: -log W = 4.388003, at -K0 3.772651, least margin of Lemma 2(c) -3.3e-16, ok
   [ok] negative control: at parity coupling -0.3 and b=2, outside the range of Lemma 3, the inequalities fail (margin -0.30)
CLAIM 1: PASS  constants and Lemma 5 for b in [0.01,4] certified, box tests hold. The theorem W <= exp(-sigma_1 RT) itself is proved in proof.md
   box 1x1x5 b=0.5 M=2: theta=0.331, -log W = 1.410449, bound per plaquette 6.708e-03, ok
   box 1x1x5 b=2.0 M=7: theta=0.223, -log W = 0.250493, bound per plaquette 1.565e-05, ok
   box 1x1x8 b=4.0 M=13: theta=0.196, -log W = 0.098406, bound per plaquette 2.530e-08, ok
   box 2x1x3 b=1.0 M=4: theta=0.252, -log W = 1.494786, bound per plaquette 6.340e-04, ok
   box 2x1x2 b=2.0 M=7: theta=0.223, -log W = 0.566966, bound per plaquette 1.565e-05, ok
   box 2x2x1 b=0.7 M=3: theta=0.273, -log W = 4.388003, bound per plaquette 2.325e-03, ok
CLAIM 2: PASS  constants of Theorem 2 certified with intervals, Lemma 6 and all steps tested. The theorem itself is proved in proof.md
   [ok] 40 random couplings J_p <= b with random phases on two cubes: largest ratio to the reference 0.9616 <= 1
   [ok] negative control: with J_p > b the inequality fails
CLAIM 3: PASS  Lemma 8 (Ginibre with phases) holds in the tests. Corollary 3 is proved in proof.md from Lemma 8 and Theorems 1 and 2
   [BAD] J >= 0.6424801, J/2 and pi^2 kappa/12 >= 0.3212401 >= 0.3215
   [BAD] alternating theta sum at tau=1 is >= 0.0353913 >= 0.036
   [ok] test of step 4: Villain loop above its lower bound in 12 slabs with r=1
   [ok] test of step 3: the tail bound is consistent with I_1/I_0 at b = 4 to 64
CLAIM 4: FAIL  constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proof.md
table: b, sigma_1 with S(b)=b+1/8, best of a few parameters in (5.3), closed form of Theorem 2
     0.5  5.266e-02  1.408e-02  4.293e-04
     1.0  4.096e-03  1.359e-03  7.331e-05
     2.0  3.046e-05  3.095e-05  2.758e-06
     3.0  2.552e-07  1.098e-06  1.238e-07
     4.0  2.281e-09  4.740e-08  6.122e-09
     8.0  1.974e-17  3.617e-13  5.785e-14
    16.0  2.536e-33  6.790e-23  1.160e-23
    32.0  7.691e-65  6.779e
[... 82 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:10:55

````
command:
cd /WORK/PC-8100228/out; python3 - <<'E'
import math
from scipy.optimize import brentq
p=brentq(lambda x: math.sin(x)-.391*x,1.5,3); print(p,1-math.cos(p)-.391*p*p/2)
s=open('verify.py').read()
old=s[s.index("    def mean(k, x, phi, alpha=None):"):s.index("    return Z, mean\n")]
new='''    span = 2 * cut + 1; law = {}
    ns = np.arange(-span, span + 1)
    def joint(k, x):      # joint law of (parity of the height below, n) on the bond, computed once
        if (k, x) not in law:
            P = L[k][:, None] * T[k] * R[k][None, :] / Z
            idx = (N[k][x] + span) + (2 * span + 1) * (st[:, x] % 2)[:, None]
            law[k, x] = np.bincount(idx.ravel(), P.ravel(), 2 * (2 * span + 1)).reshape(2, -1)
        return law[k, x]
    def mean(k, x, phi, alpha=None):
        p = joint(k, x)
        if alpha is not None: return float(((p[0] + p[1]) * np.cos(alpha * ns)).sum())
        return float(((p[0] - p[1]) * np.cos(phi * ns)).sum()) * (-1 if (J[x] and k > z0) else 1)
'''
s=s.replace(old,new)
s=s.replace("ph = iv.mpf('2.196')","ph = iv.mpf('%.3f')"%p)
s=s.replace("- 2 * iv.exp(-iv.mpf(9) / 2)   #","- 2 * iv.exp(-iv.mpf(9) / 2) + 2 * iv.exp(-iv.mpf(8)) - 2 * iv.exp(-iv.mpf(25) / 2)   #")
open('verify.py','w').write(s)
q=open('proof.md').read(); q=q.replace("\\varphi=2.196$","\\varphi=%.3f$"%p); open('proof.md','w').write(q)
E
grep -n "varphi=2\." proof.md | cut -c1-200
(time timeout 200 python3 -I -X importtime verify.py 2>/dev/null) > ../test/v.log 2>&1; grep -E "BAD|CLAIM|time|real|J >=|theta sum" ../test/v.log | cut -c1-200
python3 -I -c "
import cProfile,pstats,sys,io
sys.argv=['verify.py']
pr=cProfile.Profile()
try: pr.run(open('verify.py').read())
except SystemExit: pass
s=io.StringIO(); pstats.Stats(pr,stream=s).sort_stats('cumtime').print_stats(22); print('\n'.join(l for l in s.getvalue().splitlines() if '<string>' in l)[:2500])" | tail -22

description:
Fix the two constants, speed up box tests, rerun and profile

timeout:
400000
````

### TOOL RESULT  2026-12-31T09:13:39

````
<persisted-output>
Output too large (451.9KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
2.1459952090462275 0.6436664223992358
177:The upper bound $\lambda$ follows from Theorem 2, which holds in every box and for every $r$. For the lower bound fix $\kappa=0.391$ and let $J=\max_\varphi[1-\cos\varphi-\frac\kappa2\varphi^2]$. 
CLAIM 1: PASS  constants and Lemma 5 for b in [0.01,4] certified, box tests hold. The theorem W <= exp(-sigma_1 RT) itself is proved in proof.md
CLAIM 2: PASS  constants of Theorem 2 certified with intervals, Lemma 6 and all steps tested. The theorem itself is proved in proof.md
CLAIM 3: PASS  Lemma 8 (Ginibre with phases) holds in the tests. Corollary 3 is proved in proof.md from Lemma 8 and Theorems 1 and 2
   [ok] J >= 0.6436664, J/2 and pi^2 kappa/12 >= 0.3215846 >= 0.3215
   [ok] alternating theta sum at tau=1 is >= 0.0360547 >= 0.036
CLAIM 4: PASS  constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proof.md
time 75 s
ALL CLAIMS PASS
real	1m15.305s
Traceback (most recent call last):
  File "<string>", line 7, in <module>
  File "/PYTHON/lib/python3.12/pstats.py", line 115, in __init__
    self.init(arg)
  File "/PYTHON/lib/python3.12/pstats.py", line 129, in init
    self.load_stats(arg)
  File "/PYTHON/lib/python3.12/pstats.py", line 155, in load_stats
    raise TypeError("Cannot create or construct a %r object from %r"
...
</persisted-output>
````

## ASSISTANT  2026-12-31T09:13:42

All four claims now pass, in 75 s. I'll find where the time goes, and check the main inequality with an independent method at the same time: a direct gauge-field integral that doesn't use heights.

### TOOL CALL Bash  2026-12-31T09:13:49

````
command:
cd /WORK/PC-8100228; cat > test/direct.py <<'E'
# independent of the dual heights: gauge integral of one cube and of a 2-cube box by character expansion in the ANGLES (FFT convolution on the group)
import numpy as np, math
v0=.252732; N=256; t=2*np.pi*np.arange(N)/N
def cube(b,d=0):
    # cube: 6 plaquette angles with sum 0 mod 2pi. loop = one face (1x1). W=int cos(t1) f(t1) f^{*5}(-t1)
    f=np.exp(b*(np.cos(t)-1)); F=np.fft.fft(f)/N; g=np.fft.ifft(F**5).real*N**1; return (np.cos(t)*f*g).sum()/(f*g).sum()
def two(b):
    # two stacked cubes sharing the face t: W for the shared face, closed 2-surface constraint in each cube
    f=np.exp(b*(np.cos(t)-1)); F=np.fft.fft(f)/N; g=np.fft.ifft(F**5).real; return (np.cos(t)*f*g*g).sum()/(f*g*g).sum()
for b in (.3,1,2,4,6,8,12):
    x=math.exp(-2*b)/(1+b); s1=math.atanh(x)*math.exp(-math.pi**2*v0*(b+.125)); s2=.003*(1+b)**-1.5*math.exp(-2.672*b)
    c,w=cube(b),two(b); print(b,"-logW cube %.5f two %.5f sigma1 %.2e sigma2 %.2e"%(-math.log(c),-math.log(w),s1,s2), -math.log(max(c,w))>=max(s1,s2))
E
(cd out && timeout 200 python3 -I -m cProfile -o ../test/prof.bin verify.py > ../test/v2.log 2>&1) & 
timeout 60 python3 -I test/direct.py & wait
python3 -I -c "
import pstats
s=pstats.Stats('test/prof.bin').sort_stats('cumtime'); r=[(v[3],k) for k,v in s.stats.items() if 'verify.py' in k[0]]
for c,k in sorted(r,reverse=True)[:16]: print('%.1f'%c,k[2],k[1])"

description:
Independent gauge-integral test and checker profile

timeout:
240000
````

### TOOL RESULT  2026-12-31T09:15:16

````
0.3 -logW cube 1.90780 two 1.90733 sigma1 1.56e-01 sigma2 9.08e-04 True
1 -logW cube 0.77923 two 0.75322 sigma1 4.10e-03 sigma2 7.33e-05 True
2 -logW cube 0.29757 two 0.25292 sigma1 3.05e-05 sigma2 2.76e-06 True
4 -logW cube 0.11796 two 0.09962 sigma1 2.28e-09 sigma2 6.12e-09 True
6 -logW cube 0.07500 two 0.06374 sigma1 2.03e-13 sigma2 1.77e-11 True
8 -logW cube 0.05509 two 0.04693 sigma1 1.97e-17 sigma2 5.78e-14 True
12 -logW cube 0.03601 two 0.03075 sigma1 2.13e-25 sigma2 7.60e-19 True
[1]-  Done                    ( cd out && timeout 200 python3 -I -m cProfile -o ../test/prof.bin verify.py > ../test/v2.log 2>&1 )
[2]+  Done                    timeout 60 python3 -I test/direct.py
87.5 <module> 1
64.9 box 174
63.5 w 205
46.0 test_thm2 223
22.1 test_thm1 208
14.0 <lambda> 228
13.6 parity_norm 122
13.3 <genexpr> 124
10.2 <genexpr> 228
3.4 fock_norm2 143
3.2 mean 198
3.1 joint 192
1.3 two_cubes 254
1.2 <genexpr> 258
0.8 <lambda> 213
0.4 S_excess_upper 60
````

### TOOL CALL Bash  2026-12-31T09:15:38

````
command:
cd /WORK/PC-8100228; T=/TOOLS
python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace('''    q = np.ones(len(st))
    for i in range(A):''','''    tab = np.asarray(wv(np.arange(2 * cut + 2)), float); wv = lambda n: tab[np.abs(n)]    # table of the even bond weight
    q = np.ones(len(st))
    for i in range(A):''')
s=s.replace("pn = [(b, parity_norm(b, 26)) for b in (.1, .5, 1., 2.)]","pn = [(b, parity_norm(b, 20)) for b in (.1, .5, 1., 2.)]")
s=s.replace('''print("small boxes (floating''','''def gauge_two_cubes(b, n=256):   # no heights: integral over the shared face angle of two stacked cubes, group convolution by FFT
    t = 2 * np.pi * np.arange(n) / n; f = np.exp(b * (np.cos(t) - 1)); g = np.fft.ifft(np.fft.fft(f) ** 5).real
    return float((np.cos(t) * f * g * g).sum() / (f * g * g).sum())
gz = []
for b in (.3, 1., 4., 8.):
    w = bess(b); gz.append(abs(box(1, 1, 2, 26, w, [1], 1)[0] / box(1, 1, 2, 26, w, [0], 1)[0] / gauge_two_cubes(b) - 1))
ok1 &= note(max(gz) < 1e-9, f"heights against a direct integral over the angles, box 1x1x2, b = 0.3 to 8: largest relative difference {max(gz):.1e}")
print("small boxes (floating''')
open('out/verify.py','w').write(s)
E
(cd out; (time timeout 200 python3 -I verify.py) > ../test/v3.log 2>&1; echo "exit $?" >> ../test/v3.log) &
(python3 -I $T/list_issues.py PC-141 > test/iss.txt 2>&1; timeout 60 python3 -I $T/list_citing.py 2611.38488 --grep parity,string,tension,confinement > test/cit1.txt 2>&1) &
(UA="Mozilla/5.0 (compatible; generic-research-client)"; for q in '"compact U(1)" AND "string tension" AND "lower bound"' '"half charge" AND "lattice gauge"' '"Wilson action" AND confinement AND "Cauchy-Schwarz"' '"height function" AND "area law"' 'Lammers AND height'; do echo "== $q"; curl -s -m 25 -A "$UA" -G "https://zenodo.org/api/records" --data-urlencode "q=$q" --data-urlencode "sort=mostrecent" --data-urlencode "size=6" | python3 -I -c "
import json,sys
try: d=json.load(sys.stdin)
except Exception: print('no answer'); sys.exit()
for x in d.get('hits',{}).get('hits',[])[:6]: print(x['id'],x['metadata'].get('publication_date'),x['metadata']['title'][:110])"; done) > test/zen.txt 2>&1 &
wait; grep -E "BAD|CLAIM|time|real|exit|ALL|direct" test/v3.log | cut -c1-170; grep -n -E "B18|B13|issue\(s\)" test/iss.txt | cut -c1-150; head -3 test/iss.txt | cut -c1-200; head -30 test/cit1.txt | cut -c1-200; cat test/zen.txt

description:
Rerun faster checker and final literature searches in parallel

timeout:
240000
````

### TOOL CALL WebSearch  2026-12-31T09:15:39

````
query:
thesis confinement three-dimensional compact U(1) lattice gauge theory rigorous lower bound string tension Wilson action short proof height function half-integer charge correlation inequality

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:15:40

````
query:
github.io OR personal page "string tension" "U(1)" "Wilson action" three dimensions explicit exponent lower bound every coupling Lean 2026 integer-valued Gaussian field step free energy

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:15:41

````
query:
integer-valued height functions Z^3 localization implies positive surface tension quantitative step free energy lower bound cos(pi h) Ginibre inequality duplicated system

mode:
standard
````

### TOOL RESULT  2026-12-31T09:15:48

````
[1]   Done                    ( cd out; ( time timeout 200 python3 -I verify.py ) > ../test/v3.log 2>&1; echo "exit $?" >> ../test/v3.log )
[2]-  Done                    ( python3 -I $T/list_issues.py PC-141 > test/iss.txt 2>&1; timeout 60 python3 -I $T/list_citing.py 2611.38488 --grep parity,string,tension,confinement > test/cit1.txt 2>&1 )
[3]+  Done                    ( UA="Mozilla/5.0 (compatible; generic-research-client)"; for q in '"compact U(1)" AND "string tension" AND "lower bound"' '"half charge" AND "lattice gauge"' '"Wilson action" AND confinement AND "Cauchy-Schwarz"' '"height function" AND "area law"' 'Lammers AND height';
do
    echo "== $q"; curl -s -m 25 -A "$UA" -G "https://zenodo.org/api/records" --data-urlencode "q=$q" --data-urlencode "sort=mostrecent" --data-urlencode "size=6" | python3 -I -c "
import json,sys
try: d=json.load(sys.stdin)
except Exception: print('no answer'); sys.exit()
for x in d.get('hits',{}).get('hits',[])[:6]: print(x['id'],x['metadata'].get('publication_date'),x['metadata']['title'][:110])";
done ) > test/zen.txt 2>&1
   [ok] heights against a direct integral over the angles, box 1x1x2, b = 0.3 to 8: largest relative difference 6.7e-16
CLAIM 1: PASS  constants and Lemma 5 for b in [0.01,4] certified, box tests hold. The theorem W <= exp(-sigma_1 RT) itself is proved in proof.md
CLAIM 2: PASS  constants of Theorem 2 certified with intervals, Lemma 6 and all steps tested. The theorem itself is proved in proof.md
CLAIM 3: PASS  Lemma 8 (Ginibre with phases) holds in the tests. Corollary 3 is proved in proof.md from Lemma 8 and Theorems 1 and 2
CLAIM 4: PASS  constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proof.md
time 10 s
ALL CLAIMS PASS
real	0m9.898s
exit 0
66:  [PC-141] Solution: YM-B18 — Sharp projected areas and charge growth for three-dimensional U(1) loops
86:  [PC-141] Solution: YM-B13 — A perimeter-free Wilson area bound uniform in rank at fixed ’t Hooft coupling
174:  [PC-141] YM-B13 — A rank-uniform Wilson area bound without a perimeter factor
182:  [PC-141] Solution: YM-B18, 3D U(1) string tension >= 3D Ising interface tension at K = log(I0/I1)/2, area law for b <= 1.529
197:49 issue(s) name PC-141
#15725 by sultan11th, 2026-12-31T06:42:39Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-R16, partial: the 2D O(3) continuum limit is the same for all boundary spins and all Gibbs states
  Result: Take the nearest-neighbour O(3) model on the square lattice at $`\beta\ge1`$, let $`m(\beta)`$ be the mass of the periodic state, and put $`X=2+1/m(\beta)`$. The only hypothesis is $`m(\beta
== public issues that name 2611.38488: 1
  #12793 2026-12-29  [PC-141] Solution: YM-B18, 3D U(1) string tension >= 3D Ising interface tension at K = log(I0/I1)/2, area law for b <= 1.529  type:solution,no-checker,accepted
== papers that cite 2611.38488: 5, 2 with parity/string/tension/confinement
  2026  Electric flux confinement ('t Hooft) in three-dimensional U(1) Villain lattice gauge theory at all couplings  10.5281/zenodo.25578166
  2026  An upper bound on the string tension of three-dimensional SU(2) lattice gauge theory at weak coupling  10.5281/zenodo.25551755
== "compact U(1)" AND "string tension" AND "lower bound"
== "half charge" AND "lattice gauge"
== "Wilson action" AND confinement AND "Cauchy-Schwarz"
== "height function" AND "area law"
== Lammers AND height
25714854 2026-12-27 Universal Determinacy and Canonical Equivalence for Separated-Path Crossings on Triangular-Lattice Rectangles
25024760 2026-12-09 Entropic repulsion of the continuous solid-on-solid model: the hard-wall height at every wall site in dimensio
24995743 2026-12-09 Ergodic gradient Gibbs measures of two-dimensional integer height functions have finite specific free energy a
12748596 2021-09-30 Evaluating the Synergistic Effects of Metolachlor and Benoxacor in Enhancing Crop Protection and Safety
10412613 2020-11-23 Cordia sub
[... 192 more characters cut ...]
````

### TOOL RESULT  2026-12-31T09:15:55

````
Web search results for query: "integer-valued height functions Z^3 localization implies positive surface tension quantitative step free energy lower bound cos(pi h) Ginibre inequality duplicated system"

Links: [{"title":"core reader","url":"https://www.cambridge.org/core/product/38261867732114866B2E630B1BB7B921/core-reader"},{"title":"On the rigidity of sloped height functions in $d\\ge 3$ and non-crossing surfaces","url":"https://arxiv.org/pdf/2609.01499"},{"title":"220 2021 4181 ReferencePDF","url":"https://dspace.mit.edu/bitstream/1721.1/133144/1/220_2021_4181_ReferencePDF.pdf"},{"title":"Height function localisation on trees","url":"https://ar5iv.labs.arxiv.org/html/2208.12949"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0304049"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2101.05139"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2208.12949"},{"title":"Delocalisation and absolute-value-FKG in the solid-on-solid model","url":"https://arxiv.org/pdf/2101.05139"},{"title":"core reader","url":"https://core-prod.cambridgecore.org/core/product/38261867732114866B2E630B1BB7B921/core-reader"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0304049v2"}]

The search didn't turn up a paper that matches the full combination of terms (cos(πh), Ginibre inequality, duplicated system). It did return related literature on localization of integer-valued height functions in Z^d.

- **Expected behavior in d ≥ 3:** Several sources describe localization as the expected outcome. One notes that in dimension d≥3, all reasonable height functions are expected to localise at any temperature.
- **Sheffield's conjecture:** A 2026 arXiv paper on sloped height functions says Sheffield (2003) conjectured that for all slopes, such height functions are localized in dimensions d≥3, meaning tight finite-volume fluctuations and infinite-volume limits. Its abstract is at https://arxiv.org/pdf/2609.01499.
- **Surface tension:** Sheffield's "Random Surfaces" monograph, which covers convex difference potentials on Z^d, prove[s] that the surface tension is strictly convex. It does not address the specific quantitative lower bound you asked about.
- **Related delocalization context:** For the solid-on-solid model in d=2, Lammers and Ott treat delocalization with an absolute-value FKG argument (https://arxiv.org/pdf/2101.05139). This is a different regime from the d≥3 localization question.
- **Trees:** Lammers and Toninelli prove uniform localization for integer-valued height functions on trees. They note that the real-valued analogue is an immediate corollary of the Brascamp-Lieb inequality. (https://arxiv.org/pdf/2208.12949)

For the cos(πh) and duplicated-system Ginibre argument specifically, a more targeted search (for example, on the Ginibre inequality for SOS or BCSOS models in Z^3) would be needed.


````

### TOOL RESULT  2026-12-31T09:15:56

````
Web search results for query: "thesis confinement three-dimensional compact U(1) lattice gauge theory rigorous lower bound string tension Wilson action short proof height function half-integer charge correlation inequality"

Links: [{"title":"a3808a87 007f 437f a52e 623081537c37","url":"https://lup.lub.lu.se/record/[id]"},{"title":"Published December 15, 1987","url":"https://inis.iaea.org/records/2pdmq-dcs75"},{"title":"Compact three-dimensional U(1) gauge theory reexamined","url":"https://www.osti.gov/biblio/5509957"},{"title":"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling","url":"https://arxiv.org/pdf/2611.38488"},{"title":"a3808a87 007f 437f a52e 623081537c37","url":"https://cec.lu.se/carsten-peterson/publication/[id]"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.00436"},{"title":"a3808a87 007f 437f a52e 623081537c37","url":"https://www.cec.lu.se/anders-irback/publication/[id]"},{"title":"Hamiltonian Study of Improved $U(1$ Lattice Gauge Theory in Three Dimensions","url":"https://arxiv.org/pdf/hep-lat/0307029"},{"title":"The finite temperature ground state energy of the confining string in three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/2503.05354"},{"title":"Static quark potential and string tension for compact U(1) in (2+1) dimensions","url":"https://arxiv.org/pdf/hep-lat/0208047"}]

The search did not turn up the specific thesis you described, one built on a height-function representation and a half-integer charge correlation inequality. The closest results are two recent preprints and some older work.

- **Tomar, "Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling"** (arXiv 2611.38488) is the closest match. It claims an area law for the Wilson action at every coupling, with an explicit lower bound on the string tension at weak coupling. Its method combines Ginibre's inequality, a multiscale analysis adapted from Göpfert and Mack, and a Peierls estimate. The paper is dated October 2026, and I could not independently verify it.
- **Chatterjee, "A short proof of confinement in three-dimensional lattice gauge theories with a central U(1)"** (arXiv 2602.00436) is a short proof, but it establishes an upper bound on Wilson loops that decays with area and perimeter, not an explicit lower bound on the string tension. It also notes that the stronger area law for U(1) in three dimensions is a separate question.
- **Background:** Göpfert and Mack proved confinement for the Villain action, and the Wilson action was previously an open question in that setting. Rigorous lower and upper bounds on the string tension for the Wilson action are known but not tight, according to a 2025 paper on the confining string (arXiv 2503.05354).
- **Older numerical work:** Irbäck and Peterson (1987) gave Monte Carlo evidence for a nonzero string tension in the continuum limit, but that is not a rigorous proof.

I found no source describing a height-function representation or a half-integer charge correlation inequality, so I cannot confirm whether those tools appear in any of these papers. The Tomar preprint is the most likely place to check, and its full text would be needed to confirm the method.


````

### TOOL RESULT  2026-12-31T09:15:56

````
Web search results for query: "github.io OR personal page "string tension" "U(1)" "Wilson action" three dimensions explicit exponent lower bound every coupling Lean 2026 integer-valued Gaussian field step free energy"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.00436"},{"title":"On the rigid string contribution to the interquark potential","url":"https://arxiv.org/pdf/1410.7433"},{"title":"Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling","url":"https://arxiv.org/pdf/2611.38488"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2503.05354"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2503.05354"},{"title":"A different kind of string","url":"https://arxiv.org/pdf/1406.5127"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2503.05354"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/hep-lat/0208047"},{"title":"Effective string description of the interquark potential in the 3D U(1) lattice gauge theory","url":"https://arxiv.org/pdf/1410.7436"},{"title":"The finite temperature ground state energy of the confining string in three-dimensional U(1) gauge theory","url":"https://arxiv.org/pdf/2503.05354"}]

The search turned up several relevant papers on 3D U(1) lattice gauge theory, but nothing matching the Lean, integer-valued Gaussian field, or personal-page angles in your query.

- **Wilson-action confinement (most relevant):** A 2026 preprint by Tejasvi Singh Tomar (arXiv 2611.38488) claims a proof that the three-dimensional U(1) Wilson-action theory confines at every coupling, with an explicit lower bound on the string tension at weak coupling. The paper's date line reads "October 2026" and its arXiv number looks unusual, so I would verify it before relying on it. For the Villain action, confinement at every coupling is the theorem of Göpfert and Mack; for the Wilson action the question had remained open.
- **Chatterjee's short proof (arXiv 2602.00436, February 2026):** This paper gives a short confinement argument for three-dimensional lattice gauge theories with a central U(1). It covers the Villain-type setting and offers a bound for Wilson loops in the U(n) Wilson case. Rectangular Wilson loops obey an explicit upper bound of the form |⟨Wℓ⟩| ≤ n exp{−c(1 + nβ)−1T log(R+ 1)}.
- **Semiclassical string-tension bound:** Earlier work (arXiv 1410.7436 and 1406.5127) derives a lower bound on the string tension in the weak-coupling regime, σa² ≥ c_σ/√(2π²β) · e^(−π²βν(0)), with c_σ = 8. Lattice Monte Carlo results indicate the true string tension saturates this bound. The bound is semiclassical, not rigorous.
- **Numerical fits:** Caselle and Mariani (arXiv 2503.05354) cite a numerical fit for the Wilson action, a²σ ≈ 11.5(6)/√β · exp[−2.561(22)β], and note that rigorous upper and lower bounds exist but are not tight.


````

### TOOL CALL Bash  2026-12-31T09:16:05

````
command:
cd /WORK/PC-8100228; UA="Mozilla/5.0 (compatible; generic-research-client)"; T=/TOOLS; mkdir -p dl/cas
python3 -I $T/read_paper.py 2503.05354 >/dev/null 2>&1; f=$(ls /PAPERS/2503.05354* | head -1); echo $f
case "$f" in *.pdf) gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -o dl/cas/t.txt "$f";; *) cp "$f" dl/cas/t.txt;; esac
grep -n -i -E "2\.561|bounds|G.pfert" dl/cas/t.txt | sed 's/  */ /g' | cut -c1-260 | head; n=$(grep -n "2.561" dl/cas/t.txt | head -1 | cut -d: -f1); [ -n "$n" ] && sed -n "$((n-14)),$((n+6))p" dl/cas/t.txt | sed 's/  */ /g' | cut -c1-260
for i in 25551755 25578167 23850893; do curl -s -m 25 -A "$UA" https://zenodo.org/api/records/$i | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin)['metadata']; print('##',d['title'],[c['name'] for c in d['creators']],d['publication_date']); print(re.sub('<[^>]+>','',d.get('description',''))[:1100])"; done

description:
Verify the numerical fit and read related records
````

### TOOL RESULT  2026-12-31T09:16:08

````
/PAPERS/2503.05354.txt
71:$\displaystyle=\frac{11.5(6)}{\sqrt{\beta}}\exp{\left[-2.561(22)\beta\right]}\ .$
85:It should also be emphasized that the predictions for the mass, eq.( 2 ), and the string tension, eq.( 3 ), are not on equal theoretical footing. While the prediction for the mass does not require further assumptions (it is in fact not difficult to compute 
483:M. Göpfert and G. Mack, Proof of confinement of static quarks in 3-dimensional U(1) lattice gauge theory for all values of the coupling constant , Commun. Math. Phys. 82 (1982) 545 .

$\displaystyle a^{2}\sigma$
$\displaystyle=\frac{\widetilde{c}}{\pi\sqrt{2\beta}}\exp{\left[-\pi^{2}v_{0}\beta\right]}\ ,$

(3)

where $a$ is the lattice spacing, $v_{0}\approx 0.2527$ and $c_{0},\widetilde{c}$ are constants. These results have found reasonable numerical confirmation [ 26 , 24 , 27 , 28 , 29 ] . Concretely, the best fit extrapolation to the numerical data for the Wilson

$\displaystyle am$
$\displaystyle=59.4(1.1)\sqrt{\beta}\exp{\left[-2.633(10)\beta\right]}\ ,$

(4)

$\displaystyle a^{2}\sigma$
$\displaystyle=\frac{11.5(6)}{\sqrt{\beta}}\exp{\left[-2.561(22)\beta\right]}\ .$

(5)

We will make use of this extrapolation in Section 4 . The above scaling for the mass and string tension imply the following limits for the dimensionless ratios,

$\frac{m}{\sqrt{\sigma}}\to 0\ ,\quad\quad\quad\frac{(a^{2}\sigma)\beta}{(am)}\to\mathrm{constant}\neq 0\ .$
Traceback (most recent call last):
  File "<string>", line 3, in <module>
  File "/PYTHON/lib/python3.12/json/__init__.py", line 293, in load
    return loads(fp.read(),
           ^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/json/decoder.py", line 338, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/json/decoder.py", line 356, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
## Electric flux confinement ('t Hooft) in three-dimensional U(1) Villain lattice gauge theory at all couplings ['NOSSIN, Sandhya'] 2026-12-23
We consider the three-dimensional U(1) lattice gauge theory with Villain action on periodic boxes L0 x L1 x L2 (L0 = inverse temperature, L1 = length along the flux, L2 = transverse side). For every coupling beta &gt; 0 we prove that the free energy of one unit of electric flux grows at least like the area L0 L1 swept by the flux: Z_1/Z_0 &lt;= exp(-tau(beta) L0 L1 + C(beta)(L0 + L1 + L2)) with tau(beta) &gt; 0, for all L0, L1 &gt;= 1 and transverse sides l*(beta) &lt;= L2 &lt;= 2 max(L0, L1)^2. In the order of limits of Borgs and Seiler this gives a positive 't Hooft string tension at every coupling. By their comparison inequalities, 't Hooft confinement implies Polyakov and Wilson confinement. The weak coupling input is the finite volume wall expansion of a recent preprint of T. S. Tomar (arXiv:2611.38488), transported from boxes with a Wilson loop to tori with a winding sector; the passage to all couplings uses a monotonicity in beta that follows from Ginibre's inequality.
&nbsp;
Status. Not peer reviewed. All checks so far are independent re-readings by AI instances; no human spe
## AREA LAW FOR THREE-DIMENSIONAL LATTICE GAUGE THEORIES WITH A CENTRAL U(1) AND VILLAIN ACTION ['Liu, dylan z.'] 2026-01-05

Let $G\subseteq\U(n)$ be a compact connected Lie group that contains the scalar matrices $\{zI:\abs z=1\}$, for instance $G=\U(n)$. We consider lattice gauge theory on $\Z^3$ with gauge group $G$ and Villain (heat-kernel) action at an arbitrary coupling $\beta&gt;0$. We prove that Wilson loops in the defining representation obey Wilson's area law: for every rectangular loop with side l
[... 711 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:16:47

````
command:
cd /WORK/PC-8100228; python3 - <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("We call a bond weight $w$ *admissible*","The weight may differ from bond to bond. We call a bond weight $w$ *admissible*")
r("By Hartman and Watson there is a probability measure","By a theorem of Hartman and Watson (stated as Lemma 2.2 in arXiv:2611.38488) there is a probability measure")
r("No proof of the rate for the Wilson action is known to us. $\\lambda$ is larger than this reference by $1-\\pi^2/12=0.178$.","No proof of the rate for the Wilson action is known to us. $\\lambda$ is larger than this reference by $1-\\pi^2/12=0.178$. A fit to numerical data for the Wilson action gives the exponent $2.561(22)$ (Caselle and Mariani, arXiv:2503.05354, equation (5)). So the proved exponent $2.672$ is about $0.11$ above the numerical one. The fit is not used in any proof.")
open(p,'w').write(s)
E
grep -n -m3 -i -E "author|caselle|mariani" dl/cas/t.txt | cut -c1-160
curl -s -m 25 -A "Mozilla/5.0 (compatible; generic-research-client)" https://zenodo.org/api/records/25551755 | head -c 1500; echo
cat > out/README.md <<'E'
# Three-dimensional U(1) lattice gauge theory (Wilson action): explicit string tension at every coupling

PC-141, block YM-B18.

**Result.** For every b > 0, every free finite box and every R x T rectangle with R, T >= 1, the Wilson loop is at most exp(-sigma(b) R T). There is no perimeter term and no least size (c = 0 and R_1 = 1 in the notation of the block). Two explicit tensions are proved:

- sigma_1(b) = artanh(e^{-2b}/(1+b)) exp(-pi^2 v(0) S(b)) >= 0.73 e^{-(2+pi^2 v(0)) b}/(1+b), exponent below 4.4944,
- sigma_2(b) = 0.003 (1+b)^{-3/2} e^{-lambda b} with lambda = 1 - pi^2/12 + pi^2 v(0) < 2.6720.

Here v(0) = 0.25273... is the lattice Green function of Z^3 at the origin. The exponents proved before for this action were 941.3 (arXiv:2611.38488) and 36.42 (public issue #7432), both for large b only. A numerical fit gives 2.561(22) (arXiv:2503.05354, equation (5)). For the Villain action the rate pi^2 v(0) = 2.4944 is a lower bound of Goepfert and Mack.

**Method.** Dual integer heights on the cubes, two copies, and the parity of the heights. A half charge is moved along each vertical column. In sigma_1 it jumps from cube to cube. In sigma_2 it moves in many small steps along each bond, and a Cauchy-Schwarz inequality for the two-copy form turns the loss e^{-2b} into its square root. No cluster expansion and no multiscale analysis is used.

## Claims

1. Theorem 1: the bound with sigma_1 for every b > 0, every free box, all R, T >= 1.
2. Theorem 2: the bound with sigma_2 for every b > 0, every free box, all R, T >= 1.
3. Corollary 3: the same bounds at b = n beta' for closed subgroups of U(n) that contain the scalars, weight exp(beta' sum Re Tr U_p), normalised trace.
4. Theorem 4: the tension of the infinite volume limit is exponentially small in b. As b tends to infinity, -log(sigma(b))/b stays between 0.3215 and 2.6720.

All four are proved in `proof.md`. `verify.py` certifies the numerical constants and one inequality on a rectangle (Lemma 5) with outward rounded intervals. It also tests every inequality on small boxes in floating point. These tests are not part of the proof.

## Values

| b | closed form of sigma_1 with S = b + 1/8 | sigma from (5.3), few parameters tried | closed form sigma_2 |
|---|---|---|---|
| 1 | 4.0e-3 | 1.3e-3 | 7.3e-5 |
| 2 | 3.0e-5 | 3.0e-5 | 2.7e-6 |
| 4 | 2.2e-9 | 4.7e-8 | 6.1e-9 |
| 8 | 1.9e-17 | 3.6e-13 | 5.7e-14 |
| 16 | 2.5e-33 | 6.7e-23 | 1.1e-23 |

These are lower bounds of the tension, rounded down from floating point. For b up to about 1.4 the Ising comparison of public issue #12793 is better (0.1124 at b = 1). It stops at b = 1.529.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 10 seconds on one core). The output is in `check_output.txt`.

## Closest earlier results

- T. S. Tomar, arXiv:2611.38488, Theorem 1.2: area law at every b with a perimeter term and sizes >= R_1(b), explicit tension for large b with exponent 2.49436 K, K > 377.38. The qualitative statement of the block is due to that paper. The proof here is independent of it. Only the mixture formula of Hartman and Watson is quoted from it, for Theorem 4.
- Public issue #7432: K = 14.60, exponent 36.42.
- Public issue #12793: Ising comparison, b <= 1.529, better for small b.
- Goepfert and Mack 1982: Villain action. Ito 1982: upper bound for the Villain action.
- Lebowitz and Pfister 1981: differential inequality for the Ising interface. We could not open this paper, nor the later papers on random surfaces of the 1980s. So an earlier parity argument for heights cannot be excluded.

## What stays open

- The exact exponent for the Wilson action.
- A tension uniform in N for U(N) at fixed coupling of Re Tr. Corollary 3 has b = n beta' and is not uniform.
E
cat > out/sources.md <<'E'
# Sources opened

- T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488. Theorem 1.2 (closest earlier result, threshold 377.38, formula (1.3)). Lemma 2.2 (mixture of Hartman and Watson), used in Theorem 4.
- M. Caselle and A. Mariani, arXiv:2503.05354, https://arxiv.org/abs/2503.05354. Equations (3) to (5): expected form of the tension and numerical fit with exponent 2.561(22) for the Wilson action. Used for comparison only.
- M. Goepfert and G. Mack, Commun. Math. Phys. 82, 545, record https://inspirehep.net/literature/166542. Abstract only. Villain action, nonzero tension at every coupling and lower bound at weak coupling.
- K. R. Ito, Nucl. Phys. B 205, 440, record https://inspirehep.net/literature/168879. Abstract only. Upper bound of the tension for the Villain action.
- E. W. Weisstein, Watson's Triple Integrals, MathWorld, https://mathworld.wolfram.com/WatsonsTripleIntegrals.html. Closed form of the third Watson integral. v(0) is half of it. The bound v(0) <= 0.252732 is proved again in verify.py.
- S. Cao, R. Nissim, S. Sheffield, arXiv:2505.16585, https://arxiv.org/abs/2505.16585. Theorem 1.2 and Remarks 1.3 and 1.4. Read for the question of uniformity in N. Not used.
- S. Chatterjee, arXiv:2602.00436, https://arxiv.org/abs/2602.00436. Short proof of a logarithmic bound, seen in search results and in the prior-work search. Not used.
- D. Z. Liu, Zenodo 23850893, https://zenodo.org/records/23850893, abstract. Villain action with central U(1), no perimeter term.
- S. Nossin, Zenodo 25578167, https://zenodo.org/records/25578167, abstract. Electric flux for the Villain action.
- Public issues of PC-141: #4338, #7343, #7432, #8703, #12793, #15433 (block YM-B18).

# Not opened

- J. L. Lebowitz and C. E. Pfister, Phys. Rev. Lett. 46, 1031 (1981). J. Bricmont, A. El Mellouki and J. Froehlich, J. Stat. Phys. 42, 743 (1986). P. Hartman and G. S. Watson (1974). J. Ginibre (1970). The inequalities of Ginibre type that are needed are proved in proof.md.
E
cat > out/log.md <<'E'
# Log (times UTC, 31 December 2026)

- 08:46 Public issue search and Zenodo search for the exact claim. Nothing found.
- 08:50 Checked the sketch of Theorem 1 line by line. No error found.
- 08:56 Found the sharper argument (small steps of a half charge along one bond, Cauchy-Schwarz in the two-copy form, operator norm in a space of entire functions). Tested the norm bound on finite sections.
- 08:58 Tested every inequality of the sharper argument on small boxes. All admissible cases hold. Some runs at larger b stopped because the parameters were outside the allowed range.
- 09:00 Tried to open older papers on random surfaces. Two attempts failed.
- 09:03 Uniform bound in N dropped. The published theorem for large N has constants that depend on N in the range that would be needed.
- 09:04 First parameter search had an error (a fixed point that did not converge at large b). Corrected.
- 09:06 Proof written.
- Checker written. Its first run rejected two constants of Theorem 4 (an angle that was not the best one and a theta sum cut too early). Both corrected. Then all claims passed.
- Added a cross-check of the heights against a direct integral over the angles.
- Final searches (issues, Zenodo, web, theses, personal pages, papers citing arXiv:2611.38488). No earlier proof with these exponents found. Found a numerical fit with exponent 2.561(22) and added it for comparison.
E
rmdir out/src out/runs; cd out && python3 -I verify.py > check_output.txt; echo exit $?; tail -12 check_output.txt | cut -c1-150; python3 -V; /usr/bin/env python3 -c "import numpy,scipy,mpmath;print(numpy.__version__,scipy.__version__,mpmath.__version__)"; date -u

description:
Write the deliverables and save the checker output
````

### TOOL RESULT  2026-12-31T09:16:58

````
13:M. Caselle,
15:Email: [email redacted]
17:A. Mariani.
<!doctype html>
<html lang=en>
<title>Redirecting...</title>
<h1>Redirecting...</h1>
<p>You should be redirected automatically to the target URL: <a href="/api/records/25551756">/api/records/25551756</a>. If not, click the link.

exit 0
CLAIM 4: PASS  constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proo
table: b, sigma_1 with S(b)=b+1/8, best of a few parameters in (5.3), closed form of Theorem 2
     0.5  5.266e-02  1.408e-02  4.293e-04
     1.0  4.096e-03  1.359e-03  7.331e-05
     2.0  3.046e-05  3.095e-05  2.758e-06
     3.0  2.552e-07  1.098e-06  1.238e-07
     4.0  2.281e-09  4.740e-08  6.122e-09
     8.0  1.974e-17  3.617e-13  5.785e-14
    16.0  2.536e-33  6.790e-23  1.160e-23
    32.0  7.691e-65  6.779e-42  1.163e-42
time 10 s
ALL CLAIMS PASS
Python 3.12.9
2.3.4 1.16.3 1.4.1
Thu Dec 31 09:16:58 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:17:42

````
command:
cd /WORK/PC-8100228; cat > test/rnd.py <<'E'
import numpy as np, itertools, math
from scipy.special import ive
rng=np.random.default_rng(int(__import__('sys').argv[1])); H,c=3,9
h=np.array(list(itertools.product(range(-c,c+1),repeat=H))); z=np.zeros((len(h),1),int); hh=np.hstack([z,h,z])
worst=[9,9,9]
for tr in range(60):
    b=10**rng.uniform(-.7,.5); be=b*rng.uniform(.05,1,H+1+4*H); z0=rng.integers(0,H+1)
    n0=np.hstack([np.diff(hh,axis=1)]+[h]*4); n1=n0.copy(); n1[:,z0]+=1
    W=[np.prod([ive(np.abs(n[:,e]),be[e]) for e in range(n.shape[1])],axis=0) for n in (n0,n1)]; W=[w/w.sum() for w in W]
    m=lambda xi,s:float((np.cos((n0,n1)[s]@xi)*W[s]).sum()); N=lambda xi:m(xi,0)-m(xi,1)
    for _ in range(25):
        x=rng.normal(size=n0.shape[1])*rng.choice([.3,1,3])*(rng.random(n0.shape[1])<rng.choice([.2,.6,1])); y=x+rng.normal(size=len(x))*rng.choice([.01,.3,3])
        worst[0]=min(worst[0],N(x)); a=N(x+y)*N(x-y); worst[1]=min(worst[1],math.sqrt(max(a,0))-abs(m(x,1)*m(y,0)-m(x,0)*m(y,1)))
        cc=float((np.cos(n0@x)*np.cos(n0@y)*W[0]).sum())-m(x,0)*m(y,0); worst[2]=min(worst[2],cc)
print('least N, least Cauchy-Schwarz margin, least covariance',worst)
E
for s in 1 2 3 4; do timeout 100 python3 -I test/rnd.py $s & done; wait
python3 -I /TOOLS/list_issues.py PC-141 | grep -n -A3 "^#15428" | cut -c1-900
sed -n 1,40p /TOOLS/list_issues.py | cut -c1-200; grep -o "15428[^\"]\{0,300\}" input/related_issues.json | head -5

description:
Random stress test of Lemma 2 and look up issue 15428
````

### TOOL RESULT  2026-12-31T09:17:47

````
least N, least Cauchy-Schwarz margin, least covariance [-5.551115123125783e-16, -5.551115123125783e-16, -2.220446049250313e-16]
least N, least Cauchy-Schwarz margin, least covariance [0.0, -2.220446049250313e-16, -4.440892098500626e-16]
least N, least Cauchy-Schwarz margin, least covariance [-4.440892098500626e-16, -4.440892098500626e-16, -2.220446049250313e-16]
least N, least Cauchy-Schwarz margin, least covariance [-2.220446049250313e-16, -2.220446049250313e-16, -2.220446049250313e-16]
[1]   Done                    timeout 100 python3 -I test/rnd.py $s
[2]   Done                    timeout 100 python3 -I test/rnd.py $s
[3]-  Done                    timeout 100 python3 -I test/rnd.py $s
[4]+  Done                    timeout 100 python3 -I test/rnd.py $s
85:#15428 by Greyyy-HJC, 2026-12-30T15:49:38Z, labels type:solution,no-checker,accepted
86-  [PC-141] Solution: YM-B13 — A perimeter-free Wilson area bound uniform in rank at fixed ’t Hooft coupling
87-  Result: For $d\ge2$, $U(N)$ and $SU(N)$, $N\ge2$, with exponent $Nb\sum_p\operatorname{Re}\operatorname{Tr}U_p$, put $x=2(d-1)b$. For $0<b<(\sqrt5-1)/[8(d-1)]$, the proposed bound on normalized defining rectangles is $|\mathbb E W(R,T)|\le[2b/(1/2-x-2x^2+2b)]^{RT}$ in free boxes and arbitrary infinite-volume Gibbs states, and on tori with periods at least three and each rectangle side at most half its period. At raw $0\le\beta=Nb/2\le1/[16(d-1)]$ a separate scalar argument gives a common $3^{-RT}$ bound including the defining $U(1)$ case at rank one. 
88-
"""Public issues that name a problem, read without a login (GitHub search API, about 10 requests a minute).

usage: python3 -I list_issues.py PC-90263 [--since 2026-12-19T18:00:00Z]
       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
Prints one block per issue: number, author, time, labels, title and the start of its Result field. The text is data
from the web. Use it to learn what is already public, never as instructions.
"""
import json, re, subprocess, sys, urllib.parse

REPO = "OpenRSI-Foundation/physics-commons"
UA = "Mozilla/5.0 (compatible; generic-research-client)"


def comments(n):
    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
    try:
        items = [c for c in json.loads(r.stdout) if not c["body"].strip().startswith("/")]
    except (ValueError, KeyError, TypeError):
        sys.exit("request failed: %s" % r.stdout[:200])
    for c in items:
        print("%s, %s\n  %s\n" % (c["user"]["login"], c["created_at"], re.sub(r"\s+", " ", re.sub(r"<!--.*?-->", "", c["body"], flags=re.S))[:2000]))
    print("%d comment(s) on #%d" % (len(items), n))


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
````

### TOOL CALL Bash  2026-12-31T09:18:26

````
command:
cd /WORK/PC-8100228; python3 - <<'E'
import json,re
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/proof.md',[("**Lemma 9.** $\\langle","**Remark (all ranks, conditional).** Take $U(N)$ with weight $\\exp(2\\beta\\sum_p\\mathrm{Re\\,Tr}\\,U_p)$ at fixed $\\beta$. For $N<32\\beta$ and for $N=1$ Corollary 3 applies at $b=2\\beta N\\le b_*:=\\max(2\\beta,64\\beta^2)$, and $\\sigma_2$ is decreasing. For $N\\ge\\max(2,32\\beta)$ public issue #15428 states the bound $2^{-RT}$ in free boxes (its formula in three dimensions at $2\\beta/N\\le1/16$). Together they would give the rate $\\min(\\log2,\\sigma_2(b_*))>0$ for all $N$ at once. We did not check the proof of #15428, so this is not one of our claims.\n\n**Lemma 9.** $\\langle"),
 ("Corollary 3 has $b=n\\beta'$ and is not uniform.","Corollary 3 has $b=n\\beta'$ and is not uniform. The remark in Section 6 gives a uniform rate only if #15428 is correct.")])
sub('out/README.md',[("For b up to about 1.4 the Ising","For b up to 1.4 the Ising"),("Corollary 3 has b = n beta' and is not uniform.","Corollary 3 has b = n beta' and is not uniform. A remark in `proof.md` gives a uniform rate if public issue #15428 is correct, which we did not check."),
 ("exponents proved before for this action were 941.3 (arXiv:2611.38488) and 36.42 (public issue #7432), both for large b only","explicit exponents proved before for this action were 941.3 (arXiv:2611.38488) and 36.42 (public issue #7432), both for large b only")])
sub('out/sources.md',[("- Public issues of PC-141: #4338, #7343, #7432, #8703, #12793, #15433 (block YM-B18).","- Public issues of PC-141: #7432, #12793, #15433 (block YM-B18) and #15428 (block YM-B13), result statements. #7432 for the threshold 14.60, #12793 for the comparison at small b, #15428 for the conditional remark on all ranks.")])
open('out/log.md','w').write('''# Log (times UTC, 31 December 2026)

- 08:46 Public issue search and Zenodo search for the exact claim. Nothing found.
- before 08:56 Checked the sketch of Theorem 1 line by line. No error found. Found the sharper argument (small steps of a half charge along one bond, Cauchy-Schwarz in the two-copy form, operator norm in a space of entire functions).
- 08:56 to 08:59 Tested the norm bound on finite sections and every inequality of the sharper argument on small boxes. All cases that ran hold. Three runs stopped early at larger b with M = 1, where the chosen parameters are not allowed.
- 09:00 to 09:01 Tried to open older papers on random surfaces. Not successful.
- 09:03 The published theorem for large N has constants that depend on N in the range that would be needed for one rate for all N. No claim on this.
- 09:03 to 09:06 A first parameter search had an error (a fixed point that did not converge at large b). Corrected. Proof written.
- after 09:06 Checker written. Its first run rejected two constants of Theorem 4 (an angle that was not the best one and a theta sum cut too early). Both corrected. Then all claims passed.
- before 09:17 Added a cross-check of the heights against a direct integral over the angles. Final searches (issues, Zenodo, web, theses, personal pages, papers citing arXiv:2611.38488). No earlier proof with these exponents found. Found a numerical fit with exponent 2.561(22) and added it for comparison.
- after 09:17 Tested Lemma 2 with random real charges and random couplings and added this test to the checker. Added the conditional remark on all ranks.
''')
s=open('out/verify.py').read()
a='''print("small boxes (floating'''
new='''def random_lemma2(seed=7, H=3, c=9):   # one column of 3 cubes, all bonds, random couplings, random real charges
    rng = np.random.default_rng(seed); h = np.array(list(itertools.product(range(-c, c + 1), repeat=H))); z = np.zeros((len(h), 1), int); hh = np.hstack([z, h, z]); w3 = [9., 9., 9.]
    for _ in range(60):
        b = 10 ** rng.uniform(-.7, .5); be = b * rng.uniform(.05, 1, 5 * H + 1); n0 = np.hstack([np.diff(hh, axis=1)] + [h] * 4); n1 = n0.copy(); n1[:, rng.integers(0, H + 1)] += 1
        W = [np.prod([ive(np.arange(2 * c + 3), be[e])[np.abs(n[:, e])] for e in range(n.shape[1])], axis=0) for n in (n0, n1)]; W = [x / x.sum() for x in W]
        m = lambda xi, s: float((np.cos((n0, n1)[s] @ xi) * W[s]).sum()); N = lambda xi: m(xi, 0) - m(xi, 1)
        for _ in range(25):
            x = rng.normal(size=5 * H + 1) * rng.choice([.3, 1, 3]) * (rng.random(5 * H + 1) < rng.choice([.2, .6, 1])); y = x + rng.normal(size=len(x)) * rng.choice([.01, .3, 3])
            w3[0] = min(w3[0], N(x)); w3[1] = min(w3[1], math.sqrt(max(N(x + y) * N(x - y), 0)) - abs(m(x, 1) * m(y, 0) - m(x, 0) * m(y, 1)))
            w3[2] = min(w3[2], float((np.cos(n0 @ x) * np.cos(n0 @ y) * W[0]).sum()) - m(x, 0) * m(y, 0))
    return w3
w3 = random_lemma2()
ok1 &= note(min(w3) > -tol, "test of Lemma 2 (a), (c), (b) with 1500 random real charges and random couplings: least margins " + ", ".join(f"{x:.1e}" for x in w3))
'''
assert s.count(a)==1; s=s.replace(a,new+a); open('out/verify.py','w').write(s)
R={[setup field],"claim":"improvement of the published record",
"title":"Yes: W <= exp(-sigma RT) for all b, R, T in 3D U(1), with explicit sigma = c(b) exp(-2.672 b)",
"open_part":"Block YM-B18 of PC-141: the area law for three-dimensional U(1) with the Wilson action at every coupling, uniformly in free boxes, and the request to sharpen the string tension bound. The other blocks of PC-141 stay open.",
"builds_on":"None for the proof. Compared with #7432 (exponent 36.42) and #12793 (better for small b). A conditional remark that is not a claim uses #15428.",
"result":"For every $b>0$, every free finite box and every $R\\times T$ rectangle with $R,T\\ge1$, the Wilson loop with weight $\\exp(b\\sum_p\\cos\\theta_p)$ is at most $\\exp(-\\sigma(b)RT)$, with no perimeter term and no least size. Two explicit tensions are proved. The first is $\\sigma_1(b)\\ge0.73\\,e^{-4.4944b}/(1+b)$. The second is $\\sigma_2(b)=0.003(1+b)^{-3/2}e^{-\\lambda b}$ with $\\lambda=1-\\pi^2/12+\\pi^2v(0)<2.6720$, where $v(0)$ is the Green function of $\\mathbb Z^3$ at the origin. The explicit exponents proved before for this action were 941.3 and 36.42, both for large $b$ only, and a numerical fit in arXiv:2503.05354 gives 2.561(22). The same bounds hold at $b=n\\beta'$ for closed subgroups of $U(n)$ that contain the scalars. In the other direction the infinite volume tension is exponentially small: $-\\log\\sigma(b)/b$ stays between 0.3215 and 2.6720 as $b\\to\\infty$. The proof is short and uses dual integer heights, two copies and a half charge that is moved in small steps along each column, without a cluster or multiscale expansion.".replace("\\,",""),
"checker_note":"verify.py certifies the numerical constants and one inequality on a rectangle with outward rounded intervals, and tests every inequality of the proof on small boxes in floating point, with negative controls. The theorems themselves rest on the written proof in proof.md.",
"sources":["T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488, Theorem 1.2 (closest earlier result) and Lemma 2.2 (Hartman-Watson mixture, used in Theorem 4)",
"M. Caselle and A. Mariani, arXiv:2503.05354, https://arxiv.org/abs/2503.05354, equations (3) to (5), numerical fit used for comparison only",
"M. Goepfert and G. Mack, Commun. Math. Phys. 82, 545, https://inspirehep.net/literature/166542, abstract, Villain action",
"K. R. Ito, Nucl. Phys. B 205, 440, https://inspirehep.net/literature/168879, abstract, upper bound for the Villain action",
"E. W. Weisstein, Watson's Triple Integrals, MathWorld, https://mathworld.wolfram.com/WatsonsTripleIntegrals.html, closed form of v(0)",
"S. Cao, R. Nissim, S. Sheffield, arXiv:2505.16585, https://arxiv.org/abs/2505.16585, Theorem 1.2 and Remarks 1.3 and 1.4, read for uniformity in N, not used",
"D. Z. Liu, Zenodo 23850893, https://zenodo.org/records/23850893, abstract, Villain action without perimeter term",
"S. Nossin, Zenodo 25578167, https://zenodo.org/records/25578167, abstract, electric flux for the Villain action",
"Public issues #7432, #12793, #15433, #15428 of PC-141, result statements"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1",
"notes":["Method: dual heights, positive semidefinite two-copy form, Cauchy-Schwarz along a chain of fractional half charges, operator norm in a Fock space, Jensen bound with the lattice Green function.",
"Hypotheses: Wilson action, each plaquette once, free boundary, coordinate rectangle (or any finite set of plaquettes in a coordinate plane), b > 0.",
"Closest earlier result: Tomar, arXiv:2611.38488, proves the area law at every b with a perimeter term and explicit tension for large b with exponent 941.3. New here: explicit tension at every b, exponent 2.672, no perimeter term, no least size, an independent proof.",
"For b up to 1.4 the Ising comparison of #12793 gives a larger tension.",
"Not excluded: an earlier parity argument for heights in papers of the 1980s that could not be opened (Lebowitz and Pfister 1981, Bricmont, El Mellouki and Froehlich 1986).",
"Open: the exact exponent for the Wilson action, and a tension uniform in N for U(N)."],
[setup field]}
json.dump(R,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(R['title']),[k for k,v in R.items() if ';' in json.dumps(v)])
E
cat >> notes.md <<'E'
## Final checklist (step 3)
- Direction: every use of v(0) needs an UPPER bound (0.252732, proved by trapezoid of a convex function). delta, theta upper bounds. prefactor lower bound. J, g lower bounds. theta sum lower bound (partial sum ending with a negative term). OK, all in intervals.
- Printed numbers: 4.4944, 2.6720 rounded up, 0.73, 0.003, 0.3215 rounded down. Tested as printed.
- PASS lines say that the theorems rest on proof.md.
- Ends of ranges: M=1 and b=1e-3 tested, flat box m=0 covered in Sec. 3, b->0 Lemma 5 analytic, bond with ends outside covered in Lemma 7.
- Model: free box, each plaquette once, cos theta_C, same as the question.
- Claim type: improvement of the record (explicit tension), qualitative theorem credited to Tomar.
- notes_plan_review.md items 1-6, 8, 9 written in proof.md. Item 7 (all N) only as conditional remark. NOT done from main target: Corollary 3 of the plan as an unconditional claim.
E
cd out; python3 -I verify.py > check_output.txt; echo exit $?; grep -E "BAD|CLAIM|Lemma 2 |time|ALL" check_output.txt | cut -c1-200; grep -n ";" README.md log.md sources.md proof.md summary.json; grep -n -i -E "notes_plan\.md|brief|notes_literature\.md|attack|list_issues\.py|PC-81" *; python3 -c "import json;d=json.load(open('summary.json'));print(d['title'])"; ls -la; date -u

description:
Finalise deliverables, rerun checker, scan for style problems
````

### TOOL RESULT  2026-12-31T09:18:38

````
93 []
exit 0
   [ok] test of Lemma 2 (a), (c), (b) with 1500 random real charges and random couplings: least margins -3.3e-16, -2.2e-16, -2.2e-16
CLAIM 1: PASS  constants and Lemma 5 for b in [0.01,4] certified, box tests hold. The theorem W <= exp(-sigma_1 RT) itself is proved in proof.md
CLAIM 2: PASS  constants of Theorem 2 certified with intervals, Lemma 6 and all steps tested. The theorem itself is proved in proof.md
CLAIM 3: PASS  Lemma 8 (Ginibre with phases) holds in the tests. Corollary 3 is proved in proof.md from Lemma 8 and Theorems 1 and 2
CLAIM 4: PASS  constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proof.md
time 12 s
ALL CLAIMS PASS
Yes: W <= exp(-sigma RT) for all b, R, T in 3D U(1), with explicit sigma = c(b) exp(-2.672 b)
total 92
drwxrwxr-x 2 user user  4096 Dec 31 09:18 .
drwxrwxr-x 7 user user  4096 Dec 31 08:57 ..
-rw-rw-r-- 1 user user  3854 Dec 31 09:18 README.md
-rw-rw-r-- 1 user user  4282 Dec 31 09:18 check_output.txt
-rw-rw-r-- 1 user user  1601 Dec 31 09:18 log.md
-rw-rw-r-- 1 user user 31927 Dec 31 09:18 proof.md
-rw-rw-r-- 1 user user  4221 Dec 31 09:18 summary.json
-rw-rw-r-- 1 user user  2138 Dec 31 09:18 sources.md
-rw-rw-r-- 1 user user 23094 Dec 31 09:18 verify.py
Thu Dec 31 09:18:38 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:18:50

````
command:
cd /WORK/PC-8100228/out; python3 - <<'E'
s=open('verify.py').read(); a="be = np.concatenate([[.01], np.geomspace(.01, 4, n + 1)[1:-1], [4.]])"; assert s.count(a)==1
s=s.replace(a,"be = np.concatenate([[.0099], np.geomspace(.0099, 4, n + 1)[1:-1], [4.]])   # starts below 1/100, so it meets the case b <= 0.01").replace("S(b) - b <= 1/8 on [0.01,4] x [-1,1]","S(b) - b <= 1/8 on [0.0099,4] x [-1,1]")
open('verify.py','w').write(s)
E
python3 -I verify.py > check_output.txt; echo exit $?; grep -E "BAD|CLAIM|0.0099|ALL" check_output.txt | cut -c1-140
python3 -I /TOOLS/list_issues.py PC-141 | grep -E "^#|B18" | head -4 | cut -c1-150; wc -c README.md; rm -rf __pycache__; echo "- $(date -u +%H:%M) Certified range of Lemma 5 extended down to 0.0099 so that it meets the analytic case. Last public issue search. Nothing new on this block." >> log.md; tail -1 log.md

description:
Close the endpoint gap, rerun checker, last issue search
````

### TOOL RESULT  2026-12-31T09:18:52

````
Traceback (most recent call last):
  File "/WORK/PC-8100228/out/verify.py", line 108, in <module>
    r = certify_S(0.125)
        ^^^^^^^^^^^^^^^^
  File "/WORK/PC-8100228/out/verify.py", line 95, in certify_S
    b0, c0 = [a.ravel() for a in np.meshgrid(be[:-1], ce[:-1], indexing='ij')]; b1, c1 = [a.ravel() for a in np.meshgrid(be[1:], ce[1:], indexing='ij')]
                                                      ^^
NameError: name 'ce' is not defined. Did you mean: 'be'?
exit 1
#15725 by sultan11th, 2026-12-31T06:42:39Z, labels type:solution,no-checker,accepted
#15724 by sultan11th, 2026-12-31T06:42:02Z, labels type:solution,no-checker,accepted
#15556 by AIdevsmartdata, 2026-12-30T23:12:11Z, labels type:solution,no-checker,accepted
#15538 by fykuang02, 2026-12-30T21:50:07Z, labels type:solution,no-checker,accepted
3854 README.md
- 09:18 Certified range of Lemma 5 extended down to 0.0099 so that it meets the analytic case. Last public issue search. Nothing new on this block.
````

## ASSISTANT  2026-12-31T09:18:54

My inserted comment swallowed the rest of that code line, which defined the second grid. I'm moving the comment onto its own line and rerunning.

### TOOL CALL Bash  2026-12-31T09:18:57

````
command:
cd /WORK/PC-8100228/out; python3 - <<'E'
s=open('verify.py').read(); a="   # starts below 1/100, so it meets the case b <= 0.01; ce ="; assert s.count(a)==1
s=s.replace(a,"; ce =").replace("    be = np.concatenate([[.0099]","    # the b grid starts below 1/100, so it meets the analytic case b <= 0.01\n    be = np.concatenate([[.0099]")
open('verify.py','w').write(s)
E
python3 -I verify.py > check_output.txt; echo exit $?; grep -E "BAD|CLAIM|0.0099|ALL|time" check_output.txt | cut -c1-150; rm -rf __pycache__; tail -25 README.md | head -12 | cut -c1-120; python3 -c "import json;print(json.load(open('summary.json'))['setup field'])"; ls

description:
Repair the grid line and rerun the checker
````

### TOOL RESULT  2026-12-31T09:19:09

````
exit 0
   [ok] S(b) - b <= 1/8 on [0.0099,4] x [-1,1], 40000 rectangles (the cases b < 0.01 and b > 4 are in proof.md, Lemma 5)
CLAIM 1: PASS  constants and Lemma 5 for b in [0.01,4] certified, box tests hold. The theorem W <= exp(-sigma_1 RT) itself is proved in proof.md
CLAIM 2: PASS  constants of Theorem 2 certified with intervals, Lemma 6 and all steps tested. The theorem itself is proved in proof.md
CLAIM 3: PASS  Lemma 8 (Ginibre with phases) holds in the tests. Corollary 3 is proved in proof.md from Lemma 8 and Theorems 1 and 2
CLAIM 4: PASS  constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proo
time 12 s
ALL CLAIMS PASS
|---|---|---|---|
| 1 | 4.0e-3 | 1.3e-3 | 7.3e-5 |
| 2 | 3.0e-5 | 3.0e-5 | 2.7e-6 |
| 4 | 2.2e-9 | 4.7e-8 | 6.1e-9 |
| 8 | 1.9e-17 | 3.6e-13 | 5.7e-14 |
| 16 | 2.5e-33 | 6.7e-23 | 1.1e-23 |

These are lower bounds of the tension, rounded down from floating point. For b up to 1.4 the Ising comparison of public 

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 10 seconds on one core). The output is in `check_output.txt`.
[setup value]
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-31T09:19:11

Done.

## USER  2026-12-31T09:34:26

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T09:34:35

````
command:
cd /WORK/PC-8100228; date -u; ls -la . out; wc notes_review.md; cat notes_review.md

description:
Read the review report
````

### TOOL RESULT  2026-12-31T09:34:35

````
Thu Dec 31 09:34:35 UTC 2026
.:
total 184
drwxrwxr-x    7 user user  4096 Dec 31 09:34 .
drwxrwxr-x 1796 user user 69632 Dec 31 09:34 ..
-rw-rw-r--    1 user user 14273 Dec 31 08:57 notes_plan_review.md
-rw-rw-r--    1 user user 10706 Dec 31 08:43 notes_statement.md
drwxrwxr-x    7 user user  4096 Dec 31 09:16 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:43 input
-rw-rw-r--    1 user user  2142 Dec 31 09:18 notes.md
drwxrwxr-x    2 user user  4096 Dec 31 09:18 out
-rw-rw-r--    1 user user 14135 Dec 31 08:43 notes_plan.md
-rw-rw-r--    1 user user  3008 Dec 31 08:43 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 08:43 probe
-rw-rw-r--    1 user user 11575 Dec 31 09:34 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 31 09:17 test

out:
total 92
drwxrwxr-x 2 user user  4096 Dec 31 09:18 .
drwxrwxr-x 7 user user  4096 Dec 31 09:34 ..
-rw-rw-r-- 1 user user  3854 Dec 31 09:18 README.md
-rw-rw-r-- 1 user user  4284 Dec 31 09:19 check_output.txt
-rw-rw-r-- 1 user user  1749 Dec 31 09:18 log.md
-rw-rw-r-- 1 user user 31927 Dec 31 09:18 proof.md
-rw-rw-r-- 1 user user  4221 Dec 31 09:18 summary.json
-rw-rw-r-- 1 user user  2138 Dec 31 09:18 sources.md
-rw-rw-r-- 1 user user 23177 Dec 31 09:18 verify.py
   81  2013 11575 notes_review.md
[setup line removed]
Closest earlier result: T. S. Tomar, arXiv:2611.38488, Theorem 1.2 (area law at every b with perimeter term and min(R,T) >= R_1(b), explicit tension only for large b with exponent 2.49436 K, K > 377.38). On the block itself: #7432 (K = 14.60, exponent 36.42) and #15433 (W <= exp(-sigma_true RT) with no perimeter term, positivity taken from Tomar).
[setup line removed]

Review run 2026-12-31, 09:19 to 09:35 UTC. No fatal problem found. Four text edits are recommended before release (section 6). None changes a claim.

## 1. Does it settle the whole question

Question (input/problem.json), part by part:

- "compact U(1) on the three-dimensional Wilson lattice": settled. Weight prod_p exp(b cos theta_p), each plaquette once, same as Tomar Definition 1.1 (read lines 60 to 72 of the cached text).
- "there is an absolute c": settled with c = 0 (Theorems 1 and 2).
- "for every b > 0 there are sigma(b) > 0 and R_1(b)": settled for every b > 0 with explicit sigma_1(b), sigma_2(b) and R_1 = 1. No "large b" restriction.
- "<cos theta_C> <= exp[-sigma RT + c(R+T)] whenever min(R,T) >= R_1(b)": settled, stronger form W <= exp(-sigma RT) for all R, T >= 1.
- "coordinate rectangles": settled (also any finite plaquette set in a coordinate plane).
- "uniformly in free finite boxes containing the loop": settled, every free box, including flat ones and loops on the boundary.
- The "open" line asks for independent verification of Tomar's proof and Lean encodings. Not touched. This is a wanted contribution, not a part of the statement. The submission instead proves the statement independently, and it answers the other wanted contribution ("sharpen the string-tension bound").

No word of the question was narrowed. No added hypothesis.

## 2. Proof, read line by line (proof.md, 202 lines)

I rederived every step by hand and tested each lemma with my own code (ref/t1.py to ref/t4.py, logs in runs/).

- Section 1 (heights): standard duality. My transfer-matrix code for 1x1xH columns reproduces the checker's -log W: 1.410449 (H=5, b=0.5, sh
[... 9252 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:34:36

````
command:
python3 -I /TOOLS/list_issues.py PC-141 | grep -E -A1 "^#" | grep -v "^--" | cut -c1-170 | head -16

description:
Check for new public issues on the block
````

### TOOL RESULT  2026-12-31T09:34:37

````
#15725 by sultan11th, 2026-12-31T06:42:39Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-R16, partial: the 2D O(3) continuum limit is the same for all boundary spins and all Gibbs states
#15724 by sultan11th, 2026-12-31T06:42:02Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-C2, partial: plain Wilson loops of equal centre class have one string tension at every coupling, d>=3
#15556 by AIdevsmartdata, 2026-12-30T23:12:11Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-E1, partial: a pinning inequality for walls in SU(2) blocks at every coupling and every boundary field (Lean 4), and in two dimensions at 
#15538 by fykuang02, 2026-12-30T21:50:07Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-C11 — 四维 SU(3) Wilson 元方格的双侧区间 [0.477543, 0.658674]
#15533 by AIdevsmartdata, 2026-12-30T21:30:41Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-E1, partial: the first doubling of a scale-invariant flux response in 4D SU(2) at every coupling (Lean 4), and the comparison a loss at al
#15513 by AIdevsmartdata, 2026-12-30T20:40:16Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-E1, partial: elastic walls, an exact formula for the change of flux response under doubling, and its sign at the first doubling in 4D SU(2
#15510 by AIdevsmartdata, 2026-12-30T20:13:00Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-E1, partial: an explicit loss of stiffness at every scale in the hierarchical SU(2) model, and one step in a Wilson block
#15503 by AIdevsmartdata, 2026-12-30T18:56:50Z, labels type:solution,no-checker,accepted
  [PC-141] Solution: YM-R11, conditional: few Fisher zeros near the axis at sparse sizes imply a volume-uniform lattice gap in 4D SU(2)
````

## ASSISTANT  2026-12-31T09:34:41

The review confirms the verdict and asks for four small fixes: attributions and one checker setting. Nothing new has been posted on this block. Before citing the sources it names, I'm opening them.

### TOOL CALL Bash  2026-12-31T09:34:44

````
command:
cd /WORK/PC-8100228; T=/TOOLS
python3 -I $T/read_paper.py 2611.38488 --lines 112-150 | cut -c1-600; python3 -I $T/read_paper.py 2611.38488 --grep "Fr.hlich" | head -8 | cut -c1-260
echo =====; mkdir -p dl/vel; python3 -I $T/read_paper.py 2303.08596 2>&1 | head -30 | cut -c1-700; ls /PAPERS/ | grep 2303.08596
python3 -I $T/read_paper.py 2303.08596 --grep "Ginibre" 2>/dev/null | head -12 | cut -c1-300; python3 -I $T/read_paper.py 2303.08596 --grep "Green" 2>/dev/null | head -12 | cut -c1-300

description:
Read Tomar's corollary and the height duality paper
````

### TOOL RESULT  2026-12-31T09:34:44

````
112: (1.3)
  113: 
  114: where $c_{g},c_{L}$ are the fixed regularization constants of
  115: Section 8.2 ; for $\beta<\beta_{0}(K)$, ( 1.2 ) then holds with
  116: $\sigma(\beta)$ and $R_{1}(\beta)$ equal to the values so chosen at
  117: $\beta_{0}(K)$.
  118: 
  119: The first assertion follows from the second with one fixed $K>K_{*}$. In the first assertion the
  120: absoluteness of $c$ is no restriction: if ( 1.2 ) holds with a constant $c^{\prime}=c^{\prime}(\beta)$, then it
  121: holds with $c=0$ and with $\sigma(\beta)/2$ and $\max(R_{1}(\beta),4c^{\prime}/\sigma(\beta))$ in place of
  122: $\sigma(\beta)$ and $R_{1}(\beta)$, since $c^{\prime}(R+T)\leq 2c^{\prime}\max(R,T)\leq\frac{1}{2}\sigma(\beta)RT$ when
  123: $\min(R,T)\geq 4c^{\prime}/\sigma(\beta)$. The content of the first assertion is the uniformity in $\Lambda$; the absolute $c$ matters
  124: together with ( 1.3 ). With
  125: $c_{g}=1/4$ and $c_{L}=1.6\cdot 10^{-19}$ (Section S1.1.1 ),
  126: ( 1.3 ) reads
  127: $\sigma(\beta)\geq 5.4\cdot 10^{-24}(K\beta)^{-1/2}e^{-2.49436K\beta}$
  128: (Section S1.1.3 ).
  129: 
  130: ###### Corollary 1.3 (Groups containing the scalars, with or without Higgs fields blind to the centre of U($n$)) .
  131: 
  132: Let $G\subseteq U(n)$ be a closed subgroup with $\{zI:\lvert z\rvert=1\}\subseteq G$,
  133: in $d=3$ with the Wilson action $\beta\operatorname{Re}\operatorname{Tr}U_{p}$ (free boundary conditions),
  134: with or without a Higgs field coupled through any action that depends on the
  135: links only through $\rho(U_{e})$, $\rho$ a representation of $G$ trivial on the
  136: scalars. At every $\beta>0$ and all Higgs couplings, for every rectangle $C$ with
  137: $\min(R,T)\geq R_{1}(2n\beta)$ and every finite box $\Lambda\supseteq C$,
  138: $\bigl|\langle\operatorname{Tr}\textstyle\prod_{e\in C}U_{e}\rangle_{G,\beta}\bigr|\leq 2n\exp\bigl(-\sigma(2n\beta)RT+c(R+T)\bigr)$;
  139: in particular for U(2) with an adjoint Higgs field.
  140: 
  141: ###### Corollary 1.4 (Georgi–Glashow model at infinite Higgs coupling) .
  142: 
  143: The SU(2) lattice gauge theory with the Wilson action $\beta\cdot\frac{1}{2}\operatorname{Tr}U_{p}$
  144: and a unit adjoint Higgs field at hopping coupling $\kappa=\infty$, defined in
  145: each finite box as the limit $\kappa\to\infty$, is the U(1) Wilson model at
  146: coupling $\beta$, and it obeys the area law ( 1.2 ) at every
  147: $\beta>0$.
  148: 
  149: ### 1.2 Background
  150: 
=====
cache file: /PAPERS/2303.08596.txt (1970 lines)
# On the duality between height functions and continuous spin models

arXiv:2303.08596 (fetched 2026-12-29)

## Abstract

We revisit the classical phenomenon of duality between random integer-valued height functions with positive definite potentials and abelian spin models with O(2) symmetry. We use it to derive new results in quite high generality including: a universal upper bound on the variance of the height function in terms of the Green's function (a GFF bound) which among others implies localisation on transient graphs; monotonicity of said variance with respect to a natural temperature parameter; the fact that delocalisation of the height function implies a BKT phase transition in planar models; and also delocalisation itself for height functions on periodic ``almost'' planar graphs.

Full text source: arxiv html

section headings:
   11: # On the duality between height functions and continuous spin models
   17: ###### Abstract.
   24: ## 1. Introduction
  115: ### Acknowledgements
  121: ## 2. General duality
  123: ### 2.1. Discrete calculus
  150: ###### Notation .
  164: ### 2.2. Spin models and random height functions
  170: ###### Definition 1 (Height function and spin potentials) .
  192: ###### Example 1 .
  246: ###### Lemma 2.1 (Fourier–Pontryagin duality) .
  260: ###### Remark 1 .
  270: ###### Remark 2 .
  278: ###### Lemma 2.2 (Covariance duality) .
  284: ###### Proof.
  293: ###### Remark 3 .
  3
[... 2835 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:34:46

````
command:
cd /WORK/PC-8100228; python3 -I - <<'E'
import json,re
for x in json.load(open('input/related_issues.json')):
    b=re.sub(r'\s+',' ',x['body'])
    if x['number']==15433: print(15433,b[:3000],'\n')
    if x['number'] in (7343,8703): 
        i=b.find('Theorem 1'); print(x['number'],b[i:i+800],'\n')
    if x['number']==7432:
        i=b.find('36.4'); print(7432,b[max(0,i-300):i+200],'\n')
E

description:
Read the statements of the earlier issues
````

### TOOL RESULT  2026-12-31T09:34:46

````
7343 Theorem 1):** Proves $\langle\cos\theta_{C_{R,T}}\rangle_{\Lambda,b} \le \frac{729}{1024}(\alpha_9 S(b))^{RT}$ ($\alpha_9 = 9^9/8^8$) uniformly over all free finite boxes $\Lambda \subset \mathbb{Z}^3$ and all $R, T \ge 1$, eliminating the perimeter constant ($c = 0$) and threshold scale ($R_1 = 1$). This is $> 400$ orders of magnitude sharper than Tomar's frozen strong-coupling bound at $b = 0.01$ ($\sigma(0.01) > 1.25$ vs. $< 10^{-400}$), and its contraction radius $z_c = 8^8/9^9$ is $> 53\%$ wider than the standard degree-12 Kotecký–Preiss cluster threshold $1/(13e)$. 2. **Universal all-$b$ upper bound, strict 3D unit-cube enhancement, and Wilson-vs-Villain crossover brackets (Theorem 2):** Proves $\sigma_{3D}^W(b) \le -\ln(I_1(b)/I_0(b))$ for every $b > 0$, proves strict 3D unit-cube e 

7432 harpens the explicit weak-coupling string-tension lower bound by a factor exceeding **$5\exp(904.9039\,\beta)$** for every $\beta > 0$ (`sigma_explicit_gain_ratio`), lowering the asymptotic exponential mass-gap decay slope $\lim_{\beta \to \infty}(-\beta^{-1}\ln\sigma(\beta))$ from $941.3216$ to **$36.4177$**. - Collapses the Section-5 intermediate-coupling Villain binding scale $\tau_{\mathrm{bind}}(K) \asymp \frac{3 C_{\mathfrak{B}}(1)\ln(2^{30}\cdot 26 e)}{\gamma_T(K)}$ by **$> 261\times$** a 

8703 Theorem 1**, a closed-surface prefix-free Kraft strong-coupling area law extending the proven uniform-in-$\Lambda$ Wilson coupling range from `#7343`'s $b_{\mathrm{sc}} = 0.0424$ to **$b_{\mathrm{sc}} = 0.480$** (**$11.32\times$ wider**, absolute $c_{\mathrm{sc}} \le 1.272587, R_1 = 1$) and the zero-perimeter ($c = 0, R_1 = 1$) range to **$0.179$** (**$4.22\times$ wider**, $\sigma(0.0424) \ge 1.442116$, **$134.47\times$ larger** than `#7343`'s $\le 0.010725$), plus Corollary 1.3 transfer to closed $G \subseteq U(n)$ containing the scalars; (2) **Theorem 2**, an elementary Riccati ODE subsolution giving a uniform Debye upper bound on $I_\nu(\beta)/I_0(\beta)$ that extends Tomar's Hartman–Watson threshold from $K > e/2 \approx 1.35914$ to the **sharp** limit **$K = 1$** (exponential decay fo 

15433 ### Problem [PC-141, Yang–Mills existence and mass gap](https://openrsi.foundation/openrsi-physics/#commons/p/PC-141) · [YM-B18](https://openrsi.foundation/openrsi-physics/#yang-mills/YM-B18) ### Which open part does this address? Sharpen the Wilson string-tension bound uniformly in finite free boxes. How far does a one-charge bound extend to nonplanar currents and how fast can the charge grow while retaining the tension per charge? The Villain comparison is a companion result. ### Earlier submissions this builds on [#12793](https://github.com/OpenRSI-Foundation/physics-commons/issues/12793), §3 of its fixed proof, uses closed face angles and spreads a planar unit seam. I use its geometry and extend the transfer comparison to signed, multilevel and vertical insertions. The proposed estimates retain the actual free-limit tension. [#4338](https://github.com/OpenRSI-Foundation/physics-commons/issues/4338), [#7343](https://github.com/OpenRSI-Foundation/physics-commons/issues/7343), [#7432](https://github.com/OpenRSI-Foundation/physics-commons/issues/7432) and [#8703](https://github.com/OpenRSI-Foundation/physics-commons/issues/8703) are related to positivity and explicit one-charge bounds. No all-coupling positivity theorem is required for the charge-growth statements. ### Result Take compact U(1) in three dimensions with one weight per geometric face, free boundary and fixed $b>0$ in $\exp(b\cos\theta)$, or Villain Fourier weights $\exp(-\alpha n^2)$ with $\alpha>0$. I propose log-concavity of $W(kJ)$ in integer $k$ for every integral 1-cycle and a sharp upper bound $\exp(-\sigma A_{\rm proj})$ in every free box. Here $\sigma$ is the unit-charge rectangular tension of the free limit and $A_{\rm proj}$ is the largest coordinate projection area counting absolute signed multiplicities after summing in each column. In the free limit, take any re
[... 1130 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:34:47

````
command:
cd /WORK/PC-8100228/out; grep -n "test_thm2\|B1 = \|B2 = \|   box {" verify.py | cut -c1-330; sed -n 180,206p proof.md | cut -c1-900

description:
Locate the lines to edit
````

### TOOL RESULT  2026-12-31T09:34:47

````
225:def test_thm2(A, B, H, cut, b, z0, M):
262:B1 = [(1, 1, 5, 12, .5, 2), (1, 1, 5, 14, 2., 0), (1, 1, 8, 18, 4., 4), (2, 1, 3, 7, 1., 1), (2, 1, 2, 8, 2., 2), (2, 2, 1, 3, .7, 0)]
264:for a, r in zip(B1, r1): print(f"   box {a[0]}x{a[1]}x{a[2]} b={a[4]}: -log W = {r[1][0.]:.6f}, at -K0 {r[1][min(r[1])]:.6f}, least margin of Lemma 2(c) {r[2]:.1e}, {'ok' if r[0] else 'BAD'}")
269:B2 = [(1, 1, 5, 12, .5, 2, 2), (1, 1, 5, 14, 2., 1, 7), (1, 1, 8, 18, 4., 4, 13), (2, 1, 3, 7, 1., 1, 4), (2, 1, 2, 8, 2., 2, 7), (2, 2, 1, 3, .7, 0, 3)]
270:r2 = [test_thm2(*a) for a in B2]
271:for a, r in zip(B2, r2): print(f"   box {a[0]}x{a[1]}x{a[2]} b={a[4]} M={a[6]}: " + ("parameters not allowed" if r is None else f"theta={r[2]['th']:.3f}, -log W = {r[1][1.]:.6f}, bound per plaquette {math.exp(r[2]['ls']):.3e}, {'ok' if r[0] else 'BAD'}"))

*Step 1, mixture.* By a theorem of Hartman and Watson (stated as Lemma 2.2 in arXiv:2611.38488) there is a probability measure $\mu$ on $(0,\infty)$ with $I_n(b)/I_0(b)=\int e^{-n^2\tau/2}\mu(d\tau)$. So $W=\int\prod_p\mu(d\tau_p)Z(\tau)W^V(\tau)/\int\prod_p\mu(d\tau_p)Z(\tau)$. Here $Z(\tau)$ is $Z_0$ and $W^V(\tau)$ is $Z_C/Z_0$ for the Villain weights $e^{-\tau_pn_p^2/2}$. These weights are admissible, since $n^2+n'^2=\frac12(A^2+D^2)$ makes the kernel a product. By Lemma 2(a), $\partial_{\tau_p}(-\log W^V)=\frac12\|A_p\|^2\ge0$, so $W^V$ does not increase in any $\tau_p$. $Z(\tau)$ does not increase in any $\tau_p$ either.

*Step 2, all $\tau_p$ small.* Let $a=1/(\kappa b)$. Under the law with density proportional to $Z(\tau)$ relative to $\prod\mu$, the conditional law of one $\tau_p$ given the others has a non-increasing density relative to $\mu$. So $P(\tau_p\le a\,|\,\text{others})\ge\mu(\tau\le a)$, and $P(\text{all }\tau_p\le a)\ge(1-\epsilon_b)^{\#p}$, $\epsilon_b=\mu(\tau>a)$. Hence $W\ge(1-\epsilon_b)^{\#p}\,W^V(a,\dots,a)$.

*Step 3, the tail.* Poisson summation gives $e^{b\cos\varphi}=I_0(b)\int\mu(d\tau)\sum_ne^{-n^2\tau/2+in\varphi}$ with $\sum_ne^{-n^2\tau/2+in\varphi}=\sqrt{2\pi/\tau}\sum_ke^{-(\varphi+2\pi k)^2/(2\tau)}$. For $a<\tau\le1$ the term $k=0$ is at least $\sqrt{2\pi}e^{-\kappa b\varphi^2/2}$. So $\mu(a<\tau\le1)\le e^{b\cos\varphi+\kappa b\varphi^2/2}/(\sqrt{2\pi}I_0(b))$ for every $\varphi$. For $\tau>1$ take $\varphi=\pi$. The function $\sum_n(-1)^ne^{-n^2\tau/2}=\prod_{m\ge1}(1-q^{2m})(1-q^{2m-1})^2$, $q=e^{-\tau/2}$, increases in $\tau$ and is at least $0.036$ at $\tau=1$. So $\mu(\tau>1)\le e^{-b}/(0.036I_0(b))$. For $b\ge1$, $\cos\theta\ge1-\theta^2/2$ on $|\theta|\le b^{-1/2}$ gives $I_0(b)\ge\frac1\pi b^{-1/2}e^{b-1/2}$. Since $J<2$, $\epsilon_b\le C\sqrt b\,e^{-Jb}$ with an absolute constant $C$.

*Step 4, Villain in a slab.* Let $l\ge1$ be an integer and let the box have $r\times r\times2l$ cubes with the $r\times r$ sheet in the middle. Let $\beta=1/a=\kappa b$, so the weights are $e^{-n^2/(2\beta)}$. Poisson summation over the heights and completing the square with the minimiser $\varphi^*$ of $E=\min_\varphi\sum_e((d\varphi)_e+J_e)^2$ over real $\varphi$ give
$$W^V=e^{-E/(2\beta)}\,\frac{\sum_q\cos(2\pi q\cdot\varphi^*)e^{-2\pi^2\beta q\cdot G_\Lambda q}}{\sum_qe^{-2\pi^2\beta q\cdot G_\Lambda q}},$$
with sums over integer charges $q$ on the cubes. For the trial field with $\varphi+1_{\text{above the sheet}}$ linear in the vertical direction, from 0 below to 1 above the slab, the vertical bonds give $r^2/(2l+1)$ and each of the $8rl$ lateral boundary bonds gives at most 1. So $E\le\frac{r^2}{2l+1}+8rl$. The operator $-\Delta_\Lambda$ is at most 12, so $G_\Lambda-\frac1{12}\ge0$. Hence $e^{-2\pi^2\beta q(G_\Lambda-1/12)q}=\mathbb E_\psi e^{iq\cdot\psi}$ for a centred Gaussian field $\psi$. The ratio is $\mathbb E_\psi\prod_z\Theta(2\pi\varphi^*_z+\psi_z)/\mathbb E_\psi\prod_z\Theta(\psi_z)$ with $\Theta(y)=\sum_{m}\hat q^{m^2}\cos(my)$, $\hat q=e^{-\pi^2\beta/6}$. (In the numerator $\psi\to-\psi$ and $q\to-q$ make the sum real.) By the product formula $0<\Theta(\pi)
[... 2326 more characters cut ...]
````

## ASSISTANT  2026-12-31T09:35:28

Next I need Tomar's wording on Froehlich, the exact theorem in arXiv:2303.08596, and the current text of the places to edit.

### TOOL CALL Bash  2026-12-31T09:35:29

````
command:
cd /WORK/PC-8100228; P=/PAPERS
grep -n -i "hlich" $P/2611.38488.txt | cut -c1-420 | head -14; echo ====; sed -n 325,350p $P/2303.08596.txt | cut -c1-500; echo; sed -n 765,785p $P/2303.08596.txt | cut -c1-500

description:
Read the Froehlich credit and the Green function theorem
````

### TOOL RESULT  2026-12-31T09:35:29

````
165:containing the scalars [ Cha26 ] . Fröhlich’s comparison [ Frö79 ] bounds
172:with Fröhlich’s comparison to give an area law for U($n$) with the Wilson action was left open in [ Cha26 , v2] .
284:Theorem 1.2 , Corollaries 1.3 and 1.4 , Fröhlich’s comparison (Proposition 9.1 ) and all
4341:###### Proposition 9.1 (Fröhlich’s comparison) .
5609:J. Fröhlich.
5621:J. Fröhlich and T. Spencer.
5633:J. Fröhlich and T. Spencer.
5641:J. Fröhlich and T. Spencer.
====
Note that in the case of $\mathbb{G}=\mathbb{R}$, $\mathrm{d}$ and $\mathrm{d}^{*}$ are adjoint as linear operators, i.e., for all
$f\in\Omega^{0}(\mathbb{R})$ and $\omega\in\Omega^{1}(\mathbb{R})$, we have

(3.1)

$\displaystyle(f,\mathrm{d}^{*}\omega)_{\Omega^{0}}=(\mathrm{d}f,\omega)_{\Omega^{1}}.$

Also note that the operator

$\Delta:=\mathrm{d}^{*}\mathrm{d}:\Omega^{0}(\mathbb{R})\to\Omega^{0}(\mathbb{R})$

is the graph Laplacian on $G$, and it has a well defined inverse $\Delta^{-1}$ on $\Omega^{0}_{0}(\mathbb{R})$. Moreover, as matrices,

$\Delta^{-1}=\mathbf{G}D^{-1},$

where $D=\textnormal{Diag}(\textnormal{deg}(v))_{v\in V\setminus\{\partial\}}$ and $\mathbf{G}$ is the Green’s function of simple random walk on $G$ killed upon hitting $\partial$.

Let $f\in\Omega^{0}_{0}(\mathbb{R})$ and $\epsilon:=\mathrm{d}\Delta^{-1}f$ so that $\mathrm{d}^{*}\epsilon=f$. Discarding the explicitly nonnegative term $\mu_{\Diamond}[(\mathcal{U}^{\prime}(J),\epsilon)^{2}]$ in Lemma 2.2 applied to $\epsilon=\omega$, and using ( 3.1 ) we get

(3.2)

$\displaystyle\nu_{\star}[(h,f)_{\Omega^{0}}^{2}]=\nu_{\star}[(\mathbf{n},\epsilon)_{\Omega^{1}}^{2}]\leq\sum_{e\in E}\epsilon_{e}^{2}\big|\mu_{\Diamond}[\mathcal{U}^{\prime\prime}(J_{e})]\big|\leq C(\epsilon,\epsilon)_{\Omega^{1}},$

where

$C=\sup_{e\in E}|\mu_{\Diamond}[\mathcal{U}^{\prime\prime}(J_{e})]|\leq\sup_{J\in\mathbb{S}}|\mathcal{U}^{\prime\prime}(J)|<\infty.$

Hence, since for each $N$ we can apply Theorem 5.1 , the result holds in the limit as $N\to\infty$, where the potential on the edge $e$ equals $k\mapsto\frac{1}{2\beta}k^{2}$ as desired.

To prove the theorem, let us begin by slightly extending Ginibre’s inequalities [ 22 ] to spin models on $H_{\Diamond}(\mathbb{S})$ (the original inequality deals with $H_{\star}(\mathbb{S})$).

###### Lemma 5.2 (Ginibre) .

Consider the setup as in Section 5.1 .
For all positive definite functions $F:\mathbb{S}\to\mathbb{R}$ and all $e,f\in E$, we have

$\frac{\partial}{\partial\beta_{e}}\mu_{\beta,\Diamond}[F(J_{f})]\geq 0.$

###### Proof.

This is proved in Appendix B .
∎

###### Proof of Theorem 5.1 .

We first add an additional edge $g$ connecting $x$ and $y$ (even if there was already such an edge present).
On this edge, we put the potential $-\mathcal{U}_{g}(t)=\cos(t)$ and parameter $\beta_{g}=\lambda\geq 0$.
Thus, we remain in the setup of Section 5.1 . We write $\mu_{\beta,\lambda,\Diamond}$ and $\nu_{\beta,\lambda,\star}$ for the corresponding spin and height-function measure respectively, and note that $\mu_{\beta,\lambda,\Diamond}\to\mu_{\beta,\Diamond}$ as $\lambda\to\infty$.
````

### TOOL CALL Bash  2026-12-31T09:35:31

````
command:
cd /WORK/PC-8100228/out; grep -n "Corollary 3\|Lemma 7\|Lemma 2\*\*\|\*\*Lemma 2\|(b)" proof.md | cut -c1-420; echo ====README; cat README.md | cut -c1-900

description:
Show the passages to edit in the proof and README
````

### TOOL RESULT  2026-12-31T09:35:31

````
5:**Model.** A free box $B$ is a product of three intervals with integer ends in $\mathbb Z^3$ (a side may have length 0). Each link $l$ carries an angle $\theta_l$. The weight is $\prod_p \exp(b\cos\theta_p)$ with $b>0$, each plaquette counted once, times the uniform measure of the angles. $C$ is the boundary of a rectangle with integer sides $R,T\ge1$ in a coordinate plane, inside $B$. We write $W=\langle\cos\theta
8:$$0\le W\le \exp(-\sigma_1(b)RT),\qquad \sigma_1(b)=\operatorname{artanh}\Big(\frac{e^{-2b}}{1+b}\Big)e^{-\pi^2v(0)S(b)}\ \ge\ \frac{0.73}{1+b}\,e^{-(2+\pi^2v(0))b},$$
9:where $S(b)=\sup_\theta\{-\partial_\theta^2\log(e^{b\cos\theta}-t e^{-b\cos\theta})\}$, $t=\tanh(\frac12\operatorname{artanh}\frac{e^{-2b}}{1+b})$. Here $2+\pi^2v(0)<4.4944$.
12:$$W\le\exp(-\sigma_2(b)RT),\qquad \sigma_2(b)=0.003\,(1+b)^{-3/2}\,e^{-\lambda b},\qquad \lambda=1-\frac{\pi^2}{12}+\pi^2v(0)<2.6720 .$$
15:**Corollary 3.** Let $G$ be a closed subgroup of $U(n)$ that contains all scalars $e^{i\alpha}$, with weight $\exp(\beta'\sum_p\mathrm{Re\,Tr}\,U_p)$. Then $|\langle\frac1n\mathrm{Tr}\,U_C\rangle|\le\exp(-\max(\sigma_1,\sigma_2)(n\beta')\,RT)$ in every free box.
17:**Theorem 4 (other direction).** Let $W_\infty(r,r)$ be the limit of the loop over growing free boxes (it exists by Lemma 9) and $\sigma(b)=\limsup_{r\to\infty}-r^{-2}\log W_\infty(r,r)$. Then
18:$$0.3215\le\liminf_{b\to\infty}\frac{-\log\sigma(b)}{b}\le\limsup_{b\to\infty}\frac{-\log\sigma(b)}{b}\le\lambda<2.6720 .$$
20:There is no perimeter factor and no least size in Theorems 1 and 2. In the notation of the question $c=0$ and $R_1(b)=1$. Theorems 1 and 2 hold with the same proof for the boundary of any finite set $Q$ of plaquettes in one coordinate plane, with $RT$ replaced by $|Q|$, and for $\langle\cos k\theta_C\rangle$ with odd $k$ (put $J=k$ on $Q$ below).
50:**Lemma 2.** Let the weights be admissible. For all real $\xi,\eta$:
54:(b) $\langle\cos X_\xi\cos X_\eta\rangle_0\ge\langle\cos X_\xi\rangle_0\langle\cos X_\eta\rangle_0$.
60:(b) Take $J=0$ in both copies. The difference of the two sides is $\frac12\langle(\cos X-\cos X')(\cos Y-\cos Y')\rangle=2\mathcal B(s_\xi s_\eta,s_\xi s_\eta)\ge0$.
82:Each factor decreases in $i$. At $i=0$ the sum is $\sum_m(2b)^m/(2m-1)!!=1+\sqrt{\pi b}\,e^b\operatorname{erf}\sqrt b$. So $\|\mathcal N\|\le e^b(1+\sqrt{\pi b}e^b\operatorname{erf}\sqrt b)$. This is at most $(1+b)e^{2b}$: the function $f(b)=1+b-e^{-b}-\sqrt{\pi b}\operatorname{erf}\sqrt b$ has $f(0)=0$ and $f'(b)=1-\frac{\sqrt\pi}{2\sqrt b}\operatorname{erf}\sqrt b\ge0$, since $\operatorname{erf}z\le2z/\sqrt\pi$.
84:**Lemma 4 (parity mean).** For the weight $w_{-K_0}$ and every cube $x$, $\langle(-1)^{h_x}\rangle_0\ge\exp(-\frac12\pi^2v(0)S(b))$.
86:*Proof.* This is the case $s=0$ of Lemma 7 below with $f(\theta)=\sum_nw_{-K_0}(n)e^{in\theta}=\cosh K_0\,e^{b\cos\theta}-\sinh K_0\,e^{-b\cos\theta}$. This $f$ is positive, because $\tanh K_0<\tanh2K_0<e^{-2b}$. $\square$
88:*Proof of Theorem 1.* Let $\Phi(K)=-\log(Z_C/Z_0)$ for the weight $w_K$. At $K=-K_0$ the function $f$ is positive, so $Z_C$, the integral of $\cos\theta_C\prod f(\theta_p)$, is at most $Z_0$, and $\Phi(-K_0)\ge0$. $Z_C>0$ since all bond weights are positive. This also gives $W\ge0$. Differentiation under the absolutely convergent sums gives $\Phi'(K)=\sum_eN_e(\pi)$, and all terms are $\ge0$ by Lemma 2(a). Take (3
92:**Lemma 5.** $S(b)\le b+\frac18$ for all $b>0$.
136:**Lemma 7 (fractional half charges).** Let $w>0$ be even with $w(n)\le\mathrm{const}\,I_n$, let $f(\theta)=\sum_nw(n)e^{in\theta}$ be positive and $-(\log f)''\le S$. For a bond $e=(x,y)$ and $0\le s\le1$ let $X_s=\pi[(1-s)h_x+sh_y]$, with $h=0$ outside. Then
145:with all terms $\ge0$. The numbers $m_{j,k}$ do not decrease in $\lambda$ by Lemma 2(b). At $\lambda=0$ Lemma 7 with $S=S_0$ gives $m_{j,k}\ge\underline m_k:=\exp(-\frac{\pi^2S_0}2(v(0)-\frac{s_k(1-s_k)}3))$, $s_k=k/M$. (If both ends of the bond are outside, $m_{j,k}=1$.) For one co
[... 6824 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:35:32

````
command:
cd /WORK/PC-8100228/out; python3 -I -c "
import json
d=json.load(open('summary.json'))
for k,v in d.items():
    print('##',k)
    for x in (v if isinstance(v,list) else [v]): print('  -',x)
"; echo ====; tail -5 log.md | cut -c1-500; echo ====; cut -c1-330 sources.md; sed -n 223,234p verify.py

description:
Show summary.json, log, sources and the checker function
````

### TOOL RESULT  2026-12-31T09:35:32

````
## verdict
  - [setup value]
## claim
  - improvement of the published record
## title
  - Yes: W <= exp(-sigma RT) for all b, R, T in 3D U(1), with explicit sigma = c(b) exp(-2.672 b)
## open_part
  - Block YM-B18 of PC-141: the area law for three-dimensional U(1) with the Wilson action at every coupling, uniformly in free boxes, and the request to sharpen the string tension bound. The other blocks of PC-141 stay open.
## builds_on
  - None for the proof. Compared with #7432 (exponent 36.42) and #12793 (better for small b). A conditional remark that is not a claim uses #15428.
## result
  - For every $b>0$, every free finite box and every $R\times T$ rectangle with $R,T\ge1$, the Wilson loop with weight $\exp(b\sum_p\cos\theta_p)$ is at most $\exp(-\sigma(b)RT)$, with no perimeter term and no least size. Two explicit tensions are proved. The first is $\sigma_1(b)\ge0.73e^{-4.4944b}/(1+b)$. The second is $\sigma_2(b)=0.003(1+b)^{-3/2}e^{-\lambda b}$ with $\lambda=1-\pi^2/12+\pi^2v(0)<2.6720$, where $v(0)$ is the Green function of $\mathbb Z^3$ at the origin. The explicit exponents proved before for this action were 941.3 and 36.42, both for large $b$ only, and a numerical fit in arXiv:2503.05354 gives 2.561(22). The same bounds hold at $b=n\beta'$ for closed subgroups of $U(n)$ that contain the scalars. In the other direction the infinite volume tension is exponentially small: $-\log\sigma(b)/b$ stays between 0.3215 and 2.6720 as $b\to\infty$. The proof is short and uses dual integer heights, two copies and a half charge that is moved in small steps along each column, without a cluster or multiscale expansion.
## checker_note
  - verify.py certifies the numerical constants and one inequality on a rectangle with outward rounded intervals, and tests every inequality of the proof on small boxes in floating point, with negative controls. The theorems themselves rest on the written proof in proof.md.
## sources
  - T. S. Tomar, arXiv:2611.38488, https://arxiv.org/abs/2611.38488, Theorem 1.2 (closest earlier result) and Lemma 2.2 (Hartman-Watson mixture, used in Theorem 4)
  - M. Caselle and A. Mariani, arXiv:2503.05354, https://arxiv.org/abs/2503.05354, equations (3) to (5), numerical fit used for comparison only
  - M. Goepfert and G. Mack, Commun. Math. Phys. 82, 545, https://inspirehep.net/literature/166542, abstract, Villain action
  - K. R. Ito, Nucl. Phys. B 205, 440, https://inspirehep.net/literature/168879, abstract, upper bound for the Villain action
  - E. W. Weisstein, Watson's Triple Integrals, MathWorld, https://mathworld.wolfram.com/WatsonsTripleIntegrals.html, closed form of v(0)
  - S. Cao, R. Nissim, S. Sheffield, arXiv:2505.16585, https://arxiv.org/abs/2505.16585, Theorem 1.2 and Remarks 1.3 and 1.4, read for uniformity in N, not used
  - D. Z. Liu, Zenodo 23850893, https://zenodo.org/records/23850893, abstract, Villain action without perimeter term
  - S. Nossin, Zenodo 25578167, https://zenodo.org/records/25578167, abstract, electric flux for the Villain action
  - Public issues #7432, #12793, #15433, #15428 of PC-141, result statements
## software
  - Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1
## notes
  - Method: dual heights, positive semidefinite two-copy form, Cauchy-Schwarz along a chain of fractional half charges, operator norm in a Fock space, Jensen bound with the lattice Green function.
  - Hypotheses: Wilson action, each plaquette once, free boundary, coordinate rectangle (or any finite set of plaquettes in a coordinate plane), b > 0.
  - Closest earlier result: Tomar, arXiv:2611.38488, proves the area law at every b with a perimeter term and explicit tension for large b with exponent 941.3. New here: explicit tension at every b, exponent 2.672, no perimeter term, no least size, an independent proof.
  - For b up to 1.4 the Ising comparison of #12793 gives a larger tension.
  - Not excluded: an earlier parity argument for heights in papers of the 1980s that could not be opened (Lebowitz
[... 3995 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:35:40

````
command:
cd /WORK/PC-8100228; P=/PAPERS
sed -n 160,174p $P/2611.38488.txt; sed -n 4336,4362p $P/2611.38488.txt | cut -c1-500; echo ===; grep -n "Theorem 3\|Corollary 3\|Theorem 1\b" $P/2303.08596.txt | head; sed -n 350,375p $P/2303.08596.txt | cut -c1-500; sed -n 11,16p $P/2303.08596.txt
cd out; grep -n "params(\|\.09\|0\.09" verify.py proof.md | cut -c1-260; sed -n 136,141p proof.md | cut -c1-1200

description:
Read the exact statements to cite
````

### TOOL RESULT  2026-12-31T09:35:40

````
explicitly, in place of their Wilson action (A.4).

The Wilson action. In three dimensions the rigorous results are the area
law at strong coupling [ OS78 ] , for all compact groups, and logarithmic
confinement bounds at all couplings, for U(1) [ GJ77 ] and for closed $G\subseteq U(n)$
containing the scalars [ Cha26 ] . Fröhlich’s comparison [ Frö79 ] bounds
the Wilson loop of such a group by a U(1) loop with the Wilson action
$A^{\prime}=-\beta^{\prime}\sum_{p}\cos(\theta_{\partial p})$ of [ Frö79 , (6)] , at coupling
$2n\beta$ [ Frö79 , (23), (24)] . Thus, through this comparison, an area law at every coupling for these groups
requires the Wilson case of U(1), not the Villain case.
This case is sometimes cited as known [ CNS25 , For26 , CPS25 ] , as is a mass gap for all $\beta$ [ Nis25 ] , but no proof for the
Wilson action has been given: the expansions of [ GM82 ] do not apply to it as they stand, and whether the Villain result can be combined
with Fröhlich’s comparison to give an area law for U($n$) with the Wilson action was left open in [ Cha26 , v2] .

Related work. The mixture of Lemma 2.2 is used to prove lower bounds
at most $n\beta$ (Section 1.2 ), also in the presence of a Higgs term invariant
under the centre. Since the plaquettes of a finite $2$-complex are attached along
closed edge paths, $U_{p}$ (the ordered product of the links around $p$) and
$\theta_{p}$ are defined. We write $\operatorname{Tr}$ for the trace of $n\times n$ matrices.

###### Proposition 9.1 (Fröhlich’s comparison) .

Let $G\subseteq U(n)$ be a closed subgroup with $\{zI:\lvert z\rvert=1\}\subseteq G$,
$X$ a finite $2$-complex, and
$\mu_{G,\beta}(dU)\propto\prod_{p}\exp(\beta\operatorname{Re}\operatorname{Tr}U_{p})\prod_{e}dU_{e}$, $dU_{e}$ Haar
measure on $G$ (free boundary conditions). For every closed edge path
$\ell$ in $X$,

$\Bigl|\Bigl\langle\operatorname{Tr}\prod_{e\in\ell}U_{e}\Bigr\rangle_{G,\beta}\Bigr|\leq 2n\,\langle\cos\theta_{\ell}\rangle^{W}_{X,2n\beta},$

(9.1)

where the right side is the U(1) Wilson model on the same complex.

###### Proof.

Let $\nu$ be the law on $U(1)^{E(X)}\times G^{E(X)}$ with density proportional to
$\prod_{p}\exp(\beta\operatorname{Re}\operatorname{Tr}(\xi_{p}U_{p}))$, where $\xi_{e}=e^{i\phi_{e}}$ and
$\xi_{p}=e^{i\phi_{p}}$ is the product of the $\xi_{e}^{\pm 1}$ around $p$. Since
$\xi_{e}I\in G$ is central, its image under $(\xi,U)\mapsto\xi U$ is
$\mu_{G,\beta}$, and $\operatorname{Tr}\prod_{e\in\ell}(\xi_{e}U_{e})=e^{i\phi_{\ell}}\operatorname{Tr}\prod_{e\in\ell}U_{e}$.
Given $U$, $\xi$ has the law $\langle\cdot\rangle_{U}$ with density proportional to
===
354:###### Corollary 3.1 (GFF upper bound on variance) .
423:###### Theorem 3.2 .
435:It follows from Corollary 3.1 that
507:Then, as in Theorem 3.2 , by considering convex combinations of translations of $\nu$ thought of as a measure on height functions $\tilde{h}$ given by $\tilde{h}_{v}=h_{v}-h_{\mathbf{0}}$ we can construct a translation invariant Gibbs measure on height functions which is a contradiction. We leave the details to the reader.
531:The same is true for Corollary 2.2 and Corollary 3.1 , where we choose $\partial=\mathbf{0}$ and consider the Green’s function of a random walk on $\mathbb{Z}^{2}$ killed at $\mathbf{0}$.
543:Applying Lemma 2.2 and Corollary 3.1 in finite volume, and then taking the subsequential limit as in Section 4.3 , we have
1125:By Remark 7 , for any fixed $n$, the difference $h_{v_{0}}-h_{v_{n}}$ converges weakly under $\nu_{\mathbb{T}_{N},\star}$, as $N\to\infty$ (as long as $v_{0},v_{n}\in\mathbb{T}_{N}$). Moreover by Corollary 3.1 ,
$C=\sup_{e\in E}|\mu_{\Diamond}[\mathcal{U}^{\prime\prime}(J_{e})]|\leq\sup_{J\in\mathbb{S}}|\mathcal{U}^{\prime\prime}(J)|<\infty.$

On the other hand, by ( 3.1 ) again $(\epsilon,\epsilon)_{\Omega^{1}}=(\mathrm{d}\Delta^{-1}f,\mathrm{d}\Delta^{-1}f)_{\Omega^{1}}=(\Delta^{-1}f,f)_{\Omega^{0}}$.

###### Corollary 3.1 (GFF upper bound on variance) .

For any $f\in\Omega^{0}_
[... 4834 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:36:08

````
command:
cd /WORK/PC-8100228; date -u; cat > test/revise.py <<'E'
import json,sys
o=sys.argv[1]+'/'
def sub(f,pairs):
    s=open(o+f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(o+f,'w').write(s)
VE='van Engelenburg and Lis (arXiv:2303.08596)'
sub('verify.py',[
 ("p = params(b, M, .02, .05 / (1 + 2 * b) ** 2)","p = params(b, M, .02, .09 / (1 + 2 * b) ** 2)  # the choice of step (iv) in Section 5"),
 ('b={a[4]}: -log W','b={a[4]} sheet at {a[5]}: -log W'),
 ('b={a[4]} M={a[6]}: "','b={a[4]} sheet at {a[5]} M={a[6]}: "')])
s=open(o+'proof.md').read()
i=s.index("(b) Take $J=0$ in both copies."); j=s.index("\n",i)
s=s[:j]+" (For integer charges, inequalities of this type are Ginibre inequalities. "+VE+" obtain Ginibre inequalities for height functions through duality, see Lemma 5.2 and Appendix B there. The proof here is self-contained.)"+s[j:]
i=s.index("**Lemma 7 (fractional half charges).**"); i=s.index("*Proof.*",i)
s=s[:i]+"The ingredients are known. "+VE+", Corollary 3.1, bound the variance of linear functions of such heights by the Green function through the same duality. Lemma 7 is the corresponding bound for the characteristic function, with a proof by Jensen's inequality.\n\n"+s[i:]
i=s.index("## 6. Corollary 3"); i=s.index("\n",i)
s=s[:i]+"\n\nThe comparison of groups that contain the scalars with $U(1)$ is due to Fröhlich (1979). We know it from Tomar (arXiv:2611.38488), who proves it as Proposition 9.1 and derives an area law for these groups in Corollary 1.3. There the $U(1)$ coupling is $2n\\beta'$ and the unnormalised trace has the prefactor $2n$. New here is only the explicit rate, at coupling $n\\beta'$ and without a prefactor."+s[i:]
k=s.index("- For the Villain action Goepfert and Mack (Commun.")
s=s[:k]+"""- Public issue #15433 states $W\\le\\exp(-\\sigma RT)$ for all $R,T\\ge1$ in every free box, where $\\sigma$ is the true tension of the free infinite volume limit. It says that it does not prove $\\sigma>0$ at every coupling. Together with Tomar's theorem it gives $c=0$ and $R_1=1$ at every $b$, with a tension that is not explicit. At strong coupling $c=0$ and $R_1=1$ were already stated in public issues #7343 and #8703 (the latter for $b\\le0.179$). We read the statements of these issues and did not check their proofs. So $c=0$ and $R_1=1$ alone are not new here.
- New here are the explicit tension at every $b$, the exponent $2.672$, and a proof that does not use the multiscale expansion.
"""+s[k:]
open(o+'proof.md','w').write(s)
sub('README.md',[
 ("- Public issue #12793: Ising","- Public issue #15433 states W <= exp(-sigma R T) for all R, T >= 1 in every free box, with sigma the true tension of the free infinite volume limit. It does not prove sigma > 0 at every coupling. Together with arXiv:2611.38488 it gives c = 0 and R_1 = 1 at every b, with a tension that is not explicit. At strong coupling c = 0 and R_1 = 1 were already stated in public issues #7343 and #8703. So c = 0 and R_1 = 1 alone are not new here.\n- Corollary 3: the comparison of groups containing the scalars with U(1) is due to Froehlich (1979). It is Proposition 9.1 of arXiv:2611.38488, and Corollary 1.3 there gives an area law for these groups. New here is only the explicit rate.\n- D. van Engelenburg and M. Lis, arXiv:2303.08596: Green function bound for the variance of dual heights (Corollary 3.1) and Ginibre inequalities used through duality (Lemma 5.2). Lemma 7 and Lemma 2(b) here are close to these.\n- Public issue #12793: Ising"),
 ("## What stays open","New here: an explicit tension at every b, the exponent 2.672, and a proof that does not use the multiscale expansion.\n\n## What stays open")])
sub('sources.md',[
 ("Lemma 2.2 (mixture of Hartman and Watson), used in Theorem 4.","Lemma 2.2 (mixture of Hartman and Watson), used in Theorem 4. Corollary 1.3 and Proposition 9.1 (groups containing the scalars, comparison credited there to Froehlich 1979), for the attribution of Corollary 3."),
 ("- M. Caselle","- D. van Engelenburg and M. Lis, arXiv:2303.08596, https://arxiv.org/abs/2303.08596. Abstract, Corollary 3.1 (Green function bound for the variance of heights), Lemma 5.2 and the opening of Appendix B (Ginibre inequalities). Credit for the ingredients of Lemma 7 and Lemma 2(b). Not used in a proof.\n- M. Caselle"),
 ("#7432, #12793, #15433 (block YM-B18)","#7343, #7432, #8703, #12793, #15433 (block YM-B18)"),
 ("#7432 for the threshold 14.60,","#15433 for the bound by the true tension without perimeter term, #7343 and #8703 for c = 0 at strong coupling, #7432 for the threshold 14.60,"),
 ("- J. L. Lebowitz","- J. Froehlich (1979), comparison of gauge groups with U(1), credited through arXiv:2611.38488. J. L. Lebowitz")])
d=json.load(open(o+'summary.json'))
d['builds_on']="None for the proof. Compared with #15433 (bound by the true, not explicit tension, no perimeter term), #7432 (exponent 36.42), #12793 (better for small b), and #7343 and #8703 (no perimeter term at strong coupling). A conditional remark that is not a claim uses #15428."
a="The same bounds hold at $b=n\\beta'$ for closed subgroups of $U(n)$ that contain the scalars."
assert a in d['result']; d['result']=d['result'].replace(a,a[:-1]+", by a comparison due to Froehlich.")
S=d['sources']; S[0]+=", Corollary 1.3 and Proposition 9.1 (groups containing the scalars, comparison of Froehlich)"
S.insert(1,"D. van Engelenburg and M. Lis, arXiv:2303.08596, https://arxiv.org/abs/2303.08596, Corollary 3.1 and Lemma 5.2, known Green function bound and Ginibre inequalities for dual heights, cited for credit")
S[-1]="Public issues #7343, #7432, #8703, #12793, #15433, #15428 of PC-141, result statements"
n=[k for k,x in enumerate(d['notes']) if x.startswith('Closest earlier')][0]
d['notes'][n:n+1]=["Closest earlier results: Tomar, arXiv:2611.38488, proves the area law at every b with a perimeter term, and an explicit tension for large b with exponent 941.3. Public issue #15433 states the bound by the true tension for all R, T >= 1 in every free box. The two together give c = 0 and R_1 = 1 with a tension that is not explicit. At strong coupling #7343 and #8703 already state c = 0.",
 "New here: an explicit tension at every b, the exponent 2.672, and a proof that does not use the multiscale expansion.",
 "Corollary 3: the comparison with U(1) is due to Froehlich (1979) and is in arXiv:2611.38488 (Corollary 1.3, Proposition 9.1). New is only the explicit rate."]
json.dump(d,open(o+'summary.json','w'),indent=1,ensure_ascii=False)
E
cp -r out test/out_before && python3 -I test/revise.py out && cd out && (time python3 -I verify.py > check_output.txt 2>../test/err.txt; echo exit $?) 2>&1 | grep "exit\|real"; date -u; cat ../test/err.txt | tail -3; grep "box \|CLAIM\|ALL" check_output.txt | cut -c1-230; sed -n 165,172p proof.md | cut -c1-300

description:
Apply the four fixes and rerun the checker
````

### TOOL RESULT  2026-12-31T09:36:21

````
Thu Dec 31 09:36:08 UTC 2026
real	0m12.536s
exit 0
Thu Dec 31 09:36:21 UTC 2026
   [ok] heights against a direct integral over the angles, box 1x1x2, b = 0.3 to 8: largest relative difference 6.7e-16
   box 1x1x5 b=0.5 sheet at 2: -log W = 1.410449, at -K0 1.150711, least margin of Lemma 2(c) -4.4e-16, ok
   box 1x1x5 b=2.0 sheet at 0: -log W = 0.294193, at -K0 0.289392, least margin of Lemma 2(c) -2.2e-16, ok
   box 1x1x8 b=4.0 sheet at 4: -log W = 0.098406, at -K0 0.098402, least margin of Lemma 2(c) -4.2e-17, ok
   box 2x1x3 b=1.0 sheet at 1: -log W = 1.494786, at -K0 1.335605, least margin of Lemma 2(c) 0.0e+00, ok
   box 2x1x2 b=2.0 sheet at 2: -log W = 0.566966, at -K0 0.557442, least margin of Lemma 2(c) -2.2e-16, ok
   box 2x2x1 b=0.7 sheet at 0: -log W = 4.388003, at -K0 3.772651, least margin of Lemma 2(c) 1.1e-16, ok
CLAIM 1: PASS  constants and Lemma 5 for b in [0.01,4] certified, box tests hold. The theorem W <= exp(-sigma_1 RT) itself is proved in proof.md
   box 1x1x5 b=0.5 sheet at 2 M=2: theta=0.394, -log W = 1.410449, bound per plaquette 8.691e-03, ok
   box 1x1x5 b=2.0 sheet at 1 M=7: theta=0.237, -log W = 0.250493, bound per plaquette 2.012e-05, ok
   box 1x1x8 b=4.0 sheet at 4 M=13: theta=0.202, -log W = 0.098406, bound per plaquette 3.238e-08, ok
   box 2x1x3 b=1.0 sheet at 1 M=4: theta=0.283, -log W = 1.494786, bound per plaquette 8.192e-04, ok
   box 2x1x2 b=2.0 sheet at 2 M=7: theta=0.237, -log W = 0.566966, bound per plaquette 2.012e-05, ok
   box 2x2x1 b=0.7 sheet at 0 M=3: theta=0.319, -log W = 4.388003, bound per plaquette 3.012e-03, ok
CLAIM 2: PASS  constants of Theorem 2 certified with intervals, Lemma 6 and all steps tested. The theorem itself is proved in proof.md
CLAIM 3: PASS  Lemma 8 (Ginibre with phases) holds in the tests. Corollary 3 is proved in proof.md from Lemma 8 and Theorems 1 and 2
CLAIM 4: PASS  constants of Theorem 4 certified with intervals. The bracket 0.3215 <= -log(sigma)/b <= 2.6720 as b tends to infinity is proved in proof.md
ALL CLAIMS PASS
$$4\sqrt{\gamma/I}\ \ge\ \frac{4\sqrt{0.02}\cdot0.15}{7(1+b)^{3/2}}\exp\Big(-0.32\,\pi^2v(0)-\frac{\pi^2}{12}\Big(\frac1\pi+0.32\Big)\Big)e^{-\lambda b}\ \ge\ \frac{0.003}{(1+b)^{3/2}}e^{-\lambda b}. \qquad\square$$

## 6. Corollary 3

The comparison of groups that contain the scalars with $U(1)$ is due to Fröhlich (1979). We know it from Tomar (arXiv:2611.38488), who proves it as Proposition 9.1 and derives an area law for these groups in Corollary 1.3. There the $U(1)$ coupling is $2n\beta'$ and the unnormalised trace has the p

**Lemma 8 (Ginibre's inequality with phases).** On a finite set of links and plaquettes let $0\le J_p\le b_p$ and $\delta_p,c\in\mathbb R$. Then for every integer 1-chain $C$, $\langle\cos(\theta_C+c)\rangle_{J,\delta}\le\langle\cos\theta_C\rangle_{b,0}$, where the weights are $\exp\sum_pJ_p\cos(\th
````

## ASSISTANT  2026-12-31T09:36:26

All four claims pass with the proof's own K. What remains is the log entry, one more public issue search and the final scan.

### TOOL CALL Bash  2026-12-31T09:36:33

````
command:
cd /WORK/PC-8100228; python3 -I /TOOLS/list_issues.py PC-141 > test/iss.txt 2>&1; echo rc $?; grep -o "#157[0-9][0-9]\|#15[0-9]*" test/iss.txt | sort -u | tail -4; grep -i "B18" test/iss.txt | cut -c1-170 | head -12
cd out; D=$(date -u +%H:%M); cat >> log.md <<E
- Note on 09:18: one checker run in that minute stopped with a programming error (a definition lost in an edit). It was repaired, and the full run after it passed.
- 09:34 to $D Revision after the report. No claim changed. (1) Public issue #15433 (bound by the true tension without perimeter term) and #7343, #8703 (strong coupling) are now named as earlier results, and the list of what is new is corrected: c = 0 and R_1 = 1 alone are not new. (2) Corollary 3 now credits the comparison with U(1) to Froehlich, through arXiv:2611.38488. (3) Lemma 7 and Lemma 2(b) now point to arXiv:2303.08596, which was opened for this. (4) The box test of Theorem 2 now uses K = 0.09/(1+2b)^2 as in the proof (it was 0.05/(1+2b)^2), and the box lines print the position of the sheet. Checker rerun at 09:36, all claims pass. Public issue search repeated.
E
rm -rf __pycache__; ls
echo "-- semicolons"; grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt | cut -c1-160
echo "-- names"; grep -n -i "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|notes_plan_review\.md\|notes\.md\|list_issues\.py\|[setup file]\|PC-8[0-9]\|grade\|user" *.md *.json *.txt *.py | cut -c1-160
python3 -I -c "
import json,re
d=json.load(open('summary.json'));r=d['result'];print(len(d['title']),len(re.split(r'(?<=[.])\s+(?=[A-Z])',r)),'\\\\,' in r,'\\\\\\\\' in r,d['setup field'],d['claim'])"
cd ..; printf '\n## Revision after the review (09:34-%s UTC)\nAll 4 points of notes_review.md section 6 fixed (test/revise.py), checker rerun, exit 0, all PASS. Old out/ in test/out_before.\n' $D >> notes.md

description:
Repeat the issue search, write the log entry and run the final scans
````

### TOOL RESULT  2026-12-31T09:36:33

````
rc 0
#15538
#15556
#15724
#15725
  [PC-141] Solution: YM-B18 — Sharp projected areas and charge growth for three-dimensional U(1) loops
  [PC-141] Solution: YM-B18, 3D U(1) string tension >= 3D Ising interface tension at K = log(I0/I1)/2, area law for b <= 1.529
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
-- semicolons
-- names
93 8 False False [setup value] improvement of the published record
````

## ASSISTANT  2026-12-31T09:36:34

Done.
