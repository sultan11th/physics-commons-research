# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91204. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T18:03:34 to 2026-12-27T18:38:48.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T18:03:34

[Instruction text removed. It starts the work on PC-91204 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T18:03:37

````
command:
cd /WORK/PC-9010765; date -u; ls -la . input out 2>/dev/null; wc *.md; head -c 7000 notes_plan.md; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-27T18:03:37

````
Sun Dec 27 18:03:37 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 18:03 .
drwxrwxr-x 913 user user 36864 Dec 27 18:01 ..
-rw-rw-r--   1 user user  5826 Dec 27 17:53 notes_statement.md
-rw-rw-r--   1 user user  9404 Dec 27 17:57 code_search.md
drwxrwxr-x   6 user user  4096 Dec 27 17:59 dl
drwxrwxr-x   2 user user  4096 Dec 27 17:43 input
drwxrwxr-x   2 user user  4096 Dec 27 17:53 out
-rw-rw-r--   1 user user  4361 Dec 27 17:53 notes_plan.md
-rw-rw-r--   1 user user  5308 Dec 27 18:03 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 17:52 runs
drwxrwxr-x   2 user user  4096 Dec 27 17:52 work

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 17:43 .
drwxrwxr-x 7 user user 4096 Dec 27 18:03 ..
-rw-rw-r-- 1 user user    2 Dec 27 17:43 accepted_results.json
-rw-rw-r-- 1 user user 6489 Dec 27 17:43 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 17:43 proposal_comments.md
-rw-rw-r-- 1 user user 6110 Dec 27 17:43 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 17:43 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 17:43 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 17:53 .
drwxrwxr-x 7 user user 4096 Dec 27 18:03 ..
-rw-rw-r-- 1 user user 1348 Dec 27 18:03 log.md
-rw-rw-r-- 1 user user 1861 Dec 27 18:03 sources.md
   65   913  5826 notes_statement.md
   67   248  9404 code_search.md
   56   728  4361 notes_plan.md
   32   810  5308 notes_literature.md
  365  4852 37998 total
[setup line removed]

## Main target
Theorem (answer YES). The limiting problem has exactly one global minimizing pair (f_*, b_*). f_* is continuous and positive, equals 1 on [0,t_*]
and is strictly decreasing on [t_*,1], with t_* near 0.70490. Hence every feasible sequence with R -> infinity and alpha = a_R + o(1/R) has f_R -> f_* in L^2(0,1).
By-products to certify: enclosures of d_* (0.2491446), b_* (0.372706), t_*, f_*(1) (0.159603).

## What counts as settled
1. A checked proof of the reduction (every leading optimal sequence converges along subsequences to a global minimizer of the reduced problem, and all
   minimizers solve the stationary system). 2. A rigorous (outward rounded) exclusion of the whole a priori parameter box except a small cube.
3. A rigorous injectivity proof in that cube. 4. The shape on the cube. Existence of a minimizer is by compactness, so no root-existence test is needed.

## Routes
A (chosen). Three-parameter shooting plus interval exclusion.
 1. Reduction to minimizers of 135 A B(d) <= D^2: proposer's note, sections 4-12. I followed the estimates and found no gap. Must be rewritten and rechecked. Routine.
 2. Minimizers are trajectories of a Lipschitz initial value problem fixed by (z0,P0,b). Known (note sections 8-9), routine to reprove.
 3. A priori box z0 in [0.25,0.9195], P0/z0 in [0,1/2], b in [0.1443,3.03]. Routine (derived here, see brief).
 4. Interval branch and bound excludes the box outside a cube of radius 0.005. Prototype done, needs directed rounding. Routine.
 5. Injectivity in the cube from the interval variational equation. Prototype done (norm 0.911 < 1), needs directed rounding. Routine.
 6. Shape: S<0 before a unique exit, then (b^2t^2+z^2)' > 0 and P' < 0 force S'>0 and f'<0. Prototype margin 0.156. Routine.
B. Analytic uniqueness by a hidden convexity (log f or f^2 as variable). Open. The -lambda*D term has the wrong sign in log f, and the V^2 term is bad i
[... 2371 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:03:37

````
command:
cd /WORK/PC-9010765; python3 -I /TOOLS/list_issues.py PC-9010765 | head -40
````

### TOOL RESULT  2026-12-27T18:03:38

````
0 issue(s) name PC-9010765
````

### TOOL CALL Bash  2026-12-27T18:03:40

````
command:
cd /WORK/PC-9010765; cat notes_statement.md notes_literature.md; cat input/problem.json; cat input/proposal_comments.md
````

### TOOL RESULT  2026-12-27T18:03:40

````
# Brief: PC-9010765, universal main field with least reverse bending

## Exact statement (copied from input/problem.json, field "statement")
R>=1, measurable signed k on [0,1], |k|<=R, int k=1. k_pm=max(+-k,0), alpha=int k_-, T(s)=int_0^s k, W(s)=int_s^1 r k dr. Choose b_0>c>0.
Feasible: F=(3 sqrt15/2) * int |k|^3 [b_0 T^2+(W+b_0 c)^2/b_0] / int k^2 <= 1. a_R = inf alpha over feasible choices (infinite if empty).
s_R(t)=inf{s: int_0^s k_+ >= (1+alpha)t}, f_R(t)=k_+(s_R(t))/R up to null sets.
QUESTION: "Is there a single continuous positive function f_* on [0,1], equal to one on [0,t_*] and strictly decreasing on [t_*,1] for some 0<t_*<1,
such that every feasible sequence with R->infinity and alpha=a_R+o(1/R) has f_R->f_* in L^2(0,1)?"
Success = full proof of YES (expected), or two distinct optimal plots / a minimizer of another shape.

## Reduced problem (note dl/note/proof.md, sections 4-12, line numbers 68-264)
lam=2/(3 sqrt15). K(t,r)=1-max(t,r). V=K(1/f), 0<f<=1. z=V-d.
D=int f, A=int t^2 f^2, B(d)=int f^2 (V-d)^2. J=bA+B(d)/b-lam D. d_* = least d in [0,1/4] with J<=0 possible, i.e. 135 A B(d) <= D^2.
(The note also allows an extra measure nu in V and shows it vanishes at a minimizer.)
Recovery: positive part first, gap, weak reverse field at the far end. Lower bound: extraction plus weak lower semicontinuity.
Equality forces strong L^2 convergence. So the question is equivalent to: one minimizing pair (f,b) with the stated shape.

## Stationary system (note eqs. (6),(7))
z''=-1/f, z'(0)=0, z(1)=-d.   P''=-f^2 z, P'(0)=0, P(1)=0.   bA=B/b=lam D/2.
f = min(1, unique positive root of 2(b^2t^2+z^2) f^3 - lam b f^2 - 2P = 0).
Switch: S=2(b^2t^2+z^2)-lam b-2P, f=1 iff S<=0. On an initial capped interval S=S(0)+(2b^2-z0)t^2+5t^4/12.
Every minimizer is the trajectory of (z0,P0,b). Residuals: r1=P(1), r2=bA-lam D/2, r3=B/b-lam D/2. Three equations, three unknowns.
The root map is Lipschitz: F_f = f(6af-2 lam b) >= lam b f on the free part, since 2af>=lam b (a=b^2t^2+z^2).

## A priori box (derived here from note section 6, numbers from work/bounds.py on a grid, needs a rigorous line)
- 4/9 <= M D <= (pi/sqrt135)(1+d sqrt(D)/(1/3-dD)), M=V(0), 0.130<d<=0.2492. Gives D>=0.3804, M<=1.1687, z0=M-d in [0.25,0.9195].
- 0<=P0<=z0/2, since P0=int (1-r) f^2 z and z<=z0. Use q=P0/z0 in [0,1/2].
- b>=sqrt3/12=0.14434 (sqrt B>=1/12, A<=1/3). b=lam D/(2A)<=3.03 using min A at given D: s=1-sqrt(1-D), A>=(4/3)s^3-s^4.
- d<=0.2492 rests on the exact 80-bin witness of the note (check.py there, not rerun here). Produce our own rational witness.

## Root (float, work/jac.py and work/bounds.py)
z0=0.26693926, q=0.34958235, b=0.37270626, d=0.24914461, D=0.897329, t_*=0.70490, z(t_*)=0.018497, f(1)=0.159603, S(0)=-0.10828.
J in (z0,q,b), rows r1,r2,r3: [-.1338,.2760,-.0034],[.0039,.2261,.1130],[.6463,-.0390,-.1844], condition number 6.4.

## Proof plan
1. Rewrite and check the reduction in full (do not just cite the note).
2. Exclusion: branch and bound over the box. Prune with P<0 before t=1, z<-0.2492 (also by the look-ahead z+w v-v^2/2), P(1)>0 look-ahead,
   bA or B/b above (lam/2)(D(t)+1-t), end tests, -z(1)<0.13. Root intervals: f falls with z^2, rises with P, quasi-concave in b,
   so its minimum over b is at an endpoint, and an interior maximum has b=lam/(4t^2 f).
3. Cube of radius 0.005 about the root in (z0,q,b): interval variational equation, partials of f multiplied by [0,1] where the switch is undecided.
   The mean value theorem for Lipschitz maps (convex hull of generalized Jacobians) gives injectivity when the hull norm of J0^-1 J - I is below 1.
4. At most one trajectory remains, a minimizer exists, so it is unique.
5. Shape: S<0 until the first exit (in [0.694,0.716] over the cube). After it (b^2t^2+z^2)'>0 (at least 0.156 over the cube) and P'<0 for t>0
   (note section 8), so S'>0 and f'<0. Endpoint: f(1)=lam/(2(b+d^2/b)) in (0,1).

## What was run (all in work/, logs in runs/)
- scan.cpp, multi.py, direct2.py: float evidence. direc
[... 14458 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:03:41

````
command:
cd /WORK/PC-9010765; cat input/proposal_issue.md; ls -la work runs dl dl/*; cat out/log.md out/sources.md; head -c 2500 code_search.md; nproc; python3 -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version)"; which gcc g++ clang
````

### TOOL RESULT  2026-12-27T18:03:41

````
Exit code 1
# [Newly posed problem] Does minimizing reverse bending to reach the uniform TME select a universal main field?

### Origin

Newly posed from my own research

### Field

Accelerator physics — storage rings, radiation integrals and low-emittance optics.

### Statement

Use the ideal symmetric half-cell drift model [1]. Normalize half length and net half-bend angle to one. For $R\ge1$ take any measurable signed curvature $k$ on $[0,1]$ with $|k|\le R$ and $\int k=1$. Write $k_\pm=\max(\pm k,0)$, $\alpha=\int k_-$ and
$$
 T(s)=\int_0^s k(r)\,dr,\qquad W(s)=\int_s^1 r k(r)\,dr .
$$
Choose central beta $b_0$ and $c=\cot\phi$ with $b_0>c>0$ (full phase $0<2\phi<\pi$). Require emittance at most the uniform theoretical minimum emittance reference, i.e.
$$
 F=\frac{3\sqrt{15}}2
 \frac{\int_0^1 |k|^3[b_0 T^2+(W+b_0 c)^2/b_0]\,ds}
 {\int_0^1 k^2\,ds}\le1 .
$$
These are all the constraints. Let $a_R$ be the infimum of $\alpha$ over feasible choices, infinite for an empty class. For $0<t<1$ define
$$
 s_R(t)=\inf\{s:\int_0^s k_+\ge(1+\alpha)t\},\qquad
 f_R(t)=k_+(s_R(t))/R
$$
up to null sets. Thus $t$ measures accumulated positive angle.

**Is there a single continuous positive function $f_*$ on $[0,1]$, equal to one on $[0,t_*]$ and strictly decreasing on $[t_*,1]$ for some $0<t_*<1$, such that every feasible sequence with $R\to\infty$ and $\alpha=a_R+o(1/R)$ has $f_R\to f_*$ in $L^2(0,1)$?**

### Best known result

Riemann and Streun [1] numerically observed the limitation of positive bends and the gain from reverse bending. We found no selection theorem there or in [2,3].

**Attached results for review.** We obtain $F>2$ without reversal, and for arbitrary signs
$$
 a_R=d_*/R+C_*/R^2+o(R^{-2}),\qquad 0.130<d_*<0.24920 .
$$
Sections 5–17 give variational formulas and reduce the question to uniqueness and shape of the limiting minimizer. Every global minimizing main profile occurs as a leading limit. It must reach the cap somewhere and finish below it.

### What has been tried

Angle-bin optimization without imposed ordering and independent differential collocation both suggest $d_*\approx0.249145$ and a single transition near $0.704896$. The stationarity equations and the switching sign near the end do not exclude other minimizing trajectories or additional transitions earlier.

### Why it matters

A weak remote reverse field can offset dispersion in the main bend. The question tests whether the least possible reverse angle forces a specific main magnet shape even when arbitrary changes of polarity are allowed.

### How an answer can be checked

The equivalent minimization and boundary equations are in Sections 5–12 and 18. A complete proof must control all global minimizers. Two distinct optimal plots, or a single global minimizer failing the shape test, would refute the claim. The exact and real-ball programs check witnesses and the positive-bend barrier; the numerical solvers alone cannot certify globality.

### Sources

[1] Riemann and Streun, [Eqs. (1), (16)–(17), (21)–(27), Sections IV C, IV E and Appendix A](https://arxiv.org/abs/1810.11286v1), [journal version](https://doi.org/10.1103/PhysRevAccelBeams.22.021601). [2] Zhang and Huang, [sliced optimization including anti-bending ratios, Table 3](https://arxiv.org/abs/1812.07125v1). [3] Papadopoulou, Antoniou and Papaphilippou, [restricted profiles](https://arxiv.org/abs/1806.07318v2).

### Materials

[Fixed version](https://github.com/DelicateNorman/emittance-barrier/tree/af92053fbab1c15270118b4c67f8f558750d2902) · [25-page note](https://github.com/DelicateNorman/emittance-barrier/blob/af92053fbab1c15270118b4c67f8f558750d2902/proof.pdf) · [Text](https://github.com/DelicateNorman/emittance-barrier/blob/af92053fbab1c15270118b4c67f8f558750d2902/proof.md) · [Guide](https://github.com/DelicateNorman/emittance-barrier/blob/af92053fbab1c15270118b4c67f8f558750d2902/README.md) · [Witnesses](https://github.com/DelicateNorman/emittance-barrier/blob/af92053fbab1c15270118b4c67f8f55
[... 6039 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:03:44

````
command:
cd /WORK/PC-9010765; ls dl dl/note work runs; nproc; sed -n '1,190p' dl/note/proof.md
````

### TOOL RESULT  2026-12-27T18:03:44

````
dl:
note
pdf
repo
thesis

dl/note:
README.md
fit.py
log.md
proof.md
stationary.py

runs:
b3_0.001.log
b3_0.002.log
b3_0.005_0of40.log
b3_0.01_0of40.log
b3_0.02_0of8.log
b3_0.02_1of8.log
b3_0.02_2of8.log
b3_0.02_3of8.log
b3_0.02_4of8.log
b3_0.02_5of8.log
b3_0.02_6of8.log
b3_0.02_7of8.log
bnb1.log
bnb2_0.log
bnb2_1.log
bnb2_2.log
bnb2_3.log
bounds.log
direct.log
direct2.log
ij2_0.log
ij2_1.log
ij2_2.log
ij2_3.log
ij2_4.log
ijac_0.005_10_2000.log
ijac_0.005_16_4000.log
ijac_0.005_4_2000.log
ijac_0.01_20_2000.log
multi.log
p_1806.07318.log
p_1812.07125.log
paper.log
scan50.log

work:
bnb
bnb.cpp
bnb2
bnb2.cpp
bnb3
bnb3.cpp
bounds.py
direct.py
direct2.py
edit.py
ijac
ijac.cpp
ijac2
ijac2.cpp
jac.py
multi.py
scan
scan.cpp
shlib.cpp
shlib.so
1
# 1. Does a main bend have a universal shape?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal contributions / Newly posed problem / 27 December 2026

In a storage ring, a small reverse bend can counteract dispersion in the main magnet. How much does economical use of reverse bending determine the main field?

Use the ideal, symmetric half-cell model of §2. Reach the uniform theoretical minimum emittance benchmark or better, with full horizontal phase advance below $\pi$. Minimize the total reverse angle for peak curvature at most $R$ times the signed mean. Denote the infimum by $a_R$, measuring angles in units of the net half-bend angle.

Plot the positive curvature as a fraction of the cap against **fraction of positive angle already accumulated**. This gives a function $f_R$ on $(0,1)$ even if the magnet changes sign many times.

**Question.** Is there one continuous $f_*$ on $[0,1]$ and one $0<t_*<1$ with
$$
 f_*=1\quad(0\le t\le t_*),\qquad
 f_*>0\ \text{and strictly decreasing on }[t_*,1],
$$
such that for **every** sequence of feasible designs with $R\to\infty$ and reverse angle $a_R+o(R^{-1})$,
$$
 \|f_R-f_*\|_{L^2(0,1)}\longrightarrow0\ ?
$$

We reduce this to a uniqueness and shape question for a compact collection of minimizers. Numerically we find a transition near $0.704896$. The question asks for universality, not an exact decimal transition point. Only the positive field is compared in this topology: requiring pointwise convergence in physical distance would detect irrelevant changes on vanishingly small intervals.

\newpage

# 2. The precise model

Take $R\ge1$. In units of half-length let $0\le s\le1$. Use measurable signed curvature $k$ with $|k|\le R$ and $\int_0^1 k=1$. Put $k_\pm=\max(\pm k,0)$ and
$$
 \alpha=\int_0^1 k_-,\quad p=1+\alpha,\quad
 T(s)=\int_0^s k(r)\,dr,\quad W(s)=\int_s^1 r k(r)\,dr.
$$
Choose central beta $b_0$ in half-length units and $c=\cot\phi$ with $b_0>c>0$. The model emittance relative to the theoretical minimum for a uniform bend is
$$
 F=\frac1{\lambda}\frac{\int_0^1 |k|^3
   [b_0 T^2+(W+b_0 c)^2/b_0]\,ds}{\int_0^1 k^2\,ds},
 \qquad \lambda=\frac2{3\sqrt{15}} .
$$
Feasible means $F\le1$ in this class, and $a_R=\inf\alpha$ over feasible choices, using $+\infty$ for an empty set. With
$$
 s(t)=\inf\left\{s:\int_0^s k_+\ge pt\right\},
 \qquad f_R(t)=k_+(s(t))/R
$$
use a Borel representative. The inverse pushes $p\,dt$ to $k_+ds$, so changes on null sets do not affect the plot in §1.

This is a radiation-integral model, not tracking of a complete ring. There is no prescribed phase margin, fringe model, bound on derivatives, minimum segment length or constraint on the number of changes of sign. The admissible scalar optics parameters are exactly those above.

\newpage

# 3. Origin and results for review

We use Riemann and Streun [1], especially Eqs. (1), (16)–(17), (21)–(27) and Appendix A. Drift optics in the magnet give the dispersion slope $T$ and the lever integral $\int_0^s r k(r)\,dr$. Subtract this integral from the central dispersion $W(0)+b_0\cot\phi$ to obtain $W(s)+b_0 c$. This gives §2 after the common cube of the half angle cancels. The drift phase restriction and $2\phi<\pi$ give $b_0>c>0$.

For example at $k=1,c=0
[... 7866 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:03:44

````
command:
cd /WORK/PC-9010765; sed -n '190,275p' dl/note/proof.md; grep -n '^#' dl/note/proof.md; cat work/bnb3.cpp
````

### TOOL RESULT  2026-12-27T18:03:44

````
$$
 f(1)=\frac{\lambda}{2(b+d_*^2/b)}<1
$$
by the lower bound on $d_*$. There is slack in the cap near the end. Conversely $\max f=1$: if it were strictly less, multiply $f$ by a constant $l>1$ close to one, divide $b,d_*,V$ by $l$ and observe that $J$ is multiplied by $l$. This contradicts minimality of $d_*$.

Let $\mathcal M$ denote the global minimizing pairs $(f,b)$ at $d_*$. They form a compact set in $L^2\times\mathbb R$. Indeed the extraction in §7 yields another minimizer. Equality in the limit forces convergence of the two squared norms in (3), hence strong convergence of $tf$; discard an arbitrarily short initial interval using the cap to get strong convergence of $f$. The corresponding measures converge along the subsequence to $(1-t)dt/f(t)$, with no atom at either end.

The equations force contact with the cap somewhere. We have not derived the number or placement of the contact intervals or uniqueness of the minimizing pair.

\newpage

# 10. Signed designs: avoiding dilution

Consider feasible designs along $R\to\infty$ with $R\alpha\le1/4$, so $m\le1/4$. Use $f,\nu,V$ of §4. Write $D_+=pD$ for the positive contribution to $D_h$, and $A,Y$ as in §§5–6. By (2) and the triangle inequality,
$$
 \begin{aligned}
 p^{3/2}\sqrt A&\le\sqrt{A_h}+\alpha\sqrt{D_+},\\
 p^{5/2}M\sqrt Y&\le\sqrt{B_h}+m\sqrt{D_+},\\
 \sqrt{B_h}&\ge \sqrt p\,(p^2/3-mD)\ge1/12 .
 \end{aligned}                                             \tag{8}
$$
For the second line use $p^2V\le|W+\beta c|+m$ on the positive field. For the third integrate $f$ times (2) and apply the kernel symmetrization.

Two estimates with the full physical length are needed:
$$
 D_+\ge p^2/R,\quad D_h\le D_++\alpha\le(5/4)D_+,
 \qquad \sqrt{A_h}\ge c_0/R
$$
for some $c_0>0$ and large $R$. The first follows by Cauchy–Schwarz. For the last, on $t\in[1/2,1]$ one has $pt-N(t)\ge1/4$ eventually. The corresponding positive set has total angle $p/2$ on length at most $R$, so the integral of $h_+^3$ there is at least $(p/2)^3/R^2$ by Hölder.

These last estimates matter when the signed design uses a very long weak part. The reverse contribution to the denominator need not be negligible relative to a vanishing $D_+$ just because its angle tends to zero.

\newpage

# 11. Extraction of a limiting core

We claim $D$ stays bounded below. If $D\to0$ on a subsequence then $\sqrt{A_h B_h}\le D_h/\sqrt{135}$ by (1). Thus (8) and §10 give
$$
 \sqrt{A_h}=O(D),\qquad \sqrt{B_h}=O(RD).
$$
Multiplying the first two lines of (8) now gives
$$
 p^4 M D^2/\pi\le \sqrt{A_h B_h}+O(D^{3/2})
 \le (5/4)pD/\sqrt{135}+O(D^{3/2}).
$$
Here $\alpha R\le1/4$ and $1/R=O(D)$. Divide by $D$ and use $MD\ge4/9$: this contradicts $4/(9\pi)>(5/4)/\sqrt{135}$.

Since $D$ is bounded below so are $A,Y$ (discard short intervals at the appropriate end). By (8) both signed squared integrals are bounded below, and (1) now bounds them above and keeps $\beta$ bounded and bounded away from zero. Hence $M$ is bounded.

Extract as in §7 with $\beta/p\to b$ and $m\to d$. The terms $N,\beta c$ in (2) vanish uniformly. The prefix moment $L$ tends to zero in $L^2(dt)$: it is bounded by $m$ and
$$
 \int_0^1 L(t)\,dt\le\alpha\int_0^1 x(t)\,dt=\alpha p M .
$$
Drop the negative field's nonnegative numerator terms and use its denominator contribution at most $\alpha$. Passing to the limit in (1) by lower semicontinuity gives (3). Thus $d\ge d_*$ and $\liminf R\alpha\ge d_*$.

\newpage

# 12. Recovery and equivalence

Fix any $(f,b)\in\mathcal M$. Choose $d>d_*$ sufficiently close for (3) to be strict with these same $f,b$ by (5). Take
$$
 \alpha=d/R,\quad \beta=pb,\quad c=R^{-3}.
$$
Lay out the positive part first, starting at zero, by
$$
 x(t)=p\int_0^t dr/f(r),\qquad h(x(t))=f(t).
$$
This takes bounded length. Put a constant reverse field $-1/2$ on the last $2\alpha$ units and zero in the gap. Then $m\to d$, the reverse contribution to (1) vanishes because both signed quantities are bounded there, and $\beta>Rc$ eventually. The positive
[... 6628 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:03:45

````
command:
cd /WORK/PC-9010765; cat work/ijac2.cpp; cat work/bounds.py | head -60
````

### TOOL RESULT  2026-12-27T18:03:45

````
// PROTOTYPE (no outward rounding): interval variational equation on sub-boxes of the cube of radius rad; hull of J0^-1 J, norm<1 => shooting map injective there
#include <cstdio>
#include <cmath>
#include <algorithm>
#include <cstdlib>
using namespace std;const double lam=2/(3*sqrt(15.));
struct I{double l,h;I(double a=0):l(a),h(a){}I(double a,double b):l(a),h(b){}};
I operator+(I a,I b){return I(a.l+b.l,a.h+b.h);}I operator-(I a,I b){return I(a.l-b.h,a.h-b.l);}
I operator*(I a,I b){double p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;return I(min(min(p,q),min(r,s)),max(max(p,q),max(r,s)));}
I inv(I a){if(a.l<=0&&a.h>=0){puts("div0");exit(1);}return I(1/a.h,1/a.l);}I sq(I a){double m=max(fabs(a.l),fabs(a.h)),n=a.l>0?a.l:a.h<0?-a.h:0;return I(n*n,m*m);}
I hull(I a,I b){return I(min(a.l,b.l),max(a.h,b.h));}I infl(I a,double e){return I(a.l-e,a.h+e);}
double root(double a,double lb,double P){if(P<0)P=0;if(2*a-lb-2*P<=0)return 1;double f=1;for(int i=0;i<60;i++){double s=((2*a*f-lb)*f*f-2*P)/((6*a*f-2*lb)*f);f-=s;if(s<1e-13)break;}return f;}
int main(int c,char**v){double rad=atof(v[1]);int m=atoi(v[2]),n=atoi(v[3]);const double rt[3]={.26693926,.34958235,.37270626};double h=1.0/n;
 double J0[3][3]={{-.1338,.2760,-.0034},{.0039,.2261,.1130},{.6463,-.0390,-.1844}},Ji[3][3];
 double det=0;for(int i=0;i<3;i++)det+=J0[0][i]*(J0[1][(i+1)%3]*J0[2][(i+2)%3]-J0[1][(i+2)%3]*J0[2][(i+1)%3]);
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)Ji[i][j]=(J0[(j+1)%3][(i+1)%3]*J0[(j+2)%3][(i+2)%3]-J0[(j+1)%3][(i+2)%3]*J0[(j+2)%3][(i+1)%3])/det;
 I H[3][3];bool first=true;double wm=0,exlo=9,exhi=0,mono=9;int badS0=0,re=0;
 int sl=atoi(v[4]),ns=atoi(v[5]);for(int a=0;a<m*m*m;a++){if((a%m)*ns/m!=sl)continue;int id[3]={a%m,a/m%m,a/m/m};I p[3];for(int j=0;j<3;j++)p[j]=I(rt[j]-rad+2*rad*id[j]/m,rt[j]-rad+2*rad*(id[j]+1)/m);
  I b=p[2],y[4]={p[0],I(0),p[0]*p[1],I(0)},A,B,D,V[3][4],dA[3],dB[3],dD[3];V[0][0]=I(1);V[0][2]=p[1];V[1][2]=p[0];
  bool free=false;
  for(int i=0;i<n;i++){double t=i*h,u=t+h;I T(t,u);
   // crude a-priori step range, using |z''|<=1/f<=8, |P''|<=1, then derivative ranges
   I z=hull(y[0],y[0]+I(h)*infl(y[1],8*h)),P=hull(y[2],y[2]+I(h)*infl(y[3],h));I aa=sq(b*T)+sq(z);
   I f(root(aa.h,lam*b.l,P.l),root(aa.l,lam*b.h,P.h));if(f.l<.126){puts("f small");exit(1);}
   // sharpen using quasi-concavity is skipped: b enters as independent (b t)^2 and lam b
   I S=I(2)*aa-I(lam)*b-I(2)*P;bool sat=S.h<=0,fre=S.l>0;if(!sat&&t<.5)badS0++;if(fre&&!free){free=true;exlo=min(exlo,t);}if(!sat&&t<exlo)exlo=t;if(!fre)exhi=max(exhi,u);
   I w=infl(y[1],0);w=hull(y[1],y[1]-I(h)*inv(f));if(!sat){I md=I(2)*sq(b)*T+I(2)*z*w;mono=min(mono,md.l);}
   I Ff=(I(6)*aa*f-I(2*lam)*b)*f;Ff.l=max(Ff.l,lam*b.l*f.l); // 2 a f>=lam b on free part
   I iF=inv(Ff),fz=I(-4)*z*f*f*f*iF,fP=I(2)*iF,fb=(I(lam)*sq(f)-I(4)*b*sq(T)*f*sq(f))*iF;
   if(sat)fz=fP=fb=I(0);else if(!fre){fz=hull(fz,I(0));fP=hull(fP,I(0));fb=hull(fb,I(0));}
   I if2=inv(sq(f)),f2=sq(f),G=f2*z;
   for(int k=0;k<3;k++){I*x=V[k];double e=0;for(int j=0;j<4;j++)e=max(e,max(fabs(x[j].l),fabs(x[j].h)));
    e=(e+1)*60*h; I dz=infl(x[0],e),dP=infl(x[2],e);I d2z,d2P,df;for(int it=0;it<3;it++){df=fz*dz+fP*dP+(k==2?fb:I(0));d2z=if2*df;d2P=I(0)-(I(2)*f*z*df+f2*dz);
      I nz=hull(x[0],x[0]+I(h)*hull(x[1],x[1]+I(h)*d2z)),nP=hull(x[2],x[2]+I(h)*hull(x[3],x[3]+I(h)*d2P));if(it==0&&(nz.l<dz.l||nz.h>dz.h||nP.l<dP.l||nP.h>dP.h))re++;dz=nz;dP=nP;}
    dA[k]=dA[k]+I(h)*(I(2)*sq(T)*f*df);dB[k]=dB[k]+I(h)*(I(2)*z*f2*dz+I(2)*sq(z)*f*df);dD[k]=dD[k]+I(h)*df;
    x[0]=x[0]+I(h)*x[1]+I(h*h/2)*d2z;x[1]=x[1]+I(h)*d2z;x[2]=x[2]+I(h)*x[3]+I(h*h/2)*d2P;x[3]=x[3]+I(h)*d2P;}
   A=A+I(h)*sq(T)*f2;B=B+I(h)*sq(z)*f2;D=D+I(h)*f;I q=inv(f);y[0]=y[0]+I(h)*y[1]-I(h*h/2)*q;y[1]=y[1]-I(h)*q;y[2]=y[2]+I(h)*y[3]-I(h*h/2)*G;y[3]=y[3]-I(h)*G;}
  I J[3][3];for(int k=0;k<3;k++){J[0][k]=V[k][2];J[1][k]=b*dA[k]-I(lam/2)*dD[k];J[2][k]=inv(b)*dB[k]-I(lam/2)*dD[k];if(k==2){J[1][k]=J[1][k]+A;J[2][k]=J[2][k]-inv(sq(b))*B;}}
  for(int i=0;i<3;i++)for(int k=0;k<3;k++){I s
[... 1745 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:03:54

````
command:
cd /WORK/PC-9010765; cat runs/b3_0.0*.log; cat runs/ij2_0.log; nproc; taskset -p $$; cat /proc/loadavg; free -g | head -2; ls /TOOLS/python3; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; gcc --version | head -1; python3 -c "import flint" 
````

### TOOL RESULT  2026-12-27T18:03:55

````
Exit code 1
rad=0.001 tested=1142395 excluded=16744 inside=0 left=1108908 maxdepth=1108961 volume_done=0.463165491 time=40.0
reasons 2988 118 12888 243 0 297 0 210
stuck at z0[0.267501,0.267501] q[0.349625,0.349625] b[0.374538,0.374538]
rad=0.002 tested=1190833 excluded=14261 inside=142 left=1162170 maxdepth=1162219 volume_done=0.463166714 time=40.0
reasons 2712 119 10728 138 0 280 0 284
stuck at z0[0.26728,0.26728] q[0.349521,0.349521] b[0.374757,0.374757]
rad=0.005 tested=2788 excluded=1365 inside=59 left=0 maxdepth=31 volume_done=1.000000000 time=0.6
reasons 186 287 200 190 0 341 73 88
rad=0.01 tested=1576 excluded=781 inside=15 left=0 maxdepth=26 volume_done=1.000000000 time=0.2
reasons 93 195 52 132 0 212 44 53
rad=0.02 tested=3510 excluded=1737 inside=37 left=0 maxdepth=25 volume_done=1.000000000 time=0.2
reasons 414 383 388 274 0 159 24 95
rad=0.02 tested=3409 excluded=1705 inside=0 left=0 maxdepth=17 volume_done=1.000000000 time=0.1
reasons 328 725 254 389 0 7 0 2
rad=0.02 tested=5517 excluded=2759 inside=0 left=0 maxdepth=20 volume_done=1.000000000 time=0.4
reasons 197 1595 293 670 0 4 0 0
rad=0.02 tested=7887 excluded=3944 inside=0 left=0 maxdepth=23 volume_done=1.000000000 time=1.0
reasons 4 3044 260 633 0 3 0 0
rad=0.02 tested=13423 excluded=6712 inside=0 left=0 maxdepth=23 volume_done=1.000000000 time=3.5
reasons 0 6000 179 531 0 2 0 0
rad=0.02 tested=29277 excluded=14639 inside=0 left=0 maxdepth=26 volume_done=1.000000000 time=15.0
reasons 0 13993 128 513 0 5 0 0
rad=0.02 tested=50909 excluded=25455 inside=0 left=0 maxdepth=29 volume_done=1.000000000 time=34.5
reasons 0 24763 132 558 0 2 0 0
rad=0.02 tested=63887 excluded=31939 inside=0 left=10 maxdepth=29 volume_done=0.997484550 time=50.0
reasons 0 31262 67 605 0 5 0 0
stuck at z0[1.01016,1.01094] q[0,0.00195312] b[0.188744,0.189466]
H 0 0 -0.090788 0.049896
H 0 1 -0.096649 0.116234
H 0 2 -0.022203 0.033406
H 1 0 -0.058643 0.025671
H 1 1 -0.063780 0.051630
H 1 2 -0.012915 0.016304
H 2 0 -0.174741 0.176260
H 2 1 -0.261264 0.412039
H 2 2 -0.120477 0.099369
rad=0.005 m=30 n=2500 hull norm=0.7088 widest single entry=0.5756 exit in [0.6940,0.7140] unsat before .5: 0 min(b^2t^2+z^2)' off cap=0.1658 range fails=0
1
pid 747074's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
1.43 3.41 3.64 2/2010 747080
               total        used        free      shared  buff/cache   available
Mem:            1007          79         834           0          94         922
/TOOLS/python3
2.3.4 1.16.3 1.4.1 1.14.0
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'flint'
````

### TOOL CALL Bash  2026-12-27T18:06:09

````
command:
cd /WORK/PC-9010765; mkdir -p out/src out/runs; cat > notes.md <<'E'
# notes (session started 2026-12-27 18:03 UTC)
- Route A. New a priori cuts for a minimizer (dh=0.2492): D range from M=z0+d, b in [2(1/3-dh D)^2/(lam D), lam D/(2Amin(D))], P0>=1/(8M^2)(1/2-dh-1/(270(1/3-dh D)^2)).
- generator: out/src/gen.cpp (floats with slack) -> tree certificate, verify.py checks leaves with outward rounding (numpy vectorised).
- injectivity: use weighted norm/spectral radius (|H|v<v), fewer subboxes. No Clarke calculus needed: finite differences + segment partition.
E
cat > out/src/gen.cpp <<'E'
// Search for an exclusion tree. Plain doubles with a small slack. The result is only a certificate proposal:
// verify.py re-checks every leaf with outward rounding.
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <string>
#include <algorithm>
#include <ctime>
using namespace std;
const double lam=2/(3*sqrt(15.)),DH=0.2492,DL=0.13,PI=acos(-1.);
const double LO[3]={0.25,0,0.14},HI[3]={0.93,0.5,3.1};
double RC[3]={.26693926,.34958235,.37270626},RR[3]={.005,.005,.005};
static inline double root(double a,double lb,double P){ // unique positive root of 2a f^3-lb f^2-2P, capped at 1
  if(2*a-lb-2*P<=0)return 1;double f=1;for(int i=0;i<80;i++){double s=((2*a*f-lb)*f*f-2*P)/((6*a*f-2*lb)*f);f-=s;if(s<1e-14*f)break;}return f;}
struct Bx{double l[3],h[3];int dep;};
long why[12];long steps=0;
bool apriori(const Bx&x){double zl=x.l[0],zh=x.h[0],Dh=1;double Ml=zl+DL,Mh=zh+DH;if(Mh<.5)return true;
  for(int i=0;i<30;i++)Dh=min(Dh,PI/sqrt(135.)*(1+DH*sqrt(Dh)/(1./3-DH*Dh))/Ml);
  double Dl=4./9/Mh;if(Dl>Dh)return true;double c=1./3-DH*Dh;
  double s=1-sqrt(1-Dl);if(x.l[2]>lam*Dl/2/(s*s*s*(4./3-s)))return true;
  if(x.h[2]<2*c*c/(lam*Dh))return true;
  double p=(0.5-DH-1/(270*c*c))/(8*Mh*Mh);if(x.h[1]*zh<p)return true;return false;}
bool excl(const Bx&x,int n){
  const double e=1e-11;double zl=x.l[0],zh=x.h[0],Pl=x.l[1]*zl,Ph=x.h[1]*zh,bl=x.l[2],bh=x.h[2],wl=0,wh=0,ql=0,qh=0,Al=0,Ah=0,Bl=0,Bh=0,Dl=0,Dh=0,h=1.0/n;
  for(int i=0;i<n;i++){steps++;double t=i*h,u=(i+1)*h,v=1-u;
    double zm=max(zh*zh,DH*DH);if(zl>0&&zh>DH)zm=zh*zh;
    double f0=min(1.,min(lam*bl/2/(bl*bl*u*u+zm),lam*bh/2/(bh*bh*u*u+zm)));
    double Pr=max(0.,Pl+h*(ql-h/2*max(zh,0.))),Zr=0,fl=f0;
    for(int k=0;k<2;k++){Zr=max(-DH,zl+h*(wl-h/2/fl));zm=max(zh*zh,Zr*Zr);
      fl=min(root(bl*bl*u*u+zm,lam*bl,Pr),root(bh*bh*u*u+zm,lam*bh,Pr));}
    double zn=Zr>0?Zr*Zr:zh<0?zh*zh:0;
    double r1=root(bl*bl*t*t+zn,lam*bl,Ph),r2=root(bh*bh*t*t+zn,lam*bh,Ph),fh;
    if(4*t*t*r2*bh<=lam)fh=r2;else if(4*t*t*r1*bl>=lam)fh=r1;else fh=root(bl*bl*t*t+zn,lam*bh,Ph);
    double Gl=Zr>=0?fl*fl*Zr:fh*fh*Zr,Gh=zh>=0?fh*fh*zh:fl*fl*zh;
    zl+=h*(wl-h/2/fl);zh+=h*(wh-h/2/fh);wl-=h/fl;wh-=h/fh;
    Pl+=h*(ql-h/2*Gh);Ph+=h*(qh-h/2*Gl);ql-=h*Gh;qh-=h*Gl;
    double c=h*(t*t+t*u+u*u)/3;Al+=c*fl*fl;Ah+=c*fh*fh;Bl+=h*zn*fl*fl;Bh+=h*zm*fh*fh;Dl+=h*fl;Dh+=h*fh;
    // facts about minimizers
    zl=max(zl,-DH);Pl=max(Pl,0.);qh=min(qh,0.);
    if(zh<-DH-e){why[1]++;return true;}
    if(Ph<-e){why[0]++;return true;}
    double Dm=Dh+v;
    if(bl*Al>lam/2*Dm+e){why[2]++;return true;}
    if(Bl>bh*lam/2*Dm+e){why[3]++;return true;}
    if(i<n-1){
      wl=max(wl,(v*v/2-DH-zh)/v);ql=max(ql,-Ph/v-DH/2*v);qh=min(qh,max(zh,0.)*v/2-Pl/v);
      if(wl>wh+e/v){why[1]++;return true;}
      if(ql>qh+e/v){why[5]++;return true;}
    }
  }
  if(zl>-DL+e){why[4]++;return true;} if(Pl>e){why[5]++;return true;}
  if(bh*Ah<lam/2*Dl-e){why[6]++;return true;} if(Bh<bl*lam/2*Dl-e){why[7]++;return true;}
  return false;}
string out;long tested=0,leaves=0,ap=0,in=0,cost=0;int maxd=0;double tl;clock_t t0;bool bad=false;double K;
void go(const Bx&x){
  if(bad)return;if(double(clock()-t0)/CLOCKS_PER_SEC>tl||x.dep>60){bad=true;printf("stuck z0[%g,%g] q[%g,%g] b[%g,%g] dep %d\n",x.l[0],x.h[0],x.l[1],x.h[1],x.l[2],x.h[2],x.dep);return;}
  maxd=max(maxd,x.dep);
  if(apriori(x)){ap++;out+='A';return;}
  bool ins=true;for(int j=0;j<3;j++)if(x.l[j]<RC[j]-RR[j]||x.h[j]>RC[j]+RR[j])ins=false;if(ins){in++;out+='I';return;}
  double sc[3]={1,.7,.35/x.h[2]};double wd=0;int k=0;for(int j=0;j<3;j++){double s=(x.h[j]-x.l[j])*sc[j];if(s>wd){wd=s;k=j;}}
  // cut at the faces of the cube when they are inside this box and the box is already small
  int lev=0;while((16<<lev)<K/wd&&lev<8)lev++;
  tested++;
  if(excl(x,16<<lev)){while(lev>0&&excl(x,16<<(lev-1)))lev--;leaves++;cost+=16<<lev;out+=char('0'+lev);return;}
  Bx a=x,b=x;double m=.5*(x.l[k]+x.h[k]);
  a.h[k]=m;b.l[k]=m;a.dep=b.dep=x.dep+1;out+=char('x'+k);go(a);go(b);}
int main(int c,char**v){tl=atof(v[1]);K=atof(v[2]);for(int j=0;j<3;j++)RR[j]=atof(v[3+j]);t0=clock();
  Bx x;for(int j=0;j<3;j++){x.l[j]=LO[j];x.h[j]=HI[j];}x.dep=0;go(x);
  printf("bad=%d tested=%ld leaves=%ld apriori=%ld inside=%ld maxdepth=%d leafsteps=%ld time=%.1f\n",bad,tested,leaves,ap,in,maxd,cost,double(clock()-t0)/CLOCKS_PER_SEC);
  for(int i=0;i<8;i++)printf("%ld ",why[i]);puts("");
  if(!bad&&c>6){FILE*f=fopen(v[6],"w");fputs(out.c_str(),f);fclose(f);}}
E
g++ -O3 -march=native -o work/gen out/src/gen.cpp && for K in 2 6; do for r in .005 .01; do echo K=$K r=$r; ./work/gen 60 $K $r $r $r; done; done
````

### TOOL RESULT  2026-12-27T18:06:14

````
K=2 r=.005
bad=0 tested=15100 leaves=7399 apriori=273 inside=30 maxdepth=34 leafsteps=1209712 time=0.8
50 6463 1180 6003 0 4618 140 161 
K=2 r=.01
bad=0 tested=14132 leaves=6908 apriori=273 inside=44 maxdepth=31 leafsteps=669808 time=0.5
50 6228 1033 5783 0 3888 109 121 
K=6 r=.005
bad=0 tested=12951 leaves=6347 apriori=229 inside=29 maxdepth=34 leafsteps=1479584 time=1.8
39 8736 1612 7911 0 5797 189 176 
K=6 r=.01
bad=0 tested=12072 leaves=5903 apriori=229 inside=38 maxdepth=31 leafsteps=901792 time=1.5
39 8471 1451 7687 0 5039 157 138
````

## ASSISTANT  2026-12-27T18:06:17

The new a priori inequalities cut the exclusion work about 40-fold (1.2 million box steps, and the whole parameter box closes in under a second). Next is the injectivity cube, using a weighted norm.

### TOOL CALL Bash  2026-12-27T18:06:21

````
command:
cd /WORK/PC-9010765; for r in .015 .02 .03; do for K in 1 2 ; do echo K=$K r=$r; ./work/gen 60 $K $r $r $r|head -1; done; done
g++ -O3 -march=native -o work/ijac2 work/ijac2.cpp
cat > work/spec.py <<'E'
import subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
for r,m,n in [(.005,4,500),(.005,6,1000),(.005,8,1000),(.005,10,1000),(.01,10,1000),(.01,16,1000)]:
    def g(s): return subprocess.run(['work/ijac2',str(r),str(m),str(n),str(s),'4'],capture_output=True,text=True).stdout
    H=np.zeros((3,3));o=''
    for o in T(4).map(g,range(4)):
        for l in o.splitlines():
            if l.startswith('H '):
                a=l.split();i,j=int(a[1]),int(a[2]);H[i,j]=max(H[i,j],abs(float(a[3])),abs(float(a[4])))
    print(r,m,n,'spec',max(abs(np.linalg.eigvals(H))),'rows',H.sum(1),o.splitlines()[-1][:200])
E
python3 -I work/spec.py
````

### TOOL RESULT  2026-12-27T18:06:24

````
K=1 r=.015
bad=0 tested=16409 leaves=8021 apriori=326 inside=42 maxdepth=30 leafsteps=466240 time=0.3
K=2 r=.015
bad=0 tested=13581 leaves=6639 apriori=273 inside=31 maxdepth=29 leafsteps=502960 time=0.5
K=1 r=.02
bad=0 tested=15994 leaves=7811 apriori=326 inside=47 maxdepth=28 leafsteps=395008 time=0.3
K=2 r=.02
bad=0 tested=13270 leaves=6479 apriori=273 inside=40 maxdepth=28 leafsteps=429040 time=0.4
K=1 r=.03
bad=0 tested=15436 leaves=7544 apriori=326 inside=23 maxdepth=27 leafsteps=333312 time=0.3
K=2 r=.03
bad=0 tested=12830 leaves=6268 apriori=273 inside=22 maxdepth=26 leafsteps=360896 time=0.4
0.005 4 500 spec 1.5420900270899098 rows [1.507487 0.829637 4.448534] rad=0.005 m=4 n=500 hull norm=4.4346 widest single entry=4.0338 exit in [0.6920,0.7200] unsat before .5: 0 min(b^2t^2+z^2)' off cap=0.1491 range fails=0
0.005 6 1000 spec 0.9660371613129644 rows [0.956466 0.525024 2.820632] rad=0.005 m=6 n=1000 hull norm=2.8082 widest single entry=2.5312 exit in [0.6930,0.7180] unsat before .5: 0 min(b^2t^2+z^2)' off cap=0.1518 range fails=0
0.005 8 1000 spec 0.7723049800648809 rows [0.759089 0.419113 2.253952] rad=0.005 m=8 n=1000 hull norm=2.2386 widest single entry=1.9797 exit in [0.6940,0.7170] unsat before .5: 0 min(b^2t^2+z^2)' off cap=0.1531 range fails=0
0.005 10 1000 spec 0.6567260590357077 rows [0.64018  0.35667  1.933174] rad=0.005 m=10 n=1000 hull norm=1.9222 widest single entry=1.6461 exit in [0.6940,0.7170] unsat before .5: 0 min(b^2t^2+z^2)' off cap=0.1537 range fails=0
0.01 10 1000 spec 1.2539393920174484 rows [1.239972 0.678826 3.590535] rad=0.01 m=10 n=1000 hull norm=3.5564 widest single entry=2.9705 exit in [0.6830,0.7290] unsat before .5: 0 min(b^2t^2+z^2)' off cap=0.1384 range fails=0
0.01 16 1000 spec 0.8859763485260439 rows [0.836914 0.477025 2.618658] rad=0.01 m=16 n=1000 hull norm=2.5952 widest single entry=1.9830 exit in [0.6840,0.7280] unsat before .5: 0 min(b^2t^2+z^2)' off cap=0.1408 range fails=0
````

### TOOL CALL Bash  2026-12-27T18:09:09

````
command:
cd /WORK/PC-9010765; sed -i 's/HI\[3\]={0.93,/HI[3]={1.05,/; s/Pl+h\*(ql-h\/2\*max(zh,0.))/Pl+h*(min(ql,0.)-h\/2*max(zh,0.))/; s/zl+h\*(wl-h\/2\/fl))/zl+h*(min(wl,0.)-h\/2\/fl))/; s/  \/\/ cut at the faces.*$//' out/src/gen.cpp
g++ -O3 -march=native -o work/gen out/src/gen.cpp && ./work/gen 60 2 .005 .005 .005 out/exclusion_tree.txt; wc -c out/exclusion_tree.txt
cat >> notes.md <<'E'
- 18:40 gen closes whole box [.25,1.05]x[0,.5]x[.14,3.1] minus cube r=.005. ijac2 spectral radius .66 at m=10,n=1000.
- Proof of reduction redone with concave V (no measures): class C = (f,V), X=-V' has increments >= int 1/f, X>=0, V>=0. Extraction by 1/s>=2c-c^2 s. All steps checked OK.
- On the free branch G_f = lam b f + 6P/f. t_* closed form: S=S0+(2b^2-z0)x+5x^2/12, x=t^2.
- constants: r(c) second-order run + |x|<=|y|+H|x|.
E
cat > work/wit.py <<'E'
import numpy as np
from fractions import Fraction as Fr
lam=2/(3*np.sqrt(15))
def traj(z0,q,b,n=16000):
    h=1/n;y=np.array([z0,0,q*z0,0.]);fs=[]
    def f_(t,z,P):
        a=b*b*t*t+z*z
        if 2*a-lam*b-2*P<=0:return 1.
        f=1.
        for _ in range(50):
            s=((2*a*f-lam*b)*f*f-2*max(P,0))/((6*a*f-2*lam*b)*f);f-=s
            if abs(s)<1e-14:break
        return f
    def F(t,y):
        f=f_(t,y[0],y[2]);return np.array([y[1],-1/f,y[3],-f*f*y[0]])
    for i in range(n):
        t=i*h;fs.append(f_(t,y[0],y[2]));k1=F(t,y);k2=F(t+h/2,y+h/2*k1);k3=F(t+h/2,y+h/2*k2);k4=F(t+h,y+h*k3);y=y+h/6*(k1+2*k2+2*k3+k4)
    return np.array(fs),y
fs,y=traj(.26693926,.34958235,.37270626)
print(y,'d',-y[0])
def exact(w,den,d):
    n=len(w);h=Fr(1,n);f=[Fr(x,den) for x in w];X=Fr(0);xs=[X]
    for x in f:X+=h/x;xs.append(X)
    V=Fr(0);A=B=Fr(0)
    for j in range(n-1,-1,-1): # V(right)=V ; X(t)=xs[j]+(t-tj)/f
        Vl=V+h*xs[j]+h*h/f[j]/2
        c=[Vl-d,-xs[j],-1/f[j]/2] # poly in tau
        B+=f[j]**2*sum(c[a]*c[e]*h**(a+e+1)/(a+e+1) for a in range(3) for e in range(3))
        A+=f[j]**2*h**3*((j+1)**3-j**3)/3;V=Vl
    D=h*sum(f);return 135*A*B/D**2
for n in (24,32,40,48,64,80):
    g=fs.reshape(n,-1).mean(1) if 16000%n==0 else np.array([fs[int(16000*(i+.5)/n)] for i in range(n)])
    w=[int(round(1000*x)) for x in g];print(n,float(exact(w,1000,Fr(2492,10000))),w if n==40 else '')
E
python3 -I work/wit.py
````

### TOOL RESULT  2026-12-27T18:09:11

````
bad=0 tested=17472 leaves=8588 apriori=273 inside=24 maxdepth=34 leafsteps=1088896 time=0.9
25 10583 1428 7842 0 3412 79 152 
17769 out/exclusion_tree.txt
[-2.49144614e-01 -1.22997165e+00  9.37594780e-11 -1.21517109e-01] d 0.24914461425059223
24 1.0027667641905154 
32 1.001473087878518 
40 1.0008196702360734 [1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 983, 930, 874, 817, 759, 700, 640, 580, 517, 451, 375, 267]
48 1.0004314026331016 
64 1.0000630818727327 
80 0.999880929496658
````

### TOOL CALL Bash  2026-12-27T18:10:43

````
command:
cd /WORK/PC-9010765; cat > out/verify.py <<'E'
"""Checker for the universal main field theorem. Run: python3 -I verify.py  (from inside out/)

Everything that enters the proof is either exact rational arithmetic or interval arithmetic
with outward rounding after every operation. The exclusion part reads the certificate
exclusion_tree.txt, a binary subdivision of the parameter box, and re-checks every leaf.
No search is done here. Names follow proof.md.
"""
import os, sys, time
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EPS, TINY = 2.0 ** -51, 1e-300


def up(x):
    """A float >= every real number that rounds to x (x + 2 ulp or more)."""
    return x + np.abs(x) * EPS + TINY


def dn(x):
    return x - np.abs(x) * EPS - TINY


class I:
    """Interval [l, h], entries are floats or numpy arrays. Every operation rounds outward."""
    __slots__ = ("l", "h")
    __array_ufunc__ = None

    def __init__(self, l, h=None):
        self.l = np.asarray(l, dtype=float)
        self.h = self.l if h is None else np.asarray(h, dtype=float)

    def __add__(a, b):
        b = iv(b)
        return I(dn(a.l + b.l), up(a.h + b.h))
    __radd__ = __add__

    def __neg__(a):
        return I(-a.h, -a.l)

    def __sub__(a, b):
        b = iv(b)
        return I(dn(a.l - b.h), up(a.h - b.l))

    def __rsub__(a, b):
        return iv(b) - a

    def __mul__(a, b):
        b = iv(b)
        p, q, r, s = a.l * b.l, a.l * b.h, a.h * b.l, a.h * b.h
        return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, s))),
                 up(np.maximum(np.maximum(p, q), np.maximum(r, s))))
    __rmul__ = __mul__

    def inv(a):
        if not np.all((a.l > 0) | (a.h < 0)):
            raise ZeroDivisionError("interval contains zero")
        return I(dn(1.0 / a.h), up(1.0 / a.l))

    def __truediv__(a, b):
        return a * iv(b).inv()

    def __rtruediv__(a, b):
        return iv(b) * a.inv()

    def sq(a):
        m = np.maximum(np.abs(a.l), np.abs(a.h))
        k = np.where(a.l > 0, a.l, np.where(a.h < 0, -a.h, 0.0))
        return I(np.maximum(dn(k * k), 0.0), up(m * m))

    def sqrt(a):
        if not np.all(a.l >= 0):
            raise ValueError("sqrt of a negative interval")
        return I(np.maximum(dn(np.sqrt(a.l)), 0.0), up(np.sqrt(a.h)))

    def pos(a):
        """max(a, 0)"""
        return I(np.maximum(a.l, 0.0), np.maximum(a.h, 0.0))

    def cut(a, lo, hi):
        """Intersection with [lo, hi], used only where the quantity is known to lie there."""
        return I(np.maximum(a.l, lo), np.minimum(a.h, hi))

    def mag(a):
        return np.maximum(np.abs(a.l), np.abs(a.h))


def iv(x):
    return x if isinstance(x, I) else I(x)


def hull(a, b):
    a, b = iv(a), iv(b)
    return I(np.minimum(a.l, b.l), np.maximum(a.h, b.h))


def rat(p, q):
    return I(float(p)) / I(float(q))


def pick(c, a, b):
    """Entrywise a where c holds, else b."""
    a, b = iv(a), iv(b)
    return I(np.where(c, a.l, b.l), np.where(c, a.h, b.h))


LAM = rat(2, 3) / I(15.0).sqrt()
HLAM = rat(1, 2) * LAM
PI = I(3.141592653589793, 3.1415926535897936)   # 3.14159265358979323846 lies between them
DH = rat(2492, 10000)                            # upper bound for d_*, claim 1
DL = rat(13, 100)                                # lower bound for d_*, claim 1
THIRD = rat(1, 3)

# ----------------------------------------------------------------------------------------------
# the root map  F(a, lb, P) = min(1, positive root of 2 a f^3 - lb f^2 - 2 P),  a > 0, lb > 0, P >= 0
# ----------------------------------------------------------------------------------------------


def newton(a, lb, P):
    f = np.ones(np.broadcast(a, lb, P).shape)
    for _ in range(60):
        s = ((2 * a * f - lb) * f * f - 2 * P) / np.maximum((6 * a * f - 2 * lb) * f, 1e-30)
        f = np.maximum(f - np.where(2 * a - lb - 2 * P > 0, s, 0.0), 1e-9)
        if np.max(np.abs(s) * (2 * a - lb - 2 * P > 0)) < 1e-13:
            break
    return np.minimum(f, 1.0)


def cubic(g, a, lb, P):
    g = I(g)
    return (I(2.0) * I(a) * g - I(lb)) * g.sq() - I(2.0) * I(P)


def root_lo(a, lb, P, g=None):
    """Verified lower bound of F at the exact float arguments (sign of the cubic at the bound)."""
    f = newton(a, lb, P) if g is None else g
    c = np.where(f >= 1.0, 1.0, f * (1 - 1e-11))
    ok = cubic(c, a, lb, P).h <= 0
    c = np.where(ok, c, f * (1 - 1e-7))
    ok = cubic(c, a, lb, P).h <= 0
    fall = np.minimum(1.0, (I(lb) / (I(2.0) * I(a))).l)      # root >= lb/(2a) always
    return np.where(ok, c, fall)


def root_hi(a, lb, P, g=None):
    f = newton(a, lb, P) if g is None else g
    c = f * (1 + 1e-11)
    ok = (c < 1) & (cubic(c, a, lb, P).l >= 0)
    c = np.where(ok, c, f * (1 + 1e-7))
    ok = (c < 1) & (cubic(c, a, lb, P).l >= 0)
    return np.where(ok, c, 1.0)


def frange(t, u, z2, P, b):
    """Range of F(b^2 s^2 + z^2, lam b, P) for s in [t,u], z^2 in z2, P in P (P>=0), b in b.
    Lemma 9: F decreases in s and z^2, increases in P, is quasi-concave in b."""
    bl, bh = I(b.l), I(b.h)
    tt, uu = I(t).sq(), I(u).sq()
    lo = np.minimum(root_lo((bl.sq() * uu + I(z2.h)).h, (LAM * bl).l, P.l),
                    root_lo((bh.sq() * uu + I(z2.h)).h, (LAM * bh).l, P.l))
    a1, l1 = bl.sq() * tt + I(z2.l), LAM * bl
    a2, l2 = bh.sq() * tt + I(z2.l), LAM * bh
    g1, g2 = newton(a1.l, l1.h, P.h), newton(a2.l, l2.h, P.h)
    r1, r2 = root_hi(a1.l, l1.h, P.h, g1), root_hi(a2.l, l2.h, P.h, g2)
    r1lo = root_lo(a1.h, l1.l, P.h, g1)
    c2 = (I(4.0) * tt * I(r2) * bh).h < LAM.l                 # max over b at the right end
    c1 = (I(4.0) * tt * I(r1lo) * bl).l > LAM.h               # max over b at the left end
    hi = np.where(c2, r2, np.where(c1, r1, 1.0))
    rest = ~(c1 | c2) & (r2 < 1)
    if np.any(rest):
        hi = np.where(rest, root_hi(a1.l, l2.h, P.h), hi)
    return I(lo, np.maximum(hi, lo))


# ----------------------------------------------------------------------------------------------
# claim 1: a priori facts
# ----------------------------------------------------------------------------------------------


def witness_ratio(w, den, d):
    """Exact 135 A B(d) / D^2 for the step function with values w/den on equal bins."""
    n = len(w)
    h = Fr(1, n)
    f = [Fr(x, den) for x in w]
    X = [Fr(0)]
    for x in f:
        X.append(X[-1] + h / x)
    V = A = B = Fr(0)
    for j in range(n - 1, -1, -1):
        V += h * X[j] + h * h / f[j] / 2
        c = (V - d, -X[j], -1 / f[j] / 2)
        B += f[j] ** 2 * sum(c[a] * c[e] * h ** (a + e + 1) / (a + e + 1) for a in range(3) for e in range(3))
        A += f[j] ** 2 * h ** 3 * ((j + 1) ** 3 - j ** 3) / 3
    return 135 * A * B / (h * sum(f)) ** 2


WITNESS = [1000] * 70 + WITNESS_TAIL


def Gfun(D):
    """(pi/sqrt135)(1 + DH sqrt(D)/(1/3 - DH D)), an increasing function of D that bounds M D."""
    return PI / I(135.0).sqrt() * (1 + DH * D.sqrt() / (THIRD - DH * D))


def Amin(D):
    s = 1 - (1 - D).pos().sqrt()
    return s * s * s * (rat(4, 3) - s)


BOX_LO, BOX_HI = (0.25, 0.0, 0.14), (1.05, 0.5, 3.1)


def claim1(wit):
    r = witness_ratio(wit, 1000, Fr(2492, 10000))
    ok = r < 1
    low = THIRD - rat(3, 4) * PI / I(135.0).sqrt()
    ok &= bool(low.l > 0.13)
    D0 = 0.379
    ok &= bool(Gfun(I(D0)).h < rat(4, 9).l)                       # hence D > 0.379
    g = np.linspace(D0, 1.0, 2001)
    M = (Gfun(I(g[1:])) / I(g[:-1])).h.max()                      # M <= G(D)/D cell by cell
    ok &= bool((I(M) - DL).h < BOX_HI[0] and (rat(1, 2) - DH).l > BOX_LO[0])
    bup = (LAM * I(D0) / (2 * Amin(I(D0)))).h
    blo = ((THIRD - DH) * I(3.0).sqrt()).l
    ok &= bool(bup < BOX_HI[2] and blo > BOX_LO[2])
    s = "witness ratio %.6f, lower bound for d %.4f, M<%.4f, b in [%.4f,%.4f]" % (float(r), low.l, M, blo, bup)
    return ok, s


# ----------------------------------------------------------------------------------------------
# claim 2: exclusion outside the cube
# ----------------------------------------------------------------------------------------------
CENTER, RAD = (.26693926, .34958235, .37270626), .005
CUBE_LO, CUBE_HI = [c - RAD for c in CENTER], [c + RAD for c in CENTER]


def leaves(tree):
    """Decode the subdivision. x,y,z = halve z0,q,b. A = a priori, I = in the cube, digit k = 16*2^k steps."""
    st, out = [(BOX_LO, BOX_HI)], {}
    for c in tree:
        lo, hi = st.pop()                      # IndexError if the tree is too long
        if c in "xyz":
            k = "xyz".index(c)
            m = .5 * (lo[k] + hi[k])
            assert lo[k] < m < hi[k]
            st.append((lo[:k] + (m,) + lo[k + 1:], hi))
            st.append((lo, hi[:k] + (m,) + hi[k + 1:]))
        else:
            out.setdefault(c, []).append((lo, hi))
    assert not st, "tree does not cover the box"
    return {c: (np.array([x[0] for x in v]).T, np.array([x[1] for x in v]).T) for c, v in out.items()}


def excluded_apriori(lo, hi):
    """Lemma 7: relations between z0, q, b that hold for every minimizer."""
    z0 = I(lo[0], hi[0])
    Ml, Mh = I((z0 + DL).l), I((z0 + DH).h)
    D = np.ones(lo.shape[1])
    for _ in range(30):
        D = np.minimum(D, (Gfun(I(D)) / Ml).h)
    Dmin = (rat(4, 9) / Mh).l
    bad = (Mh.h < .5) | (Dmin > D)
    c = THIRD - DH * I(D)
    Dm = I(np.minimum(Dmin, 1.0))
    bad |= lo[2] > (LAM * Dm / (2 * Amin(Dm))).h
    bad |= hi[2] < (2 * c.sq() / (LAM * I(D))).l
    p = (rat(1, 2) - DH - 1 / (270 * c.sq())) / (8 * Mh.sq())
    bad |= (I(hi[1]) * I(hi[0])).h < p.l
    return bad


def excluded_flow(lo, hi, n):
    """Lemma 10: enclose any minimizer with parameters in the boxes, True where a contradiction appears."""
    N = lo.shape[1]
    b, z, P = I(lo[2], hi[2]), I(lo[0], hi[0]), I(lo[1], hi[1]) * I(lo[0], hi[0])
    P = P.pos()
    w = q = A = B = D = I(np.zeros(N))
    bad, idx, live = np.zeros(N, bool), np.arange(N), np.ones(N, bool)
    h, H2 = I(1.0 / n), I(0.5 / n)             # n is a power of two, exact
    for i in range(n):
        t, u, v = i / n, (i + 1) / n, I((n - i - 1) / n)
        # ranges on the step
        zm = np.maximum(up(z.h * z.h), DH.sq().h)
        fl = np.minimum(1.0, np.minimum((LAM * I(b.l) / (2 * (I(b.l).sq() * I(u).sq() + I(zm)))).l,
                                        (LAM * I(b.h) / (2 * (I(b.h).sq() * I(u).sq() + I(zm)))).l))
        Pr = np.maximum(0.0, (I(P.l) + h * (I(np.minimum(q.l, 0.0)) - H2 * I(np.maximum(z.h, 0.0)))).l)
        Ps = I(np.minimum(Pr, P.h), P.h)
        for _ in range(2):
            zr = np.maximum(-DH.h, (I(z.l) + h * (I(np.minimum(w.l, 0.0)) - H2 / I(fl))).l)
            Z = I(np.minimum(zr, z.h), z.h)
            F = frange(t, u, Z.sq(), Ps, b)
            fl = np.maximum(fl, F.l)
        g, f2 = 1 / F, F.sq()
        G = f2 * Z
        # exact Taylor formula with integral remainder
        z, w = z + h * (w - H2 * g), w - h * g
        P, q = P + h * (q - H2 * G), q - h * G
        A = A + h * hull(I(t).sq(), I(u).sq()) * f2
        B = B + h * Z.sq() * f2
        D = D + h * F
        # known facts about minimizers, at time u
        x = (z.h < -DH.h) | (P.h < 0)
        Dm = (D + v).h
        x |= (I(b.l) * I(A.l)).l > (HLAM * I(Dm)).h
        x |= B.l > (I(b.h) * HLAM * I(Dm)).h
        z, P = I(np.maximum(z.l, -DH.h), z.h), I(np.maximum(P.l, 0.0), P.h)
        if i < n - 1:
            wl = np.maximum(w.l, ((v.sq() * .5 - DH - I(z.h)) / v).l)
            ql = np.maximum(q.l, (-(I(P.h) / v) - DH * v * .5).l)
            qh = np.minimum(np.minimum(q.h, 0.0), (I(np.maximum(z.h, 0.0)) * v * .5 - I(P.l) / v).h)
            x |= (wl > w.h) | (ql > qh)
            w, q = I(np.minimum(wl, w.h), w.h), I(np.minimum(ql, qh), qh)
        else:
            x |= (z.l > -DL.l) | (P.l > 0)
            x |= (I(b.h) * I(A.h)).h < (HLAM * I(D.l)).l
            x |= B.h < (I(b.l) * HLAM * I(D.l)).l
        x &= live
        bad[idx[x]] = True
        live = live & ~x
        if live.sum() == 0:
            break
        if i % 16 == 15 and live.mean() < .8:          # drop the finished boxes
            z, w, P, q, A, B, D, b = [I(s.l[live], s.h[live]) for s in (z, w, P, q, A, B, D, b)]
            idx, live = idx[live], np.ones(int(live.sum()), bool)
    return bad


def claim2(tree):
    lv = leaves(tree)
    ok, cnt, steps = True, {}, 0
    for c in sorted(lv):
        lo, hi = lv[c]
        cnt[c] = lo.shape[1]
        if c == "A":
            good = excluded_apriori(lo, hi)
        elif c == "I":
            good = np.all([(lo[j] >= CUBE_LO[j]) & (hi[j] <= CUBE_HI[j]) for j in range(3)], axis=0)
        else:
            n = 16 << int(c)
            steps += n * cnt[c]
            good = excluded_flow(lo, hi, n)
        ok &= bool(np.all(good))
    return ok, "%d leaves of the certificate, by kind %s, %d box steps" % (sum(cnt.values()), cnt, steps)


# ----------------------------------------------------------------------------------------------
# claim 3: injectivity of the residual map on the cube.  claim 4: shape data on the cube
# ----------------------------------------------------------------------------------------------
JINV0 = [[-1.6967, 2.3154, 1.4502], [3.3370, 1.2197, 0.6859], [-6.6526, 7.8573, -0.4858]]   # any fixed matrix works
CLAMP = 0.3


def step_ranges(t, u, h, z, w, P, q, b):
    """Ranges on [t,u] for the clamped system of section 7 (|z| cut at CLAMP inside F, P replaced by max(P,0))."""
    cl = I(-CLAMP, CLAMP)
    f0 = np.minimum((LAM * b / (2 * (b.sq() * I(u).sq() + I(CLAMP).sq()))).l, 1.0)
    hh = I(np.zeros_like(h.l), h.h)
    zd = I(-(1 / I(f0)).h, -1.0)
    Z = z + hh * (w + hh * zd * .5)
    F = I(f0, np.ones_like(f0))
    for _ in range(2):
        zc = I(np.maximum(Z.l, -CLAMP), np.minimum(np.maximum(Z.h, -CLAMP), CLAMP))
        Ps = P + hh * (q - hh * F.sq() * zc * .5)
        F = frange(t, u, zc.sq(), Ps.pos(), b)
        Z = z + hh * (w - hh * (1 / F) * .5)
    ok = np.all(np.abs(Z.l) < CLAMP) and np.all(np.abs(Z.h) < CLAMP)
    return F, Z, Ps, bool(ok)


def variational(cl, ch, n):
    """Lemma 12. cl, ch: arrays (3, N) of parameter boxes (z0,q,b). Returns the enclosure of J (3x3 list of
    intervals), and shape data."""
    N = cl.shape[1]
    p = [I(cl[j], ch[j]) for j in range(3)]
    zero, one = I(np.zeros(N)), I(np.ones(N))
    b, z, w, P, q = p[2], p[0], zero, p[0] * p[1], zero
    A = B = zero
    U = [[one, zero, p[1], zero], [zero, zero, p[0], zero], [zero, zero, zero, zero]]
    dA, dB, dD = [zero] * 3, [zero] * 3, [zero] * 3
    h = I(1.0 / n)
    ok, notcap_first, amono, pmax = True, 1.0, np.inf, -np.inf
    for i in range(n):
        t, u = i / n, (i + 1) / n
        T = I(t, u)
        F, Z, Ps, good = step_ranges(t, u, h, z, w, P, q, b)
        ok &= good
        Pp = Ps.pos()
        g, f2 = 1 / F, F.sq()
        g2, G = g.sq(), f2 * Z
        S = 2 * (b.sq() * T.sq() + Z.sq()) - LAM * b - 2 * Pp
        cap, free = S.h <= 0, (S.l > 0) & (Ps.l >= 0)
        if not np.all(cap):
            notcap_first = min(notcap_first, t)
            amono = min(amono, float((2 * b.sq() * T + 2 * Z * hull(w, w - h * g)).l[~cap].min()))
            pmax = max(pmax, float(hull(q, q - h * G).h[~cap].max()))
        # partial derivatives of F on the free branch, G_f = lam b f + 6 P/f
        iGf = 1 / (LAM * b * F + 6 * Pp * g)
        f3 = f2 * F
        c = [-4 * Z * f3 * iGf, 2 * iGf, (LAM * f2 - 4 * b * T.sq() * f3) * iGf]
        c = [pick(cap, zero, pick(free, x, hull(x, 0.0))) for x in c]
        for k in range(3):
            x = U[k]
            r = (np.maximum.reduce([y.mag() for y in x]) + 1) * (80.0 / n)
            dz, dP = I(x[0].l - r, x[0].h + r), I(x[2].l - r, x[2].h + r)
            hh = I(0.0, h.h)
            for it in range(3):
                df = c[0] * dz + c[1] * dP + (c[2] if k == 2 else 0.0)
                ddz = g2 * df
                ddP = -(2 * F * Z * df + f2 * dz)
                nz = x[0] + hh * (x[1] + hh * ddz * .5)
                nP = x[2] + hh * (x[3] + hh * ddP * .5)
                if it == 0:                                 # strict inclusion, first exit argument
                    ok &= bool(np.all((nz.l > dz.l) & (nz.h < dz.h) & (nP.l > dP.l) & (nP.h < dP.h)))
                dz, dP = nz, nP
            df = c[0] * dz + c[1] * dP + (c[2] if k == 2 else 0.0)
            ddz, ddP = g2 * df, -(2 * F * Z * df + f2 * dz)
            dA[k] = dA[k] + h * (2 * T.sq() * F * df)
            dB[k] = dB[k] + h * (2 * Z * f2 * dz + 2 * Z.sq() * F * df)
            dD[k] = dD[k] + h * df
            U[k] = [x[0] + h * (x[1] + h * ddz * .5), x[1] + h * ddz,
                    x[2] + h * (x[3] + h * ddP * .5), x[3] + h * ddP]
        A, B = A + h * T.sq() * f2, B + h * Z.sq() * f2
        z, w = z + h * (w - h * g * .5), w - h * g
        P, q = P + h * (q - h * G * .5), q - h * G
    J = [[U[k][2] for k in range(3)],
         [b * dA[k] - HLAM * dD[k] + (A if k == 2 else 0.0) for k in range(3)],
         [dB[k] / b - HLAM * dD[k] - (B / b.sq() if k == 2 else 0.0) for k in range(3)]]
    return J, dict(ok=ok, first=notcap_first, amono=amono, pmax=pmax)


def dominated(J):
    """Entrywise bound H of |J0inv J - 1| over all boxes."""
    H = np.zeros((3, 3))
    for i in range(3):
        for k in range(3):
            s = sum((I(JINV0[i][j]) * J[j][k] for j in range(3)), I(0.0)) - (1.0 if i == k else 0.0)
            H[i, k] = float(np.max(s.mag()))
    return H


def contracts(H):
    """Look for v > 0 with H v < v, checked with upward rounding. Returns v or None."""
    v = np.ones(3)
    for _ in range(200):
        v = H @ v + 1e-3 * v.max()
        v /= v.max()
    Hv = [up(up(up(H[i, 0] * v[0]) + up(H[i, 1] * v[1])) + up(H[i, 2] * v[2])) for i in range(3)]
    return (v, max(Hv[i] / v[i] for i in range(3))) if all(Hv[i] < v[i] for i in range(3)) else (None, None)


def cube_grid(m):
    e = [np.linspace(CUBE_LO[j], CUBE_HI[j], m + 1) for j in range(3)]
    for j in range(3):
        e[j][0], e[j][-1] = CUBE_LO[j], CUBE_HI[j]
    g = np.indices((m, m, m)).reshape(3, -1)
    return (np.array([e[j][g[j]] for j in range(3)]), np.array([e[j][g[j] + 1] for j in range(3)]))


# ----------------------------------------------------------------------------------------------
# claim 5: second order enclosure of one small box, constants
# ----------------------------------------------------------------------------------------------


def flow2(p, n):
    """p = (z0,q,b) intervals of length-one arrays. Second order version of the same step."""
    b, z, P = p[2], p[0], p[0] * p[1]
    w = q = A = B = D = I(np.zeros(1))
    h = I(1.0 / n)
    h2, h3 = h.sq() * .5, h.sq() * h / 6
    ok = True
    for i in range(n):
        t, u = i / n, (i + 1) / n
        T, ti = I(t, u), I(t)
        F, Z, Ps, good = step_ranges(t, u, h, z, w, P, q, b)
        ok &= good
        Pp = Ps.pos()
        g, f2 = 1 / F, F.sq()
        W, Q = hull(w, w - h * g), hull(q, q - h * f2 * Z)
        S = 2 * (b.sq() * T.sq() + Z.sq()) - LAM * b - 2 * Pp
        cap, free = S.h <= 0, (S.l > 0) & (Ps.l >= 0)
        Fs = (2 * Q - 2 * (2 * b.sq() * T + 2 * Z * W) * f2 * F) / (LAM * b * F + 6 * Pp * g)
        Fs = pick(cap, 0.0, pick(free, Fs, hull(Fs, 0.0)))          # f' on the step
        f = frange(t, t, z.sq(), P.pos(), b)                        # f at the left node
        fi, f2i = 1 / f, f.sq()
        gs = -(Fs * g.sq())                                         # (1/f)'
        f2s = 2 * F * Fs                                            # (f^2)'
        Gs = f2s * Z + f2 * W                                       # (f^2 z)'
        G = f2i * z
        A = A + h * ti.sq() * f2i + h2 * (T.sq() * f2s + 2 * T * f2)
        B = B + h * z.sq() * f2i + h2 * (Z.sq() * f2s + 2 * Z * W * f2)
        D = D + h * f + h2 * Fs
        z, w = z + h * w - h2 * fi - h3 * gs, w - h * fi - h2 * gs
        P, q = P + h * q - h2 * G - h3 * Gs, q - h * G - h2 * Gs
    r = [P, b * A - HLAM * D, B / b - HLAM * D]
    return r, dict(ok=ok, d=-z, D=D, f1=LAM / (2 * (b + z.sq() / b)))


def show(x, k):
    """Decimal enclosure, rounded outward to k digits."""
    lo, hi = Fr(float(np.min(x.l))), Fr(float(np.max(x.h)))
    a, b = (lo * 10 ** k).__floor__(), (hi * 10 ** k).__ceil__()
    return "[%.*f, %.*f]" % (k, a / 10 ** k, k, b / 10 ** k)


def constants(H, n):
    c = [I(np.array([x])) for x in CENTER]
    r, i1 = flow2(c, n)
    y = np.array([float(sum((I(JINV0[i][j]) * r[j] for j in range(3)), I(0.0)).mag()[0]) for i in range(3)])
    # |x| <= y + H|x|, and X with y + H X <= X bounds |x|
    X = np.linalg.solve(np.eye(3) - H, y) * (1 + 1e-6) + 1e-15
    good = all(up(y[i] + up(up(up(H[i, 0] * X[0]) + up(H[i, 1] * X[1])) + up(H[i, 2] * X[2]))) <= X[i] for i in range(3))
    p = [I(np.array([CENTER[j]])) + I(-X[j], X[j]) for j in range(3)]
    _, i2 = flow2(p, n)
    z0, q, b = p
    S0 = 2 * z0.sq() - LAM * b - 2 * q * z0
    e = 2 * b.sq() - z0
    t2 = ((e.sq() - rat(5, 3) * S0).sqrt() - e) * rat(6, 5)
    return good and i1["ok"] and i2["ok"], dict(z0=z0, P0=q * z0, b=b, d=i2["d"], D=i2["D"], f1=i2["f1"], t=t2.sqrt(), S0=S0)


# ----------------------------------------------------------------------------------------------
# tests of the arithmetic and negative controls
# ----------------------------------------------------------------------------------------------


def arithmetic_test():
    """Random test of I and of the root map against exact rationals."""
    rng = np.random.default_rng(1)
    ok = True
    for _ in range(3000):
        s = 10.0 ** rng.integers(-12, 6, 4) * rng.normal(size=4)
        x, y = I(min(s[0], s[1]), max(s[0], s[1])), I(min(s[2], s[3]), max(s[2], s[3]))
        k = [Fr(int(v), 1000) for v in rng.integers(0, 1001, 2)]
        a = Fr(float(x.l)) + k[0] * (Fr(float(x.h)) - Fr(float(x.l)))
        c = Fr(float(y.l)) + k[1] * (Fr(float(y.h)) - Fr(float(y.l)))
        tests = [(x + y, a + c), (x - y, a - c), (x * y, a * c), (x.sq(), a * a), (-x, -a)]
        if c != 0 and (y.l > 0 or y.h < 0):
            tests.append((x / y, a / c))
        for r, e in tests:
            ok &= Fr(float(r.l)) <= e <= Fr(float(r.h))
        r = I(abs(x.l)).sqrt()
        ok &= Fr(float(r.l)) ** 2 <= Fr(float(abs(x.l))) <= Fr(float(r.h)) ** 2
    m = 4000
    bl = rng.uniform(.14, 3, m); bh = bl + rng.uniform(0, .3, m) * rng.integers(0, 2, m)
    t = rng.integers(0, 64, m) / 64.0
    zl = rng.uniform(-.25, .9, m); zh = zl + rng.uniform(0, .05, m)
    Pl = rng.uniform(0, .3, m) * rng.integers(0, 2, m); Ph = Pl + rng.uniform(0, .02, m)
    e = frange(t, t + 1 / 64, I(zl, zh).sq(), I(Pl, Ph), I(bl, bh))
    for _ in range(20):
        r = rng.uniform(0, 1, (4, m)) * (rng.uniform(0, 1, (4, m)) < .7)
        s, z, P, b = t + r[0] / 64, zl + r[1] * (zh - zl), Pl + r[2] * (Ph - Pl), bl + r[3] * (bh - bl)
        f = newton(b * b * s * s + z * z, 2 / (3 * 15 ** .5) * b, P)
        ok &= bool(np.all((f >= e.l * (1 - 1e-9)) & (f <= e.h * (1 + 1e-9))))
    return ok


def main():
    t0 = time.time()
    res = {}

    def say(n, ok, s):
        res[n] = bool(ok)
        print("CLAIM %d: %s  %s  (%.1f s)" % (n, "PASS" if ok else "FAIL", s, time.time() - t0), flush=True)

    ar = arithmetic_test()
    print("arithmetic test: %s" % ("PASS" if ar else "FAIL"))
    ok, s = claim1(WITNESS)
    say(1, ok, "a priori facts. " + s)
    tree = open(os.path.join(HERE, "exclusion_tree.txt")).read().strip()
    ok, s = claim2(tree)
    say(2, ok, "every minimizer has (z0,P0/z0,b) in the cube of radius 0.005. " + s)
    lo, hi = cube_grid(10)
    J, info = variational(lo, hi, 1024)
    H = dominated(J)
    v, rho = contracts(H)
    say(3, info["ok"] and v is not None,
        "residual map injective on the cube, max (Hv)_i/v_i = %.4f" % (rho if v is not None else np.nan))
    cz, cq, cb = [I(CUBE_LO[j], CUBE_HI[j]) for j in range(3)]
    S0 = 2 * cz.sq() - LAM * cb - 2 * cq * cz
    ok = info["ok"] and S0.h < 0 and info["first"] > .5 and info["amono"] > 0 and info["pmax"] < 0
    say(4, ok, "shape on the cube. S(0)<=%.4f, cap surely active up to t=%.4f, afterwards (b^2t^2+z^2)'>=%.4f and P'<=%.4f"
        % (S0.h, info["first"], info["amono"], info["pmax"]))
    ok, k = constants(H, 2048)
    ok = ok and k["d"].h[0] < .2492 and k["S0"].h[0] < 0
    say(5, ok, "d_* in %s, b_* in %s, t_* in %s, f_*(1) in %s, D in %s, z0 in %s, P0 in %s"
        % tuple(show(k[a], 6) for a in ("d", "b", "t", "f1", "D", "z0", "P0")))
    # negative controls, each of them must be rejected
    bad = {}
    bad["flat profile as witness"] = claim1([1000] * 100)[0]
    i = next(j for j, c in enumerate(tree) if c == "I")
    bad["cube leaf relabelled as excluded"] = claim2(tree[:i] + "5" + tree[i + 1:])[0]
    try:
        bad["truncated tree"] = claim2(tree[:-1])[0]
    except AssertionError:
        bad["truncated tree"] = False
    J1, _ = variational(np.array([[x] for x in CUBE_LO]), np.array([[x] for x in CUBE_HI]), 256)
    bad["cube without subdivision"] = contracts(dominated(J1))[0] is not None
    for a, x in bad.items():
        print("negative control, %s: %s" % (a, "ACCEPTED (error)" if x else "rejected as it must be"))
    good = ar and all(res.values()) and not any(bad.values())
    say(6, good, "all parts together: exactly one minimizer, equal to 1 on [0,t_*] and strictly decreasing after t_*")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
E
cat > work/fill.py <<'E'
import sys,numpy as np
exec(open('work/wit.py').read().split("fs,y=traj")[0])
def exact(*a):pass
fs,y=traj(.26693926,.34958235,.37270626)
w=[int(round(1000*x)) for x in fs.reshape(100,-1).mean(1)]
assert w[:70]==[1000]*70
s=open('out/verify.py').read().replace('WITNESS_TAIL',str(w[70:]).replace(', 5','\n                          , 5',0));open('out/verify.py','w').write(s);print(w[70:])
E
python3 -I work/fill.py; cd out; time OMP_NUM_THREADS=1 python3 -I verify.py
````

### TOOL RESULT  2026-12-27T18:11:59

````
Exit code 1
[997, 979, 957, 936, 913, 891, 868, 846, 823, 799, 776, 753, 729, 706, 682, 658, 635, 610, 586, 562, 537, 511, 485, 458, 430, 400, 368, 331, 287, 221]
arithmetic test: PASS
CLAIM 1: PASS  a priori facts. witness ratio 0.999760, lower bound for d 0.1305, M<1.1719, b in [0.1457,3.0545]  (0.3 s)
CLAIM 2: FAIL  every minimizer has (z0,P0/z0,b) in the cube of radius 0.005. 8885 leaves of the certificate, by kind {'0': 2184, '1': 2520, '2': 1942, '3': 1099, '4': 289, '5': 243, '6': 178, '7': 106, '8': 27, 'A': 273, 'I': 24}, 1088896 box steps  (25.2 s)
CLAIM 3: FAIL  residual map injective on the cube, max (Hv)_i/v_i = nan  (33.3 s)
CLAIM 4: PASS  shape on the cube. S(0)<=-0.0959, cap surely active up to t=0.6924, afterwards (b^2t^2+z^2)'>=0.1541 and P'<=-0.1160  (33.3 s)
CLAIM 5: PASS  d_* in [0.249161, 0.249158], b_* in [0.372824, 0.372588], t_* in [0.704601, 0.704740], f_*(1) in [0.159576, 0.159616], D in [0.897106, 0.897457], z0 in [0.266983, 0.266895], P0 in [0.093295, 0.093340]  (50.2 s)
negative control, flat profile as witness: rejected as it must be
negative control, cube leaf relabelled as excluded: rejected as it must be
negative control, truncated tree: rejected as it must be
negative control, cube without subdivision: rejected as it must be
CLAIM 6: FAIL  all parts together: exactly one minimizer, equal to 1 on [0,t_*] and strictly decreasing after t_*  (76.2 s)

real	1m16.313s
user	1m16.202s
sys	0m0.052s
````

### TOOL CALL Bash  2026-12-27T18:12:09

````
command:
cd /WORK/PC-9010765; python3 - <<'E'
import numpy as np
J=np.array([[-.1338,.2760,-.0034],[.0039,.2261,.1130],[.6463,-.0390,-.1844]])
Ji=np.round(np.linalg.inv(J),3).tolist();print(Ji)
s=open('out/verify.py').read()
i=s.index('JINV0 = ');j=s.index('\n',i)
s=s[:i]+'JINV0 = %s   # any fixed matrix is allowed'%Ji+s[j:]
s=s.replace("A = A + h * hull(I(t).sq(), I(u).sq()) * f2\n        B = B + h * Z.sq() * f2\n        D = D + h * F\n        # known","A = A + h * ((I(t).sq() + I(t) * u + I(u).sq()) / 3) * f2\n        B = B + h * Z.sq() * f2\n        D = D + h * F\n        # known")
open('out/verify.py','w').write(s)
E
cat > work/t2.py <<'E'
import sys,time,importlib.util,numpy as np
sp=importlib.util.spec_from_file_location('v','out/verify.py');v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
c=sys.argv[1];t=time.time()
if c=='J':
    J,info=v.variational(*v.cube_grid(int(sys.argv[2])),int(sys.argv[3]));H=v.dominated(J);r=v.contracts(H);print(info,H.round(3).tolist(),r,round(time.time()-t,1))
    if len(sys.argv)>4 and r[0] is not None:
        ok,k=v.constants(H,int(sys.argv[4]));print(ok,{a:v.show(x,8) for a,x in k.items()},round(time.time()-t,1))
else:
    lv=v.leaves(open('out/exclusion_tree.txt').read())
    for c in sys.argv[1]:
        lo,hi=lv[c];g=v.excluded_apriori(lo,hi) if c=='A' else v.excluded_flow(lo,hi,16<<int(c))
        print(c,lo.shape[1],'fail',(~g).sum(),round(time.time()-t,1))
        for j in np.where(~g)[0][:2]:print('   ',lo[:,j],hi[:,j])
E
export OMP_NUM_THREADS=1
(python3 -I work/t2.py A01234 & python3 -I work/t2.py 56 & python3 -I work/t2.py 7 & python3 -I work/t2.py 8 & python3 -I work/t2.py J 10 1024 2048 & python3 -I work/t2.py J 8 1024 & python3 -I work/t2.py J 8 512& wait)
````

### TOOL RESULT  2026-12-27T18:12:35

````
[[-1.443, 1.975, 1.237], [2.854, 1.04, 0.585], [-5.661, 6.701, -1.212]]
A 273 fail 0 0.0
0 2184 fail 0 0.2
1 2520 fail 0 0.5
2 1942 fail 0 1.1
3 1099 fail 0 2.0
4 289 fail 0 3.1
{'ok': True, 'first': 0.69140625, 'amono': 0.1520727372954713, 'pmax': -0.11572448516581273} [[0.315, 0.649, 0.125], [0.178, 0.36, 0.065], [0.961, 1.926, 0.37]] (None, None) 3.6
5 243 fail 0 1.7
6 178 fail 0 5.0
7 106 fail 0 5.9
{'ok': True, 'first': 0.6923828125, 'amono': 0.15329512473140341, 'pmax': -0.1159803563159637} [[0.292, 0.585, 0.105], [0.158, 0.326, 0.054], [0.867, 1.745, 0.309]] (array([0.33867645, 0.18253592, 1.        ]), np.float64(0.9208496832671115)) 7.1
8 27 fail 0 11.5
{'ok': True, 'first': 0.6923828125, 'amono': 0.15410935543194937, 'pmax': -0.11602687657365549} [[0.276, 0.527, 0.089], [0.143, 0.295, 0.045], [0.791, 1.584, 0.265]] (array([0.34005022, 0.18059826, 1.        ]), np.float64(0.8200891462520957)) 8.3
True {'z0': '[0.26691901, 0.26695951]', 'P0': '[0.09330729, 0.09332721]', 'b': '[0.37264723, 0.37276529]', 'd': '[0.24909735, 0.24919216]', 'D': '[0.89722367, 0.89743568]', 'f1': '[0.15955871, 0.15964678]', 't': '[0.70471497, 0.70507649]', 'S0': '[-0.10832795, -0.10822458]'} 25.3
````

### TOOL CALL Bash  2026-12-27T18:12:43

````
command:
cd /WORK/PC-9010765; cat > work/t3.py <<'E'
import sys,time,importlib.util,numpy as np
sp=importlib.util.spec_from_file_location('v','out/verify.py');v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
n=int(sys.argv[1]);t=time.time()
r,i=v.flow2([v.I(np.array([x])) for x in v.CENTER],n)
print(n,[(float(x.l[0]),float(x.h[0])) for x in r],'d width',float(i['d'].h[0]-i['d'].l[0]),round(time.time()-t,1))
E
export OMP_NUM_THREADS=1; for n in 256 512 1024 2048 4096; do python3 -I work/t3.py $n & done; wait
python3 -I -c "
import cProfile,pstats,sys
sys.argv=['x','256'];cProfile.run(open('work/t3.py').read(),'/tmp/claude_prof')
pstats.Stats('/tmp/claude_prof').sort_stats('tottime').print_stats(8)" | tail -14
````

### TOOL RESULT  2026-12-27T18:13:01

````
256 [(-3.5113937172551224e-06, 4.198200810969161e-06), (-8.056543056549074e-05, 7.27865996431182e-05), (-4.47095551795035e-05, 4.368420012927645e-05)] d width 8.179687565823546e-05 1.1
[1]   Done                    python3 -I work/t3.py $n
512 [(-8.607570263573021e-07, 1.0717482903856942e-06), (-2.059720409559874e-05, 1.9201103374347227e-05), (-1.1628053633652718e-05, 1.1505753366225507e-05)] d width 2.01211222635167e-05 2.1
[2]   Done                    python3 -I work/t3.py $n
1024 [(-2.1488705321310578e-07, 2.678953806712226e-07), (-5.234211161261884e-06, 5.1001642397408034e-06), (-3.06802835429998e-06, 2.9835147902640426e-06)] d width 5.013306767026604e-06 4.2
[3]   Done                    python3 -I work/t3.py $n
2048 [(-5.3920050641235525e-08, 6.673664190558401e-08), (-1.3219727458130277e-06, 1.3427535294069377e-06), (-8.06215730175808e-07, 7.62542270466016e-07)] d width 1.2519814335532065e-06 8.4
[4]-  Done                    python3 -I work/t3.py $n
4096 [(-1.3735574427713548e-08, 1.642477960272731e-08), (-3.232064731684138e-07, 3.5715024866711536e-07), (-2.1328345717330787e-07, 1.8862622601367737e-07)] d width 3.1267237757259814e-07 16.8
[5]+  Done                    python3 -I work/t3.py $n
   Ordered by: internal time
   List reduced from 725 to 8 due to restriction <8>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    65810    0.330    0.000    0.637    0.000 /WORK/PC-9010765/out/verify.py:49(__mul__)
   115235    0.221    0.000    0.221    0.000 /WORK/PC-9010765/out/verify.py:21(dn)
   115235    0.214    0.000    0.214    0.000 /WORK/PC-9010765/out/verify.py:16(up)
     3072    0.139    0.000    0.167    0.000 /WORK/PC-9010765/out/verify.py:120(newton)
    17155    0.136    0.000    0.208    0.000 /WORK/PC-9010765/out/verify.py:67(sq)
   189496    0.049    0.000    0.092    0.000 /WORK/PC-9010765/out/verify.py:30(__init__)
   309853    0.043    0.000    0.043    0.000 {built-in method numpy.asarray}
    19714    0.034    0.000    0.124    0.000 /WORK/PC-9010765/out/verify.py:42(__sub__)
````

### TOOL CALL Bash  2026-12-27T18:14:12

````
command:
cd /WORK/PC-9010765; cat >> notes.md <<'E'
- 18:55 out/verify.py works: claims 1-5 pass. JINV0 = inverse of plan J. rho=.82 (m=10,n=1024). flow2 is O(h^2).
- doing: two-stage constants, cheaper negative controls, src/cross_check.cpp (own directed-rounding B&B), src/random_test.py. Then proof.md etc.
- shape: on [t1,1] need a'>0,P'<0 for all boxes (code uses all boxes after first uncapped step).
E
python3 - <<'E'
s=open('out/verify.py').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a));s=s.replace(a,b)
r("""        if not np.all(cap):
            notcap_first = min(notcap_first, t)
            amono = min(amono, float((2 * b.sq() * T + 2 * Z * hull(w, w - h * g)).l[~cap].min()))
            pmax = max(pmax, float(hull(q, q - h * G).h[~cap].max()))
""","""        if not np.all(cap) or notcap_first < 1:              # from the first such step on, for all boxes
            notcap_first = min(notcap_first, t)
            amono = min(amono, float((2 * b.sq() * T + 2 * Z * hull(w, w - h * g)).l.min()))
            pmax = max(pmax, float(hull(q, q - h * G).h.max()))
""")
i=s.index("def constants(H, n):");j=s.index("# ----",i)
s=s[:i]+'''def localize(H, r):
    """Lemma 14. H bounds |J0inv J - 1| for the segment from the centre to the root. Returns X with
    |root - centre| <= X, or None."""
    y = np.array([float(sum((I(JINV0[i][j]) * r[j] for j in range(3)), I(0.0)).mag()[0]) for i in range(3)])
    X = np.linalg.solve(np.eye(3) - H, y) * (1 + 1e-6) + 1e-15
    good = all(up(y[i] + up(up(up(H[i, 0] * X[0]) + up(H[i, 1] * X[1])) + up(H[i, 2] * X[2]))) <= X[i] for i in range(3))
    return X if good and np.all(X > 0) and contracts(H)[0] is not None else None


def constants(H, n):
    r, i1 = flow2([I(np.array([x])) for x in CENTER], n)
    X = localize(H, r)                                       # first with H of the whole cube
    if X is None:
        return False, None
    c = np.array(CENTER)[:, None]
    J, i3 = variational(dn(c - up(X[:, None])), up(c + up(X[:, None])), 1024)
    H2 = dominated(J)                                        # then with H of the small box around the centre
    X = localize(H2, r)
    if X is None:
        return False, None
    p = [I(np.array([CENTER[j]])) + I(-X[j], X[j]) for j in range(3)]
    _, i2 = flow2(p, n)
    z0, q, b = p
    S0 = 2 * z0.sq() - LAM * b - 2 * q * z0
    e = 2 * b.sq() - z0
    t2 = ((e.sq() - rat(5, 3) * S0).sqrt() - e) * rat(6, 5)
    ok = i1["ok"] and i2["ok"] and i3["ok"]
    return ok, dict(z0=z0, P0=q * z0, b=b, d=i2["d"], D=i2["D"], f1=i2["f1"], t=t2.sqrt(), S0=S0)


'''+s[j:]
r('''    ok = ok and k["d"].h[0] < .2492 and k["S0"].h[0] < 0
    say(5, ok,''','''    ok = ok and k["d"].h[0] < .2492 and k["d"].l[0] > .13 and k["S0"].h[0] < 0
    say(5, ok,''')
r('''"d_* in %s, b_* in %s, t_* in %s, f_*(1) in %s, D in %s, z0 in %s, P0 in %s"
        % tuple(show(k[a], 6) for a in ("d", "b", "t", "f1", "D", "z0", "P0")))''','''"constants. " + ("" if k is None else "d_* in %s, b_* in %s, t_* in %s, f_*(1) in %s, D in %s, z0 in %s, P0 in %s"
        % tuple(show(k[a], 6) for a in ("d", "b", "t", "f1", "D", "z0", "P0"))))''')
r('''    i = next(j for j, c in enumerate(tree) if c == "I")
    bad["cube leaf relabelled as excluded"] = claim2(tree[:i] + "5" + tree[i + 1:])[0]
''','''    clo, chi = [np.array([[x] for x in s]) for s in (CUBE_LO, CUBE_HI)]
    bad["cube passed off as an excluded leaf"] = bool(np.any(excluded_flow(clo, chi, 512) | excluded_apriori(clo, chi)))
''')
r("bad[\"truncated tree\"] = claim2(tree[:-1])[0]","bad[\"truncated tree\"] = bool(leaves(tree[:-1]))")
r("variational(np.array([[x] for x in CUBE_LO]), np.array([[x] for x in CUBE_HI]), 256)","variational(clo, chi, 256)")
open('out/verify.py','w').write(s)
E
cat > out/src/cross_check.cpp <<'E'
// Independent cross-check of the exclusion part. Own branch and bound (no certificate is read), hardware directed
// rounding, root bounds by bisection on the sign of the cubic, unknown b replaced by its two ends separately.
// Build: g++ -O2 -frounding-math -o cross_check cross_check.cpp    Run: ./cross_check SLICE NSLICES
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
// upward rounding is on during the whole run. lower bounds are obtained as -(upper bound of the negative).
typedef double R;
static inline R ad(R a,R b){return a+b;} static inline R ml(R a,R b){return a*b;} static inline R dv(R a,R b){return a/b;}
static inline R adl(R a,R b){return -((-a)-b);} static inline R mll(R a,R b){return -((-a)*b);} static inline R dvl(R a,R b){return -((-a)/b);}
struct V{R l,h;};
static V add(V a,V b){return{adl(a.l,b.l),ad(a.h,b.h)};} static V neg(V a){return{-a.h,-a.l};}
static V mul(V a,V b){return{std::min({mll(a.l,b.l),mll(a.l,b.h),mll(a.h,b.l),mll(a.h,b.h)}),std::max({ml(a.l,b.l),ml(a.l,b.h),ml(a.h,b.l),ml(a.h,b.h)})};}
static V sqr(V a){R m=std::max(std::fabs(a.l),std::fabs(a.h)),k=a.l>0?a.l:a.h<0?-a.h:0;return{mll(k,k),ml(m,m)};}
static V pt(R x){return{x,x};}
static V Lam; // lambda = 2/(3 sqrt 15) = sqrt(4/135)
static const R dh=0.24920000000000003,dl=0.13; // floats at or outside the proved bounds
// sign of 2 a f^3 - lb f^2 - 2P : upper value and lower value
static R cu(R f,R a,R lb,R P){return ad(ml(ml(f,f),ad(ml(ml(2,a),f),-lb)>0?ad(ml(ml(2,a),f),-lb):0),
   ad(ad(ml(ml(2,a),f),-lb)>0?0:-mll(mll(f,f),-ad(ml(ml(2,a),f),-lb)),-2*P));}
static R clo(R f,R a,R lb,R P){R k=adl(mll(mll(2,a),f),-lb);if(k<=0)return -1;return adl(mll(mll(f,f),k),-2*P);}
static R fdown(R a,R lb,R P){if(cu(1,a,lb,P)<=0)return 1;R x=0,y=1;for(int i=0;i<34;i++){R m=.5*(x+y);if(cu(m,a,lb,P)<=0)x=m;else y=m;}return x;}
static R fup(R a,R lb,R P){R x=0,y=1;for(int i=0;i<34;i++){R m=.5*(x+y);if(clo(m,a,lb,P)>=0)y=m;else x=m;}return y;}
struct Bx{R l[3],h[3];int dep;};
static bool pre(const Bx&x){ // relations between z0,q,b for a minimizer (Lemma 7), only d<=dh, d>=dl are used
  V pi={3.141592653589793,3.1415926535897936};R s135=std::sqrt(135.0);R s135l=std::nextafter(s135,0.0);
  R third=dvl(1,3);R Ml=adl(x.l[0],dl),Mh=ad(x.h[0],dh);R D=1;
  for(int i=0;i<30;i++){R c=adl(third,-ml(dh,D));R g=ml(dv(pi.h,s135l),ad(1,dv(ml(dh,std::sqrt(D)),c)));D=std::min(D,dv(g,Ml));}
  R Dm=dvl(dvl(4,9),Mh);if(Dm>D)return true;
  R c=adl(third,-ml(dh,D));
  R sl=adl(1,-std::sqrt(ad(1,-Dm)));if(sl>0){R A=mll(mll(mll(sl,sl),sl),adl(dvl(4,3),-sl));if(A>0&&x.l[2]>dv(ml(Lam.h,Dm),2*A))return true;}
  if(x.h[2]<dvl(2*mll(c,c),ml(Lam.h,D)))return true;
  R p=dvl(adl(adl(.5,-dh),-dv(1,mll(270,mll(c,c)))),ml(8,ml(Mh,Mh)));return ml(x.h[1],x.h[0])<p;}
static bool contradiction(const Bx&x,int n){
  V z={x.l[0],x.h[0]},P=mul({x.l[1],x.h[1]},z),b={x.l[2],x.h[2]},w={0,0},q={0,0},A={0,0},B={0,0},D={0,0};V h=pt(1.0/n),hh=pt(.5/n);V hl={Lam.l/2,Lam.h/2};
  for(int i=0;i<n;i++){V t=pt(double(i)/n),u=pt(double(i+1)/n);R v=double(n-i-1)/n;
    V Z={-dh,z.h},Q={std::max(0.0,add(pt(P.l),mul(h,add(pt(q.l),neg(mul(hh,pt(std::max(z.h,0.0))))))).l),P.h};if(Q.l>Q.h)Q.l=Q.h;
    V F={0,1};V t2=sqr(t),u2=sqr(u);
    for(int k=0;k<3;k++){V z2=sqr(Z);R lo=1,hi=0;
      for(int e=0;e<2;e++){R bb=e?b.h:b.l;V b2=sqr(pt(bb)),lb=mul(Lam,pt(bb));lo=std::min(lo,fdown(ad(ml(b2.h,u2.h),z2.h),lb.l,Q.l));}
      hi=k<2?1:fup(adl(mll(sqr(pt(b.l)).l,t2.l),z2.l),ml(Lam.h,b.h),Q.h);
      F={lo,std::max(lo,hi)};if(lo<=0)return false;
      Z.l=std::max(-dh,add(pt(z.l),mul(h,add(pt(w.l),neg(mul(hh,pt(dv(1,lo))))))).l);if(Z.l>Z.h)Z.l=Z.h;}
    V g={dvl(1,F.h),dv(1,F.l)},f2=sqr(F),G=mul(f2,Z);
    z=add(z,mul(h,add(w,neg(mul(hh,g)))));w=add(w,neg(mul(h,g)));P=add(P,mul(h,add(q,neg(mul(hh,G)))));q=add(q,neg(mul(h,G)));
    A=add(A,mul(mul(h,{t2.l,u2.h}),f2));B=add(B,mul(mul(h,sqr(Z)),f2));D=add(D,mul(h,F));
    if(z.h<-dh||P.h<0)return true;z.l=std::max(z.l,-dh);P.l=std::max(P.l,0.0);q.h=std::min(q.h,0.0);w.h=std::min(w.h,0.0);
    R Dm=ad(D.h,v);if(mll(b.l,A.l)>ml(hl.h,Dm))return true;if(B.l>ml(b.h,ml(hl.h,Dm)))return true;
    if(v>0){V vv=pt(v);w.l=std::max(w.l,mul(add(add(pt(mll(v,v)/2),pt(-dh)),pt(-z.h)),{dvl(1,v),dv(1,v)}).l);
      q.l=std::max(q.l,-ad(dv(P.h,v),ml(dh,v)/2));q.h=std::min(q.h,ad(ml(std::max(z.h,0.0),v)/2,-dvl(P.l,v)));if(w.l>w.h||q.l>q.h)return true;}
  }
  if(z.l>-dl||P.l>0)return true;if(ml(b.h,A.h)<mll(hl.l,D.l))return true;if(B.h<mll(b.l,mll(hl.l,D.l)))return true;return false;}
int main(int c,char**v){int s=atoi(v[1]),N=atoi(v[2]);fesetround(FE_UPWARD);
  volatile R four=4,h135=135;Lam.h=std::sqrt(four/h135);Lam.l=std::nextafter(std::nextafter(std::nextafter(Lam.h,0.0),0.0),0.0);
  const R C[3]={.26693926,.34958235,.37270626},rad=.00499;std::vector<Bx> st;long lf=0,in=0,steps=0;
  R lo=.25,hi=1.05;R a=lo+(hi-lo)*s/N,b=s+1==N?hi:lo+(hi-lo)*(s+1)/N;st.push_back({{s?a:lo,0,.14},{b,.5,3.1},0});
  while(!st.empty()){Bx x=st.back();st.pop_back();if(x.dep>70||lf>3000000){printf("FAIL stuck z0 %g q %g b %g\n",x.l[0],x.l[1],x.l[2]);return 1;}
    if(pre(x)){lf++;continue;}bool ins=true;for(int j=0;j<3;j++)ins=ins&&x.l[j]>C[j]-rad&&x.h[j]<C[j]+rad;if(ins){in++;continue;}
    R sc[3]={1,.7,.35/x.h[2]},wd=0;int k=0;for(int j=0;j<3;j++){R q=(x.h[j]-x.l[j])*sc[j];if(q>wd){wd=q;k=j;}}
    int n=16;while(n<2/wd&&n<4096)n*=2;steps+=n;if(contradiction(x,n)){lf++;continue;}
    R m=.5*(x.l[k]+x.h[k]);Bx p=x,r=x;p.h[k]=m;r.l[k]=m;p.dep=r.dep=x.dep+1;st.push_back(p);st.push_back(r);}
  printf("slice %d of %d: everything outside the cube excluded, %ld leaves, %ld inside, %ld steps\n",s,N,lf,in,steps);return 0;}
E
g++ -O2 -frounding-math -o work/cross out/src/cross_check.cpp 2>&1 | head
export OMP_NUM_THREADS=1
(for s in 0 1 2 3 4 5 6 7; do (timeout 100 ./work/cross $s 8 > work/cross_$s.log 2>&1; echo "exit $?" >>work/cross_$s.log) & done; (cd out; time python3 -I verify.py) & wait); cat work/cross_*.log
````

### TOOL RESULT  2026-12-27T18:15:11

````
arithmetic test: PASS
CLAIM 1: PASS  a priori facts. witness ratio 0.999760, lower bound for d 0.1305, M<1.1719, b in [0.1457,3.0545]  (0.3 s)
CLAIM 2: PASS  every minimizer has (z0,P0/z0,b) in the cube of radius 0.005. 8885 leaves of the certificate, by kind {'0': 2184, '1': 2520, '2': 1942, '3': 1099, '4': 289, '5': 243, '6': 178, '7': 106, '8': 27, 'A': 273, 'I': 24}, 1088896 box steps  (25.2 s)
CLAIM 3: PASS  residual map injective on the cube, max (Hv)_i/v_i = 0.8201  (33.3 s)
CLAIM 4: PASS  shape on the cube. S(0)<=-0.0959, cap surely active up to t=0.6924, afterwards (b^2t^2+z^2)'>=0.1425 and P'<=-0.1160  (33.3 s)
CLAIM 5: PASS  constants. d_* in [0.249134, 0.249156], b_* in [0.372694, 0.372719], t_* in [0.704858, 0.704934], f_*(1) in [0.159593, 0.159613], D in [0.897304, 0.897356], z0 in [0.266934, 0.266944], P0 in [0.093315, 0.093320]  (55.2 s)
negative control, flat profile as witness: rejected as it must be
negative control, cube passed off as an excluded leaf: rejected as it must be
negative control, truncated tree: rejected as it must be
negative control, cube without subdivision: rejected as it must be
CLAIM 6: PASS  all parts together: exactly one minimizer, equal to 1 on [0,t_*] and strictly decreasing after t_*  (57.8 s)

real	0m57.904s
user	0m57.805s
sys	0m0.040s
slice 0 of 8: everything outside the cube excluded, 1918 leaves, 25 inside, 2982640 steps
exit 0
slice 1 of 8: everything outside the cube excluded, 757 leaves, 0 inside, 123504 steps
exit 0
slice 2 of 8: everything outside the cube excluded, 1021 leaves, 0 inside, 203088 steps
exit 0
slice 3 of 8: everything outside the cube excluded, 1136 leaves, 0 inside, 257648 steps
exit 0
slice 4 of 8: everything outside the cube excluded, 1233 leaves, 0 inside, 300272 steps
exit 0
slice 5 of 8: everything outside the cube excluded, 1419 leaves, 0 inside, 369456 steps
exit 0
slice 6 of 8: everything outside the cube excluded, 1508 leaves, 0 inside, 419312 steps
exit 0
slice 7 of 8: everything outside the cube excluded, 431 leaves, 0 inside, 105712 steps
exit 0
````

### TOOL CALL Bash  2026-12-27T18:15:43

````
command:
cd /WORK/PC-9010765; sed -i 's/K\/wd&&lev<8)/K\/wd\&\&lev<6)/; s/^\/\/ verify.py re-checks.*$/&\n\/\/ Build: g++ -O2 -o gen gen.cpp   Run: .\/gen 60 2 .005 .005 .005 ..\/exclusion_tree.txt/' out/src/gen.cpp; g++ -O2 -o work/gen out/src/gen.cpp && ./work/gen 60 2 .005 .005 .005 out/exclusion_tree.txt | tee out/runs/gen.log
cat > out/src/random_test.py <<'E'
"""Independent float tests of the final statement and of the enclosures. Not part of the proof.
Run from out/:  python3 -I src/random_test.py starts SEED   |  jacobian SEED  |  root SEED"""
import sys, os, importlib.util
import numpy as np
LAM = 2 / (3 * 15 ** .5)
C = np.array([.26693926, .34958235, .37270626])
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def checker():
    sp = importlib.util.spec_from_file_location("verify", os.path.join(OUT, "verify.py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def rk4(p, n=1000):
    """Residuals and profile for many parameter triples p (3,N), written without using the checker."""
    z0, q, b = p
    y = np.array([z0, 0 * z0, q * z0, 0 * z0, 0 * z0, 0 * z0, 0 * z0])

    def fr(t, z, P):
        lo, hi = np.zeros_like(z), np.ones_like(z)
        P = np.maximum(P, 0)
        a = b * b * t * t + z * z
        for _ in range(45):
            m = .5 * (lo + hi)
            c = 2 * a * m ** 3 - LAM * b * m * m - 2 * P > 0
            hi, lo = np.where(c, m, hi), np.where(c, lo, m)
        return hi

    def F(t, y):
        f = fr(t, y[0], y[2])
        return np.array([y[1], -1 / f, y[3], -f * f * y[0], t * t * f * f, y[0] ** 2 * f * f, f])
    h = 1 / n
    prof = []
    for i in range(n):
        t = i * h
        k1 = F(t, y); prof.append(k1[6])
        k2 = F(t + h / 2, y + h / 2 * k1); k3 = F(t + h / 2, y + h / 2 * k2); k4 = F(t + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.array([y[2], b * y[4] - LAM / 2 * y[6], y[5] / b - LAM / 2 * y[6]]), np.array(prof), y


mode, seed = sys.argv[1], int(sys.argv[2])
rng = np.random.default_rng(seed)
if mode == "starts":
    # minimise log(135 A B(d)/D^2) at d = 0.249145 over 200 bins, no order imposed. The minimum should be 0 at f_*.
    from scipy.optimize import minimize
    _, pr, _ = rk4(C[:, None], 2000)
    n, d = 200, .249145
    fs = pr[:, 0].reshape(n, -1).mean(1)
    t = (np.arange(n) + .5) / n
    K = (1 - np.maximum.outer(t, t)) / n

    def fun(x):
        f = np.exp(x)
        z = K @ (1 / f) - d
        A, B, D = np.mean(t * t * f * f), np.mean(f * f * z * z), f.mean()
        g = 2 * t * t * f * f / A / n + (2 * f * f * z * z / n - 2 * (K @ (f * f * z)) / n / f) / B - 2 * f / D / n
        return np.log(135 * A * B / D ** 2), g
    v, r = [], []
    for s in range(60):
        kind = s % 3
        x = [np.log(rng.uniform(.05, 1, n)), np.repeat(np.log(rng.uniform(.05, 1, 10)), n // 10),
             np.log(np.clip(.05 + rng.uniform(0, 1) * t ** rng.uniform(.2, 3), .02, 1))][kind]
        s = minimize(fun, x, jac=True, method="L-BFGS-B", bounds=[(-6, 0)] * n, options=dict(maxiter=5000, maxfun=20000, ftol=1e-15, gtol=1e-9))
        v.append(s.fun); r.append(np.sqrt(np.mean((np.exp(s.x) - fs) ** 2)))
    print("starts: 60 random starts, final log ratio in [%.2e, %.2e], L2 distance to f_* at most %.2e" % (min(v), max(v), max(r)))
elif mode == "jacobian":
    v = checker()
    J, _ = v.variational(*v.cube_grid(10), 1024)
    H = v.dominated(J)
    p, q = [C[:, None] + .005 * rng.uniform(-1, 1, (3, 2000)) for _ in range(2)]
    dr = rk4(p)[0] - rk4(q)[0]
    e = np.abs(np.array(v.JINV0) @ dr - (p - q))
    print("jacobian: 2000 random pairs in the cube, max of |J0inv dr - dp|/(H|dp|) = %.4f (must be below 1)" % np.max(e / (H @ np.abs(p - q))))
else:
    import mpmath as mp
    mp.mp.dps = 50
    v = checker()
    lam = 2 / (3 * mp.sqrt(15))
    assert mp.mpf(float(v.LAM.l)) < lam < mp.mpf(float(v.LAM.h)) and mp.mpf(float(v.PI.l)) < mp.pi < mp.mpf(float(v.PI.h))
    bad = 0; wid = 0; N = 3000
    bl = rng.uniform(.14, 3.1, N); bh = bl + rng.uniform(0, .5, N) * rng.integers(0, 2, N)
    t = rng.integers(0, 64, N) / 64.; w = np.where(rng.integers(0, 2, N) > 0, 1 / 64, 0)
    zl = np.where(rng.uniform(size=N) < .2, 1e-9, 1) * rng.uniform(-.25, 1.05, N); zh = zl + rng.uniform(0, .05, N) * rng.integers(0, 2, N)
    zl[:30] = zh[:30] = 0
    Pl = 10. ** rng.uniform(-18, -.3, N) * rng.integers(0, 2, N); Ph = Pl * (1 + rng.uniform(0, 1, N) * rng.integers(0, 2, N))
    e = v.frange(t, t + w, v.I(zl, zh).sq(), v.I(Pl, Ph), v.I(bl, bh))
    for i in range(N):
        for _ in range(6):
            s, z, P, b = [mp.mpf(a) + (mp.mpf(c) - mp.mpf(a)) * mp.mpf(k) for (a, c), k in zip(
                [(t[i], t[i] + w[i]), (zl[i], zh[i]), (Pl[i], Ph[i]), (bl[i], bh[i])], np.clip(rng.uniform(-.5, 1.5, 4), 0, 1).tolist())]
            a, lb = b * b * s * s + z * z, lam * b
            G = lambda f: 2 * a * f ** 3 - lb * f * f - 2 * P
            if G(mp.mpf(1)) <= 0:
                ok = e.h[i] == 1 and e.l[i] <= 1
            else:                                   # lower end below the root, upper end above it
                ok = G(mp.mpf(e.l[i])) <= 0 and (e.h[i] == 1 or G(mp.mpf(e.h[i])) >= 0)
            bad += not ok
    print("root: %d random root enclosures tested at 6 points with 50 digits, %d violations" % (N, bad))
    assert bad == 0
E
export OMP_NUM_THREADS=1; cd out
(python3 -I verify.py > check_output.txt 2>&1; echo "exit $?") & for a in "starts 1" "starts 2" "jacobian 1" "root 1"; do (timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?") & done; wait; tail -n 4 ../work/rt_*.log; cat check_output.txt
````

### TOOL CALL Bash  2026-12-27T18:15:46

````
command:
cd /WORK/PC-9010765; T=/TOOLS; date -u
(python3 -I $T/list_issues.py PC-9010765 | head -8; python3 -I $T/list_issues.py PC-9010765 --comments 10765 2>&1 | tail -c 900) & (timeout 90 python3 -I $T/list_citing.py 1810.11286 --grep reverse,optimal,longitudinal,unique 2>&1 | head -30) & (curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/DelicateNorman/emittance-barrier/commits?per_page=5' | grep -E '"(sha|date)"' | head -8) & wait
````

### TOOL CALL WebSearch  2026-12-27T18:15:46

````
query:
uniqueness of optimal longitudinal bending field profile minimum emittance reverse bend variational proof peak field cap storage ring

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T18:15:47

````
query:
doctoral thesis longitudinal gradient bend optimal field profile theoretical minimum emittance reverse bending angle optimization

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T18:15:48

````
query:
github.io OR zenodo "reverse bend" "minimum emittance" universal field profile asymptotic large peak field unique minimizer

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T18:15:49

````
query:
uniqueness of minimizer nonconvex nonlocal functional density constraint 0<f<=1 reciprocal kernel 1/f computer-assisted proof shooting interval arithmetic global minimizer

mode:
standard
````

### TOOL RESULT  2026-12-27T18:16:26

````
bad=0 tested=17901 leaves=8795 apriori=273 inside=39 maxdepth=36 leafsteps=1053312 time=1.0
25 10586 1448 7840 0 3411 80 147 
root 1 exit 0
starts 1 exit 0
starts 2 exit 0
jacobian 1 exit 0
exit 0
[1]   Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" )
[2]   Done                    ( timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?" )
[3]   Done                    ( timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?" )
[4]-  Done                    ( timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?" )
[5]+  Done                    ( timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?" )
==> ../work/rt_jacobian_1.log <==
jacobian: 2000 random pairs in the cube, max of |J0inv dr - dp|/(H|dp|) = 0.1069 (must be below 1)

==> ../work/rt_root_1.log <==
root: 3000 random root enclosures tested at 6 points with 50 digits, 0 violations

==> ../work/rt_starts_1.log <==
starts: 60 random starts, final log ratio in [6.52e-05, 6.52e-05], L2 distance to f_* at most 3.59e-04

==> ../work/rt_starts_2.log <==
starts: 60 random starts, final log ratio in [6.52e-05, 6.52e-05], L2 distance to f_* at most 3.59e-04
arithmetic test: PASS
CLAIM 1: PASS  a priori facts. witness ratio 0.999760, lower bound for d 0.1305, M<1.1719, b in [0.1457,3.0545]  (0.3 s)
CLAIM 2: PASS  every minimizer has (z0,P0/z0,b) in the cube of radius 0.005. 9107 leaves of the certificate, by kind {'0': 2184, '1': 2520, '2': 1942, '3': 1099, '4': 310, '5': 321, '6': 419, 'A': 273, 'I': 39}, 1053312 box steps  (8.4 s)
CLAIM 3: PASS  residual map injective on the cube, max (Hv)_i/v_i = 0.8201  (16.5 s)
CLAIM 4: PASS  shape on the cube. S(0)<=-0.0959, cap surely active up to t=0.6924, afterwards (b^2t^2+z^2)'>=0.1425 and P'<=-0.1160  (16.5 s)
CLAIM 5: PASS  constants. d_* in [0.249134, 0.249156], b_* in [0.372694, 0.372719], t_* in [0.704858, 0.704934], f_*(1) in [0.159593, 0.159613], D in [0.897304, 0.897356], z0 in [0.266934, 0.266944], P0 in [0.093315, 0.093320]  (38.4 s)
negative control, flat profile as witness: rejected as it must be
negative control, cube passed off as an excluded leaf: rejected as it must be
negative control, truncated tree: rejected as it must be
negative control, cube without subdivision: rejected as it must be
CLAIM 6: PASS  all parts together: exactly one minimizer, equal to 1 on [0,t_*] and strictly decreasing after t_*  (41.1 s)
````

### TOOL RESULT  2026-12-27T18:16:32

````
Sun Dec 27 18:16:26 UTC 2026
[{"sha":"af92053fbab1c15270118b4c67f8f558750d2902","node_id":"C_kwDOWj0l5doAKGFmOTIwNTNmYmFiMWMxNTI3MDExOGI0YzY3ZjhmNTU4NzUwZDI5MDI","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T15:57:41Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T15:57:41Z"},"message":"Ask about universal main-field selection and bound optimal reverse bending in drift optics","tree":{"sha":"f4cfa67947660bf62c698b098402772074440fc1","url":"https://api.github.com/repos/DelicateNorman/emittance-barrier/git/trees/f4cfa67947660bf62c698b098402772074440fc1"},"url":"https://api.github.com/repos/DelicateNorman/emittance-barrier/git/commits/af92053fbab1c15270118b4c67f8f558750d2902","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/emittance-barrier/commits/af92053fbab1c15270118b4c67f8f558750d2902","html_url":"https://github.com/DelicateNorman/emittance-barrier/commit/af92053fbab1c15270118b4c67f8f558750d2902","comments_url":"https://api.github.com/repos/DelicateNorman/emittance-barrier/commits/af92053fbab1c15270118b4c67f8f558750d2902/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"parents":[]}]
0 issue(s) name PC-9010765
0 issue(s) name PC-9010765
[1]   Done                    ( python3 -I $T/list_issues.py PC-9010765 | head -8; python3 -I $T/list_issues.py PC-9010765 --comments 10765 2>&1 | tail -c 900 )
[3]+  Done                    ( curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/DelicateNorman/emittance-barrier/commits?per_page=5' | grep -E '"(sha|date)"' | head -8 )
== public issues that name 1810.11286: 0
== papers that cite 1810.11286: 35, 2 with reverse/optimal/longitudinal/unique
  2023-06-01  Electromagnetic design study of a superconducting longitudinal gradient bend magnet based on the HALF storage ring  10.1088/1748-0221/18/06/P06003
  2021
[... 279 more characters cut ...]
````

### TOOL RESULT  2026-12-27T18:16:37

````
Web search results for query: "uniqueness of minimizer nonconvex nonlocal functional density constraint 0<f<=1 reciprocal kernel 1/f computer-assisted proof shooting interval arithmetic global minimizer"

Links: [{"title":"Uniqueness of Ground State Solutions for a Defocusing Hartree Equation via Inverse Optimal Problems","url":"https://arxiv.org/html/2601.14591v1"},{"title":"Uniqueness and radial symmetry of minimizers for a nonlocal variational problem","url":"https://arxiv.org/pdf/1706.04070"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.14591"},{"title":"Uniqueness of the minimizer for a random nonlocal functional with double-well potential in $d\\le2$","url":"https://arxiv.org/pdf/1308.5391"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10065785"},{"title":"Localization for nonlocal gradient-based optimal control problems","url":"https://arxiv.org/pdf/2605.09220"},{"title":"A Nonlocal $p$-Laplacian Interface Model with Sharp Interface","url":"https://arxiv.org/pdf/2606.00594"},{"title":"Continuity and density results for a one-phase nonlocal free boundary problem","url":"https://arxiv.org/pdf/1504.05569"},{"title":"On the existence and boundedness of minimizing measures for a general form of non-local energies","url":"https://arxiv.org/pdf/2205.09412"},{"title":"Minimization problems involving nonlocal functionals: nonlocal minimal surfaces and a free boundary problem","url":"https://arxiv.org/pdf/1811.09746"}]

The search didn't find the specific setup you described (a reciprocal kernel 1/f, a 0<f≤1 density constraint, shooting methods, or interval-arithmetic proofs of a global minimizer). The closest hit is a paper by Orlando Lopes on uniqueness and radial symmetry of minimizers for a nonlocal variational problem. It treats an admissible set with a pointwise upper bound M and a fixed mass, which is structurally similar to a density constraint. Its uniqueness argument rests on showing the energy is convex on that admissible set, and the author notes that computer assistance was used to construct certain radially symmetric minimizers in one case. That paper is the most relevant lead.

Two other results are related but less close. A 2022 arXiv paper on minimizing measures for general nonlocal energies also proves uniqueness up to translation by leaning on convexity, and it notes that an earlier work by Carrillo and Shu obtained similar uniqueness results for local minimizers. A 2026 arXiv paper on a defocusing Hartree equation proves uniqueness of a minimizer for an inverse optimal problem, but it explicitly notes that the energy there is nonconvex, so it uses a different route.

For the reciprocal-kernel and shooting/interval-arithmetic angle, a follow-up search with terms like "rigorous numerics minimizer nonlocal energy" or "Lopes computer-assisted nonlocal minimizer" would likely be more productive. I haven't verified any of these sources beyond the snippets above.


````

### TOOL RESULT  2026-12-27T18:16:38

````
Web search results for query: "uniqueness of optimal longitudinal bending field profile minimum emittance reverse bend variational proof peak field cap storage ring"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1812.07125v1"},{"title":"Numerical optimization of a low emittance lattice cell","url":"https://arxiv.org/pdf/1812.07125"},{"title":"cern.ch","url":"https://accelconf.web.cern.ch/IPAC10/papers/thpe039.pdf"},{"title":"kek.jp","url":"https://epaper.kek.jp/e02/PAPERS/WEPLE001.pdf"},{"title":"jacow.org","url":"https://jacow.org/e02/papers/WEPLE001.pdf"},{"title":"Modeling and Particle Tracking through Longitudinal Gradient Bending Magnets","url":"https://arxiv.org/pdf/1510.07393"},{"title":"Numerical optimization of a low emittance lattice cell","url":"https://ar5iv.labs.arxiv.org/html/1812.07125"},{"title":"Optimal dipole-field profiles for emittance reduction in storage rings","url":"https://libmast.utm.my/Record/doaj.art-4685f95210834684843735e67fb810c6"},{"title":"Low emittance lattice design from first principles: reverse bending and longitudinal gradient bends","url":"https://arxiv.org/pdf/1810.11286"},{"title":"Physics > Accelerator Physics","url":"https://arxiv.org/abs/1504.01038v1"}]

The search didn't turn up a paper that proves uniqueness of the optimal bending profile or handles a peak-field cap directly. It did surface related variational work.

- **Arbitrary-profile optimization:** Wang, Wang and Peng (IPAC10) treat nonuniform dipoles by discretizing the bending curvature into slices and running a multi-objective optimization. They report that the emittance can approach zero mathematically, limited in practice by field strength. ([cern.ch](https://accelconf.web.cern.ch/IPAC10/papers/thpe039.pdf))
- **Variational TME bend:** Guo and Raubenheimer (SLAC, KEK/PAC-era paper WEPLE001) find a variational bend of roughly the form 1/ρ = b/(a+s). They set the bend-field ratio around 3 in one example and note that the minimum I5/I2 is limited by the ratio of maximum to average field. ([kek.jp](https://epaper.kek.jp/e02/PAPERS/WEPLE001.pdf), [jacow.org](https://jacow.org/e02/papers/WEPLE001.pdf))
- **Reverse bends and LGB shapes:** A first-principles study (arXiv:1810.11286) searches over field shapes with a local optimization and finds that for sensible phase advances (2φ < π), no optimized shape reaches a TME emittance ratio of 2 or below. ([arxiv.org](https://arxiv.org/pdf/1810.11286))
- **Cell-level optimization:** Zhang and Huang (arXiv:1812.07125) numerically optimize dipole and quadrupole distributions in a lattice cell and find the cell tends to split into two identical cells as the quadrupole gradient grows. This is numerical, not a proof. ([arxiv.org](https://arxiv.org/abs/1812.07125v1))
- **Closed-form case:** A paper on linearly varied bending radius (arXiv:1504.01038) derives an expansion of the minimum emittance in the bending angle, with the leading term giving the TME result. ([arxiv.org](https://arxiv.org/abs/1504.01038v1))

For a uniqueness argument with a peak-field constraint, the 1810.11286 paper (which discusses the constraint and field-enhancement factors) and the Wang et al. paper are the most likely starting points. Checking their appendices would be the next step.


````

### TOOL RESULT  2026-12-27T18:16:38

````
Web search results for query: "doctoral thesis longitudinal gradient bend optimal field profile theoretical minimum emittance reverse bending angle optimization"

Links: [{"title":"Physics > Accelerator Physics","url":"https://arxiv.org/abs/1810.11286v1"},{"title":"s3.cern.ch","url":"https://s3.cern.ch/inspire-prod-files-5/5f76e03e50abcb3241f2a8445d09ddf8"},{"title":"accelconf.web.cern.ch","url":"https://accelconf.web.cern.ch/ipac2022/papers/mooysp1.pdf"},{"title":"kek.jp","url":"https://epaper.kek.jp/e02/PAPERS/WEPLE001.pdf"},{"title":"Modeling and Particle Tracking through Longitudinal Gradient Bending Magnets","url":"https://arxiv.org/pdf/1510.07393"},{"title":"Physics > Accelerator Physics","url":"https://arxiv.org/abs/1504.01038v1"},{"title":"Numerical optimization of a low emittance lattice cell","url":"https://arxiv.org/pdf/1812.07125"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1812.07125v1"},{"title":"WG131 TALK","url":"https://accelconf.web.cern.ch/fls06/TALKS/WG131_TALK.PDF"},{"title":"Low emittance lattice design from first principles: reverse bending and longitudinal gradient bends","url":"https://arxiv.org/pdf/1810.11286"}]

I ran one search and didn't find a doctoral thesis matching the query. The results are mostly journal and conference papers on the same topic.

- **Combined reverse bends and gradient bends:** An arXiv paper on first-principles low-emittance design reports that combining longitudinal gradient bends with reverse bends can reach lower emittance at moderate focusing than the standard theoretical minimum emittance cell. Gradient bends alone give only a modest gain. ([arxiv.org/abs/1810.11286](https://arxiv.org/abs/1810.11286v1))
- **Analytic closed form:** A 2015 arXiv study derives the minimum emittance for a dipole whose bending radius varies linearly, expressed as a power series in the bending angle. The leading term recovers the standard theoretical minimum emittance, and the higher-order terms show when emittance can drop below that value. ([arxiv.org/abs/1504.01038v1](https://arxiv.org/abs/1504.01038v1))
- **Optimal field profile:** Guo and Raubenheimer's SLAC work uses a variational bend with an approximately 1/(a+s) curvature profile and finds the minimum emittance is lowered without adding dipoles. ([epaper.kek.jp/e02/PAPERS/WEPLE001.pdf](https://epaper.kek.jp/e02/PAPERS/WEPLE001.pdf)) A SPEAR3 study with stepwise gradient dipoles reports an emittance about a quarter of the homogeneous theoretical-minimum-emittance dipole at one optimum. ([s3.cern.ch SLAC-PUB-16390](https://s3.cern.ch/inspire-prod-files-5/5f76e03e50abcb3241f2a8445d09ddf8))
- **Numerical optimization of cells:** Zhang and Huang numerically optimize the dipole and quadrupole distributions within a lattice cell to minimize natural emittance, and report that the optimized cell splits into two similar cells when quadrupole gradient is increased. ([arxiv.org/abs/1812.07125v1](https://arxiv.org/abs/1812.07125v1))
- **Practical modeling caveat:** A separate paper notes that a physical gradient magnet will have field components beyond the bending field, which simple stacks of uniform dipoles do not capture. ([arxiv.org/pdf/1510.07393](https://arxiv.org/pdf/1510.07393))

For a thesis specifically, a follow-up search on university repositories or the author names above (Guo, Streun, Zhang, Huang) might help.


````

### TOOL RESULT  2026-12-27T18:16:38

````
Web search results for query: "github.io OR zenodo "reverse bend" "minimum emittance" universal field profile asymptotic large peak field unique minimizer"

Links: [{"title":"Physics > Accelerator Physics","url":"https://arxiv.org/abs/1810.11286v1"},{"title":"www.osti.gov","url":"https://www.osti.gov/servlets/purl/1379946"},{"title":"2y9b ms8h","url":"https://journals.aps.org/prab/pdf/10.1103/2y9b-ms8h"},{"title":"cern.ch","url":"https://accelconf.web.cern.ch/napac2016/papers/wepob01.pdf"},{"title":"Physics > Accelerator Physics","url":"https://arxiv.org/abs/1504.01038v1"},{"title":"inspirehep.net","url":"https://inspirehep.net/files/c8c234ac6d9a12ddc10bc79e33cef07c"},{"title":"accelconf.web.cern.ch","url":"https://accelconf.web.cern.ch/ipac2021/papers/mopab220.pdf"},{"title":"Ho MinimizationTMEStoragerings","url":"https://indico.fnal.gov/event/4678/contributions/87031/attachments/55741/66711/Ho_MinimizationTMEStoragerings.pdf"},{"title":"cern.ch","url":"https://accelconf.web.cern.ch/ipac2020/html/auth0394.htm"},{"title":"Low emittance lattice design from first principles: reverse bending and longitudinal gradient bends","url":"https://arxiv.org/pdf/1810.11286"}]

The search didn't find the specific result you described: a universal field profile, an asymptotic large-peak-field limit, or a unique minimizer. I dropped the OR operator, the quotation marks, and the github.io/zenodo site terms, and searched "reverse bend minimum emittance universal field profile" instead. Related work on reverse bends and minimum emittance turned up, but none of it addresses that claim.

- **Reverse bends with longitudinal gradient bends:** An arXiv preprint (1810.11286) examines the emittance reachable in different unit-cell classes as a function of phase advance, using minimal assumptions about cell optics. It reports that moderate reverse-bend angles can give significantly lower emittance than longitudinal gradient bends or relaxed theoretical minimum emittance cells. ([arxiv.org/abs/1810.11286v1](https://arxiv.org/abs/1810.11286v1); [arxiv.org/pdf/1810.11286](https://arxiv.org/pdf/1810.11286))
- **Linearly varied bending radius:** An arXiv paper (1504.01038) derives a closed-form minimum emittance for a dipole whose bending radius varies linearly from centre to end, expanded as a power series in the bending angle. ([arxiv.org/abs/1504.01038v1](https://arxiv.org/abs/1504.01038v1))
- **Optimal dipole-field profiles:** A Fermilab talk slide deck (Ho, "Minimization of TME in Storage Rings") cites work by Wang, Wang and Peng on optimal dipole-field profiles for emittance reduction. It also discusses a variational approach and a "sandwich" dipole with reversed field. ([indico.fnal.gov](https://indico.fnal.gov/event/4678/contributions/87031/attachments/55741/66711/Ho_MinimizationTMEStoragerings.pdf))
- **Reverse bends in practice:** Streun (IPAC 2020) argues that reverse bends are needed to reduce emittance from dipoles with longitudinal field variation, because those dipoles need very small dispersion at the centre of highest field. ([accelconf.web.cern.ch](https://accelconf.web.cern.ch/ipac2020/html/auth0394.htm))

A targeted search for the github.io or Zenodo source, or for the exact phrase "asymptotic large peak field," might locate it if you want another attempt.


````

### TOOL CALL Bash  2026-12-27T18:17:18

````
command:
cd /WORK/PC-9010765; mkdir -p dl/ho dl/prab; U='Mozilla/5.0 (compatible; generic-research-client)'
(curl -sL -m 60 -A "$U" -o dl/ho/ho.pdf 'https://indico.fnal.gov/event/4678/contributions/87031/attachments/55741/66711/Ho_MinimizationTMEStoragerings.pdf' && pdftotext -layout dl/ho/ho.pdf dl/ho/ho.txt; wc dl/ho/ho.txt; grep -n -i -E 'variation|sandwich|unique|revers|optimal|negative' dl/ho/ho.txt | cut -c1-170 | head -40) &
(curl -sL -m 60 -A "$U" 'https://api.crossref.org/works/10.1103/2y9b-ms8h' | python3 -I -c "import sys,json;m=json.load(sys.stdin)['message'];print(m['title'],m.get('abstract','')[:900])") & wait
grep -n -A6 'WITNESS = ' out/verify.py; date -u; which pdftotext
````

### TOOL RESULT  2026-12-27T18:17:19

````
Exit code 1
['Construction of multibend achromat lattices based on their substructures'] <jats:p>This paper presents an alternative approach to designing multibend achromat (MBA) lattices with distributed sextupoles. It is based on the inherent structure of MBA lattices, which are composed of three smaller (recurring) substructures that can be optimized individually. These substructures consist of only a few elements; therefore, detailed parameter studies are feasible, and underlying principles can be revealed. The final linear lattice is a combination of the optimized substructures. Design decisions are mostly dictated by constraints, leaving limited alternatives under the given goals and boundary conditions. The linear lattice is constructed rather than optimized. Thus, it is justified to talk about a deterministic lattice design approach that provides a solid starting point for further fine-tuning and nonlinear optimization. The significance of time- and CPU-intensive opt
/bin/bash: line 5: pdftotext: command not found
wc: dl/ho/ho.txt: No such file or directory
grep: dl/ho/ho.txt: No such file or directory
[1]-  Done                    ( curl -sL -m 60 -A "$U" -o dl/ho/ho.pdf 'https://indico.fnal.gov/event/4678/contributions/87031/attachments/55741/66711/Ho_MinimizationTMEStoragerings.pdf' && pdftotext -layout dl/ho/ho.pdf dl/ho/ho.txt; wc dl/ho/ho.txt; grep -n -i -E 'variation|sandwich|unique|revers|optimal|negative' dl/ho/ho.txt | cut -c1-170 | head -40 )
[2]+  Done                    ( curl -sL -m 60 -A "$U" 'https://api.crossref.org/works/10.1103/2y9b-ms8h' | python3 -I -c "import sys,json;m=json.load(sys.stdin)['message'];print(m['title'],m.get('abstract','')[:900])" )
198:WITNESS = [1000] * 70 + [997, 979, 957, 936, 913, 891, 868, 846, 823, 799, 776, 753, 729, 706, 682, 658, 635, 610, 586, 562, 537, 511, 485, 458, 430, 400, 368, 331, 287, 221]
199-
200-
201-def Gfun(D):
202-    """(pi/sqrt135)(1 + DH sqrt(D)/(1/3 - DH D)), an increasing function of D that bounds M D."""
203-    return PI / I(135.0).sqrt() * (1 + DH * D.sqrt() / (THIRD - DH * D))
204-
Sun Dec 27 18:17:19 UTC 2026
````

### TOOL CALL Bash  2026-12-27T18:17:19

````
command:
cd /WORK/PC-9010765; T=/TOOLS; python3 -I $T/read_paper.py 2601.14591 | head -25 | cut -c1-900; python3 -I $T/read_paper.py 1810.11286 --grep "no optimized|local optim|BFGS" | cut -c1-400 | head
````

### TOOL RESULT  2026-12-27T18:17:21

````
cache file: /PAPERS/2601.14591.txt (1320 lines)
# Uniqueness of Ground State Solutions for a Defocusing Hartree Equation via Inverse Optimal Problems

arXiv:2601.14591 (fetched 2026-12-27)

## Abstract

We study a generalized defocusing Hartree equation with nonlocal exchange potential and repulsive Hartree--Fock interaction. Using an inverse optimal problem (IOP) approach, we prove the existence and uniqueness of ground state solutions. Additionally, we establish the existence of principal solutions, their continuous dependence on parameters, and a dual variational formulation. The IOP method provides a systematic framework for addressing inverse problems in nonlocal Schrödinger operators and offers new insights into the structure of solutions for defocusing Hartree-type equations.

Full text source: arxiv html

section headings:
   11: # Uniqueness of Ground State Solutions for a Defocusing Hartree
   34: ###### Abstract
   51: ## 1 Introduction and statement of main results
  185: ###### Theorem 1.1
  214: ###### Theorem 1.2
  234: ###### Theorem 1.3
  291: ###### Theorem 1.4
  329: ## 2 Preliminaries
  359: ###### Lemma 2.1 (Hardy-Littlewood-Sobolev inequality [ 35 , 41 ] )
  365: ###### Lemma 2.2
  465: ###### Proposition 2.3
  486: ###### Proposition 2.4
  512: ###### Corollary 2.5
````

### TOOL CALL Bash  2026-12-27T18:17:23

````
command:
cd /WORK/PC-9010765; ls -la dl/ho; for p in python3 /TOOLS/python3; do for m in pypdf PyPDF2 fitz pdfminer; do $p -I -c "import $m" 2>/dev/null && echo $p $m; done; done
````

### TOOL RESULT  2026-12-27T18:17:23

````
Exit code 1
total 16
drwxrwxr-x 2 user user 4096 Dec 27 18:17 .
drwxrwxr-x 8 user user 4096 Dec 27 18:17 ..
-rw-rw-r-- 1 user user 5443 Dec 27 18:17 ho.pdf
````

### TOOL CALL Bash  2026-12-27T18:17:26

````
command:
cd /WORK/PC-9010765; file dl/ho/ho.pdf; head -c 300 dl/ho/ho.pdf | tr -d '\r'
````

### TOOL RESULT  2026-12-27T18:17:26

````
dl/ho/ho.pdf: HTML document, ASCII text, with very long lines (5443), with no line terminators
<!DOCTYPE html><html lang="en-US"><head><title>Just a moment...</title><meta http-equiv="Content-Type" content="text/html; charset=UTF-8"><meta http-equiv="X-UA-Compatible" content="IE=Edge"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scal
````

### TOOL CALL WebFetch  2026-12-27T18:17:27

````
url:
https://indico.fnal.gov/event/4678/contributions/87031/attachments/55741/66711/Ho_MinimizationTMEStoragerings.pdf

prompt:
What does this talk say about the variational approach to dipole field profile, sandwich dipole with reversed field, and any proof of uniqueness of the optimal profile or limit of large peak field? Give year and author.
````

### TOOL RESULT  2026-12-27T18:17:27

````
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

## ASSISTANT  2026-12-27T18:17:30

That talk sits behind a bot check, so I'll log it as not opened. Now writing the proof.

### TOOL CALL Bash  2026-12-27T18:19:44

````
command:
cd /WORK/PC-9010765; cat > out/proof.md <<'E'
# The least reverse bending selects one universal main field

## 0. Statement

Notation of the problem. $R\ge1$, $k$ is measurable on $[0,1]$ with $|k|\le R$ and $\int k=1$, $\alpha=\int k_-$, $T(s)=\int_0^s k$,
$W(s)=\int_s^1 rk\,dr$, and $b_0>c>0$. Put $\lambda=\frac{2}{3\sqrt{15}}$, so $\lambda^2/4=1/135$. A design is feasible when $F\le1$.
$a_R$ is the infimum of $\alpha$ over feasible designs, and $f_R(t)=k_+(s_R(t))/R$.

**Theorem.** There is exactly one continuous positive function $f_*$ on $[0,1]$ such that every feasible sequence with $R\to\infty$ and
$\alpha=a_R+o(1/R)$ satisfies $f_R\to f_*$ in $L^2(0,1)$. There is $t_*\in(0,1)$ with $f_*=1$ on $[0,t_*]$ and $f_*$ strictly decreasing on
$[t_*,1]$. Moreover $Ra_R\to d_*$, and
$$d_*\in[0.249134,0.249156],\quad t_*\in[0.704858,0.704934],\quad f_*(1)\in[0.159593,0.159613].$$

So the answer to the question is **yes**.

*Plan.* Sections 1 to 4 reduce the question to the minimizers of a limit problem. This reduction is due to X. Zhang and Z. Cui (the note attached
to the proposal of this problem). It is proved again here in full, with concave functions in place of their measures. Sections 5 to 9 are new. They
show that the limit problem has exactly one minimizer, that it has the stated shape, and they enclose its constants. The numerical parts are done by
`verify.py` in interval arithmetic with outward rounding, and each place where it is used is marked **[C1]** to **[C5]**.

Throughout, $\|\cdot\|$ is the norm of $L^2(0,1)$ and $K(t,r)=1-\max(t,r)$. For $g\ge0$ or $g$ integrable put
$$Kg(t)=\int_0^1K(t,r)g(r)\,dr=\int_t^1\!\int_0^{r}g(s)\,ds\,dr .$$
The two forms agree by Fubini. $K$ is symmetric and $\iint K=1/3$.

## 1. Scaling and angle coordinates

Set $x=Rs$, $h(x)=k(x/R)/R$, $\beta=Rb_0$. Then $|h|\le1$ and $\int_0^Rh\,dx=1$. Put $T=\int_0^xh$, $W=\int_x^Ryh(y)\,dy$ (this is $R$ times the original
$W$), and
$$D_h=\int h^2,\quad A_h=\int|h|^3T^2,\quad B_h=\int|h|^3(W+\beta c)^2 .$$
We have $\int|k|^3\,ds=R^2\int|h|^3dx$, $\int k^2ds=R\int h^2dx$, $b_0T^2=\beta T^2/R$, and the second square over $b_0$ is $(W+\beta c)^2/(R\beta)$. Hence
$\lambda F=(\beta A_h+B_h/\beta)/D_h$ and
$$F\le1\iff J_h:=\beta A_h+B_h/\beta-\lambda D_h\le0. \tag{1}$$

Let $p=1+\alpha=\int h_+$ and $x(t)=Rs_R(t)=\inf\{x:\int_0^xh_+\ge pt\}$ for $0<t<1$. Then $\int_0^{x(t)}h_+=pt$, $x(\cdot)$ is strictly increasing, and it pushes $p\,dt$
forward to $h_+dx$. So $\int\varphi h_+dx=p\int_0^1\varphi(x(t))dt$ for Borel $\varphi\ge0$. With $f=f_R=h_+(x(\cdot))$ we get $0<f\le1$ almost everywhere, since
$h_+dx$ does not charge $\{h_+=0\}$. Let
$$X(t)=x(t)/p,\quad V(t)=\int_t^1X,\quad m=\int xh_-\,dx,\quad N(t)=\int_0^{x(t)}h_-,\quad L(t)=\int_0^{x(t)}yh_-\,dy .$$
At the point $x(t)$ the definition gives
$$T=pt-N(t),\qquad W+\beta c=p^2V(t)-m+L(t)+\beta c, \tag{2}$$
with $0\le N\le\alpha$ and $0\le L\le m\le R\alpha$.

For $0<t_1<t_2<1$ the set $\{h_+>0\}\cap(x(t_1),x(t_2))$ has length $p\int_{t_1}^{t_2}dt/f$. Therefore
$$X(t_2)-X(t_1)\ge\int_{t_1}^{t_2}\frac{dt}{f},\qquad X\ge0. \tag{3}$$

## 2. The limit problem

**Class $\mathcal C$.** Pairs $(f,V)$ where $f$ is measurable with $0<f\le1$ almost everywhere, and $V:(0,1)\to[0,\infty)$ is concave with $X:=-V'$ (left derivative)
satisfying (3) for all $0<t_1<t_2<1$. Letting $t_1\to0$ gives $X(t)\ge\int_0^t1/f$. By Section 1 every design gives a member of $\mathcal C$.

For $(f,V)\in\mathcal C$ put $M=V(0+)$, which is finite because a concave function on $(0,1)$ is bounded above, and
$$D=\int f,\quad Q=\int f^2,\quad A=\int t^2f^2,\quad B(d)=\int f^2(V-d)^2,\quad \Lambda(f,V,b,d)=bA+\frac{B(d)}b-\lambda D .$$
Let $d_*$ be the infimum of the $d\in[0,\frac14]$ for which some $(f,V)\in\mathcal C$ and $b>0$ have $\Lambda\le0$. Call such $(f,V,b,d)$ *admissible*. Minimizing
over $b$ shows that $\Lambda\le0$ for some $b$ exactly when $135\,A\,B(d)\le D^2$.

**[C1]** An explicit step function with 100 equal bins and values in $10^{-3}\mathbb Z$, with $V=K(1/f)$, has $135AB(d)<D^2$ at $d=0.2492$ (exact rational
arithmetic). So $d_*\le\hat d:=0.2492$.

**Lemma 1.** Let $(f,V)\in\mathcal C$.
(a) $V\ge K(1/f)$, and $V-K(1/f)$ is nonincreasing. (b) $V(t)\ge(1-t)M$ and $V(t)\ge(1-t^2)/2$. (c) $MD\ge4/9$.
(d) $A\ge A_{\min}(D):=\frac43s^3-s^4$ with $s=1-\sqrt{1-D}$. The function $D/A_{\min}(D)$ is nonincreasing on $(0,1]$.
(e) $D^2\le\pi\sqrt{AY}$ with $Y=\int(1-t)^2f^2$. (f) $\int fV\ge1/3$.
(g) If $0\le d\le1/4$ then $\sqrt{B(d)}\ge\frac13-dD\ge\frac1{12}$. (h) If $0\le d\le 1/4$ and $135AB(d)\le D^2$ then
$$MD\le G_d(D):=\frac{\pi}{\sqrt{135}}\Bigl(1+\frac{d\sqrt D}{\frac13-dD}\Bigr).$$

*Proof.* (a) $V(t)=V(1-)+\int_t^1X\ge\int_t^1\int_0^r1/f=K(1/f)(t)$. The derivative of the difference is $-(X-\int_0^t1/f)\le0$.
(b) The first bound is concavity together with $V(1-)\ge0$. The second is (a) with $1/f\ge1$.
(c) By (a), $M\ge\int(1-r)/f$. Cauchy and Schwarz give $\frac49=(\int\sqrt{1-r}\,dr)^2\le\int\frac{1-r}f\int f$.
(d) Let $\hat f=\min(1,s^2/t^2)$. Then $\int\hat f=2s-s^2=D$ and $\int t^2\hat f^2=\frac{s^3}3+s^4(\frac1s-1)=\frac43s^3-s^4$. By convexity
$\int t^2f^2\ge\int t^2\hat f^2+2\int t^2\hat f(f-\hat f)$. For $t>s$ we have $t^2\hat f=s^2$. For $t\le s$ we have $t^2\hat f=t^2\le s^2$ and $f-\hat f\le0$. So the last integral is at least
$s^2\int(f-\hat f)=0$. Next, $D/A_{\min}=(2-s)/(s^2(\frac43-s))$ has logarithmic derivative
$\frac{2/3}{(4/3-s)(2-s)}-\frac2s$. It is $\le0$ exactly when $s\le3(\frac43-s)(2-s)$, that is $3s^2-11s+8\ge0$, that is $(s-1)(3s-8)\ge0$, which holds for $s\le1$.
(e) For $a>0$, $D^2\le\int\frac{dt}{at^2+(1-t)^2/a}\,(aA+Y/a)$. The substitution $y=t/(1-t)$ turns the first integral into $\int_0^\infty\frac{a\,dy}{a^2y^2+1}=\frac\pi2$.
Take $a=\sqrt{Y/A}$.
(f) By (a) and symmetry of $K$, $\int fV\ge\iint K(t,r)\frac{f(t)}{f(r)}=\frac12\iint K\bigl(\frac{f(t)}{f(r)}+\frac{f(r)}{f(t)}\bigr)\ge\iint K$.
(g) $\sqrt{B(d)}=\|f(V-d)\|\ge\int f(V-d)$. Use (f) and $D\le1$.
(h) By (b), $M\sqrt Y\le\|fV\|\le\sqrt{B(d)}+d\|f\|\le\sqrt{B(d)}+d\sqrt D$. Multiply by $\sqrt A$, use (e) on the left, and (g) with $\sqrt{AB(d)}\le D/\sqrt{135}$ on the right:
$\frac{MD^2}\pi\le\sqrt{AB(d)}\,\bigl(1+\frac{d\sqrt D}{\sqrt{B(d)}}\bigr)\le\frac D{\sqrt{135}}\bigl(1+\frac{d\sqrt D}{1/3-dD}\bigr)$. $\square$

**Lemma 2 (compactness).** Let $(f_n,V_n)\in\mathcal C$ with $\sup_nV_n(0+)<\infty$. Then along a subsequence $f_n\rightharpoonup f$ weakly in $L^2$, $V_n\to V$ pointwise on $(0,1)$
and strongly in $L^2$, and $(f,V)\in\mathcal C$. If also $d_n\to d$, then $tf_n\rightharpoonup tf$ and $f_n(V_n-d_n)\rightharpoonup f(V-d)$ weakly in $L^2$.

*Proof.* $V_n$ is concave with values in $[0,C]$, so the $V_n$ are Lipschitz on compact subintervals with a common constant. Arzelà and Ascoli give a locally uniform limit $V$ that is concave with
values in $[0,C]$. Dominated convergence gives $L^2$ convergence. At every point where $V$ is differentiable the derivatives converge. So $X\ge0$ and
$X(t_2)-X(t_1)\ge\limsup\int_{t_1}^{t_2}1/f_n$ for almost all $t_1<t_2$. Let $f$ be a weak limit of $f_n$, so $0\le f\le1$. For $q\ge1$ let $c_q=\min(1/f,q)$ (with $1/0=\infty$).
From $1/y\ge2c-c^2y$ for $y>0$ we get $\int_{t_1}^{t_2}\frac1{f_n}\ge\int_{t_1}^{t_2}(2c_q-c_q^2f_n)\to\int_{t_1}^{t_2}(2c_q-c_q^2f)\ge\int_{t_1}^{t_2}c_q$, because $c_qf\le1$. Let $q\to\infty$. Then
$X(t_2)-X(t_1)\ge\int_{t_1}^{t_2}1/f$ for almost all $t_1<t_2$, and by left limits for all. In particular $f>0$ almost everywhere. For the last claim,
$f_n(V_n-d_n)-f_n(V-d)\to0$ strongly since $0\le f_n\le1$, and $f_n(V-d)\rightharpoonup f(V-d)$ since $V-d$ is bounded. $\square$

**Lemma 3 (existence).** If $\Lambda(f,V,b,d)\le0$ with $d\le\hat d$ then $D>0.379$, and $M,b,1/b$ are bounded by absolute constants. The infimum $d_*$ is attained, and $0.13<d_*\le0.2492$.

*Proof.* $\Lambda\le0$ gives $135AB(d)\le D^2$. By Lemma 1(c),(h), $\frac49\le G_d(D)\le G_{\hat d}(D)$. The function $G_{\hat d}$ is increasing in $D$ and $G_{\hat d}(0.379)<\frac49$ **[C1]**, so $D>0.379$ and
$M\le G_{\hat d}(1)/0.379$. From $bA\le\lambda D$ and Lemma 1(d), $b$ is bounded above. From $B(d)/b\le\lambda D$ and $B(d)\ge1/144$, $b$ is bounded below. Take admissible $(f_n,V_n,b_n,d_n)$ with $d_n\downarrow d_*$ and
$d_n\le\hat d$. If $d_*=\hat d$ the witness of [C1] itself shows attainment. By Lemma 2 and weak lower semicontinuity of the norm a subsequence has a limit with $D_n\to D$, $A\le\liminf A_n$, $B(d_*)\le\liminf B_n(d_n)$, hence $\Lambda\le0$ at $d_*$.
For the lower bound use $D\le1$ in (h): $\frac49\le\frac\pi{\sqrt{135}}\cdot\frac{1/3}{1/3-d_*}$, so $d_*\ge\frac13-\frac{3\pi}{4\sqrt{135}}>0.13$ **[C1]**. $\square$

A **minimizer** is $(f,V,b)$ with $(f,V,b,d_*)$ admissible.

## 3. Properties of minimizers

**Lemma 4.** (a) If $(f,V,b,d)$ is admissible, then $\int f^2(V-d)>0$. (b) Every minimizer has $\Lambda=0$ and
$$bA=\frac{B(d_*)}b=\frac{\lambda D}2,\qquad 135\,A\,B(d_*)=D^2. \tag{4}$$

*Proof.* (a) By Lemma 1(b), $V-d\ge\frac12-d-\frac{t^2}2\ge\frac14-\frac{t^2}2$, so
$$\int f^2(V-d)\ge(\tfrac12-d)Q-\tfrac12A\ge\tfrac14Q-\tfrac12A. \tag{5}$$
Suppose $A\ge Q/2$. Then $135AB(d)\le D^2\le Q\le2A$ gives $\sqrt{B(d)}\le\sqrt{2/135}$. By Lemma 1(g), $D\ge4(\frac13-\sqrt{2/135})>0.846$. Then $A\ge Q/2\ge D^2/2>0.357>\frac13$. But $A\le\int t^2=\frac13$. So $A<Q/2$ and (5) is positive.
(b) If $\Lambda<0$, or if $\Lambda=0$ and $b\ne\sqrt{B(d_*)/A}$, then $\Lambda<0$ for a suitable $b$. By continuity in $d$, $\Lambda\le0$ still holds for some $d<d_*$, and $d_*>0$. This contradicts the definition of $d_*$. So $\Lambda=0$ and
$b=\sqrt{B(d_*)/A}$, which is (4). $\square$

**Lemma 5.** Let $(f,V,b)$ be a minimizer. Then $V=K(1/f)$. With $z=V-d_*$ and $P=K(f^2z)$ we have $\int_0^rf^2z>0$ for $0<r\le1$. Hence $P>0$ on $[0,1)$ and $P$ is strictly decreasing.

*Proof.* Let $U=K(1/f)$ and $g=V-U$, nonnegative and nonincreasing by Lemma 1(a). For $0<\varepsilon<1$, $(f,V-\varepsilon g)\in\mathcal C$, since its $X$ is $(1-\varepsilon)X+\varepsilon\int_0^t1/f$. Its value of $B(d_*)$ is
$B(d_*)-2\varepsilon\int f^2zg+O(\varepsilon^2)$. The functions $z$ and $g$ are nonincreasing. Chebyshev's inequality with the probability weight $f^2/Q$ gives $\int f^2zg\ge\frac1Q\int f^2z\int f^2g$. If $g\not\equiv0$, this is
positive by Lemma 4(a), $B$ becomes smaller, and $135AB<D^2$ contradicts (4). So $g=0$.
Since $X\ge t$, $z$ is strictly decreasing. Let $I(r)=\int_0^rf^2z$. If $I(r)\le0$ for some $r\in(0,1)$, then $z<0$ somewhere on $(0,r)$, so $z<0$ on $[r,1)$ and $I(1)\le I(r)\le0$, against Lemma 4(a). Finally $P(t)=\int_t^1I(r)\,dr$. $\square$

**Lemma 6 (stationary system).** Let $(f,V,b)$ be a minimizer. Then $f$ has a continuous positive representative on $[0,1]$, $z$ and $P$ extend to $C^1$ functions on $[0,1]$ with absolutely continuous derivatives, and
$$z''=-1/f,\ z'(0)=0,\ z(1)=-d_*,\qquad P''=-f^2z,\ P'(0)=0,\ P(1)=0, \tag{6}$$
$$f(t)=\Phi(t,z(t),P(t),b), \tag{7}$$
where, for $b>0$ and $P\ge0$, $\Phi(t,z,P,b)=1$ if $S:=2(b^2t^2+z^2)-\lambda b-2P\le0$, and otherwise $\Phi$ is the unique positive root $\varphi$ of
$$2(b^2t^2+z^2)\varphi^3-\lambda b\,\varphi^2-2P=0. \tag{8}$$

*Proof.* *The root.* Let $a=b^2t^2+z^2$. If $a>0$, the function $2a\varphi-\lambda b-2P/\varphi^2$ is strictly increasing in $\varphi>0$. It tends to $+\infty$ for $\varphi\to\infty$, and near $0$ it is negative. So (8) has exactly one positive root, and the root is
less than 1 exactly when $S>0$. (If $a=0$ then $S<0$.)
*Variation.* Fix $\delta\in(0,1/2)$ and a bounded $\psi$ that vanishes outside $\{\delta\le f\le1-\delta\}$. For small $|\varepsilon|$, $f_\varepsilon=f+\varepsilon\psi$ and $V_\varepsilon=K(1/f_\varepsilon)$ form a member of $\mathcal C$, and
$1/f_\varepsilon=1/f-\varepsilon\psi/f^2+O(\varepsilon^2)$ uniformly. By minimality $\Lambda(f_\varepsilon,V_\varepsilon,b,d_*)\ge0$, since otherwise Lemma 4(b) fails. At $\varepsilon=0$ it is zero. So the derivative at $\varepsilon=0$ is zero. By the symmetry of $K$ it equals
$$\int\psi\Bigl[2bt^2f+\frac{2fz^2}b-\lambda-\frac{2P}{bf^2}\Bigr]dt .$$
So the bracket vanishes almost everywhere on $\{f<1\}$ (let $\delta\to0$), and multiplying by $bf^2$ gives (8) with root $f<1$, hence $S>0$. For bounded $\psi\le0$ that vanishes outside $\{f=1\}$ the same computation for $\varepsilon\ge0$ gives a one-sided derivative $\ge0$. So
the bracket is $\le0$ almost everywhere on $\{f=1\}$, that is $S\le0$. This is (7) almost everywhere.
*Regularity.* $z$ is bounded on $(0,1)$ and $\Phi\ge\min(1,\frac{\lambda b}{2a})$, so $f$ is bounded below by a positive constant. Then $1/f$ and $f^2z$ are bounded, and (6) follows from $V=K(1/f)$ and $P=K(f^2z)$. At $t=0$, $z(0)=M-d_*\ge\frac12-\frac14>0$. So $a>0$ on $[0,1]$,
$\Phi$ is continuous along the trajectory, and the right side of (7) is a continuous positive representative. $\square$

From now on $f$ is this representative. A minimizer is determined by the three numbers $z_0=z(0)$, $P_0=P(0)$, $b$ (this follows from uniqueness for the initial value problem, see Section 7).

## 4. From designs to minimizers

**Proposition A (lower bound and convergence).** Take feasible designs with $R\to\infty$ and $R\alpha\le\frac14$. Then a subsequence has $f_R\rightharpoonup f$, $V_R\to V$, $\beta\to b>0$, $m\to d$ with $(f,V,b,d)$ admissible and $d_*\le d\le\liminf R\alpha$. If $R\alpha\to d_*$, then
$(f,V,b)$ is a minimizer and $f_R\to f$ strongly in $L^2$ along this subsequence.

*Proof.* Write $D,Q,A,Y,M$ for the quantities of $(f_R,V_R)$ and $D_+=\int h_+^2=pD$. Note $\alpha\le\frac1{4R}$, $m\le R\alpha\le\frac14$, and that $\int h_+^3\,\varphi(x)\,dx=p\int f^2\varphi(x(t))dt$. The triangle inequality and (2) give
$$p^{3/2}\sqrt A\le\sqrt{A_h}+\alpha\sqrt{D_+},\qquad p^{5/2}M\sqrt Y\le p^{5/2}\|fV\|\le\sqrt{B_h}+m\sqrt{D_+}, \tag{9}$$
the second because $0\le p^2V\le|W+\beta c|+m$. Also
$$\sqrt{B_h}\ge\sqrt p\int f(p^2V-m)\,dt\ge\frac{p^2}3-mD\ge\frac1{12}. \tag{10}$$
By Cauchy and Schwarz on a set of length at most $R$, $D_+\ge p^2/R\ge4\alpha$. Hence $D_h\le D_++\alpha\le\frac54D_+$. For $t\ge\frac12$ we have $pt-N\ge\frac12-\alpha\ge\frac14$. The part of $h_+$ beyond $x(1/2)$ has integral $p/2$ on a set of length at most $R$, so Hölder gives
$A_h\ge\frac1{16}(p/2)^3R^{-2}\ge\frac1{128R^2}$.

*$D$ stays away from zero.* Suppose $D\to0$ along a subsequence. By (1), $\sqrt{A_hB_h}\le\frac\lambda2D_h\le\frac54\frac{pD}{\sqrt{135}}$. With (10), $\sqrt{A_h}=O(D)$. So $1/R=O(D)$, and $\sqrt{B_h}=O(RD)$. Multiply the two estimates in (9) and use Lemma 1(e),(c):
$$\frac49\cdot\frac{p^4D}\pi\le p^4M\sqrt{AY}\le\sqrt{A_hB_h}+m\sqrt{D_+A_h}+\alpha\sqrt{D_+B_h}+\alpha mD_+\le\frac54\frac{pD}{\sqrt{135}}+O(D^{3/2}),$$
where $\alpha\sqrt{D_+B_h}=O(\alpha R\,D^{3/2})$ and $\alpha R\le\frac14$. Dividing by $D$ gives $\frac4{9\pi}\le\frac5{4\sqrt{135}}$ in the limit. But $\frac4{9\pi}>0.141$ and $\frac5{4\sqrt{135}}<0.108$. This is a contradiction.

*Bounds.* So $D\ge\delta>0$ for large $R$. By Lemma 1(d) $A$ is bounded below, and the same lemma for $t\mapsto f(1-t)$ bounds $Y$ below. Since $\alpha\to0$, (9) bounds $A_h$ below, and (10) bounds $B_h$ below. Also $D_h\le p+\alpha$ is bounded. Now (1) bounds $\beta$ above and below by
positive constants, and $B_h$ above. Then (9) bounds $M$ above.

*Limit.* By Lemma 2 pass to a subsequence with $f_R\rightharpoonup f$, $V_R\to V$, $(f,V)\in\mathcal C$, $\beta\to b>0$, $m\to d\in[0,\frac14]$. We have $p\to1$ and $N\le\alpha\to0$. Since $c<b_0=\beta/R$, $\beta c\to0$. Finally $0\le L\le\frac14$ and $\int_0^1L\,dt\le\int_0^1\alpha x(t)dt=\alpha p\int_0^1X\le\alpha pM\to0$, so $L\to0$ in $L^2$. Hence
$f_R(pt-N)\rightharpoonup tf$ and $f_R(p^2V_R-m+L+\beta c)\rightharpoonup f(V-d)$. These are the positive field parts of $A_h$ and $B_h$ up to the factor $p$. The reverse field contributes nonnegative amounts to $A_h,B_h$ and at most $\alpha$ to $D_h$. So
$A\le\liminf A_h$, $B(d)\le\liminf B_h$, $D_h\to\int f$, and $\Lambda(f,V,b,d)\le\liminf J_h\le0$. Thus $(f,V,b,d)$ is admissible and $d_*\le d\le\liminf R\alpha$.

*Strong convergence.* If $R\alpha\to d_*$ then $d=d_*$ and $\Lambda(f,V,b,d_*)=0$ by Lemma 4(b). So $bA+B(d_*)/b=\lambda\int f\ge\limsup(\beta A_h+B_h/\beta)$, while each of the two terms has liminf at least its limit value. Hence $A_h\to A(f)$. Therefore
$\limsup\|tf_R\|^2\le\limsup A_h=\|tf\|^2$. With weak convergence this gives $tf_R\to tf$ strongly. On $[0,\varepsilon]$ we have $\int|f_R-f|^2\le\varepsilon$. So $f_R\to f$ in $L^2$. $\square$

**Proposition B (recovery).** $\limsup Ra_R\le d_*$.

*Proof.* Let $(f,V,b)$ be a minimizer. By Lemma 6, $f$ is bounded below. By Lemma 4(a) the derivative of $B(d)$ at $d_*$ is $-2\int f^2z<0$. So $\Lambda(f,V,b,d)<0$ for every $d>d_*$ close to $d_*$. Fix such a $d<\frac14$. For large $R$ set $\alpha=d/R$, $p=1+\alpha$,
$x(t)=p\int_0^tdr/f$ for $0\le t\le1$, $h(x(t))=f(t)$ on $[0,x(1)]$, $h=-\frac12$ on $[R-2\alpha,R]$, $h=0$ elsewhere, $\beta=b$ and $c=R^{-3}$. Then $\int h_+=\int f\cdot\frac pf\,dt=p$, $\int h_-=\alpha$, $\int h=1$, $|h|\le1$, and $b_0=b/R>c>0$ for large $R$. Also
$m=\alpha(R-\alpha)\to d$. On the positive part $T=pt$ and $W+\beta c=p^2V-m+\beta c$, with $V=K(1/f)$. On the reverse part $|T|\le p$ and $|W|\le m$ on a length $2\alpha\to0$. So $J_h\to\Lambda(f,V,b,d)<0$. The design is feasible for large $R$, and $Ra_R\le d$. Let $d\downarrow d_*$. $\square$

**Corollary C.** $Ra_R\to d_*$. If the limit problem has exactly one minimizer $(f_*,V_*,b_*)$, then every feasible sequence with $R\to\infty$ and $\alpha=a_R+o(1/R)$ has $f_R\to f_*$ in $L^2(0,1)$.

*Proof.* If $\liminf Ra_R<d_*$, there is a feasible sequence with $\lim R\alpha<d_*<\frac14$, against Proposition A. With Proposition B, $Ra_R\to d_*$. Under the hypothesis on $\alpha$, $R\alpha\to d_*<\frac14$. By Proposition A every subsequence has a further subsequence with $f_R\to f_*$. So
the whole sequence converges. $\square$

It remains to prove that there is one minimizer and that it has the stated shape.

## 5. A priori region for the three parameters

**Lemma 7.** Let a minimizer have parameters $z_0$, $q=P_0/z_0$, $b$ and let $D=\int f$. Then with $\hat d=0.2492$, $\check d=0.13$:
(a) $z_0+\check d\le M\le z_0+\hat d$, $M\ge\frac12$, $\frac4{9M}\le D\le\min(1,G_{\hat d}(D)/M)$.
(b) $\frac{2(1/3-\hat dD)^2}{\lambda D}\le b\le\frac{\lambda D}{2A_{\min}(D)}$, and both bounds are nonincreasing in $D$.
(c) $P_0\ge\frac1{8M^2}\Bigl(\frac12-\hat d-\frac1{270(1/3-\hat dD)^2}\Bigr)$. (d) $0<q\le\frac12$.

*Proof.* (a) $M=z_0+d_*$, Lemma 1(b),(c),(h) and monotonicity of $G_d$ in $d$.
(b) By (4), $b=\lambda D/(2A)=2B(d_*)/(\lambda D)$. Use Lemma 1(d),(g).
(c) $P_0=\int(1-r)f^2z\,dr$. Both $1-r$ and $z$ are nonincreasing, so by Chebyshev $P_0\ge\int(1-r)f^2\cdot\frac1Q\int f^2z$. Hölder with exponents $3$ and $\frac32$ gives
$\frac12=\int(1-r)\le\bigl(\int(1-r)f^2\bigr)^{1/3}\bigl(\int\frac{1-r}f\bigr)^{2/3}$. As $M=\int\frac{1-r}f$, the first factor is at least $\frac1{8M^2}$. By (5), $\frac1Q\int f^2z\ge\frac12-\hat d-\frac A{2Q}$, and by (4) and $D^2\le Q$, $\frac AQ\le\frac1{135B(d_*)}\le\frac1{135(1/3-\hat dD)^2}$. If the bracket in (c) is negative the claim is trivial since $P_0>0$.
(d) $P_0\le z_0\int(1-r)dr$, as $f\le1$ and $z\le z_0$. $\square$

**Lemma 8.** Every minimizer has $(z_0,q,b)\in\mathcal B:=[0.25,1.05]\times[0,0.5]\times[0.14,3.1]$.

*Proof.* **[C1]** checks, with outward rounding, that $M\le G_{\hat d}(D)/D<1.18$ for all $D\in[0.379,1]$ (cell by cell, by monotonicity of $G_{\hat d}$), so $z_0\le1.05$. $z_0\ge\frac12-\hat d>0.25$. By Lemma 7(b) and $D\ge0.379$, $b\le3.1$. Since $A\le\frac13$ and $\sqrt B\ge\frac13-\hat d$,
$b=\sqrt{B/A}\ge\sqrt3(\frac13-\hat d)>0.14$. $\square$

## 6. Exclusion outside a small cube

**Lemma 9 (root map).** Let $\Phi$ be as in Lemma 6. It is nonincreasing in $t\ge0$ and in $z^2$, and nondecreasing in $P$. For fixed $(t,z,P)$ it is quasi-concave in $b$. If $a>0$ and $\varphi$ denotes the positive root of (8), then $4t^2b\varphi<\lambda$ at $b=b_2$ implies
$\varphi(b)\le\varphi(b_2)$ for $b\le b_2$, and $4t^2b\varphi>\lambda$ at $b=b_1$ implies $\varphi(b)\le\varphi(b_1)$ for $b\ge b_1$. For $0<g\le1$, $\Phi\ge g$ if and only if $2ag^3-\lambda bg^2-2P\le0$.

*Proof.* Let $\Gamma(\varphi,b)=2(b^2t^2+z^2)\varphi^3-\lambda b\varphi^2-2P$. It is negative on $(0,\varphi(b))$ and positive beyond the root (see the proof of Lemma 6). This gives the last statement, and the monotonicity follows from that of $\Gamma$ in $t,z^2,P$. For fixed $\varphi$, $\Gamma$ is a convex function of $b$, so
$\{b:\varphi(b)\ge g\}=\{b:\Gamma(g,b)\le0\}$ is an interval. This is quasi-concavity, and it passes to $\Phi=\min(1,\varphi)$. We have $\partial_b\Gamma=\varphi^2(4bt^2\varphi-\lambda)$ and $\partial_\varphi\Gamma>0$ at the root. So $\varphi'(b_2)>0$ in the first case. A quasi-concave function with a positive derivative at
$b_2$ is at most $\varphi(b_2)$ to the left of $b_2$. The second case is the mirror image. $\square$

**Lemma 10 (one step).** Let $[t,u]\subset[0,1]$ with $h=u-t$, and $v=1-u$. For a minimizer:
(a) On $[t,u]$, $-\hat d\le z(s)\le z(t)$, $0\le P(s)\le P(t)$, $z'\le0$, $P'\le0$. If $f\ge f_0>0$ on $[t,u]$ then $z(s)\ge z(t)+hz'(t)-\frac{h^2}{2f_0}$. Moreover $P(s)\ge P(t)+hP'(t)-\frac{h^2}2\max(z(t),0)$.
(b) If $\frac1f\in[g]$ and $f^2z\in[G]$ on $[t,u]$ for intervals $[g],[G]$, then $z(u)\in z(t)+hz'(t)-\frac{h^2}2[g]$, $z'(u)\in z'(t)-h[g]$, $P(u)\in P(t)+hP'(t)-\frac{h^2}2[G]$, $P'(u)\in P'(t)-h[G]$.
(c) If $v>0$: $z'(u)\ge\frac{v^2/2-\hat d-z(u)}v$, and $-\frac{P(u)}v-\frac{\hat dv}2\le P'(u)\le\frac{\max(z(u),0)v}2-\frac{P(u)}v$.
(d) $b\int_0^ut^2f^2\le\frac\lambda2\bigl(\int_0^uf+v\bigr)$ and $\int_0^uz^2f^2\le\frac{\lambda b}2\bigl(\int_0^uf+v\bigr)$. For $u=1$, $v=0$ both are equalities. Also $P(1)=0$ and $-\hat d\le z(1)\le-\check d$.

*Proof.* $z$ is decreasing with $z(1)=-d_*$, $P$ is decreasing with $P(1)=0$ (Lemmas 5, 6), and $0.13<d_*\le0.2492$. The rest of (a) and (b) is Taylor's formula with integral remainder and $0<f\le1$, where $z'(t)\le0$ and $P'(t)\le0$ allow $s-t$ to be replaced by $h$.
(c) $-\hat d\le z(1)=z(u)+vz'(u)-\int_u^1\frac{1-r}f\,dr\le z(u)+vz'(u)-\frac{v^2}2$. Similarly $0=P(1)=P(u)+vP'(u)-\int_u^1(1-r)f^2z\,dr$, where $-\hat d\le f^2z\le\max(z(u),0)$ on $[u,1]$.
(d) is (4) with $\int_u^1f\le v$. $\square$

**Exclusion procedure.** Take a box of parameters. Suppose a minimizer has its parameters in the box. Start with the intervals of $z_0$, $P_0=qz_0$, $z'(0)=P'(0)=0$ and divide $[0,1]$ into $n=2^j$ steps. On each step Lemma 10(a) and Lemma 9 give ranges of $z,P,f$ (first with the crude bound
$f\ge\min(1,\frac{\lambda b}{2(b^2u^2+\max z^2)})$, then twice with the improved range). Lemma 10(b) gives the intervals at $u$, and Lemma 10(c) and $z\ge-\hat d$, $P\ge0$, $P'\le0$ may be used to shrink them. If an interval becomes empty, or an inequality of Lemma 10(d) is impossible, there is no such
minimizer. All operations are rounded outward. A lower or upper bound for a root is accepted only after the sign of the cubic at that number has been verified in interval arithmetic (last statement of Lemma 9). An upper bound over a range of $b$ uses the two derivative criteria of Lemma 9, and if neither is verified it uses the
root for the smallest $b$ in $a$ and the largest $b$ in $\lambda b$.

Let $\mathcal Q$ be the cube of radius $0.005$ around $(0.26693926,\,0.34958235,\,0.37270626)$ in the coordinates $(z_0,q,b)$.

**[C2]** The file `exclusion_tree.txt` describes a subdivision of $\mathcal B$ by repeated halving into 9107 boxes. The checker decodes it, so the boxes cover $\mathcal B$ by construction. For 273 boxes one of the relations of Lemma 7 fails for every point. 39 boxes lie in $\mathcal Q$. For each of the other 8795
boxes the exclusion procedure ends with a contradiction. Consequently:

**Proposition D.** Every minimizer has $(z_0,q,b)\in\mathcal Q$.

## 7. At most one minimizer in the cube

**Clamped system.** For $p=(z_0,q,b)\in\mathcal Q$ let $\zeta(z)=\max(-0.3,\min(z,0.3))$, $P_+=\max(P,0)$, and consider
$$z''=-\frac1f,\quad P''=-f^2\zeta(z),\quad f=\Phi(t,\zeta(z),P_+,b),\qquad z(0)=z_0,\ z'(0)=0,\ P(0)=qz_0,\ P'(0)=0 .$$
**Lemma 11.** The clamped system has exactly one solution on $[0,1]$ for every $p\in\mathcal Q$. If a minimizer has parameters $p\in\mathcal Q$, then its $(z,P,f)$ is this solution.

*Proof.* Where $\Phi<1$ it equals $\varphi$, and by (8)
$$\Gamma_\varphi=6a\varphi^2-2\lambda b\varphi=\lambda b\,\varphi+\frac{6P_+}{\varphi}\ \ge\lambda b\,\varphi>0 . \tag{11}$$
The arguments $\zeta(z)$ and $b$ are bounded and $b\ge0.36$. So $\Phi$ is bounded below by a positive constant, and by the implicit function theorem the derivatives of $\varphi$ in $z,P,b$ are bounded where $\Phi<1$. $\Phi$ is continuous, so it is Lipschitz in $(z,P,b)$, uniformly in $t$. The right sides are Lipschitz and bounded by a linear function, which gives global existence and uniqueness. A
minimizer satisfies (6), (7) with $P\ge0$ and $-0.2492\le z\le z_0<0.3$, so the clamps are inactive. $\square$

For $p\in\mathcal Q$ let $\mathcal A=\int t^2f^2$, $\mathcal B_2=\int z^2f^2$, $\mathcal D=\int f$ along the clamped solution, and
$$r(p)=\Bigl(P(1),\ b\mathcal A-\tfrac\lambda2\mathcal D,\ \tfrac{\mathcal B_2}b-\tfrac\lambda2\mathcal D\Bigr).$$
By (4), (6) and Lemma 11, $r(p)=0$ if $p$ belongs to a minimizer.

**Lemma 12 (differences).** Let $\mathcal Q'\subset\mathcal Q$ be a box and suppose that on each step the enclosures of the clamped solutions for all $p\in\mathcal Q'$ satisfy $|z|<0.3$. For $p,p'\in\mathcal Q'$ there is a real matrix $J$ with $r(p')-r(p)=J(p'-p)$, and $J$ lies in the interval matrix $[J](\mathcal Q')$ that `variational` computes.

*Proof.* Write $\Delta$ for differences between the solutions of $p'$ and $p$. Fix $t$. On the straight segment between $(z,P,b)$ and $(z',P',b')$ the function $\Phi(t,\cdot,(\cdot)_+,\cdot)$ is Lipschitz, so it is absolutely continuous along the segment. At almost every point of the segment its derivative along the segment is either $0$ or the
derivative of the root $\varphi$, with $\partial_P$ replaced by $0$ where $P<0$. Indeed on $\{S>0\}$ the function is $\varphi$. On $\{S\le0\}$ it is the constant 1, and at almost every point of a set where a differentiable function is constant its derivative is zero. The same remark applies to $P_+$ on $\{P\le0\}$. Integration along the segment gives
$$\Delta f=\xi_z\Delta z+\xi_P\Delta P+\xi_b\Delta b,$$
with $\xi$ measurable in $t$ (Fubini), and with each coefficient in the convex hull of $0$ and the range of
$$\varphi_z=\frac{-4z\varphi^3}{\Gamma_\varphi},\qquad\varphi_P=\frac2{\Gamma_\varphi},\qquad\varphi_b=\frac{\lambda\varphi^2-4bt^2\varphi^3}{\Gamma_\varphi}\qquad(\Gamma_\varphi\text{ from (11)})$$
over the (convex) box of enclosures. If $S\le0$ on the whole box, all coefficients are $0$. If $S>0$ and $P\ge0$ on the whole box, the value $0$ need not be added. Furthermore
$$\Delta z''=\frac{\Delta f}{ff'},\qquad\Delta P''=-(f')^2\Delta z-z(f+f')\Delta f ,$$
with $\Delta z(0)=\Delta z_0$, $\Delta P(0)=q'\Delta z_0+z_0\Delta q$ and zero initial derivatives (here $f'$ is the value of the second solution, not a derivative). This is a linear system with bounded measurable coefficients. Its solution is $\sum_kU_k(t)\Delta p_k$, where $U_k$ solves the system for the $k$-th unit vector. In the
same way $\Delta\mathcal A=\int t^2(f+f')\Delta f$, $\Delta\mathcal B_2=\int(f'^2(z+z')\Delta z+z^2(f+f')\Delta f)$, $\Delta\mathcal D=\int\Delta f$, and
$\Delta(b\mathcal A)=b'\Delta\mathcal A+\mathcal A\Delta b$, $\Delta(\mathcal B_2/b)=\Delta\mathcal B_2/b'-\mathcal B_2\Delta b/(bb')$. This defines $J$.

*Enclosure.* On a step, the range of $z$ uses $f\ge\min(1,\lambda b/(2(b^2u^2+0.09)))$, valid for the clamped system without any assumption, and is then improved as in Section 6 with Taylor's formula. The checker verifies $|z|<0.3$ on every step, so the clamp is inactive. The range of $U_k$ on a step is found from a guess
$[\text{guess}]$ around the interval at the left node. Let $\mathcal N$ be the image of the guess under Taylor's formula with all coefficients in their intervals. The checker verifies that $\mathcal N$ lies in the interior of the guess. Then the solution cannot leave the guess during the step. At a first exit time the solution would still lie in $\mathcal N$, which is in the interior. So
$\mathcal N$ encloses it, and the step can be repeated from $\mathcal N$. Taylor's formula then gives the interval at the right node. $\square$

**[C3]** Let $J_0^{-1}$ be the fixed matrix `JINV0`. $\mathcal Q$ is divided into $10^3$ equal boxes $\mathcal Q_i$, with 1024 steps each. The checker computes a nonnegative matrix $H$ with $|J_0^{-1}J-1|\le H$ entrywise for all $J\in[J](\mathcal Q_i)$ and all $i$, and a vector $v>0$ with
$(Hv)_i\le0.8202\,v_i$ for $i=1,2,3$.

**Proposition E.** $r$ is injective on $\mathcal Q$. Hence there is exactly one minimizer.

*Proof.* Let $p,p'\in\mathcal Q$ with $r(p)=r(p')$. The segment from $p$ to $p'$ is cut by the boxes into finitely many pieces with differences $\theta_i(p'-p)$, $\theta_i\ge0$, $\sum\theta_i=1$. By Lemma 12, $0=r(p')-r(p)=J(p'-p)$ with $J=\sum\theta_iJ_i$ and $J_i\in[J](\mathcal Q_i)$. So $J_0^{-1}J=1+E$ with $|E|\le H$ entrywise. Let $y=p'-p$
and $\mu=\max_i|y_i|/v_i$. From $y=-Ey$ we get $|y_i|\le\mu(Hv)_i\le0.8202\,\mu v_i$, so $\mu\le0.8202\,\mu$ and $\mu=0$. (In particular $J_0^{-1}$ needs no property at all.) Thus $p=p'$.
By Lemma 3 a minimizer exists. By Proposition D and Lemma 11 all minimizers have parameters in $\mathcal Q$ at which $r=0$, and the parameters determine the minimizer. $\square$

With Corollary C this proves the convergence statement of the theorem, with $f_*$ the profile of the unique minimizer. $f_*$ is continuous and positive by Lemma 6.

## 8. Shape

**[C4]** For all $p\in\mathcal Q$ the clamped solution satisfies: $S(0)=2z_0^2-\lambda b-2qz_0\le-0.0959$. There is a node $t_1>0.69$ such that $S\le0$ on $[0,t_1]$, and on $[t_1,1]$
$$\frac d{dt}(b^2t^2+z^2)=2b^2t+2zz'\ge0.1425,\qquad P'\le-0.1160 .$$

**Proposition F.** Let $f_*$ be the profile of the unique minimizer. There is $t_*\in[t_1,1)$ with $f_*=1$ on $[0,t_*]$ and $f_*$ strictly decreasing on $[t_*,1]$. The number $x=t_*^2$ is the unique positive root of
$$\frac5{12}x^2+(2b^2-z_0)x+S(0)=0 . \tag{12}$$

*Proof.* On $[t_1,1]$, $S'=2(b^2t^2+z^2)'-2P'>0$, so $S$ is strictly increasing there, and $S(t_1)\le0$. At $t=1$, $P=0$ and $z=-d_*$, so $S(1)=2b(b+d_*^2/b)-\lambda b$. Since $b+d_*^2/b\ge2d_*>0.26>\lambda/2$, $S(1)>0$. So there is exactly one $t_*\in[t_1,1)$ with $S\le0$ on $[0,t_*]$ and $S>0$ on $(t_*,1]$. By (7) $f_*=1$ on $[0,t_*]$ and
$f_*<1$ on $(t_*,1]$. On $(t_*,1]$ differentiate (8): $\Gamma_\varphi f_*'=-2(b^2t^2+z^2)'f_*^3+2P'<0$, and $\Gamma_\varphi>0$ by (11). So $f_*$ is strictly decreasing on $[t_*,1]$.
On $[0,t_*]$, $f_*=1$ gives $z=z_0-\frac{t^2}2$ and $P=P_0-\frac{z_0t^2}2+\frac{t^4}{24}$. Hence $S=S(0)+(2b^2-z_0)t^2+\frac5{12}t^4$ there. This polynomial in $t^2$ is convex with a negative value at $0$. So it has exactly one positive root. As $S(t_*)=0$ by continuity, the root is $t_*^2$. $\square$

At the right end (8) with $P=0$ gives $f_*(1)=\frac{\lambda}{2(b_*+d_*^2/b_*)}$.

## 9. Constants

**Lemma 14.** Let $c$ be the centre of $\mathcal Q$, $p_*$ the parameters of the minimizer, and $y=|J_0^{-1}r(c)|$. If $|J_0^{-1}J-1|\le H$ for the matrix $J$ of the segment from $c$ to $p_*$, if $Hv<v$ for some $v>0$, and if $X\ge0$ satisfies $y+HX\le X$, then $|p_*-c|\le X$ entrywise.

*Proof.* $-r(c)=r(p_*)-r(c)=J(p_*-c)$. So $w=p_*-c$ satisfies $|w|\le y+H|w|$ and $X-|w|\ge H(X-|w|)$. The spectral radius of $H$ is below 1, so $(1-H)^{-1}=\sum H^k\ge0$ and $X-|w|\ge0$. $\square$

**[C5]** The checker encloses $r(c)$ by a second order version of the step. It uses $f(s)\in f(t)+(s-t)[f']$ on the step, with $f'=(2P'-2(b^2t^2+z^2)'f^3)/\Gamma_\varphi$ on the free branch, $f'=0$ on the cap, and the hull of both when the branch is undecided. $\Phi$ is Lipschitz along the trajectory, so this is the mean value
theorem for absolutely continuous functions. The same is done for $1/f$, $f^2z$, $t^2f^2$ and $z^2f^2$. Lemma 14 is applied first with $H$ from [C3], then with $H$ recomputed on the small box just found. The final box for $p_*$ is propagated once more. The result is
$$\begin{aligned}
&d_*\in[0.249134,0.249156],\quad b_*\in[0.372694,0.372719],\quad t_*\in[0.704858,0.704934],\quad f_*(1)\in[0.159593,0.159613],\\
&\textstyle\int f_*\in[0.897304,0.897356],\quad z_0\in[0.266934,0.266944],\quad P_0\in[0.093315,0.093320].
\end{aligned}$$
This completes the proof of the theorem. $\blacksquare$

## 10. What was known, what is new, what stays open

*Known before.* Zhang and Cui (note attached to the proposal) have the reduction, existence of minimizers, the stationary system (6), (7) and $0.130<d_*<0.24920$. They state in their Section 9: "We have not derived the number or placement of the contact intervals or uniqueness of the minimizing pair." Their floating point values
$d_*\approx0.249145$ and $t_*\approx0.704896$ agree with the enclosures here. Riemann and Streun observed the benefit of reverse bending numerically.

*New here.* Proposition D, Proposition E, Proposition F and the enclosures of [C5]. Lemma 7 is also new. It makes the exclusion short.

*Not claimed.* No rate of convergence of $f_R$ to $f_*$ is given. The second order coefficient of $a_R$ is not treated. The proof of uniqueness is computer-assisted, and a proof by pure thought is not known to us. The result concerns the ideal model of the problem statement.
E
grep -n ';' out/proof.md | head; grep -c . out/proof.md
````

### TOOL RESULT  2026-12-27T18:19:44

````
221
````

### TOOL CALL Bash  2026-12-27T18:20:20

````
command:
cd /WORK/PC-9010765; sed -i 's/18:40 gen/18:10 gen/; s/18:55 out/18:14 out/' notes.md
python3 - <<'E'
s=open('out/proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
r("(exact rational\narithmetic). So $d_*\\le\\hat d:=0.2492$.","(exact rational\narithmetic). The inequality is strict and $B(d)$ is continuous in $d$, so $d_*<\\hat d:=0.2492$.")
r(" If $d_*=\\hat d$ the witness of [C1] itself shows attainment. By Lemma 2"," This is possible as $d_*<\\hat d$. By Lemma 2")
r("The infimum $d_*$ is attained, and $0.13<d_*\\le0.2492$.","The infimum $d_*$ is attained, and $0.13<d_*<0.2492$.")
r("*Proof.* Write $D,Q,A,Y,M$ for","*Proof.* First pass to a subsequence along which $R\\alpha$ tends to its lower limit. Write $D,Q,A,Y,M$ for")
s=s.replace("Lemma 14","Lemma 13")
open('out/proof.md','w').write(s)
v=open('out/verify.py').read();v=v.replace("Lemma 14","Lemma 13")
i=v.index("WITNESS = ");j=v.index("\n",i);import textwrap
v=v[:i]+"\n".join(textwrap.wrap(v[i:j],110,subsequent_indent=" "*11,break_long_words=False))+v[j:]
open('out/verify.py','w').write(v)
E
cat > out/README.md <<'E'
# PC-9010765: the least reverse bending selects one universal main field

**Answer: yes.** There is a single continuous positive function $f_*$ on $[0,1]$, equal to one on $[0,t_*]$ and strictly decreasing on $[t_*,1]$, such
that every feasible sequence with $R\to\infty$ and $\alpha=a_R+o(1/R)$ has $f_R\to f_*$ in $L^2(0,1)$.

Certified constants: $d_*=\lim Ra_R\in[0.249134,0.249156]$, $t_*\in[0.704858,0.704934]$, $f_*(1)\in[0.159593,0.159613]$.

## Idea

The question reduces to the minimizers of a limit problem on $(0,1)$. Every minimizer solves a second order system and is fixed by three numbers
$(z_0,P_0/z_0,b)$. New a priori inequalities confine them to a small region. An interval subdivision then excludes everything outside a cube of radius
$0.005$. In the cube the residual map of the boundary conditions is injective, and a sign argument gives the shape.

## Claims

1. A priori facts: $0.13<d_*<0.2492$ (exact rational witness for the upper bound), and every minimizer has its parameters in $[0.25,1.05]\times[0,0.5]\times[0.14,3.1]$.
2. Every minimizer has its parameters in the cube of radius $0.005$ about $(0.26693926,0.34958235,0.37270626)$. Certificate: `exclusion_tree.txt`, 9107 boxes.
3. The residual map is injective on that cube, so the limit problem has exactly one minimizer.
4. On the cube the cap is active on one initial interval only, and the profile is strictly decreasing afterwards.
5. Enclosures of $d_*$, $b_*$, $t_*$, $f_*(1)$ and of the start values.
6. The theorem above. It follows from claims 1 to 5 and the reduction proved in `proof.md`, Sections 1 to 4.

Claims 1 to 5 are checked by `verify.py`. The reasoning that connects them is in `proof.md`. The line for claim 6 in the output only says that all parts passed.

## Reproduce

    python3 -I verify.py

About 45 seconds on one core. It needs numpy. It prints one line per claim and exits with 0 only if every claim passes and every negative control is rejected.
The stored output is `check_output.txt`.

## Files

- `proof.md`: full proof.
- `verify.py`, `exclusion_tree.txt`: checker and certificate. The checker does no search.
- `src/gen.cpp`: the search that produced the certificate (plain doubles, not part of the proof).
- `src/cross_check.cpp`: a second program for claim 2 with its own subdivision, hardware directed rounding and bisection for the roots. It reads no certificate.
- `src/random_test.py`: float tests (random starts for the limit problem, finite differences against the enclosed Jacobian, root enclosures at 50 digits). It needs scipy and mpmath.
- `runs/`: outputs of these programs.

## Relation to earlier work

The closest earlier result is the note by X. Zhang and Z. Cui attached to the proposal of this problem. It contains the reduction, existence and the
stationary system, and it leaves uniqueness and the contact set open. We prove the reduction again in full. Uniqueness, the shape and the enclosures are new.

## What stays open

Nothing of the stated question. Not treated: a rate for $f_R\to f_*$, the second order term of $a_R$, and a proof of uniqueness without a computer.
The result is about the ideal half-cell drift model of the statement.
E
cp work/cross_0.log /dev/null; export OMP_NUM_THREADS=1; cd out
(for s in 0 1 2 3; do ../work/cross $s 4 > ../work/c4_$s.log 2>&1 & done; (python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") & (mkdir -p ../work/clean && cp verify.py exclusion_tree.txt ../work/clean/ && cd ../work/clean && OMP_NUM_THREADS=1 /TOOLS/python3 -I verify.py > o.txt 2>&1; echo "second interpreter exit $?") & wait) 2>/dev/null
cat ../work/c4_*.log > runs/cross_check.log; cat ../work/rt_*.log > runs/random_test.log; cat runs/*.log; diff <(sed 's/([0-9.]* s)//' check_output.txt) <(sed 's/([0-9.]* s)//' ../work/clean/o.txt) && echo same; tail -3 check_output.txt; date -u
````

### TOOL RESULT  2026-12-27T18:21:02

````
verify exit 0
second interpreter exit 0
slice 0 of 4: everything outside the cube excluded, 2673 leaves, 25 inside, 3106128 steps
slice 1 of 4: everything outside the cube excluded, 2158 leaves, 0 inside, 460784 steps
slice 2 of 4: everything outside the cube excluded, 2652 leaves, 0 inside, 669744 steps
slice 3 of 4: everything outside the cube excluded, 1940 leaves, 0 inside, 525056 steps
bad=0 tested=17901 leaves=8795 apriori=273 inside=39 maxdepth=36 leafsteps=1053312 time=1.0
25 10586 1448 7840 0 3411 80 147 
jacobian: 2000 random pairs in the cube, max of |J0inv dr - dp|/(H|dp|) = 0.1069 (must be below 1)
root: 3000 random root enclosures tested at 6 points with 50 digits, 0 violations
starts: 60 random starts, final log ratio in [6.52e-05, 6.52e-05], L2 distance to f_* at most 3.59e-04
starts: 60 random starts, final log ratio in [6.52e-05, 6.52e-05], L2 distance to f_* at most 3.59e-04
same
negative control, truncated tree: rejected as it must be
negative control, cube without subdivision: rejected as it must be
CLAIM 6: PASS  all parts together: exactly one minimizer, equal to 1 on [0,t_*] and strictly decreasing after t_*  (41.4 s)
Sun Dec 27 18:21:02 UTC 2026
````

### TOOL CALL Bash  2026-12-27T18:21:29

````
command:
cd /WORK/PC-9010765; T=/TOOLS
(python3 -I $T/list_issues.py PC-9010765 --comments 10765 2>&1 | tail -c 300; curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://api.github.com/repos/DelicateNorman/emittance-barrier/commits?per_page=5' | python3 -I -c "import sys,json;print([(c['sha'][:7],c['commit']['author']['date']) for c in json.load(sys.stdin)])")
D=$(date -u '+%Y-%m-%d %H:%M')
cat >> out/log.md <<E

- 2026-12-27 18:03 UTC: main session started. Public issue search: no issue on this problem.
- 2026-12-27 18:03 to 18:16 UTC, in this order. (1) Rederived the reduction with concave functions instead of measures. No gap found.
  (2) New a priori relations between the three parameters (a range for D from the start value, a range for b from D, a lower bound for P(0)). They cut the exclusion from about 40 million to about 1.1 million box steps.
  (3) Search program for the subdivision, radius 0.005. (4) Weighted norm for the injectivity test: 1000 sub-boxes are enough, factor 0.8201.
  (5) Checker with outward rounding. First run failed on claims 2 and 3. Causes: a cruder bound for the integral of t^2 than in the search, and a wrong preconditioning matrix typed in by hand. Both corrected, then all claims passed.
  (6) Second order step for the constants. (7) Independent C++ cross-check of the exclusion passed. Random starts, finite differences and 50 digit root tests passed.
- 2026-12-27 18:16 UTC: repeated the search for prior work (four web searches, citing papers, public issues, the proposers' repository). No uniqueness result found. Dead end: a Fermilab talk by Ho on minimizing the TME (found through a search) is behind an access check and could not be opened.
- 2026-12-27 18:21 UTC: proof written. Final checker run passed with two Python interpreters, same output.
- $D UTC: last public issue search and last look at the proposal thread and the proposers' repository: nothing new. Deliverables finished.
E
cat >> out/sources.md <<'E'

Added by the main session:

- X. Zhang and Z. Cui, the note named above, sections 1 to 13 read again. Taken: the reduction, the stationary system, the quoted sentence of its section 9. All of it is proved again in proof.md.
- https://arxiv.org/abs/2601.14591 . Abstract and headings. Uniqueness of ground states of a Hartree equation. Different functional, no overlap.
- https://doi.org/10.1103/2y9b-ms8h . Only the abstract read, through Crossref. Construction of multibend lattices. No overlap.
- Four web searches (optimal profile and uniqueness, theses, personal pages and Zenodo, general uniqueness theorems) and the list of papers citing arXiv:1810.11286. No uniqueness or selection theorem found.
- Not opened: Ho, talk on the minimization of the TME in storage rings, indico.fnal.gov event 4678 (access check).
E
python3 - <<'E'
import json,re,numpy,sys
r=dict(
[setup field],claim="full solution",
title="Yes: least reverse bending selects one universal main field, capped up to t*=0.7049, then decreasing",
open_part="The whole question: whether all asymptotically optimal designs share one main field profile with a single transition from the cap. The proposal left uniqueness of the limiting minimizer and the number of contact intervals open.",
builds_on="None (no earlier submission). The reduction to a limit problem follows the note by X. Zhang and Z. Cui attached to proposal issue #10765 and is proved again in full.",
result="The answer is yes. There is exactly one continuous positive $f_*$ on $[0,1]$, equal to one on $[0,t_*]$ and strictly decreasing on $[t_*,1]$, such that every feasible sequence with $R\\to\\infty$ and $\\alpha=a_R+o(1/R)$ has $f_R\\to f_*$ in $L^2(0,1)$. The question is reduced to the minimizers of a limit problem, and each minimizer is fixed by three numbers $(z_0,P_0/z_0,b)$. New a priori inequalities and an interval subdivision into 9107 boxes show that every global minimizer has these numbers in a cube of radius 0.005. On that cube the residual map of the boundary conditions is injective (contraction factor at most 0.8202 in a weighted norm), so there is exactly one minimizer. A sign argument on the cube gives the single transition and the strict decrease. Certified values: $R a_R\\to d_*$ with $0.249134\\le d_*\\le 0.249156$, $0.704858\\le t_*\\le 0.704934$ and $0.159593\\le f_*(1)\\le 0.159613$.",
checker_note="verify.py re-checks every box of the certificate, the injectivity, the shape and the constants in interval arithmetic with outward rounding (about 45 seconds) and rejects four negative controls. A separate C++ program with its own subdivision and hardware directed rounding confirms the exclusion, and 120 random starts of a float optimizer all reach the same profile.",
sources=[
"X. Zhang and Z. Cui, note attached to the proposal, https://github.com/DelicateNorman/emittance-barrier/blob/af92053fbab1c15270118b4c67f8f558750d2902/proof.md, reduction, stationary system, statement that uniqueness is open",
"B. Riemann and A. Streun, arXiv:1810.11286, https://arxiv.org/abs/1810.11286, model and numerical observations on reverse bending",
"T. Zhang and X. Huang, arXiv:1812.07125, https://arxiv.org/abs/1812.07125, abstract and word search, numerical optimization of cells",
"S. Papadopoulou, F. Antoniou and Y. Papaphilippou, arXiv:1806.07318, https://arxiv.org/abs/1806.07318, abstract and word search, restricted profiles",
"J. Guo and T. Raubenheimer, EPAC 2002 WEPLE001, https://jacow.org/e02/papers/WEPLE001.pdf, numerical optimal profile without a cap",
"C. Wang, Y. Wang and Y. Peng, IPAC 2010 THPE039, https://accelconf.web.cern.ch/IPAC10/papers/thpe039.pdf, numerical optimal profiles at fixed peak field",
"arXiv:1706.04070, https://arxiv.org/abs/1706.04070, abstract and section 1, uniqueness by convexity for energies with a density bound, does not cover this functional"],
software="Python %s, numpy %s, scipy 1.16.3 and mpmath 1.4.1 (tests only), g++ 11.4.0 (search and cross-check)"%(sys.version.split()[0],numpy.__version__),
notes=[
"Method: compactness reduction, a priori inequalities, interval exclusion with a certificate, interval variational equation for injectivity, monotonicity of the switching function for the shape.",
"Hypotheses: exactly those of the question (ideal symmetric half-cell drift model, measurable signed curvature with a peak bound, b_0 > c > 0, F at most 1).",
"The uniqueness proof is computer-assisted. The reduction and the logic are written out in proof.md.",
"Closest earlier result: the note by Zhang and Cui, with the reduction, existence, the stationary system and 0.130 < d_* < 0.24920. New beyond it: uniqueness of the minimizer, the single transition, the strict decrease, and tight enclosures.",
"Not treated: a rate of convergence of the profiles and the second order term of a_R.",
"A 2007 paper by Nagaoka and Wrulich on the variational profile and one Fermilab talk could not be opened."],
[setup field])
assert len(r['title'])<=110,len(r['title'])
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(r['title']),r['software'])
E
cd out; grep -n ';' README.md proof.md log.md sources.md summary.json check_output.txt runs/*.log | cut -c1-160; grep -n -i -E 'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|user' -r . | cut -c1-160; ls -R . ; du -sh .; rm -rf __pycache__; rm -rf ../work/clean; sed -n 1,8p log.md | cut -c1-300
````

### TOOL RESULT  2026-12-27T18:21:30

````
0 issue(s) name PC-9010765
[('af92053', '2026-12-27T15:57:41Z')]
100 Python 3.12.9, numpy 2.3.4, scipy 1.16.3 and mpmath 1.4.1 (tests only), g++ 11.4.0 (search and cross-check)
grep: ./__pycache__/verify.cpython-312.pyc: binary file matches
.:
README.md
__pycache__
check_output.txt
exclusion_tree.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./__pycache__:
verify.cpython-312.pyc

./runs:
cross_check.log
gen.log
random_test.log

./src:
cross_check.cpp
gen.cpp
random_test.py
220K	.
# Log (UTC)

- 2026-12-27 17:43. Started. Read the problem statement and the review thread. No earlier answer is recorded.
- 2026-12-27 17:46. Scanned the three shooting parameters in floating point. One stationary trajectory found. Some Newton starts did not converge, so the scan is only evidence. 200 random starts of a binned search gave one profile.
- 2026-12-27 17:48. First interval exclusion prototype was too slow and used an unsound lower floor on the field. First finite R search was badly scaled and mostly returned infeasible points. Both were replaced.
- 2026-12-27 17:50. Enlarged the parameter box after rechecking the bound on b. Seven of eight slices closed outside a cube of radius 0.02. The last slice did not finish.
- 2026-12-27 17:51. The bound z(0) <= 0.9195 makes the last slice unnecessary. Exclusion works to radius 0.005 and stalls at 0.002.
- 2026-12-27 17:52. Interval Jacobian prototype on the cube of radius 0.005 gave norm 0.911, below one. All computations so far use plain double precision without outward rounding, so they are not yet a proof.
````

### TOOL CALL Bash  2026-12-27T18:21:35

````
command:
cd /WORK/PC-9010765; sed -i 's/They cut the exclusion from about 40 million to about 1.1 million box steps./They cut the exclusion to about 1.1 million box steps (rough estimate for the earlier prototype: 40 million)./' out/log.md; echo "- 18:23 all deliverables written, verify exit 0. DONE [setup value]." >> notes.md; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d))"; grep -c PASS out/check_output.txt; ls out
````

### TOOL RESULT  2026-12-27T18:21:35

````
[setup value] full solution 11
7
README.md
check_output.txt
exclusion_tree.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-27T18:21:37

Done.

## USER  2026-12-27T18:37:01

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T18:37:03

````
command:
cd /WORK/PC-9010765; date -u; wc notes_review.md; cat notes_review.md; ls -la . out | head -50
````

### TOOL RESULT  2026-12-27T18:37:04

````
Sun Dec 27 18:37:04 UTC 2026
  132  1951 11806 notes_review.md
[setup line removed]
Closest earlier result: X. Zhang and Z. Cui, note attached to proposal #10765 (github.com/DelicateNorman/emittance-barrier, commit af92053, proof.md sections 4-12 and 18): reduction, existence, stationary system and 0.130 < d_* < 0.24920, with uniqueness and the contact set stated as open (section 9, line 197)
[setup line removed]

# Review report, PC-9010765 (2026-12-27, 18:21 to 18:40 UTC)

## 1. Does it settle the whole question?

Question, part by part (from input/problem.json):

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Model: R>=1, measurable signed k, abs(k)<=R, int k=1, b_0>c>0, F<=1, a_R = inf alpha | same model, nothing narrowed | proof.md sections 0 and 1, eq. (1) |
| "a single ... function f_*" (one limit for all sequences) | settled | Propositions D and E (exactly one minimizer of the limit problem) with Corollary C |
| "continuous positive ... on [0,1]" | settled | Lemma 6 |
| "equal to one on [0,t_*]" with 0<t_*<1 | settled | Proposition F, t_* in [0.704858, 0.704934] |
| "strictly decreasing on [t_*,1]" | settled | Proposition F (S'>0 and f'<0 after t_1, claim 4) |
| "every feasible sequence with R to infinity and alpha = a_R + o(1/R)" | settled, for all such sequences, no extra hypothesis | Propositions A, B and Corollary C. The condition R alpha <= 1/4 in Proposition A holds for large R because R a_R tends to d_* < 0.2492 |
| "f_R to f_* in L^2(0,1)" | settled, same norm | Proposition A, strong convergence step |

No word of the question was narrowed. The answer is "yes" and "full solution" is the right claim type.

## 2. What I checked and how

All my code is in ref/, logs in runs/.

**Statement.** Same model, same F, same f_R. I rebuilt a finite-R design from the recovery construction and evaluated F with the
original formula of the problem (ref/lemma_test.py). R=1e5: F=1.00062 at d=0.2490, 0.999991 at d=0.24915, 0.99936 at d=0.2493.
R=1e3: F crosses 1 between d=0.2493 and 0.2500. This confirms the scaling (1), the factor 3 sqrt(15)/2 and the meaning of d.

**Proof, line by line.** I rederived every step of sections 1 to 9 by hand. Points rechecked in detail: eq. (2) and (3), all parts
of Lemma 1 (including the log-derivative in (d) and the pi/2 integral in (e)), the lower semicontinuity trick in Lemma 2, Lemma 4(a)
(0.846 and 0.357>1/3), the Chebyshev step in Lemma 5, the first variation in Lemma 6 (the bracket and eq. (8)), every estimate of
Proposition A (the constants 1/128, 5/4, 4/(9 pi)>0.141>0.108), the recovery design (m = alpha(R-alpha)), Lemma 7, Lemma 9
(convexity in b, sign of the b-derivative), Lemma 10 (c),(d), the difference equations of Lemma 12, the argument of Proposition E,
the polynomial (12) and Lemma 13. I found no gap. Numerical tests on cases of my own:
- Lemma 1 (b) to (h): 400 random profiles (ramps, oscillating, step functions), 0 violations.
- At my own float solution: V = K(1/f) to 6e-8, P = K(f^2 z) to 3e-9, int f^2 z = 0.1215 > 0, I(r) > 0, Lemma 7(b)
  0.1559 <= b = 0.3727 <= 0.3764, Lemma 7(c), Lemma 10(c),(d) at 80 nodes: 0 violations. Lemma 9: 3000 triples, 0 violations.

**Key numbers recomputed independently** (ref/shoot.py, scipy DOP853 plus brentq, no code from the submission):
root (z0, q, b) = (0.26693925, 0.34958235, 0.37270621), d = 0.249144617, D = 0.897329396, P0 = 0.093317250, t_* = 0.704895801,
f(1) = 0.159602801, S(0) = -0.108276, 135AB/D^2 = 1 to 4e-16. All inside the enclosures of claim 5. First f<1 on my grid at t=0.7049,
f strictly decreasing afterwards. My finite-difference Jacobian gives max abs(JINV0 J - 1) = 6.1e-4 at the root.

**Globality, independent evidence.**
- ref/opt.py: direct minimization of d over step functions with 60 bins (exact formulas for step profiles, L-BFGS-B), 36 starts of four
  kinds (random, oscillating, two-level, reversed ramps). Al
[... 9887 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T18:37:04

````
command:
python3 -I /TOOLS/list_issues.py PC-9010765 --comments 10765 2>&1 | tail -c 1500
````

### TOOL RESULT  2026-12-27T18:37:04

````
0 issue(s) name PC-9010765
````

### TOOL CALL Bash  2026-12-27T18:37:45

````
command:
cd /WORK/PC-9010765; cat > work/rev.py <<'E'
def edit(fn,reps):
    s=open(fn).read()
    for a,b in reps:
        assert s.count(a)==1,(fn,a[:70],s.count(a));s=s.replace(a,b)
    open(fn,'w').write(s)
edit('out/verify.py',[
('def show(x, k):','''def upto(x, k):
    """Decimal string with k digits that is >= x."""
    return "%.*f" % (k, (Fr(float(x)) * 10 ** k).__ceil__() / 10 ** k)


def downto(x, k):
    """Decimal string with k digits that is <= x."""
    return "%.*f" % (k, (Fr(float(x)) * 10 ** k).__floor__() / 10 ** k)


def show(x, k):'''),
('''    s = "witness ratio %.6f, lower bound for d %.4f, M<%.4f, b in [%.4f,%.4f]" % (float(r), low.l, M, blo, bup)''',
'''    s = "witness ratio<=%s, lower bound for d %s, M<=%s, b in [%s,%s]" % (
        upto(up(float(r)), 6), downto(low.l, 4), upto(M, 4), downto(blo, 4), upto(bup, 4))'''),
('max (Hv)_i/v_i = %.4f" % (rho if v is not None else np.nan))','max (Hv)_i/v_i <= %s" % (upto(up(rho), 4) if v is not None else "none"))'),
('''S(0)<=%.4f, cap surely active up to t=%.4f, afterwards (b^2t^2+z^2)'>=%.4f and P'<=%.4f"
        % (S0.h, info["first"], info["amono"], info["pmax"]))''','''S(0)<=%s, cap surely active up to t=%s, afterwards (b^2t^2+z^2)'>=%s and P'<=%s"
        % (upto(S0.h, 4), downto(info["first"], 4), downto(info["amono"], 4), upto(info["pmax"], 4)))'''),
('''        cap, free = S.h <= 0, (S.l > 0) & (Ps.l >= 0)
        Fs = (2 * Q - 2 *''','''        cap, free = S.h <= 0, S.l > 0
        Qp = pick(Ps.l >= 0, Q, hull(Q, 0.0))                       # derivative of max(P,0): P' or 0
        Fs = (2 * Qp - 2 *'''),
])
edit('out/src/random_test.py',[
('print("starts: 60 random starts,','print("starts, seed %d: 60 random starts,'),
('% (min(v), max(v), max(r)))','% (seed, min(v), max(v), max(r)))'),
('print("jacobian: 2000','print("jacobian, seed %d: 2000'),
('% np.max(e / (H @ np.abs(p - q))))','% (seed, np.max(e / (H @ np.abs(p - q)))))'),
('print("root: %d','print("root, seed %d: %d'),
('% (N, bad))','% (seed, N, bad))'),
])
edit('out/proof.md',[
('in the coordinates $(z_0,q,b)$.\n','''in the coordinates $(z_0,q,b)$.
Its end points are the double precision numbers that the checker computes for centre minus $0.005$ and centre plus $0.005$. They differ from the decimal values only by rounding (less than $10^{-15}$). The checker uses the same numbers in [C2], [C3] and [C4], so $\\mathcal Q$ is one and the
same set in Sections 6 to 9. In the same way the decimals that bound $\\mathcal B$, the centre, and the clamp level $0.3$ of Section 7 stand for the double precision numbers used by the checker.
'''),
('''At almost every point of the segment its derivative along the segment is either $0$ or the
derivative of the root $\\varphi$, with $\\partial_P$ replaced by $0$ where $P<0$. Indeed on $\\{S>0\\}$ the function is $\\varphi$. On $\\{S\\le0\\}$ it is the constant 1, and at almost every point of a set where a differentiable function is constant its derivative is zero. The same remark applies to $P_+$ on $\\{P\\le0\\}$. Integration along the segment gives
$$\\Delta f=\\xi_z\\Delta z+\\xi_P\\Delta P+\\xi_b\\Delta b,$$
with $\\xi$ measurable in $t$ (Fubini), and with each coefficient''','''We compute its derivative there.
Let $y_\\theta=(z_\\theta,P_\\theta,b_\\theta)$, $0\\le\\theta\\le1$, be the affine parametrization of the segment, let $S_\\theta$ be the value of $S$ at $(z_\\theta,(P_\\theta)_+,b_\\theta)$, and let $g(\\theta)=\\Phi(t,z_\\theta,(P_\\theta)_+,b_\\theta)$.

*Where $S_\\theta>0$.* This set of $\\theta$ is open and $g=\\varphi(t,z_\\theta,(P_\\theta)_+,b_\\theta)$ on it. By (11) and the implicit function theorem $\\varphi$ is $C^1$ in a neighbourhood of each such argument, also at $P=0$. As $P_\\theta$ is affine, $(P_\\theta)_+$ is differentiable except for at most one $\\theta$, with derivative
$\\mathbf 1_{\\{P_\\theta>0\\}}\\Delta P$. So the chain rule gives $g'=\\varphi_z\\Delta z+\\mathbf 1_{\\{P_\\theta>0\\}}\\varphi_P\\Delta P+\\varphi_b\\Delta b$ for all but at most one $\\theta$.

*Where $S_\\theta\\le0$.* This set is closed and $g=1$ on it. All but countably many of its points are accumulation points of the set. At such a point, if $g$ is differentiable, the difference quotients along the set are $0$, so $g'=0$. The Lipschitz function $g$ is differentiable almost everywhere.

Put $\\chi=\\mathbf 1_{\\{S_\\theta>0\\}}$ and integrate $g'$ over $[0,1]$. This gives
$$\\Delta f=\\xi_z\\Delta z+\\xi_P\\Delta P+\\xi_b\\Delta b,\\qquad
\\xi_z=\\int_0^1\\chi\\varphi_z\\,d\\theta,\\quad \\xi_P=\\int_0^1\\chi\\mathbf 1_{\\{P_\\theta>0\\}}\\varphi_P\\,d\\theta,\\quad \\xi_b=\\int_0^1\\chi\\varphi_b\\,d\\theta .$$
*Measurability.* $(t,\\theta)\\mapsto y_\\theta(t)$ is continuous, since both solutions are continuous in $t$. So $\\{S_\\theta(t)>0\\}$ is open and $\\{P_\\theta(t)>0\\}$ is open in $(t,\\theta)$, and $\\varphi_z,\\varphi_P,\\varphi_b$ are continuous and bounded on the first set. The three integrands are bounded Borel functions of $(t,\\theta)$. By
Fubini's theorem $\\xi_z,\\xi_P,\\xi_b$ are bounded Borel functions of $t$. Each coefficient lies'''),
('''on the free branch, $f'=0$ on the cap, and the hull of both when the branch is undecided.''','''on the free branch, $f'=0$ on the cap, and the hull of both when the branch is undecided. In the clamped system $P$ enters $\\Phi$ through $P_+$, whose derivative is $P'$ where $P>0$ and $0$ where $P<0$. So on a step where the enclosure of
$P$ contains negative numbers, the interval for $P'$ in this formula is replaced by its hull with $0$. This covers both cases, and no sign of $(b^2t^2+z^2)'$ is needed.'''),
])
edit('out/README.md',[('The result is about the ideal half-cell','''Two sources could not be opened: the paper of Nagaoka and Wrulich, NIM A 575, 292 (2007), on emittance minimization by field variation, and a Fermilab talk by Ho.
Nothing seen in the works that cite the former suggests a uniqueness theorem.
The result is about the ideal half-cell''')])
edit('out/summary.json',[('and 120 random starts of a float optimizer all reach the same profile.','and two runs of 60 random starts of a float optimizer (seeds 1 and 2) all reach the same profile.')])
E
python3 work/rev.py; grep -n "convex hull of \$0\$" out/proof.md | cut -c1-200
export OMP_NUM_THREADS=1; cd out
(python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") & for a in "starts 1" "starts 2" "jacobian 1" "root 1"; do (timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?") & done
(U='Mozilla/5.0 (compatible; generic-research-client)'; curl -s -m 40 -A "$U" 'https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/10765/comments' | python3 -I -c "import sys,json;print('comments',[(c['created_at'],c['user']['login']) for c in json.load(sys.stdin)])"
curl -s -m 40 -A "$U" 'https://api.github.com/repos/DelicateNorman/emittance-barrier/commits?per_page=5' | python3 -I -c "import sys,json;print('commits',[(c['sha'][:7],c['commit']['author']['date']) for c in json.load(sys.stdin)])"
curl -s -m 40 -A "$U" 'https://api.openalex.org/works?search=Nagaoka%20Wrulich%20emittance%20minimisation%20longitudinal%20dipole%20field%20variation&per-page=3' | python3 -I -c "import sys,json;[print(w['title'],w['publication_year'],w['doi'],w['open_access']['oa_url'],bool(w.get('abstract_inverted_index'))) for w in json.load(sys.stdin)['results']]") & wait
cat ../work/rt_*.log > runs/random_test.log; cat runs/random_test.log check_output.txt; date -u
````

### TOOL RESULT  2026-12-27T18:38:28

````
comments [('2026-12-27T16:01:23Z', 'Schuture')]
root 1 exit 0
commits [('af92053', '2026-12-27T15:57:41Z')]
starts 1 exit 0
starts 2 exit 0
Low emittance lattice design from first principles: Reverse bending and longitudinal gradient bends 2019 https://doi.org/10.1103/physrevaccelbeams.22.021601 https://link.aps.org/pdf/10.1103/PhysRevAccelBeams.22.021601 True
Numerical optimization of a low emittance lattice cell 2019 https://doi.org/10.1016/j.nima.2019.01.065 https://www.sciencedirect.com/science/article/am/pii/S0168900219301251 False
Study of Ultra-low Emittance Design for SPEAR3 2014 https://doi.org/10.18429/jacow-ipac2014-mopro105 https://www.osti.gov/biblio/1215473 True
jacobian 1 exit 0
verify exit 0
[1]   Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )
[2]   Done                    ( timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?" )
[3]   Done                    ( timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?" )
[4]   Done                    ( timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?" )
[5]-  Done                    ( timeout 110 python3 -I src/random_test.py $a > ../work/rt_${a// /_}.log 2>&1; echo "$a exit $?" )
[6]+  Done                    ( U='Mozilla/5.0 (compatible; generic-research-client)'; curl -s -m 40 -A "$U" 'https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/10765/comments' | python3 -I -c "import sys,json;print('comments',[(c['created_at'],c['user']['login']) for c in json.load(sys.stdin)])"; curl -s -m 40 -A "$U" 'https://api.github.com/repos/DelicateNorman/emittance-barrier/commits?per_page=5' | python3 -I -c "import sys,json;print('commits',[(c['sha'][:7],c['commit']['author']['date']) for c in json.load(sys.stdin)])"; curl -s -m 40 -A "$U" 'https://api.openalex.org/works?search=Nagaoka%20Wrulich%20emittance%20minimisation%20longitudinal%20dipole%20field%20variation&per-page=3' | python3 -I -c "import sys,json;[print(w['title'],w['publication_year'],w['doi'],w['open_access']['oa_url'],bool(w.get('abstract_inverted_index'))) for w in json.load(sys.stdin)['results']]" )
jacobian, seed 1: 2000 random pairs in the cube, max of |J0inv dr - dp|/(H|dp|) = 0.1069 (must be below 1)
root, seed 1: 3000 random root enclosures tested at 6 points with 50 digits, 0 violations
starts, seed 1: 60 random starts, final log ratio in [6.52e-05, 6.52e-05], L2 distance to f_* at most 3.59e-04
starts, seed 2: 60 random starts, final log ratio in [6.52e-05, 6.52e-05], L2 distance to f_* at most 3.59e-04
arithmetic test: PASS
CLAIM 1: PASS  a priori facts. witness ratio<=0.999760, lower bound for d 0.1305, M<=1.1720, b in [0.1457,3.0545]  (0.3 s)
CLAIM 2: PASS  every minimizer has (z0,P0/z0,b) in the cube of radius 0.005. 9107 leaves of the certificate, by kind {'0': 2184, '1': 2520, '2': 1942, '3': 1099, '4': 310, '5': 321, '6': 419, 'A': 273, 'I': 39}, 1053312 box steps  (8.8 s)
CLAIM 3: PASS  residual map injective on the cube, max (Hv)_i/v_i <= 0.8201  (17.2 s)
CLAIM 4: PASS  shape on the cube. S(0)<=-0.0959, cap surely active up to t=0.6923, afterwards (b^2t^2+z^2)'>=0.1425 and P'<=-0.1160  (17.2 s)
CLAIM 5: PASS  constants. d_* in [0.249134, 0.249156], b_* in [0.372694, 0.372719], t_* in [0.704858, 0.704934], f_*(1) in [0.159593, 0.159612], D in [0.897304, 0.897356], z0 in [0.266934, 0.266944], P0 in [0.093315, 0.093320]  (40.3 s)
negative control, flat profile as witness: rejected as it must be
negative control, cube passed off as an excluded leaf: rejected as it must be
negative control, truncated tree: rejected as it must be
negative control, cube without subdivision: rejected as it must be
CLAIM 6: PASS  all parts together: exactly one minimizer, equal to 1 on [0,t_*] and strictly decreasing after t_*  (43.1 s)
Sun Dec 27 18:38:28 UTC 2026
````

## ASSISTANT  2026-12-27T18:38:33

The corrected enclosure also tightens the upper bound for `f_*(1)` to 0.159612. I'll carry that through all the files and check that every quoted number matches the checker's output.

### TOOL CALL Bash  2026-12-27T18:38:40

````
command:
cd /WORK/PC-9010765; sed -i 's/0\.159613/0.159612/g' out/README.md out/proof.md out/summary.json
cat >> out/log.md <<'E'
- 2026-12-27 18:37 to 18:39 UTC: revision after a review report. The report found no gap and listed minor points. Changes:
  (1) All printed bounds of the checker are now rounded in the safe direction. The old output had M<1.1719 (computed 1.17192) and a cap time 0.6924 (computed 0.69238), both rounded to nearest. No claim used the printed digits.
  (2) Second order step: when P may be negative, the derivative of max(P,0) is now enclosed by the hull of P' and 0. Before, the enclosure was valid only because b^2t^2+z^2 increases there. The upper bound for f_*(1) changed from 0.159613 to 0.159612. The other constants did not change.
  (3) proof.md: the cube is stated to have the double precision end points of the checker. The proof of Lemma 12 now spells out the derivative almost everywhere and the measurability.
  (4) The random tests print their seeds. The 120 random starts are two runs of 60 with seeds 1 and 2. All tests were run again and passed.
  (5) Another search for the 2007 paper of Nagaoka and Wrulich found no open copy. README.md names the two sources that could not be opened.
  (6) Checker run again: all claims pass, all negative controls rejected, exit code 0.
- 2026-12-27 18:38 UTC: proposal thread (one automatic comment), public issues (none on this problem) and the proposers' repository (one commit) checked again. Nothing new.
E
echo "- 18:40 revision after notes_review.md done (all 7 points, plus outward printing of all bounds)." >> notes.md
cd out; rm -rf __pycache__; python3 -I - <<'E'
import json,re
o=open('check_output.txt').read();d=json.load(open('summary.json'))
for fn in ('README.md','proof.md','summary.json'):
    s=open(fn).read();nums=set(re.findall(r'\d\.\d{6}(?!\d)',s));print(fn,'six-digit numbers not in checker output:',[n for n in nums if n not in o])
print(d['setup field'],d['claim'],len(d['title']),d['checker_note'])
E
grep -n ';' README.md proof.md log.md sources.md summary.json check_output.txt runs/*.log | cut -c1-120; grep -rniE 'notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|user' . | cut -c1-120; grep -n -A24 'Lemma 12 (diff' proof.md | cut -c1-210; ls
````

### TOOL RESULT  2026-12-27T18:38:40

````
README.md six-digit numbers not in checker output: []
proof.md six-digit numbers not in checker output: ['0.704896', '0.249145']
summary.json six-digit numbers not in checker output: []
[setup value] full solution 100 verify.py re-checks every box of the certificate, the injectivity, the shape and the constants in interval arithmetic with outward rounding (about 45 seconds) and rejects four negative controls. A separate C++ program with its own subdivision and hardware directed rounding confirms the exclusion, and two runs of 60 random starts of a float optimizer (seeds 1 and 2) all reach the same profile.
239:**Lemma 12 (differences).** Let $\mathcal Q'\subset\mathcal Q$ be a box and suppose that on each step the enclosures of the clamped solutions for all $p\in\mathcal Q'$ satisfy $|z|<0.3$. For $p,p'\in\mathca
240-
241-*Proof.* Write $\Delta$ for differences between the solutions of $p'$ and $p$. Fix $t$. On the straight segment between $(z,P,b)$ and $(z',P',b')$ the function $\Phi(t,\cdot,(\cdot)_+,\cdot)$ is Lipschitz, 
242-Let $y_\theta=(z_\theta,P_\theta,b_\theta)$, $0\le\theta\le1$, be the affine parametrization of the segment, let $S_\theta$ be the value of $S$ at $(z_\theta,(P_\theta)_+,b_\theta)$, and let $g(\theta)=\Phi
243-
244-*Where $S_\theta>0$.* This set of $\theta$ is open and $g=\varphi(t,z_\theta,(P_\theta)_+,b_\theta)$ on it. By (11) and the implicit function theorem $\varphi$ is $C^1$ in a neighbourhood of each such argum
245-$\mathbf 1_{\{P_\theta>0\}}\Delta P$. So the chain rule gives $g'=\varphi_z\Delta z+\mathbf 1_{\{P_\theta>0\}}\varphi_P\Delta P+\varphi_b\Delta b$ for all but at most one $\theta$.
246-
247-*Where $S_\theta\le0$.* This set is closed and $g=1$ on it. All but countably many of its points are accumulation points of the set. At such a point, if $g$ is differentiable, the difference quotients along
248-
249-Put $\chi=\mathbf 1_{\{S_\theta>0\}}$ and integrate $g'$ over $[0,1]$. This gives
250-$$\Delta f=\xi_z\Delta z+\xi_P\Delta P+\xi_b\Delta b,\qquad
251-\xi_z=\int_0^1\chi\varphi_z\,d\theta,\quad \xi_P=\int_0^1\chi\mathbf 1_{\{P_\theta>0\}}\varphi_P\,d\theta,\quad \xi_b=\int_0^1\chi\varphi_b\,d\theta .$$
252-*Measurability.* $(t,\theta)\mapsto y_\theta(t)$ is continuous, since both solutions are continuous in $t$. So $\{S_\theta(t)>0\}$ is open and $\{P_\theta(t)>0\}$ is open in $(t,\theta)$, and $\varphi_z,\va
253-Fubini's theorem $\xi_z,\xi_P,\xi_b$ are bounded Borel functions of $t$. Each coefficient lies in the convex hull of $0$ and the range of
254-$$\varphi_z=\frac{-4z\varphi^3}{\Gamma_\varphi},\qquad\varphi_P=\frac2{\Gamma_\varphi},\qquad\varphi_b=\frac{\lambda\varphi^2-4bt^2\varphi^3}{\Gamma_\varphi}\qquad(\Gamma_\varphi\text{ from (11)})$$
255-over the (convex) box of enclosures. If $S\le0$ on the whole box, all coefficients are $0$. If $S>0$ and $P\ge0$ on the whole box, the value $0$ need not be added. Furthermore
256-$$\Delta z''=\frac{\Delta f}{ff'},\qquad\Delta P''=-(f')^2\Delta z-z(f+f')\Delta f ,$$
257-with $\Delta z(0)=\Delta z_0$, $\Delta P(0)=q'\Delta z_0+z_0\Delta q$ and zero initial derivatives (here $f'$ is the value of the second solution, not a derivative). This is a linear system with bounded mea
258-same way $\Delta\mathcal A=\int t^2(f+f')\Delta f$, $\Delta\mathcal B_2=\int(f'^2(z+z')\Delta z+z^2(f+f')\Delta f)$, $\Delta\mathcal D=\int\Delta f$, and
259-$\Delta(b\mathcal A)=b'\Delta\mathcal A+\mathcal A\Delta b$, $\Delta(\mathcal B_2/b)=\Delta\mathcal B_2/b'-\mathcal B_2\Delta b/(bb')$. This defines $J$.
260-
261-*Enclosure.* On a step, the range of $z$ uses $f\ge\min(1,\lambda b/(2(b^2u^2+0.09)))$, valid for the clamped system without any assumption, and is then improved as in Section 6 with Taylor's formula. The c
262-$[\text{guess}]$ around the interval at the left node. Let $\mathcal N$ be the image of the guess under Taylor's formula with all coefficients in their intervals. The checker verifies that $\mathcal N$ lies
263-$\mathcal N$ encloses it, and the step 
[... 208 more characters cut ...]
````

## ASSISTANT  2026-12-27T18:38:46

I fixed all seven points in the review. The checker passes every claim, rejects all four negative controls and exits 0, and the independent tests also pass. The verdict and the "full solution" claim are unchanged.

1. **Printed bounds:** every bound the checker prints now rounds in the safe direction. This also fixed one the review missed, a cap time printed as 0.6924 when the computed value is 0.69238.
2. **Steps where P may be negative (claim 5):** I corrected the enclosure in the code instead of only adding a sentence, so it no longer needs `a' > 0`. This tightened the upper bound for $f_*(1)$ from 0.159613 to 0.159612, and I updated that in every file. The other constants did not change.
3. **Cube endpoints:** `proof.md` now says the cube has the double-precision endpoints the checker uses.
4. **Random starts:** the log now records the seeds, and `summary.json` says two runs of 60 (seeds 1 and 2).
5. **Lemma 12:** the proof now spells out the almost-everywhere derivative and the measurability argument.
6. **Unopened sources:** one more search found no open copy of Nagaoka and Wrulich (2007). `README.md` now names both sources that could not be opened: that paper and the Fermilab talk by Ho.
7. **Timing risk:** I rechecked at 18:38 UTC. There are no public issues on this problem, only the automatic comment on the proposal, and no new commits from the proposers. This should be checked again just before release.

Done.
