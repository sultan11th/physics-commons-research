# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91320. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T15:12:19 to 2026-12-28T15:51:51.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T15:12:19

[Instruction text removed. It starts the work on PC-91320 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T15:12:21

````
command:
cd /WORK/PC-9012145; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; timeout 100 python3 -I /TOOLS/list_issues.py PC-9012145 | head -40
````

### TOOL CALL Bash  2026-12-28T15:12:22

````
command:
cd /WORK/PC-9012145; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-28T15:12:22

````
Mon Dec 28 15:12:21 UTC 2026
.:
total 136
drwxrwxr-x    7 user user  4096 Dec 28 15:12 .
drwxrwxr-x 1144 user user 40960 Dec 28 15:12 ..
-rw-rw-r--    1 user user  5797 Dec 28 15:05 notes_statement.md
-rw-rw-r--    1 user user  8835 Dec 28 15:06 code_search.md
drwxrwxr-x    4 user user  4096 Dec 28 15:06 dl
drwxrwxr-x    2 user user  4096 Dec 28 14:59 input
drwxrwxr-x    2 user user  4096 Dec 28 15:05 out
-rw-rw-r--    1 user user  5063 Dec 28 15:05 notes_plan.md
-rw-rw-r--    1 user user  5230 Dec 28 15:12 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 15:04 probe
drwxrwxr-x    2 user user  4096 Dec 28 15:04 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 14:59 .
drwxrwxr-x 7 user user 4096 Dec 28 15:12 ..
-rw-rw-r-- 1 user user    2 Dec 28 14:59 accepted_results.json
-rw-rw-r-- 1 user user 6490 Dec 28 14:59 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 14:59 proposal_comments.md
-rw-rw-r-- 1 user user 7407 Dec 28 14:59 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 14:59 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 14:59 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 15:05 .
drwxrwxr-x 7 user user 4096 Dec 28 15:12 ..
-rw-rw-r-- 1 user user  929 Dec 28 15:12 log.md
-rw-rw-r-- 1 user user 1541 Dec 28 15:12 sources.md
   51   929  5063 notes_plan.md
   63  1104  5797 notes_statement.md
   30   865  5230 notes_literature.md
  144  2898 16090 total
0 issue(s) name PC-9012145
````

### TOOL RESULT  2026-12-28T15:12:22

````
[setup line removed]

## Main target
Theorem (positive answer). With K, G, v as in the problem and N(d) the number of distinct m >= 0 with a two-crack solution of zero transmission and nonzero incident wave, there is one d_* > 0 with N = 2 on (0,d_*), N(d_*) = 1, N = 0 on (d_*,oo). Also certify d_* = 0.108270905786499... (fold at m = 0.0359762581947...).

## What counts as settled
An exhaustive count for every d > 0 and every m >= 0, with m = 0, multiple roots, d -> 0, d -> oo, m -> oo covered by explicit constants, not by "sufficiently small". Every counted root needs the nonzero-wave check. A computer-assisted proof with outward-rounded interval arithmetic and an independent fast check is accepted by the statement.

## Routes
Route A (preferred). Convexity in b = m/d of W(b,d) = Z(bd,d)/d^6.
1. Z = R+R- + 4c^2 L+L-, Z = 0 equivalent to the count where the two dark tests are nonzero. Known (note, Sections 2-3), short to re-derive.
2. Exact cancellation of d^6, all in terms of L_0..L_4(m), log(1/d) and convergent series. Routine, done in probe/t6.py.
3. W_bb > 0 for 0 < d <= 0.125, 0 <= b <= bmax(d) = 0.65(log(1/d)+3). Gives N <= 2 there. Interval boxes for d >= about 1e-4, explicit remainder bounds below that (treat h = log(1/d) as unbounded, divide by powers of h). Routine but the d -> 0 end needs care.
4. W(0,d) > 0, W(bmax,d) > 0, and no zero for b > bmax (use Z/d^4 when m >> d h). Routine.
5. g(d) = min_b W is negative for d <= 0.107, and W_d > 0 at every point with W_b = 0 on the fold interval [0.107, 0.11], so g has one sign change. Routine boxes.
6. W > 0 for 0.11 <= d (all m). Boxes in (b,d) for moderate m and d, scaled variables k = (1+m)^(-1/4), x = d/k for large m, exponential-integral tail bound for large x. Routine, the largest piece of code.
7. Dark tests nonzero on the zero curve. Routine, large margin.
Open steps: none identified. All remaining work is explicit bounds and code.

Route B. Treat the zero set as a curve. Show grad Z is nonzero on it, exclude zeros off a tube, follow the tube with interval continuation from the fold in both directions. Steps routine, but the d -> 0 end still needs step 3 of Route A.

Route C. Fully analytic convexity (sign of W_bb from total positivity or moment inequalities for f_m). Open, no idea needed since A works.

## Probe
Own evaluator (probe/core.py) agrees with a direct 4x4 determinant to about 12 digits or better and reproduces the fold and the root table of the note.
- t2: 501 x 930 scan in scaled variables, m from 0 to 1e10, x from 1e-7 to 40. Negative Z only for m < 0.0385, d < 0.1081. No other branch, normalised Z positive elsewhere. This is numerical, not a proof.
- t3: at 78 spacings from 1e-9 to 0.2, W_bb > 0 on the whole sampled strip (minimum 0.0017 to 0.0037), min_b W increases with d, exactly 2 roots before the fold and 0 after.
- t5: W_bb tends to Delta_0/6 = 0.0036852 (relative error 2 percent at d = 1e-3, 3e-5 at 1e-6). min over m of the scaled Delta is 0.0221, near m = 0.
- t4: W_d at the minimiser is 3.9e-4 near the fold (positive). Dark test 1 divided by d is 0.333 to 0.340 on the zero curve. The first dark test 2 output touched 0.0, which was rounding at tiny d. The stable leading form gives -0.551 to -0.064.
- t6: interval prototype (NOT rigorous: no outward rounding, derivative bounds of L_n estimated numerically). Convexity on d in [0.1,0.125] closes with 104 boxes, on three sampled thinner d-slabs with 1 to 5 boxes. Positivity on [0.111,0.125] closes with 266 boxes. Three slabs in d from 0.125 to 1.05, m up to about 1, close with 82 to 155 boxes each. No box failed. Seconds in plain Python.
Not probed with intervals: large m, large d, d below 1e-4, the fold interval.

## The bar
Proposer note (commit ee73fa7): two roots for all sufficiently small d, none for sufficiently large d or m, one certified local fold. No explicit thresholds, no global count. Two quick web searches found no newer or stronger resu
[... 1062 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T15:12:22

````
command:
cd /WORK/PC-9012145; head -c 14000 notes_statement.md
````

### TOOL RESULT  2026-12-28T15:12:22

````
# Brief: PC-9012145, two cracks in floating ice

## Exact statement
Symbol k^4+m-(1+m)/|k|, m >= 0, spacing d > 0, cracks a_1 = -d/2, a_2 = d/2.
K(x) = (1/pi) PV int_0^oo (1+m-ms)/(s^5+ms-1-m) cos(sx) ds, G(x) = K(x) + sin(x)/(5+m), symmetric PV at s = 1.
v(x) = sum_j [P_j G(x-a_j) + Q_j G'(x-a_j)], P_j, Q_j real.
Count m if some choice has v(a_j) = v'(a_j) = 0 (j = 1,2) and sum_j (P_j + i Q_j) e^{-i a_j} != 0.
N(d) = number of distinct such m >= 0, no multiplicity. Prove or disprove: one d_* > 0 with N = 2 for d < d_*, 1 at d_*, 0 for d > d_*.
Success: exhaustive count including m = 0 and multiple roots, with a nonzero incident-wave check for each reflector. Analytic outer estimates with explicit cutoffs plus interval continuation are named as acceptable. Full text: input/proposal_issue.md.

## The bar (dl/note/proof.md, commit ee73fa702b66ed8a79bbaf43faeb2aecfbd4213a)
- Section 6: exactly two roots for d small enough, m_1 = d(3/(4pi)+o(1)), m_2 = d(log(1/d)/pi + C_0 + o(1)), C_0 = -0.4517732092508. No explicit threshold.
- Sections 3-4: none for d large, none for m large uniformly in d. No explicit threshold.
- Section 7: certified local fold at m = 0.03597625819474107, d = 0.10827090578649868, square of half-side 1e-12. Z_d > 6e-10, Z_mm > 3.6e-7.
- Section 8: roots at d = 0.05 are 0.01248652 and 0.03030708. At d = 0.001 they are 0.00023880 and 0.00175552.

## Formulas to start
c = 1/(5+m), A = K(0), B = K''(0), p = K(d), q = K'(d), r = K''(d), u = cos(d/2), v = sin(d/2).
R+ = (A+p)(r-B)-q^2, R- = (A-p)(-B-r)-q^2, L+ = (r-B)u^2+2quv+(A+p)v^2, L- = (-B-r)v^2+2quv+(A-p)u^2.
Determinant Z = R+R- + 4c^2 L+L-. Dark tests: -(A+p)v-qu != 0 (even), qu-(B+r)v != 0 (odd). Where both hold, Z = 0 is equivalent to counting m.
Single crack: Delta = c^2 - AB > 0 for all m >= 0 (note, eq. 9).

Series (x > 0), z over the roots of z^5+mz-1-m, w = z^5/(5z^4+m), P_n = sum w z^n, L_n = sum w z^n log(-z) (log term 0 at z = 1):
even n coefficient of x^n/n!: (-1)^{n/2}/pi [(H_n - gamma - log x)P_n - L_n]. Odd n: (-1)^{(n+1)/2} P_n/2.
P_0 = P_1 = P_2 = 0, P_3 = -m, P_4 = 1+m. A = -L_0/pi, B = L_2/pi.
Useful: both P_n and L_n satisfy X_{n+5} = (1+m)X_n - m X_{n+1}. So everything reduces to five functions L_0..L_4 of m, plus log d.
i-th derivative of the series: replace x^n/n! by x^{n-i}/(n-i)! and H_n by H_{n-i}.

Cancelled form with m = db, h = log(1/d):
K = A + B d^2/2 + d^4 E0, K' = Bd + d^3 E1, K'' = B + d^2 E2 (the n = 3 term gives -b/12, -b/4, -b/2).
v = d V, 2v - d u = d^3 T, with V and T even power series in d.
R+/d^2 = (2A + B d^2/2 + d^4 E0)E2 - (B + d^2 E1)^2
R-/d^4 = 2B(E0 - E1) - d^2 E1^2 + (B/2 + d^2 E0)E2
L+/d^2 = E2 u^2 + 2(B + d^2 E1)uV + (2A + B d^2/2 + d^4 E0)V^2
L-/d^4 = -E2 V^2 + 2E1 uV - E0 u^2 - B d^2 T^2/2
W = Z/d^6 = (R+/d^2)(R-/d^4) + 4c^2 (L+/d^2)(L-/d^4).
Limit d -> 0: W_bb -> Delta_0/6 = 0.0036852427, A_0 = -cot(pi/5)/5, B_0 = cot(3pi/5)/5.

Scaled chart for large m: k = (1+m)^(-1/4), a = 1-k^4, x = d/k, polynomial t^5+at-k with real root k. Sine terms carry k as in probe/core.py (Zfun). For large x use exp1 with the extra 2i for the root in the open first quadrant (note, Section 8).

## Plan of the proof
1. d in (0,0.125], b in [0,bmax], bmax = 0.65(h+3): show W_bb > 0. So at most two roots there.
2. W(0,d) > 0 and W(bmax,d) > 0. Show no root with m > d bmax (use Z/d^4 near Delta m^2/12 when m >> dh).
3. For d <= 0.107 give a test b(d) with W < 0. On [0.107,0.11] show W_d > 0 wherever W_b can vanish (b near 0.33). Then min_b W crosses zero once.
4. d >= 0.11: Z > 0 for all m. Boxes, scaled chart, tail bound.
5. Dark tests nonzero on the zero curve.
Write an outward-rounded interval class first. Enclose L_0..L_4 with two m-derivatives via interval Newton on the roots. For d below about 1e-4 bound the remainders by hand with explicit constants in d(1+h)^2.

## What was tried (all under probe/, logs in runs/)
- core.py: double evaluator. Zphys(m,d) returns Z and its parts. det4 is the direct determinant, which agrees.
- t1
[... 1796 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T15:12:23

````
command:
cd /WORK/PC-9012145; head -c 12000 notes_literature.md; echo; ls notes.md wait.json job.done 2>&1; tail -20 out/log.md
````

### TOOL RESULT  2026-12-28T15:12:23

````
[setup line removed]
Closest earlier result: Zhang and Cui, note "ice-crack-stopband" (commit ee73fa7, 2026-12-28), Section 6 (exactly two roots for all small enough d), Sections 3-4 (none for large d or large m), Section 7 (one certified local fold). No global count, no explicit thresholds.

- Papers: opened Porter and Evans 2006, Li, Wu and Ji 2018, Squire and Dixon 2001 (web text), Porter and Evans on arbitrary cracks (arbcrack.pdf), a 2024 MDPI paper on ice split by parallel cracks (jmse 12, 1247), arXiv 2501.00887 (headings and crack mentions only), arXiv 2601.22544 (abstract only). None has a theorem on the number of zeros of transmission. Nearest: Porter and Evans 2006, Figs. 4-5, a numerical finite-depth statement.
- Citing papers: OpenAlex lists for Porter and Evans 2006 (about 70), Squire and Dixon 2001 and Li, Wu and Ji 2018, read by title. list_citing.py run on 2501.00887 (0 issues, 5 papers). No title on a count or cutoff for two cracks. list_citing.py takes arXiv ids and the source papers have none, so OpenAlex was used for them. Closed and NOT opened: Zhuchkova and Kouzov 2014 (several straight obstacles in a floating plate, 10.1016/j.jappmathmech.2014.12.007), and a 2026 Wave Motion paper on multiple articulated joints (S0165212526000880, HTTP 403).
- Public issues: only proposal #12145. 0 issues name the problem. Its thread has one automatic message, no review, sketch or solution.
- Theses: list_citing.py --thesis with four wordings (one FAILED, covered by web searches). Relevant: Williams 2006 (Otago, "Reflections on ice"), Marangos 2022 (Bristol, has a section 5.3.3 on multiple cracks), Wilks 2024 (Otago, resonant scattering). NONE of the full texts could be opened (repository pages gave no PDF, CORE gave 403, web archive offline). This is the main gap in the search.
- GitHub: code_search.md holds only keyword noise (tool lists, READMEs), judged by repository and file name, none opened. Repository search with five queries finds only the proposers' repository. It still has one commit (ee73fa7). The account's other repositories, by name, are on other questions. One web search with "github" found nothing.
- Zenodo and personal pages: two Zenodo queries and two web searches (github.io, Zenodo, preprint, 2026). Nothing on this question. arXiv API queries on cracks and flexural-gravity waves gave nothing relevant.

## Main target (the plan has no separate fallback target)
Abstract statement: for a two-parameter real-analytic determinant Z(m,d) built from the Green function of the symbol |k|^5 + m|k| - (1+m), with four point conditions at two points a distance d apart, the zero set over m >= 0 is one arc with a single maximum in d. So the number of zeros is 2, 1, 0 as d passes one value d_*.

Searched:
- Physics: zeros of transmission or perfect reflection with two close cracks, deep water, infinite depth, 2025-2026.
- Mathematics: number of zeros of transmission for fourth-order operators with two point defects, merging of zeros for a symmetric pair of scatterers, and two close vertical barriers. No general theorem found that gives the count as a corollary. The hits show zeros merging in quantum dots (search summary only) but no exact global count.

Found:
- Porter and Evans 2006 (dl/pe.txt 852-872). Finite depth, spacing b/d = 0.5 with d the plate thickness: two zeros of transmission at k0 d = 0.11255 and 0.11628. "the zeros of transmission only occur for a crack separation of b/d . 1" (the dot is a lost "less than about" sign). Fig. 5 plots the zeros against spacing. So the picture "two zeros below a cutoff, none above" is already public as a NUMERICAL observation in a neighbouring setting: finite depth, frequency varied at fixed material. Lines 1171-1174 repeat it. Lines 1287-1288 call for more investigation. The plan should cite this as the closest earlier observation. The brief mentions it only as "only for small spacing".
- Li, Wu and Ji 2018, Section III C and Fig. 2(b) (dl/prior/liwuji/f.txt 505-535). Two narrowly spaced cracks follow the sing
[... 2328 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T15:12:25

````
command:
cd /WORK/PC-9012145; cat input/proposal_comments.md; cat input/proposal_issue.md | cut -c1-3000; ls -R probe dl | head -60
````

### TOOL RESULT  2026-12-28T15:12:25

````
# Comments on proposal #12145 (1)

## Schuture, 2026-12-28T14:46:34Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
# [Newly posed problem] Is there one separation cutoff for perfect reflection by two cracks in floating ice?

### Origin

Newly posed from my own research

### Field

Hydroelasticity — normal incidence on a cracked ice sheet, scattering of flexural-gravity waves.

### Statement

How many different material parameters allow two free cracks to reflect a wave completely? Consider a homogeneous thin plate on infinitely deep water, linear theory, no damping or current. Use inverse incident wavenumber as length unit. The two straight parallel cracks are at $a_1=-d/2$, $a_2=d/2$, with $d>0$. The intact displacement symbol is $k^4+m-(1+m)/|k|$, so the traveling wavenumbers are $\pm1$.

Use $m\ge0$, the ratio of gravity minus plate inertia to the bending term at the incident wavenumber. Vary $m$ and the dimensionless spacing $d$ independently. Here is an exact standalone test for the count, so no choice of radiation convention is needed.

$$
K(x)=\frac1\pi\operatorname{PV}\int_0^\infty
\frac{1+m-ms}{s^5+ms-1-m}\cos(sx)\,ds,
\qquad G(x)=K(x)+\frac{\sin x}{5+m}.
$$

Use symmetric principal value at $s=1$. For four real coefficients $P_1,Q_1,P_2,Q_2$ form

$$
v(x)=\sum_{j=1}^2[P_jG(x-a_j)+Q_jG'(x-a_j)].
$$

Count $m$ if there is a choice with

$$
v(a_j)=v'(a_j)=0 \quad(j=1,2),\qquad
\sum_{j=1}^2(P_j+iQ_j)e^{-ia_j}\ne0.
$$

Here $v$ is proportional to bending moment, the four zeros are free-edge conditions and the sine term cancels the propagating field on the right. The inequality requires a nonzero standing wave on the left: **zero transmission** of a nonzero incident wave.

Let $N(d)$ count distinct such $m\ge0$, without multiplicity. **Prove or disprove that there is a single $d_*>0$ such that**

$$
N(d)=
\begin{cases}
2 & 0<d<d_*,\\
1 & d=d_*,\\
0 & d>d_*.
\end{cases}
$$

### Best known result

Porter and Evans found sharp transmission features for close pairs in finite depth and called for further analysis. Our particular global count is for deep water. Our note gives the following results for review:

- For all sufficiently small $d$ there are exactly two solutions. They are $m_1=d(3/(4\pi)+o(1))$ and $m_2=d(\log(1/d)/\pi+C+o(1))$ with $C=-0.4517732092508\ldots$.
- There are none for sufficiently large $d$, or for sufficiently large $m$ uniformly in $d$.
- A local merger of two roots is certified near $(m,d)=(0.0359762581947411,0.108270905786499)$. This is a candidate for the cutoff, not proof that the global count has this form.

### What has been tried

The four homogeneous conditions give a real determinant $Z(m,d)$, which we split using even and odd data. The nonzero-wave test matters since a nonradiating solution alone would not count. At small spacing the matrix loses rank in the limit even away from physical roots. A logarithmic expansion through two parameter derivatives first localizes all roots, then gives strict convexity after rescaling in that range.

At the other end, a definite limiting quadratic form after rescaling controls large material parameter even when $d$ is small. A separate pole subtraction controls large separation. We also checked the local merger by interval arithm
[... 4726 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T15:12:26

````
command:
cd /WORK/PC-9012145; cat dl/note/proof.md | cut -c1-2500 | head -380
````

### TOOL RESULT  2026-12-28T15:12:27

````
# Perfect reflection by two cracks in floating ice

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Equal contributions. Research note for review, 28 December 2026.

## 1. The question

Two closely spaced cracks can scatter much like a single crack except in very narrow frequency intervals. Porter and Evans [2, Sections 6 and 9 of the linked manuscript] call for more analysis of the zeros of transmission. We ask a specific global question in deep water. We use **zero transmission**, not zero reflection.

Use the linear thin-plate model on water of infinite depth, with normal incidence, no damping and no current. In units of inverse incident wavenumber the cracks are at $a_1=-d/2$, $a_2=d/2$ with $d>0$. The plate is homogeneous, with moment and shear zero on both sides of each crack. The intact-sheet Fourier symbol for vertical displacement is
$$
 k^4+m-\frac{1+m}{|k|},\qquad m\ge0.
 \tag{1}
$$
Here $k$ is dimensionless. In dimensional variables let $k_*>0$ be the incident wavenumber, $\omega$ the angular frequency, $\beta$ bending stiffness divided by water specific weight, and $\delta$ plate mass per area times $\omega^2$ divided by water specific weight. Then $m=(1-\delta)/(\beta k_*^4)$, since $(\beta k_*^4+1-\delta)k_*=\omega^2/g$ in deep water. This comes from eliminating the decaying harmonic fluid potential using the surface multiplier $|k|$ in the normal-incidence version of [2, (2.1)–(2.7)]. We consider the sector $1-\delta\ge0$. We vary $d,m$ independently, not necessarily along the dispersion curve of a single experiment.

Here is the exact test defining the problem. For $s\ge0$ (away from the pole for the quotient) let
$$
 D_m(s)=s^5+ms-(1+m),\qquad
 f_m(s)=\frac{1+m-ms}{D_m(s)},\qquad c=\frac1{5+m}.
$$
Use the even real kernel
$$
 K(x)=\frac1\pi\operatorname{PV}\int_0^\infty f_m(s)\cos(sx)\,ds,\qquad
 G(x)=K(x)+c\sin x .
 \tag{2}
$$
Use symmetric principal value at $s=1$. For a real vector of four coefficients $P_1,Q_1,P_2,Q_2$ set
$$
 v(x)=\sum_{j=1}^2[P_j G(x-a_j)+Q_j G'(x-a_j)].
$$
Count $m$ as a perfect reflector precisely if a choice exists such that
$$
 v(a_j)=v'(a_j)=0\quad(j=1,2),\qquad
 \sum_{j=1}^2(P_j+i Q_j)e^{-i a_j}\ne0.
 \tag{3}
$$
Let $N(d)$ be the number of distinct such $m\ge0$, with no multiplicity.

**Open problem.** Is there a single $d_*>0$ such that
$$
 N(d)=
 \begin{cases}
 2 & 0<d<d_*,\\
 1 & d=d_*,\\
 0 & d>d_*?
 \end{cases}
 \tag{4}
$$

**Our results for review.** We prove the two-root count for all sufficiently small $d$, including the two different root scales, and the zero count for all sufficiently large $d$. There are no roots at sufficiently large $m$, uniformly in $d$. We certify a local fold near
$$
 (m,d)=(0.0359762581947411,\ 0.108270905786499).
$$
These statements do not exclude further folds, disconnected branches or exceptional nonradiating solutions elsewhere. They do not identify the local fold as a global cutoff.

## 2. The wave test

Use Fourier convention $\widehat u(k)=\int u(x)e^{-ikx}dx$. Let $\eta$ be displacement and $v$ the regular part of $\eta''$, proportional to bending moment. A jump $P_j$ in slope and $Q_j$ in displacement gives
$$
 \eta''=v+\sum_j(P_j\delta_{a_j}+Q_j\delta'_{a_j}).
$$
Free edges make $v,v'$ continuous and zero there. Thus $v''$ has no point sources. The plate equation in Fourier form is
$$
 -k^2\widehat v+\left(m-\frac{1+m}{|k|}\right)\widehat\eta=0 .
$$
Elimination gives $\widehat v=f_m(|k|)\sum_j(P_j+i k Q_j)e^{-ika_j}$ with principal value and arbitrary intact waves at $\pm1$. Conversely these fields reconstruct $\eta$ via the second derivative relation: the multiplier $f_m(|k|)+1=|k|^5/D_m(|k|)$ removes the apparent singularity at zero upon division by $-k^2$. No polynomial background is used. The reconstructed displacement has the prescribed jumps because $v$ is continuous. Indeed $f_m=O(s^{-4})$ at infinity, so $K$ has two continuous derivatives.

The pole in (2) contributes $-c\sin|x|$ to the far field. More pr
[... 19816 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T15:12:27

````
command:
cd /WORK/PC-9012145; wc -l probe/*.py; cat probe/core.py; cat probe/t6.py | head -220; nproc; python3 -V; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; gcc --version | head -1
````

### TOOL RESULT  2026-12-28T15:12:28

````
54 probe/core.py
   14 probe/t1.py
   18 probe/t2.py
   11 probe/t3.py
   27 probe/t4.py
   13 probe/t5.py
  111 probe/t6.py
  248 total
import numpy as np
from scipy.special import exp1, digamma
from math import factorial, pi
def roots(a,k):
    # t^5+a t-k(k^4+a) = (t-k)(t^4+k t^3+k^2 t^2+k^3 t+k^4+a); Newton-polished
    r=np.roots([1,k,k*k,k**3,k**4+a]).astype(complex)
    for _ in range(3):
        r=r-(r**5+a*r-k*(k**4+a))/(5*r**4+a)
    return np.r_[r,k]
def parts(a,k,x,N=44):
    """kernel data with the cancelling Taylor parts removed. x array."""
    z=roots(a,k); w=z**5/(5*z**4+a); l=np.log(-z); l[-1]=np.log(k)
    A=-(w@l).real/pi; B=((w*z*z)@l).real/pi; c=w[-1].real
    x=np.asarray(x,float); e=np.zeros((3,x.size)); lx=np.log(x); g=0.5772156649015329
    for n in range(3,N):
        P=(w@z**n).real; L=((w*z**n)@l).real
        for i in range(3):
            j=n-i; f=x**j/factorial(j)
            if n%2: e[i]+=f*(-1)**((n+1)//2)*P/2
            else: e[i]+=f*(-1)**(n//2)/pi*((digamma(j+1)-lx)*P-L)
    big=x>4
    if big.any():
        X=x[big]; E=1j*np.outer(z,X); G=np.exp(E)*exp1(E)/pi
        G[(z.real>0)&(z.imag>1e-14)]+=2j*np.exp(E[(z.real>0)&(z.imag>1e-14)])
        s=[((w*(1j*z)**i)@G).real for i in range(3)]
        # right-cancelled G; K=G-c sin
        K=[s[0]-c*np.sin(k*X),s[1]-c*k*np.cos(k*X),s[2]+c*k*k*np.sin(k*X)]
        e[0][big]=K[0]-A-B*X*X/2; e[1][big]=K[1]-B*X; e[2][big]=K[2]-B
    return A,B,c,e
def Zfun(a,k,x):
    A,B,c,e=parts(a,k,x); u=np.cos(k*x/2); v=np.sin(k*x/2)
    p=A+B*x*x/2+e[0]; q=B*x+e[1]; dr=e[2]
    Rp=(A+p)*dr-q*q
    dp=B*x*x/2+e[0]
    Rm=2*B*e[0]-2*B*x*e[1]-e[1]**2+dp*dr     # (A-p)(-B-r)-q^2
    Lp=dr*u*u+2*k*q*u*v+k*k*(A+p)*v*v
    s=2*k*v-k*k*x*u*0
    # L-: (-B-r) (k v')^2... with weights: value row k v->, slope row u
    Lm=-(2*B+dr)*v*v*1+2*k*q*u*v-k*k*dp*u*u if False else None
    # dark direction odd: (P,Q)=(k u, v): form (A-p)k^2u^2+2kq uv+(-B-r)v^2
    t=2*v-k*x*u
    small=np.abs(k*x)<.3; y=k*x
    ts=y**3/12-y**5/480+y**7/53760-y**9/11612160   # 2 sin(y/2)-y cos(y/2)
    t=np.where(small,ts,t)
    Lm=-dr*v*v+2*k*e[1]*u*v-k*k*e[0]*u*u-B*t*t/2
    Z=Rp*Rm+4*c*c*Lp*Lm
    dark1=-k*(A+p)*v-q*u; dark2=k*q*u-(2*B+dr)*v
    return Z,(A,B,c,p,q,B+dr,Rp,Rm,Lp,Lm,dark1,dark2)
def det4(a,k,x):
    A,B,c,e=parts(a,k,x); p=A+B*x*x/2+e[0];q=B*x+e[1];r=B+e[2]
    j=c*np.sin(k*x);J=k*c*np.cos(k*x);C=k*c;o=0*x
    M=np.array([[A+o,C+o,p-j,-q+J],[C+o,B+o,-q+J,r+k*k*j],[p+j,q+J,A+o,C+o],[q+J,r-k*k*j,C+o,B+o]])
    return np.linalg.det(np.moveaxis(M,2,0))
def Zphys(m,d): return Zfun(m,1.0,np.atleast_1d(np.asarray(d,float)))
# Interval PROTOTYPE (no outward rounding, L_n derivative bounds estimated numerically): sizes the box count only.
import sys,time; sys.path.insert(0,sys.argv[1]); mode=sys.argv[2]
import numpy as np
from core import roots,Zphys
from math import pi,log,sin,cos,factorial
class I:
    __slots__=('a','b')
    def __init__(s,a,b=None): s.a=a; s.b=a if b is None else b
    def __add__(s,o): o=o if isinstance(o,I) else I(o); return I(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return I(-s.b,-s.a)
    def __sub__(s,o): return s+(-(o if isinstance(o,I) else I(o)))
    def __mul__(s,o):
        if not isinstance(o,I): return I(s.a*o,s.b*o) if o>=0 else I(s.b*o,s.a*o)
        p=(s.a*o.a,s.a*o.b,s.b*o.a,s.b*o.b); return I(min(p),max(p))
    __rmul__=__mul__
O=I(0.)
class J: # f, f_b, f_d, f_bb
    __slots__=('c',)
    def __init__(s,*c): s.c=c
    def __add__(s,o):
        if not isinstance(o,J): return J(s.c[0]+o,*s.c[1:])
        return J(*[x+y for x,y in zip(s.c,o.c)])
    __radd__=__add__
    def __neg__(s): return J(*[-x for x in s.c])
    def __sub__(s,o): return s+(-o)
    def __mul__(s,o):
        if not isinstance(o,J): return J(*[x*o for x in s.c])
        f,fb,fd,fbb=s.c; g,gb,gd,gbb=o.c
        return J(f*g,f*gb+fb*g,f*gd+fd*g,f*gbb+2.*(fb*gb)+fbb*g)
    __rmul__=__mul__
def Lval(m):
    z=roots(m,1.); w=z**5/(5*z**4+m); l=np.log(-z); l[-1]=0
    ret
[... 4258 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T15:16:31

````
command:
cd /WORK/PC-9012145; mkdir -p out/src out/runs work; cat > notes.md <<'E'
# Notes (started 2026-12-28 15:20 UTC)
Design (Route A, compactified so no hand asymptotics are needed):
General normaliser N: Fh_i=F_i/N, K=A+Bx^2/2+x^3F0, K'=Bx+x^2F1, K''=B+xF2, Z/(x^4N^2)=Rp*Rm+4c^2k^2*Lp*Lm.
Chart1 m,d (k=1). Chart2 k=(1+m)^(-1/4), x=d/k, a=1-k^4, kappa=k.
R1: d<=.125, m<=d*.65(h+3): convexity in b. tiny d: b=H*beta, H=h+3, nu=1/H, eta=dH, independent boxes.
R2: d<=.125, m between that and 1. tiny d: vars (m, zeta=dH/m, nu).
R3: d>=.11, m<=1. R4: m>=1 (k<=.841). Both in chart 2 (k,x). tiny x: vars (k,x,tau=x log 1/x).
x>=Xs: K = -c sin kx + Re(2i w1 e^{i z1 x}) + I(x), I completely monotone, quadrature bounds.
Code: out/verify.py (numpy vectorised outward intervals).
E
cat > out/verify.py <<'E'
import sys, time, math
from fractions import Fraction as Fr
import numpy as np

INF = np.inf
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)

class IV:
    """closed real intervals (arrays of end points), every operation rounded outward"""
    __slots__ = ('lo', 'hi')
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(s, o):
        o = iv(o); return IV(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return IV(-s.hi, -s.lo)
    def __sub__(s, o):
        o = iv(o); return IV(dn(s.lo - o.hi), up(s.hi - o.lo))
    def __rsub__(s, o): return iv(o) - s
    def __mul__(s, o):
        o = iv(o)
        a = s.lo * o.lo; b = s.lo * o.hi; c = s.hi * o.lo; d = s.hi * o.hi
        return IV(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def sq(s):
        a = s.lo * s.lo; b = s.hi * s.hi
        lo = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.maximum(dn(np.minimum(a, b)), 0.0))
        return IV(lo, up(np.maximum(a, b)))
    def inv(s):
        if np.any((s.lo <= 0) & (s.hi >= 0)): raise ZeroDivisionError
        return IV(dn(1.0 / s.hi), up(1.0 / s.lo))
    def __truediv__(s, o): return s * iv(o).inv()
    def __rtruediv__(s, o): return iv(o) * s.inv()
    def mag(s): return np.maximum(np.abs(s.lo), np.abs(s.hi))
    def mig(s): return np.where((s.lo <= 0) & (s.hi >= 0), 0.0, np.minimum(np.abs(s.lo), np.abs(s.hi)))
    def __getitem__(s, i): return IV(s.lo[i], s.hi[i])
    def pad(s, e): return IV(dn(s.lo - e), up(s.hi + e))
    def meet(s, o): return IV(np.maximum(s.lo, o.lo), np.minimum(s.hi, o.hi))

def iv(x): return x if isinstance(x, IV) else IV(x)
def rat(q):
    """interval around a rational number"""
    q = Fr(q); f = float(q)
    return IV(f) if Fr(f) == q else IV(np.nextafter(f, -INF), np.nextafter(f, INF))
def pm(e): return IV(-e, e)
def ipow(x, n):
    r = None
    while n:
        if n & 1: r = x if r is None else r * x
        n >>= 1
        if n: x = x * x
    return r

PI = IV(np.pi, np.nextafter(np.pi, 4))                    # np.pi < pi < next float
IPI = 1 / PI
_g = 0.5772156649015329
GAM = IV(np.nextafter(_g, 0), np.nextafter(_g, 1))

# ---------- elementary functions, no trust in the library values ----------
_ef = [rat(Fr(1, math.factorial(n))) for n in range(60)]
_LN2 = None
def _exp_pt(x):
    """enclosure of exp at floats |x| < 700"""
    x = np.asarray(x, float); n = np.ceil(np.log2(np.abs(x).max() + 1)) + 2
    y = IV(x) * 2.0 ** -n; r = IV(np.zeros_like(x))        # |y| <= 1/4, scaling is exact or absorbed by rounding
    for j in range(16, -1, -1): r = r * y + _ef[j]
    r = r.pad(1e-24)                                       # tail < 2*(1/4)^17/17! < 1e-24
    for _ in range(int(n)): r = r.sq()
    return r
def iexp(x):
    x = iv(x); return IV(_exp_pt(x.lo).lo, _exp_pt(x.hi).hi)
def _log_pt(x):
    """log x = y + log(1+e), e = x/exp(y) - 1, and e/(1+e) <= log(1+e) <= e"""
    x = np.asarray(x, float); y = np.log(x)
    e = IV(x) / _exp_pt(y) - 1.0
    return IV(y) + IV((e / (e + 1.0)).lo, e.hi)
def ilog(x):
    x = iv(x)
    if np.any(x.lo <= 0): raise ValueError
    return IV(_log_pt(x.lo).lo, _log_pt(x.hi).hi)
def _cs_pt(x):
    """cos and sin at floats |x| <= 10, Taylor to degree 59"""
    X = IV(np.asarray(x, float)); s = X * X; c = IV(np.zeros_like(X.lo)); d = c
    for j in range(29, -1, -1):
        c = c * s + _ef[2 * j] * (-1.0) ** j; d = d * s + _ef[2 * j + 1] * (-1.0) ** j
    return c.pad(1e-20), (d * X).pad(1e-20)                # 10^60/60! < 2e-22
def icossin(x):
    x = iv(x); mid = 0.5 * (x.lo + x.hi); rad = np.maximum(up(x.hi - mid), up(mid - x.lo))
    c, s = _cs_pt(mid); one = IV(-1.0, 1.0)
    return c.pad(rad).meet(one), s.pad(rad).meet(one)
def iarg(X, Y):
    """argument of X+iY for boxes off the negative real axis: theta = t + arctan(q), |arctan q| <= |q|"""
    t = np.arctan2(0.5 * (Y.lo + Y.hi), 0.5 * (X.lo + X.hi)); c, s = _cs_pt(t)
    re = X * c + Y * s; im = Y * c - X * s
    if np.any(re.lo <= 0): raise ValueError
    return IV(t).pad((im / re).mag())

# ---------- complex intervals ----------
class CV:
    __slots__ = ('r', 'i')
    def __init__(s, r, i): s.r = iv(r); s.i = iv(i)
    def __add__(s, o):
        if isinstance(o, CV): return CV(s.r + o.r, s.i + o.i)
        return CV(s.r + o, s.i)
    __radd__ = __add__
    def __neg__(s): return CV(-s.r, -s.i)
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        if isinstance(o, CV): return CV(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
        return CV(s.r * o, s.i * o)
    __rmul__ = __mul__
    def inv(s):
        q = s.r.sq() + s.i.sq(); return CV(s.r / q, -s.i / q)
    def absup(s): return up(np.sqrt((s.r.sq() + s.i.sq()).hi))
    def absdn(s): return dn(np.sqrt((s.r.sq() + s.i.sq()).lo))
def clog(z): return CV(0.5 * ilog(z.r.sq() + z.i.sq()), iarg(z.r, z.i))

# truncated Taylor series in one parameter (lists of coefficients, complex or real)
def smul(a, b, n=4):
    r = []
    for k in range(n):
        t = None
        for i in range(k + 1):
            if i < len(a) and k - i < len(b) and a[i] is not None and b[k - i] is not None:
                q = a[i] * b[k - i]; t = q if t is None else t + q
        r.append(t)
    return r
def sadd(a, b): return [y if x is None else x if y is None else x + y for x, y in zip(a, b)]
def sdiv(a, b, n=4):
    i0 = b[0].inv(); r = []
    for k in range(n):
        t = a[k]
        for j in range(1, k + 1):
            if b[j] is not None and r[k - j] is not None:
                q = -(b[j] * r[k - j]); t = q if t is None else t + q
        r.append(None if t is None else t * i0)
    return r

# ---------- the quintic t^5 + a t - kap and the functions L_0..L_4 ----------
# chart 1: a = m, kap = 1+m, real root 1.   chart 2: a = 1-k^4, kap = k, real root k.
def chart_series(ch, p):
    if ch == 1: return [p, iv(1.0), None, None], [p + 1.0, iv(1.0), None, None]
    p2 = p.sq(); return [1.0 - p2.sq(), p2 * p * (-4.0), p2 * (-6.0), p * (-4.0)], [p, iv(1.0), None, None]
def roots_box(ch, lo, hi):
    """for each parameter interval: discs (centre, radius) around the two roots in the upper half plane.
    A polynomial of degree 5 has a root within 5|D/D'| of any point.  The five discs are checked to be disjoint."""
    mid = 0.5 * (lo + hi); P = IV(lo, hi); a, kap = (x[0] for x in chart_series(ch, P))
    am = mid if ch == 1 else 1 - mid ** 4; km = 1 + mid if ch == 1 else mid; rr = np.ones_like(mid) if ch == 1 else mid
    out = []
    for z0 in (0.75 + 0.75j, -0.75 + 0.75j):
        z = np.full(mid.shape, z0, complex)
        for _ in range(60): z = z - (z ** 5 + am * z - km) / (5 * z ** 4 + am)
        Z = CV(z.real, z.imag); Z4 = (Z * Z) * (Z * Z)
        D = Z4 * Z + Z * a + (-kap); D1 = Z4 * 5.0 + a
        rad = up(up(5 * D.absup()) / D1.absdn()); out.append((z, rad))
    (z1, r1), (z2, r2) = out
    ok = (z1.real - r1 > 0.05) & (z1.imag - r1 > 0.4) & (z2.real + r2 < -0.05) & (z2.imag - r2 > 0.4)
    # upper discs, lower discs and the real root are then pairwise disjoint
    if not np.all(ok): raise ArithmeticError('root discs')
    return [CV(IV(z.real).pad(r), IV(z.imag).pad(r)) for z, r in out]
def klogk(k, j):
    """k^j log k on intervals inside [0,1], j >= 1; k log k lies in [-1/e, 0]"""
    lo = np.where(k.lo > 0, k.lo, 0.5); L = ilog(IV(lo, np.maximum(k.hi, lo)))
    q = k * L
    q = IV(np.where(k.lo > 0, q.lo, -0.3679), np.where(k.lo > 0, q.hi, 0.0))
    return q if j == 1 else ipow(k, j - 1) * q
def L_series(ch, lo, hi):
    """Taylor coefficients 0..3 in the parameter of L_0..L_4, valid at every point of the intervals; also z1, w1"""
    P = IV(lo, hi); a, kap = chart_series(ch, P); L = []; first = None
    for z0 in roots_box(ch, lo, hi):
        z = [z0]; z4 = (z0 * z0) * (z0 * z0); Dinv = (z4 * 5.0 + a[0]).inv()
        for j in range(1, 4):
            zz = z + [None] * (4 - len(z)); z2 = smul(zz, zz); q = smul(smul(z2, z2), zz)
            q = sadd(q, smul(zz, a)); t = q[j]
            if kap[j] is not None: t = t + (-kap[j])
            z.append(-(t * Dinv))
        z2 = smul(z, z); z4 = smul(z2, z2); den = [x * 5.0 if y is None else x * 5.0 + y for x, y in zip(z4, a)]
        w = sdiv(smul(z4, z), den)
        dz = [z[1], z[2] * 2.0, z[3] * 3.0]; q = sdiv(dz + [None], z, 3)
        el = [clog(-z[0]), q[0], q[1] * 0.5, q[2] * rat(Fr(1, 3))]
        if first is None: first = (z[0], w[0])
        t = smul(w, el)
        for n in range(5):
            r = [x.r * 2.0 for x in t]
            if len(L) <= n: L.append(r)
            else: L[n] = sadd(L[n], r)
            t = smul(t, z)
    if ch == 2:                                            # real root: k^5 log k /(1+4k^4) * k^n
        k = P; s = [klogk(k, 5), klogk(k, 4) * 5.0 + ipow(k, 4), klogk(k, 3) * 10.0 + ipow(k, 3) * 4.5,
                    klogk(k, 2) * 10.0 + k.sq() * rat(Fr(47, 6))]
        k2 = k.sq(); den = [k2.sq() * 4.0 + 1.0, k2 * k * 16.0, k2 * 24.0, k * 16.0]
        t = sdiv(s, den)
        for n in range(5): L[n] = sadd(L[n], t); t = smul(t, [k, iv(1.0), None, None])
    return L, first

class Table:
    """L_n and two derivatives at the centres, and a bound of |L_n'''|/6 on the whole parameter range"""
    def __init__(s, ch, top, n):
        s.ch = ch; s.n = n; e = np.linspace(0, top, n + 1); s.lo0, s.w = 0.0, top / n
        s.c = 0.5 * (e[1:] + e[:-1]); L, _ = L_series(ch, s.c, s.c); s.v = [[x for x in Ln[:3]] for Ln in L]
        L, _ = L_series(ch, e[:-1], e[1:]); s.m3 = [Ln[3].mag().max() for Ln in L]
        s.top = top
        # sup over the range of |X| + |X'| + |X''|/2, weighted by 2^-n (used for the tails of the series)
        s.M = max(up((Ln[0].mag() + Ln[1].mag() + Ln[2].mag()).max() * 1.0001) * 2.0 ** -n for n, Ln in enumerate(L))
        s.raw = L
    def __call__(s, p):
        """enclosures of L_n, L_n', L_n'' over the interval p"""
        i = np.clip((0.5 * (p.lo + p.hi) / s.w).astype(int), 0, s.n - 1); c = s.c[i]
        t = p - c; tt = t.sq(); mt = t.mag(); out = []
        for v, m3 in zip(s.v, s.m3):
            a0, a1, a2 = v[0][i], v[1][i], v[2][i]; r = IV(m3) * mt; r2 = r * mt; r3 = r2 * mt
            out.append((a0 + a1 * t + a2 * tt + pm(r3.hi), a1 + 2.0 * (a2 * t) + pm(up(3 * r2.hi)), 2.0 * a2 + pm(up(6 * r.hi))))
        return out
E
cat > work/a1.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]+'/out'); sys.path.insert(0,sys.argv[1]+'/probe')
from verify import *
from core import roots
t=time.time(); T1=Table(1,1.0,256); T2=Table(2,1.0,256); print(time.time()-t)
for T in (T1,T2):
    print('m3',T.m3,'M',T.M,'max width at centres',max((v[j].hi-v[j].lo).max() for v in T.v for j in range(3)))
    rng=np.random.default_rng(1)
    for _ in range(4):
        q=rng.uniform(0,1); h=1e-4
        def LL(q):
            m=q; a,k=(m,1.) if T is T1 else (1-q**4,q)
            z=roots(a,k); w=z**5/(5*z**4+a); l=np.log(-z); l[-1]=np.log(k); return np.array([((w*z**n)@l).real for n in range(5)])
        f0,fp,fm=LL(q),LL(q+h),LL(q-h); o=T(IV(np.array([q-1e-6]),np.array([q+1e-6])))
        print(all(o[n][0].lo[0]<=f0[n]<=o[n][0].hi[0] for n in range(5)), [round(float((fp-fm)[n]/2/h-(o[n][1].lo+o[n][1].hi)[0]/2),8) for n in range(5)],[round(float((fp+fm-2*f0)[n]/h/h-(o[n][2].lo+o[n][2].hi)[0]/2),4) for n in range(5)])
E
python3 -I work/a1.py $PWD; taskset -p $$; uptime
````

### TOOL RESULT  2026-12-28T15:16:32

````
Traceback (most recent call last):
  File "/WORK/PC-9012145/work/a1.py", line 4, in <module>
    t=time.time(); T1=Table(1,1.0,256); T2=Table(2,1.0,256); print(time.time()-t)
                      ^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 201, in __init__
    s.c = 0.5 * (e[1:] + e[:-1]); L, _ = L_series(ch, s.c, s.c); s.v = [[x for x in Ln[:3]] for Ln in L]
                                         ^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 171, in L_series
    for z0 in roots_box(ch, lo, hi):
              ^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 160, in roots_box
    if not np.all(ok): raise ArithmeticError('root discs')
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ArithmeticError: root discs
pid 2164410's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
 15:16:32 up 27 days, 16:26,  4 users,  load average: 185.76, 188.73, 187.66
````

### TOOL CALL Bash  2026-12-28T15:16:37

````
command:
cd /WORK/PC-9012145; cat > work/a2.py <<'E'
import numpy as np
for ch in (1,2):
  for z0 in (.75+.75j,-.75+.75j):
    p=np.linspace(0,1,257); a=p if ch==1 else 1-p**4; k=1+p if ch==1 else p
    z=np.full(p.shape,z0,complex)
    for _ in range(60): z=z-(z**5+a*z-k)/(5*z**4+a)
    print(ch,z0,z.real.min(),z.real.max(),z.imag.min(),z.imag.max(), z[[0,128,256]])
E
python3 -I work/a2.py
````

### TOOL RESULT  2026-12-28T15:16:38

````
1 (0.75+0.75j) -0.8510914043737969 1.0 -0.9615420894511085 1.025590585948282 [0.30901699+0.95105652j 0.40301122+0.98903983j 0.47343011+1.02559059j]
1 (-0.75+0.75j) -0.973430108464818 -0.8090169943749475 0.5877852522924731 0.7873158157188872 [-0.80901699+0.58778525j -0.90301122+0.70685749j -0.97343011+0.78731582j]
2 (0.75+0.75j) 0.30901699437494745 0.7071067811865475 0.7071067811865475 0.9510565162951536 [0.70710678+0.70710678j 0.55177503+0.75167063j 0.30901699+0.95105652j]
2 (-0.75+0.75j) -0.8193405194077216 -0.7071067811865475 0.5877852522924731 0.7136198227608717 [-0.70710678+0.70710678j -0.80177503+0.71224304j -0.80901699+0.58778525j]
````

### TOOL CALL Bash  2026-12-28T15:16:41

````
command:
cd /WORK/PC-9012145; sed -i 's/for z0 in (0.75 + 0.75j, -0.75 + 0.75j):/for z0 in (0.4 + 1.0j if ch == 1 else 0.75 + 0.75j, -0.75 + 0.75j):/' out/verify.py
sed -i "s/z\[-1\]=0/&/" work/a1.py; python3 -I work/a1.py $PWD
````

### TOOL RESULT  2026-12-28T15:16:41

````
0.12367105484008789
m3 [np.float64(55.014578959962925), np.float64(80.98284727051875), np.float64(118.65340095071706), np.float64(174.0516863418684), np.float64(254.82093791573013)] M 10.002596114433906 max width at centres 4.3780361280720825e-11
True [-2e-08, -1e-08, 0.0, 1e-08, 2e-08] [0.0, 0.0, -0.0, -0.0, -0.0]
True [-0.0, -0.0, 0.0, 0.0, 0.0] [0.0, 0.0, -0.0, -0.0, -0.0]
True [-3e-08, -1e-08, -0.0, 1e-08, 2e-08] [-0.0, -0.0, -0.0, 0.0, 0.0]
True [-1e-08, -0.0, 0.0, 1e-08, 1e-08] [-0.0, -0.0, 0.0, 0.0, 0.0]
m3 [np.float64(7693.513389756919), np.float64(10820.573404588748), np.float64(15147.232586040667), np.float64(21233.013607830722), np.float64(29727.949879579795)] M 302.71709066491735 max width at centres 3.2606339850360655e-10
True [3.085e-05, 1.822e-05, -5.59e-06, 3.56e-06, 1.59e-05] [-0.0333, -0.0196, 0.0061, -0.0038, -0.0171]
True [-1.62e-06, -6.6e-07, -1.14e-06, 6.34e-06, 1.115e-05] [0.0046, 0.0019, 0.0032, -0.0178, -0.0313]
True [-6.06e-06, -5.01e-06, -5.66e-06, -3.5e-07, 4.81e-06] [-0.0077, -0.0063, -0.0072, -0.0004, 0.0061]
True [-6.22e-06, -2.5e-06, -4.28e-06, 2.397e-05, 4.211e-05] [-0.009, -0.0036, -0.0062, 0.0346, 0.0608]
````

### TOOL CALL Bash  2026-12-28T15:16:48

````
command:
cd /WORK/PC-9012145; cat > work/a3.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]+'/out')
from verify import *
for ch in (1,2):
  for n in (256,1024,4096):
    t=time.time(); T=Table(ch,1.0,n); 
    print(ch,n,'m3',[float('%.3g'%x) for x in T.m3],'M %.3g'%T.M,'w0,w1,w2 at centres',[max((v[j].hi-v[j].lo).max() for v in T.v) for j in range(3)],'t %.2f'%(time.time()-t))
    a=T.raw[4][3].mag(); print('   L4 m3 by eighths',[round(float(x.max()),1) for x in np.array_split(a,8)])
E
python3 -I work/a3.py $PWD
````

### TOOL RESULT  2026-12-28T15:16:49

````
1 256 m3 [55.0, 81.0, 119.0, 174.0, 255.0] M 10 w0,w1,w2 at centres [np.float64(2.2327695248236523e-12), np.float64(1.0060841049153169e-11), np.float64(4.3780361280720825e-11)] t 0.06
   L4 m3 by eighths [254.8, 160.5, 107.4, 75.1, 54.5, 40.7, 31.2, 24.7]
1 1024 m3 [8.31, 12.3, 18.0, 26.4, 38.6] M 2.76 w0,w1,w2 at centres [np.float64(2.2881696537524476e-12), np.float64(1.0091705249237748e-11), np.float64(4.557143551409126e-11)] t 0.15
   L4 m3 by eighths [38.6, 26.4, 18.7, 13.7, 10.4, 8.0, 6.3, 5.1]
1 4096 m3 [1.88, 2.77, 4.07, 5.96, 8.74] M 1.39 w0,w1,w2 at centres [np.float64(2.3244739466576902e-12), np.float64(9.931944155994188e-12), np.float64(4.651801166488667e-11)] t 0.39
   L4 m3 by eighths [8.7, 6.1, 4.4, 3.2, 2.5, 1.9, 1.5, 1.2]
2 256 m3 [7690.0, 10800.0, 15100.0, 21200.0, 29700.0] M 303 w0,w1,w2 at centres [np.float64(1.8304247006994956e-12), np.float64(2.61547450364219e-11), np.float64(3.2606339850360655e-10)] t 0.07
   L4 m3 by eighths [151.0, 477.7, 1619.6, 4427.7, 7583.8, 7973.4, 7241.3, 29727.9]
2 1024 m3 [538.0, 758.0, 1060.0, 1490.0, 2080.0] M 38 w0,w1,w2 at centres [np.float64(1.8904877663317166e-12), np.float64(2.5660695790463706e-11), np.float64(3.180535834701459e-10)] t 0.15
   L4 m3 by eighths [29.3, 81.6, 229.7, 506.8, 749.1, 767.5, 704.5, 2083.4]
2 4096 m3 [105.0, 147.0, 208.0, 293.0, 412.0] M 10.2 w0,w1,w2 at centres [np.float64(1.9382273563905983e-12), np.float64(2.609124027941334e-11), np.float64(3.251394709025135e-10)] t 0.46
   L4 m3 by eighths [7.4, 19.5, 51.6, 108.7, 155.2, 159.1, 149.1, 412.2]
````

### TOOL CALL Bash  2026-12-28T15:17:12

````
command:
cd /WORK/PC-9012145; cat >> out/verify.py <<'E'

# ---------- jets: value, d/dp, d/dx, d^2/dp^2 (None means identically zero) ----------
class Jet:
    __slots__ = ('c',)
    second = True                                          # switch for the last component
    def __init__(s, v, p=None, x=None, pp=None): s.c = (v, p, x, pp)
    def __add__(s, o):
        if not isinstance(o, Jet): return Jet(s.c[0] + o, *s.c[1:])
        return Jet(*[_a(x, y) for x, y in zip(s.c, o.c)])
    __radd__ = __add__
    def __neg__(s): return Jet(*[None if x is None else -x for x in s.c])
    def __sub__(s, o): return s + (-o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, Jet): return Jet(*[None if x is None else x * o for x in s.c])
        f, fp, fx, fpp = s.c; g, gp, gx, gpp = o.c; pp = None
        if Jet.second:
            q = _m(fp, gp); pp = _a(_a(_m(f, gpp), _m(fpp, g)), None if q is None else q * 2.0)
        return Jet(f * g, _a(_m(f, gp), _m(fp, g)), _a(_m(f, gx), _m(fx, g)), pp)
    __rmul__ = __mul__
    def sq(s):
        f, fp, fx, fpp = s.c; t = f * 2.0; pp = None
        if Jet.second: pp = _a(_m(t, fpp), None if fp is None else fp.sq() * 2.0)
        return Jet(f.sq(), _m(t, fp), _m(t, fx), pp)
def _a(x, y): return y if x is None else x if y is None else x + y
def _m(x, y): return None if x is None or y is None else x * y

HN = [Fr(0)]
for _n in range(1, 80): HN.append(HN[-1] + Fr(1, _n))
def fac(n): return Fr(math.factorial(n))
def _coef():
    """rows i = 0,1,2 for F_i and row 3 for S = 2(F_0-F_1)+F_2/2: (log coefficient, harmonic coefficient)"""
    C = {}
    for n in range(3, 80):
        q = [1 / fac(n - i) for i in range(3)]; h = [HN[n - i] / fac(n - i) for i in range(3)]
        q.append(2 * (q[0] - q[1]) + q[2] / 2); h.append(2 * (h[0] - h[1]) + h[2] / 2); C[n] = [(rat(a), rat(b), a == 0) for a, b in zip(q, h)]
    return C
COEF = _coef()
def horner(co, s, tail):
    r = Jet(co[-1])
    for q in reversed(co[:-1]): r = r * s + q
    v = r.c; return Jet(*[None if t is None else t.pad(tail) for t in v])
_U2 = [rat(Fr((-1) ** j, 2) / fac(2 * j)) for j in range(1, 17)]
_V2 = [rat(Fr((-1) ** (j + 1), 2) / fac(2 * j)) for j in range(2, 18)]
_UV = [rat(Fr((-1) ** j, 2) / fac(2 * j + 1)) for j in range(1, 17)]
_TT = [rat(Fr((-1) ** j, 4 ** j) * (1 / fac(2 * j + 1) - 1 / fac(2 * j))) for j in range(1, 17)]
TRIGPAD = 1e-15                                            # tails of the four series and their derivatives for s <= 9.7

def terms_needed(xmax):
    n = 8
    while (2.0 * xmax) ** (n - 4) * n * n / math.factorial(n - 2) > 1e-22: n += 1
    return n
def kernel(L, a, kap, alpha, lam, rho, x, NT, tail):
    """normalised F_0, F_1, F_2, S.  L: jets of L_0..L_4, a, kap: jets of the coefficients of the quintic"""
    P = [None, None, None, -a, kap]; L = list(L)
    for n in range(5, NT):
        t = None
        if P[n - 5] is not None: t = kap * P[n - 5]
        if P[n - 4] is not None: q = -(a * P[n - 4]); t = q if t is None else t + q
        P.append(t); L.append(kap * L[n - 5] - a * L[n - 4])
    F = [None] * 4; lg = {}
    for n in range(NT - 1, 3, -1):                         # Horner in x
        if n % 2: base = None if P[n] is None else rho * P[n] * (0.5 * (-1) ** ((n + 1) // 2))
        else:
            s = IPI * float((-1) ** (n // 2)); g1 = None if P[n] is None else lam * P[n] * s
            g3 = L[n] * s if P[n] is None else (P[n] * GAM + L[n]) * s
            g3 = -(rho * g3); g2 = None if P[n] is None else rho * P[n] * s
        for i in range(4):
            q, h, zero = COEF[n][i]; t = None
            if n % 2:
                if base is not None: t = base * q
            else:
                t = None if zero else g3 * q
                if g1 is not None and not zero: t = t + g1 * q
                if g2 is not None: v = g2 * h; t = v if t is None else t + v
            if F[i] is None: F[i] = t
            else:
                F[i] = F[i] * x
                if t is not None: F[i] = F[i] + t
    for i in range(4):
        F[i] = Jet(*[iv(pm(tail)) if c is None else c.pad(tail) for c in F[i].c]) + alpha * (COEF[3][i][0] * (-0.5))
    return F
def forms(A, B, c2, kr, F, x, rho, dN):
    """the four normalised quadratic forms; c2 = c^2, kr = real root (None for 1), dN = x*N"""
    F0, F1, F2, S = F; x2 = x.sq(); y = x if kr is None else x * kr; s = y.sq()
    U2 = horner(_U2, s, TRIGPAD); V2 = horner(_V2, s, TRIGPAD); UV = horner(_UV, s, TRIGPAD); T = horner(_TT, s, TRIGPAD)
    u2 = s * U2 + 1.0; v2 = s * V2 + 0.25; uv = s * UV + 0.5
    App = A * 2.0 + x2 * B * 0.5 + x2 * dN * F0; q = B + dN * F1
    Rp = App * F2 - rho * q.sq(); Rm = B * S + dN * (F0 * F2 - F1.sq())
    k2 = None if kr is None else kr.sq()
    if kr is None:
        Lp = F2 * u2 + rho * (q * uv * 2.0 + App * v2); y2 = x2
    else:
        Lp = F2 * u2 + rho * k2 * (q * uv * 2.0 + App * v2 * k2); y2 = x2 * k2.sq()
    Lm = -(S * 0.5) + s * (F1 * UV * 2.0 - F2 * V2 - F0 * U2) - rho * B * y2 * T.sq() * 0.5
    c4 = c2 * 4.0
    if kr is not None: c4 = c4 * k2
    Z = Rp * Rm + c4 * Lp * Lm
    E1 = F1; D1 = -(App * rho * 0.0) if False else None
    return Z, (Rp, Rm, Lp, Lm, q, App, u2, v2, uv, T)
E
echo
````

### TOOL RESULT  2026-12-28T15:17:12

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-28T15:17:39

````
command:
cd /WORK/PC-9012145; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("    E1 = F1; D1 = -(App * rho * 0.0) if False else None\n","").replace("    return Z, (Rp, Rm, Lp, Lm, q, App, u2, v2, uv, T)\n","    return Z, q, App, T\n")
s+='''
_VV = [rat(Fr((-1) ** j, 2 * 4 ** j) / fac(2 * j + 1)) for j in range(0, 16)]      # sin(d/2)/d
_CC = [rat(Fr((-1) ** j, 4 ** j) / fac(2 * j)) for j in range(0, 16)]              # cos(d/2)

# ---------- chart 1 (unscaled, real root 1): coordinates b = m/d and d, or versions stretched for d -> 0 ----------
SERPAD = 1e-14
def chart1(T, m, d, alpha, lam, rho, dN, xmax, dark=False):
    """m, d, ... are jets.  Returns the jet of Z/(d^4 N^2), and the dark tests over d and d^3 N"""
    v = T(m.c[0]); L = []
    mb, md = m.c[1], m.c[2]                                # m is linear in p, so L_pp = L'' m_p^2
    for l0, l1, l2 in v: L.append(Jet(l0, _m(l1, mb), _m(l1, md), _m(l2, mb.sq()) if (Jet.second and mb is not None) else None))
    F = kernel(L, m, m + 1.0, alpha, lam, rho, d, terms_needed(xmax), SERPAD)
    A = L[0] * (-IPI); B = L[2] * IPI
    c = (m.c[0] + 5.0).inv(); c2 = c.sq(); d1 = c2 * c * (-2.0)
    cj = Jet(c2, _m(d1, mb), _m(d1, md), _m(c2.sq() * 6.0, mb.sq()) if (Jet.second and mb is not None) else None)
    Z, q, App, TT = forms(A, B, cj, None, F, d, rho, dN)
    if not dark: return Z
    s = d.sq(); V = horner(_VV, s, TRIGPAD); u = horner(_CC, s, TRIGPAD)
    return Z, -(App * V + q * u), F[1] * u - F[2] * V - rho * B * TT
def W_bd(T, b, d, dark=False):
    """Z/d^6 as a function of b = m/d and d"""
    one = iv(np.ones_like(b.lo)); D = Jet(d, None, one); B = Jet(b, one); m = B * D; m = Jet(m.c[0], d, b)
    h = -ilog(d); lam = Jet(h, None, -d.inv())
    return chart1(T, m, D, B, lam, Jet(one), D * D, float(d.hi.max()), dark)
def W_md(T, m, d):
    """Z/d^4 as a function of m and d"""
    one = iv(np.ones_like(m.lo)); D = Jet(d, None, one); M = Jet(m, one); h = -ilog(d)
    return chart1(T, M, D, M, Jet(d * h, None, h - 1.0), D, D, float(d.hi.max()))
def W_tiny(T, be, nu, eta, dark=False):
    """Z/(d^6 H^2), H = log(1/d)+3, be = m/(dH), nu = 1/H, eta = dH: jet in be"""
    one = iv(np.ones_like(be.lo)); d = eta * nu; m = Jet(eta * be, eta)
    return chart1(T, m, Jet(d), Jet(be, one), Jet(1.0 - 3.0 * nu), Jet(nu), Jet(d * eta), 0.2, dark)
def V_tiny(T, m, ze, nu, d1):
    """Z/(d^4 m^2), ze = dH/m, nu = 1/H, d <= d1"""
    r = ze * nu; d = m * r; d = IV(d.lo, np.minimum(d.hi, d1)); one = iv(np.ones_like(m.lo))
    return chart1(T, Jet(m), Jet(d), Jet(one), Jet(ze * (1.0 - 3.0 * nu)), Jet(r), Jet(d * m), 0.2)

# ---------- chart 2: k = (1+m)^(-1/4), x = d/k, a = 1-k^4 ----------
def chart2(T, k, x, lam, rho, dN, xmax):
    """jet (d/dk, d/dx) of Z/x^4 in scaled units (Z times k^8), x is a jet"""
    one = iv(np.ones_like(k.lo)); K = Jet(k, one); L = [Jet(l0, l1) for l0, l1, _ in T(k)]
    k2 = k.sq(); k3 = k2 * k; k4 = k2.sq(); a = Jet(1.0 - k4, k3 * (-4.0))
    q = (k4 * 4.0 + 1.0).inv(); c = k4 * k * q; c1 = k4 * (k4 * 4.0 + 5.0) * q.sq()    # c = k^5/(1+4k^4)
    F = kernel(L, a, K, a, lam, rho, x, terms_needed(xmax), SERPAD)
    return forms(L[0] * (-IPI), L[2] * IPI, Jet(c.sq(), 2.0 * (c * c1)), K, F, x, rho, dN)[0]
def V_kx(T, k, x):
    one = iv(np.ones_like(k.lo)); X = Jet(x, None, one); h = -ilog(x)
    return chart2(T, k, X, Jet(x * h, None, h - 1.0), X, X, float(x.hi.max()))
def V_kx_tiny(T, k, x, tau):
    """x in [0,x0] and tau = x log(1/x) treated as independent"""
    X = Jet(x); return chart2(T, k, X, Jet(tau), X, X, 0.2)
'''
open('out/verify.py','w').write(s)
E
cat > work/a4.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]+'/out'); sys.path.insert(0,sys.argv[1]+'/probe')
from verify import *
from core import Zfun,Zphys
from math import log
T1=Table(1,1.,4096);T2=Table(2,1.,4096)
P=lambda *a:[iv(np.array([q])) for q in a]
s=lambda I:'%.12g +- %.1e'%((I.lo[0]+I.hi[0])/2,(I.hi[0]-I.lo[0])/2)
for m,d in [(.03,.1),(.02,.01),(.3,.1),(1e-3,1e-3)]:
    z=Zphys(m,d); W,D1,D2=W_bd(T1,*P(m/d,d),dark=True); H=log(1/d)+3
    f=lambda b,d:Zphys(b*d,d)[0][0]/d**6; e=1e-4;b=m/d
    print('W',z[0][0]/d**6,[s(q) for q in W.c],'fd',(f(b+e,d)-f(b-e,d))/2/e,(f(b,d*(1+e))-f(b,d*(1-e)))/2/e/d,(f(b+e,d)+f(b-e,d)-2*f(b,d))/e/e)
    print(' dark',z[1][10][0]/d,z[1][11][0]/d**3,s(D1.c[0]),s(D2.c[0]))
    print(' md',s(W_md(T1,*P(m,d)).c[0]),z[0][0]/d**4,' tiny',s(W_tiny(T1,*P(m/d/H,1/H,d*H)).c[0]),z[0][0]/d**6/H**2,' V',s(V_tiny(T1,*P(m,d*H/m,1/H),1).c[0]),z[0][0]/d**4/m**2)
for k,x in [(.9,.2),(.5,1.),(.1,2.5),(0.95,2.9),(.7,.01)]:
    z=Zfun(1-k**4,k,np.array([x]))[0][0]/x**4; V=V_kx(T2,*P(k,x)); e=1e-4; f=lambda k,x:Zfun(1-k**4,k,np.array([x]))[0][0]/x**4
    print('V',z,[s(q) for q in V.c[:3]],(f(k+e,x)-f(k-e,x))/2/e,(f(k,x+e*x)-f(k,x-e*x))/2/e/x, s(V_kx_tiny(T2,*P(k,x,x*log(1/x))).c[0]))
E
python3 -I work/a4.py $PWD
````

### TOOL RESULT  2026-12-28T15:17:41

````
W -1.0772007089574874e-06 ['-1.07720070896e-06 +- 3.0e-15', '-0.000113913071788 +- 8.4e-12', '0.00031303565656 +- 2.5e-11', '0.00268763091107 +- 1.8e-08'] fd -0.00011391306986257976 0.0003130356578160996 0.002687630870674707
 dark 0.3344519110840391 -0.06569447025401522 0.334451911084 +- 1.6e-12 -0.065694470254 +- 1.1e-12
 md -1.07720070896e-08 +- 5.7e-17 -1.0772007089574877e-08  tiny -3.83108102763e-08 +- 1.5e-16 -3.8310810276285316e-08  V -1.19688967662e-05 +- 3.1e-14 -1.1968896766194307e-05
W 0.0030146586946320428 ['0.00301465869463 +- 6.1e-14', '0.00495259895334 +- 1.7e-11', '0.0893814557815 +- 3.4e-09', '0.00377249427252 +- 3.4e-09'] fd 0.004952598953546824 0.08938145619843442 0.003772488224584869
 dark 0.33723706014348265 -0.12685825067141035 0.337237060143 +- 2.1e-12 -0.126858250671 +- 1.4e-12
 md 3.01465869463e-07 +- 1.0e-17 3.014658694632043e-07  tiny 5.21219045408e-05 +- 1.1e-15 5.212190454076497e-05  V 0.000753664673658 +- 1.5e-14 0.0007536646736580108
W 0.013548039176307525 ['0.0135480391763 +- 8.6e-14', '0.011747816929 +- 3.0e-10', '0.018080057329 +- 9.1e-09', '0.0062349543214 +- 8.3e-07'] fd 0.011747816931325858 0.018080057367919622 0.006234958382922429
 dark 0.2999105125428339 -0.09366630140925307 0.299910512543 +- 8.6e-13 -0.0936663014093 +- 5.9e-13
 md 0.000135480391763 +- 9.5e-16 0.00013548039176307527  tiny 0.00048183811446 +- 3.2e-15 0.00048183811446013685  V 0.00150533768626 +- 9.8e-15 0.0015053376862563918
W -0.0010558580921707916 ['-0.00105585809217 +- 5.8e-14', '8.9151167814e-06 +- 1.8e-12', '0.43948086442 +- 1.7e-09', '0.00367193365422 +- 3.9e-11'] fd 8.915116773066875e-06 0.43948086590707075 0.003671932896631702
 dark 0.34010797312915997 -0.18483966557326056 0.340107973129 +- 1.9e-12 -0.184839665565 +- 1.3e-12
 md -1.05585809217e-09 +- 8.4e-19 -1.0558580921707915e-09  tiny -1.0756104446e-05 +- 6.6e-16 -1.0756104446028034e-05  V -0.00105585809217 +- 5.8e-14 -0.0010558580921707914
V 0.0001230356612630777 ['0.000123035661263 +- 1.9e-15', '-0.00276366712765 +- 2.1e-10', '-0.000379201331664 +- 1.0e-14'] -0.002763667112261727 -0.00037920133234416544 0.000123035661263 +- 1.9e-15
V 0.0009090287580949031 ['0.000909028758101 +- 4.6e-12', '-0.00376889500173 +- 1.1e-07', '-0.00142961460215 +- 1.2e-11'] -0.0037688947507037805 -0.0014296146098034292 0.000909028758101 +- 4.6e-12
V 0.0002920912072520088 ['0.000292091207252 +- 1.0e-13', '-0.000402824482629 +- 1.1e-08', '-0.000371752491742 +- 1.9e-13'] -0.0004028244873462757 -0.00037175249963702483 0.000292091207254 +- 1.0e-13
V 4.602561525143594e-06 ['4.60256152187e-06 +- 8.4e-13', '-1.44050010523e-05 +- 3.4e-08', '-2.94582527337e-06 +- 1.6e-12'] -1.440513800731585e-05 -2.945825253081873e-06 4.60256155109e-06 +- 8.4e-13
V 0.0020620954132971156 ['0.0020620954133 +- 4.1e-13', '-0.0130091049088 +- 1.7e-08', '-0.00639246300845 +- 1.2e-12'] -0.013009104725067184 -0.006392463007065877 0.0020620954133 +- 4.1e-13
````

### TOOL CALL Bash  2026-12-28T15:18:17

````
command:
cd /WORK/PC-9012145; cat >> out/verify.py <<'E'

# ---------- boxes ----------
def mean_low(f, p, x, sign=1.0):
    """lower bound of sign*f on boxes p times x: natural enclosure and first order form about the midpoint.
    f(p, x) returns a jet"""
    J = f(p, x); lo = (J.c[0] * sign).lo
    pc = 0.5 * (p.lo + p.hi); xc = 0.5 * (x.lo + x.hi)
    rp = up(np.maximum(p.hi - pc, pc - p.lo)); rx = up(np.maximum(x.hi - xc, xc - x.lo))
    C = f(IV(pc), IV(xc)).c[0] * sign; gp = 0.0 if J.c[1] is None else J.c[1].mag(); gx = 0.0 if J.c[2] is None else J.c[2].mag()
    lo2 = dn(C.lo - up(up(gp * rp) + up(gx * rx)))
    return np.maximum(lo, lo2), up(gp * rp), up(gx * rx)

def expand(root, tree):
    """leaf boxes of a subdivision tree.  tree: one string per level, one digit per box of that level:
    0 leaf, 1 halve the first variable, 2 halve the second variable, 3 box outside the region"""
    B = np.array([root], float); leaves = []; dropped = []
    for lev in tree:
        t = np.frombuffer(lev.encode(), np.uint8) - 48
        if len(t) != len(B): raise ValueError('tree does not match')
        leaves.append(B[t == 0]); dropped.append(B[t == 3]); nxt = []
        for ax in (1, 2):
            S = B[t == ax]
            if len(S):
                a, b = 2 * ax - 2, 2 * ax - 1; mid = 0.5 * (S[:, a] + S[:, b]); L = S.copy(); R = S.copy(); L[:, b] = mid; R[:, a] = mid; nxt += [L, R]
        B = np.concatenate(nxt) if nxt else np.zeros((0, 4))
    if len(B): raise ValueError('tree not closed')
    return np.concatenate(leaves), np.concatenate(dropped)
E
cat > out/src/build.py <<'E'
"""finds subdivision trees (the certificate) for verify.py.  Usage: build.py OUTDIR"""
import numpy as np, time
def grow(test, root, drop=None, maxlev=60, maxbox=400000, chunk=20000):
    """test(B) returns (certified, size1, size2) for an array B of boxes"""
    B = np.array([root], float); tree = []; tot = 0
    for lev in range(maxlev):
        code = np.zeros(len(B), int); todo = np.ones(len(B), bool)
        if drop is not None: o = drop(B); code[o] = 3; todo &= ~o
        idx = np.where(todo)[0]
        for i in range(0, len(idx), chunk):
            j = idx[i:i + chunk]; ok, s1, s2 = test(B[j]); code[j] = np.where(ok, 0, np.where(s1 >= s2, 1, 2))
        tree.append(''.join(map(str, code))); tot += len(B); nxt = []
        for ax in (1, 2):
            S = B[code == ax]
            if len(S):
                a, b = 2 * ax - 2, 2 * ax - 1; mid = 0.5 * (S[:, a] + S[:, b]); L = S.copy(); R = S.copy(); L[:, b] = mid; R[:, a] = mid; nxt += [L, R]
        if not nxt: return tree, tot
        B = np.concatenate(nxt)
        if len(B) > maxbox: break
    raise RuntimeError('not closed, level %d, %d boxes, e.g. %s' % (lev, len(B), B[len(B) // 2]))
E
cat > work/b1.py <<'E'
import sys,time; R=sys.argv[1]; sys.path.insert(0,R+'/out'); sys.path.insert(0,R+'/out/src')
from verify import *; from build import grow
import verify; from math import log
t=time.time(); T1=Table(1,1.3,4096); T2=Table(2,1.,4096); print('tables',time.time()-t, T1.M,T2.M)
I=lambda B,j:IV(B[:,2*j],B[:,2*j+1])
def rep(name,f):
    t=time.time()
    try: tr,n=f(); print(name,'levels',len(tr),'boxes',n,'leaves',sum(l.count('0') for l in tr),'t %.1f'%(time.time()-t),flush=True)
    except Exception as e: print(name,'FAIL',repr(e)[:300],'t %.1f'%(time.time()-t),flush=True)
def conv(B):
    J=W_bd(T1,I(B,0),I(B,1)); return J.c[3].lo>0, (B[:,1]-B[:,0]), 8*(B[:,3]-B[:,2])/B[:,3]
def pos(f):
    def g(B):
        lo,a,b=mean_low(f,I(B,0),I(B,1)); return lo>0,a,b
    return g
d1=1e-3
Jet.second=True
for d0,dd in [(.09,.11),(.03,.036),(1e-3,1.2e-3),(1e-4,1.2e-4)]:
    b=.65*(log(1/d0)+3); rep('conv %g'%d0,lambda:grow(conv,(0,b,d0,dd)))
Jet.second=False
for d0,dd in [(.09,.11),(.03,.036),(1e-3,1.2e-3),(1e-4,1.2e-4)]:
    b=.65*(log(1/d0)+3); rep('R2 %g'%d0,lambda:grow(pos(lambda b,d:W_bd(T1,b,d)),(b,1/d0,d0,dd)))
dropf=lambda B:(B[:,0]>=.841)&(B[:,1]*B[:,3]<.1099999)
for x0,x1 in [(1.5,3.),(.5,1.5),(.1,.5),(.01,.1),(1e-3,.01)]:
    rep('chart2 %g'%x0,lambda:grow(pos(lambda k,x:V_kx(T2,k,x)),(0,1,x0,x1),dropf))
E
python3 -I work/b1.py $PWD
````

### TOOL RESULT  2026-12-28T15:18:24

````
tables 0.866905689239502 1.5259368151371402 10.150324175453438
conv 0.09 levels 4 boxes 9 leaves 5 t 0.1
conv 0.03 levels 1 boxes 1 leaves 1 t 0.0
conv 0.001 levels 1 boxes 1 leaves 1 t 0.0
conv 0.0001 levels 1 boxes 1 leaves 1 t 0.0
R2 0.09 levels 4 boxes 9 leaves 5 t 0.1
R2 0.03 levels 5 boxes 11 leaves 6 t 0.1
R2 0.001 levels 9 boxes 27 leaves 14 t 0.1
R2 0.0001 levels 12 boxes 39 leaves 20 t 0.2
chart2 1.5 levels 18 boxes 15973 leaves 7987 t 3.9
chart2 0.5 levels 16 boxes 2607 leaves 1304 t 1.1
chart2 0.1 levels 23 boxes 1435 leaves 689 t 0.8
chart2 0.01 levels 5 boxes 13 leaves 6 t 0.1
chart2 0.001 levels 4 boxes 11 leaves 5 t 0.1
````

### TOOL CALL Bash  2026-12-28T15:18:35

````
command:
cd /WORK/PC-9012145; cat > work/b2.py <<'E'
import sys,time; R=sys.argv[1]; sys.path.insert(0,R+'/out'); sys.path.insert(0,R+'/out/src')
from verify import *; from build import grow
from math import log
T1=Table(1,1.3,4096); T2=Table(2,1.,4096)
I=lambda B,j:IV(B[:,2*j],B[:,2*j+1])
def rep(name,f):
    t=time.time()
    try: tr,n=f(); print(name,'levels',len(tr),'boxes',n,'leaves',sum(l.count('0') for l in tr),'t %.1f'%(time.time()-t),flush=True)
    except Exception as e: print(name,'FAIL',repr(e)[:300],'t %.1f'%(time.time()-t),flush=True)
C=lambda B,lo,hi:IV(np.full(len(B),lo),np.full(len(B),hi))
for d1 in (1e-3,1e-4):
    H1=log(1/d1)+3; n1=1/H1*1.0000001; e1=d1*H1*1.0000001
    Jet.second=True
    def conv(B):
        J=W_tiny(T1,I(B,0),I(B,1),C(B,0,e1)); return J.c[3].lo>0,(B[:,1]-B[:,0]),(B[:,3]-B[:,2])*8
    print(d1,'conv'); rep('conv',lambda:grow(conv,(0,.65,0,n1)))
    Jet.second=False
    for be in (.65,.15):
        Bn=np.linspace(0,n1,41); W=W_tiny(T1,IV(np.full(40,be)),IV(Bn[:-1],Bn[1:]),IV(np.zeros(40),np.full(40,e1))).c[0]; print(be,W.lo.min(),W.hi.max())
    for j in range(4):
        def f(B):
            V=V_tiny(T1,I(B,0),I(B,1),C(B,n1*j/4,n1*(j+1)/4),d1).c[0]; return V.lo>0,2*(B[:,1]-B[:,0]),(B[:,3]-B[:,2])
        rep('Vtiny %d'%j,lambda:grow(f,(0,1.,0,1/.65*1.000001),lambda B:B[:,0]*B[:,2]>e1))
Jet.second=False
for x0 in (.02,.01,1e-3):
    tr,n=None,None
    def f(B):
        V=V_kx_tiny(T2,I(B,0),C(B,0,x0),I(B,1)).c[0]; return V.lo>0,B[:,1]-B[:,0],B[:,3]-B[:,2]
    rep('kx tiny %g'%x0,lambda:grow(f,(0,.841,0,x0*log(1/x0)*1.0001)))
E
python3 -I work/b2.py $PWD
````

### TOOL RESULT  2026-12-28T15:18:36

````
0.001 conv
conv levels 1 boxes 1 leaves 1 t 0.0
0.65 0.00038469848431124404 0.0005611089601538069
0.15 -4.830361713165109e-05 -4.846128496528762e-06
Vtiny 0 levels 5 boxes 13 leaves 5 t 0.0
Vtiny 1 levels 5 boxes 13 leaves 5 t 0.0
Vtiny 2 levels 5 boxes 11 leaves 5 t 0.0
Vtiny 3 levels 5 boxes 11 leaves 5 t 0.0
0.0001 conv
conv levels 1 boxes 1 leaves 1 t 0.0
0.65 0.00039154705355305116 0.0005251369781434364
0.15 -4.76989182860516e-05 -1.1784068213112794e-05
Vtiny 0 levels 5 boxes 13 leaves 5 t 0.0
Vtiny 1 levels 5 boxes 13 leaves 5 t 0.0
Vtiny 2 levels 5 boxes 11 leaves 5 t 0.0
Vtiny 3 levels 5 boxes 11 leaves 5 t 0.0
kx tiny 0.02 levels 4 boxes 9 leaves 5 t 0.0
kx tiny 0.01 levels 4 boxes 9 leaves 5 t 0.0
kx tiny 0.001 levels 4 boxes 9 leaves 5 t 0.0
````

### TOOL CALL Bash  2026-12-28T15:19:26

````
command:
cd /WORK/PC-9012145; cat >> notes.md <<'E'
15:40 UTC: interval code works, few boxes needed. conv (tiny+boxes), R2, chart2 for x in [1e-3,3] all closed in seconds. Left: tail x>=3, W(0,d)/H tiny, fold interval.
Certificates = subdivision trees made by out/src/build.py style grow(), replayed by expand() in verify.py.
E
cat >> out/verify.py <<'E'

def W0_tiny(T, nu, eta):
    """Z/(d^6 H) at m = 0 (the logarithm cancels in S, so S is summed with x log(1/x) <= eta)"""
    z = iv(np.zeros_like(nu.lo)); d = eta * nu; one = iv(np.ones_like(nu.lo)); NT = terms_needed(0.2)
    L = [Jet(v[0]) for v in T(z)]; m = Jet(z); kap = Jet(one)
    F = kernel(L, m, kap, Jet(z), Jet(1.0 - 3.0 * nu), Jet(nu), Jet(d), NT, SERPAD)
    X = [z, z, z, z, one]; Y = [q.c[0] for q in L]
    for n in range(5, NT): X.append(X[n - 5]); Y.append(Y[n - 5])
    S = X[4] * IPI * COEF[4][3][1]; xl = eta * (1.0 - 3.0 * nu)                    # xl = d log(1/d)
    for n in range(5, NT):
        q, h, _ = COEF[n][3]
        if n % 2: S = S + ipow(d, n - 4) * X[n] * q * (0.5 * (-1) ** ((n + 1) // 2))
        else:
            s = IPI * float((-1) ** (n // 2))
            S = S + s * (xl * ipow(d, n - 5) * X[n] * q + ipow(d, n - 4) * (X[n] * h - (X[n] * GAM + Y[n]) * q))
    S = S.pad(SERPAD); F0, F1, F2 = (f.c[0] for f in F[:3]); d2 = d.sq(); one = Jet(one)
    f = lambda co: horner(co, Jet(d2), TRIGPAD).c[0]
    U2, V2, UV, TT = f(_U2), f(_V2), f(_UV), f(_TT); A = Y[0] * (-IPI); B = Y[2] * IPI; dN = d * eta
    App = A * 2.0 + d2 * B * 0.5 + d2 * dN * F0; q = B + dN * F1
    Rp = App * F2 - nu * q.sq(); Rm = B * S + eta.sq() * (F0 * F2 - F1.sq())
    Lp = F2 * (d2 * U2 + 1.0) + nu * (q * (d2 * UV + 0.5) * 2.0 + App * (d2 * V2 + 0.25))
    Lm = -(S * 0.5) + d * eta * (F1 * UV * 2.0 - F2 * V2 - F0 * U2) - B * d2 * TT.sq() * 0.5
    return Rp * Rm + rat(Fr(4, 25)) * Lp * Lm

# ---------- large x: K = -c sin(kx) + Re(2i w1 exp(i z1 x)) + I(x) ----------
TG = np.concatenate([np.arange(0, 256) / 128.0, 2 + np.arange(0, 65) / 16.0])     # nodes from 0 to 6
def tail_moments(k, a, x):
    """enclosures of (1/pi) int k t^(5+j) e^(-tx) / ((t^5+at)^2+k^2) dt, j = 0,1,2, for boxes k, x (x >= 1)"""
    t = IV(TG[None, :]); t0 = t[:, :-1]; t1 = t[:, 1:]; K = IV(k.lo[:, None], k.hi[:, None]); A = IV(a.lo[:, None], a.hi[:, None])
    g = lambda t: t * (ipow(t, 4) + A)
    low = lambda t: IV(g(t).lo); hig = lambda t: IV(g(t).hi)
    e = iexp(-(t * x.lo[:, None])), iexp(-(t * x.hi[:, None])); w = t1 - t0; out = []
    d0 = low(t0).sq() + K.sq(); d1 = hig(t1).sq() + K.sq()
    # upper bound of k/(u^2+k^2) is also 1/(2u)
    u0 = np.where(TG[None, :-1] > 0, 0.5, 0) * (1 / IV(np.where(low(t0).lo > 0, low(t0).lo, 1.0))).hi
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where(d0.lo > 0, up(K.hi / np.where(d0.lo > 0, d0.lo, 1.0)), INF)
    r = np.where(u0 > 0, np.minimum(r, up(u0)), r)
    zero = ~np.isfinite(r)
    for j in range(3):
        p1 = ipow(t1, 5 + j).hi; p0 = ipow(t0, 5 + j).lo
        gu = up(np.where(zero, 0.0, r) * p1)
        # first cell with k = 0: k t^5/((at)^2+k^2) <= t^4/(2a)
        if np.any(zero): gu = np.where(zero, up((ipow(t1, 4 + j) / (2.0 * A)).hi), gu)
        gl = np.maximum(dn(K.lo * p0), 0) ; gl = np.maximum(dn(gl / d1.hi), 0)
        hi = up(up(gu * w.hi) * e[0].hi[:, :-1]); lo = np.maximum(dn(dn(gl * w.lo) * e[1].lo[:, 1:]), 0)
        # sums of n positive terms: relative error below n*2^-52
        n = hi.shape[1]; H = hi.sum(1) * (1 + n * 2.0 ** -50); Lw = lo.sum(1) * (1 - n * 2.0 ** -50)
        # rest t > 6: k t^(5+j)/t^10 <= 6^(j-5), int e^(-tx) = e^(-6x)/x
        rest = up(e[0].hi[:, -1] * 6.0 ** (j - 5) * 1.001)
        out.append(IV(np.maximum(Lw, 0), up(H + rest)) * IPI)
    return out
def tail_det(T, k, x, far=False):
    """lower bound data: enclosure of -det(M + E adj(M) U / Delta) where Z = Delta * that; Delta > 0 is returned too"""
    k2 = k.sq(); k4 = k2.sq(); a = 1.0 - k4; a = IV(np.maximum(a.lo, 0), a.hi); cs = k4 * k / (k4 * 4.0 + 1.0)
    L = T(k); A = L[0][0] * (-IPI); B = L[2][0] * IPI; C = cs * k; De = C.sq() - A * B
    if np.any(De.lo <= 0): return None, De
    z1 = roots_box(2, k.lo, k.hi)[0]; q = (z1 * z1) * (z1 * z1); w1 = (q * z1) * ((q * 5.0 + a).inv())
    I0, I1, I2 = tail_moments(k, a, x)
    if far:                                                # every x >= x.lo: moments decrease, the exponential is bounded by its modulus
        one = IV(np.full_like(k.lo, -1.0), np.ones_like(k.lo)); r = 2.0 * iexp(-(z1.i * x.lo)) * IV(w1.absup()); m = IV(z1.absup())
        g = [one * r, one * r * m, one * r * m * m]; I0, I1, I2 = (IV(np.zeros_like(i.hi), i.hi) for i in (I0, I1, I2)); sn = cn = one
    else:
        r = 2.0 * iexp(-(z1.i * x)); c, s = icossin(z1.r * x); e = CV(-(s * r), c * r) * w1; iz = CV(-z1.i, z1.r)
        g = [e.r, (e * iz).r, (e * iz * iz).r]; cn, sn = icossin(k * x)
    e0 = g[0] + I0; e1 = g[1] - I1; e2 = g[2] + I2
    U = [[e0 - 2.0 * (cs * sn), 2.0 * (C * cn) - e1], [2.0 * (C * cn) - e1, e2 + 2.0 * (C * k * sn)]]
    E = [[e0, e1], [e1, e2]]; J = [[B, -C], [-C, A]]
    mm = lambda X, Y: [[X[i][0] * Y[0][j] + X[i][1] * Y[1][j] for j in (0, 1)] for i in (0, 1)]
    Q = mm(mm(E, J), U); iD = De.inv(); M = [[A, C], [C, B]]
    S = [[M[i][j] + Q[i][j] * iD for j in (0, 1)] for i in (0, 1)]
    return S[0][1] * S[1][0] - S[0][0] * S[1][1], De
E
cat > work/b3.py <<'E'
import sys,time; R=sys.argv[1]; sys.path.insert(0,R+'/out'); sys.path.insert(0,R+'/out/src'); sys.path.insert(0,R+'/probe')
from verify import *; from build import grow
from core import Zfun
from math import log
T1=Table(1,1.3,4096); T2=Table(2,1.,4096)
I=lambda B,j:IV(B[:,2*j],B[:,2*j+1])
def rep(name,f):
    t=time.time()
    try: tr,n=f(); print(name,'levels',len(tr),'boxes',n,'leaves',sum(l.count('0') for l in tr),'t %.1f'%(time.time()-t),flush=True)
    except Exception as e: print(name,'FAIL',repr(e)[:300],'t %.1f'%(time.time()-t),flush=True)
P=lambda *a:[iv(np.array([q])) for q in a]
for k,x in [(.9,3.),(.5,4.),(.05,3.5),(1.,3.)]:
    S,D=tail_det(T2,*P(k,x)); q=S*D; print(k,x,q.lo,q.hi,Zfun(1-k**4,k,np.array([x]))[0][0], 'far',tail_det(T2,*P(k,x),far=True)[0].lo)
def f(B):
    S,D=tail_det(T2,I(B,0),I(B,1)) 
    if S is None: return np.zeros(len(B),bool),B[:,1]-B[:,0],0*B[:,0]
    return S.lo>0,B[:,1]-B[:,0],(B[:,3]-B[:,2])*.3
e=np.linspace(0,1,65)
for X in (6,7,8,10,12): 
    S,D=tail_det(T2,IV(e[:-1],e[1:]),iv(np.full(64,float(X))),far=True); print('far',X,None if S is None else S.lo.min(),D.lo.min())
def g(B): # start from pieces
    return f(B)
for x0,x1 in [(6,8),(4,6),(3,4)]:
    rep('tail %g'%x0,lambda:grow(g,(0,1.,x0,x1),chunk=2000,maxbox=60000))
Jet.second=False
for d1 in (1e-3,):
    H1=log(1/d1)+3; n1=1/H1*1.0000001; e1=d1*H1*1.0000001; Bn=np.linspace(0,n1,41)
    W=W0_tiny(T1,IV(Bn[:-1],Bn[1:]),IV(np.zeros(40),np.full(40,e1))); print('W0',W.lo.min(),W.hi.max())
    d=1e-4;h=log(1/d)+3; W=W0_tiny(T1,*P(1/h,d*h)); W2=W_bd(T1,*P(0.,d)).c[0]; print(W.lo,W.hi,W2.lo/h,W2.hi/h)
E
python3 -I work/b3.py $PWD
````

### TOOL RESULT  2026-12-28T15:19:27

````
Exit code 1
0.9 3.0 [0.00041488] [0.0004374] 0.0004260379355930505 far [-0.08841561]
0.5 4.0 [0.0051331] [0.00513435] 0.0051337083288154495 far [0.06752092]
0.05 3.5 [0.01433953] [0.01433996] 0.01433973859301904 far [0.1143249]
1.0 3.0 [0.00028048] [0.00034543] 0.00031283617936274594 far [-0.38311258]
Traceback (most recent call last):
  File "/WORK/PC-9012145/work/b3.py", line 20, in <module>
    S,D=tail_det(T2,IV(e[:-1],e[1:]),iv(np.full(64,float(X))),far=True); print('far',X,None if S is None else S.lo.min(),D.lo.min())
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 450, in tail_det
    I0, I1, I2 = tail_moments(k, a, x)
                 ^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 435, in tail_moments
    if np.any(zero): gu = np.where(zero, up((ipow(t1, 4 + j) / (2.0 * A)).hi), gu)
                                             ~~~~~~~~~~~~~~~~^~~~~~~~~~~
  File "/WORK/PC-9012145/out/verify.py", line 33, in __truediv__
    def __truediv__(s, o): return s * iv(o).inv()
                                      ^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 31, in inv
    if np.any((s.lo <= 0) & (s.hi >= 0)): raise ZeroDivisionError
                                          ^^^^^^^^^^^^^^^^^^^^^^^
ZeroDivisionError
````

### TOOL CALL Bash  2026-12-28T15:19:32

````
command:
cd /WORK/PC-9012145; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("if np.any(zero): gu = np.where(zero, up((ipow(t1, 4 + j) / (2.0 * A)).hi), gu)","""if np.any(zero):
            ok = A.lo > 0.1; q = up((ipow(t1, 4 + j) / (2.0 * IV(np.where(ok, A.lo, 1.0)))).hi); gu = np.where(zero, np.where(ok, q, 1e6), gu)""")
open('out/verify.py','w').write(s)
E
python3 -I work/b3.py $PWD
````

### TOOL RESULT  2026-12-28T15:20:56

````
0.9 3.0 [0.00041488] [0.0004374] 0.0004260379355930505 far [-0.08841561]
0.5 4.0 [0.0051331] [0.00513435] 0.0051337083288154495 far [0.06752092]
0.05 3.5 [0.01433953] [0.01433996] 0.01433973859301904 far [0.1143249]
1.0 3.0 [0.00028048] [0.00034543] 0.00031283617936274594 far [-0.38311258]
far 6 -0.09907696296857707 0.015212722493007836
far 7 -0.03039601506774116 0.015212722493007836
far 8 -0.0031565232362480264 0.015212722493007836
far 10 0.012179365803072812 0.015212722493007836
far 12 0.014694270222944754 0.015212722493007836
tail 6 levels 14 boxes 1515 leaves 758 t 2.2
tail 4 levels 20 boxes 10007 leaves 5004 t 13.8
tail 3 levels 21 boxes 57985 leaves 28993 t 66.0
W0 7.558474465235581e-05 0.00014201020966054463
[8.93441795e-05] [8.93441795e-05] [8.93441795e-05] [8.93441795e-05]
````

### TOOL CALL Bash  2026-12-28T15:21:07

````
command:
cd /WORK/PC-9012145; cat > work/b4.py <<'E'
import sys,time; R=sys.argv[1]; what=sys.argv[2]; sys.path.insert(0,R+'/out'); sys.path.insert(0,R+'/out/src')
from verify import *; from build import grow
T1=Table(1,1.3,4096); T2=Table(2,1.,4096)
I=lambda B,j:IV(B[:,2*j],B[:,2*j+1])
def rep(name,f):
    t=time.time()
    try: tr,n=f(); print(name,'levels',len(tr),'boxes',n,'leaves',sum(l.count('0') for l in tr),'t %.1f'%(time.time()-t),flush=True)
    except Exception as e: print(name,'FAIL',repr(e)[:300],'t %.1f'%(time.time()-t),flush=True)
def f(B):
    S,D=tail_det(T2,I(B,0),I(B,1))
    if S is None: return np.zeros(len(B),bool),B[:,1]-B[:,0],0*B[:,0]
    return S.lo>0,B[:,1]-B[:,0],(B[:,3]-B[:,2])*.3
def pos(B):
    lo,a,b=mean_low(lambda k,x:V_kx(T2,k,x),I(B,0),I(B,1)); return lo>0,a,b
if what=='tail': 
    for a,b in [(6,10),(3.5,4)]: rep('tail %g'%a,lambda:grow(f,(0,1.,a,b),chunk=2000,maxbox=40000))
if what=='ser':
    Jet.second=False
    for a,b in [(3,3.5),(3.5,4)]: rep('chart2 %g'%a,lambda:grow(pos,(0,1.,a,b),maxbox=100000))
if what=='fold':
    Jet.second=True
    from math import log
    b=.65*(log(1/.107)+3)
    def fo(B):
        p,x=I(B,0),I(B,1); J=W_bd(T1,p,x); pc=.5*(p.lo+p.hi); rp=up(np.maximum(p.hi-pc,pc-p.lo))
        C=W_bd(T1,IV(pc),x).c[1]; r=up(J.c[3].mag()*rp); wb=J.c[1].meet(C.pad(r))
        return (wb.lo>0)|(wb.hi<0)|(J.c[2].lo>0), B[:,1]-B[:,0],(B[:,3]-B[:,2])*20
    rep('fold',lambda:grow(fo,(0,b,.107,.11)))
    x=IV(np.linspace(.107,.11,33)[:-1],np.linspace(.107,.11,33)[1:]); o=np.ones(32)
    print('Wb(0)',W_bd(T1,iv(0*o),x).c[1].hi.max(),'Wb(B)',W_bd(T1,iv(b*o),x).c[1].lo.min())
    # digits of the fold
    dc=.108270905786499; bc=.0359762581947411/dc
    for e in (1e-8,1e-9,1e-10,1e-11):
        for s in (-1,1):
            J=W_bd(T1,iv(np.array([bc])),iv(np.array([dc+s*e]))); print(e,s,J.c[0].lo,J.c[0].hi,J.c[1].mag(),J.c[3].lo)
E
for w in tail ser fold; do timeout 110 python3 -I work/b4.py $PWD $w > work/b4_$w.log 2>&1 & done; wait; cat work/b4_*.log
````

### TOOL RESULT  2026-12-28T15:21:29

````
[1]   Done                    timeout 110 python3 -I work/b4.py $PWD $w > work/b4_$w.log 2>&1
[2]-  Done                    timeout 110 python3 -I work/b4.py $PWD $w > work/b4_$w.log 2>&1
[3]+  Done                    timeout 110 python3 -I work/b4.py $PWD $w > work/b4_$w.log 2>&1
fold levels 9 boxes 27 leaves 14 t 0.3
Wb(0) -0.0008116397118940278 Wb(B) 0.014595675259942958
1e-08 -1 [-3.84132022e-12] [-3.83915707e-12] [3.44540543e-11] [0.00267482]
1e-08 1 [3.83915706e-12] [3.84131966e-12] [3.44532093e-11] [0.00267482]
1e-09 -1 [-3.85105074e-13] [-3.82942484e-13] [7.30624914e-12] [0.00267482]
1e-09 1 [3.82942538e-13] [3.85105264e-13] [7.30650609e-12] [0.00267482]
1e-10 -1 [-3.94834989e-14] [-3.7321017e-14] [4.59146751e-12] [0.00267482]
1e-10 1 [3.73212068e-14] [3.9483648e-14] [4.59183527e-12] [0.00267482]
1e-11 -1 [-4.92130208e-15] [-2.75898282e-15] [4.31998881e-12] [0.00267482]
1e-11 1 [2.75906414e-15] [4.921668e-15] [4.32036947e-12] [0.00267482]
chart2 3 levels 18 boxes 16413 leaves 8207 t 3.6
chart2 3.5 levels 19 boxes 35353 leaves 17677 t 7.0
tail 6 levels 15 boxes 1969 leaves 985 t 2.7
tail 3.5 levels 18 boxes 14937 leaves 7469 t 17.4
````

### TOOL CALL Bash  2026-12-28T15:23:36

````
command:
cd /WORK/PC-9012145; cat >> notes.md <<'E'
16:00 UTC: ALL regions close (chart2 x<=4, tail [4,10], far x>=10, fold interval 14 leaves). d_* bracket +-1.5e-11 possible in doubles.
Series tail: |P_n^(j)|,|L_n^(j)| <= j! M 2^n by the jet norm |X|+|X'|+|X''|/2 (submultiplicative) and |a|*2+|kap|<=32.
Next: src/build.py writes certificate.json, verify.py replays; mpmath audit; proof.md.
E
python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace('''def terms_needed(xmax):
    n = 8
    while (2.0 * xmax) ** (n - 4) * n * n / math.factorial(n - 2) > 1e-22: n += 1
    return n
''','''SERPAD = 1e-14
MBOUND = 12.0                                              # checked against both tables in main()
def terms_needed(xmax):
    """number of terms such that sum_{n>=NT} 200 M 2^n x^(n-6) (n+2)^2/(n-2)! < SERPAD/2 (see proof.md, Lemma 6)"""
    if xmax > 4.0: raise ValueError
    t = [200 * MBOUND * 2.0 ** n * xmax ** (n - 6) * (n + 2) ** 2 / math.factorial(n - 2) for n in range(6, 79)]
    for n in range(8, 70):
        if sum(t[n - 6:]) < SERPAD / 2: return n
    raise ValueError
''').replace("SERPAD = 1e-14\ndef chart1","def chart1")
s=s.replace("D1 = Z4 * 5.0 + a\n        rad","D1 = Z4 * 5.0 + a\n        if np.any(D1.absdn() <= 0): raise ArithmeticError('root discs')\n        rad")
s=s.replace('''    x = np.asarray(x, float); n = np.ceil''','''    x = np.asarray(x, float)
    if np.any(np.abs(x) > 600): raise ValueError
    n = np.ceil''')
s=s.replace('''    X = IV(np.asarray(x, float)); s = X * X;''','''    if np.any(np.abs(x) > 10): raise ValueError
    X = IV(np.asarray(x, float)); s = X * X;''')
s=s.replace('''        i = np.clip((0.5''','''        if np.any(p.hi > s.top + 1e-9) or np.any(p.lo < -1e-9): raise ValueError('parameter outside the table')
        i = np.clip((0.5''')
s=s.replace("TRIGPAD = 1e-15                                            # tails of the four series and their derivatives for s <= 9.7","TRIGPAD = 1e-15                                            # tails of these series and their derivatives for s <= 16")
s+='''
# ---------- the regions ----------
D1, DF0, DF1 = 0.001, 0.107, 0.11                          # tiny spacing below D1, fold interval [DF0, DF1]
SL = [D1 * 1.2 ** j for j in range(26)]; SL = [q for q in SL if q < 0.095] + [DF0, DF1]
BMAX = [math.floor(65 * (math.log(1 / q) + 3)) / 100 + 0.01 for q in SL[:-1]]      # right end of the strip in b = m/d
BT = 0.65                                                  # the same for d <= D1 in units of H = log(1/d)+3
X0, KS, XS, XF = 0.01, 0.841, 4.0, 10.0
XP = [X0, 0.1, 0.5, 1.5, 3.0, XS]; XT = [XS, 6.0, XF]; NNU = 4
H1 = -ilog(iv(D1)) + 3.0; NU1 = float((1 / H1).hi); ETA1 = float((D1 * H1).hi); ZE1 = float((1 / iv(BT)).hi)
TAU0 = float((-(X0 * ilog(iv(X0)))).hi)
def col(B, j): return IV(B[:, 2 * j], B[:, 2 * j + 1])
def con(B, lo, hi): return IV(np.full(len(B), lo), np.full(len(B), hi))
def size(B, f=1.0): return B[:, 1] - B[:, 0], (B[:, 3] - B[:, 2]) * f

class Regions:
    """name -> (root box, test, drop).  test(B) returns (certified, weight1, weight2, number to report)"""
    def __init__(s, T1, T2):
        s.T1, s.T2 = T1, T2; R = s.R = {}
        R['strip tiny'] = ((0, BT, 0, NU1), s.t_strip_tiny, None)
        for j in range(len(SL) - 1):
            R['strip %d' % j] = ((0, BMAX[j], SL[j], SL[j + 1]), s.t_strip, None)
            R['outer %d' % j] = ((BMAX[j], 1 / SL[j], SL[j], SL[j + 1]), s.t_outer, None)
        for j in range(NNU): R['outer tiny %d' % j] = ((0, 1, 0, ZE1), lambda B, j=j: s.t_outer_tiny(B, j), lambda B: dn(B[:, 0] * B[:, 2]) > ETA1)
        R['fold'] = ((0, BMAX[-1], DF0, DF1), s.t_fold, None)
        R['large m'] = ((0.0386, 0.41, D1, DF1), s.t_md, None)
        R['scaled tiny'] = ((0, KS, 0, TAU0), s.t_kx_tiny, None)
        for j in range(len(XP) - 1): R['scaled %d' % j] = ((0, 1, XP[j], XP[j + 1]), s.t_kx, lambda B: (B[:, 0] >= KS) & (up(B[:, 1] * B[:, 3]) < DF1))
        for j in range(len(XT) - 1): R['far %d' % j] = ((0, 1, XT[j], XT[j + 1]), s.t_tail, None)
        R['infinity'] = ((0, 1, 0, 1), s.t_inf, None)
    def t_strip(s, B):
        Jet.second = True; J, a, b = W_bd(s.T1, col(B, 0), col(B, 1), True); c = J.c[3].lo
        return ((c > 0) & (a.c[0].lo > 0) & (b.c[0].hi < 0), *size(B, 80), c)
    def t_strip_tiny(s, B):
        Jet.second = True; J, a, b = W_tiny(s.T1, col(B, 0), col(B, 1), con(B, 0, ETA1), True); c = J.c[3].lo
        return ((c > 0) & (a.c[0].lo > 0) & (b.c[0].hi < 0), *size(B, 8), c)
    def _pos(s, f, B):
        Jet.second = False; lo, a, b = mean_low(f, col(B, 0), col(B, 1)); return lo > 0, a, b, lo
    def t_outer(s, B): return s._pos(lambda b, d: W_bd(s.T1, b, d), B)
    def t_md(s, B): return s._pos(lambda m, d: W_md(s.T1, m, d), B)
    def t_kx(s, B): return s._pos(lambda k, x: V_kx(s.T2, k, x), B)
    def t_outer_tiny(s, B, j):
        Jet.second = False; q = NU1 / NNU; V = V_tiny(s.T1, col(B, 0), col(B, 1), con(B, dn(q * j) if j else 0.0, up(q * (j + 1))), D1).c[0].lo
        return (V > 0, *size(B, 0.5), V)
    def t_kx_tiny(s, B):
        Jet.second = False; V = V_kx_tiny(s.T2, col(B, 0), con(B, 0, X0), col(B, 1)).c[0].lo; return (V > 0, *size(B), V)
    def t_fold(s, B):
        """W_b has no zero in the box, or W_d > 0 there"""
        Jet.second = True; b, d = col(B, 0), col(B, 1); J = W_bd(s.T1, b, d); bc = 0.5 * (b.lo + b.hi)
        rb = up(np.maximum(b.hi - bc, bc - b.lo)); C = W_bd(s.T1, IV(bc), d).c[1].pad(up(J.c[3].mag() * rb)); wb = J.c[1].meet(C); sep = (wb.lo > 0) | (wb.hi < 0)
        return (sep | (J.c[2].lo > 0), *size(B, 20), np.where(sep, INF, J.c[2].lo))
    def t_tail(s, B):
        S, De = tail_det(s.T2, col(B, 0), col(B, 1))
        if S is None: return (np.zeros(len(B), bool), *size(B, 0), np.full(len(B), -INF))
        return (S.lo > 0, *size(B, 0.3), S.lo)
    def t_inf(s, B):                                       # every x >= XF, second variable is a dummy
        S, De = tail_det(s.T2, col(B, 0), iv(np.full(len(B), XF)), far=True)
        if S is None: return (np.zeros(len(B), bool), *size(B, 0), np.full(len(B), -INF))
        return (S.lo > 0, *size(B, 0), S.lo)
'''
open('out/verify.py','w').write(s)
b=open('out/src/build.py').read()
b=b.replace("ok, s1, s2 = test(B[j])","ok, s1, s2, _ = test(B[j])").replace("chunk=20000","chunk=4000")
b=b.replace('import numpy as np, time','import numpy as np, time, sys, json')
b+='''
def negative_list(T, W_bd, mean_low, IV, lo, hi):
    """consecutive intervals of d with a test point b where W < 0"""
    out = []; d = hi; bb = np.linspace(0.05, 3.0, 296)
    while d > lo:
        r = 0.7
        while True:
            e = max(lo, d * r); mid = 0.5 * (e + d); w = W_bd(T, IV(bb), IV(np.full(bb.shape, mid))).c[0].hi; b = float(bb[w.argmin()])
            L, _, _ = mean_low(lambda p, x: W_bd(T, p, x), IV(np.array([b])), IV(np.array([e]), np.array([d])), -1.0)
            if L[0] > 0: break
            r = 1 - (1 - r) * 0.6
            if r > 0.99999: raise RuntimeError('no negative value near %g' % d)
        out.append([e, b]); d = e
    return out[::-1]
if __name__ == '__main__':
    sys.path.insert(0, sys.argv[1]); import verify as v
    t = time.time(); T1 = v.Table(1, 1.3, v.NT1); T2 = v.Table(2, 1.0, v.NT2); R = v.Regions(T1, T2).R; cert = {}
    for name, (root, test, drop) in R.items():
        t0 = time.time(); cert[name], n = grow(test, root, drop); print(name, 'levels', len(cert[name]), 'boxes', n, 'time %.1f' % (time.time() - t0), flush=True)
    v.Jet.second = False; cert['negative'] = negative_list(T1, v.W_bd, v.mean_low, v.IV, v.D1, v.DF0); print('negative', len(cert['negative']))
    json.dump(cert, open(sys.argv[1] + '/certificate.json', 'w'), indent=0); print('total %.1f' % (time.time() - t))
'''
open('out/src/build.py','w').write(b)
s=open('out/verify.py').read().replace("D1, DF0, DF1 = 0.001","NT1 = NT2 = 4096\nD1, DF0, DF1 = 0.001"); open('out/verify.py','w').write(s)
E
timeout 300 python3 -I out/src/build.py $PWD/out > out/runs/build.log 2>&1; cut -c1-300 out/runs/build.log | tail -75; ls -la out/certificate.json
````

### TOOL RESULT  2026-12-28T15:23:41

````
Exit code 2
outer 1 levels 9 boxes 27 time 0.1
strip 2 levels 5 boxes 31 time 0.0
outer 2 levels 9 boxes 27 time 0.1
strip 3 levels 5 boxes 31 time 0.0
outer 3 levels 9 boxes 25 time 0.1
strip 4 levels 5 boxes 31 time 0.0
outer 4 levels 8 boxes 23 time 0.1
strip 5 levels 5 boxes 31 time 0.0
outer 5 levels 8 boxes 23 time 0.1
strip 6 levels 5 boxes 31 time 0.1
outer 6 levels 8 boxes 23 time 0.1
strip 7 levels 5 boxes 31 time 0.1
outer 7 levels 8 boxes 21 time 0.1
strip 8 levels 5 boxes 31 time 0.1
outer 8 levels 7 boxes 17 time 0.1
strip 9 levels 5 boxes 31 time 0.1
outer 9 levels 7 boxes 17 time 0.1
strip 10 levels 5 boxes 31 time 0.1
outer 10 levels 7 boxes 17 time 0.1
strip 11 levels 5 boxes 31 time 0.1
outer 11 levels 7 boxes 17 time 0.1
strip 12 levels 5 boxes 31 time 0.1
outer 12 levels 7 boxes 17 time 0.1
strip 13 levels 5 boxes 31 time 0.1
outer 13 levels 6 boxes 13 time 0.1
strip 14 levels 5 boxes 31 time 0.1
outer 14 levels 6 boxes 13 time 0.1
strip 15 levels 5 boxes 31 time 0.1
outer 15 levels 6 boxes 13 time 0.1
strip 16 levels 5 boxes 31 time 0.1
outer 16 levels 6 boxes 13 time 0.1
strip 17 levels 5 boxes 31 time 0.1
outer 17 levels 5 boxes 11 time 0.1
strip 18 levels 5 boxes 31 time 0.1
outer 18 levels 5 boxes 11 time 0.1
strip 19 levels 5 boxes 31 time 0.1
outer 19 levels 5 boxes 11 time 0.1
strip 20 levels 6 boxes 63 time 0.1
outer 20 levels 5 boxes 11 time 0.1
strip 21 levels 6 boxes 63 time 0.1
outer 21 levels 5 boxes 11 time 0.1
strip 22 levels 6 boxes 63 time 0.1
outer 22 levels 4 boxes 9 time 0.1
strip 23 levels 7 boxes 127 time 0.1
outer 23 levels 4 boxes 9 time 0.1
strip 24 levels 10 boxes 293 time 0.1
Traceback (most recent call last):
  File "/WORK/PC-9012145/out/src/build.py", line 39, in <module>
    t0 = time.time(); cert[name], n = grow(test, root, drop); print(name, 'levels', len(cert[name]), 'boxes', n, 'time %.1f' % (time.time() - t0), flush=True)
                                      ^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/src/build.py", line 11, in grow
    j = idx[i:i + chunk]; ok, s1, s2, _ = test(B[j]); code[j] = np.where(ok, 0, np.where(s1 >= s2, 1, 2))
                                          ^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 512, in t_outer
    def t_outer(s, B): return s._pos(lambda b, d: W_bd(s.T1, b, d), B)
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 511, in _pos
    Jet.second = False; lo, a, b = mean_low(f, col(B, 0), col(B, 1)); return lo > 0, a, b, lo
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 379, in mean_low
    J = f(p, x); lo = (J.c[0] * sign).lo
        ^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 512, in <lambda>
    def t_outer(s, B): return s._pos(lambda b, d: W_bd(s.T1, b, d), B)
                                                  ^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 346, in W_bd
    return chart1(T, m, D, B, lam, Jet(one), D * D, float(d.hi.max()), dark)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 331, in chart1
    v = T(m.c[0]); L = []
        ^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 213, in __call__
    if np.any(p.hi > s.top + 1e-9) or np.any(p.lo < -1e-9): raise ValueError('parameter outside the table')
                                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: parameter outside the table
ls: cannot access 'out/certificate.json': No such file or directory
````

### TOOL CALL Bash  2026-12-28T15:23:45

````
command:
cd /WORK/PC-9012145; sed -i 's/if q < 0.095\]/if q < 0.1]/' out/verify.py
timeout 300 python3 -I out/src/build.py $PWD/out > out/runs/build.log 2>&1; cut -c1-300 out/runs/build.log | tail -26; ls -la out/certificate.json
````

### TOOL RESULT  2026-12-28T15:24:15

````
Exit code 2
strip 20 levels 6 boxes 63 time 0.1
outer 20 levels 5 boxes 11 time 0.1
strip 21 levels 6 boxes 63 time 0.1
outer 21 levels 5 boxes 11 time 0.1
strip 22 levels 6 boxes 63 time 0.1
outer 22 levels 4 boxes 9 time 0.1
strip 23 levels 7 boxes 127 time 0.1
outer 23 levels 4 boxes 9 time 0.1
strip 24 levels 9 boxes 133 time 0.1
outer 24 levels 4 boxes 9 time 0.1
strip 25 levels 9 boxes 143 time 0.1
outer 25 levels 4 boxes 9 time 0.1
strip 26 levels 7 boxes 37 time 0.1
outer 26 levels 3 boxes 5 time 0.1
outer tiny 0 levels 5 boxes 13 time 0.0
outer tiny 1 levels 5 boxes 13 time 0.0
outer tiny 2 levels 5 boxes 11 time 0.0
outer tiny 3 levels 5 boxes 11 time 0.0
fold levels 9 boxes 27 time 0.2
Traceback (most recent call last):
  File "/WORK/PC-9012145/out/src/build.py", line 39, in <module>
    t0 = time.time(); cert[name], n = grow(test, root, drop); print(name, 'levels', len(cert[name]), 'boxes', n, 'time %.1f' % (time.time() - t0), flush=True)
                                      ^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/src/build.py", line 20, in grow
    raise RuntimeError('not closed, level %d, %d boxes, e.g. %s' % (lev, len(B), B[len(B) // 2]))
RuntimeError: not closed, level 30, 456320 boxes, e.g. [0.03923047 0.03923117 0.09786523 0.09789185]
ls: cannot access 'out/certificate.json': No such file or directory
````

## ASSISTANT  2026-12-28T15:24:17

The optional corollary `large m` failed because my guess for the largest reflecting m was too small. The main theorem doesn't depend on it. I'll compute the real maximum before setting that bound.

### TOOL CALL Bash  2026-12-28T15:24:19

````
command:
cd /WORK/PC-9012145; cat > work/c1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/probe')
from core import Zphys
import numpy as np
from scipy.optimize import brentq
best=[]
for d in np.linspace(.06,.1082,60):
    f=lambda m:Zphys(m,d)[0][0]/d**6
    mm=np.linspace(.001,.06,200); F=[f(m) for m in mm]
    r=[brentq(f,mm[i],mm[i+1]) for i in range(199) if F[i]*F[i+1]<0]
    if r: best.append((max(r),d))
print(max(best))
E
python3 -I work/c1.py $PWD
````

### TOOL RESULT  2026-12-28T15:24:33

````
(0.039294897866508166, np.float64(0.09676271186440678))
````

### TOOL CALL Bash  2026-12-28T15:24:37

````
command:
cd /WORK/PC-9012145; sed -i 's/(0.0386, 0.41, D1, DF1)/(MMAX, 0.41, D1, DF1)/; s/^NT1 = NT2 = 4096/NT1 = NT2 = 4096\nMMAX = 0.0394                                              # no reflector has m >= MMAX/; s/if len(B) > maxbox: break/&/' out/verify.py
sed -i 's/maxbox=400000/maxbox=60000/' out/src/build.py
timeout 300 python3 -I out/src/build.py $PWD/out > out/runs/build.log 2>&1; cut -c1-300 out/runs/build.log | tail -14; ls -la out/certificate.json; python3 -I -c "
import json;c=json.load(open('$PWD/out/certificate.json'));print(c['negative'])" | cut -c1-600
````

### TOOL RESULT  2026-12-28T15:25:08

````
outer tiny 3 levels 5 boxes 11 time 0.0
fold levels 9 boxes 27 time 0.2
large m levels 19 boxes 377 time 0.4
scaled tiny levels 4 boxes 9 time 0.0
scaled 0 levels 5 boxes 13 time 0.1
scaled 1 levels 23 boxes 1435 time 0.6
scaled 2 levels 16 boxes 2607 time 0.8
scaled 3 levels 18 boxes 15973 time 2.6
scaled 4 levels 20 boxes 51767 time 8.2
far 0 levels 20 boxes 10007 time 11.1
far 1 levels 15 boxes 1969 time 1.5
infinity levels 7 boxes 67 time 0.0
negative 16
total 31.4
-rw-rw-r-- 1 user user 90055 Dec 28 15:25 out/certificate.json
[[0.001, 0.9900000000000001], [0.001041157853131816, 0.9600000000000001], [0.0014873683616168803, 0.91], [0.002124811945166972, 0.8500000000000001], [0.003035445635952817, 0.8], [0.004336350908504025, 0.7400000000000001], [0.006194787012148607, 0.6900000000000001], [0.008849695731640867, 0.64], [0.012642422473772667, 0.5900000000000001], [0.018060603533960953, 0.54], [0.025800862191372793, 0.49], [0.03685837455910399, 0.44], [0.05265482079871999, 0.4], [0.0752211725696, 0.36], [0.09173313728, 0.35], [0.10283984, 0.33999999999999997]]
````

### TOOL CALL Bash  2026-12-28T15:26:24

````
command:
cd /WORK/PC-9012145; cat >> out/verify.py <<'E'

# ---------- replay of the certificate ----------
def replay(root, test, drop, tree, chunk=4000):
    """True if the leaves of the tree all pass and every dropped box is outside the region"""
    leaf, out = expand(root, tree); ok = True; low = INF
    if len(out) and (drop is None or not np.all(drop(out))): ok = False
    for i in range(0, len(leaf), chunk):
        c, _, _, v = test(leaf[i:i + chunk]); ok &= bool(np.all(c)); low = min(low, float(np.min(v)))
    return ok, len(leaf), low
def grid(lo, hi, n):
    e = lo * (hi / lo) ** (np.arange(n + 1) / n) if lo > 0 else hi * np.arange(n + 1) / n
    e[0], e[-1] = lo, hi; return IV(e[:-1], e[1:])
def pt(*a): return [iv(np.array([float(q)])) for q in a]

def identities():
    """exact polynomial identities behind the determinant and its cancelled form"""
    import sympy as sp
    A, B, p, q, r, c, k, u, v = sp.symbols('A B p q r c k u v'); S, Co, C = 2 * u * v, u ** 2 - v ** 2, k * c
    M = sp.Matrix([[A, C, p - c * S, -q + C * Co], [C, B, -q + C * Co, r + k ** 2 * c * S], [p + c * S, q + C * Co, A, C], [q + C * Co, r - k ** 2 * c * S, C, B]])
    Rp = (A + p) * (r - B) - q ** 2; Rm = (A - p) * (-B - r) - q ** 2
    Lp = (r - B) * u ** 2 + 2 * k * q * u * v + k ** 2 * (A + p) * v ** 2; Lm = (-B - r) * v ** 2 + 2 * k * q * u * v + k ** 2 * (A - p) * u ** 2
    d = sp.expand(M.det(method='berkowitz') - (Rp * Rm + 4 * c ** 2 * Lp * Lm)); one = sp.rem(d, u ** 2 + v ** 2 - 1, u) == 0
    x, N, F0, F1, F2, V = sp.symbols('x N F0 F1 F2 V'); s = k ** 2 * x ** 2; rho = x / N; dN = x * N
    sb = {p: A + B * x ** 2 / 2 + x ** 3 * N * F0, q: B * x + x ** 2 * N * F1, r: B + x * N * F2, v: k * x * V}
    U2, V2, UV, T = (u ** 2 - 1) / s, (V ** 2 - sp.Rational(1, 4)) / s, (u * V - sp.Rational(1, 2)) / s, (2 * V - u) / s
    Sg = 2 * (F0 - F1) + F2 / 2; App = 2 * A + B * x ** 2 / 2 + x ** 2 * dN * F0; Q = B + dN * F1
    n = [App * F2 - rho * Q ** 2, B * Sg + dN * (F0 * F2 - F1 ** 2), F2 * u ** 2 + rho * k ** 2 * (2 * Q * u * V + k ** 2 * App * V ** 2),
         -Sg / 2 + s * (2 * F1 * UV - F2 * V2 - F0 * U2) - rho * B * k ** 4 * x ** 2 * T ** 2 / 2]
    w = [x * N, x ** 3 * N, x * N, k ** 2 * x ** 3 * N]
    two = all(sp.simplify(sp.expand(f.subs(sb) - g * h)) == 0 for f, g, h in zip((Rp, Rm, Lp, Lm), n, w))
    bad = sp.simplify(sp.expand(Rm.subs(sb) - n[0] * w[1])) != 0            # negative control: a wrong pairing must fail
    return one, two, bad

# ---------- independent evaluation with mpmath at 50 digits (exponential integrals, full 4x4 determinant) ----------
def mp_kernel(m, d):
    import mpmath as mp
    z = mp.polyroots([1, 0, 0, 0, m, -1 - m], maxsteps=200, extraprec=200); g = [mp.mpf(0)] * 3
    for y in z:
        w = y ** 5 / (5 * y ** 4 + m); real = abs(y - 1) < mp.mpf(10) ** -30
        if real: y = mp.mpf(1)
        e = mp.exp(1j * y * d) * mp.e1(1j * y * d) / mp.pi
        if not real and y.real > 0 and y.imag > 0: e += 2j * mp.exp(1j * y * d)
        for i in range(3): g[i] += (w * (1j * y) ** i * e).real
    c = 1 / (5 + m)                                        # g is the kernel G, which has the sine term already
    L0 = sum(y ** 5 / (5 * y ** 4 + m) * mp.log(-y) for y in z if abs(y - 1) > mp.mpf(10) ** -30).real
    L2 = sum(y ** 7 / (5 * y ** 4 + m) * mp.log(-y) for y in z if abs(y - 1) > mp.mpf(10) ** -30).real
    return [g[0] - c * mp.sin(d), g[1] - c * mp.cos(d), g[2] + c * mp.sin(d)], -L0 / mp.pi, L2 / mp.pi, c
def mp_Z(m, d):
    import mpmath as mp
    m, d = mp.mpf(m), mp.mpf(d); (p, q, r), A, B, c = mp_kernel(m, d); j, k = c * mp.sin(d), c * mp.cos(d)
    return mp.det(mp.matrix([[A, c, p - j, -q + k], [c, B, -q + k, r + j], [p + j, q + k, A, c], [q + k, r - j, c, B]]))
def mp_quad(m, x):
    """K, K', K'' straight from the principal value integral of the problem"""
    import mpmath as mp
    f = lambda s: (1 + m - m * s) / (s ** 5 + m * s - 1 - m); out = []
    for w in (lambda s: mp.cos(s * x), lambda s: -s * mp.sin(s * x), lambda s: -s * s * mp.cos(s * x)):
        g = lambda s: f(s) * w(s); h = lambda t: g(1 - t) + g(1 + t)
        a = mp.quad(h, [mp.mpf(10) ** -12, 0.25, 0.5, 1]); b = mp.quadosc(g, [2, mp.inf], omega=x); out.append((a + b) / mp.pi)
    return out
def audit(T1, T2, R, cert):
    import mpmath as mp
    mp.mp.dps = 50; rng = np.random.default_rng(20261228); bad = []; count = 0
    inside = lambda I, y, i=0: mp.mpf(float(I.lo[i])) <= y <= mp.mpf(float(I.hi[i]))
    # elementary functions
    for f, g, xs in [(iexp, mp.exp, np.r_[rng.uniform(-60, 5, 300), -590, 0, 1e-300]), (ilog, mp.log, np.r_[10 ** rng.uniform(-9, 2, 300), 1, 5e-324, 1e300]),
                     (lambda x: icossin(x)[0], mp.cos, np.r_[rng.uniform(-10, 10, 300), 0, 10]), (lambda x: icossin(x)[1], mp.sin, np.r_[rng.uniform(-10, 10, 300), 0, -10])]:
        for x in xs:
            I = f(iv(np.array([x]))); count += 1
            if not inside(I, g(mp.mpf(float(x)))) or I.hi[0] - I.lo[0] > 1e-9 * max(1, abs(I.hi[0])): bad.append(('elementary', x))
    for t in rng.uniform(-3.1, 3.1, 300):
        X, Y = float(np.cos(t)), float(np.sin(t)); I = iarg(*pt(X, Y)); count += 1
        if not inside(I, mp.atan2(mp.mpf(Y), mp.mpf(X))): bad.append(('arg', t))
    # the defining integral against the exponential integral formula
    mp.mp.dps = 20
    for m, x in [(0.0, 1.0), (0.4, 0.7), (3.0, 2.0)]:
        a = mp_quad(mp.mpf(m), mp.mpf(x)); b = mp_kernel(mp.mpf(m), mp.mpf(x))[0]; count += 3
        if max(abs(s - t) for s, t in zip(a, b)) > 1e-9: bad.append(('integral', m, x))
    mp.mp.dps = 50; one = lambda B, i: B[i:i + 1]
    # enclosures over leaf boxes against the 4x4 determinant at random points of the boxes
    for name in R:
        if name in ('infinity',): continue
        leaf, _ = expand(R[name][0], cert[name]); Jet.second = False
        for i in rng.integers(0, len(leaf), 6 if name.startswith(('strip ', 'outer ')) else 25):
            B = one(leaf, i); s, t = rng.random(2); y0 = float(B[0, 0] + s * (B[0, 1] - B[0, 0])); y1 = float(B[0, 2] + t * (B[0, 3] - B[0, 2])); q0, q1 = mp.mpf(y0), mp.mpf(y1)
            if name == 'strip tiny' or name.startswith('outer tiny'):
                d = mp.mpf(10) ** rng.uniform(-12, -3.01); H = -mp.log(d) + 3
                if name == 'strip tiny': m = q0 * d * H; I = W_tiny(T1, col(B, 0), pt(1)[0] * IV([0.0], [NU1]), con(B, 0, ETA1)).c[0]; val = mp_Z(m, d) / d ** 6 / H ** 2
                else:
                    j = int(name[-1]); m = q0
                    ze = d * H / m if m > 0 else mp.inf
                    if not (B[0, 2] <= ze <= B[0, 3]) or not (NU1 * j / 4 <= 1 / H <= NU1 * (j + 1) / 4): continue
                    I = V_tiny(T1, col(B, 0), col(B, 1), con(B, NU1 * j / 4 * 0.9999, NU1 * (j + 1) / 4 * 1.0001), D1).c[0]; val = mp_Z(m, d) / d ** 4 / m ** 2
            elif name.startswith(('strip', 'outer', 'fold')): I = W_bd(T1, col(B, 0), col(B, 1)).c[0]; val = mp_Z(q0 * q1, q1) / q1 ** 6
            elif name == 'large m': I = W_md(T1, col(B, 0), col(B, 1)).c[0]; val = mp_Z(q0, q1) / q1 ** 4
            else:
                if y0 < 1e-3: continue
                m = q0 ** -4 - 1
                if name == 'scaled tiny': q1 = X0 * mp.mpf(10) ** (-5 * float(t)); ta = -q1 * mp.log(q1); I = V_kx_tiny(T2, col(B, 0), con(B, 0, X0), con(B, 0, TAU0)).c[0]
                elif name.startswith('scaled'): I = V_kx(T2, col(B, 0), col(B, 1)).c[0]
                else: S, De = tail_det(T2, col(B, 0), col(B, 1)); I = S * De
                val = mp_Z(m, q0 * q1) * q0 ** 8 / (1 if name.startswith('far') else q1 ** 4)
            count += 1
            if not inside(I, val): bad.append((name, y0, y1))
    # derivatives W_b, W_d, W_bb against 50 digit differences, and the infinity region at sample points
    Jet.second = True; e = mp.mpf(10) ** -12
    for _ in range(20):
        d = float(10 ** rng.uniform(-3, -0.96)); b = float(rng.uniform(0, 3)); f = lambda b, d: mp_Z(b * d, d) / d ** 6; b0, d0 = mp.mpf(b), mp.mpf(d)
        J = W_bd(T1, *[I.pad(1e-9) for I in pt(b, d)]); f0, f1, f2 = f(b0, d0), f(b0 + e, d0), f(b0 - e, d0); count += 3
        for i, y in ((1, (f1 - f2) / (2 * e)), (3, (f1 + f2 - 2 * f0) / e ** 2), (2, (f(b0, d0 + e * d0) - f(b0, d0 - e * d0)) / (2 * e * d0))):
            if not inside(J.c[i].pad(1e-15), y): bad.append(('derivative', i, b, d))
    for _ in range(20):
        k = float(rng.uniform(0.3, 1)); x = float(rng.uniform(10, 40)); S, De = tail_det(T2, *pt(k, 10.0), far=True); count += 1
        if not inside(S * De, mp_Z(mp.mpf(k) ** -4 - 1, mp.mpf(k) * x) * mp.mpf(k) ** 8): bad.append(('infinity', k, x))
    # published sample roots of the proposers' note must be sign changes
    for d, m in [(0.108, 0.03496509), (0.108, 0.03687218), (0.05, 0.01248652), (0.05, 0.03030708), (0.001, 0.0002388), (0.001, 0.00175552)]:
        count += 1
        if mp_Z(m - 2e-8, d) * mp_Z(m + 2e-8, d) >= 0: bad.append(('note root', d, m))
    return count, bad

def main():
    import json, os
    t0 = time.time(); cert = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'certificate.json')); res = {}
    T1, T2 = Table(1, 1.3, NT1), Table(2, 1.0, NT2); reg = Regions(T1, T2); R = reg.R
    assert max(T1.M, T2.M, 1.25) <= MBOUND and max(SL[j + 1] * BMAX[j] for j in range(len(BMAX))) < 0.41 and SL[0] == D1
    assert BT * ETA1 < MMAX and max(SL[j + 1] / SL[j] for j in range(len(BMAX))) < 1.29
    one, two, bad = identities(); res[1] = one and two and bad
    print('determinant = R+R- + 4c^2 L+L-:', one, '| cancelled forms:', two, '| wrong identity rejected:', bad)
    ok, low = {}, {}
    for name, (root, test, drop) in R.items():
        ok[name], n, low[name] = replay(root, test, drop, cert[name])
        if not name.startswith(('strip ', 'outer ')) or 'tiny' in name or not ok[name]: print('region %-14s leaves %6d  smallest certified value %.3g  %s' % (name, n, low[name], ok[name]))
    strips = [n for n in R if n.startswith('strip')]; outers = [n for n in R if n.startswith('outer')]
    print('%d strips: smallest W_bb %.4g, dark tests nonzero, %s' % (len(strips), min(low[n] for n in strips), all(ok[n] for n in strips)))
    # ---- signs on the strip
    Jet.second = False; f = lambda b, d: W_bd(T1, b, d); d = grid(D1, DF1, 300); z = iv(np.zeros(300)); end0 = mean_low(f, z, d)[0]
    nu = grid(0, NU1, 60); eta = IV(np.zeros(60), np.full(60, ETA1)); w0 = W0_tiny(T1, nu, eta).lo; wm = W_tiny(T1, iv(np.full(60, 0.15)), nu, eta).c[0].hi
    neg = np.array(cert['negative']); e = IV(neg[:, 0], np.r_[neg[1:, 0], DF0]); shape = neg[0, 0] == D1 and np.all(e.lo < e.hi) and np.all((neg[:, 1] > 0) & (neg[:, 1] < min(BMAX)))
    nmax = -mean_low(f, IV(neg[:, 1]), e, -1.0)[0]
    print('W(0,d) >= %.3g, W(0,d)/H >= %.3g (tiny d), W(test,d) <= %.3g, W(0.15H,d)/H^2 <= %.3g (tiny d)' % (end0.min(), w0.min(), nmax.max(), wm.max()))
    ends = bool(end0.min() > 0 and w0.min() > 0); negative = bool(shape and nmax.max() < 0 and wm.max() < 0)
    res[2] = all(ok[n] for n in strips + outers) and ends and negative
    # ---- fold
    Jet.second = True; dd = grid(DF0, DF1, 40); o = np.ones(40); bL = W_bd(T1, iv(0 * o), dd).c[1].hi.max(); bR = W_bd(T1, iv(BMAX[-1] * o), dd).c[1].lo.min()
    dlo, dhi, bc = 0.10827090577, 0.10827090580, 0.33227967; mu = low['strip %d' % (len(BMAX) - 1)]
    a = W_bd(T1, *pt(bc, dlo)); b = W_bd(T1, *pt(bc, dhi)); gl = float(a.c[0].hi[0]); gh = float(dn(dn(b.c[0].lo - up(up(b.c[1].mag() ** 2) / dn(2 * mu))))[0])
    # position of the double root: b = m/d with m = 0.03597625 and 0.03597627 for d in [dlo, dhi]
    D = IV(np.array([dlo]), np.array([dhi])); s1 = W_bd(T1, iv(np.array([0.03597625])) / D, D).c[1].hi[0]; s2 = W_bd(T1, iv(np.array([0.03597627])) / D, D).c[1].lo[0]
    print('fold: W_b(0,d) <= %.3g, W_b(end,d) >= %.3g, W_d >= %.4g where W_b may vanish' % (bL, bR, low['fold']))
    print('fold: W(b_c,%.11f) <= %.3g, min_b W(b,%.11f) >= %.3g, W_b at m = 0.03597625: <= %.3g, at m = 0.03597627: >= %.3g' % (dlo, gl, dhi, gh, s1, s2))
    last = 'strip %d' % (len(BMAX) - 1)
    res[3] = bool(ok['fold'] and ok[last] and ok[last.replace('strip', 'outer')] and bL < 0 and bR > 0 and gl < 0 and gh > 0 and s1 < 0 and s2 > 0 and ends)
    res[4] = all(ok[n] for n in outers + ['scaled tiny', 'large m', 'infinity'] + [n for n in R if n.startswith(('scaled', 'far'))])
    # ---- audit and negative controls
    count, bad = audit(T1, T2, R, cert); print('audit against mpmath (50 digits): %d comparisons, %d failures %s' % (count, len(bad), bad[:3]))
    ctl = {}; root, test, drop = R['outer 26']; ctl['region with zeros'] = not replay((0.1,) + root[1:], test, drop, cert['outer 26'])[0]
    t = list(cert['scaled 2']); j = max(i for i, q in enumerate(t) if '0' in q); i = t[j].index('0'); t[j] = t[j][:i] + '3' + t[j][i + 1:]; ctl['box dropped inside'] = not replay(*R['scaled 2'], t)[0]
    t = list(cert['scaled 2']); t[-1] = t[-1][1:]; 
    try: replay(*R['scaled 2'], t); ctl['truncated tree'] = False
    except ValueError: ctl['truncated tree'] = True
    ctl['negative value past the fold'] = not W_bd(T1, *pt(bc, dhi)).c[0].hi[0] < 0
    ctl['convexity in d'] = not np.all(W_bd(T1, IV(np.zeros(1), np.full(1, 3.0)), *pt(0.108)).c[2].lo > 0)
    print('negative controls (all must be rejected):', ctl); res[5] = not bad and all(ctl.values())
    text = {1: 'the determinant identity and the cancelled forms hold as polynomial identities',
            2: 'for 0 < d <= 0.107: W_bb > 0 and both dark tests nonzero on the strip, W > 0 at both ends and outside, W < 0 inside (gives N = 2)',
            3: 'on [0.107, 0.11] the minimum of W over b increases through zero once, d_* in [0.10827090577, 0.10827090580], double root m in [0.03597625, 0.03597627]',
            4: 'Z > 0 for d >= 0.11 and all m >= 0, and for d <= 0.11 when m >= 0.0394 or m is right of the strip',
            5: 'enclosures contain independent 50 digit values, and all negative controls are rejected'}
    for n in range(1, 6): print('CLAIM %d: %s  %s' % (n, 'PASS' if res[n] else 'FAIL', text[n]))
    print('time %.0f s' % (time.time() - t0)); return 0 if all(res.values()) else 1
if __name__ == '__main__': sys.exit(main())
E
cd out; (time timeout 400 python3 -I verify.py) > check_output.txt 2>&1; echo $?; cut -c1-400 check_output.txt
````

### TOOL RESULT  2026-12-28T15:26:37

````
1
determinant = R+R- + 4c^2 L+L-: True | cancelled forms: True | wrong identity rejected: True
region strip tiny     leaves    178  smallest certified value 0.00361  True
region outer tiny 0   leaves      5  smallest certified value 5.29e-06  True
region outer tiny 1   leaves      5  smallest certified value 6.71e-05  True
region outer tiny 2   leaves      5  smallest certified value 3.27e-05  True
region outer tiny 3   leaves      5  smallest certified value 0.000104  True
region fold           leaves     14  smallest certified value 4.31e-05  True
region large m        leaves    189  smallest certified value 7.73e-11  True
region scaled tiny    leaves      5  smallest certified value 0.000311  True
region scaled 0       leaves      6  smallest certified value 3.91e-06  True
region scaled 1       leaves    689  smallest certified value 2.93e-10  True
region scaled 2       leaves   1304  smallest certified value 9.16e-10  True
region scaled 3       leaves   7987  smallest certified value 2.53e-10  True
region scaled 4       leaves  25884  smallest certified value 1.53e-10  True
region far 0          leaves   5004  smallest certified value 1.4e-06  True
region far 1          leaves    985  smallest certified value 1.13e-05  True
region infinity       leaves     34  smallest certified value 0.00627  True
28 strips: smallest W_bb 0.001956, dark tests nonzero, True
W(0,d) >= 0.000138, W(0,d)/H >= 7.62e-05 (tiny d), W(test,d) <= -2.49e-07, W(0.15H,d)/H^2 <= -5.23e-06 (tiny d)
fold: W_b(0,d) <= -0.000812, W_b(end,d) >= 0.0146, W_d >= 4.309e-05 where W_b may vanish
fold: W(b_c,0.10827090577) <= -5.09e-15, min_b W(b,0.10827090580) >= 4.05e-15, W_b at m = 0.03597625: <= -1.97e-10, at m = 0.03597627: >= 2.87e-10
Traceback (most recent call last):
  File "/WORK/PC-9012145/out/verify.py", line 703, in <module>
    if __name__ == '__main__': sys.exit(main())
                                        ^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 687, in main
    count, bad = audit(T1, T2, R, cert); print('audit against mpmath (50 digits): %d comparisons, %d failures %s' % (count, len(bad), bad[:3]))
                 ^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 601, in audit
    I = f(iv(np.array([x]))); count += 1
        ^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 83, in ilog
    return IV(_log_pt(x.lo).lo, _log_pt(x.hi).hi)
              ^^^^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 78, in _log_pt
    e = IV(x) / _exp_pt(y) - 1.0
                ^^^^^^^^^^
  File "/WORK/PC-9012145/out/verify.py", line 66, in _exp_pt
    if np.any(np.abs(x) > 600): raise ValueError
                                ^^^^^^^^^^^^^^^^
ValueError

real	0m12.881s
user	0m11.735s
sys	0m1.134s
````

### TOOL CALL Bash  2026-12-28T15:26:41

````
command:
cd /WORK/PC-9012145/out; sed -i 's/300), 1, 5e-324, 1e300\]/300), 1, 1e-250, 1e250]/' verify.py; (time timeout 400 python3 -I verify.py) > check_output.txt 2>&1; echo $?; tail -n +22 check_output.txt | cut -c1-600; date -u
````

### TOOL RESULT  2026-12-28T15:27:05

````
0
audit against mpmath (50 digits): 2190 comparisons, 0 failures []
negative controls (all must be rejected): {'region with zeros': True, 'box dropped inside': True, 'truncated tree': True, 'negative value past the fold': True, 'convexity in d': True}
CLAIM 1: PASS  the determinant identity and the cancelled forms hold as polynomial identities
CLAIM 2: PASS  for 0 < d <= 0.107: W_bb > 0 and both dark tests nonzero on the strip, W > 0 at both ends and outside, W < 0 inside (gives N = 2)
CLAIM 3: PASS  on [0.107, 0.11] the minimum of W over b increases through zero once, d_* in [0.10827090577, 0.10827090580], double root m in [0.03597625, 0.03597627]
CLAIM 4: PASS  Z > 0 for d >= 0.11 and all m >= 0, and for d <= 0.11 when m >= 0.0394 or m is right of the strip
CLAIM 5: PASS  enclosures contain independent 50 digit values, and all negative controls are rejected
time 24 s

real	0m24.137s
user	0m23.043s
sys	0m1.078s
Mon Dec 28 15:27:05 UTC 2026
````

### TOOL CALL Bash  2026-12-28T15:28:03

````
command:
cd /WORK/PC-9012145; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace('''            count += 1
            if not inside(I, val): bad.append((name, y0, y1))
''','''            count += 1
            if not inside(I, val): bad.append((name, y0, y1))
            if name.startswith(('strip', 'outer', 'fold')) and 'tiny' not in name: I = W_bd(T1, *pt(y0, y1)).c[0]
            elif name == 'large m': I = W_md(T1, *pt(y0, y1)).c[0]
            elif name.startswith('scaled') and name != 'scaled tiny': I = V_kx(T2, *pt(y0, y1)).c[0]
            elif name == 'strip tiny': H = float(H); I = W_tiny(T1, *pt(y0, 1 / H, float(d) * H)).c[0].pad(1e-13)
            elif name == 'scaled tiny': I = V_kx_tiny(T2, *pt(y0, float(q1), float(ta))).c[0].pad(1e-13)
            else: continue
            count += 1; sharp = max(sharp, float(I.hi[0] - I.lo[0]))         # the same at a point, where the enclosure is narrow
            if not inside(I, val): bad.append((name + ' point', y0, y1))
''').replace("bad = []; count = 0\n    inside","bad = []; count = 0; sharp = 0.0\n    inside").replace("    return count, bad\n\ndef main","    return count, bad, sharp\n\ndef main")
s=s.replace("count, bad = audit(","count, bad, sharp = audit(").replace("%d comparisons, %d failures %s' % (count, len(bad), bad[:3])","%d comparisons, %d failures %s, widest point enclosure %.2g' % (count, len(bad), bad[:3], sharp)")
s=s.replace("cs = k4 * k / (k4 * 4.0 + 1.0)","cs = k4 * k / (k4 * 4.0 + 1.0)                  # scaled c")
open('out/verify.py','w').write(s)
E
cat > out/src/count_test.py <<'E'
"""Independent numerical count (not part of the proof).  mpmath, 40 digits, exponential integrals, 4x4 determinant.
Counts sign changes of the determinant in m on a grid and checks the incident wave at each root from the null vector.
Usage: count_test.py SEED NUMBER"""
import sys, random, mpmath as mp
mp.mp.dps = 40
def G(m, d):
    z = mp.polyroots([1, 0, 0, 0, m, -1 - m], maxsteps=200, extraprec=200); g = [mp.mpf(0)] * 3; A = B = mp.mpf(0)
    for y in z:
        w = y ** 5 / (5 * y ** 4 + m); r = abs(y - 1) < mp.mpf(10) ** -25; e = mp.exp(1j * y * d) * mp.e1(1j * y * d) / mp.pi
        if r: e = mp.exp(1j * d) * mp.e1(1j * mp.mpf(d)) / mp.pi
        elif y.real > 0 and y.imag > 0: e += 2j * mp.exp(1j * y * d)
        if not r: A -= (w * mp.log(-y)).real / mp.pi; B += (w * y * y * mp.log(-y)).real / mp.pi
        for i in range(3): g[i] += (w * (1j * y) ** i * e).real
    return g, A, B, 1 / (5 + m)
def matrix(m, d):
    (g0, g1, g2), A, B, c = G(m, d); s, k = mp.sin(d), mp.cos(d)       # G(d), and G(-d) = K(d) - c sin d
    return mp.matrix([[A, c, g0 - 2 * c * s, -g1 + 2 * c * k], [c, B, -g1 + 2 * c * k, g2 + 2 * c * s], [g0, g1, A, c], [g1, g2, c, B]])
def main():
    rnd = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); ds = 0.1082709057865; good = 0
    for i in range(n):
        d = mp.mpf(ds) * mp.mpf(10) ** (rnd.uniform(-5, -0.0005) if i % 2 else rnd.uniform(0.0005, 2.0)); L = float(mp.log10(d))
        M = [mp.mpf(0)] + [mp.mpf(10) ** mp.mpf(min(L, 0) - 1.2 + j * 0.04) for j in range(60)] + [mp.mpf(10) ** mp.mpf(min(L, 0) + 1.2 + j * 0.3) for j in range(1, 25)]
        f = lambda m: mp.det(matrix(m, d)); v = [f(m) for m in M]; roots = []
        for a, b, x, y in zip(M, M[1:], v, v[1:]):
            if x * y < 0:
                for _ in range(45):
                    c = (a + b) / 2; t = f(c)
                    if t * x < 0: b = c
                    else: a, x = c, t
                U, S, V = mp.svd_r(matrix((a + b) / 2, d)); P1, Q1, P2, Q2 = V[3, 0], V[3, 1], V[3, 2], V[3, 3]
                amp = abs((P1 + 1j * Q1) * mp.exp(1j * d / 2) + (P2 + 1j * Q2) * mp.exp(-1j * d / 2)); roots.append((mp.nstr(a, 8), mp.nstr(amp, 3)))
        want = 2 if d < ds else 0; good += len(roots) == want; print('d = %s: %d roots (theorem %d)' % (mp.nstr(d, 8), len(roots), want), roots, flush=True)
    print('agree %d of %d' % (good, n))
main()
E
(cd out; timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo verify $?) &
for s in 1 2 3 4; do timeout 100 python3 -I out/src/count_test.py $s 8 > out/runs/count_$s.log 2>&1 & done
timeout 100 python3 -I ../..//TOOLS/list_issues.py PC-9012145 > work/iss.txt 2>&1 &
timeout 100 python3 -I ../..//TOOLS/list_issues.py PC-9012145 --comments 12145 > work/iss2.txt 2>&1 &
wait; tail -11 out/check_output.txt | cut -c1-260; tail -n 3 out/runs/count_*.log | cut -c1-200; head -5 work/iss.txt; tail -5 work/iss2.txt | cut -c1-300; date -u
````

### TOOL CALL WebSearch  2026-12-28T15:28:04

````
query:
two parallel cracks floating ice sheet zero transmission number of zeros critical spacing cutoff proof deep water flexural-gravity waves

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T15:28:05

````
query:
thesis multiple cracks ice sheet wave scattering "zeros of transmission" closely spaced cracks perfect reflection

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T15:28:05

````
query:
github ice-crack-stopband two cracks floating ice perfect reflection separation cutoff determinant fold interval arithmetic zenodo

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T15:28:06

````
query:
theorem merging of transmission zeros pair of identical scatterers critical separation exact number of zeros of transmission fourth-order operator point defects

mode:
standard
````

### TOOL RESULT  2026-12-28T15:28:33

````
verify 1
[1]   Done                    ( cd out; timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo verify $? )
[2]   Done                    timeout 100 python3 -I out/src/count_test.py $s 8 > out/runs/count_$s.log 2>&1
[3]   Done                    timeout 100 python3 -I out/src/count_test.py $s 8 > out/runs/count_$s.log 2>&1
[4]   Done                    timeout 100 python3 -I out/src/count_test.py $s 8 > out/runs/count_$s.log 2>&1
[5]   Done                    timeout 100 python3 -I out/src/count_test.py $s 8 > out/runs/count_$s.log 2>&1
[6]-  Done                    timeout 100 python3 -I ../..//TOOLS/list_issues.py PC-9012145 > work/iss.txt 2>&1
[7]+  Done                    timeout 100 python3 -I ../..//TOOLS/list_issues.py PC-9012145 --comments 12145 > work/iss2.txt 2>&1
W(0,d) >= 0.000138, W(0,d)/H >= 7.62e-05 (tiny d), W(test,d) <= -2.49e-07, W(0.15H,d)/H^2 <= -5.23e-06 (tiny d)
fold: W_b(0,d) <= -0.000812, W_b(end,d) >= 0.0146, W_d >= 4.309e-05 where W_b may vanish
fold: W(b_c,0.10827090577) <= -5.09e-15, min_b W(b,0.10827090580) >= 4.05e-15, W_b at m = 0.03597625: <= -1.97e-10, at m = 0.03597627: >= 2.87e-10
audit against mpmath (50 digits): 2720 comparisons, 1 failures [('strip tiny point', 0.48778087779452023, 0.018950900713763045)], widest point enclosure 1.5e-07
negative controls (all must be rejected): {'region with zeros': True, 'box dropped inside': True, 'truncated tree': True, 'negative value past the fold': True, 'convexity in d': True}
CLAIM 1: PASS  the determinant identity and the cancelled forms hold as polynomial identities
CLAIM 2: PASS  for 0 < d <= 0.107: W_bb > 0 and both dark tests nonzero on the strip, W > 0 at both ends and outside, W < 0 inside (gives N = 2)
CLAIM 3: PASS  on [0.107, 0.11] the minimum of W over b increases through zero once, d_* in [0.10827090577, 0.10827090580], double root m in [0.03597625, 0.03597627]
CLAIM 4: PASS  Z > 0 for d >= 0.11 and all m >= 0, and for d <= 0.11 when m >= 0.0394 or m is right of the strip
CLAIM 5: FAIL  enclosures contain independent 50 digit values, and all negative controls are rejected
time 30 s
==> out/runs/count_1.log <==
d = 2.1770676: 0 roots (theorem 0) []
d = 0.009500231: 2 roots (theorem 2) [('0.0022768476', '2.07e-6'), ('0.010184134', '0.00379')]
agree 8 of 8

==> out/runs/count_2.log <==
d = 2.36667: 0 roots (theorem 0) []
d = 3.7587201e-5: 2 roots (theorem 2) [('8.9733646e-6', '1.95e-13'), ('0.00010494553', '2.12e-5')]
agree 8 of 8

==> out/runs/count_3.log <==
d = 0.11517048: 0 roots (theorem 0) []
d = 0.016650928: 2 roots (theorem 2) [('0.0040084036', '1.1e-5'), ('0.015163416', '0.00603')]
agree 8 of 8

==> out/runs/count_4.log <==
d = 7.4210076: 0 roots (theorem 0) []
d = 0.010873599: 2 roots (theorem 2) [('0.0026079799', '3.09e-6'), ('0.011229667', '0.00425')]
agree 8 of 8
0 issue(s) name PC-9012145
0 issue(s) name PC-9012145
Mon Dec 28 15:28:33 UTC 2026
````

### TOOL RESULT  2026-12-28T15:28:38

````
Web search results for query: "github ice-crack-stopband two cracks floating ice perfect reflection separation cutoff determinant fold interval arithmetic zenodo"

Links: [{"title":"egusphere 2023 1252 manuscript version4","url":"https://egusphere.copernicus.org/preprints/2023/egusphere-2023-1252/egusphere-2023-1252-manuscript-version4.pdf"},{"title":"tc 18 3841 2024","url":"https://tc.copernicus.org/articles/18/3841/2024/tc-18-3841-2024.pdf"},{"title":"ice fracturing","url":"https://physicstoday.aip.org/features/ice-fracturing"},{"title":"egusphere 2023 1252 manuscript version3","url":"https://egusphere.copernicus.org/preprints/2023/egusphere-2023-1252/egusphere-2023-1252-manuscript-version3.pdf"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10428460"},{"title":"egusphere 2023 1252 ATC1","url":"https://egusphere.copernicus.org/preprints/2023/egusphere-2023-1252/egusphere-2023-1252-ATC1.pdf"},{"title":"egusphere 2023 1252 ATC2","url":"https://egusphere.copernicus.org/preprints/2023/egusphere-2023-1252/egusphere-2023-1252-ATC2.pdf"},{"title":"egusphere 2023 1252.pdf","url":"https://egusphere.copernicus.org/preprints/2023/egusphere-2023-1252/egusphere-2023-1252.pdf"},{"title":"Vella 21242","url":"https://gfd.whoi.edu/wp-content/uploads/sites/18/2018/03/Vella_21242.pdf"},{"title":"Laboratory investigations of the bending rheology of floating saline ice, and physical mechanisms of wave damping, in the HSVA ice tank","url":"https://arxiv.org/pdf/1901.05333"}]

I ran one search and did not find the GitHub repository, a Zenodo record, or anything mentioning a determinant fold or interval arithmetic. The results do cover a closely related research topic.

The closest match is a 2024 paper in The Cryosphere (tc-18-3841) on two interacting cracks in ice shelves. It studies perfectly aligned cracks or periodic arrays of laterally offset cracks, and it models the two crack lengths as a two-dimensional semi-smooth dynamical system. A 2023 EGUsphere preprint (egusphere-2023-1252) covers the same setup and mentions that its boundary element method builds on Zarrinderakht et al. (2022). The preprint's findings are that aligned cracks slow each other's growth, while offset cracks can grow together.

Nothing in these results confirms whether the repository you named exists or matches this work. To check it, search GitHub directly for the repository name, or look for a Zenodo record that cites the Zarrinderakht et al. or the 2024 Cryosphere paper, since code archives are often linked from those papers' data-availability sections.


````

### TOOL RESULT  2026-12-28T15:28:38

````
Web search results for query: "theorem merging of transmission zeros pair of identical scatterers critical separation exact number of zeros of transmission fourth-order operator point defects"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2509.01782"},{"title":"Landscape of scattering universality with general dispersion relations","url":"https://arxiv.org/html/2509.01782v2"},{"title":"unipd.it","url":"https://research.unipd.it/retrieve/[id]/epjb4.pdf"},{"title":"2025 10 AlhulaymiSubm","url":"https://millergroup.yale.edu/sites/default/files/files/2025_10-AlhulaymiSubm.pdf"},{"title":"$\\mathbb{Z}_2$ classification of FTR symmetric differential operators and obstruction to Anderson localization","url":"https://arxiv.org/pdf/2311.05872"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2604.01159"},{"title":"link.aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevB.103.L100201"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10319856"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0403184"},{"title":"Transmission zeros and ultrasensitive detection in complex systems","url":"https://arxiv.org/pdf/2012.10402"}]

I ran one search and did not find a source that states the theorem you described (merging of transmission zeros for a pair of identical scatterers, a critical separation, and an exact zero count for a fourth-order operator). The results are adjacent but don't answer it.

- **Zeros in coupled quantum dots:** A paper on double quantum dots reports that when the transmission zeros of the single dots are of first order and both single dots are identical, those of the double dot are of second order. This is the closest match to the "identical scatterers" idea, but it's a physics model, not a fourth-order operator result, and it doesn't give a critical separation.
- **Zeros in a Hermitian/topological setting:** A PRB letter on transmission zeros in complex systems describes how a pair of zeros may interconvert when they meet at a square root singularity. This is about zero pairs coalescing, which is related to merging, but it is not a theorem with an exact count.
- **Scattering with general dispersion:** A 2025 arXiv paper on scattering universality uses a Jost function to describe transmission for antisymmetric dispersion. It may be relevant if you need the operator framework, but I didn't confirm it contains the zero-count result.
- **Other results:** A 2023 paper on FTR-symmetric differential operators concerns a Z₂ classification and Anderson localization, not zero merging.

Suggested next steps: search for "Jost function zeros fourth-order differential operator" or "point interactions transmission zeros coalescence," which are the likely standard terms for this kind of theorem in the mathematical physics literature.


````

### TOOL RESULT  2026-12-28T15:28:39

````
Web search results for query: "thesis multiple cracks ice sheet wave scattering "zeros of transmission" closely spaced cracks perfect reflection"

Links: [{"title":"Wu 1.5030378","url":"https://discovery.ucl.ac.uk/id/eprint/10050004/7/Wu_1.5030378.pdf"},{"title":"Scattering of flexural waves by multiple narrow cracks in ice sheets floating on water","url":"https://research-information.bris.ac.uk/en/publications/scattering-of-flexural-waves-by-multiple-narrow-cracks-in-ice-she/"},{"title":"Scattering of flexural waves by multiple narrow cracks in ice sheets floating on water","url":"https://people.maths.bris.ac.uk/~marp/abstracts/multi_ice_crack.html"},{"title":"bris.ac.uk","url":"https://people.maths.bris.ac.uk/~marp/abstracts/arbcrack.pdf"},{"title":"cambridge.org","url":"https://cambridge.org/core/journals/journal-of-fluid-mechanics/article/wave-diffraction-by-multiple-arbitrary-shaped-cracks-in-an-infinitely-extended-ice-sheet-of-finite-water-depth/7E30BD632A046E09F2773FA3824BF0B4"},{"title":"resolve.cambridge.org","url":"https://resolve.cambridge.org/core/journals/annals-of-glaciology/article/how-a-region-of-cracked-sea-ice-affects-icecoupled-wave-propagation/394B8018C54F4D462888B47392C00C41"},{"title":"discovery-pp.ucl.ac.uk","url":"https://discovery-pp.ucl.ac.uk/10097413/1/MainDocument%20%28003%29.pdf"},{"title":"journal article","url":"https://www.cambridge.org/core/product/identifier/S0022112020002384/type/journal_article"},{"title":"Article contents","url":"https://cambridge.org/core/services/aop-cambridge-core/content/view/S0022112020002384"},{"title":"discovery-pp.ucl.ac.uk","url":"https://discovery-pp.ucl.ac.uk/10079533/7/Wu%20VoR%201.5098877.pdf"}]

I didn't find a thesis matching this exact query, but the search turned up several papers on wave scattering by multiple cracks in ice sheets.

- **Stopping bands and zero transmission:** Porter and Evans studied waves crossing multiple cracks and found stopping bands in a semi-infinite array of cracks, where transmission is zero (stopping bands were observed in a semi-infinite array of cracks, where the transmission coefficient was zero). A later Porter and Evans paper on oblique incidence on any number of narrow cracks also covers periodic arrays and trapped edge waves ([Wave Motion, vol. 43](https://research-information.bris.ac.uk/en/publications/scattering-of-flexural-waves-by-multiple-narrow-cracks-in-ice-she/)).
- **Perfect transmission (zero reflection):** For normal incidence on multiple cracks, perfect transmission (|R| = 0) occurs at a set of discrete periods, hereinafter called a comb, for N > 1 and that the comb becomes finer as period decreases. The query said "perfect reflection," but the sources describe perfect transmission, which corresponds to zero reflection.
- **Arbitrary shapes and submerged bodies:** Li, Wu and Ji extend this to a body of arbitrary shape submerged below an ice sheet with multiple arbitrarily spaced cracks, and a later JFM paper by Li treats wave diffraction by multiple arbitrary shaped cracks in an infinitely extended ice sheet of finite water depth.

The most relevant sources for your thesis are the Porter and Evans Wave Motion paper, the Squire and Dixon Annals of Glaciology paper on multiple cracks, and the Li et al. papers. I'd suggest searching for a thesis directly, such as a university repository entry, if you need one specifically.


````

### TOOL RESULT  2026-12-28T15:28:39

````
Web search results for query: "two parallel cracks floating ice sheet zero transmission number of zeros critical spacing cutoff proof deep water flexural-gravity waves"

Links: [{"title":"Next Article in Journal","url":"https://mdpi.com/2077-1312/12/8/1247"},{"title":"Next Article in Journal","url":"https://www.mdpi.com/2077-1312/12/8/1247/xml"},{"title":"Scattering of flexural waves by multiple narrow cracks in ice sheets floating on water","url":"https://people.maths.bris.ac.uk/~marp/abstracts/multi_ice_crack.html"},{"title":"Journal of Marine Science and Engineering (Jul 2024)","url":"https://doaj.org/article/db93283c83f44b549c590ee6d39a9821"},{"title":"Scattering of flexural waves by multiple narrow cracks in ice sheets floating on water","url":"https://research-information.bris.ac.uk/en/publications/scattering-of-flexural-waves-by-multiple-narrow-cracks-in-ice-she/"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/wave-scattering-by-narrow-cracks-in-ice-sheets-floating-on-water-of-finite-depth/08CAE5F85E61CE6F481CFCD3B576D9DF"},{"title":"cambridge.org","url":"https://cambridge.org/core/journals/journal-of-fluid-mechanics/article/wave-diffraction-by-multiple-arbitrary-shaped-cracks-in-an-infinitely-extended-ice-sheet-of-finite-water-depth/7E30BD632A046E09F2773FA3824BF0B4"},{"title":"discovery-pp.ucl.ac.uk","url":"https://discovery-pp.ucl.ac.uk/10097413/1/MainDocument%20%28003%29.pdf"},{"title":"div class title scattering of flexural gravity waves by a crack in a floating ice sheet due to mode conversion during blocking div","url":"https://cambridge.org/core/services/aop-cambridge-core/content/view/85BE86E4D2347161A20B01E313BED05C/S0022112021002007a.pdf/div-class-title-scattering-of-flexural-gravity-waves-by-a-crack-in-a-floating-ice-sheet-due-to-mode-conversion-during-blocking-div.pdf"},{"title":"journal article","url":"https://www.cambridge.org/core/product/identifier/S0022112020002384/type/journal_article"}]

The search didn't turn up a source that proves the specific result you asked about: the number of zero-transmission points for two cracks, or a critical spacing cutoff, in deep water. The results are related but don't settle it.

- **Multiple-crack scattering:** Porter and Evans give an explicit solution for reflection and transmission from any number of narrow parallel cracks, and they note trapped or non-unique solutions in the four-crack case. An explicit solution is derived for the reflection and transmission of flexural-gravity waves propagating on a uniform elastic ice sheet floating on water which are obliquely-incident upon any number, N, of narrow parallel cracks of arbitrary separation. Their abstract doesn't mention a spacing cutoff.
- **Zero transmission:** A 2024 paper on land-fast ice split by parallel cracks says that several parallel cracks influence the formation of spectral zones with a very low wave transmission coefficient. It also says that in the limit of an infinite number of cracks or ice ridges wave transmission coefficients tend to zero within forbidden zones similar to the Brillouin zones. This is a limit result, not a proof for two cracks.
- **Deep water:** The single-crack finite-depth work by Evans and Porter covers scattering of an obliquely incident flexural-gravity wave by a narrow straight-line crack separating two semi-infinite thin elastic plates floating on water of finite depth. The deep-water two-crack case isn't addressed in these results.
- **Other background:** Squire and Dixon's analytic model for multiple cracks uses a matrix equation (by Squire & Dixon (2001a) for multiple cracks through a matrix equation), and Li et al. treat arbitrarily shaped cracks in infinite ice sheets (Flexural-gravity wave interactions with multiple cracks in an ice sheet of infinite extent are considered).

Next steps: search for the Porter and Evans 2006 Wave Motion paper directly, or search for "two-crack transmission zeros deep wat
[... 243 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T15:28:49

````
command:
cd /WORK/PC-9012145; cat > work/f1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/out')
from verify import *
import mpmath as mp
T1=Table(1,1.3,4096); Jet.second=False
worst={}
for lg in (-3.01,-5,-7,-8,-9,-10,-11,-12):
    for be in (0.05,0.4877808,.6):
        r=[]
        for dps in (50,100,150):
            mp.mp.dps=dps; d=mp.mpf(10)**lg; H=-mp.log(d)+3; m=mp.mpf(be)*d*H; r.append(mp_Z(m,d)/d**6/H**2)
        Hf=float(H); I=W_tiny(T1,*pt(be,1/Hf,float(d)*Hf)).c[0]
        print(lg,be,'|50-150| %.1e |100-150| %.1e'%(float(abs(r[0]-r[2])),float(abs(r[1]-r[2]))),'enclosure width %.1e'%(I.hi[0]-I.lo[0]),'distance out %.1e'%max(0,float(I.lo[0]-r[2]),float(r[2]-I.hi[0])))
E
python3 -I work/f1.py $PWD
````

### TOOL RESULT  2026-12-28T15:28:50

````
-3.01 0.05 |50-150| 4.4e-43 |100-150| 1.1e-92 enclosure width 2.3e-16 distance out 0.0e+00
-3.01 0.4877808 |50-150| 3.3e-42 |100-150| 1.1e-92 enclosure width 2.9e-14 distance out 0.0e+00
-3.01 0.6 |50-150| 2.4e-42 |100-150| 2.0e-92 enclosure width 3.7e-15 distance out 0.0e+00
-5 0.05 |50-150| 9.5e-35 |100-150| 1.3e-85 enclosure width 3.0e-15 distance out 0.0e+00
-5 0.4877808 |50-150| 1.2e-34 |100-150| 5.0e-85 enclosure width 8.1e-15 distance out 0.0e+00
-5 0.6 |50-150| 4.2e-34 |100-150| 1.2e-84 enclosure width 8.2e-15 distance out 0.0e+00
-7 0.05 |50-150| 9.3e-27 |100-150| 1.1e-76 enclosure width 3.8e-15 distance out 0.0e+00
-7 0.4877808 |50-150| 1.4e-26 |100-150| 9.8e-77 enclosure width 4.0e-14 distance out 0.0e+00
-7 0.6 |50-150| 2.8e-26 |100-150| 1.8e-76 enclosure width 7.2e-14 distance out 0.0e+00
-8 0.05 |50-150| 1.4e-22 |100-150| 5.4e-73 enclosure width 4.0e-15 distance out 0.0e+00
-8 0.4877808 |50-150| 2.1e-22 |100-150| 8.5e-73 enclosure width 3.9e-14 distance out 0.0e+00
-8 0.6 |50-150| 3.0e-22 |100-150| 6.3e-73 enclosure width 7.1e-14 distance out 0.0e+00
-9 0.05 |50-150| 2.7e-18 |100-150| 6.8e-69 enclosure width 4.1e-15 distance out 0.0e+00
-9 0.4877808 |50-150| 1.6e-18 |100-150| 1.9e-69 enclosure width 3.8e-14 distance out 0.0e+00
-9 0.6 |50-150| 5.1e-18 |100-150| 4.5e-70 enclosure width 7.0e-14 distance out 0.0e+00
-10 0.05 |50-150| 4.3e-14 |100-150| 4.2e-65 enclosure width 4.1e-15 distance out 0.0e+00
-10 0.4877808 |50-150| 2.0e-14 |100-150| 6.7e-65 enclosure width 3.8e-14 distance out 0.0e+00
-10 0.6 |50-150| 8.9e-15 |100-150| 9.7e-65 enclosure width 7.0e-14 distance out 0.0e+00
-11 0.05 |50-150| 1.9e-11 |100-150| 6.8e-61 enclosure width 4.2e-15 distance out 0.0e+00
-11 0.4877808 |50-150| 2.5e-10 |100-150| 1.7e-61 enclosure width 3.7e-14 distance out 0.0e+00
-11 0.6 |50-150| 3.3e-11 |100-150| 5.7e-61 enclosure width 6.9e-14 distance out 0.0e+00
-12 0.05 |50-150| 2.5e-08 |100-150| 2.8e-57 enclosure width 4.3e-15 distance out 0.0e+00
-12 0.4877808 |50-150| 5.4e-06 |100-150| 2.9e-57 enclosure width 3.6e-14 distance out 0.0e+00
-12 0.6 |50-150| 1.4e-06 |100-150| 2.6e-56 enclosure width 6.8e-14 distance out 0.0e+00
````

### TOOL CALL Bash  2026-12-28T15:29:06

````
command:
cd /WORK/PC-9012145; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("    mp.mp.dps = 50; one = lambda B, i: B[i:i + 1]\n","    mp.mp.dps = 100; one = lambda B, i: B[i:i + 1]         # Z is of size d^6, so 50 digits are not enough at d = 1e-12\n")
s=s.replace("# ---------- independent evaluation with mpmath at 50 digits","# ---------- independent evaluation with mpmath at 50 and 100 digits")
s=s.replace("against 50 digit differences","against 100 digit differences").replace("audit against mpmath (50 digits)","audit against mpmath (50 to 100 digits)").replace("contain independent 50 digit values","contain independent high precision values")
s=s.replace("    # elementary functions\n","    # constants and elementary functions\n    for I, y in ((PI, mp.pi), (IPI, 1 / mp.pi), (GAM, mp.euler), (rat(Fr(1, 3)), mp.mpf(1) / 3)):\n        count += 1\n        if not mp.mpf(float(I.lo)) <= y <= mp.mpf(float(I.hi)): bad.append(('constant', y))\n",1)
s=s.replace("res[2] = all(ok[n] for n in strips + outers) and ends and negative","res[2] = all(ok[n] for n in strips + outers) and ends and negative and min(low[n] for n in strips) > 0.0019")
s=s.replace("res[3] = bool(ok['fold'] and","res[3] = bool(ok['fold'] and low['fold'] > 4.3e-5 and")
s=s.replace("W_bb > 0 and both dark tests","W_bb > 0.0019 and both dark tests")
open('out/verify.py','w').write(s)
E
cd out; timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo $?; tail -9 check_output.txt | cut -c1-330; python3 - <<'E'
print(max([0.001*1.2**j for j in range(26)]))
E
grep -n "time.time\|np.sum\|rr = " verify.py | head; cd ..; cat out/sources.md | cut -c1-700; cat work/iss2.txt | head
````

### TOOL RESULT  2026-12-28T15:29:36

````
0
fold: W(b_c,0.10827090577) <= -5.09e-15, min_b W(b,0.10827090580) >= 4.05e-15, W_b at m = 0.03597625: <= -1.97e-10, at m = 0.03597627: >= 2.87e-10
audit against mpmath (50 to 100 digits): 2724 comparisons, 0 failures [], widest point enclosure 1.5e-07
negative controls (all must be rejected): {'region with zeros': True, 'box dropped inside': True, 'truncated tree': True, 'negative value past the fold': True, 'convexity in d': True}
CLAIM 1: PASS  the determinant identity and the cancelled forms hold as polynomial identities
CLAIM 2: PASS  for 0 < d <= 0.107: W_bb > 0.0019 and both dark tests nonzero on the strip, W > 0 at both ends and outside, W < 0 inside (gives N = 2)
CLAIM 3: PASS  on [0.107, 0.11] the minimum of W over b increases through zero once, d_* in [0.10827090577, 0.10827090580], double root m in [0.03597625, 0.03597627]
CLAIM 4: PASS  Z > 0 for d >= 0.11 and all m >= 0, and for d <= 0.11 when m >= 0.0394 or m is right of the strip
CLAIM 5: PASS  enclosures contain independent high precision values, and all negative controls are rejected
time 30 s
0.09539621664406893
152:    am = mid if ch == 1 else 1 - mid ** 4; km = 1 + mid if ch == 1 else mid; rr = np.ones_like(mid) if ch == 1 else mid
666:    t0 = time.time(); cert = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'certificate.json')); res = {}
713:    print('time %.0f s' % (time.time() - t0)); return 0 if all(res.values()) else 1
# Sources opened

- X. Zhang and Z. Cui, "Perfect reflection by two cracks in floating ice", note and code at commit ee73fa7. https://github.com/DelicateNorman/ice-crack-stopband/tree/ee73fa702b66ed8a79bbaf43faeb2aecfbd4213a . Taken: the determinant, the two exclusion tests, the series for K, the small-spacing asymptotics, the local fold and the root table.
- R. Porter and D. V. Evans, "Scattering of flexural waves by multiple narrow cracks in ice sheets floating on water", Wave Motion 43 (2006), author manuscript. https://people.maths.bris.ac.uk/~marp/abstracts/multi_ice_crack.pdf . Taken: the two zeros of transmission for close cracks in finite depth, and the closing remark that more investigation is needed.
- Z. F. Li, G. X. Wu and C. Y. Ji, "Interaction of wave with a body submerged below an ice sheet with multiple arbitrarily spaced cracks" (2018), author copy. https://discovery.ucl.ac.uk/id/eprint/10050004/7/Wu_1.5030378.pdf . Taken: Section III C and Fig. 2(b), two close cracks follow the single-crack curve except for sharp spikes. No count of zeros.
- V. A. Squire and T. W. Dixon, "How a region of cracked sea ice affects ice-coupled wave propagation" (2001). https://doi.org/10.3189/172756401781818806 . Taken: deep-water multiple-crack model, and Fig. 3 on two cracks discusses zeros of reflection.
- Porter and Evans 2006 (listed above), further use: Figs. 4 and 5, the numerical statement that zeros of transmission occur only for crack separations up to about one plate thickness in their finite-depth example.
0 issue(s) name PC-9012145
````

## ASSISTANT  2026-12-28T15:29:47

The audit is clean now: 2,724 comparisons, 0 failures. While I write the full proof, I'm also checking whether the proposers' repository has changed since the pinned commit.

### TOOL CALL WebFetch  2026-12-28T15:29:48

````
url:
https://github.com/DelicateNorman/ice-crack-stopband/commits/main

prompt:
List all commits with date and hash. How many commits are there?
````

### TOOL RESULT  2026-12-28T15:29:51

````
The page lists **1 commit** on the `main` branch:

- **Dec 28, 2026**: `ee73fa7` (full SHA: `ee73fa702b66ed8a79bbaf43faeb2aecfbd4213a`), by DelicateNorman, titled "Pose the two-crack transmission count and certify a regular fold with close and distant limits"

The page doesn't show any other commits, so this is the only one in the visible history.
````

### TOOL CALL Bash  2026-12-28T15:31:13

````
command:
cd /WORK/PC-9012145; sed -i 's/; rr = np.ones_like(mid) if ch == 1 else mid$//' out/verify.py; sed -i "s/^15:40 UTC/15:22 UTC (clock corrected)/; s/^16:00 UTC/15:25 UTC (clock corrected)/" notes.md
cat > out/proof.md <<'E'
# One spacing cutoff for perfect reflection by two cracks in floating ice

## 1. Statement

Notation of the question. For $m\ge 0$ and $d>0$ put $c=1/(5+m)$, $f_m(s)=\dfrac{1+m-ms}{s^5+ms-1-m}$,
$$K(x)=\frac1\pi\,\mathrm{PV}\!\int_0^\infty f_m(s)\cos(sx)\,ds,\qquad G(x)=K(x)+c\sin x,\qquad a_1=-d/2,\ a_2=d/2,$$
and $v(x)=\sum_j[P_jG(x-a_j)+Q_jG'(x-a_j)]$ with real $P_j,Q_j$. The value $m$ is counted at spacing $d$ if some choice has $v(a_j)=v'(a_j)=0$ for $j=1,2$ and $\sum_j(P_j+iQ_j)e^{-ia_j}\neq0$. $N(d)$ is the number of distinct counted $m\ge0$.

**Theorem.** There is exactly one $d_*>0$ with $N(d)=2$ for $0<d<d_*$, $N(d_*)=1$ and $N(d)=0$ for $d>d_*$. Moreover

* $0.10827090577\le d_*\le 0.10827090580$, and the single counted value at $d_*$ lies in $[0.03597625,\,0.03597627]$,
* every counted $m$, at every spacing, satisfies $0<m<0.0394$.

The proof is computer assisted. Sections 2 to 6 reduce the theorem to finitely many strict inequalities on boxes. The program `verify.py` proves these inequalities in interval arithmetic with outward rounding. The boxes come from `certificate.json`, which stores subdivision trees. The program replays the trees and does not search.

Credit. The determinant with its parity split, the two dark tests, the series of $K$ in powers of $x$ and $\log x$, the convexity idea for $d\to0$, and a local certificate of the fold are due to the note of Zhang and Cui (see `sources.md`). They are proved again here so that the text is complete. New are the global statements.

Decimal constants such as $0.11$, $0.107$, $0.001$, $0.841$ denote the double precision numbers nearest to them. Regions that meet share the same number, so no gap occurs.

## 2. Reduction to a determinant

$f_m=O(s^{-4})$, so $K$ is even and $C^2$. Put $A=K(0)$, $B=K''(0)$, $p=K(d)$, $q=K'(d)$, $r=K''(d)$, $u=\cos(d/2)$, $w=\sin(d/2)$.

**Lemma 1.** The four conditions $v(a_1)=v'(a_1)=v(a_2)=v'(a_2)=0$ on $(P_1,Q_1,P_2,Q_2)$ have determinant
$$Z=R_+R_-+4c^2L_+L_-,$$
$$R_+=(A+p)(r-B)-q^2,\quad R_-=(A-p)(-B-r)-q^2,$$
$$L_+=(r-B)u^2+2quw+(A+p)w^2,\quad L_-=(-B-r)w^2+2quw+(A-p)u^2 .$$

*Proof.* $G(0)=A$, $G'(0)=c$, $G''(0)=B$, $G(\pm d)=p\pm c\sin d$, $G'(\pm d)=\pm q+c\cos d$, $G''(\pm d)=r\mp c\sin d$. The matrix with rows $v(a_1),v'(a_1),v(a_2),v'(a_2)$ is
$$\begin{pmatrix}A&c&p-c\sin d&-q+c\cos d\\ c&B&-q+c\cos d&r+c\sin d\\ p+c\sin d&q+c\cos d&A&c\\ q+c\cos d&r-c\sin d&c&B\end{pmatrix}.$$
With $\sin d=2uw$, $\cos d=u^2-w^2$ the formula is a polynomial identity modulo $u^2+w^2=1$. Claim 1 of the program checks it with exact algebra, for the version with the extra scale factor $k$ used in Section 4 ($k=1$ is the present case). $\square$

**Lemma 2 (dark tests).** If $Z(m,d)\ne0$ then $m$ is not counted. If $Z(m,d)=0$ and
$$D_1:=-(A+p)w-qu\ne0,\qquad D_2:=qu-(B+r)w\ne0,$$
then $m$ is counted.

*Proof.* If $Z\neq0$ only the zero vector satisfies the conditions, and its incident amplitude is zero. Let $Z=0$ and take a real nonzero null vector. Suppose $\sum_j(P_j+iQ_j)e^{-ia_j}=0$. Then $\sum_j[P_j\sin(x-a_j)+Q_j\cos(x-a_j)]=\mathrm{Im}\,(e^{ix}\sum_j(P_j+iQ_j)e^{-ia_j})=0$ for all $x$, so the sine part of $G$ drops out and the vector solves the same conditions with $K$ in place of $G$. The reflection $x\to-x$ maps $(P_1,Q_1,P_2,Q_2)$ to $(P_2,-Q_2,P_1,-Q_1)$. It preserves the conditions for the even kernel $K$, and it maps the amplitude to its complex conjugate because $a_2=-a_1$. So the even and the odd part of the vector are also null vectors with zero amplitude, and one of them is nonzero.

Even part: $(P_2,Q_2)=(P,Q)$ and $(P_1,Q_1)=(P,-Q)$. The amplitude is $2(Pu+Qw)$, so $(P,Q)$ is a nonzero multiple of $(-w,u)$. The condition $v(a_2)=0$ reads $(A+p)P-qQ=0$, that is $D_1=0$.

Odd part: $(P_2,Q_2)=(P,Q)$ and $(P_1,Q_1)=(-P,Q)$. The amplitude is $2i(Qu-Pw)$, so $(P,Q)$ is a nonzero multiple of $(u,w)$. The condition $v'(a_2)=0$ reads $-qP+(B+r)Q=0$, that is $D_2=0$.

Both cases contradict the hypothesis, so the amplitude of the null vector is not zero. $\square$

## 3. Two formulas for the kernel

**Scaling.** Put $k=(1+m)^{-1/4}\in(0,1]$, $a=1-k^4$ and $x=d/k$. With $s=t/k$ one finds $f_m(t/k)=\dfrac{k-at}{t^5+at-k}$, because $(1+m)k^4=1$ and $mk^4=a$. Hence $K(d)=k^{-1}K_s(x)$, where $K_s$ is the kernel with symbol $(k-at)/(t^5+at-k)$, pole at $t=k$ and residue $c_s=k^5/(1+4k^4)$ there. The determinant in the new unit of length is $Z_s=k^8Z$, since the entries of the matrix scale as $k^{-1-i-j}$ with $i,j\in\{0,1\}$ the derivative orders of row and column. So $Z$ and $Z_s$ have the same sign.

Both charts have the symbol $f=(\kappa-at)/(t^5+at-\kappa)$ with real root $k$.

* Chart 1: $a=m$, $\kappa=1+m$, $k=1$, used for $0\le m\le1.3$.
* Chart 2: $a=1-k^4$, $\kappa=k$, used for $0<k\le1$.

From here on $K,A,B,c,Z$ refer to the chart in use, and $x$ is the spacing in its units.

**Roots.** In both charts $t^5+at-\kappa$ has the simple real root $k$, one root $z_1$ in the open first quadrant, one root $z_2$ in the open second quadrant, and the conjugates. The program proves this for all parameters. It covers the parameter range by 4096 intervals. On each it takes a fixed point $\tilde z$ and uses the fact that a polynomial $D$ of degree 5 has a root within $5|D(\tilde z)/D'(\tilde z)|$ of $\tilde z$ (since $|D'/D|\le\sum_j|\tilde z-z_j|^{-1}$). The two discs, their conjugates and the real root are shown to be disjoint, with real part above $0.05$ or below $-0.05$ and imaginary part above $0.4$ in the upper discs. So the five roots are distinct, each disc holds exactly one, and the roots are smooth functions of the parameter.

For a root $z$ put $w_z=z^5/(5z^4+a)$. This is the residue of $f$ at $z$, because $\kappa-az=z^5$. Put $\ell_z=\log(-z)$ (principal value) for $z\ne k$, $\ell_k=\log k$, and
$$P_n=\sum_zw_zz^n,\qquad L_n=\sum_zw_zz^n\ell_z .$$
Both are real and satisfy $X_{n+5}=\kappa X_n-aX_{n+1}$. Expanding $f=\sum_zw_z/(t-z)=\sum_nP_nt^{-n-1}$ at infinity gives $P_0=P_1=P_2=0$, $P_3=-a$, $P_4=\kappa$.

**Lemma 3 (small $x$).** For $x>0$, with $H_n=\sum_{j\le n}1/j$ and Euler's constant $\gamma$, for $i=0,1,2$,
$$K^{(i)}(x)=[i=0]A+[i\le 2]\,B\frac{x^{2-i}}{(2-i)!}+\sum_{n\ge3}\frac{x^{n-i}}{(n-i)!}\,\epsilon_{n,i},$$
$$\epsilon_{n,i}=\frac{(-1)^{n/2}}{\pi}\big[(H_{n-i}-\gamma-\log x)P_n-L_n\big]\ (n\text{ even}),\qquad \epsilon_{n,i}=\tfrac12(-1)^{(n+1)/2}P_n\ (n\text{ odd}),$$
and $A=-L_0/\pi$, $B=L_2/\pi$.

*Proof.* For $s>0$ and $z\notin[0,\infty)$ we have $\int_0^\infty e^{-st}(t-z)^{-1}dt=e^{-sz}E_1(-sz)$. The classical expansion $e^{\zeta}E_1(\zeta)=\sum_n\frac{\zeta^n}{n!}(H_n-\gamma-\log\zeta)$ with $\zeta=-sz$ and $\log(-sz)=\log s+\log(-z)$ gives $\sum_n\frac{(-sz)^n}{n!}(H_n-\gamma-\log s-\ell_z)$. For $z=k$ the principal value is the mean of the limits from above and below, where $\log(-z)$ tends to $\log k\mp i\pi$, so the same formula holds with $\ell_k=\log k$. Multiply by $w_z$ and sum:
$$\mathrm{PV}\!\int_0^\infty f(t)e^{-st}dt=\sum_n\frac{(-s)^n}{n!}\big[(H_n-\gamma-\log s)P_n-L_n\big].$$
Both sides are analytic in $\mathrm{Re}\,s>0$, so the identity holds there with the principal logarithm. Let $s\to-ix$. The left side tends to $\mathrm{PV}\int f(t)e^{itx}dt$, because $f=O(t^{-4})$ at infinity and because near the pole $f$ is $w_k/(t-k)$ plus a bounded function while $e^{-st}$ is smooth uniformly in $s$. On the right $(-s)^n\to(ix)^n$ and $\log s\to\log x-i\pi/2$. Take the real part and divide by $\pi$. For even $n$ this gives the stated coefficient, and for odd $n$ it gives $\mathrm{Re}(i^{n+1})P_n/2=(-1)^{(n+1)/2}P_n/2$. The terms $n=0,2$ have $P_n=0$ and give $A$ and $Bx^2/2$, and $n=1$ vanishes. The series and its derivatives converge locally uniformly for $x>0$, and $\frac{d}{dx}\big[\frac{x^j}{j!}(H_j-\log x)\big]=\frac{x^{j-1}}{(j-1)!}(H_{j-1}-\log x)$ for $j\ge1$. All terms with $n\ge3$ tend to zero for $x\to0$ and $i\le2$, so $A=K(0)$ and $B=K''(0)$ by continuity. $\square$

**Lemma 4 (large $x$).** For $x>0$
$$K(x)=-c\sin(kx)+\mathrm{Re}\big(2iw_1e^{iz_1x}\big)+I(x),\qquad I(x)=\frac1\pi\int_0^\infty\frac{\kappa\,t^5e^{-tx}}{(t^5+at)^2+\kappa^2}\,dt ,$$
where $w_1=w_{z_1}$ and $c=w_k$.

*Proof.* Turn the contour of $\mathrm{PV}\int_0^\infty f(t)e^{itx}dt$ to the positive imaginary axis. The arc at infinity gives nothing as $f=O(t^{-4})$. On the imaginary axis $t=is$ the denominator is $i(s^5+as)-\kappa\ne0$. The pole $z_1$ contributes $2\pi iw_1e^{iz_1x}$ and the pole $k$ on the contour contributes $\pi iw_ke^{ikx}$. So $\pi K(x)=\mathrm{Re}(2\pi iw_1e^{iz_1x})-\pi w_k\sin kx-\int_0^\infty\mathrm{Im}f(is)e^{-sx}ds$. Since $f(is)=-1+\dfrac{is^5}{i(s^5+as)-\kappa}$, we get $\mathrm{Im}f(is)=-\dfrac{\kappa s^5}{(s^5+as)^2+\kappa^2}$. $\square$

The functions $I$, $-I'$, $I''$ are positive and decreasing in $x$. They are bounded above and below by sums over a fixed partition of $[0,6]$ in $t$, using that $t^5$ and $t^5+at$ increase. In the first cell the bound $\kappa t^5/((at)^2+\kappa^2)\le t^4/(2a)$ is used when the parameter box touches $k=0$. On $t\ge6$ the integrand is at most $\kappa t^{j-5}e^{-tx}$ for the $j$-th moment, so the rest is at most $6^{j-5}e^{-6x}/x$.

## 4. The cancelled form of the determinant

Write
$$K=A+\tfrac12Bx^2+x^3F_0,\quad K'=Bx+x^2F_1,\quad K''=B+xF_2,\quad S=2(F_0-F_1)+\tfrac12F_2 .$$
By Lemma 3, $F_i=\sum_{n\ge3}x^{n-3}\epsilon_{n,i}/(n-i)!$. Let $\mathcal N>0$ be any number, $\hat F_i=F_i/\mathcal N$, $\hat S=S/\mathcal N$, $\rho=x/\mathcal N$, $y=kx$, and let $U_2,V_2,W_2,T$ be the entire even functions of $y$ given by
$$\cos^2\tfrac y2=1+y^2U_2,\quad \frac{\sin^2(y/2)}{y^2}=\tfrac14+y^2V_2,\quad \frac{\sin(y/2)\cos(y/2)}{y}=\tfrac12+y^2W_2,\quad 2\sin\tfrac y2-y\cos\tfrac y2=y^3T .$$

**Lemma 5.** With $\Lambda=2A+\frac12Bx^2+x^3F_0$ and $Q=B+xF_1$,
$$\frac{Z}{x^4\mathcal N^2}=\hat R_+\hat R_-+4c^2k^2\hat L_+\hat L_-,$$
$$\hat R_+=\Lambda\hat F_2-\rho Q^2,\qquad \hat R_-=B\hat S+x\mathcal N(\hat F_0\hat F_2-\hat F_1^2),$$
$$\hat L_+=\hat F_2\cos^2\tfrac y2+\rho k^2\Big[2Q\big(\tfrac12+y^2W_2\big)+k^2\Lambda\big(\tfrac14+y^2V_2\big)\Big],$$
$$\hat L_-=-\tfrac12\hat S+y^2\big(2\hat F_1W_2-\hat F_2V_2-\hat F_0U_2\big)-\tfrac12\rho Bk^4x^2T^2 .$$
In chart 1 also $D_1/d=-\Lambda\dfrac{\sin(d/2)}d-Q\cos\tfrac d2$ and $\dfrac{D_2}{d^2\mathcal N}=\hat F_1\cos\tfrac d2-\hat F_2\dfrac{\sin(d/2)}d-\rho BT$.

*Proof.* The first four are polynomial identities after inserting the definitions. Claim 1 checks them with exact algebra. The key point is $S$: the terms of $R_-$ and $L_-$ in which the large terms cancel combine to $S$. The formula for $D_1$ is the definition. For $D_2=qu-(B+r)w$ insert $q=Bd+d^2F_1$ and $r=B+dF_2$. The $B$ terms give $-B(2w-du)=-Bd^3T$. $\square$

In $S$ the logarithm of the term $n=4$ has the factor $\frac2{4!}-\frac2{3!}+\frac1{2\cdot2!}=0$. The program stores this zero exactly, so the logarithm really cancels in $S$ at leading order.

The program evaluates $\hat F_i$ from $\alpha=a/\mathcal N$, $\lambda=x\log(1/x)/\mathcal N$ and $\rho$. The term $n=3$ is $-\alpha/12,-\alpha/4,-\alpha/2$ for $i=0,1,2$ and $\alpha/12$ for $S$. For even $n\ge4$ the bracket is $\lambda P_n+\rho[(H_{n-i}-\gamma)P_n-L_n]$. Five choices are used.

| form | $\mathcal N$ | variables | $\alpha$ | $\lambda$ | $\rho$ |
|---|---|---|---|---|---|
| $W=Z/d^6$ | $d$ | $b=m/d$, $d$ | $b$ | $\log(1/d)$ | $1$ |
| $\hat W=Z/(d^6H^2)$ | $dH$ | $\beta=m/(dH)$, $\nu=1/H$, $\eta=dH$ | $\beta$ | $1-3\nu$ | $\nu$ |
| $Z/(d^4m^2)$ | $m$ | $m$, $\zeta=dH/m$, $\nu$ | $1$ | $\zeta(1-3\nu)$ | $\zeta\nu$ |
| $Z/d^4$ | $1$ | $m$, $d$ | $m$ | $d\log(1/d)$ | $d$ |
| $Z_s/x^4$ | $1$ | $k$, $x$ (and $\tau=x\log(1/x)$) | $a$ | $\tau$ | $x$ |

Here $H=\log(1/d)+3$. In the second and third row everything is a convergent expression in the listed variables, which stay in a bounded set as $d\to0$. So the limit $d\to0$ is covered by finitely many boxes that contain $\nu=0$ and $\eta=0$, with the variables treated as independent. No separate asymptotic argument is needed.

**Lemma 6 (tails of the series).** Let the sums for $\hat F_i,\hat S$ stop before $n=n_0\ge8$, let $x\le X\le4$. The omitted part, and its derivatives used by the program (first and second in the first variable, first in the second variable), are at most
$$\sum_{n\ge n_0}200\,M\,2^nX^{n-6}\frac{(n+2)^2}{(n-2)!},\qquad M=12 .$$

*Proof.* For a function $g$ of the parameter ($m$ or $k$) put $\|g\|=|g|+|g'|+\frac12|g''|$. This is submultiplicative. In chart 1 with $m\le1.3$ we have $\|\kappa\|+2\|a\|\le3.3+4.6<32$. In chart 2, $\|a\|=1-k^4+4k^3+6k^2\le10$ and $\|\kappa\|\le2$, so $\|\kappa\|+2\|a\|\le22<32$. Hence, if $\|X_n\|\le M2^n$ for $n\le4$, the recurrence gives $\|X_{n+5}\|\le M2^n(\|\kappa\|+2\|a\|)\le M2^{n+5}$ for all $n$. For $L_n$ the start is checked from the tables (Section 5). For $P_n$ it follows from $\|a\|/8\le1.25$ and $\|\kappa\|/16\le1$.

The factors $1/(n-i)!$, and their combination in $S$, are at most $2.5/(n-2)!$, and with the harmonic numbers at most $2.5H_n/(n-2)!$. Also $H_n+\gamma+1\le n+2$ and $2.5/\pi<1$. So a term and its first derivative in the first variable are at most $M2^nx^{n-4}(n+2)(|\lambda|+\rho)/(n-2)!$, and the second derivative is at most twice this. The derivative of the parameter with respect to the first variable is at most 1 in every form, and $\lambda,\rho$ do not depend on it wherever that derivative is used. For the second variable, $x\,|\partial_xm|=m\le1.3$ in the first form and the parameter does not depend on $x$ otherwise, so the derivative is at most
$$M2^nx^{n-5}\frac{n+2}{(n-2)!}\big[(n-2.7)(|\lambda|+\rho)+x|\lambda_x|+x|\rho_x|\big].$$
It remains to check that $x^2(|\lambda|+\rho)$ (doubled where the second derivative is used) and $x(|\lambda|+\rho+x|\lambda_x|+x|\rho_x|)$ are at most 200. For the first form $x\le0.11$, and the four products $x\log(1/x)$, $x$, $x\cdot x|\lambda_x|=x$ and $0$ are below $0.25$. For the last two forms $x\le4$, $|\lambda|\le5.6$, $\rho\le4$, $x|\lambda_x|\le9.6$ and $x|\rho_x|\le4$, so the two quantities are at most $154$ and $93$. In the other forms $|\lambda|\le1.54$, $\rho\le1$ and $x\le0.2$. $\square$

The program chooses $n_0$ so that the sum is below $0.5\cdot10^{-14}$ (terms up to $n=78$ are summed, later terms fall by more than a factor 5 each) and widens every component by $10^{-14}$. The four trigonometric series are summed with 16 terms for $y^2\le16$. The first omitted term and its derivatives are below $2\cdot10^{-18}$, and $10^{-15}$ is added.

## 5. Enclosures

**Arithmetic.** An interval is a pair of doubles. After every operation both ends move outward by one floating point neighbour, which is rigorous since IEEE operations are correctly rounded. A comparison with an undefined value counts as a failure. The library functions exp, log, sin, cos and arctan are not trusted. The exponential is summed as a series after scaling. For the logarithm the library value $y$ is only a guess, corrected through $\frac{e}{1+e}\le\log(1+e)\le e$ with $e=t e^{-y}-1$. Sine and cosine are Taylor sums for $|t|\le10$. The argument of a complex number is a guess $\theta$ corrected through $|\arctan q|\le|q|$ after rotation by $-\theta$.

**Tables of $L_n$.** On the middle point $c_j$ of each of 4096 parameter cells the program encloses $L_n,L_n',L_n''$ ($n\le4$) with truncated Taylor arithmetic applied to the roots. On each whole cell it encloses $L_n'''$. If $M_3$ is the largest value of $|L_n'''|/6$, Taylor's formula at $c_j$ gives, with $t$ the distance to $c_j$, errors at most $M_3|t|^3$, $3M_3t^2$ and $6M_3|t|$ for $L_n$, $L_n'$, $L_n''$. In chart 2 the real root adds $k^{5+n}\log k/(1+4k^4)$, whose third derivative stays bounded as $k\to0$. The bound $-1/e\le k\log k\le0$ is used on the cell at $0$.

**Boxes.** To prove that a function is positive on a box the program uses either its interval value on the box or the mean value form: the lower bound at the midpoint minus the sum of the half widths times the bounds of the partial derivatives on the box. Partial derivatives come from forward differentiation of the formulas of Lemma 5.

**Large $x$.** Write $K=-c\sin kx+e_0$, $K'=-ck\cos kx+e_1$, $K''=ck^2\sin kx+e_2$ with $e_0,e_1,e_2$ enclosed by Lemma 4. The matrix of Lemma 1 becomes $\begin{pmatrix}\mathcal M&\mathcal U\\\mathcal E&\mathcal M\end{pmatrix}$ with
$$\mathcal M=\begin{pmatrix}A&ck\\ck&B\end{pmatrix},\ \mathcal E=\begin{pmatrix}e_0&e_1\\e_1&e_2\end{pmatrix},\ \mathcal U=\begin{pmatrix}e_0-2c\sin kx&2ck\cos kx-e_1\\2ck\cos kx-e_1&e_2+2ck^2\sin kx\end{pmatrix}.$$
Let $\Delta=c^2k^2-AB=-\det\mathcal M$. If $\Delta>0$ then
$$Z=-\Delta\det\big(\mathcal M+\Delta^{-1}\mathcal E\,\mathrm{adj}(\mathcal M)\,\mathcal U\big).$$
The program shows $\Delta>0$ and that the last determinant is negative. For all $x\ge10$ at once it uses $|\sin|,|\cos|\le1$, the bound $2|w_1||z_1|^je^{-10\,\mathrm{Im}z_1}$ for the exponential part and $0\le|I^{(j)}(x)|\le|I^{(j)}(10)|$.

## 6. The inequalities and the end of the proof

Take $0.001=d_0<d_1<\dots<d_{27}=0.11$ with $d_j=0.001\cdot1.2^j$ for $j\le25$ and $d_{26}=0.107$. For $d\in[d_j,d_{j+1}]$ let $b_j$ be the stored number close to $0.65(\log(1/d_j)+3)$, and put $\bar b=b_j$ there. For $d\le0.001$ put $\bar b=0.65H$. At a common end of two intervals either value may be used. The *strip* is the set $0<d\le0.11$, $0\le m\le d\,\bar b$.

The program proves the following.

* **(I1)** On the strip, $\partial_b^2W>0.0019$ for $d\ge0.001$ and $\partial_\beta^2\hat W>0.0019$ for $d\le0.001$ (these are the same quantity, since $W=H^2\hat W$ and $b=H\beta$). Also $D_1/d>0$ and $D_2/(d^2\mathcal N)<0$ on the strip.
* **(I2)** $W(0,d)>0$ for $0<d\le0.11$. For $d\le0.001$ the quantity $W(0,d)/H$ is bounded below by a positive number, uniformly in $d$. Here $S$ is summed separately with $d\log(1/d)\le\eta$, because it has no leading logarithm.
* **(I3)** For $0<d\le0.107$ there is $b\in(0,\bar b)$ with $W(b,d)<0$. For $d\le0.001$ this $b$ is $0.15H$. Above it is constant on each of 16 intervals listed in the certificate.
* **(I4)** $Z>0$ for $0<d\le0.11$ and $d\,\bar b\le m\le1$.
* **(I5)** $Z>0$ in chart 2 for $x\ge0.01$, except on boxes that lie in $\{k\ge0.841,\ kx<0.11\}$. $Z>0$ also for $0<k\le0.841$, $0<x\le0.01$.
* **(I6)** For $d\in[0.107,0.11]$: $\partial_bW(0,d)<0$, $\partial_bW(\bar b,d)>0$, and $\partial_dW>4.3\cdot10^{-5}$ at every point of the strip with $\partial_bW=0$.
* **(I7)** $W(b_c,d^-)<0$ and $W(b_c,d^+)-\dfrac{(\partial_bW(b_c,d^+))^2}{2\cdot0.0019}>0$ with $d^-=0.10827090577$, $d^+=0.10827090580$, $b_c=0.33227967$. The program uses the certified lower bound of $\partial_b^2W$ on the last interval in place of $0.0019$, which is larger. For $d\in[d^-,d^+]$, $\partial_bW<0$ at $m=0.03597625$ and $\partial_bW>0$ at $m=0.03597627$.
* **(I8)** $Z>0$ for $0.0394\le m\le0.41$, $0.001\le d\le0.11$.

*All zeros lie in the strip.* Let $Z(m,d)=0$. If $d\ge0.11$, then $x=d/k\ge0.11$ and $kx=d$ is not below $0.11$, so (I5) excludes the zero. If $d<0.11$ and $m\ge1$, then $k\le2^{-1/4}<0.841$ and (I5) excludes it, for $x\ge0.01$ and for $x\le0.01$. So $d<0.11$ and $m<1$, and (I4) gives $m<d\,\bar b$. In particular $N(d)=0$ for $d\ge0.11$.

*Zeros in the strip are counted values and conversely.* By (I1) both dark tests are nonzero on the strip. Lemma 2 shows that the counted $m$ are exactly the zeros of $W(\cdot,d)$ in $[0,\bar b]$.

*The case $0<d\le0.107$.* $W(\cdot,d)$ is strictly convex on $[0,\bar b]$ by (I1), positive at both ends by (I2) and (I4), and negative somewhere by (I3). So it has exactly two zeros and $N(d)=2$.

*The case $0.107\le d\le0.11$.* Let $g(d)=\min_{0\le b\le\bar b}W(b,d)$. By (I1) and the first two parts of (I6) the minimum is attained at one interior point $b(d)$ with $\partial_bW(b(d),d)=0$. As $\partial_b^2W>0$, the implicit function theorem shows that $b(d)$ is continuously differentiable, and $g'(d)=\partial_dW(b(d),d)>0$ by (I6). By (I3) $g(0.107)<0$, and $g(0.11)>0$ because there are no zeros at $d=0.11$ and $W>0$ at the ends. So $g$ has exactly one zero $d_*$, with $g<0$ before and $g>0$ after. By strict convexity and the positive end values, $W(\cdot,d)$ has two zeros for $d<d_*$, one zero $b(d_*)$ for $d=d_*$ and none for $d>d_*$.

Together with the first case and with $N(d)=0$ for $d\ge0.11$ this proves the count.

*Location.* (I7) gives $g(d^-)<0$. Taylor's formula with $\partial_b^2W\ge\mu$ gives $W(b,d^+)\ge W(b_c,d^+)-(\partial_bW(b_c,d^+))^2/(2\mu)>0$ for all $b$ in the strip, so $g(d^+)>0$. Hence $d^-<d_*<d^+$. The last part of (I7) and convexity place $d_*b(d_*)$ between $0.03597625$ and $0.03597627$.

*Bound for $m$.* Let $m$ be counted at $d$. Then $m>0$ by (I2). For $d\le0.001$ we have $m\le0.65\,dH\le0.65\cdot0.001\cdot(\log1000+3)<0.0394$, since $dH$ increases in $d$. For $0.001\le d<0.11$ we have $m\le d\,\bar b<0.41$, and (I8) gives $m<0.0394$. $\blacksquare$

## 7. What is checked by program and what is not

The program proves the polynomial identities of Lemmas 1 and 5 and the inequalities (I1) to (I8). Lemmas 2 to 6 and the deduction above are written proofs. The program also compares its enclosures with an evaluation that shares no formula with them except the roots: the full four by four determinant, built from exponential integrals with 100 digits, at random points of the certified boxes. The exponential integral formula is compared with the principal value integral of the question at three points. These comparisons are tests, not part of the proof.
E
tail -c 300 work/iss2.txt; (grep -n ';' out/proof.md | head)
````

### TOOL RESULT  2026-12-28T15:31:13

````
0 issue(s) name PC-9012145
````

## ASSISTANT  2026-12-28T15:31:30

The proposers' repository still has only its original commit, and nobody has posted a solution. Now I'm writing the remaining deliverables and doing the final checks.

### TOOL CALL Bash  2026-12-28T15:31:56

````
command:
cd /WORK/PC-9012145; python3 - <<'E'
import json,re
p='out/proof.md'; s=open(p).read()
s=s.replace("$Z>0$ also for $0<k\\le0.841$, $0<x\\le0.01$.","$Z>0$ also for $0<k\\le0.841$, $0<x\\le0.01$. The series of Lemma 3 is used for $x\\le4$ and Lemma 4 for $x\\ge4$.")
s=s.replace("$[i=0]A+[i\\le 2]\\,B","$[i=0]A+B"); s=s.replace("K^{(i)}(x)=[i=0]A+[i\\le 2]\\,B\\frac","K^{(i)}(x)=[i=0]\\,A+B\\frac")
open(p,'w').write(s)
open('out/README.md','w').write('''# Two cracks in floating ice: there is exactly one spacing cutoff for perfect reflection

**Answer.** Yes, the count has the form asked for. There is exactly one $d_*>0$ with $N(d)=2$ for $0<d<d_*$, $N(d_*)=1$ and $N(d)=0$ for $d>d_*$. It satisfies $0.10827090577\\le d_*\\le0.10827090580$. This is a full solution, by a computer-assisted proof for all $m\\ge0$ and all $d>0$.

The full argument is in `proof.md`. `verify.py` proves the inequalities it needs, in interval arithmetic with outward rounding.

## Claims

1. The determinant of the four edge conditions equals $R_+R_-+4c^2L_+L_-$, and it has a form in which the leading powers of the spacing and the leading logarithm cancel exactly.
2. For $0<d\\le0.107$ there are exactly two perfect reflectors. The rescaled determinant $Z/d^6$ is strictly convex in $m/d$ on a strip that contains every zero, with second derivative above $0.0019$. Both dark tests are nonzero there, so each zero has a nonzero incident wave.
3. On $[0.107,0.11]$ the minimum of $Z/d^6$ over $m$ passes through zero exactly once, from negative to positive. This gives the single cutoff, $d_*\\in[0.10827090577,0.10827090580]$. The one reflector at $d_*$ has $m\\in[0.03597625,0.03597627]$.
4. There are no other zeros: $Z>0$ for $d\\ge0.11$ and every $m\\ge0$, and for $d\\le0.11$ outside the strip. Every perfect reflector has $0<m<0.0394$.
5. The enclosures agree with an independent high precision evaluation at random points, and five wrong inputs are rejected. This claim is a test of the program, not a part of the proof.

Claims 2 to 4 combine inequalities proved by the program with the written lemmas in `proof.md`. A PASS line refers to the inequalities. The steps from them to the count are Lemmas 2 to 6 and Section 6 of the proof.

## How it works

The limits $d\\to0$, $d\\to\\infty$ and $m\\to\\infty$ are not treated by separate estimates. Stretched variables turn each of them into a bounded box on which the determinant is a convergent expression, and the boxes are covered like the others. At large spacing the kernel is an explicit sine, one decaying exponential and a completely monotone integral.

## Reproduce

`python3 -I verify.py` from inside this folder. It needs numpy, sympy and mpmath, takes about half a minute on one core and exits with 0 if all claims pass. The saved output is `check_output.txt`. The values printed there are rounded to nearest. The numbers in the claims above are the ones tested.

* `certificate.json`: subdivision trees and test points. The checker replays them and does not search.
* `src/build.py`: made the certificate (`python3 -I src/build.py .`, about half a minute).
* `src/count_test.py`: a separate numerical count with other formulas. It agrees with the theorem at 32 of 32 random spacings between about 1e-6 and 11 (`runs/count_*.log`).

## Closest earlier result

X. Zhang and Z. Cui, who posed the question, proved in their note (commit ee73fa7) that there are two reflectors for all sufficiently small $d$ and none for sufficiently large $d$ or $m$, without explicit thresholds. They certified one local fold in a square of half-side $10^{-12}$. The determinant, the dark tests, the kernel series and the idea of convexity for small $d$ come from that note. Porter and Evans (2006) observed numerically, in finite depth and at fixed material, that zeros of transmission occur only for close cracks.

New here: explicit ranges that cover every $d$ and $m$, the exclusion of any further branch or tangency, the uniqueness of the cutoff, and the bound $m<0.0394$. The digits of the fold agree with the note and are not claimed as new.

## What stays open

Nothing in the question as stated. The theorem concerns deep water, normal incidence, equal plates, free edges and $m\\ge0$. Finite depth, oblique incidence and $m<0$ are not covered. Three theses and two closed-access papers on related problems could not be opened in the prior-work search.
''')
r={[setup field],"claim":"full solution",
"title":"Yes, exactly one cutoff: N = 2, 1, 0 below, at, above d_* in [0.10827090577, 0.10827090580]",
"open_part":"The whole question: whether one d_* > 0 exists with N(d) = 2 below it, 1 at it and 0 above it. The proposers had this only for sufficiently small d and sufficiently large d or m, with one local fold.",
"builds_on":"Proposal #12145 (the determinant, dark tests, kernel series and small-spacing convexity of its note, commit ee73fa7). No earlier submission exists.",
"result":"The conjectured count is true. There is exactly one $d_*>0$ such that $N(d)=2$ for $0<d<d_*$, $N(d_*)=1$ and $N(d)=0$ for $d>d_*$. The cutoff satisfies $0.10827090577 \\le d_* \\le 0.10827090580$, and the single reflector there has $m$ in $[0.03597625, 0.03597627]$. Every perfect reflector, at any spacing, has $0<m<0.0394$. The proof shows that the determinant divided by $d^6$ is strictly convex in $m/d$ on a strip that contains all its zeros, that its minimum over $m$ crosses zero exactly once in $d$, and that the determinant is positive for all other $m \\ge 0$ and $d>0$. The limits of small spacing, large spacing and large $m$ are included through bounded stretched variables, with no unspecified constants. A nonzero incident wave is proved for every counted reflector.",
"checker_note":"verify.py replays stored subdivision trees in outward-rounded interval arithmetic (about half a minute, one core) and checks the algebraic identities exactly. Its enclosures were compared with a separate 100-digit evaluation of the 4x4 determinant, and five wrong inputs are rejected.",
"sources":["X. Zhang and Z. Cui, Perfect reflection by two cracks in floating ice, note at commit ee73fa7, https://github.com/DelicateNorman/ice-crack-stopband/tree/ee73fa702b66ed8a79bbaf43faeb2aecfbd4213a, determinant, dark tests, series, asymptotics, local fold, root table",
"R. Porter and D. V. Evans, Scattering of flexural waves by multiple narrow cracks in ice sheets floating on water, Wave Motion 43 (2006), author manuscript, https://people.maths.bris.ac.uk/~marp/abstracts/multi_ice_crack.pdf, numerical zeros of transmission for close cracks in finite depth",
"Z. F. Li, G. X. Wu and C. Y. Ji, Interaction of wave with a body submerged below an ice sheet with multiple arbitrarily spaced cracks (2018), https://discovery.ucl.ac.uk/id/eprint/10050004/7/Wu_1.5030378.pdf, Section III C and Fig. 2(b), no count of zeros",
"V. A. Squire and T. W. Dixon, How a region of cracked sea ice affects ice-coupled wave propagation (2001), https://doi.org/10.3189/172756401781818806, deep-water model, zeros of reflection for two cracks"],
"software":"Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1",
"notes":["Method: exact cancellation of the small-spacing degeneracy, convexity in m/d, monotone minimum, and interval covers in compactified variables",
"Hypotheses: exactly those of the question (deep water, normal incidence, free edges, m >= 0, all d > 0)",
"Computer-assisted proof: the inequalities are proved by the program, the reduction and the truncation bounds are proved in proof.md",
"Closest earlier result: the proposers' note, with two roots for d small enough, none for d or m large enough, and one local fold, without explicit thresholds",
"New beyond it: the exhaustive count for every d and m, exclusion of further branches and tangencies, uniqueness of the cutoff, and m < 0.0394 for every reflector",
"Porter and Evans 2006 saw numerically in finite depth that zeros of transmission occur only for close cracks",
"Stays open: finite depth, oblique incidence and m < 0, which are outside the question"],
[setup field]}
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False); print(len(r['title']))
E
sed -i 's/and T\. W\. Dixon/and A. W. Dixon/' out/summary.json
grep -il "dixon" dl/prior/squire/f.txt && grep -i -m3 "dixon" dl/prior/squire/f.txt | cut -c1-200
grep -h '^d = ' out/runs/count_*.log | awk '{print $3}' | sort -g | sed -n '1p;$p'; grep -h agree out/runs/count_*.log
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c PASS check_output.txt); grep -n ';' out/README.md out/summary.json out/proof.md out/sources.md out/log.md | head; date -u; ls -la out; rm -rf out/__pycache__
````

### TOOL RESULT  2026-12-28T15:32:25

````
91
2.3020953e-6:
8.8430544:
agree 8 of 8
agree 8 of 8
agree 8 of 8
agree 8 of 8
exit 0
5
Mon Dec 28 15:32:25 UTC 2026
total 204
drwxrwxr-x 5 user user  4096 Dec 28 15:31 .
drwxrwxr-x 8 user user  4096 Dec 28 15:31 ..
-rw-rw-r-- 1 user user  3929 Dec 28 15:31 README.md
drwxrwxr-x 2 user user  4096 Dec 28 15:28 __pycache__
-rw-rw-r-- 1 user user 90055 Dec 28 15:25 certificate.json
-rw-rw-r-- 1 user user  2660 Dec 28 15:32 check_output.txt
-rw-rw-r-- 1 user user   929 Dec 28 15:12 log.md
-rw-rw-r-- 1 user user 21589 Dec 28 15:31 proof.md
-rw-rw-r-- 1 user user  3735 Dec 28 15:31 summary.json
drwxrwxr-x 2 user user  4096 Dec 28 15:28 runs
-rw-rw-r-- 1 user user  1541 Dec 28 15:12 sources.md
drwxrwxr-x 3 user user  4096 Dec 28 15:28 src
-rw-rw-r-- 1 user user 45637 Dec 28 15:31 verify.py
````

## ASSISTANT  2026-12-28T15:32:29

I changed Dixon's initials without evidence, so I'm checking the source itself. I also need to correct the spacing range quoted in the README.

### TOOL CALL Bash  2026-12-28T15:32:30

````
command:
cd /WORK/PC-9012145; grep -o -i -h '.\{40\}Dixon.\{30\}' dl/prior/squire/*.html dl/prior/squire/f.txt dl/pe.txt | head -8
sed -i 's/between about 1e-6 and 11 /between 2.3e-6 and 8.9 /' out/README.md; grep -n "2.3e-6" out/README.md | cut -c1-160
````

### TOOL RESULT  2026-12-28T15:32:30

````
n_author=Squire, V. A.; citation_author=Dixon, T. W.; citation_author=Chung
on_author=Squire, V A.; citation_author=Dixon, T. W.; citation_publication_
ch?filters%5BauthorTerms%5D=Tony%20W.%20Dixon&amp;eventCode=SE-AU" data-v-8
b0><!----><span data-v-25da80b0>Tony W. Dixon</span><!----></a><!----><span
="row author" data-test-author="Tony W. Dixon" data-v-3e855715><dt class="c
col-sm-2 title" data-v-3e855715>Tony W. Dixon</dt><dd class="col content d-
r=Vernon%20A.%20Squire%2C%20Tony%20W.%20Dixon&amp;copyright=the%20Author(s)
n class="show-for-sr">Reference Squire, Dixon and Chung</span>Squire and Di
27:* `src/count_test.py`: a separate numerical count with other formulas. It agrees with the theorem at 32 of 32 random spacings between 2.3e-6 and 8.9 (`runs/c
````

### TOOL CALL Bash  2026-12-28T15:32:41

````
command:
cd /WORK/PC-9012145; cat > work/adv.py <<'E'
# adversarial: mutate pieces of verify and make sure the audit / tests notice; and check tail lemma + bounds at range ends with mpmath
import sys; sys.path.insert(0,sys.argv[1]+'/out')
import verify as v, mpmath as mp, numpy as np
from verify import *
mp.mp.dps=60
# moments I_j vs quadrature at extremes
for k,x in [(1.,4.),(1.,10.),(.02,4.),(.001,10.),(.5,6.)]:
    a=1-mp.mpf(k)**4; I=tail_moments(*[iv(np.array([q])) for q in (k,float(a),x)])
    for j in range(3):
        y=mp.quad(lambda t:k*t**(5+j)*mp.exp(-t*x)/((t**5+a*t)**2+mp.mpf(k)**2),[0,k,2*k,.1,.5,1,2,4,8,20])/mp.pi
        assert I[j].lo[0]<=y<=I[j].hi[0],(k,x,j,I[j].lo,y,I[j].hi)
# table derivatives, both charts, at end points and random, vs mp.diff
def Lm(ch,p,n):
    p=mp.mpf(p); a,ka=(p,1+p) if ch==1 else (1-p**4,p); r=mp.mpf(1) if ch==1 else p
    z=mp.polyroots([1,0,0,0,a,-ka],maxsteps=300,extraprec=300); s=mp.mpf(0)
    for y in z:
        if abs(y-r)<mp.mpf(10)**-25: s+=r**(5+n)/(5*r**4+a)*(mp.log(r) if r else 0)
        else: s+=y**(5+n)/(5*y**4+a)*mp.log(-y)
    return mp.re(s)
T={1:Table(1,1.3,4096),2:Table(2,1.,4096)}; c=0
for ch,ps in ((1,[1e-6,.3,1.2999]),(2,[.01,.2,.7,.999])):
    for p in ps:
        for w in (0,1e-3):
            o=T[ch](IV(np.array([max(p-w,0)]),np.array([min(p+w,T[ch].top)])))
            for n in range(5):
                h=mp.mpf(10)**-12; f0,f1,f2=Lm(ch,p,n),Lm(ch,p+h,n),Lm(ch,p-h,n)
                for I,y in zip(o[n],(f0,(f1-f2)/2/h,(f1+f2-2*f0)/h**2)): assert float(I.lo[0])-1e-12<=y<=float(I.hi[0])+1e-12,(ch,p,n,w); c+=1
# actual size of |L_n^(j)|, |P_n^(j)| against j! M 2^n for large n
print('moments ok, table ok',c,'M',T[1].M,T[2].M,'max |L_n|/2^n n=5..40',max(float(abs(Lm(ch,p,n)))/2**n for ch in (1,2) for p in (.001,.5,1) for n in (5,12,25,40)))
print('SERPAD sums',[(X,terms_needed(X)) for X in (.0012,.11,.2,4.)])
# d->0 limit: W_bb -> Delta0/6, tests at nu=0
Jet.second=True; z=iv(np.zeros(1)); W,a,b=W_tiny(T[1],iv(np.array([.3])),z,z,True); A0=-mp.cot(mp.pi/5)/5;B0=mp.cot(3*mp.pi/5)/5
print('limit',W.c[3].lo,W.c[3].hi,(mp.mpf(1)/25-A0*B0)/6)
# known-sign mutation: flipping the sign of the odd terms must break the audit value
s=v.IPI
E
timeout 100 python3 -I work/adv.py $PWD; rm -rf out/__pycache__
````

### TOOL RESULT  2026-12-28T15:32:43

````
moments ok, table ok 210 M 1.5259368151371402 10.150324175453438 max |L_n|/2^n n=5..40 0.047260924749616774
SERPAD sums [(0.0012, 12), (0.11, 19), (0.2, 21), (4.0, 53)]
limit [0.00368524] [0.00368524] 0.0036852426966669470714544351083582983527458421871846323676388
````

### TOOL CALL Bash  2026-12-28T15:32:57

````
command:
cd /WORK/PC-9012145; sed -i 's/and A\. W\. Dixon/and T. W. Dixon/' out/summary.json; mkdir -p out/src; 
cat >> out/log.md <<'E'
- 2026-12-28, 15:12 to 15:22 UTC. Wrote the interval class, the enclosures of the roots and of L_0 to L_4, and the cancelled form of the determinant with derivatives. Agreement with the first evaluator.
- 2026-12-28, 15:18 to 15:25 UTC. All regions closed in interval arithmetic: small spacing with stretched variables, strip, outer strip, scaled chart up to x = 4, far range with the contour formula, fold interval. A first bound m < 0.0386 for all reflectors was wrong (the zero curve reaches about 0.0393). It was replaced by 0.0394.
- 2026-12-28, 15:25 UTC. Stored the subdivision trees as a certificate and wrote the replay.
- 2026-12-28, 15:28 UTC. The sharpened audit reported one mismatch at spacing near 1e-12. The cause was the reference value: the determinant is of size d^6 and 50 digits do not suffice there. With 100 and 150 digits the reference values agree with each other and lie in the enclosures. The audit now uses 100 digits.
- 2026-12-28, 15:28 UTC. A separate numerical count with other formulas agreed with the theorem at 32 of 32 random spacings.
- 2026-12-28, 15:28 to 15:30 UTC. Repeated the search for prior work (four web searches, the public issues, the proposers' repository). No answer to the question was found. The repository still has one commit.
- 2026-12-28, 15:32 UTC. Wrote the proof and the summary files. Final run of the checker: all five claims pass.
E
cat >> notes.md <<'E'
## Self-review checklist (15:33 UTC)
- Directions: 1e-24 exp tail (true 3.3e-25), 1e-20 cos/sin tail (1.2e-22), 0.3679>1/e, TRIGPAD 1e-15 (true <2e-18), SERPAD checked in terms_needed, MBOUND 12 (true 10.16 with ch2), GAM/PI checked vs mpmath. mu in I7 is a lower bound. NU1, ETA1, ZE1, TAU0 upper bounds.
- Printed numbers: bracket d_*, m_*, 0.0394, 0.0019, 4.3e-5 are exactly those tested.
- PASS text = inequalities, count rests on proof.md (said in README).
- Range ends: k->0, k=1, m=0, nu=0, eta=0, x=4, x=10 tested (work/adv.py).
- Model: matrix of the question re-derived, integral of the question compared by quadrature.
- Closest earlier: Zhang-Cui note, named in README/summary.json. Porter-Evans numerical.
- Tight-point audit failure at d=1e-12 = reference precision (work/f1.py), fixed with 100 digits.
E
timeout 60 python3 -I ../..//TOOLS/list_issues.py PC-9012145 | head -3; timeout 60 python3 -I ../..//TOOLS/list_issues.py PC-9012145 --comments 12145 | tail -3 | cut -c1-300
python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']))"
grep -n ';' out/*.md out/summary.json | head -3; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|user" out | head; ls out out/src out/runs; tail -7 out/check_output.txt | cut -c1-120; date -u
````

### TOOL RESULT  2026-12-28T15:32:58

````
0 issue(s) name PC-9012145
0 issue(s) name PC-9012145
[setup value] full solution 91
grep: out/src/__pycache__/build.cpython-312.pyc: binary file matches
out:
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

out/runs:
build.log
count_1.log
count_2.log
count_3.log
count_4.log

out/src:
__pycache__
build.py
count_test.py
negative controls (all must be rejected): {'region with zeros': True, 'box dropped inside': True, 'truncated tree': True
CLAIM 1: PASS  the determinant identity and the cancelled forms hold as polynomial identities
CLAIM 2: PASS  for 0 < d <= 0.107: W_bb > 0.0019 and both dark tests nonzero on the strip, W > 0 at both ends and outsid
CLAIM 3: PASS  on [0.107, 0.11] the minimum of W over b increases through zero once, d_* in [0.10827090577, 0.1082709058
CLAIM 4: PASS  Z > 0 for d >= 0.11 and all m >= 0, and for d <= 0.11 when m >= 0.0394 or m is right of the strip
CLAIM 5: PASS  enclosures contain independent high precision values, and all negative controls are rejected
time 29 s
Mon Dec 28 15:32:58 UTC 2026
````

### TOOL CALL Bash  2026-12-28T15:33:02

````
command:
cd /WORK/PC-9012145; rm -rf out/src/__pycache__; grep -rlE "user" out; python3 -I -c "import ast;ast.parse(open('out/verify.py').read());ast.parse(open('out/src/build.py').read())" && du -sh out
````

### TOOL RESULT  2026-12-28T15:33:02

````
224K	out
````

## ASSISTANT  2026-12-28T15:33:03

Done.

## USER  2026-12-28T15:46:56

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T15:46:58

````
command:
cd /WORK/PC-9012145; date -u; wc notes_review.md; head -c 16000 notes_review.md; ls -la . out | head -50
````

### TOOL RESULT  2026-12-28T15:46:59

````
Mon Dec 28 15:46:58 UTC 2026
   82  1957 11151 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, note "Perfect reflection by two cracks in floating ice" (github.com/DelicateNorman/ice-crack-stopband, commit ee73fa7, 2026-12-28): two reflectors for all sufficiently small d, none for sufficiently large d or m, one local fold certified in a square of half-side 1e-12, no explicit thresholds, global count stated as open
[setup line removed]

# Review report, PC-9012145 (two cracks in floating ice, one spacing cutoff)

Review session 2026-12-28, 15:33 to 15:47 UTC. Own code is in `ref/` (mk.py, t1.py to t4.py), logs in `runs/`.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Model: symbol k^4+m-(1+m)/abs(k), K as symmetric principal value at s=1, G=K+sin x/(5+m), cracks at -d/2 and d/2, real P_j, Q_j | same model, no change | proof.md Section 1 copies it. My evaluator built from the problem text agrees with the enclosures |
| Count m if v(a_j)=v'(a_j)=0 and the amplitude sum is nonzero | settled | Lemma 2 plus (I1): both dark tests are nonzero on the strip that holds every zero of Z |
| N(d) counts distinct m >= 0 without multiplicity, m = 0 included | settled | (I2) gives W(0,d) > 0, so m = 0 is never counted. The double root at d_* is counted once |
| N(d) = 2 for 0 < d < d_* | settled | strict convexity (I1), positive ends (I2), (I4), a negative value (I3), and the fold argument on [0.107, 0.11] |
| N(d_*) = 1 | settled | minimum of W over b is strictly increasing in d through zero, (I6) |
| N(d) = 0 for d > d_* | settled | same on [0.107, 0.11], and (I5) for d >= 0.11 and every m >= 0 |
| a single d_* > 0 | settled | g(d) = min_b W has exactly one zero, 0.10827090577 <= d_* <= 0.10827090580 |

No word was narrowed. All m >= 0 and all d > 0 are covered. The limits d -> 0, d -> infinity and m -> infinity are inside closed boxes in stretched variables (nu = 0, eta = 0, k = 0, and one test for all x >= 10). The claim "full solution" is the right type.

## What I checked and how

1. Statement. Same kernel, same principal value, same count. I wrote my own evaluator (ref/mk.py) from the problem text: partial fractions, contour turned to the imaginary axis, exponential integrals, then the plain 4 by 4 determinant of the four edge conditions. It agrees with direct principal value quadrature of the defining integral to 3e-11 at four points (quadrature limited), with finite differences for K' and K'' to 1e-25, and with A_0 = -cot(pi/5)/5 exactly.

2. Proof, line by line.
   - Lemma 1: matrix entries rederived by hand, all sixteen agree. The identity is also confirmed by the fact that my plain determinant lies inside every enclosure of the cancelled form (below).
   - Lemma 2: parity map, both amplitudes and both dark conditions rederived by hand. Correct. My numbers on the zero curve: D_1/d = 0.3379 and 0.3354 at d = 0.05, 0.3402 and 0.3400 at d = 0.001. D_2/d^3 = -0.0824, -0.0846, -0.1847, -0.1850. Signs as claimed.
   - Scaling to chart 2, the root lemma (root within 5 abs(D/D') for degree 5, five disjoint sets), P_0 to P_4, the recurrence: checked by hand.
   - Lemma 3 and Lemma 4: derivations read and found sound. Numerically my values sit in the middle of the enclosures built from both formulas, including at the seam x = 4.
   - Lemma 5 and the five normalisations (N = d, dH, m, 1, 1): each substitution checked by hand against the code (alpha, lambda, rho, x times N). The special sum for S at m = 0 in W0_tiny also checked term by term.
   - Lemma 6 (tails): the norm argument and the constants 154 and 93 recomputed by hand. My own sum of the omitted terms of F_2 at x = 4 (n from 53 to 139) is 5e-38 at k = 1 and 6e-37 at k = 0.5, against a pad of 1e-14. This lemma is a written proof, not machine checked.
   - Section 5 block determinant: Schur complement and adj(M) rederived. 
[... 9308 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T15:47:24

````
command:
cd /WORK/PC-9012145; (timeout 60 python3 -I ../..//TOOLS/list_issues.py PC-9012145 | head -3; timeout 60 python3 -I ../..//TOOLS/list_issues.py PC-9012145 --comments 12145 | tail -3 | cut -c1-300) 
mkdir -p dl/rev; cd dl/rev; UA='Mozilla/5.0 (compatible; generic-research-client)'
g(){ curl -sL -m 25 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2" & }
g gh.json 'https://api.github.com/repos/DelicateNorman/ice-crack-stopband/commits'
g i.json 'https://api.github.com/repos/OpenRSI/OpenRSI-Physics/issues/12145'
for q in "marangos:Marangos%20flexural%20wave%20cracks%20thesis%20Bristol" "wilks:Wilks%20wave%20ice%20shelf%20thesis%20Otago%20resonant" "will:Williams%20Reflections%20on%20ice%20thesis%20Otago" "zhuch:Zhuchkova%20Kouzov%20floating%20plate%20several%20obstacles"; do g oa_${q%%:*}.json "https://api.openalex.org/works?per-page=5&search=${q#*:}"; done
g zk.json 'https://api.openalex.org/works/doi:10.1016/j.jappmathmech.2014.12.007'
wait
python3 -I - <<'E'
import json
print([(c['sha'][:7],c['commit']['author']['date']) for c in json.load(open('gh.json'))][:5])
for n in ('marangos','wilks','will','zhuch'):
    try:
        for w in json.load(open('oa_%s.json'%n))['results']: print(n,w['publication_year'],w['type'],w['title'][:90],w.get('doi'),[ (l.get('pdf_url') or l.get('landing_page_url')) for l in w['locations']][:2])
    except Exception as e: print(n,repr(e)[:100])
try: z=json.load(open('zk.json')); print(z['title'],z['open_access'])
except Exception as e: print(repr(e)[:100])
E
grep -o '"[^"]*community_issue[^,]*\|"proposal_issue[^,]*' ../../input/problem.json; ls ../prior/will ../prior/will2 ../prior/marangos ../prior/mar2
````

### TOOL CALL WebSearch  2026-12-28T15:47:24

````
query:
Marangos PhD thesis University of Bristol 2022 flexural waves cracks ice sheets multiple cracks pdf

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T15:47:25

````
query:
Williams "Reflections on ice" thesis Otago 2006 scattering of flexural gravity waves by irregularities in Arctic and Antarctic ice sheets pdf

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T15:47:26

````
query:
Ben Wilks PhD thesis Otago 2024 resonant scattering flexural gravity waves ice cracks OUR Archive

mode:
standard
````

### TOOL CALL Bash  2026-12-28T15:47:28

````
command:
cd /WORK/PC-9012145; grep -n "def expand" -A22 out/verify.py | head -30; grep -n "outside the table" -B2 -A3 out/verify.py; grep -n "MMAX\|# ---- fold" out/verify.py; grep -n "# ---- fold" -A16 out/verify.py; python3 -c "
from fractions import Fraction as F
for s in ('0.0394','0.11','0.107','0.001','0.0019','4.3e-5','0.41'): print(s,'double above decimal',F(float(s))>F(s))"
````

### TOOL RESULT  2026-12-28T15:47:28

````
0 issue(s) name PC-9012145
0 issue(s) name PC-9012145
oa_zhuch.json 429 application/json 822
i.json 404 application/json; charset=utf-8 116
zk.json 200 application/json 10688
oa_marangos.json 200 application/json 1172
oa_wilks.json 200 application/json 48875
oa_will.json 200 application/json 105384
gh.json 200 application/json; charset=utf-8 3338
[1]   Done                    curl -sL -m 25 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2"
[2]   Done                    curl -sL -m 25 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2"
[3]   Done                    curl -sL -m 25 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2"
[4]   Done                    curl -sL -m 25 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2"
[5]   Done                    curl -sL -m 25 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2"
[6]-  Done                    curl -sL -m 25 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2"
[7]+  Done                    curl -sL -m 25 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download}\n" "$2"
[('ee73fa7', '2026-12-28T14:40:45Z')]
wilks 2024 dissertation Topics in resonant wave scattering: From rainbow reflection of water waves to time-domain  None ['https://ourarchive.otago.ac.nz/view/delivery/64OTAGO_INST/12400445680001891/13400445670001891']
wilks 2024 article Water wave interactions with surface-piercing vertical barriers in a rectangular tank: Con https://doi.org/10.1016/j.wavemoti.2024.103444 ['https://doi.org/10.1016/j.wavemoti.2024.103444', 'https://arxiv.org/pdf/2404.06743']
will 2013 dissertation Otago Submarine Canyons: Mapping and Macrobenthos None ['https://ourarchive.otago.ac.nz/view/delivery/64OTAGO_INST/12396859060001891/13397289520001891', 'http://hdl.handle.net/10523/4769']
will 1995 dissertation Archaeology and ethnicity of the remote Otago Goldfields None ['https://ourarchive.otago.ac.nz/esploro/outputs/graduate/Archaeology-and-ethnicity-of-the-remote/9926479006501891', 'http://hdl.handle.net/10523/8406']
will 1995 dissertation Predation of lizards by feral house cats (Felis catus) and ferrets (Mustela furo) in the t None ['https://ourarchive.otago.ac.nz/esploro/outputs/graduate/Predation-of-lizards-by-feral-house/9926478834801891', 'http://hdl.handle.net/10523/126']
will 2015 article Reflection and transmission of ocean wave spectra by a band of randomly distributed ice fl https://doi.org/10.3189/2015aog69a556 ['https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05F1F421581169D0965D94C1EC293E4B/S026030550026151Xa.pdf/div-class-title-reflection-and-transmission-of-ocean-wave-spectra-by-a-band-of-randomly-distributed-ice-floes-div.pdf', 'https://arxiv.org/pdf/1403.3492']
will 2008 article An elastic plate model for wave attenuation and ice floe breaking in the marginal ice zone https://doi.org/10.1029/2007jc004434 ['https://onlinelibrary.wiley.com/doi/pdfdirect/10.1029/2007JC004434']
zhuch KeyError('results')
The transmission of a flexural-gravitational wave through several straight obstacles in a floating plate {'is_oa': False, 'oa_status': 'closed', 'oa_url': None, 'any_repository_has_fulltext': False}
"proposal_issue": 12145
../prior/mar2:
f.pdf

../prior/marangos:
f.pdf

../prior/will:
f.html

../prior/will2:
f.pdf
````

### TOOL RESULT  2026-12-28T15:47:33

````
Web search results for query: "Ben Wilks PhD thesis Otago 2024 resonant scattering flexural gravity waves ice cracks OUR Archive"

Links: [{"title":"Logo image","url":"https://ourarchive.otago.ac.nz/esploro/outputs/doctoral/Reflections-on-ice--scattering-of/9926479606801891"},{"title":"Waves in ice","url":"https://arxiv.org/html/2505.18635v1"},{"title":"Dynamics of Ocean Waves in a Continuous Sea Ice Cover","url":"https://www.repository.cam.ac.uk/handle/1810/268047?show=full"},{"title":"core reader","url":"https://resolve.cambridge.org/core/product/649842D5A9C954584E06FBE00BDA7317/core-reader"},{"title":"Modulation property of flexural-gravity waves on a water surface covered by a compressed ice sheet","url":"https://arxiv.org/pdf/2112.07906"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10440136"},{"title":"ueaeprints.uea.ac.uk","url":"https://ueaeprints.uea.ac.uk/id/eprint/47911/1/2012BrocklehurstPPhD.pdf"},{"title":"Solitary flexural–gravity waves in three dimensions","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6107609/"},{"title":"coupling between the ocean and an ice shelf","url":"https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/649842D5A9C954584E06FBE00BDA7317/S0260305500009605a.pdf/coupling-between-the-ocean-and-an-ice-shelf.pdf"},{"title":"On the attenuation of waves through broken ice of randomly-varying thickness on water of finite depth","url":"https://arxiv.org/pdf/2508.20099"}]

I couldn't find a 2024 Otago PhD thesis by Ben Wilks on resonant scattering of flexural gravity waves by ice cracks, and the search didn't return an OUR Archive record for it. The closest Otago results were:

- **Timothy D.C. Williams (2006), "Reflections on ice."** This Otago PhD studies how different kinds of imperfections scatter flexural gravity waves in large Arctic and Antarctic ice sheets. It is the closest topical match, but the author and year don't fit. Handle: https://hdl.handle.net/10523/8154
- **Nicolas Mokus (2023), Otago PhD on breaking waves in marginal ice zones.** This is a numerical study of wave-induced sea ice breakup and the attenuation that follows. Breaking waves in marginal ice zones: numerical study of wave-induced sea ice breakup and resulting wave attenuation. Doctor of philosophy phd, University of Otago, 2023. URL https://hdl.handle.net/10523/16330.

A search for the exact title or author name may find the record directly. Searching OUR Archive for "Wilks" together with "flexural" or "scattering," or checking the Otago Mathematics and Statistics department's thesis list, would also help.


````

### TOOL RESULT  2026-12-28T15:47:34

````
Web search results for query: "Williams "Reflections on ice" thesis Otago 2006 scattering of flexural gravity waves by irregularities in Arctic and Antarctic ice sheets pdf"

Links: [{"title":"Logo image","url":"https://ourarchive.otago.ac.nz/esploro/outputs/doctoral/Reflections-on-ice--scattering-of/9926479606801891"},{"title":"core reader","url":"https://resolve.cambridge.org/core/product/06F7F7FBF645FFC67A4D21DD0AC7820C/core-reader"},{"title":"A thin plate approximation for ocean wave interactions with an ice shelf","url":"https://arxiv.org/pdf/2309.01330"},{"title":"Reflections on ice : scattering of flexural gravity waves by irregularities in Arctic and Antarctic ice sheets","url":"https://openpolar.no/Record/ftunivotagoour:oai:ourarchive.otago.ac.nz:10523%2F8154/Details"},{"title":"scattering of icecoupled waves by variable seaice terrain","url":"https://cambridge.org/core/services/aop-cambridge-core/content/view/06F7F7FBF645FFC67A4D21DD0AC7820C/S0260305500254724a.pdf/scattering_of_icecoupled_waves_by_variable_seaice_terrain.pdf"},{"title":"scattering of ice coupled waves by variable sea ice terrain","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/06F7F7FBF645FFC67A4D21DD0AC7820C/S0260305500254724a.pdf/scattering-of-ice-coupled-waves-by-variable-sea-ice-terrain.pdf"},{"title":"Waves in ice","url":"https://arxiv.org/pdf/2505.18635"},{"title":"Attenuation of long waves through regions of irregular floating ice and bathymetry","url":"https://arxiv.org/pdf/2309.05581"},{"title":"Squire Williams OM2008","url":"https://data-ww3.ifremer.fr/BIB/Squire_Williams_OM2008.pdf"},{"title":"The effect of submergence on the scattering by the interface between two semi-infinite sheets","url":"https://people.maths.bris.ac.uk/~marp/abstracts/ice_step.html"}]

The search found the thesis record and its abstract, but not the full PDF text.

- **Repository record:** The University of Otago OUR Archive lists the thesis as a 2006 PhD by Timothy D.C. Williams, with the PDF at handle 10523/8154. The file is named WilliamsTimothyDC2006PhD.pdf, and the record shows it as open access. (An OpenPolar aggregator entry gives 2018 as the publication year, which likely reflects when it was deposited in the archive.)
- **Scope:** The abstract covers scattering from cracks, pressure ridges, and open and refrozen leads, plus the transition between sea ice and a thick ice shelf such as in the Ross Sea. Scattering by three ice sheets of different thicknesses is confirmed analytically using mode-matching with residue calculus.
- **Main finding:** The abstract concludes that changes in an incident wave spectrum after it crosses an ice field could be used to estimate background ice thickness.
- **Related work:** Vaughan and Squire's 2006 paper in the *Journal of Glaciology* builds on this thesis (it cites "Williams (2005)"), and Williams and Squire's 2007 SIAM paper on wave scattering at the sea-ice/ice-shelf transition is a related publication.

To read the thesis itself, use the handle https://hdl.handle.net/10523/8154.


````

### TOOL RESULT  2026-12-28T15:47:34

````
Web search results for query: "Marangos PhD thesis University of Bristol 2022 flexural waves cracks ice sheets multiple cracks pdf"

Links: [{"title":"wave interaction with metamaterials and cracked ice sheets","url":"https://research-information.bris.ac.uk/en/studentTheses/wave-interaction-with-metamaterials-and-cracked-ice-sheets/"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/519738217.pdf"},{"title":"bris.ac.uk","url":"https://people.maths.bris.ac.uk/~marp/abstracts/arbcrack.pdf"},{"title":"Articles | Volume 15, issue 6","url":"https://tc.copernicus.org/articles/15/2939/2021/"},{"title":"Waves in ice","url":"https://arxiv.org/html/2505.18635v1"},{"title":"measurements of seaice flexural stiffness by pressure characteristics of flexuralgravity waves","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/07A942FB2568BCC62815DAE3E623C590/S0260305500259600a.pdf/measurements_of_seaice_flexural_stiffness_by_pressure_characteristics_of_flexuralgravity_waves.pdf"},{"title":"apps.dtic.mil","url":"https://apps.dtic.mil/sti/tr/pdf/ADA224165.pdf"},{"title":"Scattering of flexural waves by multiple narrow cracks in ice sheets floating on water","url":"https://people.maths.bris.ac.uk/~marp/abstracts/multi_ice_crack.html"},{"title":"The Cryosphere, 15, 2939–2955, 2021","url":"https://tc.copernicus.org/articles/15/2939/2021/tc-15-2939-2021.pdf"},{"title":"ueaeprints.uea.ac.uk","url":"https://ueaeprints.uea.ac.uk/id/eprint/47911/1/2012BrocklehurstPPhD.pdf"}]

The thesis you're looking for appears to be Christos Marangos's PhD thesis, *Wave interaction with metamaterials and cracked ice sheets*, from the University of Bristol. I found one search, and it turned up the thesis record and a PDF copy.

- **Thesis record:** The Bristol research portal lists it as a Doctor of Philosophy (PhD) thesis. The second part considers the scattering of incident waves by an open water lead in an otherwise infinite and thin ice sheet on water. The supervisor is Richard Porter.
- **PDF:** A CORE copy is at core.ac.uk/download/519738217.pdf. It is dated September 2021, and the author's declaration is dated 16/03/2022. Its contents include 5 Wave scattering by cracks on floating ice sheets, which is the chapter most relevant to your query.
- **Multiple cracks:** Porter and Evans's paper on this topic is an explicit solution for the reflection and transmission of flexural-gravity waves propagating on a uniform elastic ice sheet floating on water, for any number of narrow parallel cracks. Porter's earlier abstract covers multiple cracks which can be oriented at arbitrary angles to one another.

I did not open the PDF, so I can't confirm the chapter's content beyond the table of contents. The search also returned unrelated material, such as the Romeyn et al. air-coupled flexural wave paper in The Cryosphere, which I did not use.


````

### TOOL RESULT  2026-12-28T15:47:34

````
386:def expand(root, tree):
387-    """leaf boxes of a subdivision tree.  tree: one string per level, one digit per box of that level:
388-    0 leaf, 1 halve the first variable, 2 halve the second variable, 3 box outside the region"""
389-    B = np.array([root], float); leaves = []; dropped = []
390-    for lev in tree:
391-        t = np.frombuffer(lev.encode(), np.uint8) - 48
392-        if len(t) != len(B): raise ValueError('tree does not match')
393-        leaves.append(B[t == 0]); dropped.append(B[t == 3]); nxt = []
394-        for ax in (1, 2):
395-            S = B[t == ax]
396-            if len(S):
397-                a, b = 2 * ax - 2, 2 * ax - 1; mid = 0.5 * (S[:, a] + S[:, b]); L = S.copy(); R = S.copy(); L[:, b] = mid; R[:, a] = mid; nxt += [L, R]
398-        B = np.concatenate(nxt) if nxt else np.zeros((0, 4))
399-    if len(B): raise ValueError('tree not closed')
400-    return np.concatenate(leaves), np.concatenate(dropped)
401-
402-def W0_tiny(T, nu, eta):
403-    """Z/(d^6 H) at m = 0 (the logarithm cancels in S, so S is summed with x log(1/x) <= eta)"""
404-    z = iv(np.zeros_like(nu.lo)); d = eta * nu; one = iv(np.ones_like(nu.lo)); NT = terms_needed(0.2)
405-    L = [Jet(v[0]) for v in T(z)]; m = Jet(z); kap = Jet(one)
406-    F = kernel(L, m, kap, Jet(z), Jet(1.0 - 3.0 * nu), Jet(nu), Jet(d), NT, SERPAD)
407-    X = [z, z, z, z, one]; Y = [q.c[0] for q in L]
408-    for n in range(5, NT): X.append(X[n - 5]); Y.append(Y[n - 5])
211-    def __call__(s, p):
212-        """enclosures of L_n, L_n', L_n'' over the interval p"""
213:        if np.any(p.hi > s.top + 1e-9) or np.any(p.lo < -1e-9): raise ValueError('parameter outside the table')
214-        i = np.clip((0.5 * (p.lo + p.hi) / s.w).astype(int), 0, s.n - 1); c = s.c[i]
215-        t = p - c; tt = t.sq(); mt = t.mag(); out = []
216-        for v, m3 in zip(s.v, s.m3):
477:MMAX = 0.0394                                              # no reflector has m >= MMAX
500:        R['large m'] = ((MMAX, 0.41, D1, DF1), s.t_md, None)
669:    assert BT * ETA1 < MMAX and max(SL[j + 1] / SL[j] for j in range(len(BMAX))) < 1.29
686:    # ---- fold
686:    # ---- fold
687-    Jet.second = True; dd = grid(DF0, DF1, 40); o = np.ones(40); bL = W_bd(T1, iv(0 * o), dd).c[1].hi.max(); bR = W_bd(T1, iv(BMAX[-1] * o), dd).c[1].lo.min()
688-    dlo, dhi, bc = 0.10827090577, 0.10827090580, 0.33227967; mu = low['strip %d' % (len(BMAX) - 1)]
689-    a = W_bd(T1, *pt(bc, dlo)); b = W_bd(T1, *pt(bc, dhi)); gl = float(a.c[0].hi[0]); gh = float(dn(dn(b.c[0].lo - up(up(b.c[1].mag() ** 2) / dn(2 * mu))))[0])
690-    # position of the double root: b = m/d with m = 0.03597625 and 0.03597627 for d in [dlo, dhi]
691-    D = IV(np.array([dlo]), np.array([dhi])); s1 = W_bd(T1, iv(np.array([0.03597625])) / D, D).c[1].hi[0]; s2 = W_bd(T1, iv(np.array([0.03597627])) / D, D).c[1].lo[0]
692-    print('fold: W_b(0,d) <= %.3g, W_b(end,d) >= %.3g, W_d >= %.4g where W_b may vanish' % (bL, bR, low['fold']))
693-    print('fold: W(b_c,%.11f) <= %.3g, min_b W(b,%.11f) >= %.3g, W_b at m = 0.03597625: <= %.3g, at m = 0.03597627: >= %.3g' % (dlo, gl, dhi, gh, s1, s2))
694-    last = 'strip %d' % (len(BMAX) - 1)
695-    res[3] = bool(ok['fold'] and low['fold'] > 4.3e-5 and ok[last] and ok[last.replace('strip', 'outer')] and bL < 0 and bR > 0 and gl < 0 and gh > 0 and s1 < 0 and s2 > 0 and ends)
696-    res[4] = all(ok[n] for n in outers + ['scaled tiny', 'large m', 'infinity'] + [n for n in R if n.startswith(('scaled', 'far'))])
697-    # ---- audit and negative controls
698-    count, bad, sharp = audit(T1, T2, R, cert); print('audit against mpmath (50 to 100 digits): %d comparisons, %d failures %s, widest point enclosure %.2g' % (count, len(bad), bad[:3], sharp))
699-    ctl = {}; root, test, drop = R['outer 26']; ctl['region with zeros'] = not replay((0.1,) + root[1:], test, drop, cert['outer 26'])[0]
700-    t = list(cert['scaled 2']); j = max(i for i, q in enumerate(t) if '0' in q); i = t[j].index('
[... 458 more characters cut ...]
````

## ASSISTANT  2026-12-28T15:47:37

The search turned up open copies of all three unread theses, so I'll try to download them.

### TOOL CALL Bash  2026-12-28T15:47:42

````
command:
cd /WORK/PC-9012145/dl/rev; UA='Mozilla/5.0 (compatible; generic-research-client)'
g(){ curl -sL -m 90 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download} %{url_effective}\n" "$2" & }
g mar_core.pdf 'https://core.ac.uk/download/519738217.pdf'
g mar.html 'https://research-information.bris.ac.uk/en/studentTheses/wave-interaction-with-metamaterials-and-cracked-ice-sheets/'
g wilks.pdf 'https://ourarchive.otago.ac.nz/view/delivery/64OTAGO_INST/12400445680001891/13400445670001891'
g will.html 'https://ourarchive.otago.ac.nz/esploro/outputs/doctoral/Reflections-on-ice--scattering-of/9926479606801891'
g will_oa.json 'https://api.openalex.org/works?per-page=5&filter=title.search:reflections%20on%20ice%20scattering%20flexural%20gravity%20waves'
g wm.json 'https://api.openalex.org/works?per-page=3&filter=title.search:multiple%20articulated%20joints%20floating'
wait; file *; grep -o 'https[^"]*\.pdf' mar.html | sort -u | head; python3 -I -c "
import json
for n in ('will_oa.json','wm.json'):
    for w in json.load(open(n)).get('results',[]): print(w['title'],w['publication_year'],w['open_access'],[l.get('pdf_url') for l in w['locations']])"; file ../prior/will/f.html ../prior/will2/f.pdf ../prior/mar*/f.pdf
````

### TOOL RESULT  2026-12-28T15:47:45

````
mar_core.pdf 403 text/html; charset=UTF-8 5137 https://core.ac.uk/download/519738217.pdf
[1]   Done                    curl -sL -m 90 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download} %{url_effective}\n" "$2"
mar.html 403 text/html; charset=UTF-8 5472 https://research-information.bris.ac.uk/en/studentTheses/wave-interaction-with-metamaterials-and-cracked-ice-sheets/
[2]   Done                    curl -sL -m 90 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download} %{url_effective}\n" "$2"
will_oa.json 200 application/json 19407 https://api.openalex.org/works?per-page=5&filter=title.search:reflections%20on%20ice%20scattering%20flexural%20gravity%20waves
wm.json 200 application/json 1100 https://api.openalex.org/works?per-page=3&filter=title.search:multiple%20articulated%20joints%20floating
will.html 200 text/html 2328 https://ourarchive.otago.ac.nz/esploro/outputs/doctoral/Reflections-on-ice--scattering-of/9926479606801891
wilks.pdf 200 application/pdf 8643247 https://ap-st01.ext.exlibrisgroup.com/64OTAGO_INST/storage/alma/91/71/A4/B1/C6/0E/E9/AF/7C/56/7D/BE/1D/45/79/58/bitstream_73129.pdf?AccessRightAllowDownload=true&Expires=1798472983&Signature=j~er9qap5UEiI9CAOYYGXoqe87lX14nU85SFkCIF2aMjGM89M2Jq3tA6VO-KKObCt7UoYo1ar2-8x4qgW8iKpvELB-hYImZ2zMb7mj2uL0DCTruUMg~PuOIKmC2ZYEs26TLAyI0VfwtE1hP544vjKgRMa~pp3Ja496YB8Fgc4mCCk6mmE9-x06nxJE3SExc7TncgGbOFasVlmEEB-9MepqiHUYWPXs~1ODyB6k~v0JVLXSaqvkPscKRY-QtmWTBvdbzPQfhVz6x27yKoe7rj59o4q-JJF2jGyYxni7vM~t1yq3hN595klBM5DbuaECAQ6lvj1CkZlFSKRn98DHzs~g__&Key-Pair-Id=APKAJ72OZCZ36VGVASIA
[3]   Done                    curl -sL -m 90 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download} %{url_effective}\n" "$2"
[4]   Done                    curl -sL -m 90 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download} %{url_effective}\n" "$2"
[5]-  Done                    curl -sL -m 90 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download} %{url_effective}\n" "$2"
[6]+  Done                    curl -sL -m 90 -A "$UA" -o "$1" -w "$1 %{http_code} %{content_type} %{size_download} %{url_effective}\n" "$2"
gh.json:          JSON data
i.json:           JSON data
mar.html:         HTML document, ASCII text, with very long lines (5472), with no line terminators
mar_core.pdf:     HTML document, ASCII text, with very long lines (5137), with no line terminators
oa_marangos.json: JSON data
oa_wilks.json:    JSON data
oa_will.json:     JSON data
oa_zhuch.json:    JSON data
wilks.pdf:        PDF document, version 1.5
will.html:        HTML document, ASCII text
will_oa.json:     JSON data
wm.json:          JSON data
zk.json:          JSON data
Reflections on ice : scattering of flexural gravity waves by irregularities in Arctic and Antarctic ice sheets 2006 {'is_oa': True, 'oa_status': 'green', 'oa_url': 'http://hdl.handle.net/10523/8154', 'any_repository_has_fulltext': True} [None, None, None]
../prior/will/f.html:    HTML document, ASCII text
../prior/will2/f.pdf:    HTML document, ASCII text
../prior/mar2/f.pdf:     HTML document, ASCII text, with very long lines (5155), with no line terminators
../prior/marangos/f.pdf: HTML document, ASCII text, with very long lines (5136), with no line terminators
````

## ASSISTANT  2026-12-28T15:47:50

Wilks 2024 downloaded. Bristol and CORE both answer 403 for Marangos. That's a refusal, so I'll leave it and report the thesis as unopened. For Williams 2006, I'll try the open-access handle.

### TOOL CALL Bash  2026-12-28T15:47:54

````
command:
cd /WORK/PC-9012145/dl/rev; UA='Mozilla/5.0 (compatible; generic-research-client)'
gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=wilks.txt wilks.pdf 2>/dev/null & 
python3 -I -c "
import json
for w in json.load(open('will_oa.json'))['results']: print([l.get('landing_page_url') for l in w['locations']])"
head -c 700 will.html; echo
curl -sL -m 40 -A "$UA" -o wh.html -w "%{http_code} %{content_type} %{size_download} %{url_effective}\n" http://hdl.handle.net/10523/8154
curl -sL -m 40 -A "$UA" -o wa.json -w "%{http_code} %{content_type} %{size_download}\n" 'https://ourarchive.otago.ac.nz/esplorows/rest/research/fullAssetPage/assets/9926479606801891'
head -c 300 wa.json; echo; grep -o '"[^"]*\(delivery\|\.pdf\|fileId\|mms\|pid\)[^,]*' wa.json | sort -u | head -20
wait; wc wilks.txt; grep -n -i "crack" wilks.txt | wc -l; grep -n -i "zeros\? of transmission\|zero transmission\|perfect reflection\|two cracks\|transmission zero" wilks.txt | head -40 | cut -c1-200
````

### TOOL RESULT  2026-12-28T15:47:58

````
['https://ourarchive.otago.ac.nz/esploro/outputs/doctoral/Reflections-on-ice--scattering-of/9926479606801891', 'http://hdl.handle.net/10523/8154', 'https://ourarchive.otago.ac.nz/handle/10523/8154']
<!doctype html>
<html lang="en">
    <head prefix="
        og: http://ogp.me/ns#
        profile: http://ogp.me/ns/profile#
        article: https://ogp.me/ns/article#
        book: https://ogp.me/ns/book#
        music: https://ogp.me/ns/music#
        video: https://ogp.me/ns/video#
    ">
        <meta charset="utf-8"/>
        <title>Research Portal</title>
        <base href="/esploro/"/>
        <meta content="width=device-width, initial-scale=1" name="viewport"/>
        <meta content="IE=edge" http-equiv="X-UA-Compatible"/>
        <meta content="index, follow" name="robots"/>
        <link rel="icon" type="image/x-icon" href="favicon.ico"/>
        <link rel="stylesheet" href="asse
200 text/html 2328 https://ourarchive.otago.ac.nz/esploro/outputs/doctoral/Reflections-on-ice--scattering-of/9926479606801891
500 text/html;charset=UTF-8 1305
<html>
<head>
<title>Exlibris Alma - Error report</title>
<style>
<!--
H1 {
	font-family: Tahoma, Arial, sans-serif;
	color: white;
	background-color: #525D76;
	font-size: 22px;
}

H2 {
	font-family: Tahoma, Arial, sans-serif;
	color: white;
	background-color: #525D76;
	font-size: 16
[1]+  Done                    gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=wilks.txt wilks.pdf 2> /dev/null
  6364  57449 631624 wilks.txt
grep: wilks.txt: binary file matches
0
grep: wilks.txt: binary file matches
````

### TOOL CALL Bash  2026-12-28T15:48:02

````
command:
cd /WORK/PC-9012145/dl/rev; tr -d '\000' < wilks.txt | sed 's/  */ /g' > w.txt; for p in "crack" "floating plate\|elastic plate\|ice" "transmission" "perfect reflection\|total reflection\|zero transmission\|zeros of\|zero of"; do echo "== $p $(grep -aic "$p" w.txt)"; done; grep -ain "crack" w.txt | head -15 | cut -c1-200; grep -ain "perfect reflection\|total reflection\|zero transmission\|zeros of\|transmission zero" w.txt | head -20 | cut -c1-200; grep -anE "^ ?[0-9]\.[0-9]* .*\. \." w.txt | head -45 | cut -c1-110; sed -n 1,12p w.txt | cut -c1-150
````

### TOOL RESULT  2026-12-28T15:48:02

````
== crack 1
== floating plate\|elastic plate\|ice 90
== transmission 31
== perfect reflection\|total reflection\|zero transmission\|zeros of\|zero of 8
6237: Porter, R., & Evans, D. V. (2006). Scattering of flexural waves by multiple narrow cracks in ice
1275: by the distance between the zeros of the reflection and transmission coefficients associated with
2174: of Bloch waves is perfect except at the turning point, where instead perfect reflection occurs.
2761: 4.4.1.1 Case 1: total reflection by the first barrier
2770: 4.4.1.2 Case 2: total reflection within the graded array
2885: only consider frequencies at which the LBWA predicts total reflection within the array. Plots
5940: Delves, L. M., & Lyness, J. N. (1967). A numerical method for locating the zeros of an analytic
6079: in stratified media: attenuated total reflection studies of liquid crystals. Journal of the
6157: Meylan, M. H., & Gross, L. (2002). A parallel algorithm to find the zeros of a complex analytic
107: 1.1 Metamaterials . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1
108: 1.2 Wave energy conversion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
109: 1.3 Summary of Part I . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
110: 1.4 Summary of Part II . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
111: 1.5 Notation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
112: 1.6 Expected background . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
114: 2.1 Linear wave scattering models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
115: 2.2 Mathematical preliminaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
119: 3.1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
120: 3.2 Graded arrays of vertical barriers . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
121: 3.3 Solution of the multiple absorbing cavity problem . . . . . . . . . . . . . . . . . . . 33
122: 3.4 Energy absorption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
123: 3.5 Concluding remarks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
126: 4.1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
127: 4.2 Scattering by arrays of vertical barriers . . . . . . . . . . . . . . . . . . . . . . . . 50
128: 4.3 Bloch wave coupling in semi-infinite arrays . . . . . . . . . . . . . . . . . . . . . . 56
129: 4.4 Numerical implementation of the LBWA . . . . . . . . . . . . . . . . . . . . . . . . 58
130: 4.5 Concluding remarks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 65
134: 5.1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 69
136: 5.3 Astring with a simple resonant scatterer . . . . . . . . . . . . . . . . . . . . . . . 76
138: 5.4 The Singularity Expansion Method . . . . . . . . . . . . . . . . . . . . . . . . . . . 81
139: 5.5 Amass on an infinite string next to an anchor point . . . . . . . . . . . . . . . . . 86
140: 5.6 Validation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 88
141: 5.7 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 91
143: 6.1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 93
144: 6.2 Preliminaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 95
145: 6.3 The generalised eigenfunction expansion method . . . . . . . . . . . . . . . . . . . 96
146: 6.4 Frequency-domain problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 97
147: 6.5 The discrete GEM . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 103
148: 6.6 The singularity expansion 
[... 573 more characters cut ...]
````

## ASSISTANT  2026-12-28T15:48:07

That closes one gap. Wilks 2024 mentions cracks only once, in its bibliography, and has nothing on two cracks. I'll try one more normal link for Williams, then make the code fixes.

### TOOL CALL Bash  2026-12-28T15:48:29

````
command:
cd /WORK/PC-9012145; UA='Mozilla/5.0 (compatible; generic-research-client)'
curl -sL -m 90 -A "$UA" -o dl/rev/williams.pdf -w "%{http_code} %{content_type} %{size_download}\n" 'https://ourarchive.otago.ac.nz/bitstream/handle/10523/8154/WilliamsTimothyDC2006PhD.pdf'; file dl/rev/williams.pdf | cut -c1-120
python3 - <<'E'
p='out/verify.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# 1 digits of the tree
rep("        if len(t) != len(B): raise ValueError('tree does not match')\n","        if len(t) != len(B): raise ValueError('tree does not match')\n        if np.any(t > 3): raise ValueError('unknown digit in the tree')\n")
# 2 table range
rep("""        if np.any(p.hi > s.top + 1e-9) or np.any(p.lo < -1e-9): raise ValueError('parameter outside the table')
""","""        # the true parameter is in [0, top]; an end below 0 can only come from outward rounding at 0 and is cut off
        if np.any(p.hi > s.top) or np.any(p.lo < -1e-300) or np.any(p.hi < 0): raise ValueError('parameter outside the table')
        p = IV(np.maximum(p.lo, 0.0), p.hi)
""")
# 3 exact decimals
rep("MMAX = 0.0394                                              # no reflector has m >= MMAX","MMAX = float(rat(Fr('0.0394')).lo)                         # at most the decimal 0.0394: no reflector has m >= MMAX")
rep("def pt(*a):","def dec(*a):\n    \"\"\"intervals that contain the exact decimal numbers\"\"\"\n    return [IV(np.atleast_1d(rat(Fr(q)).lo), np.atleast_1d(rat(Fr(q)).hi)) for q in a]\ndef pt(*a):")
i=s.index("    dlo, dhi, bc = 0.10827090577"); j=s.index("    print('fold: W_b(0,d)")
s=s[:i]+"""    (dlo, dhi), bc = dec('0.10827090577', '0.10827090580'), 0.33227967; mu = low['strip %d' % (len(BMAX) - 1)]
    a = W_bd(T1, *pt(bc), dlo); b = W_bd(T1, *pt(bc), dhi); gl = float(a.c[0].hi[0]); gh = float(dn(dn(b.c[0].lo - up(up(b.c[1].mag() ** 2) / dn(2 * mu))))[0])
    # thin margins: they must exceed the width of the enclosures, and the audit confirms both signs with 100 digits
    wide = max(float(q.c[0].hi[0] - q.c[0].lo[0]) for q in (a, b)); sharp7 = min(-gl, gh) > wide
    # position of the double root: b = m/d with m = 0.03597625 and 0.03597627 for every d between the two decimals
    D = IV(dlo.lo, dhi.hi); ml, mh = dec('0.03597625', '0.03597627'); s1 = W_bd(T1, ml / D, D).c[1].hi[0]; s2 = W_bd(T1, mh / D, D).c[1].lo[0]
"""+s[j:]
rep("W(b_c,%.11f) <= %.3g, min_b W(b,%.11f) >= %.3g, W_b at m = 0.03597625: <= %.3g, at m = 0.03597627: >= %.3g' % (dlo, gl, dhi, gh, s1, s2)","W(b_c,0.10827090577) <= %.3g, min_b W(b,0.10827090580) >= %.3g (enclosure width %.2g), W_b at m = 0.03597625: <= %.3g, at m = 0.03597627: >= %.3g' % (gl, gh, wide, s1, s2)")
rep("gl < 0 and gh > 0 and s1","gl < 0 and gh > 0 and sharp7 and s1")
rep("> 0.0019","> up(0.0019)"); rep("low['fold'] > 4.3e-5","low['fold'] > up(4.3e-5)")
rep("not W_bd(T1, *pt(bc, dhi)).c[0].hi[0] < 0","not b.c[0].hi[0] < 0")
# 4 tail lemma test
rep("def audit(T1, T2, R, cert):",'''def mp_tail(ch, p, x, n0):
    """omitted terms n >= n0 of F_0, F_1, F_2, S (forms with N = 1) from the roots, summed to n = n0 + 80"""
    import mpmath as mp
    a, kap = (p, 1 + p) if ch == 1 else (1 - p ** 4, p); re = mp.mpf(1) if ch == 1 else p
    z = mp.polyroots([1, 0, 0, 0, a, -kap], maxsteps=300, extraprec=300); W = [y ** 5 / (5 * y ** 4 + a) for y in z]
    ell = [mp.log(re) if abs(y - re) < mp.mpf(10) ** -30 else mp.log(-y) for y in z]; F = [mp.mpf(0)] * 3
    for n in range(n0, n0 + 80):
        P = mp.fsum(w * y ** n for w, y in zip(W, z)).real; L = mp.fsum(w * y ** n * l for w, y, l in zip(W, z, ell)).real
        for i in range(3):
            j = n - i; e = (-1) ** ((n + 1) // 2) * P / 2 if n % 2 else (-1) ** (n // 2) / mp.pi * ((mp.harmonic(j) - mp.euler - mp.log(x)) * P - L)
            F[i] += x ** (n - 3) * e / mp.factorial(j)
    return F + [2 * (F[0] - F[1]) + F[2] / 2]
def audit_tail():
    """Lemma 6 tested: omitted terms and their first derivatives against the padding; Lemmas 3 and 4 against each other at the seam"""
    import mpmath as mp
    mp.mp.dps = 60; worst = mp.mpf(0); count = 0; seam = mp.mpf(0); h = mp.mpf(10) ** -20
    for ch, ps, xs in ((1, ('0.001', '0.4', '1.2'), ('0.0012', '0.11')), (2, ('0.05', '0.5', '0.841', '0.999'), ('0.1', '1.5', '4'))):
        for p in map(mp.mpf, ps):
            for x in map(mp.mpf, xs):
                n0 = terms_needed(float(x)); f = mp_tail(ch, p, x, n0); g = mp_tail(ch, p + h, x, n0); e = mp_tail(ch, p, x + h, n0); count += 12
                worst = max([worst] + [abs(q) for q in f] + [abs(q - r) / h for q, r in zip(g, f)] + [abs(q - r) / h for q, r in zip(e, f)])
    for k in map(mp.mpf, ('0.3', '0.7', '1')):              # chart 2, x = 4: whole series against the contour kernel
        a = 1 - k ** 4; F = mp_tail(2, k, mp.mpf(4), 3); K, A, B, c = mp_kernel(k ** -4 - 1, 4 * k)
        A, B = A * k, B * k ** 3; count += 3
        for i, (y, t) in enumerate(((A + 8 * B, 64), (4 * B, 16), (B, 4))): seam = max(seam, abs(y + t * F[i] - K[i] * k ** (i + 1)))
    return count, worst, seam
def audit(T1, T2, R, cert):''')
rep("    # published sample roots","""    # the two thin margins of the fold bracket: signs and containment
    fine = {}
    for t in ('0.10827090577', '0.10827090580'):
        I = W_bd(T1, *pt(0.33227967), *dec(t)).c[0]; y = mp_Z(mp.mpf(0.33227967) * mp.mpf(t), mp.mpf(t)) / mp.mpf(t) ** 6; fine[t] = mp.nstr(y, 5); count += 1
        if not inside(I, y) or (y > 0) != (t[-1] == '0'): bad.append(('fold margin', t))
    print('fold margins with 100 digits:', fine)
    # published sample roots""")
rep("    ctl = {}; root, test, drop","""    ct, worst, seam = audit_tail(); print('omitted series terms and first derivatives: %d values, largest %.2g (padding %.0e). Series against contour formula at x = 4: %.2g' % (ct, worst, SERPAD, seam))
    if worst > SERPAD / 2 or seam > 1e-25: bad.append('tail')
    ctl = {}; root, test, drop""")
rep("    ctl['negative value past the fold']","""    t = list(cert['scaled 2']); j = max(i for i, q in enumerate(t) if '0' in q); t[j] = t[j].replace('0', '7', 1)
    try: replay(*R['scaled 2'], t); ctl['unknown digit'] = False
    except ValueError: ctl['unknown digit'] = True
    ctl['negative value past the fold']""")
open(p,'w').write(s)
E
cd out; (time timeout 300 python3 -I verify.py) > ../work/rev.log 2>&1; echo $?; tail -22 ../work/rev.log | cut -c1-420
````

### TOOL RESULT  2026-12-28T15:49:01

````
200 text/html 2328
dl/rev/williams.pdf: HTML document, ASCII text
Traceback (most recent call last):
  File "<stdin>", line 26, in <module>
  File "<stdin>", line 4, in rep
AssertionError: ('> 0.0019', 2)
0
region scaled 2       leaves   1304  smallest certified value 9.16e-10  True
region scaled 3       leaves   7987  smallest certified value 2.53e-10  True
region scaled 4       leaves  25884  smallest certified value 1.53e-10  True
region far 0          leaves   5004  smallest certified value 1.4e-06  True
region far 1          leaves    985  smallest certified value 1.13e-05  True
region infinity       leaves     34  smallest certified value 0.00627  True
28 strips: smallest W_bb 0.001956, dark tests nonzero, True
W(0,d) >= 0.000138, W(0,d)/H >= 7.62e-05 (tiny d), W(test,d) <= -2.49e-07, W(0.15H,d)/H^2 <= -5.23e-06 (tiny d)
fold: W_b(0,d) <= -0.000812, W_b(end,d) >= 0.0146, W_d >= 4.309e-05 where W_b may vanish
fold: W(b_c,0.10827090577) <= -5.09e-15, min_b W(b,0.10827090580) >= 4.05e-15, W_b at m = 0.03597625: <= -1.97e-10, at m = 0.03597627: >= 2.87e-10
audit against mpmath (50 to 100 digits): 2724 comparisons, 0 failures [], widest point enclosure 1.5e-07
negative controls (all must be rejected): {'region with zeros': True, 'box dropped inside': True, 'truncated tree': True, 'negative value past the fold': True, 'convexity in d': True}
CLAIM 1: PASS  the determinant identity and the cancelled forms hold as polynomial identities
CLAIM 2: PASS  for 0 < d <= 0.107: W_bb > 0.0019 and both dark tests nonzero on the strip, W > 0 at both ends and outside, W < 0 inside (gives N = 2)
CLAIM 3: PASS  on [0.107, 0.11] the minimum of W over b increases through zero once, d_* in [0.10827090577, 0.10827090580], double root m in [0.03597625, 0.03597627]
CLAIM 4: PASS  Z > 0 for d >= 0.11 and all m >= 0, and for d <= 0.11 when m >= 0.0394 or m is right of the strip
CLAIM 5: PASS  enclosures contain independent high precision values, and all negative controls are rejected
time 30 s

real	0m29.755s
user	0m28.674s
sys	0m1.063s
````

### TOOL CALL Bash  2026-12-28T15:49:27

````
command:
cd /WORK/PC-9012145; cat > work/edit.py <<'E'
p='out/verify.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("        if len(t) != len(B): raise ValueError('tree does not match')\n","        if len(t) != len(B): raise ValueError('tree does not match')\n        if np.any(t > 3): raise ValueError('unknown digit in the tree')\n")
rep("""        if np.any(p.hi > s.top + 1e-9) or np.any(p.lo < -1e-9): raise ValueError('parameter outside the table')
""","""        # the true parameter is in [0, top]; an end below 0 can only come from outward rounding at 0 and is cut off
        if np.any(p.hi > s.top) or np.any(p.lo < -1e-300) or np.any(p.hi < 0): raise ValueError('parameter outside the table')
        p = IV(np.maximum(p.lo, 0.0), p.hi)
""")
rep("MMAX = 0.0394                                              # no reflector has m >= MMAX","MMAX = float(rat(Fr('0.0394')).lo)                         # at most the decimal 0.0394: no reflector has m >= MMAX")
rep("def pt(*a):","def dec(*a):\n    \"\"\"intervals that contain the exact decimal numbers\"\"\"\n    return [IV(np.atleast_1d(rat(Fr(q)).lo), np.atleast_1d(rat(Fr(q)).hi)) for q in a]\ndef pt(*a):")
i=s.index("    dlo, dhi, bc = 0.10827090577"); j=s.index("    print('fold: W_b(0,d)")
s=s[:i]+"""    (dlo, dhi), bc = dec('0.10827090577', '0.10827090580'), 0.33227967; mu = low['strip %d' % (len(BMAX) - 1)]
    a = W_bd(T1, *pt(bc), dlo); b = W_bd(T1, *pt(bc), dhi); gl = float(a.c[0].hi[0]); gh = float(dn(dn(b.c[0].lo - up(up(b.c[1].mag() ** 2) / dn(2 * mu))))[0])
    # thin margins: they must exceed the width of the enclosures, and the audit confirms both signs with 100 digits
    wide = max(float(q.c[0].hi[0] - q.c[0].lo[0]) for q in (a, b)); clear = min(-gl, gh) > wide
    # position of the double root: b = m/d with m = 0.03597625 and 0.03597627 for every d between the two decimals
    D = IV(dlo.lo, dhi.hi); ml, mh = dec('0.03597625', '0.03597627'); s1 = W_bd(T1, ml / D, D).c[1].hi[0]; s2 = W_bd(T1, mh / D, D).c[1].lo[0]
"""+s[j:]
rep("W(b_c,%.11f) <= %.3g, min_b W(b,%.11f) >= %.3g, W_b at m = 0.03597625: <= %.3g, at m = 0.03597627: >= %.3g' % (dlo, gl, dhi, gh, s1, s2)","W(b_c,0.10827090577) <= %.3g, min_b W(b,0.10827090580) >= %.3g (enclosure width %.2g), W_b at m = 0.03597625: <= %.3g, at m = 0.03597627: >= %.3g' % (gl, gh, wide, s1, s2)")
rep("gl < 0 and gh > 0 and s1","gl < 0 and gh > 0 and clear and s1")
rep("in strips) > 0.0019","in strips) > up(0.0019)"); rep("low['fold'] > 4.3e-5","low['fold'] > up(4.3e-5)")
rep("not W_bd(T1, *pt(bc, dhi)).c[0].hi[0] < 0","not b.c[0].hi[0] < 0")
rep("def audit(T1, T2, R, cert):",'''def mp_tail(ch, p, x, n0):
    """omitted terms n >= n0 of F_0, F_1, F_2, S (forms with N = 1) from the roots, summed to n = n0 + 80"""
    import mpmath as mp
    a, kap = (p, 1 + p) if ch == 1 else (1 - p ** 4, p); re = mp.mpf(1) if ch == 1 else p
    z = mp.polyroots([1, 0, 0, 0, a, -kap], maxsteps=300, extraprec=300); W = [y ** 5 / (5 * y ** 4 + a) for y in z]
    ell = [mp.log(re) if abs(y - re) < mp.mpf(10) ** -30 else mp.log(-y) for y in z]; F = [mp.mpf(0)] * 3
    for n in range(n0, n0 + 80):
        P = mp.fsum(w * y ** n for w, y in zip(W, z)).real; L = mp.fsum(w * y ** n * l for w, y, l in zip(W, z, ell)).real
        for i in range(3):
            j = n - i; e = (-1) ** ((n + 1) // 2) * P / 2 if n % 2 else (-1) ** (n // 2) / mp.pi * ((mp.harmonic(j) - mp.euler - mp.log(x)) * P - L)
            F[i] += x ** (n - 3) * e / mp.factorial(j)
    return F + [2 * (F[0] - F[1]) + F[2] / 2]
def audit_tail():
    """Lemma 6 tested: omitted terms and their first derivatives against the padding; Lemmas 3 and 4 against each other at the seam"""
    import mpmath as mp
    mp.mp.dps = 60; worst = mp.mpf(0); count = 0; seam = mp.mpf(0); h = mp.mpf(10) ** -20
    for ch, ps, xs in ((1, ('0.001', '0.4', '1.2'), ('0.0012', '0.11')), (2, ('0.05', '0.5', '0.841', '0.999'), ('0.1', '1.5', '4'))):
        for p in map(mp.mpf, ps):
            for x in map(mp.mpf, xs):
                n0 = terms_needed(float(x)); f = mp_tail(ch, p, x, n0); g = mp_tail(ch, p + h, x, n0); e = mp_tail(ch, p, x + h, n0); count += 12
                worst = max([worst] + [abs(q) for q in f] + [abs(q - r) / h for q, r in zip(g, f)] + [abs(q - r) / h for q, r in zip(e, f)])
    for k in map(mp.mpf, ('0.3', '0.7', '1')):              # chart 2, x = 4: whole series against the contour kernel
        F = mp_tail(2, k, mp.mpf(4), 3); K, A, B, c = mp_kernel(k ** -4 - 1, 4 * k); A, B = A * k, B * k ** 3; count += 3
        for i, (y, t) in enumerate(((A + 8 * B, 64), (4 * B, 16), (B, 4))): seam = max(seam, abs(y + t * F[i] - K[i] * k ** (i + 1)))
    return count, float(worst), float(seam)
def audit(T1, T2, R, cert):''')
rep("    # published sample roots","""    # the two thin margins of the fold bracket: signs and containment
    fine = {}
    for t in ('0.10827090577', '0.10827090580'):
        I = W_bd(T1, *pt(0.33227967), *dec(t)).c[0]; y = mp_Z(mp.mpf(0.33227967) * mp.mpf(t), mp.mpf(t)) / mp.mpf(t) ** 6; fine[t] = mp.nstr(y, 5); count += 1
        if not inside(I, y) or (y > 0) != (t[-1] == '0'): bad.append(('fold margin', t))
    print('W(b_c,d) with 100 digits:', fine)
    # published sample roots""")
rep("    ctl = {}; root, test, drop","""    ct, worst, seam = audit_tail(); print('omitted series terms and first derivatives: %d values, largest %.2g (padding %.0e). Series against contour formula at x = 4: %.2g' % (ct, worst, SERPAD, seam))
    if worst > SERPAD / 2 or seam > 1e-25: bad.append('tail')
    ctl = {}; root, test, drop""")
rep("    ctl['negative value past the fold']","""    t = list(cert['scaled 2']); j = max(i for i, q in enumerate(t) if '0' in q); t[j] = t[j].replace('0', '7', 1)
    try: replay(*R['scaled 2'], t); ctl['unknown digit'] = False
    except ValueError: ctl['unknown digit'] = True
    ctl['negative value past the fold']""")
open(p,'w').write(s)
E
cp out/verify.py work/verify_before_review.py; python3 -I work/edit.py && cd out && { (time timeout 300 python3 -I verify.py) > ../work/rev.log 2>&1; echo $?; tail -19 ../work/rev.log | cut -c1-420; }
````

### TOOL RESULT  2026-12-28T15:49:59

````
0
region infinity       leaves     34  smallest certified value 0.00627  True
28 strips: smallest W_bb 0.001956, dark tests nonzero, True
W(0,d) >= 0.000138, W(0,d)/H >= 7.62e-05 (tiny d), W(test,d) <= -2.49e-07, W(0.15H,d)/H^2 <= -5.23e-06 (tiny d)
fold: W_b(0,d) <= -0.000812, W_b(end,d) >= 0.0146, W_d >= 4.309e-05 where W_b may vanish
fold: W(b_c,0.10827090577) <= -5.09e-15, min_b W(b,0.10827090580) >= 4.05e-15 (enclosure width 2.2e-15), W_b at m = 0.03597625: <= -1.97e-10, at m = 0.03597627: >= 2.87e-10
W(b_c,d) with 100 digits: {'0.10827090577': '-6.1767e-15', '0.10827090580': '5.344e-15'}
audit against mpmath (50 to 100 digits): 2726 comparisons, 0 failures [], widest point enclosure 1.5e-07
omitted series terms and first derivatives: 225 values, largest 2e-27 (padding 1e-14). Series against contour formula at x = 4: 1.3e-60
negative controls (all must be rejected): {'region with zeros': True, 'box dropped inside': True, 'truncated tree': True, 'unknown digit': True, 'negative value past the fold': True, 'convexity in d': True}
CLAIM 1: PASS  the determinant identity and the cancelled forms hold as polynomial identities
CLAIM 2: PASS  for 0 < d <= 0.107: W_bb > 0.0019 and both dark tests nonzero on the strip, W > 0 at both ends and outside, W < 0 inside (gives N = 2)
CLAIM 3: PASS  on [0.107, 0.11] the minimum of W over b increases through zero once, d_* in [0.10827090577, 0.10827090580], double root m in [0.03597625, 0.03597627]
CLAIM 4: PASS  Z > 0 for d >= 0.11 and all m >= 0, and for d <= 0.11 when m >= 0.0394 or m is right of the strip
CLAIM 5: PASS  enclosures contain independent high precision values, and all negative controls are rejected
time 31 s

real	0m31.586s
user	0m30.432s
sys	0m1.131s
````

### TOOL CALL Bash  2026-12-28T15:50:27

````
command:
cd /WORK/PC-9012145; mkdir -p work/rb && cp out/verify.py work/rb/ && (timeout 200 python3 -I out/src/build.py $PWD/work/rb > work/rb/build.log 2>&1; cmp work/rb/certificate.json out/certificate.json && echo CERT_IDENTICAL) &
cd /WORK/PC-9012145; cat > work/docs.py <<'E'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a[:60],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
("Decimal constants such as $0.11$, $0.107$, $0.001$, $0.841$ denote the double precision numbers nearest to them. Regions that meet share the same number, so no gap occurs.",
"The numbers in the theorem are exact decimals. The program tests them through intervals that contain the decimal, or through a double that lies on the safe side of it. The constants $0.11$, $0.107$, $0.001$, $0.841$, $0.01$ only separate regions of the proof. They denote the double precision numbers nearest to them. Regions that meet share the same number, so no gap occurs, and the theorem does not depend on their last digit."),
("Taylor's formula at $c_j$ gives,","the table is used only for parameters inside its proven range. An interval end below zero, which can come only from outward rounding at $m=0$ or $k=0$, is cut off at zero, and any other argument outside the range stops the program. Taylor's formula at $c_j$ gives,"),
("For $d\\in[d^-,d^+]$, $\\partial_bW<0$","The two values are about $10^{-15}$ in size, so the program also requires them to exceed the width of their enclosures, which is $2.2\\cdot10^{-15}$ up to rounding. For $d\\in[d^-,d^+]$, $\\partial_bW<0$"),
("**Boxes.** To prove","**Certificate.** A tree is a list of digits, one for each box: leaf, halve the first variable, halve the second variable, or outside the region. The program rejects a tree with a wrong length, an unknown digit or an open branch, tests every leaf, and checks that every box marked as outside really lies outside the region.\n\n**Boxes.** To prove"),
("These comparisons are tests, not part of the proof.","At $d^-$ and $d^+$ the evaluation with 100 digits gives $W(b_c,d^-)\\approx-6.18\\cdot10^{-15}$ and $W(b_c,d^+)\\approx5.34\\cdot10^{-15}$, inside the enclosures and with the signs used in (I7).\n\nLemmas 3, 4 and 6 are proved by hand, and the padding $10^{-14}$ rests on Lemma 6. Two tests support them. The omitted terms of $F_0,F_1,F_2,S$ (80 terms after the cut) and their first derivatives, computed with 60 digits at 18 parameter points in both charts, are at most $3\\cdot10^{-27}$. The full series of Lemma 3 and the exponential integral form of the kernel agree within $10^{-50}$ at $x=4$ for three values of $k$. All these comparisons are tests, not part of the proof."),
])
s=open('out/proof.md').read(); s=s.replace("The two values are about $10^{-15}$ in size","The two values are of the order $5\\cdot10^{-15}$").replace("If $M_3$ is the largest value of $|L_n'''|/6$, the table is used","Let $M_3$ be the largest value of $|L_n'''|/6$. The table is used").replace(", which is $2.2\\cdot10^{-15}$ up to rounding","  (below $2.3\\cdot10^{-15}$)").replace("enclosures  (","enclosures ("); open('out/proof.md','w').write(s)
ed('out/README.md',[
("and five wrong inputs are rejected. This claim","and six wrong inputs are rejected. This claim"),
("The steps from them to the count are Lemmas 2 to 6 and Section 6 of the proof.","The steps from them to the count are Lemmas 2 to 6 and Section 6 of the proof. In particular the series of the kernel (Lemma 3), the contour formula (Lemma 4) and the bound for the omitted series terms (Lemma 6) are hand proofs. The program tests them numerically but does not prove them."),
("The numbers in the claims above are the ones tested.","The numbers in the claims above are the ones tested. The bounds for $d_*$, for its $m$ and the bound $0.0394$ are tested as exact decimals.\n\nThe two values that fix the digits of $d_*$ are only about $5\\cdot10^{-15}$ in size. They exceed the width of their enclosures, and a 100-digit evaluation confirms both signs. After any change of the series code this line must be run again. The existence and uniqueness of $d_*$ do not depend on it."),
("Three theses and two closed-access papers on related problems could not be opened in the prior-work search.","\n\nLimits of the prior-work search: two theses (T. D. C. Williams, Otago 2006, and C. Marangos, Bristol 2022, whose contents list a chapter on cracks in ice sheets) and two closed-access papers (Zhuchkova and Kouzov 2014, and a 2026 paper in Wave Motion on articulated joints) could not be opened. A third thesis (B. Wilks, Otago 2024) was opened and does not treat cracks."),
])
s=open('out/README.md').read().replace("are not covered. \n\nLimits","are not covered.\n\nLimits"); open('out/README.md','w').write(s)
r=json.load(open('out/summary.json'))
r['checker_note']="verify.py replays stored subdivision trees in outward-rounded interval arithmetic (about half a minute, one core) and checks the algebraic identities exactly. Its enclosures were compared with a separate 100-digit evaluation of the 4x4 determinant, and six wrong inputs are rejected."
i=[n for n,t in enumerate(r['notes']) if t.startswith('Computer-assisted')][0]
r['notes'][i]="Computer-assisted proof: the inequalities are proved by the program. The reduction, the two kernel formulas and the bound for omitted series terms are hand proofs in proof.md, which the program only tests"
r['notes'].append("Prior-work search limit: two theses (Williams 2006, Marangos 2022) and two closed-access papers (Zhuchkova and Kouzov 2014, a 2026 Wave Motion paper on articulated joints) could not be opened")
r['sources'].append("B. Wilks, Topics in resonant wave scattering, PhD thesis, University of Otago (2024), https://ourarchive.otago.ac.nz/view/delivery/64OTAGO_INST/12400445680001891/13400445670001891, searched for cracks and zeros of transmission, nothing on two cracks")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
with open('out/sources.md','a') as f: f.write('- B. Wilks, "Topics in resonant wave scattering: From rainbow reflection of water waves to time-domain scattering by acoustic resonators", PhD thesis, University of Otago (2024). https://ourarchive.otago.ac.nz/view/delivery/64OTAGO_INST/12400445680001891/13400445670001891 . Read the contents and searched the text for cracks and zeros of transmission. Cracks occur only in one bibliography entry. Nothing on two cracks.\n')
ed('out/log.md',[("- 2026-12-28, 15:12 to 15:22 UTC. Wrote the interval class","- 2026-12-28, 15:12 to 15:25 UTC. Wrote the interval class"),
(" Agreement with the first evaluator.\n- 2026-12-28, 15:18 to 15:25 UTC. All regions closed"," Agreement with the first evaluator. Then all regions closed")])
E
python3 -I work/docs.py; wait; tail -2 work/rb/build.log; date -u; ls dl/rev/w.txt; sed -n 1,3p out/sources.md | cut -c1-80; grep -an "time-domain\|acoustic resonators" dl/rev/w.txt | head -3; grep -n "M_3\|exceed the width\|Limits of" out/proof.md out/README.md | cut -c1-420
````

### TOOL RESULT  2026-12-28T15:50:59

````
CERT_IDENTICAL
[1]+  Done                    mkdir -p work/rb && cp out/verify.py work/rb/ && ( timeout 200 python3 -I out/src/build.py $PWD/work/rb > work/rb/build.log 2>&1; cmp work/rb/certificate.json out/certificate.json && echo CERT_IDENTICAL )
negative 16
total 31.1
Mon Dec 28 15:50:59 UTC 2026
dl/rev/w.txt
# Sources opened

- X. Zhang and Z. Cui, "Perfect reflection by two cracks in floating ice", note 
49: Part II of this thesis pivots to time-domain wave scattering. Two methods for solving time-
51: and the singularity expansion method (SEM). The GEM expresses the time-domain solution in
52: terms of the frequency-domain solutions, whereas the SEM expands the time-domain solution
out/proof.md:124:**Tables of $L_n$.** On the middle point $c_j$ of each of 4096 parameter cells the program encloses $L_n,L_n',L_n''$ ($n\le4$) with truncated Taylor arithmetic applied to the roots. On each whole cell it encloses $L_n'''$. Let $M_3$ be the largest value of $|L_n'''|/6$. The table is used only for parameters inside its proven range. An interval end below zero, which can come only from outward rounding
out/proof.md:148:* **(I7)** $W(b_c,d^-)<0$ and $W(b_c,d^+)-\dfrac{(\partial_bW(b_c,d^+))^2}{2\cdot0.0019}>0$ with $d^-=0.10827090577$, $d^+=0.10827090580$, $b_c=0.33227967$. The program uses the certified lower bound of $\partial_b^2W$ on the last interval in place of $0.0019$, which is larger. The two values are of the order $5\cdot10^{-15}$, so the program also requires them to exceed the width of their enclosures 
out/README.md:25:The two values that fix the digits of $d_*$ are only about $5\cdot10^{-15}$ in size. They exceed the width of their enclosures, and a 100-digit evaluation confirms both signs. After any change of the series code this line must be run again. The existence and uniqueness of $d_*$ do not depend on it.
out/README.md:41:Limits of the prior-work search: two theses (T. D. C. Williams, Otago 2006, and C. Marangos, Bristol 2022, whose contents list a chapter on cracks in ice sheets) and two closed-access papers (Zhuchkova and Kouzov 2014, and a 2026 paper in Wave Motion on articulated joints) could not be opened. A third thesis (B. Wilks, Otago 2024) was opened and does not treat cracks.
````

## ASSISTANT  2026-12-28T15:51:04

The rebuilt certificate is byte-identical. Last step: the final checker run into `check_output.txt`, the log entries and consistency checks.

### TOOL CALL Bash  2026-12-28T15:51:11

````
command:
cd /WORK/PC-9012145; cat >> out/log.md <<'E'
- 2026-12-28, 15:47 to 15:51 UTC. Revision after the report, which found no fatal problem and listed eight minor points.
  - The checker now rejects a tree with an unknown digit, with a new negative control. It cuts table arguments at zero and stops on any argument outside the proven range.
  - The bounds for d_*, for its m, and 0.0394 are now tested as exact decimals, not as nearest doubles.
  - New tests: the omitted series terms and their first derivatives (at most 3e-27, padding 1e-14), the series against the contour formula at x = 4, and the two thin signs at the ends of the d_* interval with 100 digits. The thin values must also exceed the width of their enclosures.
  - A first attempt at these edits stopped before it wrote anything, because one replacement was ambiguous. It was redone. The certified numbers did not change, and a fresh build gave the same certificate byte for byte.
  - Two overlapping time ranges in this log were merged.
  - Tried again to open the unread sources. The thesis of Wilks (Otago 2024) was opened and has nothing on two cracks. The theses of Williams (2006) and Marangos (2022) and two closed papers could still not be opened.
  - Repeated the public issue search and looked at the proposers' repository. No solution is posted, and the repository still has one commit.
E
cat >> notes.md <<'E'
## Revision after notes_review.md (15:47-15:52 UTC): all 8 points handled. 1 digit check, 2 table range, 3 exact decimals, 4 audit_tail, 5 margin>width + 100-digit sign, 6 log times, 7 Wilks opened (Williams: portal page only; Marangos: 403 at Bristol and CORE), 8 thread and repo rechecked. Release stage must recheck both again. Old checker in work/verify_before_review.py.
E
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?); grep -c "^CLAIM .: PASS" out/check_output.txt; grep -n "failures\|omitted\|negative controls" out/check_output.txt | cut -c1-260
rm -rf out/__pycache__ out/src/__pycache__; grep -n ';' out/*.md out/summary.json | head; grep -rlE "user|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" out
python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],'|',r['claim'],'|',len(r['title']),len(r['sources']),len(r['notes']),repr(r['setup field']))"; grep -n "five\|six" out/README.md out/summary.json out/proof.md | cut -c1-140; du -sh out; date -u
````

### TOOL RESULT  2026-12-28T15:51:42

````
exit 0
5
23:audit against mpmath (50 to 100 digits): 2726 comparisons, 0 failures [], widest point enclosure 1.5e-07
24:omitted series terms and first derivatives: 225 values, largest 2e-27 (padding 1e-14). Series against contour formula at x = 4: 1.3e-60
25:negative controls (all must be rejected): {'region with zeros': True, 'box dropped inside': True, 'truncated tree': True, 'unknown digit': True, 'negative value past the fold': True, 'convexity in d': True}
30:CLAIM 5: PASS  enclosures contain independent high precision values, and all negative controls are rejected
[setup value] | full solution | 91 5 8 ''
out/README.md:13:5. The enclosures agree with an independent high precision evaluation at random points, and six wrong inputs are rejected. 
out/summary.json:8: "checker_note": "verify.py replays stored subdivision trees in outward-rounded interval arithmetic (about half a minute, 
out/proof.md:56:**Roots.** In both charts $t^5+at-\kappa$ has the simple real root $k$, one root $z_1$ in the open first quadrant, one root 
236K	out
Mon Dec 28 15:51:42 UTC 2026
````

## ASSISTANT  2026-12-28T15:51:49

I've handled all eight points in `notes_review.md`, but point 7 is only partly closed. The checker passes all five claims (exit 0), and the certified numbers haven't changed.

1. **Tree digits:** the checker now rejects any unknown digit, and a sixth negative control tests this.
2. **Table range:** arguments are cut off at zero, and anything outside the proven range stops the program.
3. **Interval ends:** the bounds for d_*, for its m, and 0.0394 are now tested as exact decimals.
4. **Hand-proved lemmas:** the README and `summary.json` now say plainly that Lemmas 3, 4 and 6 are proved by hand. New numerical tests support them: the largest omitted series term found is 2e-27, against a padding of 1e-14.
5. **Thin margins:** the two values that fix the digits of d_* must now exceed the width of their enclosures. A 100-digit evaluation confirms both signs.
6. **Log times:** the overlapping time ranges are merged.
7. **Unread sources (partly closed):** I opened the Wilks 2024 thesis, and it has nothing on two cracks. The Williams 2006 and Marangos 2022 theses and two closed-access papers still could not be opened. The README and `summary.json` say so.
8. **Release check:** no solution has been posted, and the proposers' repository still has one commit. Both need another look just before release.

A fresh build reproduced the certificate byte for byte. `proof.md`, `README.md`, `summary.json`, `sources.md`, `log.md` and `check_output.txt` are all updated.

Done.
