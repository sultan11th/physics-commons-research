# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91234. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T06:23:13 to 2026-12-28T07:41:39.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T06:23:13

[Instruction text removed. It starts the work on PC-91234 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T06:23:16

````
command:
cd /WORK/PC-9010950; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9010950 | head -40

description:
List the folder and public issues
````

### TOOL CALL Bash  2026-12-28T06:23:16

````
command:
cd /WORK/PC-9010950; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-28T06:23:17

````
Mon Dec 28 06:23:16 UTC 2026
.:
total 168
drwxrwxr-x   7 user user  4096 Dec 28 06:23 .
drwxrwxr-x 985 user user 36864 Dec 28 06:22 ..
drwxrwxr-x   2 user user  4096 Dec 27 20:10 __pycache__
-rw-rw-r--   1 user user  5884 Dec 27 20:11 notes_statement.md
-rw-rw-r--   1 user user  7329 Dec 28 06:18 code_search.md
-rw-rw-r--   1 user user  1131 Dec 27 20:10 deficit.py
-rw-rw-r--   1 user user  1130 Dec 27 20:10 deficit2.py
drwxrwxr-x   6 user user  4096 Dec 28 06:22 dl
-rw-rw-r--   1 user user  1215 Dec 27 20:07 extremal.py
-rw-rw-r--   1 user user  2263 Dec 27 20:08 gaps.py
-rw-rw-r--   1 user user  1153 Dec 27 20:06 hjb.py
drwxrwxr-x   2 user user  4096 Dec 27 20:04 input
drwxrwxr-x   2 user user  4096 Dec 27 20:11 out
-rw-rw-r--   1 user user  5815 Dec 27 20:11 notes_plan.md
-rw-rw-r--   1 user user  6905 Dec 28 06:23 notes_literature.md
-rw-rw-r--   1 user user  1013 Dec 28 06:22 prior_abs.py
-rw-rw-r--   1 user user  1039 Dec 28 06:20 prior_show.py
-rw-rw-r--   1 user user   322 Dec 28 06:21 prior_slow.py
drwxrwxr-x   2 user user  4096 Dec 27 20:10 runs
-rw-rw-r--   1 user user  2102 Dec 27 20:05 search.py
-rw-rw-r--   1 user user   957 Dec 27 20:10 singular.py

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 20:04 .
drwxrwxr-x 7 user user 4096 Dec 28 06:23 ..
-rw-rw-r-- 1 user user    2 Dec 27 20:04 accepted_results.json
-rw-rw-r-- 1 user user 6495 Dec 27 20:04 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 20:04 proposal_comments.md
-rw-rw-r-- 1 user user 7111 Dec 27 20:04 proposal_issue.md
   55  1006  5815 notes_plan.md
   57  1115  5884 notes_statement.md
   42  1110  6905 notes_literature.md
  154  3231 18604 total
0 issue(s) name PC-9010950
````

### TOOL RESULT  2026-12-28T06:23:17

````
[setup line removed]

## Main target
Prove that lim log R / T(R) = B, i.e. one repeated off/on cycle is asymptotically optimal for frequency ratio 1:2.
By the proposer's reduction (their sections 6 and 7) this is equivalent to: for w = 0.948883443..., every finite off/on word satisfies
w L_1(W) + (1-w) L_2(W) <= B * duration(W), with L_j the log spectral radius in mode j.
All numerics say the answer is yes, so aim at a proof, not at a counterexample.

## What counts as settled
- Positive: a proof of the weighted inequality for ALL words (or all measurable u), with any interval computation shipped as a fast rerunnable certificate. Excluding more classes of words is only partial.
- Negative: one rational word with |tr W_j|/2 > cosh(B l) in both modes, checked in ball arithmetic.

## Routes
Route 1 (preferred): Pontryagin extremals plus a compact two-dimensional section.
1. Suppose the weighted optimum p(w) > B. A calibrated optimal trajectory with bounded costate exists at level A = p(w). (known type: weak KAM / ergodic control. Routine here because the proposer proves bounded-time controllability. Must be written out.)
2. Along it sigma = sum w_j j q_j x_j switches the control, and sum w_j j p_j v_j = A at switches. Off arcs give an exact parabola for sigma, on arcs a trigonometric polynomial. (routine)
3. No singular arcs. (closed-form argument found in the probe, see below. Routine to make rigorous.)
4. Hence switching is governed by a return map on a 2-parameter section (4 projective parameters minus 2 equations). Costate bounds make it compact. (routine, constants needed)
5. Exclude every section box except a neighbourhood of the candidate, by interval arithmetic on loop deficits or by forward and backward exit from the allowed set. (OPEN, the hard step. The measured deficits are large, which is why it looks feasible.)
6. Near the candidate use the proposer's adapted norms (strictly negative Hessian) or hyperbolicity of the return map. (known from their sections 11 and 12)

Route 2: verification function on the torus of directions (theta_1, theta_2) mod pi.
Find V with w g_1 + (1-w) g_2 + grad V . f_u <= B for u = 0 and u = 1 (enough, since affine in u).
Local exact V near the candidate orbit (routine), numerical strict subsolution elsewhere (routine to compute), gluing with certified slack (OPEN).
Warning: the true value function is only Lipschitz, the arrival potential has a cone kink on the orbit.

Route 3: extend the proposer's product bound from s >= 1, t >= 13/8 to all words.
Use several norms (one per switching state or per class of cell) and a lemma that a short interval between genuine neighbours costs at least kappa times its length. (OPEN: the lemma for runs of several short intervals. Step 3 of Route 1 should bound such runs.)

## Probe
- search.py: multistart search over words with 1, 2, 3, 4, 5, 6 and 8 pairs (100, 100, 250, 250, 250, 60, 40 starts). Best value always equals B up to rounding, reached by the repeated candidate. The next local optima are lower (0.24036 for 8 pairs). No counterexample.
- hjb.py: value iteration on the torus over all u in {0,1} switching sequences on a time grid. Average weighted rate minus B is +3.9e-4 (N=200, linear) and +5.1e-5 (N=200, cubic, not a bound). Consistent with equality, not a proof.
- singular.py: sigma = sigma' = 0 at level A leaves a one-parameter family. On the branch b_2 = q_2 x_2 < 0 the singular control is negative (at most -0.082 over the tested w and A), so it is inadmissible, and sigma'' < 0 for u = 0 and 1. On the branch b_2 > 0 the generalized Legendre-Clebsch condition fails. So no optimal singular arc. Scan plus a short formula, not yet a written proof.
- deficit2.py: best weighted deficit of a 5-pair word with one interval fixed and all others >= 0.3. It is about -0.3 times the length of a short interval (off 0.02: -0.0061, off 0.1: -0.030, off 1: -0.27, on 0.1: -0.032, on 1: -0.15). Short intervals are clea
[... 1814 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:23:17

````
command:
cd /WORK/PC-9010950; head -c 16000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-28T06:23:17

````
# Brief for PC-9010950 (pending proposal #10950)

## Exact statement
Modes j = 1, 2. Coordinates (x_j, xdot_j / j). M_j' = j [[0,1],[-u(t),0]] M_j, M_j(0) = I, u measurable, 0 <= u <= 1, same u for both modes.
T(R) = infimum duration with M_j(T) M_j(T)^T = diag(R^2, R^-2) for j = 1, 2.
L_j(s,t) = arcosh max(1, |cos(jt) - (js/2) sin(jt)|). B = sup_{s,t>0} min(L_1,L_2)/(s+t).
Prove or disprove: lim_{R->inf} log R / T(R) = B.
Success (yes): smaller spectral rate <= B for all finite words, or a universal control bound.
Success (no): rational durations with |tr W_j|/2 > cosh(B l) for both j, where W_j is the ordered product (earliest on the right) of
[[cos jt, sin jt],[-sin jt, cos jt]] [[1, js],[0,1]] and l is the total duration.

## Bar (source: dl/repo/proof.md, commit 174bfedf)
- Sections 4 to 6: limit A exists and A = sup over finite words of min(lambda_1, lambda_2). Bounded-time correction by independent rotations.
- Section 7: A = B iff w lambda_1 + (1-w) lambda_2 <= B for all words.
- Section 10: S = 3.925392804, T* = 1.982417384, w = 0.948883443, B in (0.24117773292012, 0.24117773292013). With c in [0.39, 0.41]: y = sqrt(1-c^2), t = arccos(-c), d = (2c^2+1)/(4c-1), s = 2(d-c)/y, -z_1 = z_2 = d.
- Sections 11 to 14: norms ||P_j^-1 C_j P_j||, P_j = eigenvectors of the candidate cell (contracting column length 1, expanding column length 1/2 for j=1 and 2/5 for j=2). H <= 0 for all cells with s >= 1, t >= 13/8.
- Section 15: a short opposite pulse at a fixed interior point loses at first order.
- Slow mode alone: 0.243633472.
I read sections 1 to 6, 10, 11, 14 to 16 and 18 to 20. I did not read 7 to 9, 12, 13 and 17 in full, and did not download their scripts.

## Formulas for the main route
Direction angle: x = cos th, v = sin th. th_j' = j(-u cos^2 th_j - sin^2 th_j). Growth g_j = j (1-u) sin th_j cos th_j. Weighted growth w g_1 + (1-w) g_2.
Write w_1 = w, w_2 = 1-w. Costate (p_j, q_j) with p_j x_j + q_j v_j = 1. On an off arc x -> x + j v t, q -> q - j p t. On an on arc both vectors rotate by angle jt.
- Hamiltonian: sum_j w_j j (p_j v_j - u q_j x_j) = A (constant).
- Switching function: sigma = sum_j w_j j q_j x_j. u = 0 when sigma > 0, u = 1 when sigma < 0.
- sigma' = sum_j w_j j^2 (q_j v_j - p_j x_j), continuous across switches.
- sigma'' = -2 sum_j w_j j^3 (p_j v_j - u q_j x_j). Off arcs: exact parabola sigma = c t (s - t), c = sum_j w_j j^3 p_j v_j.
Candidate: c = 0.298605, sigma' = +1.17214 at the start of the off arc and -1.17214 at its end, max sigma 1.150, min sigma about -0.494.

Singular set. Put a_j = p_j v_j, b_j = q_j x_j, e_j = q_j v_j - p_j x_j, so a_j b_j = (1 - e_j^2)/4.
sigma = 0: w_1 b_1 = -2 w_2 b_2. sigma' = 0: e_1 = -4 (w_2/w_1) e_2.
H = A: 4 A b_2 = -(w_1^2/(2 w_2)) (1 - e_1^2) + 2 w_2 (1 - e_2^2).
u_sing = (A + 6 w_2 a_2) / (6 w_2 b_2), since sum w_j j^3 a_j = A + 6 w_2 a_2 and sum w_j j^3 b_j = 6 w_2 b_2.
- b_2 < 0 (|e_2| < 5.3275 at our w): a_2 >= -1/(4|b_2|), about -0.028, so the numerator is positive and u_sing < 0. Also sigma'' < 0 for every u in [0,1], so a double zero of sigma is an isolated tangency inside an on arc. There is no short ON interval near it. Only a grazing short OFF interval is possible.
- b_2 > 0 (|e_2| > 5.3275): d sigma''/du = 12 w_2 b_2 > 0 violates generalized Legendre-Clebsch for a maximum. Derive the quantitative second-variation version.
The level A to cover is B < A <= w*0.24364 + (1-w)*2*0.24364, about 0.2561 at fixed w. The scan used A = 0.24118 and 0.24363 only. The formula shows the same sign up to 0.2561, but check it.

## What was computed (scripts in this folder, logs in runs/)
- search.py n N seed: SLSQP over n-pair words. n = 1 to 6 and 8. Best is always B. Logs w1 to w6, w8.
- hjb.py N k order seconds: torus value iteration. Rate - B = 3.9e-4 (N=200, k=1, linear).
- singular.py: the scan above. Also numerical bounds from the N=240 value function: |dV/dth_1| <= 0.83, |dV/dth_2| <= 0.45 (numerical, not certified).
- deficit2.py (logs e1 to e4): 5-pair words, on
[... 1883 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:23:18

````
command:
cd /WORK/PC-9010950; head -c 14000 notes_literature.md

description:
Read the prior-work notes
````

### TOOL RESULT  2026-12-28T06:23:18

````
[setup line removed]
Closest earlier result: Zhang and Cui, DelicateNorman/two-mode-trap-expansion, proof.md at commit 174bfedf, sections 7, 10 and 14 (the reduction, the candidate, and the bound for all words with off >= 1 and on >= 13/8). It states that the equality itself is unresolved.

## By source type
- Papers: 16 web searches in total on all source types, 14 papers fetched through the cache (abstract, headings, and the sections named below). One mode is well studied. Nothing treats two different frequencies under one intensity at the asymptotic rate.
- Citing papers: 2608.04812 (0 citing), 1706.07483 (6), 1308.6090 (21), 2601.22283 (8), 1502.00998 (17), 2312.11317 (4), 1203.0046 (8), 1012.1642 (89), 1912.10214 (20). Titles were filtered by keyword. No title matches the target.
- Public issues: only the proposal, #10950. Its thread has one automatic message. No issue names the papers above. Two GitHub issue searches found no other issue on the question.
- Theses: 7 thesis searches and 2 web searches. No thesis title matches. For two theses only the abstract was read, not the chapters: "Optimal Control and Synchronization of Dynamic Ensemble Systems" (2014, 10.7936/k75b00jd, one common control for ensembles of oscillators, numerical synthesis) and "Stability and stabilization of linear switched systems in finite and infinite dimensions" (2016, random switching and persistent excitation).
- GitHub: code_search.md lists only unrelated repositories (audio, courses, paper lists), judged by name, so none was opened. Two web searches with "github" found nothing. The proposer's repository has one commit (2026-12-27 19:12 UTC) and no follow-up. The 30 most recently updated repositories of that account include no second one on this question.
- Zenodo and personal pages: 5 Zenodo queries. Two returned zero hits, one timed out (joint spectral radius with oscillator). Two web searches aimed at github.io, Zenodo and 2026 preprints found only the proposal. Record 24645566 (run lengths of Lyapunov-maximizing products of one anti-parallel 2x2 pair) is a different problem.

## Main target
Abstract statement: let A_u = diag-block(1*[[0,1],[-u,0]], 2*[[0,1],[-u,0]]) with one common u(t) in [0,1]. The supremum over switching words of the smaller of the two block Lyapunov exponents is attained by a word with one off and one on interval. Equivalent form (proposer, section 7): for w = 0.948883443..., w L_1(W) + (1-w) L_2(W) <= B |W| for every finite word W.

Searched: maximal Lyapunov exponent with a common control for several oscillators, weighted sum or min of exponents of two SL(2,R) cocycles, most destabilizing switching law in Sp(4,R), SL(2)xSL(2) time-optimal synthesis, two-mode frictionless expansion, 3D squeezing by frequency jumps, joint spectral radius of off/on words.

Found:
- arXiv:2312.11317 (Agrachev, Motta), Theorem 1.4, read lines 24-131, 895-1000, 1269-1414. Maximal exponent for ONE pair in sl(2,R), by Pontryagin. It extends to larger matrices only when A and B generate a copy of sl(2,R), and then it gives the largest exponent. Our two blocks with frequencies 1 and 2 are not of that kind, and we need a weighted sum. Not a source for the target. Same first step as Route 1.
- arXiv:2510.08074 (Morris), Theorem 3, lines 44-172. A 4x4 system built from two 2x2 blocks whose most unstable laws are quasi-periodic. It uses four switching states, so the blocks are controlled independently. Ours has one common control, so it does not decide the target. It does show that a periodic optimum is not automatic in dimension 4.
- arXiv:2601.05863 (abstract). Periodic stability implies uniform stability in real dimension 3 and complex dimension 2. Our system is real dimension 4, so it does not apply directly.
- arXiv:1912.10214 (abstract). Invariant polytope algorithm for the maximal exponent with guaranteed dwell time. A general numerical method, possibly useful for Route 3. It bounds the largest exponent, not a weighted sum.
- arXiv:2608.04812 (Sagi et al.), Secti
[... 2904 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:14

````
command:
cd /WORK/PC-9010950; P=/TOOLS/python3; for q in python3 $P; do $q -I -c "
import sys;print(sys.version.split()[0])
for m in ['numpy','scipy','sympy','mpmath','flint','highspy','cvxpy','matplotlib']:
    try:
        M=__import__(m);print(m,getattr(M,'__version__','?'))
    except Exception as e: print(m,'NO')"; done; nproc; uptime; ls dl dl/*|head -40
python3 -I -c "
import json;d=json.load(open('input/problem.json'));
for k,v in d.items(): print(k,':',str(v)[:2500])" | head -80; cat extremal.py | head -40; grep -n '^#' dl/repo/proof.md | head -40

description:
Check software, problem statement, and earlier scripts
````

### TOOL RESULT  2026-12-28T06:25:14

````
3.12.9
numpy 2.3.4
scipy 1.16.3
sympy 1.14.0
mpmath 1.4.1
flint NO
highspy NO
cvxpy NO
matplotlib 3.10.6
3.12.9
numpy 2.5.5
scipy 1.18.1
sympy NO
mpmath NO
flint NO
highspy NO
cvxpy NO
matplotlib NO
1
 06:25:14 up 27 days,  7:35,  4 users,  load average: 6.36, 4.57, 2.68
dl:
prior_pdf
prior_web
prior_web2
repo

dl/prior_pdf:
agr.pdf
boldt.json
coll.pdf
gh1.json
oa.json
th.pdf
zen1.json
zen2.json

dl/prior_web:
a1.xml
commits.json
repos.json
s1.json
s2.json
s3.json
z1.json
z2.json

dl/prior_web2:
ax.xml
ax2.xml
c1912.log
coll.json
lutz.html
p2603.log
th1.json
th2.json
zen.json

dl/repo:
README.md
log.md
no : 9010950
id : PC-9010950
title : [Newly posed problem] Can one switching cycle expand both harmonic modes at the speed limit?
type : pending proposal
proposal_issue : 10950
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Origin

Newly posed from my own research

### Field

Quantum control — frictionless cooling and squeezing in harmonic traps.

### Statement

A fixed-center harmonic trap has two independent modes with initial angular frequencies $j=1,2$ in units of the slower frequency. The same light intensity multiplies both squared frequencies. Given $R>1$, start with intensity 1 and end with $R^{-4}$, so both final oscillator lengths are larger by $R$. During a protocol of duration $T$ allow any measurable $0\le u(t)\le 1$, with jumps allowed and no constraint on transient excitation.

In coordinates $(x_j,\dot x_j/j)$ let
$$
 \dot M_j=j\begin{pmatrix}0&1\\-u(t)&0\end{pmatrix}M_j,\qquad M_j(0)=I.
$$
Let $T(R)$ be the infimum duration for exact frictionless expansion of both modes:
$$
 M_j(T)M_j(T)^\top=\operatorname{diag}(R^2,R^{-2})\qquad (j=1,2).
$$
This preserves occupation numbers in the final traps, allowing independent phases.

For one cycle with intensity zero for $s>0$ then one for $t>0$, define
$$
 L_j(s,t)=\operatorname{arcosh}\max\left\{1,\left|\cos(jt)-\tfrac12 js\sin(jt)\right|\right\}.
$$
This is the log spectral radius over a cycle. **Prove or disprove**
$$
 \lim_{R\to\infty}\frac{\log R}{T(R)}
    = B:=\sup_{s,t>0}\frac{\min\{L_1(s,t),L_2(s,t)\}}{s+t}.
$$
In other words, does a single repeated release and rotation achieve the sharp leading rate, allowing endpoint corrections?

### Best known result

One-mode cooling admits logarithmic-time protocols (Stefanatos); exact common-intensity echoes with a prescribed release and return are studied by Sagi et al.

**Partial results for review.** The limit exists and equals the supremum over all finite off/on words of the smaller modal log spectral radius per time. It is unchanged if $u\ge R^{-4}$ is imposed and is strictly below the slow-mode optimum $0.24363347\ldots$. Our interval analysis gives
$$
 0.24117773292012 < B < 0.24117773292013.
$$
The unique optimal pair is near $(3.925392804,1.982417384)$. No word of arbitrary length with every off interval at least $1$ and every on interval at least $13/8$ beats it.

### What has been tried

Compact sets of independent phase corrections have bounded time cost. At the slow-only optimal cycle the fast matrix has trace two; a near-equality argument shows a strict penalty for simultaneous expansion. We constructed a supporting weight for the two spectral rates and certified its bound for all one-pair cycles, including time mixtures of their rates. In adapted bas
# Pontryagin section: sigma=sum w_j j q_j x_j, H=sum w_j j p_j v_j=B at switches. sample extremals, report interval lengths.
import numpy as np
from scipy.optimize import brentq
w=np.array([0.948883443,1-0.948883443]); J=np.array([1.,2.]); B=0.24117773292012
rng=np.random.default_rng(0)
# candidate orbit: eigenvectors of the cell, state just after an on interval
S,T=3.925392804,1.982417384
sig=lambda x,v,p,q:(w*J*q*x).sum()
X=[];P=[]
for j in (1,2):
    c,s=np.cos(j*T),np.sin(j*T); C=np.array([[c,s],[-s,c]])@np.array([[1,j*S],[0,1]])
    e,R=np.linalg.eig(C); i=
[... 1614 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:18

````
command:
cd /WORK/PC-9010950; nproc --all; env | grep -i thread; taskset -p $$; sed -n '84,225p' dl/repo/proof.md

description:
Read the proposer's reduction and candidate sections
````

### TOOL RESULT  2026-12-28T06:25:18

````
192
OMP_NUM_THREADS=1
pid 1514005's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
## 4. Independent rotations at bounded cost

The endpoint group is $G=SL(2,\mathbb R)^2$. We prove that every compact subset can be reached from the identity in uniformly bounded time, using only intensities $1,1/4$.

For each of these settings the common one-parameter flow has period $2\pi/\sqrt u$, since the frequencies are $\sqrt u,2\sqrt u$. All real flow times are therefore available as nonnegative times. Write $X=E_{12}$, $Y=E_{21}$ and $H=[X,Y]$, using matrix units. Denote the pair $(Z,2^kZ)$ by $Z_k$. The generators are $X_1-uY_1$, so their Lie algebra contains $X_1,Y_1$, then $H_2$, then $X_3,Y_3$ by bracketing again. Separating the two powers gives $X,Y$ in each factor independently and hence the full algebra.

For clarity, let $J$ be the subgroup generated by the two flows. The span of conjugates of the two generators by elements of $J$ is invariant under the flows' adjoint actions. Differentiating shows invariance under brackets with the generators. It is thus the full six-dimensional space.

Pick a basis of six such conjugates. The product of their flows in six time variables has invertible derivative at zero. A neighborhood of the identity is obtained for bounded parameters, with uniform physical time since the conjugators are fixed words and negative times can be reduced modulo periods. The subgroup is open, so it is the whole connected group (connectedness also follows by polar decomposition). Finitely many translates of this neighborhood cover any given compact set.

In particular arbitrary pairs of rotations can be implemented in time at most some constant $K$. This does not assume separate control beams.

\newpage

## 5. From amplification to a prescribed width

For a common control block of length $h$ let
$$
            r_j=\log\|M_j(h)\|_2\ge0,
$$
where the norm is the Euclidean operator norm. By oriented singular value decomposition, adding pairs of rotations before and after the block gives exactly $(D(r_1),D(r_2))$ in at most $h+2K$. All these products are statements about the actual matrices, independent of the oscillator state at the beginning of the block.

**Equalization.** Two copies of the block suffice to realize $(D(a),D(a))$ for any
$$
                        0\le a\le 2\min_j r_j
$$
in time at most $2h+7K$. Indeed, between the two diagonalized copies insert independent rotations. In either mode
$$
 \log\|D(r)Q(\phi)D(r)\|_2
   =\operatorname{arsinh}\big(\sinh(2r)|\cos\phi|\big),
$$
where $Q$ is the rotation convention of §3. This follows from the sum of squared entries. The value varies from $2r$ to zero as $\phi$ runs from zero to $\pi/2$. Choose both angles and diagonalize the resulting product once more. This also covers a parabolic or elliptic block; the $r_j$ here are not eigenvalue exponents.

Conversely a protocol with the endpoint in §1 can be made exactly diagonal by one pair of initial rotations in at most $K$ extra time.

Finally $r_j\le jh/2$: the largest eigenvalue of the symmetric part of the generator is $j(1-u)/2$. In particular $T(R)\ge2\log R$. Finiteness follows from §4.

\newpage

## 6. A limit and a finite counterexample criterion

Take the supremum $A_0$ of the smaller logarithmic spectral radius per time over all finite measurable blocks of positive length. It is positive: for instance $s=4,t=2$ makes both absolute half-traces exceed one. It is at most $1/2$ by §5.

For $a=\log R$, the converse construction in §5 gives
$$
                 a\le A_0(T(R)+K)
$$
by taking infima. For the other direction fix a block of length $h$ with $m=\min_j\log\rho(M_j(h))>0$. Repeat it $n=\lceil a/(2m)\rceil$ times. Each log norm is at least $nm$, so §5 gives $T(R)\le2nh+7K$. Taking limits and then the supremum proves $A=A_0$. For the positive-floor variant use this same fixed block with $u$ replaced by $\max(u,R^{-4})$. Its two matrices converge by continuous dependence, so use it
[... 6834 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:21

````
command:
cd /WORK/PC-9010950; sed -n '349,371p;411,450p' dl/repo/proof.md; mkdir -p work; cat > notes.md <<'E'
# notes (session start 2026-12-28 06:23 UTC)
## Idea (Route 2, LP + exact local potential)
W on torus (th1,th2) mod pi, th_j' = -j(u cos^2+sin^2). Need
(H1) -W_1-2W_2 <= B ; (H0) w s1c1+2(1-w)s2c2 - s1^2 W_1 - 2 s2^2 W_2 <= B. Linear in W -> LP for a strict subsolution W_glob (spline).
Near candidate orbit: exact pieces. Off: V0 = B z1 + h(z2-2z1), z=cot th (normalised v=1). On: V1 = -B th1 + k(th2-2th1).
Glue by max. Upper bound then immediate: log R <= B T + osc W. Lower bound: repeat cell + controllability.
E

description:
Read remaining sections and start notes
````

### TOOL RESULT  2026-12-28T06:25:21

````
## 16. Upper approximations without periodicity assumptions

For $0\le\alpha\le1$ put
$$
 p(\alpha)=\max_{q\in P}(\alpha q_1+(1-\alpha)q_2),\qquad
 p_h(\alpha)=\sup_{u}\frac{\alpha r_1+(1-\alpha)r_2}{h}
$$
with log norms over duration $h$ as in §5. The separation argument at the level $A$ gives $A=\min_\alpha p(\alpha)$, whether or not $A=B$.

In fact
$$
            p(\alpha)\le p_h(\alpha)\le(1+2K/h)p(\alpha).
$$
For the first bound periodically repeat any block, split into intervals of length $h$ and use submultiplicativity plus §5 on the remainder. The log norm of a power is at least the number of copies times log spectral radius. For the second, diagonalize any duration-$h$ product at cost at most $2K$ and use the resulting spectral rates in $P$.

There is also a finite, if expensive, limiting scheme. For fixed $h$ take $n$ equal time steps, off then on on each, rounding the on fraction to a multiple of $1/n$. Denote the corresponding finite maximum by $\widehat p_h$. With $\delta=h/n$ the first order error per step is at most $2\delta/n$ and the two tails together at most $4\delta^2e^{2\delta}$, since the generator norm is at most two. Telescoping and the Lipschitz bound for log on $[1,\infty)$ give
$$
 0\le p_h-\widehat p_h\le e^{2h}(2+4h)/n
$$
uniformly in $\alpha$. Minimize the finite maximum of affine functions and add this error for an upper bound. Taking $h$ through the positive integers and $n$ sufficiently fast growing gives convergence. Lower bounds follow by enumeration in §6. Neither procedure by itself detects exact equality in finite time.

\newpage

## 19. Nearby physical questions

Our question concerns a common waveform at ratio $1:2$ and the sharp leading rate for unbounded width ratio. It is a new formulation to our knowledge, not an attribution of this question to the following authors.

**One coordinate.** D. Stefanatos, H. Schaettler and J.-S. Li, [Minimum-Time Frictionless Atom Cooling in Harmonic Traps](https://arxiv.org/abs/1012.3646v2), consider one width with a range permitting expulsive potentials. D. Stefanatos, [minimum-time thermal transitions](https://doi.org/10.1109/TAC.2017.2684083), [preprint](https://arxiv.org/abs/1603.01545v1), (31), Problems 1–2 and Theorem 2, treats positive frequency bounds. His [An Exponential Bound in the Quest for Absolute Zero](https://doi.org/10.1103/PhysRevE.96.042103), [preprint](https://arxiv.org/abs/1706.07483v1), (27), Theorem 2 and §IV, gives logarithmic-time scaling for one oscillator. None of the one-mode times is used as a sharp joint rate here.

**Shared intensity.** M. Palmero et al., [Fast expansions and compressions of trapped-ion chains](https://arxiv.org/abs/1502.00998v2), (11)–(14), explicitly face compatibility of several scale and displacement functions with one trap frequency. The physical equilibrium positions can move. G. Marocco, D. C. Moore and D. Carney, [three-dimensional squeezing](https://arxiv.org/abs/2601.22283v1), (1) and the discussion of repeated jumps, exploit simultaneous odd quarter turns, e.g. frequency ratio $1:3$. The odd-quarter matching does not work at $1:2$.

Y. Sagi et al., [Motional refocusing for trap-off Rydberg gates](https://arxiv.org/abs/2608.04812v1), §VI and Appendix C, use the same type of common intensity and leave global multimode recovery time open. They prescribe a dark interval and require return to the original oscillator, $M_jM_j^\top=I$. Our target is different even before taking the limit.

\newpage

## 20. Switching theory and status

Planar switched-system theory is relevant to the solo calculation. See M. Balde and U. Boscain, [the nondiagonalizable case](https://arxiv.org/abs/math/0610401), and A. Agrachev and M. Motta, [Lyapunov Exponents of Linear Switched Systems](https://arxiv.org/abs/2312.11317v1), for work on a single planar system. We derive the solo constant directly in §8, without using a classification or numerical formula from these works.

There is also a general distinction between per
[... 1328 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:46

````
command:
cd /WORK/PC-9010950/work; cat > cand.py <<'E'
import numpy as np
from mpmath import mp, mpf
import mpmath as m
mp.dps=30
def cell(c):
    y=m.sqrt(1-c*c); t=m.acos(-c); d=(2*c*c+1)/(4*c-1); s=2*(d-c)/y; h=m.sqrt(d*d-1); be=m.acosh(d)/(s+t)
    p=y/(2*h); q=2*c*y/h; a=(y-s*c/2)/h; b=(4*c*y-2*s*(2*c*c-1))/h; w=(q-be)/(q-p)
    return dict(c=c,t=t,d=d,s=s,B=be,w=w,G=w*a+(1-w)*b-be)
c=m.findroot(lambda c:cell(c)['G'],(mpf('0.39'),mpf('0.41')),solver='anderson',tol=1e-50)
C=cell(c); S,T,B,w=C['s'],C['t'],C['B'],C['w']; W=[w,1-w]
if __name__=="__main__":
    print({k:m.nstr(v,18) for k,v in C.items()})
za=[];pa=[]
for j in (1,2):
    cj,sj=m.cos(j*T),m.sin(j*T); M=m.matrix([[cj,sj],[-sj,cj]])*m.matrix([[1,j*S],[0,1]])
    tr=(M[0,0]+M[1,1])/2; lam=tr+m.sign(tr)*m.sqrt(tr*tr-1)
    # expanding right vector (x,1): M21 x + M22 = lam
    x=(lam-M[1,1])/M[1,0]
    # left vector (p,q): p*M12+q*M22=lam q -> p = (lam-M22) q/M12
    p=(lam-M[1,1])/M[0,1]; n=p*x+1; za.append(x); pa.append((p/n,1/n))
zb=[za[0]+S,za[1]+2*S]
a2=pa[1][0]  # p2 v2 with v=1
hp=W[1]*a2
if __name__=="__main__":
    print('za',[m.nstr(v,15) for v in za],'zb',[m.nstr(v,15) for v in zb])
    print('theta a',[float(m.acot(v))%np.pi for v in za],'theta b',[float(m.acot(v))%np.pi for v in zb])
    print("w1a1+2w2a2-B",m.nstr(W[0]*pa[0][0]+2*W[1]*a2-B,5),"h'",m.nstr(hp,15))
    qa2=pa[1][1]; kp=W[1]*(qa2*za[1]-a2); print("k'",m.nstr(kp,15), 'check', m.nstr(W[0]*(pa[0][1]*za[0]-pa[0][0])+B+2*kp,5))
E
python3 -I cand.py

description:
Compute the candidate orbit data
````

### TOOL RESULT  2026-12-28T06:25:46

````
{'c': '0.40009550906906093', 't': '1.98241738417016322', 'd': '2.19885465085274844', 's': '3.92539280386530414', 'B': '0.241177732920123183', 'w': '0.948883442748971331', 'G': '-1.08468374467889123e-30'}
za ['0.174087641624061', '-1.25505035422301'] zb ['4.09948044548937', '6.5957352535076']
theta a [1.3984360449396906, 2.468817735295793] theta b [0.23926077552006056, 0.15046719645653336]
w1a1+2w2a2-B -4.6839e-31 h' 0.0095711614174946
k' -0.0888010429283917 check 1.0847e-30
````

### TOOL CALL Bash  2026-12-28T06:26:04

````
command:
cd /WORK/PC-9010950/work; cat > lp1.py <<'E'
import numpy as np, scipy.sparse as sp, sys, time
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from cand import za,S,T,B,w
za=[float(v) for v in za]; S,T,B,w=map(float,(S,T,B,w)); pi=np.pi
N1,N2,ov=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); r=float(sys.argv[4])
def bs(N,x):
    # periodic cubic B-spline basis: matrices value & derivative at x in [0,pi)
    u=x/pi*N; i=np.floor(u).astype(int); f=u-i
    b=np.array([(1-f)**3/6,(3*f**3-6*f*f+4)/6,(-3*f**3+3*f*f+3*f+1)/6,f**3/6])
    d=np.array([-(1-f)**2/2,(9*f*f-12*f)/6,(-9*f*f+6*f+3)/6,f*f/2])*N/pi
    R=np.tile(np.arange(len(x)),4); Cc=np.concatenate([(i-1+k)%N for k in range(4)])
    return sp.csr_matrix((b.ravel(),(R,Cc)),(len(x),N)),sp.csr_matrix((d.ravel(),(R,Cc)),(len(x),N))
def orbit(n=4000):
    t=np.linspace(0,S,n); a=np.array([np.arctan2(1,za[0]+t),np.arctan2(1,za[1]+2*t)]).T
    t=np.linspace(0,T,n); b=np.array([a[-1,0]-t,a[-1,1]-2*t]).T
    return np.vstack([a,b])%pi
G=orbit(); G3=np.vstack([G+[i*pi,j*pi] for i in(-1,0,1) for j in (-1,0,1)]); tree=cKDTree(G3)
def setup(M1,M2):
    x1=(np.arange(M1)+.5)*pi/M1; x2=(np.arange(M2)+.5)*pi/M2
    A1,D1=bs(N1,x1);A2,D2=bs(N2,x2)
    V=sp.kron(A1,A2,format='csr');V1=sp.kron(D1,A2,format='csr');V2=sp.kron(A1,D2,format='csr')
    X1,X2=[q.ravel() for q in np.meshgrid(x1,x2,indexing='ij')]
    return X1,X2,V,V1,V2
if __name__=="__main__":
    X1,X2,V,V1,V2=setup(N1*ov,N2*ov)
    s1,c1,s2,c2=np.sin(X1),np.cos(X1),np.sin(X2),np.cos(X2)
    dist=tree.query(np.c_[X1,X2])[0]; rho=np.minimum(1,(dist/r)**2)
    H1=-V1-2*V2; H0=-sp.diags(s1**2)@V1-2*sp.diags(s2**2)@V2; g=w*s1*c1+2*(1-w)*s2*c2
    n=N1*N2; one=-np.ones((len(X1),1))
    A=sp.vstack([sp.hstack([H1,rho[:,None],one]),sp.hstack([H0,rho[:,None],one])]).tocsr()
    b=np.r_[np.full(len(X1),B),B-g]
    c=np.zeros(n+2); c[n]=-1; c[n+1]=float(sys.argv[5])
    t0=time.time(); R=linprog(c,A_ub=A,b_ub=b,bounds=[(None,None)]*n+[(0,None),(0,None)],method='highs-ipm',options=dict(time_limit=1500))
    print(N1,N2,ov,r,R.status,'delta,eps',R.x[n:] if R.x is not None else None,round(time.time()-t0,1),flush=True)
    np.save(f'lp1_{N1}_{N2}_{r}.npy',R.x)
E
(for N in 24 36 48; do timeout 1600 python3 -I - <<E
import sys; sys.path.insert(0,'.'); sys.argv=['lp1.py','$N','$N','3','0.4','20']
exec(open('lp1.py').read())
E
done) 2>&1 | tail

description:
Solve first exploratory linear programs

timeout:
600000
````

### TOOL RESULT  2026-12-28T06:27:26

````
24 24 3 0.4 4 delta,eps None 0.2
36 36 3 0.4 0 delta,eps [0.00647214 0.00051011] 15.5
48 48 3 0.4 0 delta,eps [0.00943018 0.00027411] 64.9
````

### TOOL CALL Bash  2026-12-28T06:27:40

````
command:
cd /WORK/PC-9010950/work; cat > curv.py <<'E'
import numpy as np
from cand import *
pi=np.pi
za=np.array([float(v) for v in za]);zb=np.array([float(v) for v in zb]);S,T,B,w,hp,kp=map(float,(S,T,B,w,hp,kp))
ta=np.arctan2(1,za); tb=np.arctan2(1,zb); ca0=za[1]-2*za[0]
def quad(h2,k2,at):
    z=za if at=='a' else zb; th=np.arctan2(1,z); s=np.sin(th); c=np.cos(th)
    q=z[1]-2*z[0]
    # S0 gradient in z, then along f_on (z'=j(1+z^2)) ; S1 gradient in theta
    c0=np.array([-2*h2,h2])  # d h'(c)/dz
    dS0=np.array([2*B*z[0]-w-4*hp*z[0],-2*(1-w)+4*hp*z[1]])+2*c0*(z[1]**2-z[0]**2)
    fon=np.array([1+z[0]**2,2*(1+z[1]**2)]); foff=np.array([1.,2.])
    e0=np.array([-2*k2,k2])
    dS1=np.array([w*np.cos(2*th[0])+B*np.sin(2*th[0])+2*kp*np.sin(2*th[0]),2*(1-w)*np.cos(2*th[1])-2*kp*np.sin(2*th[1])])+2*e0*(s[0]**2-s[1]**2)
    ton=np.array([-1.,-2.]); toff=np.array([-s[0]**2,-2*s[1]**2])
    # Delta=V0-V1: D_on Delta=S0, D_off Delta=-S1
    return dS0@fon,dS0@foff,-dS1@ton,-dS1@toff
if __name__=="__main__":
    print(quad(0,0,'a'),quad(0,0,'b'))
    for at,sg in(('a',1),('b',-1)):
        q0=np.array(quad(0,0,at));qh=np.array(quad(1,0,at))-q0;qk=np.array(quad(0,1,at))-q0
        print(at,'const',q0,'h2',qh,'k2',qk)
    ok=[]
    for h2 in np.linspace(-.3,.3,601):
        for k2 in np.linspace(-1.5,1.5,601):
            A=quad(h2,k2,'a');Bq=quad(h2,k2,'b')
            d1=A[0]*A[3]-A[1]*A[2]; d2=Bq[0]*Bq[3]-Bq[1]*Bq[2]
            if A[0]<0 and A[3]<0 and d1>0 and Bq[0]>0 and Bq[3]>0 and d2>0: ok.append((h2,k2,d1,d2))
    ok=np.array(ok); print(len(ok)); 
    if len(ok): print(ok.min(0),ok.max(0)); i=np.argmax(np.minimum(ok[:,2],ok[:,3]*ok[:,2].max()/ok[:,3].max())); print(ok[i])
E
python3 -I - <<'E'
import sys; sys.path.insert(0,'.'); exec(open('curv.py').read())
E

description:
Find admissible curvatures for the local potential
````

### TOOL RESULT  2026-12-28T06:27:41

````
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<string>", line 4, in <module>
NameError: name 'kp' is not defined. Did you mean: 'np'?
````

### TOOL CALL Bash  2026-12-28T06:27:45

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('cand.py').read()
s=s.replace("    qa2=pa[1][1]; kp=W[1]*(qa2*za[1]-a2); print(","    print(").replace("hp=W[1]*a2\n","hp=W[1]*a2\nqa2=pa[1][1]; kp=W[1]*(qa2*za[1]-a2)\n")
open('cand.py','w').write(s)
for f in('curv.py','lp1.py'):
    t=open(f).read()
    if '__file__' not in t: open(f,'w').write("import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))\n"+t)
E
python3 -I curv.py

description:
Fix imports and rerun the curvature scan
````

### TOOL RESULT  2026-12-28T06:27:59

````
(np.float64(-1.6719898380642673), np.float64(-1.1721407461743991), np.float64(-1.172140746174399), np.float64(-0.9626559853543248)) (np.float64(28.895300582007238), np.float64(1.1721407461743985), np.float64(1.1721407461743991), np.float64(0.055702864917294655))
a const [-1.67198984 -1.17214075 -1.17214075 -0.96265599] h2 [9.54618287e+00 6.66133815e-16 0.00000000e+00 0.00000000e+00] k2 [ 0.         0.         0.        -1.3560988]
b const [28.89530058  1.17214075  1.17214075  0.05570286] h2 [ 2.85112932e+03 -6.21724894e-15  0.00000000e+00  0.00000000e+00] k2 [ 0.          0.          0.         -0.00454051]
29097
[-1.00000000e-03 -1.05000000e-01  1.02848829e-06  5.47393720e-04] [ 0.127       1.5         3.63671222 17.75122513]
[0.063      1.485      1.81262846 8.83509614]
````

### TOOL CALL Bash  2026-12-28T06:29:07

````
command:
cd /WORK/PC-9010950/work; cat >> ../notes.md <<'E'
## 06:50 findings
- lp1.py: LP strict subsolution exists: slack delta .0094 (N=48, r=.4), residual eps 2.7e-4 near orbit -> answer YES, very likely.
- curv.py: LOCAL potentials may be LINEAR: V0 = B z1 + h'(z2-2z1), V1 = -B th1 + k'(th2-2th1) (h'=.0095711614, k'=-.0888010429). S0<=0 between switch curves, S1<=0. Second-order
  condition at switches: det>0 holds (1.6097>1.3739 at both a and b).
- Certificate: V = max(W, V_i on U_i). exits from U_i free (V may jump down), entries need V_i <= max(W, other). Switch lines z1+mu z2=const, mu~.113 (monotone along both flows).
- Upper bound trivial from V bounded; lower bound = repeat the cell + controllability.
E
cat > tube.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from curv import *
mu_a=.1134; mu_b=.113
def S0(z1,z2): return B*z1**2-w*z1-2*(1-w)*z2+2*hp*(z2**2-z1**2)
def S1(t1,t2): return .5*w*np.sin(2*t1)+(1-w)*np.sin(2*t2)-B*np.cos(t1)**2+2*kp*(np.sin(t1)**2-np.sin(t2)**2)
def V0(z1,z2): return B*z1+hp*(z2-2*z1)-.5*w*np.log(1+z1**2)-.5*(1-w)*np.log(1+z2**2)
def V1(t1,t2): return -B*t1+kp*(t2-2*t1)
ta2=ta.copy(); ta2[1]=np.arctan2(1,za[1]); 
# lifts: th increasing backwards: b=(.239,.150); a (end of on) = b - (T,2T)
taL=tb-np.array([T,2*T]); ca=za[1]-2*za[0]; eb=tb[1]-2*tb[0]
c0a=V0(*za)-V1(*taL); c0b=V0(*zb)-V1(*tb)
print('jump consistency',c0a,c0b)   # constants must agree
K=c0b
for nm,z,mu,tl in(('a',za,mu_a,taL),('b',zb,mu_b,tb)):
    print(nm)
    L=z[0]+mu*z[1]
    for dc in (-3,-2,-1.5,-1,-.6,-.3,-.1,0,.1,.3,.6,1,1.5,2,3):
        c=ca+dc; z1=(L-mu*c)/(1+2*mu); z2=c+2*z1
        th=np.array([np.arctan2(1,z1),np.arctan2(1,z2)]); base=np.arctan2(1,z); th=th-base+tl
        # S0 max over the off segment at this c
        zb1=(zb[0]+mu_b*zb[1]-mu_b*c)/(1+2*mu_b); za1=(za[0]+mu_a*za[1]-mu_a*c)/(1+2*mu_a)
        zz=np.linspace(za1,zb1,400)
        print('%5.1f e-e0 %8.4f  V0-V1-K %9.5f  S0 %8.4f S1 %8.4f  max S0 on seg %8.4f'%(dc,th[1]-2*th[0]-eb,V0(z1,z2)-V1(*th)-K,S0(z1,z2),S1(*th),S0(zz,c+2*zz).max()))
print('on tube: max S1 for e')
for de in (-.4,-.3,-.2,-.15,-.1,-.05,0,.05,.1,.15,.2,.3,.4):
    e=eb+de; t=np.linspace(tb[0]+.3,taL[0]-.3,3001); s=S1(t,e+2*t); 
    # interval of theta1 around the arc where S1<=0
    mid=np.argmin(abs(t-(tb[0]-T/2))); i=mid
    while i>0 and s[i]<=0: i-=1
    k=mid
    while k<3000 and s[k]<=0:k+=1
    def ell(t1): 
        return (1/np.tan(t1),1/np.tan(e+2*t1))
    print('%5.2f'%de,'S1<=0 for th1 in',t[k-1]-taL[0],t[i+1]-tb[0],'ell at ends: b',np.dot(ell(t[i+1]),(1,mu_b))-np.dot(zb,(1,mu_b)),'a',np.dot(ell(t[k-1]),(1,mu_a))-np.dot(za,(1,mu_a)))
E
python3 -I tube.py

description:
Measure validity range of the linear local potentials
````

### TOOL RESULT  2026-12-28T06:29:07

````
jump consistency -0.46124167716515124 -0.46124167716515146
a
 -3.0 e-e0   0.9121  V0-V1-K  -0.05985  S0   0.2573 S1   0.1538  max S0 on seg   0.2573
 -2.0 e-e0   0.6837  V0-V1-K  -0.03162  S0   0.1423 S1   0.1043  max S0 on seg   0.1423
 -1.5 e-e0   0.5507  V0-V1-K  -0.01972  S0   0.0958 S1   0.0764  max S0 on seg   0.0958
 -1.0 e-e0   0.3990  V0-V1-K  -0.00987  S0   0.0566 S1   0.0479  max S0 on seg   0.0566
 -0.6 e-e0   0.2587  V0-V1-K  -0.00396  S0   0.0304 S1   0.0260  max S0 on seg   0.0304
 -0.3 e-e0   0.1382  V0-V1-K  -0.00108  S0   0.0139 S1   0.0114  max S0 on seg   0.0139
 -0.1 e-e0   0.0483  V0-V1-K  -0.00013  S0   0.0043 S1   0.0033  max S0 on seg   0.0043
  0.0 e-e0  -0.0000  V0-V1-K   0.00000  S0   0.0000 S1  -0.0000  max S0 on seg   0.0000
  0.1 e-e0  -0.0509  V0-V1-K  -0.00014  S0  -0.0040 S1  -0.0028  max S0 on seg   0.0044
  0.3 e-e0  -0.1615  V0-V1-K  -0.00133  S0  -0.0113 S1  -0.0062  max S0 on seg   0.0140
  0.6 e-e0  -0.3529  V0-V1-K  -0.00597  S0  -0.0199 S1  -0.0049  max S0 on seg   0.0306
  1.0 e-e0  -0.6654  V0-V1-K  -0.01922  S0  -0.0273 S1   0.0101  max S0 on seg   0.0569
  1.5 e-e0  -1.1396  V0-V1-K  -0.04953  S0  -0.0300 S1   0.0300  max S0 on seg   0.0963
  2.0 e-e0  -1.6233  V0-V1-K  -0.09050  S0  -0.0254 S1   0.0015  max S0 on seg   0.1430
  3.0 e-e0  -2.3205  V0-V1-K  -0.16710  S0   0.0057 S1  -0.1513  max S0 on seg   0.2583
b
 -3.0 e-e0   0.1153  V0-V1-K   0.00886  S0   0.0049 S1   0.0011  max S0 on seg   0.2573
 -2.0 e-e0   0.0682  V0-V1-K   0.00358  S0  -0.0260 S1  -0.0011  max S0 on seg   0.1423
 -1.5 e-e0   0.0486  V0-V1-K   0.00193  S0  -0.0305 S1  -0.0014  max S0 on seg   0.0958
 -1.0 e-e0   0.0310  V0-V1-K   0.00082  S0  -0.0276 S1  -0.0012  max S0 on seg   0.0566
 -0.6 e-e0   0.0180  V0-V1-K   0.00029  S0  -0.0201 S1  -0.0009  max S0 on seg   0.0304
 -0.3 e-e0   0.0088  V0-V1-K   0.00007  S0  -0.0114 S1  -0.0005  max S0 on seg   0.0139
 -0.1 e-e0   0.0029  V0-V1-K   0.00001  S0  -0.0041 S1  -0.0002  max S0 on seg   0.0043
  0.0 e-e0   0.0000  V0-V1-K   0.00000  S0  -0.0000 S1  -0.0000  max S0 on seg   0.0000
  0.1 e-e0  -0.0028  V0-V1-K   0.00001  S0   0.0044 S1   0.0002  max S0 on seg   0.0044
  0.3 e-e0  -0.0084  V0-V1-K   0.00007  S0   0.0140 S1   0.0006  max S0 on seg   0.0140
  0.6 e-e0  -0.0165  V0-V1-K   0.00027  S0   0.0306 S1   0.0012  max S0 on seg   0.0306
  1.0 e-e0  -0.0269  V0-V1-K   0.00073  S0   0.0569 S1   0.0022  max S0 on seg   0.0569
  1.5 e-e0  -0.0393  V0-V1-K   0.00159  S0   0.0963 S1   0.0035  max S0 on seg   0.0963
  2.0 e-e0  -0.0511  V0-V1-K   0.00276  S0   0.1430 S1   0.0051  max S0 on seg   0.1430
  3.0 e-e0  -0.0735  V0-V1-K   0.00593  S0   0.2583 S1   0.0085  max S0 on seg   0.2583
on tube: max S1 for e
-0.40 S1<=0 for th1 in 0.05809521060492906 0.03573262101991992 ell at ends: b -1.9283466742432416 a 0.0030296158434710146
-0.30 S1<=0 for th1 in 0.04260070629990831 0.03056778625157963 ell at ends: b -2.50411333058817 a 0.0064196193843529745
-0.20 S1<=0 for th1 in 0.02796700778961081 0.021959728304345727 ell at ends: b -21.23446842884564 a 0.007156321617872323
-0.15 S1<=0 for th1 in 0.021080561431823464 0.01679489353600544 ell at ends: b 2.291560538504706 a 0.006189172679297902
-0.10 S1<=0 for th1 in 0.014194115074036562 0.011630058767665097 ell at ends: b 0.5869121709645997 a 0.004628636908861339
-0.05 S1<=0 for th1 in 0.007307668716249216 0.005604418204601391 ell at ends: b 0.16477678886710745 a 0.002377979396007146
 0.00 S1<=0 for th1 in 0.00042122235846231426 -0.00042122235846231426 ell at ends: b 0.011773410916374516 a -0.0006802293183950751
 0.05 S1<=0 for th1 in -0.005604418204601336 -0.007307668716249438 ell at ends: b -0.010184205619744091 a -0.006133913473427132
 0.10 S1<=0 for th1 in -0.01163005876766543 -0.014194115074036562 ell at ends: b 0.02348816616536098 a -0.012844741039484863
 0.15 S1<=0 for th1 in -0.016794893536005384 -0.02108056143182363 ell at ends: b 0.0933023463544238 a -0.02266638335292475
 0.20 S1<=0 for th1 in -0.02195972830434
[... 330 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:31:27

````
command:
cd /WORK/PC-9010950/work; cat >> ../notes.md <<'E'
## 07:20 local structure, corrected
- Linear V0/V1 pair at a common switch line FAILS on one side (S0<=0 after and S1<=0 before only give a one-sided wedge). Exact fix: 4 pieces.
  P1 on: V1^k, up to Gamma_a = {S1(V1^k)=0}. P2 off: V0^hhat, hhat = C1 match on Gamma_a (hhat' = -(B z1^2-w z1-2(1-w)z2)/(2(z2^2-z1^2)) there), S0 root automatically at Gamma_a.
  drop to P3 off: V0^h (needs hhat>=h, i.e. (hhat'-h')(c-c0)>=0), up to Gamma_b = upper root of S0(V0^h). P4 on: V1^khat C1 match on Gamma_b, later drop to V1^k (khat>=k).
  Second order: curvatures: h2=k2=0 -> hhat2=.0256, khat2=1.8. Allowed range for exact fixed pts h2 in (-.001,.1655), k2 in (-.11, ~11.9).
- Along trajectories: V must not jump up. Exits free. Entry edges need V_i <= max(W, other piece).
E
cat > loc.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from curv import *
from scipy.interpolate import CubicSpline
pi=np.pi
h2,k2=0.0,0.0
c0=za[1]-2*za[0]; e0=tb[1]-2*tb[0]; taL=tb-np.array([T,2*T])
Lg=lambda t1,t2: w*np.log(abs(np.sin(t1)))+(1-w)*np.log(abs(np.sin(t2)))
h1=lambda c: hp+h2*(c-c0); k1=lambda e: kp+k2*(e-e0)
hI=lambda c: hp*(c-c0)+.5*h2*(c-c0)**2; kI=lambda e: kp*(e-e0)+.5*k2*(e-e0)**2
def S0(z1,z2,hd): return B*z1**2-w*z1-2*(1-w)*z2+2*hd*(z2**2-z1**2)
def S1(t1,t2,kd): return .5*w*np.sin(2*t1)+(1-w)*np.sin(2*t2)-B*np.cos(t1)**2+2*kd*(np.sin(t1)**2-np.sin(t2)**2)
# constants: V0(b)=0 normal.: V0=B(z1-zb1)+hI(c)+Lg-Lg(b)
Lb=Lg(*tb)
V0=lambda z1,c,hh: B*(z1-zb[0])+hh+Lg(np.arctan2(1,z1),np.arctan2(1,c+2*z1))-Lb
V1=lambda t1,e,kk: -B*(t1-tb[0])+kk
# Gamma_b: upper root of S0 at h, param c
def z1b(c):
    hd=h1(c); A=B+6*hd; b=-w-4*(1-w)+8*hd*c; C=-2*(1-w)*c+2*hd*c*c
    return (-b+np.sqrt(b*b-4*A*C))/(2*A)
C_=np.linspace(c0-2,c0+2,8001); zz=z1b(C_); t1=np.arctan2(1,zz); t2=np.arctan2(1,C_+2*zz); E_=t2-2*t1
khat=V0(zz,C_,hI(C_))+B*(t1-tb[0]); khd=-(.5*w*np.sin(2*t1)+(1-w)*np.sin(2*t2)-B*np.cos(t1)**2)/(2*(np.sin(t1)**2-np.sin(t2)**2))
o=np.argsort(E_); Eb=E_[o]; khatF=CubicSpline(Eb,khat[o]); khdF=CubicSpline(Eb,khd[o]); tbF=CubicSpline(Eb,t1[o])
# Gamma_a: root of S1 at k near taL
E2=np.linspace(e0-.35,e0+.35,8001); ra=np.full(E2.shape,taL[0])
for it in range(60):
    f=S1(ra,E2+2*ra,k1(E2)); d=1e-6; df=(S1(ra+d,E2+2*(ra+d),k1(E2))-f)/d; ra=ra-np.clip(f/df,-.02,.02)
za1=1/np.tan(ra); za2=1/np.tan(E2+2*ra); Ca=za2-2*za1
LaL=Lg(ra,E2+2*ra)
hhat=V1(ra,E2,kI(E2))-(B*(za1-zb[0])+LaL-Lb); hhd=-(B*za1**2-w*za1-2*(1-w)*za2)/(2*(za2**2-za1**2))
o=np.argsort(Ca); hhatF=CubicSpline(Ca[o],hhat[o]); hhdF=CubicSpline(Ca[o],hhd[o]); zaF=CubicSpline(Ca[o],za1[o]); raF=CubicSpline(E2,ra)
if __name__=="__main__":
    print('mono',np.all(np.diff(E_)<0),np.all(np.diff(Ca)<0),'root res',abs(S1(ra,E2+2*ra,k1(E2))).max())
    print('at centre hhat-h',hhatF(c0),'khat',khatF(e0),'loop const ->0?')
    for n in (-1,-.5,-.2,-.1,.1,.2,.5,1): print('c',n,'hhat-h',hhatF(c0+n)-hhatF(c0)-hI(c0+n),'e at a',E2[np.argmin(abs(Ca-c0-n))]-e0)
    for n in (-.05,-.03,-.01,.01,.03,.05): print('e',n,'khat-k',khatF(e0+n)-khatF(e0)-kI(e0+n))
    # S1 on on-tube for khat then k
    for n in (-.1,-.05,-.02,0,.02,.05,.1):
        e=e0+n; 
        kd=khdF(e) if Eb[0]<e<Eb[-1] else np.nan
        t=np.linspace(raF(e),float(tbF(e)) if Eb[0]<e<Eb[-1] else .2,2000)
        sk=S1(t,e+2*t,k1(e)); sh=S1(t,e+2*t,kd); 
        ok=t[sk<=1e-12]; ok2=t[sh<=1e-9]
        print('e',n,'S1^k<=0 on',ok.min()-t[0],t[-1]-ok.max(),' S1^khat<=0 from',ok2.min()-t[0],'max',t[-1]-ok2.max())
E
python3 -I loc.py

description:
Build and test the four-piece local potential numerically
````

### TOOL RESULT  2026-12-28T06:31:28

````
Exit code 1
mono True True root res 2.7755575615628914e-16
at centre hhat-h 5.7636375986903e-17 khat 0.0 loop const ->0?
c -1 hhat-h 0.008419389503109529 e at a 0.30747500000000005
c -0.5 hhat-h 0.002580110235635945 e at a 0.18655
c -0.2 hhat-h 0.0004697810057370374 e at a 0.0844375
c -0.1 hhat-h 0.00012270055516985757 e at a 0.04401250000000001
c 0.1 hhat-h 0.00013395665727524082 e at a -0.047862499999999975
c 0.2 hhat-h 0.0005597349175377002 e at a -0.09966249999999999
c 0.5 hhat-h 0.003974479101518943 e at a -0.280875
c 1 hhat-h 0.019218548117426286 e at a -0.35
e -0.05 khat-k 0.0023879333936319257
e -0.03 khat-k 0.0008438027743456265
e -0.01 khat-k 9.128690489410441e-05
e 0.01 khat-k 8.816382061573415e-05
e 0.03 khat-k 0.0007605251502325841
e 0.05 khat-k 0.0020116416181487264
Traceback (most recent call last):
  File "/WORK/PC-9010950/work/loc.py", line 44, in <module>
    print('e',n,'S1^k<=0 on',ok.min()-t[0],t[-1]-ok.max(),' S1^khat<=0 from',ok2.min()-t[0],'max',t[-1]-ok2.max())
                                                                             ^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 47, in _amin
    return umr_minimum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation minimum which has no identity
````

### TOOL CALL Bash  2026-12-28T06:32:04

````
command:
cd /WORK/PC-9010950/work; cat > lp2.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, scipy.sparse as sp, time
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import loc
from loc import *
# args: base refine r mode tag
def knots(base,peaks):
    # density 1+sum A*exp(-(x-p)^2/2s^2)
    x=np.linspace(0,pi,20001); d=np.ones_like(x)
    for p,A,s in peaks:
        for k in(-1,0,1): d+=A*np.exp(-(x-p+k*pi)**2/2/s**2)
    F=np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2*np.diff(x))]); n=int(round(base*F[-1]/pi))
    return np.interp(np.arange(n)/n*F[-1],F,x)
def bas(kn,x):
    # periodic cubic basis on knots kn (n), values & derivs; function i supported on [k_i,k_{i+4}]
    n=len(kn); K=np.concatenate([kn-pi,kn,kn+pi]); j=np.searchsorted(kn,x,side='right')-1+n
    k=3; N=[np.ones(len(x))]; 
    def tri(k):
        N=[np.ones(len(x))]
        for d in range(1,k+1):
            M=[0]*(d+1); 
            for r in range(d):
                den=K[j+r+1]-K[j+r+1-d]; t=N[r]/den
                M[r]=M[r]+(K[j+r+1]-x)*t; M[r+1]=M[r+1]+(x-K[j+r+1-d])*t
            N=M
        return N
    N3=tri(3);N2=tri(2)
    D=[]
    for r in range(4):  # basis index j-3+r
        a=0
        if r>0: a=a+3*N2[r-1]/(K[j+r]-K[j+r-3])
        if r<3: a=a-3*N2[r]/(K[j+r+1]-K[j+r-2])
        D.append(a)
    R=np.tile(np.arange(len(x)),4); Cc=np.concatenate([(j-3+r)%n for r in range(4)])
    return sp.csr_matrix((np.concatenate(N3),(R,Cc)),(len(x),n)),sp.csr_matrix((np.concatenate(D),(R,Cc)),(len(x),n))
def vloc(X1,X2,Cm,Em):
    """value of V_loc on U (nan outside), and local coordinate n (scaled), piece id. Em=(Eb,Ea) half widths"""
    V=np.full(X1.shape,np.nan); nn=np.full(X1.shape,np.nan); pc=np.zeros(X1.shape,int); tt=np.full(X1.shape,np.nan)
    # off pieces: th1 in (tb0,ta0) , th2 in (0,pi)
    z1=1/np.tan(X1); z2=1/np.tan(X2); c=z2-2*z1
    m=(abs(c-c0)<=Cm)
    zl=np.where(m,zaF(np.where(m,c,c0)),0); zu=np.where(m,z1b(np.where(m,c,c0)),0)
    m&=(z1>=zl)&(z1<=zu)
    s=(z1-za[0])/S; first=s<.5
    v=np.where(first,V0(z1,c,hhatF(np.clip(c,c0-Cm,c0+Cm))),V0(z1,c,hI(c)))
    V[m]=v[m]; nn[m]=(c-c0)[m]; pc[m]=np.where(first,2,3)[m]; tt[m]=s[m]
    for k in (0,1):
        a1=X1-k*pi
        for l in (0,1,2):
            a2=X2-l*pi; e=a2-2*a1; s=(tb[0]-a1)/T; E=Em[0]+(Em[1]-Em[0])*np.clip(s,0,1)
            m=abs(e-e0)<=E; ec=np.where(m,e,e0)
            m&=(a1>=raF(ec))&(a1<=tbF(np.clip(ec,Eb[0],Eb[-1])))
            first=s<.5; v=np.where(first,V1(a1,e,khatF(np.clip(ec,Eb[0],Eb[-1]))),V1(a1,e,kI(e)))
            m&=np.isnan(V)
            V[m]=v[m]; nn[m]=(e-e0)[m]; pc[m]=np.where(first,4,1)[m]; tt[m]=s[m]
    return V,nn,pc,tt
def orbit(n=6000):
    t=np.linspace(0,S,n); a=np.array([np.arctan2(1,za[0]+t),np.arctan2(1,za[1]+2*t)]).T
    t=np.linspace(0,T,n); b=np.array([a[-1,0]-t,a[-1,1]-2*t]).T
    return np.vstack([a,b])%pi
G=orbit(); G3=np.vstack([G+[i*pi,j*pi] for i in(-1,0,1) for j in (-1,0,1)]); tree=cKDTree(G3)
E
cat > diag1.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lp2 import *
base,A,r,pen=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
pk1=[(tb[0],A,.15),(ta[0],A/2,.15)]; pk2=[(tb[1],A,.12),(ta[1],A/2,.15)]
kn1,kn2=knots(base,pk1),knots(base,pk2); n1,n2=len(kn1),len(kn2)
def samp(kn,o): 
    d=np.diff(np.r_[kn,pi]); return (kn[:,None]+d[:,None]*(np.arange(o)+.5)/o).ravel()
x1,x2=samp(kn1,3),samp(kn2,3); A1,D1=bas(kn1,x1);A2,D2=bas(kn2,x2)
X1,X2=[q.ravel() for q in np.meshgrid(x1,x2,indexing='ij')]
V=sp.kron(A1,A2,format='csr');P1=sp.kron(D1,A2,format='csr');P2=sp.kron(A1,D2,format='csr')
s1,c1,s2,c2=np.sin(X1),np.cos(X1),np.sin(X2),np.cos(X2)
rho=np.minimum(1,(tree.query(np.c_[X1,X2])[0]/r)**2)
H1=-P1-2*P2; H0=-sp.diags(s1**2)@P1-2*sp.diags(s2**2)@P2; g=w*s1*c1+2*(1-w)*s2*c2
n=n1*n2; one=-np.ones((len(X1),1))
A_=sp.vstack([sp.hstack([H1,rho[:,None],one]),sp.hstack([H0,rho[:,None],one])]).tocsr(); b=np.r_[np.full(len(X1),B),B-g]
c=np.zeros(n+2); c[n]=-1; c[n+1]=pen
t0=time.time(); R=linprog(c,A_ub=A_,b_ub=b,bounds=[(None,None)]*n+[(0,None),(0,None)],method='highs-ipm',options=dict(time_limit=1500))
print(sys.argv[1:],n1,n2,R.status,'delta,eps',R.x[n:] if R.x is not None else None,round(time.time()-t0,1),flush=True)
np.savez('d1_%s.npz'%'_'.join(sys.argv[1:]),x=R.x,kn1=kn1,kn2=kn2)
cf=R.x[:n]; Wv=V@cf; r1=H1@cf-B; r0=H0@cf+g-B; rm=np.maximum(r1,r0)
Vl,nn,pc,tt=vloc(X1,X2,1.0,(.04,.12)); D=Wv-Vl
print('pieces',np.bincount(pc))
bad=rm>-1e-5
print('bad pts',bad.sum(),'in U',(bad&(pc>0)).sum())
for p in (2,3,4,1):
    for lo in (0,.25,.5,.75):
        m=(pc==p)&(tt>=lo)&(tt<lo+.25)
        if m.sum()==0: continue
        o=np.argsort(nn[m]); nv=nn[m][o]; dv=D[m][o]; q=np.linspace(0,len(nv)-1,9).astype(int)
        mb=m&bad
        print(p,lo,m.sum(),'n:',np.round(nv[q],3),'W-V(1e-4):',np.round(1e4*dv[q],1),'bad |n| max',abs(nn[mb]).max() if mb.any() else 0,'maxD bad',D[mb].max() if mb.any() else 0)
E
(python3 -I diag1.py 40 0.8 .4 20 > d1a.log 2>&1 & python3 -I diag1.py 40 0.8 .25 100 > d1b.log 2>&1 & python3 -I diag1.py 32 2 .4 20 > d1c.log 2>&1 & python3 -I diag1.py 48 1 .4 20 > d1d.log 2>&1 & wait %1 %2 %3); tail -n 25 d1a.log; head -5 d1b.log d1c.log d1d.log

description:
Solve nonuniform linear programs in parallel and compare with the local potential

timeout:
420000
````

### TOOL RESULT  2026-12-28T06:39:04

````
Command did not complete within its 420s timeout and was moved to the background (ID: bp5623zio). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9010950/work; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-28T06:39:09

The LP runs exceeded the timeout, probably because of HiGHS's crossover phase, which this problem doesn't need. While they finish, I'm checking whether crossover can be switched off.

### TOOL CALL Bash  2026-12-28T06:39:11

````
command:
cd /WORK/PC-9010950/work; head -40 d1[a-d].log; python3 -I - <<'E'
import scipy.optimize._linprog_highs as h, inspect
s=inspect.getsource(h._linprog_highs); i=s.find('options = {'); print(s[i:i+1500])
import scipy.optimize._highspy._highs_wrapper as w; src=inspect.getsource(w); print(src[:200]); i=src.find('options'); 
for l in src.splitlines():
    if 'option' in l: print(l)
E

description:
Check solver logs and whether crossover can be disabled
````

### TOOL RESULT  2026-12-28T06:39:11

````
==> d1a.log <==
['40', '0.8', '.4', '20'] 46 45 0 delta,eps [0.01029872 0.00025213] 47.9
pieces [15975   370  1968    91   226]
bad pts 876 in U 782
2 0 1596 n: [-0.999 -0.645 -0.362 -0.114  0.115  0.335  0.551  0.767  0.999] W-V(1e-4): [ -884.7  -898.3  -904.9  -929.3  -934.5  -945.3  -959.8 -1002.  -1043. ] bad |n| max 0.3025531010511959 maxD bad -0.0926266858732277
2 0.25 318 n: [-0.999 -0.866 -0.722 -0.558 -0.369 -0.139  0.141  0.511  0.999] W-V(1e-4): [ -901.5  -908.3  -919.2  -923.8  -924.1  -927.9  -934.7  -964.7 -1093.3] bad |n| max 0.44470798971926206 maxD bad -0.09249833496045975
3 0.5 71 n: [-0.994 -0.866 -0.652 -0.421 -0.19   0.099  0.355  0.625  0.998] W-V(1e-4): [-835.6 -855.5 -889.2 -906.5 -921.3 -928.7 -928.5 -923.3 -915.6] bad |n| max 0.3565815279788078 maxD bad -0.09158348110204155
3 0.75 20 n: [-0.949 -0.826 -0.574 -0.527 -0.186 -0.091  0.241  0.491  0.922] W-V(1e-4): [-879.5 -880.6 -906.3 -905.2 -920.9 -923.4 -928.9 -931.1 -934.6] bad |n| max 0.5996222711903318 maxD bad -0.09204412510758406
4 0 115 n: [-0.055 -0.036 -0.026 -0.011  0.001  0.012  0.023  0.039  0.053] W-V(1e-4): [-965.9 -950.2 -942.3 -933.6 -927.1 -921.6 -916.9 -910.9 -906.5] bad |n| max 0.05451771348411627 maxD bad -0.09072551861901898
4 0.25 109 n: [-0.074 -0.047 -0.044 -0.019  0.005  0.008  0.033  0.057  0.06 ] W-V(1e-4): [-962.5 -958.1 -955.9 -936.6 -923.1 -922.5 -913.4 -907.  -905.3] bad |n| max 0.07360558909569581 maxD bad -0.0905284929959621
1 0.5 138 n: [-0.097 -0.075 -0.049 -0.024  0.001  0.027  0.053  0.057  0.083] W-V(1e-4): [-928.4 -934.3 -936.9 -933.5 -924.1 -908.5 -886.3 -881.8 -853. ] bad |n| max 0.09434387039272918 maxD bad -0.08516608540037943
1 0.75 226 n: [-0.113 -0.085 -0.055 -0.027  0.001  0.027  0.056  0.082  0.112] W-V(1e-4): [-932.3 -933.3 -935.8 -933.7 -924.4 -908.8 -892.2 -859.2 -859.2] bad |n| max 0.11098738025000177 maxD bad -0.08412802525740803

==> d1b.log <==

==> d1c.log <==
['32', '2', '.4', '20'] 43 42 0 delta,eps [0.00756675 0.00016312] 33.8
pieces [14077   322  1529   126   200]
bad pts 638 in U 545
2 0 1219 n: [-0.997 -0.668 -0.393 -0.16   0.066  0.297  0.521  0.758  0.998] W-V(1e-4): [-435.1 -476.7 -506.6 -525.  -535.9 -537.4 -547.3 -541.2 -627. ] bad |n| max 0.2453584552239363 maxD bad -0.05212818630167093
2 0.25 234 n: [-0.999 -0.863 -0.718 -0.541 -0.349 -0.116  0.187  0.523  0.994] W-V(1e-4): [-481.7 -484.2 -491.7 -506.5 -516.6 -527.2 -538.2 -558.7 -659.3] bad |n| max 0.46976262309156414 maxD bad -0.050996674216838206
3 0.5 86 n: [-0.988 -0.806 -0.574 -0.364 -0.064  0.165  0.386  0.629  0.987] W-V(1e-4): [-424.9 -453.3 -481.3 -505.5 -527.9 -531.9 -529.6 -524.2 -482. ] bad |n| max 0.6699722465823228 maxD bad -0.04588949411154905
3 0.75 40 n: [-0.996 -0.855 -0.634 -0.325 -0.274  0.016  0.314  0.625  0.968] W-V(1e-4): [-465.4 -491.8 -511.9 -520.9 -523.1 -528.4 -531.8 -535.1 -536.9] bad |n| max 0.6336694498675086 maxD bad -0.051185933171171635
4 0 127 n: [-0.054 -0.035 -0.02  -0.013  0.003  0.013  0.025  0.036  0.053] W-V(1e-4): [-565.3 -550.5 -540.3 -536.1 -528.7 -524.3 -519.8 -501.5 -510.8] bad |n| max 0.05308980199208568 maxD bad -0.05108436882294054
4 0.25 70 n: [-0.07  -0.051 -0.036 -0.01  -0.002  0.025  0.031  0.058  0.066] W-V(1e-4): [-567.4 -562.8 -550.1 -534.  -529.7 -520.1 -518.2 -512.8 -513.8] bad |n| max 0.06850484343540131 maxD bad -0.051095827963941146
1 0.5 87 n: [-0.096 -0.064 -0.053 -0.027  0.003  0.01   0.039  0.069  0.084] W-V(1e-4): [-530.4 -537.4 -538.2 -536.2 -527.3 -523.6 -505.4 -478.  -463.4] bad |n| max 0.0880720866364445 maxD bad -0.04634148604777272
1 0.75 235 n: [-0.114 -0.082 -0.057 -0.027 -0.001  0.025  0.053  0.081  0.113] W-V(1e-4): [-533.8 -535.8 -536.9 -535.7 -528.4 -524.6 -494.7 -496.6 -483.8] bad |n| max 0.11426640731442583 maxD bad -0.04753966912313101

==> d1d.log <==
['48', '1', '.4', '20'] 57 55 4 delta,eps None 7.0
Traceback (most recent call last):
  File "/WORK/PC-9010950/work/diag1.py", line 20, in <module>
    cf=R.x[:n]; Wv=V@cf; r1=H1@cf-B; r0=H0@cf+
[... 3428 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:39:41

````
command:
cd /WORK/PC-9010950/work; cat d1b.log | head -3; cat > lp3.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lp2 import *
import json, warnings; warnings.filterwarnings('ignore')
def samp(kn,o):
    d=np.diff(np.r_[kn,pi]); return (kn[:,None]+d[:,None]*(np.arange(o)+.5)/o).ravel()
def edges(Cm,Em,n=160):
    """entry edges of U: list of (th1,th2,Vvalue,label)"""
    out=[]
    for sg in (-1,1):
        c=c0+sg*Cm; z=np.linspace(zaF(c),z1b(c),n); hh=np.where((z-za[0])/S<.5,hhatF(c),hI(c))
        out.append((np.arctan2(1,z),np.arctan2(1,c+2*z),V0(z,c,hh),'latoff%d'%sg))
        s=np.linspace(0,1,n); e=e0+sg*(Em[0]+(Em[1]-Em[0])*s); 
        # on lateral: th1 from tbF(e) to raF(e)
        a=tb[0]-T*s; ok=(a<=tbF(e))&(a>=raF(e)); a=a[ok]; ee=e[ok]; f=s[ok]<.5
        out.append((a,ee+2*a,np.where(f,V1(a,ee,khatF(np.clip(ee,Eb[0],Eb[-1]))),V1(a,ee,kI(ee))),'laton%d'%sg))
        e=np.linspace(e0+sg*Em[1]*.97,e0+sg*.33,400); a=raF(e); z1=1/np.tan(a); c=1/np.tan(e+2*a)-2*z1; ok=abs(c-c0)<=Cm
        out.append((a[ok],(e+2*a)[ok],V0(z1,c,hhatF(np.clip(c,c0-1.4,c0+1.4)))[ok],'gama%d'%sg))
        e=np.linspace(e0,e0+sg*Em[0],200); a=tbF(e); z1=1/np.tan(a); c=1/np.tan(e+2*a)-2*z1; ok=abs(c-c0)>Cm*.98
        out.append((a[ok],(e+2*a)[ok],V1(a,e,khatF(e))[ok],'gamb%d'%sg))
    return [o for o in out if len(o[0])]
def build(kn1,kn2,x1,x2,cfg):
    A1,D1=bas(kn1,x1);A2,D2=bas(kn2,x2)
    X1,X2=[q.ravel() for q in np.meshgrid(x1,x2,indexing='ij')]
    V=sp.kron(A1,A2,format='csr');P1=sp.kron(D1,A2,format='csr');P2=sp.kron(A1,D2,format='csr')
    s1,c1,s2,c2=np.sin(X1),np.cos(X1),np.sin(X2),np.cos(X2)
    H1=-P1-2*P2; H0=-sp.diags(s1**2)@P1-2*sp.diags(s2**2)@P2; g=w*s1*c1+2*(1-w)*s2*c2
    Vl,nn,pc,tt=vloc(X1,X2,cfg['C'],cfg['E'])
    co=cfg['co']; ce=cfg['ce']; t=np.where(pc==2,tt,np.where(pc==3,tt,0)); t=np.clip(np.nan_to_num(tt),0,1)
    wid=np.where(pc>=4,ce[0]*(ce[1]/ce[0])**t,np.where(pc==1,ce[0]*(ce[1]/ce[0])**t,co[0]+(co[1]-co[0])*t))
    core=(pc>0)&(np.nan_to_num(abs(nn),nan=9)<=wid)
    rho=np.minimum(1,(tree.query(np.c_[X1,X2])[0]/cfg['r'])**2)+cfg['fl']
    return dict(X1=X1,X2=X2,V=V,H1=H1,H0=H0,g=g,Vl=Vl,nn=nn,pc=pc,tt=tt,core=core,rho=rho)
if __name__=="__main__":
    cfg=json.loads(sys.argv[1]); tag=sys.argv[2]; A=cfg['A']
    pk1=[(tb[0],A,.12),(ta[0],A/2,.15)]; pk2=[(tb[1],A,.1),(ta[1],A/2,.15)]
    kn1,kn2=knots(cfg['base'],pk1),knots(cfg['base'],pk2); n=len(kn1)*len(kn2)
    M=build(kn1,kn2,samp(kn1,cfg.get('ov',3)),samp(kn2,cfg.get('ov',3)),cfg); core=M['core']; o=~core
    # vars: W(n), delta, m
    rows=[];b=[]
    rh=M['rho'][o]; z=np.zeros((o.sum(),1))
    rows.append(sp.hstack([M['H1'][o],rh[:,None],z]));b.append(np.full(o.sum(),B))
    rows.append(sp.hstack([M['H0'][o],rh[:,None],z]));b.append(B-M['g'][o])
    rows.append(sp.hstack([M['V'][core],np.zeros((core.sum(),1)),np.ones((core.sum(),1))]));b.append(M['Vl'][core])
    for t1,t2,v,l in edges(cfg['C'],cfg['E']):
        a1,_=bas(kn1,t1%pi);a2,_=bas(kn2,t2%pi)
        # row-wise kron
        R=sp.csr_matrix(sp.vstack([sp.kron(a1[i],a2[i]) for i in range(0,len(t1),4)]))
        rows.append(sp.hstack([-R,np.zeros((R.shape[0],1)),np.ones((R.shape[0],1))]));b.append(-v[::4])
    A_=sp.vstack(rows).tocsr(); b=np.concatenate(b); c=np.zeros(n+2); c[n]=-1; c[n+1]=-cfg['km']
    t0=time.time(); R=linprog(c,A_ub=A_,b_ub=b,bounds=[(None,None)]*n+[(None,None),(None,cfg['mmax'])],method='highs-ipm',options=dict(time_limit=cfg.get('tl',200),run_crossover='off'))
    print(sys.argv[1],len(kn1),len(kn2),'core',core.sum(),R.status,'delta,m',R.x[n:] if R.x is not None else R.message,round(time.time()-t0,1),flush=True)
    if R.x is not None: np.savez(tag+'.npz',x=R.x,kn1=kn1,kn2=kn2,cfg=json.dumps(cfg))
E
run(){ timeout 280 python3 -I lp3.py "$1" $2 > $2.log 2>&1 & }
base='"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003'
run "{\"base\":32,\"A\":1.0,$base,\"co\":[0.1,0.2],\"ce\":[0.006,0.05],\"km\":1,\"mmax\":0.0003}" g1
run "{\"base\":32,\"A\":1.0,$base,\"co\":[0.12,0.3],\"ce\":[0.01,0.06],\"km\":1,\"mmax\":0.0003}" g2
run "{\"base\":40,\"A\":1.0,$base,\"co\":[0.1,0.2],\"ce\":[0.006,0.05],\"km\":1,\"mmax\":0.0003}" g3
run "{\"base\":40,\"A\":1.0,$base,\"co\":[0.12,0.3],\"ce\":[0.01,0.06],\"km\":1,\"mmax\":0.0003}" g4
for i in $(seq 28); do sleep 4; [ -s g1.log ] && [ -s g2.log ] && [ -s g3.log ] && [ -s g4.log ] && break; done; tail -n 4 g[1-4].log

description:
Run linear programs with the gluing constraints, crossover disabled

timeout:
300000
````

### TOOL RESULT  2026-12-28T06:40:33

````
[2]   Done                    timeout 280 python3 -I lp3.py "$1" $2 > $2.log 2>&1
[1]   Done                    timeout 280 python3 -I lp3.py "$1" $2 > $2.log 2>&1
[4]+  Done                    timeout 280 python3 -I lp3.py "$1" $2 > $2.log 2>&1
[3]+  Done                    timeout 280 python3 -I lp3.py "$1" $2 > $2.log 2>&1
==> g1.log <==
{"base":32,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.1,0.2],"ce":[0.006,0.05],"km":1,"mmax":0.0003} 37 36 core 271 4 delta,m The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; primal_status is Feasible) 15.6

==> g2.log <==
{"base":32,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.12,0.3],"ce":[0.01,0.06],"km":1,"mmax":0.0003} 37 36 core 343 4 delta,m The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; primal_status is Feasible) 14.4

==> g3.log <==
{"base":40,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.1,0.2],"ce":[0.006,0.05],"km":1,"mmax":0.0003} 46 46 core 426 4 delta,m The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; primal_status is Feasible) 47.6

==> g4.log <==
{"base":40,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.12,0.3],"ce":[0.01,0.06],"km":1,"mmax":0.0003} 46 46 core 534 4 delta,m The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; primal_status is Feasible) 47.0
````

### TOOL CALL Bash  2026-12-28T06:40:46

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('lp3.py').read()
s=s.replace('import json, warnings','''import scipy.optimize._linprog_highs as _lh
_orig=_lh._highs_wrapper; CAP={}
def _w(*a,**k):
    r=_orig(*a,**k); CAP.clear(); CAP.update(r); return r
_lh._highs_wrapper=_w
def solve(c,A_,b,bounds,tl,sc=100.):
    """LP by interior point without crossover, scaled; returns best available primal"""
    try: R=linprog(c,A_ub=A_,b_ub=b*sc,bounds=[(None if l is None else l*sc,None if u is None else u*sc) for l,u in bounds],method='highs-ipm',options=dict(time_limit=tl,run_crossover='off'))
    except Exception as e: R=None; print('exc',repr(e)[:200])
    x=CAP.get('x'); x=None if x is None else np.asarray(x)/sc
    return (R.status if R is not None else -1, R.message[:90] if R is not None else '', x)
import json, warnings''')
i=s.index("t0=time.time(); R=linprog"); s=s[:i]+'''t0=time.time(); st,msg,x=solve(c,A_,b,[(None,None)]*n+[(None,None),(None,cfg['mmax'])],cfg.get('tl',200))
    if x is not None: viol=(A_@x-b).max()
    print(sys.argv[1],len(kn1),len(kn2),'core',core.sum(),st,msg,'delta,m',x[n:] if x is not None else None,'viol',viol if x is not None else None,round(time.time()-t0,1),flush=True)
    if x is not None: np.savez(tag+'.npz',x=x,kn1=kn1,kn2=kn2,cfg=json.dumps(cfg))
'''
open('lp3.py','w').write(s)
E
cat > run4.sh <<'E'
# usage: run4.sh tag json tag json ... ; waits at most ~100 s
while [ $# -gt 0 ]; do rm -f $1.log $1.npz; timeout 600 python3 -I lp3.py "$2" $1 > $1.log 2>&1 & P="$P $!"; T="$T $1.log"; shift 2; done
for i in $(seq 25); do sleep 4; r=0; for p in $P; do kill -0 $p 2>/dev/null && r=1; done; [ $r = 0 ] && break; done; for t in $T; do echo "$t: $(tail -n 2 $t | cut -c1-900)"; done
E
base='"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003'
bash run4.sh g1 "{\"base\":32,\"A\":1.0,$base,\"co\":[0.1,0.2],\"ce\":[0.006,0.05],\"km\":1,\"mmax\":0.0003}" g2 "{\"base\":32,\"A\":1.0,$base,\"co\":[0.12,0.3],\"ce\":[0.01,0.06],\"km\":1,\"mmax\":0.0003}" g3 "{\"base\":40,\"A\":1.0,$base,\"co\":[0.12,0.3],\"ce\":[0.01,0.06],\"km\":1,\"mmax\":0.0003}" g4 "{\"base\":32,\"A\":2.0,$base,\"co\":[0.12,0.3],\"ce\":[0.01,0.06],\"km\":1,\"mmax\":0.0003}"

description:
Rescale the linear programs and rerun four variants

timeout:
200000
````

### TOOL RESULT  2026-12-28T06:41:38

````
g1.log: {"base":32,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.1,0.2],"ce":[0.006,0.05],"km":1,"mmax":0.0003} 37 36 core 271 4 The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; prima delta,m None viol None 15.5
g2.log: {"base":32,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.12,0.3],"ce":[0.01,0.06],"km":1,"mmax":0.0003} 37 36 core 343 4 The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; prima delta,m None viol None 14.3
g3.log: {"base":40,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.12,0.3],"ce":[0.01,0.06],"km":1,"mmax":0.0003} 46 46 core 534 4 The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; prima delta,m None viol None 47.4
g4.log: {"base":32,"A":2.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.12,0.3],"ce":[0.01,0.06],"km":1,"mmax":0.0003} 42 41 core 424 4 The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; prima delta,m None viol None 27.7
````

### TOOL CALL Bash  2026-12-28T06:41:55

````
command:
cd /WORK/PC-9010950/work; cat > ipm.py <<'E'
import numpy as np, scipy.sparse as sp, scipy.linalg as la, time
def ipm(c,A,b,maxit=60,tol=1e-7,reg=1e-11,verbose=False,tl=1e9,x0=None):
    """min c x s.t. A x <= b. Mehrotra predictor-corrector, dense Cholesky of A^T D A."""
    m,n=A.shape; A=A.tocsr(); At=A.T.tocsr(); t0=time.time()
    x=np.zeros(n) if x0 is None else x0.copy()
    s=np.maximum(b-A@x,1.0); z=np.ones(m)*max(1e-3,abs(c).max()/m*10)
    for it in range(maxit):
        rp=b-A@x-s; rd=-(c+At@z); mu=s@z/m
        if verbose and it%5==0: print(it,'mu %.2e rp %.2e rd %.2e obj %.6e'%(mu,abs(rp).max(),abs(rd).max(),c@x),round(time.time()-t0,1),flush=True)
        if mu<tol and abs(rp).max()<tol and abs(rd).max()<tol: break
        if time.time()-t0>tl: break
        d=z/s; M=([email redacted](d)@A).toarray(); M[np.diag_indices(n)]+=reg*(1+M.diagonal())
        try: F=la.cho_factor(M,lower=True,overwrite_a=True,check_finite=False)
        except Exception: reg*=100; continue
        def step(rc):  # s dz + z ds = rc ; A dx + ds = rp ; A^T dz = rd
            # dz=(rc - z ds)/s, ds=rp-A dx -> A^T[(rc - z rp)/s + d A dx]=rd
            dx=la.cho_solve(F,rd-At@((rc-z*rp)/s),check_finite=False); ds=rp-A@dx; dz=(rc-z*ds)/s; return dx,ds,dz
        def amax(v,dv): 
            q=dv<0; return min(1.0,(-v[q]/dv[q]).min()) if q.any() else 1.0
        dx,ds,dz=step(-s*z); ap,ad=amax(s,ds),amax(z,dz)
        mua=(s+ap*ds)@(z+ad*dz)/m; sig=(mua/mu)**3
        dx,ds,dz=step(-s*z-ds*dz+sig*mu); ap,ad=.99*amax(s,ds),.99*amax(z,dz)
        x+=ap*dx; s+=ap*ds; z+=ad*dz
    return x,dict(it=it,mu=mu,rp=abs(rp).max(),viol=(A@x-b).max(),t=round(time.time()-t0,1))
E
python3 -I - <<'E'
s=open('lp3.py').read()
i=s.index("def solve("); j=s.index("import json, warnings"); s=s[:i]+'''from ipm import ipm
def solve(c,A_,b,bounds,tl,sc=100.):
    n=len(c); ex=[(k,u) for k,(l,u) in enumerate(bounds) if u is not None]
    E=sp.csr_matrix((np.ones(len(ex)),(range(len(ex)),[k for k,_ in ex])),(len(ex),n)); A2=sp.vstack([A_,E]).tocsr(); b2=np.r_[b,[u for _,u in ex]]*sc
    x,info=ipm(c,A2,b2,tl=tl,tol=1e-6); return 0,str(info),x/sc
'''+s[j:]; open('lp3.py','w').write(s)
E
base='"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003'
bash run4.sh g1 "{\"base\":32,\"A\":1.0,$base,\"co\":[0.1,0.2],\"ce\":[0.006,0.05],\"km\":1,\"mmax\":0.0003}" g2 "{\"base\":32,\"A\":1.0,$base,\"co\":[0.12,0.3],\"ce\":[0.01,0.06],\"km\":1,\"mmax\":0.0003}" g3 "{\"base\":40,\"A\":1.0,$base,\"co\":[0.12,0.3],\"ce\":[0.01,0.06],\"km\":1,\"mmax\":0.0003}" g4 "{\"base\":32,\"A\":2.0,$base,\"co\":[0.12,0.3],\"ce\":[0.01,0.06],\"km\":1,\"mmax\":0.0003}"

description:
Write an interior-point solver and run four variants

timeout:
200000
````

### TOOL RESULT  2026-12-28T06:42:03

````
g1.log: {"base":32,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.1,0.2],"ce":[0.006,0.05],"km":1,"mmax":0.0003} 37 36 core 271 0 {'it': 38, 'mu': np.float64(8.182391303238353e-07), 'rp': np.float64(2.592481278540504e-07), 'viol': np.float64(-1.7211856269128134e-06), 't': 1.6} delta,m [ 0.00268716 -0.00200679] viol -1.7211856266630132e-08 1.6
g2.log: {"base":32,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.12,0.3],"ce":[0.01,0.06],"km":1,"mmax":0.0003} 37 36 core 343 0 {'it': 40, 'mu': np.float64(3.6552721130099206e-07), 'rp': np.float64(1.1408971323234596e-07), 'viol': np.float64(-1.720461433762921e-06), 't': 1.6} delta,m [ 0.00530501 -0.00250333] viol -1.72046143998017e-08 1.6
g3.log: {"base":40,"A":1.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.12,0.3],"ce":[0.01,0.06],"km":1,"mmax":0.0003} 46 46 core 534 0 {'it': 48, 'mu': np.float64(2.142480431647012e-07), 'rp': np.float64(1.2736212084973886e-10), 'viol': np.float64(-4.5310163088174704e-07), 't': 6.3} delta,m [ 0.00788193 -0.00324749] viol -4.531016339903715e-09 6.3
g4.log: {"base":32,"A":2.0,"C":1.0,"E":[0.04,0.12],"r":0.3,"fl":0.003,"co":[0.12,0.3],"ce":[0.01,0.06],"km":1,"mmax":0.0003} 42 41 core 424 0 {'it': 44, 'mu': np.float64(3.4017230634083336e-07), 'rp': np.float64(5.319651386059832e-10), 'viol': np.float64(-8.024388247207526e-07), 't': 3.1} delta,m [ 0.00685671 -0.00267848] viol -8.024388237215518e-09 3.1
````

## ASSISTANT  2026-12-28T06:42:06

My solver takes 2–6 seconds where HiGHS took minutes. The gluing margin `m` is still negative, so I'm sweeping the tube shape and resolution to see what limits it.

### TOOL CALL Bash  2026-12-28T06:42:12

````
command:
cd /WORK/PC-9010950/work; cat > sweep.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import subprocess,json,itertools
from concurrent.futures import ThreadPoolExecutor
def run(cfgs,nw=10,tl=90):
    def f(kv):
        tag,c=kv
        r=subprocess.run([sys.executable,'-I','lp3.py',json.dumps(c),tag],capture_output=True,text=True,timeout=600)
        o=(r.stdout.strip().splitlines() or [r.stderr[-300:]])[-1]; i=o.find('delta,m'); return tag,o[i:]
    with ThreadPoolExecutor(nw) as ex: return list(ex.map(f,cfgs.items()))
E
cat > s1.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sweep import *
D=dict(base=40,A=1.0,C=1.0,E=[.04,.12],r=.3,fl=.003,co=[.12,.3],ce=[.01,.06],km=100,mmax=.0003,tl=80)
V=dict(k100={},A2=dict(A=2.0),A2b48=dict(A=2.0,base=48),corebig=dict(co=[.15,.5],ce=[.015,.08]),coresm=dict(co=[.06,.12],ce=[.004,.03]),fl0=dict(fl=1e-4),C15=dict(C=1.5,E=[.05,.15]),C15core=dict(C=1.5,E=[.05,.2],co=[.15,.5],ce=[.015,.08]),fl0A3=dict(fl=1e-4,A=3.0),r5=dict(r=.6,fl=1e-4))
for t,o in run({'s1_'+k:{**D,**v} for k,v in V.items()}): print(t,o)
E
time python3 -I s1.py

description:
Sweep tube shapes and grid resolution

timeout:
300000
````

### TOOL RESULT  2026-12-28T06:42:46

````
s1_k100 delta,m [-0.00066175  0.0003    ] viol -5.23902529692144e-09 7.0
s1_A2 delta,m [0.00076624 0.0003    ] viol -4.0999238448691244e-09 12.3
s1_A2b48 delta,m [0.00216435 0.0003    ] viol -1.5286012194914989e-07 33.1
s1_corebig delta,m [-0.00146384  0.0003    ] viol -2.0412626589028093e-09 7.6
s1_coresm delta,m [-0.00094713  0.0003    ] viol -3.6652175461338032e-09 7.4
s1_fl0 delta,m [-0.00068773  0.0003    ] viol -9.212755475163092e-09 7.3
s1_C15 delta,m [0.00191446 0.0003    ] viol -7.007758623389648e-09 7.9
s1_C15core delta,m [0.00339439 0.0003    ] viol -1.9022989912464983e-08 7.3
s1_fl0A3 delta,m [0.00086043 0.0003    ] viol -5.469936809054943e-08 23.4
s1_r5 delta,m [-0.00127676  0.0003    ] viol -2.633667339768664e-09 7.3

real	0m33.991s
user	1m52.511s
sys	0m15.221s
````

### TOOL CALL Bash  2026-12-28T06:42:58

````
command:
cd /WORK/PC-9010950/work; cat >> ../notes.md <<'E'
## 08:00 GLUED LP FEASIBLE (lp3.py, own IPM ipm.py, 7 s): m=3e-4, delta .0034 with C=1.5,E=[.05,.2],co=[.15,.5],ce=[.015,.08], base 40 A 1. So certificate exists. Next: tune, then rigorous check.
E
cat > s2.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sweep import *
D=dict(base=40,A=1.0,C=1.5,E=[.05,.2],r=.3,fl=.01,co=[.15,.5],ce=[.015,.08],km=100,mmax=.0005,tl=80)
V=dict(a={},b=dict(A=2.0),c=dict(E=[.05,.3]),d=dict(E=[.05,.3],co=[.2,.6],ce=[.015,.12]),e=dict(C=2.0,E=[.055,.3]),f=dict(C=2.0,E=[.055,.3],co=[.2,.8],ce=[.02,.12]),g=dict(C=1.5,E=[.05,.3],A=2.0,co=[.2,.6],ce=[.015,.12]),h=dict(C=1.5,E=[.05,.3],A=2.0,co=[.2,.6],ce=[.015,.12],mmax=.001),i=dict(ov=4,E=[.05,.3],co=[.2,.6],ce=[.015,.12]),j=dict(base=32,A=2.0,E=[.05,.3],co=[.2,.6],ce=[.015,.12]))
for t,o in run({'s2_'+k:{**D,**v} for k,v in V.items()}): print(t,o)
E
python3 -I s2.py
cat > sgn.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loc import *
for n in (-.3,-.2,-.1,-.05,-.03,.03,.05,.1,.2,.3):
    e=e0+n; t=np.linspace(raF(e),tb[0]-T*.5,2000)[1:]; print('P1 e',n,'max S1^k',S1(t,e+2*t,k1(e)).max(), end=' | ')
    if Eb[0]<e<Eb[-1]:
        t=np.linspace(tb[0]-T*.5,float(tbF(e)),2000)[:-1]; print('P4 max S1^khat',S1(t,e+2*t,khdF(e)).max(),'khd',khdF(e),end='')
    print()
for n in (-2,-1.5,-1,-.5,.5,1,1.5,2):
    c=c0+n; z=np.linspace(zaF(c),za[0]+S/2,1000)[1:]; y=np.linspace(za[0]+S/2,z1b(c),1000)[:-1]
    print('c',n,'P2 maxS0',S0(z,c+2*z,hhdF(c)).max(),'P3',S0(y,c+2*y,h1(c)).max(),'hhd',hhdF(c),'z ends',zaF(c)-za[0],z1b(c)-zb[0],'z2',c+2*zaF(c))
E
python3 -I sgn.py

description:
Tune the tube and check sign conditions of the local pieces

timeout:
300000
````

### TOOL RESULT  2026-12-28T06:43:13

````
s2_a delta,m [0.00264446 0.0005    ] viol -4.300587781724818e-09 7.9
s2_b delta,m [0.00203147 0.0005    ] viol -7.814289892313364e-07 13.2
s2_c delta,m [0.00367958 0.0005    ] viol -3.875331636843393e-08 8.0
s2_d delta,m [0.00246223 0.0005    ] viol -2.0430492214673635e-08 7.9
s2_e delta,m [-0.00135433  0.0005    ] viol -3.969296608063999e-08 7.6
s2_f delta,m [-0.00233726  0.0005    ] viol -3.012057193385598e-07 8.2
s2_g delta,m [0.00323227 0.0005    ] viol -2.470880738764114e-07 13.6
s2_h delta,m [-0.00063959  0.001     ] viol -1.9311858999240816e-06 13.2
s2_i delta,m [4.47582201e-05 4.99998688e-04] viol -1.2301352195487336e-06 9.1
s2_j delta,m [0.00241026 0.0005    ] viol -7.998485117288734e-09 3.8
P1 e -0.3 max S1^k -0.0006122857113975283 | 
P1 e -0.2 max S1^k -0.000606806568325749 | 
P1 e -0.1 max S1^k -0.0005964926401392789 | 
P1 e -0.05 max S1^k -0.0005894652591584421 | P4 max S1^khat -0.000579801325634375 khd -0.1860757112618165
P1 e -0.03 max S1^k -0.0005862988639557115 | P4 max S1^khat -0.0005822735325191203 khd -0.14600795948709028
P1 e 0.03 max S1^k -0.0005755671935551848 | P4 max S1^khat -0.0005745887619656976 khd -0.039844660524998916
P1 e 0.05 max S1^k -0.0005715761304124212 | P4 max S1^khat -0.0005678371735953627 khd -0.013542633713357878
P1 e 0.1 max S1^k -0.0005606863997884709 | 
P1 e 0.2 max S1^k -0.0005349787379846926 | 
P1 e 0.3 max S1^k -0.0005040548127174804 | 
c -2 P2 maxS0 -0.005364414955189134 P3 -0.002480791216899786 hhd -0.0068004364964026846 z ends 0.03966276089243889 0.20723356482930555 z2 -3.1757248324381324
c -1.5 P2 maxS0 -0.0018151614867251697 P3 -0.0024598745204766903 hhd -0.005892735394527089 z ends 0.03742897709335563 0.16480216262145753 z2 -2.680192400036299
c -1 P2 maxS0 -0.001893201106322455 P3 -0.002422569407547037 hhd -0.003990755953987614 z ends 0.0327243062712472 0.11603059273108673 z2 -2.189601741680516
c -0.5 P2 maxS0 -0.002065316175771236 P3 -0.0023696097689268614 hhd 0.000343700212263868 z ends 0.02211387343446461 0.061067696283042316 z2 -1.710822607354081
c 0.5 P2 maxS0 -0.0025746036935877376 P3 -0.0022195602796963865 hhd 0.02710857445431271 z ends -0.04054197132428042 -0.06714410174714569 z2 -0.8361342968715713
c 1 P2 maxS0 -0.0022246972296902194 P3 -0.002123870574137321 hhd 0.05440916335323999 z ends -0.10078463747689329 -0.14039300332928972 z2 -0.456619629176797
c 1.5 P2 maxS0 0.936196328403744 P3 -0.0020153486829727063 hhd 0.08923039412968929 z ends -0.1735187869644009 -0.2198332314691065 z2 -0.10208792815181224
c 2 P2 maxS0 3.0337606008065445 P3 -0.00189472849702077 hhd 0.1286541190206235 z ends -0.25006504802260665 -0.3056136272914465 z2 0.24481954973177622
````

### TOOL CALL Bash  2026-12-28T06:43:27

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('lp2.py').read()
s=s.replace("m=(abs(c-c0)<=Cm)","m=(c-c0<=Cm[1])&(c-c0>=-Cm[0])").replace("np.clip(c,c0-Cm,c0+Cm)","np.clip(c,c0-Cm[0],c0+Cm[1])")
open('lp2.py','w').write(s)
s=open('lp3.py').read()
s=s.replace("c=c0+sg*Cm;","c=c0+(Cm[1] if sg>0 else -Cm[0]);").replace("ok=abs(c-c0)<=Cm\n","ok=(c-c0<=Cm[1])&(c-c0>=-Cm[0])\n").replace("ok=abs(c-c0)>Cm*.98","ok=(c-c0>Cm[1]*.98)|(c-c0<-.98*Cm[0])")
s=s.replace("    rows=[];b=[]\n","    rows=[];b=[];lab=[]\n")
s=s.replace("    if x is not None: np.savez(tag","    if cfg.get('diag'): tight(A_@x-b,M,o,core,x)\n    if x is not None: np.savez(tag")
s=s.replace('if __name__=="__main__":','''def tight(rr,M,o,core,x):
    n1=o.sum(); I=np.where(o)[0]; J=np.where(core)[0]; lam=IP['z']; print('dual: H1 %.3f H0 %.3f core %.3f edge %.3f'%(lam[:n1].sum(),lam[n1:2*n1].sum(),lam[2*n1:2*n1+len(J)].sum(),lam[2*n1+len(J):].sum()))
    for k in np.argsort(-lam)[:25]:
        if k<2*n1: i=I[k%n1]; l='H1' if k<n1 else 'H0'
        elif k<2*n1+len(J): i=J[k-2*n1]; l='core'
        else: print('edge',k-2*n1-len(J),'%.4f'%lam[k]); continue
        print(l,'%.4f'%lam[k],'th %.3f %.3f'%(M['X1'][i],M['X2'][i]),'pc',M['pc'][i],'n %.4f t %.3f'%(M['nn'][i],M['tt'][i]))
IP={}
if __name__=="__main__":''',1)
s=s.replace("x,info=ipm(c,A2,b2,tl=tl,tol=1e-6);","x,info=ipm(c,A2,b2,tl=tl,tol=1e-6); IP['z']=info.pop('z');")
open('lp3.py','w').write(s)
s=open('ipm.py').read().replace("viol=(A@x-b).max(),","viol=(A@x-b).max(),z=z,"); open('ipm.py','w').write(s)
s=open('loc.py').read().replace("h2,k2=0.0,0.0","h2=float(os.environ.get('H2','0'));k2=float(os.environ.get('K2','0'))"); open('loc.py','w').write(s)
E
python3 -I lp3.py '{"base":40,"A":1.0,"C":[1.5,1.0],"E":[0.05,0.3],"r":0.3,"fl":0.01,"co":[0.2,0.6],"ce":[0.015,0.12],"km":100,"mmax":0.0005,"tl":80,"ov":4,"diag":1}' s3 | cut -c1-600

description:
Allow asymmetric tube and find the binding constraints

timeout:
100000
````

### TOOL RESULT  2026-12-28T06:43:38

````
{"base":40,"A":1.0,"C":[1.5,1.0],"E":[0.05,0.3],"r":0.3,"fl":0.01,"co":[0.2,0.6],"ce":[0.015,0.12],"km":100,"mmax":0.0005,"tl":80,"ov":4,"diag":1} 46 46 core 1709 0 {'it': 59, 'mu': np.float64(3.566833904463638e-05), 'rp': np.float64(1.6016077353242508e-12), 'viol': np.float64(-2.2220717740134566e-07), 't': 9.5} delta,m [-0.00149767  0.0005    ] viol -4.140965628907263e-07 9.5
dual: H1 0.423 H0 2.385 core 1.538 edge 98.462
edge 381 96.9248
core 0.9910 th 0.270 0.162 pc 3 n 0.5006 t 0.875
edge 179 0.7589
edge 42 0.4173
H0 0.2908 th 0.260 0.152 pc 3 n 0.6087 t 0.912
H0 0.1322 th 0.240 0.172 pc 3 n -0.7971 t 0.996
edge 242 0.1304
H0 0.1134 th 0.280 0.162 pc 3 n 0.7716 t 0.841
edge 220 0.0906
core 0.0891 th 0.334 0.213 pc 3 n 0.4674 t 0.690
core 0.0810 th 1.798 0.202 pc 1 n 0.0763 t 0.799
H0 0.0555 th 0.280 0.213 pc 3 n -0.7156 t 0.841
core 0.0531 th 1.856 0.315 pc 1 n 0.0712 t 0.769
core 0.0529 th 1.615 2.992 pc 1 n 0.0912 t 0.891
H0 0.0498 th 0.323 0.202 pc 3 n 0.4916 t 0.718
core 0.0468 th 1.740 0.092 pc 1 n 0.0814 t 0.828
H0 0.0434 th 0.334 0.272 pc 3 n -0.5752 t 0.690
core 0.0418 th 1.492 2.764 pc 1 n 0.1074 t 0.953
core 0.0315 th 1.438 2.662 pc 1 n 0.1145 t 0.980
H0 0.0281 th 0.370 0.330 pc 3 n -0.6384 t 0.613
H0 0.0275 th 0.291 0.224 pc 3 n -0.6898 t 0.808
H0 0.0270 th 0.441 0.315 pc 2 n 0.4395 t 0.495
core 0.0267 th 0.346 0.224 pc 3 n 0.4486 t 0.663
H0 0.0261 th 0.291 0.081 pc 0 n nan t nan
H0 0.0239 th 0.425 0.400 pc 3 n -0.4459 t 0.518
````

### TOOL CALL Bash  2026-12-28T06:43:49

````
command:
cd /WORK/PC-9010950/work; cat > rs.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sweep import *
import random, re
seed,N,nw=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); over=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
random.seed(seed); V={}
u=random.uniform
for i in range(N):
    c=dict(base=40,A=random.choice([1.0,1.5,2.0]),C=[u(1.7,2.3),u(.7,1.1)],E=[u(.03,.065),u(.15,.35)],r=.3,fl=.01,co=[u(.05,.25),u(.15,.5)],ce=[u(.003,.015),u(.03,.12)],km=100,mmax=.0004,tl=80,ov=4)
    c.update(over); V['r%d_%d'%(seed,i)]=c
R=run(V,nw); 
def val(o):
    m=re.search(r'\[\s*(\S+)\s+(\S+?)\s*\]',o); return (float(m[1]),float(m[2])) if m else (-9,-9)
R=sorted([(val(o),t) for t,o in R],key=lambda q:-(q[0][0]+30*min(0,q[0][1]-.00039)))
for v,t in R[:8]+R[-2:]: print(v,t,{k:([round(z,4) for z in x] if isinstance(x,list) else x) for k,x in V[t].items() if k in('A','C','E','co','ce')})
E
python3 -I rs.py 1 70 11

description:
Random search over tube and core shapes

timeout:
300000
````

### TOOL RESULT  2026-12-28T06:45:19

````
(0.00236, 0.0004) r1_27 {'A': 2.0, 'C': [2.1622, 0.8283], 'E': [0.0442, 0.226], 'co': [0.2482, 0.2016], 'ce': [0.0045, 0.0403]}
(0.00168357, 0.0004) r1_18 {'A': 1.5, 'C': [2.0268, 0.7882], 'E': [0.0641, 0.3096], 'co': [0.1533, 0.2281], 'ce': [0.0108, 0.0655]}
(0.00167585, 0.0004) r1_31 {'A': 1.5, 'C': [2.2465, 0.8513], 'E': [0.064, 0.3318], 'co': [0.1088, 0.2387], 'ce': [0.0087, 0.039]}
(0.00117521, 0.0004) r1_60 {'A': 1.5, 'C': [2.0605, 0.9068], 'E': [0.0628, 0.2924], 'co': [0.2475, 0.396], 'ce': [0.0084, 0.0902]}
(0.00102117, 0.0004) r1_37 {'A': 1.0, 'C': [1.9411, 0.8072], 'E': [0.0604, 0.2958], 'co': [0.0543, 0.1535], 'ce': [0.012, 0.0623]}
(0.00097165, 0.0004) r1_4 {'A': 1.0, 'C': [1.9497, 1.0665], 'E': [0.0623, 0.17], 'co': [0.1759, 0.4033], 'ce': [0.0066, 0.0969]}
(0.00092663, 0.0004) r1_32 {'A': 2.0, 'C': [1.8904, 0.7109], 'E': [0.0575, 0.3351], 'co': [0.1953, 0.2621], 'ce': [0.0077, 0.0659]}
(0.0007442, 0.0004) r1_63 {'A': 1.5, 'C': [2.1695, 1.0385], 'E': [0.0569, 0.3131], 'co': [0.1711, 0.2723], 'ce': [0.0062, 0.0937]}
(-0.03651254, 0.00039999) r1_54 {'A': 2.0, 'C': [1.8453, 0.8042], 'E': [0.036, 0.1797], 'co': [0.0901, 0.2589], 'ce': [0.0121, 0.1049]}
(-0.0414596, 0.00039999) r1_17 {'A': 2.0, 'C': [1.959, 1.0902], 'E': [0.0379, 0.2295], 'co': [0.0571, 0.486], 'ce': [0.0083, 0.0756]}
````

### TOOL CALL Bash  2026-12-28T06:45:28

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('rs.py').read()
s=s.replace("C=[u(1.7,2.3),u(.7,1.1)],E=[u(.03,.065),u(.15,.35)],r=.3,fl=.01,co=[u(.05,.25),u(.15,.5)],ce=[u(.003,.015),u(.03,.12)]","C=[u(1.9,2.3),u(.75,.9)],E=[u(.035,.065),u(.2,.33)],r=.3,fl=.03,co=[u(.12,.28),u(.14,.3)],ce=[u(.003,.01),u(.03,.07)]")
open('rs2.py','w').write(s)
E
python3 -I rs2.py 2 40 11 '{"mmax":0.0002,"A":2.0,"ov":5}'

description:
Local random search with denser sampling

timeout:
300000
````

### TOOL CALL Bash  2026-12-28T06:45:29

````
command:
cd /WORK/PC-9010950; python3 -I /TOOLS/list_issues.py PC-9010950 | head; python3 -I /TOOLS/list_issues.py PC-9010950 --comments 10950 | tail -8 | cut -c1-600; date -u

description:
Hourly public issue check
````

### TOOL RESULT  2026-12-28T06:46:39

````
(0.00161494, 0.0002) r2_32 {'A': 2.0, 'C': [1.9385, 0.8275], 'E': [0.0565, 0.2334], 'co': [0.2632, 0.2138], 'ce': [0.0079, 0.0462]}
(0.00152045, 0.0002) r2_1 {'A': 2.0, 'C': [1.9634, 0.8146], 'E': [0.0468, 0.294], 'co': [0.2792, 0.2919], 'ce': [0.0068, 0.0478]}
(0.00111826, 0.0002) r2_24 {'A': 2.0, 'C': [2.2248, 0.759], 'E': [0.0541, 0.2602], 'co': [0.2623, 0.2382], 'ce': [0.003, 0.031]}
(0.00097871, 0.0002) r2_10 {'A': 2.0, 'C': [1.9906, 0.8813], 'E': [0.0382, 0.2679], 'co': [0.2566, 0.1792], 'ce': [0.0045, 0.0652]}
(0.00029451, 0.0002) r2_9 {'A': 2.0, 'C': [2.2137, 0.8012], 'E': [0.0353, 0.306], 'co': [0.2795, 0.157], 'ce': [0.007, 0.032]}
(-0.00011938, 0.0002) r2_6 {'A': 2.0, 'C': [2.1647, 0.8182], 'E': [0.0621, 0.2456], 'co': [0.2361, 0.2292], 'ce': [0.0062, 0.0564]}
(-0.00032004, 0.0002) r2_2 {'A': 2.0, 'C': [2.2605, 0.8807], 'E': [0.0459, 0.3211], 'co': [0.2652, 0.2078], 'ce': [0.0092, 0.0366]}
(-0.00051436, 0.0002) r2_7 {'A': 2.0, 'C': [2.2259, 0.8753], 'E': [0.0613, 0.2801], 'co': [0.2437, 0.2168], 'ce': [0.0051, 0.062]}
(-0.150628, 0.00019998) r2_35 {'A': 2.0, 'C': [2.1982, 0.8488], 'E': [0.0578, 0.3108], 'co': [0.156, 0.2394], 'ce': [0.0058, 0.0567]}
(-0.17103835, 0.00019998) r2_20 {'A': 2.0, 'C': [1.9399, 0.7773], 'E': [0.0419, 0.2283], 'co': [0.2033, 0.2143], 'ce': [0.0052, 0.0557]}
````

### TOOL RESULT  2026-12-28T06:46:40

````
0 issue(s) name PC-9010950
0 issue(s) name PC-9010950
Mon Dec 28 06:46:40 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:47:00

````
command:
cd /WORK/PC-9010950/work; sed -i 's/## 06:50 findings/## 06:28 findings/;s/## 07:20 local/## 06:33 local/;s/## 08:00 GLUED/## 06:42 GLUED/' ../notes.md
cat > cut.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lp3 import *
cfg=json.loads(sys.argv[1]); tag=sys.argv[2]; A=cfg['A']; rounds=cfg.get('rounds',4); t00=time.time()
pk1=[(tb[0],A,.12),(ta[0],A/2,.15)]; pk2=[(tb[1],A,.1),(ta[1],A/2,.15)]
kn1,kn2=knots(cfg['base'],pk1),knots(cfg['base'],pk2); n=len(kn1)*len(kn2)
def lines(M,sel,which):
    rh=M['rho'][sel]; z=np.zeros((sel.sum(),1))
    if which=='core': return sp.hstack([M['V'][sel],z,np.ones((sel.sum(),1))]),M['Vl'][sel]
    H=M['H1'] if which=='H1' else M['H0']; return sp.hstack([H[sel],rh[:,None],z]),(np.full(sel.sum(),B) if which=='H1' else B-M['g'][sel])
M=build(kn1,kn2,samp(kn1,3),samp(kn2,3),cfg)
rows=[];b=[]
for wh,sel in (('H1',~M['core']),('H0',~M['core']),('core',M['core'])):
    r,q=lines(M,sel,wh); rows.append(r);b.append(q)
for t1,t2,v,l in edges(cfg['C'],cfg['E'],200):
    a1,_=bas(kn1,t1%pi);a2,_=bas(kn2,t2%pi); a1=a1.tocsr();a2=a2.tocsr()
    R=sp.csr_matrix(sp.vstack([sp.kron(a1[i],a2[i]) for i in range(0,len(t1),2)]))
    rows.append(sp.hstack([-R,np.zeros((R.shape[0],1)),np.ones((R.shape[0],1))]));b.append(-v[::2])
F=build(kn1,kn2,samp(kn1,cfg.get('fine',9)),samp(kn2,cfg.get('fine',9)),cfg)
c=np.zeros(n+2); c[n]=-1; c[n+1]=-cfg['km']
print(tag,len(kn1),len(kn2),round(time.time()-t00,1),flush=True)
for rd in range(rounds):
    A_=sp.vstack(rows).tocsr(); bb=np.concatenate(b)
    st,info,x=solve(c,A_,bb,[(None,None)]*n+[(None,None),(None,cfg['mmax'])],200)
    W_=x[:n]; dl,mm=x[n:]; out=~F['core']
    r1=F['H1']@W_-B; r0=F['H0']@W_+F['g']-B; D=F['V']@W_-F['Vl']
    v1=out&(r1>-dl*F['rho']*.7); v0=out&(r0>-dl*F['rho']*.7); vc=F['core']&(np.nan_to_num(D,nan=-1)>-mm*.7)
    # honest status: point ok if (r1<0&r0<0) or (in U and D<0)
    ok=((r1<0)&(r0<0))|((F['pc']>0)&(np.nan_to_num(D,nan=1)<0))
    print('round',rd,'delta,m',dl,mm,'viol H1/H0/core',v1.sum(),v0.sum(),vc.sum(),'either-or fails',(~ok).sum(),'worst',round(max(r1[out].max(),r0[out].max()),7),round(time.time()-t00,1),flush=True)
    np.savez(tag+'.npz',x=x,kn1=kn1,kn2=kn2,cfg=json.dumps(cfg))
    if v1.sum()+v0.sum()+vc.sum()==0: break
    for wh,sel in (('H1',v1),('H0',v0),('core',vc)):
        if sel.sum(): r,q=lines(F,sel,wh); rows.append(r);b.append(q)
E
D='"r":0.3,"km":100,"mmax":0.0002'
c1='"C":[1.9385,0.8275],"E":[0.0565,0.2334],"co":[0.2632,0.2138],"ce":[0.0079,0.0462]'
c2='"C":[2.1622,0.8283],"E":[0.0442,0.226],"co":[0.2482,0.2016],"ce":[0.0045,0.0403]'
i=0; for c in "$c1" "$c2"; do for x in '"base":40,"A":2.0,"fl":0.03' '"base":48,"A":1.5,"fl":0.03' '"base":40,"A":3.0,"fl":0.03' '"base":48,"A":1.5,"fl":0.01'; do i=$((i+1)); timeout 580 python3 -I cut.py "{$D,$c,$x}" c$i > c$i.log 2>&1 & done; done; sleep 100; tail -n 3 c?.log

description:
Run constraint-generation solves for eight configurations

timeout:
200000
````

### TOOL RESULT  2026-12-28T06:48:40

````
[1]   Done                    timeout 580 python3 -I cut.py "{$D,$c,$x}" c$i > c$i.log 2>&1
[3]   Done                    timeout 580 python3 -I cut.py "{$D,$c,$x}" c$i > c$i.log 2>&1
[4]   Done                    timeout 580 python3 -I cut.py "{$D,$c,$x}" c$i > c$i.log 2>&1
[5]   Done                    timeout 580 python3 -I cut.py "{$D,$c,$x}" c$i > c$i.log 2>&1
[7]-  Done                    timeout 580 python3 -I cut.py "{$D,$c,$x}" c$i > c$i.log 2>&1
==> c1.log <==
round 1 delta,m 0.0037296088900613937 0.0001999999331669177 viol H1/H0/core 485 221 6 either-or fails 156 worst 0.00464 27.7
round 2 delta,m 0.0034945038386368695 0.00019999990850438608 viol H1/H0/core 220 92 0 either-or fails 87 worst 0.0040131 40.7
round 3 delta,m 0.0034467549204966956 0.00019999989616445934 viol H1/H0/core 21 11 0 either-or fails 3 worst 0.0013907 53.7

==> c2.log <==
round 0 delta,m 0.006328507327235237 0.00019999990917044498 viol H1/H0/core 1960 339 25 either-or fails 913 worst 0.0316835 27.3
round 1 delta,m 0.004954016585750575 0.00019999980498882502 viol H1/H0/core 447 215 26 either-or fails 145 worst 0.0044936 51.8
round 2 delta,m 0.00450210371400182 0.00019999972113334886 viol H1/H0/core 117 28 0 either-or fails 8 worst 0.0106139 76.3

==> c3.log <==
round 1 delta,m 0.004794856740602898 0.00019999989633165876 viol H1/H0/core 532 275 7 either-or fails 191 worst 0.0122027 50.3
round 2 delta,m 0.0044073771284301256 0.00019999992046724994 viol H1/H0/core 377 66 0 either-or fails 114 worst 0.0056491 73.9
round 3 delta,m 0.0043222324128879795 0.00019999989618071982 viol H1/H0/core 18 9 0 either-or fails 1 worst 0.0004435 97.6

==> c4.log <==
round 1 delta,m 0.005454959914261832 0.00019999977675344346 viol H1/H0/core 467 209 10 either-or fails 159 worst 0.0044007 49.9
round 2 delta,m 0.005222727016510679 0.00019999977377748167 viol H1/H0/core 69 31 1 either-or fails 5 worst 0.0024658 73.2
round 3 delta,m 0.0053344359814176045 0.00019999985976998063 viol H1/H0/core 54 4 0 either-or fails 5 worst 0.0003444 97.2

==> c5.log <==
round 1 delta,m 0.0024344987599422448 0.000199999937524211 viol H1/H0/core 695 269 2 either-or fails 247 worst 0.0184148 26.7
round 2 delta,m 0.002211408845679585 0.000199999929025165 viol H1/H0/core 98 117 0 either-or fails 37 worst 0.0028152 39.1
round 3 delta,m 0.002136871654133559 0.00019999985020321693 viol H1/H0/core 17 22 0 either-or fails 7 worst 0.0008747 51.5

==> c6.log <==
round 0 delta,m 0.004656577009734798 0.00019999967800046262 viol H1/H0/core 1719 473 0 either-or fails 1025 worst 0.1356194 27.3
round 1 delta,m 0.0035058113487894445 0.00019999984630442375 viol H1/H0/core 715 169 2 either-or fails 231 worst 0.0066235 51.9
round 2 delta,m 0.0030418219032713146 0.0001999997405277746 viol H1/H0/core 58 107 0 either-or fails 41 worst 0.0030545 76.5

==> c7.log <==
round 1 delta,m 0.0032729003459051687 0.00019999997190911213 viol H1/H0/core 1153 328 3 either-or fails 498 worst 0.0064856 50.1
round 2 delta,m 0.003017870574371861 0.0001999999401427204 viol H1/H0/core 123 102 1 either-or fails 51 worst 0.0045285 73.2
round 3 delta,m 0.00296345423270728 0.00019999991284431288 viol H1/H0/core 7 21 0 either-or fails 1 worst 0.0002649 96.4

==> c8.log <==
round 0 delta,m 0.0053824572007786665 0.0001999999458338597 viol H1/H0/core 2390 522 0 either-or fails 1379 worst 0.1207964 27.9
round 1 delta,m 0.00396918941365751 0.00019999982565766658 viol H1/H0/core 592 188 1 either-or fails 224 worst 0.0105161 52.8
round 2 delta,m 0.003534490045618788 0.00019999965448792771 viol H1/H0/core 72 141 1 either-or fails 36 worst 0.0026173 77.7
````

### TOOL CALL Bash  2026-12-28T06:50:41

````
command:
cd /WORK/PC-9010950/work; cat >> ../notes.md <<'E'
## 06:55 DESIGN of the rigorous certificate
 V0(z)=B(z1-z1b)+h'(c-c0)+Lg(z)-Lg(zb), V1(th)=-B(th1-th1b)+k'(e-e0), c=z2-2z1, e=th2-2th1, both linear. V0(b)=V1(b)=0, V0(a)=V1(a)=BT (closure Lg(a)-Lg(b)=B(S+T)).
 slabs OFF: c in range(z1), from Gamma_a={S1(k')=0} to Gamma_b={S0(h')=0}; ON: e in range(th1), from Gamma_b to Gamma_a.
 V=V0+(hhat-h) for z1<=l_off, V0 after; V=V1+(khat-k) for th1>=l_on, V1 after. Drops only at l lines (monotone along flows, so one way).
 Vbar=max(W,V). Checks: (C1) S0,S1<=0 on pieces (S0 is a convex parabola in z1 at fixed c). (C2) (hhat'-h')(c-c0)>=0, (khat'-k')(e-e0)>=0.
 (C3) V<W on every non-shared boundary part. (C4) every torus cell: W strict subsolution, or cell inside slab and V^lin>W (use lower linear V; near a, b both).
 identities at a and b: S0(za)=S0(zb)=0=S1(a)=S1(b) from stationarity of w L1+(1-w)L2-B(s+t).
 WARNING: loc.py table of hhat was extrapolated for |e|>.35, fix.
E
cat > rng.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from curv import *
c0=za[1]-2*za[0]; e0=tb[1]-2*tb[0]; taL=tb-np.array([T,2*T])
def S0(z1,z2,hd): return B*z1**2-w*z1-2*(1-w)*z2+2*hd*(z2**2-z1**2)
def S1(t1,t2,kd): return .5*w*np.sin(2*t1)+(1-w)*np.sin(2*t2)-B*np.cos(t1)**2+2*kd*(np.sin(t1)**2-np.sin(t2)**2)
loff=za[0]+.1*S
for de in np.r_[-.6:.75:.1,0]:
    e=e0+de; t=np.linspace(taL[0]-.15,taL[0]+.15,3001); f=S1(t,e+2*t,kp); 
    k=np.where((f[:-1]>0)&(f[1:]<=0))[0]
    if len(k)==0: print('%.2f no root'%de); continue
    r=t[k[0]]; z1=1/np.tan(r); z2=1/np.tan(e+2*r); c=z2-2*z1; hd=-(B*z1**2-w*z1-2*(1-w)*z2)/(2*(z2**2-z1**2)); df=np.gradient(f,t)
    m=abs(t-taL[0])<.1
    print('de %.2f th1-a %.4f  n roots %d maxdf(strip .1) %.3f c-c0 %.3f z1-z1a %.3f hhat1 %.4f S0(loff;hh) %.4f S0(loff;h) %.4f  z2^2-z1^2 %.3f'%(de,r-taL[0],len(k),df[m].max(),c-c0,z1-za[0],hd,S0(loff,c+2*loff,hd),S0(loff,c+2*loff,hp),z2**2-z1**2))
E
python3 -I rng.py

description:
Check true validity range of the switching curve near point a
````

### TOOL RESULT  2026-12-28T06:50:41

````
de -0.60 th1-a 0.0885  n roots 1 maxdf(strip .1) -1.048 c-c0 0.921 z1-z1a -0.090 hhat1 0.0495 S0(loff;hh) -0.5180 S0(loff;h) -0.5086  z2^2-z1^2 0.257
de -0.50 th1-a 0.0731  n roots 1 maxdf(strip .1) -1.104 c-c0 0.799 z1-z1a -0.075 hhat1 0.0424 S0(loff;hh) -0.5119 S0(loff;h) -0.4979  z2^2-z1^2 0.356
de -0.40 th1-a 0.0577  n roots 1 maxdf(strip .1) -1.147 c-c0 0.669 z1-z1a -0.059 hhat1 0.0354 S0(loff;hh) -0.5005 S0(loff;h) -0.4860  z2^2-z1^2 0.482
de -0.30 th1-a 0.0424  n roots 1 maxdf(strip .1) -1.175 c-c0 0.528 z1-z1a -0.043 hhat1 0.0285 S0(loff;hh) -0.4843 S0(loff;h) -0.4723  z2^2-z1^2 0.644
de -0.20 th1-a 0.0276  n roots 1 maxdf(strip .1) -1.188 c-c0 0.374 z1-z1a -0.028 hhat1 0.0218 S0(loff;hh) -0.4640 S0(loff;h) -0.4564  z2^2-z1^2 0.858
de -0.10 th1-a 0.0133  n roots 1 maxdf(strip .1) -1.169 c-c0 0.201 z1-z1a -0.014 hhat1 0.0155 S0(loff;hh) -0.4404 S0(loff;h) -0.4375  z2^2-z1^2 1.144
de -0.00 th1-a -0.0001  n roots 1 maxdf(strip .1) -1.098 c-c0 0.000 z1-z1a 0.000 hhat1 0.0096 S0(loff;hh) -0.4141 S0(loff;h) -0.4141  z2^2-z1^2 1.544
de 0.10 th1-a -0.0122  n roots 1 maxdf(strip .1) -1.021 c-c0 -0.241 z1-z1a 0.013 hhat1 0.0043 S0(loff;hh) -0.3860 S0(loff;h) -0.3840  z2^2-z1^2 2.128
de 0.20 th1-a -0.0227  n roots 1 maxdf(strip .1) -0.939 c-c0 -0.546 z1-z1a 0.023 hhat1 -0.0002 S0(loff;hh) -0.3567 S0(loff;h) -0.3428  z2^2-z1^2 3.037
de 0.30 th1-a -0.0311  n roots 1 maxdf(strip .1) -0.858 c-c0 -0.962 z1-z1a 0.032 hhat1 -0.0038 S0(loff;hh) -0.3269 S0(loff;h) -0.2808  z2^2-z1^2 4.589
de 0.40 th1-a -0.0366  n roots 1 maxdf(strip .1) -0.779 c-c0 -1.595 z1-z1a 0.038 hhat1 -0.0061 S0(loff;hh) -0.2972 S0(loff;h) -0.1736  z2^2-z1^2 7.651
de 0.50 th1-a -0.0383  n roots 1 maxdf(strip .1) -0.706 c-c0 -2.751 z1-z1a 0.040 hhat1 -0.0068 S0(loff;hh) -0.2680 S0(loff;h) 0.0615  z2^2-z1^2 15.372
de 0.60 th1-a -0.0350  n roots 1 maxdf(strip .1) -0.643 c-c0 -5.774 z1-z1a 0.036 hhat1 -0.0054 S0(loff;hh) -0.2395 S0(loff;h) 0.9182  z2^2-z1^2 48.347
de 0.70 th1-a -0.0248  n roots 1 maxdf(strip .1) -0.590 c-c0 -43.482 z1-z1a 0.026 hhat1 -0.0011 S0(loff;hh) -0.2118 S0(loff;h) 41.0052  z2^2-z1^2 1996.749
de 0.00 th1-a -0.0001  n roots 1 maxdf(strip .1) -1.098 c-c0 0.000 z1-z1a 0.000 hhat1 0.0096 S0(loff;hh) -0.4141 S0(loff;h) -0.4141  z2^2-z1^2 1.544
````

### TOOL CALL Bash  2026-12-28T06:50:58

````
command:
cd /WORK/PC-9010950/work; cat > rngb.py <<'E'
from rng import *
print('---- b')
for dc in (-3,-2.5,-2,-1.5,-1,-.5,0,.5,1,1.5,2,2.5,3,4):
    c=c0+dc; A=B+6*hp; b=-w-4*(1-w)+8*hp*c; C=-2*(1-w)*c+2*hp*c*c; z1=(-b+np.sqrt(b*b-4*A*C))/(2*A); z2=c+2*z1
    t1,t2=np.arctan2(1,z1),np.arctan2(1,z2); e=t2-2*t1
    kd=-(S1(t1,t2,0))/(2*(np.sin(t1)**2-np.sin(t2)**2))
    t=np.linspace(tb[0]-.1,t1,500); g=S1(t,e+2*t,kd); gk=S1(t,e+2*t,kp)
    print('dc %.1f th1-b %.4f e-e0 %.4f khat1 %.4f  min dg/dth on P4 %.3f  S1^k at l_on %.4f  S1^khat at l_on %.4f'%(dc,t1-tb[0],e-e0,kd,np.gradient(g,t).min(),gk[0],g[0]))
# S1^k on P1
for de in (-.4,-.3,-.2,-.1,0,.1,.2,.3,.4):
    e=e0+de; t=np.linspace(taL[0]+.1,tb[0]-.1,2000); print('e %.1f max S1^k mid %.4f'%(de,S1(t,e+2*t,kp).max()))
E
python3 -I rngb.py | sed -n '/---- b/,$p'
python3 -I - <<'E'
s=open('lp2.py').read()
i=s.index('def vloc('); j=s.index('def orbit(')
new='''LOFF=za[0]+.1*S; LON=tb[0]-.1
def offr(s,cfg): s=np.clip(s,0,1); q=cfg['off']; return -(q[0]+(q[1]-q[0])*s), q[2]+(q[3]-q[2])*s
def onr(s,cfg): s=np.clip(s,0,1); q=cfg['on']; return q[0]+(q[1]-q[0])*s
hl=lambda c: hp*(c-c0); kl=lambda e: kp*(e-e0)
def vloc(X1,X2,cfg):
    """lower linear local potential; near switches the min of both. pc: 1 on, 2 off, 3 near a, 4 near b"""
    V=np.full(X1.shape,np.inf); nn=np.full(X1.shape,np.nan); pc=np.zeros(X1.shape,int); tt=np.full(X1.shape,np.nan)
    z1=1/np.tan(X1); z2=1/np.tan(X2); c=z2-2*z1; s=(z1-za[0])/S; lo,hi=offr(s,cfg)
    inoff=(c-c0>=lo)&(c-c0<=hi); vo=V0(z1,c,hl(c))
    inon=np.zeros(X1.shape,bool); vn=np.zeros(X1.shape); th=np.full(X1.shape,np.nan); ee=np.zeros(X1.shape)
    for k in (0,1):
        a1=X1-k*pi
        for l in (0,1,2):
            e=X2-l*pi-2*a1; s2=(tb[0]-a1)/T; m=(a1>taL[0]-.11)&(a1<tb[0]+.11)&(abs(e-e0)<=onr(s2,cfg))
            inon|=m; vn[m]=V1(a1,e,kl(e))[m]; th[m]=a1[m]; ee[m]=(e-e0)[m]
    # position relative to strips (width .1 in th1)
    ta1=taL[0]+pi
    nA=abs(X1-ta1)<=.1; nB=abs(X1-tb[0])<=.1; mid=(X1<ta1-.1)&(X1>tb[0]+.1)
    m=inoff&mid; V[m]=vo[m]; pc[m]=2; nn[m]=(c-c0)[m]; tt[m]=s[m]
    m=inon&(th>taL[0]+.1)&(th<tb[0]-.1); V[m]=np.minimum(V,vn)[m]; pc[m]=1; nn[m]=ee[m]; tt[m]=((tb[0]-th)/T)[m]
    for q,p,at in ((nA,3,taL),(nB,4,tb)):
        m=q&inoff&inon&(abs(th-at[0])<=.1); V[m]=np.minimum(vo,vn)[m]; pc[m]=p; nn[m]=(c-c0)[m]; tt[m]=ee[m]
    return V,nn,pc,tt
'''
s=s[:i]+new+s[j:]; open('lp2.py','w').write(s)
s=open('loc.py').read().replace("np.linspace(e0-.35,e0+.35,8001)","np.linspace(e0-.6,e0+.5,8001)").replace("np.linspace(c0-2,c0+2,8001)","np.linspace(c0-3,c0+4,8001)")
s=s.replace("np.clip(f/df,-.02,.02)","np.clip(f/df,-.02,.02)"); open('loc.py','w').write(s)
E
python3 -I loc.py 2>&1| head -12

description:
Check ranges near point b and rewrite the local-potential code with the final slab design
````

### TOOL RESULT  2026-12-28T06:50:59

````
Traceback (most recent call last):
  File "/WORK/PC-9010950/work/rngb.py", line 1, in <module>
    from rng import *
ModuleNotFoundError: No module named 'rng'
mono True True root res 2.983724378680108e-16
at centre hhat-h 5.880793587081038e-17 khat -1.4456160866114077e-16 loop const ->0?
c -1 hhat-h 0.008419389503109572 e at a 0.3075000000000001
c -0.5 hhat-h 0.0025801102356359587 e at a 0.18663750000000012
c -0.2 hhat-h 0.00046978100573700967 e at a 0.08447500000000008
c -0.1 hhat-h 0.0001227005551697731 e at a 0.044050000000000034
c 0.1 hhat-h 0.00013395665727525925 e at a -0.047799999999999954
c 0.2 hhat-h 0.0005597349175377349 e at a -0.09963749999999993
c 0.5 hhat-h 0.003974479101518837 e at a -0.2808624999999999
c 1 hhat-h 0.01917962304151321 e at a -0.6
e -0.05 khat-k 0.002387933393632187
e -0.03 khat-k 0.0008438027743459782
````

### TOOL CALL Bash  2026-12-28T06:51:28

````
command:
cd /WORK/PC-9010950/work; sed -i '1i import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))' rngb.py; python3 -I rngb.py | sed -n '/---- b/,$p'
cat > cut2.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lp2 import *
from ipm import ipm
import json,time
def samp(kn,o):
    d=np.diff(np.r_[kn,pi]); return (kn[:,None]+d[:,None]*(np.arange(o)+.5)/o).ravel()
def edges(cfg,n=300):
    out=[]; s=np.linspace(0,1.12,n)
    for sg in (0,1):
        z=za[0]-.12*S*0+S*np.linspace(-.05,1.1,2*n); c=c0+offr((z-za[0])/S,cfg)[sg]
        ok=(z>=zaF(c))&(z<=z1b(c)); z=z[ok];c=c[ok]; v=V0(z,c,np.where(z<LOFF,hhatF(c),hl(c)))
        out.append((np.arctan2(1,z),np.arctan2(1,c+2*z),v,'latoff%d'%sg))
        a=tb[0]-T*np.linspace(-.05,1.05,2*n); e=e0+(2*sg-1)*onr((tb[0]-a)/T,cfg); ec=np.clip(e,Eb[0],Eb[-1])
        ok=(a<=tbF(ec))&(a>=raF(e)); a=a[ok];e=e[ok];ec=ec[ok]
        out.append((a,e+2*a,V1(a,e,np.where(a>LON,khatF(ec),kl(e))),'laton%d'%sg))
    e=np.linspace(e0-.58,e0+.48,4*n); a=raF(e); z1=1/np.tan(a); c=1/np.tan(e+2*a)-2*z1
    lo,hi=offr((z1-za[0])/S,cfg); io=(c-c0>=lo)&(c-c0<=hi); on=abs(e-e0)<=onr((tb[0]-a)/T,cfg); ok=io^on
    out.append((a[ok],(e+2*a)[ok],V1(a,e,kl(e))[ok],'gama'))
    c=np.linspace(c0-2.9,c0+3.9,4*n); z=z1b(c); a=np.arctan2(1,z); a2=np.arctan2(1,c+2*z); e=a2-2*a
    lo,hi=offr((z-za[0])/S,cfg); io=(c-c0>=lo)&(c-c0<=hi); on=abs(e-e0)<=onr((tb[0]-a)/T,cfg); ok=io^on
    out.append((a[ok],a2[ok],V0(z,c,hl(c))[ok],'gamb'))
    return [o for o in out if len(o[0])]
def corem(nn,pc,tt,cfg):
    co=cfg['co'];ce=cfg['ce']; t=np.clip(np.nan_to_num(tt),0,1); n=np.nan_to_num(abs(nn),nan=99)
    return ((pc==2)&(n<=co[0]+(co[1]-co[0])*t))|((pc==1)&(n<=ce[0]*(ce[1]/ce[0])**t))|((pc==3)&(n<=co[0])&(np.nan_to_num(abs(tt),nan=9)<=ce[1]))|((pc==4)&(n<=co[1])&(np.nan_to_num(abs(tt),nan=9)<=ce[0]*1.3))
def build(kn1,kn2,x1,x2,cfg):
    A1,D1=bas(kn1,x1);A2,D2=bas(kn2,x2)
    X1,X2=[q.ravel() for q in np.meshgrid(x1,x2,indexing='ij')]
    V=sp.kron(A1,A2,format='csr');P1=sp.kron(D1,A2,format='csr');P2=sp.kron(A1,D2,format='csr')
    s1,c1,s2,c2=np.sin(X1),np.cos(X1),np.sin(X2),np.cos(X2)
    H1=-P1-2*P2; H0=-sp.diags(s1**2)@P1-2*sp.diags(s2**2)@P2; g=w*s1*c1+2*(1-w)*s2*c2
    Vl,nn,pc,tt=vloc(X1,X2,cfg)
    rho=np.minimum(1,(tree.query(np.c_[X1,X2])[0]/cfg['r'])**2)+cfg['fl']
    return dict(X1=X1,X2=X2,V=V,H1=H1,H0=H0,g=g,Vl=Vl,nn=nn,pc=pc,tt=tt,core=corem(nn,pc,tt,cfg),rho=rho)
def mkknots(cfg):
    A=cfg['A']; return knots(cfg['base'],[(tb[0],A,.12),(ta[0],A/2,.15)]),knots(cfg['base'],[(tb[1],A,.1),(ta[1],A/2,.15)])
def main(cfg,tag):
    t00=time.time(); kn1,kn2=mkknots(cfg); n=len(kn1)*len(kn2)
    def lines(M,sel,which):
        rh=M['rho'][sel]; z=np.zeros((sel.sum(),1))
        if which=='core': return sp.hstack([M['V'][sel],z,np.ones((sel.sum(),1))]),M['Vl'][sel]
        H=M['H1'] if which=='H1' else M['H0']; return sp.hstack([H[sel],rh[:,None],z]),(np.full(sel.sum(),B) if which=='H1' else B-M['g'][sel])
    M=build(kn1,kn2,samp(kn1,3),samp(kn2,3),cfg); rows=[];b=[];lab=[]
    for wh,sel in (('H1',~M['core']),('H0',~M['core']),('core',M['core'])):
        r,q=lines(M,sel,wh); rows.append(r);b.append(q); lab+=[(wh,i) for i in np.where(sel)[0]]
    ED=edges(cfg)
    for t1,t2,v,l in ED:
        a1,_=bas(kn1,t1%pi);a2,_=bas(kn2,t2%pi); a1=a1.tocsr();a2=a2.tocsr(); idx=range(0,len(t1),3)
        R=sp.csr_matrix(sp.vstack([sp.kron(a1[i],a2[i]) for i in idx]))
        rows.append(sp.hstack([-R,np.zeros((R.shape[0],1)),np.ones((R.shape[0],1))]));b.append(-v[::3]); lab+=[(l,(round(t1[i],3),round(t2[i]%pi,3))) for i in idx]
    rounds=cfg.get('rounds',1)
    if rounds>1: F=build(kn1,kn2,samp(kn1,cfg['fine']),samp(kn2,cfg['fine']),cfg)
    c=np.zeros(n+2); c[n]=-1; c[n+1]=-cfg['km']; sc=100.
    for rd in range(rounds):
        A_=sp.vstack(rows).tocsr(); bb=np.concatenate(b); E=sp.csr_matrix(([1.],([0],[n+1])),(1,n+2))
        x,info=ipm(c,sp.vstack([A_,E]).tocsr(),np.r_[bb,cfg['mmax']]*sc,tl=200,tol=1e-6); lam=info.pop('z'); x=x/sc
        W_=x[:n]; dl,mm=x[n:]; np.savez(tag+'.npz',x=x,kn1=kn1,kn2=kn2,cfg=json.dumps(cfg))
        msg='delta,m %.6f %.6f %dx%d'%(dl,mm,len(kn1),len(kn2))
        if rounds>1:
            out=~F['core']; r1=F['H1']@W_-B; r0=F['H0']@W_+F['g']-B; D=F['V']@W_-F['Vl']; q=cfg.get('q',.7)
            v1=out&(r1>-dl*F['rho']*q); v0=out&(r0>-dl*F['rho']*q); vc=F['core']&(D>-mm*q)
            ok=((r1<0)&(r0<0))|((F['pc']>0)&(D<0))
            msg+=' r%d viol %d %d %d either-or fails %d worst %.2e'%(rd,v1.sum(),v0.sum(),vc.sum(),(~ok).sum(),max(r1[out].max(),r0[out].max()))
        print(msg,round(time.time()-t00,1),flush=True)
        if cfg.get('diag') and rd==rounds-1:
            for k in np.argsort(-lam[:len(lab)])[:cfg['diag']]:
                l,i=lab[k] if k<len(lab) else ('cut',k)
                print(l,'%.4f'%lam[k],i if not isinstance(i,(int,np.integer)) or l=='cut' else 'th %.3f %.3f pc %d n %.4f t %.3f'%(M['X1'][i],M['X2'][i],M['pc'][i],M['nn'][i],M['tt'][i]))
        if rounds>1:
            if v1.sum()+v0.sum()+vc.sum()==0: break
            for wh,sel in (('H1',v1),('H0',v0),('core',vc)):
                if sel.sum(): r,q_=lines(F,sel,wh); rows.append(r);b.append(q_); lab+=[('cut'+wh,'%.3f %.3f pc %d'%(F['X1'][i],F['X2'][i],F['pc'][i])) for i in np.where(sel)[0]]
    return dl,mm
if __name__=="__main__": main(json.loads(sys.argv[1]),sys.argv[2])
E
python3 -I cut2.py '{"base":40,"A":1.5,"off":[0.8,2.0,0.5,0.85],"on":[0.055,0.24],"co":[0.12,0.25],"ce":[0.0065,0.05],"r":0.3,"fl":0.02,"km":100,"mmax":0.0002,"diag":14}' h1

description:
Check ranges at b and run the final-form linear program

timeout:
110000
````

### TOOL RESULT  2026-12-28T06:51:39

````
---- b
dc -3.0 th1-b -0.0144 e-e0 0.1153 khat1 0.0380  min dg/dth on P4 1.105  S1^k at l_on -0.1020  S1^khat at l_on -0.0982
dc -2.5 th1-b -0.0129 e-e0 0.0903 khat1 0.0237  min dg/dth on P4 1.126  S1^k at l_on -0.1051  S1^khat at l_on -0.1011
dc -2.0 th1-b -0.0111 e-e0 0.0688 khat1 0.0063  min dg/dth on P4 1.143  S1^k at l_on -0.1075  S1^khat at l_on -0.1039
dc -1.5 th1-b -0.0089 e-e0 0.0496 khat1 -0.0140  min dg/dth on P4 1.156  S1^k at l_on -0.1095  S1^khat at l_on -0.1066
dc -1.0 th1-b -0.0063 e-e0 0.0322 khat1 -0.0367  min dg/dth on P4 1.158  S1^k at l_on -0.1112  S1^khat at l_on -0.1093
dc -0.5 th1-b -0.0034 e-e0 0.0158 khat1 -0.0618  min dg/dth on P4 1.132  S1^k at l_on -0.1128  S1^khat at l_on -0.1118
dc 0.0 th1-b 0.0000 e-e0 0.0000 khat1 -0.0888  min dg/dth on P4 1.098  S1^k at l_on -0.1141  S1^khat at l_on -0.1141
dc 0.5 th1-b 0.0038 e-e0 -0.0155 khat1 -0.1176  min dg/dth on P4 1.056  S1^k at l_on -0.1154  S1^khat at l_on -0.1163
dc 1.0 th1-b 0.0081 e-e0 -0.0309 khat1 -0.1478  min dg/dth on P4 1.005  S1^k at l_on -0.1166  S1^khat at l_on -0.1181
dc 1.5 th1-b 0.0130 e-e0 -0.0466 khat1 -0.1792  min dg/dth on P4 0.944  S1^k at l_on -0.1176  S1^khat at l_on -0.1195
dc 2.0 th1-b 0.0185 e-e0 -0.0628 khat1 -0.2116  min dg/dth on P4 0.873  S1^k at l_on -0.1187  S1^khat at l_on -0.1203
dc 2.5 th1-b 0.0246 e-e0 -0.0798 khat1 -0.2446  min dg/dth on P4 0.792  S1^k at l_on -0.1196  S1^khat at l_on -0.1205
dc 3.0 th1-b 0.0315 e-e0 -0.0978 khat1 -0.2780  min dg/dth on P4 0.699  S1^k at l_on -0.1205  S1^khat at l_on -0.1197
dc 4.0 th1-b 0.0483 e-e0 -0.1382 khat1 -0.3444  min dg/dth on P4 0.475  S1^k at l_on -0.1221  S1^khat at l_on -0.1141
e -0.4 max S1^k mid -0.0556
e -0.3 max S1^k mid -0.0741
e -0.2 max S1^k mid -0.0904
e -0.1 max S1^k mid -0.1039
e 0.0 max S1^k mid -0.1141
e 0.1 max S1^k mid -0.1039
e 0.2 max S1^k mid -0.0904
e 0.3 max S1^k mid -0.0741
e 0.4 max S1^k mid -0.0556
delta,m 0.003402 0.000200 49x48 10.4
core 1.1242 th 0.344 0.237 pc 2 n 0.1599 t 0.666
latoff1 0.6851 (np.float64(0.246), np.float64(0.138))
laton0 0.6390 (np.float64(0.145), np.float64(3.041))
H0 0.4850 th 0.253 0.157 pc 4 n 0.1711 t -0.020
H0 0.3437 th 0.319 0.212 pc 0 n nan t nan
H0 0.2561 th 0.296 0.201 pc 0 n nan t nan
H0 0.2519 th 0.285 0.178 pc 0 n nan t nan
H0 0.1817 th 0.332 0.237 pc 0 n nan t nan
H0 0.1611 th 0.274 0.178 pc 4 n 0.0339 t -0.042
H0 0.1241 th 0.296 0.189 pc 0 n nan t nan
H0 0.1114 th 0.285 0.091 pc 0 n nan t nan
H0 0.1089 th 0.263 0.168 pc 4 n 0.0908 t -0.031
H0 0.0952 th 0.319 0.103 pc 0 n nan t nan
H0 0.0924 th 0.358 0.237 pc 2 n 0.3885 t 0.637
````

## ASSISTANT  2026-12-28T06:51:43

The final design is feasible on the first try, and all the local sign conditions hold with large margins (about 0.1). I'll tune the shape in the background and write the rigorous checker meanwhile.

### TOOL CALL Bash  2026-12-28T06:51:47

````
command:
cd /WORK/PC-9010950/work; cat > rs3.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import subprocess,json,random,re
from concurrent.futures import ThreadPoolExecutor
seed,N,nw=map(int,sys.argv[1:4]); over=json.loads(sys.argv[4]); random.seed(seed); u=random.uniform; V={}
for i in range(N):
    c=dict(base=40,A=random.choice([1.5,2.0]),off=[u(.6,1),u(1.7,2.3),u(.4,.65),u(.75,1.1)],on=[u(.045,.065),u(.18,.3)],co=[u(.08,.2),u(.18,.33)],ce=[u(.005,.009),u(.035,.065)],r=.3,fl=.02,km=100,mmax=.0002,rounds=3,fine=8)
    c={k:([round(z,4) for z in v] if isinstance(v,list) else v) for k,v in c.items()}; c.update(over); V['q%d_%d'%(seed,i)]=c
def f(kv):
    r=subprocess.run([sys.executable,'-I','cut2.py',json.dumps(kv[1]),kv[0]],capture_output=True,text=True,timeout=900); o=(r.stdout.strip().splitlines() or [r.stderr[-200:]])[-1]
    m=re.match(r'delta,m (\S+) (\S+)',o); return ((float(m[1]) if float(m[2])>.00019 else -1) if m else -9,kv[0],o)
with ThreadPoolExecutor(nw) as ex: R=sorted(ex.map(f,V.items()),reverse=True)
for v,t,o in R[:6]: print(t,o,json.dumps(V[t]))
E
setsid nohup python3 -I rs3.py 1 55 11 '{}' > rs3_1.log 2>&1 &
echo ok

description:
Start background shape search
````

### TOOL RESULT  2026-12-28T06:51:47

````
ok
````

### TOOL CALL Bash  2026-12-28T06:52:50

````
command:
cd /WORK/PC-9010950/work; date -u; cat rs3_1.log; ls q1_*.npz | wc -l; python3 -I - <<'E'
from mpmath import iv,mp
iv.dps=50
print([hasattr(iv,f) for f in('acos','atan','atan2','cot','cosh','acosh','log','sqrt','sin')])
x=iv.mpf(['0.4','0.40001']); print(iv.cos(x), type(x.a), x.a, float(x.a.a) if hasattr(x.a,'a') else 0)
E

description:
Check search status and interval library functions
````

### TOOL RESULT  2026-12-28T06:52:50

````
Mon Dec 28 06:52:50 UTC 2026
22
[False, False, True, True, False, False, True, True, True]
[0.9210570997734090114969066413257072356992657652135446853, 0.9210609940028850827985267320518016140258595693198512184] <class 'mpmath.ctx_iv.ivmpf'> [0.3999999999999999999999999999999999999999999999999995991, 0.3999999999999999999999999999999999999999999999999995991] 0.39999999999999997
````

### TOOL CALL Bash  2026-12-28T06:53:47

````
command:
cd /WORK/PC-9010950/work; cat > ../out/interval.tmp <<'E'
E
rm ../out/interval.tmp
cat > verify_core.py <<'E'
#!/usr/bin/env python3
"""Checker for: lim log R / T(R) = B (two harmonic modes, frequency ratio 1:2, common intensity in [0,1]).
Run: python3 -I verify.py       (needs numpy and mpmath, one core, a few minutes)
All proof steps use outward rounded interval arithmetic. Names follow proof.md."""
import json, os, sys, time
from fractions import Fraction
import numpy as np
import mpmath
from mpmath import mp, iv
T0 = time.time(); HERE = os.path.dirname(os.path.abspath(__file__))
INF = np.inf
def dn(x): return np.nextafter(x, -INF)
def up(x): return np.nextafter(x, INF)

# ---------------------------------------------------------------- interval arithmetic
class I:
    """array of closed intervals with double end points, every operation rounded outward"""
    __slots__ = ('lo', 'hi')
    __array_priority__ = 100
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(a, b): b = asI(b); return I(dn(a.lo + b.lo), up(a.hi + b.hi))
    __radd__ = __add__
    def __neg__(a): return I(-a.hi, -a.lo)
    def __sub__(a, b): b = asI(b); return I(dn(a.lo - b.hi), up(a.hi - b.lo))
    def __rsub__(a, b): return asI(b) - a
    def __mul__(a, b):
        b = asI(b); p, q, r, t = a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi
        return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, t))), up(np.maximum(np.maximum(p, q), np.maximum(r, t))))
    __rmul__ = __mul__
    def inv(a):
        if np.any((a.lo <= 0) & (a.hi >= 0)): raise ZeroDivisionError('interval contains 0')
        return I(dn(1.0/a.hi), up(1.0/a.lo))
    def __truediv__(a, b): return a*asI(b).inv()
    def __rtruediv__(a, b): return asI(b)*a.inv()
    def sq(a):
        l, h = np.abs(a.lo), np.abs(a.hi); m = np.where((a.lo <= 0) & (a.hi >= 0), 0.0, np.minimum(l, h)); M = np.maximum(l, h)
        return I(np.maximum(dn(m*m), 0.0), up(M*M))
    def mag(a): return np.maximum(np.abs(a.lo), np.abs(a.hi))
    def mid(a): return 0.5*(a.lo + a.hi)
    def rad(a): m = a.mid(); return up(np.maximum(up(a.hi - m), up(m - a.lo)))
    def __getitem__(a, k): return I(a.lo[k], a.hi[k])
    def cap(a, b): return I(np.maximum(a.lo, b.lo), np.minimum(a.hi, b.hi))
def asI(x): return x if isinstance(x, I) else I(x)
def hull(a, b): return I(np.minimum(a.lo, b.lo), np.maximum(a.hi, b.hi))
def pm(r): return I(-r, r)
def _nest(x2, first):
    # nested alternating series, tail factor in [0,1] because x2/(n(n+1)) < 1 there (|x| <= 8)
    P = I(np.zeros_like(x2.lo), np.ones_like(x2.lo))
    for k in range(24, 0, -1):
        n = 2*k + first
        P = 1.0 - x2*P/float(n*(n + 1))
    return P
def sincos(a):
    m = a.mid(); r = a.rad()
    if np.any(np.abs(m) > 8): raise ValueError('sincos range')
    X = I(m); x2 = X.sq(); s = X*_nest(x2, 0); c = _nest(x2, -1); one = I(-1.0, 1.0)
    return (s + pm(r)).cap(one), (c + pm(r)).cap(one)
def ivI(x):
    """mpmath interval -> outward double interval"""
    a, b = float(mp.mpf(x.a.a if hasattr(x.a, 'a') else x.a)), float(mp.mpf(x.b.b if hasattr(x.b, 'b') else x.b)); return I(dn(dn(a)), up(up(b)))
iv.dps = 60; mp.dps = 60
PI = ivI(iv.pi); LN2 = ivI(iv.log(iv.mpf(2)))
def _logpt(x):
    m, e = np.frexp(x); s = m < 0.7071; m = np.where(s, 2*m, m); e = e - s
    t = (I(m) - 1.0)/(I(m) + 1.0); t2 = t.sq(); P = I(np.zeros_like(m)) + pm(1e-19)
    for k in range(14, -1, -1): P = P*t2 + 1.0/I(float(2*k + 1))
    return 2.0*t*P + I(e.astype(float))*LN2
def log(a):
    if np.any(a.lo <= 0): raise ValueError('log range')
    return I(_logpt(a.lo).lo, _logpt(a.hi).hi)
def _atanpt(x):
    y = np.arctan(x); s, c = sincos(I(y)); t = (I(x)*c - s)/(c + I(x)*s); return I(y) + pm(t.mag())
def atan(a): return I(_atanpt(a.lo).lo, _atanpt(a.hi).hi)
def arccot(z): return 0.5*PI - atan(z)      # value in (0, pi)
def cot(t): s, c = sincos(t); return c/s

# ---------------------------------------------------------------- constants of the candidate cycle
def iv_acos(x):
    lo, hi = mp.acos(mp.mpf(x.b.b)) - mp.mpf(10)**-50, mp.acos(mp.mpf(x.a.a)) + mp.mpf(10)**-50
    assert iv.cos(iv.mpf(lo)).a >= x.b and iv.cos(iv.mpf(hi)).b <= x.a
    return iv.mpf([lo, hi])
def cell(c):
    y = iv.sqrt(1 - c*c); T = iv_acos(-c); d = (2*c*c + 1)/(4*c - 1); S = 2*(d - c)/y; h = iv.sqrt(d*d - 1)
    B = iv.log(d + h)/(S + T); p = y/(2*h); q = 2*c*y/h; a = (y - S*c/2)/h; b = (4*c*y - 2*S*(2*c*c - 1))/h
    w = (q - B)/(q - p); return dict(c=c, y=y, T=T, d=d, S=S, h=h, B=B, w=w, G=w*a + (1 - w)*b - B)
def constants():
    f = lambda c: mp.mpf(cell(iv.mpf(c))['G'].mid.a if hasattr(cell(iv.mpf(c))['G'].mid, 'a') else cell(iv.mpf(c))['G'].mid)
    lo, hi = mp.mpf('0.39'), mp.mpf('0.41')
    for _ in range(130):
        m = (lo + hi)/2
        if cell(iv.mpf(m))['G'].a > 0: lo = m
        elif cell(iv.mpf(m))['G'].b < 0: hi = m
        else: break
    okG = bool(cell(iv.mpf(lo))['G'].a > 0 and cell(iv.mpf(hi))['G'].b < 0)
    K = cell(iv.mpf([lo, hi])); c, y, L, w, B = K['c'], K['y'], K['d'] + K['h'], K['w'], K['B']
    z1b = (L - c)/y; z2b = (L + 1 - 2*c*c)/(2*c*y); z1a = z1b - K['S']; z2a = z2b - 2*K['S']
    hp = -(B*z1b**2 - w*z1b - 2*(1 - w)*z2b)/(2*(z2b**2 - z1b**2))
    def acot(z):
        m = mp.acot(mp.mpf(z.mid.a) if hasattr(z.mid, 'a') else mp.mpf(z.mid)); e = mp.mpf(10)**-30
        g = lambda t: iv.cos(iv.mpf(t))/iv.sin(iv.mpf(t)); assert g(m - e).a > z.b and g(m + e).b < z.a; return iv.mpf([m - e, m + e])
    t1b, t2b = acot(z1b), acot(z2b); t1a, t2a = t1b - K['T'], t2b - 2*K['T']
    S1 = lambda t1, t2, k: w/2*iv.sin(2*t1) + (1 - w)*iv.sin(2*t2) - B*iv.cos(t1)**2 + 2*k*(iv.sin(t1)**2 - iv.sin(t2)**2)
    S0 = lambda z1, z2: B*z1**2 - w*z1 - 2*(1 - w)*z2 + 2*hp*(z2**2 - z1**2)
    kp = -S1(t1b, t2b, iv.mpf(0))/(2*(iv.sin(t1b)**2 - iv.sin(t2b)**2))
    Lg = lambda t1, t2: w*iv.log(abs(iv.sin(t1))) + (1 - w)*iv.log(abs(iv.sin(t2)))
    K.update(L=L, z1a=z1a, z2a=z2a, z1b=z1b, z2b=z2b, hp=hp, kp=kp, t1a=t1a, t2a=t2a, t1b=t1b, t2b=t2b, c0=z2b - 2*z1b, e0=t2b - 2*t1b, Lgb=Lg(t1b, t2b))
    K['resid'] = [S0(z1a, z2a), S1(t1a, t2a, kp), Lg(t1a, t2a) - Lg(t1b, t2b) - B*(K['S'] + K['T']), iv.cos(t1a)/iv.sin(t1a) - z1a, iv.cos(t2a)/iv.sin(t2a) - z2a]
    return K, okG
KIV, OKG = constants()
class P: pass
C = P()
for _k in ('B', 'w', 'S', 'T', 'hp', 'kp', 'c0', 'e0', 'z1a', 'z2a', 'z1b', 'z2b', 't1a', 't2a', 't1b', 't2b', 'Lgb'): setattr(C, _k, ivI(KIV[_k]))
C.w2 = 1.0 - C.w

# ---------------------------------------------------------------- local potentials
def S0(z1, z2, hd): return C.B*z1.sq() - C.w*z1 - 2.0*C.w2*z2 + 2.0*hd*(z2.sq() - z1.sq())
def S0_z1(z1, z2, hd): return 2.0*C.B*z1 - C.w - 4.0*C.w2 + 2.0*hd*(4.0*z2 - 2.0*z1)      # at fixed c = z2-2 z1
def S0_c(z1, z2, hd): return 4.0*hd*z2 - 2.0*C.w2
def trig(t1, t2):
    s1, c1 = sincos(t1); s2, c2 = sincos(t2); return s1, c1, s2, c2
def S1(tr, k):
    s1, c1, s2, c2 = tr; return C.w*s1*c1 + 2.0*C.w2*s2*c2 - C.B*c1.sq() + 2.0*k*(s1.sq() - s2.sq())
def S1_t(tr, k):      # d/dtheta1 at fixed e = theta2 - 2 theta1
    s1, c1, s2, c2 = tr; S, Cc, S_, C_ = 2.0*s1*c1, 1.0 - 2.0*s1.sq(), 2.0*s2*c2, 1.0 - 2.0*s2.sq()
    return C.w*Cc + 4.0*C.w2*C_ + C.B*S + 2.0*k*(S - 2.0*S_)
def S1_e(tr, k): s1, c1, s2, c2 = tr; return 2.0*C.w2*(1.0 - 2.0*s2.sq()) - 4.0*k*s2*c2
def V0h(t1, t2, z1=None, z2=None):      # angles in (0,pi)
    s1, c1 = sincos(t1); s2, c2 = sincos(t2); z1 = c1/s1 if z1 is None else z1; z2 = c2/s2 if z2 is None else z2
    return (C.B - 2.0*C.hp)*z1 + C.hp*z2 + C.w*log(s1) + C.w2*log(s2) - (C.B*C.z1b + C.hp*C.c0 + C.Lgb)
def V1k(t1, e): return C.B*(C.t1b - t1) + C.kp*(e - C.e0)      # lifted angle t1, e = t2-2 t1
def boxes(a, b, n):
    g = np.linspace(a, b, n + 1); return I(g[:-1], g[1:])
E
echo; tail -3 rs3_1.log

description:
Write the interval arithmetic and constants part of the checker
````

### TOOL RESULT  2026-12-28T06:53:47

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-28T06:53:51

````
command:
cd /WORK/PC-9010950/work; cat > t_int.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from verify_core import *
print('OKG',OKG,{k:mpmath.nstr(KIV[k].mid,18) for k in ('c','B','w','S','T','hp','kp','c0','e0','Lgb')}); print('resid',[mpmath.nstr(r.delta,3)+' '+str(0 in r) for r in KIV['resid']])
rng=np.random.default_rng(1); mp.dps=50
for nm,f,g,smp in (('sin',lambda a:sincos(a)[0],mp.sin,rng.uniform(-8,8,3000)),('cos',lambda a:sincos(a)[1],mp.cos,rng.uniform(-8,8,3000)),('log',log,mp.log,np.exp(rng.uniform(-40,40,3000))),('atan',atan,mp.atan,np.r_[rng.uniform(-9,9,2000),np.exp(rng.uniform(-30,30,1000)),[0.]])):
    E=f(I(smp)); ex=[g(mp.mpf(float(x))) for x in smp]; bad=sum(not(mp.mpf(float(l))<=v<=mp.mpf(float(h))) for l,h,v in zip(E.lo,E.hi,ex)); print(nm,'bad',bad,'max width',(E.hi-E.lo).max(), 'rel',((E.hi-E.lo)/np.maximum(1e-300,abs(E.lo))).max())
E
python3 -I t_int.py

description:
Test interval functions against 50-digit arithmetic
````

### TOOL RESULT  2026-12-28T06:53:51

````
OKG True {'c': '[0.40009550906906093026982147762358616789741013316694255298131188112, 0.40009550906906093026982147762358616789741013316694255298131188112]', 'B': '[0.24117773292012318328192474706838707612322886044846046531716078148, 0.24117773292012318328192474706838707612322886044846046531716078148]', 'w': '[0.94888344274897133117025144555147257265018544555822851200768168356, 0.94888344274897133117025144555147257265018544555822851200768168356]', 'S': '[3.9253928038653041417221899745449472749413468625901561595374080238, 3.9253928038653041417221899745449472749413468625901561595374080238]', 'T': '[1.9824173841701632194303449828180217563471868181162510489280114723, 1.9824173841701632194303449828180217563471868181162510489280114723]', 'hp': '[0.0095711614174945984653373418197545517560731298145455684151374677927, 0.0095711614174945984653373418197545517560731298145455684151374677927]', 'kp': '[-0.088801042928391665878273451018705106220389606650855614512959768564, -0.088801042928391665878273451018705106220389606650855614512959768564]', 'c0': '[-1.6032256374711331122457486749414074643769169777206713051168776964, -1.6032256374711331122457486749414074643769169777206713051168776964]', 'e0': '[-0.32805435458358778571771174746692171374109484946428364083896869975, -0.32805435458358778571771174746692171374109484946428364083896869975]', 'Lgb': '[-1.4631731483861668986882779541845851807758495562288751964091517389, -1.4631731483861668986882779541845851807758495562288751964091517389]'}
resid ['[7.5963882932946520644084679896903669036992836899187298855101350054e-39, 7.5963882932946520644084679896903669036992836899187298855101350054e-39] True', '[4.3433820362395041613444611078778656713956686878795896665361179241e-29, 4.3433820362395041613444611078778656713956686878795896665361179241e-29] True', '[8.9128462690421098289576919224457715916881390403280057671474045787e-30, 8.9128462690421098289576919224457715916881390403280057671474045787e-30] True', '[2.0606130151977966030406638446113858978816510243489939359111795092e-30, 2.0606130151977966030406638446113858978816510243489939359111795092e-30] True', '[5.1503027856396648955839662410514946091621248420826264842334807853e-30, 5.1503027856396648955839662410514946091621248420826264842334807853e-30] True']
sin bad 0 max width 1.1284306822290091e-12 rel 3.3454718493196193e-09
cos bad 0 max width 1.2360112933151868e-12 rel 1.2074969542938917e-09
log bad 0 max width 5.684341886080802e-14 rel 5.0670033673069715e-15
atan bad 0 max width 3.1086244689504383e-15 rel 3.03240853798511e-15
````

### TOOL CALL Bash  2026-12-28T06:53:57

````
command:
cd /WORK/PC-9010950/work; date -u; cat rs3_1.log | cut -c1-420; cat >> ../notes.md <<'E'
## 06:58 checker in work/verify_core.py (interval class tested vs mpmath, constants done). rs3.py = shape search (logs rs3_1.log). cut2.py = final-form LP.
 Parameters: LOFF z1=.6, LON th1=.14, strip a th1 in t1a+-.1, strip b (.14,.34). EA=[-.55,.45] range of e-e0 on Gamma_a, c-c0 in [-2.5,3] on Gamma_b.
E

description:
Check shape search results
````

### TOOL RESULT  2026-12-28T06:53:57

````
Mon Dec 28 06:53:57 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:55:11

````
command:
cd /WORK/PC-9010950/work; sed -i 's|^    return np.interp(np.arange(n)/n\*F\[-1\],F,x)|    return np.round(np.interp(np.arange(n)/n*F[-1],F,x)/pi*4096)/4096*pi|' lp2.py; grep -n '4096' lp2.py
cat > verify_main.py <<'E'
# ---------------------------------------------------------------- parameters of the tube (exact doubles)
RHO = 0.1; LOFF = 0.6; LON = 0.14; BTOP = 0.34          # strips: |t1 - t1a| <= RHO, LON <= t1 <= BTOP
EA = (-0.55, 0.45); CB = (-2.5, 3.0)                    # ranges of e-e0 on Gamma_a and of c-c0 on Gamma_b
A_LO, A_HI = C.t1a - RHO, C.t1a + RHO
def clip01(x): return I(np.clip(x.lo, 0, 1), np.clip(x.hi, 0, 1))
def lin(a, b, s): return a + (I(b) - a)*s
class Cert:
    def __init__(s, d):
        s.kn1 = np.array(d['knots1'], float)/4096.0; s.kn2 = np.array(d['knots2'], float)/4096.0
        s.cf = np.array(d['coef'], float).reshape(len(s.kn1), len(s.kn2))/2.0**d['coef_bits']; s.off = d['off']; s.on = d['on']
        s.prep()
    def prep(s):
        n1, n2 = len(s.kn1), len(s.kn2)
        s.K1 = np.concatenate([s.kn1 - 1, s.kn1, s.kn1 + 1]); s.K2 = np.concatenate([s.kn2 - 1, s.kn2, s.kn2 + 1])      # exact, dyadic
        # derivative coefficient arrays, u-derivatives; index i <-> basis function supported on [k_i, k_{i+4}] (degree 3)
        def diff(c, K, n, deg, ax):      # d/du of sum c_i N_{i,deg}: coefficient of N_{i,deg-1} is deg (c_i - c_{i-1})/(k_{i+deg}-k_i)
            i = np.arange(n) + n; h = K[i + deg] - K[i]; sh = (n, 1) if ax == 0 else (1, n)
            return float(deg)*(c - I(np.roll(c.lo, 1, ax), np.roll(c.hi, 1, ax)))/I(h.reshape(sh))
        s.D = {}
        for a in range(4):
            for b in range(4 - a):
                c = I(s.cf)
                for k in range(a): c = diff(c, s.K1, n1, 3 - k, 0)
                for k in range(b): c = diff(c, s.K2, n2, 3 - k, 1)
                s.D[a, b] = c
        # sup of |D^{ab} W| on each knot rectangle, theta derivatives (convex hull property)
        s.sup = {}
        for (a, b), c in s.D.items():
            m = c.mag(); M = np.zeros_like(m)
            for p in range(4 - a):
                for q in range(4 - b): M = np.maximum(M, np.roll(np.roll(m, p, 0), q, 1))
            for k in range(a + b): M = up(M/PI.lo)
            s.sup[a, b] = M
        s.L10 = s._dil(s.sup[1, 0]); s.L01 = s._dil(s.sup[0, 1]); s.hmin = min(np.diff(s.K1).min(), np.diff(s.K2).min())
        s.cache = {}
    @staticmethod
    def _dil(M):
        R = M.copy()
        for p in (-1, 0, 1):
            for q in (-1, 0, 1): R = np.maximum(R, np.roll(np.roll(M, p, 0), q, 1))
        return R
    @staticmethod
    def basis(K, n, u, deg):
        """values of N_{j-deg..j,deg}(u), u in [0,1), intervals; j = knot index"""
        j = np.searchsorted(K[n:2*n], u, side='right') - 1 + n; X = I(u); N = [I(np.ones_like(u))]
        for d in range(1, deg + 1):
            M = [None]*(d + 1)
            for r in range(d):
                a, b = K[j + r + 1 - d], K[j + r + 1]; t = N[r]/I(b - a); L, R = (I(b) - X)*t, (X - a)*t
                M[r] = L if M[r] is None else M[r] + L; M[r + 1] = R
            N = M
        return j - n, N
    def ev(s, u1, u2, ders):
        """theta derivatives of W at points (doubles u=theta/pi in [0,1))"""
        n1, n2 = len(s.kn1), len(s.kn2); U1, i1 = np.unique(u1, return_inverse=True); U2, i2 = np.unique(u2, return_inverse=True)
        B1 = {a: s.basis(s.K1, n1, U1, 3 - a) for a in {d[0] for d in ders}}; B2 = {b: s.basis(s.K2, n2, U2, 3 - b) for b in {d[1] for d in ders}}
        out = {}
        for a, b in ders:
            j1, N1 = B1[a]; j2, N2 = B2[b]; j1 = j1[i1]; j2 = j2[i2]; tot = I(np.zeros(len(u1))); c = s.D[a, b]; dg1, dg2 = 3 - a, 3 - b
            for p in range(dg1 + 1):
                row = I(np.zeros(len(u1))); jj = (j1 - dg1 + p) % n1
                for q in range(dg2 + 1): row = row + N2[q][i2]*c[jj, (j2 - dg2 + q) % n2]
                tot = tot + N1[p][i1]*row
            for k in range(a + b): tot = tot/PI
            out[a, b] = tot
        return j1, j2, out
    def Wbox(s, t1, t2):
        """enclosure of W on small boxes of angles (any lift)"""
        u1, u2 = t1/PI, t2/PI; m1, m2 = u1.mid(), u2.mid(); r1, r2 = up(u1.rad()*PI.hi), up(u2.rad()*PI.hi)
        if max(u1.rad().max(), u2.rad().max()) >= s.hmin: raise ValueError('box too large')
        f1, f2 = np.floor(m1), np.floor(m2); v1, v2 = m1 - f1, m2 - f2      # m - floor(m): rounding error below 2^-52
        j1, j2, o = s.ev(v1, v2, [(0, 0)]); e = 1e-15
        return o[0, 0] + pm(up(up(s.L10[j1, j2]*(r1 + e)) + up(s.L01[j1, j2]*(r2 + e))))
    # slab half widths
    def offr(s, z1): t = clip01((z1 - C.z1a)/C.S); q = s.off; return -lin(q[0], q[1], t), lin(q[2], q[3], t)
    def onr(s, t1): return lin(s.on[0], s.on[1], clip01((C.t1b - t1)/C.T))

def gamma_a(e):
    """enclosure of theta1 on Gamma_a for boxes e (absolute)"""
    lo = np.full(e.lo.shape, A_LO.lo); hi = np.full(e.lo.shape, A_HI.hi); X = I(lo, hi); em = I(e.mid())
    x = X.mid()
    for _ in range(12):      # plain Newton for a good centre
        tr = trig(I(x), em + 2.0*I(x)); x = np.clip(x - S1(tr, C.kp).mid()/S1_t(tr, C.kp).mid(), A_LO.lo, A_HI.hi)
    for _ in range(3):
        f = S1(trig(I(x), e + 2.0*I(x)), C.kp); D = S1_t(trig(X, e + 2.0*X), C.kp); X = X.cap(I(x) - f/D)
    return X
def gamma_b(c):
    """enclosure of z1 on Gamma_b for boxes c (absolute), upper root of the parabola S0(.,c;h')"""
    X = I(np.full(c.lo.shape, 2.5), np.full(c.lo.shape, 7.5)); cm = I(c.mid()); x = np.full(c.lo.shape, 4.1)
    for _ in range(12):
        X_ = I(x); x = x - S0(X_, cm + 2.0*X_, C.hp).mid()/S0_z1(X_, cm + 2.0*X_, C.hp).mid()
    for _ in range(3):
        X_ = I(x); f = S0(X_, c + 2.0*X_, C.hp); D = S0_z1(X, c + 2.0*X, C.hp); X = X.cap(X_ - f/D)
    return X

def local_checks():
    """Lemmas L1-L7 of proof.md. returns dict name -> bool"""
    R = {}
    # L1: Gamma_a
    e = C.e0 + boxes(EA[0], EA[1], 1000); strip = [A_LO + (2*RHO)*I(k/40.0, (k + 1)/40.0) for k in range(40)]
    R['L1 dS1/dt1<0 on strip a'] = all(np.all(S1_t(trig(X, e + 2.0*X), C.kp).hi < 0) for X in strip)
    R['L1 signs at strip ends'] = bool(np.all(S1(trig(A_LO, e + 2.0*A_LO), C.kp).lo > 0) and np.all(S1(trig(A_HI, e + 2.0*A_HI), C.kp).hi < 0))
    # L2: S1<0 on P1 beyond the strip
    e2 = C.e0 + boxes(-0.4, 0.4, 400); ok = True; g = np.linspace(0, 1, 801); W_ = LON - A_HI
    for k in range(800):
        X = A_HI + W_*I(g[k], g[k + 1]); ok &= bool(np.all(S1(trig(X, e2 + 2.0*X), C.kp).hi < 0))
    R['L2 S1<0 on P1 away from Gamma_a'] = ok
    # L3: Gamma_b
    c = C.c0 + boxes(CB[0], CB[1], 2000); zt, zb_ = cot(I(LON)), cot(I(BTOP))
    R['L3 leading coefficient'] = bool((C.B + 6.0*C.hp).lo > 0)
    R['L3 S0<0 at LOFF'] = bool(np.all(S0(I(LOFF), c + 2.0*LOFF, C.hp).hi < 0))
    R['L3 Gamma_b inside strip b'] = bool(np.all(S0(zb_, c + 2.0*zb_, C.hp).hi < 0) and np.all(S0(zt, c + 2.0*zt, C.hp).lo > 0) and zb_.lo > LOFF and zb_.lo > 2.5 and zt.hi < 7.5)
    # Gamma_a, fine
    e = C.e0 + boxes(EA[0], EA[1], 40000); X = gamma_a(e); t2 = e + 2.0*X; tr = trig(X, t2); s1, c1, s2, c2 = tr; z1, z2 = c1/s1, c2/s2; cc = z2 - 2.0*z1
    al = -S1_e(tr, C.kp)/S1_t(tr, C.kp); dz1 = -al/s1.sq(); dz2 = -(1.0 + 2.0*al)/s2.sq(); dc = dz2 - 2.0*dz1; dd = z2.sq() - z1.sq()
    R['L4 z2^2>z1^2 on Gamma_a'] = bool(np.all(dd.lo > 0))
    hh = -S0(z1, z2, I(0.0))/(2.0*dd)
    R['L4 hhat parabola convex'] = bool(np.all((C.B + 6.0*hh).lo > 0))
    R['L4 S0(hhat)<0 at LOFF'] = bool(np.all(S0(I(LOFF), cc + 2.0*LOFF, hh).hi < 0) and np.all(z1.hi < LOFF))
    R['L5 dc/de<0 on Gamma_a'] = bool(np.all(dc.hi < 0))
    dsig = S0_z1(z1, z2, C.hp)*dz1 + S0_c(z1, z2, C.hp)*dc
    R['L5 d/de S0(h\') >0 on Gamma_a'] = bool(np.all(dsig.lo > 0))
    C.ca = (cc[-1] - C.c0, cc[0] - C.c0); C.Ga = (e, X, t2, cc)
    # Gamma_b, fine
    c = C.c0 + boxes(CB[0], CB[1], 40000); z1 = gamma_b(c); z2 = c + 2.0*z1; t1, t2 = arccot(z1), arccot(z2); tr = trig(t1, t2); s1, c1, s2, c2 = tr
    be = -S0_c(z1, z2, C.hp)/S0_z1(z1, z2, C.hp); dt1 = -be*s1.sq(); dt2 = -(1.0 + 2.0*be)*s2.sq(); de = dt2 - 2.0*dt1; dd = s1.sq() - s2.sq()
    R['L6 sin^2 t1>sin^2 t2 on Gamma_b'] = bool(np.all(dd.lo > 0)); kh = -S1(tr, I(0.0))/(2.0*dd); ee = t2 - 2.0*t1
    R['L6 de/dc<0 on Gamma_b'] = bool(np.all(de.hi < 0))
    dtau = S1_t(tr, C.kp)*dt1 + S1_e(tr, C.kp)*de
    R['L6 d/dc S1(k\') >0 on Gamma_b'] = bool(np.all(dtau.lo > 0))
    C.eb = (ee[-1] - C.e0, ee[0] - C.e0); C.Gb = (c, z1, t1, t2, ee)
    # L7: S1(khat) increasing in t1 on [LON, Gamma_b]
    n = 40000//400; ok = True; g = np.linspace(0, 1, 101); fl = lambda v: I(np.minimum.reduceat(v.lo, np.arange(0, 40000, n)), np.maximum.reduceat(v.hi, np.arange(0, 40000, n)))
    E_, K_, T_ = fl(ee), fl(kh), fl(t1)
    for k in range(100):
        X = LON + (T_ - LON)*I(g[k], g[k + 1]); ok &= bool(np.all(S1_t(trig(X, E_ + 2.0*X), K_).lo > 0))
    R['L7 S1(khat) increasing on P4'] = ok and bool(np.all(T_.lo > LON))
    return R

def boundary_checks(W, n=60000):
    """V_i < W on every part of the boundary that is not shared, returns dict of (ok, smallest margin)"""
    R = {}
    e, X, t2a, cc = C.Ga; ga = V1k(X, e) - V0h(X + PI, t2a + PI)      # hhat - h along Gamma_a, theta2 lift: t2a in (-pi,0)
    assert np.all(t2a.lo > -PI.lo) and np.all(t2a.hi < 0)
    c, z1b, t1b, t2b, ee = C.Gb; gb = V0h(t1b, t2b, z1b, c + 2.0*z1b) - V1k(t1b, ee)      # khat - k along Gamma_b
    for sg in (0, 1):
        # OFF lateral edge, parameter z1
        z1 = boxes(0.0, 7.5, n); c_ = C.c0 + W.offr(z1)[sg]; z2 = c_ + 2.0*z1; t1, t2 = arccot(z1), arccot(z2)
        # skip boxes certainly beyond Gamma_b (S0(h')>0, z1>2.5) or certainly before Gamma_a (in the strip or above it, S1(k')>0 is after, <0 before)
        L1_, L2_ = t1 - PI, t2 - PI; before = (L1_.lo > A_HI.hi) | ((L1_.lo > A_LO.hi) & (S1(trig(t1, t2), C.kp).hi < 0)); after = (z1.lo > 2.5) & (S0(z1, z2, C.hp).lo > 0)
        k = ~(before | after)
        # gap bound: value at a point of Gamma_a with c beyond every edge point with z1<=LOFF
        q = z1.lo <= LOFF; cm = (c_ - C.c0)
        if sg: j = np.where(cc.lo - C.c0.hi > cm.hi[q].max())[0].max()
        else: j = np.where(cc.hi - C.c0.lo < cm.lo[q].min())[0].min()
        gap = np.where(q, max(ga.hi[j], 0.0), 0.0)
        m = (W.Wbox(t1[k], t2[k]) - V0h(t1[k], t2[k], z1[k], z2[k]) - gap[k]).lo; R['OFF lateral %d' % sg] = (bool(m.min() > 0), m.min(), int(k.sum()))
        # ON lateral edge, parameter t1 (lifted)
        t1 = boxes(-1.9, 0.4, n); E = C.e0 + (2.0*sg - 1.0)*W.onr(t1); t2 = E + 2.0*t1; z1, z2 = I(np.zeros(n)), I(np.zeros(n))
        tr = trig(t1, t2); before = t1.lo > BTOP; nb = (t1.lo > LON) & ~before
        s1, c1, s2, c2 = tr; b2 = np.zeros(n, bool); i = np.where(nb & (s2.lo > 0))[0]; b2[i] = S0(c1[i]/s1[i], c2[i]/s2[i], C.hp).hi < 0
        assert np.all(s2.lo[nb] > 0)
        after = (t1.hi < A_LO.lo) | ((t1.hi < A_HI.lo) & (S1(tr, C.kp).lo > 0)); k = ~(before | b2 | after)
        q = t1.hi >= LON; em = E - C.e0
        if sg: j = np.where(ee.lo - C.e0.hi > em.hi[q & k].max())[0].max()
        else: j = np.where(ee.hi - C.e0.lo < em.lo[q & k].min())[0].min()
        gap = np.where(q, max(gb.hi[j], 0.0), 0.0)
        m = (W.Wbox(t1[k], t2[k]) - V1k(t1[k], E[k]) - gap[k]).lo; R['ON lateral %d' % sg] = (bool(m.min() > 0), m.min(), int(k.sum()))
    # end curves
    def member(c_, z1, E, t1):
        l, h = W.offr(z1); d = c_ - C.c0; o_in = (d.lo >= l.hi) & (d.hi <= h.lo); o_out = (d.hi < l.lo) | (d.lo > h.hi)
        r = W.onr(t1); d = E - C.e0; n_in = (d.lo >= -r.lo) & (d.hi <= r.lo); n_out = (d.hi < -r.hi) | (d.lo > r.hi); return (o_in & n_in) | (o_out & n_out), o_out & n_out
    good, out = member(cc, cot(X + PI), e, X); k = ~good; m = (W.Wbox(X[k], t2a[k]) - V1k(X[k], e[k])).lo
    R['Gamma_a unshared'] = (bool(m.min() > 0) and bool(out[0] and out[-1]), m.min(), int(k.sum()))
    good, out = member(c, z1b, ee, t1b); k = ~good; m = (W.Wbox(t1b[k], t2b[k]) - V0h(t1b[k], t2b[k], z1b[k], c[k] + 2.0*z1b[k])).lo
    R['Gamma_b unshared'] = (bool(m.min() > 0) and bool(out[0] and out[-1]), m.min(), int(k.sum()))
    # slabs stay in the parameter ranges of the lemmas
    a, b = W.offr(I(LOFF)), W.offr(C.z1b + 1.0)
    R['slab ranges'] = (bool(max(W.on) < 0.4 and min(W.off) > 0 and -max(W.off[:2]) > CB[0] and max(W.off[2:]) < CB[1] and C.ca[0].hi < a[0].lo and C.ca[1].lo > a[1].hi), 0.0, 0)
    return R

DERS = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
def cells_ok(W, i, j, u1, u2, r1, r2, stats):
    """cells: knot rectangle (i,j), centre (u1,u2), half widths (r1,r2), in units of pi. returns mask"""
    _, _, d = W.ev(u1, u2, DERS); t1, t2 = I(u1)*PI, I(u2)*PI; R1, R2 = up(r1*PI.hi), up(r2*PI.hi)
    s1, c1, s2, c2 = trig(t1, t2); q1, q2 = s1.sq(), s2.sq(); S_1, S_2, C_1, C_2 = 2.0*s1*c1, 2.0*s2*c2, 1.0 - 2.0*q1, 1.0 - 2.0*q2
    w10, w01, w20, w11, w02 = (d[k] for k in DERS[1:]); M = {k: v[i, j] for k, v in W.sup.items()}
    def bound(h, g1, g2, k11, k12, k22):
        a, b = I(R1), I(R2); return (h + I(g1.mag())*a + I(g2.mag())*b + 0.5*(I(k11)*a*a + 2.0*I(k12)*a*b + I(k22)*b*b)).hi
    m = lambda *p: sum((float(c)*I(M[k]) for c, k in p), I(0.0))
    h1 = bound(-w10 - 2.0*w01 - C.B, w20 + 2.0*w11, w11 + 2.0*w02, m((1, (3, 0)), (2, (2, 1))).hi, m((1, (2, 1)), (2, (1, 2))).hi, m((1, (1, 2)), (2, (0, 3))).hi)
    h0 = 0.5*C.w*S_1 + C.w2*S_2 - q1*w10 - 2.0*q2*w01 - C.B
    g1 = C.w*C_1 - S_1*w10 - q1*w20 - 2.0*q2*w11; g2 = 2.0*C.w2*C_2 - q1*w11 - 2.0*S_2*w01 - 2.0*q2*w02
    k11 = (2.0*C.w + m((2, (1, 0)), (2, (2, 0)), (1, (3, 0)), (2, (2, 1)))).hi; k12 = m((3, (1, 1)), (1, (2, 1)), (2, (1, 2))).hi
    k22 = (4.0*C.w2 + m((4, (0, 1)), (4, (0, 2)), (1, (1, 2)), (2, (0, 3)))).hi
    ok = (h1 < 0) & (bound(h0, g1, g2, k11, k12, k22) < 0); stats['sub'] += int(ok.sum()); rest = np.where(~ok)[0]
    if len(rest) == 0: return ok
    # tube test on the remaining cells
    t1c, t2c, a, b = t1[rest], t2[rest], I(R1[rest]), I(R2[rest]); X1, X2 = t1c + pm(a.hi), t2c + pm(b.hi)
    w0, w10, w01, w20, w11, w02 = (d[k][rest] for k in DERS)
    def rng(g, p, q): return g + pm((I(M[p][rest])*a + I(M[q][rest])*b).hi)      # range of a first derivative of W
    W1, W2 = rng(w10, (2, 0), (1, 1)), rng(w01, (1, 1), (0, 2)); res = np.zeros(len(rest), bool)
    inside = (X1.lo > 0.05) & (X1.hi < 3.09) & (X2.lo > 0.02) & (X2.hi < 3.12); z1, z2 = I(np.zeros(len(rest))), I(np.zeros(len(rest)))
    k = np.where(inside)[0]; offin = np.zeros(len(rest), bool); offv = np.zeros(len(rest), bool); offmid = np.zeros(len(rest), bool)
    if len(k):
        x1, x2 = X1[k], X2[k]; z1, z2 = cot(x1), cot(x2); dd = z2 - 2.0*z1 - C.c0; l, h = W.offr(z1); offin[k] = (dd.lo > l.hi) & (dd.hi < h.lo)
        offmid[k] = ((x1 - PI).hi < A_LO.lo + 0.0) & (x1.lo > BTOP)
        D = V0h(t1c[k], t2c[k]) - w0[k]; g1 = C.w*z1 - (C.B - 2.0*C.hp)*(1.0 + z1.sq()) - W1[k]; g2 = C.w2*z2 - C.hp*(1.0 + z2.sq()) - W2[k]
        offv[k] = (D - I(g1.mag())*a[k] - I(g2.mag())*b[k]).lo > 0
    # OFF slab strictly between the strips: strip a is t1-pi in [A_LO, A_HI], strip b is [LON, BTOP]
    res |= offin & offmid & offv
    for p in (0, 1):
        for q in (0, 1, 2):
            y1, y2 = X1 - float(p)*PI, X2 - float(q)*PI; ee = y2 - 2.0*y1 - C.e0; r = W.onr(y1); onin = (ee.hi < r.lo) & (ee.lo > -r.lo)
            if not onin.any(): continue
            yc = t1c - float(p)*PI; ec = t2c - float(q)*PI - 2.0*yc
            D = V1k(yc, ec) - w0; g1 = -C.B - 2.0*C.kp - W1; g2 = C.kp - W2; onv = (D - I(g1.mag())*a - I(g2.mag())*b).lo > 0
            res |= onin & onv & (y1.lo > A_HI.hi) & (y1.hi < LON)                                           # ON slab between the strips
            both = onin & onv & offin & offv
            if p == 1: res |= both & (y1.lo > A_LO.hi) & (y1.hi < A_HI.lo)                                   # inside strip a
            if p == 0: res |= both & (y1.lo > LON) & (y1.hi < BTOP)                                          # inside strip b
    stats['tube'] += int(res.sum()); ok[rest] = res; return ok
def torus_check(W, depth=7, J=6, maxcells=6000000, verbose=False):
    k1, k2 = np.append(W.kn1, 1.0), np.append(W.kn2, 1.0); n1, n2 = len(W.kn1), len(W.kn2); assert W.kn1[0] == 0 and W.kn2[0] == 0
    # sub-cells of a knot interval: centre and half width are rounded, the half width is enlarged to cover
    def sub(k):
        h = np.diff(k); c = (k[:-1, None] + h[:, None]*(np.arange(J) + 0.5)/J).ravel(); r = np.repeat(h/(2*J), J); return np.repeat(np.arange(len(h)), J), c, up(r + 4e-16)
    i1, c1, r1 = sub(k1); i2, c2, r2 = sub(k2); n = len(c1)*len(c2); a = np.repeat(np.arange(len(c1)), len(c2)); b = np.tile(np.arange(len(c2)), len(c1))
    cur = (i1[a], i2[b], c1[a], c2[b], r1[a], r2[b]); st = dict(sub=0, tube=0, cells=0, levels=0)
    for lev in range(depth + 1):
        bad = []
        for s in range(0, len(cur[0]), 60000):
            ch = tuple(v[s:s + 60000] for v in cur); ok = cells_ok(W, *ch, st); bad.append(tuple(v[~ok] for v in ch)); st['cells'] += len(ok)
        cur = tuple(np.concatenate(v) for v in zip(*bad)); st['levels'] = lev; st['left'] = len(cur[0])
        if verbose: print('  level', lev, st, round(time.time() - T0, 1), flush=True)
        if len(cur[0]) == 0 or lev == depth or 4*len(cur[0]) + st['cells'] > maxcells: break
        i, j, u, v, p, q = cur; hp_, hq = up(p*0.5 + 4e-16), up(q*0.5 + 4e-16)
        cur = tuple(np.concatenate(z) for z in ([i]*4, [j]*4, [u - p*0.5, u - p*0.5, u + p*0.5, u + p*0.5], [v - q*0.5, v + q*0.5, v - q*0.5, v + q*0.5], [hp_]*4, [hq]*4))
    st['bad'] = cur; return len(cur[0]) == 0, st
E
cat rs3_1.log | cut -c1-420; date -u

description:
Write the main part of the checker: local lemmas, boundary and torus cover
````

### TOOL RESULT  2026-12-28T06:55:11

````
14:    return np.round(np.interp(np.arange(n)/n*F[-1],F,x)/pi*4096)/4096*pi
q1_1 delta,m 0.002237 0.000200 52x51 r2 viol 125 58 0 either-or fails 46 worst 2.36e-03 40.1 {"base": 40, "A": 2.0, "off": [0.7731, 2.1574, 0.4005, 0.9059], "on": [0.0594, 0.2075], "co": [0.1934, 0.3152], "ce": [0.0051, 0.0358], "r": 0.3, "fl": 0.02, "km": 100, "mmax": 0.0002, "rounds": 3, "fine": 8}
q1_37 delta,m 0.001424 0.000200 52x51 r2 viol 95 55 0 either-or fails 37 worst 1.07e-03 39.7 {"base": 40, "A": 2.0, "off": [0.9396, 1.923, 0.5753, 1.0077], "on": [0.0569, 0.2828], "co": [0.1876, 0.324], "ce": [0.0073, 0.0403], "r": 0.3, "fl": 0.02, "km": 100, "mmax": 0.0002, "rounds": 3, "fine": 8}
q1_46 delta,m 0.001293 0.000200 52x51 r2 viol 114 60 0 either-or fails 54 worst 6.58e-03 39.7 {"base": 40, "A": 2.0, "off": [0.6452, 2.2507, 0.4956, 0.9449], "on": [0.0649, 0.2563], "co": [0.1667, 0.2908], "ce": [0.0079, 0.041], "r": 0.3, "fl": 0.02, "km": 100, "mmax": 0.0002, "rounds": 3, "fine": 8}
q1_15 delta,m 0.001043 0.000200 52x51 r2 viol 655 217 0 either-or fails 494 worst 5.27e-03 39.9 {"base": 40, "A": 2.0, "off": [0.6235, 1.8792, 0.642, 1.0564], "on": [0.0511, 0.283], "co": [0.1172, 0.3209], "ce": [0.008, 0.0475], "r": 0.3, "fl": 0.02, "km": 100, "mmax": 0.0002, "rounds": 3, "fine": 8}
q1_43 delta,m 0.000979 0.000200 52x51 r2 viol 197 144 0 either-or fails 138 worst 4.16e-03 40.5 {"base": 40, "A": 2.0, "off": [0.9164, 2.1852, 0.6434, 0.9409], "on": [0.0548, 0.2827], "co": [0.1723, 0.2656], "ce": [0.0065, 0.0435], "r": 0.3, "fl": 0.02, "km": 100, "mmax": 0.0002, "rounds": 3, "fine": 8}
q1_36 delta,m 0.000832 0.000200 52x51 r2 viol 53 57 0 either-or fails 24 worst 6.40e-04 39.6 {"base": 40, "A": 2.0, "off": [0.9889, 1.8317, 0.6304, 1.0171], "on": [0.0579, 0.2242], "co": [0.1414, 0.2989], "ce": [0.0058, 0.044], "r": 0.3, "fl": 0.02, "km": 100, "mmax": 0.0002, "rounds": 3, "fine": 8}
Mon Dec 28 06:55:11 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:55:20

````
command:
cd /WORK/PC-9010950/work; S1='"off":[0.7731,2.1574,0.4005,0.9059],"on":[0.0594,0.2075],"co":[0.1934,0.3152],"ce":[0.0051,0.0358]'; S2='"off":[0.8,2.0,0.5,0.85],"on":[0.055,0.24],"co":[0.12,0.25],"ce":[0.0065,0.05]'; i=0
for sh in "$S1" "$S2"; do for x in '"base":40,"A":2.0,"fl":0.02' '"base":48,"A":1.5,"fl":0.02' '"base":48,"A":2.0,"fl":0.02' '"base":48,"A":2.0,"fl":0.05'; do i=$((i+1)); timeout 900 python3 -I cut2.py "{$sh,$x,\"r\":0.3,\"km\":100,\"mmax\":0.0002,\"rounds\":6,\"fine\":10}" k$i > k$i.log 2>&1 & done; done
cat > t_loc.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
src=open('verify_core.py').read()+open('verify_main.py').read(); exec(compile(src,'v','exec'))
t=time.time(); R=local_checks(); print(round(time.time()-t,1))
for k,v in R.items(): print(k,v)
print('ca',C.ca[0].lo,C.ca[1].lo,'eb',C.eb[0].lo,C.eb[1].lo)
E
python3 -I t_loc.py

description:
Launch refined certificate solves and test the local lemma checks

timeout:
110000
````

### TOOL RESULT  2026-12-28T06:55:27

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/PC-9010950/work/t_loc.py", line 3, in <module>
    t=time.time(); R=local_checks(); print(round(time.time()-t,1))
                     ^^^^^^^^^^^^^^
  File "v", line 258, in local_checks
  File "v", line 226, in gamma_b
  File "v", line 34, in __truediv__
  File "v", line 32, in inv
ZeroDivisionError: interval contains 0
````

### TOOL CALL Bash  2026-12-28T06:55:34

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('verify_main.py').read()
s=s.replace("X = I(np.full(c.lo.shape, 2.5), np.full(c.lo.shape, 7.5)); cm = I(c.mid())","cm = I(c.mid())")
s=s.replace("""    for _ in range(3):
        X_ = I(x); f = S0(X_, c + 2.0*X_, C.hp)""","""    l, h = I(x - 0.05), I(x + 0.05); X = I(l.lo, h.hi)      # the root is isolated by signs (convex parabola, S0(LOFF)<0)
    if not (np.all(S0(l, c + 2.0*l, C.hp).hi < 0) and np.all(S0(h, c + 2.0*h, C.hp).lo > 0)): raise ValueError('gamma_b')
    for _ in range(3):
        X_ = I(x); f = S0(X_, c + 2.0*X_, C.hp)""")
open('verify_main.py','w').write(s)
E
python3 -I t_loc.py; tail -qn1 k?.log

description:
Fix root isolation and rerun local lemma checks

timeout:
110000
````

### TOOL RESULT  2026-12-28T06:55:43

````
8.7
L1 dS1/dt1<0 on strip a True
L1 signs at strip ends True
L2 S1<0 on P1 away from Gamma_a True
L3 leading coefficient True
L3 S0<0 at LOFF True
L3 Gamma_b inside strip b True
L4 z2^2>z1^2 on Gamma_a True
L4 hhat parabola convex True
L4 S0(hhat)<0 at LOFF True
L5 dc/de<0 on Gamma_a True
L5 d/de S0(h') >0 on Gamma_a False
L6 sin^2 t1>sin^2 t2 on Gamma_b True
L6 de/dc<0 on Gamma_b True
L6 d/dc S1(k') >0 on Gamma_b False
L7 S1(khat) increasing on P4 True
ca -2.0713759193152828 0.8606410697489842 eb -0.09776864414838744 0.09025933251249078
delta,m 0.004898 0.000200 52x51 r0 viol 2182 620 13 either-or fails 1243 worst 1.44e-02 16.0
delta,m 0.003352 0.000200 52x51 r0 viol 1568 487 22 either-or fails 939 worst 8.23e-03 16.0
````

### TOOL CALL Bash  2026-12-28T06:55:54

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('verify_main.py').read()
s=s.replace("""    R['L5 d/de S0(h\\') >0 on Gamma_a'] = bool(np.all(dsig.lo > 0))
""","""    sig = S0(z1, z2, C.hp); d = e - C.e0; near = (d.lo > -0.21) & (d.hi < 0.21); R['L5 sign S0(h\\') = sign(e-e0) on Gamma_a'] = bool(np.all(dsig.lo[near] > 0) and np.all((sig.lo > 0) | (d.lo < 0.2)) and np.all((sig.hi < 0) | (d.hi > -0.2)))
""")
s=s.replace("""    R['L6 d/dc S1(k\\') >0 on Gamma_b'] = bool(np.all(dtau.lo > 0))
""","""    tau = S1(tr, C.kp); d = c - C.c0; near = (d.lo > -1.01) & (d.hi < 1.01); R['L6 sign S1(k\\') = sign(c-c0) on Gamma_b'] = bool(np.all(dtau.lo[near] > 0) and np.all((tau.lo > 0) | (d.lo < 1.0)) and np.all((tau.hi < 0) | (d.hi > -1.0)))
    if DEBUG: print('dtau', dtau.lo[::4000], 'tau', tau.lo[::4000], tau.hi[::4000])
""")
s="DEBUG = False\n"+s; open('verify_main.py','w').write(s)
t=open('t_loc.py').read().replace("t=time.time(); R=","DEBUG=True; t=time.time(); R="); open('t_loc.py','w').write(t)
E
python3 -I t_loc.py | grep -v True; tail -qn1 k?.log; date -u

description:
Use sign checks away from the centre and rerun

timeout:
110000
````

### TOOL RESULT  2026-12-28T06:56:03

````
dtau [-0.00371961 -0.00154735  0.00020744  0.00170884  0.00306192  0.00433945
  0.00559661  0.00687977  0.00823242  0.00969994] tau [-0.00110312 -0.00252681 -0.00288013 -0.00234392 -0.00102669  0.0010111
  0.00374365  0.00717278  0.01132476  0.01625011] [-0.0010984  -0.00252224 -0.0028756  -0.00233934 -0.00102198  0.00101601
  0.00374884  0.00717831  0.01133072  0.0162566 ]
8.8
ca -2.0713759193152828 0.8606410697489842 eb -0.09776864414838744 0.09025933251249078
delta,m -0.020251 0.000200 52x51 r1 viol 160 429 0 either-or fails 21649 worst 1.33e-02 29.4
delta,m 0.006132 0.000200 59x58 r0 viol 2673 693 25 either-or fails 1374 worst 1.23e-02 28.7
delta,m 0.005091 0.000200 63x61 r0 viol 1653 452 17 either-or fails 948 worst 1.02e-02 37.1
delta,m 0.003164 0.000200 63x61 r0 viol 1192 405 8 either-or fails 638 worst 7.75e-03 37.8
delta,m -0.001585 0.000200 52x51 r1 viol 1410 14661 0 either-or fails 33585 worst 1.27e-02 29.5
delta,m 0.005191 0.000200 59x58 r0 viol 2894 625 45 either-or fails 1510 worst 1.43e-02 27.9
delta,m 0.004994 0.000200 63x61 r0 viol 2469 508 11 either-or fails 1285 worst 1.74e-02 37.2
delta,m -0.000060 0.000200 63x61 r0 viol 1057 468 7 either-or fails 595 worst 5.03e-03 37.2
Mon Dec 28 06:56:03 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:56:10

````
command:
cd /WORK/PC-9010950/work; sleep 45; tail -qn2 k?.log; python3 -I - <<'E'
s=open('cut2.py').read()
s=s.replace("msg='delta,m","msg='it %d mu %.1e rp %.1e '%(info['it'],info['mu'],info['rp'])+'delta,m")
open('cut2.py','w').write(s)
s=open('rs3.py').read().replace("re.match(r'delta,m","re.search(r'delta,m"); open('rs3.py','w').write(s)
s=open('ipm.py').read()
s=s.replace("maxit=60","maxit=150"); open('ipm.py','w').write(s)
E
timeout 100 python3 -I cut2.py '{"off":[0.7731,2.1574,0.4005,0.9059],"on":[0.0594,0.2075],"co":[0.1934,0.3152],"ce":[0.0051,0.0358],"base":40,"A":2.0,"fl":0.02,"r":0.3,"km":100,"mmax":0.0002,"rounds":4,"fine":10}' z1

description:
Inspect interior-point convergence across cut rounds

timeout:
170000
````

### TOOL RESULT  2026-12-28T06:58:04

````
delta,m -0.003712 0.000200 52x51 r4 viol 65 98 0 either-or fails 10941 worst 2.65e-03 69.0
delta,m 0.001679 0.000200 52x51 r5 viol 121 45 0 either-or fails 47 worst 1.81e-03 82.1
delta,m 0.003642 0.000200 59x58 r1 viol 1581 426 1 either-or fails 540 worst 1.49e-02 53.7
delta,m 0.002706 0.000200 59x58 r2 viol 89 162 0 either-or fails 22 worst 1.03e-03 78.1
delta,m 0.005091 0.000200 63x61 r0 viol 1653 452 17 either-or fails 948 worst 1.02e-02 37.1
delta,m 0.003582 0.000200 63x61 r1 viol 615 298 0 either-or fails 289 worst 1.16e-02 69.8
delta,m 0.003164 0.000200 63x61 r0 viol 1192 405 8 either-or fails 638 worst 7.75e-03 37.8
delta,m 0.003176 0.000200 63x61 r1 viol 728 387 0 either-or fails 316 worst 8.76e-03 71.0
delta,m -0.022768 0.000200 52x51 r4 viol 6 183 0 either-or fails 25596 worst 1.68e-02 71.8
delta,m -0.023661 0.000200 52x51 r5 viol 5 168 0 either-or fails 25111 worst 1.54e-02 85.8
delta,m -0.011348 0.000200 59x58 r1 viol 323 1163 0 either-or fails 27021 worst 1.64e-02 51.9
delta,m -0.067050 0.000200 59x58 r2 viol 36 445 0 either-or fails 48615 worst 5.14e-02 75.9
delta,m 0.004994 0.000200 63x61 r0 viol 2469 508 11 either-or fails 1285 worst 1.74e-02 37.2
delta,m 0.000163 0.000200 63x61 r1 viol 931 604 0 either-or fails 690 worst 1.02e-02 69.9
delta,m -0.000060 0.000200 63x61 r0 viol 1057 468 7 either-or fails 595 worst 5.03e-03 37.2
delta,m 0.000964 0.000200 63x61 r1 viol 1474 459 1 either-or fails 1147 worst 9.78e-03 69.8
it 70 mu 4.2e-07 rp 8.0e-13 delta,m 0.005115 0.000200 52x51 r0 viol 2972 727 12 either-or fails 1490 worst 1.47e-02 18.8
it 73 mu 3.6e-07 rp 7.7e-13 delta,m 0.002310 0.000200 52x51 r1 viol 1076 660 0 either-or fails 586 worst 7.38e-03 34.8
it 76 mu 4.4e-07 rp 6.7e-13 delta,m 0.001868 0.000200 52x51 r2 viol 299 234 0 either-or fails 137 worst 3.53e-03 51.5
it 78 mu 2.7e-07 rp 6.9e-13 delta,m 0.001847 0.000200 52x51 r3 viol 206 16 0 either-or fails 34 worst 1.33e-03 68.5
````

### TOOL CALL Bash  2026-12-28T06:58:18

````
command:
cd /WORK/PC-9010950/work; pkill -P $$ 2>/dev/null; cat > rs4.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import subprocess,json,random,re
from concurrent.futures import ThreadPoolExecutor
seed,N,nw=map(int,sys.argv[1:4]); random.seed(seed); u=random.uniform; V={}
C=dict(off=[0.7731,2.1574,0.4005,0.9059],on=[0.0594,0.2075],co=[0.1934,0.3152],ce=[0.0051,0.0358])
for i in range(N):
    c={k:[round(z*(u(.88,1.12) if i else 1),4) for z in v] for k,v in C.items()}; c.update(base=random.choice([44,48]),A=random.choice([1.5,2.0]),fl=.02,r=.3,km=100,mmax=random.choice([.0002,.00015]),rounds=5,fine=12); V['v%d_%d'%(seed,i)]=c
def f(kv):
    open(kv[0]+'.log','w').write(json.dumps(kv[1])+'\n')
    with open(kv[0]+'.log','a') as h: subprocess.run([sys.executable,'-I','cut2.py',json.dumps(kv[1]),kv[0]],stdout=h,stderr=h,timeout=1500)
with ThreadPoolExecutor(nw) as ex: list(ex.map(f,V.items()))
E
ps -u $USER -o pid,args | grep 'cut2.py' | grep -v grep | wc -l
setsid nohup python3 -I rs4.py 1 10 10 > rs4.log 2>&1 &
cat > mkcert.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,json
d=np.load(sys.argv[1]+'.npz'); cfg=json.loads(str(d['cfg'])); k1=np.round(d['kn1']/np.pi*4096).astype(int); k2=np.round(d['kn2']/np.pi*4096).astype(int)
cf=np.round(d['x'][:-2]*2**36).astype(np.int64)
json.dump(dict(knots1=k1.tolist(),knots2=k2.tolist(),coef_bits=36,coef=cf.tolist(),off=cfg['off'],on=cfg['on']),open(sys.argv[2],'w'))
print(len(k1),len(k2),cfg,abs(d['kn1']/np.pi*4096-k1).max(),np.diff(k1).min(),np.diff(k2).min())
E
python3 -I mkcert.py k2 k2.json
cat > t_all.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
src=open('verify_core.py').read()+open('verify_main.py').read(); exec(compile(src,'v','exec'))
R=local_checks(); print([k for k,v in R.items() if not v]); W=Cert(json.load(open(sys.argv[1])))
for k,v in boundary_checks(W).items(): print(k,v)
print(round(time.time()-T0,1)); ok,st=torus_check(W,depth=int(sys.argv[2]),verbose=True); b=st.pop('bad'); print(ok,st)
if len(b[0]): 
    o=np.random.default_rng(0).permutation(len(b[0]))[:12]; print(np.round(np.c_[b[2][o]*np.pi,b[3][o]*np.pi,b[4][o]*np.pi],5))
E
timeout 100 python3 -I t_all.py k2.json 5

description:
Start refined solves and test the rigorous torus check on an intermediate certificate

timeout:
150000
````

### TOOL RESULT  2026-12-28T06:58:27

````
Exit code 1
8
59 58 {'off': [0.7731, 2.1574, 0.4005, 0.9059], 'on': [0.0594, 0.2075], 'co': [0.1934, 0.3152], 'ce': [0.0051, 0.0358], 'base': 48, 'A': 1.5, 'fl': 0.02, 'r': 0.3, 'km': 100, 'mmax': 0.0002, 'rounds': 6, 'fine': 10} 4.547473508864641e-13 34 34
[1]+  Done                    setsid nohup python3 -I rs4.py 1 10 10 > rs4.log 2>&1
[]
Traceback (most recent call last):
  File "/WORK/PC-9010950/work/t_all.py", line 4, in <module>
    for k,v in boundary_checks(W).items(): print(k,v)
               ^^^^^^^^^^^^^^^^^^
  File "v", line 280, in boundary_checks
  File "v", line 130, in V0h
  File "v", line 70, in log
ValueError: log range
````

### TOOL CALL Bash  2026-12-28T06:58:35

````
command:
cd /WORK/PC-9010950/work; cat rs4.log | tail -5; head -c 600 v1_0.log; python3 -I - <<'E'
s=open('verify_main.py').read()
s=s.replace("ga = V1k(X, e) - V0h(X + PI, t2a + PI)      # hhat - h along Gamma_a, theta2 lift: t2a in (-pi,0)\n    assert np.all(t2a.lo > -PI.lo) and np.all(t2a.hi < 0)","assert np.all(t2a.lo > -(2.0*PI).lo) and np.all(t2a.hi < -PI.hi)      # lift of theta2\n    ga = V1k(X, e) - V0h(X + PI, t2a + 2.0*PI)      # hhat - h along Gamma_a")
open('verify_main.py','w').write(s)
E
timeout 100 python3 -I t_all.py k2.json 5

description:
Fix the angle lift and rerun the rigorous test

timeout:
150000
````

### TOOL RESULT  2026-12-28T06:58:46

````
Exit code 1
{"off": [0.7731, 2.1574, 0.4005, 0.9059], "on": [0.0594, 0.2075], "co": [0.1934, 0.3152], "ce": [0.0051, 0.0358], "base": 44, "A": 1.5, "fl": 0.02, "r": 0.3, "km": 100, "mmax": 0.00015, "rounds": 5, "fine": 12}
[]
Traceback (most recent call last):
  File "/WORK/PC-9010950/work/t_all.py", line 4, in <module>
    for k,v in boundary_checks(W).items(): print(k,v)
               ^^^^^^^^^^^^^^^^^^
  File "v", line 299, in boundary_checks
AssertionError
````

### TOOL CALL Bash  2026-12-28T06:59:31

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('verify_main.py').read()
i=s.index("    for sg in (0, 1):\n        # OFF lateral edge"); j=s.index("    # end curves\n")
s=s[:i]+'''    def ext(key, val, lo, hi):      # range of val over the table entries whose key meets [lo,hi]
        k = (key.hi >= lo) & (key.lo <= hi); assert k.any(); return val.lo[k].min(), val.hi[k].max()
    for sg in (0, 1):
        # OFF lateral edge, parameter z1: starts at Gamma_a, ends at Gamma_b
        z1 = boxes(0.0, 7.5, n); c_ = C.c0 + W.offr(z1)[sg]; z2 = c_ + 2.0*z1; t1, t2 = arccot(z1), arccot(z2)
        q = z1.lo <= LOFF; zA = ext(cc, cot(X + PI), c_.lo[q].min(), c_.hi[q].max()); q2 = z1.hi >= 2.5; zB = ext(c, z1b, c_.lo[q2].min(), c_.hi[q2].max())
        assert zA[1] < LOFF and zB[0] > 2.5
        k = ~((z1.hi < zA[0]) | (z1.lo > zB[1])); cm = c_ - C.c0
        # gap bound: value at a point of Gamma_a with c beyond every edge point with z1<=LOFF (the gap grows with |c-c0|)
        if sg: jj = np.where(cc.lo - C.c0.hi > cm.hi[q].max())[0].max()
        else: jj = np.where(cc.hi - C.c0.lo < cm.lo[q].min())[0].min()
        gap = np.where(q, max(ga.hi[jj], 0.0), 0.0)
        m = (W.Wbox(t1[k], t2[k]) - V0h(t1[k], t2[k], z1[k], z2[k]) - gap[k]).lo; R['OFF lateral %d' % sg] = (bool(m.min() > 0), m.min(), int(k.sum()))
        # ON lateral edge, parameter t1 (lifted): starts at Gamma_b, ends at Gamma_a
        t1 = boxes(-1.9, 0.4, n); E = C.e0 + (2.0*sg - 1.0)*W.onr(t1); t2 = E + 2.0*t1
        q = t1.hi >= LON; tB = ext(ee, t1b, E.lo[q].min(), E.hi[q].max()); q2 = t1.lo <= A_HI.hi; tA = ext(e, X, E.lo[q2].min(), E.hi[q2].max())
        k = ~((t1.lo > tB[1]) | (t1.hi < tA[0])); em = E - C.e0
        if sg: jj = np.where(ee.lo - C.e0.hi > em.hi[q].max())[0].max()
        else: jj = np.where(ee.hi - C.e0.lo < em.lo[q].min())[0].min()
        gap = np.where(q, max(gb.hi[jj], 0.0), 0.0)
        m = (W.Wbox(t1[k], t2[k]) - V1k(t1[k], E[k]) - gap[k]).lo; R['ON lateral %d' % sg] = (bool(m.min() > 0), m.min(), int(k.sum()))
'''+s[j:]
s=s.replace('''    # slabs stay in the parameter''','''    # L8: transversality inside the strips, on the part covered by both slabs
    g = np.linspace(0, 1, 121); ok = True; ra = float(np.max(W.on)); lo_, hi_ = W.offr(I(0.0, 0.35)); E = C.e0 + boxes(-ra, ra, 800)
    for k in range(120):      # strip a, coordinates (t1,e): sin^2 t1 > sin^2 t2 and d/dt S1 > 0 along the off flow
        Y = A_LO + 2.0*RHO*I(g[k], g[k + 1]); y2 = E + 2.0*Y; tr = trig(Y, y2); s1, c1, s2, c2 = tr; far = np.zeros(800, bool); i = np.where((s2.lo > 0) | (s2.hi < 0))[0]
        z = c2[i]/s2[i] - 2.0*(c1/s1) - C.c0; far[i] = (z.hi < lo_.lo.min()) | (z.lo > hi_.hi.max()); d = s1.sq() - s2.sq(); D = 2.0*d*S1_e(tr, C.kp) - s1.sq()*S1_t(tr, C.kp)
        ok &= bool(np.all(far | ((d.lo > 0) & (D.lo > 0))))
    R['L8 strip a'] = (ok, 0.0, 0); ok = True; ra = W.onr(I(LON, BTOP)).hi.max(); lo_, hi_ = W.offr(I(2.7, 7.2)); E = C.e0 + boxes(-ra, ra, 800)
    for k in range(120):      # strip b: z2^2 > z1^2 and d/dt S0 > 0 along the on flow
        Y = LON + (BTOP - LON)*I(g[k], g[k + 1]); y2 = E + 2.0*Y; i = np.where(y2.hi > 0.01)[0]; yy = I(np.maximum(y2.lo[i], 0.005), y2.hi[i]); z1, z2 = cot(Y), cot(yy); z = z2 - 2.0*z1 - C.c0
        far = (z.hi < lo_.lo.min()) | (z.lo > hi_.hi.max()); d = z2 - z1; D = (2.0*(C.B - 2.0*C.hp)*z1 - C.w)*(1.0 + z1.sq()) + 2.0*(4.0*C.hp*z2 - 2.0*C.w2)*(1.0 + z2.sq())
        ok &= bool(np.all(far | ((d.lo > 0) & (D.lo > 0))))
    R['L8 strip b'] = (ok, 0.0, 0)
    # slabs stay in the parameter''')
open('verify_main.py','w').write(s)
E
timeout 140 python3 -I t_all.py k2.json 5; tail -qn1 v1_?.log

description:
Add the transversality lemma, rework edge checks, rerun

timeout:
170000
````

### TOOL RESULT  2026-12-28T06:59:50

````
[]
OFF lateral 0 (True, np.float64(0.003547262620790689), 32927)
ON lateral 0 (False, np.float64(-4.037272658079499e-05), 51514)
OFF lateral 1 (False, np.float64(-0.0001337095619867097), 30927)
ON lateral 1 (True, np.float64(0.002664484661583754), 52063)
Gamma_a unshared (True, np.float64(0.002670871001217378), 2601)
Gamma_b unshared (True, np.float64(0.00013542932262031266), 10059)
L8 strip a (True, 0.0, 0)
L8 strip b (False, 0.0, 0)
slab ranges (True, 0.0, 0)
12.8
  level 0 {'sub': 94090, 'tube': 5073, 'cells': 123192, 'levels': 0, 'left': 24029} 14.7
  level 1 {'sub': 161295, 'tube': 6798, 'cells': 219308, 'levels': 1, 'left': 27186} 16.0
  level 2 {'sub': 245595, 'tube': 7889, 'cells': 328052, 'levels': 2, 'left': 23353} 17.5
  level 3 {'sub': 327312, 'tube': 8287, 'cells': 421464, 'levels': 3, 'left': 11297} 18.6
  level 4 {'sub': 368612, 'tube': 8525, 'cells': 466652, 'levels': 4, 'left': 3650} 19.1
  level 5 {'sub': 377383, 'tube': 8860, 'cells': 481252, 'levels': 5, 'left': 5494} 19.3
False {'sub': 377383, 'tube': 8860, 'cells': 481252, 'levels': 5, 'left': 5494}
[[2.12030e-01 1.12350e-01 7.00000e-05]
 [2.04620e-01 8.54100e-02 7.00000e-05]
 [1.49853e+00 2.66130e+00 1.10000e-04]
 [1.49620e+00 2.69110e+00 1.10000e-04]
 [1.49705e+00 2.66725e+00 1.10000e-04]
 [2.18320e-01 1.57730e-01 7.00000e-05]
 [3.13992e+00 2.85801e+00 1.50000e-04]
 [1.49853e+00 2.66155e+00 1.10000e-04]
 [2.18320e-01 1.58430e-01 7.00000e-05]
 [1.28170e-01 3.11436e+00 8.00000e-05]
 [1.26680e-01 3.11130e+00 9.00000e-05]
 [1.49769e+00 2.66229e+00 1.10000e-04]]
it 81 mu 3.7e-07 rp 7.4e-13 delta,m 0.001267 0.000150 54x53 r3 viol 82 51 0 either-or fails 29 worst 8.74e-04 82.2
it 72 mu 2.3e-07 rp 8.7e-13 delta,m 0.003737 0.000200 63x61 r1 viol 2273 865 0 either-or fails 958 worst 1.15e-02 84.7
it 76 mu 1.8e-07 rp 7.5e-13 delta,m 0.003268 0.000150 58x56 r2 viol 578 248 0 either-or fails 176 worst 8.64e-03 80.3
it 68 mu 7.0e-07 rp 7.5e-13 delta,m 0.003665 0.000150 59x58 r1 viol 1660 482 0 either-or fails 581 worst 1.40e-02 62.5
it 80 mu 2.5e-07 rp 6.8e-13 delta,m 0.003337 0.000150 59x58 r1 viol 2289 855 0 either-or fails 805 worst 9.90e-03 65.3
it 82 mu 1.4e-07 rp 7.1e-13 delta,m 0.002744 0.000150 58x56 r2 viol 1104 574 0 either-or fails 411 worst 8.41e-03 82.9
it 69 mu 4.2e-07 rp 6.5e-13 delta,m 0.000961 0.000150 54x53 r3 viol 115 70 0 either-or fails 53 worst 1.83e-03 78.7
it 83 mu 2.1e-07 rp 6.7e-13 delta,m 0.000370 0.000150 54x53 r3 viol 249 478 0 either-or fails 242 worst 4.27e-03 77.5
it 70 mu 1.6e-07 rp 9.0e-13 delta,m 0.004053 0.000200 63x61 r1 viol 2426 751 0 either-or fails 873 worst 8.17e-03 84.4
it 72 mu 5.7e-07 rp 6.4e-13 delta,m 0.001963 0.000200 54x53 r3 viol 93 34 0 either-or fails 44 worst 8.03e-03 81.5
````

### TOOL CALL Bash  2026-12-28T07:00:07

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('verify_main.py').read()
# thresholds
s=s.replace("    # end curves\n","""    # thresholds: Gamma_a over the ON range / OFF range, Gamma_b over the OFF range / ON range
    ra = float(np.max(W.on)); l, h = W.offr(I(0.0, 0.35)); W.a_on = ext(e, X, C.e0.lo - ra, C.e0.hi + ra)[1]; W.a_off = ext(cc, X, (C.c0 + l).lo.min(), (C.c0 + h).hi.max())[0]
    rb = W.onr(I(LON, BTOP)).hi.max(); l, h = W.offr(I(2.7, 7.2)); W.b_off = ext(c, t1b, (C.c0 + l).lo.min(), (C.c0 + h).hi.max())[1]; W.b_on = ext(ee, t1b, C.e0.lo - rb, C.e0.hi + rb)[0]
    # end curves
""",1)
s=s.replace("Y = A_LO + 2.0*RHO*I(g[k], g[k + 1]); y2","Y = W.a_off + (I(W.a_on) - W.a_off)*I(g[k], g[k + 1]); y2").replace("Y = LON + (BTOP - LON)*I(g[k], g[k + 1]); y2","Y = W.b_on + (I(W.b_off) - W.b_on)*I(g[k], g[k + 1]); y2")
s=s.replace("offmid[k] = ((x1 - PI).hi < A_LO.lo + 0.0) & (x1.lo > BTOP)","offmid[k] = ((x1 - PI).hi < W.a_off) & (x1.lo > W.b_off)")
s=s.replace("(y1.lo > A_HI.hi) & (y1.hi < LON)  ","(y1.lo > W.a_on) & (y1.hi < W.b_on)")
s=s.replace("ok = True; ra = float(np.max(W.on)); lo_, hi_","ok = True; lo_, hi_")
open('verify_main.py','w').write(s)
E
timeout 140 python3 -I t_all.py k2.json 7; tail -qn1 v1_?.log | cut -c 30-; date -u

description:
Use tight thresholds and rerun the rigorous check

timeout:
170000
````

### TOOL RESULT  2026-12-28T07:00:26

````
[]
OFF lateral 0 (True, np.float64(0.003547262620790689), 32927)
ON lateral 0 (False, np.float64(-4.037272658079499e-05), 51514)
OFF lateral 1 (False, np.float64(-0.0001337095619867097), 30927)
ON lateral 1 (True, np.float64(0.002664484661583754), 52063)
Gamma_a unshared (True, np.float64(0.002670871001217378), 2601)
Gamma_b unshared (True, np.float64(0.00013542932262031266), 10059)
L8 strip a (True, 0.0, 0)
L8 strip b (True, 0.0, 0)
slab ranges (True, 0.0, 0)
12.5
  level 0 {'sub': 94090, 'tube': 5453, 'cells': 123192, 'levels': 0, 'left': 23649} 14.4
  level 1 {'sub': 160966, 'tube': 7396, 'cells': 217788, 'levels': 1, 'left': 25777} 15.9
  level 2 {'sub': 243305, 'tube': 8641, 'cells': 320896, 'levels': 2, 'left': 19524} 17.2
  level 3 {'sub': 314782, 'tube': 9052, 'cells': 398992, 'levels': 3, 'left': 6208} 18.1
  level 4 {'sub': 338245, 'tube': 9126, 'cells': 423824, 'levels': 4, 'left': 1295} 18.3
  level 5 {'sub': 341500, 'tube': 9126, 'cells': 429004, 'levels': 5, 'left': 1925} 18.4
  level 6 {'sub': 342845, 'tube': 9126, 'cells': 436704, 'levels': 6, 'left': 6355} 18.5
  level 7 {'sub': 344419, 'tube': 9126, 'cells': 462124, 'levels': 7, 'left': 23846} 18.9
False {'sub': 344419, 'tube': 9126, 'cells': 462124, 'levels': 7, 'left': 23846}
[[1.95270e-01 3.10705e+00 2.00000e-05]
 [2.49330e-01 7.50600e-02 2.00000e-05]
 [3.14019e+00 2.86045e+00 4.00000e-05]
 [1.27690e-01 3.10960e+00 2.00000e-05]
 [2.19180e-01 1.57180e-01 2.00000e-05]
 [2.19530e-01 1.57950e-01 2.00000e-05]
 [2.21000e-01 1.57640e-01 2.00000e-05]
 [1.26560e-01 3.11299e+00 2.00000e-05]
 [2.18970e-01 1.57920e-01 2.00000e-05]
 [2.20160e-01 1.58060e-01 2.00000e-05]
 [1.26700e-01 3.11312e+00 2.00000e-05]
 [1.28350e-01 3.11293e+00 2.00000e-05]]
elta,m 0.001245 0.000150 54x53 r4 viol 1 1 0 either-or fails 0 worst -1.77e-05 101.2
elta,m 0.003379 0.000200 63x61 r2 viol 436 368 0 either-or fails 171 worst 2.69e-03 124.0
elta,m 0.003201 0.000150 58x56 r3 viol 103 51 0 either-or fails 29 worst 3.53e-03 109.4
elta,m 0.003523 0.000150 59x58 r2 viol 253 179 0 either-or fails 38 worst 2.05e-03 96.6
elta,m 0.002998 0.000150 59x58 r3 viol 31 19 0 either-or fails 2 worst 8.34e-05 125.3
elta,m 0.002615 0.000150 58x56 r3 viol 146 105 0 either-or fails 45 worst 3.04e-03 107.8
elta,m 0.000979 0.000150 54x53 r4 viol 173 30 0 either-or fails 36 worst 2.01e-03 99.4
elta,m 0.000349 0.000150 54x53 r4 viol 4 21 0 either-or fails 15 worst 1.25e-04 98.5
elta,m 0.003694 0.000200 63x61 r2 viol 198 216 0 either-or fails 51 worst 1.25e-03 120.8
elta,m 0.001942 0.000200 54x53 r4 viol 0 6 0 either-or fails 0 worst -3.07e-05 100.4
Mon Dec 28 07:00:26 UTC 2026
````

## ASSISTANT  2026-12-28T07:00:29

Two smaller certificates (54×53 coefficients) already have zero failures on the fine sample grid. I'm running the rigorous check on both.

### TOOL CALL Bash  2026-12-28T07:00:31

````
command:
cd /WORK/PC-9010950/work; cat >> ../notes.md <<'E'
## 07:01 rigorous check (t_all.py CERT.json depth) nearly passes, 7 s. certificates v1_*.npz (rs4.py) -> mkcert.py -> json. v1_9, v1_0 have zero sampled failures.
E
for k in 0 9; do python3 -I mkcert.py v1_$k v1_$k.json >/dev/null; (timeout 140 python3 -I t_all.py v1_$k.json 7 > t_v1_$k.log 2>&1 &) ; done; sleep 40; tail -n 26 t_v1_0.log t_v1_9.log; tail -qn1 v1_?.log | cut -c 30-

description:
Rigorous check of the two best certificates

timeout:
100000
````

### TOOL RESULT  2026-12-28T07:01:12

````
==> t_v1_0.log <==
Gamma_b unshared (True, np.float64(8.951285246591179e-05), 10059)
L8 strip a (True, 0.0, 0)
L8 strip b (True, 0.0, 0)
slab ranges (True, 0.0, 0)
12.7
  level 0 {'sub': 65297, 'tube': 4578, 'cells': 103032, 'levels': 0, 'left': 33157} 14.4
  level 1 {'sub': 158842, 'tube': 6324, 'cells': 235660, 'levels': 1, 'left': 37337} 16.6
  level 2 {'sub': 278043, 'tube': 8030, 'cells': 385008, 'levels': 2, 'left': 28441} 18.5
  level 3 {'sub': 372182, 'tube': 8780, 'cells': 498772, 'levels': 3, 'left': 18875} 19.9
  level 4 {'sub': 441052, 'tube': 8920, 'cells': 574272, 'levels': 4, 'left': 6490} 20.6
  level 5 {'sub': 463362, 'tube': 8952, 'cells': 600232, 'levels': 5, 'left': 3618} 20.8
  level 6 {'sub': 469100, 'tube': 9022, 'cells': 614704, 'levels': 6, 'left': 8664} 21.1
  level 7 {'sub': 473496, 'tube': 9125, 'cells': 649360, 'levels': 7, 'left': 30157} 21.7
False {'sub': 473496, 'tube': 9125, 'cells': 649360, 'levels': 7, 'left': 30157}
[[2.86327e+00 2.30320e+00 5.00000e-05]
 [1.56417e+00 2.97311e+00 3.00000e-05]
 [2.63540e-01 5.42900e-02 2.00000e-05]
 [2.86438e+00 2.30728e+00 5.00000e-05]
 [2.63850e-01 5.49900e-02 2.00000e-05]
 [2.93563e+00 2.51410e+00 5.00000e-05]
 [1.34200e-01 3.28600e-02 2.00000e-05]
 [1.93089e+00 4.60850e-01 5.00000e-05]
 [2.64450e-01 5.50800e-02 2.00000e-05]
 [1.34250e-01 3.43100e-02 2.00000e-05]
 [2.86318e+00 2.31083e+00 5.00000e-05]
 [2.93582e+00 2.51201e+00 5.00000e-05]]

==> t_v1_9.log <==
Gamma_b unshared (True, np.float64(0.00015068888104739469), 10870)
L8 strip a (True, 0.0, 0)
L8 strip b (True, 0.0, 0)
slab ranges (True, 0.0, 0)
12.4
  level 0 {'sub': 71782, 'tube': 4630, 'cells': 103032, 'levels': 0, 'left': 26620} 14.0
  level 1 {'sub': 145897, 'tube': 6608, 'cells': 209512, 'levels': 1, 'left': 30387} 15.6
  level 2 {'sub': 242546, 'tube': 8051, 'cells': 331060, 'levels': 2, 'left': 23456} 17.3
  level 3 {'sub': 322240, 'tube': 8791, 'cells': 424884, 'levels': 3, 'left': 13390} 18.4
  level 4 {'sub': 372886, 'tube': 9051, 'cells': 478444, 'levels': 4, 'left': 2654} 19.0
  level 5 {'sub': 382477, 'tube': 9210, 'cells': 489060, 'levels': 5, 'left': 866} 19.1
  level 6 {'sub': 383427, 'tube': 9324, 'cells': 492524, 'levels': 6, 'left': 2400} 19.2
  level 7 {'sub': 384340, 'tube': 9498, 'cells': 502124, 'levels': 7, 'left': 8513} 19.4
False {'sub': 384340, 'tube': 9498, 'cells': 502124, 'levels': 7, 'left': 8513}
[[9.45100e-02 3.04312e+00 3.00000e-05]
 [5.35000e-02 2.96548e+00 4.00000e-05]
 [9.67100e-02 3.04703e+00 3.00000e-05]
 [2.63690e-01 5.57000e-02 2.00000e-05]
 [2.63540e-01 5.43800e-02 2.00000e-05]
 [5.22200e-02 2.96374e+00 4.00000e-05]
 [2.63280e-01 5.48500e-02 2.00000e-05]
 [2.65020e-01 5.45200e-02 2.00000e-05]
 [5.25800e-02 2.96346e+00 4.00000e-05]
 [2.64000e-01 5.53700e-02 2.00000e-05]
 [2.64530e-01 5.52700e-02 2.00000e-05]
 [2.64910e-01 5.45200e-02 2.00000e-05]]
elta,m 0.001245 0.000150 54x53 r4 viol 1 1 0 either-or fails 0 worst -1.77e-05 101.2
elta,m 0.003254 0.000200 63x61 r3 viol 41 50 0 either-or fails 10 worst 7.03e-04 161.1
elta,m 0.003211 0.000150 58x56 r4 viol 41 11 0 either-or fails 3 worst 7.56e-04 140.4
elta,m 0.003456 0.000150 59x58 r4 viol 2 4 0 either-or fails 0 worst -5.21e-05 162.1
elta,m 0.003008 0.000150 59x58 r4 viol 79 42 0 either-or fails 9 worst 1.35e-03 157.1
elta,m 0.002583 0.000150 58x56 r4 viol 11 1 0 either-or fails 0 worst -3.96e-05 130.7
elta,m 0.000979 0.000150 54x53 r4 viol 173 30 0 either-or fails 36 worst 2.01e-03 99.4
elta,m 0.000349 0.000150 54x53 r4 viol 4 21 0 either-or fails 15 worst 1.25e-04 98.5
elta,m 0.003727 0.000200 63x61 r3 viol 211 99 0 either-or fails 46 worst 6.06e-03 163.3
elta,m 0.001942 0.000200 54x53 r4 viol 0 6 0 either-or fails 0 worst -3.07e-05 100.4
````

### TOOL CALL Bash  2026-12-28T07:01:16

````
command:
cd /WORK/PC-9010950/work; for k in 3 5; do python3 -I mkcert.py v1_$k v1_$k.json ; (timeout 140 python3 -I t_all.py v1_$k.json 7 > t_v1_$k.log 2>&1 &) ; done; sleep 28; head -7 t_v1_3.log; tail -n 17 t_v1_3.log; tail -n 14 t_v1_5.log; head -5 t_v1_5.log

description:
Rigorous check of the finer converged certificates

timeout:
100000
````

### TOOL RESULT  2026-12-28T07:01:44

````
59 58 {'off': [0.7829, 2.0775, 0.4175, 0.9626], 'on': [0.0658, 0.2287], 'co': [0.1895, 0.3467], 'ce': [0.0056, 0.0324], 'base': 48, 'A': 1.5, 'fl': 0.02, 'r': 0.3, 'km': 100, 'mmax': 0.00015, 'rounds': 5, 'fine': 12} 4.547473508864641e-13 34 34
58 56 {'off': [0.7254, 2.3114, 0.3923, 0.8348], 'on': [0.0601, 0.2176], 'co': [0.2015, 0.3057], 'ce': [0.005, 0.0359], 'base': 44, 'A': 2.0, 'fl': 0.02, 'r': 0.3, 'km': 100, 'mmax': 0.00015, 'rounds': 5, 'fine': 12} 4.547473508864641e-13 31 31
[]
OFF lateral 0 (True, np.float64(0.0036501474123634106), 32877)
ON lateral 0 (False, np.float64(-0.0004124342285457134), 51503)
OFF lateral 1 (False, np.float64(-0.00015990365954587227), 30897)
ON lateral 1 (True, np.float64(0.0036348859547029036), 52095)
Gamma_a unshared (True, np.float64(0.0036424922188329485), 1436)
Gamma_b unshared (True, np.float64(0.0001252473946432061), 9276)
  level 4 {'sub': 356024, 'tube': 9188, 'cells': 448544, 'levels': 4, 'left': 1994} 18.8
  level 5 {'sub': 361239, 'tube': 9188, 'cells': 456520, 'levels': 5, 'left': 2761} 18.9
  level 6 {'sub': 363111, 'tube': 9188, 'cells': 467564, 'levels': 6, 'left': 9172} 19.1
  level 7 {'sub': 365613, 'tube': 9188, 'cells': 504252, 'levels': 7, 'left': 34186} 19.8
False {'sub': 365613, 'tube': 9188, 'cells': 504252, 'levels': 7, 'left': 34186}
[[2.90000e-04 2.85946e+00 3.00000e-05]
 [3.00000e-05 2.86559e+00 3.00000e-05]
 [1.27310e-01 3.11050e+00 2.00000e-05]
 [2.48580e-01 7.33100e-02 2.00000e-05]
 [2.48140e-01 7.53400e-02 2.00000e-05]
 [1.84490e-01 1.12480e-01 2.00000e-05]
 [1.85460e-01 1.10620e-01 2.00000e-05]
 [1.84680e-01 1.18490e-01 2.00000e-05]
 [1.85570e-01 1.20550e-01 2.00000e-05]
 [3.14125e+00 2.86335e+00 4.00000e-05]
 [3.14155e+00 2.86617e+00 4.00000e-05]
 [1.27360e-01 3.11063e+00 2.00000e-05]]
  level 7 {'sub': 397545, 'tube': 9146, 'cells': 538860, 'levels': 7, 'left': 26686} 19.7
False {'sub': 397545, 'tube': 9146, 'cells': 538860, 'levels': 7, 'left': 26686}
[[3.07518e+00 2.80171e+00 4.00000e-05]
 [2.56860e-01 7.11900e-02 2.00000e-05]
 [1.23960e-01 3.10397e+00 2.00000e-05]
 [2.48080e-01 1.41550e-01 2.00000e-05]
 [1.24820e-01 3.10372e+00 2.00000e-05]
 [1.25460e-01 3.10917e+00 2.00000e-05]
 [2.57090e-01 7.14800e-02 2.00000e-05]
 [1.94673e+00 4.96170e-01 5.00000e-05]
 [3.07562e+00 2.80457e+00 4.00000e-05]
 [2.45040e-01 1.41920e-01 2.00000e-05]
 [2.72475e+00 2.15512e+00 5.00000e-05]
 [1.25080e-01 3.10852e+00 2.00000e-05]]
[]
OFF lateral 0 (True, np.float64(0.0028299665941154376), 33023)
ON lateral 0 (False, np.float64(-0.00022494559933312466), 51489)
OFF lateral 1 (False, np.float64(-9.496204407160455e-05), 30969)
ON lateral 1 (True, np.float64(0.003529718036470119), 52086)
````

### TOOL CALL Bash  2026-12-28T07:01:57

````
command:
cd /WORK/PC-9010950/work; cat > rec.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut2 import *
src=open('verify_core.py').read()+open('verify_main.py').read(); g_={}; exec(compile(src,'v','exec'),g_)
d=np.load('v1_3.npz'); kn1,kn2,x=d['kn1'],d['kn2'],d['x'][:-2]; cfg=json.loads(str(d['cfg']))
W=g_['Cert'](json.load(open('v1_3.json')))
P=np.array([[.12731,3.1105],[.24858,.07331],[.18449,.11248],[1.,1.],[2.,.5],[3.14125,2.86335]])
a1,d1=bas(kn1,P[:,0]);a2,d2=bas(kn2,P[:,1]); a1,d1,a2,d2=[q.toarray() for q in (a1,d1,a2,d2)]
C_=x.reshape(len(kn1),len(kn2)); f=lambda p,q:np.einsum('ki,ij,kj->k',p,C_,q); w0,w1,w2=f(a1,a2),f(d1,a2),f(a1,d2)
s1,c1,s2,c2=np.sin(P[:,0]),np.cos(P[:,0]),np.sin(P[:,1]),np.cos(P[:,1])
print('lp  H1',-w1-2*w2-B,'H0',w*s1*c1+2*(1-w)*s2*c2-s1**2*w1-2*s2**2*w2-B); print('W',w0,w1,w2)
_,_,o=W.ev(P[:,0]/np.pi,P[:,1]/np.pi,[(0,0),(1,0),(0,1),(2,0)]); print('ver',o[0,0].mid(),o[1,0].mid(),o[0,1].mid())
h=1e-5; a1p=bas(kn1,P[:,0]+h)[1].toarray(); print('W20 fd',(f(a1p,a2)-w1)/h,'ver',o[2,0].mid()); print({k:v.max() for k,v in W.sup.items()})
rh=np.minimum(1,(tree.query(P)[0]/.3)**2)+.02; print('required',-.003456*rh)
E
python3 -I rec.py

description:
Compare solver values with checker values at failing points
````

### TOOL RESULT  2026-12-28T07:01:57

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/PC-9010950/work/rec.py", line 3, in <module>
    src=open('verify_core.py').read()+open('verify_main.py').read(); g_={}; exec(compile(src,'v','exec'),g_)
                                                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "v", line 10, in <module>
NameError: name '__file__' is not defined. Did you mean: '__name__'?
````

### TOOL CALL Bash  2026-12-28T07:02:00

````
command:
cd /WORK/PC-9010950/work; sed -i "s/g_={}/g_={'__file__':__file__,'__name__':'v'}/" rec.py; python3 -I rec.py

description:
Rerun the comparison
````

### TOOL RESULT  2026-12-28T07:02:00

````
lp  H1 [ 1.37297354e-04  1.12264295e-04  9.83519165e-06 -5.82240873e-01
 -4.56295026e-04  7.83509354e-05] H0 [-0.11759467 -0.01383531 -0.03496772 -0.00478669 -0.46672801 -0.2778098 ]
W [0.02484154 0.015528   0.0194407  0.50567914 0.33228369 0.0550176 ] [-0.46358745  0.13950905 -0.98105506  0.34324425 -0.05890678 -0.36462233] [ 0.11113621 -0.19039953  0.36993375 -0.00109056 -0.09090733  0.06168312]
ver [0.02484154 0.015528   0.0194407  0.50567914 0.33228369 0.0550176 ] [-0.46358745  0.13950905 -0.98105506  0.34324425 -0.05890678 -0.36462233] [ 0.11113621 -0.19039953  0.36993375 -0.00109056 -0.09090733  0.06168312]
W20 fd [24.59700722 -3.84298296 28.23162758 -1.04509537  5.37163534 11.41736988] ver [24.59489421 -3.8461141  28.22652302 -1.0453551   5.37171244 11.4171219 ]
{(0, 0): np.float64(0.5682433992042206), (0, 1): np.float64(1.3440724676533917), (0, 2): np.float64(39.49293395423088), (0, 3): np.float64(2515.503040518306), (1, 0): np.float64(2.2114807352277697), (1, 1): np.float64(41.046026238246085), (1, 2): np.float64(2825.0375924882514), (2, 0): np.float64(63.11749991501123), (2, 1): np.float64(2970.786269736636), (3, 0): np.float64(4343.918497630034)}
required [-8.28936359e-05 -1.39599136e-04 -1.08442150e-04 -2.67277670e-03
 -7.61981225e-05 -8.87036721e-05]
````

### TOOL CALL Bash  2026-12-28T07:02:29

````
command:
cd /WORK/PC-9010950/work; cat > cut4.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut2 import *
src=open('verify_core.py').read()+open('verify_main.py').read(); g_={'__file__':__file__,'__name__':'v'}; exec(compile(src,'v','exec'),g_)
def ptrows(kn1,kn2,X1,X2,cfg):
    A1,D1=bas(kn1,X1);A2,D2=bas(kn2,X2); n2=len(kn2)
    def kr(P,Q):
        P=P.tocsr();Q=Q.tocsr(); P.sort_indices();Q.sort_indices(); N=len(X1); pi_,pd=P.indices.reshape(N,4),P.data.reshape(N,4); qi,qd=Q.indices.reshape(N,4),Q.data.reshape(N,4)
        return sp.csr_matrix(((pd[:,:,None]*qd[:,None,:]).ravel(),((pi_[:,:,None]*n2+qi[:,None,:]).ravel(),np.arange(0,16*N+1,16))),(N,len(kn1)*n2))
    V=kr(A1,A2);P1=kr(D1,A2);P2=kr(A1,D2); s1,c1,s2,c2=np.sin(X1),np.cos(X1),np.sin(X2),np.cos(X2)
    H1=-P1-2*P2; H0=-sp.diags(s1**2)@P1-2*sp.diags(s2**2)@P2; g=w*s1*c1+2*(1-w)*s2*c2
    Vl,nn,pc,tt=vloc(X1,X2,cfg); rho=np.minimum(1,(tree.query(np.c_[X1,X2])[0]/cfg['r'])**2)+cfg['fl']
    return dict(X1=X1,X2=X2,V=V,H1=H1,H0=H0,g=g,Vl=Vl,nn=nn,pc=pc,tt=tt,core=corem(nn,pc,tt,cfg),rho=rho)
def grid(k1,k2,o):
    x,y=np.meshgrid(samp(k1,o),samp(k2,o),indexing='ij'); return x.ravel(),y.ravel()
def main(cfg,tag):
    t0=time.time(); kn1,kn2=mkknots(cfg); n=len(kn1)*len(kn2); rows=[];b=[]; log=lambda *a: print(*a,round(time.time()-t0,1),flush=True)
    def add(M,sel,wh):
        k=int(sel.sum()); 
        if k==0: return
        z=np.zeros((k,1)); rh=M['rho'][sel][:,None]
        if wh=='core': rows.append(sp.hstack([M['V'][sel],z,np.ones((k,1))])); b.append(M['Vl'][sel])
        elif wh=='edge': rows.append(sp.hstack([-M['V'][sel],z,np.ones((k,1))])); b.append(-M['v'][sel])
        else: rows.append(sp.hstack([M[wh][sel],rh,z])); b.append(np.full(k,B) if wh=='H1' else B-M['g'][sel])
    M=ptrows(kn1,kn2,*grid(kn1,kn2,3),cfg); o=~M['core']; add(M,o,'H1');add(M,o,'H0');add(M,M['core'],'core')
    ED=edges(cfg,1500); ex=np.concatenate([q[0] for q in ED])%pi; ey=np.concatenate([q[1] for q in ED])%pi; Me=ptrows(kn1,kn2,ex,ey,cfg); Me['v']=np.concatenate([q[2] for q in ED]); s=np.zeros(len(ex),bool); s[::15]=True; add(Me,s,'edge')
    F=ptrows(kn1,kn2,*grid(kn1,kn2,cfg['fine']),cfg); c=np.zeros(n+2); c[n]=-1; c[n+1]=-cfg['km']; sc=100.; E=sp.csr_matrix(([1.],([0],[n+1])),(1,n+2)); rng=np.random.default_rng(0)
    log(tag,len(kn1),len(kn2)); q=.8
    for rd in range(cfg['rounds']):
        A_=sp.vstack(rows+[E]).tocsr(); x,info=ipm(c,A_,np.r_[np.concatenate(b),cfg['mmax']]*sc,tl=300,tol=1e-6); x/=sc; W_=x[:n];dl,mm=x[n:]
        np.savez(tag+'.npz',x=x,kn1=kn1,kn2=kn2,cfg=json.dumps(cfg)); nv=0
        def viol(M):
            o=~M['core']; r1=M['H1']@W_-B; r0=M['H0']@W_+M['g']-B; D=M['V']@W_-M['Vl']; return o&(r1>-dl*M['rho']*q),o&(r0>-dl*M['rho']*q),M['core']&(D>-mm*q)
        vs=viol(F); cnt=[int(v.sum()) for v in vs]; ve=(Me['V']@W_-Me['v'])<mm*q; 
        for wh,v in zip(('H1','H0','core'),vs): add(F,v,wh)
        add(Me,ve,'edge'); msg='r%d it %d rows %d delta %.6f m %.6f viol %s edge %d'%(rd,info['it'],A_.shape[0],dl,mm,cnt,ve.sum())
        if sum(cnt)<cfg.get('sw',400):
            cf=np.round(W_*2**36)/2**36; ct=dict(knots1=np.round(kn1/pi*4096).astype(int).tolist(),knots2=np.round(kn2/pi*4096).astype(int).tolist(),coef_bits=36,coef=np.round(W_*2**36).astype(np.int64).tolist(),off=cfg['off'],on=cfg['on'])
            if not g_.get('LC'): g_['LC']=g_['local_checks'](); assert all(g_['LC'].values())
            Wc=g_['Cert'](ct); bc=g_['boundary_checks'](Wc); ok,st=g_['torus_check'](Wc,depth=cfg.get('dep',5)); bad=st['bad']; json.dump(ct,open(tag+'.json','w'))
            msg+=' RIG ok %s left %d bnd %s'%(ok,len(bad[0]),[(k,float('%.2g'%v[1])) for k,v in bc.items() if not v[0]])
            if ok and all(v[0] for v in bc.values()): log(msg,'CERTIFIED'); return
            if len(bad[0]):
                k=rng.permutation(len(bad[0]))[:5000]; G_=ptrows(kn1,kn2,np.clip(bad[2][k]*pi,1e-9,pi-1e-9),np.clip(bad[3][k]*pi,1e-9,pi-1e-9),cfg); vs=viol(G_); msg+=' added %s'%[int(v.sum()) for v in vs]
                for wh,v in zip(('H1','H0','core'),vs): add(G_,v,wh)
        log(msg)
main(json.loads(sys.argv[1]),sys.argv[2])
E
S1='"off":[0.7731,2.1574,0.4005,0.9059],"on":[0.0594,0.2075],"co":[0.1934,0.3152],"ce":[0.0051,0.0358]'
S3=$(head -1 v1_3.log | python3 -I -c "import json,sys; c=json.loads(sys.stdin.read()); print(json.dumps({k:c[k] for k in('off','on','co','ce')})[1:-1])")
S1b=$(head -1 v1_1.log | python3 -I -c "import json,sys; c=json.loads(sys.stdin.read()); print(json.dumps({k:c[k] for k in('off','on','co','ce')})[1:-1])")
X='"r":0.3,"km":100,"rounds":12,"fine":8'
i=0; for a in "$S3|44|1.5|0.00015" "$S3|48|1.5|0.00015" "$S3|48|2.0|0.0002" "$S1|48|1.5|0.00015" "$S1|48|2.0|0.0002" "$S1b|48|1.5|0.0002" "$S1b|52|1.5|0.00015"; do IFS='|' read s ba A m <<< "$a"; i=$((i+1)); setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1 & done; sleep 75; tail -qn2 w?.log

description:
Run solver with rigorous-check feedback on seven configurations

timeout:
110000
````

### TOOL RESULT  2026-12-28T07:03:44

````
[1]   Done                    setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1
[2]   Done                    setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1
[3]   Done                    setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1
[4]   Done                    setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1
[5]   Done                    setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1
[6]-  Done                    setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1
[7]+  Done                    setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1
    raise ValueError('all index and data arrays must have the '
ValueError: all index and data arrays must have the same length
    raise ValueError('all index and data arrays must have the '
ValueError: all index and data arrays must have the same length
    raise ValueError('all index and data arrays must have the '
ValueError: all index and data arrays must have the same length
    raise ValueError('all index and data arrays must have the '
ValueError: all index and data arrays must have the same length
    raise ValueError('all index and data arrays must have the '
ValueError: all index and data arrays must have the same length
    raise ValueError('all index and data arrays must have the '
ValueError: all index and data arrays must have the same length
    raise ValueError('all index and data arrays must have the '
ValueError: all index and data arrays must have the same length
````

### TOOL CALL Bash  2026-12-28T07:03:49

````
command:
cd /WORK/PC-9010950/work; grep -n 'cut4.py\|line' w1.log | head; 

description:
See where the solver script failed
````

### TOOL RESULT  2026-12-28T07:03:49

````
2:  File "/WORK/PC-9010950/work/cut4.py", line 46, in <module>
4:  File "/WORK/PC-9010950/work/cut4.py", line 24, in main
7:  File "/WORK/PC-9010950/work/cut4.py", line 9, in ptrows
10:  File "/WORK/PC-9010950/work/cut4.py", line 8, in kr
13:  File "/PYTHON/lib/python3.12/site-packages/scipy/sparse/_compressed.py", line 57, in __init__
16:  File "/PYTHON/lib/python3.12/site-packages/scipy/sparse/_coo.py", line 101, in __init__
18:  File "/PYTHON/lib/python3.12/site-packages/scipy/sparse/_coo.py", line 219, in _check
21:  File "/PYTHON/lib/python3.12/site-packages/scipy/sparse/_base.py", line 373, in nnz
24:  File "/PYTHON/lib/python3.12/site-packages/scipy/sparse/_coo.py", line 169, in _getnnz
````

## ASSISTANT  2026-12-28T07:03:51

That was a parenthesis bug: my arrays were being read as COO instead of CSR. Fixed, relaunching.

### TOOL CALL Bash  2026-12-28T07:03:57

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('cut4.py').read()
s=s.replace("((pi_[:,:,None]*n2+qi[:,None,:]).ravel(),np.arange(0,16*N+1,16)))","(pi_[:,:,None].astype(np.int64)*n2+qi[:,None,:]).ravel(),np.arange(0,16*N+1,16))")
open('cut4.py','w').write(s)
E
cat > go4.sh <<'E'
S1='"off":[0.7731,2.1574,0.4005,0.9059],"on":[0.0594,0.2075],"co":[0.1934,0.3152],"ce":[0.0051,0.0358]'
S3=$(head -1 v1_3.log | python3 -I -c "import json,sys; c=json.loads(sys.stdin.read()); print(json.dumps({k:c[k] for k in('off','on','co','ce')})[1:-1])")
S1b=$(head -1 v1_1.log | python3 -I -c "import json,sys; c=json.loads(sys.stdin.read()); print(json.dumps({k:c[k] for k in('off','on','co','ce')})[1:-1])")
X='"r":0.3,"km":100,"rounds":12,"fine":8'
i=0; for a in "$S3|44|1.5|0.00015" "$S3|48|1.5|0.00015" "$S3|48|2.0|0.0002" "$S1|48|1.5|0.00015" "$S1|48|2.0|0.0002" "$S1b|48|1.5|0.0002" "$S1b|52|1.5|0.00015"; do IFS='|' read s ba A m <<< "$a"; i=$((i+1)); setsid nohup timeout 1500 python3 -I cut4.py "{$s,\"base\":$ba,\"A\":$A,\"fl\":0.02,\"mmax\":$m,$X}" w$i > w$i.log 2>&1 & done
E
bash go4.sh; for t in $(seq 9); do sleep 10; [ $(ps -u $USER -o args | grep -c '[c]ut4.py') -lt 7 ] && break; done; tail -qn1 w?.log | cut -c1-300

description:
Fix the sparse builder and relaunch the feedback solver

timeout:
110000
````

### TOOL RESULT  2026-12-28T07:05:28

````
r2 it 72 rows 55220 delta 0.002624 m 0.000150 viol [181, 72, 0] edge 0 RIG ok False left 41288 bnd [('ON lateral 0', -0.00042), ('OFF lateral 1', -0.00013)] added [4157, 804, 0] 72.3
r1 it 68 rows 63911 delta 0.003426 m 0.000150 viol [1101, 313, 0] edge 0 54.9
r1 it 78 rows 71789 delta 0.004603 m 0.000200 viol [901, 279, 0] edge 0 80.8
r2 it 71 rows 65175 delta 0.003746 m 0.000150 viol [393, 202, 0] edge 0 75.9
r1 it 83 rows 71748 delta 0.004535 m 0.000200 viol [896, 335, 3] edge 0 86.4
r1 it 67 rows 64283 delta 0.003578 m 0.000200 viol [1163, 409, 0] edge 0 51.7
r1 it 69 rows 75102 delta 0.005449 m 0.000150 viol [867, 398, 7] edge 0 83.6
````

## ASSISTANT  2026-12-28T07:05:38

The solver converges. The two remaining boundary failures come from the checker being too coarse: it applies one worst-case gap bound to the whole edge. I'll make those bounds local for each box.

### TOOL CALL Bash  2026-12-28T07:05:48

````
command:
cd /WORK/PC-9010950/work; python3 -I - <<'E'
s=open('verify_main.py').read()
s=s.replace("""    for sg in (0, 1):
        # OFF lateral edge, parameter z1""","""    def near(key, lo, hi):      # key is a monotone table. order, first and last+1 index of the entries that can meet [lo,hi]
        o = np.argsort(key.mid()); m = key.mid()[o]; hw = up(key.rad().max()); return o, np.searchsorted(m, dn(lo - hw), 'left'), np.searchsorted(m, up(hi + hw), 'right')
    def ext_loc(key, val, lo, hi):
        o, i0, i1 = near(key, lo, hi); assert np.all(i1 > i0) and np.all(i0 > 0) and np.all(i1 < len(o)); a, b = np.full(len(lo), INF), np.full(len(lo), -INF)
        for r in range(int((i1 - i0).max())): t = o[np.minimum(i0 + r, i1 - 1)]; a = np.minimum(a, val.lo[t]); b = np.maximum(b, val.hi[t])
        return a, b
    def gap_loc(key, val, box, sg):      # the gap grows with the distance from the centre: value at the next table entry beyond the box
        o, i0, i1 = near(key, box.lo, box.hi); t = o[i1] if sg else o[i0 - 1]; assert np.all(key.lo[t] > box.hi) if sg else np.all(key.hi[t] < box.lo); return np.maximum(val.hi[t], 0.0)
    for sg in (0, 1):
        # OFF lateral edge, parameter z1""")
a=s.index("        q = z1.lo <= LOFF; zA = ext("); b=s.index("        m = (W.Wbox(t1[k], t2[k]) - V0h(")
s=s[:a]+"""        q = z1.lo <= LOFF; zA, zB = np.full(n, -INF), np.full(n, INF); gap = np.zeros(n); zz = cot(X + PI); iq = np.where(q)[0]; i2 = np.where(z1.hi >= 2.5)[0]
        zA[iq] = ext_loc(cc, zz, c_.lo[iq], c_.hi[iq])[0]; zB[i2] = ext_loc(c, z1b, c_.lo[i2], c_.hi[i2])[1]; gap[iq] = gap_loc(cc, ga, c_[iq], sg)
        k = ~((z1.hi < zA) | (z1.lo > zB)); assert zz.hi.max() < LOFF and z1b.lo.min() > 2.5
"""+s[b:]
a=s.index("        q = t1.hi >= LON; tB = ext("); b=s.index("        m = (W.Wbox(t1[k], t2[k]) - V1k(")
s=s[:a]+"""        q = t1.hi >= LON; tB, tA = np.full(n, INF), np.full(n, -INF); gap = np.zeros(n); iq = np.where(q)[0]; i2 = np.where(t1.lo <= A_HI.hi)[0]
        tB[iq] = ext_loc(ee, t1b, E.lo[iq], E.hi[iq])[1]; tA[i2] = ext_loc(e, X, E.lo[i2], E.hi[i2])[0]; gap[iq] = gap_loc(ee, gb, E[iq], sg)
        k = ~((t1.lo > tB) | (t1.hi < tA))
"""+s[b:]
open('verify_main.py','w').write(s)
E
for w in w1 v1_3; do timeout 60 python3 -I t_all.py $w.json 1 | sed -n '1,12p'; done; tail -qn1 w?.log | cut -c1-260

description:
Localise the boundary bounds and retest

timeout:
110000
````

### TOOL RESULT  2026-12-28T07:06:20

````
[]
OFF lateral 0 (True, np.float64(0.005582388937292734), 32876)
ON lateral 0 (True, np.float64(5.790264582107573e-05), 51406)
OFF lateral 1 (True, np.float64(9.444300476006974e-05), 30608)
ON lateral 1 (True, np.float64(0.0040520067841381385), 52093)
Gamma_a unshared (True, np.float64(0.004058991840259873), 1436)
Gamma_b unshared (True, np.float64(0.0001172029114991581), 9276)
L8 strip a (True, 0.0, 0)
L8 strip b (True, 0.0, 0)
slab ranges (True, 0.0, 0)
12.7
  level 0 {'sub': 71313, 'tube': 4533, 'cells': 103032, 'levels': 0, 'left': 27186} 14.1
[]
OFF lateral 0 (True, np.float64(0.005305280111820406), 32876)
ON lateral 0 (False, np.float64(-0.0004124342285457134), 51406)
OFF lateral 1 (True, np.float64(0.00010081234151546783), 30608)
ON lateral 1 (True, np.float64(0.0036348859547029036), 52093)
Gamma_a unshared (True, np.float64(0.0036424922188329485), 1436)
Gamma_b unshared (True, np.float64(0.0001252473946432061), 9276)
L8 strip a (True, 0.0, 0)
L8 strip b (True, 0.0, 0)
slab ranges (True, 0.0, 0)
12.8
  level 0 {'sub': 91027, 'tube': 5604, 'cells': 123192, 'levels': 0, 'left': 26561} 14.8
r4 it 88 rows 65369 delta 0.002520 m 0.000150 viol [9, 18, 0] edge 0 RIG ok False left 888 bnd [('ON lateral 0', -0.00045), ('OFF lateral 1', -0.00014)] added [445, 352, 0] 129.5
r3 it 81 rows 70455 delta 0.003171 m 0.000150 viol [22, 23, 0] edge 0 RIG ok False left 2587 bnd [('OFF lateral 1', -0.00019)] added [2273, 314, 0] 134.5
r2 it 76 rows 72969 delta 0.004308 m 0.000200 viol [148, 44, 0] edge 0 RIG ok False left 17728 bnd [('ON lateral 0', -9.4e-05), ('OFF lateral 1', -0.00012)] added [4191, 790, 0] 135.1
r3 it 72 rows 65770 delta 0.003675 m 0.000150 viol [37, 13, 0] edge 0 RIG ok False left 16754 bnd [('ON lateral 0', -1.2e-06), ('OFF lateral 1', -0.00013)] added [4457, 495, 0] 118.1
r2 it 68 rows 72982 delta 0.003929 m 0.000200 viol [439, 182, 0] edge 0 121.6
r3 it 76 rows 71138 delta 0.003315 m 0.000200 viol [81, 31, 0] edge 0 RIG ok False left 14838 bnd [('OFF lateral 1', -9.4e-05)] added [4092, 900, 0] 130.4
r2 it 73 rows 76374 delta 0.004022 m 0.000150 viol [492, 277, 0] edge 0 126.1
````

### TOOL CALL Bash  2026-12-28T07:06:24

````
command:
cd /WORK/PC-9010950/work; cat >> ../notes.md <<'E'
## 07:14 cut4.py = LP + rigorous leftover feedback (go4.sh, logs w1..w7, certs w?.json). boundary check localised, passes for w1.
E
sleep 70; tail -qn1 w?.log | cut -c1-260; date -u

description:
Wait for solver rounds

timeout:
100000
````

### TOOL RESULT  2026-12-28T07:07:34

````
r6 it 98 rows 67742 delta 0.002500 m 0.000150 viol [9, 0, 0] edge 0 RIG ok False left 162 bnd [('ON lateral 0', -0.00045), ('OFF lateral 1', -0.00013)] added [133, 0, 0] 191.2
r5 it 91 rows 73236 delta 0.003103 m 0.000150 viol [2, 0, 0] edge 0 RIG ok True left 0 bnd [('OFF lateral 1', -0.0002)] 216.8
r3 it 77 rows 78142 delta 0.004208 m 0.000200 viol [17, 15, 0] edge 0 RIG ok False left 4306 bnd [('ON lateral 0', -0.00012), ('OFF lateral 1', -0.00012)] added [1149, 3156, 0] 183.3
r5 it 85 rows 74955 delta 0.003636 m 0.000150 viol [8, 0, 0] edge 0 RIG ok False left 2415 bnd [('OFF lateral 1', -0.00013)] added [2399, 0, 0] 199.3
r3 it 67 rows 73603 delta 0.003864 m 0.000200 viol [18, 21, 0] edge 0 RIG ok False left 10250 bnd [('OFF lateral 1', -0.00014)] added [4788, 194, 0] 171.3
r5 it 86 rows 76637 delta 0.003268 m 0.000200 viol [2, 0, 0] edge 0 RIG ok True left 0 bnd [('OFF lateral 1', -9.7e-05)] 209.4
r3 it 73 rows 77143 delta 0.003865 m 0.000150 viol [75, 45, 0] edge 0 RIG ok False left 16188 bnd [('ON lateral 0', -0.0002), ('OFF lateral 1', -0.00011)] added [4221, 743, 0] 184.0
Mon Dec 28 07:07:34 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:07:39

````
command:
cd /WORK/PC-9010950/work; mkdir -p good; for k in 2 6; do cp w$k.json good/w$k.json; cp w$k.npz good/w$k.npz; (timeout 100 python3 -I t_all.py good/w$k.json 6 > good/w$k.log 2>&1 &); done; sleep 26; cat good/w2.log good/w6.log; ls -la good; echo '## 07:09 (real clock) good/w2.json good/w6.json: torus check PASSED at depth 5' >> ../notes.md

description:
Recheck the two passing certificates with the corrected boundary code

timeout:
100000
````

### TOOL RESULT  2026-12-28T07:08:05

````
[]
OFF lateral 0 (True, np.float64(0.004448328808545173), 32876)
ON lateral 0 (True, np.float64(6.723359722898141e-05), 51406)
OFF lateral 1 (True, np.float64(8.703497387549145e-05), 30608)
ON lateral 1 (True, np.float64(0.002853675905072849), 52093)
Gamma_a unshared (True, np.float64(0.002861341219227764), 1436)
Gamma_b unshared (True, np.float64(0.00011137909305367585), 9276)
L8 strip a (True, 0.0, 0)
L8 strip b (True, 0.0, 0)
slab ranges (True, 0.0, 0)
12.7
  level 0 {'sub': 91808, 'tube': 6085, 'cells': 123192, 'levels': 0, 'left': 25299} 14.7
  level 1 {'sub': 163343, 'tube': 7878, 'cells': 224388, 'levels': 1, 'left': 27868} 16.1
  level 2 {'sub': 253894, 'tube': 9058, 'cells': 335860, 'levels': 2, 'left': 19741} 17.5
  level 3 {'sub': 324257, 'tube': 9493, 'cells': 414824, 'levels': 3, 'left': 8166} 18.4
  level 4 {'sub': 355957, 'tube': 9529, 'cells': 447488, 'levels': 4, 'left': 928} 18.7
  level 5 {'sub': 359669, 'tube': 9529, 'cells': 451200, 'levels': 5, 'left': 0} 18.8
True {'sub': 359669, 'tube': 9529, 'cells': 451200, 'levels': 5, 'left': 0}
[]
OFF lateral 0 (True, np.float64(0.005128825068119621), 33016)
ON lateral 0 (True, np.float64(0.00011887212461680851), 51392)
OFF lateral 1 (True, np.float64(0.00013971499459534156), 30688)
ON lateral 1 (True, np.float64(0.0031278825687467973), 52072)
Gamma_a unshared (True, np.float64(0.0031359971292484463), 1911)
Gamma_b unshared (True, np.float64(0.00016312173920655685), 11097)
L8 strip a (True, 0.0, 0)
L8 strip b (True, 0.0, 0)
slab ranges (True, 0.0, 0)
12.7
  level 0 {'sub': 90320, 'tube': 5593, 'cells': 123192, 'levels': 0, 'left': 27279} 14.7
  level 1 {'sub': 167801, 'tube': 7373, 'cells': 232308, 'levels': 1, 'left': 29855} 16.2
  level 2 {'sub': 265065, 'tube': 8786, 'cells': 351728, 'levels': 2, 'left': 20743} 17.8
  level 3 {'sub': 339349, 'tube': 9225, 'cells': 434700, 'levels': 3, 'left': 8249} 18.7
  level 4 {'sub': 370038, 'tube': 9279, 'cells': 467696, 'levels': 4, 'left': 2253} 19.1
  level 5 {'sub': 379050, 'tube': 9279, 'cells': 476708, 'levels': 5, 'left': 0} 19.1
True {'sub': 379050, 'tube': 9279, 'cells': 476708, 'levels': 5, 'left': 0}
total 176
drwxrwxr-x 2 user user  4096 Dec 28 07:07 .
drwxrwxr-x 4 user user 12288 Dec 28 07:07 ..
-rw-rw-r-- 1 user user 44658 Dec 28 07:07 w2.json
-rw-rw-r-- 1 user user  1073 Dec 28 07:07 w2.log
-rw-rw-r-- 1 user user 30138 Dec 28 07:07 w2.npz
-rw-rw-r-- 1 user user 44672 Dec 28 07:07 w6.json
-rw-rw-r-- 1 user user  1079 Dec 28 07:07 w6.log
-rw-rw-r-- 1 user user 30134 Dec 28 07:07 w6.npz
````

### TOOL CALL Bash  2026-12-28T07:10:00

````
command:
cd /WORK/PC-9010950/work; cat >> ../notes.md <<'E'
## 07:15 AUDIT (proof structure)
- Vbar=max(W, V_i on P_i). phi=Vbar+G-Bt nonincreasing: case A (no active piece: W verified nearby), case B (phi=max(phiW,phiV), phiV nonincr, phiW' <=0 where W>=V).
- Need: point Q in strip a with e in ON range, c in OFF range is in P1 or P2: S1<=0 -> P1; S1>0 -> P2 by: transversality D_off S1>0 ON Gamma_a, and e monotone along off flow (|z2|>|z1|) on strip with c in OFF range. (old L8 used too small an e-range, FIXED). Same at b with S0, D_on S0>0 on Gamma_b, 0<th2<th1.
- member() must be strict. slabs must widen monotonically (asserted).
- costate identities: S0(za)=S0(zb)=0, S1(a)=S1(b)=0, closure, from stationarity. Written in proof.md.
- B_problem = B*: pairs satisfy wL1+(1-w)L2<=B*(s+t) by Vbar on repeats.
- Result stronger: T(R)=log R/B + O(1), explicit osc bound.
E
python3 -I - <<'E'
s=open('verify_main.py').read()
s=s.replace("o_in = (d.lo >= l.hi) & (d.hi <= h.lo)","o_in = (d.lo > l.hi) & (d.hi < h.lo)").replace("n_in = (d.lo >= -r.lo) & (d.hi <= r.lo)","n_in = (d.lo > -r.lo) & (d.hi < r.lo)")
a=s.index("    # L8: transversality inside"); b=s.index("    # slabs stay in the parameter")
s=s[:a]+'''    # L8: transversality of the off flow on Gamma_a and of the on flow on Gamma_b, monotone coordinates in the two overlap zones
    tr = trig(X, t2a); s1, c1, s2, c2 = tr; D = 2.0*(s1.sq() - s2.sq())*S1_e(tr, C.kp) - s1.sq()*S1_t(tr, C.kp); R['L8 off flow crosses Gamma_a'] = (bool(np.all(D.lo > 0)), D.lo.min(), n)
    z2b = c + 2.0*z1b; D = (2.0*(C.B - 2.0*C.hp)*z1b - C.w)*(1.0 + z1b.sq()) + 2.0*(4.0*C.hp*z2b - 2.0*C.w2)*(1.0 + z2b.sq()) - 0.0
    D = (2.0*C.B*z1b - C.w - 4.0*C.hp*z1b)*(1.0 + z1b.sq()) + (4.0*C.hp*z2b - 2.0*C.w2)*2.0*(1.0 + z2b.sq()); R['L8 on flow crosses Gamma_b'] = (bool(np.all(D.lo > 0)), D.lo.min(), n)
    zz = cot(I(W.a_off, W.a_on) + PI); l, h = W.offr(zz); y = C.c0 + I(l.lo, h.hi) + 2.0*zz; m = -y.hi - zz.mag()      # -z2 > |z1| in zone a
    R['L8 zone a: |z2|>|z1|'] = (bool(m > 0), float(m), 0)
    Y = boxes(W.b_on, W.b_off, 400); t = C.e0 + I(-rb, rb) + 2.0*Y; m = min(t.lo.min(), (Y - t).lo.min())                 # 0 < theta2 < theta1 in zone b
    R['L8 zone b: 0<t2<t1'] = (bool(m > 0), float(m), 0)
    R['L8 zones inside the strips'] = (bool(W.a_off > A_LO.hi and W.a_on < A_HI.lo and W.b_on > LON and W.b_off < BTOP and zz.lo > 0), 0.0, 0)
'''+s[b:]
s=s.replace("R['slab ranges'] = (bool(","R['slab ranges'] = (bool(W.off[0] <= W.off[1] and W.off[2] <= W.off[3] and W.on[0] <= W.on[1] and C.eb[0].hi < -W.onr(I(LON)).hi and C.eb[1].lo > W.onr(I(LON)).hi and ")
# explicit oscillation
s=s.replace("DERS = [(0, 0)","""def oscillation(W):
    \"\"\"upper bound of sup Vbar - inf Vbar\"\"\"
    cmax = W.D[0, 0].hi.max(); cmin = W.D[0, 0].lo.min(); e, X, t2a, cc = C.Ga; c, z1b, t1b, t2b, ee = C.Gb
    ga = (V1k(X, e) - V0h(X + PI, t2a + 2.0*PI)).hi.max(); gb = (V0h(t1b, t2b, z1b, c + 2.0*z1b) - V1k(t1b, ee)).hi.max(); r = float(np.max(W.on))
    v1 = (V1k(I(A_LO.lo, BTOP), C.e0 + I(-r, r))).hi + gb; z = boxes(0.0, 7.5, 3000); v0 = -INF; l, h = W.offr(z)
    for k in range(40):
        y = C.c0 + l + (h - l)*I(k/40.0, (k + 1)/40.0) + 2.0*z; v0 = max(v0, V0h(arccot(z), arccot(y), z, y).hi.max())
    return float(up(max(cmax, v1, up(v0 + ga)) - cmin))
DERS = [(0, 0)""",1)
open('verify_main.py','w').write(s)
t=open('t_all.py').read().replace("print(round(time.time()-T0,1)); ok","print('osc',oscillation(W),'zones',W.a_off-C.t1a.lo,W.a_on-C.t1a.lo,W.b_on-C.t1b.lo,W.b_off-C.t1b.lo); ok"); open('t_all.py','w').write(t)
E
for k in 2 6; do (timeout 100 python3 -I t_all.py good/w$k.json 6 > good/w$k.log 2>&1 &); done; sleep 25; cat good/w6.log | grep -v level; grep -c True good/w2.log; grep -n "False\|osc\|Error" good/w2.log; tail -qn1 w[13457].log | cut -c1-150

description:
Fix the transversality lemma, add strictness and oscillation bound, rerun both certificates

timeout:
100000
````

### TOOL CALL Bash  2026-12-28T07:10:01

````
command:
cd /WORK/PC-9010950; python3 -I /TOOLS/list_issues.py PC-9010950 | head -5; T=/TOOLS; for a in 2608.04812 2312.11317; do python3 -I $T/list_citing.py $a --grep oscillator,Lyapunov,switch,mode,expansion 2>&1 | tail -12 | cut -c1-220; done; date -u

description:
Public issue check and citing-paper search
````

### TOOL CALL WebSearch  2026-12-28T07:10:02

````
query:
two harmonic modes common trap intensity frictionless expansion optimal rate bang-bang one switching cycle maximal Lyapunov exponent frequency ratio 1:2 proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:10:03

````
query:
doctoral thesis simultaneous control several harmonic oscillators single bounded frequency control minimum time squeezing switched linear systems Lyapunov exponent weighted sum subsolution Hamilton-Jacobi torus

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:10:04

````
query:
github.io OR zenodo "two-mode" trap expansion common intensity "one switching cycle" OR "release and rotation" optimal rate log R / T(R) harmonic 1:2

mode:
standard
````

### TOOL RESULT  2026-12-28T07:10:25

````
[]
OFF lateral 0 (True, np.float64(0.005128825068119621), 33016)
ON lateral 0 (True, np.float64(0.00011887212461680851), 51392)
OFF lateral 1 (True, np.float64(0.00013971499459534156), 30688)
ON lateral 1 (True, np.float64(0.0031278825687467973), 52072)
Gamma_a unshared (True, np.float64(0.0031359971292484463), 1911)
Gamma_b unshared (True, np.float64(0.00016312173920655685), 11097)
L8 off flow crosses Gamma_a (True, np.float64(0.8061762501840276), 60000)
L8 on flow crosses Gamma_b (True, np.float64(22.670390497301444), 60000)
L8 zone a: |z2|>|z1| (True, 0.5759710094910049, 0)
L8 zone b: 0<t2<t1 (True, 0.01879582308548008, 0)
L8 zones inside the strips (True, 0.0, 0)
slab ranges (True, 0.0, 0)
osc 0.5843329190101941 zones -0.02793017179355961 0.028635081417485164 -0.010500019176332365 0.007063149101118993
13
14:osc 0.5825769046059578 zones -0.029158644990002314 0.031840733683397016 -0.011607020354884923 0.00780829419152268
r11 it 103 rows 70828 delta 0.002459 m 0.000150 viol [10, 1, 0] edge 0 RIG ok False left 4138 bnd [('ON lateral 0', -0.00044), ('OFF lateral 1', -0.00
r6 it 88 rows 82967 delta 0.004148 m 0.000200 viol [0, 1, 0] edge 0 RIG ok True left 0 bnd [('ON lateral 0', -0.00011), ('OFF lateral 1', -0.00012)] 3
r9 it 84 rows 77367 delta 0.003601 m 0.000150 viol [0, 0, 0] edge 0 RIG ok True left 0 bnd [('OFF lateral 1', -0.0001)] 360.3
r7 it 88 rows 81911 delta 0.003835 m 0.000200 viol [9, 0, 0] edge 0 RIG ok False left 2508 bnd [('OFF lateral 1', -0.00014)] added [2506, 0, 0] 372.3
r6 it 80 rows 83499 delta 0.003864 m 0.000150 viol [37, 2, 0] edge 0 RIG ok False left 317 bnd [('ON lateral 0', -0.00019), ('OFF lateral 1', -0.00011
````

### TOOL RESULT  2026-12-28T07:10:40

````
0 issue(s) name PC-9010950
== public issues that name 2608.04812: 0
== papers that cite 2608.04812: 0, 0 with oscillator/lyapunov/switch/mode/expansion
== public issues that name 2312.11317: 0
== papers that cite 2312.11317: 4, 3 with oscillator/lyapunov/switch/mode/expansion
  2027-03-01  A Poincaré-Bendixson theorem for Bebutov shifts and applications to switched systems  10.1016/j.jde.2026.114993
  2026-01-09  A Poincar\'e-Bendixson theorem for Bebutov shifts and applications to switched systems  2601.05863
  2025-10-09  Stability With Respect to Periodic Switching Laws Does Not Imply Global Stability Under Arbitrary Switching  2510.08074
Mon Dec 28 07:10:40 UTC 2026
````

### TOOL RESULT  2026-12-28T07:10:46

````
Web search results for query: "doctoral thesis simultaneous control several harmonic oscillators single bounded frequency control minimum time squeezing switched linear systems Lyapunov exponent weighted sum subsolution Hamilton-Jacobi torus"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1110.6634"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10165010"},{"title":"mtao8.math.gatech.edu","url":"https://mtao8.math.gatech.edu/papers/19ACC.pdf"},{"title":"oaktrust.library.tamu.edu","url":"https://oaktrust.library.tamu.edu/bitstream/1969.1/148124/1/Liu%2c%20Mengkun.pdf"},{"title":"www.mdpi.com","url":"https://www.mdpi.com/2227-7390/12/24/3981/html"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2007.08402"},{"title":"Mathematics > Optimization and Control","url":"https://arxiv.org/abs/1308.6090v2"},{"title":"optcontrol CLmultipleosc","url":"https://www.fys.ku.dk/~andresen/BAhome/ownpapers/optcontrol-CLmultipleosc.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1308.6090"},{"title":"Optimal Control for Network of Coupled Oscillators","url":"https://arxiv.org/pdf/2504.18399"}]

I didn't find the thesis you're describing. The search returned related papers, but none combine all the elements in your query (bounded single frequency control, minimum-time squeezing, Lyapunov exponents, and Hamilton-Jacobi subsolutions on a torus). The closest matches:

- **Bounded common control of oscillators:** A 2013 paper on asymptotic control theory for an arbitrary number of linear oscillators under common bounded control may be the nearest in spirit, though it doesn't mention squeezing or Hamilton-Jacobi methods.
- **Shared-frequency oscillator ensembles:** A paper on a collection of N classical parametric harmonic oscillators sharing the same frequency covers energy extraction through a common frequency control, which is close to your setup.
- **Minimum-time control with frequency limits:** A 2024 Mathematics article addresses the time-optimal control problem for a harmonic oscillator characterized by a time-dependent frequency, and it notes the case where the frequency is restricted to two discrete values.
- **Ensemble control of springs:** A 2020 arXiv paper studies the simultaneous control of an ensemble of springs with different frequencies, using adiabatic and optimal methods.

None of these results mention Lyapunov exponents, weighted-sum subsolutions, or torus-based Hamilton-Jacobi analysis. If the thesis exists, try searching a university repository (ProQuest, HAL, or a specific department) with the author's name or title, or search for the Hamilton-Jacobi subsolution work separately from the oscillator-control work.


````

### TOOL RESULT  2026-12-28T07:10:46

````
Web search results for query: "github.io OR zenodo "two-mode" trap expansion common intensity "one switching cycle" OR "release and rotation" optimal rate log R / T(R) harmonic 1:2"

Links: [{"title":"Transient particle energies in shortcuts to adiabatic expansions of harmonic traps","url":"https://arxiv.org/pdf/1505.03051"},{"title":"Phase-resolved multichannel quantum escape between limit cycles","url":"https://arxiv.org/pdf/2605.24122"},{"title":"Trapping of Rb atoms by ac electric fields","url":"https://arxiv.org/pdf/physics/0702119"},{"title":"Motional refocusing for trap-off Rydberg gates","url":"https://arxiv.org/pdf/2608.04812"},{"title":"A loser in both environments can survive by switching between them","url":"https://arxiv.org/pdf/2607.04204"},{"title":"AC electric trapping of neutral atoms","url":"https://arxiv.org/pdf/0801.3362"},{"title":"Time-Optimal Adiabatic-Like Expansion of Bose-Einstein Condensates","url":"https://arxiv.org/pdf/1203.1639"},{"title":"Fast transitionless expansions of Gaussian anharmonic traps for cold atoms: bang-singular-bang control","url":"https://arxiv.org/pdf/1401.1352"},{"title":"Exact Delta Kick Cooling, Time-Optimal Control of Scale-Invariant Dynamics, and Shortcuts to Adiabaticity Assisted by Kicks","url":"https://arxiv.org/pdf/2104.00999"},{"title":"Fast optimal frictionless atom cooling in harmonic traps","url":"https://arxiv.org/pdf/0910.0709"}]

The search didn't turn up the specific source you described. I found no github.io or Zenodo page, and nothing mentioning "log R / T(R)" or a 1:2 harmonic. The closest hits are below.

- **Closest match (arXiv 2608.04812, "Motional refocusing for trap-off Rydberg gates"):** This paper studies a harmonic trap with bounded intensity u in [0,1]. It reports that the optimal controls are bang-bang, and that the time-optimal recovery is a two-switch protocol for all $0 < \omega T < 4.4107$. It also says the T floor itself, however, is not optimal at large headroom. This is the only hit that matches the "two-mode" or intensity-control framing, but it is a single-trap recovery problem, not a two-mode expansion.
- **Bang-bang shortcuts (arXiv 1505.03051):** This paper describes bang-bang protocols where the frequency is chosen at the extreme values allowed to achieve optimal results. It considers processes with two intermediate steps, and notes that more switching times may be required to find the true minimal time in general.
- **Minimal-time harmonic expansion (arXiv 0910.0709):** This paper gives a closed form for a three-jump real-frequency trajectory, $t_f^{min} = \frac{\sqrt{1 - \omega_f/\omega_0}}{\sqrt{\omega_f \omega_0}}$. It is the nearest thing to a minimal-time formula for a harmonic trap, but it is not framed around a rate R or a 1:2 mode ratio.

To find the original, try searching the exact title or author names if you have them, or search Zenodo directly for "trap expansion bang-bang" or "Rydberg trap-off optimal rate."


````

### TOOL RESULT  2026-12-28T07:10:47

````
Web search results for query: "two harmonic modes common trap intensity frictionless expansion optimal rate bang-bang one switching cycle maximal Lyapunov exponent frequency ratio 1:2 proof"

Links: [{"title":"Optimal dynamical stabilization","url":"https://arxiv.org/pdf/2508.00006"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202511.1860"},{"title":"Fast transitionless expansions of Gaussian anharmonic traps for cold atoms: bang-singular-bang control","url":"https://arxiv.org/pdf/1401.1352"},{"title":"Lyapunov Exponents of Linear Switched Systems","url":"https://arxiv.org/pdf/2312.11317"},{"title":"pure.mpg.de","url":"https://pure.mpg.de/pubman/item/item_3009818_7/component/file_3009819/1811.07421.pdf"},{"title":"Commutation relations and stability of switched systems: a personal history","url":"https://arxiv.org/pdf/2304.11155"},{"title":"Rapid Lyapunov control of finite-dimensional quantum systems","url":"https://arxiv.org/pdf/1512.02545"},{"title":"Synthesis of optimal controls and numerical optimization for the vibration-based energy harvesters","url":"https://arxiv.org/pdf/1608.08885"},{"title":"arxiv.org","url":"https://arxiv.org/html/2508.00006v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.20935"}]

The search didn't turn up a source that proves this exact combination (two harmonic modes, frictionless expansion, bang-bang with one switch, maximal Lyapunov exponent, 1:2 frequency ratio). The closest results are:

- **Optimal dynamical stabilization (arXiv 2508.00006):** This paper applies Pontryagin's maximum principle to a harmonic trap with time-varying stiffness. It reports that the optimal control is bang-bang with two switchings, and it notes that the globally optimal solution is one of several locally optimal branches.
- **Fast transitionless expansions of anharmonic traps (arXiv 1401.1352):** This paper treats expansions with a constrained frequency and finds a bang-singular-bang protocol. It also reports that the pure bang-bang protocol is faster but less robust to anharmonic perturbations.
- **Lyapunov Exponents of Linear Switched Systems (arXiv 2312.11317):** This is the most relevant to the Lyapunov part. It includes a lemma stating that when tr([A,B]^2) is negative, switching is not optimal for maximizing the principal Lyapunov exponent, and a constant control is better. When the trace is positive, it shows switching strategies can beat that bound, and it gives a proof sketch via Taylor expansions.
- **Commutation relations and stability of switched systems (arXiv 2304.11155):** For two modes, the optimal controls are bang-bang with at most one switch. If the switching function vanishes identically, a lemma by Sussmann allows at most two switches.

I didn't find a source that addresses the 1:2 frequency ratio specifically. The closest route to a proof is probably to adapt the trace-sign criterion from arXiv 2312.11317 to the two-mode generators for your system, then check the switch count against the PMP results. I'd recommend reading the full papers directly, since I only saw excerpts.


````

### TOOL CALL Bash  2026-12-28T07:11:26

````
command:
cd /WORK/PC-9010950; for p in $(ps -u $USER -o pid,args | awk '/cut4.py/ && /-I/ && !/awk/ {print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD/work" ] && kill $p; done; mkdir -p out/src out/runs; cp work/good/w6.json out/certificate.json
cat > work/claims.py <<'E'

# ---------------------------------------------------------------- claims
def rank_of_lie_algebra():
    """exact: dimension of the Lie algebra generated by (E12-u E21, 2(E12-u E21)), u = 1 and 1/4, inside sl2 x sl2"""
    F = Fraction
    def gen(u): return [[[F(0), F(j)], [F(-j)*u, F(0)]] for j in (1, 2)]
    def br(a, b):
        out = []
        for x, y in zip(a, b):
            p = lambda s, t: [[sum(s[i][k]*t[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
            P_, Q_ = p(x, y), p(y, x); out.append([[P_[i][j] - Q_[i][j] for j in range(2)] for i in range(2)])
        return out
    def rank(vs):
        M = [[e for m in v for r in m for e in r] for v in vs]; r = 0
        for col in range(8):
            piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
            if piv is None: continue
            M[r], M[piv] = M[piv], M[r]
            for i in range(r + 1, len(M)):
                f = M[i][col]/M[r][col]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
            r += 1
        return r
    L = [gen(F(1)), gen(F(1, 4))]
    for _ in range(4): L = L + [br(a, b) for a in L[:2] for b in L[-6:]]
    return rank(L)
def random_words(n, rng):
    """floating point sanity test, not part of the proof: largest weighted and largest smaller rate over random off/on words"""
    best = [-1, -1]; w, B = float(C.w.lo), float(C.B.lo); S, T = float(C.S.lo), float(C.T.lo)
    for _ in range(n):
        k = rng.integers(1, 7); s, t = rng.uniform(0.02, 7, k), rng.uniform(0.02, 5, k)
        if rng.random() < 0.5: s, t = S*np.exp(0.1*rng.normal(size=k)), T*np.exp(0.1*rng.normal(size=k))
        L = []
        for j in (1, 2):
            M = np.eye(2)
            for a, b in zip(s, t): M = np.array([[np.cos(j*b), np.sin(j*b)], [-np.sin(j*b), np.cos(j*b)]]) @ np.array([[1, j*a], [0, 1]]) @ M
            L.append(np.arccosh(max(1.0, abs(np.trace(M))/2)))
        h = s.sum() + t.sum(); best = [max(best[0], (w*L[0] + (1 - w)*L[1])/h), max(best[1], min(L)/h)]
    return best
def main():
    allok = True
    def claim(k, ok, text):
        nonlocal allok; allok &= bool(ok); print('CLAIM %d: %s  %s' % (k, 'PASS' if ok else 'FAIL', text), flush=True)
    cert = json.load(open(os.path.join(HERE, 'certificate.json')))
    inside = lambda x, a, b: bool(x.a > iv.mpf(a).b and x.b < iv.mpf(b).a); K = KIV
    ok1 = OKG and inside(K['B'], '0.24117773292012', '0.24117773292013') and inside(K['S'], '3.92539280386', '3.92539280387') and inside(K['T'], '1.98241738417', '1.98241738418') and inside(K['w'], '0.94888344274', '0.94888344275') and all(0 in r for r in K['resid'])
    claim(1, ok1, 'stationary cycle exists: 0.24117773292012 < B* < 0.24117773292013, 3.92539280386 < S < 3.92539280387, 1.98241738417 < T < 1.98241738418, 0.94888344274 < w < 0.94888344275')
    R = local_checks()
    for k, v in R.items(): print('   ', 'ok  ' if v else 'FAIL', k)
    W = Cert(cert); Q = boundary_checks(W)
    for k, v in Q.items():
        if k.startswith('L8'): print('   ', 'ok  ' if v[0] else 'FAIL', k)
    claim(2, all(R.values()) and all(v[0] for k, v in Q.items() if k.startswith('L8')), 'local potential along the candidate cycle: all inequalities of Lemmas 4 to 7 hold (interval arithmetic)')
    for k, v in Q.items():
        if not k.startswith('L8'): print('   ', 'ok  ' if v[0] else 'FAIL', k, '' if k == 'slab ranges' else 'lower bound of W-V: %.2e on %d boxes' % (np.floor(v[1]*1e7)/1e7, v[2]))
    claim(3, all(v[0] for k, v in Q.items() if not k.startswith('L8')), 'the spline W lies strictly above the local potential on the unshared boundary of the tube (Lemma 8)')
    ok, st = torus_check(W, depth=6); osc = oscillation(W)
    print('    cells examined %d, W is a strict subsolution on %d, tube cells %d, uncovered %d, levels %d' % (st['cells'], st['sub'], st['tube'], st['left'], st['levels']))
    claim(4, ok and osc < 0.585, 'every cell of the torus is covered (Lemma 9) and sup Vbar - inf Vbar < 0.585. With claims 1 to 3 and the written proof: log R <= B T + 0.585 for every admissible control')
    d = rank_of_lie_algebra(); claim(5, d == 6, 'the two generators u=1, u=1/4 span the full six dimensional Lie algebra (exact arithmetic, rank %d). With the written proof: T(R) <= (log R)/B + constant' % d)
    # negative controls: each of these wrong inputs must be rejected
    neg = {}; keep = C.B
    C.B = keep - 0.0002; neg['B lowered by 0.0002'] = not torus_check(W, depth=4)[0]; C.B = keep
    def shifted(f): c2 = dict(cert); a = np.array(cert['coef'], dtype=np.int64); c2['coef'] = f(a).tolist(); return Cert(c2)
    unit = 2**cert['coef_bits']; W2 = shifted(lambda a: a + unit//500); boundary_checks(W2); neg['W raised by 0.002'] = not torus_check(W2, depth=4)[0]
    neg['W lowered by 0.002'] = not all(v[0] for v in boundary_checks(shifted(lambda a: a - unit//500)).values())
    def one(a): a = a.copy(); a[len(a)//2 + 7] += unit//50; return a
    W2 = shifted(one); boundary_checks(W2); neg['one coefficient changed by 0.02'] = not torus_check(W2, depth=4)[0]
    for k, v in neg.items(): print('   ', 'rejected' if v else 'NOT REJECTED', k)
    claim(6, all(neg.values()), 'negative controls: four wrong inputs are rejected')
    b = random_words(20000, np.random.default_rng(5)); print('    sanity test in floating point (no proof): 20000 random words, largest weighted rate %.9f, largest smaller rate %.9f' % tuple(b)); allok &= max(b) <= 0.24117773293
    print('time %.0f s' % (time.time() - T0)); print('ALL PASS' if allok else 'SOME CHECK FAILED'); return 0 if allok else 1
if __name__ == '__main__': sys.exit(main())
E
python3 -I - <<'E'
a=open('work/verify_core.py').read(); m=open('work/verify_main.py').read(); c=open('work/claims.py').read()
import re
i=a.index("    f = lambda c: mp.mpf(cell("); j=a.index("    lo, hi = mp.mpf('0.39')"); a=a[:i]+a[j:]
m=m.replace("DEBUG = False\n","").replace("    if DEBUG: print('dtau', dtau.lo[::4000], 'tau', tau.lo[::4000], tau.hi[::4000])\n","")
k=m.index("    z2b = c + 2.0*z1b; D = (2.0*(C.B"); l=m.index("    D = (2.0*C.B*z1b - C.w"); m=m[:k]+"    z2b = c + 2.0*z1b\n"+m[l:]
open('out/verify.py','w').write(a+m+c)
E
cd out; timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-230 check_output.txt

description:
Assemble and run the final checker

timeout:
120000
````

### TOOL RESULT  2026-12-28T07:12:20

````
exit 0
CLAIM 1: PASS  stationary cycle exists: 0.24117773292012 < B* < 0.24117773292013, 3.92539280386 < S < 3.92539280387, 1.98241738417 < T < 1.98241738418, 0.94888344274 < w < 0.94888344275
    ok   L1 dS1/dt1<0 on strip a
    ok   L1 signs at strip ends
    ok   L2 S1<0 on P1 away from Gamma_a
    ok   L3 leading coefficient
    ok   L3 S0<0 at LOFF
    ok   L3 Gamma_b inside strip b
    ok   L4 z2^2>z1^2 on Gamma_a
    ok   L4 hhat parabola convex
    ok   L4 S0(hhat)<0 at LOFF
    ok   L5 dc/de<0 on Gamma_a
    ok   L5 sign S0(h') = sign(e-e0) on Gamma_a
    ok   L6 sin^2 t1>sin^2 t2 on Gamma_b
    ok   L6 de/dc<0 on Gamma_b
    ok   L6 sign S1(k') = sign(c-c0) on Gamma_b
    ok   L7 S1(khat) increasing on P4
    ok   L8 off flow crosses Gamma_a
    ok   L8 on flow crosses Gamma_b
    ok   L8 zone a: |z2|>|z1|
    ok   L8 zone b: 0<t2<t1
    ok   L8 zones inside the strips
CLAIM 2: PASS  local potential along the candidate cycle: all inequalities of Lemmas 4 to 7 hold (interval arithmetic)
    ok   OFF lateral 0 lower bound of W-V: 5.13e-03 on 33016 boxes
    ok   ON lateral 0 lower bound of W-V: 1.19e-04 on 51392 boxes
    ok   OFF lateral 1 lower bound of W-V: 1.40e-04 on 30688 boxes
    ok   ON lateral 1 lower bound of W-V: 3.13e-03 on 52072 boxes
    ok   Gamma_a unshared lower bound of W-V: 3.14e-03 on 1911 boxes
    ok   Gamma_b unshared lower bound of W-V: 1.63e-04 on 11097 boxes
    ok   slab ranges 
CLAIM 3: PASS  the spline W lies strictly above the local potential on the unshared boundary of the tube (Lemma 8)
    cells examined 476708, W is a strict subsolution on 379050, tube cells 9279, uncovered 0, levels 5
CLAIM 4: PASS  every cell of the torus is covered (Lemma 9) and sup Vbar - inf Vbar < 0.585. With claims 1 to 3 and the written proof: log R <= B T + 0.585 for every admissible control
CLAIM 5: PASS  the two generators u=1, u=1/4 span the full six dimensional Lie algebra (exact arithmetic, rank 6). With the written proof: T(R) <= (log R)/B + constant
    rejected B lowered by 0.0002
    rejected W raised by 0.002
    rejected W lowered by 0.002
    rejected one coefficient changed by 0.02
CLAIM 6: PASS  negative controls: four wrong inputs are rejected
    sanity test in floating point (no proof): 20000 random words, largest weighted rate 0.241177191, largest smaller rate 0.241166033
time 53 s
ALL PASS
````

### TOOL CALL Bash  2026-12-28T07:13:23

````
command:
cd /WORK/PC-9010950; python3 -I - <<'E'
s=open('out/verify.py').read()
n0=s.count("D = S1_t(trig(X, e + 2.0*X), C.kp); X = X.cap(I(x) - f/D)"); n1=s.count("D = S0_z1(X, c + 2.0*X, C.hp); X = X.cap(X_ - f/D)")
s=s.replace("D = S1_t(trig(X, e + 2.0*X), C.kp); X = X.cap(I(x) - f/D)","Y = hull(X, I(x)); D = S1_t(trig(Y, e + 2.0*Y), C.kp); X = X.cap(I(x) - f/D)")
s=s.replace("D = S0_z1(X, c + 2.0*X, C.hp); X = X.cap(X_ - f/D)","Y = hull(X, X_); D = S0_z1(Y, c + 2.0*Y, C.hp); X = X.cap(X_ - f/D)")
print(n0,n1); open('out/verify.py','w').write(s)
E
cat > out/src/independent_test.py <<'E'
"""Independent floating point test (no proof). The potential of proof.md is rebuilt with scipy (BSpline, brentq) and
followed along random controls. Phi = Vbar + growth - B t must never increase. Also tests the interval functions of verify.py.
Run: python3 -I src/independent_test.py [seed]"""
import json, os, sys
import numpy as np
from scipy.interpolate import BSpline, PchipInterpolator
from scipy.optimize import brentq
from scipy.linalg import expm
here = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(here, '..', 'certificate.json'))); pi = np.pi
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
# candidate from a direct maximisation condition: L1 = L2 and equal weighted gradients
def L(j, s, t): return np.arccosh(max(1., abs(np.cos(j*t) - .5*j*s*np.sin(j*t))))
def tcell(c):
    y = np.sqrt(1 - c*c); d = (2*c*c + 1)/(4*c - 1); return 2*(d - c)/y, np.arccos(-c)
from scipy.optimize import minimize_scalar
r = minimize_scalar(lambda c: -L(1, *tcell(c))/sum(tcell(c)), bounds=(.39, .41), method='bounded', options=dict(xatol=1e-13)); S, T = tcell(r.x); B = L(1, S, T)/(S + T)
h = 1e-5; g = [(L(j, S + h, T) - L(j, S - h, T))/(2*h) for j in (1, 2)]; w = (g[1] - B)/(g[1] - g[0]); W2 = 1 - w
def ray(j):      # expanding direction after one cycle, as cot(theta)
    M = expm(j*T*np.array([[0, 1.], [-1, 0]])) @ expm(j*S*np.array([[0, 1.], [0, 0]])); e, V = np.linalg.eig(M); v = V[:, np.argmax(abs(e))].real; return v[0]/v[1]
za = np.array([ray(1), ray(2)]); zb = za + S*np.array([1, 2]); tb = np.arctan2(1, zb); ta = tb - T*np.array([1, 2]); c0 = zb[1] - 2*zb[0]; e0 = tb[1] - 2*tb[0]
hp = -(B*zb[0]**2 - w*zb[0] - 2*W2*zb[1])/(2*(zb[1]**2 - zb[0]**2))
S1 = lambda a, b, k: w*np.sin(a)*np.cos(a) + 2*W2*np.sin(b)*np.cos(b) - B*np.cos(a)**2 + 2*k*(np.sin(a)**2 - np.sin(b)**2)
kp = -S1(*tb, 0)/(2*(np.sin(tb[0])**2 - np.sin(tb[1])**2)); S0 = lambda x, y, k: B*x*x - w*x - 2*W2*y + 2*k*(y*y - x*x)
print('B %.12f S %.9f T %.9f w %.9f' % (B, S, T, w), 'S0(a) %.1e S1(a) %.1e' % (S0(*za, hp), S1(*ta, kp)))
Lg = lambda a, b: w*np.log(np.sin(a)) + W2*np.log(np.sin(b)); acot = lambda z: np.arctan2(1., z)
V0 = lambda x, y: B*(x - zb[0]) + hp*(y - 2*x - c0) + Lg(acot(x), acot(y)) - Lg(*tb); V1 = lambda a, e: B*(tb[0] - a) + kp*(e - e0)
# curves
E = np.linspace(-.55, .45, 1500); al = np.array([brentq(lambda a: S1(a, e0 + x + 2*a, kp), ta[0] - .1, ta[0] + .1, xtol=1e-15) for x in E]); xa = 1/np.tan(al); ya = 1/np.tan(e0 + E + 2*al); ca = ya - 2*xa - c0
gapA = PchipInterpolator(ca[::-1], (V1(al, e0 + E) - V0(xa, ya))[::-1]); xA = PchipInterpolator(ca[::-1], xa[::-1]); alF = PchipInterpolator(E, al)
Cc = np.linspace(-2.5, 3, 1500); xb = np.array([brentq(lambda x: S0(x, c0 + q + 2*x, hp), 2.6, 7.2, xtol=1e-15) for q in Cc]); tb1 = acot(xb); eb = acot(c0 + Cc + 2*xb) - 2*tb1 - e0
gapB = PchipInterpolator(eb[::-1], (V0(xb, c0 + Cc + 2*xb) - V1(tb1, e0 + eb))[::-1]); xB = PchipInterpolator(Cc, xb); tB = PchipInterpolator(eb[::-1], tb1[::-1])
# spline W on [0,1]^2, periodic
k1, k2 = np.array(D['knots1'])/4096, np.array(D['knots2'])/4096; cf = np.array(D['coef'], float).reshape(len(k1), len(k2))/2**D['coef_bits']
def design(k, u): n = len(k); K = np.r_[k[-3:] - 1, k, 1 + k[:4]]; M = BSpline.design_matrix(u, K, 3).toarray(); P = np.zeros((len(u), n)); [P.__setitem__((slice(None), (i - 3) % n), P[:, (i - 3) % n] + M[:, i]) for i in range(n + 3)]; return P
def W(t1, t2): return np.einsum('ki,ij,kj->k', design(k1, (t1/pi) % 1), cf, design(k2, (t2/pi) % 1))
wo, wn = D['off'], D['on']
def Vbar(t1, t2):
    a, b = t1 % pi, t2 % pi; v = W(a, b); x = 1/np.tan(np.clip(a, 1e-9, pi - 1e-9)); y = 1/np.tan(np.clip(b, 1e-9, pi - 1e-9)); c = y - 2*x - c0; s = np.clip((x - za[0])/S, 0, 1)
    m = (c >= -(wo[0] + (wo[1] - wo[0])*s)) & (c <= wo[2] + (wo[3] - wo[2])*s); q = np.clip(c, -2.5, .85); m &= (x >= xA(np.clip(c, ca.min(), ca.max()))) & (x <= xB(q))
    v = np.where(m, np.maximum(v, V0(x, y) + np.where(x < .6, gapA(np.clip(c, ca.min(), ca.max())), 0)), v)
    for k in (0, 1):
        for l in (0, 1, 2):
            p = a - k*pi; e = b - l*pi - 2*p - e0; m = np.abs(e) <= wn[0] + (wn[1] - wn[0])*np.clip((tb[0] - p)/T, 0, 1); q = np.clip(e, -.5, .44); r = np.clip(e, eb.min(), eb.max())
            m &= (p >= alF(q)) & (p <= tB(r)); v = np.where(m, np.maximum(v, V1(p, e0 + e) + np.where(p > .14, gapB(r), 0)), v)
    return v
def step(t, u, dt):      # exact flow for constant u, returns new angles (mod pi) and weighted growth
    g = 0; o = []
    for j, ww in ((1, w), (2, W2)):
        x, v = np.cos(t[j - 1]), np.sin(t[j - 1]); q = np.sqrt(u); f = j*q*dt; sn = np.where(q > 1e-7, np.sin(f)/np.where(q > 1e-7, q, 1), j*dt); X = np.cos(f)*x + sn*v; Y = -q*q*sn*x + np.cos(f)*v; g = g + ww*.5*np.log(X*X + Y*Y); o.append(np.arctan2(Y, X))
    return o, g
N = 4000; worst = -1; tot = 0; hist = []
for mode in range(4):      # 0 random start and control, 1 bang-bang random, 2 near the candidate with perturbed switching, 3 same with inserted random pieces
    if mode < 2: th = [rng.uniform(0, pi, N), rng.uniform(0, pi, N)]
    else: sc = 10**rng.uniform(-4, -.7, N); th = [acot(za[0] + sc*rng.normal(size=N)), acot(za[1] + sc*rng.normal(size=N))]
    ph = Vbar(*th); st = ph.copy(); left = np.zeros(N); u = np.zeros(N)
    if mode >= 2: u = np.ones(N)
    for it in range(900):
        new = left <= 0
        if mode < 2: u = np.where(new, rng.uniform(0, 1, N) if mode == 0 else rng.integers(0, 2, N), u); left = np.where(new, rng.exponential(.5, N), left)
        else:
            u = np.where(new, 1 - np.round(u), u); base = np.where(u == 0, S, T); left = np.where(new, base*(1 + sc*rng.normal(size=N)), left)
            if mode == 3: r = rng.random(N) < .01; u = np.where(r, rng.uniform(0, 1, N), u); left = np.where(r, rng.exponential(.1, N), left)
        dt = np.minimum(np.maximum(left, 1e-6), .02); th, gr = step(th, u, dt); left = left - dt; p = Vbar(*th); inc = p - ph + gr - B*dt; worst = max(worst, inc.max()); tot += N; hist.append((mode, inc.max())); ph = p
    print('mode', mode, 'steps', tot, 'largest increase of Phi in one step %.2e' % max(q for m, q in hist if m == mode), flush=True)
print('PASS' if worst < 2e-8 else 'FAIL', 'largest increase %.2e (interpolation error of the test itself is about 1e-9)' % worst)
E
cd out; (timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo verify exit $?; tail -2 check_output.txt) & (timeout 118 python3 -I src/independent_test.py 1 > runs/independent_test.log 2>&1; tail -8 runs/independent_test.log) & wait

description:
Tighten the interval Newton step, rerun the checker and an independent trajectory test

timeout:
130000
````

### TOOL RESULT  2026-12-28T07:14:55

````
1 1
verify exit 0
time 53 s
ALL PASS
[1]-  Done                    ( timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo verify exit $?; tail -2 check_output.txt )
B 0.241177732920 S 3.925392816 T 1.982417384 w 0.948883438 S0(a) 1.6e-08 S1(a) -3.5e-11
mode 0 steps 3600000 largest increase of Phi in one step -1.71e-08
mode 1 steps 7200000 largest increase of Phi in one step 8.90e-16
mode 2 steps 10800000 largest increase of Phi in one step 6.12e-09
mode 3 steps 14400000 largest increase of Phi in one step 6.11e-09
PASS largest increase 6.12e-09 (interpolation error of the test itself is about 1e-9)
[2]+  Done                    ( timeout 118 python3 -I src/independent_test.py 1 > runs/independent_test.log 2>&1; tail -8 runs/independent_test.log )
````

### TOOL CALL Bash  2026-12-28T07:15:41

````
command:
cd /WORK/PC-9010950; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
old="P = I(np.zeros_like(m)) + pm(1e-19)\n"; assert old in s
s=s.replace(old,"P = I(np.zeros_like(m), np.full_like(m, 0.04))      # tail sum_{k>=15} t^(2k-30)/(2k+1) <= 1/(31(1-t^2)) < 0.04, |t| < 0.1716\n")
s=s.replace("# nested alternating series, tail factor in [0,1] because x2/(n(n+1)) < 1 there (|x| <= 8)","# nested alternating series. The innermost factor (k = 25) lies in [0,1] because x2 <= 64 < 49*50")
open(p,'w').write(s)
p='out/src/independent_test.py'; s=open(p).read()
i=s.index("from scipy.optimize import minimize_scalar"); j=s.index("def ray(j):")
s=s[:i]+'''def grad(c):      # exact partial derivatives of L1, L2 at the pair (s(c),t(c)), weight from the s equation, residual of the t equation
    s, t = tcell(c); b = L(1, s, t)/(s + t); G = []
    for j in (1, 2):
        F = np.cos(j*t) - .5*j*s*np.sin(j*t); q = np.sign(F)/np.sqrt(F*F - 1); G.append((-.5*j*np.sin(j*t)*q, (-j*np.sin(j*t) - .5*j*j*s*np.cos(j*t))*q))
    w = (G[1][0] - b)/(G[1][0] - G[0][0]); return w, b, w*G[0][1] + (1 - w)*G[1][1] - b
c_ = brentq(lambda c: grad(c)[2], .39, .41, xtol=1e-16, rtol=1e-15); S, T = tcell(c_); w, B, _ = grad(c_); W2 = 1 - w
'''+s[j:]
s=s.replace("gapA = Pchip","NOGAP = 'nogap' in sys.argv      # negative control: drop the matched functions hhat-h, khat-k\ngapA = Pchip").replace("np.where(x < .6, gapA","np.where((x < .6) & (not NOGAP), gapA").replace("np.where(p > .14, gapB","np.where((p > .14) & (not NOGAP), gapB")
s=s.replace("print('PASS' if worst < 2e-8 else 'FAIL', 'largest increase %.2e (interpolation error of the test itself is about 1e-9)' % worst)","print('PASS' if worst < 1e-9 else 'FAIL', 'largest increase %.2e, tolerance 1e-9 for rounding and table interpolation' % worst)")
open(p,'w').write(s)
E
cat > out/src/test_intervals.py <<'E'
"""Tests every enclosure function of verify.py against mpmath with 50 digits, random arguments and extremes."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from verify import *
rng = np.random.default_rng(1); mp.dps = 50; bad = 0
def chk(nm, E, ex):
    global bad; b = sum(not (mp.mpf(float(l)) <= v <= mp.mpf(float(h))) for l, h, v in zip(np.ravel(E.lo), np.ravel(E.hi), ex)); bad += b; print(nm, len(ex), 'points, violations', b, 'largest width %.1e' % np.max(E.hi - E.lo))
M = lambda x: [mp.mpf(float(v)) for v in x]
a = np.r_[rng.uniform(-8, 8, 3000), 0., 8., -8., 1e-300, np.pi, np.pi/2]
chk('sin', sincos(I(a))[0], [mp.sin(v) for v in M(a)]); chk('cos', sincos(I(a))[1], [mp.cos(v) for v in M(a)])
x = np.r_[np.exp(rng.uniform(-300, 300, 3000)), 1., 0.7071, 0.70710678, 1.4142, 1.41421357, np.nextafter(1, 0), np.nextafter(1, 2)]; chk('log', log(I(x)), [mp.log(v) for v in M(x)])
x = np.r_[rng.uniform(-9, 9, 2000), np.exp(rng.uniform(-30, 30, 1000)), 0., 1e10, -1e10]; chk('atan', atan(I(x)), [mp.atan(v) for v in M(x)]); chk('arccot', arccot(I(x)), [mp.pi/2 - mp.atan(v) for v in M(x)])
x, y = rng.normal(size=3000)*10**rng.uniform(-9, 9, 3000), rng.normal(size=3000)*10**rng.uniform(-9, 9, 3000); X, Y = M(x), M(y)
for nm, E, f in (('add', I(x) + I(y), lambda p, q: p + q), ('sub', I(x) - I(y), lambda p, q: p - q), ('mul', I(x)*I(y), lambda p, q: p*q), ('div', I(x)/I(y), lambda p, q: p/q), ('sq', I(x).sq(), lambda p, q: p*p)): chk(nm, E, [f(p, q) for p, q in zip(X, Y)])
# wide intervals: the image of a random inner point must be inside
r = rng.uniform(0, .5, 3000); m = rng.uniform(-7, 7, 3000); t = np.clip(m + r*rng.uniform(-1, 1, 3000), m - r, m + r); J = I(m - r, m + r)
chk('sin wide', sincos(J)[0], [mp.sin(v) for v in M(t)]); chk('cos wide', sincos(J)[1], [mp.cos(v) for v in M(t)]); chk('atan wide', atan(J), [mp.atan(v) for v in M(t)]); chk('sq wide', J.sq(), [v*v for v in M(t)])
for k in ('B', 'w', 'S', 'T', 'hp', 'kp', 'c0', 'e0', 'z1a', 'z2a', 'z1b', 'z2b', 't1a', 't2a', 't1b', 't2b', 'Lgb'):
    q = KIV[k]; E = getattr(C, k); ok = bool(iv.mpf(float(E.lo)).b <= q.a and iv.mpf(float(E.hi)).a >= q.b); bad += not ok
print('constants enclosed', bad == 0)
# spline values and derivatives against an exact de Boor recursion in rational numbers
W = Cert(json.load(open(os.path.join(HERE, 'certificate.json')))); u1, u2 = np.r_[rng.random(60), 0., W.kn1[5]], np.r_[rng.random(60), W.kn2[7], 0.]
def N(K, i, d, u):
    if d == 0: return Fraction(int(K[i] <= u < K[i + 1]))
    return (u - K[i])/(K[i + d] - K[i])*N(K, i, d - 1, u) + (K[i + d + 1] - u)/(K[i + d + 1] - K[i + 1])*N(K, i + 1, d - 1, u)
def dN(K, i, d, u, a): return N(K, i, d, u) if a == 0 else d*(dN(K, i, d - 1, u, a - 1)/(K[i + d] - K[i]) - dN(K, i + 1, d - 1, u, a - 1)/(K[i + d + 1] - K[i + 1]))
K1, K2 = [Fraction(float(v)) for v in W.K1], [Fraction(float(v)) for v in W.K2]; n1, n2 = len(W.kn1), len(W.kn2)
_, _, o = W.ev(u1, u2, DERS); ex = {d: [] for d in DERS}
for p, q in zip(u1, u2):
    p, q = Fraction(float(p)), Fraction(float(q)); j1 = max(i for i in range(n1) if K1[n1 + i] <= p); j2 = max(i for i in range(n2) if K2[n2 + i] <= q)
    for (a, b) in DERS:
        s = sum(dN(K1, n1 + i, 3, p, a)*dN(K2, n2 + j, 3, q, b)*Fraction(float(W.cf[i % n1, j % n2])) for i in range(j1 - 3, j1 + 1) for j in range(j2 - 3, j2 + 1)); ex[a, b].append(mp.mpf(s.numerator)/s.denominator/mp.pi**(a + b))
for d in DERS: chk('W derivative %s' % (d,), o[d], ex[d])
print('PASS' if bad == 0 else 'FAIL'); sys.exit(bad > 0)
E
cd out; (timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo verify exit $?; tail -2 check_output.txt) & (timeout 118 python3 -I src/independent_test.py 1 > runs/independent_test.log 2>&1; tail -6 runs/independent_test.log) & (timeout 118 python3 -I src/independent_test.py 2 nogap > runs/independent_test_nogap.log 2>&1; tail -5 runs/independent_test_nogap.log) & (timeout 115 python3 -I src/test_intervals.py > runs/test_intervals.log 2>&1; tail -26 runs/test_intervals.log) & wait; rm -rf __pycache__

description:
Fix the log tail, add interval tests, rerun all checks in parallel

timeout:
130000
````

### TOOL RESULT  2026-12-28T07:17:14

````
sin 3006 points, violations 0 largest width 1.2e-12
cos 3006 points, violations 0 largest width 1.3e-12
log 3007 points, violations 0 largest width 4.5e-13
atan 3003 points, violations 0 largest width 3.1e-15
arccot 3003 points, violations 0 largest width 5.3e-15
add 3000 points, violations 0 largest width 9.5e-07
sub 3000 points, violations 0 largest width 4.8e-07
mul 3000 points, violations 0 largest width 1.3e+02
div 3000 points, violations 0 largest width 7.7e+02
sq 3000 points, violations 0 largest width 1.0e+03
sin wide 3000 points, violations 0 largest width 1.0e+00
cos wide 3000 points, violations 0 largest width 1.0e+00
atan wide 3000 points, violations 0 largest width 9.2e-01
sq wide 3000 points, violations 0 largest width 1.4e+01
constants enclosed True
W derivative (0, 0) 62 points, violations 0 largest width 6.8e-15
W derivative (1, 0) 62 points, violations 0 largest width 1.2e-14
W derivative (0, 1) 62 points, violations 0 largest width 5.0e-15
W derivative (2, 0) 62 points, violations 0 largest width 1.4e-13
W derivative (1, 1) 62 points, violations 0 largest width 1.0e-13
W derivative (0, 2) 62 points, violations 0 largest width 4.6e-14
PASS
verify exit 0
time 53 s
ALL PASS
[1]   Done                    ( timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo verify exit $?; tail -2 check_output.txt )
[4]+  Done                    ( timeout 115 python3 -I src/test_intervals.py > runs/test_intervals.log 2>&1; tail -26 runs/test_intervals.log )
B 0.241177732920 S 3.925392804 T 1.982417384 w 0.948883443 S0(a) 5.2e-16 S1(a) -5.7e-16
mode 0 steps 3600000 largest increase of Phi in one step -1.71e-08
mode 1 steps 7200000 largest increase of Phi in one step 8.59e-16
mode 2 steps 10800000 largest increase of Phi in one step 6.12e-09
mode 3 steps 14400000 largest increase of Phi in one step 6.11e-09
FAIL largest increase 6.12e-09, tolerance 1e-9 for rounding and table interpolation
[2]-  Done                    ( timeout 118 python3 -I src/independent_test.py 1 > runs/independent_test.log 2>&1; tail -6 runs/independent_test.log )
mode 0 steps 3600000 largest increase of Phi in one step 1.44e-04
mode 1 steps 7200000 largest increase of Phi in one step 1.59e-04
mode 2 steps 10800000 largest increase of Phi in one step 4.39e-05
mode 3 steps 14400000 largest increase of Phi in one step 1.77e-04
FAIL largest increase 1.77e-04, tolerance 1e-9 for rounding and table interpolation
[3]+  Done                    ( timeout 118 python3 -I src/independent_test.py 2 nogap > runs/independent_test_nogap.log 2>&1; tail -5 runs/independent_test_nogap.log )
````

### TOOL CALL Bash  2026-12-28T07:17:21

````
command:
cd /WORK/PC-9010950; sed -i 's/import BSpline, PchipInterpolator/import BSpline, CubicSpline/; s/PchipInterpolator(/CubicSpline(/g' out/src/independent_test.py; cd out
for s in 1 2; do (timeout 118 python3 -I src/independent_test.py $s > runs/independent_test_$s.log 2>&1; tail -5 runs/independent_test_$s.log) & done; (timeout 118 python3 -I src/independent_test.py 2 nogap > runs/independent_test_nogap.log 2>&1; tail -1 runs/independent_test_nogap.log) & wait; rm -f runs/independent_test.log; ls runs

description:
Retest with fourth-order tables on two seeds plus the negative control

timeout:
130000
````

### TOOL CALL Bash  2026-12-28T07:17:23

````
command:
cd /WORK/PC-9010950; T=/TOOLS; for a in 2312.11317 2608.04812 1706.07483 2510.08074 2601.05863 math/0512018; do echo "== $a"; python3 -I $T/read_paper.py $a 2>&1 | head -14 | cut -c1-700; done; python3 -I $T/read_paper.py 2608.04812 --grep "remains open" | head -8 | cut -c1-500; python3 -I $T/read_paper.py math/0512018 --grep "strict" | head -12 | cut -c1-300

description:
Open the sources to be cited
````

### TOOL RESULT  2026-12-28T07:18:54

````
mode 0 steps 3600000 largest increase of Phi in one step -1.71e-08
mode 1 steps 7200000 largest increase of Phi in one step 8.59e-16
mode 2 steps 10800000 largest increase of Phi in one step 9.38e-16
mode 3 steps 14400000 largest increase of Phi in one step 9.20e-16
PASS largest increase 9.38e-16, tolerance 1e-9 for rounding and table interpolation
[1]   Done                    ( timeout 118 python3 -I src/independent_test.py $s > runs/independent_test_$s.log 2>&1; tail -5 runs/independent_test_$s.log )
FAIL largest increase 1.77e-04, tolerance 1e-9 for rounding and table interpolation
mode 0 steps 3600000 largest increase of Phi in one step -6.45e-09
mode 1 steps 7200000 largest increase of Phi in one step 7.72e-16
mode 2 steps 10800000 largest increase of Phi in one step 9.60e-16
mode 3 steps 14400000 largest increase of Phi in one step 9.06e-16
PASS largest increase 9.60e-16, tolerance 1e-9 for rounding and table interpolation
[2]-  Done                    ( timeout 118 python3 -I src/independent_test.py $s > runs/independent_test_$s.log 2>&1; tail -5 runs/independent_test_$s.log )
[3]+  Done                    ( timeout 118 python3 -I src/independent_test.py 2 nogap > runs/independent_test_nogap.log 2>&1; tail -1 runs/independent_test_nogap.log )
independent_test_1.log
independent_test_2.log
independent_test_nogap.log
test_intervals.log
````

### TOOL RESULT  2026-12-28T07:18:55

````
== 2312.11317
cache file: /PAPERS/2312.11317.txt (1634 lines)
# Lyapunov Exponents of Linear Switched Systems

arXiv:2312.11317 (fetched 2026-12-26)

## Abstract

We explicitly compute the maximal Lyapunov exponent for a switched system on $\mathrm{SL}_2(\mathbb R)$. This computation is reduced to the characterization of optimal trajectories for an optimal control problem on the Lie group.

Full text source: arxiv html

section headings:
   11: # Lyapunov Exponents of Linear Switched Systems
   18: ###### Abstract
== 2608.04812
cache file: /PAPERS/2608.04812.txt (1428 lines)
# Motional refocusing for trap-off Rydberg gates

arXiv:2608.04812 (fetched 2026-12-27)

## Abstract

Rydberg entangling gates in optical-tweezer arrays are commonly executed with the trapping light switched off, so every gate contains a release--and--recapture cycle that heats the atomic motion and can ultimately limit circuit depth. We develop a motional refocusing protocol that exactly removes this heating in the harmonic approximation using only programmable intensity switching of the trapping light. The protocol closes the release--and--recapture cycle for every matched harmonic mode, returning arbitrary motional populations and coherences exactly up to ordinary evolution under the static trap. We derive the recovery sequence in closed form for arbitrary catch depth and prove that, with

Full text source: pdf text (formulas may be garbled)

section headings:
== 1706.07483
cache file: /PAPERS/1706.07483.txt (723 lines)
# An Exponential Bound in the Quest for Absolute Zero

arXiv:1706.07483 (fetched 2026-12-27)

## Abstract

In most studies for the quantification of the third thermodynamic law, the minimum temperature which can be achieved with a long but finite-time process scales as a negative power of the process duration. In this article, we use our recent complete solution for the optimal control problem of the quantum parametric oscillator to show that the minimum temperature which can be obtained in this system scales exponentially with the available time. The present work is expected to motivate further research in the active quest for absolute zero.

Full text source: arxiv html

section headings:
   11: # An Exponential Bound in the Quest for Absolute Zero
   22: ###### Abstract
== 2510.08074
cache file: /PAPERS/2510.08074.txt (587 lines)
# Stability with respect to periodic switching laws does not imply global stability under arbitrary switching

arXiv:2510.08074 (fetched 2026-12-28)

## Abstract

R. Shorten, F. Wirth, O. Mason, K. Wulff and C. King have asked whether a linear switched system is guaranteed to be globally uniformly stable under arbitrary switching if it is known that every trajectory induced by a periodic switching law converges exponentially to the origin. Positive answers to this question have previously been announced for linear switched systems of order two and three. We answer this question negatively in all higher orders by constructing a fourth-order linear switched system with four switching states which is not uniformly exponentially stable but which has the property that every trajectory defined by a periodic switching law converges exponentially to the origi

Full text source: arxiv html

section headings:
   11: # Stability with respect to periodic switching laws does not imply global stability under arbitrary switching
   15: ###### Abstract.
== 2601.05863
cache file: /PAPERS/2601.05863.txt (1306 lines)
# A Poincar\'e-Bendixson theorem for Bebutov shifts and applications to switched systems

arXiv:2601.05863 (fetched 2026-12-28)

## Abstract

We prove a version of the Poincaré-Bendixson theorem for certain classes of curves on the 2-sphere which are not required to be the trajectories of an underlying flow or semiflow on the sphere itself. Using this result we extend the Poincaré-Bendixson theorem to the context of continuous semi
[... 2152 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:21:09

````
command:
cd /WORK/PC-9010950; cat >> notes.md <<'E'
## 07:25 out/verify.py final (53 s, ALL PASS), out/certificate.json = good/w6. independent_test.py: 14.4M steps, max increase 1e-15 (cubic tables). test_intervals PASS. log tail in _logpt fixed.
 Prior search repeated: nothing. TODO: proof.md, README, summary.json, sources, log, src copies, checklist.
E
python3 -I -c "
import json;d=json.load(open('out/certificate.json'));print(d['off'],d['on'],len(d['knots1']),len(d['knots2']),d['coef_bits'])"
cat > out/proof.md <<'E'
# One release and one rotation per cycle is asymptotically optimal

## 1. Question and result

Modes $j=1,2$, coordinates $(x_j,\dot x_j/j)$, one measurable control $0\le u(t)\le1$ for both modes,
$$\dot M_j=j\begin{pmatrix}0&1\\-u&0\end{pmatrix}M_j,\qquad M_j(0)=I .$$
$T(R)$ is the infimum of the durations $\tau$ for which some control gives $M_j(\tau)M_j(\tau)^\top=\mathrm{diag}(R^2,R^{-2})$ for both $j$. For $s,t>0$ let $L_j(s,t)=\mathrm{arcosh}\max\{1,|\cos jt-\frac12 js\sin jt|\}$ and $B=\sup_{s,t>0}\min\{L_1,L_2\}/(s+t)$.

**Theorem.** $\lim_{R\to\infty}\log R/T(R)=B$. More precisely there is a constant $K$ such that for all $R\ge1$
$$\frac{\log R-0.585}{B}\ \le\ T(R)\ \le\ \frac{\log R}{B}+K .$$
The supremum $B$ is attained at a pair $(S,T)$ with $3.92539280386<S<3.92539280387$, $1.98241738417<T<1.98241738418$, and $0.24117773292012<B<0.24117773292013$.

So the answer to the question is yes. The lower bound for $T(R)$ holds for all measurable controls. No assumption on the number of switchings, on their spacing, or on the absence of singular arcs is made.

**Method.** The upper bound for the rate comes from one bounded function $\bar V$ on the torus of pairs of directions. Along every trajectory, a weighted sum of the two logarithmic growths plus $\bar V$ increases at rate at most $B$. The function is explicit. Near the optimal cycle it is given by closed formulas that are exact on the cycle. Elsewhere it is a cubic spline with rational coefficients (file `certificate.json`). The inequalities are checked in outward rounded interval arithmetic by `verify.py`. Sections 2 to 9 prove everything else.

**What rests on the computer.** The strict numerical inequalities listed in Lemmas 2 and 4 to 9, and the rank in Lemma 11. In the printout of `verify.py` they carry the labels L1 to L8 or the names quoted below.

## 2. Growth on the torus of directions

Let $X_j=(x_j,v_j)\ne0$ solve $\dot X_j=j(v_j,-ux_j)$. Write $x_j=r_j\cos\theta_j$, $v_j=r_j\sin\theta_j$. Then
$$\dot\theta_j=-j(\sin^2\theta_j+u\cos^2\theta_j),\qquad (\log r_j)^{\cdot}=j(1-u)\sin\theta_j\cos\theta_j. \tag{2.1}$$
Only $\theta_j$ mod $\pi$ matters, so the state is a point of $\mathbb T=(\mathbb R/\pi\mathbb Z)^2$. Fix a weight $w\in(0,1)$, $w_1=w$, $w_2=1-w$, and put $G=w_1\log r_1+w_2\log r_2$. Everything in (2.1) is affine in $u$. Call $u=0$ *off* and $u=1$ *on*.

For a $C^1$ function $F$ near a point of $\mathbb T$ and a number $B$ define the two residuals
$$H_0[F]=\big(\dot G+\dot F\big)_{u=0}-B,\qquad H_1[F]=\big(\dot G+\dot F\big)_{u=1}-B,$$
that is
$$H_0[F]=w_1\sin\theta_1\cos\theta_1+2w_2\sin\theta_2\cos\theta_2-\sin^2\theta_1\,\partial_1F-2\sin^2\theta_2\,\partial_2F-B,\qquad H_1[F]=-\partial_1F-2\partial_2F-B .$$
For a general $u$ the derivative of $G+F-Bt$ along a trajectory is $(1-u)H_0[F]+uH_1[F]$. If both residuals are $\le0$ it is $\le0$ for every admissible $u$.

**Coordinates.** Let $z_j=\cot\theta_j$. On an off arc $\dot z_j=j$ and $v_j$ is constant. On an on arc $\dot\theta_j=-j$, $\dot z_j=j(1+z_j^2)$ and $r_j$ is constant. Hence
$$c=z_2-2z_1\ \text{is constant on off arcs},\qquad e=\theta_2-2\theta_1\ \text{is constant on on arcs}.$$
Also $\dot z_1=1+uz_1^2\ge1$ for all $u$, and $\dot\theta_1<0$ whenever $\sin\theta_1\neq0$. Let $\Lambda(\theta)=w_1\log|\sin\theta_1|+w_2\log|\sin\theta_2|$. On an off arc $\dot G=-\dot\Lambda$, because $v_j=r_j\sin\theta_j$ is constant.

**Lemma 1 (two exact families).** Let $h$ and $k$ be $C^1$ functions of one variable.

(a) $F=Bz_1+h(c)+\Lambda$ satisfies $H_0[F]=0$ and $H_1[F]=S_0(z;h'(c))$, where
$$S_0(z;\eta)=Bz_1^2-w_1z_1-2w_2z_2+2\eta(z_2^2-z_1^2).$$
(b) $F=-B\theta_1+k(e)$ satisfies $H_1[F]=0$ and $H_0[F]=S_1(\theta;k'(e))$, where
$$S_1(\theta;\kappa)=w_1\sin\theta_1\cos\theta_1+2w_2\sin\theta_2\cos\theta_2-B\cos^2\theta_1+2\kappa(\sin^2\theta_1-\sin^2\theta_2).$$

*Proof.* (a) Off: $\dot G+\dot F=-\dot\Lambda+B+\dot\Lambda=B$. On: $\dot G=0$, $\dot z_1=1+z_1^2$, $\dot c=2(1+z_2^2)-2(1+z_1^2)$ and $\dot\Lambda=-w_1z_1-2w_2z_2$. The sum minus $B$ is $S_0$. (b) On: $\dot G=0$, $\dot F=B$. Off: $\dot\theta_1=-\sin^2\theta_1$, $\dot e=2\sin^2\theta_1-2\sin^2\theta_2$, so $\dot G+\dot F-B$ equals $w_1\sin\theta_1\cos\theta_1+2w_2\sin\theta_2\cos\theta_2+B\sin^2\theta_1-B+2k'(\sin^2\theta_1-\sin^2\theta_2)$, which is $S_1$. $\square$

## 3. The candidate cycle

For $c_*\in[0.39,0.41]$ put $y=\sqrt{1-c_*^2}$, $T=\arccos(-c_*)$, $d=\frac{2c_*^2+1}{4c_*-1}$, $S=2(d-c_*)/y$, $\mu=\sqrt{d^2-1}$, $B_*=\mathrm{arcosh}(d)/(S+T)$. The half traces of the two cycle matrices $C_j=\mathrm{Rot}(jT)\begin{pmatrix}1&jS\\0&1\end{pmatrix}$, with $\mathrm{Rot}(\phi)=\begin{pmatrix}\cos\phi&\sin\phi\\-\sin\phi&\cos\phi\end{pmatrix}$, are
$$\cos T-\tfrac S2\sin T=-c_*-(d-c_*)=-d,\qquad \cos2T-S\sin2T=2c_*^2-1+4c_*(d-c_*)=d,$$
the last equality being the definition of $d$. So $L_1=L_2=\mathrm{arcosh}\,d=B_*(S+T)$. Differentiating the half traces gives at $(S,T)$
$$\partial_sL_1=\frac{y}{2\mu},\quad \partial_sL_2=\frac{2c_*y}{\mu},\quad \partial_tL_1=\frac{y-Sc_*/2}{\mu},\quad \partial_tL_2=\frac{4c_*y-2S(2c_*^2-1)}{\mu}.$$
Choose $w=(\partial_sL_2-B_*)/(\partial_sL_2-\partial_sL_1)$, so $w\,\partial_sL_1+(1-w)\partial_sL_2=B_*$, and let $\Gamma(c_*)=w\,\partial_tL_1+(1-w)\partial_tL_2-B_*$.

**Lemma 2 (computer).** $\Gamma$ changes sign on an interval of length below $10^{-35}$ inside $[0.39,0.41]$. With a root $c_*$ in it, the bounds for $S,T,B_*$ of the theorem hold and $0.94888344274<w<0.94888344275$. (Claim 1. $\Gamma$ is continuous there because $4c_*>1$ and $d>1$.)

Fix this root. From here on $B$ in the residuals means $B_*$. Section 9 shows $B_*=B$. We have
$$w\,\partial_sL_1+w_2\,\partial_sL_2=B_*,\qquad w\,\partial_tL_1+w_2\,\partial_tL_2=B_* .\tag{3.1}$$

**The closed orbit.** Let $X_j^a$ be an eigenvector of $C_j$ for the eigenvalue $\lambda_j$ of larger modulus, $\lambda_1=-(d+\mu)$, $\lambda_2=d+\mu$. The second row of $C_jX=\lambda_jX$ gives $z_j^a=\cot jT-jS-\lambda_j/\sin jT$. Off for time $S$ leads to $z^b=z^a+(S,2S)$, so
$$z_1^b=\frac{d+\mu-c_*}{y},\qquad z_2^b=\frac{d+\mu+1-2c_*^2}{2c_*y}.$$
Put $\theta_j^b=\mathrm{arccot}\,z_j^b\in(0,\pi)$ and $\theta_j^a=\theta_j^b-jT$. On for time $T$ leads from $b$ back to $a$ on $\mathbb T$. Let $c_0$ be the value of $c$ on the off arc and $e_0=\theta_2^b-2\theta_1^b$ the value of $e$ on the on arc.

**Lemma 3 (identities on the orbit).** There are unique numbers $\eta_0,\kappa_0$ with
$$S_0(z^a;\eta_0)=S_0(z^b;\eta_0)=0,\qquad S_1(\theta^a;\kappa_0)=S_1(\theta^b;\kappa_0)=0,$$
and $\Lambda(\theta^a)-\Lambda(\theta^b)=B_*(S+T)$.

*Proof.* Let $P_j^a$ be the left eigenvector (a row), $P_j^aC_j=\lambda_jP_j^a$, $P_j^aX_j^a=1$. Since $\partial\lambda_j=P_j^a(\partial C_j)X_j^a$ and $L_j=\log|\lambda_j|$, and with $E=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $\partial_sC_j=C_j\,jE$, $\partial_tC_j=jJC_j$, we get
$$\partial_sL_j=j\,P_j^aEX_j^a,\qquad\partial_tL_j=j\,P_j^aJX_j^a .$$
Let $X^b_j=\Sigma_jX^a_j$, $P^b_j=P^a_j\Sigma_j^{-1}$ with $\Sigma_j=\begin{pmatrix}1&jS\\0&1\end{pmatrix}$. As $\Sigma_j$ commutes with $E$, $P^b_jEX^b_j=P^a_jEX^a_j$. From $P^a_j\mathrm{Rot}(jT)\Sigma_j=\lambda_jP^a_j$ we have $P_j^b=\lambda_j^{-1}P_j^a\mathrm{Rot}(jT)$, and from $\mathrm{Rot}(jT)X^b_j=\lambda_jX^a_j$ and the fact that $J$ commutes with rotations, $P^b_jJX^b_j=P^a_jJX^a_j$. Hence by (3.1), at both points $a$ and $b$,
$$\sum_jw_jj\,P_jEX_j=B_*,\qquad\sum_jw_jj\,P_jJX_j=B_*.\tag{3.2}$$
Write $P_j=(p_j,q_j)$ and scale $X_j=(z_j,1)$ (allowed, the pairings are invariant under $X\to\alpha X$, $P\to P/\alpha$). Then $p_jz_j+q_j=1$, $P_jEX_j=p_j$ and $P_jJX_j=p_j-q_jz_j=p_j(1+z_j^2)-z_j$. The number $p_j$ in this scaling is the same at $a$ and $b$. Put $\eta_0=w_2p_2$. The first relation gives $w_1p_1=B_*-2\eta_0$, and the second becomes $(B_*-2\eta_0)(1+z_1^2)+2\eta_0(1+z_2^2)-w_1z_1-2w_2z_2=B_*$, which is $S_0(z;\eta_0)=0$.

Now scale $X_j=(\cos\theta_j,\sin\theta_j)$ and write $P_j=X_j^\top+\rho_jX_j^{\perp\top}$ with $X_j^\perp=(-\sin\theta_j,\cos\theta_j)$. As $JX_j=-X_j^\perp$, $P_jJX_j=-\rho_j$, the same at $a$ and $b$. Also $P_jEX_j=\sin\theta_j\cos\theta_j-\rho_j\sin^2\theta_j$. Put $\kappa_0=w_2\rho_2$. The second relation in (3.2) gives $w_1\rho_1=-B_*-2\kappa_0$, and the first becomes $w_1\sin\theta_1\cos\theta_1+2w_2\sin\theta_2\cos\theta_2+(B_*+2\kappa_0)\sin^2\theta_1-2\kappa_0\sin^2\theta_2=B_*$, which is $S_1(\theta;\kappa_0)=0$.

Uniqueness holds because $z_1^b<z_2^b$, both positive, so the coefficients of $\eta$ and $\kappa$ at $b$ do not vanish. Finally $v_j$ is constant on the off arc and $r_j$ on the on arc, so over one cycle $\log|\lambda_j|=\log|\sin\theta^a_j/\sin\theta_j^b|$. The weighted sum is $B_*(S+T)$. $\square$

The checker computes $\eta_0,\kappa_0$ from the equations at $b$. Their values are near $0.00957116$ and $-0.08880104$. It also confirms that the residuals at $a$ and the closure defect are enclosed by intervals of length below $10^{-27}$ that contain $0$.

## 4. The two linear potentials and the two switching curves

Define, with $\Lambda_b=\Lambda(\theta^b)$,
$$V_0=B(z_1-z_1^b)+\eta_0(c-c_0)+\Lambda-\Lambda_b,\qquad V_1=-B(\theta_1-\theta_1^b)+\kappa_0(e-e_0).$$
$V_0$ is a function on $(0,\pi)^2$. $V_1$ is a function of the lifted angles. By Lemma 1, $H_0[V_0]=0$, $H_1[V_0]=S_0(z;\eta_0)$, $H_1[V_1]=0$, $H_0[V_1]=S_1(\theta;\kappa_0)$. Also $V_0(b)=V_1(b)=0$, and by Lemma 3
$$V_0(a)=-BS+B(S+T)=BT=V_1(a).\tag{4.1}$$

Constants of the tube: $\ell_0=0.6$ (a value of $z_1$), $\ell_1=0.14$ and $\beta=0.34$ (values of $\theta_1$), and $\varrho=0.1$, each meaning the double nearest to it. *Strip a* is $|\theta_1-\theta_1^a|\le\varrho$ (lifted angle), *strip b* is $\ell_1\le\theta_1\le\beta$. Let $E_A=[-0.55,0.45]$ and $C_B=[-2.5,3]$.

**Lemma 4 (curve $\Gamma_a$, computer: L1, L2).** (i) For $e-e_0\in E_A$ and $\theta_1$ in strip a, $\partial_{\theta_1}S_1(\theta_1,e+2\theta_1;\kappa_0)<0$, and $S_1$ is positive at the lower and negative at the upper end of the strip. So $S_1(\cdot,e;\kappa_0)$ has exactly one zero $\alpha(e)$ in the strip, $\alpha$ is $C^1$, $S_1>0$ below and $S_1<0$ above it. (ii) For $|e-e_0|\le0.4$ and $\theta_1$ between the upper end of strip a and $\ell_1$, $S_1(\theta;\kappa_0)<0$.

Let $\Gamma_a=\{(\alpha(e),e):e-e_0\in E_A\}$. By Lemma 3 it contains $a$, at $e=e_0$.

**Lemma 5 (curve $\Gamma_b$, computer: L3).** $B+6\eta_0>0$. For $c-c_0\in C_B$ the function $z_1\mapsto S_0(z_1,c+2z_1;\eta_0)$ is a parabola with leading coefficient $B+6\eta_0$, negative at $z_1=\ell_0$ and at $\cot\beta$ and positive at $\cot\ell_1$. So it has exactly one zero $\zeta(c)>\ell_0$, it is $\le0$ on $[\ell_0,\zeta(c)]$ and positive beyond, and the zero lies in strip b.

(The leading coefficient is $B+2\eta_0(4-1)$.) Let $\Gamma_b=\{z_1=\zeta(c):c-c_0\in C_B\}$. It contains $b$, at $c=c_0$.

## 5. Matching across the switching curves

$V_0$ and $V_1$ agree at $a$ and $b$ but not along $\Gamma_a$ and $\Gamma_b$. With $V_1$ before and $V_0$ after a common switching line through $a$, the signs $S_1\le0$ before and $S_0\le0$ after hold only on one side of $a$. We therefore correct $V_0$ just after $\Gamma_a$ and $V_1$ just after $\Gamma_b$ by functions of one variable.

**Lemma 6 (computer: L4, L5, L6, L7).**
(i) On $\Gamma_a$: $z_2^2>z_1^2$, $c$ is strictly decreasing in $e$, and $S_0(z;\eta_0)$ has the sign of $e-e_0$.
(ii) On $\Gamma_b$: $\sin^2\theta_1>\sin^2\theta_2$, $e$ is strictly decreasing in $c$, and $S_1(\theta;\kappa_0)$ has the sign of $c-c_0$.
(iii) At a point of $\Gamma_a$ put $\hat\eta=-S_0(z;0)/(2(z_2^2-z_1^2))$. Then $B+6\hat\eta>0$, $z_1<\ell_0$, and $S_0(\ell_0,c+2\ell_0;\hat\eta)<0$ with the $c$ of this point.
(iv) At a point of $\Gamma_b$ put $\hat\kappa=-S_1(\theta;0)/(2(\sin^2\theta_1-\sin^2\theta_2))$. Then $\partial_{\theta_1}S_1(\theta_1,e+2\theta_1;\hat\kappa)>0$ for $\theta_1$ between $\ell_1$ and the point, with the $e$ of this point.

In (i) and (ii) the sign at the centre cannot be tested by enclosures, because the function vanishes there. The checker proves that the derivative along the curve is positive for $|e-e_0|\le0.2$ (respectively $|c-c_0|\le1$), which with the exact zero of Lemma 3 gives the sign there, and tests the sign directly on the rest.

By (i) $\Gamma_a$ is also a graph over $c$. Let $\gamma_0(c)$ be the value of $V_1-V_0$ at the point of $\Gamma_a$ with this $c$ (with $V_0$ evaluated at the angles mod $\pi$ in $(0,\pi)$). Likewise by (ii) let $\gamma_1(e)$ be the value of $V_0-V_1$ at the point of $\Gamma_b$ with this $e$. Put
$$\hat V_0=V_0+\gamma_0(c),\qquad\hat V_1=V_1+\gamma_1(e).$$

**Lemma 7.** (i) $\gamma_0$ is $C^1$ and $\eta_0+\gamma_0'(c)=\hat\eta$ at the point of $\Gamma_a$ with this $c$. (ii) $\gamma_1$ is $C^1$ and $\kappa_0+\gamma_1'(e)=\hat\kappa$ at the point of $\Gamma_b$ with this $e$. (iii) $\gamma_0(c_0)=0$ and $\gamma_0$ is increasing in $|c-c_0|$ on each side. $\gamma_1(e_0)=0$ and $\gamma_1$ is increasing in $|e-e_0|$ on each side. In particular $\gamma_0,\gamma_1\ge0$. (iv) $\hat V_0=V_1$ on $\Gamma_a$ and $\hat V_1=V_0$ on $\Gamma_b$.

*Proof.* (iv) is the definition. (i) At a point $x\in\Gamma_a$ we have $H_1[V_1]=0$ and $H_0[V_1]=S_1(x;\kappa_0)=0$. Let $F=V_0+(\hat\eta-\eta_0)(c-c(x))$. By Lemma 1, $H_0[F]=0$, and $H_1[F]=S_0(x;\hat\eta)=0$ at $x$ by the choice of $\hat\eta$. The residuals $H_0,H_1$ determine the gradient of a function when the velocities of the two flows are independent. In the coordinates $z$ these are $(1,2)$ and $(1+z_1^2,2(1+z_2^2))$ with determinant $2(z_2^2-z_1^2)\neq0$. So $\nabla V_1=\nabla F$ at $x$, that is $\nabla(V_1-V_0)=(\hat\eta-\eta_0)\nabla c$. Taking the derivative of $\gamma_0(c)=V_1-V_0$ along $\Gamma_a$ and dividing by the derivative of $c$, which is not zero, gives $\gamma_0'=\hat\eta-\eta_0$. (ii) is the same with the roles exchanged. The determinant is again nonzero because $\sin^2\theta_1\ne\sin^2\theta_2$ means $z_1^2\neq z_2^2$, and $\nabla(V_0-V_1)=(\hat\kappa-\kappa_0)\nabla e$.
(iii) $\gamma_0(c_0)=0$ and $\gamma_1(e_0)=0$ by (4.1) and $V_0(b)=V_1(b)$. Since $S_0(z;\eta_0)=S_0(z;\hat\eta)+2(\eta_0-\hat\eta)(z_2^2-z_1^2)$, on $\Gamma_a$
$$\gamma_0'=\hat\eta-\eta_0=-\frac{S_0(z;\eta_0)}{2(z_2^2-z_1^2)},$$
which has the sign of $-(e-e_0)$, that is of $c-c_0$. On $\Gamma_b$, $\gamma_1'=-S_1(\theta;\kappa_0)/(2(\sin^2\theta_1-\sin^2\theta_2))$ has the sign of $-(c-c_0)$, that is of $e-e_0$. $\square$

**The tube.** Let $\mathrm{cl}(x)=\min(1,\max(0,x))$, $\sigma_0=\mathrm{cl}((z_1-z_1^a)/S)$, $\sigma_1=\mathrm{cl}((\theta_1^b-\theta_1)/T)$. With the numbers `off` $=(o_1,o_2,o_3,o_4)$ and `on` $=(n_1,n_2)$ of the certificate, the *off range* at $z_1$ is $-(o_1+(o_2-o_1)\sigma_0)\le c-c_0\le o_3+(o_4-o_3)\sigma_0$ and the *on range* at $\theta_1$ is $|e-e_0|\le n_1+(n_2-n_1)\sigma_1$. Both widen monotonically along the arcs ($o_1\le o_2$, $o_3\le o_4$, $n_1\le n_2$). They lie inside the ranges where Lemmas 4 to 7 apply (computer: `slab ranges`). The four closed pieces and their potentials are

| piece | set | potential $V_{(i)}$ |
|---|---|---|
| $P_1$ | $e$ in the on range, $\alpha(e)\le\theta_1\le\ell_1$ | $V_1$ |
| $P_2$ | $c$ in the off range, $z_1$ from $\Gamma_a$ to $\ell_0$ | $\hat V_0$ |
| $P_3$ | $c$ in the off range, $\ell_0\le z_1\le\zeta(c)$ | $V_0$ |
| $P_4$ | $e$ in the on range, $\theta_1$ from $\ell_1$ to $\Gamma_b$ | $\hat V_1$ |

They are closed subsets of $\mathbb T$. The lift used in $P_1,P_4$ is unique, because $\theta_1$ runs over an interval shorter than $\pi$ there, and so does $e$.

**Corollary.** $H_0[V_{(i)}]\le0$ and $H_1[V_{(i)}]\le0$ on $P_i$ for $i=1,\dots,4$.

*Proof.* One of the residuals is $0$ by Lemma 1. $P_1$: $S_1(\cdot;\kappa_0)\le0$ by Lemma 4. $P_3$: $S_0(\cdot;\eta_0)\le0$ by Lemma 5. $P_2$: for fixed $c$ the function $z_1\mapsto S_0(z_1,c+2z_1;\hat\eta)$ is a parabola with positive leading coefficient $B+6\hat\eta$. It is $0$ on $\Gamma_a$ by the choice of $\hat\eta$ and negative at $\ell_0$. By convexity it is $\le0$ between. By Lemma 7 (i) this function is $H_1[\hat V_0]$. $P_4$: for fixed $e$, $S_1(\cdot;\hat\kappa)=H_0[\hat V_1]$ is $0$ on $\Gamma_b$ and increasing in $\theta_1$ up to $\Gamma_b$. So it is $\le0$ below. $\square$

## 6. The zones where both descriptions meet

Let *zone a* be the set of points with $e$ in the on range, $c$ in the off range and $a_-\le\theta_1\le a_+$, where $a_+$ is an upper bound of $\alpha$ over the on range and $a_-$ is a lower bound of $\theta_1$ on the part of $\Gamma_a$ with $c$ in the off range. Let *zone b* be the set of points with $e$ in the on range, $c$ in the off range and $b_-\le\theta_1\le b_+$, where $b_+$ is an upper bound of $\theta_1$ on the part of $\Gamma_b$ with $c$ in the off range and $b_-$ a lower bound of $\theta_1$ on the part of $\Gamma_b$ with $e$ in the on range.

**Computer (L8).** The zones lie inside the strips. On $\Gamma_a$ the function $S_1(\cdot;\kappa_0)$ has a positive derivative along the off flow. On $\Gamma_b$ the function $S_0(\cdot;\eta_0)$ has a positive derivative along the on flow. For $\theta_1\in[a_-,a_+]$ and $c$ in the off range, $|z_2|>|z_1|$. For $\theta_1\in[b_-,b_+]$ and $e$ in the on range, $0<\theta_2<\theta_1$.

**Lemma 8a.** Let $Q$ be a point of strip a (respectively strip b) with $e$ in the on range and $c$ in the off range. Then $Q\in P_1\cup P_2$ (respectively $Q\in P_3\cup P_4$).

*Proof.* Strip a. If $\theta_1(Q)>a_+$ then $\theta_1(Q)>\alpha(e_Q)$ and $Q\in P_1$. If $\theta_1(Q)<a_-$ then $Q$ lies after $\Gamma_a$ on its off line and $Q\in P_2$ (strip a lies in $z_1<\ell_0$). Let $Q$ be in zone a. If $S_1(Q;\kappa_0)\le0$ then $\theta_1(Q)\ge\alpha(e_Q)$ by Lemma 4 and $Q\in P_1$. Let $S_1(Q;\kappa_0)>0$ and suppose $Q\notin P_2$. Then $Q$ lies strictly before the point $x$ of $\Gamma_a$ on the off line $c=c_Q$. On the segment from $Q$ to $x$ we have $\theta_1\in[a_-,a_+]$ and $c$ in the off range, so $\sin^2\theta_1>\sin^2\theta_2$, and $e$ increases since $\dot e=2(\sin^2\theta_1-\sin^2\theta_2)$. Both end values of $e-e_0$ are in $E_A$, so all are. By Lemma 4 the zeros of $S_1$ on the segment are points of $\Gamma_a$ with $c=c_Q$, and by Lemma 6 (i) there is only $x$. So $S_1>0$ on the segment before $x$. But $S_1(x)=0$ with positive derivative along the flow makes $S_1<0$ just before $x$. Contradiction.

Strip b. If $\theta_1(Q)>b_+$ then $z_1(Q)<\zeta(c_Q)$ and $Q\in P_3$ (strip b lies in $z_1>\ell_0$). If $\theta_1(Q)<b_-$ then $Q\in P_4$. Let $Q$ be in zone b. If $S_0(Q;\eta_0)\le0$ then $z_1(Q)\le\zeta(c_Q)$ by Lemma 5 and $Q\in P_3$. Let $S_0(Q;\eta_0)>0$ and suppose $Q\notin P_4$. Then on the on line $e=e_Q$ the point $Q$ lies strictly before the point $x$ of $\Gamma_b$. On the segment $\theta_1\in[b_-,b_+]$, so $0<\theta_2<\theta_1$, $z_2>z_1>0$, and $c$ increases since $\dot c=2(z_2^2-z_1^2)$. Both end values of $c-c_0$ are in $C_B$, so all are. The zeros of $S_0$ on the segment are points of $\Gamma_b$ with $e=e_Q$, hence only $x$ by Lemma 6 (ii). So $S_0>0$ before $x$, which contradicts $S_0(x)=0$ with positive derivative. $\square$

## 7. The spline and the covering of the torus

The certificate contains a periodic bicubic spline $W$ on $\mathbb T$: knots $k/4096$ in the variables $u_j=\theta_j/\pi$ and B-spline coefficients that are integers divided by $2^{36}$. All data are exact dyadic numbers. $W$ is $C^2$.

Call a boundary point of a piece *shared* if it lies on $z_1=\ell_0$ (between $P_2$ and $P_3$), on $\theta_1=\ell_1$ (between $P_4$ and $P_1$), or on $\Gamma_a$ or $\Gamma_b$ with $e$ in the interior of the on range and $c$ in the interior of the off range. The other boundary points are the lateral edges and the remaining parts of $\Gamma_a$, $\Gamma_b$.

**Lemma 8 (computer, Claim 3).** $V_{(i)}<W$ at every boundary point of $P_i$ that is not shared.

*How it is checked.* Each edge is cut into 60000 parameter boxes, each curve into 40000. On the lateral edges of $P_2$ the function $\gamma_0(c)$ is bounded by its value at a table point of $\Gamma_a$ with $c$ farther from $c_0$. This is an upper bound by Lemma 7 (iii). The same is done for $\gamma_1$ on $P_4$. On $\Gamma_a$ both $V_1$ and $\hat V_0$ equal $V_1$, on $\Gamma_b$ both $V_0$ and $\hat V_1$ equal $V_0$. The end points of the computed curves are outside both ranges, so by monotonicity no part of an edge is missed.

**Lemma 9 (computer, Claim 4).** $\mathbb T$ is covered by finitely many closed rectangles, each of one of two types.
Type 1: $H_0[W]<0$ and $H_1[W]<0$ on the rectangle.
Type 2: every point $Q$ of the rectangle lies in some piece $P_i$ with $V_{(i)}(Q)>W(Q)$.

*How it is checked.* Type 1 uses the second order Taylor bound at the centre $m$ of a rectangle with half widths $r_1,r_2$,
$$H\le H(m)+|\partial_1H(m)|r_1+|\partial_2H(m)|r_2+\tfrac12(K_{11}r_1^2+2K_{12}r_1r_2+K_{22}r_2^2).$$
A rectangle never crosses a knot line, so $W$ is a polynomial on it. With $W_{ab}$ the supremum of $|\partial_1^a\partial_2^bW|$ on the knot rectangle, direct differentiation gives for $H_1$ the constants $K_{11}=W_{30}+2W_{21}$, $K_{12}=W_{21}+2W_{12}$, $K_{22}=W_{12}+2W_{03}$ and for $H_0$
$$K_{11}=2w_1+2W_{10}+2W_{20}+W_{30}+2W_{21},\quad K_{12}=3W_{11}+W_{21}+2W_{12},\quad K_{22}=4w_2+W_{12}+4W_{01}+4W_{02}+2W_{03}.$$
The numbers $W_{ab}$ are bounded by the largest active coefficient of the differentiated spline, since B-splines are nonnegative with sum 1.
Type 2 is accepted in four cases. (1) $c$ in the off range, $\theta_1$ (mod $\pi$) between $b_+$ and $a_-$, and $V_0>W$. Then the rectangle is in $P_2\cup P_3$, and $\hat V_0\ge V_0$. (2) $e$ in the on range, $\theta_1$ between $a_+$ and $b_-$ (lifted), and $V_1>W$. Then it is in $P_4\cup P_1$, and $\hat V_1\ge V_1$. (3), (4) the rectangle is in strip a or strip b, $e$ is in the on range, $c$ in the off range, and both $V_0>W$ and $V_1>W$. Then Lemma 8a applies. The inequalities $V_j>W$ use the mean value theorem with the gradient enclosed on the whole rectangle. Rectangles that are not accepted are divided into four. After five divisions none is left (476708 rectangles examined).

## 8. The potential $\bar V$ and the upper bound for the rate

Define $\bar V(x)=\max\big(\{W(x)\}\cup\{V_{(i)}(x):x\in P_i\}\big)$ on $\mathbb T$. It is bounded, and (computer, Claim 4) $\sup\bar V-\inf\bar V<0.585$.

**Lemma 10.** Along every trajectory of (2.1) with measurable $u\in[0,1]$, $\Phi(t)=\bar V(\theta(t))+G(t)-B_*t$ is nonincreasing.

*Proof.* It is enough to show that each time $t_0$ has a neighbourhood in which $\Phi$ is nonincreasing, by compactness of time intervals. Let $x=\theta(t_0)$. Write $\Phi_F(t)=F(\theta(t))+G(t)-B_*t$ for a function $F$. Trajectories are Lipschitz.

*Case A: $V_{(i)}(x)<W(x)$ for all $i$ with $x\in P_i$.* The pieces are closed and the potentials continuous on them. So near $x$ all $V_{(i)}<W$ where defined, $\bar V=W$, and no point near $x$ is of the kind described in type 2. By Lemma 9 both residuals of $W$ are negative near $x$. So $\dot\Phi\le0$ almost everywhere near $t_0$ and $\Phi=\Phi_W$ is Lipschitz.

*Case B: $V_{(i)}(x)\ge W(x)$ for some $i$ with $x\in P_i$.* Pieces with $V_{(i)}(x)<W(x)$ play no role near $x$. For the others $x$ is not an unshared boundary point by Lemma 8. Let $U(y)=\max\{V_{(i)}(y):y\in P_i\}$ over these remaining pieces. We first show that $\Phi_U$ is nonincreasing near $t_0$.

If $x$ is an interior point of $P_i$, then $\Phi_{V_{(i)}}$ is Lipschitz with derivative $\le0$ near $t_0$ by the corollary in Section 5.

If $x$ is on the line $z_1=\ell_0$ between $P_2$ and $P_3$, then $z_1$ is strictly increasing along the trajectory, so the trajectory is in $P_2$ before $t_0$ and in $P_3$ after $t_0$. On each side the corollary applies. At $t_0$ the potential passes from $\hat V_0$ to $V_0\le\hat V_0$, and $U(x)=\hat V_0(x)$. So $\Phi$ of this pair is nonincreasing. On the line $\theta_1=\ell_1$ between $P_4$ and $P_1$ the same holds, since $\theta_1$ is strictly decreasing there and $V_1\le\hat V_1$.

If $x\in\Gamma_a$ is shared, then near $x$ the pieces $P_1$ and $P_2$ cover a neighbourhood by Lemma 8a. (The zone inequality $|z_2|>|z_1|$ and the strip condition are strict, so they hold in a neighbourhood too.) Near $x$ the piece $P_1$ is the side $S_1(\cdot;\kappa_0)\le0$ of $\Gamma_a$ by Lemma 4, and $P_2$ is the side entered by the off flow, on which $S_1\ge0$ because of the positive derivative in L8. So $P_1\cap P_2=\Gamma_a$ near $x$. Both potentials are $C^1$ in a full neighbourhood of $x$ and agree on $\Gamma_a$ by Lemma 7 (iv). Hence the function $U_a$ equal to $V_1$ on $P_1$ and $\hat V_0$ on $P_2$ is Lipschitz near $x$. At almost every time $t$ with $\theta(t)\in P_1$ that is a density point of such times, the derivatives of $U_a\circ\theta$ and $V_1\circ\theta$ agree, and the same for $P_2$. By the corollary $\Phi_{U_a}$ has derivative $\le0$ almost everywhere. For $x\in\Gamma_b$ shared, the same argument works with $P_3$ (side $S_0(\cdot;\eta_0)\le0$ by Lemma 5), $P_4$ (side entered by the on flow, $S_0\ge0$) and $V_0=\hat V_1$ on $\Gamma_b$.

If $x$ belongs to several pieces in other ways, $\Phi_U$ is a maximum of functions of the kinds just treated. A maximum of nonincreasing functions is nonincreasing.

Now $\bar V=\max(W,U)$ near $x$, so $\Phi=\max(\Phi_W,\Phi_U)$ near $t_0$. At times with $\Phi_W\ge\Phi_U$ the point $\theta(t)$ has no piece with $V_{(i)}>W$, so by Lemma 9 it is in a rectangle of type 1, and the derivative of $\Phi_W$, where it exists, is $\le0$. Suppose $t_1<t_2$ near $t_0$ and $\Phi(t_2)>\Phi(t_1)$. Since $\Phi_U(t_2)\le\Phi_U(t_1)\le\Phi(t_1)$, we have $\Phi(t_2)=\Phi_W(t_2)$. Let $s$ be the last time in $[t_1,t_2]$ with $\Phi_W(s)\le\Phi(t_1)$. It exists because $\Phi_W(t_1)\le\Phi(t_1)$, and $\Phi_W(s)=\Phi(t_1)$, $s<t_2$. On $(s,t_2]$ we have $\Phi_W>\Phi(t_1)\ge\Phi_U$, so $\Phi_W$ has derivative $\le0$ almost everywhere there and $\Phi_W(t_2)\le\Phi_W(s)=\Phi(t_1)$. Contradiction. $\square$

**Proposition.** If a control of duration $\tau$ gives $M_jM_j^\top=\mathrm{diag}(R^2,R^{-2})$ for both $j$, then $\log R\le B_*\tau+0.585$. For all $s,t>0$, $wL_1(s,t)+(1-w)L_2(s,t)\le B_*(s+t)$. In particular $B\le B_*$.

*Proof.* $M_j=\mathrm{diag}(R,R^{-1})O_j$ with $O_j$ orthogonal. Start at $X_j=O_j^\top(1,0)^\top$, a unit vector. Then $M_jX_j=(R,0)^\top$ and $G$ grows by $w\log R+(1-w)\log R=\log R$. Lemma 10 gives $\log R\le B_*\tau+\sup\bar V-\inf\bar V$. For the second statement repeat the pair $n$ times. If $L_j>0$ start in the expanding eigendirection of mode $j$, which gives $\log r_j$ growth $nL_j$. If $L_j=0$ the matrix of mode $j$ has spectral radius 1. Choose for $X_j$ a real eigenvector if there is one, with growth $0$. Otherwise the matrix is conjugate to a rotation and the growth of $\log r_j$ is bounded below uniformly in $n$. So $n(wL_1+(1-w)L_2)\le nB_*(s+t)+O(1)$. Divide by $n$. Finally $\min(L_1,L_2)\le wL_1+(1-w)L_2$. $\square$

## 9. The lower bound for the rate and the end of the proof

**Lemma 11.** For every compact $\mathcal K\subset G=SL_2(\mathbb R)^2$ there is a time $K_{\mathcal K}$ such that every element of $\mathcal K$ is $(M_1(\tau),M_2(\tau))$ for a control with values in $\{1,\frac14\}$ and some $\tau\le K_{\mathcal K}$.

*Proof.* The generators are $A_u=(E-uE^\top,\,2(E-uE^\top))$. For $u=1$ and $u=\frac14$ the mode frequencies are $\sqrt u,2\sqrt u$, so $t\mapsto\exp(tA_u)$ has period $2\pi/\sqrt u\le4\pi$. Therefore $\exp(tA_u)$ with $t<0$ is also reached, in time at most $4\pi$. So the reachable set $\mathcal R$ is the subgroup generated by the two one-parameter groups. The Lie algebra generated by $A_1,A_{1/4}$ is all of $\mathfrak{sl}_2\times\mathfrak{sl}_2$. The checker computes the rank 6 in exact arithmetic (Claim 5). By hand: it contains $(E,2E)$ and $(E^\top,2E^\top)$, hence with $H=[E,E^\top]$ the element $(H,4H)$, hence $(E,8E)$ and $(E^\top,8E^\top)$, hence each component separately.
Let $\mathfrak v$ be the span of all $\mathrm{Ad}_g A_u$, $g\in\mathcal R$, $u\in\{1,\frac14\}$. It is invariant under $\mathrm{Ad}_{\exp(tA_u)}$ for all $t$, so by differentiation under $[A_u,\cdot]$. It contains $A_1,A_{1/4}$. So it contains the Lie algebra they generate and has dimension 6. Choose a basis $\mathrm{Ad}_{g_i}A_{u_i}$, $i=1,\dots,6$. The map $(t_1,\dots,t_6)\mapsto\prod_ig_i\exp(t_iA_{u_i})g_i^{-1}$ has invertible derivative at $0$, so its image for $|t_i|\le1$ contains a neighbourhood $N$ of the identity, and every element of $N$ is reached within a fixed time. So $\mathcal R$ is an open subgroup of the connected group $G$, that is $\mathcal R=G$. The open sets $gN$, $g\in G$, cover $\mathcal K$. Finitely many suffice, and each $g$ is reached in finite time. $\square$

**Proposition.** There is $K$ with $T(R)\le\log R/B_*+K$ for all $R\ge1$.

*Proof.* Let $q=B_*(S+T)=\log|\lambda_j|$, the same for both modes. There are $Q_j\in SL_2(\mathbb R)$ with $C_j=\epsilon_jQ_j\,\mathrm{diag}(e^q,e^{-q})Q_j^{-1}$, $\epsilon_1=-1$, $\epsilon_2=1$. For $R\ge1$ let $n=\lfloor\log R/q\rfloor$ and $r=Re^{-nq}\in[1,e^q)$. Use a control that realizes $(Q_1,Q_2)$, then $n$ candidate cycles, then a control that realizes $(\mathrm{diag}(r,r^{-1})Q_j^{-1})_{j=1,2}$. The product is $\mathrm{diag}(r,r^{-1})Q_j^{-1}C_j^nQ_j=\epsilon_j^n\,\mathrm{diag}(R,R^{-1})$, which has $MM^\top=\mathrm{diag}(R^2,R^{-2})$ in both modes. The first and last elements stay in a compact subset of $G$ for all $R$. By Lemma 11 they cost at most a fixed time $K$ together. The total is at most $n(S+T)+K\le\log R/B_*+K$. $\square$

*Proof of the theorem.* The cycle $(S,T)$ has $L_1=L_2=B_*(S+T)$, so $B\ge B_*$. With Section 8, $B=B_*$ and the supremum is attained at $(S,T)$. The two propositions give the two bounds for $T(R)$. Divide by $\log R$ and let $R\to\infty$. $\square$

## 10. Arithmetic of the checker

*Basic operations.* Each sum, difference, product and quotient of doubles is moved outward by one unit in the last place with `nextafter`. IEEE arithmetic rounds to nearest, so the true value is enclosed.

*Sine and cosine.* For a double $m$ with $|m|\le8$ the nested form $1-\frac{m^2}{n(n+1)}(1-\cdots)$ of the Taylor series is evaluated in intervals from the innermost factor outward, over 24 levels. The factor left out is an alternating series with decreasing terms and first term 1, because $m^2\le64<49\cdot50$. So it lies in $[0,1]$. An interval with centre $m$ and radius $r$ gets the enclosure at $m$ widened by $r$, since both functions have Lipschitz constant 1.

*Logarithm.* $x=2^km$ with $0.7071\le m<1.4143$ and $\log m=2t\sum_{i\ge0}t^{2i}/(2i+1)$, $t=(m-1)/(m+1)$, $|t|<0.1716$. The tail from $i=15$ on, divided by $t^{30}$, is at most $\frac1{31(1-t^2)}<0.04$ and nonnegative.

*Arc tangent.* With $y$ the library value, $\arctan x-y=\arctan\tau$, $\tau=\frac{x\cos y-\sin y}{\cos y+x\sin y}$, and $|\arctan\tau|\le|\tau|$. No accuracy of the library is assumed.

*Constants.* All constants come from interval arithmetic with 60 digits (mpmath), rounded outward to doubles.

*Curves.* $\alpha(e)$ and $\zeta(c)$ are enclosed for each parameter box by interval Newton steps. The start interval is the strip for $\alpha$ (Lemma 4) and an interval with a verified sign change for $\zeta$. The derivative is enclosed on the hull of the current interval and the centre.

*Rectangles.* A rectangle in the variables $u_j$ has a rounded centre. The rounding error of the centre is at most $3\cdot10^{-16}$ (at most two roundings of numbers below 1 and one relative error of a number below $0.04$). The half width is enlarged by $4\cdot10^{-16}$ at every level. In the evaluation of $W$ on edge boxes the reduction mod 1 has an error below $2\cdot10^{-16}$, hence below $7\cdot10^{-16}$ in $\theta$. The allowance is $10^{-15}$.

## 11. What is new and what was known

The question, the candidate pair, its weight, the existence of the limit and the inequality for all words with off times at least $1$ and on times at least $13/8$ are due to the authors of the question (Zhang and Cui, `proof.md` of the repository two-mode-trap-expansion, commit 174bfedf). They state "We do not resolve the boxed equality." Their arguments are not used here. Sections 2 to 9 are self-contained. New are the inequality for all controls, hence the equality asked for, and the sharper form $T(R)=\log R/B+O(1)$. The use of a periodic function on directions for one mode is in their Section 8. That critical subsolutions which are strict away from the optimal set exist for convex Hamiltonians on compact manifolds is a theorem of Fathi and Siconolfi, improved by Bernard (arXiv:math/0512018). It motivated the search for $W$. It is not used in the proof, and its hypotheses (a Tonelli Hamiltonian) are not satisfied here.
E
grep -n ';' out/proof.md | grep -v '\$' | head; grep -c ';' out/proof.md; grep -n "We do not resolve" dl/repo/proof.md; grep -rn -i "author\|zhang\|cui" dl/repo/README.md | head -5

description:
Write the full proof
````

### TOOL RESULT  2026-12-28T07:21:09

````
[0.7022, 2.2925, 0.3978, 0.8797] [0.0553, 0.2069] 59 58 36
23
28:The right side uses one repeated off interval and one repeated full-intensity interval. We allow arbitrary controls on the left. We prove existence of the limit, a strict loss from the one-mode speed, and optimality of the proposed rate in substantial subclasses. We do not resolve the boxed equality.
5:**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST), proposers, 50% each, including equal supervision and computing resources. Prepared with OpenAI Codex (gpt-6.3-astra xhigh) for search, analysis, implementation, validation and writing.
````

## ASSISTANT  2026-12-28T07:22:17

The draft of the proof is written. I am checking its statements against the checker code, line by line.

### TOOL CALL Bash  2026-12-28T07:22:19

````
command:
cd /WORK/PC-9010950; date -u; sed -i 's/;\\eta/\\mid\\eta/g; s/;\\kappa/\\mid\\kappa/g; s/;\\hat/\\mid\\hat/g; s/;0)/\\mid0)/g; s/;h/\\mid h/g; s/;k/\\mid k/g' out/proof.md; grep -n ';' out/proof.md; wc -l out/verify.py; grep -n "^def \|^class " out/verify.py | head -80; grep -n "^#* *8\|^## " dl/repo/proof.md | head -30

description:
Fix notation and list checker functions
````

### TOOL RESULT  2026-12-28T07:22:19

````
Mon Dec 28 07:22:19 UTC 2026
465 out/verify.py
12:def dn(x): return np.nextafter(x, -INF)
13:def up(x): return np.nextafter(x, INF)
16:class I:
44:def asI(x): return x if isinstance(x, I) else I(x)
45:def hull(a, b): return I(np.minimum(a.lo, b.lo), np.maximum(a.hi, b.hi))
46:def pm(r): return I(-r, r)
47:def _nest(x2, first):
54:def sincos(a):
59:def ivI(x):
64:def _logpt(x):
69:def log(a):
72:def _atanpt(x):
74:def atan(a): return I(_atanpt(a.lo).lo, _atanpt(a.hi).hi)
75:def arccot(z): return 0.5*PI - atan(z)      # value in (0, pi)
76:def cot(t): s, c = sincos(t); return c/s
79:def iv_acos(x):
83:def cell(c):
87:def constants():
110:class P: pass
116:def S0(z1, z2, hd): return C.B*z1.sq() - C.w*z1 - 2.0*C.w2*z2 + 2.0*hd*(z2.sq() - z1.sq())
117:def S0_z1(z1, z2, hd): return 2.0*C.B*z1 - C.w - 4.0*C.w2 + 2.0*hd*(4.0*z2 - 2.0*z1)      # at fixed c = z2-2 z1
118:def S0_c(z1, z2, hd): return 4.0*hd*z2 - 2.0*C.w2
119:def trig(t1, t2):
121:def S1(tr, k):
123:def S1_t(tr, k):      # d/dtheta1 at fixed e = theta2 - 2 theta1
126:def S1_e(tr, k): s1, c1, s2, c2 = tr; return 2.0*C.w2*(1.0 - 2.0*s2.sq()) - 4.0*k*s2*c2
127:def V0h(t1, t2, z1=None, z2=None):      # angles in (0,pi)
130:def V1k(t1, e): return C.B*(C.t1b - t1) + C.kp*(e - C.e0)      # lifted angle t1, e = t2-2 t1
131:def boxes(a, b, n):
137:def clip01(x): return I(np.clip(x.lo, 0, 1), np.clip(x.hi, 0, 1))
138:def lin(a, b, s): return a + (I(b) - a)*s
139:class Cert:
210:def gamma_a(e):
219:def gamma_b(c):
230:def local_checks():
274:def boundary_checks(W, n=60000):
328:def oscillation(W):
337:def cells_ok(W, i, j, u1, u2, r1, r2, stats):
377:def torus_check(W, depth=7, J=6, maxcells=6000000, verbose=False):
396:def rank_of_lie_algebra():
419:def random_words(n, rng):
432:def main():
5:## 1. Question
32:## 2. What must the protocol preserve?
53:## 3. Results and the remaining test
84:## 4. Independent rotations at bounded cost
98:## 5. From amplification to a prescribed width
123:## 6. A limit and a finite counterexample criterion
139:## 7. Why a weighted bound is necessary
157:## 8. Exact speed of the slow coordinate alone
183:## 9. Why the joint rate is strictly smaller
199:## 10. Locating the candidate and normal
226:## 11. Norms adapted to the same cell
254:## 12. Certified curvature on a neighborhood
279:## 13. All single cells, including time mixtures
301:## 14. Arbitrary products with minimum durations
321:## 15. Inserting a short extra pulse
349:## 16. Upper approximations without periodicity assumptions
372:## 17. What to verify
392:## 18. Independent checks and limits of the evidence
411:## 19. Nearby physical questions
423:## 20. Switching theory and status
````

### TOOL CALL Bash  2026-12-28T07:22:20

````
command:
cd /WORK/PC-9010950; cat out/check_output.txt | cut -c1-260; python3 -I /TOOLS/read_paper.py math/0512018 | head -30 | cut -c1-600

description:
Show the checker output and the header of the background paper
````

### TOOL RESULT  2026-12-28T07:22:20

````
CLAIM 1: PASS  stationary cycle exists: 0.24117773292012 < B* < 0.24117773292013, 3.92539280386 < S < 3.92539280387, 1.98241738417 < T < 1.98241738418, 0.94888344274 < w < 0.94888344275
    ok   L1 dS1/dt1<0 on strip a
    ok   L1 signs at strip ends
    ok   L2 S1<0 on P1 away from Gamma_a
    ok   L3 leading coefficient
    ok   L3 S0<0 at LOFF
    ok   L3 Gamma_b inside strip b
    ok   L4 z2^2>z1^2 on Gamma_a
    ok   L4 hhat parabola convex
    ok   L4 S0(hhat)<0 at LOFF
    ok   L5 dc/de<0 on Gamma_a
    ok   L5 sign S0(h') = sign(e-e0) on Gamma_a
    ok   L6 sin^2 t1>sin^2 t2 on Gamma_b
    ok   L6 de/dc<0 on Gamma_b
    ok   L6 sign S1(k') = sign(c-c0) on Gamma_b
    ok   L7 S1(khat) increasing on P4
    ok   L8 off flow crosses Gamma_a
    ok   L8 on flow crosses Gamma_b
    ok   L8 zone a: |z2|>|z1|
    ok   L8 zone b: 0<t2<t1
    ok   L8 zones inside the strips
CLAIM 2: PASS  local potential along the candidate cycle: all inequalities of Lemmas 4 to 7 hold (interval arithmetic)
    ok   OFF lateral 0 lower bound of W-V: 5.13e-03 on 33016 boxes
    ok   ON lateral 0 lower bound of W-V: 1.19e-04 on 51392 boxes
    ok   OFF lateral 1 lower bound of W-V: 1.40e-04 on 30688 boxes
    ok   ON lateral 1 lower bound of W-V: 3.13e-03 on 52072 boxes
    ok   Gamma_a unshared lower bound of W-V: 3.14e-03 on 1911 boxes
    ok   Gamma_b unshared lower bound of W-V: 1.63e-04 on 11097 boxes
    ok   slab ranges 
CLAIM 3: PASS  the spline W lies strictly above the local potential on the unshared boundary of the tube (Lemma 8)
    cells examined 476708, W is a strict subsolution on 379050, tube cells 9279, uncovered 0, levels 5
CLAIM 4: PASS  every cell of the torus is covered (Lemma 9) and sup Vbar - inf Vbar < 0.585. With claims 1 to 3 and the written proof: log R <= B T + 0.585 for every admissible control
CLAIM 5: PASS  the two generators u=1, u=1/4 span the full six dimensional Lie algebra (exact arithmetic, rank 6). With the written proof: T(R) <= (log R)/B + constant
    rejected B lowered by 0.0002
    rejected W raised by 0.002
    rejected W lowered by 0.002
    rejected one coefficient changed by 0.02
CLAIM 6: PASS  negative controls: four wrong inputs are rejected
    sanity test in floating point (no proof): 20000 random words, largest weighted rate 0.241177191, largest smaller rate 0.241166033
time 53 s
ALL PASS
cache file: /PAPERS/math_0512018.txt (751 lines)
# Existence of $C^{1,1}$ critical sub-solutions of the Hamilton-Jacobi equation on compact manifolds

arXiv:math/0512018 (fetched 2026-12-28)

## Abstract

We prove the existence of a critical subsolution of the Hamilton-Jacobi equation which is differentiable with Lipschitz differential, improving a previous result of Fathi and Siconolfi. This text is a consolidated version with a minor mistake corrected from the published version.

Full text source: arxiv html

section headings:
   11: # Existence of $C^{1,1}$ critical
  173: ## 1. The Lax-Oleinik semi-groups and sub-solutions
  197: ###### Lemma 1 .
  241: ###### Proposition 2 .
  252: ###### Lemma 3 .
  290: ###### Lemma 4 .
  356: ###### Corollary 5 .
  366: ## 2. The Aubry set
  375: ###### Lemma 6 .
  392: ###### Lemma 7 .
  424: ###### Proposition 8 .
  516: ###### Proposition 9 .
  539: ## Appendix A Examples
  541: ### A.1. Mechanical Hamiltonian system
  554: ### A.2. Non-existence of a $C^{2}$ sub-solution
  585: ## Appendix B Semi-concave functions
  650: ###### Proposition 10 .
  687: ###### Proposition 11 .
````

### TOOL CALL Bash  2026-12-28T07:22:23

````
command:
cd /WORK/PC-9010950; sed -n 16,136p out/verify.py | cut -c1-230

description:
Read the arithmetic part of the checker
````

### TOOL RESULT  2026-12-28T07:22:23

````
class I:
    """array of closed intervals with double end points, every operation rounded outward"""
    __slots__ = ('lo', 'hi')
    __array_priority__ = 100
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(a, b): b = asI(b); return I(dn(a.lo + b.lo), up(a.hi + b.hi))
    __radd__ = __add__
    def __neg__(a): return I(-a.hi, -a.lo)
    def __sub__(a, b): b = asI(b); return I(dn(a.lo - b.hi), up(a.hi - b.lo))
    def __rsub__(a, b): return asI(b) - a
    def __mul__(a, b):
        b = asI(b); p, q, r, t = a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi
        return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, t))), up(np.maximum(np.maximum(p, q), np.maximum(r, t))))
    __rmul__ = __mul__
    def inv(a):
        if np.any((a.lo <= 0) & (a.hi >= 0)): raise ZeroDivisionError('interval contains 0')
        return I(dn(1.0/a.hi), up(1.0/a.lo))
    def __truediv__(a, b): return a*asI(b).inv()
    def __rtruediv__(a, b): return asI(b)*a.inv()
    def sq(a):
        l, h = np.abs(a.lo), np.abs(a.hi); m = np.where((a.lo <= 0) & (a.hi >= 0), 0.0, np.minimum(l, h)); M = np.maximum(l, h)
        return I(np.maximum(dn(m*m), 0.0), up(M*M))
    def mag(a): return np.maximum(np.abs(a.lo), np.abs(a.hi))
    def mid(a): return 0.5*(a.lo + a.hi)
    def rad(a): m = a.mid(); return up(np.maximum(up(a.hi - m), up(m - a.lo)))
    def __getitem__(a, k): return I(a.lo[k], a.hi[k])
    def cap(a, b): return I(np.maximum(a.lo, b.lo), np.minimum(a.hi, b.hi))
def asI(x): return x if isinstance(x, I) else I(x)
def hull(a, b): return I(np.minimum(a.lo, b.lo), np.maximum(a.hi, b.hi))
def pm(r): return I(-r, r)
def _nest(x2, first):
    # nested alternating series. The innermost factor (k = 25) lies in [0,1] because x2 <= 64 < 49*50
    P = I(np.zeros_like(x2.lo), np.ones_like(x2.lo))
    for k in range(24, 0, -1):
        n = 2*k + first
        P = 1.0 - x2*P/float(n*(n + 1))
    return P
def sincos(a):
    m = a.mid(); r = a.rad()
    if np.any(np.abs(m) > 8): raise ValueError('sincos range')
    X = I(m); x2 = X.sq(); s = X*_nest(x2, 0); c = _nest(x2, -1); one = I(-1.0, 1.0)
    return (s + pm(r)).cap(one), (c + pm(r)).cap(one)
def ivI(x):
    """mpmath interval -> outward double interval"""
    a, b = float(mp.mpf(x.a.a if hasattr(x.a, 'a') else x.a)), float(mp.mpf(x.b.b if hasattr(x.b, 'b') else x.b)); return I(dn(dn(a)), up(up(b)))
iv.dps = 60; mp.dps = 60
PI = ivI(iv.pi); LN2 = ivI(iv.log(iv.mpf(2)))
def _logpt(x):
    m, e = np.frexp(x); s = m < 0.7071; m = np.where(s, 2*m, m); e = e - s
    t = (I(m) - 1.0)/(I(m) + 1.0); t2 = t.sq(); P = I(np.zeros_like(m), np.full_like(m, 0.04))      # tail sum_{k>=15} t^(2k-30)/(2k+1) <= 1/(31(1-t^2)) < 0.04, |t| < 0.1716
    for k in range(14, -1, -1): P = P*t2 + 1.0/I(float(2*k + 1))
    return 2.0*t*P + I(e.astype(float))*LN2
def log(a):
    if np.any(a.lo <= 0): raise ValueError('log range')
    return I(_logpt(a.lo).lo, _logpt(a.hi).hi)
def _atanpt(x):
    y = np.arctan(x); s, c = sincos(I(y)); t = (I(x)*c - s)/(c + I(x)*s); return I(y) + pm(t.mag())
def atan(a): return I(_atanpt(a.lo).lo, _atanpt(a.hi).hi)
def arccot(z): return 0.5*PI - atan(z)      # value in (0, pi)
def cot(t): s, c = sincos(t); return c/s

# ---------------------------------------------------------------- constants of the candidate cycle
def iv_acos(x):
    lo, hi = mp.acos(mp.mpf(x.b.b)) - mp.mpf(10)**-50, mp.acos(mp.mpf(x.a.a)) + mp.mpf(10)**-50
    assert iv.cos(iv.mpf(lo)).a >= x.b and iv.cos(iv.mpf(hi)).b <= x.a
    return iv.mpf([lo, hi])
def cell(c):
    y = iv.sqrt(1 - c*c); T = iv_acos(-c); d = (2*c*c + 1)/(4*c - 1); S = 2*(d - c)/y; h = iv.sqrt(d*d - 1)
    B = iv.log(d + h)/(S + T); p = y/(2*h); q = 2*c*y/h; a = (y - S*c/2)/h; b = (4*c*y - 2*S*(2*c*c - 1))/h
    w = (q - B)/(q - p); return dict(c=c, y=y, T=T, d=d, S=S, h=h, B=B, w=w, G=w*a + (1 - w)*b - B)
def constants():
    lo, hi = mp.mpf('0.39'), mp.mpf('0.41')
    for _ in rang
[... 3364 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:22:24

````
command:
cd /WORK/PC-9010950; sed -n 139,395p out/verify.py | cut -c1-250

description:
Read the claim part of the checker
````

### TOOL RESULT  2026-12-28T07:22:24

````
class Cert:
    def __init__(s, d):
        s.kn1 = np.array(d['knots1'], float)/4096.0; s.kn2 = np.array(d['knots2'], float)/4096.0
        s.cf = np.array(d['coef'], float).reshape(len(s.kn1), len(s.kn2))/2.0**d['coef_bits']; s.off = d['off']; s.on = d['on']
        s.prep()
    def prep(s):
        n1, n2 = len(s.kn1), len(s.kn2)
        s.K1 = np.concatenate([s.kn1 - 1, s.kn1, s.kn1 + 1]); s.K2 = np.concatenate([s.kn2 - 1, s.kn2, s.kn2 + 1])      # exact, dyadic
        # derivative coefficient arrays, u-derivatives; index i <-> basis function supported on [k_i, k_{i+4}] (degree 3)
        def diff(c, K, n, deg, ax):      # d/du of sum c_i N_{i,deg}: coefficient of N_{i,deg-1} is deg (c_i - c_{i-1})/(k_{i+deg}-k_i)
            i = np.arange(n) + n; h = K[i + deg] - K[i]; sh = (n, 1) if ax == 0 else (1, n)
            return float(deg)*(c - I(np.roll(c.lo, 1, ax), np.roll(c.hi, 1, ax)))/I(h.reshape(sh))
        s.D = {}
        for a in range(4):
            for b in range(4 - a):
                c = I(s.cf)
                for k in range(a): c = diff(c, s.K1, n1, 3 - k, 0)
                for k in range(b): c = diff(c, s.K2, n2, 3 - k, 1)
                s.D[a, b] = c
        # sup of |D^{ab} W| on each knot rectangle, theta derivatives (convex hull property)
        s.sup = {}
        for (a, b), c in s.D.items():
            m = c.mag(); M = np.zeros_like(m)
            for p in range(4 - a):
                for q in range(4 - b): M = np.maximum(M, np.roll(np.roll(m, p, 0), q, 1))
            for k in range(a + b): M = up(M/PI.lo)
            s.sup[a, b] = M
        s.L10 = s._dil(s.sup[1, 0]); s.L01 = s._dil(s.sup[0, 1]); s.hmin = min(np.diff(s.K1).min(), np.diff(s.K2).min())
        s.cache = {}
    @staticmethod
    def _dil(M):
        R = M.copy()
        for p in (-1, 0, 1):
            for q in (-1, 0, 1): R = np.maximum(R, np.roll(np.roll(M, p, 0), q, 1))
        return R
    @staticmethod
    def basis(K, n, u, deg):
        """values of N_{j-deg..j,deg}(u), u in [0,1), intervals; j = knot index"""
        j = np.searchsorted(K[n:2*n], u, side='right') - 1 + n; X = I(u); N = [I(np.ones_like(u))]
        for d in range(1, deg + 1):
            M = [None]*(d + 1)
            for r in range(d):
                a, b = K[j + r + 1 - d], K[j + r + 1]; t = N[r]/I(b - a); L, R = (I(b) - X)*t, (X - a)*t
                M[r] = L if M[r] is None else M[r] + L; M[r + 1] = R
            N = M
        return j - n, N
    def ev(s, u1, u2, ders):
        """theta derivatives of W at points (doubles u=theta/pi in [0,1))"""
        n1, n2 = len(s.kn1), len(s.kn2); U1, i1 = np.unique(u1, return_inverse=True); U2, i2 = np.unique(u2, return_inverse=True)
        B1 = {a: s.basis(s.K1, n1, U1, 3 - a) for a in {d[0] for d in ders}}; B2 = {b: s.basis(s.K2, n2, U2, 3 - b) for b in {d[1] for d in ders}}
        out = {}
        for a, b in ders:
            j1, N1 = B1[a]; j2, N2 = B2[b]; j1 = j1[i1]; j2 = j2[i2]; tot = I(np.zeros(len(u1))); c = s.D[a, b]; dg1, dg2 = 3 - a, 3 - b
            for p in range(dg1 + 1):
                row = I(np.zeros(len(u1))); jj = (j1 - dg1 + p) % n1
                for q in range(dg2 + 1): row = row + N2[q][i2]*c[jj, (j2 - dg2 + q) % n2]
                tot = tot + N1[p][i1]*row
            for k in range(a + b): tot = tot/PI
            out[a, b] = tot
        return j1, j2, out
    def Wbox(s, t1, t2):
        """enclosure of W on small boxes of angles (any lift)"""
        u1, u2 = t1/PI, t2/PI; m1, m2 = u1.mid(), u2.mid(); r1, r2 = up(u1.rad()*PI.hi), up(u2.rad()*PI.hi)
        if max(u1.rad().max(), u2.rad().max()) >= s.hmin: raise ValueError('box too large')
        f1, f2 = np.floor(m1), np.floor(m2); v1, v2 = m1 - f1, m2 - f2      # m - floor(m): rounding error below 2^-52
        j1, j2, o = s.ev(v1, v2, [(0, 0)]); e = 1e-15
        return o[0, 0] + pm(up(up(s.L10[j1, j2]*(r1 + e)) + up(s.L01[j1, j2]*(r2 + e))))
    # slab half widths
    def offr(s, z1): t = clip01((z1 - C.z1a)/C.S); q = s.of
[... 16478 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:22:25

````
command:
cd /WORK/PC-9010950; sed -n 157,182p dl/repo/proof.md | cut -c1-500; sed -n 301,320p dl/repo/proof.md | cut -c1-500; grep -n -i "bernard" /PAPERS/math_0512018.txt | head -5

description:
Check what the closest earlier result states
````

### TOOL RESULT  2026-12-28T07:22:25

````
## 8. Exact speed of the slow coordinate alone

Write a nonzero slow solution in polar coordinates, angle $\theta$ modulo $\pi$. Then
$$
 \dot\theta=-v=-(\sin^2\theta+u\cos^2\theta),
 \qquad (\log r)'=g=(1-u)\sin\theta\cos\theta.
$$
Let $\gamma>0$ be the unique root
$$
 \tfrac12\log(1+\gamma^{-2})
     =1+\gamma(\pi/2+\arctan\gamma).
$$
The left side decreases from infinity to zero; the right side increases from one. Define the continuous periodic function
$$
 F(\theta)=\max\{-\gamma,\ \cot\theta-\gamma\csc^2\theta\}
$$
using $-\gamma$ at zero. Then $d=\gamma+v F-g\ge0$: check the two endpoints of the affine dependence on $u$. Equality requires off on $(\arctan\gamma,\pi/2)$ and on on its complement apart from the two boundary angles. Indeed the difference between the second entry and the first is $\cot\theta-\gamma\cot^2\theta$. At zero, equality requires $u=1$.

The integral of $F$ over a period is zero by the root equation: the off arc contributes $\log(1+\gamma^{-2})/2-1$ and the remaining arc $-\gamma(\pi/2+\arctan\gamma)$. With $V'=F$ periodic,
$$
 \log(r(h)/r(0))=\gamma h+V(\theta(0))-V(\theta(h))-\int_0^h d.
$$
This bounds every slow asymptotic rate by $\gamma$. Starting vertically, release for $1/\gamma$ and rotate for $\pi/2+\arctan\gamma$ to return to the same line. The bound is sharp by repetition, also for exact single-mode expansion by §5 with just one mode.

\newpage

## 14. Arbitrary products with minimum durations

For $s\ge1$, $t\ge13/8$ we prove $H\le0$ with equality only at the candidate. Reduce $t$ by multiples of $\pi$ into $[13/8,13/8+\pi)$: each matrix changes at most by a sign. The basis matrices satisfy $|\det P_j|>1/8$ by interval evaluation and $\|P_j\|_F^2\le5/4$ by construction. Thus
$$
 \|P_j\|_2\|P_j^{-1}\|_2
     \le \|P_j\|_F^2/|\det P_j| <10.
$$
For $s\ge32$ the majorant $\log(10(1+2s))$ is less than $B s$ by the value and derivative at 32 and concavity.

**products.py** starts with $[0,32]\times[13/8,45/8]$ and uses the subdivision rule in §13. It discards boxes ending at or below $s=1$, delegates boxes inside $U$ to §12, or bounds each component of $v$ in absolute value and uses §11 to certify $H<0$. Terminal counts are $7,8,8942$, maximum depth 26. The line $s=1$ is covered by continuity from above; to see strictness there, take a convergent sequence from $s>1$ and a subsequence in one common closed strict box (only finitely many boxes occu

For a list in this class submultiplicativity gives
$$
  \log\rho(W_j)\le \log\|P_j^{-1}W_jP_j\|_2
                     \le\sum_i N_j(s_i,t_i).
$$
The weighted sum divided by total time is therefore at most $B$. Equality requires every pair to be the candidate. In an off/on periodic schedule use maximal intervals and cut at an on-to-off switch.

\newpage

15:Patrick Bernard
17:Patrick Bernard
23:[email redacted]
41:http://www.ceremade.dauphine.fr/ ˜ pbernard/
699:P. Bernard,
````

### TOOL CALL Bash  2026-12-28T07:23:37

````
command:
cd /WORK/PC-9010950; cat > /tmp/fixp.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
R("Call a boundary point of a piece *shared* if it lies on $z_1=\\ell_0$ (between $P_2$ and $P_3$), on $\\theta_1=\\ell_1$ (between $P_4$ and $P_1$), or on",
"Call a boundary point of a piece *shared* if it lies on $z_1=\\ell_0$ with $c$ in the interior of the off range (between $P_2$ and $P_3$), on $\\theta_1=\\ell_1$ with $e$ in the interior of the on range (between $P_4$ and $P_1$), or on")
R("The other boundary points are the lateral edges and the remaining parts of $\\Gamma_a$, $\\Gamma_b$.","The other boundary points are the lateral edges with their end points and the remaining parts of $\\Gamma_a$, $\\Gamma_b$.")
R("Pieces with $V_{(i)}(x)<W(x)$ play no role near $x$. For the others $x$ is not an unshared boundary point by Lemma 8. Let $U(y)=\\max\\{V_{(i)}(y):y\\in P_i\\}$ over these remaining pieces. We first show that $\\Phi_U$ is nonincreasing near $t_0$.",
"Let $I_x$ be the set of these $i$. By Lemma 8, $x$ is an interior point or a shared boundary point of $P_i$ for each $i\\in I_x$. If it is shared, add to $I_x$ the neighbour of $P_i$ named in the definition of shared, which also contains $x$ as a shared boundary point. Pieces outside $I_x$ have $V_{(i)}<W$ near $x$ and play no role there. Let $U(y)=\\max\\{V_{(i)}(y):y\\in P_i,\\,i\\in I_x\\}$. The cases below show that $U$ is defined in a full neighbourhood of $x$ and that $\\Phi_U$ is nonincreasing near $t_0$.")
R("So $\\Phi$ of this pair is nonincreasing.","So the function $\\Phi$ formed with this pair is nonincreasing.")
R("If $x$ belongs to several pieces in other ways, $\\Phi_U$ is a maximum of functions of the kinds just treated.","If $I_x$ contains several interior pieces or pairs of these kinds, $\\Phi_U$ is the maximum of the functions just treated.")
R("A rectangle never crosses a knot line, so $W$ is a polynomial on it. With $W_{ab}$ the supremum of $|\\partial_1^a\\partial_2^bW|$ on the knot rectangle,",
"Each rectangle belongs to one knot rectangle, which contains its centre and on which $W$ is a polynomial. The bound is used for the points of the rectangle inside this knot rectangle, so the segment from the centre stays in it. (The enlargement of Section 10 can stick out by a rounding error. The part outside is covered by the neighbour.) With $W_{ab}$ the supremum of $|\\partial_1^a\\partial_2^bW|$ on the knot rectangle,")
R("on its off line and $Q\\in P_2$ (strip a lies in $z_1<\\ell_0$)","on its off line and $Q\\in P_2$ (strip a lies in $0<z_1<0.3<\\ell_0$, because $z_1^a<0.1741$ and $\\tan(\\arctan0.1741+0.1)<0.3$)")
R("(strip b lies in $z_1>\\ell_0$)","(strip b lies in $z_1>\\ell_0$ by L3)")
open(p,'w').write(s)
E
python3 -I /tmp/fixp.py out/proof.md; sed -n 432,452p out/verify.py | cut -c1-420
cat > /tmp/q.py <<'E'
import sys,importlib.util,numpy as np,json
from mpmath import mp
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
K=v.KIV
for k in ('c','S','B'): print(k, mp.nstr(mp.mpf(K[k].delta.b),3))
print([mp.nstr(mp.mpf(r.delta.b),3) for r in K['resid']],[bool(0 in r) for r in K['resid']])
d=json.load(open(sys.argv[2]))
for k in('knots1','knots2'): a=np.array(d[k]+[d[k][0]+4096]);print(np.diff(a).max()/4096)
print(v.C.z1a.hi,v.C.hp.lo,v.C.kp.lo)
E
cd /tmp; PYTHONDONTWRITEBYTECODE=1 python3 -I /tmp/q.py /WORK/PC-9010950/out/verify.py /WORK/PC-9010950/out/certificate.json
grep -n -i "strict" /PAPERS/math_0512018.txt | head -8 | cut -c1-250
cd /WORK/PC-9010950; wc -l work/{cand,curv,loc,lp2,cut2,cut4,ipm,mkcert}.py; grep -n "^import\|^from\|verify_\|sys.argv\|open(\|load(" work/cut4.py work/mkcert.py| cut -c1-200

description:
Apply proof fixes, confirm precisions, inspect search code imports
````

### TOOL RESULT  2026-12-28T07:23:37

````
def main():
    allok = True
    def claim(k, ok, text):
        nonlocal allok; allok &= bool(ok); print('CLAIM %d: %s  %s' % (k, 'PASS' if ok else 'FAIL', text), flush=True)
    cert = json.load(open(os.path.join(HERE, 'certificate.json')))
    inside = lambda x, a, b: bool(x.a > iv.mpf(a).b and x.b < iv.mpf(b).a); K = KIV
    ok1 = OKG and inside(K['B'], '0.24117773292012', '0.24117773292013') and inside(K['S'], '3.92539280386', '3.92539280387') and inside(K['T'], '1.98241738417', '1.98241738418') and inside(K['w'], '0.94888344274', '0.94888344275') and all(0 in r for r in K['resid'])
    claim(1, ok1, 'stationary cycle exists: 0.24117773292012 < B* < 0.24117773292013, 3.92539280386 < S < 3.92539280387, 1.98241738417 < T < 1.98241738418, 0.94888344274 < w < 0.94888344275')
    R = local_checks()
    for k, v in R.items(): print('   ', 'ok  ' if v else 'FAIL', k)
    W = Cert(cert); Q = boundary_checks(W)
    for k, v in Q.items():
        if k.startswith('L8'): print('   ', 'ok  ' if v[0] else 'FAIL', k)
    claim(2, all(R.values()) and all(v[0] for k, v in Q.items() if k.startswith('L8')), 'local potential along the candidate cycle: all inequalities of Lemmas 4 to 7 hold (interval arithmetic)')
    for k, v in Q.items():
        if not k.startswith('L8'): print('   ', 'ok  ' if v[0] else 'FAIL', k, '' if k == 'slab ranges' else 'lower bound of W-V: %.2e on %d boxes' % (np.floor(v[1]*1e7)/1e7, v[2]))
    claim(3, all(v[0] for k, v in Q.items() if not k.startswith('L8')), 'the spline W lies strictly above the local potential on the unshared boundary of the tube (Lemma 8)')
    ok, st = torus_check(W, depth=6); osc = oscillation(W)
    print('    cells examined %d, W is a strict subsolution on %d, tube cells %d, uncovered %d, levels %d' % (st['cells'], st['sub'], st['tube'], st['left'], st['levels']))
    claim(4, ok and osc < 0.585, 'every cell of the torus is covered (Lemma 9) and sup Vbar - inf Vbar < 0.585. With claims 1 to 3 and the written proof: log R <= B T + 0.585 for every admissible control')
    d = rank_of_lie_algebra(); claim(5, d == 6, 'the two generators u=1, u=1/4 span the full six dimensional Lie algebra (exact arithmetic, rank %d). With the written proof: T(R) <= (log R)/B + constant' % d)
c 1.47e-41
S 6.15e-40
B 4.77e-41
['7.6e-39', '4.34e-29', '8.91e-30', '2.06e-30', '5.15e-30'] [True, True, True, True, True]
0.02099609375
0.02099609375
0.1740876416240614 0.009571161417494594 -0.0888010429283917
31:peut être obtenue stricte en dehors de l’ensemble d’Aubry.
37:We also prove that the solution can be obtained strict outside
105:A sub-solution $u$ is called strict on the open
114:If there exists a sub-solution of (HJ) which is strict
116:is strict on $U$.
145:of (HJ) which is strict on the complement of
160:There exists a critical $C^{1,1}$ sub-solution which is strict outside of
381:then, by the strict convexity of $H$, the function
   29 work/cand.py
   31 work/curv.py
   44 work/loc.py
   64 work/lp2.py
   74 work/cut2.py
   46 work/cut4.py
   24 work/ipm.py
    6 work/mkcert.py
  318 total
work/cut4.py:1:import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
work/cut4.py:2:from cut2 import *
work/cut4.py:3:src=open('verify_core.py').read()+open('verify_main.py').read(); g_={'__file__':__file__,'__name__':'v'}; exec(compile(src,'v','exec'),g_)
work/cut4.py:39:            Wc=g_['Cert'](ct); bc=g_['boundary_checks'](Wc); ok,st=g_['torus_check'](Wc,depth=cfg.get('dep',5)); bad=st['bad']; json.dump(ct,open(tag+'.json','w'))
work/cut4.py:46:main(json.loads(sys.argv[1]),sys.argv[2])
work/mkcert.py:1:import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
work/mkcert.py:2:import numpy as np,json
work/mkcert.py:3:d=np.load(sys.argv[1]+'.npz'); cfg=json.loads(str(d['cfg'])); k1=np.round(d['kn1']/np.pi*4096).astype(int); k2=np.round(d['kn2']/np.pi*4096).astype(int)
work/mkcert.py:5:json.dump(dict(knots1=k1.tolist(),knots2=k2.tolist(),coef_bits=36,coef=cf.tolist(),off=cfg['o
[... 41 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:23:45

````
command:
cd /WORK/PC-9010950; for f in cand curv loc lp2 cut2 cut4 ipm mkcert; do cp work/$f.py out/src/; done
grep -n "^import\|^from\|import \*" out/src/{cand,curv,loc,lp2,cut2,ipm}.py | cut -c1-160
python3 -I - out/src/cut4.py <<'E'
import sys
p=sys.argv[1];s=open(p).read()
a="src=open('verify_core.py').read()+open('verify_main.py').read(); g_={'__file__':__file__,'__name__':'v'}; exec(compile(src,'v','exec'),g_)"
assert a in s
s=s.replace(a,"V_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','verify.py'); g_={'__file__':V_,'__name__':'v'}; exec(compile(open(V_).read(),'v','exec'),g_)")
s='"""Search for the spline W: linear program with cutting planes. Failed boxes of the rigorous checker are fed back as constraints.\nusage: python3 -I cut4.py CONFIG_JSON OUTPUT_TAG   (the configuration of the certificate is in ../runs/search_config.json)"""\n'+s
open(p,'w').write(s)
E
cat > /tmp/cfg.py <<'E'
import sys,numpy as np,json
d=np.load(sys.argv[1]);c=json.loads(str(d['cfg']));json.dump(c,open(sys.argv[2],'w'),indent=1);print(json.dumps(c)[:900])
E
python3 -I /tmp/cfg.py work/good/w6.npz out/runs/search_config.json
sed -n 1,48p out/src/cut4.py | cut -c1-260; grep -n "open(\|v1_1\|np.load" out/src/*.py | cut -c1-200

description:
Copy and adapt the search code, save its configuration
````

### TOOL RESULT  2026-12-28T07:23:45

````
out/src/cand.py:1:import numpy as np
out/src/cand.py:2:from mpmath import mp, mpf
out/src/cand.py:3:import mpmath as m
out/src/curv.py:1:import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
out/src/curv.py:2:import numpy as np
out/src/curv.py:3:from cand import *
out/src/loc.py:1:import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
out/src/loc.py:2:import numpy as np
out/src/loc.py:3:from curv import *
out/src/loc.py:4:from scipy.interpolate import CubicSpline
out/src/lp2.py:1:import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
out/src/lp2.py:2:import numpy as np, scipy.sparse as sp, time
out/src/lp2.py:3:from scipy.optimize import linprog
out/src/lp2.py:4:from scipy.spatial import cKDTree
out/src/lp2.py:5:import loc
out/src/lp2.py:6:from loc import *
out/src/cut2.py:1:import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
out/src/cut2.py:2:from lp2 import *
out/src/cut2.py:3:from ipm import ipm
out/src/cut2.py:4:import json,time
out/src/ipm.py:1:import numpy as np, scipy.sparse as sp, scipy.linalg as la, time
{"off": [0.7022, 2.2925, 0.3978, 0.8797], "on": [0.0553, 0.2069], "co": [0.2117, 0.3069], "ce": [0.0052, 0.0381], "base": 48, "A": 1.5, "fl": 0.02, "mmax": 0.0002, "r": 0.3, "km": 100, "rounds": 12, "fine": 8}
"""Search for the spline W: linear program with cutting planes. Failed boxes of the rigorous checker are fed back as constraints.
usage: python3 -I cut4.py CONFIG_JSON OUTPUT_TAG   (the configuration of the certificate is in ../runs/search_config.json)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut2 import *
V_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','verify.py'); g_={'__file__':V_,'__name__':'v'}; exec(compile(open(V_).read(),'v','exec'),g_)
def ptrows(kn1,kn2,X1,X2,cfg):
    A1,D1=bas(kn1,X1);A2,D2=bas(kn2,X2); n2=len(kn2)
    def kr(P,Q):
        P=P.tocsr();Q=Q.tocsr(); P.sort_indices();Q.sort_indices(); N=len(X1); pi_,pd=P.indices.reshape(N,4),P.data.reshape(N,4); qi,qd=Q.indices.reshape(N,4),Q.data.reshape(N,4)
        return sp.csr_matrix(((pd[:,:,None]*qd[:,None,:]).ravel(),(pi_[:,:,None].astype(np.int64)*n2+qi[:,None,:]).ravel(),np.arange(0,16*N+1,16)),(N,len(kn1)*n2))
    V=kr(A1,A2);P1=kr(D1,A2);P2=kr(A1,D2); s1,c1,s2,c2=np.sin(X1),np.cos(X1),np.sin(X2),np.cos(X2)
    H1=-P1-2*P2; H0=-sp.diags(s1**2)@P1-2*sp.diags(s2**2)@P2; g=w*s1*c1+2*(1-w)*s2*c2
    Vl,nn,pc,tt=vloc(X1,X2,cfg); rho=np.minimum(1,(tree.query(np.c_[X1,X2])[0]/cfg['r'])**2)+cfg['fl']
    return dict(X1=X1,X2=X2,V=V,H1=H1,H0=H0,g=g,Vl=Vl,nn=nn,pc=pc,tt=tt,core=corem(nn,pc,tt,cfg),rho=rho)
def grid(k1,k2,o):
    x,y=np.meshgrid(samp(k1,o),samp(k2,o),indexing='ij'); return x.ravel(),y.ravel()
def main(cfg,tag):
    t0=time.time(); kn1,kn2=mkknots(cfg); n=len(kn1)*len(kn2); rows=[];b=[]; log=lambda *a: print(*a,round(time.time()-t0,1),flush=True)
    def add(M,sel,wh):
        k=int(sel.sum()); 
        if k==0: return
        z=np.zeros((k,1)); rh=M['rho'][sel][:,None]
        if wh=='core': rows.append(sp.hstack([M['V'][sel],z,np.ones((k,1))])); b.append(M['Vl'][sel])
        elif wh=='edge': rows.append(sp.hstack([-M['V'][sel],z,np.ones((k,1))])); b.append(-M['v'][sel])
        else: rows.append(sp.hstack([M[wh][sel],rh,z])); b.append(np.full(k,B) if wh=='H1' else B-M['g'][sel])
    M=ptrows(kn1,kn2,*grid(kn1,kn2,3),cfg); o=~M['core']; add(M,o,'H1');add(M,o,'H0');add(M,M['core'],'core')
    ED=edges(cfg,1500); ex=np.concatenate([q[0] for q in ED])%pi; ey=np.concatenate([q[1] for q in ED])%pi; Me=ptrows(kn1,kn2,ex,ey,cfg); Me['v']=np.concatenate([q[2] for q in ED]); s=np.zeros(len(ex),bool); s[::15]=True; add(Me,s,'edge')
    F=ptrows(kn1,kn2,*grid(kn1,kn2,cfg['fine']),cfg); c=np.zeros(n+2); c[n]=-1; c[n+1]=-cfg['km']; sc=100.; E=sp.csr_matrix(([1.],([0],[n+1])),(1,n+2)); rng=np.random.default_rng(0)
    log(tag,len(kn1),len(kn2)); q=.8
    for rd in range(cfg['rounds']):
        A_=sp
[... 2786 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:23:51

````
command:
cd /WORK/PC-9010950; rm out/src/mkcert.py; mkdir -p work/re
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8
(setsid nohup timeout 1500 python3 -I out/src/cut4.py "$(cat out/runs/search_config.json)" work/re/s > work/re/s.log 2>&1 &) 
grep -n "^## \|^# " notes.md | cut -c1-150 | tail -40; ls -la --time-style='+%H:%M' -tr *.py *.log work/*.py work/good work/*.log out out/runs out/src 2>/dev/null | awk '{print $6,$7}' | grep : | tail -90 | paste -sd' ' | fold -w 220
/TOOLS/python3 -V; which python3; date -u +%T; date +%T

description:
Rerun the search from the public folder and collect file times
````

### TOOL RESULT  2026-12-28T07:23:51

````
1:# notes (session start 2026-12-28 06:23 UTC)
2:## Idea (Route 2, LP + exact local potential)
7:## 06:28 findings
13:## 06:33 local structure, corrected
19:## 06:42 GLUED LP FEASIBLE (lp3.py, own IPM ipm.py, 7 s): m=3e-4, delta .0034 with C=1.5,E=[.05,.2],co=[.15,.5],ce=[.015,.08], base 40 A 1. So cert
20:## 06:55 DESIGN of the rigorous certificate
28:## 06:58 checker in work/verify_core.py (interval class tested vs mpmath, constants done). rs3.py = shape search (logs rs3_1.log). cut2.py = final-
30:## 07:01 rigorous check (t_all.py CERT.json depth) nearly passes, 7 s. certificates v1_*.npz (rs4.py) -> mkcert.py -> json. v1_9, v1_0 have zero sa
31:## 07:14 cut4.py = LP + rigorous leftover feedback (go4.sh, logs w1..w7, certs w?.json). boundary check localised, passes for w1.
32:## 07:09 (real clock) good/w2.json good/w6.json: torus check PASSED at depth 5
33:## 07:15 AUDIT (proof structure)
40:## 07:25 out/verify.py final (53 s, ALL PASS), out/certificate.json = good/w6. independent_test.py: 14.4M steps, max increase 1e-15 (cubic tables).
06:48 work/c4.log 06:48 work/c3.log 06:48 work/c2.log 06:48 work/c6.log 06:48 work/c8.log 06:50 work/rng.py 06:50 work/loc.py 06:51 work/rngb.py 06:53 work/verify_core.py 06:53 work/t_int.py 06:55 work/rs3_1.log 06:55 wo
rk/lp2.py 06:55 work/t_loc.py 06:56 work/k1.log 06:56 work/k5.log 06:56 work/rs3.py 06:56 work/ipm.py 06:56 work/cut2.py 06:57 work/k6.log 06:57 work/k2.log 06:58 work/rs4.py 06:58 work/rs4.log 06:58 work/mkcert.py 06:58
 work/k3.log 06:58 work/k8.log 06:58 work/k7.log 06:58 work/k4.log 06:59 work/v1_7.log 06:59 work/v1_6.log 06:59 work/v1_9.log 07:00 work/v1_0.log 07:00 work/v1_5.log 07:00 work/v1_2.log 07:00 work/t_v1_9.log 07:00 work/
t_v1_0.log 07:00 work/v1_4.log 07:01 work/v1_3.log 07:01 work/t_v1_3.log 07:01 work/t_v1_5.log 07:01 work/v1_8.log 07:01 work/v1_1.log 07:02 work/rec.py 07:03 work/cut4.py 07:09 work/w1.log 07:10 work/verify_main.py 07:1
0 work/t_all.py 07:10 work/w7.log 07:10 work/w3.log 07:10 work/w6.log 07:11 work/w2.log 07:11 work/w5.log 07:11 work/w4.log 07:11 work/claims.py 07:07 w2.npz 07:07 w2.json 07:07 w6.json 07:07 w6.npz 07:07 . 07:10 w2.log 
07:10 w6.log 07:23 .. 06:22 log.md 06:22 sources.md 06:47 .. 07:11 certificate.json 07:15 verify.py 07:16 check_output.txt 07:23 proof.md 07:23 . 07:23 __pycache__ 07:23 runs 07:23 src 07:15 test_intervals.log 07:18 inde
pendent_test_1.log 07:18 independent_test_nogap.log 07:18 independent_test_2.log 07:23 .. 07:23 search_config.json 07:23 . 07:15 test_intervals.py 07:17 independent_test.py 07:23 .. 07:23 cand.py 07:23 loc.py 07:23 curv.
py 07:23 lp2.py 07:23 cut2.py 07:23 ipm.py 07:23 cut4.py 07:23 .
Python 3.12.9
/PYTHON/bin/python3
07:23:51
07:23:51
````

### TOOL CALL Bash  2026-12-28T07:23:52

````
command:
cd /WORK/PC-9010950; grep -n -i "abs\|issue\|closest\|arXiv" notes_literature.md | cut -c1-230 | head -40; python3 -I -c "
import json;d=json.load(open('input/problem.json'));print({k:(str(v)[:150]) for k,v in d.items()})"; wc -c input/related_index.md; head -c 1200 input/related_index.md

description:
Review the prior-work notes for sources
````

### TOOL RESULT  2026-12-28T07:23:52

````
2:CLOSEST: Zhang and Cui, DelicateNorman/two-mode-trap-expansion, proof.md at commit 174bfedf, sections 7, 10 and 14 (the reduction, the candidate, and the bound for all words with off >= 1 and on >= 13/8). It states that the equa
5:- Papers: 16 web searches in total on all source types, 14 papers fetched through the cache (abstract, headings, and the sections named below). One mode is well studied. Nothing treats two different frequencies under one intensi
7:- Public issues: only the proposal, #10950. Its thread has one automatic message. No issue names the papers above. Two GitHub issue searches found no other issue on the question.
8:- Theses: 7 thesis searches and 2 web searches. No thesis title matches. For two theses only the abstract was read, not the chapters: "Optimal Control and Synchronization of Dynamic Ensemble Systems" (2014, 10.7936/k75b00jd, one
13:Abstract statement: let A_u = diag-block(1*[[0,1],[-u,0]], 2*[[0,1],[-u,0]]) with one common u(t) in [0,1]. The supremum over switching words of the smaller of the two block Lyapunov exponents is attained by a word with one off
18:- arXiv:2312.11317 (Agrachev, Motta), Theorem 1.4, read lines 24-131, 895-1000, 1269-1414. Maximal exponent for ONE pair in sl(2,R), by Pontryagin. It extends to larger matrices only when A and B generate a copy of sl(2,R), and
19:- arXiv:2510.08074 (Morris), Theorem 3, lines 44-172. A 4x4 system built from two 2x2 blocks whose most unstable laws are quasi-periodic. It uses four switching states, so the blocks are controlled independently. Ours has one c
20:- arXiv:2601.05863 (abstract). Periodic stability implies uniform stability in real dimension 3 and complex dimension 2. Our system is real dimension 4, so it does not apply directly.
21:- arXiv:1912.10214 (abstract). Invariant polytope algorithm for the maximal exponent with guaranteed dwell time. A general numerical method, possibly useful for Route 3. It bounds the largest exponent, not a weighted sum.
22:- arXiv:2608.04812 (Sagi et al.), Section VI and Appendix C, lines 640-664 and 1080-1096. Different endpoint. "Global minimum time over all measurable common controls remains open", and singular arcs "cannot yet be excluded".
23:- arXiv:2601.22283 (Marocco et al.), lines 41-62. All modes squeeze at once only if the frequencies have odd ratios (their eq. 1). Ratio 1:2 is excluded and no optimal rate is given.
24:- arXiv:1308.6090 (abstract and headings). Many oscillators under one bounded additive force. Not a parametric control.
25:- Hoffmann, Andresen, Salamon, PRE 87, 062106 (abstract only, the PDF could not be converted here), and Boldt et al., 10.1021/acs.jpca.5b11698 (abstract). Collections under a shared frequency, which is the one-mode problem.
31:Abstract statements: (a) the weighted inequality for all words with weaker lower limits on the interval lengths, (b) no optimal trajectory of the weighted problem has a singular arc.
36:- arXiv:2312.11317, Theorem 1.4 case 2, as cached, gives exponent 0 for our slow mode (a = tr A^2 = 0, b = -2, c = tr AB = -1). The cycle above has a positive exponent, so the printed case split does not hold here. I checked th
37:- arXiv:1706.07483, Theorem 2 and eq. (48), uses off 2 and on (pi + arccos(3/5))/2, which gives rate 0.199462. That is slower than 0.243633. Theorem 2 takes the largest admissible number of switchings, which would explain it (m
{'no': '9010950', 'id': 'PC-9010950', 'title': '[Newly posed problem] Can one switching cycle expand both harmonic modes at the speed limit?', 'type': 'pending proposal', 'proposal_issue': '10950', 'note': 'Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.', 'statement': '### Origin\n\nNewly posed from my own research\n\n### Field\n\nQuantum control — frictionless cooling and squeezing in harmonic traps.\n\n### Statement\n\nA fix'}
70 input/related_index.md
Pending proposal #10950, no problem number yet, so no issue names it.
````

### TOOL CALL Bash  2026-12-28T07:24:20

````
command:
cd /WORK/PC-9010950; rm -rf out/__pycache__; cat out/log.md out/sources.md | cut -c1-300
cat > out/README.md <<'E'
# One release and one rotation per cycle reaches the speed limit for two modes at frequencies 1 and 2

**Answer: yes.** For two harmonic modes with frequencies 1 and 2 under one common control $0\le u(t)\le1$,
$$\lim_{R\to\infty}\frac{\log R}{T(R)}=B,\qquad 0.24117773292012<B<0.24117773292013 .$$
More precisely $(\log R-0.585)/B\le T(R)\le(\log R)/B+K$ for all $R\ge1$, with a constant $K$ that does not depend on $R$.
The bound holds for every measurable control. Nothing is assumed about the number or the spacing of switchings or about singular arcs.
The supremum $B$ is attained by one release (trap off) of duration $S$ with $3.92539280386<S<3.92539280387$ followed by one rotation (trap on) of duration $T$ with $1.98241738417<T<1.98241738418$.

## Method in short

The state is the pair of directions of a vector in each mode, a point of a torus. We construct one bounded function on this torus such that a weighted sum of the two logarithmic growths plus this function never increases faster than $B$. Near the candidate cycle the function is given by exact formulas. Elsewhere it is a cubic spline with rational coefficients (`certificate.json`). A linear program found the spline. The program `verify.py` checks it in outward rounded interval arithmetic and does not rerun the search.

## Claims

1. There is a stationary cycle $(S,T)$ in the enclosures above with $L_1=L_2=B(S+T)$, and the weight $w$ of mode 1 satisfies $0.88<w$, more precisely $0.94888344274<w<0.94888344275$.
2. The explicit local potentials along this cycle satisfy all inequalities of Lemmas 4 to 7 and the conditions L8 of `proof.md`.
3. The spline lies strictly above the local potentials on the part of the tube boundary where the two are joined (Lemma 8).
4. The whole torus is covered by rectangles on which the required inequality holds, and the oscillation of the function is below 0.585 (Lemma 9). With the written proof this gives $\log R\le BT(R)+0.585$.
5. The controls $u=1$ and $u=1/4$ generate the full six-dimensional Lie algebra. With the written proof this gives $T(R)\le(\log R)/B+K$.
6. Negative controls: four wrong inputs are rejected (a smaller $B$, a shifted spline in both directions, one changed coefficient).

Claims 1 to 6 are what the program tests. The step from them to the theorem is the written proof in `proof.md` (Lemmas 1, 3, 7, 8a, 10, 11 and the two propositions).

## Reproduce

    cd out
    python3 -I verify.py

It needs numpy and mpmath, runs on one core in about one minute and exits with 0 only if all claims pass. The output is in `check_output.txt`.

- `src/independent_test.py SEED` (needs scipy) shares no code with the checker. It follows the function along random trajectories in ordinary floating point. In 14.4 million steps for each of two seeds the largest increase was about 1e-15. With the option `nogap` the matching functions are left out and the test fails, as it should.
- `src/test_intervals.py` compares every enclosure function with mpmath at 50 digits.
- `src/cut4.py` and its modules are the search. They are not needed for the check. The configuration is `runs/search_config.json`.

## Closest earlier result and what is new

The question comes from Zhang and Cui (`proof.md` of the repository DelicateNorman/two-mode-trap-expansion, commit 174bfedf). They found the candidate cycle and its weight, proved that the limit exists, and proved the bound for all words whose off times are at least 1 and whose on times are at least 13/8. They write "We do not resolve the boxed equality." New here is the bound for all measurable controls, hence the equality they ask for. Also new is the sharper form $T(R)=(\log R)/B+O(1)$. The proof here does not use their arguments.

## What stays open

The question as stated is settled. Not treated here are an explicit value for the constant $K$, the uniqueness of the optimal cycle, and other pairs of frequencies.
E
sed -i 's/satisfies \$0.88<w\$, more precisely \$0.9488/satisfies $0.9488/' out/README.md
cat > out/log.md <<'E'
# Log (UTC, 2026-12-28)

Times are read from the clock or from the time stamps of the files. "About" marks the others.

- 06:23 Start. Read the question, the plan and the prior-work search. Public issue search: nothing on the question except the proposal #10950.
- 06:28 Reformulated the upper bound as a subsolution problem on the torus of directions. A plain linear program for a spline cannot be strict on the optimal cycle, where equality must hold. Dead end for a direct certificate.
- 06:33 Exact formulas for the potential along the off arc and the on arc. First attempt with one linear potential per arc. It fails on one side of each switch. Dead end.
- 06:42 Four local pieces with matched correction functions. The linear program for the outer spline then has a solution with a margin. The library solver was too slow, so an interior point solver was written (`src/ipm.py`).
- About 06:55 Design of the certificate: tube around the cycle, spline outside, comparison on the tube boundary.
- 06:53 to 07:01 Interval checker written. First splines nearly pass. The failed rectangles are fed back into the linear program (`src/cut4.py`).
- 07:07 Two splines pass the torus check. One is kept as `certificate.json`.
- 07:10 Second public issue search: nothing new.
- About 07:12 Own audit of the proof. The order of the pieces near the two switching curves had been inferred without proof. The transversality conditions L8 and the overlap zones were added and pass.
- 07:15 Two repairs in the arithmetic: the centre of the interval Newton step is hulled into the derivative interval, and the tail of the logarithm series is bounded as a multiple of the last factor. Neither changed a result.
- 07:16 Full run of `verify.py`: all claims pass in 53 s.
- 07:18 Independent floating point test on two seeds passes. A first version showed an increase of 6e-9, which came from its interpolation tables. With cubic splines in the tables it is about 1e-15. The version without matching functions fails with an increase of 1.77e-4, as intended.
- 07:23 Proof written and compared with the program line by line. Wording repaired at corner points of the tube and at shared boundary points where one of the two potentials lies below the spline.
E
cat > out/sources.md <<'E'
# Sources opened

1. X. Zhang and Z. Cui, public proposal #10950 and `proof.md` of the repository two-mode-trap-expansion at commit 174bfedf, https://github.com/DelicateNorman/two-mode-trap-expansion. Used: the statement of the question, the candidate cycle and its weight (their Sections 7 and 10). Closest earlier result: their Section 14 (all words with off times at least 1 and on times at least 13/8) and Section 6 (existence of the limit). Quoted: "We do not resolve the boxed equality."
2. Sagi et al., Motional refocusing for trap-off Rydberg gates, arXiv:2608.04812, https://arxiv.org/abs/2608.04812. Read: abstract, parts of Section VI and Appendix C. It treats a different end condition for common controls and says that the minimum over all common controls remains open. Not used in the proof.
3. A. Agrachev and M. Motta, arXiv:2312.11317, https://arxiv.org/abs/2312.11317. Read: abstract. Maximal growth rate for one pair of matrices in sl(2,R), which is the case of one mode. Not used in the proof.
4. D. Stefanatos, arXiv:1706.07483, https://arxiv.org/abs/1706.07483. Read: abstract. Minimum time control of one oscillator. Not used in the proof.
5. I. Morris, arXiv:2510.08074, https://arxiv.org/abs/2510.08074. Read: abstract. In dimension 4 periodic switching can be less unstable than general switching, with four states. It shows that the equality asked for is not automatic. Not used in the proof.
6. J. Bochi and I. Morris, arXiv:2601.05863, https://arxiv.org/abs/2601.05863. Read: abstract. Periodic stability implies stability in real dimension 3. It does not cover our real dimension 4. Not used in the proof.
7. P. Bernard, Existence of C^{1,1} critical sub-solutions of the Hamilton-Jacobi equation on compact manifolds, arXiv:math/0512018, https://arxiv.org/abs/math/0512018. Read: abstract and introduction. General background for the method (critical subsolutions that are strict outside the Aubry set). Its convexity hypotheses do not hold here, so it is not used in the proof.
E
for i in 2608.04812 2312.11317 1706.07483 2510.08074 2601.05863; do python3 -I /TOOLS/read_paper.py $i | sed -n '2,10p' | cut -c1-420; f=/PAPERS/$i.txt; grep -n -i -m4 "agrachev\|stefanatos\|morris\|sagi\|bochi" /PAPERS/${i/\//_}*.txt | cut -c1-120; done; tail -5 work/re/s.log | cut -c1-250

description:
Write README, log and sources, confirm source authors
````

### TOOL RESULT  2026-12-28T07:24:20

````
# Log

- 2026-12-27 20:04 UTC. Read the statement. No earlier solution is listed.
- 2026-12-27 20:05 UTC. Multistart search over words with 1 to 5 pairs. Best rate equals B each time.
- 2026-12-27 20:06 to 20:08 UTC. Words with 6 and 8 pairs gave no improvement. Value iteration on the torus of directions gave a weighted rate 3.9e-4 above B on a coarse grid (linear interpolation, not a bound).
- 2026-12-27 20:08 to 20:10 UTC. Dead end: grid potentials for interval deficits carry a bias of 0.01 to 0.03, too large to use.
- 2026-12-27 20:10 UTC. Scan of the singular set of the switching function. The singular control is negative on one branch, and the Legendre-Clebsch condition fails on the other. Not yet written as a proof.
- 2026-12-27 20:10 UTC. Dead end: a deficit scan with free neighbours only split long intervals. Repeated with neighbours of length at least 0.3. Short intervals then cost about 0.3 times their length.
- 2026-12-28 06:22 UTC. Prior-work search finished. No public proof or counterexample found. Closest earlier result: the proposers' bound for off >= 1 and on >= 13/8. One-mode check on a grid: rate 0.243633 at off 4.1, on 1.81.
# Sources opened

- https://github.com/DelicateNorman/two-mode-trap-expansion/blob/174bfedf696fa000d49cc27a96f29a8f43c59d17/proof.md . Sections 1 to 6, 10, 11, 14 to 16, 18 to 20. Statement, reduction to finite words, candidate cell, enclosure of B, bound for s >= 1 and t >= 13/8.
- https://arxiv.org/abs/2608.04812 . Section VI.C and Appendix C, short passages. Says a global multimode minimum-time theorem over all common controls remains open (for a different endpoint).
- https://arxiv.org/abs/1706.07483 . Abstract and headings only. One-oscillator exponential scaling.
- https://arxiv.org/abs/2312.11317 . Theorem 1.4, Sections 4.4 and 6. Maximal Lyapunov exponent for one pair in sl(2,R). Does not cover two frequencies under one control.
- https://arxiv.org/abs/2510.08074 . Theorem 3. A 4x4 switched system with quasi-periodic most unstable laws, using independent control of its two blocks.
- https://arxiv.org/abs/2601.22283 . Squeezing protocol and equation (1). Simultaneous squeezing needs odd frequency ratios.
- https://arxiv.org/abs/1706.07483 . Section III, Theorem 2, and Section IV, equation (48). One-mode logarithmic time (more than the abstract was read this time).
- https://arxiv.org/abs/2608.04812 . Section VI and Appendix C read again. The multimode minimum-time question is stated as open.
- https://arxiv.org/abs/1912.10214 , https://arxiv.org/abs/2601.05863 , https://arxiv.org/abs/1308.6090 . Abstracts only. General methods and a related additive-control problem.
# Motional refocusing for trap-off Rydberg gates

arXiv:2608.04812 (fetched 2026-12-27)

## Abstract

Rydberg entangling gates in optical-tweezer arrays are commonly executed with the trapping light switched off, so every gate contains a release--and--recapture cycle that heats the atomic motion and can ultimately limit circuit depth. We develop a motional refocusing protocol that exactly removes this heating in the harmonic approximation using only programmable intensity switching of the trapping light. The protocol

Full text source: pdf text (formulas may be garbled)
13:                                                                      Yoav Sagi,1, 2, ∗ Ofer Firstenberg,3, 2 Nir D
74:                                           ∗ Electronic address: [email redacted]
1386:[35] D. Stefanatos, J. Ruths, and J.-S. Li, Frictionless atom     [48] H.-Y. Fan and H. R. Zaidi, Squeezing and fre
1421:[45] D. Stefanatos, H. Schaettler, and J.-S. Li, Minimum-         [59] J.-F. Riou, Y. Le Coq, F. Impens, W. Guerin,
# Lyapunov Exponents of Linear Switched Systems

arXiv:2312.11317 (fetched 2026-12-26)

## Abstract

We explicitly compute the maximal Lyapunov exponent for a switched system on $\mathrm{SL}_2(\mathbb R)$. This computation is reduced to the characterization of optimal trajectories for an optimal control problem on t
[... 2723 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:24:47

````
command:
cd /WORK/PC-9010950; cat > /tmp/m.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
old='''# Log (all times UTC)

## Preparation

- 2026-12-27 20:04 UTC. Read the statement. No earlier solution is listed.
- 2026-12-27 20:05 UTC. Multistart search over words with 1 to 5 pairs. Best rate equals B each time.
- 2026-12-27 20:06 to 20:08 UTC. Words with 6 and 8 pairs gave no improvement. Value iteration on the torus of directions gave a weighted rate 3.9e-4 above B on a coarse grid (linear interpolation, not a bound).
- 2026-12-27 20:08 to 20:10 UTC. Dead end: grid potentials for interval deficits carry a bias of 0.01 to 0.03, too large to use.
- 2026-12-27 20:10 UTC. Scan of the singular set of the switching function. The singular control is negative on one branch, and the Legendre-Clebsch condition fails on the other. Not yet written as a proof.
- 2026-12-27 20:10 UTC. Dead end: a deficit scan with free neighbours only split long intervals. Repeated with neighbours of length at least 0.3. Short intervals then cost about 0.3 times their length.
- 2026-12-28 06:22 UTC. Prior-work search finished. No public proof or counterexample found. Closest earlier result: the proposers' bound for off >= 1 and on >= 13/8. One-mode check on a grid: rate 0.243633 at off 4.1, on 1.81.

## Proof, 2026-12-28

'''
s=old+s.split('\n\n',1)[1]
open(p,'w').write(s)
q=sys.argv[2]; s=open(q).read()
s=s.replace('(their Sections 7 and 10)','(their Sections 7 and 10). Sections read: 1 to 16 in part, 18 to 20')
s=s.replace('Read: abstract. Maximal growth rate','Read: abstract, Theorem 1.4, Sections 4.4 and 6. Maximal growth rate')
s=s.replace('Read: abstract. Minimum time control of one oscillator.','Read: abstract, Section III with Theorem 2, and equation (48). Duration that grows like a logarithm for one oscillator.')
s=s.replace('Read: abstract. In dimension 4 periodic','Read: abstract and Theorem 3. In dimension 4 periodic')
s=s.rstrip('\n')+'''
8. Marocco et al., arXiv:2601.22283, https://arxiv.org/abs/2601.22283. Read: the squeezing protocol and equation (1). Simultaneous squeezing there needs odd frequency ratios, so the ratio 1:2 is not covered. Not used in the proof.
9. arXiv:1912.10214, https://arxiv.org/abs/1912.10214, and arXiv:1308.6090, https://arxiv.org/abs/1308.6090. Abstracts only. General methods for the maximal exponent and a related problem with an additive control. Not used in the proof.
'''
open(q,'w').write(s)
E
python3 -I /tmp/m.py out/log.md out/sources.md
cat > /tmp/r.py <<'E'
import json,sys
r=dict([setup field],claim="full solution",
title="Yes: log R/T(R) tends to B=0.241177732920..., and T(R)=(log R)/B+O(1) over all measurable controls",
open_part="The boxed equality that the proposal asks to prove or disprove: whether the limit of log R/T(R) over all common measurable controls equals the best rate B of one repeated release and rotation. It is proved, for all controls.",
builds_on="None",
result=("The answer is yes: $\\log R/T(R)$ tends to $B$ as $R$ tends to infinity, with $0.24117773292012<B<0.24117773292013$. "
"More precisely, $(\\log R-0.585)/B\\le T(R)\\le(\\log R)/B+K$ for all $R\\ge1$, with a constant $K$ that does not depend on $R$. "
"The lower bound for $T(R)$ holds for every measurable control with values in $[0,1]$, without any assumption on switchings or singular arcs. "
"The supremum $B$ is attained at one release of duration $S$ with $3.92539280386<S<3.92539280387$ and one rotation of duration $T$ with $1.98241738417<T<1.98241738418$. "
"The proof constructs a bounded function on the torus of pairs of directions. The weighted growth $w\\log r_1+(1-w)\\log r_2$ plus this function increases at rate at most $B$ along every trajectory, with $0.94888344274<w<0.94888344275$. "
"Near the optimal cycle the function is given by exact formulas that are matched along the two switching curves, and elsewhere it is a cubic spline with rational coefficients. "
"The upper bound for $T(R)$ repeats the cycle and corrects the ends in bounded time, because the controls $u=1$ and $u=1/4$ generate the full six-dimensional group."),
checker_note="verify.py checks the certificate in outward rounded interval arithmetic on the whole torus (476708 rectangles, none left uncovered) in about one minute, without rerunning the search, and rejects four wrong inputs. The step from the checked inequalities to the theorem is the written proof.",
sources=[
"X. Zhang and Z. Cui, proposal #10950 and proof.md of two-mode-trap-expansion, commit 174bfedf, https://github.com/DelicateNorman/two-mode-trap-expansion, the question, the candidate cycle and the closest earlier bound",
"Sagi et al., Motional refocusing for trap-off Rydberg gates, arXiv:2608.04812, https://arxiv.org/abs/2608.04812, related open question for common controls with a different end condition",
"A. Agrachev and M. Motta, Lyapunov Exponents of Linear Switched Systems, arXiv:2312.11317, https://arxiv.org/abs/2312.11317, the case of one mode, context only",
"D. Stefanatos, An Exponential Bound in the Quest for Absolute Zero, arXiv:1706.07483, https://arxiv.org/abs/1706.07483, one oscillator, context only",
"I. Morris, Stability with respect to periodic switching laws does not imply global stability under arbitrary switching, arXiv:2510.08074, https://arxiv.org/abs/2510.08074, shows that the equality is not automatic in dimension 4",
"J. Bochi and I. Morris, A Poincare-Bendixson theorem for Bebutov shifts and applications to switched systems, arXiv:2601.05863, https://arxiv.org/abs/2601.05863, result in dimension 3, context only",
"P. Bernard, Existence of C^{1,1} critical sub-solutions of the Hamilton-Jacobi equation on compact manifolds, arXiv:math/0512018, https://arxiv.org/abs/math/0512018, background for the method, not used in the proof",
"Marocco et al., arXiv:2601.22283, https://arxiv.org/abs/2601.22283, simultaneous squeezing for odd frequency ratios, context only"],
software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (checker), scipy 1.16.3 (search and independent test)",
notes=[
"Method: a bounded subsolution on the torus of directions, exact near the optimal cycle, a rational cubic spline elsewhere, checked in interval arithmetic.",
"Hypotheses: frequencies 1 and 2, one common measurable control with values in [0,1], the end condition of the question. No hypothesis on switchings.",
"The strict inequalities are computer checked. The identities on the cycle, the matching along the switching curves, the monotonicity along trajectories and the bounded end corrections are proved by hand in proof.md.",
"Stays open: an explicit constant K, uniqueness of the optimal cycle, other pairs of frequencies.",
"Closest earlier result: Zhang and Cui, proof.md at commit 174bfedf, the bound for all words with off times at least 1 and on times at least 13/8, and existence of the limit.",
"New beyond it: the bound for all measurable controls, the equality itself, and the O(1) error with the explicit constant 0.585 on one side."],
[setup field])
assert len(r['title'])<=110,len(r['title'])
json.dump(r,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
E
python3 -I /tmp/r.py out/summary.json
grep -n -i "abstract\|^13:\|title" /PAPERS/2601.22283.txt | head -4 | cut -c1-150; sed -n 1p /PAPERS/2601.22283.txt
grep -rn ';' out/*.md out/summary.json | cut -c1-120; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|/lvm" out | cut -c1-160; du -sh out; tail -3 work/re/s.log | cut -c1-250; date -u +%T

description:
Restore overwritten entries, write the result file, scan the public folder
````

### TOOL RESULT  2026-12-28T07:24:47

````
5:## Abstract
31:###### Abstract
59:which must be satisfied in order for all three directions to be simultaneously momentum-squeezed. Abstractly, the harmonic condition Eq. ( 1 ) of c
# Three-dimensional squeezing of optically levitated nanospheres
grep: out/src/__pycache__/curv.cpython-312.pyc: binary file matches
grep: out/src/__pycache__/lp2.cpython-312.pyc: binary file matches
grep: out/src/__pycache__/cand.cpython-312.pyc: binary file matches
grep: out/src/__pycache__/cut2.cpython-312.pyc: binary file matches
grep: out/src/__pycache__/loc.cpython-312.pyc: binary file matches
grep: out/src/__pycache__/ipm.cpython-312.pyc: binary file matches
288K	out
r0 it 68 rows 61552 delta 0.006231 m 0.000200 viol [2074, 604, 23] edge 4 12.8
r1 it 69 rows 64257 delta 0.003585 m 0.000200 viol [1269, 407, 0] edge 0 23.2
r2 it 65 rows 65933 delta 0.003350 m 0.000200 viol [88, 88, 0] edge 0 RIG ok False left 22300 bnd [] added [3638, 1324, 0] 47.5
07:24:47
````

### TOOL CALL Bash  2026-12-28T07:24:49

````
command:
cd /WORK/PC-9010950; T=../..//TOOLS; python3 -I $T/list_issues.py PC-9010950 2>&1 | tail -4 | cut -c1-300; python3 -I $T/list_issues.py PC-9010950 --comments 10950 2>&1 | tail -6 | cut -c1-400; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/two-mode-trap-expansion/commits?per_page=5" | grep -E '"sha"|"date"|"message"' | head -12 | cut -c1-160; for i in 2608.04812 2312.11317; do python3 -I $T/list_citing.py $i --grep mode,oscillator,Lyapunov,trap 2>&1 | tail -5 | cut -c1-220; done

description:
Final public issue search and repository follow-up check
````

### TOOL CALL WebSearch  2026-12-28T07:24:50

````
query:
two harmonic modes frequency ratio 1:2 common trap intensity control optimal exponential squeezing rate periodic bang-bang switching joint Lyapunov exponent proof

mode:
standard
````

### TOOL RESULT  2026-12-28T07:25:06

````
0 issue(s) name PC-9010950
0 issue(s) name PC-9010950
[{"sha":"174bfedf696fa000d49cc27a96f29a8f43c59d17","node_id":"C_kwDOWkBUA9oAKDE3NGJmZWRmNjk2ZmEwMDBkNDljYzI3YTk2ZjI5YThmNDNjNTlkMTc","commit":{"author":{"name":
== public issues that name 2608.04812: 0
== papers that cite 2608.04812: 0, 0 with mode/oscillator/lyapunov/trap
== public issues that name 2312.11317: 0
== papers that cite 2312.11317: 4, 0 with mode/oscillator/lyapunov/trap
````

### TOOL RESULT  2026-12-28T07:25:12

````
Web search results for query: "two harmonic modes frequency ratio 1:2 common trap intensity control optimal exponential squeezing rate periodic bang-bang switching joint Lyapunov exponent proof"

Links: [{"title":"Dynamics of entanglement between two harmonic modes in stable and unstable regimes","url":"https://arxiv.org/pdf/1404.4611"},{"title":"arxiv.org","url":"https://arxiv.org/html/2508.00006v1"},{"title":"Fast atomic transport without vibrational heating","url":"https://arxiv.org/pdf/1010.3271"},{"title":"Smooth bang-bang shortcuts to adiabaticity for atomic transport in a moving harmonic trap","url":"https://arxiv.org/pdf/2002.11605"},{"title":"Rapid Lyapunov control of finite-dimensional quantum systems","url":"https://arxiv.org/pdf/1512.02545"},{"title":"Fast transitionless expansions of Gaussian anharmonic traps for cold atoms: bang-singular-bang control","url":"https://arxiv.org/pdf/1401.1352"},{"title":"Shortcuts to adiabaticity for an interacting Bose-Einstein condensate via exact solutions of the generalized Ermakov equation","url":"https://arxiv.org/pdf/2002.03632"},{"title":"Generation of large coherent states by bang–bang control of a trapped-ion oscillator","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4822070/"},{"title":"Transient particle energies in shortcuts to adiabatic expansions of harmonic traps","url":"https://arxiv.org/pdf/1505.03051"},{"title":"Theoretical Study of Classical Dynamics of Electron in Two-Frequency Paul Trap","url":"https://arxiv.org/pdf/2610.38936"}]

The single search did not turn up a source that covers the whole combined problem: a 1:2 two-mode trap, exponential squeezing rate, periodic bang-bang switching, and a joint Lyapunov exponent proof. The results touch on pieces of it.

- **Two-mode trap physics:** One paper studies entanglement between two harmonic modes produced by angular-momentum coupling, in a rotating anisotropic trap or a charged particle in a magnetic field. It reports stable, unstable, and critical regimes that depend on the rotation or field and the trap parameters. exhibits a rich dynamical structure, with stable, unstable and critical regimes according to the values of the rotational frequency or field and trap parameters. It does not address a 1:2 ratio or control.
- **Bang-bang control of trap frequency:** A 2025 arXiv paper reports that the optimal control for a mass in a time-varying harmonic potential is bang-bang and can be solved analytically. We find that the optimal control for this problem is bang-bang, and that its solutions can be derived analytically. This is the closest match to the periodic switching part of your query, though I did not confirm its details.
- **Squeezing-type shortcuts:** Several papers use bang-bang protocols for shortcuts to adiabaticity. One derives switching times for a trap-frequency protocol. Another notes that bang-bang schemes are less robust than inverse-invariant methods against anharmonic perturbations. A perturbation theory analysis shows that, even for the selected discrete times, the bang-bang method is less stable than the inverse invariant method with respect to an anharmonic perturbation of the transporting trap potential.
- **Lyapunov control:** A paper on Lyapunov control of quantum systems discusses high-frequency oscillation in bang-bang Lyapunov control and gives a sufficient condition for it in two-level systems. we present a sufficient condition for two-level quantum systems that high-frequency oscillation phenomena occur in the bang-bang Lyapunov control. This is a different setting from a joint Lyapunov exponent for two coupled modes.

**Suggested next step:** Search separately for "parametric resonance two-mode trap squeezing" or "Floquet stability two-mode squeezing bang-bang" to look for work on the joint exponent proof.


````

### TOOL CALL Bash  2026-12-28T07:25:30

````
command:
cd /WORK/PC-9010950; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -I - out/proof.md <<'E'
import sys
p=sys.argv[1];s=open(p).read();a="With the numbers `off` $=(o_1,o_2,o_3,o_4)$ and `on` $=(n_1,n_2)$ of the certificate,"
assert s.count(a)==1; s=s.replace(a,"With the numbers `off` $=(o_1,o_2,o_3,o_4)$ and `on` $=(n_1,n_2)$ of the certificate (again the nearest doubles),");open(p,'w').write(s)
E
cat >> out/log.md <<'E'
- 07:25 Final public issue search, search of papers citing the two closest papers, one more web search and a look at the repository of the question: nothing gives the result, and the repository has no later commit.
- 07:27 Final run of all checks from the public folder.
E
cat >> notes.md <<'E'
## 07:27 REVIEW LIST (step 3)
- Direction of bounds: log tail [0,.04] is upper and lower (nonneg terms), sin/cos inner factor [0,1], atan |atan t|<=|t|, gap gamma0/gamma1 used as UPPER bound (evaluated farther from centre, monotone by L5/L6 signs), W on boundary LOWER, W-derivative sups UPPER, osc UPPER (cmax-cmin, coefficient hull). Cell half widths only enlarged. All derived in proof sec 7, 10.
- Printed numbers: claim 1 tests exactly the printed digits, claim 4 tests <0.585 (computed .58434). Margins printed are floored.
- PASS meaning: claims 4, 5 say "with the written proof".
- Ends of ranges: R=1 trivial ok, L_j=0 case treated (parabolic, elliptic), u only in [0,1] by affinity, theta=0 handled by torus cells of type 1 (theta1'=0 there when u=0), corners of tube = lateral edges, shared points where one V<W: neighbour kept in U.
- Model: M M^T=diag(R^2,R^-2) gives log R growth in both modes from O^T e1. L_j as in the statement. common u.
- Claim type: full solution, all measurable controls, limit = B. OK.
- Closest: Zhang and Cui commit 174bfedf, in README and summary.json.
E
cat > /tmp/run.sh <<'E'
cd "$1/out"
(python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") &
(python3 -I src/independent_test.py 1 > runs/independent_test_1.log 2>&1; echo "ind1 exit $?") &
(python3 -I src/independent_test.py 2 > runs/independent_test_2.log 2>&1; echo "ind2 exit $?") &
(python3 -I src/independent_test.py 1 nogap > runs/independent_test_nogap.log 2>&1; echo "nogap exit $?") &
(python3 -I src/test_intervals.py > runs/test_intervals.log 2>&1; echo "intervals exit $?") &
wait
E
bash /tmp/run.sh $PWD; grep -c "PASS" out/check_output.txt; tail -2 out/check_output.txt; tail -qn1 out/runs/*.log | cut -c1-200; tail -3 work/re/s.log | cut -c1-260

description:
Run all final checks in parallel and record the review

timeout:
400000
````

### TOOL RESULT  2026-12-28T07:27:07

````
intervals exit 0
verify exit 0
nogap exit 0
ind2 exit 0
ind1 exit 0
7
time 52 s
ALL PASS
PASS largest increase 9.38e-16, tolerance 1e-9 for rounding and table interpolation
PASS largest increase 9.60e-16, tolerance 1e-9 for rounding and table interpolation
FAIL largest increase 1.83e-04, tolerance 1e-9 for rounding and table interpolation
PASS
r5 it 83 rows 77058 delta 0.003256 m 0.000200 viol [5, 0, 0] edge 0 RIG ok False left 624 bnd [] added [453, 171, 0] 110.0
r6 it 84 rows 77687 delta 0.003252 m 0.000200 viol [1, 0, 0] edge 0 RIG ok False left 76 bnd [] added [76, 0, 0] 130.3
r7 it 81 rows 77764 delta 0.003250 m 0.000200 viol [0, 0, 0] edge 0 RIG ok True left 0 bnd [] CERTIFIED 152.1
````

## ASSISTANT  2026-12-28T07:27:11

The search code, run from the public folder, produces a certified spline again in 152 s. Last cleanup and consistency check.

### TOOL CALL Bash  2026-12-28T07:27:15

````
command:
cd /WORK/PC-9010950; rm -rf out/src/__pycache__ out/__pycache__
sed -n 's/^r7.*/&/p' work/re/s.log > out/runs/search_rerun.log
cat >> out/log.md <<'E'
- 07:29 All claims of `verify.py` pass (52 s). Both seeds of the independent test and the interval test pass. The version without matching functions fails with an increase of 1.83e-4 (seed 1). The search was run again from `src/cut4.py` and gave a certified spline after 8 rounds in 152 s (`runs/search_rerun.log`).
E
grep -n "^1\. " out/README.md; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(len(d['title']),d['setup field'],d['claim'],d['title'], '\\\\\\\\' in d['result'], ';' in json.dumps(d))"
grep -rn ';' out/*.md out/summary.json | head -3; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|/lvm" out | head; grep -c 'mid' out/proof.md; python3 -I -c "
s=open('out/proof.md').read();print(s.count('\$')%2, [l for l in s.split('\n') if l.replace('\$\$','').count('\$')%2][:3])"
find out -type f | sort | tr '\n' ' '; du -sh out; ls job.pid wait.json job.done 2>/dev/null; echo "## 07:30 DONE, all deliverables written" >> notes.md

description:
Clean up and run the final consistency checks
````

### TOOL RESULT  2026-12-28T07:27:16

````
15:1. There is a stationary cycle $(S,T)$ in the enclosures above with $L_1=L_2=B(S+T)$, and the weight $w$ of mode 1 satisfies $0.94888344274<w<0.94888344275$.
98 [setup value] full solution Yes: log R/T(R) tends to B=0.241177732920..., and T(R)=(log R)/B+O(1) over all measurable controls False False
23
0 []
out/README.md out/certificate.json out/check_output.txt out/log.md out/proof.md out/summary.json out/runs/independent_test_1.log out/runs/independent_test_2.log out/runs/independent_test_nogap.log out/runs/search_config.json out/runs/search_rerun.log out/runs/test_intervals.log out/sources.md out/src/cand.py out/src/curv.py out/src/cut2.py out/src/cut4.py out/src/independent_test.py out/src/ipm.py out/src/loc.py out/src/lp2.py out/src/test_intervals.py out/verify.py 224K	out
````

## ASSISTANT  2026-12-28T07:27:17

Done.

## USER  2026-12-28T07:38:59

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T07:39:01

````
command:
cd /WORK/PC-9010950; date -u; wc notes_review.md; head -c 14000 notes_review.md; ls -t | head

description:
Read the review
````

### TOOL RESULT  2026-12-28T07:39:01

````
Mon Dec 28 07:39:01 UTC 2026
   89  1977 12230 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, proof.md of github.com/DelicateNorman/two-mode-trap-expansion (one commit, 174bfedf): limit exists, bound for all words with off times >= 1 and on times >= 13/8, and Section 17 names a periodic V on the pair of projective angles as the certificate for a positive answer but says "No such certificate is asserted here."
[setup line removed]

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Model: modes j=1,2, coordinates (x_j, xdot_j/j), M_j' = j[[0,1],[-u,0]]M_j, any measurable 0<=u<=1, jumps allowed, no limit on transient excitation | same model, not narrowed | proof.md section 1 and (2.1) |
| T(R) = infimum duration with M_j M_j^T = diag(R^2, R^-2) for j=1,2 | same end condition | Propositions of sections 8 and 9 use exactly this condition |
| L_j(s,t) = arcosh max{1, abs(cos jt - (js/2) sin jt)}, B = sup over s,t>0 of min(L_1,L_2)/(s+t) | same quantity | section 3 (half traces), section 9 (B = B_*) |
| Prove or disprove lim log R / T(R) = B | settled, proved | Theorem: (log R - 0.585)/B <= T(R) <= (log R)/B + K |
| "Does a single repeated release and rotation achieve the sharp leading rate, allowing endpoint corrections?" | settled, yes | section 9 Proposition (n candidate cycles plus bounded corrections) with the section 8 bound |

No word was narrowed. The limit is R to infinity, the bound holds for every measurable control, no dwell time or switching hypothesis is added.
The frequencies 1 and 2 are the ones in the question. "Full solution" is the right claim type.

## What I checked and how

1. Statement. Same model, same end condition, same L_j and B. Direction of the bounds is right (a bound log R <= B tau + 0.585 gives a lower bound on T(R)).

2. Proof, read line by line.
   - Lemma 1 rederived by hand (both families, both residuals). Correct.
   - Section 3 half traces rederived: cos T - (S/2) sin T = -d and cos 2T - S sin 2T = d with d = (2c^2+1)/(4c-1). Correct.
   - Lemma 3 tested with my own mpmath code (ref/mytest.py, 40 digits): S0(z^a | eta0) = -8e-41, S1(theta^a | kappa0) = 3e-41, closure defect 0, z^a is the expanding eigendirection (defect 5e-41, 1.4e-40), eigenvalues -4.15716049407 and +4.15716049407, half traces -2.19885465085 and +2.19885465085. eta0 = 0.009571161417, kappa0 = -0.08880104293 (proof.md: 0.00957116, -0.08880104).
   - Derivative formulas in the checker (S0_z1, S0_c, S1_t, S1_e, gradients of V0 and V1, the six second-order constants K_11, K_12, K_22 for H_0 and H_1) rederived by hand. All correct.
   - Lemma 10 (monotonicity of Phi for measurable u): cases A and B read in full. The downward jumps at z_1 = l_0 and theta_1 = l_1 are handled by strict monotonicity of z_1 and theta_1 under every control. Overlaps of pieces are handled by the maximum. I found no gap.
   - Lemma 11 and the section 9 Proposition: Lie algebra computed by hand ((E,2E), (E^T,2E^T), (H,4H), (E,8E), then components, rank 6). Periods 2 pi and 4 pi make the reachable set a group. Product order and the signs epsilon_j^n are right.
   - Proposition of section 8: M_j = diag(R,1/R) O_j, start vector O_j^T e_1, G grows by log R. Correct. The L_j = 0 cases are covered.

3. Checker.
   - Ran `python3 -I verify.py` in a copy (ref/run). Exit 0, ALL PASS, 52 s. Output identical to check_output.txt except the time line (476708 cells, 379050 strict, 9279 tube, 0 uncovered).
   - Not circular: claims 2 to 4 are interval inequalities on the shipped certificate, the search is not rerun, four negative controls are rejected.
   - Independent numbers (my code, no code shared):
     - c* = 0.400095509069061, S = 3.9253928038653, T = 1.9824173841702, B = 0.2411777329201232, w = 0.948883442749. L_1/(S+T) and L_2/(S+T) from the definition both equal 0.2411777329201232. All inside the claimed enclosures.
     - 
[... 8397 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:39:08

The review has no fatal problem and six minor ones. I am reading the proposers' Section 17 before citing it, and rechecking the proposal's status.

### TOOL CALL Bash  2026-12-28T07:39:11

````
command:
cd /WORK/PC-9010950; sed -n 372,391p dl/repo/proof.md; T=../..//TOOLS; python3 -I $T/list_issues.py PC-9010950 2>&1 | tail -3 | cut -c1-300; python3 -I $T/list_issues.py PC-9010950 --comments 10950 2>&1 | tail -8 | cut -c1-500; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/two-mode-trap-expansion/commits?per_page=5" | python3 -I -c "
import json,sys;d=json.load(sys.stdin);print([(c['sha'][:8],c['commit']['author']['date']) for c in d] if isinstance(d,list) else d)"
grep -n "atan" out/src/test_intervals.py | cut -c1-240; sed -n 72,74p out/verify.py; grep -n "Section 8\|one bounded function\|Arc tangent\|Sections read\|No accuracy" out/*.md | cut -c1-330; tail -4 out/log.md | cut -c1-150

description:
Read Section 17, recheck public status, locate the passages to change
````

### TOOL RESULT  2026-12-28T07:39:13

````
## 17. What to verify

**For a negative answer.** Give positive rational off/on durations in chronological order. Multiply the two corresponding lists and check for each $j$ that
$$
        |\operatorname{tr} W_j|/2 > \cosh(B\ell).
$$
This is sufficient, and some such list must exist if $A>B$. One may instead violate the supporting inequality of §§7 and 10. In particular a strict violation of the two-rate test needs no proof that the proposed word is optimal.

The auxiliary checker **word.py** uses real balls. It accepts only a strict two-rate excess; a failed comparison is inconclusive. It uses the fixed root bracket of §10, so extremely close calls may also require refining the benchmark. A premature rounding of $B$ downwards can produce a false discovery.

**For a positive answer.** Control every finite list, including products with very short intervals. Sections 6–7 explain why this covers measurable controls. One option would be a bounded function on the pair of projective angles whose change compensates excess weighted growth along both extreme flows. For example, if a continuously differentiable periodic $V$ satisfies
$$
 w g_1+(1-w)g_2+\sum_{j=1}^2 \partial_j V\,\dot\theta_j\le B
$$
pointwise for $u=0,1$, with $g_j=j(1-u)\sin\theta_j\cos\theta_j$ and $\dot\theta_j=-j(\sin^2\theta_j+u\cos^2\theta_j)$, it holds by affinity for all settings. Integrate on repetitions, choosing maximizing initial directions separately, and divide by total time. No such certificate is asserted here.

For the present partial results check the exact reachability argument, the compactness step, and the matrix and interval reductions separately. Sampling the period lengths is not a validation of the universal bounds.

\newpage

0 issue(s) name PC-9010950
0 issue(s) name PC-9010950
[('174bfedf', '2026-12-27T19:12:27Z')]
12:x = np.r_[rng.uniform(-9, 9, 2000), np.exp(rng.uniform(-30, 30, 1000)), 0., 1e10, -1e10]; chk('atan', atan(I(x)), [mp.atan(v) for v in M(x)]); chk('arccot', arccot(I(x)), [mp.pi/2 - mp.atan(v) for v in M(x)])
17:chk('sin wide', sincos(J)[0], [mp.sin(v) for v in M(t)]); chk('cos wide', sincos(J)[1], [mp.cos(v) for v in M(t)]); chk('atan wide', atan(J), [mp.atan(v) for v in M(t)]); chk('sq wide', J.sq(), [v*v for v in M(t)])
def _atanpt(x):
    y = np.arctan(x); s, c = sincos(I(y)); t = (I(x)*c - s)/(c + I(x)*s); return I(y) + pm(t.mag())
def atan(a): return I(_atanpt(a.lo).lo, _atanpt(a.hi).hi)
out/README.md:11:The state is the pair of directions of a vector in each mode, a point of a torus. We construct one bounded function on this torus such that a weighted sum of the two logarithmic growths plus this function never increases faster than $B$. Near the candidate cycle the function is given by exact formulas. Elsewhere
out/proof.md:15:**Method.** The upper bound for the rate comes from one bounded function $\bar V$ on the torus of pairs of directions. Along every trajectory, a weighted sum of the two logarithmic growths plus $\bar V$ increases at rate at most $B$. The function is explicit. Near the optimal cycle it is given by closed formulas 
out/proof.md:201:*Proof of the theorem.* The cycle $(S,T)$ has $L_1=L_2=B_*(S+T)$, so $B\ge B_*$. With Section 8, $B=B_*$ and the supremum is attained at $(S,T)$. The two propositions give the two bounds for $T(R)$. Divide by $\log R$ and let $R\to\infty$. $\square$
out/proof.md:211:*Arc tangent.* With $y$ the library value, $\arctan x-y=\arctan\tau$, $\tau=\frac{x\cos y-\sin y}{\cos y+x\sin y}$, and $|\arctan\tau|\le|\tau|$. No accuracy of the library is assumed.
out/proof.md:221:The question, the candidate pair, its weight, the existence of the limit and the inequality for all words with off times at least $1$ and on times at least $13/8$ are due to the authors of the question (Zhang and Cui, `proof.md` of the repository two-mode-trap-expansion, commit 174bfedf). They state "We do not r
out/sources.md:3:1. X. Zhang and Z. Cui, public proposal #10950 and `proof.md` of the repository two-m
[... 737 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:39:40

````
command:
cd /WORK/PC-9010950; cat > /tmp/rev.py <<'E'
import sys,json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/verify.py',[("""    y = np.arctan(x); s, c = sincos(I(y)); t = (I(x)*c - s)/(c + I(x)*s); return I(y) + pm(t.mag())
""","""    y = np.arctan(x); s, c = sincos(I(y)); q = c + I(x)*s      # q > 0 and |y| <= 2 give |atan(x) - y| < pi/2
    if not (np.all(np.abs(y) <= 2) and np.all(q.lo > 0)): raise ValueError('atan: library value too far off')
    t = (I(x)*c - s)/q; return I(y) + pm(t.mag())
""")])
sec17='Their Section 17 names a bounded function on the pair of projective angles, satisfying a pointwise inequality for $u=0$ and $u=1$, as one option to certify a positive answer, and adds "No such certificate is asserted here."'
ed('out/proof.md',[
("$\\tau=\\frac{x\\cos y-\\sin y}{\\cos y+x\\sin y}$, and $|\\arctan\\tau|\\le|\\tau|$. No accuracy of the library is assumed.",
 "$\\tau=\\frac{x\\cos y-\\sin y}{\\cos y+x\\sin y}$, and $|\\arctan\\tau|\\le|\\tau|$. The first identity needs $|\\arctan x-y|<\\pi/2$. The program tests this for every value it uses. It requires $|y|\\le2$ and a positive lower bound for $\\cos y+x\\sin y=\\cos(\\arctan x-y)/\\cos(\\arctan x)$, and stops with an error otherwise. The first condition gives $|\\arctan x-y|<\\pi/2+2<3\\pi/2$, and the second then leaves only $|\\arctan x-y|<\\pi/2$. Nothing else is assumed about the library value."),
("Define $\\bar V(x)=\\max\\big(\\{W(x)\\}\\cup\\{V_{(i)}(x):x\\in P_i\\}\\big)$ on $\\mathbb T$. It is bounded, and (computer, Claim 4) $\\sup\\bar V-\\inf\\bar V<0.585$.",
 "Define $\\bar V(x)=\\max\\big(\\{W(x)\\}\\cup\\{V_{(i)}(x):x\\in P_i\\}\\big)$ on $\\mathbb T$. It is bounded, and (computer, Claim 4) $\\sup\\bar V-\\inf\\bar V<0.585$.\n\n**$\\bar V$ is not continuous.** It can jump across the segments $z_1=\\ell_0$ and $\\theta_1=\\ell_1$ inside the tube, where the potential changes from $\\hat V_0$ to $V_0\\le\\hat V_0$ and from $\\hat V_1$ to $V_1\\le\\hat V_1$. This is harmless. For every control $z_1$ is strictly increasing and $\\theta_1$ strictly decreasing at these segments, so a trajectory crosses each of them in one direction only, and in that direction $\\bar V$ can only drop. The argument below needs that $\\bar V$ is bounded and that $\\Phi$ does not increase. It does not need continuity."),
("The use of a periodic function on directions for one mode is in their Section 8.",
 "The use of a periodic function on directions for one mode is in their Section 8. "+sec17+" The function $\\bar V$ is a certificate of this kind. It differs from their example, a continuously differentiable function, because it is only piecewise smooth and has the downward jumps described in Section 8 above."),
])
ed('out/README.md',[
("Elsewhere it is a cubic spline with rational coefficients (`certificate.json`).","Elsewhere it is a cubic spline with rational coefficients (`certificate.json`). The function is not continuous. It has jumps on two short segments, which every trajectory crosses in one direction only, and in that direction the function drops. Such drops only help the bound."),
("The question comes from Zhang and Cui (`proof.md`","The question comes from Zhang and Cui (proposal #10950 and `proof.md`"),
("They write \"We do not resolve the boxed equality.\"","They write \"We do not resolve the boxed equality.\" "+sec17+" The function constructed here is a certificate of this kind."),
])
ed('out/sources.md',[("Sections read: 1 to 16 in part, 18 to 20","Sections read: 1 to 20, some in part")
 ,('Quoted: "We do not resolve the boxed equality."','Section 17 names a bounded function on the pair of projective angles as one option to certify a positive answer, which is the kind of certificate given here. Quoted: "We do not resolve the boxed equality." (Section 1 or 3) and "No such certificate is asserted here." (Section 17).')])
r=json.load(open('out/summary.json'))
r['builds_on']="Proposal #10950 (Zhang and Cui): the question, the candidate cycle, its weight, and the idea in Section 17 of their proof.md that a bounded function on the pair of directions would certify a positive answer. No other earlier submission exists."
n=r['notes']; assert n[4].startswith('Closest')
n[4]+=" Their Section 17 names a bounded function on the pair of projective angles as one option for a positive answer and says \"No such certificate is asserted here.\" This result supplies a certificate of this kind."
n[0]+=" The function is not continuous. On two segments it jumps, and every trajectory crosses them in the direction in which it drops."
r['sources'][0]=r['sources'][0].replace("and the closest earlier bound",", the closest earlier bound and the suggestion of a certificate on the pair of directions (Section 17)").replace("cycle ,","cycle,")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
grep -n "We do not resolve" dl/repo/proof.md | cut -c1-20; sed -n 5,31p dl/repo/proof.md | grep -c "We do not resolve"
python3 -I /tmp/rev.py && sed -i 's/(Section 1 or 3) and/(Section 1) and/' out/sources.md
# extra test points for the arc tangent, near library extremes
sed -i "s/0., 1e10, -1e10\]; chk('atan'/0., 1e10, -1e10, 1e15, -1e15, 1e300, -1e300, 5e-324]; chk('atan'/" out/src/test_intervals.py
bash /tmp/run.sh $PWD
diff <(grep -v '^time' out/check_output.txt) <(grep -v '^time' <(tail -n +1 /dev/null; cat ref/run/check_output.txt 2>/dev/null || cat out/check_output.txt)) && echo same
tail -n2 out/check_output.txt; tail -qn1 out/runs/{ind,test}*.log | cut -c1-120
curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "$(grep -oE 'https://github.com/[^ )"]*/(issues|discussions)/10950' -r input | head -1 | cut -d: -f2- | sed 's#https://github.com#https://api.github.com/repos#')" | python3 -I -c "
import json,sys;d=json.load(sys.stdin);print({k:d.get(k) for k in('number','state','comments','updated_at','message')},[l['name'] for l in d.get('labels',[])])"
date -u +%T

description:
Apply all review fixes, rerun every check in parallel, recheck proposal status

timeout:
300000
````

### TOOL RESULT  2026-12-28T07:41:15

````
28:The right side us
1
intervals exit 0
verify exit 0
nogap exit 0
ind1 exit 0
ind2 exit 0
same
time 52 s
ALL PASS
PASS largest increase 9.38e-16, tolerance 1e-9 for rounding and table interpolation
PASS largest increase 9.60e-16, tolerance 1e-9 for rounding and table interpolation
FAIL largest increase 1.83e-04, tolerance 1e-9 for rounding and table interpolation
PASS
Traceback (most recent call last):
  File "<string>", line 2, in <module>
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
07:41:15
````

### TOOL CALL Bash  2026-12-28T07:41:22

````
command:
cd /WORK/PC-9010950; ls ref/run runs 2>/dev/null | head -20; grep -v '^time' out/check_output.txt | md5sum; for f in ref/run/check_output.txt ref/run/out/check_output.txt runs/verify_rerun.log; do [ -f $f ] && echo $f && grep -v '^time' $f | diff - <(grep -v '^time' out/check_output.txt) | head -5; done
python3 -I -c "
import json;d=json.load(open('input/problem.json'));print({k:v for k,v in d.items() if 'url' in k.lower() or 'repo' in k.lower()})"; grep -rhoE "github\.com/[A-Za-z0-9_./-]*10950" input | sort -u | head; grep -nE "github|repos/|api" ../..//TOOLS/list_issues.py | head -5 | cut -c1-160
cat > /tmp/at.py <<'E'
import sys,importlib.util,numpy as np
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
o=np.arctan
for sh in (1.0,1.7,3.0,-3.0,6.28):
    v.np.arctan=lambda x: o(x)+sh
    try: r=v.atan(v.I(np.array([0.3]))); print(sh,'accepted, encloses:',bool(r.lo[0]<=o(.3)<=r.hi[0]))
    except ValueError as e: print(sh,'rejected')
E
python3 -I -B /tmp/at.py out/verify.py

description:
Compare output with the reviewer's run, test the new guard, find the proposal address
````

### TOOL RESULT  2026-12-28T07:41:22

````
runs:
V_200_1_1.npy
V_200_2_3.npy
V_400_2_3.npy
d1.log
d2.log
d3.log
d4.log
e1.log
e2.log
e3.log
e4.log
ext.log
g200.log
g400.log
g400_1.log
h160.log
h240.log
h400.log
pot_160_1.npz
af65bfcbe339384a2d31b74639384094  -
{}
15:    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
34:    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept: application/vnd.github+json",
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
1.0 accepted, encloses: True
1.7 rejected
3.0 rejected
-3.0 rejected
6.28 rejected
````

## ASSISTANT  2026-12-28T07:41:25

The earlier "same" line compared the output with itself, because the reviewer's run is not in this folder. I am comparing with the numbers recorded in the review and in my first run instead.

### TOOL CALL Bash  2026-12-28T07:41:33

````
command:
cd /WORK/PC-9010950; grep -E "cells examined|lower bound|osc|largest" out/check_output.txt | cut -c1-170
R=$(grep -E "^REPO" ../..//TOOLS/list_issues.py | grep -oE '[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+'); curl -sL -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/$R/issues/10950" | python3 -I -c "
import json,sys;d=json.load(sys.stdin);print({k:d.get(k) for k in('number','state','comments','updated_at','message')},[l['name'] for l in d.get('labels',[])])"
cat >> out/log.md <<'E'
- 07:39 Independent review received: no fatal problem, six minor points.
- 07:41 Review points handled. (1) Section 17 of the proposers' `proof.md` is now cited: it names a bounded function on the pair of directions as one option to certify a positive answer. (2) The arc tangent routine of `verify.py` now tests that the library value is less than $\pi/2$ away from the true value, and Section 10 of `proof.md` derives why the test is enough. (3) README and Section 8 of `proof.md` say that the function is not continuous and why its jumps are harmless. (4) `summary.json` names the proposal in `builds_on`. (5) Public status of the proposal and its repository checked again: no new commit and no issue on the question. (6) Thin margins: no change needed, neither $B$ nor the certificate was rounded.
- 07:41 All checks run again after the change. `verify.py` passes all claims in 52 s with the same counts and margins as before. The independent test (two seeds) and the interval test, now with arc tangent arguments up to 1e300, pass. The version without matching functions fails, as intended. With a deliberately shifted library arc tangent, shifts of 1.7 and more are rejected, and a shift of 1.0 still gives a correct enclosure.
E
cat >> notes.md <<'E'
## 07:43 REVISION after notes_review.md: all 6 minor points handled (Section 17 cited, atan guard + derivation, jumps explained, builds_on names #10950, status rechecked, margins no action). Checks rerun, ALL PASS. On the day of posting: recheck proposal status and proposer repo (review point 5).
E
rm -rf out/src/__pycache__ out/__pycache__
grep -rn ';' out/*.md out/summary.json | head -3; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|user|/lvm" out | head -3
python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(len(d['title']),d['setup field'],d['claim'],'|',d['builds_on'],'|',d['sources'][0])
for f in('out/proof.md','out/README.md'):
  s=open(f).read();print(f,[l[:80] for l in s.split('\n') if l.replace('\$\$','').count('\$')%2])"

description:
Compare numbers, recheck proposal, update log, run final consistency checks
````

### TOOL RESULT  2026-12-28T07:41:34

````
ok   OFF lateral 0 lower bound of W-V: 5.13e-03 on 33016 boxes
    ok   ON lateral 0 lower bound of W-V: 1.19e-04 on 51392 boxes
    ok   OFF lateral 1 lower bound of W-V: 1.40e-04 on 30688 boxes
    ok   ON lateral 1 lower bound of W-V: 3.13e-03 on 52072 boxes
    ok   Gamma_a unshared lower bound of W-V: 3.14e-03 on 1911 boxes
    ok   Gamma_b unshared lower bound of W-V: 1.63e-04 on 11097 boxes
    cells examined 476708, W is a strict subsolution on 379050, tube cells 9279, uncovered 0, levels 5
    sanity test in floating point (no proof): 20000 random words, largest weighted rate 0.241177191, largest smaller rate 0.241166033
{'number': 10950, 'state': 'open', 'comments': 1, 'updated_at': '2026-12-27T19:22:26Z', 'message': None} ['type:problem', 'needs-review']
98 [setup value] full solution | Proposal #10950 (Zhang and Cui): the question, the candidate cycle, its weight, and the idea in Section 17 of their proof.md that a bounded function on the pair of directions would certify a positive answer. No other earlier submission exists. | X. Zhang and Z. Cui, proposal #10950 and proof.md of two-mode-trap-expansion, commit 174bfedf, https://github.com/DelicateNorman/two-mode-trap-expansion, the question, the candidate cycle, the closest earlier bound and the suggestion of a certificate on the pair of directions (Section 17)
out/proof.md []
out/README.md []
````

## ASSISTANT  2026-12-28T07:41:36

Done.
