# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91459. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T00:35:38 to 2026-12-30T01:24:32.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-30T00:35:38

[Instruction text removed. It starts the work on PC-91459 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T00:35:41

````
command:
cd /WORK/PC-9014260; date -u; ls -la . input out dl 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-9014260 | head -40

description:
List folder and public issues
````

### TOOL RESULT  2026-12-30T00:35:42

````
Wed Dec 30 00:35:41 UTC 2026
.:
total 164
drwxrwxr-x    7 user user  4096 Dec 30 00:35 .
drwxrwxr-x 1455 user user 69632 Dec 30 00:35 ..
-rw-rw-r--    1 user user  5503 Dec 30 00:04 notes_statement.md
-rw-rw-r--    1 user user  9666 Dec 30 00:32 code_search.md
drwxrwxr-x    5 user user  4096 Dec 30 00:34 dl
drwxrwxr-x    2 user user  4096 Dec 29 23:59 input
drwxrwxr-x    2 user user  4096 Dec 30 00:04 out
-rw-rw-r--    1 user user  4654 Dec 30 00:04 notes_plan.md
-rw-rw-r--    1 user user  5955 Dec 30 00:35 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 30 00:32 runs
drwxrwxr-x    3 user user  4096 Dec 30 00:03 scripts

dl:
total 20
drwxrwxr-x 5 user user 4096 Dec 30 00:34 .
drwxrwxr-x 7 user user 4096 Dec 30 00:35 ..
drwxrwxr-x 2 user user 4096 Dec 30 00:32 gh
drwxrwxr-x 2 user user 4096 Dec 30 00:00 note
drwxrwxr-x 2 user user 4096 Dec 30 00:34 web

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 29 23:59 .
drwxrwxr-x 7 user user 4096 Dec 30 00:35 ..
-rw-rw-r-- 1 user user    2 Dec 29 23:59 accepted_results.json
-rw-rw-r-- 1 user user 6565 Dec 29 23:59 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 23:59 proposal_comments.md
-rw-rw-r-- 1 user user 8419 Dec 29 23:59 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 23:59 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 23:59 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 30 00:04 .
drwxrwxr-x 7 user user 4096 Dec 30 00:35 ..
-rw-rw-r-- 1 user user 1027 Dec 30 00:35 log.md
-rw-rw-r-- 1 user user 1835 Dec 30 00:35 sources.md
   58   772  4654 notes_plan.md
   66   916  5503 notes_statement.md
   41   947  5955 notes_literature.md
  165  2635 16112 total
0 issue(s) name PC-9014260
````

### TOOL CALL Bash  2026-12-30T00:35:42

````
command:
cd /WORK/PC-9014260; sed -n '1,200p' notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-30T00:35:42

````
[setup line removed]

## Main target
Theorem. There is one Xi in (0,inf) such that for every rectangle with L,H>0 and (pi/L)^2+(pi/H)^2<1,
(E_K - E_inf + K^(-1/4) A - K^(-1/2) B) / (K^(-2/3)(c_0^(2/3)+c_H^(2/3))) -> Xi as K -> inf.
Xi is the minimum of an explicit renormalised functional G on the quarter plane (notes_statement.md). Numerically Xi is about 0.0515.

## What counts as settled
All three parts: (i) limit exists for each fixed box, (ii) it is the same constant for all boxes, (iii) it is strictly positive.
(iii) needs a rigorous certificate (interval or explicit error bounds), not floating point. Without (iii) the answer is partial.

## Routes
Route 1 (best): renormalised corner problem, slicing, exact minimality identity.
1. Exact expansion of E_K about S, then h = delta Z + k. The numerator becomes one functional of (k,v). Routine (algebra, done on paper).
2. Drop only the nonnegative tangential terms away from the ends. Slices at distance >= M r from an end contribute
   >= -C M^(-1/2) delta^(8/3), r = delta^(2/3) c^(-1/3). Routine but the longest step: uniform slice estimate, lower-order potential terms.
3. Tips: rescale, weak lower semicontinuity, liminf >= Xi per end times c^(2/3). Routine given 2.
4. Upper bound: glue the near-minimiser of G to the 1D layer beyond M r, tangential cost O(M^(-1/2) delta^(8/3)). Routine.
5. Positivity: Xi >= m(Y0) + int_{Y0}^inf s(Y) dY, m = free-top strip minimum, s = 1D slice minimum. Numerically +0.036 at Y0=4.
   To certify: trial pair, residual bound, coercivity from the identity below. Plausible, not done. This is the remaining hard step.
Key identity (proved by expansion, sympy residual 0): for any reference (u,v) and perturbation (x,e),
   (u+x)^2(v+e)^2 - u^2v^2 - 2uv^2 x - 2u^2v e = (vx+ue+xe)^2 + 2uv x e.
   With x=p+q, e=p-q, q=0 on the interface line, the only negative term is -uv q^2. For an exact critical pair w=u-v>0
   solves (Lap + uv)w=0 and vanishes there, so -Lap-uv >= 0 (known: Allegretto-Piepenbrink). So any critical pair with u>v is a global
   minimiser of the local problem, and an approximate pair gives a lower bound with a quadratic residual loss.
Route 2: matched asymptotic solution in the box, then global comparison through the same identity including the quartic terms.
   Construction routine but long. The box terms -u^2/2+u^4/4 add an O(1) cross term in p,q that must be absorbed (open detail).
Route 3: positivity by dilation. Scaling gives renormalised interaction energy = -(2/3) Xi, so Xi>0 iff that integral is negative.
   Would need pointwise sub and super solutions (open). Use only as a cross-check.

## Probe
Scripts scripts/corner_lb.py and scripts/identity.py, logs runs/lb.log and runs/identity.log. Quadratic finite elements, floating point.
- Free-top minimum m(Y0): 0.0431, 0.0475, 0.0487, 0.0493 at Y0 = 2, 3, 4, 5.
- Slice minimum s(Y) = -C Y^(-3/2), C = 0.01256 to 0.01266 for Y from 3 to 20, so the tail costs about 0.0253/sqrt(Y0).
- Relaxed lower bound: 0.0252, 0.0328, 0.0360, 0.0380 at Y0 = 2, 3, 4, 5. All positive. At Y0=4 any proved C < 0.048 is enough.
- 1D problem -q''=lam UV q, q(0)=0: smallest lam = 3.282, so the negative term uses at most 31 percent of the gradient term.
- No sign of a counterexample. The proposer's corner values (0.0520 at R=64, falling slowly) agree with Xi near 0.0515.
- Caution: the "tail" and "LOWER" columns in runs/lb.log are wrong (quadrature hit discretisation noise at large Y). Use runs/identity.log.
  Large-Y slice values in runs/lb.log (Y >= 16) and its Y0 >= 6 rows on the coarse mesh are under-resolved too.

## The bar
Proposer's note (unreviewed, github DelicateNorman/condensate-wall-endpoints, commit 6050b7d): E_K = E_inf - dA + d^2 B + o(d^2), d=K^(-1/4),
and a one-sided upper bound O(d^(8/3)) (its eq. (3)). No lower bound at that scale, no limit, no sign. Two quick searches found nothing closer.

## Open statement
Proposer only: "We have no matching lower estimate 
[... 653 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T00:35:43

````
command:
cd /WORK/PC-9014260; sed -n '1,220p' notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-30T00:35:43

````
# Brief for PC-9014260

## Exact statement (from input/problem.json, field statement)
D=(0,L)x(0,H), L,H>0, (pi/L)^2+(pi/H)^2<1. For K>1
E_K = min_{u,v} int_D [ (|grad u|^2+|grad v|^2)/2 - (u^2+v^2)/2 + (u^4+v^4)/4 + (K/2) u^2 v^2 ] dx dy,
real H^1(D) pairs, zero traces on x=L, y=0, y=H, equal traces on x=0. No midheight symmetry. One may take u>=v>=0.
S: unique positive solution of -Lap S = S - S^3 in D, zero Dirichlet data on all four sides. E_inf = energy of (S,0).
a(y)=S_x(0,y), c_0=a'(0)>0, c_H=-a'(H)>0.
l = lim (U(t)-t), U''=UV^2, V''=VU^2, V(t)=U(-t), U'(+inf)=1, V(+inf)=0. l = 0.64844062770003351741303...
A = (2l/3) int_0^H a^(3/2) dy. B = min_g (1/2) int_D [|grad g|^2+(3S^2-1)g^2], g = l sqrt(a) on x=0, zero on the other sides.
PROVE OR DISPROVE: a single Xi in (0,inf) exists such that for every fixed admissible rectangle
lim_{K->inf} (E_K - E_inf + K^(-1/4) A - K^(-1/2) B) / (K^(-2/3)(c_0^(2/3)+c_H^(2/3))) = Xi.
No uniformity in L,H is requested. Success = existence, universality and strict positivity, all proved.

## Bar
Note in dl/note/proof.md (unreviewed): eq. (3) in section 2 gives o(K^(-1/2)) two-sided and O(K^(-2/3)) from above only.
Its sections 7-9 hold the a priori bounds and slice argument, sections 10-12 the trial pair, sections 14-15 the numerics (about 0.051).

## Reduction (d=K^(-1/4), worked out on paper, to be written with full estimates)
h=u-S gives exactly (note eq. (8))
E_K-E_inf = -int a h(0,y) dy + Q(h) + int(S h^3+h^4/4) + (1/2)int[|grad v|^2 - v^2 + v^4/2 + K u^2v^2], Q = the form in B.
Put h = d Z + k, Z the minimiser for B. Then Q(h) = d^2 B + d int (-Z_x)(0,y) k dy + Q(k). So the numerator is
N = int_0^H [ (2l/3) d a^(3/2) - a h - d Z_x k ](0,y) dy + Q(k) + int(S h^3+h^4/4) + (v terms).
End scale: length r=d^(2/3)c^(-1/3), amplitude d^(4/3)c^(1/3), energy d^(8/3)c^(2/3). S -> XY, Z -> Z* = l sqrt(R-X), R=|(X,Y)|,
Z*_X(0,Y) = -l/(2 sqrt Y). Limit functional on the quarter plane:
G(k,v) = int_0^inf [ (2l/3)Y^(3/2) - Y h + (l/2)Y^(-1/2)(h - l sqrt Y) ](0,Y) dY + (1/2)int[|grad k|^2+|grad v|^2+(XY+h)^2 v^2],
h=Z*+k, h=v on X=0, h=v=0 on Y=0. Xi = inf G. Combine the terms slice by slice in Y. They are not separately integrable.
Lower bound: tangential terms k_y^2, v_y^2 are >= 0, drop them only for y >= M r. Slice minimum ~ -C Y^(-3/2) (first order in
Y^(-3/2) cancels), so the loss is O(M^(-1/2)). In a general slice the loss is of order d^3 y^(-3/2) near an end.
Upper bound: 1D layer h=sqrt(Y)(U(t)-t), v=sqrt(Y)V(t), t=X sqrt(Y), beyond M r. Tangential cost has the same y^(-3/2) density.
Check: cubic and lower-order terms look like O(d^3) (v^2 mass ~ d^3), below d^(8/3). -k^2/2 needs care: use the trace penalty
of the layer plus Dirichlet coercivity of Q on H^1_0.

## Key identity (sympy residual 0, scripts/identity.py)
(u+x)^2(v+e)^2 - u^2v^2 - 2uv^2x - 2u^2v e = (vx+ue+xe)^2 + 2uv x e.
(u+x)^4 - u^4 - 4u^3x = (x^2+2ux)^2 + 2u^2x^2.
Local problem: x=p+q, e=p-q, q=0 at X=0. For a critical pair the energy gain is
>= int [|grad p|^2 + uv p^2 + |grad q|^2 - uv q^2]. w=u-v>0 satisfies (Lap+uv)w=0, w=0 at X=0, so the q part is >= 0.
Hence critical pair with u>v = global minimiser of G, on the plane, on free-top strips and on slices.
For an approximate pair: E(any) >= E(trial) + <residual,(x,e)> + coercive form, so loss = residual norm squared / (2 * coercivity).
1D coercivity for UV: smallest lam of -q''=lam UV q, q(0)=0 is 3.282 (floating point), so the constant is about 0.69.

## Positivity certificate to build
Xi >= m(Y0) + int_{Y0}^inf s(Y)dY. m(Y0): G on 0<Y<Y0 with free top edge. s(Y): slice minimum without Y derivatives.
Floating point values: m = 0.0431, 0.0475, 0.0487, 0.0493 at Y0=2,3,4,5. s = -C Y^(-3/2), C about 0.0126 (0.01256-0.01266, Y=3..20).
Bound at Y0=4: 0.0487-0.0127 = 0.036. Budget at Y0=4: certificate errors plus C must stay below 0.048.
Suggested: explicit smooth trial pair (piecewise polynomial plus the singular part sqrt(R-X)), flux reconstruction for the residual,
uv bound s
[... 1502 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T00:35:43

````
command:
cd /WORK/PC-9014260; sed -n '1,200p' notes_literature.md

description:
Read the prior-work notes
````

### TOOL RESULT  2026-12-30T00:35:43

````
[setup line removed]
Closest earlier result: DelicateNorman/condensate-wall-endpoints, commit 6050b7d, proof.md eq. (3) and section 16: E_K = E_inf - K^(-1/4)A + K^(-1/2)B + o(K^(-1/2)) and only an upper bound at scale K^(-2/3). Limit, universality and sign are left open there.

## What was searched, by source type (2026-12-30)
- Papers: 14 web searches (physics wording, abstract PDE wording, half-space Dirichlet problem, energy expansion, corner layers). No paper has an endpoint term, a K^(-2/3) energy scale, or the renormalised quarter-plane problem.
- Papers cited in the problem: 2201.04871 (section VII read), 1505.07234 (Theorem 1.8 and tension asymptotics), 1509.08328 (Corollary 1.1), 1204.1038 (theorem lines on stability and minimisers), 2201.07860 (Theorem 1.1, Remarks 1.1-1.4), 2405.16667 and 2506.05299 (abstract, headings). None gives the target.
- Citing papers: 1505.07234 (20) and 1509.08328 (26) listed by the citation tool. It FAILED for 1204.1038, 2201.04871, 2201.07860, 2405.16667. Replaced by OpenAlex: 72 (newest 32 titles read), 9, 2 and 0 papers. 2506.05299 has 0. No title touches the target. Opened the useful ones (list below).
- Public issues: only the proposal itself (#14260), one automatic comment, no review yet. The issue tool gives 0 issues for PC-9014260. GitHub issue search for "condensate segregation" and for the hard-wall interface gives no other issue on this question.
- Theses: 8 wordings plus one web search with group names. No title on endpoint or corner energy. Three titles are near the topic (W611847442, 2013, mathematical models of condensates. W2230905600, 2010, variational elliptic systems. W7217459101, 2018, strong competition with anomalous diffusion). I did NOT open their text, so this source type is checked by title only. A Leuven thesis on condensate wetting was not found.
- GitHub: code_search.md lists only unrelated files (judged by name and path, none opened). Repository search finds only the proposer's repository, still one commit (2026-12-29 21:55 UTC). The first 100 of the proposer's other repositories show no answer by name. One web search with "github" and the statement, and one with the scale: only the proposal.
- Zenodo and personal pages: 4 Zenodo API queries (0 relevant), 2 web searches with "Zenodo", "github.io", "preprint", 2026. Nothing.
- Not readable here (no pdftotext): 1510.03647 and 2511.21220. Titles: remarks on the 1D interface layer, and wetting in three-component condensates. Low risk, not opened.

## Target 1 (main): existence, universality, positivity of Xi
Abstract statement: for min of int (|grad u|^2+|grad v|^2)/2 + W(u,v) + (K/2)u^2v^2 with u=v on a line that ends on a Dirichlet wall, where the outer solution vanishes like c x y, the energy after the 1D layer term and the linear response term has a next term K^(-2/3) Xi sum c^(2/3), Xi universal and positive.
Found:
- Proposer's note: see CLOSEST. It says that no resolution was found.
- 2201.04871 section VII (cache lines 987-1135): line tension tau from an interface displacement model with an exponential interface potential. Its sign can be negative, and the authors say the model is unreliable near angle pi/2. Different model, no K->inf limit, no theorem.
- 1509.08328 Corollary 1.1: 1D tension with error O((ln L)^3 L^(-3/4)). No walls. 1505.07234 Theorem 1.8 and Proposition 4.9: Gamma-limit and leading 1D scale.
- 2201.07860 Remark 1.4 and the text after it (cache lines 207-230): regular closed interface inside the domain. The case of an interface that meets the boundary is left out on purpose.
- 1204.1038: whole-space entire solutions of Lap u = uv^2, Lap v = vu^2. No Dirichlet quarter plane.
- 1312.1380 (abstract): Liouville theorems in half-spaces for noncooperative systems. No energy statement.
- 2610.01410 (abstract): Ginzburg-Landau with data vanishing at corners, a renormalised energy. Different functional.
Still new: everything in the target, meaning the lower bound at scale K^(-2/3), the limit, its universality and its 
[... 1954 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T00:35:47

````
command:
cd /WORK/PC-9014260; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print('##',k,':',v if isinstance(v,str) else json.dumps(v))
" | cut -c1-3500; cat input/proposal_comments.md; cat out/log.md out/sources.md; ls -la dl/* scripts runs; wc scripts/* dl/note/*; nproc; python3 -I -c "
import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; python3 -I /TOOLS/list_issues.py PC-9014260 --comments 14260 | head -40

description:
Read the problem statement, comments and file list
````

### TOOL CALL Bash  2026-12-30T00:35:48

````
command:
cd /WORK/PC-9014260; grep -n '^#' dl/note/proof.md; sed -n '1,330p' dl/note/proof.md

description:
Read first part of the proposer's note
````

### TOOL RESULT  2026-12-30T00:35:48

````
## no : 9014260
## id : PC-9014260
## title : [Newly posed problem] Do the ends of a binary condensate interface give a universal positive energy correction at a hard wall?
## type : pending proposal
## proposal_issue : 14260
## note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
## statement : ### Origin

Newly posed from my own research

### Field

Quantum fluids — strong segregation in a binary Bose–Einstein condensate.

### Statement

When an interface reaches a hard wall at right angles, the normal slope setting its overlap width goes to zero. Is the first energy term missed by a flat layer and its linear response determined just by the local contact geometry?

Use dimensionless Gross–Pitaevskii theory with equal healing lengths (the length unit), bulk coexistence, fixed chemical potentials and no circulation. Impose species exchange under reflection across the middle of a rectangular hard box. Take **half** the full energy, dropping a constant. On the right half

$$
D=(0,L)\times(0,H),\qquad L,H>0,\qquad (\pi/L)^2+(\pi/H)^2<1,
$$

define for $K>1$

$$
E_K=\min_{u,v}\int_D\left[
\frac{|\nabla u|^2+|\nabla v|^2}{2}
-\frac{u^2+v^2}{2}+\frac{u^4+v^4}{4}
+\frac{K}{2}u^2v^2\right] dx\,dy .
$$

Use real $H^1(D)$ pairs with zero traces on $x=L$, $y=0,H$ and equal traces on $x=0$. No midheight symmetry is required. Absolute values and pointwise sorting allow $u\ge v\ge0$ without changing the minimum.

Let $S$ be the unique positive solution of $-\Delta S=S-S^3$ in $D$ with zero Dirichlet data on all four sides. Set $E_\infty$ equal to the energy of $(S,0)$. Write

$$
a(y)=S_x(0,y),\qquad c_0=a'(0),\qquad c_H=-a'(H).
$$

Both endpoint coefficients are positive. Define $\ell=\lim_{t\to+\infty}(U(t)-t)$ from the unique positive solution on the line of

$$
U''=UV^2,\quad V''=VU^2,\quad V(t)=U(-t),
\quad U'(+\infty)=1,\quad V(+\infty)=0.
$$

Put

$$
A=\frac{2\ell}{3}\int_0^H a^{3/2}\,dy,\qquad
B=\min_g \frac12\int_D [|\nabla g|^2+(3S^2-1)g^2] dx\,dy ,
$$

where $g\in H^1(D)$ has trace $\ell\sqrt a$ on $x=0$ and zero on the three exterior sides.

**Prove or disprove existence of a single $\Xi\in(0,\infty)$ such that, for every fixed admissible rectangle,**

$$
\lim_{K\to\infty}
\frac{E_K-E_\infty+K^{-1/4} A-K^{-1/2} B}
{K^{-2/3}(c_0^{2/3}+c_H^{2/3})}=\Xi .
$$

No uniformity in the box dimensions is requested.

### Best known result

The one-dimensional strong-segregation expansion is known [2]. For this two-dimensional minimum our note gives, for review,

$$
E_K=E_\infty-K^{-1/4} A+K^{-1/2}B+o(K^{-1/2}).
$$

We also bound the numerator in the question **from above** by $C(L,H)K^{-2/3}$. We have no matching lower estimate on that scale. The accompanying certificate gives $0.6484406277000335174130<\ell<0.6484406277000335174134$.

### What has been tried

For the lower bound through the linear response, use a strip of width $\delta^{5/8}$ with $\delta=K^{-1/4}$. We show that nearly optimal slices leave the trace $\ell\sqrt a$ at the outer edge after rescaling. The trace argument loses precision near the ends. In the upper construction, a cross term in the gradient energy cancels the term linear in the outer variation of the interaction energy.

Near an end, $S$ behaves as $cxy$ in inward coordinates. The layer width $\delta/\sqrt{cy}$ then matches the distance to the wall at $y=\delta^{2/3}c^{-1/3}$. The amplitude squared there gives the proposed energy scale.

Numerical stationary branches in three boxes and a separate expanding-square calculation suggest a coefficient near $0.05$. The scaled box residuals change sign as $K$ increases. The computations use extra symmetry or artificial boundary data and do not establish a minimum or a limit.

### Why it matters

The proposed law would isolate an energy cost of terminating a condensate interface on a wall [1] from the response of the entire trap. If it fails, the simple endpoint scaling may miss a coupling to t
[... 8944 more characters cut ...]
````

### TOOL RESULT  2026-12-30T00:35:48

````
1:# 1. Two ends of a condensate interface
8:## Model
31:# 2. Proposed endpoint law
55:## What we prove for review
69:# 3. Outer fields and the trace at a wall
86:## The minimizing outer correction $Z$
96:# 4. The half-line energy
104:## A free end at $T$
124:# 5. Identifying the layer constant
134:## Two identities
144:# 6. A quantitative truncation lemma
157:## Endpoint control for almost optimal slices
170:# 7. Compactness and a first energy estimate
194:# 8. Removing a thin strip
212:## The slice inequality
227:# 9. Matching the outer trace
246:# 10. Lower conclusion and trial pair
258:## Recovery construction
281:# 11. Recovery near and away from the ends
285:## Away from the ends: tangential and lower-order terms
306:# 12. Cancellation at second order
340:# 13. A checked value of the intercept
352:## Why this brackets the solution
358:## Rigorous Taylor recursion
364:# 14. What the finite boxes suggest
386:# 15. A local diagnostic at an endpoint
418:# 16. Literature and scope of the question
428:## The remaining issue
# 1. Two ends of a condensate interface

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal proposers, including equal supervision and computing resources.

A strongly separated binary condensate has a narrow region in which the two species overlap. In a hard box the slope of the limiting profile vanishes where the interface reaches a wall. Does the first energy term specific to these endpoints have a universal coefficient?

## Model

Work at equal healing lengths and coexistence, with fixed chemical potentials, real amplitudes and no circulation. Lengths are in healing lengths. The full box is $(-L,L)\times(0,H)$ with Dirichlet walls and species exchanged under $x\mapsto-x$. Use the right half
$$
 D=(0,L)\times(0,H),\qquad (\pi/L)^2+(\pi/H)^2<1 .
$$
For $K>1$ take the minimum **per half box**
$$
 E_K=\min\int_D\left[
 \tfrac12(|\nabla u|^2+|\nabla v|^2)
 -\tfrac12(u^2+v^2)+\tfrac14(u^4+v^4)+\tfrac K2 u^2v^2\right].
 \tag{1}
$$
Use $H^1(D)$ pairs vanishing on the three exterior sides with equal traces $u=v$ on $x=0$. We may take $u\ge v\ge0$: absolute values and pointwise sorting preserve the energy and boundary conditions. No symmetry in $y$ is required. Conversely reflection reconstructs the exchanged pair in the full box. We have omitted a constant bulk energy. Existence follows by the direct method, with compact embedding into each finite $L^p$.

Let $S>0$ solve $-\Delta S=S-S^3$ on $D$, zero on **all** sides. Set $E_\infty$ equal to (1) evaluated at $(S,0)$, and
$$
 a(y)=S_x(0,y),\qquad c_0=a'(0),\quad c_H=-a'(H).
$$
Both $c$'s are strictly positive. They are equal for a rectangle; we display both because they correspond to separate ends.

\newpage

# 2. Proposed endpoint law

Use the positive entire one-dimensional profile
$$
 U''=UV^2,\quad V''=VU^2,\quad V(t)=U(-t),\quad
 U'(+\infty)=1,\quad V(+\infty)=0 .
$$
Write $\ell=\lim_{t\to\infty}(U(t)-t)$. Define
$$
 A=\frac{2\ell}{3}\int_0^H a(y)^{3/2}\,dy,\qquad
 B=\min_g Q(g),\qquad
 Q(g)=\tfrac12\int_D [|\nabla g|^2+(3S^2-1)g^2],
$$
where $g\in H^1(D)$ has trace $\ell\sqrt a$ at $x=0$ and zero on the three exterior sides. Set $\delta=K^{-1/4}$.

**Question.** Does a single $\Xi\in(0,\infty)$ work for all the fixed rectangles of page 1 in
$$
 \lim_{K\to\infty}
 \frac{E_K-E_\infty+\delta A-\delta^2 B}
      {\delta^{8/3}(c_0^{2/3}+c_H^{2/3})}=\Xi \ ?
 \tag{2}
$$
No uniformity as a side length or the spectral gap varies is requested.

## What we prove for review

For each such box,
$$
 E_K=E_\infty-\delta A+\delta^2 B+o(\delta^2),\qquad
 E_K\le E_\infty-\delta A+\delta^2 B+O(\delta^{8/3}).
 \tag{3}
$$
The second estimate is **one-sided**. The lower argument does not control the sign or even boundedness from below at the scale in (2). The proof is variational, with no hypothesis of an expansion of the minimizing fields. We also enclose $\ell$ and give numerical tests of (2).

Near a wall $S\sim cxy$, using $y$ measured from that w
[... 15460 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T00:43:18

````
command:
cd /WORK/PC-9014260; cat > notes.md <<'E'
# notes (working memory)
## Route found (2026-12-30 00:50) - whole question in reach
A. Existence+universality. Exact identity in the box (K-1 grouping): with rho=u^2+v^2, phi=p+q, psi=p-q
 E(u+phi,v+psi)=E(u,v)+R(phi,psi)+int |grad p|^2+|grad q|^2+(rho-1+(K-1)uv)p^2+(rho-1-(K-1)uv)q^2 +(rho'-rho)^2/4+(K-1)/2 (u'v'-uv)^2.
 Base B0: h0=chi(R/r) delta Z + P, P=chi(d/r) delta sqrt(a) eta(x/rho)(U(t)-t-l), v0=chi(d/r) delta sqrt(a) eta V(t), rho=delta^(1/2).
 Slice Hardy: int UV q^2 <= theta int q'^2, theta<1 (Wronskian with W=U-V). u0 v0 <= layer (Z<=l sqrt a + Cx).
 Residual R0 <= C delta^(4/3)||xi||, part d>=Mr is <= C M^(-1/4) delta^(4/3). Coercivity D0>=c||xi||^2 by compactness.
 Blow up min-B0 at the tips: liminf >= sum c^(2/3) min(tip). Upper: B0+compact perturbation. Density lemma: cut at good slice Y*, freeze slice, then cut in X.
B. Positivity. Xi >= m_box(Y0,N) + int_{Y0}^inf s(Y)dY.
 Slices ANALYTIC: put y=u-omega, omega(t)=l(z(eps t)-1+eps t/2)>=0 => s(Y) >= Y^(3/2)[2l/3 - l^2 eps/2 - (2l/3)(1-l eps/2)^(3/2)], eps=Y^(-3/2)
   tail ~ -l^3/(8 sqrt Y0) = -0.0341/sqrt(Y0).
 Box [0,N]x[0,Y0]: drop X>N. m_box = min 1/2 int |grad u|^2+|grad v|^2+u^2v^2 - int_top (X+Z_Y)u - int_right (Y+Z_X)u + Const. No singularity: polynomial trial,
   residual norms exact, loss = B_p^2/(4 k_p)+B_q^2/(4(1-theta)), theta<=sup_Y int X uv dX.
 l enclosure: same trick in 1D (m=-2l/3).
E
cat scripts/../runs/identity.log | head -20
mkdir -p out/src out/runs
cat > out/src/explore.py <<'E'
import numpy as np, sys
from numpy.polynomial import legendre as Lg
def leg01(n,x,scale):
    # Legendre on [0,1]-> values and derivs wrt physical coord
    s=2*x-1; V=Lg.legvander(s,n-1); D=np.zeros_like(V)
    for j in range(n):
        c=np.zeros(n); c[j]=1; D[:,j]=Lg.legval(s,Lg.legder(c))*2/scale if j else 0
    return V,D
def solve(N,Y0,nx,ny,l=0.64844062770003351741,verbose=False):
    gx,wx=Lg.leggauss(3*nx); gy,wy=Lg.leggauss(3*ny); xx=(gx+1)/2; yy=(gy+1)/2; WX=wx/2*N; WY=wy/2*Y0
    X=xx*N; Y=yy*Y0
    def bas(x,y):
        Vx,Dx=leg01(nx,x,N); Vy,Dy=leg01(ny,y,Y0)
        yp=(y*Y0)[:,None]; Vy2=yp*Vy; Dy2=Vy+yp*Dy
        xp=(x*N)[:,None]; Wx=xp*Vx; WDx=Vx+xp*Dx
        return Vx,Dx,Wx,WDx,Vy2,Dy2
    Vx,Dx,Wx,WDx,Vy,Dy=bas(xx,yy)
    T=bas(np.array([1.0]),np.array([1.0]))
    f=lambda X:X+l*(Y0/np.hypot(X,Y0))/(2*np.sqrt(np.hypot(X,Y0)-X))
    g=lambda Y:Y-l*np.sqrt(np.hypot(N,Y)-N)/(2*np.hypot(N,Y))
    n=nx*ny
    Mx=lambda A,B:A.T@(WX[:,None]*B); My=lambda A,B:A.T@(WY[:,None]*B)
    Kz=np.kron(Mx(Dx,Dx),My(Vy,Vy))+np.kron(Mx(Vx,Vx),My(Dy,Dy))
    Kw=np.kron(Mx(WDx,WDx),My(Vy,Vy))+np.kron(Mx(Wx,Wx),My(Dy,Dy))
    bz=np.kron(Vx.T@(WX*f(X)),T[4][0])+np.kron(T[0][0],Vy.T@(WY*g(Y)))
    bw=np.kron(Wx.T@(WX*f(X)),T[4][0])+np.kron(T[2][0],Vy.T@(WY*g(Y)))
    Fz=np.kron(Vx,Vy); Fw=np.kron(Wx,Vy); W=np.kron(WX,WY)
    XX=np.repeat(X,len(Y)); YY=np.tile(Y,len(X))
    # start: layer-like
    U=np.sqrt(YY)*np.sqrt(0.7+ (XX*np.sqrt(YY)*1.0+0.5)**2); V=np.sqrt(YY)*0.95*np.exp(-0.9*XX*np.sqrt(YY)-0.4*XX**2*YY)
    fit=lambda F,v:np.linalg.lstsq(F*np.sqrt(W)[:,None],v*np.sqrt(W),rcond=None)[0]
    cz=fit(Fz,U+V); cw=fit(Fw,U-V)
    def E(cz,cw):
        z=Fz@cz; w=Fw@cw
        return .25*cz@Kz@cz+.25*cw@Kw@cw+W@((z*z-w*w)**2)/32-.5*bz@cz-.5*bw@cw
    for it in range(60):
        z=Fz@cz; w=Fw@cw; P=(z*z-w*w)
        gr=np.r_[.5*Kz@cz+Fz.T@(W*P*z)/8-.5*bz, .5*Kw@cw-Fw.T@(W*P*w)/8-.5*bw]
        H=np.block([[.5*Kz+Fz.T@((W*(3*z*z-w*w)/8)[:,None]*Fz), -Fz.T@((W*z*w/4)[:,None]*Fw)],[-Fw.T@((W*z*w/4)[:,None]*Fz), .5*Kw+Fw.T@((W*(3*w*w-z*z)/8)[:,None]*Fw)]])
        # make safe
        d=-np.linalg.lstsq(H,gr,rcond=1e-14)[0]
        if gr@d>0: d=-np.linalg.lstsq(H+0.5*np.block([[Kz,0*Kz],[0*Kz,Kw]]),gr,rcond=1e-14)[0]
        s=1.;e0=E(cz,cw)
        while E(cz+s*d[:n],cw+s*d[n:])>e0+1e-13 and s>1e-6: s/=2
        cz=cz+s*d[:n]; cw=cw+s*d[n:]
        if verbose: print(it,E(cz,cw),s,abs(gr@d))
        if abs(gr@d)<1e-20: break
    # const
    as_=np.arcsinh
    C=4*l/15*Y0**2.5-l*l*Y0/2+l*l/4*(Y0*as_(N/Y0)+N*as_(Y0/N))+(N**3*Y0+N*Y0**3)/6
    C+=WX@(X*Y0*(f(X)-X))+WY@(N*Y*(g(Y)-Y))
    m=E(cz,cw)+C
    # residuals
    from numpy.polynomial import polynomial as Po
    def dd(nn,x,scale):
        s=2*x-1; D=np.zeros((len(x),nn))
        for j in range(2,nn):
            c=np.zeros(nn);c[j]=1; D[:,j]=Lg.legval(s,Lg.legder(c,2))*4/scale**2
        return D
    DDx=dd(nx,xx,N); DDy=dd(ny,yy,Y0); Py,Pd=leg01(ny,yy,Y0); Dy2=2*Pd+Y[:,None]*DDy; Wx2=2*Dx+X[:,None]*DDx
    z=Fz@cz; w=Fw@cw; uv=(z*z-w*w)/4
    Lz=(np.kron(DDx,Vy)+np.kron(Vx,Dy2))@cz; Lw=(np.kron(Wx2,Vy)+np.kron(Wx,Dy2))@cw
    rp=-Lz+uv*z; rq=-Lw-uv*w
    n2=lambda r:np.sqrt(W@(r*r))
    cz2=cz.reshape(nx,ny); cw2=cw.reshape(nx,ny)
    bt_p=Vx@cz2@T[5][0]-f(X); bt_q=Wx@cw2@T[5][0]-f(X)
    br_p=Vy@(T[1][0]@cz2)-g(Y); br_q=Vy@(T[3][0]@cw2)-g(Y)
    D0=leg01(nx,np.array([0.]),N)[1][0]; bl=-Vy@(D0@cz2)
    nX=lambda b:np.sqrt(WX@(b*b)); nY=lambda b:np.sqrt(WY@(b*b))
    cP=2*Y0/np.pi; cT=np.sqrt(Y0); cV=np.sqrt(cP**2/N+cP)
    Bp=cP*n2(rp)+cT*nX(bt_p)+cV*(nY(br_p)+nY(bl)); Bq=cP*n2(rq)+cT*nX(bt_q)+cV*nY(br_q)
    UVg=uv.reshape(len(X),len(Y)); th=max(WX@(X[:,None]*np.maximum(UVg,0)))
    loss=Bp**2/4/(1-cP**2*max(0,-uv.min()))+Bq**2/4/(1-th)
    tail=0
    ys=np.linspace(0,1/np.sqrt(Y0),4001)[1:]; Ys=ys**-2; ep=Ys**-1.5; 
    x=l*ep/2; ser=(2*l/3)*(3/8*x**2+x**3/16+3/128*x**4+3/256*x**5)*Ys**1.5
    tail=np.trapezoid(ser*2*ys**-3,ys)
    print(f"N={N} Y0={Y0} nx={nx} ny={ny} m={m:.6f} Bp={Bp:.4f} Bq={Bq:.4f} [{n2(rp):.4f} {nX(bt_p):.4f} {nY(br_p):.4f} {nY(bl):.4f} | {n2(rq):.4f} {nX(bt_q):.4f} {nY(br_q):.4f}] th={th:.4f} uvmin={uv.min():.2e} loss={loss:.5f} tail={tail:.5f} LB={m-loss-tail:.5f}",flush=True)
    return cz2,cw2,m
if __name__=="__main__":
    for a in [(4,2,10,8),(4,3,10,10),(4,3,14,12),(6,3,14,10),(4,4,12,12),(4,4,16,14),(6,4,16,14)]: solve(*a)
E
OMP_NUM_THREADS=1 timeout 900 python3 -I out/src/explore.py

description:
Write notes and run the first numerical exploration of the box certificate

timeout:
600000
````

### TOOL RESULT  2026-12-30T00:43:19

````
identity residual 0
quartic residual 0
1D T 20 lam 3.2821824477934185
1D T 80 lam 3.282182447793382
1D T 320 lam 3.2821824477933297
slice Y 3 C(Y)= [np.float64(-0.012560693086902113), np.float64(-0.01256298416768254)]
slice Y 4 C(Y)= [np.float64(-0.012589639449343437), np.float64(-0.012595518736689293)]
slice Y 6 C(Y)= [np.float64(-0.012614293233728981), np.float64(-0.012635491432942292)]
slice Y 9 C(Y)= [np.float64(-0.012584685185374145), np.float64(-0.012658822661856028)]
slice Y 14 C(Y)= [np.float64(-0.012376797929703072), np.float64(-0.012661634405373923)]
slice Y 20 C(Y)= [np.float64(-0.011794522335492557), np.float64(-0.012632461920344415)]
Y0 2 n 24 free-top 0.043216799608429765 lower with tail const .0127: 0.02525628736629146
Y0 2 n 40 free-top 0.04314417399935913 lower with tail const .0127: 0.025183661757220827
Y0 3 n 24 free-top 0.04762333313036193 lower with tail const .0127: 0.03295863629294544
Y0 3 n 40 free-top 0.047511637341200064 lower with tail const .0127: 0.03284694050378357
Y0 4 n 24 free-top 0.04891046603165594 lower with tail const .0127: 0.03621046603165594
Y0 4 n 40 free-top 0.04874672489553089 lower with tail const .0127: 0.03604672489553089
Y0 5 n 24 free-top 0.04958407723551028 lower with tail const .0127: 0.038224851909811355
Y0 5 n 40 free-top 0.04933549101888346 lower with tail const .0127: 0.03797626569318453
N=4 Y0=2 nx=10 ny=8 m=0.043064 Bp=0.0431 Bq=0.2076 [0.0210 0.0035 0.0015 0.0073 | 0.1132 0.0418 0.0033] th=0.4110 uvmin=-6.60e-04 loss=0.01875 tail=0.02421 LB=0.00010
N=4 Y0=3 nx=10 ny=10 m=0.047320 Bp=0.1164 Bq=0.2331 [0.0457 0.0033 0.0028 0.0112 | 0.0850 0.0341 0.0070] th=0.4353 uvmin=-1.73e-03 loss=0.02746 tail=0.01972 LB=0.00014
N=4 Y0=3 nx=14 ny=12 m=0.047311 Bp=0.0272 Bq=0.2326 [0.0095 0.0022 0.0004 0.0027 | 0.0976 0.0252 0.0015] th=0.4325 uvmin=-3.89e-04 loss=0.02403 tail=0.01972 LB=0.00356
N=6 Y0=3 nx=14 ny=10 m=0.047418 Bp=0.0493 Bq=0.2519 [0.0172 0.0037 0.0013 0.0051 | 0.1021 0.0308 0.0021] th=0.4349 uvmin=-7.68e-04 loss=0.02868 tail=0.01972 LB=-0.00099
N=4 Y0=4 nx=12 ny=12 m=0.048451 Bp=0.0972 Bq=0.2866 [0.0284 0.0034 0.0034 0.0054 | 0.0897 0.0252 0.0038] th=0.4270 uvmin=-9.77e-04 loss=0.03822 tail=0.01707 LB=-0.00683
N=4 Y0=4 nx=16 ny=14 m=0.048448 Bp=0.0278 Bq=0.2744 [0.0076 0.0022 0.0002 0.0018 | 0.0915 0.0197 0.0010] th=0.4259 uvmin=-2.76e-04 loss=0.03299 tail=0.01707 LB=-0.00161
N=6 Y0=4 nx=16 ny=14 m=0.048596 Bp=0.0841 Bq=0.2965 [0.0273 0.0021 0.0007 0.0046 | 0.0967 0.0235 0.0017] th=0.4271 uvmin=-4.87e-04 loss=0.04012 tail=0.01707 LB=-0.00859
````

### TOOL CALL Bash  2026-12-30T00:43:35

````
command:
cd /WORK/PC-9014260; python3 -I - <<'E'
s=open('out/src/explore.py').read()
s=s.replace("Bq=cP*n2(rq)+cT*nX(bt_q)+cV*nY(br_q)","""
    mw=np.minimum(2*XX,cP); tw=np.where(X<=Y0,np.pi/2*X,Y0)
    q1=np.sqrt(W@((mw*rq)**2)); q2=np.sqrt(WX@(tw*bt_q**2)); q3=cV*nY(br_q); Bq=q1+q2+q3; print('   q parts',q1,q2,q3)""")
open('out/src/explore.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 900 python3 -I out/src/explore.py

description:
Rerun exploration with weighted residual bounds

timeout:
600000
````

### TOOL RESULT  2026-12-30T00:43:36

````
q parts 0.037926031376475086 0.016646778425490845 0.004305936227764823
N=4 Y0=2 nx=10 ny=8 m=0.043064 Bp=0.0431 Bq=0.0589 [0.0210 0.0035 0.0015 0.0073 | 0.1132 0.0418 0.0033] th=0.4110 uvmin=-6.60e-04 loss=0.00194 tail=0.02421 LB=0.01692
   q parts 0.0736617119857573 0.014857345001034219 0.011691830087648526
N=4 Y0=3 nx=10 ny=10 m=0.047320 Bp=0.1164 Bq=0.1002 [0.0457 0.0033 0.0028 0.0112 | 0.0850 0.0341 0.0070] th=0.4353 uvmin=-1.73e-03 loss=0.00785 tail=0.01972 LB=0.01974
   q parts 0.030647636168061834 0.008433275994128953 0.002525390070180807
N=4 Y0=3 nx=14 ny=12 m=0.047311 Bp=0.0272 Bq=0.0416 [0.0095 0.0022 0.0004 0.0027 | 0.0976 0.0252 0.0015] th=0.4325 uvmin=-3.89e-04 loss=0.00095 tail=0.01972 LB=0.02664
   q parts 0.03864781870639555 0.011854944618193234 0.003395535969935701
N=6 Y0=3 nx=14 ny=10 m=0.047418 Bp=0.0493 Bq=0.0539 [0.0172 0.0037 0.0013 0.0051 | 0.1021 0.0308 0.0021] th=0.4349 uvmin=-7.68e-04 loss=0.00190 tail=0.01972 LB=0.02580
   q parts 0.0650267989036006 0.009494592793119053 0.007830909253831944
N=4 Y0=4 nx=12 ny=12 m=0.048451 Bp=0.0972 Bq=0.0824 [0.0284 0.0034 0.0034 0.0054 | 0.0897 0.0252 0.0038] th=0.4270 uvmin=-9.77e-04 loss=0.00534 tail=0.01707 LB=0.02605
   q parts 0.024244772489714347 0.0054313294473431585 0.001962072252091608
N=4 Y0=4 nx=16 ny=14 m=0.048448 Bp=0.0278 Bq=0.0316 [0.0076 0.0022 0.0002 0.0018 | 0.0915 0.0197 0.0010] th=0.4259 uvmin=-2.76e-04 loss=0.00063 tail=0.01707 LB=0.03075
   q parts 0.050567705448769956 0.00945970855583396 0.0032105415215199513
N=6 Y0=4 nx=16 ny=14 m=0.048596 Bp=0.0841 Bq=0.0632 [0.0273 0.0021 0.0007 0.0046 | 0.0967 0.0235 0.0017] th=0.4271 uvmin=-4.87e-04 loss=0.00352 tail=0.01707 LB=0.02801
````

### TOOL CALL Bash  2026-12-30T00:44:33

````
command:
cd /WORK/PC-9014260; cat >> notes.md <<'E'
## 01:20 Box certificate works numerically (out/src/explore.py)
N=Y0=4, degree 16x14: m=0.048448, loss 0.0006 (corner singularity of w=u-v tamed by weight min(2X,2Y0/pi) and trace weight pi/2 X), slice tail 0.01707, LB 0.0307.
theta<=sup_Y int X uv dX = 0.426. Plan verify.py: exact big-integer polynomials (Kronecker), boundary integrals of Z closed form (Laurent in m=sqrt(R-X)), l by 1D same method.
E
cat > /tmp/e2_$$.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from explore import solve
for a in [(4,4,14,12),(6,6,20,18),(6,6,24,20),(8,8,26,24)]: solve(*a)
E
OMP_NUM_THREADS=8 timeout 1500 python3 -I /tmp/e2_$$.py $PWD/out/src

description:
Try larger boxes and degrees

timeout:
600000
````

### TOOL RESULT  2026-12-30T00:44:37

````
q parts 0.03468864040565479 0.006355132476312258 0.0032854508905161574
N=4 Y0=4 nx=14 ny=12 m=0.048449 Bp=0.0637 Bq=0.0443 [0.0192 0.0034 0.0007 0.0032 | 0.0977 0.0225 0.0016] th=0.4258 uvmin=-2.81e-04 loss=0.00187 tail=0.01707 LB=0.02951
   q parts 0.08062741644874202 0.004935753827899415 0.005315793195809233
N=6 Y0=6 nx=20 ny=18 m=0.049430 Bp=0.1017 Bq=0.0909 [0.0233 0.0020 0.0005 0.0027 | 0.0819 0.0159 0.0021] th=0.4193 uvmin=-3.85e-04 loss=0.00616 tail=0.01392 LB=0.02935
   q parts 0.021287661689460263 0.0033704325951688396 0.0011578660422588867
N=6 Y0=6 nx=24 ny=20 m=0.049429 Bp=0.0287 Bq=0.0258 [0.0059 0.0014 0.0001 0.0010 | 0.0776 0.0136 0.0005] th=0.4192 uvmin=-2.27e-04 loss=0.00049 tail=0.01392 LB=0.03501
   q parts 0.12000379029577456 0.0039566033304625796 0.004935942676765814
N=8 Y0=8 nx=26 ny=24 m=0.049831 Bp=0.1338 Bq=0.1289 [0.0243 0.0013 0.0001 0.0020 | 0.0697 0.0123 0.0017] th=0.4170 uvmin=-5.38e-04 loss=0.01166 tail=0.01205 LB=0.02611
````

### TOOL CALL Bash  2026-12-30T00:45:20

````
command:
cd /WORK/PC-9014260; cat > out/src/box_energy.py <<'E'
# Independent floating-point test of the endpoint law in one box (spectral elements, upper half symmetric).
# usage: python3 -I box_energy.py L H degree
import numpy as np, sys, scipy.sparse as sp, scipy.sparse.linalg as sla
from numpy.polynomial import legendre as Lg
l=0.64844062770003351741
def gll(p):
    c=np.zeros(p+1);c[p]=1; x=np.r_[-1,np.sort(Lg.legroots(Lg.legder(c)).real),1]; return x
def lag(xn,x):
    n=len(xn); V=Lg.legvander(xn,n-1); Vi=np.linalg.inv(V); A=Lg.legvander(x,n-1)@Vi
    D=np.zeros((len(x),n))
    for j in range(n):
        c=np.zeros(n);c[j]=1; D[:,j]=Lg.legval(x,Lg.legder(c)) if j else 0
    return A,D@Vi
def oned(br,p,q):
    xn=gll(p); g,w=Lg.leggauss(q); A,D=lag(xn,g); ne=len(br)-1; n=ne*p+1
    R=[];C=[];VA=[];VD=[];X=np.zeros(n);G=[];W=[]
    for e in range(ne):
        h=br[e+1]-br[e]; X[e*p:e*p+p+1]=br[e]+(xn+1)*h/2; G.append(br[e]+(g+1)*h/2); W.append(w*h/2)
        for i in range(q):
            for j in range(p+1): R.append(e*q+i);C.append(e*p+j);VA.append(A[i,j]);VD.append(D[i,j]*2/h)
    sh=(ne*q,n)
    d0=lag(xn,np.array([-1.]))[1][0]*2/(br[1]-br[0])
    return X,np.concatenate(G),np.concatenate(W),sp.csr_matrix((VA,(R,C)),sh),sp.csr_matrix((VD,(R,C)),sh),d0
def run(L,H,p,dl):
    dm=min(dl)
    bx=np.r_[0,np.geomspace(dm*0.8,L,int(np.log(L/dm)/np.log(1.8))+2)]
    by=np.r_[0,np.geomspace(dm**(2/3)*0.3,H/2,int(np.log(H/2/dm**(2/3)/.3)/np.log(1.8))+2)]
    X,gx,wx,Ax,Dx,d0=oned(bx,p,p+4); Y,gy,wy,Ay,Dy,_=oned(by,p,p+4)
    nx,ny=len(X),len(Y); print('dof',nx*ny,flush=True)
    V=sp.kron(Ax,Ay).tocsr(); W=np.kron(wx,wy); Wd=sp.diags(W)
    M=lambda A,B,w:([email redacted](w)@B)
    K=(sp.kron(M(Dx,Dx,wx),M(Ay,Ay,wy))+sp.kron(M(Ax,Ax,wx),M(Dy,Dy,wy))).tocsr()
    I=np.arange(nx*ny).reshape(nx,ny)
    inn=I[1:-1,1:].ravel(); left=I[0,1:]; al=np.r_[left,inn]
    pot=lambda c:([email redacted](W*c)@V)
    # S
    s=np.zeros(nx*ny); s[inn]=(0.9*np.outer(np.sin(np.pi*X/L),np.sin(np.pi*Y/H)))[1:-1,1:].ravel()
    for it in range(40):
        q=V@s; g=(K@s+V.T@(W*(q**3-q)))[inn]; J=(K+pot(3*q*q-1))[inn][:,inn]
        d=sla.spsolve(J.tocsc(),-g); s[inn]+=d
        if abs(d).max()<1e-13: break
    q=V@s; Einf=.5*s@(K@s)+W@(q**4/4-q**2/2)
    # weak a(y): int a phi(0,.) = -(K s+ (s^3-s))_left ; and pointwise derivative
    a=[email redacted](nx,ny)[:len(d0)]
    ag=Ay@a; Aq=2*l/3*([email redacted](ag)**1.5)
    dy0=lag(gll(p),np.array([-1.]))[1][0]*2/(by[1]-by[0]); c=dy0@a[:len(dy0)]
    # Z
    KZ=(K+pot(3*q*q-1)).tocsr(); Z=np.zeros(nx*ny); Z[left]=l*np.sqrt(np.abs(a[1:]))
    Z[inn]=sla.spsolve(KZ[inn][:,inn].tocsc(),-(KZ[inn][:,left]@Z[left])); B=.5*Z@(KZ@Z)
    print(f'Einf(half)={Einf:.12f} A={Aq:.12f} B={B:.12f} c={c:.10f}',flush=True)
    XX=np.repeat(X,ny); aa=np.tile(np.sqrt(np.abs(a)),nx)
    na=len(al); ni=len(inn); out=[]
    # unknown: u on al, v on inn ; v(left)=u(left)
    P=sp.lil_matrix((nx*ny,na+ni)); Pu=sp.csr_matrix((np.ones(na),(al,np.arange(na))),(nx*ny,na+ni))
    Pv=sp.csr_matrix((np.ones(na),(np.r_[left,inn],np.r_[np.arange(len(left)),na+np.arange(ni)])),(nx*ny,na+ni))
    prev=None
    for dlt in dl:
        Kc=dlt**-4.
        if True:
            t=XX*aa/dlt; g=np.exp(-.9*t-.35*t*t)*.4
            r=dlt**(2/3)*c**(-1/3); yy=np.tile(Y,nx); ch=1-np.exp(-(yy/r)**1.0)
            u=s+dlt*Z*ch+dlt*aa*ch*g; v=dlt*aa*ch*(l+.4)*np.exp(-.7*t-.4*t*t)
            x=np.r_[u[al],v[inn]]; x[:len(left)]=.5*(u[left]+v[left])
        def en(x):
            u=V@(Pu@x);v=V@(Pv@x); return .5*(Pu@x)@(K@(Pu@x))+.5*(Pv@x)@(K@(Pv@x))+W@(-(u*u+v*v)/2+(u**4+v**4)/4+Kc/2*u*u*v*v)
        e0=en(x)
        for it in range(80):
            uu=Pu@x; vv=Pv@x; u=V@uu; v=V@vv
            G=Pu.T@(K@uu+V.T@(W*(-u+u**3+Kc*u*v*v)))+Pv.T@(K@vv+V.T@(W*(-v+v**3+Kc*v*u*u)))
            off=pot(2*Kc*u*v)
            Hh=Pu.T@(K+pot(-1+3*u*u+Kc*v*v))@Pu+Pv.T@(K+pot(-1+3*v*v+Kc*u*u))@Pv+Pu.T@off@Pv+Pv.T@off@Pu
            d=sla.spsolve(Hh.tocsc(),-G); st=1.
            if G@d>0: d=-G/abs(Hh.diagonal())
            while st>1e-5 and en(x+st*d)>e0+1e-14: st/=2
            x=x+st*d; e1=en(x); dec=abs(G@d); e0=e1
            if dec<1e-17: break
        # half box counts one end; N/(delta^(8/3) c^(2/3))
        N=e1-Einf+dlt*Aq-dlt**2*B; w=Pu@x-Pv@x
        print(f'delta={dlt:.6g} K={Kc:.3g} it={it} N={N:.6e} ratio={N/(dlt**(8/3)*c**(2/3)):.6f} minw={w.min():.1e}',flush=True)
        out.append(N/(dlt**(8/3)*c**(2/3)))
    z=np.array(dl)**(1/3)
    for k in (1,2,3):
        if len(dl)>k: print('extrapolated (powers of delta^(1/3), degree',k,'):',np.polyfit(z[-k-1:],out[-k-1:],k)[-1])
if __name__=="__main__":
    L,H,p=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); run(L,H,p,[.1,.05,.025,.0125,.00625,.003125,.0015625])
E
(OMP_NUM_THREADS=2 timeout 3000 python3 -I out/src/box_energy.py 6 6 7 > out/runs/box_6_6.log 2>&1; OMP_NUM_THREADS=2 timeout 3000 python3 -I out/src/box_energy.py 5 9 7 > out/runs/box_5_9.log 2>&1) &
sleep 100; tail -5 out/runs/box_6_6.log

description:
Write and start an independent box energy test in the background

timeout:
200000
````

### TOOL RESULT  2026-12-30T00:47:00

````
[1]+  Done                    ( OMP_NUM_THREADS=2 timeout 3000 python3 -I out/src/box_energy.py 6 6 7 > out/runs/box_6_6.log 2>&1; OMP_NUM_THREADS=2 timeout 3000 python3 -I out/src/box_energy.py 5 9 7 > out/runs/box_5_9.log 2>&1 )
delta=0.003125 K=1.05e+10 it=4 N=9.125090e-10 ratio=0.008923 minw=0.0e+00
delta=0.0015625 K=1.68e+11 it=4 N=2.859436e-10 ratio=0.017754 minw=0.0e+00
extrapolated (powers of delta^(1/3), degree 1 ): 0.05173014166057525
extrapolated (powers of delta^(1/3), degree 2 ): 0.052685767132699436
extrapolated (powers of delta^(1/3), degree 3 ): 0.052818816933511356
````

### TOOL CALL Bash  2026-12-30T00:47:03

````
command:
cd /WORK/PC-9014260; cat out/runs/box_6_6.log; tail -12 out/runs/box_5_9.log; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Box certificate tested in floating point (lower bound about 0.03). Independent box energies in two boxes extrapolate near 0.052." >> out/log.md

description:
Show both box test logs and log the step
````

### TOOL RESULT  2026-12-30T00:47:03

````
dof 10396
Einf(half)=-0.442730054575 A=0.332441444711 B=0.004860655921 c=0.3429219473
delta=0.1 K=1e+04 it=4 N=-8.161486e-05 ratio=-0.077322 minw=0.0e+00
delta=0.05 K=1.6e+05 it=4 N=-8.789089e-06 ratio=-0.052872 minw=0.0e+00
delta=0.025 K=2.56e+06 it=4 N=-8.498502e-07 ratio=-0.032462 minw=0.0e+00
delta=0.0125 K=4.1e+07 it=4 N=-6.465457e-08 ratio=-0.015681 minw=0.0e+00
delta=0.00625 K=6.55e+08 it=4 N=-1.336147e-09 ratio=-0.002058 minw=0.0e+00
delta=0.003125 K=1.05e+10 it=4 N=9.125090e-10 ratio=0.008923 minw=0.0e+00
delta=0.0015625 K=1.68e+11 it=4 N=2.859436e-10 ratio=0.017754 minw=0.0e+00
extrapolated (powers of delta^(1/3), degree 1 ): 0.05173014166057525
extrapolated (powers of delta^(1/3), degree 2 ): 0.052685767132699436
extrapolated (powers of delta^(1/3), degree 3 ): 0.052818816933511356
dof 9752
Einf(half)=-0.654466590279 A=0.674427995835 B=-0.021377571911 c=0.3318162568
delta=0.1 K=1e+04 it=4 N=-1.673381e-04 ratio=-0.162055 minw=0.0e+00
delta=0.05 K=1.6e+05 it=4 N=-1.944401e-05 ratio=-0.119564 minw=0.0e+00
delta=0.025 K=2.56e+06 it=4 N=-2.182994e-06 ratio=-0.085234 minw=0.0e+00
delta=0.0125 K=4.1e+07 it=4 N=-2.320032e-07 ratio=-0.057518 minw=0.0e+00
delta=0.00625 K=6.55e+08 it=4 N=-2.239175e-08 ratio=-0.035249 minw=0.0e+00
delta=0.003125 K=1.05e+10 it=4 N=-1.742497e-09 ratio=-0.017417 minw=0.0e+00
delta=0.0015625 K=1.68e+11 it=4 N=-4.966807e-11 ratio=-0.003152 minw=0.0e+00
extrapolated (powers of delta^(1/3), degree 1 ): 0.05172869503048341
extrapolated (powers of delta^(1/3), degree 2 ): 0.05265055762894636
extrapolated (powers of delta^(1/3), degree 3 ): 0.052821054614429784
````

### TOOL CALL Bash  2026-12-30T00:47:45

````
command:
cd /WORK/PC-9014260; cat > out/src/make_certificate.py <<'E'
# Floating-point search for the trial pairs. Writes certificate.json (integers over 2^bits). No rigour needed here.
# usage: python3 -I make_certificate.py SRC_DIR OUT_FILE
import sys, json; sys.path.insert(0,sys.argv[1])
import numpy as np
from explore import solve, leg01
from numpy.polynomial import legendre as Lg
bits=44
def layer(T,n):
    g,w=Lg.leggauss(4*n); t=(g+1)/2*T; W=w*T/2
    V,D=leg01(n,(g+1)/2,T); Vw=t[:,None]*V; Dw=V+t[:,None]*D
    V1,_=leg01(n,np.array([1.]),T)
    fit=lambda F,v:np.linalg.lstsq(F,v,rcond=None)[0]
    U=np.sqrt(.6+(t+.35)**2); R=.9*np.exp(-.8*t-.4*t*t); cz=fit(V,U+R); cw=fit(Vw,U-R)
    Kz=D.T@(W[:,None]*D);Kw=Dw.T@(W[:,None]*Dw); b=np.r_[.5*V1[0],.5*T*V1[0]]
    for it in range(50):
        z=V@cz;y=Vw@cw;P=z*z-y*y
        gr=np.r_[.5*Kz@cz+V.T@(W*P*z)/8,.5*Kw@cw-Vw.T@(W*P*y)/8]-b
        H=np.block([[.5*Kz+V.T@((W*(3*z*z-y*y)/8)[:,None]*V),-V.T@((W*z*y/4)[:,None]*Vw)],[-Vw.T@((W*z*y/4)[:,None]*V),.5*Kw+Vw.T@((W*(3*y*y-z*z)/8)[:,None]*Vw)]])
        d=-np.linalg.solve(H,gr); cz+=d[:n];cw+=d[n:]
        if abs(d).max()<1e-14: break
    print('layer steps',it,'trace',(V.T*0).sum()+0.5*Lg.legval(-1.,cz))
    return cz,cw
q=lambda A:[[int(round(float(v)*2**bits)) for v in r] for r in np.atleast_2d(A)]
T,n=5,26
a,b=layer(T,n)
out={'bits':bits,'layer':{'T':T,'z':q(a)[0],'w':q(b)[0]},'boxes':[]}
for N,nx,ny in ((4,16,14),(6,24,20)):
    cz,cw,m=solve(N,N,nx,ny); out['boxes'].append({'N':N,'z':q(cz),'w':q(cw)})
json.dump(out,open(sys.argv[2],'w'),separators=(',',':'))
E
time OMP_NUM_THREADS=8 python3 -I out/src/make_certificate.py $PWD/out/src out/certificate.json; ls -la out/certificate.json

description:
Generate the trial-pair certificate
````

### TOOL RESULT  2026-12-30T00:47:46

````
layer steps 4 trace 0.7280029151062963
   q parts 0.024244772489714347 0.0054313294473431585 0.001962072252091608
N=4 Y0=4 nx=16 ny=14 m=0.048448 Bp=0.0278 Bq=0.0316 [0.0076 0.0022 0.0002 0.0018 | 0.0915 0.0197 0.0010] th=0.4259 uvmin=-2.76e-04 loss=0.00063 tail=0.01707 LB=0.03075
   q parts 0.021287661689460263 0.0033704325951688396 0.0011578660422588867
N=6 Y0=6 nx=24 ny=20 m=0.049429 Bp=0.0287 Bq=0.0258 [0.0059 0.0014 0.0001 0.0010 | 0.0776 0.0136 0.0005] th=0.4192 uvmin=-2.27e-04 loss=0.00049 tail=0.01392 LB=0.03501

real	0m1.541s
user	0m11.968s
sys	0m0.116s
-rw-rw-r-- 1 user user 16451 Dec 30 00:47 out/certificate.json
````

### TOOL CALL Bash  2026-12-30T00:48:30

````
command:
cd /WORK/PC-9014260; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the endpoint constant Xi. Run: python3 -I verify.py   (inside out/)
Rigorous part: exact integers and fractions, and mpmath interval arithmetic (outward rounding).
Floating-point part: labelled TEST, never part of a proof."""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb, lcm
import numpy as np
import mpmath
from mpmath import iv
iv.prec = 1400
HERE = os.path.dirname(os.path.abspath(__file__))
CERT = json.load(open(os.path.join(HERE, 'certificate.json')))
t0 = time.time()

# ---------- intervals ----------
def I(q):
    if isinstance(q, Fr): return iv.mpf(q.numerator) / iv.mpf(q.denominator)
    return iv.mpf(q)
def up(x): return iv.mpf(x.b)
def pos(x):                     # enclosure of a quantity known to be >= 0
    return iv.mpf([0 if x.a < 0 else x.a, x.b])
def sq(x): return iv.sqrt(pos(x))
def show(x, d=12): return '[%s, %s]' % (mpmath.nstr(mpmath.mpf(x.a), d), mpmath.nstr(mpmath.mpf(x.b), d))
def F(s): return I(Fr(s))

# ---------- exact polynomials: integer coefficient array times a fraction ----------
def pack(A, B):                 # evaluate sum a_k 2^(B k), signed
    nb = B // 8
    p = b''.join((int(a) if a > 0 else 0).to_bytes(nb, 'little') for a in A)
    m = b''.join((-int(a) if a < 0 else 0).to_bytes(nb, 'little') for a in A)
    return int.from_bytes(p, 'little') - int.from_bytes(m, 'little')
def unpack(v, B, n):
    nb = B // 8; sg = 1
    if v < 0: v, sg = -v, -1
    b = v.to_bytes(nb * (n + 1), 'little'); out = []; c = 0; half = 1 << (B - 1); full = 1 << B
    for k in range(n):
        d = int.from_bytes(b[k * nb:(k + 1) * nb], 'little') + c
        if d >= half: d -= full; c = 1
        else: c = 0
        out.append(sg * d)
    assert int.from_bytes(b[n * nb:], 'little') + c == 0
    return out
class P:                        # two variables x,y in [0,1]; one variable: second size 1
    def __init__(s, a, f=Fr(1)): s.a = a; s.f = Fr(f)
    def __mul__(s, o):
        if not isinstance(o, P): return P(s.a, s.f * o)
        (n, m), (k, l) = s.a.shape, o.a.shape; M = m + l - 1
        big = lambda A: max(int(abs(v)).bit_length() for v in A.ravel())
        B = big(s.a) + big(o.a) + (min(n, k) * min(m, l)).bit_length() + 2; B = 8 * (B // 8 + 1)
        def pad(A): Z = np.zeros((A.shape[0], M), dtype=object); Z[:, :A.shape[1]] = A; return Z.ravel()
        v = pack(pad(s.a), B) * pack(pad(o.a), B)
        R = np.array(unpack(v, B, (n + k) * M), dtype=object).reshape(n + k, M)[:n + k - 1]
        return P(R, s.f * o.f)
    __rmul__ = __mul__
    def __add__(s, o):
        d = lcm(s.f.denominator, o.f.denominator); p, q = int(s.f * d), int(o.f * d)
        R = np.zeros((max(s.a.shape[0], o.a.shape[0]), max(s.a.shape[1], o.a.shape[1])), dtype=object)
        R[:s.a.shape[0], :s.a.shape[1]] += s.a * p; R[:o.a.shape[0], :o.a.shape[1]] += o.a * q
        return P(R, Fr(1, d))
    def __sub__(s, o): return s + o * Fr(-1)
    def dx(s):
        if s.a.shape[0] == 1: return P(s.a * 0)
        return P(s.a[1:] * np.arange(1, s.a.shape[0]).astype(object)[:, None], s.f)
    def T(s): return P(s.a.T, s.f)
    def dy(s): return s.T().dx().T()
    def shift(s, i, j):         # times x^i y^j
        R = np.zeros((s.a.shape[0] + i, s.a.shape[1] + j), dtype=object); R[i:, j:] = s.a; return P(R, s.f)
    def atx(s, x):              # polynomial in y (stored in the first index)
        w = [Fr(x)**k for k in range(s.a.shape[0])]; d = lcm(*[q.denominator for q in w])
        return P(np.array([[sum(int(w[k] * d) * int(s.a[k, j]) for k in range(len(w)))] for j in range(s.a.shape[1])], dtype=object), s.f / d)
    def aty(s, y): return s.T().atx(y)
    def int(s, x0=Fr(0), x1=Fr(1)):   # over [x0,x1] x [0,1]
        n, m = s.a.shape; dm = lcm(*range(1, m + 1)); wy = [dm // (j + 1) for j in range(m)]
        t = Fr(0)
        rows = [sum(int(s.a[i, j]) * wy[j] for j in range(m)) for i in range(n)]
        d = lcm(*range(1, n + 1)) ; X0, X1 = Fr(x0), Fr(x1); D = lcm(X0.denominator, X1.denominator)
        A0, A1 = int(X0 * D), int(X1 * D); num = 0
        for i in range(n): num += rows[i] * (d // (i + 1)) * (A1**(i + 1) - A0**(i + 1)) * D**(n - i - 1)
        return Fr(num, d * dm * D**n) * s.f
def leg_poly(C, bits):          # coefficients in shifted Legendre products -> monomials
    C = np.array(C, dtype=object); n, m = C.shape
    def L(n): return np.array([[(-1)**(j + k) * comb(j, k) * comb(j + k, k) if k <= j else 0 for k in range(n)] for j in range(n)], dtype=object)
    return P(L(n).T.dot(C).dot(L(m)), Fr(1, 2**bits))

# ---------- Bernstein enclosures ----------
def bern_mats(n, parts):        # rows: Bernstein coefficients on [i/parts,(i+1)/parts] from monomials; common integer scale
    d = n - 1; L = lcm(*[comb(d, k) for k in range(n)]); out = []
    for i in range(parts):
        M = np.zeros((n, n), dtype=object)
        # x=(i+s)/parts, x^k = parts^-k sum_r C(k,r) i^(k-r) s^r ; s^r -> C(j,r)/C(d,r)
        for k in range(n):
            for j in range(n):
                M[j, k] = sum(comb(k, r) * i**(k - r) * comb(j, r) * (L // comb(d, r)) for r in range(min(j, k) + 1)) * parts**(d - k)
        out.append(M)
    return out, L * parts**d
def bern_range(p, parts):       # lower and upper bounds on each patch
    Mx, sx = bern_mats(p.a.shape[0], parts); My, sy = bern_mats(p.a.shape[1], parts) if p.a.shape[1] > 1 else ([np.array([[1]], dtype=object)], 1)
    f = p.f / (sx * sy); lo = {}; hi = {}
    for j, m in enumerate(My):
        A = p.a.dot(m.T)
        for i, mx in enumerate(Mx):
            B = mx.dot(A); a, b = B.min() * f, B.max() * f
            lo[i, j], hi[i, j] = (a, b)
    return lo, hi
def product_low(p, q, parts, weight=lambda k: Fr(1), sel=lambda k: True):   # lower bound of p*q*weight
    a, b = bern_range(p, parts); c, d = bern_range(q, parts); best = None
    for k in a:
        if not sel(k): continue
        v = min(a[k] * c[k], a[k] * d[k], b[k] * c[k], b[k] * d[k])
        if v < 0: v *= weight(k)
        best = v if best is None else min(best, v)
    return best

# ---------- one-dimensional layer: enclosure of l ----------
def layer_enclosure(cert, spoil=0):
    T = cert['T']; b = CERT['bits']
    z = leg_poly([[v] for v in cert['z']], b); w = leg_poly([[v] for v in cert['w']], b).shift(1, 0) * T
    if spoil: z = z + P(np.array([[1]], dtype=object), Fr(spoil))
    def J(z, w):
        pr = z * z - w * w; dz, dw = z.dx(), w.dx()
        return (dz * dz + dw * dw).int() / (4 * T) + T * (pr * pr).int() / 32 + Fr(T, 2) - (z.atx(1).a[0, 0] * z.f / 1 * 0 + val(z, 1) + val(w, 1)) / 2
    def val(p, x): q = p.atx(x); return q.a[0, 0] * q.f
    u, v = (z + w) * Fr(1, 2), (z - w) * Fr(1, 2)
    e = J(z, w)
    # upper bound on m: make R(T)=0 by subtracting a multiple of t (this keeps the common trace at 0)
    vt = val(v, 1); lin = P(np.array([[0], [1]], dtype=object), vt); v2 = v - lin
    up_m = J(u + v2, u - v2)
    uv = u * v
    c = product_low(u, v, 20, sel=lambda k: k[0] < 4)              # uv >= c on [0,T/5]
    nu = max(Fr(0), -product_low(u, v, 20))                      # uv >= -nu on [0,T]
    assert c > 0 and T == 5
    rp = z.dx().dx() * Fr(-1, T * T) + uv * z; rq = w.dx().dx() * Fr(-1, T * T) - uv * w
    n1 = lambda r: sq(I(T * T * (r * r).int()))                   # L1 norm <= sqrt(T) L2 norm
    dz, dw = z.dx(), w.dx()
    Bp = n1(rp) + abs(I(val(dz, 1) / T - 1)) + abs(I(val(dz, 0) / T))
    Bq = iv.sqrt(I(T)) * (n1(rq) + abs(I(val(dw, 1) / T - 1)))
    s = 1 / c + T; kp = 1 - nu * T * s
    theta = T * T * uv.shift(1, 0).int() + nu * Fr(T * T, 2); kq = 1 - theta
    assert kp > 0 and kq > 0
    loss = up(Bp)**2 * I(s / (4 * kp)) + up(Bq)**2 * I(1 / (4 * kq))
    m = iv.mpf([(I(e) - loss).a, I(up_m).b]); l = -m * 3 / 2
    return l, loss, theta

# ---------- box [0,N]^2 : lower bound of inf F_N ----------
def laurent(k, lead):           # ((s^-2 - s^2)/2)^k * s^lead as {exponent: Fraction}
    return {lead - 2 * k + 4 * j: Fr((-1)**j * comb(k, j), 2**k) for j in range(k + 1)}
def integ(d, a, b):
    t = iv.mpf(0)
    for e, c in d.items():
        assert e != -1
        g = (lambda s: s**(e + 1) if e + 1 >= 0 else 1 / s**(-e - 1))
        t += I(c / (e + 1)) * (g(b) - g(a))
    return t
def box(cert, l, parts=24, spoil=0, verbose=True):
    N = cert['N']; b = CERT['bits']
    z = leg_poly(cert['z'], b).shift(0, 1) * N; w = leg_poly(cert['w'], b).shift(1, 1) * (N * N)
    if spoil: w = w + w * Fr(spoil)
    deg = max(max(z.a.shape), max(w.a.shape)) + 2
    s2 = iv.sqrt(iv.mpf(2)); mu1 = iv.sqrt(s2 - 1); q1 = iv.sqrt(1 + s2); one = iv.mpf(1); rN = iv.sqrt(I(N)); as1 = iv.log(1 + s2)
    top = [l * rN * integ(laurent(k, -2), mu1, one) for k in range(deg)]              # int x^k Z_Y dX
    def right_k(k):                                                                  # int y^k Z_X dY
        d = {}
        for e, c in laurent(k, 0).items():
            c = c * (-1)**k; d[e] = d.get(e, 0) + c; d[e - 2] = d.get(e - 2, 0) - c
        return -l * iv.sqrt(I(Fr(N, 2))) * integ(d, one, q1)
    right = [right_k(k) for k in range(deg)]
    lin = lambda p, mom: sum((I(p.a[k, 0] * p.f) * mom[k] for k in range(p.a.shape[0])), iv.mpf(0))
    X1 = P(np.array([[0], [1]], dtype=object), N)                                     # X=N x
    pr = z * z - w * w
    zx, zy, wx, wy = z.dx(), z.dy(), w.dx(), w.dy()
    grad = sum((g * g).int() for g in (zx, zy, wx, wy)) / 4
    inter = N * N * (pr * pr).int() / 32
    u, v = (z + w) * Fr(1, 2), (z - w) * Fr(1, 2)
    ut, ur = u.aty(1), u.atx(1)
    E = I(grad + inter - N * (X1 * ut).int() - N * (X1 * ur).int()) - lin(ut, top) - lin(ur, right)
    const = 4 * l / 15 * I(N)**2 * rN - l * l * N / 2 + l * l / 2 * N * as1 + I(Fr(N**4, 3)) + N * N * (top[1] + right[1])
    val = E + const
    # residuals
    uvz = pr * Fr(1, 4)
    lap = lambda p: (p.dx().dx() + p.dy().dy()) * Fr(1, N * N)
    rp = uvz * z - lap(z); rq = (uvz * w + lap(w)) * Fr(-1)
    two_pi = 2 / iv.pi; cP = up(two_pi * N)
    r2 = rq * rq; xs = Fr(5, 16)
    n_rp = sq(I(N * N * (rp * rp).int()))
    n_rq = sq(I(4 * N**4 * r2.shift(2, 0).int(Fr(0), xs)) + cP**2 * I(N * N * r2.int(xs, Fr(1))))
    tp = zy.aty(1) * Fr(1, N) - X1; tq = wy.aty(1) * Fr(1, N) - X1
    zz = l * l / 4 * (as1 + iv.log(iv.mpf(2)) / 2); zzX = l * l * N / 4 * (s2 - iv.pi / 4)
    n_tp = sq(I(N * (tp * tp).int()) - 2 * lin(tp, top) + zz)
    n_tq = sq(iv.pi / 2 * (I(N * N * (tq * tq).shift(1, 0).int()) - 2 * N * lin(tq.shift(1, 0), top) + zzX))
    gp = zx.atx(1) * Fr(1, N) - X1; gq = wx.atx(1) * Fr(1, N) - X1; zr = l * l / 4 * (as1 - iv.pi / 4)
    n_gp = sq(I(N * (gp * gp).int()) - 2 * lin(gp, right) + zr); n_gq = sq(I(N * (gq * gq).int()) - 2 * lin(gq, right) + zr)
    lp = zx.atx(0) * Fr(1, N); n_lp = sq(I(N * (lp * lp).int()))
    cV = sq(cP**2 / N + cP)
    Bp = cP * n_rp + rN * n_tp + cV * (n_gp + n_lp); Bq = n_rq + n_tq + cV * n_gq
    # sign and size of uv = (y N)^2 * (u/(yN)) (v/(yN))
    uy, vy = P(u.a[:, 1:], u.f), P(v.a[:, 1:], v.f)
    nu = max(Fr(0), -product_low(uy, vy, parts, weight=lambda k: Fr(k[1] + 1, parts)**2))
    sl = uvz.shift(1, 0) * (N * N); ny = sl.a.shape[1]; dn = lcm(*range(1, sl.a.shape[0] + 1))
    prof = P(np.array([[sum(int(sl.a[i, j]) * (dn // (i + 1)) for i in range(sl.a.shape[0]))] for j in range(ny)], dtype=object), sl.f / dn)
    theta = max(bern_range(prof, 40)[1].values()) + nu * Fr(N * N, 2)
    kp = 1 - cP**2 * I(nu); kq = 1 - I(theta)
    if not (kp.a > 0 and kq.a > 0): return None
    loss = up(Bp)**2 / (4 * kp) + up(Bq)**2 / (4 * kq)
    low = iv.mpf((val - loss).a)
    if verbose:
        print('   box N=%d: trial value %s' % (N, show(val)))
        print('   residual bounds B_p <= %s, B_q <= %s, theta <= %s, nu <= %s, loss <= %s' % tuple(mpmath.nstr(mpmath.mpf(q.b), 5) for q in (Bp, Bq, I(theta), I(nu), loss)))
        print('   lower bound of the infimum: %s   (%.0f s)' % (mpmath.nstr(mpmath.mpf(low.a), 8), time.time() - t0), flush=True)
    return val, low
def tail(l, Y0):                # upper bound of -int_{Y0}^inf s(Y) dY
    Y = I(Y0); x0 = l / 2 / (Y * iv.sqrt(Y))
    return up(l**3 / (8 * iv.sqrt(Y)) + l**4 / (384 * Y**2) / ((1 - x0) * iv.sqrt(1 - x0)))
E
echo ok

description:
Write the rigorous core of the checker
````

### TOOL RESULT  2026-12-30T00:48:30

````
ok
````

### TOOL CALL Bash  2026-12-30T00:48:41

````
command:
cd /WORK/PC-9014260; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace("(z.atx(1).a[0, 0] * z.f / 1 * 0 + val(z, 1) + val(w, 1)) / 2","(val(z, 1) + val(w, 1)) / 2")
open(p,'w').write(s)
E
cat > /tmp/t1_$$.py <<'E'
import sys,types,time
src=open(sys.argv[1]).read(); g={'__file__':sys.argv[1],'__name__':'x'}; exec(compile(src,'v','exec'),g)
l,loss,th=g['layer_enclosure'](g['CERT']['layer']); print('l',g['show'](l,20),'loss',g['show'](loss),float(th))
for i in (0,1):
    v,low=g['box'](g['CERT']['boxes'][i],l); N=g['CERT']['boxes'][i]['N']; t=g['tail'](l,N); print('tail',g['show'](t),'LB',g['show'](low-t))
E
time python3 -I /tmp/t1_$$.py $PWD/out/verify.py

description:
Run the rigorous core on the certificate

timeout:
600000
````

### TOOL RESULT  2026-12-30T00:48:47

````
l [0.64844062769985510997, 0.64844062770005017615] loss [3.57813105487e-16, 3.57813105487e-16] 0.41028147250566627
   box N=4: trial value [0.0484478822506, 0.0484487291272]
   residual bounds B_p <= 0.02874, B_q <= 0.046359, theta <= 0.42922, nu <= 0.00043308, loss <= 0.0011484
   lower bound of the infimum: 0.047299481   (1 s)
tail [0.0170714453822, 0.0170714453822] LB [0.0302280354092, 0.0302280354092]
   box N=6: trial value [-0.118803694005, 0.217662551143]
   residual bounds B_p <= 2.4273, B_q <= 16.266, theta <= 0.42635, nu <= 0.00043888, loss <= 116.79
   lower bound of the infimum: -116.91198   (6 s)
tail [0.0139270015542, 0.0139270015542] LB [-116.925910753, -116.925910753]

real	0m5.917s
user	0m5.857s
sys	0m0.056s
````

### TOOL CALL Bash  2026-12-30T00:48:54

````
command:
cd /WORK/PC-9014260; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("top = [l * rN * integ","top = [rN * integ")
r("# int x^k Z_Y dX","# (1/l) int x^k Z_Y dX")
r("# int y^k Z_X dY","# (1/l) int y^k Z_X dY")
r("return -l * iv.sqrt(I(Fr(N, 2)))","return -iv.sqrt(I(Fr(N, 2)))")
r("- lin(ut, top) - lin(ur, right)","- l * (lin(ut, top) + lin(ur, right))   # l is factored out, so its width is not amplified")
r("N * N * (top[1] + right[1])","N * N * l * (top[1] + right[1])")
r("- 2 * lin(tp, top)","- 2 * l * lin(tp, top)")
r("- 2 * N * lin(tq.shift(1, 0), top)","- 2 * N * l * lin(tq.shift(1, 0), top)")
r("- 2 * lin(gp, right)","- 2 * l * lin(gp, right)"); r("- 2 * lin(gq, right)","- 2 * l * lin(gq, right)")
open(p,'w').write(s)
E
python3 -I /tmp/t1_*.py $PWD/out/verify.py

description:
Factor l out of the moments and rerun
````

### TOOL RESULT  2026-12-30T00:49:00

````
l [0.64844062769985510997, 0.64844062770005017615] loss [3.57813105487e-16, 3.57813105487e-16] 0.41028147250566627
   box N=4: trial value [0.0484483056863, 0.0484483056915]
   residual bounds B_p <= 0.027781, B_q <= 0.031636, theta <= 0.42922, nu <= 0.00043308, loss <= 0.00063186
   lower bound of the infimum: 0.04781645   (1 s)
tail [0.0170714453822, 0.0170714453822] LB [0.030745004413, 0.030745004413]
   box N=6: trial value [0.0494294285626, 0.0494294285755]
   residual bounds B_p <= 0.028657, B_q <= 0.025814, theta <= 0.42635, nu <= 0.00043888, loss <= 0.00049704
   lower bound of the infimum: 0.048932387   (6 s)
tail [0.0139270015542, 0.0139270015542] LB [0.0350053850469, 0.0350053850469]
````

### TOOL CALL Bash  2026-12-30T00:51:47

````
command:
cd /WORK/PC-9014260; cat >> notes.md <<'E'
## 02:00 STATUS: all three parts done on paper + certificate. verify.py core works: l in [0.64844062769985,0.64844062770006], box N=6 inf>=0.048932, tail<=0.013927, Xi>=0.035005.
Box energies (out/src/box_energy.py): 6x6 and 5x9 both extrapolate to 0.0527-0.0528 in delta^(1/3) => universality confirmed numerically.
Proof structure: L1 layer, L2 theta<1, L3 identities, L4 outer fields, L5 tip functional (class A bounded support), L6 residual slices w^(3/2), L7 coercivity by compactness,
L8 density (good slice Y*, freeze, cut), base energy, theorem; positivity: |.|, slices with y=u-omega, box F_N. Grad version of Z.k for energies, trace version for residual.
E
python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
old=s[s.index("def show(x"):s.index("def F(s)")]
new='''def frac(e):                    # exact value of an endpoint
    sg, man, ex, _ = e._mpi_[0]; q = Fr(int(man)) * Fr(2)**int(ex); return -q if sg else q
def dec(q, d, upward):          # decimal string rounded down or up
    n = q * 10**d; k = -((-n.numerator) // n.denominator) if upward else n.numerator // n.denominator
    return ('-' if k < 0 else '') + '%d.%0*d' % (abs(k) // 10**d, d, abs(k) % 10**d)
def show(x, d=12): return '[%s, %s]' % (dec(frac(x.a), d, False), dec(frac(x.b), d, True))
def hi(x, d=6): return dec(frac(x.b), d, True)
def lo(x, d=6): return dec(frac(x.a), d, False)
'''
s=s.replace(old,new)
a=s.index("        print('   residual bounds"); b=s.index("    return val, low")
s=s[:a]+'''        print('   residual bounds B_p <= %s, B_q <= %s, theta <= %s, nu <= %s, loss <= %s' % tuple(hi(q) for q in (Bp, Bq, I(theta), I(nu), loss)))
        print('   lower bound of the infimum: %s   (%.0f s)' % (lo(low, 8), time.time() - t0), flush=True)
'''+s[b:]
s=s.replace("float(th)","th")
s+='''
# ---------- claim 1: exact algebra ----------
def algebra():
    import sympy as sp
    u, v, p, q, K = sp.symbols('u v p q K'); f, g = p + q, p - q; U, V = u + f, v + g
    r0, r1 = u**2 + v**2, U**2 + V**2
    W = lambda a, b: -(a**2 + b**2) / 2 + (a**4 + b**4) / 4 + K * a**2 * b**2 / 2
    rhs = (r0 - 1) * (p**2 + q**2) + (K - 1) * u * v * (p**2 - q**2) + (r1 - r0)**2 / 4 + (K - 1) * (U * V - u * v)**2 / 2
    lhs = W(U, V) - W(u, v) - sp.diff(W(u, v), u) * f - sp.diff(W(u, v), v) * g
    a = sp.expand(lhs - rhs) == 0
    loc = U**2 * V**2 / 2 - u**2 * v**2 / 2 - u * v**2 * f - u**2 * v * g
    b = sp.expand(loc - (v * f + u * g + f * g)**2 / 2 - u * v * (p**2 - q**2)) == 0
    S, h = sp.symbols('S h')           # expansion about S used for the numerator
    k = (S + h)**4 / 4 - (S + h)**2 / 2 - S**4 / 4 + S**2 / 2 - (S**3 - S) * h
    c = sp.expand(k - (3 * S**2 - 1) * h**2 / 2 - S * h**3 - h**4 / 4) == 0
    d, cc = sp.symbols('d c', positive=True); R = sp.Rational
    r, al = d**R(2, 3) * cc**R(-1, 3), d**R(4, 3) * cc**R(1, 3)
    e = [sp.simplify(x) == 0 for x in (cc * r**2 - al, d * sp.sqrt(cc * r) - al, al**2 * r**2 / d**4 - 1, al**2 - d**R(8, 3) * cc**R(2, 3))]
    bad = sp.expand(loc - (v * f + u * g + f * g)**2 / 2 + u * v * (p**2 - q**2)) == 0     # wrong sign: must not vanish
    return a and b and c and all(e), bad

# ---------- TESTS in floating point ----------
def test_closed_forms(N=6):
    mp = mpmath.mp; mp.dps = 50; l = mp.mpf(1); q = lambda f: mp.quad(f, mp.linspace(0, N, 13)); ok = True
    R = lambda x, y: mp.sqrt(x * x + y * y)
    ZY = lambda x: N / (2 * R(x, N) * mp.sqrt(R(x, N) - x)); ZX = lambda y: -mp.sqrt(R(N, y) - N) / (2 * R(N, y))
    s2 = iv.sqrt(iv.mpf(2)); mu1 = iv.sqrt(s2 - 1); q1 = iv.sqrt(1 + s2); one = iv.mpf(1); as1 = iv.log(1 + s2); pairs = []
    for k in (0, 1, 2, 7, 23):
        pairs.append((iv.sqrt(I(N)) * integ(laurent(k, -2), mu1, one), q(lambda x: (x / N)**k * ZY(x))))
        d = {}
        for e, c in laurent(k, 0).items(): c = c * (-1)**k; d[e] = d.get(e, 0) + c; d[e - 2] = d.get(e - 2, 0) - c
        pairs.append((-iv.sqrt(I(Fr(N, 2))) * integ(d, one, q1), q(lambda y: (y / N)**k * ZX(y))))
    pairs += [((as1 + iv.log(iv.mpf(2)) / 2) / 4, q(lambda x: ZY(x)**2)), (N * (s2 - iv.pi / 4) / 4, q(lambda x: x * ZY(x)**2)),
              ((as1 - iv.pi / 4) / 4, q(lambda y: ZX(y)**2)), (2 * N * as1, q(lambda x: mp.asinh(N / x) if x else mp.mpf(0)) )]
    for a, b in pairs[:-1]: ok &= abs(mp.mpf(frac(a.a).numerator) / frac(a.a).denominator - b) < mp.mpf(10)**-25
    a, b = pairs[-1]; ok &= abs(mp.mpf(frac(a.a).numerator) / frac(a.a).denominator - b) < mp.mpf(10)**-8
    mp.dps = 15
    return bool(ok)
def slice_min(eps, l, T=9., n=1800):          # finite differences for the slice problem of proof.md, section 9
    from scipy.linalg import solve_banded
    t = np.linspace(0, T, n + 1); h = t[1]; z = np.sqrt(np.sqrt(1 + (eps * t)**2) - eps * t); s = 1 + np.diff(l * z) / h
    P = np.sqrt(.6 + (t + .35)**2); R = .9 * np.exp(-.8 * t - .4 * t * t); R[0] = P[0]; w = np.full(n + 1, h); w[0] = w[-1] = h / 2
    be = 1 - l * eps / 2
    def en(P, R): return 2 * l / 3 - l * l * eps / 2 - be * P[0] + ((np.diff(P) / h - s)**2 + (np.diff(R) / h)**2).sum() * h / 2 + (w * P * P * R * R).sum() / 2
    for it in range(60):                       # Newton, unknown order P0=R0, P1,R1,P2,R2,...
        gP = np.zeros(n + 1); f = np.diff(P) / h - s; gP[:-1] -= f; gP[1:] += f; gP += w * P * R * R; gP[0] -= be
        gR = np.zeros(n + 1); f = np.diff(R) / h; gR[:-1] -= f; gR[1:] += f; gR += w * R * P * P
        N = 2 * n + 1; ab = np.zeros((5, N)); g = np.zeros(N); g[0] = gP[0] + gR[0]; g[1::2] = gP[1:]; g[2::2] = gR[1:]
        ab[2, 0] = 2 / h + w[0] * (R[0]**2 + P[0]**2 + 4 * P[0] * R[0])
        ab[2, 1::2] = 2 / h + w[1:] * R[1:]**2; ab[2, 2::2] = 2 / h + w[1:] * P[1:]**2; ab[2, -1] -= 1 / h; ab[2, -2] -= 1 / h
        x = 2 * w[1:] * P[1:] * R[1:]; ab[1, 2::2] = x; ab[3, 1::2] = x
        ab[0, 2:] = -1 / h; ab[4, :-2] = -1 / h; ab[1, 1] = -1 / h; ab[3, 0] = -1 / h
        d = -solve_banded((2, 2), ab, g); st = 1.; e0 = en(P, R)
        while True:
            P2, R2 = P.copy(), R.copy(); P2[0] += st * d[0]; R2[0] += st * d[0]; P2[1:] += st * d[1::2]; R2[1:] += st * d[2::2]
            if en(P2, R2) <= e0 + 1e-14 or st < 1e-6: break
            st /= 2
        P, R = P2, R2
        if abs(d).max() < 1e-11: break
    return en(P, R)
'''
open(p,'w').write(s)
E
cat > /tmp/t2_$$.py <<'E'
import sys,time,numpy as np
src=open(sys.argv[1]).read(); g={'__file__':sys.argv[1],'__name__':'x'}; exec(compile(src,'v','exec'),g)
t=time.time(); print(g['algebra'](),time.time()-t); print(g['test_closed_forms'](),time.time()-t)
l=.648440627700
for e in (1e-9,.02,.0680413817,.125,.3535,1.):
    b=2*l/3-l*l*e/2-2*l/3*(1-l*e/2)**1.5
    print(e,[g['slice_min'](e,l,n=n) for n in (900,1800,3600)],b,time.time()-t)
E
python3 -I /tmp/t2_$$.py $PWD/out/verify.py

description:
Add algebra, closed-form and slice tests to the checker and try them
````

### TOOL RESULT  2026-12-30T00:51:48

````
(True, False) 0.18451142311096191
True 0.6750161647796631
1e-09 [np.float64(-1.5404665544838103e-06), np.float64(-3.8511569663834955e-07), np.float64(-9.627888095109505e-08)] 0.0 0.7673079967498779
0.02 [np.float64(-6.587532415711084e-06), np.float64(-5.450808950910324e-06), np.float64(-5.166628963479414e-06)] -6.823715452519696e-06 0.7745397090911865
0.0680413817 [np.float64(-5.99612713453046e-05), np.float64(-5.8868460418221025e-05), np.float64(-5.8595258520019455e-05)] -7.918521183181149e-05 0.7816765308380127
0.125 [np.float64(-0.00019820078771397298), np.float64(-0.00019715852666561673), np.float64(-0.00019689796218802513)] -0.00026808932076849423 0.7887611389160156
0.3535 [np.float64(-0.001571034112307329), np.float64(-0.0015701784610378938), np.float64(-0.0015699645488481684)] -0.0021719926917427856 0.795799732208252
1.0 [np.float64(-0.013581041769496802), np.float64(-0.013580586919496845), np.float64(-0.013580473207334971)] -0.018096120774249158 0.8040962219238281
````

### TOOL CALL Bash  2026-12-30T00:52:08

````
command:
cd /WORK/PC-9014260; python3 -I - <<'E'
b=open('out/src/box_energy.py').read()
body=b[b.index("def gll"):b.index('if __name__')]
body=body.replace("Lg.","Leg.").replace("def run(L,H,p,dl):","def box_energies(L,H,p,dl,l=0.6484406277000335):\n    import scipy.sparse as sp, scipy.sparse.linalg as sla")
body=body.replace("def oned(br,p,q):","def oned(br,p,q):\n    import scipy.sparse as sp")
import re
body=re.sub(r"\n[^\n]*print\('dof'[^\n]*","\n    nx,ny=len(X),len(Y)",body)
body=re.sub(r"\n[^\n]*print\(f'Einf[^\n]*","",body); body=re.sub(r"\n[^\n]*print\(f'delta[^\n]*","",body)
body=body[:body.index("    z=np.array(dl)**(1/3)")]+"    return out\n"
p='out/verify.py'; s=open(p).read()
s=s.replace("import numpy as np\n","import numpy as np\nfrom numpy.polynomial import legendre as Leg\n",1)
s+="\n# floating-point energies E_K in a box (spectral elements, upper half, critical point with u>=v), copy of src/box_energy.py\n"+body
s+='''
def main():
    res = {}; ctrl = []
    def claim(n, ok, text): res[n] = bool(ok); print('CLAIM %d: %s  %s' % (n, 'PASS' if ok else 'FAIL', text), flush=True)
    good, bad = algebra()
    ctrl.append(('identity with the wrong sign of u v (p^2-q^2) is rejected', not bad))
    # claim 2
    l, loss, th = layer_enclosure(CERT['layer'])
    a2 = l >= F('0.64844062769985') and l <= F('0.64844062770006')
    print('   layer: l in %s, slice Hardy constant of the trial layer <= %s' % (show(l, 16), hi(I(th))))
    l2, _, _ = layer_enclosure(CERT['layer'], spoil=Fr(1, 100))
    ctrl.append(('spoiled layer does not give the enclosure of claim 2', not (l2 >= F('0.64844062769985') and l2 <= F('0.64844062770006'))))
    # claim 3
    t6 = tail(l, 6); a3 = t6 <= F('0.013928')
    ctrl.append(('tail bound at height 4 exceeds the bound claimed at height 6', bool(tail(l, 4) > F('0.013928'))))
    lf = 0.6484406277000335; okt = True
    for e in (0.01, 0.0680413817, 0.125, 0.3, 1.0):
        m1, m2 = slice_min(e, lf, n=1500), slice_min(e, lf, n=3000); val = (4 * m2 - m1) / 3
        bd = 2 * lf / 3 - lf**2 * e / 2 - 2 * lf / 3 * (1 - lf * e / 2)**1.5; okt &= val >= bd - 1e-9
        print('   TEST slice eps=%.4f: minimum (finite differences) %.9f >= bound %.9f' % (e, val, bd))
    # claim 4
    cf = test_closed_forms()
    b4, b6 = CERT['boxes']; v4, low4 = box(b4, l); v6, low6 = box(b6, l)
    a4 = low6 >= F('0.0489') and v6 <= F('0.04943') and low4 >= F('0.0478') and v4 <= F('0.04845')
    s6 = box(b6, l, spoil=Fr(1, 10), verbose=False)
    ctrl.append(('box pair with a 10 percent error in u-v does not certify 0.0489', s6 is None or not (s6[1] >= F('0.0489'))))
    # claim 5
    xi = iv.mpf((low6 - t6).a); xi4 = iv.mpf((low4 - tail(l, 4)).a); a5 = xi >= F('0.0350') and xi4 >= F('0.0307')
    # claim 1: box energies
    dl = [.1, .05, .025, .0125, .00625, .003125]; ex = []
    for L, H in ((6., 6.), (5., 9.)):
        o = box_energies(L, H, 6, dl); z = np.array(dl)**(1 / 3); e2 = np.polyfit(z[-3:], o[-3:], 2)[-1]; ex.append(e2)
        print('   TEST box %gx%g: ratio of the question at K=%.3g: %.5f, at K=%.3g: %.5f, extrapolated %.4f   (%.0f s)' % (L, H, dl[0]**-4, o[0], dl[-1]**-4, o[-1], e2, time.time() - t0), flush=True)
    okb = abs(ex[0] - ex[1]) < 2e-3 and all(0.045 < x < 0.060 for x in ex)
    print()
    claim(1, good and okb, 'The limit exists and is one number Xi for all admissible boxes. This rests on proof.md, sections 1 to 8. '
          'Checked here: its algebraic identities and scalings exactly, and in floating point that two boxes extrapolate to the same value (%.4f, %.4f).' % tuple(ex))
    claim(2, a2, '0.64844062769985 <= l <= 0.64844062770006 (exact trial pair, residual bound of proof.md section 10).')
    claim(3, a3 and okt, 'The slices above height 6 contribute at least -0.013928. The slice inequality is proved in proof.md section 9 (tested here in floating point), its integral is evaluated in intervals.')
    claim(4, a4 and cf, 'inf F_6 lies in [0.0489, 0.04943] and inf F_4 in [0.0478, 0.04845] (exact polynomials, interval boundary integrals, residual bound of proof.md section 11).')
    claim(5, a5, 'Xi >= %s, so Xi >= 0.0350 > 0. From claims 2 to 4 and the reduction in proof.md section 9. The smaller box alone gives Xi >= %s.' % (lo(xi), lo(xi4)))
    print()
    for t, ok in ctrl: print('NEGATIVE CONTROL: %s: %s' % (t, 'ok' if ok else 'NOT DETECTED'))
    allok = all(res.values()) and all(ok for _, ok in ctrl)
    print('ALL CLAIMS PASS' if allok else 'SOME CHECK FAILED', '(%.0f s)' % (time.time() - t0)); return 0 if allok else 1
if __name__ == '__main__': sys.exit(main())
'''
open(p,'w').write(s)
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt

description:
Assemble the checker and run it in full

timeout:
600000
````

### TOOL RESULT  2026-12-30T00:52:09

````
real	0m0.689s
user	0m0.628s
sys	0m0.060s
exit 1
   layer: l in [0.6484406276998551, 0.6484406277000503], slice Hardy constant of the trial layer <= 0.410282
Traceback (most recent call last):
  File "/WORK/PC-9014260/out/verify.py", line 405, in <module>
    if __name__ == '__main__': sys.exit(main())
                                        ^^^^^^
  File "/WORK/PC-9014260/out/verify.py", line 371, in main
    ctrl.append(('spoiled layer does not give the enclosure of claim 2', not (l2 >= F('0.64844062769985') and l2 <= F('0.64844062770006'))))
                                                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 142, in __ge__
    def __ge__(s, t): return s._compare(t, libmp.mpi_ge)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 135, in _compare
    return cmpfun(s._mpi_, t._mpi_)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/libmp/libmpi.py", line 50, in mpi_ge
    def mpi_ge(s, t): return mpi_le(t, s)
                             ^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/libmp/libmpi.py", line 47, in mpi_le
    raise ValueError
ValueError
````

### TOOL CALL Bash  2026-12-30T00:52:15

````
command:
cd /WORK/PC-9014260/out; python3 -I - <<'E'
import re
p='verify.py'; s=open(p).read(); i=s.index("def main():"); h,m=s[:i],s[i:]
m=re.sub(r"(\w+(?:\[1\])?|tail\(l, 4\)) >= F\(('[^']+')\)",r"ge(\1, \2)",m)
m=re.sub(r"(\w+(?:\[1\])?|tail\(l, 4\)) <= F\(('[^']+')\)",r"le(\1, \2)",m)
m=m.replace("bool(tail(l, 4) > F('0.013928'))","ge(tail(l, 4), '0.0139281')")
h=h.replace("def F(s): return I(Fr(s))\n","def ge(x, q): return frac(x.a) >= Fr(q)          # certainly >= : lower endpoint, exact comparison\ndef le(x, q): return frac(x.b) <= Fr(q)          # certainly <= : upper endpoint, exact comparison\n")
open(p,'w').write(h+m)
E
grep -n "F('" verify.py; (time OMP_NUM_THREADS=1 python3 -I verify.py) > check_output.txt 2>&1; echo exit $?; cat check_output.txt

description:
Use exact endpoint comparisons and rerun the checker

timeout:
600000
````

### TOOL RESULT  2026-12-30T00:52:52

````
exit 0
   layer: l in [0.6484406276998551, 0.6484406277000503], slice Hardy constant of the trial layer <= 0.410282
   TEST slice eps=0.0100: minimum (finite differences) -0.000001269 >= bound -0.000001705
   TEST slice eps=0.0680: minimum (finite differences) -0.000058504 >= bound -0.000079185
   TEST slice eps=0.1250: minimum (finite differences) -0.000196811 >= bound -0.000268089
   TEST slice eps=0.3000: minimum (finite differences) -0.001129530 >= bound -0.001559490
   TEST slice eps=1.0000: minimum (finite differences) -0.013580435 >= bound -0.018096121
   box N=4: trial value [0.048448305686, 0.048448305692]
   residual bounds B_p <= 0.027782, B_q <= 0.031636, theta <= 0.429224, nu <= 0.000434, loss <= 0.000632
   lower bound of the infimum: 0.04781644   (2 s)
   box N=6: trial value [0.049429428562, 0.049429428576]
   residual bounds B_p <= 0.028658, B_q <= 0.025815, theta <= 0.426348, nu <= 0.000439, loss <= 0.000498
   lower bound of the infimum: 0.04893238   (7 s)
   TEST box 6x6: ratio of the question at K=1e+04: -0.07730, at K=1.05e+10: 0.00913, extrapolated 0.0534   (24 s)
   TEST box 5x9: ratio of the question at K=1e+04: -0.16203, at K=1.05e+10: -0.01721, extrapolated 0.0533   (37 s)

CLAIM 1: PASS  The limit exists and is one number Xi for all admissible boxes. This rests on proof.md, sections 1 to 8. Checked here: its algebraic identities and scalings exactly, and in floating point that two boxes extrapolate to the same value (0.0534, 0.0533).
CLAIM 2: PASS  0.64844062769985 <= l <= 0.64844062770006 (exact trial pair, residual bound of proof.md section 10).
CLAIM 3: PASS  The slices above height 6 contribute at least -0.013928. The slice inequality is proved in proof.md section 9 (tested here in floating point), its integral is evaluated in intervals.
CLAIM 4: PASS  inf F_6 lies in [0.0489, 0.04943] and inf F_4 in [0.0478, 0.04845] (exact polynomials, interval boundary integrals, residual bound of proof.md section 11).
CLAIM 5: PASS  Xi >= 0.035005, so Xi >= 0.0350 > 0. From claims 2 to 4 and the reduction in proof.md section 9. The smaller box alone gives Xi >= 0.030745.

NEGATIVE CONTROL: identity with the wrong sign of u v (p^2-q^2) is rejected: ok
NEGATIVE CONTROL: spoiled layer does not give the enclosure of claim 2: ok
NEGATIVE CONTROL: tail bound at height 4 exceeds the bound claimed at height 6: ok
NEGATIVE CONTROL: box pair with a 10 percent error in u-v does not certify 0.0489: ok
ALL CLAIMS PASS (37 s)

real	0m37.397s
user	0m35.699s
sys	0m1.654s
````

### TOOL CALL Bash  2026-12-30T00:53:12

````
command:
cd /WORK/PC-9014260; cat > /tmp/f_$$.py <<'E'
import re,sys,numpy as np
for f in sys.argv[1:3]:
    t=open(f).read(); d=np.array([float(x) for x in re.findall(r'delta=([\d.e-]+)',t)]); r=np.array([float(x) for x in re.findall(r' ratio=([-\d.e]+)',t)])
    z=d**(1/3)
    for pw in ([0,1],[0,1,3],[0,1,3,4],[0,1,2]):
        o=[]
        for s in range(len(z)-len(pw)+1):
            A=np.array([[a**p for p in pw] for a in z[s:s+len(pw)]]); o.append(np.linalg.solve(A,r[s:s+len(pw)])[0])
        print(f[-7:],pw,np.round(o,5))
E
python3 -I /tmp/f_$$.py out/runs/box_6_6.log out/runs/box_5_9.log
# local problem with larger N, plus finer box runs
cat > /tmp/g_$$.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from explore import solve
a=[int(x) for x in sys.argv[2].split(',')]; solve(*a)
E
for a in 9,9,30,28 12,12,34,32; do OMP_NUM_THREADS=4 timeout 170 python3 -I /tmp/g_$$.py $PWD/out/src $a & done; wait

description:
Fit box data with the expected powers and compute larger local boxes

timeout:
200000
````

### TOOL RESULT  2026-12-30T00:53:23

````
6_6.log [0, 1] [0.0412  0.04606 0.04888 0.05035 0.05117 0.05173]
6_6.log [0, 1, 3] [0.05093 0.0517  0.05183 0.05199 0.05229]
6_6.log [0, 1, 3, 4] [0.05221 0.05191 0.05209 0.05249]
6_6.log [0, 1, 2] [0.05435 0.05368 0.05286 0.05256 0.05268]
5_9.log [0, 1] [0.04391 0.04684 0.04911 0.05043 0.05119 0.05173]
5_9.log [0, 1, 3] [0.04978 0.05138 0.05174 0.05195 0.05227]
5_9.log [0, 1, 3, 4] [0.05244 0.05197 0.05209 0.05248]
5_9.log [0, 1, 2] [0.05184 0.05298 0.05266 0.05248 0.05265]
   q parts 0.05638989371340969 0.003441060874971975 0.0018613121563378827
N=9 Y0=9 nx=30 ny=28 m=0.049955 Bp=0.1620 Bq=0.0617 [0.0263 0.0010 0.0001 0.0027 | 0.0602 0.0106 0.0006] th=0.4167 uvmin=-2.64e-04 loss=0.00825 tail=0.01136 LB=0.03034
[1]-  Done                    OMP_NUM_THREADS=4 timeout 170 python3 -I /tmp/g_$$.py $PWD/out/src $a
   q parts 1.2883661261690198 0.0030394061897484146 0.014432325793866567
N=12 Y0=12 nx=34 ny=32 m=0.050204 Bp=1.5017 Bq=1.3058 [0.1912 0.0010 0.0017 0.0089 | 0.2237 0.0094 0.0041] th=0.4296 uvmin=-2.42e-03 loss=1.40396 tail=0.00984 LB=-1.36360
[2]+  Done                    OMP_NUM_THREADS=4 timeout 170 python3 -I /tmp/g_$$.py $PWD/out/src $a
````

### TOOL CALL Bash  2026-12-30T00:54:03

````
command:
cd /WORK/PC-9014260; python3 -I - <<'E'
from mpmath import iv
iv.prec=10; x=iv.mpf(1234567); print(x._mpi_, (x/iv.mpf(3))); 
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("e2 = np.polyfit(z[-3:], o[-3:], 2)[-1]","e2 = np.linalg.solve(np.array([[1, y, y**3] for y in z[-3:]]), o[-3:])[0]")
r("""'The limit exists and is one number Xi for all admissible boxes. This rests on proof.md, sections 1 to 8. '
          'Checked here: its algebraic identities and scalings exactly, and in floating point that two boxes extrapolate to the same value (%.4f, %.4f).'""",
"""'What is tested here for the limit theorem: its algebraic identities and scalings hold exactly, and floating-point energies in two boxes extrapolate to the same value (%.4f, %.4f). '
          'The existence of the limit and its independence of the box are proved in proof.md, sections 1 to 8, not by this program.'""")
r("The slices above height 6 contribute at least -0.013928. The slice inequality is proved in proof.md section 9 (tested here in floating point), its integral is evaluated in intervals.",
"The bound for the slices above height 6, integrated in interval arithmetic, is at least -0.013928. The slice inequality itself is proved in proof.md section 9 and only tested here in floating point.")
r("From claims 2 to 4 and the reduction in proof.md section 9.","Interval evaluation from claims 2 to 4. The inequality Xi >= inf F_N - tail(N) is proved in proof.md section 9.")
open(p,'w').write(s)
E
cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n "TEST box\|CLAIM\|ALL" check_output.txt | cut -c1-230
python3 -I /TOOLS/list_issues.py PC-9014260 | head -5

description:
Refine claim wording and extrapolation, rerun checker, check public issues

timeout:
300000
````

### TOOL RESULT  2026-12-30T00:54:41

````
((0, mpz(301), 12, 9), (0, mpz(603), 11, 10)) [410624.0, 411648.0]
exit 0
13:   TEST box 6x6: ratio of the question at K=1e+04: -0.07730, at K=1.05e+10: 0.00913, extrapolated 0.0527   (24 s)
14:   TEST box 5x9: ratio of the question at K=1e+04: -0.16203, at K=1.05e+10: -0.01721, extrapolated 0.0526   (37 s)
16:CLAIM 1: PASS  What is tested here for the limit theorem: its algebraic identities and scalings hold exactly, and floating-point energies in two boxes extrapolate to the same value (0.0527, 0.0526). The existence of the limit a
17:CLAIM 2: PASS  0.64844062769985 <= l <= 0.64844062770006 (exact trial pair, residual bound of proof.md section 10).
18:CLAIM 3: PASS  The bound for the slices above height 6, integrated in interval arithmetic, is at least -0.013928. The slice inequality itself is proved in proof.md section 9 and only tested here in floating point.
19:CLAIM 4: PASS  inf F_6 lies in [0.0489, 0.04943] and inf F_4 in [0.0478, 0.04845] (exact polynomials, interval boundary integrals, residual bound of proof.md section 11).
20:CLAIM 5: PASS  Xi >= 0.035005, so Xi >= 0.0350 > 0. Interval evaluation from claims 2 to 4. The inequality Xi >= inf F_N - tail(N) is proved in proof.md section 9. The smaller box alone gives Xi >= 0.030745.
26:ALL CLAIMS PASS (37 s)
0 issue(s) name PC-9014260
````

### TOOL CALL Bash  2026-12-30T00:58:01

````
command:
cd /WORK/PC-9014260/out; for j in "6 6 9" "5 9 9"; do set -- $j; OMP_NUM_THREADS=3 nohup timeout 900 python3 -I src/box_energy.py $1 $2 $3 > runs/box_$1_$2_p$3.log 2>&1 & done
cat > proof.md <<'E'
# The endpoint energy of a condensate interface at a hard wall: limit, universality and sign

## 0. Statement

Notation of the question. $D=(0,L)\times(0,H)$ with $(\pi/L)^2+(\pi/H)^2<1$. $S$ is the positive solution of $-\Delta S=S-S^3$ with zero data. $a(y)=S_x(0,y)$. $c_0=a'(0)$, $c_H=-a'(H)$. $(U,V)$ is the layer pair, $\ell=\lim(U(t)-t)$. $A=\frac{2\ell}{3}\int_0^Ha^{3/2}$. $B=\min_g Q(g)$ with $Q(g)=\frac12\int_D[|\nabla g|^2+(3S^2-1)g^2]$ over $g$ with trace $\ell\sqrt a$ on $x=0$ and zero trace on the other sides. $E(u,v)$ is the energy of the question, $E_K$ its minimum, $E_\infty=E(S,0)$.

**Theorem.** There is one number $\Xi$ such that for every admissible rectangle
$$\lim_{K\to\infty}\frac{E_K-E_\infty+K^{-1/4}A-K^{-1/2}B}{K^{-2/3}(c_0^{2/3}+c_H^{2/3})}=\Xi .$$
It is the infimum of the renormalised quarter-plane energy $G$ of section 4, which does not contain $L$, $H$ or $K$. Moreover $\Xi\ge 0.0350>0$.

So the answer to the question is yes. Sections 1 to 8 prove existence and universality. Sections 9 to 11 prove the lower bound. The numbers in sections 10 and 11 are evaluated by `verify.py` in exact and interval arithmetic.

**Conventions.** $\delta=K^{-1/4}$ and $\rho=\delta^{1/2}$. $C,\kappa>0$ are constants that depend only on the rectangle and on fixed cutoffs, and may change from line to line. $\varepsilon_\delta$ is a quantity that tends to $0$ with $\delta$. $d=\min(y,H-y)$. A *Gaussian weight* is a function $\Gamma(t)\le Ce^{-\kappa t^2}$ on $t\ge0$. $\chi:[0,\infty)\to[0,1]$ is smooth and nondecreasing with $\chi=0$ on $[0,1]$ and $\chi=1$ on $[2,\infty)$. $\eta(x)=1-\chi(x/\rho)$, so $\eta=1$ for $x\le\rho$ and $\eta=0$ for $x\ge2\rho$.

An *admissible perturbation* on $D$ is a pair $\xi=(\varphi,\psi)\in H^1(D)^2$ with zero traces on $x=L$, $y=0$, $y=H$ and equal traces on $x=0$. We always write
$$p=\tfrac12(\varphi+\psi),\qquad q=\tfrac12(\varphi-\psi),\qquad \varphi=p+q,\quad\psi=p-q .$$
So $q=0$ on $x=0$, and $|\nabla\varphi|^2+|\nabla\psi|^2=2|\nabla p|^2+2|\nabla q|^2$.

The solution $S$ is unique, so $S(x,H-y)=S(x,y)$ and $c_0=c_H=:c$. We work near the end $y=0$. The end $y=H$ is the same after $y\mapsto H-y$.

## 1. The layer

**Lemma 1.** (a) $U,V>0$, $U''>0$, $V''>0$, $U'>0>V'$, $U'(0)+V'(0)=0$. (b) $g(t):=U(t)-t-\ell$ is positive, decreasing and convex on $[0,\infty)$. (c) $g,g',V,V'$ are bounded by Gaussian weights. (d) For $P,R\in H^1_{loc}[0,\infty)$ with $P(0)=R(0)$ put
$$J(P,R)=\tfrac12\int_0^\infty[(P'-1)^2+R'^2+P^2R^2]\,dt-P(0).$$
Then $J(P,R)\ge J(U,V)=-\tfrac{2\ell}{3}$, and $\ell>0$.

*Proof.* (a) $U,V$ are positive, so $U''=UV^2>0$ and $V''=VU^2>0$. Since $V(+\infty)=0$ and $V$ is convex, $V'<0$ and $V'(+\infty)=0$. Then $U'(t)=-V'(-t)>0$, and $t=0$ gives the last relation. (b) $g''=U''>0$ and $g'=U'-1\to0$, so $g'<0$. Also $g\to0$, so $g>0$. (c) First $\ell$ is finite by hypothesis. $U$ is bounded below by a linear function with slope one, so $U\ge t/2$ for $t\ge t_0$. For $t\ge s\ge t_0$ we have $V''\ge(s^2/4)V$ and $V$ is bounded and tends to $0$, so comparison gives $V(t)\le V(s)e^{-s(t-s)/2}$. Take $s=t/2$. This gives $V(t)\le V(0)e^{-t^2/8}$ for $t\ge2t_0$. As $U\le t+U(0)$ (because $U'<1$), $V'=-\int_t^\infty VU^2$, $g'=-\int_t^\infty UV^2$ and $g=-\int_t^\infty g'$ are Gaussian too.

(d) We may assume $J(P,R)<\infty$. Put $\varphi=P-U$, $\psi=R-V$. Then $\varphi',\psi'\in L^2$, so $|\varphi|+|\psi|\le C(1+\sqrt t)$. The identity (2.1) below gives
$$J(P,R)-J(U,V)=\mathcal L+\int_0^\infty[p'^2+q'^2+UV(p^2-q^2)+\tfrac12(V\varphi+U\psi+\varphi\psi)^2]\,dt ,$$
$$\mathcal L=\int_0^\infty[(U'-1)\varphi'+V'\psi'+UV^2\varphi+U^2V\psi]\,dt-\varphi(0).$$
Integrating by parts, the terms at infinity vanish by (c), and $\mathcal L=-(U'(0)-1)\varphi(0)-V'(0)\varphi(0)-\varphi(0)=0$. Lemma 2 gives $\int UVq^2\le\int q'^2$. (Lemma 2 uses only (a) to (c).) Hence $J(P,R)\ge J(U,V)$.

The quantity $U'^2+V'^2-U^2V^2$ is constant, and equals $1$ by its limit at infinity. Put $W=\frac12\int_0^\infty U^2V^2>0$. Then
$J(U,V)=\int_0^\infty(1-U'+U^2V^2)dt-U(0)=(U(0)-\ell)+2W-U(0)=2W-\ell$.
Replace $(U,V)$ by $\lambda^{-1}(U,V)(\lambda t)$, $\lambda>0$. The value of $J$ is $(J(U,V)-W)/\lambda+W/\lambda^5$. It is minimal at $\lambda=1$, so $J(U,V)=-4W$. The two formulas give $\ell=6W>0$ and $J(U,V)=-2\ell/3$. ∎

**Lemma 2.** There is $\theta<1$ such that for every $T\in(0,\infty]$ and every $q\in H^1_{loc}[0,T)$ with $q(0)=0$,
$\int_0^TUVq^2\,dt\le\theta\int_0^Tq'^2\,dt$. If $\Gamma$ is a Gaussian weight, then $\int_0^T\Gamma q^2\le C\int_0^Tq'^2$.

*Proof.* From $q(t)^2\le t\int_0^tq'^2$ we get the second claim, and we get that $\theta:=\sup\{\int_0^\infty UVq^2:q(0)=0,\int_0^\infty q'^2=1\}$ is finite. The same bound and local compactness show that $q\mapsto\int UVq^2$ is weakly continuous on bounded sets of this space, so the supremum is attained, and we may take the maximiser $q\ge0$. It satisfies $-\theta q''=UVq$. Then $q'\ge0$: $q$ is concave and nonnegative on the half line. Also $q>0$ for $t>0$, and since $q'\in L^2$ is monotone, $q'(\infty)=0$. So $q'(t)=\theta^{-1}\int_t^\infty UVq$ is Gaussian and $q(\infty)\in(0,\infty)$. The function $w=U-V$ satisfies $w(0)=0$, $w>0$ for $t>0$, $w''=UV^2-VU^2=-UVw$ and $w'(\infty)=1$. Therefore
$$(\theta^{-1}-1)\int_0^\infty UVqw=\int_0^\infty(qw''-q''w)=\lim_{T\to\infty}(qw'-q'w)(T)=q(\infty)>0 .$$
Hence $\theta<1$. For finite $T$ extend $q$ by the constant $q(T)$. ∎

## 2. Two exact identities

For real $u,v,p,q$, $\varphi=p+q$, $\psi=p-q$:
$$\tfrac12(u+\varphi)^2(v+\psi)^2-\tfrac12u^2v^2-uv^2\varphi-u^2v\psi=uv(p^2-q^2)+\tfrac12(v\varphi+u\psi+\varphi\psi)^2 . \tag{2.1}$$
Let $F(u,v)=-\frac12(u^2+v^2)+\frac14(u^4+v^4)+\frac K2u^2v^2$, $\varrho=u^2+v^2$, $\varrho'=(u+\varphi)^2+(v+\psi)^2$. Then
$$F(u+\varphi,v+\psi)-F(u,v)-F_u\varphi-F_v\psi=(\varrho-1)(p^2+q^2)+(K-1)uv(p^2-q^2)+\tfrac14(\varrho'-\varrho)^2+\tfrac{K-1}2(v\varphi+u\psi+\varphi\psi)^2 . \tag{2.2}$$
Both are polynomial identities. They follow by writing $F=\frac14\varrho^2-\frac12\varrho+\frac{K-1}2u^2v^2$ and expanding, and `verify.py` expands them symbolically. The idea of splitting the perturbation this way is not new. It is in the proof of Theorem 4 of arXiv 2110.00422 for the one-dimensional problem.

## 3. The outer fields

**Lemma 3.** (a) $S$ is smooth on $\overline D$, $\kappa d\le a\le Cd$, $a$ is smooth, and $|S(x,y)-a(y)x|\le Cd\,x^3$. Near $y=0$, $a(y)=cy(1+O(y^2))$, with $a'(y)=c+O(y^2)$.
(b) $Q(\phi)\ge\kappa\|\phi\|_{H^1}^2$ on $H^1_0(D)$, and $\int_D[|\nabla\phi|^2+(S^2-1)\phi^2]\ge0$ there.
(c) $B$ has a unique minimiser $Z\ge0$. With $R=|(x,y)|$ and $Z_0=\ell\sqrt c\,\sqrt{R-x}$, near $(0,0)$ we have $Z=Z_0+z$, where $z$ is $C^1$ up to the boundary and vanishes on $y=0$. The same holds at $(0,H)$. Away from these two corners $Z$ is $C^1$ up to the boundary.
(d) $|\nabla Z(x,y)|\le Cd^{-1/2}$, $|Z(x,y)-\ell\sqrt{a(y)}|\le Cx\,d^{-1/2}$, and $Z(x,y)\le\ell\sqrt{a(y)}+Cx$.
(e) If $\phi\in H^1(D)$ has zero trace on $x=L$, $y=0$, $y=H$, then
$\int_D[\nabla Z\cdot\nabla\phi+(3S^2-1)Z\phi]=-\int_0^HZ_x(0,y)\phi(0,y)\,dy$.

*Proof.* (a) Odd reflection across the sides extends $S$ to a solution of the same equation near $\overline D$, because the nonlinearity is odd. So $S$ is smooth. It is odd in $x$ about $x=0$, and odd in $y$ about $y=0$ and $y=H$. So $a$ is odd about both ends. The Hopf lemma gives $a>0$ on $(0,H)$. At the corner, the first nonzero homogeneous part of the Taylor series of $S$ is harmonic and odd in both variables. Since $S>0$ in $D$, it must be positive in the open quadrant, so it is a positive multiple of $xy$. So $c>0$, and $a\ge\kappa d$. By Taylor's formula $S-ax=\frac{x^3}2\int_0^1(1-s)^2S_{xxx}(sx,y)ds$, and $S_{xxx}$ vanishes at $y=0,H$, so it is $O(d)$.
(b) For $\phi\in C_c^\infty(D)$, $\int[|\nabla\phi|^2+(S^2-1)\phi^2]=\int S^2|\nabla(\phi/S)|^2\ge0$. The form $2Q$ exceeds this one by $\int2S^2\phi^2$. If $2Q$ were not coercive there would be $\phi_n$ with $\|\phi_n\|_{H^1}=1$ and $Q(\phi_n)\to0$. A weak limit $\phi$ satisfies $\int S^2\phi^2=0$, so $\phi=0$ and $\phi_n\to0$ in $L^2$. Then $Q(\phi_n)\to0$ gives $\nabla\phi_n\to0$, a contradiction.
(c) $Z_0$ is harmonic, vanishes on $y=0$, has trace $\ell\sqrt{cy}$ on $x=0$ and is in $H^1$ near the corner. Let $\zeta_0,\zeta_H$ be smooth cutoffs equal to one near the two corners, with small supports. The function $b=\ell\sqrt a-\ell\sqrt{c}\,(\zeta_0(0,y)\sqrt y+\zeta_H(0,y)\sqrt{H-y})$ is of the form $d^{5/2}\cdot$smooth near each end by (a), so $b\in C^2[0,H]$ with $b(0)=b(H)=0$. Let $e(x)$ be a cutoff that is one near $0$ and zero near $L$. The function $\zeta_0Z_0+\zeta_HZ_{0,H}+b(y)e(x)$ is an admissible competitor for $B$, and by (b) the minimiser $Z$ exists and is unique. The difference $w$ of $Z$ and this function lies in $H_0^1(D)$ and $-\Delta w$ lies in $L^s(D)$ for every finite $s$, since $Z\in H^1\subset L^s$ and the cutoff terms are bounded. Odd reflection across the sides and local regularity give $w\in W^{2,s}$, so $w\in C^1(\overline D)$. This proves the regularity. $|Z|$ is a competitor with the same value, so $Z=|Z|\ge0$.
(d) $|\nabla Z_0|=\ell\sqrt c\,(2R)^{-1/2}$ and $R\ge d$. This gives the first bound, and integration in $x$ the second. Further $R-x\le y$, so $Z_0(x,y)\le Z_0(0,y)$, and the $C^1$ part changes by at most $Cx$. Away from the corners the third bound is the $C^1$ bound.
(e) Near the corner use polar coordinates with $\phi=0$ on $y=0$. For almost every $R$, $\phi(0,R)^2\le\frac\pi2\int_0^{\pi/2}\phi_\vartheta^2d\vartheta$, so
$$\int_0^{R_0}\frac{\phi(0,R)^2}{R}dR\le\frac\pi2\int_{\{R<R_0\}}|\nabla\phi|^2 . \tag{3.1}$$
Hence $\int d^{-1/2}|\phi(0,y)|dy\le C\|\phi\|_{H^1}$ and both sides of (e) are continuous in $\phi\in H^1$. Bounded functions that vanish near the two corners are dense in the class (truncate, then use logarithmic cutoffs, since points have zero capacity in the plane). For these (e) is Green's formula. ∎

## 4. The quarter-plane energy and the number $\Xi$

Let $\Pi=\{X>0,Y>0\}$, now $R=|(X,Y)|$, $Z^*=\ell\sqrt{R-X}$. $Z^*$ is harmonic, vanishes on $Y=0$, equals $\ell\sqrt Y$ on $X=0$, and
$$Z^*_X=-\frac{\ell\sqrt{R-X}}{2R},\qquad Z^*_Y=\frac{\ell\sqrt{R+X}}{2R},\qquad Z^*_X(0,Y)=-\frac{\ell}{2\sqrt Y},\qquad |\nabla Z^*|^2=\frac{\ell^2}{2R}. \tag{4.1}$$
Base pair, with $t=X\sqrt Y$:
$$k_T=(\chi(R)-1)Z^*+\chi(Y)\sqrt Y\,g(t),\quad h_T=Z^*+k_T,\quad u_T=XY+h_T,\quad v_T=\chi(Y)\sqrt Y\,V(t).$$
On $X=0$ both $u_T$ and $v_T$ equal $\chi(Y)\sqrt Y\,U(0)$. Both vanish on $Y=0$, and $u_T,v_T\ge0$. As $\chi(R)Z^*\le\ell\sqrt Y$ and $g\geq 0$, we have $u_T\le\sqrt Y\,U(t)$ and so
$$0\le u_Tv_T\le Y\,(UV)(X\sqrt Y). \tag{4.2}$$

$\mathcal A$ is the set of $\xi=(\varphi,\psi)\in H^1(\Pi)^2$ with bounded support, equal traces on $X=0$ and zero traces on $Y=0$. $\mathcal X$ is the set of $\xi\in H^1_{loc}(\overline\Pi)^2$ with the same trace conditions and finite
$$\|\xi\|_T^2=\int_\Pi[|\nabla\varphi|^2+|\nabla\psi|^2+u_Tv_Tp^2].$$
Since $\varphi=\psi=0$ on $Y=0$, Hardy's inequality gives $\int_\Pi(\varphi^2+\psi^2)Y^{-2}\le4\|\xi\|_T^2$. Define
$$G(T)=\int_0^\infty n_T(Y)dY,\quad n_T=\tfrac{2\ell}3Y^{3/2}-Yh_T(0,Y)+\int_0^\infty[\nabla Z^*\cdot\nabla k_T+\tfrac12|\nabla k_T|^2+\tfrac12|\nabla v_T|^2+\tfrac12u_T^2v_T^2]dX ,$$
$$R_T(\xi)=\int_0^\infty\Big\{-(Y+Z^*_X(0,Y))\varphi(0,Y)+\int_0^\infty[\nabla k_T\cdot\nabla\varphi+\nabla v_T\cdot\nabla\psi+u_Tv_T^2\varphi+u_T^2v_T\psi]dX\Big\}dY ,$$
$$\mathcal B_T(\xi)=\int_\Pi[|\nabla p|^2+|\nabla q|^2+u_Tv_T(p^2-q^2)],\qquad \mathcal N_T(\xi)=\tfrac12\int_\Pi(v_T\varphi+u_T\psi+\varphi\psi)^2 ,$$
$$\Phi=R_T+\mathcal B_T+\mathcal N_T,\qquad\boxed{\ \Xi=G(T)+\inf_{\mathcal A}\Phi\ }.$$
Write $R_T^{<M}$ for the part of $R_T$ with $Y<M$.

**Lemma 4.** $|n_T(Y)|\le CY^{-3/2}$ for $Y\ge2$, so $G(T)$ is finite. For $\xi\in\mathcal X$, $|R_T(\xi)|\le C\|\xi\|_T$ and $|R_T(\xi)-R_T^{<M}(\xi)|\le CM^{-1/4}\|\xi\|_T$ for $M\ge2$. $\mathcal B_T$ is a continuous quadratic form on $\mathcal X$ and $\mathcal B_T\ge0$.

*Proof.* The last claim follows from (4.2), Lemma 2 on each line $Y=$ const (put $t=X\sqrt Y$, which gives $\int Y\,UV\,q^2dX\le\theta\int q_X^2dX$). The estimates for $Y\ge2$ are those of Lemmas 5 and 6 below, read with $c=\delta=1$, $a(y)=Y$, $S-ax=0$, $\eta=1$, $K-1$ and $K$ replaced by $1$, and without the terms $(3S^2-1)$, $S h^3$, $h^4$, $v^2$, $v^4$. We do not repeat them. For $Y<2$, $n_T$ is integrable, because $k_T$ and $v_T$ are the sum of a function supported in $R\le2$ with gradient $O(R^{-1/2})$ and of functions that are smooth and Gaussian in $X$ uniformly for $1\le Y\le2$. For the same reason the part of $R_T$ with $Y<2$ is at most
$C\|\nabla\xi\|_{L^2}+C\|\xi\|_{L^2(\{Y<2\})}+C\int_0^2Y^{-1/2}|\varphi(0,Y)|dY$, which is at most $C\|\xi\|_T$ by the Poincaré inequality in $Y$ and by (3.1). ∎

**Scaling.** Put
$$r=\delta^{2/3}c^{-1/3},\qquad\alpha=\delta^{4/3}c^{1/3}. \tag{4.3}$$
Then $cr^2=\alpha$, $\delta\sqrt{cr}=\alpha$, $K\alpha^2r^2=1$ and $\alpha^2=\delta^{8/3}c^{2/3}=K^{-2/3}c^{2/3}$.

## 5. The base pair in the box

Let $R_1,R_2$ be the distances to $(0,0)$ and $(0,H)$, and $\chi_R=\chi(R_1/r)\chi(R_2/r)$, $\chi_d=\chi(d/r)$. With $t=x\sqrt a/\delta$ put
$$P=\chi_d\,\delta\sqrt a\,\eta(x)g(t),\quad k_0=(\chi_R-1)\delta Z+P,\quad h_0=\delta Z+k_0,\quad u_0=S+h_0,\quad v_0=\chi_d\,\delta\sqrt a\,\eta(x)V(t).$$
On $x=0$ both $u_0$ and $v_0$ equal $\chi_d\delta\sqrt aU(0)$. On the other sides both vanish. So $(u_0,v_0)$ is admissible. Also $u_0,v_0\ge0$. Put
$$\omega=(K-1)u_0v_0\ge0,\qquad\|\xi\|_K^2=\int_D[|\nabla\varphi|^2+|\nabla\psi|^2+\omega p^2].$$

Write $w=w(y)=\delta/\sqrt a$ for the layer width. For $d\ge r$ we have $w\le C\delta d^{-1/2}\le C\delta^{2/3}$. At $x\ge\rho$ then $t\ge\kappa\delta^{-1/6}$, so every Gaussian weight is at most $Ce^{-\kappa\delta^{-1/3}}$ there. We call a term *negligible* if it is at most $C\delta^{10}$ (for energies) or $C\delta^{10}\|\xi\|_K$ (for linear functionals) for this reason. All terms that contain $1-\eta$, $\eta'$ or $\eta''$ in what follows are negligible.

**The difference from the pure layer.** For $d\ge2r$ and $x\le\rho$ we have $\chi_R=\chi_d=\eta=1$. With $\bar U=\delta\sqrt a\,U(t)$ and $\bar V=\delta\sqrt a\,V(t)$ we get $v_0=\bar V$, and since $\delta\sqrt a\,t=ax$,
$$u_0=\bar U+e,\qquad e=(S-ax)+\delta(Z-\ell\sqrt a).$$
By Lemma 3, $|S-ax|\le Cd\,w^3t^3\le C\delta^3d^{-1/2}t^3$ and $\delta|Z-\ell\sqrt a|\le C\delta d^{-1/2}wt\le C\delta^2d^{-1}t$. As $\delta\le Cd^{3/2}$ here,
$$|e|\le C\delta^2d^{-1}(1+t^3),\qquad \delta^2d^{-1}\le C\delta\sqrt d . \tag{5.1}$$

**Lemma 5 (energy).** $E(u_0,v_0)=E_\infty-\delta A+\delta^2B+\delta^{8/3}(c_0^{2/3}+c_H^{2/3})(G(T)+\varepsilon_\delta)$.

*Proof.* Expanding about $S$ and using $-\Delta S=S-S^3$ with outward derivative $-a$ on $x=0$, for $h=u-S$,
$$E(u,v)-E_\infty=-\int_0^Ha\,h(0,y)dy+Q(h)+\int_D(Sh^3+\tfrac14h^4)+\tfrac12\int_D[|\nabla v|^2-v^2+\tfrac12v^4+Ku^2v^2]. \tag{5.2}$$
Put $h=h_0=\delta Z+k_0$. Then $Q(h_0)=\delta^2B+\delta\int[\nabla Z\cdot\nabla k_0+(3S^2-1)Zk_0]+Q(k_0)$, so
$$E(u_0,v_0)-E_\infty+\delta A-\delta^2B=\int_0^Hn_\delta(y)dy+\Lambda_0,$$
$$n_\delta=\tfrac{2\ell}3\delta a^{3/2}-ah_0(0,y)+\int_0^L[\delta\nabla Z\cdot\nabla k_0+\tfrac12|\nabla k_0|^2+\tfrac12|\nabla v_0|^2+\tfrac K2u_0^2v_0^2]dx,$$
$$\Lambda_0=\int_D[(3S^2-1)(\delta Zk_0+\tfrac12k_0^2)+Sh_0^3+\tfrac14h_0^4-\tfrac12v_0^2+\tfrac14v_0^4].$$
$Z$ is bounded and $P,v_0\le C\delta\sqrt d\,\Gamma(t)$ with slice integrals at most $C\delta\sqrt d\,w\le C\delta^2$. The function $(\chi_R-1)\delta Z$ is $O(\delta\sqrt r)$ on a set of area $O(r^2)$. So $|\Lambda_0|\le C\delta^3$.

*Slices with $d\ge2r$.* Here $k_0=P$. Up to negligible terms:
(i) By the scaling $x=wt$, the pure layer part is
$\tfrac{2\ell}3\delta a^{3/2}-a\bar U(0)+\int[\tfrac12P_x^2+\tfrac12(v_0)_x^2+\tfrac K2\bar U^2\bar V^2]dx=\delta a^{3/2}(\tfrac{2\ell}3+J(U,V))=0$.
(ii) $P_{xx}=\delta\sqrt a\,(a/\delta^2)UV^2=K\bar U\bar V^2$. So
$\int[\delta Z_xP_x+K\bar U\bar V^2\,\delta(Z-\ell\sqrt a)]dx=\int[\delta(Z-\ell\sqrt a)P_x]_xdx=0$, because $Z=\ell\sqrt a$ at $x=0$.
(iii) What is left of $\frac K2u_0^2v_0^2$ is $K\bar U\bar V^2(S-ax)+\frac K2e^2\bar V^2$. The first integral is at most
$C\delta^{-4}(\delta\sqrt d)^3d\,w^4\le C\delta^3d^{1/2}$. By (5.1) the second is at most $C\delta^{-4}\,\delta^4d^{-2}\,\delta^2d\,w\le C\delta^3d^{-3/2}$.
(iv) $P_y=\delta\eta\,a'(2\sqrt a)^{-1}(g+tg')$, so $|P_y|\le C\delta d^{-1/2}\Gamma(t)$. The same holds for $(v_0)_y$. With $|Z_y|\le Cd^{-1/2}$ the tangential terms are at most $C\delta^2d^{-1}w\le C\delta^3d^{-3/2}$.
Hence $|n_\delta(y)|\le C\delta^3d^{-3/2}$ for $d\ge2r$, and for $M\ge2$
$$\int_{d>Mr}|n_\delta|\,dy\le C\delta^3(Mr)^{-1/2}\le CM^{-1/2}\delta^{8/3}. \tag{5.3}$$

*Slices with $y<Mr$.* Put $x=rX$, $y=rY$ and divide all amplitudes by $\alpha$. A tilde marks the scaled functions. By (4.3), $\int_0^{Mr}n_\delta dy=\alpha^2\int_0^M\tilde n_\delta dY$, where $\tilde n_\delta$ is built as $n_T$ from the scaled functions, with $a(rY)/(cr)$ in place of $Y$. We claim that on $\Pi_M=\{0<Y<M\}$
$$\nabla\tilde k_0\to\nabla k_T,\quad\nabla\tilde v_0\to\nabla v_T,\quad\tilde u_0\tilde v_0\to u_Tv_T,\quad\tilde u_0\tilde v_0^2\to u_Tv_T^2,\quad\tilde u_0^2\tilde v_0\to u_T^2v_T\quad\text{in }L^2(\Pi_M), \tag{5.4}$$
where the scaled functions are extended by zero. Indeed $a(rY)/(cr)=Y(1+O(r^2))$ with derivative $1+O(r^2)$. The scaled $Z$ is $\delta Z(rX,rY)/\alpha=Z^*+\delta z(rX,rY)/\alpha$, and by Lemma 3(c) the last term is at most $C\sqrt r\,R$ with gradient at most $C\sqrt r$, on $R\le\kappa/r$. The scaled $S$ is $XY+O(r^2YX+r^2YX^3)$. The scaled $P$ and $v_0$ are supported in $Y\ge1$, and with their gradients they converge pointwise and are dominated by a fixed Gaussian in $X$. The factor $\eta$ has $\rho/r\to\infty$. Dominated convergence gives (5.4). Next, $\nabla Z^*\cdot\nabla k_T$: on the support of $\chi(R)-1$ both factors converge in $L^2$, and elsewhere $\nabla\tilde Z$ is bounded and $\nabla\tilde P$ converges in $L^1$ with a Gaussian majorant. The trace terms converge uniformly. So $\int_0^M\tilde n_\delta dY\to\int_0^Mn_TdY$.

Add the two ends, let $\delta\to0$ and then $M\to\infty$. With (5.3) and $\Lambda_0=O(\delta^3)$ this is the claim. ∎

**The residual.** For an admissible $\xi$ let $R_0(\xi)$ be the derivative of $E$ at $(u_0,v_0)$ in direction $\xi$. From the equation of $S$ and Lemma 3(e),
$$R_0(\xi)=\int_0^H\Big\{-(a+\delta Z_x(0,y))\varphi(0,y)+\int_0^L[\nabla k_0\cdot\nabla\varphi+\nabla v_0\cdot\nabla\psi+Ku_0v_0^2\varphi+Ku_0^2v_0\psi]dx\Big\}dy+\Lambda_1(\xi),$$
$$\Lambda_1(\xi)=\int_D[(3S^2-1)k_0\varphi+(3Sh_0^2+h_0^3)\varphi+(v_0^3-v_0)\psi].$$
For $\xi$ on $D$ let $\tilde\xi_1(X,Y)=\xi(rX,rY)/\alpha$ and let $\tilde\xi_2$ be the same at the other end.

**Lemma 6 (residual).** For $M\ge2$ and every admissible $\xi$,
$$\Big|R_0(\xi)-\alpha^2\sum_{i=1,2}R_T^{<M}(\tilde\xi_i)\Big|\le(CM^{-1/4}+\varepsilon_\delta(M))\,\delta^{4/3}\|\xi\|_K,\qquad|R_0(\xi)|\le C\delta^{4/3}\|\xi\|_K ,$$
where $\varepsilon_\delta(M)\to0$ as $\delta\to0$ for fixed $M$.

*Proof.* *The term $\Lambda_1$.* $\|P\|_{L^2}^2+\|v_0\|_{L^2}^2\le C\int\delta^2d\,w\,dy\le C\delta^3$, $\|(\chi_R-1)\delta Z\|_{L^2}\le C\delta r^{3/2}=C\delta^2$ up to a constant, and $\|h_0^2\|_{L^2}\le C\delta^2$. So $|\Lambda_1(\xi)|\le C\delta^{3/2}\|\xi\|_{L^2}\le C\delta^{3/2}\|\xi\|_K$, and $\frac32>\frac43$.

*Slices with $d\ge2r$.* Let $f(y)=\int_0^L[\varphi_x^2+\psi_x^2+\omega p^2]dx$. On $0<x<w$ we have $u_0\ge\delta\sqrt a\,g(t)\ge\kappa\delta\sqrt a$ (as $S,Z\ge0$), $v_0\ge\kappa\delta\sqrt a$, so $\omega\ge\kappa w^{-2}$. Averaging $p(0,y)^2\le2p(x,y)^2+2x\int_0^xp_x^2$ over $0<x<w$ gives $p(0,y)^2\le Cwf(y)$. As $\varphi=\psi=p$ at $x=0$,
$$|\varphi(x,y)|+|\psi(x,y)|\le C(\sqrt w+\sqrt x)f(y)^{1/2},\qquad\int_0^L\Gamma(x/w)(|\varphi|+|\psi|)dx\le Cw^{3/2}f(y)^{1/2}. \tag{5.5}$$
Integrate $P_x\varphi_x+(v_0)_x\psi_x$ by parts in $x$. $P_x(0)=a(U'(0)-1)$ and $(v_0)_x(0)=aV'(0)=-aU'(0)$, so the boundary term is $+a\varphi(0,y)$ and it cancels $-a\varphi(0,y)$. Up to negligible terms $P_{xx}=K\bar U\bar V^2$ and $(v_0)_{xx}=K\bar U^2\bar V$. What remains in the slice, apart from tangential derivatives, is
$$-\delta Z_x(0,y)\varphi(0,y)+K\int[e\bar V^2\varphi+(2\bar Ue+e^2)\bar V\psi]dx .$$
By (5.1), $K(|e|\bar V^2+2\bar U|e|\bar V+e^2\bar V)\le C\delta^{-4}\,\delta^2d^{-1}\,\delta^2d\,\Gamma(t)=C\Gamma(t)$. With (5.5) this integral is at most $Cw^{3/2}f^{1/2}$. The first term is at most $C\delta d^{-1/2}\sqrt w f^{1/2}\le Cw^{3/2}f^{1/2}$. The tangential part is at most $\|P_y\|_{L^2(dx)}\|\varphi_y\|_{L^2(dx)}+\|(v_0)_y\|\|\psi_y\|\le C\delta d^{-1/2}\sqrt w(\|\varphi_y\|+\|\psi_y\|)\le Cw^{3/2}(\|\varphi_y\|+\|\psi_y\|)$. Since $w^3\le C\delta^3d^{-3/2}$, the Cauchy-Schwarz inequality in $y$ bounds the sum of all slices with $d>Mr$ by
$C(\delta^3(Mr)^{-1/2})^{1/2}\|\xi\|_K\le CM^{-1/4}\delta^{4/3}\|\xi\|_K$.

*Slices with $y<Mr$.* After scaling, this part of $R_0$ is $\alpha^2$ times the functional $R_T^{<M}$ with the coefficients replaced by the scaled ones. The coefficients of $\nabla\tilde\varphi,\nabla\tilde\psi,\tilde\varphi,\tilde\psi$ converge in $L^2(\Pi_M)$ by (5.4). The coefficient of $\tilde\varphi(0,Y)$ converges to $-(Y+Z^*_X(0,Y))$ with an error at most $\varepsilon_\delta$ uniformly on $(0,M)$. Moreover $\|\tilde\xi\|_{L^2(\Pi_M)}\le C_M\|\nabla\tilde\xi\|_{L^2(\Pi_M)}$, and $\int_0^M|\tilde\varphi(0,Y)|dY\le C_M\|\nabla\tilde\varphi\|_{L^2}$ by (3.1) (used on $R<\kappa/r$). Finally $\alpha\|\nabla\tilde\xi\|_{L^2}\le\|\xi\|_K$. So the error is at most $\varepsilon_\delta(M)\alpha\|\xi\|_K$. The second claim follows with $M=2$ and the bound of the part $Y<2$ in the proof of Lemma 4. ∎

## 6. Coercivity in the box

By (2.2), for every admissible $\xi$
$$E(u_0+\varphi,v_0+\psi)=E(u_0,v_0)+R_0(\xi)+\mathcal B_K(\xi)+\mathcal N_K(\xi),$$
$$\mathcal B_K(\xi)=\int_D[|\nabla p|^2+|\nabla q|^2+(\varrho_0-1)(p^2+q^2)+\omega(p^2-q^2)],\quad\varrho_0=u_0^2+v_0^2,$$
$$\mathcal N_K(\xi)=\int_D[\tfrac14(\varrho'-\varrho_0)^2+\tfrac{K-1}2(v_0\varphi+u_0\psi+\varphi\psi)^2]\ge0 .$$

**Lemma 7.** (a) There is $\varepsilon_\delta\to0$ with $\mathcal B_K(\xi)\ge-\varepsilon_\delta\|\xi\|_K^2$ for all admissible $\xi$. (b) If $\delta_n\to0$ and $\|\xi_n\|_{H^1}\to0$, then $\mathcal B_K(\xi_n)+\mathcal N_K(\xi_n)\ge\kappa\|\xi_n\|_K^2$ for all large $n$, with some $\kappa>0$ that may depend on the sequence.

*Proof.* *Step 1.* There is $\varepsilon_\delta\to0$ such that for almost every $y$
$$\int_0^L\omega q^2dx\le(\theta+\varepsilon_\delta)\int_0^{2\rho}q_x^2dx . \tag{6.1}$$
The left side is zero unless $d\ge r$, and $\omega=0$ for $x\ge2\rho$. For $d\ge r$, $g\ge0$, $Z\ge0$ and Lemma 3 give
$u_0\le S+\delta Z+\delta\sqrt a\,g\le\delta\sqrt a\,U(t)+Cdx^3+C\delta x$, and $v_0\le\delta\sqrt aV(t)$. The main part $K\delta^2a\,UV(t)=w^{-2}UV(x/w)$ contributes at most $\theta\int_0^{2\rho}q_x^2$ by Lemma 2 with $T=2\rho/w$. For the rest use $q^2\le x\int_0^xq_x^2$. It contributes at most
$C\delta^{-3}\sqrt a\,(dw^5+\delta w^3)\int_0^{2\rho}q_x^2\le C(\delta^2d^{-1}+\delta d^{-1})\int_0^{2\rho}q_x^2\le C\delta^{1/3}\int_0^{2\rho}q_x^2$.

*Step 2.* Let $\delta_n\to0$ and $\|\xi_n\|_K=1$. This bounds $\xi_n$ in $H^1$ (Poincaré). Pass to a subsequence with $\xi_n\rightharpoonup(\varphi_*,\psi_*)$ weakly in $H^1$, strongly in $L^2$ and almost everywhere. On a compact part of $0<y<H$, $\omega\ge\kappa\delta^{-2}$ for $x<\kappa\delta$, and $\int\omega p_n^2\le1$. As in (5.5) this gives $\int p_n(0,y)^2dy\le C\delta$ on this part. So $p_*$ has zero trace on $x=0$, and so does $q_*$. Both are in $H_0^1(D)$. Since $\varrho_0\to S^2$ uniformly, (6.1) gives for each fixed $\tau>0$
$$\liminf\mathcal B_K(\xi_n)\ge\int_D|\nabla p_*|^2+\int_{\{x>\tau\}}|\nabla q_*|^2+\int_D(S^2-1)(p_*^2+q_*^2).$$
Let $\tau\to0$. By Lemma 3(b) the right side is nonnegative. This proves (a), by contradiction.

*Step 3.* Suppose (b) fails. After passing to a subsequence, $\mathcal B_K(\xi_n)+\mathcal N_K(\xi_n)\le\frac1n\|\xi_n\|_K^2$. If $\|\xi_n\|_K=0$ there is nothing to prove, so let $\hat\xi_n=\xi_n/\|\xi_n\|_K$ and extract limits as in Step 2. By (6.1), $\mathcal B_K(\hat\xi_n)\ge-C$. So $(K-1)\int(v_0\hat\varphi_n+(u_0+\varphi_n)\hat\psi_n)^2\le C$. As $v_0\to0$ uniformly, $(u_0+\varphi_n)\hat\psi_n\to0$ in $L^2$. For a subsequence $u_0+\varphi_n\to S>0$ almost everywhere, so $\psi_*=0$. Hence $p_*=q_*=\varphi_*/2$. Next, $(\varrho'-\varrho_0)/\|\xi_n\|_K=\hat\varphi_n(2u_0+\varphi_n)+\hat\psi_n(2v_0+\psi_n)\to2S\varphi_*$ almost everywhere. By Fatou's lemma and Step 2,
$$0\ge\int_D[|\nabla p_*|^2+|\nabla q_*|^2+(S^2-1)(p_*^2+q_*^2)+S^2\varphi_*^2]=\tfrac12\int_D[|\nabla\varphi_*|^2+(3S^2-1)\varphi_*^2]=Q(\varphi_*).$$
So $\varphi_*=0$ by Lemma 3(b), and $\hat\xi_n\to0$ in $L^2$. Then (6.1) gives
$$0\ge\liminf\mathcal B_K(\hat\xi_n)\ge(1-\theta)\liminf\int_D[|\nabla\hat p_n|^2+|\nabla\hat q_n|^2+\omega\hat p_n^2]\ge\tfrac{1-\theta}2>0,$$
because $\|\hat\xi_n\|_K^2=\int[2|\nabla\hat p_n|^2+2|\nabla\hat q_n|^2+\omega\hat p_n^2]=1$. This is a contradiction. ∎

## 7. Bounded supports suffice

**Lemma 8.** For every $\xi\in\mathcal X$ with $\mathcal N_T(\xi)<\infty$ there are $\xi_j\in\mathcal A$ with $\Phi(\xi_j)\to\Phi(\xi)$. So $\Phi(\xi)\ge\Xi-G(T)$.

*Proof.* *A cut at a good height.* Let
$f(Y)=\int_0^\infty[|\nabla\varphi|^2+|\nabla\psi|^2+u_Tv_Tp^2+(\varphi^2+\psi^2)Y^{-2}+(v_T\varphi+u_T\psi+\varphi\psi)^2]dX$. It is integrable on $(0,\infty)$. For $M\ge4$ let $\epsilon_M=\int_M^{2M}f$, so $\epsilon_M\to0$. Choose $Y_*\in(M,2M)$ with $f(Y_*)\le\epsilon_M/M$ such that the slice $\xi(\cdot,Y_*)$ is in $H^1_{loc}$ with equal values at $X=0$. This holds for almost every $Y_*$. Define
$$\xi_M(X,Y)=\xi(X,Y)\ (Y\le Y_*),\qquad\xi_M(X,Y)=\big(1-\chi(1+\tfrac{Y-Y_*}M)\big)\,\xi(X,Y_*)\ (Y>Y_*).$$
It vanishes for $Y\ge Y_*+M$, so for $Y\ge3M$.
We show that the region $Y>Y_*$ contributes at most $C\epsilon_M$ to $\|\xi_M\|_T^2$ and to $\mathcal N_T(\xi_M)$. Let $Y\in(Y_*,3M)$, so $Y_*\le Y\le3Y_*$, and write $f_*=f(Y_*)$.
- $\int(\varphi_X^2+\psi_X^2)dX\le f_*$. For the $Y$ derivative, $CM^{-2}\int(\varphi^2+\psi^2)(X,Y_*)dX\le CM^{-2}Y_*^2f_*\le Cf_*$.
- On the slice $Y_*$, $u_Tv_T\ge\kappa Y_*$ for $X\sqrt{Y_*}\le1$. As in (5.5), $|\varphi|+|\psi|\le C(Y_*^{-1/4}+\sqrt X)f_*^{1/2}$ on this slice. So for a Gaussian weight $\int Y\,\Gamma(X\sqrt Y)(\varphi^2+\psi^2)(X,Y_*)dX\le Cf_*$. By (4.2) this bounds $\int u_Tv_Tp^2$, and since $v_T^2\le YV^2$, it bounds $\int v_T(X,Y)^2\varphi(X,Y_*)^2dX$.
- For $Y\ge2$ we have $u_T=XY+Z^*+\sqrt Yg(t)\ge\kappa(\sqrt Y+XY)$: use $g(t)\ge g(1)$ if $t\le1$ and $XY\ge\sqrt Y$ if $t\ge1$. Also $u_T\le\sqrt YU(t)\le C(\sqrt Y+XY)$. So $u_T(X,Y)\le Cu_T(X,Y_*)$. Since $\sqrt X\le Y_*^{-1/2}(1+XY_*)$ and $f_*\le1$ for large $M$, the bound above gives $|\varphi(X,Y_*)|\le\frac12u_T(X,Y_*)$ for large $M$. Then at height $Y_*$, $|v_T\varphi+u_T\psi+\varphi\psi|\ge\frac12u_T|\psi|-v_T|\varphi|$, so $\int(u_T\psi)^2(X,Y_*)dX\le Cf_*$. Consequently $\int(u_T(X,Y)\psi(X,Y_*))^2dX\le Cf_*$ and $\int(\varphi\psi)^2(X,Y_*)dX\le Cf_*$.
Together, each slice contributes at most $Cf_*$, and there are at most $2M$ of them in length. The total is at most $C\epsilon_M$. The original $\xi$ also contributes a vanishing amount for $Y>Y_*$. So $\|\xi_M-\xi\|_T\to0$ and $\mathcal N_T(\xi_M)\to\mathcal N_T(\xi)$. With Lemma 4, $\Phi(\xi_M)\to\Phi(\xi)$.

*A cut in $X$.* Fix $M$. $\xi_M$ is supported in the strip $Y\le3M$ and vanishes on $Y=0$, so $\xi_M\in H^1$ of the strip and $\xi_M\in L^4$. Let $\lambda_N(X)=1-\chi(X/N)$. Then $\lambda_N\xi_M\in\mathcal A$ and $\|\lambda_N\xi_M-\xi_M\|_T\to0$ as $N\to\infty$. Further
$v_T\lambda_N\varphi+u_T\lambda_N\psi+\lambda_N^2\varphi\psi=\lambda_N(v_T\varphi+u_T\psi+\varphi\psi)-\lambda_N(1-\lambda_N)\varphi\psi$ converges in $L^2$. So $\Phi(\lambda_N\xi_M)\to\Phi(\xi_M)$. A diagonal choice proves the lemma. ∎

## 8. Proof of the limit

**Upper bound.** Let $\bar\xi\in\mathcal A$. For small $\delta$ put $\alpha\bar\xi(\cdot/r)$ at each of the two ends, in inward coordinates. The supports are disjoint and inside $\overline D\setminus\{x=L\}$, so this is an admissible $\xi$. By Lemma 6 (for $M$ beyond the support) $\alpha^{-2}R_0(\xi)\to2R_T(\bar\xi)$. The scaled coefficients $\tilde u_0,\tilde v_0$ converge uniformly on bounded sets, $(K-1)\alpha^2r^2\to1$, and $H^1\subset L^4$ on bounded sets. So the terms of $\mathcal B_K$ and $\mathcal N_K$ that contain $K-1$ and the gradients give, after division by $\alpha^2$, twice $\mathcal B_T(\bar\xi)+\mathcal N_T(\bar\xi)$ in the limit. The terms with $\varrho_0-1$ and $(\varrho'-\varrho_0)^2$ carry the extra factor $r^2$ and vanish. With Lemma 5, and $\alpha^2=\delta^{8/3}c^{2/3}$, the upper limit of the quotient in the theorem is at most $G(T)+\Phi(\bar\xi)$. Take the infimum over $\mathcal A$. The upper limit is at most $\Xi$. In particular $\Xi>-\infty$ is not needed here. It follows from the lower bound or from section 9.

**Lower bound.** Let $(u_K,v_K)$ be a minimiser with $0\le v_K\le u_K\le1$. (Absolute values, sorting and truncation at one do not raise the energy and keep the conditions.)

*Step 1: $(u_K,v_K)\to(S,0)$ in $H^1$.* From $E_K\le E(S,0)=E_\infty$ the pair is bounded in $H^1$ and $K\int u_K^2v_K^2\le C$. A weak limit $(u_*,v_*)$ satisfies $u_*v_*=0$ and $0\le v_*\le u_*$, so $v_*=0$, and $u_*$ has the trace of $v_*$ on $x=0$, so $u_*\in H_0^1(D)$. Then $E_\infty\ge\liminf E_K\ge E(u_*,0)$. The scalar energy on $H_0^1$ is minimised exactly by $\pm S$. Its minimum is negative by the condition on $L,H$, minimisers have a sign, and the positive solution is unique. So $E(u_*,0)=E_\infty$, $u_*=S$, and the energies converge. The lower-order terms converge by compactness, so the gradients converge strongly. The limit is unique, so the whole family converges.

*Step 2: size of the difference.* Put $\xi=(u_K-u_0,v_K-v_0)$. The base pair also tends to $(S,0)$ in $H^1$: by the estimates of section 5, $\int P_x^2\le C\int a^2w\,dy\le C\delta$ and all other parts are smaller. So $\|\xi\|_{H^1}\to0$. Fix a sequence $\delta_n\to0$. By $E_K\le E(u_0,v_0)$, Lemma 6 and Lemma 7(b), for large $n$,
$0\ge R_0(\xi)+\mathcal B_K(\xi)+\mathcal N_K(\xi)\ge-C\delta^{4/3}\|\xi\|_K+\kappa\|\xi\|_K^2$. Hence $\|\xi\|_K\le C\alpha$.

*Step 3: blow-up.* The scaled functions $\tilde\xi_i$ ($i=1,2$) satisfy $\int[|\nabla\tilde\varphi_i|^2+|\nabla\tilde\psi_i|^2+(1-K^{-1})\tilde u_0\tilde v_0\tilde p_i^2]\le C$ on the scaled box. Pass to a subsequence with $\tilde\xi_i\to\xi_i$ weakly in $H^1$ and strongly in $L^2$ on bounded sets, and almost everywhere. By lower semicontinuity and Fatou's lemma $\xi_i\in\mathcal X$.

*The residual.* For fixed $M$, $\nabla\tilde\xi_i$ and $\tilde\xi_i$ converge weakly in $L^2(\Pi_M)$ (they are bounded there, by the Poincaré inequality in $Y$). The traces on $X=0$ converge strongly in $L^2(0,M)$, and by (3.1) the part of $\int Y^{-1/2}|\tilde\varphi_i(0,Y)|dY$ near $Y=0$ is uniformly small. So $R_T^{<M}(\tilde\xi_i)\to R_T^{<M}(\xi_i)$. By Lemmas 4 and 6, letting $M\to\infty$ after $n\to\infty$, $\alpha^{-2}R_0(\xi)\to\sum_iR_T(\xi_i)$.

*The quadratic form.* Let $\xi_i^M=(1-\chi(R/M))\xi_i$. By Hardy's inequality $\int_{R>M}|\xi_i|^2R^{-2}\to0$, so $\xi_i^M\to\xi_i$ in $\|\cdot\|_T$. Let $\hat\xi$ be the sum of the two functions $\alpha\xi_i^M(\cdot/r)$ placed at the two ends. By Lemma 7(a) for $\xi-\hat\xi$, with $\mathcal B_K(\cdot,\cdot)$ the symmetric bilinear form,
$$\mathcal B_K(\xi)\ge2\mathcal B_K(\xi,\hat\xi)-\mathcal B_K(\hat\xi)-\varepsilon_\delta\|\xi-\hat\xi\|_K^2 .$$
$\|\hat\xi\|_K\le C_M\alpha$. The supports of $\hat\xi$ are bounded in scaled coordinates, the scaled coefficients converge uniformly there, and the terms with $\varrho_0-1$ carry a factor $r^2$. So $\liminf\alpha^{-2}\mathcal B_K(\xi)\ge\sum_i[2\mathcal B_T(\xi_i,\xi_i^M)-\mathcal B_T(\xi_i^M)]$. Let $M\to\infty$ and use the continuity of $\mathcal B_T$. The lower limit is at least $\sum_i\mathcal B_T(\xi_i)$.

*The nonnegative part.* On bounded sets the integrand of the last term of $\mathcal N_K$, scaled, converges almost everywhere. Fatou's lemma gives $\liminf\alpha^{-2}\mathcal N_K(\xi)\ge\sum_i\mathcal N_T(\xi_i)$. In particular $\mathcal N_T(\xi_i)<\infty$, since $\alpha^{-2}\mathcal N_K(\xi)\leq \alpha^{-2}(|R_0(\xi)|+|\mathcal B_K(\xi)|)\leq C$.

*Conclusion.* $\liminf\alpha^{-2}(E_K-E(u_0,v_0))\ge\sum_i\Phi(\xi_i)\ge2(\Xi-G(T))$ by Lemma 8. With Lemma 5 the lower limit of the quotient is at least $\Xi$ along a subsequence of any given sequence. So it holds for the full limit $K\to\infty$. This also shows that $\Xi$ is finite, because the lower limit is at least $G(T)+\frac12\sum\Phi(\xi_i)>-\infty$, and it equals the upper limit when $\Xi$ is replaced by the finite value of section 9. ∎

Section 9 gives $\Xi\ge0.0350$ directly for the infimum over $\mathcal A$, so finiteness does not rest on the last remark. The definition of $\Xi$ contains only the layer pair and $\ell$. So $\Xi$ is the same for all admissible rectangles.

## 9. Reduction of the sign to one box and to one-dimensional slices

**Local form.** Let $\xi\in\mathcal A$, $u=u_T+\varphi$, $v=v_T+\psi$. As in Lemma 3(e), $\int_\Pi\nabla(XY+Z^*)\cdot\nabla\varphi=-\int_0^\infty(Y+Z^*_X(0,Y))\varphi(0,Y)dY$ for bounded supports. With (2.1),
$$\Phi(\xi)=\tfrac12\int_\Pi\big[|\nabla u|^2-|\nabla u_T|^2+|\nabla v|^2-|\nabla v_T|^2+u^2v^2-u_T^2v_T^2\big].$$
Replacing $(u,v)$ by $(|u|,|v|)$ does not raise this, and the new perturbation is again in $\mathcal A$, since $u_T,v_T\ge0$. So we may assume $u,v\ge0$.

**Trace form.** Put $k=u-XY-Z^*$. For $M$ above the support of $\xi$, Green's formula on $\{Y<M\}$ gives
$\int_{\{Y<M\}}\nabla Z^*\cdot\nabla k=-\int_0^MZ^*_X(0,Y)k(0,Y)dY+\int_0^\infty Z^*_Y(X,M)k_T(X,M)dX$. The last integral is at most $CM^{-1/2}\cdot\sqrt M\cdot M^{-1/2}\to0$. Hence, with $Z^*_X(0,Y)=-\ell/(2\sqrt Y)$ and $k(0,Y)=u(0,Y)-\ell\sqrt Y$,
$$G(T)+\Phi(\xi)=\lim_{M\to\infty}\int_0^M\hat n(Y)dY,$$
$$\hat n(Y)=\tfrac{2\ell}3Y^{3/2}-Yu(0,Y)+\tfrac{\ell}{2\sqrt Y}(u(0,Y)-\ell\sqrt Y)+\tfrac12\int_0^\infty[|\nabla k|^2+|\nabla v|^2+u^2v^2]dX. \tag{9.1}$$

**Lemma 9 (slices).** Let $Y>(\ell/2)^{2/3}$ and $\mathsf x=\frac\ell2Y^{-3/2}\in(0,1)$. Then for almost every such $Y$
$$\hat n(Y)\ge-\tfrac{2\ell}3Y^{3/2}\big[(1-\mathsf x)^{3/2}-1+\tfrac32\mathsf x\big].$$

*Proof.* Drop $k_Y^2$ and $v_Y^2$. Put $\epsilon=Y^{-3/2}$, $t=X\sqrt Y$, $u=\sqrt Y\,\mathsf u(t)$, $v=\sqrt Y\,\mathsf v(t)$, $k=\sqrt Y\,\mathsf k(t)$. As $X/Y=\epsilon t$, $Z^*=\sqrt Y\,\zeta(t)$ with $\zeta(t)=\ell\,\mathsf z(\epsilon t)$ and $\mathsf z(s)=(\sqrt{1+s^2}-s)^{1/2}$. So $\mathsf u=t+\zeta+\mathsf k$ and
$$Y^{-3/2}\hat n\ge\tfrac{2\ell}3-\tfrac{\ell^2\epsilon}2-\beta\,\mathsf u(0)+\tfrac12\int_0^\infty[\mathsf k'^2+\mathsf v'^2+\mathsf u^2\mathsf v^2]dt,\qquad\beta=1-\tfrac{\ell\epsilon}2>0 .$$
We have $\mathsf z'=-\frac{\mathsf z}{2\sqrt{1+s^2}}$ and $\mathsf z''=\frac{\mathsf z}{4(1+s^2)}+\frac{s\,\mathsf z}{2(1+s^2)^{3/2}}>0$, $\mathsf z'(0)=-\frac12$. So
$\mathsf w(t)=\zeta(t)-\zeta(0)-t\zeta'(0)$ is convex with $\mathsf w(0)=\mathsf w'(0)=0$, and $\mathsf w\ge0$. Put $P=\mathsf u-\mathsf w$. Then $P(0)=\mathsf u(0)\ge0$ and $P'=1+\zeta'(0)+\mathsf k'=\beta+\mathsf k'$. Since $\mathsf u=P+\mathsf w\ge0$ and $\mathsf w\ge0$, we have $\mathsf u\ge P^+$. So
$$Y^{-3/2}\hat n\ge\tfrac{2\ell}3-\tfrac{\ell^2\epsilon}2-\beta P(0)+\tfrac12\int_0^\infty[(P'-\beta)^2+\mathsf v'^2+(P^+)^2\mathsf v^2]dt .$$
$P'-\beta\in L^2$, so $P(t)/t\to\beta>0$, and the open set $\{P<0\}$ is a union of bounded intervals with $P=0$ at both ends (recall $P(0)\ge0$). On such an interval $I$, $\int_I(P'-\beta)^2=\int_IP'^2+\beta^2|I|\ge\beta^2|I|$, which is the value for $P^+$. So $P$ may be replaced by $P^+$. With $P^+=\sqrt\beta\,\hat P(\sqrt\beta t)$ and $\mathsf v=\sqrt\beta\,\hat R(\sqrt\beta t)$ we get $\hat P(0)=\hat R(0)$, and the last two terms together are $\beta^{3/2}J(\hat P,\hat R)\ge-\frac{2\ell}3\beta^{3/2}$ by Lemma 1(d). As $\beta=1-\mathsf x$ and $\frac{\ell^2\epsilon}2=\frac{2\ell}3\cdot\frac32\mathsf x$, this is the claim. ∎

By Taylor's formula $(1-\mathsf x)^{3/2}-1+\frac32\mathsf x\le\frac38\mathsf x^2+\frac1{16}(1-\mathsf x)^{-3/2}\mathsf x^3$ for $0<\mathsf x<1$. With $\mathsf x_N=\frac\ell2N^{-3/2}$, integration over $Y>N$ gives
$$\int_N^\infty\hat n\,dY\ge-\tau_N,\qquad\tau_N=\frac{\ell^3}{8\sqrt N}+\frac{\ell^4}{384\,N^2}(1-\mathsf x_N)^{-3/2}. \tag{9.2}$$

**The box.** Let $\Omega=(0,N)^2$. For $Y<N$ drop the nonnegative integrand over $X>N$ in (9.1). On $\Omega$ write $k=u-XY-Z^*$ and expand $|\nabla k|^2$. $XY$ and $Z^*$ are harmonic, so Green's formula gives
$$-\int_\Omega\nabla u\cdot\nabla(XY+Z^*)=\int_0^N\Big(Y-\frac\ell{2\sqrt Y}\Big)u(0,Y)dY-\int_0^Nf_1(X)u(X,N)dX-\int_0^Nf_2(Y)u(N,Y)dY,$$
$$f_1(X)=X+Z^*_Y(X,N),\qquad f_2(Y)=Y+Z^*_X(N,Y).$$
The integrals over $X=0$ cancel those in (9.1). Also $\int_\Omega\nabla(XY)\cdot\nabla Z^*=\int_0^NXN\,Z^*_Y(X,N)dX+\int_0^NNY\,Z^*_X(N,Y)dY$, because $XY=0$ on the axes. With (4.1) and $\int_\Omega R^{-1}=2N\operatorname{arsinh}1$ we obtain
$$\int_0^N\hat n\,dY\ge F_N(u,v)=\tfrac12\int_\Omega[|\nabla u|^2+|\nabla v|^2+u^2v^2]-\int_0^Nf_1u(X,N)dX-\int_0^Nf_2u(N,Y)dY+C_N, \tag{9.3}$$
$$C_N=\tfrac{4\ell}{15}N^{5/2}-\tfrac{\ell^2N}2+\tfrac{\ell^2N}2\operatorname{arsinh}1+\tfrac{N^4}3+N\int_0^NXZ^*_Y(X,N)dX+N\int_0^NYZ^*_X(N,Y)dY .$$
So for every $N>(\ell/2)^{2/3}$
$$\Xi\ \ge\ \inf F_N-\tau_N, \tag{9.4}$$
where the infimum is over $u,v\in H^1(\Omega)$ with equal traces on $X=0$ and zero traces on $Y=0$, with no condition on the other two sides. The singularity of $Z^*$ at the corner has disappeared from $F_N$.

## 10. Enclosure of $\ell$

Let $J_T(P,R)=\frac12\int_0^T[P'^2+R'^2+P^2R^2]dt+\frac T2-P(T)$. This is the part of $J$ on $[0,T]$, because $\frac12\int_0^T(P'-1)^2-P(0)=\frac12\int_0^TP'^2+\frac T2-P(T)$. Let $m=-2\ell/3$.

*Upper bound for $m$.* If $P(0)=R(0)$ and $R(T)=0$, extend $P$ with slope one and $R$ by zero. By Lemma 1(d), $m\le J_T(P,R)$.

*Lower bound for $m$.* $m=J(U,V)\ge J_T(U,V)$. Let $(P,R)$ be any polynomial pair with $P(0)=R(0)$, $z=P+R$, $y=P-R$. By (2.1), for every pair $(P+\varphi,R+\psi)$ with $\varphi(0)=\psi(0)$, $J_T(P+\varphi,R+\psi)\ge J_T(P,R)+\mathcal L_p+\mathcal L_q+\int_0^T[p'^2+PRp^2+q'^2-PRq^2]$ with
$$\mathcal L_p=\int_0^T(-z''+PRz)p+(z'(T)-1)p(T)-z'(0)p(0),\qquad\mathcal L_q=\int_0^T(-y''-PRy)q+(y'(T)-1)q(T).$$
Suppose $T\ge1$, $PR\ge\mathsf c>0$ on $[0,1]$ and $PR\ge-\nu$ on $[0,T]$, $\nu\ge0$. Let $\mathsf G^2=\mathsf c\int_0^1p^2+\int_0^Tp'^2$ and $\mathsf s=\mathsf c^{-1}+T$. Averaging $|p(t)|\le|p(\sigma)|+\sqrt T\|p'\|$ over $\sigma\in[0,1]$ gives $\sup|p|\le\sqrt{\mathsf s}\,\mathsf G$. So the $p$ part of the form is at least $(1-\nu T\mathsf s)\mathsf G^2$. For $q$, $q^2\le t\int q'^2$, so $\int PRq^2\le\theta_1\int q'^2$ with $\theta_1=\int_0^TtPR\,dt+\nu T^2/2\geq\int_0^T t(PR)^+dt$. With
$$B_p=\|{-z''+PRz}\|_{L^1}+|z'(T)-1|+|z'(0)|,\qquad B_q=\sqrt T(\|{-y''-PRy}\|_{L^1}+|y'(T)-1|)$$
and $\min_g(-bg+\kappa g^2)=-b^2/(4\kappa)$,
$$m\ge J_T(P,R)-\frac{\mathsf s\,B_p^2}{4(1-\nu T\mathsf s)}-\frac{B_q^2}{4(1-\theta_1)} .$$
`verify.py` takes $T=5$ and a pair of polynomials of degree 25 and 26 with coefficients in $2^{-44}\mathbb Z$ (in shifted Legendre form) from `certificate.json`. It bounds $\|\cdot\|_{L^1}\le\sqrt T\|\cdot\|_{L^2}$, integrates exactly, and gets $\mathsf c$ and $\nu$ from exact Bernstein coefficients. The result is
$$0.64844062769985\le\ell\le0.64844062770006 .$$
The proposer's note states the sharper bracket $0.6484406277000335174130<\ell<0.6484406277000335174134$. It lies inside. We do not use it.

## 11. Lower bound for $F_N$

Let $(u,v)$ be a polynomial pair with $u=v$ on $X=0$ and $u=v=0$ on $Y=0$. Put $z=u+v$ and $y=u-v$. For every competitor $(u+\varphi,v+\psi)$, (2.1) and Green's formula give
$$F_N(u+\varphi,v+\psi)\ge F_N(u,v)+\mathcal L_p+\mathcal L_q+\int_\Omega[|\nabla p|^2+uvp^2+|\nabla q|^2-uvq^2],$$
$$\mathcal L_p=\int_\Omega r_pp+\int_{Y=N}(z_Y-f_1)p+\int_{X=N}(z_X-f_2)p-\int_{X=0}z_Xp,\qquad r_p=-\Delta z+uvz,$$
$$\mathcal L_q=\int_\Omega r_qq+\int_{Y=N}(y_Y-f_1)q+\int_{X=N}(y_X-f_2)q,\qquad r_q=-\Delta y-uvy .$$
We used $uv^2\varphi+u^2v\psi=uv(zp-yq)$. Here $p=q=0$ on $Y=0$ and $q=0$ on $X=0$. Put $c_P=2N/\pi$. The following hold for such functions.
1. $\int_\Omega p^2\le c_P^2\int_\Omega p_Y^2$, and the same for $q$ (free at $Y=N$).
2. $\int_{Y=N}p^2dX\le N\int_\Omega p_Y^2$.
3. On $X=0$ and on $X=N$: $\int p^2dY\le\frac1N\int_\Omega p^2+2\int_\Omega|pp_X|\le c_V^2\int_\Omega|\nabla p|^2$ with $c_V^2=c_P^2/N+c_P$. The same holds for $q$ on $X=N$.
4. Let $X_1\in(0,N)$ and $\mathsf m(X)=2X$ for $X<X_1$, $\mathsf m=c_P$ for $X>X_1$. Then $\int_\Omega q^2\mathsf m^{-2}\le\int_\Omega|\nabla q|^2$. This is Hardy's inequality in $X$ on $(0,X_1)$, where $q$ is free at $X_1$, and 1 on the rest.
5. $\int_{Y=N}q^2X^{-1}dX\le\frac\pi2\int_\Omega|\nabla q|^2$. This is (3.1) in the quarter disc of radius $N$ around the corner $(0,N)$, where $q$ vanishes on the side $X=0$. The disc quarter lies in $\Omega$.

So $|\mathcal L_p|\le B_p\|\nabla p\|$ and $|\mathcal L_q|\le B_q\|\nabla q\|$ with
$$B_p=c_P\|r_p\|+\sqrt N\|z_Y-f_1\|_{Y=N}+c_V(\|z_X-f_2\|_{X=N}+\|z_X\|_{X=0}),$$
$$B_q=\|\mathsf mr_q\|+\big(\tfrac\pi2\int_0^NX(y_Y-f_1)^2dX\big)^{1/2}+c_V\|y_X-f_2\|_{X=N} .$$
All norms are $L^2$ norms. Let $uv\ge-\nu$ on $\Omega$ with $\nu\geq0$. By 1, $\int uvp^2\ge-\nu c_P^2\|\nabla p\|^2$. From $q(X,Y)^2\le X\int_0^Nq_X^2dX$,
$\int_\Omega uvq^2\le\theta_N\int q_X^2$ with $\theta_N=\sup_Y\int_0^NX\,uv\,dX+\nu N^2/2$. If $\nu c_P^2<1$ and $\theta_N<1$, then
$$F_N(u,v)\ \ge\ \inf F_N\ \ge\ F_N(u,v)-\frac{B_p^2}{4(1-\nu c_P^2)}-\frac{B_q^2}{4(1-\theta_N)} . \tag{11.1}$$
The weights in 4 and 5 are needed because $y$ has a weak singularity at the corner $(0,N)$. There $y=0$ on one side and $y_Y=f_1\ne0$ on the other.

**Evaluation.** The pairs are $z=Y\sum z_{ij}P_i(X)P_j(Y)$ and $y=XY\sum w_{ij}P_i(X)P_j(Y)$, with shifted Legendre polynomials on $(0,N)$ and coefficients in $2^{-44}\mathbb Z$. For $N=6$ there are $24\times20$ terms in each sum, for $N=4$ there are $16\times14$. All integrals of polynomials are exact rational numbers. We take $X_1=\frac5{16}N$. The integrals with $Z^*$ have closed forms. On $Y=N$ put $R-X=N\mu^2$. Then $X=\frac N2(\mu^{-2}-\mu^2)$ and $Z^*_YdX=-\ell\sqrt N\mu^{-2}d\mu$, with $\mu$ from $1$ to $(\sqrt2-1)^{1/2}$. On $X=N$ put $Y=\frac N2(\mathsf q^2-\mathsf q^{-2})$. Then $Z^*_XdY=-\ell\sqrt{N/2}\,(1-\mathsf q^{-2})d\mathsf q$, with $\mathsf q$ from $1$ to $(1+\sqrt2)^{1/2}$. So all moments $\int X^jZ^*_YdX$ and $\int Y^jZ^*_XdY$ are integrals of Laurent polynomials without the power $-1$. Further, with $\operatorname{arsinh}1=\ln(1+\sqrt2)$, on these sides
$$\int(Z^*_Y)^2dX=\tfrac{\ell^2}4(\operatorname{arsinh}1+\tfrac12\ln2),\quad\int X(Z^*_Y)^2dX=\tfrac{\ell^2N}4(\sqrt2-\tfrac\pi4),\quad\int(Z^*_X)^2dY=\tfrac{\ell^2}4(\operatorname{arsinh}1-\tfrac\pi4).$$
These are evaluated in interval arithmetic with 1400 bits. The bounds $\nu$ and $\theta_N$ come from exact Bernstein coefficients on a subdivision, which enclose a polynomial on each patch. For $\nu$ the program bounds $u/Y$ and $v/Y$ on each patch and multiplies the ranges. The results, rounded outward, are

| $N$ | $F_N(u,v)$ | $B_p\le$ | $B_q\le$ | $\theta_N\le$ | $\nu\le$ | loss $\le$ | $\inf F_N\ge$ | $\tau_N\le$ | $\Xi\ge$ |
|---|---|---|---|---|---|---|---|---|---|
| 4 | [0.048448305, 0.048448306] | 0.027782 | 0.031636 | 0.429224 | 0.000434 | 0.000632 | 0.0478 | 0.017072 | 0.0307 |
| 6 | [0.049429428, 0.049429429] | 0.028658 | 0.025815 | 0.426348 | 0.000439 | 0.000498 | 0.0489 | 0.013928 | 0.0350 |

With (9.4) this proves $\Xi\ge0.0350>0$ and completes the proof of the theorem. (The last column uses the unrounded values of the program, which give $0.030745$ and $0.035005$.) ∎

## 12. Remarks

**Size of $\Xi$ (floating point, not proved).** Spectral element energies in the boxes $6\times6$ and $5\times9$ up to $K=1.7\cdot10^{11}$ extrapolate to about $0.052$ in both boxes. The approach is slow. The first correction is of relative order $\delta^{1/3}=K^{-1/12}$, and in these two boxes the quotient is still negative at $K=10^4$. This does not contradict the theorem. We prove no upper bound for $\Xi$ close to this value.

**What was used.** Existence, positivity and uniqueness of $S$ and of the layer pair are part of the question. The uniqueness of the layer pair is in arXiv 1204.1038.

**Closest earlier result.** The proposer's note gives the expansion with error $o(K^{-1/2})$ and an upper bound of order $K^{-2/3}$ for the numerator. The base pair here is close to its trial pair, and the exact expansion (5.2) is its equation (8). New are the lower bound at the scale $K^{-2/3}$, the limit, its variational formula, its independence of the box, and its sign. The minimality principle behind (2.1) is known from arXiv 2110.00422, Theorem 4.
E
grep -n ';' proof.md | head; sleep 45; tail -4 runs/box_6_6_p9.log runs/box_5_9_p9.log

description:
Write the full proof and start finer box runs
````

### TOOL RESULT  2026-12-30T00:58:46

````
Exit code 1
tail: option used in invalid context -- 4
````

### TOOL CALL Bash  2026-12-30T00:59:28

````
command:
cd /WORK/PC-9014260/out; for f in runs/box_6_6_p9.log runs/box_5_9_p9.log; do tail -n 5 $f; done
python3 -I - <<'E'
s=open('proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a)); s=s.replace(a,b)
r("The upper limit is at most $\\Xi$. In particular $\\Xi>-\\infty$ is not needed here. It follows from the lower bound or from section 9.","The upper limit is at most $\\Xi$.")
r("So it holds for the full limit $K\\to\\infty$. This also shows that $\\Xi$ is finite, because the lower limit is at least $G(T)+\\frac12\\sum\\Phi(\\xi_i)>-\\infty$, and it equals the upper limit when $\\Xi$ is replaced by the finite value of section 9. ∎","So it holds for the full limit $K\\to\\infty$. ∎")
r("Section 9 gives $\\Xi\\ge0.0350$ directly for the infimum over $\\mathcal A$, so finiteness does not rest on the last remark. The","The number $\\Xi$ is finite: $\\Xi\\le G(T)$ by the choice $\\xi=0$, and sections 9 to 11, which do not use section 8, give $\\Xi\\ge0.0350$. The")
r("By Lemma 6 (for $M$ beyond the support) $\\alpha^{-2}R_0(\\xi)\\to2R_T(\\bar\\xi)$.","Here $\\|\\xi\\|_K\\le C\\alpha$, so Lemma 6 gives $\\alpha^{-2}R_0(\\xi)\\to2R_T(\\bar\\xi)$ (let $\\delta\\to0$, then $M\\to\\infty$).")
r("\\le C\\delta r^{3/2}=C\\delta^2$ up to a constant, and","\\le C\\delta r^{3/2}\\le C\\delta^2$, and")
r("Together, each slice contributes at most $Cf_*$, and there are at most $2M$ of them in length. The total is at most $C\\epsilon_M$.","\nTogether, each height $Y$ contributes at most $Cf_*$, and the heights form an interval of length $M$. The total is at most $C\\epsilon_M$.")
open('proof.md','w').write(s)
v=open('verify.py').read()
def q(a,b):
    global v
    assert v.count(a)==1,(a[:50],v.count(a)); v=v.replace(a,b)
q("    return val, low\n","    return val, low, (up(Bp), up(Bq), I(theta), I(nu), loss)\n")
q("v4, low4 = box(b4, l); v6, low6 = box(b6, l)","(v4, low4, c4), (v6, low6, c6) = box(b4, l), box(b6, l)")
q("    s6 = box(b6","""    # the printed table of proof.md section 11, digit by digit
    a4 = a4 and ge(v4, '0.048448305') and le(v4, '0.048448306') and ge(v6, '0.049429428') and le(v6, '0.049429429')
    a4 = a4 and all(le(x, b) for x, b in zip(c4, ('0.027782', '0.031636', '0.429224', '0.000434', '0.000632')))
    a4 = a4 and all(le(x, b) for x, b in zip(c6, ('0.028658', '0.025815', '0.426348', '0.000439', '0.000498')))
    s6 = box(b6""")
q("a3 = le(t6, '0.013928')","a3 = le(t6, '0.013928') and le(tail(l, 4), '0.017072')")
q("a5 = ge(xi, '0.0350') and ge(xi4, '0.0307')","a5 = ge(xi, '0.0350') and ge(xi4, '0.0307') and ge(xi, '0.035005') and ge(xi4, '0.030745')")
open('verify.py','w').write(v)
E
grep -c ';' proof.md; (OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -n 12 check_output.txt | cut -c1-150)

description:
Read finer runs, clean the proof, test the printed table digits

timeout:
200000
````

### TOOL CALL Bash  2026-12-30T00:59:31

````
command:
cd /WORK/PC-9014260; T=/TOOLS; python3 -I $T/list_issues.py PC-9014260 --comments 14260 | tail -n 5 | cut -c1-300; for a in 2110.00422 1505.07234 1204.1038; do echo "== $a"; timeout 100 python3 -I $T/list_citing.py $a --grep wall,corner,endpoint,segregation,contact 2>&1 | tail -n 14 | cut -c1-200; done; python3 -I $T/read_paper.py 2110.00422 --lines 300-312 | cut -c1-600; python3 -I $T/read_paper.py 1204.1038 --grep "unique" | head -12 | cut -c1-250; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/DelicateNorman/condensate-wall-endpoints/commits?per_page=5' | grep -E '"(date|message)"' | head

description:
Repeat the search for public answers and citing papers

timeout:
400000
````

### TOOL CALL WebSearch  2026-12-30T00:59:32

````
query:
strongly segregated Bose-Einstein condensate interface meeting hard wall endpoint energy K^{-2/3} universal constant renormalized quarter-plane energy

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T00:59:33

````
query:
thesis OR dissertation line tension contact point interface Dirichlet boundary two-component Gross-Pitaevskii large interspecies interaction asymptotic expansion energy corner layer

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T00:59:34

````
query:
github.io OR Zenodo condensate wall endpoints "-Δu = uv^2" half-space quarter-plane Dirichlet renormalized energy segregation interface boundary 2026

mode:
standard
````

### TOOL RESULT  2026-12-30T01:00:05

````
delta=0.1 K=1e+04 it=4 N=-8.162223e-05 ratio=-0.077329 minw=0.0e+00
delta=0.05 K=1.6e+05 it=4 N=-8.790931e-06 ratio=-0.052883 minw=0.0e+00
delta=0.025 K=2.56e+06 it=4 N=-8.503107e-07 ratio=-0.032479 minw=0.0e+00
delta=0.0125 K=4.1e+07 it=4 N=-6.476969e-08 ratio=-0.015709 minw=0.0e+00
delta=0.00625 K=6.55e+08 it=4 N=-1.364923e-09 ratio=-0.002102 minw=0.0e+00
delta=0.05 K=1.6e+05 it=4 N=-1.944579e-05 ratio=-0.119575 minw=0.0e+00
delta=0.025 K=2.56e+06 it=4 N=-2.183439e-06 ratio=-0.085252 minw=0.0e+00
delta=0.0125 K=4.1e+07 it=4 N=-2.321147e-07 ratio=-0.057545 minw=0.0e+00
delta=0.00625 K=6.55e+08 it=4 N=-2.241964e-08 ratio=-0.035293 minw=0.0e+00
delta=0.003125 K=1.05e+10 it=4 N=-1.749485e-09 ratio=-0.017487 minw=0.0e+00
0
exit 0

CLAIM 1: PASS  What is tested here for the limit theorem: its algebraic identities and scalings hold exactly, and floating-point energies in two boxes
CLAIM 2: PASS  0.64844062769985 <= l <= 0.64844062770006 (exact trial pair, residual bound of proof.md section 10).
CLAIM 3: PASS  The bound for the slices above height 6, integrated in interval arithmetic, is at least -0.013928. The slice inequality itself is prove
CLAIM 4: PASS  inf F_6 lies in [0.0489, 0.04943] and inf F_4 in [0.0478, 0.04845] (exact polynomials, interval boundary integrals, residual bound of p
CLAIM 5: PASS  Xi >= 0.035005, so Xi >= 0.0350 > 0. Interval evaluation from claims 2 to 4. The inequality Xi >= inf F_N - tail(N) is proved in proof.

NEGATIVE CONTROL: identity with the wrong sign of u v (p^2-q^2) is rejected: ok
NEGATIVE CONTROL: spoiled layer does not give the enclosure of claim 2: ok
NEGATIVE CONTROL: tail bound at height 4 exceeds the bound claimed at height 6: ok
NEGATIVE CONTROL: box pair with a 10 percent error in u-v does not certify 0.0489: ok
ALL CLAIMS PASS (37 s)
````

### TOOL RESULT  2026-12-30T01:00:58

````
0 issue(s) name PC-9014260
== 2110.00422
== public issues that name 2110.00422: 0
== papers that cite 2110.00422: 26, 7 with wall/corner/endpoint/segregation/contact
  2026-08-06  Vector Edge Solitons and Domain Walls in a Nonlinear Mechanical Topological Insulator  2608.06342
  2024-08-26  Variational approach for the singular perturbation domain wall system  2408.14413
  2023-08-28  Domain walls and vector solitons in the coupled nonlinear Schrödinger equation  2308.14743
  2022-06-22  Domain walls in the coupled Gross–Pitaevskii equations with the harmonic potential  10.1007/s00526-022-02277-6
  2021-10-28  Past and Present Trends in the Development of the Pattern-Formation Theory: Domain Walls and Quasicrystals  2110.14935
  2021-10-27  New findings for the old problem: Exact solutions for domain walls in coupled real Ginzburg-Landau equations  2110.14522
  2019-07-22  Moving planes for domain walls in a coupled system  1907.09777
== 1505.07234
== public issues that name 1505.07234: 0
== papers that cite 1505.07234: 20, 4 with wall/corner/endpoint/segregation/contact
  2022-06-22  Domain walls in the coupled Gross–Pitaevskii equations with the harmonic potential  10.1007/s00526-022-02277-6
  2017-02-02  Orbital Stability of Domain Walls in Coupled Gross-Pitaevskii Systems  1702.00701
  2015-11-16  Interfacial tension and wall energy of a Bose–Einstein condensate binary mixture: Triple-parabola approximation  1511.04951
  2013-09-05  Domain Walls in the Coupled Gross–Pitaevskii Equations  2110.00422
== 1204.1038
== public issues that name 1204.1038: 0
== papers that cite 1204.1038: 71, 5 with wall/corner/endpoint/segregation/contact
  2019-07-22  Moving planes for domain walls in a coupled system  1907.09777
  2018-02-13  Linear non-degeneracy of the 1-D blow-up limit in the phase segregation of Bose–Einstein condensates  1802.04754
  2018  N ov 2 01 5 Bifurcation and segregation in quadratic two-populations Mean Field Games systems  
  2015-11-30  Bifurcation and segregation in quadratic two-populations mean field games systems  1511.09343
  2015-05-27  Phase Segregation for Binary Mixtures of Bose-Einstein Condensates  1505.07234
  300: 
  301: $\mathcal{D}_{\alpha}:=\{\Psi\in H^{1}(\mathbb{R}_{+};\mathbb{R}^{2})\cap L^{2,1}(\mathbb{R}_{+};\mathbb{R}^{2})\,:\quad\psi_{1}(0)=\psi_{2}(0)=\alpha\}.$
  302: 
  303: (1.20)
  304: 
  305: The following theorem states that if $\alpha>0$ is fixed and the non-symmetric critical points of $G_{\varepsilon}$ exist in $D_{\alpha}$, they are minimizers of $G_{\varepsilon}$ in $D_{\alpha}$. Unfortunately, this result does not eliminate the domain wall states in $\mathcal{E}_{s}$ for $\gamma\in[1,\gamma_{0}(\varepsilon)]$ since such states could be saddle points of $G_{\varepsilon}$ with respect to varying $\alpha$.
  306: 
  307: ###### Theorem 4 .
  308: 
  309: Fix $\varepsilon>0$, $\gamma>0$, and $\alpha>0$. Let $\Psi\in\mathcal{D}_{\alpha}$ be a critical point of the energy $G_{\varepsilon}$ satisfying $\psi_{1}(x)>\psi_{2}(x)>0$ for all $x\in(0,\infty)$. Then $\Psi=(\psi_{1},\psi_{2})$ and $\Psi^{\prime}=(\psi_{2},\psi_{1})$ are the only global minimizers of the energy $G_{\varepsilon}$ in $\mathcal{D}_{\alpha}$.
  310: 
  311: Next, we study bifurcations of the steady states. The exceptional case $\gamma=1$ in Theorem 2 is special since the nonlinear system ( 1.1 ) with $\gamma=1$ has an additional
  312: rotational symmetry which results in the existence of the following one-parameter family of solutions:
   11: When n=1, we prove uniqueness of the one-dimensional profile. In dimension 2, we prove that stable solutions with linear growth must be one-dimensional. Then we construct entire solutions in $\R^2$ with polynomial growth $|x|^d$ for any positi
   32: When $n=1$, we prove uniqueness of the one-dimensional profile. In dimension $2$,
  159: prove the uniqueness of ( 1.11 ) (up to translations and scaling). This answers
  167: The solution to ( 1.11 ) is unique, up to transla
[... 4021 more characters cut ...]
````

### TOOL RESULT  2026-12-30T01:01:03

````
Web search results for query: "strongly segregated Bose-Einstein condensate interface meeting hard wall endpoint energy K^{-2/3} universal constant renormalized quarter-plane energy"

Links: [{"title":"Interface Tension of Bose-Einstein Condensates","url":"https://ar5iv.arxiv.org/html/0805.2512"},{"title":"pra%20 %20surface%20tension","url":"https://lirias.kuleuven.be/bitstream/123456789/259685/1/pra%20-%20surface%20tension.pdf"},{"title":"Comment on “Interface tension of Bose-Einstein condensates” by Bert Van Schaeybroeck, Phys. Rev. A 78, 023624-9 (2008)","url":"https://ar5iv.arxiv.org/html/1502.07171"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2201.04871"},{"title":"Exact solutions for the dispersion relation of Bogoliubov modes localized near a topological defect - a hard wall - in Bose-Einstein condensate","url":"https://arxiv.org/pdf/1405.5035"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1502.07171v2"},{"title":"Sourdis Christos","url":"https://conference.imp.fu-berlin.de/patterns-of-dynamics/download/Sourdis_Christos.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1401.1727"},{"title":"IDEAS home Printed from https://ideas.repec.org/a/eee/phsmap/v444y2016icp1027-1040.html","url":"https://ideas.repec.org/a/eee/phsmap/v444y2016icp1027-1040.html"},{"title":"On the finite-size effects in two segregated Bose-Einstein condensates restricted by a hard wall","url":"https://arxiv.org/pdf/1903.11457"}]

The search didn't surface any source that states a K^{-2/3} scaling or a renormalized quarter-plane energy, so those specific claims remain unverified. Related results:

- **Universal constant:** A comment on Van Schaeybroeck's 2008 interface-tension paper ties the leading nonanalytic correction for strongly segregated condensates to a universal domain-wall constant, B* ≈ 2.056347, from Landau-theory domain walls. The commenter calls this a possible exact result that still needs checking. (arXiv 1502.07171)
- **Hard wall:** A 2022 paper on interface potential and line tension for condensate mixtures near a hard wall reports that the line tension follows a formula with a (1 − ln 2) factor within Gross–Pitaevskii theory, which the authors conjecture is exact. (arXiv 2201.04871)
- **Strong-segregation limit:** A paper on finite-size effects in two segregated condensates with a hard wall states that as the coupling ratio K goes to infinity, the interface tension approaches the sum of two wall tensions. (arXiv 1903.11457)
- **Hard-wall energy:** A paper on Bogoliubov modes near a hard wall describes a "universal" energy bound to the wall, though it is not tied to K. (arXiv 1405.5035)

The search did not confirm the exponent or the quarter-plane geometry. A more targeted search, or the full text of arXiv 1903.11457 and 2201.04871, would be the next step.


````

### TOOL RESULT  2026-12-30T01:01:03

````
Web search results for query: "thesis OR dissertation line tension contact point interface Dirichlet boundary two-component Gross-Pitaevskii large interspecies interaction asymptotic expansion energy corner layer"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2201.04871"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1401.1727v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1401.1727"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1401.1727v3"},{"title":"Interface Tension of Bose-Einstein Condensates","url":"https://ar5iv.arxiv.org/html/0805.2512"},{"title":"pra%20 %20surface%20tension","url":"https://lirias.kuleuven.be/bitstream/123456789/259685/1/pra%20-%20surface%20tension.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1401.1727v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1401.1727v1"},{"title":"Interface potential and line tension for Bose-Einstein condensate mixtures","url":"https://ar5iv.arxiv.org/html/2201.04871"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1505.07234"}]

The search didn't turn up a paper matching the full combination of terms (Dirichlet boundary, corner layer, and asymptotic energy expansion). The closest hits cover parts of it:

- **Line tension at a wall:** Van Schaeybroeck (arXiv:2201.04871) uses Gross-Pitaevskii theory to study the three-phase contact line where a two-condensate interface meets a hard wall at a contact angle. It computes the line tension through an interface displacement model. This is the most relevant hit for the contact-point and line-tension part of your query.
- **Large interspecies coupling:** Goldman and Royo-Letelier (arXiv:1401.1727) study a two-component GP energy in the large-coupling regime. They prove Γ-convergence to a perimeter-minimisation problem with an inhomogeneous surface tension, and show the surface tension scales like β^(-1/4) for large coupling ratio β. This covers the asymptotic-expansion side but has no boundary or corner layer.
- **Interface tension expansions:** Balasz-style physics work (arXiv:0805.2512) derives interface tension and excess energy for binary BECs from GP theory, with the total excess energy reducible to an integral of the trapping potential over the interface.
- **Strong segregation:** arXiv:1505.07234 studies the strong segregation limit of two-component GP functionals, but not line tension or corners.

No result addresses a Dirichlet boundary condition together with a corner layer in the energy expansion. Searching arXiv directly for "two-component Gross-Pitaevskii Dirichlet boundary corner layer" or "contact line energy expansion Bose mixture" may surface the specific work.


````

### TOOL RESULT  2026-12-30T01:01:05

````
Web search results for query: "github.io OR Zenodo condensate wall endpoints "-Δu = uv^2" half-space quarter-plane Dirichlet renormalized energy segregation interface boundary 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2201.04871"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cond-mat/0410368"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2603.06435v1"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/cond-mat/0410368"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2603.06435v2"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1304.6650"},{"title":"Binary Bose-Einstein Condensate Mixtures in Weakly and Strongly Segregated Phases","url":"https://arxiv.org/pdf/cond-mat/9809195"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1401.1727"},{"title":"A minimal interface problem arising from a two component Bose Einstein condensate via $\\G$-convergence","url":"https://arxiv.org/pdf/1304.6650"},{"title":"On the finite-size effects in two segregated Bose-Einstein condensates restricted by a hard wall","url":"https://arxiv.org/pdf/1903.11457"}]

The search did not turn up a Zenodo or github.io page for this exact problem, and I dropped the site terms and the PDE string from the query. The closest hits are two groups of papers.

**Closest match: boundary reactions and renormalized energy.** A March 2026 arXiv preprint by Xavier Cabré, "Minimizers for boundary reactions: renormalized energy, location of singularities, and applications," studies a potential placed on the boundary rather than in the domain. Here, the potential energy is computed on the boundary instead of in the domain. A later version describes the limit energy as depending only on the conformal structure of the domain, and says the analysis needs a new Ginzburg-Landau theory for real-valued functions and the analysis of the half-Laplacian on the real line. The search snippets don't show the equation "-Δu = uv^2" or the half-space and quarter-plane setting, so I can't confirm the paper matches that system.

**Wall and interface papers for two-component condensates.** Several results concern segregated condensates near a hard wall with Dirichlet conditions:
- A 2019 arXiv paper on two segregated condensates restricted by a hard wall compares Dirichlet and Robin boundary conditions. For strong segregation, it reports that the behaviour γ12 is expressed through the sum of two wall tensions.
- A 2004 preprint on condensate mixtures at a hard wall states that the confining potential is taken to be a hard wall, with both wavefunctions vanishing there.
- Goldman and Royo-Letelier's sharp-interface work on two-component condensates, and Aftalion and Royo-Letelier's Γ-convergence paper, cover the bulk segregation and interface limits without a boundary.

I did not find any 2026 Zenodo or github.io source tied to this specific problem. If you need that, a follow-up search on the Cabré preprint's full text or on the Dirichlet quarter-plane segregation setting would be the next step.


````

### TOOL CALL Bash  2026-12-30T01:01:46

````
command:
cd /WORK/PC-9014260/out; sleep 5; tail -n 3 runs/box_6_6_p9.log; tail -n 3 runs/box_5_9_p9.log; rm -rf src/__pycache__
cat >> ../notes.md <<'E'
## Self-review list (02:40)
- Directions: up() on B_p,B_q, theta, nu, tail (upper), low uses .a (lower), kp,kq lower through interval division. xi uses lower-lower. 5/16 is an exact choice. l enters as interval. OK
- Printed numbers: table of proof 11 tested digit by digit in claim 4, l in claim 2, tail in 3, Xi in 5.
- PASS meaning: claim 1 says the limit is proved in proof.md, not by the program.
- Ends of ranges: M>=2, d=2r (delta<=C d^1.5 holds), slices need x<1 (N=4,6 fine), small Y covered by box, theta at T=inf, q const extension ok.
- Model: same E_K (no midheight symmetry assumed in the proof; box_energy.py uses it only as a test).
- Claim type: full (existence, universality, positivity). Upper bound near 0.052 is floating point only.
- Closest earlier: proposer note eq (3); identity from 2110.00422 Thm 4. No new public answer (issues, proposer repo still 1 commit, web, citing).
E
cat > README.md <<'E'
# A universal positive energy for the ends of a condensate interface at a hard wall

**Result.** The answer to the question is yes. For every fixed rectangle with $(\pi/L)^2+(\pi/H)^2<1$,
$$\lim_{K\to\infty}\frac{E_K-E_\infty+K^{-1/4}A-K^{-1/2}B}{K^{-2/3}(c_0^{2/3}+c_H^{2/3})}=\Xi ,$$
with one number $\Xi$ for all rectangles, and $\Xi\ge0.0350>0$. $\Xi$ is the infimum of an explicit renormalised energy on the quarter plane, in which $L$, $H$ and $K$ do not appear.

## Claims

1. The limit exists and is the same number $\Xi$ for all admissible rectangles. Proved in `proof.md`, sections 1 to 8. The program tests the algebraic identities and scalings exactly, and tests two boxes in floating point.
2. $0.64844062769985\le\ell\le0.64844062770006$. Certified by an exact trial pair and a residual bound (section 10).
3. The part of the quarter-plane energy above height $6$ is at least $-0.013928$. The slice inequality is proved in section 9. The number is an interval evaluation.
4. The box functional $F_6$ of section 9 has infimum in $[0.0489,0.04943]$, and $F_4$ in $[0.0478,0.04845]$. Certified with exact polynomials, closed boundary integrals and the residual bound of section 11.
5. $\Xi\ge0.035005$, so $\Xi\ge0.0350>0$. This follows from claims 2 to 4 and inequality (9.4) of `proof.md`. The smaller box alone gives $\Xi\ge0.030745$.

## Idea of the proof

An exact algebraic identity writes the energy of any competitor as the energy of an explicit base pair, plus a linear residual, plus a form that is coercive uniformly in $K$. The residual has size $K^{-1/3}$ in the dual norm, and up to small errors it lives at the two ends. Blowing up at the ends gives the quarter-plane problem and both bounds. For the sign, the quarter plane is cut at a height $N$. Above $N$ a one-dimensional comparison with the layer gives an explicit bound. Below $N$ the singular terms cancel, and a polynomial trial pair with an exact residual bound gives the rest.

## Reproduce

`python3 -I verify.py` in this folder (Python 3.12, numpy, scipy, sympy, mpmath, about 40 seconds on one core). It reads `certificate.json`, prints one line per claim and four negative controls, and exits with 0 only if all pass. The output is in `check_output.txt`.
`src/make_certificate.py` and `src/explore.py` produced the certificate in floating point. The checker does not use them. `src/box_energy.py` computes box energies. Its logs are in `runs/`.

## Closest earlier result

The proposer's note (github DelicateNorman/condensate-wall-endpoints, commit 6050b7d, unreviewed) proves $E_K=E_\infty-K^{-1/4}A+K^{-1/2}B+o(K^{-1/2})$ and bounds the numerator from above by $C K^{-2/3}$. It has no lower bound at that scale, no limit and no sign. These three are new here. The splitting identity is known in one dimension from arXiv 2110.00422, Theorem 4.

## What stays open

The exact value of $\Xi$, and a proved upper bound near the numerical value. Floating-point energies in the boxes $6\times6$ and $5\times9$ extrapolate to about $0.052$. The convergence is slow, and in these boxes the quotient is still negative at $K=10^4$. No rate and no uniformity in $L,H$ is proved.
E
python3 -I - <<'E'
import json,subprocess
s=open('sources.md').read()
s=s.replace("Read sections 2, 7, 8, 14, 15 and 16.","Read sections 1 to 12 and 14 to 16.")
s=s.replace("- arXiv 1204.1038, https://arxiv.org/abs/1204.1038 . Read the abstract and the lines on stable solutions and minimisers. Entire solutions in the whole space.","- arXiv 1204.1038, https://arxiv.org/abs/1204.1038 . Read the abstract, the statement of uniqueness of the one-dimensional profile and the lines on stable solutions and minimisers.")
open('sources.md','w').write(s)
r={[setup field],"claim":"full solution",
"title":"Yes: one universal limit Xi exists for all boxes, given by a quarter-plane problem, and Xi >= 0.0350 > 0",
"open_part":"The whole question: existence of the limit at the scale K^(-2/3), its independence of the rectangle, and its strict positivity.",
"builds_on":"None",
"result":"For every fixed rectangle with $(\\pi/L)^2+(\\pi/H)^2<1$ the quotient in the question converges as $K\\to\\infty$ to one number $\\Xi$, the same for all rectangles. $\\Xi$ is the infimum of an explicit renormalised energy on the quarter plane, which contains only the planar layer and its intercept $\\ell$. The proof expands the energy exactly about an explicit base pair. The remainder is a linear residual of size $K^{-1/3}$ in the dual norm plus a form that is coercive uniformly in $K$, and a blow-up at the two ends gives matching upper and lower bounds. The constant satisfies $\\Xi\\ge0.0350$, so it is strictly positive. This bound combines an analytic estimate for all slices above height 6 (at least $-0.013928$) with a certified lower bound $0.0489$ for a box functional on $(0,6)^2$. The certificate also encloses $\\ell$ in $[0.64844062769985, 0.64844062770006]$. In floating point $\\Xi$ is about 0.052, which is not proved.",
"checker_note":"verify.py checks the positivity certificate with exact rational polynomials and interval arithmetic, and the algebraic identities symbolically, with four negative controls. Existence and universality rest on the written proof, and floating-point energies in two different boxes agree with them.",
"sources":["Zhang and Cui, note on condensate wall endpoints, https://github.com/DelicateNorman/condensate-wall-endpoints/tree/6050b7d1668225216cba861b648a1ebf95595945, sections 1 to 12 and 14 to 16: known expansion, exact expansion about S, upper bound at the scale K^(-2/3)",
"arXiv 2110.00422, https://arxiv.org/abs/2110.00422, Theorem 4 and its proof: the splitting identity and minimality of ordered critical pairs in one dimension",
"arXiv 1204.1038, https://arxiv.org/abs/1204.1038, uniqueness of the one-dimensional profile",
"arXiv 2201.04871, https://arxiv.org/abs/2201.04871, section VII: line tension in an interface displacement model, a different question",
"arXiv 2201.07860, https://arxiv.org/abs/2201.07860, Theorem 1.1 and Remarks 1.1 to 1.4: interfaces that meet the boundary are left out there",
"arXiv 1509.08328, https://arxiv.org/abs/1509.08328, Corollary 1.1: planar tension expansion",
"arXiv 1505.07234, https://arxiv.org/abs/1505.07234, Theorem 1.8: strong segregation limit"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
"notes":["Method: exact splitting identity, explicit base pair, uniform coercivity by compactness, blow-up at the ends, then a slice bound plus an exact residual certificate for the sign.",
"Hypotheses: those of the question only. No midheight symmetry is assumed in the proof.",
"Stays open: the exact value of Xi, a proved upper bound near 0.052, a convergence rate, and uniformity in L and H.",
"Closest earlier result: the proposer's note, with error o(K^(-1/2)) and only an upper bound of order K^(-2/3). New here: the matching lower bound, the limit, its variational formula, universality and sign.",
"The splitting identity is not new. It is in the proof of Theorem 4 of arXiv 2110.00422.",
"The convergence is slow. In the boxes 6x6 and 5x9 the quotient is still negative at K = 10^4."],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
D=$(date -u '+%Y-%m-%d %H:%M UTC'); cat >> log.md <<E
- $D. Wrote the exact and interval checker. Certified the layer intercept, the box functional for N = 4 and N = 6, and the lower bound 0.0350.
- $D. First version of the box check lost all digits for N = 6, because the interval for the intercept was multiplied into each moment. Factored it out.
- $D. Unweighted residual norms did not converge, because u - v has a weak corner singularity. Replaced them by a Hardy weight and a corner trace weight.
- $D. Wrote the full proof of existence, universality and sign. Reviewed the edge cases and the direction of every bound.
- $D. Repeated the search (public issues, the proposer's repository, citing papers, web, theses, personal pages). No answer to the question found.
E
grep -n ';' README.md log.md sources.md summary.json proof.md | head; grep -nE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]' -r . | head; python3 -I -c "import json;print(json.load(open('summary.json'))['title'])"; ls -la . runs src; du -sh .

description:
Write README, result file, sources, log and run final hygiene checks
````

### TOOL RESULT  2026-12-30T01:01:51

````
extrapolated (powers of delta^(1/3), degree 1 ): 0.051458845867635356
extrapolated (powers of delta^(1/3), degree 2 ): 0.05224390956207811
extrapolated (powers of delta^(1/3), degree 3 ): 0.05221468892985889
extrapolated (powers of delta^(1/3), degree 1 ): 0.05145866270341275
extrapolated (powers of delta^(1/3), degree 2 ): 0.05220966744747892
extrapolated (powers of delta^(1/3), degree 3 ): 0.05221638873211483
Yes: one universal limit Xi exists for all boxes, given by a quarter-plane problem, and Xi >= 0.0350 > 0
.:
total 128
drwxrwxr-x 4 user user  4096 Dec 30 01:01 .
drwxrwxr-x 7 user user  4096 Dec 30 00:43 ..
-rw-rw-r-- 1 user user  3162 Dec 30 01:01 README.md
-rw-rw-r-- 1 user user 16451 Dec 30 00:47 certificate.json
-rw-rw-r-- 1 user user  2590 Dec 30 01:00 check_output.txt
-rw-rw-r-- 1 user user  1989 Dec 30 01:01 log.md
-rw-rw-r-- 1 user user 44977 Dec 30 00:59 proof.md
-rw-rw-r-- 1 user user  3557 Dec 30 01:01 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 00:58 runs
-rw-rw-r-- 1 user user  1856 Dec 30 01:01 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 01:01 src
-rw-rw-r-- 1 user user 25814 Dec 30 00:59 verify.py

runs:
total 24
drwxrwxr-x 2 user user 4096 Dec 30 00:58 .
drwxrwxr-x 4 user user 4096 Dec 30 01:01 ..
-rw-rw-r-- 1 user user  807 Dec 30 00:46 box_5_9.log
-rw-rw-r-- 1 user user  807 Dec 30 00:59 box_5_9_p9.log
-rw-rw-r-- 1 user user  804 Dec 30 00:45 box_6_6.log
-rw-rw-r-- 1 user user  803 Dec 30 00:59 box_6_6_p9.log

src:
total 28
drwxrwxr-x 2 user user 4096 Dec 30 01:01 .
drwxrwxr-x 4 user user 4096 Dec 30 01:01 ..
-rw-rw-r-- 1 user user 4703 Dec 30 00:45 box_energy.py
-rw-rw-r-- 1 user user 4529 Dec 30 00:43 explore.py
-rw-rw-r-- 1 user user 1522 Dec 30 00:47 make_certificate.py
160K	.
````

### TOOL CALL Bash  2026-12-30T01:02:06

````
command:
cd /WORK/PC-9014260; python3 -I /TOOLS/list_issues.py PC-9014260 | tail -n 2; tail -n 1 out/check_output.txt; ls out/src wait.json job.done 2>&1 | tail -n 6; echo "FINISHED $(date -u): deliverables complete, verdict [setup value]" >> notes.md

description:
Final public issue check and folder check
````

### TOOL RESULT  2026-12-30T01:02:06

````
0 issue(s) name PC-9014260
ALL CLAIMS PASS (37 s)
ls: cannot access 'wait.json': No such file or directory
ls: cannot access 'job.done': No such file or directory
out/src:
box_energy.py
explore.py
make_certificate.py
````

## ASSISTANT  2026-12-30T01:02:07

Done.

## USER  2026-12-30T01:15:08

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T01:15:11

````
command:
cd /WORK/PC-9014260; date -u; wc notes_review.md; sed -n '1,200p' notes_review.md; python3 -I /TOOLS/list_issues.py PC-9014260 | tail -n 3; ls -la . out | head -60

description:
Read the review and check public issues
````

### TOOL RESULT  2026-12-30T01:15:12

````
Wed Dec 30 01:15:11 UTC 2026
   73  1698 10145 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, note in github DelicateNorman/condensate-wall-endpoints (commit 6050b7d, proof.md eq. (3) and section "The remaining issue"): E_K = E_inf - K^(-1/4)A + K^(-1/2)B + o(K^(-1/2)) and only an upper bound C K^(-2/3) for the numerator. No lower bound at that scale, no limit, no sign.
[setup line removed]

Review run 2026-12-30, 01:02 to 01:15 UTC (from `date -u`). Own code in ref/ (indep.py, extra.py, mom.py, slices.py), logs in runs/.

## Does it settle the whole question?

Question (input/problem.json): prove or disprove that one Xi in (0,inf) exists with
lim_{K->inf} (E_K - E_inf + K^(-1/4)A - K^(-1/2)B) / (K^(-2/3)(c_0^(2/3)+c_H^(2/3))) = Xi for every fixed admissible rectangle.
- Part 1, the limit exists for each fixed rectangle with (pi/L)^2+(pi/H)^2<1: settled. Theorem of proof.md, sections 5 to 8 (upper bound from the base pair plus scaled perturbations, lower bound from the exact expansion (2.2), Lemma 6, Lemma 7 and blow-up).
- Part 2, the same number for all rectangles: settled. Xi = G(T) + inf Phi (section 4) contains only the layer pair and l. L, H, c enter only through the scaling (4.3).
- Part 3, Xi in (0,inf): settled. Xi <= G(T) < inf. Xi >= 0.035005 by (9.4), Lemma 9 and the certificate (sections 9 to 11).
- Narrowing: none found. Same energy, same admissible class (zero traces on three sides, equal traces on x=0, no midheight symmetry), same A, B, c_0, c_H, all admissible rectangles, K -> inf with no extra hypothesis. No uniformity in L, H is claimed, and none was asked.
So "full solution" is the right claim type.

## What I checked and how

Statement. Model, quantity and conventions agree with the problem entry. I rederived (5.2) by hand. The numerator of the question is the quantity bounded in section 8. c_0 = c_H by uniqueness of S.

Proof, read line by line, each formula redone by hand.
- Lemma 1: J(U,V) = 2W - l, scaling gives J = -4W, so l = 6W and J = -2l/3. Own boundary value solve (ref/indep.py): l = 0.648440627700, 6W = 0.648440627700, J = -0.4322937518, -2l/3 = -0.4322937518, first integral U'^2+V'^2-U^2V^2 = 1 to 1e-15.
- Lemma 2: own eigenvalue computation gives theta = 0.3047 < 1 (1/theta = 3.282). The Wronskian argument with w = U - V is correct.
- (2.1), (2.2): expanded by hand, and the checker expands them with sympy.
- Lemma 3: reflection, Taylor bound, coercivity of Q, the singular part l sqrt(c) sqrt(R-x), (3.1). Correct.
- Lemma 4 and 5: all scalings checked (c r^2 = alpha, delta sqrt(c r) = alpha, K alpha^2 r^2 = 1). Cancellations (i) and (ii) redone. Own test (ref/slices.py): for the base pair n_T(Y) Y^(3/2) = 0.01586, 0.01613, 0.01624, 0.01628, 0.01629, 0.01630 at Y = 2, 4, 8, 16, 32, 64. So the orders Y^(3/2) and Y^0 cancel and |n_T| <= C Y^(-3/2) as claimed.
- Lemma 6: boundary terms cancel as stated (U'(0)+V'(0)=0), each remaining term is at most C w^(3/2) f^(1/2), and the sum over d > M r is C M^(-1/4) delta^(4/3). Correct.
- Lemma 7: (6.1) and both compactness arguments are correct. The constant in (b) depends on the sequence, which is enough for section 8.
- Lemma 8 and section 8: cut at a good height, cut in X, blow-up, the polarisation step with Lemma 7(a), Fatou for N_K. I found no gap.
- Section 9: (9.1), Lemma 9 (own slice solves below), Taylor bound, (9.2), Green reduction (9.3) and C_N redone by hand.
- Sections 10 and 11: linear functionals, trace and Hardy constants, loss formula redone by hand. Arithmetic of the table checked (N=6: 0.0002067 + 0.0002904 = 0.000497 <= 0.000498).

Checker. Ran `python3 -I verify.py` in ref/run: ALL CLAIMS PASS, 38 s, exit 0. Output equal to check_output.txt apart from timings.
Own numbers (floating point, ref/indep.py and ref/extra.py, code written from the formulas of proof.md, not from verify.py):
- F_6(trial) computed directly from (9.1) on (0,6)^2 with a quadrature gr
[... 8277 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T01:15:46

````
command:
cd /WORK/PC-9014260; cat setup_record.json | head -c 1500; echo; stat -c '%y %n' notes_plan.md notes_statement.md scripts/*.py runs/*.log out/src/* out/runs/* out/certificate.json | cut -c1-16,36-; cat > out/src/tip_energy.py <<'E'
# Floating-point infimum of the box functional F_N of proof.md section 9 (spectral elements, large N).
# F_N tends to Xi from below, so this is a second route to Xi that uses no box energy E_K.
# usage: python3 -I tip_energy.py SRC_DIR N degree
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def tip(N,p,oned,l=0.6484406277000335):
    w0=N**-.5
    bx=np.r_[0,np.geomspace(.7*w0,N,int(np.log(N/w0/.7)/np.log(1.8))+2)]
    dn=N-np.geomspace(.35*w0,N-1.2,int(np.log((N-1.2)/w0/.35)/np.log(1.8))+2)   # graded to the top corner
    by=np.unique(np.r_[0,.6,dn,N])
    X,gx,wx,Ax,Dx,_=oned(bx,p,p+4); Y,gy,wy,Ay,Dy,_=oned(by,p,p+4); nx,ny=len(X),len(Y)
    M=lambda A,B,w:([email redacted](w)@B)
    K=(sp.kron(M(Dx,Dx,wx),M(Ay,Ay,wy))+sp.kron(M(Ax,Ax,wx),M(Dy,Dy,wy))).tocsr(); V=sp.kron(Ax,Ay).tocsr(); W=np.kron(wx,wy)
    R=lambda x,y:np.hypot(x,y); f1=gx+l*np.sqrt(R(gx,N)+gx)/(2*R(gx,N)); f2=gy-l*np.sqrt(R(N,gy)-N)/(2*R(N,gy))
    ex=np.zeros(nx);ex[-1]=1; ey=np.zeros(ny);ey[-1]=1; b=np.kron(Ax.T@(wx*f1),ey)+np.kron(ex,Ay.T@(wy*f2))
    I=np.arange(nx*ny).reshape(nx,ny); left=I[0,1:]; inn=I[1:,1:].ravel(); al=np.r_[left,inn]; na,ni=len(al),len(inn)
    Pu=sp.csr_matrix((np.ones(na),(al,np.arange(na))),(nx*ny,na+ni))
    Pv=sp.csr_matrix((np.ones(na),(np.r_[left,inn],np.r_[np.arange(len(left)),na+np.arange(ni)])),(nx*ny,na+ni))
    XX=np.repeat(X,ny);YY=np.tile(Y,nx);s=np.sqrt(YY);t=XX*s
    u=s*np.sqrt(.6+(t+.35)**2)*(1-np.exp(-YY)); v=s*.85*np.exp(-.7*t-.4*t*t)*(1-np.exp(-YY)); x=np.r_[u[al],v[inn]]; x[:len(left)]=.5*(u[left]+v[left])
    def en(x):
        a=Pu@x;c=Pv@x; return .5*a@(K@a)+.5*c@(K@c)+.5*W@((V@a)**2*(V@c)**2)-b@a
    e0=en(x); pot=lambda c:[email redacted](W*c)@V
    for it in range(80):
        a=Pu@x;c=Pv@x;u=V@a;v=V@c
        G=Pu.T@(K@a+V.T@(W*u*v*v)-b)+Pv.T@(K@c+V.T@(W*v*u*u)); O=pot(2*u*v)
        H=Pu.T@(K+pot(v*v))@Pu+Pv.T@(K+pot(u*u))@Pv+Pu.T@O@Pv+Pv.T@O@Pu
        d=sla.spsolve(H.tocsc(),-G); st=1.
        if G@d>0: d=-G/abs(H.diagonal())
        while st>1e-6 and en(x+st*d)>e0+1e-11: st/=2
        x=x+st*d; e0=en(x)
        if abs(G@d)<1e-16*N**4: break
    # constant C_N, boundary integrals in regularised variables by Gauss on the same grid
    C=4*l/15*N**2.5-l*l*N/2+l*l*N/2*np.arcsinh(1)+N**4/3+N*(wx@(gx*(f1-gx)))+N*(wy@(gy*(f2-gy)))
    return e0+C,it,nx*ny
if __name__=="__main__":
    sys.path.insert(0,sys.argv[1]); from box_energy import oned
    N=float(sys.argv[2]); print('N=%g degree=%s inf F_N ~ %.9f (newton %d, nodes %d)'%((N,sys.argv[3])+tip(N,int(sys.argv[3]),oned)))
E
for a in "4 7" "6 7" "8 7" "8 9" "12 7" "16 7" "16 9" "24 7" "32 7" "32 9" ; do set -- $a; OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/tip_energy.py $PWD/out/src $1 $2 & done; wait

description:
Collect real file times and compute the tip constant by an independent route

timeout:
130000
````

### TOOL CALL Bash  2026-12-30T01:15:49

````
command:
cd /WORK/PC-9014260; T=/TOOLS; python3 -I $T/list_issues.py PC-9014260 --comments 14260 | tail -n 4 | cut -c1-250; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/DelicateNorman/condensate-wall-endpoints/commits?per_page=5' | python3 -I -c "
import sys,json
for c in json.load(sys.stdin): print(c['sha'][:7],c['commit']['author']['date'],c['commit']['message'][:80])"; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/users/DelicateNorman/repos?sort=pushed&per_page=5' | python3 -I -c "
import sys,json
for c in json.load(sys.stdin): print(c['name'],c['pushed_at'],(c['description'] or '')[:80])"

description:
Recheck the proposal thread and the proposer's repositories
````

### TOOL RESULT  2026-12-30T01:16:01

````
[setup file content removed]
````

### TOOL RESULT  2026-12-30T01:16:02

````
0 issue(s) name PC-9014260
6050b7d 2026-12-29T21:55:15Z Separate bulk and endpoint scales for a segregating condensate in a hard box
maximum-periodic-dispersion 2026-12-30T01:14:57Z 
ballistic-velocity-resolution 2026-12-30T01:14:51Z 
sand-growth-windows 2026-12-30T01:03:22Z Linear sand bed growth along moving rays: a span bound and sharp cases for two t
exact-transfer-delay 2026-12-30T00:48:11Z 
three-plummer-equilibria 2026-12-30T00:46:07Z
````

### TOOL CALL Bash  2026-12-30T01:16:25

````
command:
cd /WORK/PC-9014260; python3 -I - <<'E'
p='out/src/box_energy.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("def run(L,H,p,dl):","def run(L,H,p,dl,s0=None,q=1.8):   # s0: smallest cell, graded to the corner because Z has a square root there")
i=s.index("    bx=np.r_[0,np.geomspace"); j=s.index("    X,gx,wx,Ax,Dx,d0=oned")
s=s[:i]+"""    s0=s0 or dm*0.1
    bx=np.r_[0,np.geomspace(s0,L,int(np.log(L/s0)/np.log(q))+2)]
    by=np.r_[0,np.geomspace(s0,H/2,int(np.log(H/2/s0)/np.log(q))+2)]
"""+s[j:]
i=s.index("    z=np.array(dl)**(1/3)"); 
s=s[:i]+"""    z=np.array(dl)**(1/3); o=np.array(out)     # fit c0+c1 z+c3 z^3+c4 z^4, z=delta^(1/3)
    for m in range(4,len(dl)+1):
        F=np.array([[1,y,y**3,y**4] for y in z[-m:]]); co,*_=np.linalg.lstsq(F,o[-m:],rcond=None)
        print('fit through the last',m,'points: limit %.5f, slope %.4f, largest residual %.1e'%(co[0],co[1],abs(F@co-o[-m:]).max()))
if __name__=="__main__":
    L,H,p=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); s0=float(sys.argv[4])
    run(L,H,p,[.1,.07,.05,.035,.025,.0175,.0125,.00875,.00625,.0044,.003125],s0)
"""
open(p,'w').write(s)
E
for a in "6 6 7 1e-4" "6 6 7 1e-5" "6 6 9 1e-5" "5 9 7 1e-5" "5 9 9 1e-5"; do set -- $a; OMP_NUM_THREADS=2 nohup timeout 1200 python3 -I out/src/box_energy.py $1 $2 $3 $4 > runs/b_$1_$2_$3_$4.log 2>&1 & done; sleep 100; for f in runs/b_*.log; do echo $f; grep -E "Einf|0.00625|fit" $f | cut -c1-130; done

description:
Refine box meshes at the corner and rerun in parallel

timeout:
120000
````

### TOOL CALL Bash  2026-12-30T01:16:27

````
command:
cd /WORK/PC-9014260; cat > /tmp/tp_$$.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import numpy as np
from tip_energy import tip; from box_energy import oned
N,p=float(sys.argv[2]),int(sys.argv[3]); print(N,p,'%.8f %d %d'%tip(N,p,oned),flush=True)
E
for a in "4 9" "6 9" "12 9" "24 9" "8 11" "16 11" "24 11" ; do set -- $a; OMP_NUM_THREADS=1 timeout 110 python3 -I /tmp/tp_$$.py $PWD/out/src $1 $2 & done 2>/dev/null; wait

description:
Higher-degree tip energies

timeout:
120000
````

### TOOL RESULT  2026-12-30T01:18:05

````
runs/b_5_9_7_1e-5.log
Einf(half)=-0.654466591470 A=0.674427996492 B=-0.021375711350 c=0.3318162571
runs/b_5_9_9_1e-5.log
Einf(half)=-0.654466593054 A=0.674427997453 B=-0.021375707948 c=0.3318162575
runs/b_6_6_7_1e-4.log
Einf(half)=-0.442730052994 A=0.332441444337 B=0.004862535430 c=0.3429219470
delta=0.00625 K=6.55e+08 it=4 N=-1.409577e-09 ratio=-0.002171 minw=0.0e+00
runs/b_6_6_7_1e-5.log
Einf(half)=-0.442730053069 A=0.332441444354 B=0.004862578207 c=0.3429219470
runs/b_6_6_9_1e-5.log
Einf(half)=-0.442730059001 A=0.332441445859 B=0.004862583476 c=0.3429219483
````

### TOOL RESULT  2026-12-30T01:18:29

````
4.0 9 0.04844752 3 4015
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I /tmp/tp_$$.py $PWD/out/src $1 $2
6.0 9 0.04942916 4 5248
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I /tmp/tp_$$.py $PWD/out/src $1 $2
12.0 9 0.05019631 4 7300
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I /tmp/tp_$$.py $PWD/out/src $1 $2
8.0 11 0.04983009 4 8658
24.0 9 0.05056715 8 10738
[4]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I /tmp/tp_$$.py $PWD/out/src $1 $2
[5]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I /tmp/tp_$$.py $PWD/out/src $1 $2
16.0 11 0.05037629 5 13300
[6]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I /tmp/tp_$$.py $PWD/out/src $1 $2
24.0 11 0.05056528 5 15984
[7]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I /tmp/tp_$$.py $PWD/out/src $1 $2
````

### TOOL CALL Bash  2026-12-30T01:18:36

````
command:
cd /WORK/PC-9014260; python3 -I - <<'E'
import numpy as np
N=np.array([4,6,8,12,16,24.]);f=np.array([.04844752,.04942916,.04983009,.05019631,.05037629,.05056528])
for pw in ([0,.5],[0,.5,2],[0,.5,2,3.5],[0,.5,2,2.5]):
    print(pw,[round(np.linalg.solve(np.array([[n**-p for p in pw] for n in N[i:i+len(pw)]]),f[i:i+len(pw)])[0],5) for i in range(len(N)-len(pw)+1)])
E
sleep 45; for f in runs/b_*.log; do echo $f; grep -E "0.00625|0.003125|fit" $f | cut -c1-130; done

description:
Extrapolate the tip values and read the box runs
````

### TOOL RESULT  2026-12-30T01:19:22

````
[0, 0.5] [np.float64(0.0538), np.float64(0.05242), np.float64(0.05183), np.float64(0.05154), np.float64(0.05141)]
[0, 0.5, 2] [np.float64(0.05106), np.float64(0.05122), np.float64(0.05126), np.float64(0.05127)]
[0, 0.5, 2, 3.5] [np.float64(0.05128), np.float64(0.05127), np.float64(0.05128)]
[0, 0.5, 2, 2.5] [np.float64(0.05133), np.float64(0.05129), np.float64(0.05128)]
runs/b_5_9_7_1e-5.log
runs/b_5_9_9_1e-5.log
runs/b_6_6_7_1e-4.log
delta=0.00625 K=6.55e+08 it=4 N=-1.409577e-09 ratio=-0.002171 minw=0.0e+00
delta=0.003125 K=1.05e+10 it=4 N=8.941439e-10 ratio=0.008743 minw=0.0e+00
fit through the last 4 points: limit 0.05131, slope -0.2924, largest residual 4.0e-17
fit through the last 5 points: limit 0.05132, slope -0.2925, largest residual 3.2e-08
fit through the last 6 points: limit 0.05133, slope -0.2926, largest residual 9.2e-08
fit through the last 7 points: limit 0.05135, slope -0.2928, largest residual 2.5e-07
fit through the last 8 points: limit 0.05137, slope -0.2930, largest residual 8.3e-07
fit through the last 9 points: limit 0.05141, slope -0.2934, largest residual 2.3e-06
fit through the last 10 points: limit 0.05148, slope -0.2940, largest residual 5.8e-06
fit through the last 11 points: limit 0.05159, slope -0.2950, largest residual 1.4e-05
runs/b_6_6_7_1e-5.log
delta=0.00625 K=6.55e+08 it=4 N=-1.411158e-09 ratio=-0.002173 minw=0.0e+00
runs/b_6_6_9_1e-5.log
````

### TOOL CALL Bash  2026-12-30T01:19:53

````
command:
cd /WORK/PC-9014260/out; cp verify.py ../verify_old.py
python3 -I - <<'E'
v=open('verify.py').read()
def cut(s,a,b): i=s.index(a); return s[i:s.index(b,i)]
box=open('src/box_energy.py').read(); body=cut(box,"def gll","if __name__")
body=body.replace("Lg.","Leg.").replace("def run(L,H,p,dl,s0=None,q=1.8):","def box_energies(L,H,p,dl,s0=None,q=1.8,l=0.6484406277000335):").replace("def oned(br,p,q):","def oned(br,p,q):")
import re
body=re.sub(r"print\('dof'[^\n]*","",body).replace("nx,ny=len(X),len(Y); \n","nx,ny=len(X),len(Y)\n")
body=re.sub(r"\n[^\n]*print\(f'Einf[^\n]*","",body); body=re.sub(r"\n[^\n]*print\(f'delta[^\n]*","",body)
body=body[:body.index("    z=np.array(dl)**(1/3); o=")]+"    return out\n"
tip=open('src/tip_energy.py').read(); tb=cut(tip,"def tip(","if __name__").replace("def tip(N,p,oned,","def tip(N,p,").replace("return e0+C,it,nx*ny","return e0+C")
i=v.index("\n# floating-point energies E_K in a box"); j=v.index("\ndef main():")
v=v[:i]+"\n# floating-point energies E_K in a box (critical pair with u>v on the upper half, see proof.md section 12), copy of src/box_energy.py\nimport scipy.sparse as sp, scipy.sparse.linalg as sla\n"+body+"\n# floating-point infimum of F_N for larger N, copy of src/tip_energy.py\n"+tb+v[j:]
i=v.index("    # claim 1: box energies"); j=v.index("    print()\n    claim(1")
v=v[:i]+'''    # claim 1: two independent floating-point routes to Xi
    Ns = np.array([4., 6., 8., 12., 16.]); fN = np.array([tip(N, 7) for N in Ns])
    okt1 = all(abs(fN[k] - float(frac(x.a))) < 3e-6 for k, x in ((0, v4), (1, v6)))
    A = np.array([[1, N**-.5, N**-2] for N in Ns]); co = np.linalg.lstsq(A, fN, rcond=None)[0]; xt = co[0]
    print('   TEST tip problem: inf F_N at N=4,6,8,12,16: %s, fit in N^(-1/2), N^(-2): limit %.4f, largest residual %.0e   (%.0f s)' % (' '.join('%.6f' % x for x in fN), xt, abs(A @ co - fN).max(), time.time() - t0), flush=True)
    dl = [.05, .035, .025, .0175, .0125, .00875, .00625]; z = np.array(dl)**(1 / 3); A = np.array([[1, y, y**3, y**4] for y in z]); ex = []; rs = []
    for L, H in ((6., 6.), (5., 9.)):
        o = np.array(box_energies(L, H, 6, dl, 3e-4, 2.0)); co = np.linalg.lstsq(A, o, rcond=None)[0]; ex.append(co[0]); rs.append(abs(A @ co - o).max())
        print('   TEST box %gx%g: quotient %.5f at K=%.3g, %.5f at K=%.3g, fit in delta^(1/3): limit %.4f, largest residual %.0e with 7 points and 4 coefficients   (%.0f s)' % (L, H, o[0], dl[0]**-4, o[-1], dl[-1]**-4, ex[-1], rs[-1], time.time() - t0), flush=True)
    okb = okt1 and all(abs(x - xt) < 6e-4 for x in ex) and max(rs) < 1e-4
'''+v[j:]
a=v.index("'What is tested here for the limit"); b=v.index("    claim(2, a2")
v=v[:a]+"""'Tested here for the limit theorem: its algebraic identities and scalings hold exactly, and in floating point the box quotients extrapolate to %.4f and %.4f, '
          'close to the value %.4f from the quarter-plane problem alone. The limit and its independence of the box are proved in proof.md, sections 1 to 8, not by this program.' % (ex[0], ex[1], xt))
"""+v[b:]
open('verify.py','w').write(v)
E
grep -n "print('dof\|Lg\.\|oned(" verify.py | head; (OMP_NUM_THREADS=1 timeout 580 python3 -I verify.py > check_output.txt 2>&1; echo exit $?) & sleep 110; tail -n 5 check_output.txt | cut -c1-260; for f in ../runs/b_*.log; do echo $f; grep -E "0.003125|fit" $f | cut -c1-110|head -5; done

description:
Rebuild the checker's floating-point test and run it

timeout:
120000
````

### TOOL RESULT  2026-12-30T01:21:43

````
294:def oned(br,p,q):
309:    X,gx,wx,Ax,Dx,d0=oned(bx,p,p+4); Y,gy,wy,Ay,Dy,_=oned(by,p,p+4)
368:    X,gx,wx,Ax,Dx,_=oned(bx,p,p+4); Y,gy,wy,Ay,Dy,_=oned(by,p,p+4); nx,ny=len(X),len(Y)
exit 0
[1]+  Done                    ( OMP_NUM_THREADS=1 timeout 580 python3 -I verify.py > check_output.txt 2>&1; echo exit $? )
NEGATIVE CONTROL: identity with the wrong sign of u v (p^2-q^2) is rejected: ok
NEGATIVE CONTROL: spoiled layer does not give the enclosure of claim 2: ok
NEGATIVE CONTROL: tail bound at height 4 exceeds the bound claimed at height 6: ok
NEGATIVE CONTROL: box pair with a 10 percent error in u-v does not certify 0.0489: ok
ALL CLAIMS PASS (66 s)
../runs/b_5_9_7_1e-5.log
delta=0.003125 K=1.05e+10 it=4 N=-1.760652e-09 ratio=-0.017598 minw=0.0e+00
fit through the last 4 points: limit 0.05130, slope -0.4725, largest residual 7.6e-17
fit through the last 5 points: limit 0.05131, slope -0.4726, largest residual 2.3e-08
fit through the last 6 points: limit 0.05132, slope -0.4727, largest residual 1.3e-07
fit through the last 7 points: limit 0.05135, slope -0.4730, largest residual 3.6e-07
../runs/b_5_9_9_1e-5.log
../runs/b_6_6_7_1e-4.log
delta=0.003125 K=1.05e+10 it=4 N=8.941439e-10 ratio=0.008743 minw=0.0e+00
fit through the last 4 points: limit 0.05131, slope -0.2924, largest residual 4.0e-17
fit through the last 5 points: limit 0.05132, slope -0.2925, largest residual 3.2e-08
fit through the last 6 points: limit 0.05133, slope -0.2926, largest residual 9.2e-08
fit through the last 7 points: limit 0.05135, slope -0.2928, largest residual 2.5e-07
../runs/b_6_6_7_1e-5.log
delta=0.003125 K=1.05e+10 it=4 N=8.937534e-10 ratio=0.008740 minw=0.0e+00
fit through the last 4 points: limit 0.05129, slope -0.2923, largest residual 4.7e-17
fit through the last 5 points: limit 0.05130, slope -0.2924, largest residual 2.5e-08
fit through the last 6 points: limit 0.05131, slope -0.2925, largest residual 9.7e-08
fit through the last 7 points: limit 0.05133, slope -0.2927, largest residual 2.8e-07
../runs/b_6_6_9_1e-5.log
````

## ASSISTANT  2026-12-30T01:21:46

The checks agree now: box 6x6 gives 0.0513, box 5x9 gives 0.0513 and the quarter-plane problem alone gives 0.0513. The checker passes in 66 seconds. Next I am updating the proof and the other files.

### TOOL CALL Bash  2026-12-30T01:22:22

````
command:
cd /WORK/PC-9014260/out; grep TEST check_output.txt | tail -n 3
rm -f runs/box_6_6.log runs/box_5_9.log runs/box_6_6_p9.log runs/box_5_9_p9.log
cp ../runs/b_6_6_7_1e-5.log runs/box_6_6_p7.log; cp ../runs/b_5_9_7_1e-5.log runs/box_5_9_p7.log
for a in "4 9" "6 9" "8 11" "12 9" "16 11" "24 11"; do set -- $a; (OMP_NUM_THREADS=1 timeout 100 python3 -I src/tip_energy.py $PWD/src $1 $2 > runs/tip_$1.tmp) & done; wait $(jobs -p | tail -n 6) 2>/dev/null; sleep 1; for n in 4 6 8 12 16 24; do cat runs/tip_$n.tmp; done > runs/tip.log; rm -f runs/tip_*.tmp; rm -rf src/__pycache__; cat runs/tip.log
python3 -I - <<'E'
s=open('proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
# road map
r("**Conventions.** $\\delta=K^{-1/4}$","""**Road map.** Each step uses only what is listed.

| Step | Statement | Uses |
|---|---|---|
| Lemmas 1, 2 | layer pair, minimality of $J$, slice Hardy constant $\\theta<1$ | (2.1) |
| Lemma 3 | $S$, $a$, $Z$ near the wall and the corners | equation of $S$ |
| Lemma 4 | the quarter-plane energy is well defined | Lemmas 1, 2 |
| Lemma 5 | $E(\\text{base})=E_\\infty-\\delta A+\\delta^2B+\\delta^{8/3}(c_0^{2/3}+c_H^{2/3})(G(T)+o(1))$ | Lemmas 1, 3 |
| Lemma 6 | the residual is $\\alpha^2R_T$ at each end, up to small errors | Lemmas 1, 3 |
| Lemma 7 | the remaining form is coercive uniformly in $K$ | (2.2), Lemmas 2, 3 |
| Lemma 8 | perturbations of bounded support suffice | Lemma 4 |
| Section 8 | upper bound by insertion, lower bound by blow-up | Lemmas 4 to 8 |
| Sections 9 to 11 | $\\Xi\\ge\\inf F_N-\\tau_N\\ge0.0350$ | Lemma 1, (2.1), certificate |

**Conventions.** $\\delta=K^{-1/4}$""")
# scalar minimiser
r("(b) $Q(\\phi)\\ge\\kappa\\|\\phi\\|_{H^1}^2$ on $H^1_0(D)$, and $\\int_D[|\\nabla\\phi|^2+(S^2-1)\\phi^2]\\ge0$ there.","(b) $Q(\\phi)\\ge\\kappa\\|\\phi\\|_{H^1}^2$ on $H^1_0(D)$, and $\\int_D[|\\nabla\\phi|^2+(S^2-1)\\phi^2]\\ge0$ there. For $\\phi\\in H_0^1(D)$, $E(\\phi,0)\\ge E_\\infty+\\frac14\\int_D(\\phi^2-S^2)^2$. So a nonnegative $\\phi\\in H^1_0(D)$ with $E(\\phi,0)\\le E_\\infty$ equals $S$, and $S$ is the only positive solution.")
r("The form $2Q$ exceeds this one by","By density this holds on $H_0^1(D)$. Completing the square,\n$$E(\\phi,0)=\\tfrac12\\int_D[|\\nabla\\phi|^2+(S^2-1)\\phi^2]+\\tfrac14\\int_D(\\phi^2-S^2)^2-\\tfrac14\\int_DS^4\\ge\\tfrac14\\int_D(\\phi^2-S^2)^2-\\tfrac14\\int_DS^4 .$$\nTesting the equation of $S$ with $S$ gives $E_\\infty=-\\frac14\\int_DS^4$, and this proves the inequality. If $\\phi\\ge0$ and $E(\\phi,0)\\le E_\\infty$, then $\\phi^2=S^2$ and $\\phi=S$. If $\\tilde S$ is another positive solution, the inequality with $\\phi=\\tilde S$ and the one with the roles exchanged give $\\tilde S^2=S^2$.\nThe form $2Q$ exceeds the first form by")
r("The scalar energy on $H_0^1$ is minimised exactly by $\\pm S$. Its minimum is negative by the condition on $L,H$, minimisers have a sign, and the positive solution is unique. So $E(u_*,0)=E_\\infty$, $u_*=S$, and the energies converge.","Since $u_*\\ge0$, Lemma 3(b) gives $u_*=S$. So $E(u_*,0)=E_\\infty$ and the energies converge.")
# lemma 4
i=s.index("The estimates for $Y\\ge2$ are those of Lemmas 5"); j=s.index("For $Y<2$, $n_T$ is integrable",i)
s=s[:i]+"""

*Energy for $Y\\ge2$.* Here $\\chi(R)=\\chi(Y)=1$, so $k_T=\\sqrt Y\\,g(t)$, $v_T=\\sqrt Y\\,V(t)$ and $u_T=\\sqrt Y\\,U(t)+e$ with $e=Z^*-\\ell\\sqrt Y$. By (4.1), $|Z^*_X|\\le\\frac\\ell{2\\sqrt R}\\le\\frac\\ell{2\\sqrt Y}$ and $|Z^*_Y|\\le\\ell Y^{-1/2}$. As $X=tY^{-1/2}$, $|e|\\le\\frac{\\ell t}{2Y}$.
(i) $\\partial_Xk_T=Yg'(t)$, $\\partial_Xv_T=YV'(t)$ and $dX=Y^{-1/2}dt$. So
$\\frac{2\\ell}3Y^{3/2}-Y\\sqrt Y\\,U(0)+\\frac12\\int_0^\\infty[(\\partial_Xk_T)^2+(\\partial_Xv_T)^2+YU^2v_T^2]dX=Y^{3/2}(\\frac{2\\ell}3+J(U,V))=0$.
(ii) $\\partial_X^2k_T=Y^{3/2}UV^2=\\sqrt Y\\,U\\,v_T^2$ and $e=0$ at $X=0$. So $\\int_0^\\infty[Z^*_X\\partial_Xk_T+\\sqrt Y\\,U\\,v_T^2e]dX=\\int_0^\\infty\\partial_X(e\\,\\partial_Xk_T)dX=0$.
(iii) What is left of $\\frac12u_T^2v_T^2$ is $\\frac12e^2v_T^2$, and its integral is at most $CY^{-2}\\cdot Y\\cdot Y^{-1/2}=CY^{-3/2}$.
(iv) $\\partial_Yk_T=\\frac{g+tg'}{2\\sqrt Y}$ and $\\partial_Yv_T=\\frac{V+tV'}{2\\sqrt Y}$. So the terms $Z^*_Y\\partial_Yk_T$, $\\frac12(\\partial_Yk_T)^2$, $\\frac12(\\partial_Yv_T)^2$ have integrals at most $CY^{-1}\\cdot Y^{-1/2}$.
This proves $|n_T(Y)|\\le CY^{-3/2}$.

*Residual for $Y\\ge2$.* Let $f(Y)=\\int_0^\\infty[\\varphi_X^2+\\psi_X^2+u_Tv_Tp^2]dX$. For $X<Y^{-1/2}$ we have $u_T\\ge\\sqrt Y\\,g(t)\\ge\\kappa\\sqrt Y$ (since $XY+Z^*\\ge0$) and $v_T\\ge\\kappa\\sqrt Y$, so $u_Tv_T\\ge\\kappa Y$. Averaging $p(0,Y)^2\\le2p(X,Y)^2+2X\\int_0^Xp_X^2$ over $0<X<Y^{-1/2}$ gives $p(0,Y)^2\\le CY^{-1/2}f$. Hence $|\\varphi|+|\\psi|\\le C(Y^{-1/4}+\\sqrt X)f^{1/2}$, and $\\int_0^\\infty\\Gamma(X\\sqrt Y)(|\\varphi|+|\\psi|)dX\\le CY^{-3/4}f^{1/2}$ for a Gaussian weight $\\Gamma$.
Integrate $\\partial_Xk_T\\varphi_X+\\partial_Xv_T\\psi_X$ by parts. The boundary term is $-Y(U'(0)-1+V'(0))\\varphi(0,Y)=Y\\varphi(0,Y)$ and it cancels $-Y\\varphi(0,Y)$. With $\\partial_X^2k_T=\\sqrt YUv_T^2$ and $\\partial_X^2v_T=YU^2v_T$ the rest of the slice, apart from derivatives in $Y$, is
$$-Z^*_X(0,Y)\\varphi(0,Y)+\\int_0^\\infty[e\\,v_T^2\\varphi+(2\\sqrt Y\\,U\\,e+e^2)v_T\\psi]dX .$$
The bound of $e$ shows that the two coefficients in the integral are at most a Gaussian weight in $t$. So the integral is at most $CY^{-3/4}f^{1/2}$. The first term is at most $CY^{-1/2}Y^{-1/4}f^{1/2}$. By (iv) the $Y$ derivatives contribute at most $CY^{-3/4}(\\|\\varphi_Y\\|_{L^2(dX)}+\\|\\psi_Y\\|_{L^2(dX)})$. The Cauchy-Schwarz inequality in $Y$ bounds the part of $R_T$ with $Y>M$ by $C(\\int_M^\\infty Y^{-3/2}dY)^{1/2}\\|\\xi\\|_T\\le CM^{-1/4}\\|\\xi\\|_T$.

*The part $Y<2$.* """+s[j:]
r("which is at most $C\\|\\xi\\|_T$ by the Poincaré inequality in $Y$ and by (3.1). ∎","which is at most $C\\|\\xi\\|_T$ by the Poincaré inequality in $Y$ and by (3.1). Together with the case $M=2$ above this gives $|R_T(\\xi)|\\le C\\|\\xi\\|_T$. ∎")
# remarks
i=s.index("**Size of $\\Xi$ (floating point"); j=s.index("**What was used.**")
s=s[:i]+"""**Size of $\\Xi$ (floating point, not proved).** Two computations that share no input except $\\ell$ and the element routine agree.
- *The quarter plane alone.* Spectral element values of $\\inf F_N$ for $N=4,6,8,12,16,24$ are $0.048448$, $0.049429$, $0.049830$, $0.050196$, $0.050376$, $0.050565$. A fit in $1,N^{-1/2},N^{-2}$ gives the limit $0.0513$.
- *Box energies.* The quotient of the theorem was computed in the boxes $6\\times6$ and $5\\times9$ for eleven values of $K$ from $10^4$ to $10^{10}$. A fit in $1,\\delta^{1/3},\\delta,\\delta^{4/3}$ through the last seven values gives $0.0513$ and $0.0514$, with largest residual $4\\cdot10^{-7}$. Through the last four to six values both boxes give $0.0513$.

The powers in the fits are heuristic. The approach is slow, because the first correction is of relative order $\\delta^{1/3}=K^{-1/12}$. In the box $5\\times9$ the quotient is still negative at $K=10^{10}$. This does not contradict the theorem. We prove no upper bound for $\\Xi$ close to $0.0513$.

**Why a computed critical point is the right object.** The box runs solve the Euler-Lagrange equations on the upper half of the box, with a Neumann condition at $y=H/2$. *If an exact critical pair of $E$ in the class of the question satisfies $u>v>0$ in $D$, it is a minimiser.* Indeed, with $\\varrho=u^2+v^2$, the functions $z=u+v>0$ and $y=u-v>0$ solve
$$-\\Delta z+(\\varrho-1+(K-1)uv)z=0,\\qquad-\\Delta y+(\\varrho-1-(K-1)uv)y=0 ,$$
$z_x=0$ on $x=0$ (this is the natural condition for equal traces) and $y=0$ on $x=0$. For smooth $p$ that vanish near the three exterior sides and smooth $q$ of compact support in $D$, integration by parts gives
$\\int[|\\nabla p|^2+(\\varrho-1+(K-1)uv)p^2]=\\int z^2|\\nabla(p/z)|^2$ and $\\int[|\\nabla q|^2+(\\varrho-1-(K-1)uv)q^2]=\\int y^2|\\nabla(q/y)|^2$. By density both forms are nonnegative, and (2.2) gives $E(u+\\varphi,v+\\psi)\\ge E(u,v)$. A critical pair on the half box reflects to one on $D$. So restricting to the half box loses nothing if the pair is ordered. The discrete pairs are ordered at all quadrature independent nodes tested. This supports the computation. It is not a certificate for the discrete energies.

"""+s[j:]
r("The discrete pairs are ordered at all quadrature independent nodes tested.","The computed pairs satisfy $u\\ge v$ at all nodes.")
r("Existence, positivity and uniqueness of $S$ and of the layer pair are part of the question.","Existence of $S$ and of the layer pair, and uniqueness of the layer pair, are part of the question. Uniqueness of $S$ is proved in Lemma 3(b).")
open('proof.md','w').write(s)
E
grep -c ';' proof.md; grep -n "0\.052" *.md summary.json | cut -c1-160

description:
Update run logs and revise the proof for all reviewer points

timeout:
120000
````

### TOOL RESULT  2026-12-30T01:22:48

````
TEST tip problem: inf F_N at N=4,6,8,12,16: 0.048448 0.049429 0.049830 0.050197 0.050378, fit in N^(-1/2), N^(-2): limit 0.0512, largest residual 4e-06   (21 s)
   TEST box 6x6: quotient -0.05290 at K=1.6e+05, -0.00216 at K=6.55e+08, fit in delta^(1/3): limit 0.0515, largest residual 1e-06 with 7 points and 4 coefficients   (44 s)
   TEST box 5x9: quotient -0.11959 at K=1.6e+05, -0.03535 at K=6.55e+08, fit in delta^(1/3): limit 0.0516, largest residual 2e-06 with 7 points and 4 coefficients   (66 s)
N=4 degree=9 inf F_N ~ 0.048447521 (newton 3, nodes 4015)
N=6 degree=9 inf F_N ~ 0.049429161 (newton 4, nodes 5248)
N=8 degree=11 inf F_N ~ 0.049830091 (newton 4, nodes 8658)
N=12 degree=9 inf F_N ~ 0.050196310 (newton 4, nodes 7300)
N=16 degree=11 inf F_N ~ 0.050376295 (newton 5, nodes 13300)
N=24 degree=11 inf F_N ~ 0.050565277 (newton 5, nodes 15984)
0
README.md:30:The exact value of $\Xi$, and a proved upper bound near the numerical value. Floating-point energies in the boxes $6\times6$ and $5\times9$ extrapo
log.md:9:- 2026-12-30 00:47 UTC. Box certificate tested in floating point (lower bound about 0.03). Independent box energies in two boxes extrapolate near 0.052
summary.json:7: "result": "For every fixed rectangle with $(\\pi/L)^2+(\\pi/H)^2<1$ the quotient in the question converges as $K\\to\\infty$ to one number $\\Xi$
summary.json:22:  "Stays open: the exact value of Xi, a proved upper bound near 0.052, a convergence rate, and uniformity in L and H.",
````

### TOOL CALL Bash  2026-12-30T01:23:14

````
command:
cd /WORK/PC-9014260/out; NOW=$(date -u '+%Y-%m-%d %H:%M UTC'); python3 -I - "$NOW" <<'E'
import json,sys
now=sys.argv[1]
s=open('README.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r("The program tests the algebraic identities and scalings exactly, and tests two boxes in floating point.","The program does not prove this claim. It checks the algebraic identities and scalings exactly, and it tests in floating point that the quotients in two boxes extrapolate to the value obtained from the quarter-plane problem alone.")
r("about 40 seconds on one core","about 70 seconds on one core")
r("`src/box_energy.py` computes box energies. Its logs are in `runs/`.","`src/box_energy.py` computes box energies and `src/tip_energy.py` the quarter-plane functional for larger $N$. Their logs are in `runs/`.")
i=s.index("The exact value of $\\Xi$, and a proved")
s=s[:i]+"""The exact value of $\\Xi$, a proved upper bound near the numerical value, a convergence rate, and uniformity in $L,H$.

**Numerical value (not proved).** $\\Xi\\approx0.0513$. The quarter-plane problem alone gives $0.0513$. The energies $E_K$ in the boxes $6\\times6$ and $5\\times9$ extrapolate to $0.0513$ and $0.0513$ to $0.0514$. The convergence is slow. In the $5\\times9$ box the quotient is still negative at $K=10^{10}$. An earlier version of this folder gave about $0.052$, which came from a mesh that was too coarse at the corners.
"""
open('README.md','w').write(s)
d=json.load(open('summary.json'))
a="In floating point $\\Xi$ is about 0.052, which is not proved."; assert a in d["result"]
d["result"]=d["result"].replace(a,"In floating point $\\Xi$ is about 0.0513, which is not proved.")
d["checker_note"]="verify.py checks the positivity certificate with exact rational polynomials and interval arithmetic, and the algebraic identities symbolically, with four negative controls. Existence and universality rest on the written proof. In floating point, energies in two boxes extrapolate to the value computed from the quarter-plane problem alone."
d["notes"]=[n.replace("near 0.052","near the numerical value 0.0513") for n in d["notes"]]
d["notes"]=["The convergence is slow. In the 5x9 box the quotient is still negative at K = 10^10, so numerical support comes from fits in powers of K^(-1/12)." if n.startswith("The convergence is slow") else n for n in d["notes"]]
d["notes"].append("The problem is a pending proposal. That it is open is stated by the proposers only.")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
open('sources.md','w').write("""# Sources opened
- Zhang and Cui, note on condensate wall endpoints, https://github.com/DelicateNorman/condensate-wall-endpoints/tree/6050b7d1668225216cba861b648a1ebf95595945 . Read sections 1 to 12 and 14 to 16. Took the known expansion, the exact expansion about S and the upper bound at the scale K^(-2/3). Repository checked again on 2026-12-30, still one commit.
- arXiv 2110.00422, https://arxiv.org/abs/2110.00422 . Read Theorem 4 and its proof. An ordered critical pair on the half line is a global minimiser for its boundary value. The algebraic identity used here is already in that proof.
- arXiv 1204.1038, https://arxiv.org/abs/1204.1038 . Read the abstract, the uniqueness statement for the one-dimensional profile and the lines on stable solutions and minimisers.
- arXiv 2201.04871, https://arxiv.org/abs/2201.04871 . Read the abstract and section VII. Line tension at a hard wall in an interface displacement model. A different question.
- arXiv 2201.07860, https://arxiv.org/abs/2201.07860 . Read Theorem 1.1, Remarks 1.1 to 1.4 and the text after them. The case of an interface that meets the boundary is left out.
- arXiv 1505.07234, https://arxiv.org/abs/1505.07234 . Read the abstract, Theorem 1.8 and the tension asymptotics after it. Strong segregation limit.
- arXiv 1509.08328, https://arxiv.org/abs/1509.08328 . Read Corollary 1.1. Expansion of the planar tension.
- arXiv 2506.05299, https://arxiv.org/abs/2506.05299 . Abstract and headings only. Linear inner problem.
- arXiv 1312.1380, https://arxiv.org/abs/1312.1380 . Abstract only. Half-space Liouville theorems.
- arXiv 2610.01410, https://arxiv.org/abs/2610.01410 . Abstract only. Ginzburg-Landau energy with corners.

Uniqueness of the positive solution S and the minimality of S for the scalar energy are proved in proof.md, Lemma 3(b), so no source is cited for them.
""")
L=open('log.md').read().splitlines(); out=["# Log","","Times are UTC. The entries before 01:15 were written in batches at the end of a work step, so several shared one time stamp. They are now given as the interval of the step, or as the time of the file they produced.",""]
for l in L[1:]:
    if not l.strip(): continue
    if '00:04 UTC' in l: l=l.replace('2026-12-30 00:04 UTC','2026-12-29 23:59 to 2026-12-30 00:04')
    elif '01:01 UTC' in l:
        t={'Wrote the exact and':'2026-12-30 00:47 to 00:59','First version of the box':'2026-12-30 00:47 to 00:59','Unweighted':'2026-12-30, before 00:47 (certificate file)','Wrote the full proof':'2026-12-30, until 00:59 (proof file)','Repeated the search':'2026-12-30 00:59 to 01:01'}
        for k,v in t.items():
            if k in l: l=l.replace('2026-12-30 01:01 UTC',v)
    elif 'extrapolate near 0.052' in l: l=l.replace('extrapolate near 0.052.','extrapolate near 0.052 (this value was too high, see the entries after 01:15).')
    out.append(l)
out+=["- 2026-12-30 01:15 UTC. Started the revision after an independent report. The report found no fatal problem and listed seven points.",
"- 2026-12-30, 01:15 to "+now[11:]+". Computed the quarter-plane functional for N up to 24 as a second route to the constant. It gave 0.0513, not 0.052.",
"- 2026-12-30, 01:15 to "+now[11:]+". Traced the difference to the linear response B, which was wrong by 1.9e-6 because the mesh did not resolve the square root of Z at the corner. With a graded mesh both boxes give 0.0513. Replaced the old run logs.",
"- "+now+". Proof: wrote out the estimates of Lemma 4, proved the uniqueness and minimality of S in Lemma 3(b), added a road map and the statement on ordered critical pairs. Merged double entries in the source list. Corrected the time stamps of this log.",
"- "+now+". Checked the proposal thread, the public issue search and the proposer's repository again. No answer to the question found."]
open('log.md','w').write('\n'.join(out)+'\n')
E
cat log.md | cut -c1-170; (OMP_NUM_THREADS=1 timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E "CLAIM|CONTROL|ALL" check_output.txt | cut -c1-330)

description:
Update README, result, sources and log, then rerun the checker

timeout:
200000
````

### TOOL CALL Bash  2026-12-30T01:23:16

````
command:
cd /WORK/PC-9014260/out; grep -n ';' README.md log.md sources.md summary.json proof.md check_output.txt | head; grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' . | head; sed -n '/^\*\*Lemma 4/,/^\*\*Scaling/p' proof.md | cut -c1-220 | head -50; for f in ../runs/b_*_9_1e-5.log; do echo $f; grep fit $f | head -4; done; ls -R . | head -30; du -sh .; ps -o pid,etime,args -u $USER | grep "box_energy" | grep -v grep

description:
Hygiene checks and reading of the revised lemma
````

### TOOL RESULT  2026-12-30T01:24:20

````
# Log

Times are UTC. The entries before 01:15 were written in batches at the end of a work step, so several shared one time stamp. They are now given as the interval of the ste

- 2026-12-29 23:59 to 2026-12-30 00:04. Read the problem entry, the proposal thread and the public issue search. No earlier answer found.
- 2026-12-29 23:59 to 2026-12-30 00:04. Read parts of the proposer's note. It gives a two-sided error o(K^(-1/2)) and only an upper bound at the scale K^(-2/3).
- 2026-12-29 23:59 to 2026-12-30 00:04. Reduced the endpoint constant to a renormalised quarter-plane problem on paper. Estimates are not written yet.
- 2026-12-29 23:59 to 2026-12-30 00:04. First numerical run. The tail integral was wrong because of discretisation noise at large height. Discarded that column.
- 2026-12-29 23:59 to 2026-12-30 00:04. Second run. The relaxed lower bound for the constant is about 0.036 at cut height 4 (floating point, not certified).
- 2026-12-29 23:59 to 2026-12-30 00:04. Verified symbolically an exact identity that makes a critical pair with u > v a global minimiser of the local problem.
- 2026-12-30 00:35 UTC. Prior-work search finished. No earlier source for the endpoint limit was found. The minimality identity is already in arXiv 2110.00422, Theorem 4,
- 2026-12-30 00:47 UTC. Box certificate tested in floating point (lower bound about 0.03). Independent box energies in two boxes extrapolate near 0.052 (this value was to
- 2026-12-30 00:47 to 00:59. Wrote the exact and interval checker. Certified the layer intercept, the box functional for N = 4 and N = 6, and the lower bound 0.0350.
- 2026-12-30 00:47 to 00:59. First version of the box check lost all digits for N = 6, because the interval for the intercept was multiplied into each moment. Factored it
- 2026-12-30, before 00:47 (certificate file). Unweighted residual norms did not converge, because u - v has a weak corner singularity. Replaced them by a Hardy weight an
- 2026-12-30, until 00:59 (proof file). Wrote the full proof of existence, universality and sign. Reviewed the edge cases and the direction of every bound.
- 2026-12-30 00:59 to 01:01. Repeated the search (public issues, the proposer's repository, citing papers, web, theses, personal pages). No answer to the question found.
- 2026-12-30 01:15 UTC. Started the revision after an independent report. The report found no fatal problem and listed seven points.
- 2026-12-30, 01:15 to 01:23 UTC. Computed the quarter-plane functional for N up to 24 as a second route to the constant. It gave 0.0513, not 0.052.
- 2026-12-30, 01:15 to 01:23 UTC. Traced the difference to the linear response B, which was wrong by 1.9e-6 because the mesh did not resolve the square root of Z at the c
- 2026-12-30 01:23 UTC. Proof: wrote out the estimates of Lemma 4, proved the uniqueness and minimality of S in Lemma 3(b), added a road map and the statement on ordered 
- 2026-12-30 01:23 UTC. Checked the proposal thread, the public issue search and the proposer's repository again. No answer to the question found.
exit 0
CLAIM 1: PASS  Tested here for the limit theorem: its algebraic identities and scalings hold exactly, and in floating point the box quotients extrapolate to 0.0515 and 0.0516, close to the value 0.0512 from the quarter-plane problem alone. The limit and its independence of the box are proved in proof.md, sections 1 to 8, not by 
CLAIM 2: PASS  0.64844062769985 <= l <= 0.64844062770006 (exact trial pair, residual bound of proof.md section 10).
CLAIM 3: PASS  The bound for the slices above height 6, integrated in interval arithmetic, is at least -0.013928. The slice inequality itself is proved in proof.md section 9 and only tested here in floating point.
CLAIM 4: PASS  inf F_6 lies in [0.0489, 0.04943] and inf F_4 in [0.0478, 0.04845] (exact polynomials, interval boundary integrals, residual bound of proof.md section 11).
CLAIM 5: PASS  Xi >= 0.035005, so Xi >= 0.0350 > 0. Interval evaluation from claims 2 to 4. The inequality X
[... 446 more characters cut ...]
````

### TOOL RESULT  2026-12-30T01:24:20

````
**Lemma 4.** $|n_T(Y)|\le CY^{-3/2}$ for $Y\ge2$, so $G(T)$ is finite. For $\xi\in\mathcal X$, $|R_T(\xi)|\le C\|\xi\|_T$ and $|R_T(\xi)-R_T^{<M}(\xi)|\le CM^{-1/4}\|\xi\|_T$ for $M\ge2$. $\mathcal B_T$ is a continuous q

*Proof.* The last claim follows from (4.2), Lemma 2 on each line $Y=$ const (put $t=X\sqrt Y$, which gives $\int Y\,UV\,q^2dX\le\theta\int q_X^2dX$). 

*Energy for $Y\ge2$.* Here $\chi(R)=\chi(Y)=1$, so $k_T=\sqrt Y\,g(t)$, $v_T=\sqrt Y\,V(t)$ and $u_T=\sqrt Y\,U(t)+e$ with $e=Z^*-\ell\sqrt Y$. By (4.1), $|Z^*_X|\le\frac\ell{2\sqrt R}\le\frac\ell{2\sqrt Y}$ and $|Z^*_Y|
(i) $\partial_Xk_T=Yg'(t)$, $\partial_Xv_T=YV'(t)$ and $dX=Y^{-1/2}dt$. So
$\frac{2\ell}3Y^{3/2}-Y\sqrt Y\,U(0)+\frac12\int_0^\infty[(\partial_Xk_T)^2+(\partial_Xv_T)^2+YU^2v_T^2]dX=Y^{3/2}(\frac{2\ell}3+J(U,V))=0$.
(ii) $\partial_X^2k_T=Y^{3/2}UV^2=\sqrt Y\,U\,v_T^2$ and $e=0$ at $X=0$. So $\int_0^\infty[Z^*_X\partial_Xk_T+\sqrt Y\,U\,v_T^2e]dX=\int_0^\infty\partial_X(e\,\partial_Xk_T)dX=0$.
(iii) What is left of $\frac12u_T^2v_T^2$ is $\frac12e^2v_T^2$, and its integral is at most $CY^{-2}\cdot Y\cdot Y^{-1/2}=CY^{-3/2}$.
(iv) $\partial_Yk_T=\frac{g+tg'}{2\sqrt Y}$ and $\partial_Yv_T=\frac{V+tV'}{2\sqrt Y}$. So the terms $Z^*_Y\partial_Yk_T$, $\frac12(\partial_Yk_T)^2$, $\frac12(\partial_Yv_T)^2$ have integrals at most $CY^{-1}\cdot Y^{-1
This proves $|n_T(Y)|\le CY^{-3/2}$.

*Residual for $Y\ge2$.* Let $f(Y)=\int_0^\infty[\varphi_X^2+\psi_X^2+u_Tv_Tp^2]dX$. For $X<Y^{-1/2}$ we have $u_T\ge\sqrt Y\,g(t)\ge\kappa\sqrt Y$ (since $XY+Z^*\ge0$) and $v_T\ge\kappa\sqrt Y$, so $u_Tv_T\ge\kappa Y$. A
Integrate $\partial_Xk_T\varphi_X+\partial_Xv_T\psi_X$ by parts. The boundary term is $-Y(U'(0)-1+V'(0))\varphi(0,Y)=Y\varphi(0,Y)$ and it cancels $-Y\varphi(0,Y)$. With $\partial_X^2k_T=\sqrt YUv_T^2$ and $\partial_X^2v
$$-Z^*_X(0,Y)\varphi(0,Y)+\int_0^\infty[e\,v_T^2\varphi+(2\sqrt Y\,U\,e+e^2)v_T\psi]dX .$$
The bound of $e$ shows that the two coefficients in the integral are at most a Gaussian weight in $t$. So the integral is at most $CY^{-3/4}f^{1/2}$. The first term is at most $CY^{-1/2}Y^{-1/4}f^{1/2}$. By (iv) the $Y$ 

*The part $Y<2$.* For $Y<2$, $n_T$ is integrable, because $k_T$ and $v_T$ are the sum of a function supported in $R\le2$ with gradient $O(R^{-1/2})$ and of functions that are smooth and Gaussian in $X$ uniformly for $1\l
$C\|\nabla\xi\|_{L^2}+C\|\xi\|_{L^2(\{Y<2\})}+C\int_0^2Y^{-1/2}|\varphi(0,Y)|dY$, which is at most $C\|\xi\|_T$ by the Poincaré inequality in $Y$ and by (3.1). Together with the case $M=2$ above this gives $|R_T(\xi)|\l

**Scaling.** Put
../runs/b_5_9_9_1e-5.log
../runs/b_6_6_9_1e-5.log
.:
README.md
certificate.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
box_5_9_p7.log
box_6_6_p7.log
tip.log

./src:
box_energy.py
explore.py
make_certificate.py
tip_energy.py
168K	.
 322351       07:55 timeout 1200 python3 -I out/src/box_energy.py 6 6 9 1e-5
 322353       07:55 timeout 1200 python3 -I out/src/box_energy.py 5 9 9 1e-5
 322357       07:54 python3 -I out/src/box_energy.py 6 6 9 1e-5
 322359       07:54 python3 -I out/src/box_energy.py 5 9 9 1e-5
````

### TOOL CALL Bash  2026-12-30T01:24:26

````
command:
cd /WORK/PC-9014260; for f in 6_6 5_9; do tail -n 1 runs/b_${f}_9_1e-5.log; d=$(tail -n 1 runs/b_${f}_9_1e-5.log | grep -o 'delta=[0-9.]*'); grep "$d " out/runs/box_${f}_p7.log; done; kill 322351 322353 322357 322359; echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Reran the checker after the revision. All claims pass. Stopped two extra box runs at degree 9 before their end. Their finished values were compared with degree 7." >> out/log.md; echo "REVISION done: Xi~0.0513 (not .052, B mesh error), Lemma 4 written out, S uniqueness proved, tip test added. [setup value]" >> notes.md; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']))"

description:
Compare degree 9 with degree 7, stop my extra runs, finalise log
````

### TOOL RESULT  2026-12-30T01:24:26

````
delta=0.00875 K=1.71e+08 it=4 N=-1.338113e-08 ratio=-0.008401 minw=0.0e+00
delta=0.00875 K=1.71e+08 it=4 N=-1.338111e-08 ratio=-0.008401 minw=0.0e+00
delta=0.0125 K=4.1e+07 it=4 N=-2.322939e-07 ratio=-0.057590 minw=0.0e+00
delta=0.0125 K=4.1e+07 it=4 N=-2.322937e-07 ratio=-0.057590 minw=0.0e+00
[setup value] full solution 104
````

## ASSISTANT  2026-12-30T01:24:29

Done.
