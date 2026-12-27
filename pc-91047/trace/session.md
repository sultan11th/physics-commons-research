# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91047. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T01:05:11 to 2026-12-27T01:46:06.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T01:05:11

[Instruction text removed. It starts the work on PC-91047 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T01:05:14

````
command:
cd /WORK/PC-9009131; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; head -c 7000 notes_plan.md; python3 -I /TOOLS/list_issues.py PC-9009131 | head -30

description:
List folder, read the plan, check public issues
````

### TOOL RESULT  2026-12-27T01:05:14

````
Sun Dec 27 01:05:14 UTC 2026
.:
total 168
drwxrwxr-x   7 user user  4096 Dec 27 01:05 .
drwxrwxr-x 716 user user 36864 Dec 27 01:05 ..
drwxrwxr-x   2 user user  4096 Dec 26 19:38 __pycache__
-rw-rw-r--   1 user user  2044 Dec 26 19:44 bign.py
-rw-rw-r--   1 user user  6767 Dec 26 19:47 notes_statement.md
-rw-rw-r--   1 user user  8854 Dec 26 20:04 code_search.md
-rw-rw-r--   1 user user   642 Dec 26 19:38 dbg.py
drwxrwxr-x   4 user user  4096 Dec 26 20:05 dl
-rw-rw-r--   1 user user  1840 Dec 26 19:38 edge_split.py
drwxrwxr-x   2 user user  4096 Dec 26 19:33 input
-rw-rw-r--   1 user user   836 Dec 26 19:39 kernel.py
-rw-rw-r--   1 user user  2903 Dec 26 19:36 opt.py
drwxrwxr-x   2 user user  4096 Dec 26 19:47 out
-rw-rw-r--   1 user user   627 Dec 26 19:44 phase.py
-rw-rw-r--   1 user user  4812 Dec 26 19:47 notes_plan.md
-rw-rw-r--   1 user user  6585 Dec 26 20:10 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 26 20:08 runs
-rw-rw-r--   1 user user  1017 Dec 26 19:38 scan.py
-rw-rw-r--   1 user user  1181 Dec 26 19:46 sparse.py
-rw-rw-r--   1 user user  1476 Dec 26 19:45 tail.py

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 26 19:33 .
drwxrwxr-x 7 user user 4096 Dec 27 01:05 ..
-rw-rw-r-- 1 user user    2 Dec 26 19:33 accepted_results.json
-rw-rw-r-- 1 user user 6532 Dec 26 19:33 problem.json
-rw-rw-r-- 1 user user  855 Dec 26 19:33 proposal_comments.md
-rw-rw-r-- 1 user user 8873 Dec 26 19:33 proposal_issue.md
-rw-rw-r-- 1 user user   69 Dec 26 19:33 related_index.md
-rw-rw-r-- 1 user user    2 Dec 26 19:33 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 26 19:47 .
drwxrwxr-x 7 user user 4096 Dec 27 01:05 ..
-rw-rw-r-- 1 user user 1634 Dec 26 20:10 log.md
-rw-rw-r-- 1 user user 1890 Dec 26 20:10 sources.md
   76  1283  6767 notes_statement.md
   67   249  8854 code_search.md
   76   864  4812 notes_plan.md
   45  1104  6585 notes_literature.md
    0     1     2 input/accepted_results.json
    8   709  6532 input/problem.json
   14   140   855 input/proposal_comments.md
  109   961  8873 input/proposal_issue.md
    1    12    69 input/related_index.md
    0     1     2 input/related_issues.json
  538  7376 55847 total
[setup line removed]

# Main target (the whole question)

Theorem to prove. c_n converges, and its limit is b_2, the unique real root of

  int_0^infinity e^{-b u} (u-2)/Gamma(u) du = 0,   b_2 = -0.0583328181207064623...

So c_n does not tend to b_* - log 2 = 0.72635. Two shared channels beat the alternating split by 0.7846831 in the constant.
Note that b_* solves the same equation with u-1 in place of u-2, since 1/Gamma(u-1) = (u-1)/Gamma(u).

# What counts as settled

Both directions, for arbitrary real couplings and all n to infinity:
- liminf c_n >= b_2 (converse).
- limsup c_n <= b_2 (construction on growing spectra).
Together they give convergence, the value, and the answer "no" to the "in particular" part.

# Routes

Route A (preferred). Limit model at the spectral edge.
1. Along a subsequence with c = lim c_n < b_2, pole distances and scaled widths converge near the edge. ROUTINE. The compactness bounds are in
   the proposers' note, Sections 11 and 12. They should be re-proved in our text.
2. First pole distance satisfies r_1 <= 2 in the limit. KNOWN from phase counting (note, Section 12), and short to re-prove.
3. Limit identity (c - d/dv)F 
[... 3624 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T01:05:15

````
command:
cd /WORK/PC-9009131; head -c 9000 notes_statement.md; echo; echo ======; head -c 9000 notes_literature.md

description:
Read the brief and prior-work notes
````

### TOOL RESULT  2026-12-27T01:05:15

````
# Brief for PC-9009131

## Exact statement
n >= 3, e = (n-1)/2, D = diag(-e, 1-e, ..., e), H = D - i V V^T, V real n x r, r = 1, 2. No bound on V.
alpha_{n,r} = sup_V min_{lambda in spec(H)} (-Im lambda). Repeated poles allowed. c_n = pi/alpha_{n,2} - log n (natural log).
Question: "Does c_n converge, and what is its limit?" If not, find liminf and limsup. "In particular, do both equal b_* - log 2", where b_* is the
unique positive root of int_0^inf e^{-bu}/Gamma(u-1) du = 0.
Success: constructions on growing spectra AND converse bounds for arbitrary real couplings, including unbounded strengths and coalescing poles.
A finite example alone does not count.

## Claimed answer
c_n -> b_2 = -0.0583328181207064623453..., root of int_0^inf e^{-bu}(u-2)/Gamma(u) du = 0.
Uniqueness: e^{2b} times the integral has derivative -int (u-2)^2 e^{-b(u-2)}/Gamma(u) du < 0.
Gap to the split: b_* - log 2 - b_2 = 0.7846830838.

## The bar
gamma-1 <= liminf <= limsup <= b_*-log 2 (dl/note/proof.tex, Sections 11 to 13). b_* = 1.41949744627222884371536.

## Notation at the upper edge
Level k (k = 0, 1, ...) sits at v = -k, where z = e + v. Poles: distance rho_j from e, width eta_j = a h_j, h_j >= 1, a = min width.
g(v) = 1/Gamma(v). After division by n^v Gamma(n), Q(e+v) -> g(v).
Phase Phi(v) = sum_j arg(v + rho_j + i eta_j), for v = -m it satisfies m pi <= Phi <= (m+1) pi (note, eq. (8)).

## Converse (liminf c_n >= b_2), sketch to be written in full
Suppose c = lim c_n < b_2 along a subsequence, with near-optimal V_n.
1. a log n -> pi, max theta_j = O(a), rho_j <= j + 4 sqrt j + 5, limsup rho_j <= j+1 (note, Sections 11, 12). Hence for fixed j, rho_j is
   bounded below by a positive constant and h_j is bounded. Pass to limits r_j, h_j. In particular 0 < r_1 <= 2.
2. F = limit of normalised |P| with real zeros -r_j. B = Im P. For v > -r_1:
   -B/(a |norm|) -> Bhat = F * lim (pi - Phi(v))/a = F * (c - F'/F - sum (h_j-1)/(v+r_j) - const>=0).
   So (c - d/dv)F = Bhat + G, G = F * (sum (h_j-1)/(v+r_j) + const) >= 0 on (-r_1, inf). Fix the overall sign of P with care.
3. e^{-cv}F(v) -> 0 as v -> inf, since F'/F -> -inf like -log v. So F(v) = int_0^inf e^{-cu}(Bhat+G)(u+v) du.
   At v = -r_1 the left side is 0, so int_0^inf e^{-cu} Bhat(u-r_1) du <= 0.
4. B_n/Q_n = sum_k |V_k|^2/(z-d_k). In the limit Bhat = g(v) (sum_k p_k/(v+k) + p_inf), p >= 0, not all zero (F > 0 at v = 1).
   Check that the mass cannot blow up: evaluate at v = 1. The scale of P relative to Q must be divided out, only signs matter.
5. Kernel lemma. F_k(-t) = int_0^inf e^{-cu} g(u-t)/(u-t+k) du > 0 for c < b_2, 0 <= t <= 2, all k, also k = inf (no denominator).
   Proof: d/dt [e^{ct} F_k(-t)] = e^{ct} g(-t)/(k-t). g(-t) < 0 on (0,1), > 0 on (1,2). So the minimum over [0,2] is at
   - k = 0: endpoints. t=0: int e^{-cu} g(u)/u > 0. t=2: int e^{-cu}(u-1)/Gamma(u) > 0 for c < b_*.
   - k = 1: t = 2, value int e^{-cu}(u-2)/Gamma(u), > 0 exactly for c < b_2. This is where b_2 comes from.
   - k >= 2 and inf: t = 1, value int e^{-cu}(u-1)/(Gamma(u)(u+k-1)). Times e^c it decreases in c. Positivity for k implies it for k+1, because
     (u+k-1)/(u+k) increases and the sign change is at u = 1. So only k = 2 at c = b_2 needs a certificate (threshold in c is 0.955222).
   Steps 3 to 5 contradict each other, so c >= b_2.

## Construction (limsup c_n <= b_2), sketch
Rows of V supported on one channel each, so H splits into two one-channel blocks with level sets S_1, S_2. For a set S with polynomial Q_S, if
f = sec(aD)Q_S has only real zeros then width exactly a is realised (note, Section 5, valid for any simple real level set).
Edge limit for a fixed set S: (b - d/dv)F = g_S, F(v) = int_0^inf e^{-bu} g_S(u+v) du, and c = b(S_1) + b(S_2) when g_1 g_2 = g.
Since d/dt[e^{bt}F(-t)] = e^{bt} g_S(-t), F is real-rooted when (-1)^k F(-s_k) >= 0 at all levels s_0 < s_1 < ... of S.
- S_2 = {1+Mj}: g_2 = 1/Gamma((v+1)/M), b(S_2) = b_*/M exactly by scaling.
- S_1 = the rest: g_1 = g/g_2. As M -> inf, g_1 -> g/
[... 9359 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T01:05:18

````
command:
cd /WORK/PC-9009131; cat out/log.md out/sources.md; cat input/proposal_comments.md; ls -R dl | head -40; wc dl/*/* 2>/dev/null; grep -n '\\section\|\\subsection\|begin{\(lemma\|theorem\|proposition\)' dl/note/proof.tex; python3 -I -c "
import json;d=json.load(open('input/problem.json'));print(d.keys() if isinstance(d,dict) else d)
print({k:(v if len(str(v))<300 else str(v)[:3000]) for k,v in d.items()})"

description:
Show log, sources, note structure, and problem entry
````

### TOOL RESULT  2026-12-27T01:05:19

````
- Sat Dec 26 19:33:57 UTC 2026 read problem entry, comments and index. No posted solution. Start full preparation.
- Sat Dec 26 19:36:16 UTC 2026 read the proposers' note. Upper bound comes from the alternating split, lower bound from phase counting. Start finite-n optimisation.
- Sat Dec 26 19:38:16 UTC 2026 finite-n optimum beats the split clearly (n=24: 0.359 against 0.899). Derived the n to infinity edge model. Test non-alternating splits in it.
- Sat Dec 26 19:39:59 UTC 2026 candidate limit: root of int exp(-bu)(u-2)/Gamma(u) du = 0, from split with S2={1}. Found converse idea through positive kernels. Test both.
- Sat Dec 26 19:42:57 UTC 2026 b_2=-0.0583328181207. Kernel positivity holds on the grid, with equality only at k=1, t=2. First large-n sign test used bad sample points, rerun with points inside gaps.
- Sat Dec 26 19:45:31 UTC 2026 sign test fixed, alternating split tends to its known limit. Simple family with S2={1}+far levels is worse on a coarse grid. Check it in the exact edge model with fine b scan.
- Sat Dec 26 19:47:14 UTC 2026 alternating-tail family fails for M >= 10. Equally spaced second block {1+Mj} gives constants that tend to -0.05833. Converse sketch complete, construction needs a balance step far from the edge. Decision: attempt.
- Sat Dec 26 20:10:05 UTC 2026 prior-work search finished. Papers, citing papers, public issues, thesis indexes, GitHub, Zenodo and recent preprints searched. No source gives the limit or a bound better than the proposers' note. Nearest mathematics is arXiv 2612.00388, with a different functional. No matching thesis was found by title, and none was opened.
# Sources opened

- Problem proposal, issue 9131 (local copy). Statement and best known bounds.
- Proposers' note, https://github.com/DelicateNorman/two-channel-decay-widths/blob/2092b5e6e12b4b06e727a6df19bdcf52d1d54d33/proof.tex . Inverse criterion, one-channel expansion, phase count, bounds on c_n. README.md, audit.md (last part) and examples.json of the same commit were also looked at.
- https://arxiv.org/abs/quant-ph/9804020 , abstract. One-channel picket fence background.
- https://arxiv.org/abs/1805.03153 , abstract. Equally spaced spectrum with all-to-all imaginary coupling.
- https://arxiv.org/abs/math/0602033 , abstract. Inverse spectral theory with rank-one imaginary part.
- Two web searches for a stronger two-channel result. Nothing relevant found.

## Added by the prior-work search (2026-12-26)

- https://arxiv.org/abs/quant-ph/9804020 , Section 3.2 now read. One channel, equal couplings, finite N, logarithmic width bound in Eq. (42).
- https://arxiv.org/abs/1805.03153 , Appendix A now read. Widths for one channel with equal couplings on an infinite equally spaced spectrum.
- https://arxiv.org/abs/2302.07018 , Section 5.3 with Theorem 5.4. A special rank-two perturbation, no extremal problem.
- https://arxiv.org/abs/2612.00388 , Theorems 1.3, 1.4 and 9.1. Largest defect of P + iQ for a prescribed real part P. Different functional, zero for polynomials.
- https://arxiv.org/abs/2612.23365 , abstract only. Strip-narrowing differential operators.
- https://arxiv.org/abs/2608.19240 , abstract and headings. Real-rootedness of cos(wD)F need not be monotone in w.
- https://arxiv.org/abs/2612.29484 , https://arxiv.org/abs/nucl-th/9805029 and https://arxiv.org/abs/2609.13496 , abstracts and headings. Related motivation only.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8965 , statement. Two point dampers on a string, a different problem.
# Comments on proposal #9131 (1)

## Schuture, 2026-12-26T13:51:19Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program to
[... 5779 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T01:05:19

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-9009131 --comments 9131 | head -40

description:
Check comments on the proposal issue
````

### TOOL RESULT  2026-12-27T01:05:20

````
0 issue(s) name PC-9009131
Shell cwd was reset to /WORK/PC-9009131
````

### TOOL CALL Bash  2026-12-27T01:05:22

````
command:
cd /WORK/PC-9009131; python3 -I /TOOLS/list_issues.py --comments 9131 PC-9009131 2>&1 | head; sed -n '40,392p' dl/note/proof.tex

description:
Read the proposers' note
````

### TOOL RESULT  2026-12-27T01:05:23

````
Schuture, 2026-12-26T13:51:19Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

Schuture, 2026-12-27T01:04:48Z
  Thank you for proposing this problem. It has been accepted as PC-91047 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #9131
\[
 \boxed{\displaystyle
 \gamma-1\ \le\ \liminf_{n\to\infty}\Big(\frac{\pi}{\two}-\log n\Big)
 \ \le\ \limsup_{n\to\infty}\Big(\frac{\pi}{\two}-\log n\Big)
 \ \le\ \bst-\log 2}
\]
where $\bst=1.419497446272\ldots$ is determined by a one-channel edge problem. The upper endpoint is $0.726350265712\ldots$. The split loses at four, five and six modes. We do not know whether it also loses at constant order as $n\to\infty$.

\begin{center}\includegraphics[width=.985\linewidth]{widths.png}\end{center}
The left panel shows the poles of two four-mode designs. Lines connect corresponding points schematically. The right panel shows how the best one-channel width approaches its asymptotic law.

\page{1 \quad Model, question and results}
Put $e=(n-1)/2$ and $D=\operatorname{diag}(-e,1-e,\ldots,e)$. Let the mode amplitudes evolve by
\[
 \ii\dot u=H u,\qquad H=D-\ii VV^\top,\qquad V\in\R^{n\times r}.
\]
This constant effective Hamiltonian is the picket-fence model of equally spaced levels with freely adjustable real loss couplings. The rows contain the amplitudes coupling one level to the $r$ channels. For the ordinary Hermitian norm, $(\|u\|^2)'=-2\|V^\top u\|^2$. In a convention with complex energies $x-\ii\Gamma/2$ the amplitude decay rate is $\Gamma/2$. Repeated poles are allowed. We optimize the spectral rate, so possible polynomial prefactors in time are ignored.

For $n\ge3$ write
\[
 \alpha_{n,r}=\sup_{V\in\R^{n\times r}}\min_{\lambda\in\sigma(H)}(-\Im\lambda),
 \qquad r=1,2,\qquad c_n=\frac{\pi}{\two}-\log n .
\]
There is no separate constraint on total coupling strength. Adding the same real carrier frequency to every mode has no effect.

\subt{Question}
Determine whether $c_n$ converges, and its limit if so. Otherwise determine its lower and upper limits. In particular, do both equal $\bst-\log 2$, the value given by independent optimal one-channel designs on the even and odd index sets?

\subt{Partial results proposed for review}
\begin{itemize}
\item Sections 2--4 give a two-channel rate bound and an exact inverse criterion. We find $\alpha_{4,2}=\sqrt5/2$, $\alpha_{5,2}=2/\sqrt3$, and $\alpha_{6,2}>47/40$.
\item Sections 5--10 give a one-channel endpoint test and the expansion
\[
 \frac{\pi}{2\one}=\log n+\bst+
 \frac{2.758887882122\ldots}{(\log n)^2}+o((\log n)^{-2}).
\]
\item Sections 11--13 prove the displayed bounds on $c_n$ using the unwrapped phase at the spectral edge. They permit couplings that change with $n$ and have unequal strengths.
\end{itemize}

\page{2 \quad A moment bound with a rank constraint}
Write the poles, counted with multiplicity, as $x_j-\ii\eta_j$. They have $-e\le x_j\le e$ and $\eta_j\ge0$ by taking an eigenvector expectation. The minimum width can be made positive even with one channel by coupling every level. A real eigenvalue would require an eigenvector of $D$ in the kernel of $V^\top$, impossible when all rows are nonzero. Conversely, a zero row gives a real eigenvalue.

In a unitary Schur basis write $H'=D
[... 23353 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T01:10:44

````
command:
cd /WORK/PC-9009131; date -u; python3 -I /TOOLS/list_issues.py PC-91047 | head -20
cat > notes.md <<'E'
# Notes (worker session, start 2026-12-27 01:05 UTC)
- Proposal accepted 2026-12-27 as PC-91047 (comment in thread 9131).
- Converse: limit argument works fully, see out/proof.md Part A (limsup Bhat_n <= cF - F', weak-* limit of residues, kernel lemma).
- Construction: A_2 = 1, steps M,...,M-1,...,3 (hierarchical breakpoints log X_{m-1} >= 10 log X_m), step 2, then steps 1,2 (density 2/3) to balance, then step 2 forever. A_1 = complement. Mirror.
  Interior lemma: kappa - T* >= sum_{s<=y} 1/s - Delta log y - C, pair j-th root above with j-th below.
  Block 1 constants independent of M. Block 2 signs exact by scaling. b = b_2 + eps/2 + 2/M.
E
cat > /tmp/t.py <<'E'
from mpmath import *
mp.dps=30
def I(p,b): return quad(lambda u: exp(-b*u)*p(u)*rgamma(u),[0,1,2,3,5,8,12,20,40,60])
b2=findroot(lambda b:I(lambda u:u-2,b),-0.058); print(b2)
print("F(3):",I(lambda u:(u-1)*(u-3),b2),"F(0) k:",I(lambda u:1/(u+1),b2))
print("Psi2(0)",I(lambda u:(u-1)/(u+1),0),"Psi_inf(0)",I(lambda u:u-1,0), "I(u-2,0)",I(lambda u:u-2,0))
bs=findroot(lambda b:I(lambda u:u-1,b),1.4); print(bs,bs-log(2)-b2)
E
python3 -I /tmp/t.py || /TOOLS/python3 -I /tmp/t.py; python3 -I -c "import numpy,scipy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__)"

description:
Check issues for the new number, start notes, compute key constants
````

### TOOL RESULT  2026-12-27T01:10:45

````
Sun Dec 27 01:10:44 UTC 2026
0 issue(s) name PC-91047
-0.0583328181207064623453049613678
F(3): 0.472566310529418019051599469792 F(0) k: 1.19228114362369980239843226961
Psi2(0) 0.637484913313579196567767900981 Psi_inf(0) 2.62404953012344374218509477904 I(u-2,0) -0.183720711905075623036406407517
1.41949744627222884371536558725 0.784683083832989996643438427158
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.4.1
````

### TOOL CALL Bash  2026-12-27T01:11:18

````
command:
cd /WORK/PC-9009131; mkdir -p out/src out/runs
cat > out/src/search_split.py <<'E'
# Local search for good symmetric two-block splits at finite n (best found in a search, not optimal).
# usage: search_split.py n seconds seed
import sys, time, math, random
import numpy as np
H=0.05; J=20
def signs_ok(S,n,kap):
    """S: sorted depths 0..n-1 (symmetric). True if sec(aD)Q_S shows len(S) sign changes, a=pi/(2 kap)."""
    m=len(S); R=n+20
    x=np.arange(-R*J,(n-1+R)*J+1)*H           # depth grid
    q,s=cache_logQ(tuple(S),n,x)
    # f(depth y)=int Q(y-u) sech(kap u) du : a convolution, sampled at levels and midpoints
    pts=[S[0]]+[(S[i]+S[i+1])/2 for i in range(m-1)]+[S[-1]]
    pts2=S[:]                                  # signs at levels are alternatives for the same slot
    half=m//2+1
    def val(y):
        c=int(round((y+R)/H)); lo=max(0,c-R*J); hi=min(len(x),c+R*J+1)
        u=np.abs(x[lo:hi]-y)
        e=q[lo:hi]-kap*u-np.log1p(np.exp(-2*kap*u))
        M=e.max(); return float(np.dot(s[lo:hi],np.exp(e-M)))
    for k in range(1,half+1):
        if k>m-1: break
        ok=False
        for y in ([S[k-1]+.25*j*(S[k]-S[k-1]) for j in (2,3,1)]+[S[k]]):
            y=round(y/H)*H
            if (-1)**k*val(y)>0: ok=True;break
        if not ok: return False
    return val(S[0])>0
_c={}
def cache_logQ(S,n,x):
    if S not in _c:
        if len(_c)>4:_c.clear()
        d=x[:,None]*(-1.0)+np.array(S)[None,:]  # sign convention: z-d = s-depth
        a=np.abs(d); z=(a<1e-9).any(1); a[a<1e-9]=1
        q=np.log(a).sum(1); s=np.where((d<0).sum(1)%2==0,1.0,-1.0); s[z]=0
        _c[S]=(q,s)
    return _c[S]
def kmin(S,n,hi,lo,tol=1e-4):
    if not signs_ok(S,n,hi): return None
    while hi-lo>tol:
        mid=(hi+lo)/2
        if signs_ok(S,n,mid): hi=mid
        else: lo=mid
    return hi
def sets(T,n):
    half=(n+1)//2; A2=set(T)|{n-1-t for t in T}
    return sorted(set(range(n))-A2),sorted(A2)
def cost(T,n,best):
    A,B=sets(T,n); up=(math.log(n)+best)/2+1.5
    r=[]
    for S in (B,A):
        k=kmin(S,n,up,0.8)
        if k is None: return 9.0
        r.append(k)
    return 2*max(r)-math.log(n)
if __name__=="__main__":
    n,sec,seed=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); rnd=random.Random(seed)
    half=(n+1)//2; t0=time.time()
    alt=[t for t in range(1,half,2)]
    c0=cost(alt,n,1.0)
    T=set(alt); c=c0
    if seed%2: # sparse start
        T={1}|set(range(rnd.choice([4,5,6]),half,2))
        c=cost(sorted(T),n,1.5)
    best,bT=c,sorted(T); temp=0.05
    while time.time()-t0<sec:
        U=set(T); fr=1-(time.time()-t0)/sec
        for _ in range(rnd.choice([1,1,2,2,3])):
            i=min(half-1,int(rnd.expovariate(1/ (half/5.)))); 
            if rnd.random()<.5: U^={i}
            else:
                j=min(half-1,max(0,i+rnd.choice([-1,1,2,-2])))
                if (i in U)!=(j in U): U^={i,j}
        if not U or U==T: continue
        d=cost(sorted(U),n,best+.3)
        if d<c or rnd.random()<math.exp(-(d-c)/(temp*fr+1e-4)): T,c=U,d
        if c<best-1e-6: best,bT=c,sorted(T)
    print(n,seed,"alt %.5f"%c0,"best %.5f"%best,bT,flush=True)
E
for n in 24 48 100 200; do for s in 1 2 3 4 5 6 7; do OMP_NUM_THREADS=1 nohup python3 -I out/src/search_split.py $n 900 $s > out/runs/split_${n}_$s.txt 2>&1 & done; done
sleep 5; OMP_NUM_THREADS=1 timeout 100 python3 -I out/src/search_split.py 48 40 11

description:
Write and launch the finite-n split search in the background
````

### TOOL RESULT  2026-12-27T01:12:03

````
48 11 alt 1.41328 best 1.04249 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21]
````

### TOOL CALL Bash  2026-12-27T01:12:12

````
command:
cd /WORK/PC-9009131
for p in $(pgrep -f "out/src/search_split.py"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done; sleep 1; rm -f out/runs/split_*.txt
for n in 25 49 101 201; do for s in 1 2 3 4 5 6 7; do OMP_NUM_THREADS=1 nohup python3 -I out/src/search_split.py $n 600 $s > out/runs/split_${n}_$s.txt 2>&1 & done; done
OMP_NUM_THREADS=1 timeout 60 python3 -I out/src/search_split.py 25 20 12; pgrep -fc search_split.py
echo "- $(date -u) re-derived the converse in full, designed the construction with slowly changing densities, wrote the interior lemma. Finite-n search started (odd n), an even-n run was stopped because the symmetric start is not the alternating split." >> out/log.md

description:
Stop my even-n runs and restart the search with odd n
````

### TOOL RESULT  2026-12-27T01:12:33

````
25 12 alt 0.97399 best 0.97399 [1, 3, 5, 7, 9, 11]
28
````

### TOOL CALL Bash  2026-12-27T01:12:55

````
command:
cd /WORK/PC-9009131
cat > out/src/design.py <<'E'
# Edge-to-centre design of the proof at finite n: A_2 = 1, then steps from a schedule [(step,count),...], then steps 1,2 (N times), then step 2.
# usage: design.py n "4x3,3x3" [W]   -> for each N the two block constants 2*kappa_i - log n
import sys, math
import numpy as np
H=1/16
def pattern(sched,N,top):
    A=[1]
    for st,ct in sched:
        for _ in range(ct): A.append(A[-1]+st)
    for _ in range(N): A.append(A[-1]+1); A.append(A[-1]+2)
    while A[-1]+2<=top: A.append(A[-1]+2)
    return [a for a in A if a<=top]
def blocks(sched,N,n):
    top=(n-1)//2; A2=set(pattern(sched,N,top)); A2|={n-1-t for t in A2}
    return sorted(set(range(n))-A2),sorted(A2)
class Block:
    def __init__(s,S,n,W=250):
        s.S=S; s.W=W; W=s.W; s.x=np.arange(int(-W/H),int((n//2+3+W)/H)+1)*H
        q=np.zeros(len(s.x)); c=np.zeros(len(s.x),int); S_=np.array(S,float)
        for i in range(0,len(S),64):
            d=S_[None,i:i+64]-s.x[:,None]; a=np.abs(d); z=a<1e-9; a[z]=1
            q+=np.log(a).sum(1)-1e6*z.sum(1); c+=(d<0).sum(1)
        s.q=q; s.s=1.0-2*(c%2)
        s.m=len(S); s.u=np.abs(np.arange(int(-W/H),int(W/H)+1)*H)
    def val(s,y,ker):
        c=int(round((y+s.W)/H)); w=len(s.u)//2; lo=c-w
        a=max(0,lo); b=min(len(s.x),c+w+1); e=s.q[a:b]+ker[a-lo:b-lo]
        return float(np.dot(s.s[a:b],np.exp(e-e.max())))
    def ok(s,kap):
        ker=-kap*s.u-np.log1p(np.exp(-2*kap*s.u)); S=s.S
        if s.val(S[0],ker)<=0: return False
        for k in range(1,s.m//2+1):
            if k>s.m-1: break
            if (-1)**k*s.val((S[k-1]+S[k])/2,ker)>0: continue
            if (-1)**k*s.val(S[k],ker)>0: continue
            g=S[k]-S[k-1]
            if not any((-1)**k*s.val(S[k-1]+round(f*g/H)*H,ker)>0 for f in (.65,.8,.9)): return False
        return True
    def kmin(s,lo,hi,tol=2e-4):
        if not s.ok(hi): return None
        while hi-lo>tol:
            m=(lo+hi)/2
            if s.ok(m): hi=m
            else: lo=m
        return hi
if __name__=="__main__":
    n=int(sys.argv[1]); sched=[tuple(map(int,p.split('x'))) for p in sys.argv[2].split(',')] if sys.argv[2] else []
    L=math.log(n); r=[]
    a,b=0,(n//2)//3
    def ev(N):
        out=[]
        for S in blocks(sched,N,n):
            k=Block(S,n).kmin((L-2)/2,(L+6)/2); out.append(9 if k is None else 2*k-L)
        return out
    while b-a>1:                       # block 2 constant grows with N, block 1 constant falls
        N=(a+b)//2; r.append((N,)+tuple(ev(N)))
        if r[-1][2]>r[-1][1]: b=N
        else: a=N
    for N in (a,b): r.append((N,)+tuple(ev(N)))
    best=min(r,key=lambda t:max(t[1:]))
    print(n,sys.argv[2],"N=%d c1=%.4f c2=%.4f c=%.4f"%(best+(max(best[1:]),)),flush=True)
E
export OMP_NUM_THREADS=1
( for s in "" "3x2" "3x4" "4x2,3x2" "4x3,3x3" "5x2,4x2,3x3"; do timeout 280 python3 -I out/src/design.py 401 "$s" & done; wait ) 2>&1 | sort; date -u

description:
Test the proof's design at n=401 for several step schedules
````

### TOOL RESULT  2026-12-27T01:12:56

````
401  N=0 c1=0.7942 c2=0.7893 c=0.7942
401 3x2 N=0 c1=1.3125 c2=-0.4036 c=1.3125
401 3x4 N=0 c1=1.5107 c2=-0.6201 c=1.5107
401 4x2,3x2 N=0 c1=1.8440 c2=-1.1194 c=1.8440
401 4x3,3x3 N=1 c1=1.9868 c2=1.7793 c=1.9868
401 5x2,4x2,3x3 N=15 c1=1.9971 c2=2.5559 c=2.5559
Sun Dec 27 01:12:56 UTC 2026
````

### TOOL CALL Bash  2026-12-27T01:14:04

````
command:
cd /WORK/PC-9009131; date -u; cat >> notes.md <<'E'
- Order of choices: eps -> b_1=b_2+eps/2, beta=2 for block 2 (scaled one-channel problem), b=b_1+2/M. tau_2=2/M+psi(1/M)/M, tau_1=b_1-gamma-psi(1/M)/M, tau_1+tau_2=b-gamma. kappa=(log n+b)/2.
- Certified numbers needed: b_2 enclosure, int(u-1)/(Gamma(u)(u+1))>0 (0.637), I_3=int e^{-b2 u}(u-1)(u-3)/Gamma>0 (0.4726), int e^{-2u}(u-1)/Gamma<0.
- design.py (hierarchical design) is poor at n=401 because the scales are not separated. Use search_split.py results for the finite demo.
E
sleep 45; cat out/runs/split_*.txt | sort -k1n -k6 | head -40

description:
Record notes and look at finished search results
````

### TOOL RESULT  2026-12-27T01:14:49

````
Sun Dec 27 01:14:04 UTC 2026
````

## ASSISTANT  2026-12-27T01:14:51

The search runs in the background until about 01:22 UTC, so I'll write the full proof while it does.

### TOOL CALL Bash  2026-12-27T01:15:47

````
command:
cd /WORK/PC-9009131; cat > out/proof.md <<'E'
# The sharp two-channel constant for an equally spaced spectrum

## 0. Statement

Let $n\ge 3$, $e=(n-1)/2$, $D=\mathrm{diag}(-e,1-e,\dots,e)$ and $H=D-iVV^T$ with $V\in\mathbb R^{n\times 2}$.
Let $\alpha_{n,2}=\sup_V\min_{\lambda\in\sigma(H)}(-\mathrm{Im}\lambda)$ and $c_n=\pi/\alpha_{n,2}-\log n$.

**Theorem.** The sequence $c_n$ converges, and its limit is the unique real root $b_2$ of
$$\int_0^\infty e^{-bu}\,\frac{u-2}{\Gamma(u)}\,du=0,\qquad b_2=-0.05833281812070646\ldots$$

Consequences.

- The number $b_*-\log 2=0.72635026\ldots$ of the alternating split is not the limit, the lower limit or the upper limit.
  The true constant is smaller by $0.78468308\ldots$. Two channels beat the alternating split by
  $\alpha_{n,2}-\alpha^{\rm alt}_n=(\pi\cdot 0.78468\ldots+o(1))/(\log n)^2$.
- The limit is reached by two blocks that do not share any level. Coupling a level to both channels gives no gain in the constant.

Here $b_*=1.41949744\ldots$ is the root of $\int_0^\infty e^{-bu}(u-1)/\Gamma(u)\,du=0$. This is the equation of the problem,
because $1/\Gamma(u-1)=(u-1)/\Gamma(u)$.

**Uniqueness and signs.** For $r=1,2$ put $I_r(b)=\int_0^\infty e^{-bu}(u-r)/\Gamma(u)\,du$. The function
$e^{rb}I_r(b)=\int_0^\infty e^{-b(u-r)}(u-r)/\Gamma(u)\,du$ has derivative $-\int_0^\infty (u-r)^2e^{-b(u-r)}/\Gamma(u)\,du<0$. So $I_r$ has at most one
root, is positive below it and negative above it. The program `verify.py` encloses the roots. It proves
$I_2(b)>0>I_2(b')$ at the ends $b<b'$ of a short interval around $b_2$, and the same for $I_1$ and $b_*$. In particular $b_2<0<b_*<2$.

**Notation.** $g(v)=1/\Gamma(v)$, an entire function with simple zeros at $0,-1,-2,\dots$. It is positive on $(0,\infty)$, and on $(-k-1,-k)$ it has the sign
$(-1)^{k+1}$ for $k=0,1,2,\dots$. The *depth* of a real point $z$ is $e-z$, so the levels have depths $0,1,\dots,n-1$.
$Q(z)=\prod_{k=0}^{n-1}(z-e+k)$. $C$ denotes constants that may change from line to line. Their dependence is stated.

**Numerical facts used.** Each is an enclosure proved by `verify.py`.

- (N1) the enclosures of $b_2$ and $b_*$, with $b_2\in(-0.06,-0.05)$ and $b_*<2$.
- (N2) $\int_0^\infty \frac{u-1}{(u+1)\Gamma(u)}du>0$ (its value is $0.6374\ldots$).
- (N3) $\int_0^\infty e^{-b_2u}\frac{(u-1)(u-3)}{\Gamma(u)}du>0$ (its value is $0.4725\ldots$).

---

# Part A. Converse: $\liminf c_n\ge b_2$

## A1. Phase count

Let $V$ be given with minimal width $a>0$. Write the eigenvalues as $x_j-i\eta_j$ with $\eta_j\ge a$, and $\rho_j=e-x_j$, ordered so that $\rho_1\le\rho_2\le\dots\le\rho_n$. Since $x_j$ is the
real part of a value of the quadratic form of $H$ at a unit vector, $0\le\rho_j\le n-1$. Let $P(z)=\det(z-H)=\prod_j(z-x_j+i\eta_j)$ and
$$\Phi(v)=\sum_{j=1}^n\arg(v+\rho_j+i\eta_j),\qquad 0<\arg<\pi .$$
This is a continuous argument of $P(e+v)$. It decreases in $v$ and tends to $0$ as $v\to\infty$.

**Lemma 1** (known, Section 11 of the proposers' note). For every integer $0\le m<n$, $m\pi\le\Phi(-m)\le(m+1)\pi$.

*Proof.* No row $v_k$ of $V$ vanishes, because a zero row gives a real eigenvalue. For real $x$ that is not a level let $K(x)=V^T(x-D)^{-1}V=\sum_k v_kv_k^T/(x-d_k)$, a real symmetric $2\times2$ matrix
with eigenvalues $\lambda_1,\lambda_2$. The determinant identity gives $P(x)=Q(x)\det(I+iK(x))=Q(x)(1+i\lambda_1)(1+i\lambda_2)$. The sign of $Q(x)$ is $(-1)^{N}$, where $N=N(x)$ is the number of levels above $x$. So
$$\Psi(x)=\pi N(x)+\arctan\lambda_1(x)+\arctan\lambda_2(x)$$
is an argument of $P(x)$, and $\Phi-\Psi$ (at the same point) is a multiple of $2\pi$. It is constant on each interval between levels. It is $0$ to the right of all levels because both terms tend to $0$ at $+\infty$.
Now let $x$ decrease through a level $d_k$. Near $d_k$ we have $K(x)=v_kv_k^T/(x-d_k)+K_0(x)$ with $K_0$ continuous. In an orthonormal basis $v_k/|v_k|,w$ the trace and the determinant show that one eigenvalue is $|v_k|^2/(x-d_k)+O(1)$ and
the other tends to $\mu=w^TK_0(d_k)w$. So the sum of the arctangents jumps from $\pi/2+\arctan\mu$ to $-\pi/2+\arctan\mu$, and $\pi N$ increases by $\pi$. Hence $\Psi$ has equal limits on both sides, and $\Phi=\Psi$ everywhere off the levels.
At the level of depth $m$ the limit from the right is $\pi m+\pi/2+\arctan\mu$, which lies in $[m\pi,(m+1)\pi]$. $\square$

Put $\theta_j=\arg(\rho_j+i\eta_j)$. Then $\sum_j\theta_j=\Phi(0)\le\pi$. We use two consequences of the concavity of $\arctan$ on $[0,\infty)$. If $0\le s<\rho$, then
$$\arg(\rho-s+i\eta)\le\frac{\rho}{\rho-s}\arg(\rho+i\eta),\tag{A1}$$
because $\arctan(\lambda y)\le\lambda\arctan y$ for $\lambda\ge1$, $y\geq 0$.

**Lemma 2** (known, same section of the note). $\rho_j\le j+4\sqrt j+5$ for all $j$, and $\rho_j\ge j/2-2$ for all $j$.

*Proof.* Let $m<n$ be a nonnegative integer and $R>0$. The $j$ with $\rho_j\ge m+R$ contribute to $\Phi(-m)$ at most $(1+m/R)\sum\theta_j\le(1+m/R)\pi$ by (A1). The others contribute less than $\pi$ each. By Lemma 1 at least $m-1-m/R$ of the $\rho_j$ are below $m+R$.
Take $m=j+\lceil2\sqrt j\rceil+4$ and $R=2\sqrt j$. Then
$$m-1-m/R=m\Big(1-\frac1{2\sqrt j}\Big)-1\ \ge\ (j+2\sqrt j+4)\Big(1-\frac1{2\sqrt j}\Big)-1=j+\tfrac32\sqrt j+2-\tfrac{2}{\sqrt j}\ \ge\ j+1 .$$
So if $m<n$, then $\rho_j<m+R\le j+4\sqrt j+5$. If $m\ge n$, then $\rho_j\le n-1<m$, which is enough.
For the lower bound let $x=\rho_j$ and $R=\lceil x\rceil\le n-1$. At least $j$ of the distances are $\le R$. Each contributes at least $\pi/2$ to $\Phi(-R)\le(R+1)\pi$. So $j\le2(R+1)\le2(x+2)$. $\square$

## A2. Compactness along near-optimal designs

Suppose $\liminf c_n<b_2$. Choose for each $n$ in a suitable subsequence a matrix $V_n$ with minimal width $a=a_n>0$ (positive widths exist, since one channel coupled to every level has no real eigenvalue) such that
$\pi/a_n-\log n\to c\in[-\infty,b_2)$. All limits below are along this subsequence, which is refined finitely or countably many times.

**(a) $a\to0$, $c>-\infty$ and $a\log n\to\pi$.** By Lemma 2, $\pi\ge\sum_j\arctan(a/(j+4\sqrt j+5))$. If $a$ stayed above a positive number along a subsequence, the right side would tend to infinity. So $a\to0$.
From $\arctan x\ge x-x^3/3$ and $\sum_j(1/j-1/(j+4\sqrt j+5))<\infty$ the right side is at least $a(\log n-C)$. So $\pi/a\ge\log n-C$, and $c$ is a real number.

**(b) $\theta_j\le Ca$ and more.** Put $\phi_j=\arctan(a/(j+4\sqrt j+5))$ and $\varepsilon_j=\theta_j-\phi_j\ge0$. Then $\sum_j\varepsilon_j\le\pi-a(\log n-C)\le Ca$, since $\pi/a-\log n$ is bounded. As $\phi_j\le a/j$, we get $\theta_j\le Ca$ for all $j$.

**(c) $\rho_1$ is bounded below.** From $\arctan(a/\rho_1)\le\theta_1\le Ca$ we get $\rho_1\ge1/C$ for large $n$. For each fixed $j$ the $\rho_j$ are bounded by Lemma 2. Refine so that $\rho_j\to r_j$ for every fixed $j$. Then
$0<r_1\le r_2\le\dots$ and $j/2-2\le r_j\le j+4\sqrt j+5$.

**(d) $r_1\le2$.** Suppose $\rho_1\ge2+\epsilon$ along a subsequence with $\epsilon>0$. By Lemma 1, $\Phi(-2)-\Phi(0)\ge\pi$. Let $R>2$ be an integer. The $j$ with $\rho_j\le R$ number at most $2(R+1)$, as in the proof of Lemma 2. Each increases its angle by at most
$\frac{2+\epsilon}{\epsilon}\theta_j\le C_\epsilon a$. The $j$ with $\rho_j>R$ increase their angles in total by at most $\frac{2}{R-2}\sum\theta_j\le\frac{2\pi}{R-2}$ by (A1). For $R=6$ and $n$ large the sum is below $\pi$, a contradiction.

**(e) The limit function.** From $\theta_j\ge\arctan(a/\rho_j)\ge a/\rho_j-a^3/(3\rho_j^3)$ and Lemma 2 with (c), $\sum_j1/\rho_j\le\pi/a+Ca^2$. From Lemma 2, $\sum_j1/\rho_j\ge\log n-C$. So $\gamma_n:=\sum_j1/\rho_j-\log n$ is bounded. Refine so that
$\gamma_n\to\gamma_\infty$. Put $p_n(v)=\prod_j(v+\rho_j)$ and
$$F_n(v)=\frac{p_n(v)}{p_n(0)n^v}=e^{\gamma_nv}\prod_{j=1}^n\Big(1+\frac v{\rho_j}\Big)e^{-v/\rho_j}.$$
The lower bound $\rho_j\ge\max(1/C,j/2-2)$ makes $\sum_{j>J}\rho_j^{-2}$ small uniformly in $n$ for large $J$. So $F_n\to F$ locally uniformly on $\mathbb C$, where
$$F(v)=e^{\gamma_\infty v}\prod_{j\ge1}\Big(1+\frac v{r_j}\Big)e^{-v/r_j}.$$
$F$ is entire, $F>0$ on $(-r_1,\infty)$ and $F(-r_1)=0$. For $v>-r_1$, $F'(v)/F(v)=\gamma_\infty+\sum_j\big(\frac1{v+r_j}-\frac1{r_j}\big)$. As $v\to\infty$ this tends to $-\infty$, since $\sum1/r_j=\infty$ by (c). Hence for every real $c$
$$e^{-cv}F(v)\to0\qquad(v\to\infty).\tag{A2}$$

## A3. The limit inequality

Let $B=\mathrm{Im}P$ on the real line and $\hat B_n(v)=\dfrac{B(e+v)}{a\,p_n(0)\,n^v}$.

**Lemma 3.** For every fixed $v>-r_1$, $\limsup_n\hat B_n(v)\le cF(v)-F'(v)$.

*Proof.* For large $n$ we have $v+\rho_1\ge1/C$. *Upper bound.* Since $\eta_j\ge a$,
$$\frac{\pi-\Phi(v)}a\le\frac\pi a-\sum_j\frac1{v+\rho_j}+\frac{a^2}3\sum_j\frac1{(v+\rho_j)^3} .$$
The last term is $O(a^2)$. By (e), $\sum_j\frac1{v+\rho_j}=\log n+\gamma_n+\sum_j\big(\frac1{v+\rho_j}-\frac1{\rho_j}\big)$, and the last sum converges to the sum with $r_j$ by the uniform tail bound. So the right side tends to $c-F'(v)/F(v)$.
*Lower bound.* If $v\ge0$, then $\Phi(v)\le\Phi(0)\le\pi$. If $-r_1<v<0$, then by (A1) and (b)
$$\Phi(v)-\Phi(0)\le\sum_j\frac{|v|}{\rho_j-|v|}(\phi_j+\varepsilon_j)\le C\Big(a\sum_j\frac1{j(\rho_j-|v|)}+\sum_j\varepsilon_j\Big)\le Ca .$$
So $\pi-\Phi(v)\ge-Ca$ in both cases, and $|\pi-\Phi(v)|\le Ca$.
*Conclusion.* $B(e+v)=|P(e+v)|\sin\Phi(v)=|P(e+v)|\sin(\pi-\Phi(v))\le|P(e+v)|\,(\pi-\Phi(v)+Ca^3)$. Moreover $|P(e+v)|=p_n(v)\prod_j(1+\eta_j^2/(v+\rho_j)^2)^{1/2}$. The angles $\arctan(\eta_j/(v+\rho_j))$ are at most $C\theta_j\le Ca$ by (A1), so the logarithm of the last product is at most
$C\sum_j\theta_j^2\le Ca\sum_j\theta_j\le Ca$. Hence $|P(e+v)|=p_n(v)(1+o(1))$. Dividing by $a\,p_n(0)n^v$ gives $\hat B_n(v)\le F_n(v)(1+o(1))\big(\frac{\pi-\Phi(v)}a+o(1)\big)$, where $(\pi-\Phi(v))/a$ is bounded. Since $F_n(v)\to F(v)>0$, the claim follows. $\square$

**Lemma 4.** After refinement there is a finite positive or zero measure $\mu$ on the compact space $\{0,1,2,\dots\}\cup\{\infty\}$ with
$$\hat B_n(v)\to\hat B(v)=g(v)\int\frac{1+k}{v+k}\,d\mu(k)\qquad(v\in\mathbb R,\ v\ne0,-1,-2,\dots),$$
where $(1+k)/(v+k)$ means $1$ at $k=\infty$.

*Proof.* By $P=Q\det(I+iK)$, $B=Q\,\mathrm{tr}K$, so $B(e+v)=Q(e+v)\sum_{k=0}^{n-1}w_k/(v+k)$, where $w_k\ge0$ is the squared length of the row of the level of depth $k$. Put
$R_n(v)=Q(e+v)/(\Gamma(n)n^v)=\Gamma(n+v)/(\Gamma(n)n^v\Gamma(v))$ and $\mu_n=\sum_k\frac{\Gamma(n)w_k}{a\,p_n(0)(1+k)}\delta_k$. Then $\hat B_n(v)=R_n(v)\int\frac{1+k}{v+k}d\mu_n$. Here $R_n(1)=1$, so $\mu_n$ has total mass $\hat B_n(1)$, which is bounded by Lemma 3. Take a weak-* limit $\mu$. For fixed $v\notin\{0,-1,\dots\}$
the function $k\mapsto(1+k)/(v+k)$ is continuous on the compact space. Finally $R_n(v)\to g(v)$ by Stirling's formula. $\square$

## A4. The kernel lemma

For $k\in\{0,1,2,\dots\}$, $c\in\mathbb R$ and $t\ge0$ put
$$\Phi_k(t)=\int_{-t}^\infty e^{-cv}\frac{g(v)}{v+k}\,dv,\qquad\Phi_\infty(t)=\int_{-t}^\infty e^{-cv}g(v)\,dv .$$
The integrands are entire because $g(-k)=0$.

**Lemma 5.** If $c<b_2$, then $\Phi_k(t)>0$ for all $0\le t\le2$ and all $k\in\{0,1,2,\dots,\infty\}$.

*Proof.* $\Phi_k'(t)=e^{ct}g(-t)/(k-t)$ and $\Phi_\infty'(t)=e^{ct}g(-t)$. On $(0,1)$ we have $g(-t)<0$, and on $(1,2)$ we have $g(-t)>0$. We also use
$$g(u-1)=\frac{u-1}{\Gamma(u)},\qquad g(u-2)=\frac{(u-1)(u-2)}{\Gamma(u)} .$$

*$k=0$.* $\Phi_0'>0$ on $(0,1)$ and $\Phi_0'<0$ on $(1,2)$. So the minimum over $[0,2]$ is at an endpoint. $\Phi_0(0)>0$ since the integrand is positive. With $v=u-2$,
$\Phi_0(2)=e^{2c}\int_0^\infty e^{-cu}(u-1)/\Gamma(u)\,du=e^{2c}I_1(c)>0$ because $c<b_2<b_*$.

*$k=1$.* $\Phi_1'<0$ on $(0,1)$ and on $(1,2)$. So the minimum is at $t=2$, and $\Phi_1(2)=e^{2c}\int_0^\infty e^{-cu}(u-2)/\Gamma(u)\,du=e^{2c}I_2(c)>0$ because $c<b_2$.

*$k\ge2$ and $k=\infty$.* $\Phi_k'<0$ on $(0,1)$ and $\Phi_k'>0$ on $(1,2)$. So the minimum is at $t=1$. With $v=u-1$, $\Phi_\infty(1)=e^cI_1(c)>0$, and $\Phi_k(1)=e^cJ_k(c)$ with
$J_k(c)=\int_0^\infty e^{-cu}\frac{u-1}{(u+k-1)\Gamma(u)}du$. For $k=2$, $e^cJ_2(c)=\int_0^\infty e^{-c(u-1)}\frac{u-1}{(u+1)\Gamma(u)}du$ has a negative derivative in $c$. Since $c<b_2<0$, it is larger than $J_2(0)$, which is positive by (N2).
If $J_k(c)>0$, then $J_{k+1}(c)>0$. Indeed the integrand of $J_{k+1}$ is that of $J_k$ times $q(u)=(u+k-1)/(u+k)$. The factor $q$ is positive and increasing, and the integrand of $J_k$ is negative on $(0,1)$ and positive on $(1,\infty)$. So $J_{k+1}(c)\ge q(1)J_k(c)>0$. $\square$

## A5. End of the converse

Let $E(v)=e^{-cv}F(v)$. Then $E(-r_1)=0$, $E>0$ on $(-r_1,\infty)$ and $E(v)\to0$ at $+\infty$ by (A2). By Lemmas 3 and 4,
$-E'(v)=e^{-cv}(cF-F')(v)\ge e^{-cv}\hat B(v)$ for $v>-r_1$ outside the integers.

If $\mu=0$, then $E'\le0$ on $(-r_1,\infty)$, so $E\le E(-r_1)=0$ there, a contradiction.

If $\mu\ne0$, integrate from $-r_1$ to $T$ and let $T\to\infty$:
$$0=E(-r_1)-\lim_{T\to\infty} E(T)\ \ge\ \int_{-r_1}^\infty e^{-cv}\hat B(v)\,dv=\int(1+k)\Phi_k(r_1)\,d\mu(k),$$
where $(1+k)\Phi_k$ means $\Phi_\infty$ at $k=\infty$. Fubini's theorem applies, because $|g(v)(1+k)/(v+k)|$ is bounded for $v\in[-2,1]$ uniformly in $k$, and is at most $g(v)$ for $v\ge1$. By (c) and (d), $0<r_1\le2$. By Lemma 5 the integrand on the right is positive for every $k$, so the right side is positive. This is a contradiction.

Hence $\liminf c_n\ge b_2$ for arbitrary real couplings. $\square$
E
wc out/proof.md; date -u; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-150| head

description:
Write Part A of the proof and check the search
````

### TOOL RESULT  2026-12-27T01:15:47

````
147  1599 13357 out/proof.md
Sun Dec 27 01:15:47 UTC 2026
````

### TOOL CALL Bash  2026-12-27T01:17:17

````
command:
cd /WORK/PC-9009131; cat >> out/proof.md <<'E'

---

# Part B. Construction: $\limsup c_n\le b_2$

## B1. One block (known, Section 5 of the note)

Let $S\subset\{0,\dots,n-1\}$ be a nonempty set of depths with $m$ elements and $Q_S(z)=\prod_{s\in S}(z-e+s)$. For $a>0$ let $f=\sec(a\,d/dz)Q_S$, where the power series is applied to the polynomial.

**Lemma 6.** If $f$ has $m$ real zeros, then there is a real vector $w$ with nonzero entries such that all eigenvalues of $D_S-iww^T$ have imaginary part $-a$. Here $D_S$ is the diagonal matrix with the levels of $S$.

*Proof.* $P(z)=f(z+ia)$ is monic of degree $m$, and its zeros lie on $\mathrm{Im}z=-a$. On the real line $P=\cos(a\,d/dz)f+i\sin(a\,d/dz)f=Q_S+iB$ with $B$ real of degree at most $m-1$. At a zero $d$ of $Q_S$, $P(d)=iB(d)\ne0$, and
$\mathrm{Im}\frac{P'(d)}{P(d)}=-\frac{Q_S'(d)}{B(d)}$. On the other hand $P'/P(d)=\sum_j1/(d-x_j+ia)$ has negative imaginary part. So $B(d)/Q_S'(d)>0$. Let $w_d$ be its square root. Then $B/Q_S=\sum_dw_d^2/(z-d)$ and $\det(z-D_S+iww^T)=Q_S(1+iB/Q_S)=P$. $\square$

If the depths are divided into two sets $S_1,S_2$ and both satisfy the hypothesis with the same $a$, then the matrix $V$ whose first column carries $w^{(1)}$ on $S_1$ and whose second column carries $w^{(2)}$ on $S_2$ gives a block diagonal $H$. So $\alpha_{n,2}\ge a$.

With $\kappa=\pi/(2a)$ we have, for every polynomial,
$$f(z)=\frac\kappa\pi\int_{\mathbb R}Q_S(z+u)\,\mathrm{sech}(\kappa u)\,du,\tag{B1}$$
since $\frac\kappa\pi\int e^{tu}\mathrm{sech}(\kappa u)du=\sec(\pi t/(2\kappa))=\sec(at)$ for $|t|<\kappa$.

## B2. Signs near the edge

For a set $A$ of nonnegative integers let $W_A(v)=v^{\delta}\prod_{s\in A,s>0}(1+v/s)e^{-v/s}$, where $\delta=1$ if $0\in A$ and $\delta=0$ otherwise.

**Lemma 7.** Let $A$ be a set of nonnegative integers with $\sum_{s\in A,s>0}1/s=\infty$. For $j=1,2,\dots$ let $S^{(j)}$ be finite sets of nonnegative integers and $N_j\to\infty$ with $S^{(j)}\cap[0,N_j]=A\cap[0,N_j]$.
Let $\kappa_j\to\infty$ and $\tau_j:=\kappa_j-\sum_{s\in S^{(j)},s>0}1/s\to\tau$. Let $f_j$ be the function (B1) of $S^{(j)}$ with $\kappa=\kappa_j$. Then for each fixed $t\ge0$ there are positive numbers $C_j(t)$ with
$$C_j(t)f_j(e-t)\to F(t):=\int_{-t}^\infty e^{-\tau v}W_A(v)\,dv .$$

*Proof.* Put $u=v+t$ in (B1). Up to a positive factor $Q_S(e+v)$ equals $\tilde Q(v)=v^\delta\prod_{s>0}(1+v/s)=e^{(\kappa_j-\tau_j)v}W_S(v)$, and $\mathrm{sech}(\kappa(v+t))=2e^{-\kappa t}e^{-\kappa v}/(1+e^{-2\kappa(v+t)})$. So up to a positive factor $f_j(e-t)$ is
$$\int_{\mathbb R}\frac{e^{-\tau_jv}W_S(v)}{1+e^{-2\kappa_j(v+t)}}\,dv,\qquad S=S^{(j)}.$$

*The part $v\ge-t$.* $W_S\to W_A$ locally uniformly, because the factors with $s>N_j$ contribute $\exp(O(v^2/N_j))$. The denominator is at least $1$ and tends to $1$ for $v>-t$. For $v\ge0$ each factor $(1+v/s)e^{-v/s}$ is at most $1$. So for any fixed $N_0$ and large $j$,
$$0\le W_S(v)\le v^\delta\prod_{s\in A,0<s\le N_0}(1+v/s)\,\exp\Big(-v\sum_{s\in A,0<s\le N_0}1/s\Big).\tag{B2}$$
Since the harmonic sum of $A$ diverges, for every $\Lambda$ there is a bound $W_S(v)\le C_\Lambda e^{-\Lambda v}$ for all $v\ge0$ and large $j$. Dominated convergence gives the limit $F(t)$ for this part.

*The part $v=-x$ with $x>t$.* We show that it tends to $0$. The integrand is at most $e^{\tau_jx}|W_S(-x)|e^{-2\kappa_j(x-t)}$ in absolute value. From $|1-x/s|\le\max(1,x/s)$, from $(1-y)e^y\le1$ for $0\le y\le1$, from $\sum_{1\le s<x}\log(x/s)\le x$ and from $\sum_{1\le s<x}x/s\le x(1+\log^+x)$ we get
$|W_S(-x)|\le(1+x)e^{2x+x\log^+x}$. On $t\le x\le t+1$ the integrand is therefore at most $C_te^{-2\kappa_j(x-t)}$, and the integral is $O(1/\kappa_j)$. On $t+1\le x\le\kappa_j^2$ (for large $j$) we have $x\le(t+1)(x-t)$ and $\log x\le2\log\kappa_j$. So the exponent is at most
$(x-t)\big[(t+1)(|\tau_j|+3+2\log\kappa_j)-2\kappa_j\big]\le-\kappa_j(x-t)$ for large $j$, and the integral tends to $0$.
On $x\ge\kappa_j^2$ use $|\tilde Q(-x)|\le\tilde Q(x)$. The integrand is at most $e^{\kappa_jx}\tilde Q(x)e^{-2\kappa_j(x-t)}=e^{2\kappa_jt-\tau_jx}W_S(x)\le C e^{2\kappa_jt-x}$ by the bound after (B2) with $\Lambda=|\tau|+2$. Its integral over $x\ge\kappa_j^2$ tends to $0$. $\square$

## B3. Signs in the interior

Let $S$ be a finite set of nonnegative integers with $m$ elements, $s<s'$ two consecutive elements of $S$, $y=(s+s')/2$ and $z=e-y$. Let $k$ be the number of elements of $S$ below $y$ in depth (these are the levels above $z$), and assume $k\le m/2$.
Let $p_1<\dots<p_k$ be the distances from $y$ to the elements less than $y$, and $q_1<\dots<q_{m-k}$ the distances to the elements greater than $y$. Since the elements are integers and $s'-s\ge1$, $p_j,q_j\ge j-\frac12$. Put
$$T=\sum_{j}\frac1{q_j}-\sum_j\frac1{p_j},\qquad T^*=\sum_{j\le k}\Big|\frac1{q_j}-\frac1{p_j}\Big|+\sum_{j>k}\frac1{q_j},\qquad G=\kappa-T,\quad G^*=\kappa-T^* .$$
Clearly $T\le T^*$ and $G\ge G^*$.

**Lemma 8.** If $G^*\ge\pi+1$ and $16\,e^{\pi^2/16}\,G\,e^{-(G^*-\pi)/2}<1$, then $f(z)$ is nonzero and has the sign $(-1)^k$.

*Proof.* $Q_S(z)$ has the sign $(-1)^k$, and $\dfrac{Q_S(z+u)}{Q_S(z)}=\prod_j\Big(1+\dfrac u{q_j}\Big)\prod_j\Big(1-\dfrac u{p_j}\Big)$.

*Upper bound for all real $u$.* For $j\le k$, $\big|(1+\frac u{q_j})(1-\frac u{p_j})\big|\le1+|u|\big|\frac1{q_j}-\frac1{p_j}\big|+\frac{u^2}{p_jq_j}\le e^{|u||1/q_j-1/p_j|}\Big(1+\frac{u^2}{(j-1/2)^2}\Big)$. For $j>k$ the factor is at most $e^{|u|/q_j}$. By the product formula for $\cosh$,
$|Q_S(z+u)/Q_S(z)|\le\cosh(\pi u)e^{T^*|u|}$.

*Lower bound for $0\le u\le1/4$.* Each factor is $1+x$ with $|x|\le1/2$, and $\log(1+x)\ge x-x^2$ there. The sum of $q_j^{-2}$ and $p_j^{-2}$ is at most $2\sum_j(j-1/2)^{-2}=\pi^2$. So $Q_S(z+u)/Q_S(z)\ge e^{uT-\pi^2/16}$.

*Conclusion.* The quotient is positive for $|u|<1/2$. With $e^{-\kappa u}\le\mathrm{sech}(\kappa u)\le2e^{-\kappa u}$ for $u\ge0$, (B1) gives
$$\frac{\pi f(z)}{\kappa Q_S(z)}\ \ge\ e^{-\pi^2/16}\int_0^{1/4}e^{-Gu}du-4\int_{1/2}^\infty e^{-(G^*-\pi)u}du\ \ge\ \frac{e^{-\pi^2/16}}{2G}-\frac{4e^{-(G^*-\pi)/2}}{G^*-\pi}.$$
Here $1-e^{-G/4}\ge1/2$ because $G\ge\pi+1>4\log2$. Since $G^*-\pi\ge1$, the hypothesis makes the right side positive. $\square$

**Lemma 9.** Let $r\in(0,1]$ and $C_0\ge1$. There is a constant $C=C(r,C_0)$ with the following property. Let $S,y,k$ be as above, and let $r\le\rho_-\le\rho_+\le1$ be numbers such that
for all $0<x\le y/2$ the number of elements of $S$ in each of the intervals $(y-x,y)$ and $(y,y+x)$ lies in $[\rho_-x-C_0,\rho_+x+C_0]$. Let also $k\ge ry-C_0$. Put $\tau=\kappa-\sum_{s\in S,s>0}1/s$. Then
$$G^*\ge\tau+\sum_{s\in S,\,0<s<y}\frac1s-(\rho_+-\rho_-)\log^+y-C,\qquad G\le\tau+2\log^+y+C .$$

*Proof.* Let $J$ be the largest integer $\geq 0$ with $J\le\rho_-y/2-C_0$ (and $J=0$ if there is none). For $1\le j\le J$ the windows of length $y/2$ contain at least $j$ elements, so $p_j,q_j\le y/2$. The interval of length $p_j$ next to $y$ (open) has $j-1$ elements, so $p_j\le(j+C_0)/\rho_-$, and slightly longer intervals have at least $j$ elements, so
$p_j\ge(j-C_0)/\rho_+$. The same holds for $q_j$. For $2C_0\le j\le J$,
$$\Big|\frac1{q_j}-\frac1{p_j}\Big|\le\frac{\rho_+}{j-C_0}-\frac{\rho_-}{j+C_0}\le\frac{\rho_+-\rho_-}j+\frac{4C_0}{j^2}.$$
For $j<2C_0$ the difference is at most $2$. As $J\le y$, the sum over $j\le J$ is at most $(\rho_+-\rho_-)\log^+y+C$.
For $J<j\le k$ we use $p_j,q_j\ge j-\frac12$. We have $k\le y+1$ and $J+1\ge\max(1,ry/2-C_0)$, so $\sum_{J<j\le k}1/(j-\frac12)\le2+\log\frac{y+1}{J+1/2}\le C$.
For $j>k$ with $q_j\le y/2$ there are at most $y/2+1$ indices, and $q_j\ge k+\frac12\ge\max(\frac12,ry-C_0)$. Their sum is at most $C$.
The elements with $q_j>y/2$ are the $s\in S$ with $s>3y/2$, and
$$\sum_{s>3y/2}\frac1{s-y}=\sum_{s>3y/2}\frac1s+\sum_{s>3y/2}\frac y{s(s-y)}\le\sum_{s\in S,s>3y/2}\frac1s+\sum_{s>3y/2}\frac{3y}{s^2},$$
where the last sum is over integers and is at most a constant, since $y\geq 1/2$. Together $T^*\le\sum_{s\in S,s>3y/2}\frac1s+(\rho_+-\rho_-)\log^+y+C$. Subtract this from $\kappa=\tau+\sum_{s\in S,s>0}1/s$ to get the first claim.
For the second claim, $1/(s-y)\ge1/s$ for $s>y$, so $G=\kappa-T\le\tau+\sum_{0<s<y}\frac1s+\sum_{s<y}\frac1{y-s}\le\tau+2\log^+y+C$, since the numbers $y-s$ are at least $\frac12,\frac32,\dots$ $\square$

## B4. The two sets

Fix $\epsilon\in(0,1/4)$ and an integer $M\ge4/\epsilon$. Put
$$b_1=b_2+\epsilon/2,\qquad b=b_1+2/M\le b_2+\epsilon .$$

**The set $A_2$.** Choose integers $1=X_{M+1}<X_M<X_{M-1}<\dots<X_3<X_2\leq X_1$. The set $A_2$ starts with $1$. Its consecutive differences are $M$ up to the element $X_M$, then $M-1$ up to the element $X_{M-1}$, and so on, with $m$ from $X_{m+1}$ to $X_m$ for $m=M,M-1,\dots,3$. Then they are $2$ from $X_3$ to $X_2$.
Then they are $1,2,1,2,\dots$ from $X_2$ to $X_1$ (whole periods). After $X_1$ they are always $2$. So $A_2$ has the density $\rho=1/m$ on $(X_{m+1},X_m)$ for $3\le m\le M$, $1/2$ on $(X_3,X_2)$, $2/3$ on $(X_2,X_1)$ and $1/2$ beyond $X_1$. Let $A_1=\{0,1,2,\dots\}\setminus A_2$, with density $1-\rho$.
Let $\Lambda$ be a large parameter. We choose $X_M\ge\Lambda$ and
$$\log X_{m-1}\ge10\log X_m\quad(m=M,M-1,\dots,3).\tag{B3}$$
$X_1$ is chosen below. Every density stretch consists of whole periods. So for $x\ge1$ the number of elements of $A_2$ in $[0,x]$ differs from $1+\int_1^x\rho$ by at most $1$, and the numbers of elements of $A_1$ or $A_2$ in an interval differ from the integral of the density by at most $3$.

**The balance.** Let $\beta_i=\lim_{N\to\infty}\big(\sum_{s\in A_i,0<s\le N}\frac1s-\frac12\log N\big)$. The limits exist and $\beta_1+\beta_2=\gamma$. By partial summation and the counting bound,
$$\beta_2=\int_1^{X_1}\Big(\rho-\frac12\Big)\frac{dx}x+O(1)=-\sum_{m=3}^M\Big(\frac12-\frac1m\Big)\log\frac{X_m}{X_{m+1}}+\frac16\log\frac{X_1}{X_2}+O(1),\tag{B4}$$
with an absolute $O(1)$. The sum is at least $\frac16\log X_3$. For $X_1=X_2$ this is at most $-\frac16\log X_3+O(1)$. If $X_1$ is increased by one period, from $x$ to $x+3$, then $\beta_2$ increases by $\sum_{j\ge1}\big(\frac1{x+2j-1}-\frac1{x+2j}\big)\in(0,1/x)$, and $\beta_2\to\infty$ as $X_1\to\infty$. So for every fixed real number $\beta$ and $\Lambda$ large there is a choice of $X_1$ with
$$|\beta_2-\beta|\le1/X_2 .\tag{B5}$$
For this choice (B4) gives $\log(X_1/X_2)\ge\log X_3-C_\beta$. So $X_1/X_2$ is as large as we like when $\Lambda$ is large. We use (B5) with
$$\beta=\frac b2-\tau_2,\qquad\tau_2:=\frac2M+\frac1M\psi\Big(\frac1M\Big),\qquad\tau_1:=b_1-\gamma-\frac1M\psi\Big(\frac1M\Big),\tag{B6}$$
where $\psi=\Gamma'/\Gamma$. Note that $\tau_1+\tau_2=b-\gamma$. Since $\frac1M\psi(\frac1M)=-1+\frac1M\psi(1+\frac1M)$, both $|\tau_1|$ and $|\tau_2|$ are at most $3$ for every $M\geq 4$.

**The finite sets.** For $i=1,2$ let $U_i=\{s\in A_i:s\le(n-1)/2\}$ and $S_i=U_i\cup(n-1-U_i)$. These sets are symmetric and divide $\{0,\dots,n-1\}$. Let $\kappa=\frac12(\log n+b)$, so that $a=\pi/(2\kappa)=\pi/(\log n+b)$. For fixed $\Lambda$ and $X_1,\dots,X_M$ we have, as $n\to\infty$,
$$\sum_{s\in S_i,s>0}\frac1s=\Big(\frac12\log\frac n2+\beta_i\Big)+\frac12\log2+o(1)=\frac12\log n+\beta_i+o(1).$$
The second part comes from the reflected elements, which have density $\frac12$ except for a bounded number of them, and $\int_{1/2}^1\frac{dx}{2x}=\frac12\log2$. Hence
$$\kappa-\sum_{s\in S_2,s>0}\frac1s\to\frac b2-\beta_2,\quad\kappa-\sum_{s\in S_1,s>0}\frac1s\to\frac b2-\gamma+\beta_2,$$
and by (B5), (B6) these limits differ from $\tau_2$ and $\tau_1$ by at most $1/X_2$.

For each $\Lambda$ fix one choice of $X_1,\dots,X_M$ as above and a number $n_0(\Lambda)$ such that for $n\ge n_0(\Lambda)$ we have $n\ge10X_1$ and the two differences are within $2/X_2$ of $\tau_2$ and $\tau_1$. Let $\Lambda=\Lambda(n)\to\infty$ so slowly that $n\ge n_0(\Lambda(n))$.
From now on the sets $S_1,S_2$ belong to $n$ and $\Lambda(n)$. As $n\to\infty$, $\kappa-\sum_{s\in S_i,s>0}1/s\to\tau_i$, and $S_i$ agrees on $[0,\Lambda(n)]$ with
$$A_2^0=\{1+Mk:k\ge0\},\qquad A_1^0=\{0,1,2,\dots\}\setminus A_2^0 .$$

## B5. Interior signs for the two sets

**Lemma 10.** There is an absolute constant $K_1$, and for each $M$ there is a constant $K_2(M)$, such that for all sufficiently large $n$ (depending on $\epsilon$ and $M$) the following holds for $i=1,2$. Let $m_i$ be the number of elements of $S_i$. If $K_i<k\le m_i/2$ and $z$ is the midpoint between the $k$-th and the $(k+1)$-st level of $S_i$ from the top, then $f_i(z)$ has the sign $(-1)^k$.

*Proof.* Let $y$ be the depth of $z$. By symmetry $y\le(n-1)/2$. We check the hypotheses of Lemma 9. The interval $(y/2,3y/2)$ contains at most one of the points $X_1,\dots,X_M$, because consecutive ones have a ratio larger than $3$ for large $\Lambda$. If it contains one, then $y<2X_1$, and since $n\ge10X_1$ the interval $(y/2,3y/2)$ lies in the upper half of the spectrum, where $S_i=A_i$.
Otherwise the density of $A_i$ is constant on the part of the interval in the upper half. If the interval reaches beyond the centre, then $y>(n-1)/3>2X_1$ for large $n$ and the density is $\frac12$ on both sides of the centre, since $n-1-3y/2\ge(n-1)/4>X_1$. So the counting hypothesis holds with $C_0=8$ and with $\rho_\pm$ equal to the larger and smaller density of $S_i$ on $(y/2,3y/2)$.
The densities of $A_2$ are at least $r=1/M$ and those of $A_1$ are at least $r=1/3$, so $k\ge ry-C_0$. Put $\Delta(y)=\rho_+-\rho_-$. It is $0$ if no $X_m$ lies in $(y/2,3y/2)$. At $X_m$ with $3\le m\le M$ it is $\frac1{m-1}-\frac1m=\frac1{m(m-1)}\le\frac16$. At $X_2$ and $X_1$ it is $\frac16$.

By partial summation, $\Sigma_i(y):=\sum_{s\in S_i,0<s<y}\frac1s\ge\int_1^y\rho^{(i)}(x)\frac{dx}x-C$ with an absolute $C$, where $\rho^{(2)}=\rho$ and $\rho^{(1)}=1-\rho$.

*Block 1.* $\rho^{(1)}\ge\frac13$ and $\Delta\le\frac16$. So $\Sigma_1(y)-\Delta(y)\log^+y\ge\frac16\log^+y-C$ with an absolute $C$.

*Block 2.* We claim $\Sigma_2(y)-\Delta(y)\log^+y\ge\frac{2}{5M}\log^+y-C$ with an absolute $C$. If $\Delta(y)=0$, this follows from $\rho\ge1/M$. If $X_m\in(y/2,3y/2)$ with $3\le m\le M$, then the stretch before $X_m$ has density $\frac1m$ and, by (B3), $\log X_{m+1}\le\frac1{10}\log X_m$ (also for $m=M$, where $X_{M+1}=1$).
So $\Sigma_2(y)\ge\frac{9}{10m}\log X_m-C\ge\frac9{10m}\log y-C$, while $\Delta(y)\le\frac1{2m}$. The difference of the coefficients is at least $\frac2{5m}$. If $X_2\in(y/2,3y/2)$, then in the same way $\Sigma_2(y)\ge\frac12\cdot\frac9{10}\log y-C$, and $\Delta=\frac16$.
If $X_1\in(y/2,3y/2)$, the density is at least $\frac12$ on $(X_3,X_1)$ and $\log X_3\le\frac1{10}\log X_1$. So again $\Sigma_2(y)\ge\frac9{20}\log y-C$, and $\Delta=\frac16$. This proves the claim.

For large $n$ the numbers $\tau$ of Lemma 9 for $S_1,S_2$ have absolute value at most $4$. Lemma 9 gives $G^*\ge c\log^+y-C$ and $G\le2\log^+y+C$. For block 1, $c=\frac16$ and $C$ is absolute. For block 2, $c$ and $C$ depend only on $M$. So both hypotheses of Lemma 8 hold as soon as $y$ is larger than a constant that is absolute for block 1 and depends only on $M$ for block 2. Since $y\ge k-1$, this proves the lemma. $\square$

## B6. Edge signs for block 2

Let $s_k=1+Mk$ be the elements of $A_2^0$, $k=0,1,\dots$ By Lemma 7, up to positive factors $f_2(e-s_k)$ tends to $F_2(s_k)$, where $F_2(t)=\int_{-t}^\infty e^{-\tau_2v}W_{A_2^0}(v)dv$.
The functions $W_{A_2^0}(v)$ and $1/\Gamma(\frac{v+1}M)$ have the same simple zeros, and the second derivatives of their logarithms are both $-\sum_k(v+1+Mk)^{-2}$. So $1/\Gamma(\frac{v+1}M)=C'e^{\lambda v}W_{A_2^0}(v)$ with $C'>0$. The logarithmic derivative at $v=0$ gives $\lambda=-\frac1M\psi(\frac1M)$. By (B6),
$$e^{-\tau_2v}W_{A_2^0}(v)=\frac1{C'}e^{-2v/M}\frac1{\Gamma(\frac{v+1}M)} .$$
With $x=(v+1)/M$, $F_2(s_k)$ is a positive multiple of $E_k=\int_{-k}^\infty e^{-2x}g(x)\,dx$.

**Lemma 11.** $(-1)^kE_k>0$ for all $k\ge0$.

*Proof.* $E_0>0$. $E_1=e^2\int_0^\infty e^{-2u}(u-1)/\Gamma(u)\,du=e^2I_1(2)<0$ because $2>b_*$. Let $D_k=\int_{-k-1}^{-k}e^{-2x}|g(x)|dx$. Then $E_{k+1}=E_k-(-1)^kD_k$. From $|g(x-1)|=|x-1||g(x)|$ we get $D_{k+1}=e^2\int_{-k-1}^{-k}e^{-2x}|x-1||g(x)|dx>D_k$.
So $E_{k+2}-E_k=(-1)^k(D_{k+1}-D_k)$ has the sign $(-1)^k$, and the claim follows by induction from $E_0>0$ and $E_1<0$. $\square$

## B7. Edge signs for block 1

By Lemma 7, up to positive factors $f_1(e-t)$ tends to $F_1(t)=\int_{-t}^\infty e^{-\tau_1v}W_{A_1^0}(v)dv$. From $1/\Gamma(v)=ve^{\gamma v}\prod_{s\ge1}(1+v/s)e^{-v/s}=e^{\gamma v}W_{A_1^0}(v)W_{A_2^0}(v)$, from B6 and from (B6) we get, with positive constants,
$$e^{-\tau_1v}W_{A_1^0}(v)=C''e^{-b_1v}h_M(v),\qquad h_M(v)=\frac{\Gamma(\frac{v+1}M)}{M\,\Gamma(v)}=\frac{\Gamma(1+\frac{v+1}M)}{(v+1)\Gamma(v)} .$$
Indeed the exponent is $-\tau_1-\gamma+\lambda=-b_1$. As $M\to\infty$, $h_M(v)\to h(v)=\frac1{(v+1)\Gamma(v)}$ locally uniformly on $\mathbb R$. For $v\ge0$ and $M\ge4$, $\Gamma(1+x)\le1$ on $[0,1]$ and the monotonicity of $\Gamma$ on $[2,\infty)$ give $0\le h_M(v)\le(1+\Gamma(1+\frac{v+1}4))\,g(v)$. The right side times $e^{-b_1v}$ is integrable, since by Stirling's formula it decays faster than every exponential. So for each fixed $t$
$$\int_{-t}^\infty e^{-b_1v}h_M(v)dv\to G(t):=\int_{-t}^\infty e^{-b_1v}h(v)\,dv\qquad(M\to\infty).\tag{B7}$$
The elements of $A_1^0$ that are at most $M$ are $s_0=0$ and $s_k=k+1$ for $1\le k\le M-1$.

**Lemma 12.** There is $\epsilon_0>0$ such that for $0<\epsilon\le\epsilon_0$: $G(0)>0$ and $(-1)^kG(k+1)>0$ for all $k\ge1$.

*Proof.* $G(0)>0$ because $h>0$ on $(0,\infty)$. With $v=u-2$ and $\frac{g(u-2)}{u-1}=\frac{u-2}{\Gamma(u)}$, $G(2)=e^{2b_1}I_2(b_1)<0$ because $b_1>b_2$. With $v=u-3$ and $\frac{g(u-3)}{u-2}=\frac{(u-1)(u-3)}{\Gamma(u)}$,
$G(3)=e^{3b_1}\int_0^\infty e^{-b_1u}\frac{(u-1)(u-3)}{\Gamma(u)}du$. By (N3) this is positive at $b_1=b_2$, and by continuity it is positive for $b_1=b_2+\epsilon/2$ with $\epsilon\le\epsilon_0$.
For $k\ge2$ the function $h$ has the sign $(-1)^k$ on $(-k-1,-k)$, since $g$ has the sign $(-1)^{k+1}$ and $v+1<0$. Put $D'_k=\int_{-k-1}^{-k}e^{-b_1v}|h(v)|dv$. Then $G(k+1)=G(k)+(-1)^kD'_k$ for $k\ge2$. From $h(v-1)=\frac{(v-1)(v+1)}v h(v)$ and $|v|\ge2$ we get $|h(v-1)|=(|v|-\frac1{|v|})|h(v)|\ge\frac32|h(v)|$.
So $D'_{k+1}\ge\frac32e^{b_1}D'_k>D'_k$, because $b_1>b_2>-0.06$. Hence for $k\ge1$ the difference $G(k+3)-G(k+1)=(-1)^{k+1}D'_{k+1}+(-1)^{k+2}D'_{k+2}$ has the sign $(-1)^k$. The claim follows by induction from $G(2)<0$ and $G(3)>0$. $\square$

## B8. End of the construction

Let $0<\epsilon\le\epsilon_0$, $\epsilon<1/4$. Let $K_1$ be the absolute constant of Lemma 10. By (B7) and Lemma 12 we can fix $M\ge4/\epsilon$ with $M>K_1+1$ such that $(-1)^kF_1(s_k)>0$ for the elements $s_k$ of $A_1^0$ with $0\le k\le K_1$. Let $K_2=K_2(M)$. By Lemma 11, $(-1)^kF_2(s_k)>0$ for all elements of $A_2^0$ with $k\le K_2$.

Let $n$ be large. For $i=1,2$ let $s_0<s_1<\dots<s_{m-1}$ be the depths in $S_i$, $m=m_i$. For $0\le k\le K_i$ let $y_k=s_k$. For $K_i<k\le m/2$ let $y_k=\frac12(s_{k-1}+s_k)$. By Lemma 7 (applied to finitely many fixed depths) and Lemma 10, $f_i(e-y_k)$ has the sign $(-1)^k$ for $0\le k\le m/2$.
Since $S_i$ is symmetric, $f_i(-z)=(-1)^mf_i(z)$. For $m/2<k\le m$ put $y_k=n-1-y_{m-k}$. Then $f_i(e-y_k)$ has the sign $(-1)^m(-1)^{m-k}=(-1)^k$. For $k>K_i$ and $k<m-K_i$ the point $y_k$ is the midpoint of $s_{k-1}$ and $s_k$. For $k\ge m-K_i$ it is $s_{k-1}$. So $y_0<y_1<\dots<y_m$, and $f_i$ has alternating signs at these $m+1$ points. Being of degree $m$, it has $m$ real zeros.

By B1, $\alpha_{n,2}\ge a=\pi/(\log n+b)$ for all large $n$. So $c_n\le b\le b_2+\epsilon$ for all large $n$. As $\epsilon$ was arbitrary, $\limsup c_n\le b_2$. With Part A the theorem is proved. $\square$

---

## C. Remarks and scope

- **Alternating split.** Its constant is $b_*-\log2$ by the one-channel expansion of the proposers' note (Section 10). This is used only for the comparison in the consequences, not in the proof of the theorem.
- **What is not proved.** No rate of convergence $c_n\to b_2$ is claimed, and the exact optimum at finite $n$ stays open. The number of channels is two.
- **Closest earlier result.** The proposers' note, Section 13: $\gamma-1\le\liminf c_n\le\limsup c_n\le b_*-\log2$. Lemmas 1, 2 and 6, part (d) of A2 and formula (B1) are taken from that note with their proofs rewritten. New are the limit inequality (Lemma 3), the residue limit (Lemma 4), the kernel lemma (Lemma 5), the value $b_2$, the unequal split with slowly changing densities and its analysis (Lemmas 7 to 12).
E
grep -n ';' out/proof.md | grep -v '\$' | head; date -u; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-170| head -30

description:
Write Part B of the proof and check the search
````

### TOOL RESULT  2026-12-27T01:17:17

````
Sun Dec 27 01:17:17 UTC 2026
````

### TOOL CALL Bash  2026-12-27T01:18:11

````
command:
cd /WORK/PC-9009131; date -u; for i in $(seq 1 10); do [ $(pgrep -fc "out/src/search_split.py") -le 1 ] && break; sleep 10; done; date -u; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-230| head -30

description:
Wait briefly for the search and show its results
````

### TOOL RESULT  2026-12-27T01:19:52

````
Sun Dec 27 01:18:11 UTC 2026
Sun Dec 27 01:19:52 UTC 2026
````

### TOOL CALL Bash  2026-12-27T01:20:25

````
command:
cd /WORK/PC-9009131; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: c_n -> b_2, the root of int_0^oo exp(-b u)(u-2)/Gamma(u) du = 0.  Run: python3 -I verify.py
Parts marked PROOF use interval or exact rational arithmetic. Parts marked TEST are floating-point tests of statements proved in proof.md."""
import json, math, os, random, sys, time
from fractions import Fraction as Fr
import numpy as np, mpmath
from mpmath import mp, iv, mpf
iv.dps = 60; mp.dps = 50
T0 = time.time(); HERE = os.path.dirname(os.path.abspath(__file__)); RES = {}
def report(n, ok, text):
    RES[n] = bool(ok); print("CLAIM %d: %s %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)
def q(x):                                   # rational -> interval
    x = Fr(x); return iv.mpf(x.numerator) / iv.mpf(x.denominator)
# ---------------------------------------------------------------- interval enclosure of 1/Gamma at positive rationals
BER = [Fr(1, 6), Fr(-1, 30), Fr(1, 42), Fr(-1, 30), Fr(5, 66), Fr(-691, 2730), Fr(7, 6), Fr(-3617, 510), Fr(43867, 798),
       Fr(-174611, 330), Fr(854513, 138), Fr(-236364091, 2730), Fr(8553103, 6), Fr(-23749461029, 870), Fr(8615841276005, 14322)]
def rgamma_iv(u):
    """1/Gamma(u), u>0 rational. Shift to x=u+30 and Stirling series. For real x>0 the remainder is between 0 and the first omitted term."""
    u = Fr(u); assert u > 0
    x = u + 30; X = q(x); pr = iv.mpf(1)
    for i in range(30): pr *= q(u + i)
    s = (X - q(Fr(1, 2))) * iv.log(X) - X + iv.log(2 * iv.pi) / 2
    for k in range(1, 15): s += q(BER[k - 1] / (2 * k * (2 * k - 1))) / X ** (2 * k - 1)
    k = 15; t = q(BER[k - 1] / (2 * k * (2 * k - 1))) / X ** (2 * k - 1)
    s += iv.mpf([min(0, t.a), max(0, t.b)])
    return pr * iv.exp(-s)
# ---------------------------------------------------------------- quadrature rule with rational nodes and exactly computed moment defects
NG = 30
def gauss_rule():
    mp.dps = 45; out = []
    for i in range(NG):
        x = mpmath.findroot(lambda t: mpmath.legendre(NG, t), mpmath.cos(mpmath.pi * (i + mpf(3) / 4) / (NG + mpf(1) / 2)))
        d = NG * (x * mpmath.legendre(NG, x) - mpmath.legendre(NG - 1, x)) / (x * x - 1); w = 2 / ((1 - x * x) * d * d)
        out.append((Fr(int(mpmath.nint(x * mpf(10) ** 40)), 2 * 10 ** 40), Fr(int(mpmath.nint(w * mpf(10) ** 40)), 2 * 10 ** 40)))
    mp.dps = 50; return out
RULE = gauss_rule()
DEF = []                                    # |sum w t^k - int_{-1/2}^{1/2} t^k|, exact, for k < 2 NG
for k in range(2 * NG):
    ex = Fr(0) if k % 2 else Fr(2, (k + 1) * 2 ** (k + 1)); DEF.append(abs(sum(w * t ** k for t, w in RULE) - ex))
SW = sum(abs(w) for _, w in RULE)
RHO = 3
def quad_iv(b, poly, s=0, U=40):
    """Enclosure of int_0^oo exp(-b u) p(u)/Gamma(u+s) du for rational b in [-1,3], p(u)=prod (u-c), c in poly, integer 0<=s<=2."""
    b = Fr(b); assert -1 <= b <= 3 and 0 <= s <= 2 and len(poly) <= 3 and all(abs(c) <= 3 for c in poly)
    tot = iv.mpf(0)
    for j in range(U):
        c = Fr(2 * j + 1, 2); S = iv.mpf(0)
        for t, w in RULE:
            u = c + t; p = Fr(1)
            for r in poly: p *= u - r
            S += q(w * p) * iv.exp(-q(b * u)) * rgamma_iv(u + s)
        # bound of the integrand on |z-c|<=3: 1/Gamma(z+s)=(z+s)...(z+s+3)/Gamma(z+s+4), Re(z+s+4)>=1.5,
        # |1/Gamma(x+iy)| <= (1/Gamma(x)) sqrt(sinh(pi y)/(pi y)) for x>=1, 1/Gamma(x) <= 1.13 for x>0
        R = c + RHO; B = q(Fr(113, 100)) * iv.sqrt(iv.sinh(3 * iv.pi) / (3 * iv.pi))
        for i in range(4): B *= q(R + s + i)
        for r in poly: B *= q(R + abs(r))
        B *= iv.exp(q(max(-b * (c - RHO), -b * (c + RHO))))
        err = sum(DEF[k] / Fr(RHO) ** k for k in range(2 * NG)) + (SW + 1) * Fr(1, 6) ** (2 * NG) * Fr(6, 5)
        E = B * q(err); tot += S + iv.mpf([-E.b, E.b])
    # tail u>=40: Gamma(u+s)>=Gamma(u)>=39! exp(3.6(u-40)) (psi(x)>=log x-1/x>3.6), |p(u)|<=(u+3)^3<=43^3 exp(0.1(u-40)), exp(-b u)<=exp(40) exp(u-40)
    E = q(Fr(43 ** 3, 2 * math.factorial(39))) * iv.exp(40); return tot + iv.mpf([-E.b, E.b])
pos = lambda I: I.a > 0
neg = lambda I: I.b < 0
E
cat > /tmp/tq.py <<'E'
import sys,time
src=open(sys.argv[1]).read(); exec(src.replace("__file__","sys.argv[1]"))
t=time.time(); mp.dps=50
import random
bad=0; w=0
for i in range(400):
    u=Fr(random.randint(1,10**6),random.choice([10**6,10**5,10**9,23456])); I=rgamma_iv(u); v=mpmath.rgamma(mpf(u.numerator)/u.denominator)
    lo,hi=mpf(I.a),mpf(I.b); bad+= not(lo-abs(v)*mpf(10)**-48<=v<=hi+abs(v)*mpf(10)**-48); w=max(w,(hi-lo)/abs(v))
print("rgamma bad",bad,"rel width",mpmath.nstr(w,3)); print("defect",float(max(DEF)),time.time()-t)
for b,p,s in [(Fr(-58,1000),(2,),0),(Fr(2),(1,),0),(Fr(0),(0,1),2),(Fr(14,10),(1,3),0)]:
    I=quad_iv(b,p,s); f=lambda u: mpmath.exp(-mpf(b.numerator)/b.denominator*u)*mpmath.fprod([u-c for c in p])*mpmath.rgamma(u+s)
    v=mpmath.quad(f,list(range(0,41))+[60]); print(b,p,s,mpmath.nstr(v,25),"width",mpmath.nstr(mpf(I.delta),3),mpf(I.a)<=v<=mpf(I.b),round(time.time()-t,1))
E
time timeout 110 python3 -I /tmp/tq.py out/verify.py; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-200| head -30

description:
Write the interval core of the checker and test it
````

### TOOL RESULT  2026-12-27T01:20:26

````
rgamma bad 0 rel width 1.01e-37
defect 0.11022876045416845 0.28372979164123535
Traceback (most recent call last):
  File "/tmp/tq.py", line 11, in <module>
    I=quad_iv(b,p,s); f=lambda u: mpmath.exp(-mpf(b.numerator)/b.denominator*u)*mpmath.fprod([u-c for c in p])*mpmath.rgamma(u+s)
      ^^^^^^^^^^^^^^
  File "<string>", line 54, in quad_iv
AttributeError: 'MPIntervalContext' object has no attribute 'sinh'. Did you mean: 'sin'?

real	0m0.558s
user	0m0.510s
sys	0m0.048s
````

### TOOL CALL Bash  2026-12-27T01:20:35

````
command:
cd /WORK/PC-9009131; cat > /tmp/ed.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
s=s.replace("iv.sinh(3 * iv.pi)","((iv.exp(3 * iv.pi) - iv.exp(-3 * iv.pi)) / 2)")
s=s.replace("""        x = mpmath.findroot(lambda t: mpmath.legendre(NG, t), mpmath.cos(mpmath.pi * (i + mpf(3) / 4) / (NG + mpf(1) / 2)))
        d = NG * (x * mpmath.legendre(NG, x) - mpmath.legendre(NG - 1, x)) / (x * x - 1); w = 2 / ((1 - x * x) * d * d)
""","""        x = mpmath.cos(mpmath.pi * (i + mpf(3) / 4) / (NG + mpf(1) / 2))
        for _ in range(8):                   # Newton steps, Legendre polynomials by recursion
            p0, p1 = mpf(1), x
            for l in range(2, NG + 1): p0, p1 = p1, ((2 * l - 1) * x * p1 - (l - 1) * p0) / l
            d = NG * (x * p1 - p0) / (x * x - 1); x -= p1 / d
        w = 2 / ((1 - x * x) * d * d)
""")
open(p,"w").write(s)
E
python3 -I /tmp/ed.py out/verify.py; time timeout 110 python3 -I /tmp/tq.py out/verify.py; date -u; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-260| head -30

description:
Fix the quadrature rule and retest
````

### TOOL RESULT  2026-12-27T01:20:39

````
rgamma bad 0 rel width 1.01e-37
defect 1e-40 0.28287363052368164
-29/500 (2,) 0 -0.001204397375897215839098607 width 9.18e-25 True 1.4
2 (1,) 0 -0.04305919579863143917239054 width 9.17e-25 True 2.5
0 (0, 1) 2 0.6374849133135791965677679 width 9.18e-25 True 3.5
7/5 (1, 3) 0 0.1479824293293590266404512 width 9.17e-25 True 4.6

real	0m4.872s
user	0m4.842s
sys	0m0.028s
Sun Dec 27 01:20:39 UTC 2026
````

### TOOL CALL Bash  2026-12-27T01:21:05

````
command:
cd /WORK/PC-9009131; cat >> out/verify.py <<'E'
# ---------------------------------------------------------------- claim 1: the constants (PROOF)
B2 = "-0.0583328181207064623453"; BS = "1.4194974462722288437153"
def claim1():
    st = Fr(1, 10 ** 21); ok = True
    for c, r in ((Fr(B2), 2), (Fr(BS), 1)):
        ok &= pos(quad_iv(c - st, (r,))) and neg(quad_iv(c + st, (r,)))
    ok &= not pos(quad_iv(Fr(B2) + st, (2,)))                 # negative control: wrong side of the root
    ok &= Fr(-6, 100) < Fr(B2) - st and Fr(B2) + st < Fr(-5, 100) and Fr(BS) + st < 2
    gap = q(Fr(BS)) - iv.log(2) - q(Fr(B2)) + iv.mpf([-3e-21, 3e-21]); ok &= pos(gap - q(Fr("0.78468308383298"))) and neg(gap - q(Fr("0.784683083833")))
    report(1, ok, "b_2 = %s +- 1e-21, b_* = %s +- 1e-21, (b_*-log 2) - b_2 in (0.78468308383298, 0.784683083833)" % (B2, BS))
# ---------------------------------------------------------------- claim 2: kernel lemma (N2 PROOF, grid TEST)
def kern(k, t, c, U=45.0, h=1 / 64):
    """Phi_k(t) by Gauss panels in double precision, k=None is infinity."""
    x, w = GL; ed = np.arange(-t, U, 0.5); v = (ed[:, None] + 0.25 + 0.25 * x[None]).ravel(); W = np.tile(w * 0.25, len(ed))
    return float(np.sum(W * np.exp(-c * v) * RG(v) / (1.0 if k is None else v + k)))
GL = np.polynomial.legendre.leggauss(12)
def RG(v):
    from scipy.special import rgamma
    return rgamma(v)
def claim2():
    n2 = quad_iv(0, (0, 1), 2); ok = pos(n2); lo = 9e9; b2 = float(B2)     # (u-1)/((u+1)Gamma(u)) = u(u-1)/Gamma(u+2)
    for c in (b2 - 1e-3, -0.2, -0.4228, -1.0, -2.0):
        for k in (0, 1, 2, 3, 4, 7, 20, 300, None):
            for t in np.linspace(0, 2, 41): lo = min(lo, kern(k, float(t), c) * (1 + (k or 0)))
    ok &= lo > 0; bad = kern(1, 2.0, b2 + 0.01); ok &= bad < 0             # negative control: positivity fails above b_2
    report(2, ok, "kernel lemma: int (u-1)/((u+1)Gamma(u)) du >= %.12f (proof), smallest kernel value on the grid %.2e > 0 (test), control at b_2+0.01: %.2e < 0" % (float(n2.a), lo, bad))
# ---------------------------------------------------------------- claim 3: converse, phase count and limit identity (TEST)
def claim3(trials=1500):
    rng = np.random.default_rng(5); ok = True; worst = 9; cmin = 9; idm = 0; nt = 0
    for _ in range(trials):
        n = int(rng.integers(3, 26)); e = (n - 1) / 2; V = rng.normal(size=(n, 2)) * np.exp(rng.normal() * 0.7 - 0.5)
        if rng.random() < .5: V *= np.exp(rng.normal(size=(n, 1)) * 0.5)
        lam = np.linalg.eigvals(np.diag(np.arange(n) - e) - 1j * V @ V.T); eta = -lam.imag; rho = np.sort(e - lam.real); a = eta.min()
        if a < 1e-7 or eta.max() > 1e3: continue
        nt += 1; ph = lambda v: np.sum(np.angle(v + (e - lam.real) + 1j * eta))
        for m in range(n):
            s = ph(-m) / math.pi; d = min(s - m, m + 1 - s); worst = min(worst, d); ok &= d > -1e-7
        j = np.arange(1, n + 1); ok &= bool(np.all(rho <= j + 4 * np.sqrt(j) + 5) and np.all(rho >= j / 2 - 2))
        v = float(rng.uniform(0.2, 4)); P = np.prod(v + e - lam); w2 = (V ** 2).sum(1)[::-1]
        B = np.prod(v + np.arange(n)) * np.sum(w2 / (v + np.arange(n))); idm = max(idm, abs(B - P.imag) / abs(P)); cmin = min(cmin, math.pi / a - math.log(n))
    ok &= idm < 1e-7 and nt > trials // 2 and cmin > float(B2)
    # two-block limit identity: with F=F_1F_2, (b_1+b_2')F-F' = g_1F_2+g_2F_1, and int_{-r}^oo e^{-bv}(g_1F_2+g_2F_1)dv=0 at the first zero -r of F
    M = 6; b1, bb = 0.05, 1.5 / M
    from scipy.special import gamma, rgamma
    g2 = lambda v: rgamma((v + 1) / M); g1 = lambda v: gamma((v + 1) / M + 1) / (v + 1) * rgamma(v)
    x, wt = GL
    def tail(g, b, v0):
        ed = np.arange(v0, v0 + 60, .5); v = (ed[:, None] + .25 + .25 * x[None]).ravel(); return float(np.sum(np.tile(wt * .25, len(ed)) * np.exp(-b * (v - v0)) * g(v)))
    F1 = lambda v: tail(g1, b1, v); F2 = lambda v: tail(g2, bb, v)
    ts = np.linspace(0.005, 2.6, 520); s = [F1(-t) * F2(-t) for t in ts]; i = next(i for i in range(519) if s[i] * s[i + 1] < 0); lo, hi = ts[i], ts[i + 1]
    for _ in range(50):
        md = (lo + hi) / 2
        if F1(-md) * F2(-md) * s[i] > 0: lo = md
        else: hi = md
    r = lo; ed = np.arange(-r, 40, .5); v = (ed[:, None] + .25 + .25 * x[None]).ravel(); w = np.tile(wt * .25, len(ed)) * np.exp(-(b1 + bb) * v)
    h = np.array([g1(t) * F2(t) + g2(t) * F1(t) for t in v]); val = abs(np.sum(w * h)) / np.sum(w * abs(h)); ok &= val < 1e-9 and r <= 2 + 1e-9
    report(3, ok, "converse: phase bounds, distance bounds and Im P = Q tr K on %d random designs (smallest margin %.1e, smallest c_n %.3f > b_2), edge identity residual %.1e at r_1=%.6f" % (nt, worst, cmin, val, r))
E
cat > /tmp/r.py <<'E'
import sys
src=open(sys.argv[1]).read(); exec(src.replace("__file__","sys.argv[1]"))
for f in sys.argv[2:]: globals()[f]()
E
for f in claim1 claim2 claim3; do timeout 100 python3 -I /tmp/r.py out/verify.py $f & done; wait; date -u; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-260| head -30

description:
Add claims 1 to 3 and run them in parallel
````

### TOOL RESULT  2026-12-27T01:21:10

````
CLAIM 3: PASS converse: phase bounds, distance bounds and Im P = Q tr K on 1499 random designs (smallest margin 9.1e-04, smallest c_n 5.215 > b_2), edge identity residual 2.2e-13 at r_1=1.321172  [1 s]
CLAIM 2: PASS kernel lemma: int (u-1)/((u+1)Gamma(u)) du >= 0.637484913314 (proof), smallest kernel value on the grid 6.45e-03 > 0 (test), control at b_2+0.01: -3.21e-02 < 0  [1 s]
CLAIM 1: PASS b_2 = -0.0583328181207064623453 +- 1e-21, b_* = 1.4194974462722288437153 +- 1e-21, (b_*-log 2) - b_2 in (0.78468308383298, 0.784683083833)  [5 s]
[1]   Done                    timeout 100 python3 -I /tmp/r.py out/verify.py $f
[2]-  Done                    timeout 100 python3 -I /tmp/r.py out/verify.py $f
[3]+  Done                    timeout 100 python3 -I /tmp/r.py out/verify.py $f
Sun Dec 27 01:21:10 UTC 2026
````

## ASSISTANT  2026-12-27T01:21:18

The first three claims pass, including the 21-digit enclosures of b_2 and b_*. Next come the construction tests. The search should also be finishing about now.

### TOOL CALL Bash  2026-12-27T01:21:38

````
command:
cd /WORK/PC-9009131; cat >> out/verify.py <<'E'
# ---------------------------------------------------------------- claim 4: construction (edge integrals PROOF, lemmas TEST)
def logQ_sign(S, v):
    """log|prod(v+s)| and its sign for an array v."""
    d = v[:, None] + S[None, :]; a = np.abs(d); a[a == 0] = 1e-300; return np.log(a).sum(1), 1 - 2 * ((d < 0).sum(1) % 2)
def f_sign(S, kap, y, W=120.0, h=1 / 32):
    """sign of sec(aD)Q_S at depth y (trapezoid rule for (B1), kap=pi/(2a)), and |f|/int|integrand|."""
    u = np.arange(-W, W + h / 2, h) + 1e-7; L, s = [], []
    for i in range(0, len(u), 512):
        l, t = logQ_sign(S, u[i:i + 512] - y); L.append(l); s.append(t)
    L = np.concatenate(L) - kap * np.abs(u) - np.log1p(np.exp(-2 * kap * np.abs(u))); w = np.exp(L - L.max()); x = np.dot(np.concatenate(s), w)
    return (1 if x > 0 else -1), abs(x) / w.sum()
def Gstar(S, y, kap):
    p = np.sort(y - S[S < y]); r = np.sort(S[S > y] - y); k = len(p)
    if k > len(r): return None
    ts = np.abs(1 / r[:k] - 1 / p).sum() + (1 / r[k:]).sum(); return k, kap - ts, kap - (1 / r).sum() + (1 / p).sum()
def claim4():
    from scipy.special import gamma, rgamma
    n3 = quad_iv(Fr(B2), (1, 3)); i2 = quad_iv(2, (1,)); ok = pos(n3) and neg(i2)          # (N3) and I_1(2)<0, PROOF
    x, wt = GL; b2 = float(B2)
    def edge(h, b, t):
        ed = np.arange(-t, 60, .5); v = (ed[:, None] + .25 + .25 * x[None]).ravel(); return float(np.sum(np.tile(wt * .25, len(ed)) * np.exp(-b * (v + t)) * h(v)))
    # (a) sign pattern of block 1 at b_1=b_2+eps/2 for finite M, and of block 2 (Lemmas 11, 12). Control: the pattern fails for b_1 < b_2.
    for eps, M in ((0.2, 100), (0.05, 800)):
        h = lambda v: gamma(1 + (v + 1) / M) / (v + 1) * rgamma(v)
        ok &= edge(h, b2 + eps / 2, 0) > 0 and all((-1) ** k * edge(h, b2 + eps / 2, k + 1.0) > 0 for k in range(1, 26))
        ok &= not edge(h, b2 - eps, 2.0) < 0
    ok &= all((-1) ** k * edge(rgamma, 2.0, float(k)) > 0 for k in range(26))
    # (b) Lemma 8 on random sets
    rng = np.random.default_rng(8); n8 = 0
    while n8 < 60:
        gm = rng.integers(1, rng.integers(2, 7), size=int(rng.integers(8, 60))); S = np.cumsum(gm).astype(float); m = len(S)
        k = int(rng.integers(1, m // 2 + 1)); y = (S[k - 1] + S[k]) / 2; g0 = Gstar(S, y, 0.0); kap = -g0[1] + rng.uniform(13, 22); _, gs, g = Gstar(S, y, kap)
        if gs < math.pi + 1 or 16 * math.exp(math.pi ** 2 / 16) * g * math.exp(-(gs - math.pi) / 2) >= 1: continue
        n8 += 1; sg, _ = f_sign(S, kap, y); ok &= sg == (-1) ** k
    # (c) Lemma 9 on a set with the densities of the proof (steps 4, 3, 2, then 1,2, then 2), at and between the breakpoints
    A = [1]; X = []
    for st, top in (((4,), 20), ((3,), 600), ((2,), 20000), ((1, 2), 200000), ((2,), 1500000)):
        while A[-1] < top:
            for d in st: A.append(A[-1] + d)
        X.append(A[-1])
    A2 = np.array(A, float); al = np.ones(int(A2[-1]) + 1, bool); al[A2.astype(int)] = False; A1 = np.nonzero(al)[0].astype(float); lowest = 9e9
    dens = [(1 / 4, 1 / 3), (1 / 3, 1 / 2), (1 / 2, 2 / 3), (2 / 3, 1 / 2)]
    for S in (A2, A1):
        L = (1 / S[S > 0]).sum()
        for y0 in [X[i] * f for i in range(4) for f in (.7, .95, 1, 1.001, 1.05, 1.4, 2.5, 4)] + [5, 50, 150]:
            i = int(np.searchsorted(S, y0)); y = (S[i - 1] + S[i]) / 2; k, gs, g = Gstar(S, y, L); D = max([abs(u - v) for (u, v), Xm in zip(dens, X) if y / 2 < Xm < 1.5 * y] + [0])
            sg = (1 / S[(S > 0) & (S < y)]).sum(); lowest = min(lowest, gs - (sg - D * math.log(y))); ok &= g <= 2 * math.log(y) + 6
    ok &= lowest > -8
    # (d) Lemma 7: f_j(e-t) against its limit for block 2 with M=3 (levels 1,4,7,...), kappa=sum 1/s + tau_2
    M = 3; t2 = 2 / M + float(mpmath.digamma(mpf(1) / M)) / M; dev = []
    lim = [edge(lambda v: rgamma((v + 1) / M), 2 / M, t) for t in (0.0, 1.0, 2.5, 4.0)]
    for N in (10 ** 2, 10 ** 3, 10 ** 4):
        S = np.arange(1, N, M).astype(float); kap = (1 / S).sum() + t2; r = []
        for t in (0.0, 1.0, 2.5, 4.0):
            v = np.arange(-t - 12, 60, 1 / 200) + 1e-7; l, s = [], []
            for i in range(0, len(v), 1000):
                p, q_ = logQ_sign(S, v[i:i + 1000]); l.append(p); s.append(q_)
            E = np.concatenate(l) - np.log(S).sum() - kap * v - np.logaddexp(0, -2 * kap * (v + t)) - t * 2 / M; r.append(np.dot(np.concatenate(s), np.exp(E)) / 200 * float(mpmath.rgamma(mpf(1) / M)))
        dev.append(max(abs(p - q_) for p, q_ in zip(r, lim)))
    ok &= dev[2] < dev[1] < dev[0] and dev[2] < 0.05
    report(4, ok, "construction: int e^{-b_2 u}(u-1)(u-3)/Gamma >= %.10f and int e^{-2u}(u-1)/Gamma <= %.10f (proof), sign patterns, Lemma 8 on %d sets, Lemma 9 constant %.2f, Lemma 7 errors %s (tests)" % (float(n3.a), float(i2.b), n8, lowest, ["%.3f" % d for d in dev]))
E
timeout 110 python3 -I /tmp/r.py out/verify.py claim4; date -u; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-260| head -30

description:
Add and run claim 4, show search results
````

### TOOL RESULT  2026-12-27T01:21:42

````
Traceback (most recent call last):
  File "/tmp/r.py", line 3, in <module>
    for f in sys.argv[2:]: globals()[f]()
                           ^^^^^^^^^^^^^^
  File "<string>", line 170, in claim4
TypeError: cannot unpack non-iterable NoneType object
Sun Dec 27 01:21:42 UTC 2026
````

### TOOL CALL Bash  2026-12-27T01:21:46

````
command:
cd /WORK/PC-9009131; sed -i 's/((2,), 1500000)/((2,), 2500000)/' out/verify.py
timeout 110 python3 -I /tmp/r.py out/verify.py claim4; date -u; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-260| head -30

description:
Fix the range and rerun claim 4
````

### TOOL RESULT  2026-12-27T01:21:55

````
CLAIM 4: PASS construction: int e^{-b_2 u}(u-1)(u-3)/Gamma >= 0.4725663105 and int e^{-2u}(u-1)/Gamma <= -0.0430591958 (proof), sign patterns, Lemma 8 on 60 sets, Lemma 9 constant -0.10, Lemma 7 errors ['0.043', '0.021', '0.012'] (tests)  [8 s]
Sun Dec 27 01:21:55 UTC 2026
````

### TOOL CALL Bash  2026-12-27T01:21:58

````
command:
cd /WORK/PC-9009131; sleep 25; date -u; cat out/runs/split_*.txt | sort -k1n -k6 | cut -c1-260| head -30; echo "- $(date -u) proof.md written (Parts A and B). verify.py claims 1 to 4 pass. Next: exact finite-n certificate from the search." >> out/log.md

description:
Show search results
````

### TOOL RESULT  2026-12-27T01:22:23

````
Sun Dec 27 01:22:23 UTC 2026
25 7 alt 0.97399 best 0.97397 [1, 3, 5, 7, 9, 11]
25 2 alt 0.97399 best 0.97399 [1, 3, 5, 7, 9, 11]
25 4 alt 0.97399 best 0.97399 [1, 3, 5, 7, 9, 11]
25 6 alt 0.97399 best 0.97399 [1, 3, 5, 7, 9, 11]
25 1 alt 0.97399 best 0.97402 [1, 3, 5, 7, 9, 11]
25 3 alt 0.97399 best 0.97404 [0, 2, 4, 6, 8, 10, 12]
25 5 alt 0.97399 best 0.97407 [0, 2, 4, 6, 8, 10, 12]
49 5 alt 0.89172 best 0.89170 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
49 7 alt 0.89172 best 0.89170 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]
49 3 alt 0.89172 best 0.89171 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
49 2 alt 0.89172 best 0.89172 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]
49 4 alt 0.89172 best 0.89172 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]
49 6 alt 0.89172 best 0.89172 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]
49 1 alt 0.89172 best 0.89173 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
101 1 alt 0.84204 best 0.83395 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 36, 38, 40, 42, 44, 46, 47, 49, 50]
101 5 alt 0.84204 best 0.83404 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 27, 29, 31, 34, 36, 38, 39, 40, 41, 45, 47, 48, 49, 50]
101 3 alt 0.84204 best 0.83493 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 30, 32, 33, 34, 36, 40, 42, 43, 44, 46, 48, 50]
101 2 alt 0.84204 best 0.83847 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 30, 32, 34, 38, 40, 41, 42, 44, 46, 48]
101 4 alt 0.84204 best 0.83928 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 40, 41, 43, 45, 49]
101 6 alt 0.84204 best 0.84204 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49]
101 7 alt 0.84204 best 0.84368 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 26, 28, 29, 30, 32, 33, 35, 37, 39, 41, 43, 46, 49]
201 1 alt 0.81329 best 0.74958 [1, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 33, 35, 37, 39, 41, 42, 44, 45, 48, 50, 52, 53, 55, 57, 58, 59, 61, 62, 63, 64, 66, 67, 69, 71, 73, 74, 75, 76, 78, 79, 80, 83, 84, 85, 88, 89, 91, 92, 93, 95, 96, 98, 
201 2 alt 0.81329 best 0.80702 [1, 3, 5, 7, 9, 11, 13, 15, 18, 21, 23, 25, 27, 28, 29, 31, 34, 36, 37, 40, 42, 44, 46, 47, 48, 49, 51, 53, 56, 57, 59, 62, 63, 64, 66, 70, 71, 74, 76, 79, 80, 82, 84, 86, 90, 91, 94, 96, 97, 98, 99]
201 7 alt 0.81329 best 0.80855 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 22, 24, 26, 28, 31, 32, 34, 37, 42, 44, 46, 47, 51, 53, 55, 58, 60, 61, 63, 65, 66, 67, 68, 69, 70, 72, 74, 76, 78, 80, 83, 85, 87, 90, 92, 94, 96, 97, 99, 100]
201 5 alt 0.81329 best 0.80950 [0, 2, 4, 6, 8, 10, 12, 14, 15, 17, 19, 22, 24, 27, 29, 30, 32, 34, 37, 39, 40, 42, 44, 47, 48, 50, 51, 53, 55, 57, 58, 60, 63, 64, 68, 69, 70, 73, 74, 77, 82, 84, 86, 87, 89, 90, 92, 95, 96, 98]
201 6 alt 0.81329 best 0.81058 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 22, 23, 25, 28, 29, 31, 33, 35, 37, 39, 41, 45, 47, 49, 51, 53, 55, 56, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 79, 83, 85, 87, 89, 91, 93, 95, 97, 99]
201 4 alt 0.81329 best 0.81329 [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 77, 79, 81, 83, 85, 87, 89, 91, 93, 95, 97, 99]
201 3 alt 0.81329 best 0.81596 [0, 2, 4, 6, 8, 10, 12, 14, 16, 19, 21, 23, 26, 28, 29, 31, 33, 35, 38, 40, 41, 44, 45, 47, 49, 50, 52, 55, 57, 58, 61, 63, 66, 68, 70, 71, 73, 75, 77, 80, 81, 82, 83, 88, 89, 92, 94, 95, 96, 97, 98, 100]
````

### TOOL CALL Bash  2026-12-27T01:22:41

````
command:
cd /WORK/PC-9009131; cat > out/src/family.py <<'E'
# Structured symmetric splits at finite n. A_2 = 1, steps from a head, step 2 up to X, then periods (1, 2 repeated q times) until balanced, then 2.
# usage: family.py n outfile procs      (best found in a scan, not optimal)
import sys, math, itertools, importlib.util, os
from multiprocessing import Pool
sp=importlib.util.spec_from_file_location("design",os.path.join(os.path.dirname(os.path.abspath(__file__)),"design.py")); d=importlib.util.module_from_spec(sp); sp.loader.exec_module(d)
n=int(sys.argv[1]); L=math.log(n)
def A2(head,X,q,N):
    top=(n-1)//2; A=[1]
    for h in head: A.append(A[-1]+h)
    while A[-1]+2<=X: A.append(A[-1]+2)
    for _ in range(N): A+= [A[-1]+1]; A+=[A[-1]+2*i for i in range(1,q+1)]
    while A[-1]+2<=top: A.append(A[-1]+2)
    return [a for a in A if a<=top]
def ks(U):
    B=set(U)|{n-1-t for t in U}; r=[]
    for S in (sorted(set(range(n))-B),sorted(B)):
        k=d.Block(S,n).kmin((L-1.5)/2,(L+3)/2,1e-3); r.append(9. if k is None else 2*k-L)
    return r
def job(p):
    head,X,q=p; lo,hi=0,max(1,((n-1)//2-X)//(2*q+1)); best=(9,)
    while hi-lo>1:                        # more periods: block 2 gets worse, block 1 better
        N=(lo+hi)//2; r=ks(A2(head,X,q,N)); best=min(best,(max(r),r[0],r[1],head,X,q,N))
        if r[1]>r[0]: hi=N
        else: lo=N
    for N in (lo,hi): r=ks(A2(head,X,q,N)); best=min(best,(max(r),r[0],r[1],head,X,q,N))
    return best
if __name__=="__main__":
    heads=[(3,),(3,3),(3,3,3),(4,),(4,3),(4,3,3),(5,4,3),(5,3)]
    jobs=[(h,X,q) for h in heads for X in (30,60,120) for q in (1,2,4)]
    with Pool(int(sys.argv[3])) as p, open(sys.argv[2],"w") as f:
        res=sorted(p.imap_unordered(job,jobs),key=lambda t:t[0])
        for r in res: print(*r,file=f)
    print(*res[0])
E
export OMP_NUM_THREADS=1; pgrep -fc search_split.py; time timeout 110 python3 -I out/src/family.py 2001 out/runs/family_2001.txt 30; head -12 out/runs/family_2001.txt

description:
Scan a structured design family at n=2001
````

### TOOL RESULT  2026-12-27T01:22:56

````
0
0.44677734375 0.4456787109375 0.44677734375 (3, 3) 120 1 261

real	0m14.747s
user	5m30.779s
sys	0m17.525s
0.44677734375 0.4456787109375 0.44677734375 (3, 3) 120 1 261
0.466552734375 0.4654541015625 0.466552734375 (3,) 60 2 171
0.466552734375 0.4654541015625 0.466552734375 (3,) 120 1 173
0.4951171875 0.4951171875 0.4072265625 (3, 3, 3) 120 1 293
0.523681640625 0.521484375 0.523681640625 (3,) 60 1 87
0.5775146484375 0.5775146484375 0.352294921875 (3,) 120 2 176
0.5797119140625 0.5775146484375 0.5797119140625 (3,) 30 2 69
0.5972900390625 0.5972900390625 0.295166015625 (3, 3) 60 2 188
0.620361328125 0.620361328125 0.4072265625 (4, 3) 120 1 293
0.62255859375 0.62255859375 0.620361328125 (3, 3) 60 1 105
0.6533203125 0.6533203125 0.3050537109375 (3,) 30 4 107
0.6632080078125 0.6632080078125 0.662109375 (4,) 120 1 200
````

### TOOL CALL Bash  2026-12-27T01:23:25

````
command:
cd /WORK/PC-9009131; cat > out/src/make_certificate.py <<'E'
# usage: make_certificate.py n "3,3" X q N c outfile : records rational width and sign-change points for both blocks (search side only)
import sys, json, math, importlib.util, os
from fractions import Fraction as Fr
n=int(sys.argv[1]); head=[int(t) for t in sys.argv[2].split(",")]; X,q,N=map(int,sys.argv[3:6]); c=float(sys.argv[6])
sys.argv=[sys.argv[0],str(n),"","1"]+sys.argv[7:]
D=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location("family",os.path.join(D,"family.py")); F=importlib.util.module_from_spec(sp); sp.loader.exec_module(F); d=F.d
U=F.A2(head,X,q,N); a=Fr(math.floor(math.pi/(math.log(n)+c)*10**5),10**5); kap=math.pi/(2*float(a)); B=set(U)|{n-1-t for t in U}; pts=[]
import numpy as np
for S in (sorted(set(range(n))-B),sorted(B)):
    b=d.Block(S,n); ker=-kap*b.u-np.log1p(np.exp(-2*kap*b.u)); m=b.m; P=[S[0]]; assert b.val(S[0],ker)>0
    for k in range(1,m//2+1):
        g=S[k]-S[k-1]; ys=[(S[k-1]+S[k])/2,S[k]]+[S[k-1]+round(f*g/d.H)*d.H for f in (.65,.8,.9)]
        P.append(next(y for y in ys if (-1)**k*b.val(y,ker)>0))
    pts.append([int(16*y) for y in P])
json.dump({"n":n,"width":[a.numerator,a.denominator],"block2_upper_half_depths":U,"points_times_16":pts},open(sys.argv[4],"w"))
print("a=",a,"c=",math.pi/float(a)-math.log(n))
E
export OMP_NUM_THREADS=1
python3 -I out/src/make_certificate.py 2001 3,3 120 1 261 0.4475 out/split_certificate.json; ls -la out/split_certificate.json
sed 's/for X in (30,60,120) for q in (1,2,4)/for X in (100,200,400) for q in (1,2)/' out/src/family.py > /dev/null
cat >> out/verify.py <<'E'
# ---------------------------------------------------------------- claim 5: explicit design for n=2001, exact rational arithmetic (PROOF)
def exact_f(S, n, a):
    """Integer coefficients (up to a positive factor) of sec(a d/dz)Q_S in the variable w=2z=(n-1)-2*depth."""
    Q = [1]                                  # S symmetric: product over pairs (w^2-c^2), times w for the central level
    cs = sorted({abs(n - 1 - 2 * s) for s in S}); z = 0 in cs; cs = [c for c in cs if c]
    assert len(S) == 2 * len(cs) + z and all(n - 1 - s in S for s in S)
    for c in cs:                             # polynomial in t=w^2, ascending
        c2 = c * c; R = [0] * (len(Q) + 1)
        for i, x in enumerate(Q): R[i + 1] += x; R[i] -= c2 * x
        Q = R
    h = len(cs); al = 4 * a * a; p, r = al.numerator, al.denominator    # d/dz = 2 d/dw
    Ej = [1]                                 # secant numbers: sum_j C(2k,2j)(-1)^j E_j = 0
    row = lambda N: math.comb
    for k in range(1, h + 1):
        t = 0; b = 1
        for j in range(k):                   # b = C(2k,2j)
            t += b * Ej[j] * (-1) ** (k - 1 - j); b = b * (2 * k - 2 * j) * (2 * k - 2 * j - 1) // ((2 * j + 1) * (2 * j + 2))
        Ej.append(t)
    Pj = [Ej[j] * p ** j * r ** (h - j) for j in range(h + 1)]; out = []
    for l in range(h + 1):                   # coefficient of w^(2l+z): sum_j E_j al^j C(2l+z+2j,2j) q_{l+j}
        t = 0; b = 1; d = 2 * l + z
        for j in range(h - l + 1):
            t += Pj[j] * b * Q[l + j]; b = b * (d + 2 * j + 1) * (d + 2 * j + 2) // ((2 * j + 1) * (2 * j + 2))
        out.append(t)
    return out, z
def exact_sign(co, z, num, den):
    """sign at w=num/den, den>0."""
    A, B = num * num, den * den; v = 0; pw = 1
    for x in reversed(co): v = v * A + x * pw; pw *= B
    s = (v > 0) - (v < 0); return s * ((num > 0) - (num < 0)) if z else s
def count_changes(S, n, a, pts16):
    co, z = exact_f(S, n, a); m = len(S); assert all(x < y for x, y in zip(pts16, pts16[1:])) and pts16[-1] <= 8 * (n - 1)
    sg = [exact_sign(co, z, 8 * (n - 1) - y, 8) for y in pts16]         # w = (n-1) - 2*depth, depth=y/16
    full = sg + [(-1) ** m * s for y, s in reversed(list(zip(pts16, sg))) if y < 8 * (n - 1)]
    return sum(1 for s, t in zip(full, full[1:]) if s * t < 0), m
def claim5():
    sys.set_int_max_str_digits(0) if hasattr(sys, "set_int_max_str_digits") else None
    # exact_f against the definition for a small set, and a negative control: at a larger width real zeros are lost
    S = [0, 2, 3, 5]; a = Fr(1, 3); co, z = exact_f(S, 6, a); D = lambda p: [i * x for i, x in enumerate(p)][1:]
    Qz = [Fr(1)]
    for s in S:
        c = Fr(5, 2) - s; Qz = [(Qz[i - 1] if i else 0) - (c * Qz[i] if i < len(Qz) else 0) for i in range(len(Qz) + 1)]
    q2 = D(D(Qz)); q4 = D(D(q2)); f = [Qz[i] + a * a / 2 * (q2[i] if i < len(q2) else 0) + 5 * a ** 4 / 24 * (q4[i] if i < len(q4) else 0) for i in range(5)]
    g = [Fr(co[i // 2], 1) * 2 ** i if i % 2 == 0 else Fr(0) for i in range(5)]; ok = z is False and all(x * g[4] == y * f[4] for x, y in zip(f, g))
    d = json.load(open(os.path.join(HERE, "split_certificate.json"))); n = d["n"]; a = Fr(*d["width"]); U = d["block2_upper_half_depths"]
    ok &= all(0 <= s <= (n - 1) // 2 for s in U); S2 = set(U) | {n - 1 - s for s in U}; S1 = set(range(n)) - S2; cnt = []
    for S, p in zip((S1, S2), d["points_times_16"]):
        c, m = count_changes(S, n, a, p); cnt.append((c, m)); ok &= c == m
    c = iv.pi / q(a) - iv.log(n); ok &= neg(c - q(Fr(BS)) + iv.log(2) + q(Fr(1, 100)))
    T = [0, 2, 3, 5]; bad = count_changes(T, 6, Fr(3), [0, 20, 40]); good = count_changes(T, 6, Fr(1, 3), [0, 20, 40]); ok &= good[0] == 4 and bad[0] < 4
    report(5, ok, "exact certificate: n=%d, sign changes/degree %s, so alpha_{n,2} >= %s and c_n <= %.5f < b_*-log 2 = 0.72635 (control: width 3 on a 4-level set gives %d of 4)" % (n, cnt, a, float(c.b) + 5e-6, bad[0]))
if __name__ == "__main__":
    for f in (claim1, claim2, claim3, claim4, claim5):
        try: f()
        except Exception as ex: report(int(f.__name__[-1]), False, repr(ex))
    print("ALL PASS" if len(RES) == 5 and all(RES.values()) else "SOME CLAIM FAILED"); sys.exit(0 if len(RES) == 5 and all(RES.values()) else 1)
E
sed -i '/row = lambda N: math.comb/d' out/verify.py
sed -i 's/if __name__ == "__main__":/if __name__ == "__main__":/' out/verify.py
sed -i 's/exec(src.replace("__file__","sys.argv\[1\]"))/exec(src.replace("__file__","sys.argv[1]").replace("__main__","x"))/' /tmp/r.py
time timeout 115 python3 -I /tmp/r.py out/verify.py claim5

description:
Create the exact certificate and check it as claim 5
````

### TOOL RESULT  2026-12-27T01:23:54

````
a= 39031/100000 c= 0.44756554630528633
-rw-rw-r-- 1 user user 9505 Dec 27 01:23 out/split_certificate.json
CLAIM 5: PASS exact certificate: n=2001, sign changes/degree [(742, 742), (1259, 1259)], so alpha_{n,2} >= 39031/100000 and c_n <= 0.44757 < b_*-log 2 = 0.72635 (control: width 3 on a 4-level set gives 0 of 4)  [28 s]

real	0m28.448s
user	0m28.397s
sys	0m0.033s
````

### TOOL CALL Bash  2026-12-27T01:24:07

````
command:
cd /WORK/PC-9009131; cat > /tmp/ed2.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
s=s.replace("""    report(5, ok, "exact certificate""","""    # end-to-end TEST: couplings and eigenvalues of the full matrix H for a split at n=21
    n0 = 21; a0 = 0.9; e0 = 10.0; V = np.zeros((n0, 2)); D0 = np.arange(n0) - e0
    for i in (0, 1):
        S = [s for s in range(n0) if s % 2 == i]; co, z = exact_f(S, n0, Fr(9, 10)); full = [0.0] * (2 * len(co) - 1 + z)
        for l, x in enumerate(co): full[2 * l + z] = mpf(x) / mpf(co[-1])
        ro = [mpmath.re(x) / 2 for x in mpmath.polyroots(full[::-1], maxsteps=200, extraprec=200)]; de = [e0 - s for s in S]
        for x in de:
            P = mpmath.fprod([mpmath.mpc(x - y, a0) for y in ro]); dq = mpmath.fprod([x - y for y in de if y != x]); V[int(x + e0), i] = float(mpmath.sqrt(P.imag / dq))
    im = -np.linalg.eigvals(np.diag(D0) - 1j * V @ V.T).imag; ok &= abs(im - a0).max() < 1e-5
    report(5, ok, "exact certificate""").replace("""gives %d of 4)" % (n, cnt, a, float(c.b) + 5e-6, bad[0]))""","""gives %d of 4), eigenvalue test at n=21: widths within %.0e of 0.9" % (n, cnt, a, float(c.b) + 5e-6, bad[0], abs(im - a0).max()))""")
open(p,"w").write(s)
E
python3 -I /tmp/ed2.py out/verify.py
sed 's/for X in (30,60,120) for q in (1,2,4)/for X in (120,300,600) for q in (1,2)/; s/heads=\[.*\]$/heads=[(3,3),(3,3,3),(3,3,3,3),(4,3,3),(4,3,3,3)]/; s/1e-3)/4e-3)/' out/src/family.py > out/src/family_large.py
export OMP_NUM_THREADS=1
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; tail -7 check_output.txt | cut -c1-330) &
(timeout 115 python3 -I out/src/family_large.py 6001 out/runs/family_6001.txt 28; echo fam $?) &
wait; head -5 out/runs/family_6001.txt; date -u

description:
Run the full checker and a larger-n scan in parallel
````

### TOOL CALL Bash  2026-12-27T01:24:09

````
command:
cd /WORK; T=/TOOLS; for n in PC-91047 PC-9009131; do python3 -I $T/list_issues.py $n | tail -3; done; python3 -I $T/list_issues.py --comments 9131 PC-9009131 | tail -5 | cut -c1-400; for a in quant-ph/9804020 1805.03153 2612.00388; do echo "== $a"; timeout 60 python3 -I $T/list_citing.py $a --grep picket,width,channel,secant,equally 2>&1 | tail -8 | cut -c1-200; done

description:
Repeat the public issue and citing-paper checks
````

### TOOL CALL WebSearch  2026-12-27T01:24:10

````
query:
optimal minimal resonance width two decay channels equally spaced levels picket fence asymptotic pi/log n constant reciprocal gamma integral

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T01:24:11

````
query:
doctoral thesis spectral abscissa optimal finite rank dissipative perturbation equally spaced spectrum effective Hamiltonian maximal smallest width channels

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T01:24:12

````
query:
github.io OR zenodo "loss channels" equally spaced spectrum "alternating split" two-channel decay widths sharp constant log n

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T01:24:12

````
query:
polynomial with prescribed real part at integers zeros below horizontal line maximal distance sec(aD) real zeros theorem Hermite-Biehler two channels rank two imaginary part

mode:
standard
````

### TOOL RESULT  2026-12-27T01:24:54

````
exit 1
CLAIM 1: PASS b_2 = -0.0583328181207064623453 +- 1e-21, b_* = 1.4194974462722288437153 +- 1e-21, (b_*-log 2) - b_2 in (0.78468308383298, 0.784683083833)  [5 s]
CLAIM 2: PASS kernel lemma: int (u-1)/((u+1)Gamma(u)) du >= 0.637484913314 (proof), smallest kernel value on the grid 6.45e-03 > 0 (test), control at b_2+0.01: -3.21e-02 < 0  [6 s]
CLAIM 3: PASS converse: phase bounds, distance bounds and Im P = Q tr K on 1499 random designs (smallest margin 9.1e-04, smallest c_n 5.215 > b_2), edge identity residual 2.2e-13 at r_1=1.321172  [6 s]
CLAIM 4: PASS construction: int e^{-b_2 u}(u-1)(u-3)/Gamma >= 0.4725663105 and int e^{-2u}(u-1)/Gamma <= -0.0430591958 (proof), sign patterns, Lemma 8 on 60 sets, Lemma 9 constant -0.10, Lemma 7 errors ['0.043', '0.021', '0.012'] (tests)  [14 s]
CLAIM 5: FAIL exact certificate: n=2001, sign changes/degree [(742, 742), (1259, 1259)], so alpha_{n,2} >= 39031/100000 and c_n <= 0.44757 < b_*-log 2 = 0.72635 (control: width 3 on a 4-level set gives 0 of 4), eigenvalue test at n=21: widths within 5e-01 of 0.9  [43 s]
SOME CLAIM FAILED
[1]-  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; tail -7 check_output.txt | cut -c1-330 )
0.43798828125 0.43359375 0.43798828125 (3, 3, 3) 300 1 884
fam 0
[2]+  Done                    ( timeout 115 python3 -I out/src/family_large.py 6001 out/runs/family_6001.txt 28; echo fam $? )
0.43798828125 0.43359375 0.43798828125 (3, 3, 3) 300 1 884
0.43798828125 0.43359375 0.43798828125 (3, 3, 3) 120 1 505
0.4423828125 0.4423828125 0.4423828125 (3, 3) 120 1 371
0.4423828125 0.4423828125 0.4423828125 (3, 3) 300 1 706
0.46435546875 0.4599609375 0.46435546875 (3, 3, 3, 3) 120 1 572
Sun Dec 27 01:24:54 UTC 2026
````

### TOOL RESULT  2026-12-27T01:25:06

````
0 issue(s) name PC-91047
0 issue(s) name PC-9009131

Schuture, 2026-12-27T01:04:48Z
  Thank you for proposing this problem. It has been accepted as PC-91047 and will be listed in Physics Commons with proposer credit. 

2 comment(s) on #9131
== quant-ph/9804020
== public issues that name quant-ph/9804020: 0
== papers that cite quant-ph/9804020: 55, 1 with picket/width/channel/secant/equally
  2000-12-01  The decay of quantum systems with a small number of open channels  10.1016/S0370-1573(00)00065-X
== 1805.03153
== public issues that name 1805.03153: 0
== papers that cite 1805.03153: 12, 0 with picket/width/channel/secant/equally
== 2612.00388
== public issues that name 2612.00388: 0
== papers that cite 2612.00388: 1, 0 with picket/width/channel/secant/equally
Shell cwd was reset to /WORK/PC-9009131
````

### TOOL RESULT  2026-12-27T01:25:12

````
Web search results for query: "github.io OR zenodo "loss channels" equally spaced spectrum "alternating split" two-channel decay widths sharp constant log n"

Links: [{"title":"Statistics of resonance states in a weakly open chaotic cavity","url":"https://arxiv.org/pdf/1008.3878"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2601.09628"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2012.02485"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1201.4122v3"},{"title":"Resonance width distribution for open quantum systems","url":"https://arxiv.org/pdf/1112.4919"},{"title":"Probing eigenfunction nonorthogonality by parametric shifts of resonance widths","url":"https://arxiv.org/pdf/1310.6671"},{"title":"Gain and loss in open quantum systems","url":"https://arxiv.org/pdf/1702.08257"},{"title":"Width bifurcation and dynamical phase transitions in open quantum systems","url":"https://arxiv.org/pdf/1303.6537"},{"title":"Decay widths of three-impurity states in the BMN correspondence","url":"https://arxiv.org/pdf/hep-th/0402211"},{"title":"Spectral Decorrelation of Nuclear Levels in the Presence of Continuum Decay","url":"https://arxiv.org/pdf/nucl-th/9511043"}]

The search didn't find the specific source you were after. Nothing from GitHub Pages or Zenodo came up, and no result addressed a sharp constant involving log n. I dropped the site operators and the "sharp constant" phrase, since the search tool doesn't support those operators, so I searched on the core physics terms only.

Results that touch on your topic:

- **Effective number of channels:** A paper on a weakly open chaotic cavity models continuously distributed losses as a finite number M of effective coupling channels, and links M to the absorbing boundary length ([arXiv:1008.3878](https://arxiv.org/pdf/1008.3878)). It also gives a moment-based formula for M: M = 2/(⟨γ²⟩/⟨γ⟩² − 1).
- **Equally spaced spectrum:** A paper on parametric width velocities uses an equidistant ("picket-fence") spectrum with M = 1, 2, 5 and 10 open channels ([arXiv:1310.6671](https://arxiv.org/pdf/1310.6671)). It reports that the finite variance of the widths in that model decays much faster than in the GOE case.
- **Width distributions:** A paper on resonance width distributions for open quantum systems ties the number of non-zero widths to the number of open channels ([arXiv:1112.4919](https://arxiv.org/pdf/1112.4919)).
- **Many channels:** A nuclear-physics study finds that the real parts of complex eigenvalues decorrelate quickly as the number of open channels grows ([arXiv:nucl-th/9511043](https://arxiv.org/pdf/nucl-th/9511043)).

None of these gives the "alternating split" construction or a log n constant. If you need those, try a search on the specific paper or author name, or on "picket fence" with "open channels" and "width distribution".


````

### TOOL RESULT  2026-12-27T01:25:12

````
Web search results for query: "polynomial with prescribed real part at integers zeros below horizontal line maximal distance sec(aD) real zeros theorem Hermite-Biehler two channels rank two imaginary part"

Links: [{"title":"about a problem of hermite and biehler","url":"https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/50818AB1AB1684D056960B5ED608C774/S1446788700003608a.pdf/about-a-problem-of-hermite-and-biehler.pdf"},{"title":"Zeros of reliability polynomials and f-vectors of matroids","url":"https://arxiv.org/pdf/math/9802047"},{"title":"A generalized Hermite–Biehler theorem","url":"https://ar5iv.labs.arxiv.org/html/2302.07018"},{"title":"resolve.cambridge.org","url":"https://resolve.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/about-a-problem-of-hermite-and-biehler/50818AB1AB1684D056960B5ED608C774"},{"title":"On self-adjointness of Poisson summation","url":"https://arxiv.org/pdf/1501.00704"},{"title":"Hermite-Biehler, Routh-Hurwitz, and total positivity","url":"https://arxiv.org/pdf/math/0512591"},{"title":"On conjectures by Csordas, Charalambides and Waleffe","url":"https://arxiv.org/pdf/1501.03394"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0608297v1"},{"title":"Eulerian pairs and Eulerian recurrence systems","url":"https://arxiv.org/pdf/2010.09513"},{"title":"The Real-rootedness of Eulerian Polynomials via the Hermite--Biehler Theorem","url":"https://arxiv.org/pdf/1501.05824"}]

The search didn't find the specific result you described, which involves a polynomial with prescribed real part at the integers, zeros below a horizontal line, and sec(aD). The results cover the classical Hermite-Biehler theory, which is related background.

- **Classical statement:** One paper summarizes the theorem as follows: for a polynomial with complex coefficients whose zeros all have positive imaginary part, the polynomials formed from the real and imaginary parts of the coefficients have only real zeros. (Stoyanov's 2002 note in J. Austral. Math. Soc.)
- **Interlacing form:** Another source says the classical theorem holds that the zeros of two real polynomials strictly interlace exactly when all zeros of their complex combination lie in one open half-plane. (arXiv 2302.07018, "A generalized Hermite–Biehler theorem," extends this to complex linear combinations.)
- **Stability form:** A real polynomial f(x) = p(x²) + x·q(x²) is stable, meaning all its zeros have negative real part, exactly when p(0)·q(0) > 0 and the zeros of p and xq(x²) are nonpositive and strictly interlace. (arXiv 1501.03394)
- **Pólya's extension:** Pólya used the theorem to study zeros of functions with symmetry, arguing via polynomial approximation. (arXiv 1501.00704)

None of these sources mention prescribed real parts at integers, a horizontal-line zero bound, maximal distance, or sec(aD). A targeted search for the originating paper, such as the author names or a phrase like "delay differential equation zeros real part," would be the next step.


````

### TOOL RESULT  2026-12-27T01:25:12

````
Web search results for query: "optimal minimal resonance width two decay channels equally spaced levels picket fence asymptotic pi/log n constant reciprocal gamma integral"

Links: [{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/quant-ph/9804020"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/9804020"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1803.08685v1"},{"title":"Resonance trapping and saturation of decay widths","url":"https://arxiv.org/pdf/nucl-th/9805029"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1007.5247"},{"title":"Probing eigenfunction nonorthogonality by parametric shifts of resonance widths","url":"https://arxiv.org/pdf/1310.6671"},{"title":"Accelerating Quantum Decay by Multiple Tunneling Barriers","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10527801/"},{"title":"Resonant Tunneling in Scalar Quantum Field Theory","url":"https://arxiv.org/pdf/0910.1088"},{"title":"Exotic Heavy Hadrons","url":"https://arxiv.org/pdf/2508.11483"},{"title":"Quark-Hadron Duality","url":"https://arxiv.org/pdf/hep-ph/0009131"}]

The search didn't turn up the specific result you're after: an optimal minimal resonance width for two decay channels on equally spaced levels, or a π/log n constant with a reciprocal-gamma integral. The results only touch the surrounding physics.

- **Picket-fence model with equal coupling:** One paper studies a picket-fence level distribution coupled with equal strength to a single decay channel, analytically. It also notes that a picket fence with equal coupling of the states to the continuum is one case where its conditions hold. (section 3, the properties of a system with picket-fence distributed levels coupled with the same strength to one decay channel is investigated in detail.) Source: arxiv quant-ph/9804020.
- **Resonance trapping:** A related paper on resonance trapping and saturation of decay widths says trapping appears in open many-particle quantum systems at high level density when the coupling to the continuum of decay channels reaches a critical strength. It also reports a saturation of the mean width of the trapped states. Source: arxiv nucl-th/9805029.
- **Equidistant spectrum with several open channels:** A paper on parametric width velocities treats a weakly open chaotic system with an equidistant spectrum and M open channels. It uses a picket-fence model and gives a product identity, ∏ [1 + ω²/(πk)²]⁻¹ = |ω|/sinh|ω|, which leads to a closed-form distribution. Source: arxiv 1310.6671. This is the closest match to the gamma-function-type integrals you mention, though it concerns width velocities rather than an optimal width.

To pin down the π/log n result, I'd search for "picket fence resonance trapping optimal width" or "equidistant levels Gamma function Fourier integral width," or check the reference lists of the Rotter-group papers above.


````

### TOOL RESULT  2026-12-27T01:25:13

````
Web search results for query: "doctoral thesis spectral abscissa optimal finite rank dissipative perturbation equally spaced spectrum effective Hamiltonian maximal smallest width channels"

Links: [{"title":"Numerical approximation of the best decay rate for some dissipative systems","url":"https://ar5iv.labs.arxiv.org/html/1707.09155"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1707.09155"},{"title":"Numerical approximation of the best decay rate for some dissipative systems","url":"https://arxiv.org/pdf/1707.09155"},{"title":"nyu.edu","url":"https://cs.nyu.edu/overton/papers/pdffiles/focm.pdf"},{"title":"cs.nyu.edu","url":"https://cs.nyu.edu/~overton/papers/pdffiles/pseudo.pdf"},{"title":"cs.nyu.edu","url":"https://cs.nyu.edu/~overton/phdtheses/mert.pdf"},{"title":"cs.nyu.edu","url":"https://cs.nyu.edu/overton/papers/pdffiles/eigwave.pdf"},{"title":"Optimizing matrix stability","url":"https://www.academia.edu/1374712/Optimizing_matrix_stability"},{"title":"mitchell tim","url":"https://cs.nyu.edu/media/publications/mitchell_tim.pdf"},{"title":"Optimizing matrix stability","url":"https://www.academia.edu/105563686/Optimizing_matrix_stability"}]

The search did not turn up the specific thesis described in the query (finite-rank dissipative perturbation, equally spaced spectrum, effective Hamiltonian, smallest channel width). The results were related literature on spectral abscissa and decay rates, so treat them as background rather than a match.

- **Decay rates and the spectral abscissa:** An Ammari and Castro paper treats the best decay rate of dissipative systems that are bounded perturbations of skew-adjoint operators, and proposes a projection method to approximate the spectral abscissa. In this paper we propose a numerical method to approximate the best decay rate for some dissipative systems that are bounded perturbation of unbounded skew-adjoint operators.
- **Limits of the spectral abscissa:** Per the damped wave literature, Cox and Zuazua have shown that one may identify the decay rate with the spectral abscissa when d 1 and a is of bounded variation. When d > 1 the spectral abscissa is known to be insufficient. This is relevant if the target thesis works in higher dimensions.
- **Spectral abscissa optimization:** Overton's work on optimal stability and eigenvalue multiplicity addresses minimizing the spectral abscissa over an affine set of matrices, where optimal solutions often have nontrivial Jordan structure. Thus although matrices with nontrivial Jordan structure are rare in the space of all matrices, they appear naturally in spectral abscissa minimization.
- **Thesis candidates:** Overton's PhD thesis collection (Mert) covers spectral and pseudospectral robust stability measures, including the spectral abscissa, but it is not obviously about the finite-rank dissipative perturbation problem.

Next steps: searching with terms like "optimal dissipative perturbation Hamiltonian scattering channels thesis" or "maximal smallest width channel dissipative" on arXiv or university repositories could locate the specific thesis.


````

### TOOL CALL Bash  2026-12-27T01:25:24

````
command:
cd /WORK/PC-9009131; cat > /tmp/ed3.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
s=s.replace("n0 = 21; a0 = 0.9;","n0 = 21; a0 = 0.7;").replace("exact_f(S, n0, Fr(9, 10)); full","exact_f(S, n0, Fr(7, 10)); full")
s=s.replace("""        ro = [mpmath.re(x) / 2 for x in mpmath.polyroots(full[::-1], maxsteps=200, extraprec=200)]; de""","""        zz = mpmath.polyroots(full[::-1], maxsteps=200, extraprec=200); ok &= max(abs(mpmath.im(x)) for x in zz) < 1e-20   # the zeros are real
        ro = [mpmath.re(x) / 2 for x in zz]; de""")
s=s.replace("""    im = -np.linalg.eigvals(""","""    co, z = exact_f([s for s in range(n0) if s % 2], n0, Fr(9, 10)); zz = mpmath.polyroots([mpf(x) / mpf(co[-1]) for x in co[::-1]], maxsteps=200, extraprec=200)
    ok &= max(abs(mpmath.im(x)) for x in zz) > 1e-3 or min(mpmath.re(x) for x in zz) < 0    # negative control: width 0.9 is not realisable by this block
    im = -np.linalg.eigvals(""").replace("widths within %.0e of 0.9","widths within %.0e of 0.7")
open(p,"w").write(s)
E
python3 -I /tmp/ed3.py out/verify.py
cat >> out/log.md <<E
- $(date -u) finite-n scan of a structured family: c=0.4468 at n=2001 and 0.4380 at n=6001 (best found in a scan). Certificate for n=2001 checked in exact arithmetic.
- $(date -u) the first run of the full checker failed claim 5. Cause: the added eigenvalue test used width 0.9 at n=21, which that split cannot realise. Changed to 0.7 with a reality check of the zeros, and kept 0.9 as a negative control.
- $(date -u) repeated the public issue search, the citing-paper lists and four web searches (papers, thesis, personal pages, general theorem). Nothing gives the limit.
E
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" ; cut -c1-420 check_output.txt | tail -3); python3 -I -c "
import platform,scipy;print(platform.python_version(),scipy.__version__)"; gcc --version | head -1; du -sh out; ls out out/runs | head -60; find out -name __pycache__

description:
Fix the test parameter and rerun the full checker
````

### TOOL CALL Bash  2026-12-27T01:25:26

````
command:
cd /WORK; python3 -I /TOOLS/list_citing.py 2302.07018 --grep width,channel,perturbation 2>&1 | tail -5 | cut -c1-200; python3 -I /TOOLS/read_paper.py 2612.00388 | head -12 | cut -c1-600; cd - >/dev/null; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/two-channel-decay-widths/commits" | python3 -I -c "
import sys,json
for c in json.load(sys.stdin): print(c['sha'][:8],c['commit']['committer']['date'],c['commit']['message'][:80])"

description:
Check the nearest paper and the proposers' repository for updates
````

### TOOL RESULT  2026-12-27T01:26:06

````
exit 0
CLAIM 4: PASS construction: int e^{-b_2 u}(u-1)(u-3)/Gamma >= 0.4725663105 and int e^{-2u}(u-1)/Gamma <= -0.0430591958 (proof), sign patterns, Lemma 8 on 60 sets, Lemma 9 constant -0.10, Lemma 7 errors ['0.043', '0.021', '0.012'] (tests)  [14 s]
CLAIM 5: PASS exact certificate: n=2001, sign changes/degree [(742, 742), (1259, 1259)], so alpha_{n,2} >= 39031/100000 and c_n <= 0.44757 < b_*-log 2 = 0.72635 (control: width 3 on a 4-level set gives 0 of 4), eigenvalue test at n=21: widths within 8e-15 of 0.7  [42 s]
ALL PASS
3.12.9 1.16.3
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
256K	out
out:
check_output.txt
log.md
proof.md
runs
sources.md
split_certificate.json
src
verify.py

out/runs:
family_2001.txt
family_6001.txt
split_101_1.txt
split_101_2.txt
split_101_3.txt
split_101_4.txt
split_101_5.txt
split_101_6.txt
split_101_7.txt
split_201_1.txt
split_201_2.txt
split_201_3.txt
split_201_4.txt
split_201_5.txt
split_201_6.txt
split_201_7.txt
split_25_1.txt
split_25_2.txt
split_25_3.txt
split_25_4.txt
split_25_5.txt
split_25_6.txt
split_25_7.txt
split_49_1.txt
split_49_2.txt
split_49_3.txt
split_49_4.txt
split_49_5.txt
split_49_6.txt
split_49_7.txt
out/src/__pycache__
````

### TOOL RESULT  2026-12-27T01:26:22

````
== public issues that name 2302.07018: 0
== papers that cite 2302.07018: 2, 1 with width/channel/perturbation
  2023-08-12  Multiplicative Non-Hermitian Perturbations of Classical β-Ensembles  2308.06627
cache file: /PAPERS/2612.00388.txt (2799 lines)
# Positive defect for entire functions with a prescribed Laguerre-P\'olya real part

arXiv:2612.00388 (fetched 2026-12-26)

## Abstract

Let $\mathcal{H}$ denote the class of nonzero entire functions obtained as uniform limits on compact sets of polynomials whose zeros lie in the closed upper half-plane. The defect of $\omega \in \mathcal{H}$ is the largest number $d$ for which $e^{-idz}\omega(z)$ belongs to $\mathcal{H}$. Given a function $P$ in the Laguerre-Pólya class, we seek a real entire function $Q$ for which $P + iQ \in \mathcal{H}$ has the largest possible defect. We prove that the maximum is attained and depends only on the distinct zeros of $P$. It is positive if and only if the supremum $L_{P}$ of the lengths of op

Full text source: arxiv html

section headings:
2092b5e6 2026-12-26T13:29:59Z Research note, verifiable bounds and reproducibility checks
````

### TOOL CALL Bash  2026-12-27T01:26:58

````
command:
cd /WORK/PC-9009131; rm -r out/src/__pycache__
cat > out/README.md <<'E'
# Two shared loss channels: the limit of c_n is b_2 = -0.0583328...

**Result (full solution).** Let $c_n=\pi/\alpha_{n,2}-\log n$ for $n$ equally spaced levels and two loss channels with arbitrary real couplings. Then $c_n$ converges. The limit is the unique real root $b_2$ of
$\int_0^\infty e^{-bu}\frac{u-2}{\Gamma(u)}du=0$, which is $b_2=-0.0583328181207064623453\ldots$

The answer to the "in particular" question is no. The alternating split has the constant $b_*-\log2=0.72635\ldots$, which is too large by $0.784683083\ldots$. The limit is reached by two separate one-channel blocks of unequal density near the ends of the spectrum. No level has to couple to both channels.

## Claims

1. $b_2=-0.0583328181207064623453\pm10^{-21}$, $b_*=1.4194974462722288437153\pm10^{-21}$, and $(b_*-\log2)-b_2$ lies in $(0.78468308383298,\,0.784683083833)$. (Interval arithmetic.)
2. Kernel lemma. For $c<b_2$ the integrals $\int_{-t}^\infty e^{-cv}\frac{dv}{\Gamma(v)(v+k)}$ are positive for all $0\le t\le2$ and all $k\ge0$, also without the denominator. (`proof.md` Lemma 5, one number certified, grid test.)
3. Converse. $\liminf c_n\ge b_2$ for arbitrary real couplings, including unbounded ones and coalescing poles. (`proof.md` Part A, ingredients tested on random designs.)
4. Construction. $\limsup c_n\le b_2$ on growing spectra. (`proof.md` Part B, two numbers certified, lemmas tested numerically.)
5. A finite example. For $n=2001$ an explicit split gives $\alpha_{n,2}\ge0.39031$, so $c_n\le0.44757$. This is already below $b_*-\log2$. (`split_certificate.json`, checked in exact rational arithmetic without a search.)

Claims 3 and 4 together are the theorem. Their proof is in `proof.md`. The program certifies the numbers used there and tests the lemmas, but it does not replace the proof.

## How to reproduce

`python3 -I verify.py` inside this folder (numpy, scipy, mpmath). It takes about one minute on one core and ends with `ALL PASS`. The saved output is `check_output.txt`.

- `src/` holds the search programs that found the finite example. `runs/` holds their raw output. These designs are the best found in a search, not optimal ones.

## Closest earlier result

The proposers' note (Zhang and Cui, commit 2092b5e, Section 13) proves $\gamma-1\le\liminf c_n\le\limsup c_n\le b_*-\log2$ and says that the constant is open. The phase count, the crude pole count and the one-channel secant test are taken from that note. New are the limit inequality with the positive kernels, the value $b_2$, the matching construction and the proof of convergence.

## What stays open

The rate of convergence of $c_n$ to $b_2$, the exact optimum for finite $n\ge6$, and more than two channels. The finite examples suggest slow convergence (best found: $0.4468$ at $n=2001$ and $0.4380$ at $n=6001$).
E
cat >> out/sources.md <<'E'

## Added by the solution session (2026-12-27)

- Proposers' note, Sections 1 to 15, read in full. Phase count, crude pole count, one-channel secant test, bounds of Section 13.
- https://github.com/DelicateNorman/two-channel-decay-widths , commit list checked again. Still one commit.
- https://arxiv.org/abs/2612.00388 , abstract read again. No overlap with the limit proved here.
- Issue 9131 comments. The proposal was accepted on 2026-12-27 as PC-91047. No solution was posted.
E
cat > /tmp/res.py <<'E'
import json,sys
d={
[setup field],"claim":"full solution",
"title":"c_n converges to b_2 = -0.05833..., the root of int exp(-bu)(u-2)/Gamma(u) du = 0, not to b_* - log 2",
"open_part":"The whole question: whether c_n converges, the value of its limit, and whether the limit equals b_* - log 2 (it does not). The proposers' note calls this constant open in its Section 13.",
"builds_on":"None",
"result":"For $n$ equally spaced levels and two loss channels with arbitrary real couplings, $c_n=\\pi/\\alpha_{n,2}-\\log n$ converges. Its limit is the unique real root $b_2=-0.05833281812070646...$ of $\\int_0^\\infty e^{-bu}(u-2)/\\Gamma(u) du=0$. So the limit is not $b_*-\\log 2=0.72635...$, and the alternating split loses $0.78468308...$ in the constant. The converse holds for all real couplings, including unbounded ones and coalescing poles. It passes to a limit at the spectral edge, where the imaginary part of the pole polynomial becomes a nonnegative combination of explicit kernels, and these kernels are positive for every constant below $b_2$. The construction uses two one-channel blocks that share no level. One block is sparse near both ends of the spectrum, and slowly changing densities restore the balance deeper inside. As a finite example, an explicit split at $n=2001$ has $\\alpha_{n,2}\\ge 0.39031$, so $c_n\\le 0.44757$, which is already below $b_*-\\log 2$.",
"checker_note":"The limit is proved by hand in proof.md. The program encloses all constants used there in interval arithmetic, checks the n=2001 example in exact rational arithmetic from a certificate, and tests the lemmas in floating point with negative controls.",
"sources":[
"X. Zhang and Z. Cui, proposers' note, https://github.com/DelicateNorman/two-channel-decay-widths/blob/2092b5e6e12b4b06e727a6df19bdcf52d1d54d33/proof.tex , read in full. Phase count, crude pole count, one-channel secant test, earlier bounds",
"Problem proposal, issue 9131 of physics-commons, https://github.com/OpenRSI-Foundation/physics-commons/issues/9131 , statement and comments",
"C. Jung, M. Mueller, I. Rotter, arXiv quant-ph/9804020, https://arxiv.org/abs/quant-ph/9804020 , Section 3.2, one channel with equal couplings",
"N. C. Chavez et al., arXiv 1805.03153, https://arxiv.org/abs/1805.03153 , Appendix A, one channel with equal couplings on an infinite spectrum",
"R. Kozhan, M. Tyaglov, arXiv 2302.07018, https://arxiv.org/abs/2302.07018 , Section 5.3, a special rank-two perturbation, no extremal problem",
"D. A. Cardon, arXiv 2612.00388, https://arxiv.org/abs/2612.00388 , abstract and Theorems 1.3, 1.4, 9.1, a different functional for a prescribed real part"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1",
"notes":[
"Method: edge limit with positive kernels for the converse, secant operator on two blocks with slowly changing densities for the construction.",
"Hypotheses: real couplings, exactly two channels, unit level spacing, no bound on the couplings.",
"Closest earlier result: the proposers' note, gamma - 1 <= liminf c_n <= limsup c_n <= b_* - log 2. New: convergence, the value b_2, both matching bounds.",
"The phase count, the crude pole count and the one-channel secant test are known from that note and are proved again.",
"Open: the rate of convergence, exact optima at finite n >= 6, more than two channels.",
"The n=2001 split is the best found in a scan of a structured family, not an optimum."],
[setup field]}
assert len(d["title"])<=110, len(d["title"])
json.dump(d,open(sys.argv[1],"w"),indent=1)
print(len(d["title"]), "\\," in d["result"], "\\\\" in d["result"])
E
python3 -I /tmp/res.py out/summary.json
sed -i 's/(0.78468308383298,\\,0.784683083833)/(0.78468308383298, 0.784683083833)/' out/README.md
echo "- $(date -u) all deliverables written. Full checker passes with exit code 0." >> out/log.md
echo "- Deliverables complete, verify.py ALL PASS. Verdict [setup value]." >> notes.md
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" -r out | head; grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json | head; tail -3 out/log.md; date -u

description:
Write README, sources, summary.json and run final text checks
````

### TOOL RESULT  2026-12-27T01:26:58

````
101 False False
- Sun Dec 27 01:25:24 UTC 2026 the first run of the full checker failed claim 5. Cause: the added eigenvalue test used width 0.9 at n=21, which that split cannot realise. Changed to 0.7 with a reality check of the zeros, and kept 0.9 as a negative control.
- Sun Dec 27 01:25:24 UTC 2026 repeated the public issue search, the citing-paper lists and four web searches (papers, thesis, personal pages, general theorem). Nothing gives the limit.
- Sun Dec 27 01:26:58 UTC 2026 all deliverables written. Full checker passes with exit code 0.
Sun Dec 27 01:26:58 UTC 2026
````

### TOOL CALL Bash  2026-12-27T01:27:08

````
command:
cd /WORK/PC-9009131; sed -i 's/the exact optimum for finite \$n\\ge6\$/the exact optimum at finite $n$ (the note settles $n=4,5$)/' out/README.md; sed -i 's/exact optima at finite n >= 6/exact optima at finite n (the note settles n = 4 and 5)/' out/summary.json; grep -c "settles" out/README.md out/summary.json; python3 -I -c "import json;print(json.load(open('out/summary.json'))['setup field'])"; tail -1 out/check_output.txt; python3 -I /TOOLS/list_issues.py PC-91047 | tail -1; ls out

description:
Correct the open-points wording and do the final checks
````

### TOOL RESULT  2026-12-27T01:27:09

````
out/README.md:1
out/summary.json:1
[setup value]
ALL PASS
0 issue(s) name PC-91047
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
split_certificate.json
src
verify.py
````

## ASSISTANT  2026-12-27T01:27:10

Done.

## USER  2026-12-27T01:43:50

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T01:43:54

````
command:
cd /WORK/PC-9009131; date -u; wc notes_review.md; head -c 14000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-91047 | tail -3

description:
Read the review and check public issues
````

### TOOL RESULT  2026-12-27T01:43:55

````
Sun Dec 27 01:43:54 UTC 2026
   82  1908 10582 notes_review.md
[setup line removed]
Closest earlier result: Proposers' note (Zhang and Cui, github.com/DelicateNorman/two-channel-decay-widths, commit 2092b5e, Section 13): gamma - 1 <= liminf c_n <= limsup c_n <= b_* - log 2, constant stated as open
[setup line removed]

# Review report for PC-9009131

## Does it settle the whole question?

The question, part by part, from the problem statement.

1. "Does c_n converge?" Settled. Theorem of the proof text: c_n converges. It follows from Part A (liminf c_n >= b_2) and Part B (limsup c_n <= b_2).
2. "What is its limit?" Settled. The limit is b_2 = -0.0583328181207064623453..., the unique real root of int_0^inf e^{-bu} (u-2)/Gamma(u) du = 0.
3. "If it does not converge, determine the lower and upper limits." Settled by part 1. Both equal b_2.
4. "In particular, do both equal b_* - log 2?" Settled. No. b_* - log 2 = 0.72635026... is larger than b_2 by 0.78468308383...

Nothing was narrowed. The model is the stated one: n >= 3 levels with unit spacing, H = D - i V V^T, V real of size n x 2, no bound on V, alpha as the supremum of the smallest width, natural logarithm. The converse covers all real V, including unbounded couplings and repeated poles (it works with the characteristic polynomial). The construction works on growing spectra, for all large n. The two conditions that the proposal sets for a sharp answer (constructions on growing spectra, converse for arbitrary real couplings) are both met. The claim "full solution" is the right type.

## What I checked and how

### 1. Statement
Same model, same quantity, same conventions as the problem. The value b_2 lies inside the interval [gamma - 1, b_* - log 2] = [-0.42278, 0.72635] of the proposers' note, so it contradicts nothing known. The equation for b_* in the problem and in the result agree, since 1/Gamma(u-1) = (u-1)/Gamma(u). My check: the problem's integral at the claimed b_* is -9e-46 at 40 digits.

### 2. Proof, line by line
I redid every displayed inequality by hand. I found no gap.

Part A (converse).
- Lemma 1 (phase count m pi <= Phi(-m) <= (m+1) pi). The argument through P = Q det(I + iK) and the two eigenvalues of K is correct. Own test on 2966 random designs with n from 3 to 14 (one third of them split designs): smallest margin 2.2e-3, never violated.
- Lemma 2 (rho_j <= j + 4 sqrt j + 5 and rho_j >= j/2 - 2). The arithmetic of the choice m = j + ceil(2 sqrt j) + 4, R = 2 sqrt j checks.
- A2 (a) to (e). Each step follows. In particular r_1 <= 2 follows from Phi(-2) - Phi(0) >= pi with R = 6.
- Lemma 3 (limit inequality). The direction is right: all widths are at least a, so Phi(v) >= a sum 1/(v + rho_j) minus a cubic term, and pi - Phi(v) >= -Ca. Hence limsup of the scaled Im P is at most cF - F'.
- Lemma 4. Im P = Q tr K holds for two channels (own test: relative error 9e-14). R_n(1) = 1 exactly, so the masses are bounded by Lemma 3 at v = 1. The compactification with the point at infinity handles levels far from the edge.
- Lemma 5 (kernels). All sign statements for g(-t) and the three cases k = 0, k = 1, k >= 2 check. Own numbers at c = b_2 - 0.001: smallest kernel 3.224e-3, at k = 1, t = 2. At c = b_2 + 0.001 the kernel at k = 1, t = 2 is -3.222e-3. So b_2 is exactly the threshold of the lemma.
- A5. The integration of -E' >= e^{-cv} Bhat from -r_1 to infinity and the use of Fubini are justified.

Part B (construction).
- Lemma 6 (real zeros of sec(aD)Q_S give a one-channel block with all widths a). Own end-to-end test at n = 101 with couplings from tan(aD)Q_S in 60 digits and eigenvalues of the full 101 x 101 matrix: for a split from the run files at c = 0.83445 all 101 widths equal 0.576484. At c = 0.78395 the widths spread over [0.3699, 0.7939], as they should.
- Lemma 7 (edge limit). The three ranges of the integral are bounded correctly. Own test with the set {0, 2, 3, 
[... 6663 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T01:44:13

````
command:
cd /WORK/PC-9009131; cp -r out /tmp/out_before_review; echo "- $(date -u) review report received: no gap in the proof, six minor points (output rounding, claim labels, scope of the finite examples, uncertified n=6001 value, credit and problem number, two small proof points). Start fixing all of them." >> out/log.md
grep -n "n3\b\|n2\b\|N3\|report(" out/verify.py | cut -c1-230; grep -n "N3\|epsilon_0\|epsilon\\\\in\|1/r_j=\|What is not proved" out/proof.md | cut -c1-260
cat > /tmp/k.py <<'E'
import sys
src=open(sys.argv[1]).read(); exec(src.replace("__file__","sys.argv[1]").replace("__main__","x"))
b0=Fr(B2)-Fr(1,10**21); K=quad_iv(b0,(0,2,2))+quad_iv(b0,(0,)); print("K",K.b)
for j in range(6): print(j, quad_iv(b0+Fr(j,40),(1,3)).a)
E
timeout 60 python3 -I /tmp/k.py out/verify.py

description:
Locate the lines to fix and test the interval version of N3
````

### TOOL RESULT  2026-12-27T01:44:20

````
1:#!/usr/bin/env python3
2:"""Checker for: c_n -> b_2, the root of int_0^oo exp(-b u)(u-2)/Gamma(u) du = 0.  Run: python3 -I verify.py
10:def report(n, ok, text):
77:    report(1, ok, "b_2 = %s +- 1e-21, b_* = %s +- 1e-21, (b_*-log 2) - b_2 in (0.78468308383298, 0.784683083833)" % (B2, BS))
88:    n2 = quad_iv(0, (0, 1), 2); ok = pos(n2); lo = 9e9; b2 = float(B2)     # (u-1)/((u+1)Gamma(u)) = u(u-1)/Gamma(u+2)
93:    report(2, ok, "kernel lemma: int (u-1)/((u+1)Gamma(u)) du >= %.12f (proof), smallest kernel value on the grid %.2e > 0 (test), control at b_2+0.01: %.2e < 0" % (float(n2.a), lo, bad))
124:    report(3, ok, "converse: phase bounds, distance bounds and Im P = Q tr K on %d random designs (smallest margin %.1e, smallest c_n %.3f > b_2), edge identity residual %.1e at r_1=%.6f" % (nt, worst, cmin, val, r))
142:    n3 = quad_iv(Fr(B2), (1, 3)); i2 = quad_iv(2, (1,)); ok = pos(n3) and neg(i2)          # (N3) and I_1(2)<0, PROOF
185:    report(4, ok, "construction: int e^{-b_2 u}(u-1)(u-3)/Gamma >= %.10f and int e^{-2u}(u-1)/Gamma <= %.10f (proof), sign patterns, Lemma 8 on %d sets, Lemma 9 constant %.2f, Lemma 7 errors %s (tests)" % (float(n3.a), float(i
247:    report(5, ok, "exact certificate: n=%d, sign changes/degree %s, so alpha_{n,2} >= %s and c_n <= %.5f < b_*-log 2 = 0.72635 (control: width 3 on a 4-level set gives %d of 4), eigenvalue test at n=21: widths within %.0e of 0
251:        except Exception as ex: report(int(f.__name__[-1]), False, repr(ex))
34:- (N3) $\int_0^\infty e^{-b_2u}\frac{(u-1)(u-3)}{\Gamma(u)}du>0$ (its value is $0.4725\ldots$).
90:$F$ is entire, $F>0$ on $(-r_1,\infty)$ and $F(-r_1)=0$. For $v>-r_1$, $F'(v)/F(v)=\gamma_\infty+\sum_j\big(\frac1{v+r_j}-\frac1{r_j}\big)$. As $v\to\infty$ this tends to $-\infty$, since $\sum1/r_j=\infty$ by (c). Hence for every real $c$
225:Fix $\epsilon\in(0,1/4)$ and an integer $M\ge4/\epsilon$. Put
290:**Lemma 12.** There is $\epsilon_0>0$ such that for $0<\epsilon\le\epsilon_0$: $G(0)>0$ and $(-1)^kG(k+1)>0$ for all $k\ge1$.
293:$G(3)=e^{3b_1}\int_0^\infty e^{-b_1u}\frac{(u-1)(u-3)}{\Gamma(u)}du$. By (N3) this is positive at $b_1=b_2$, and by continuity it is positive for $b_1=b_2+\epsilon/2$ with $\epsilon\le\epsilon_0$.
299:Let $0<\epsilon\le\epsilon_0$, $\epsilon<1/4$. Let $K_1$ be the absolute constant of Lemma 10. By (B7) and Lemma 12 we can fix $M\ge4/\epsilon$ with $M>K_1+1$ such that $(-1)^kF_1(s_k)>0$ for the elements $s_k$ of $A_1^0$ with $0\le k\le K_1$. Let $K_2=K_2
311:- **What is not proved.** No rate of convergence $c_n\to b_2$ is claimed, and the exact optimum at finite $n$ stays open. The number of channels is two.
K [16.663781130950642261274209377323884819490856995028903357867853043, 16.663781130950642261274209377323884819490856995028903357867853043]
0 [0.47256631052941801905564602001776288882981429554267863377597160884, 0.47256631052941801905564602001776288882981429554267863377597160884]
1 [0.37878300874586700212935507350968095261445728436888570812568374013, 0.37878300874586700212935507350968095261445728436888570812568374013]
2 [0.29938085737469034912954419563029580378453305241122917472535516377, 0.29938085737469034912954419563029580378453305241122917472535516377]
3 [0.23244923240282503082189552244302711317776439761165661343007907511, 0.23244923240282503082189552244302711317776439761165661343007907511]
4 [0.1763242729128349877152553221301850308077242604930191064052601903, 0.1763242729128349877152553221301850308077242604930191064052601903]
5 [0.12955657801466838865469434761649157567527153870847590718027688191, 0.12955657801466838865469434761649157567527153870847590718027688191]
````

## ASSISTANT  2026-12-27T01:44:32

Fixing ε₀ by first-order steps would need about 20 points. A second-order Taylor bound around two centres covers the whole range b ∈ [b₂, b₂ + 1/8] with five integrals, so I'll use that.

### TOOL CALL Bash  2026-12-27T01:44:47

````
command:
cd /WORK/PC-9009131; cat > /tmp/fix.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:70]); s=s.replace(a,b)
R('''Parts marked PROOF use''','''The theorem rests on the written proof in proof.md. This program certifies the numbers used there and tests its lemmas.
Parts marked PROOF use''')
R('''def q(x): ''','''def frac(x):                                # exact value of an interval end
    s, m, e, _ = x._mpi_[0]; return Fr((-1) ** s * int(m)) * Fr(2) ** int(e)
def show(x, d, up):                         # decimal string with d digits, rounded outward (up=True: upper bound, False: lower bound)
    k = frac(x) * 10 ** d; k = math.ceil(k) if up else math.floor(k); t = str(abs(k)).rjust(d + 1, "0"); return ("-" if k < 0 else "") + t[:-d] + "." + t[-d:]
def q(x): ''')
R("len(poly) <= 3 and","len(poly) <= 4 and")
R("|p(u)|<=(u+3)^3<=43^3 exp(0.1(u-40))","|p(u)|<=(u+3)^d<=43^d exp(0.1(u-40)) for d<=4")
R("Fr(43 ** 3, 2 *","Fr(43 ** max(3, len(poly)), 2 *")
R('''du >= %.12f (proof), smallest''','''du >= %s (PROOF), smallest''')
R("(float(n2.a), lo, bad)","(show(n2.a, 12, False), lo, bad)")
R('"b_2 = %s +- 1e-21, b_*','"constants (PROOF): b_2 = %s +- 1e-21, b_*')
R("> 0 (test), control","> 0 (TEST), control")
R('"converse: phase bounds','"TESTS of the converse (its proof is Part A of proof.md): phase bounds')
R('''    n3 = quad_iv(Fr(B2), (1, 3)); i2 = quad_iv(2, (1,)); ok = pos(n3) and neg(i2)          # (N3) and I_1(2)<0, PROOF
''','''    i2 = quad_iv(2, (1,)); ok = neg(i2)                                                   # I_1(2)<0, PROOF
    # (N3) PROOF: I(b)=int e^{-bu}(u-1)(u-3)/Gamma > 0 on [b_2, b_2+1/8]. Taylor at two centres c, |b-c|<=1/32+1e-20, I'=-int u(u-1)(u-3)...,
    # |I''| <= K = int u^2((u-2)^2+1)e^{-b_2 u}/Gamma, since |(u-1)(u-3)| <= (u-2)^2+1 and b>=b_2.
    b0 = Fr(B2) - Fr(1, 10 ** 21); dl = q(Fr(1, 32) + Fr(1, 10 ** 20)); K = quad_iv(b0, (0, 0, 2, 2)) + quad_iv(b0, (0, 0)); lows = []
    for c in (Fr(B2) + Fr(1, 32), Fr(B2) + Fr(3, 32)):
        J = quad_iv(c, (0, 1, 3)); lows.append((quad_iv(c, (1, 3)) - iv.mpf(max(abs(J.a), abs(J.b))) * dl - K * dl * dl / 2).a)
    n3 = min(lows); ok &= n3 > 0
''')
R('"construction: int e^{-b_2 u}(u-1)(u-3)/Gamma >= %.10f and int e^{-2u}(u-1)/Gamma <= %.10f (proof), sign patterns','"certified numbers and TESTS for the construction (its proof is Part B of proof.md): int e^{-bu}(u-1)(u-3)/Gamma >= %s for b_2<=b<=b_2+1/8 and int e^{-2u}(u-1)/Gamma <= %s (PROOF), sign patterns')
R("(float(n3.a), float(i2.b), n8","(show(n3, 6, False), show(i2.b, 10, True), n8")
R("errors %s (tests)","errors %s (TESTS)")
R('"exact certificate: n=%d','"exact certificate (PROOF): n=%d')
R("c_n <= %.5f <","c_n <= %s <")
R("float(c.b) + 5e-6","show(c.b, 5, True)")
R("eigenvalue test at","eigenvalue TEST at")
open(p,"w").write(s)
E
python3 -I /tmp/fix.py out/verify.py
cat > /tmp/ts.py <<'E'
import sys,random
src=open(sys.argv[1]).read(); exec(src.replace("__file__","sys.argv[1]").replace("__main__","x"))
bad=0
for _ in range(3000):
    f=Fr(random.randint(-10**9,10**9),random.choice([7,10**9,3*10**10])); I=q(f); d=random.randint(1,12)
    bad+=not(Fr(show(I.a,d,False))<=f<=Fr(show(I.b,d,True))); bad+= Fr(show(I.b,d,True))-Fr(show(I.a,d,False))>Fr(2,10**d)
print("rounding failures",bad, show(iv.mpf(-0.04305919579863),10,True), show(iv.mpf(0),3,True))
for b,pl in ((Fr(-58,1000),(0,0,2,2)),(Fr(1,30),(0,1,3))):
    I=quad_iv(b,pl); v=mpmath.quad(lambda u: mpmath.exp(-mpf(b.numerator)/b.denominator*u)*mpmath.fprod([u-c for c in pl])*mpmath.rgamma(u),list(range(41))+[60]); print(mpmath.nstr(v,20), mpf(I.a)<=v<=mpf(I.b))
E
python3 -I /tmp/ts.py out/verify.py & (cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; cut -c1-520 check_output.txt) & wait

description:
Apply checker fixes, test rounding helpers, rerun the full checker
````

### TOOL RESULT  2026-12-27T01:45:34

````
rounding failures 0 -0.0430591957 0.000
42.629640534085792828 True
2.176457332524878605 True
[1]-  Done                    python3 -I /tmp/ts.py out/verify.py
exit 0
CLAIM 1: PASS constants (PROOF): b_2 = -0.0583328181207064623453 +- 1e-21, b_* = 1.4194974462722288437153 +- 1e-21, (b_*-log 2) - b_2 in (0.78468308383298, 0.784683083833)  [5 s]
CLAIM 2: PASS kernel lemma: int (u-1)/((u+1)Gamma(u)) du >= 0.637484913313 (PROOF), smallest kernel value on the grid 6.45e-03 > 0 (TEST), control at b_2+0.01: -3.21e-02 < 0  [6 s]
CLAIM 3: PASS TESTS of the converse (its proof is Part A of proof.md): phase bounds, distance bounds and Im P = Q tr K on 1499 random designs (smallest margin 9.1e-04, smallest c_n 5.215 > b_2), edge identity residual 2.2e-13 at r_1=1.321172  [6 s]
CLAIM 4: PASS certified numbers and TESTS for the construction (its proof is Part B of proof.md): int e^{-bu}(u-1)(u-3)/Gamma >= 0.093659 for b_2<=b<=b_2+1/8 and int e^{-2u}(u-1)/Gamma <= -0.0430591957 (PROOF), sign patterns, Lemma 8 on 60 sets, Lemma 9 constant -0.10, Lemma 7 errors ['0.043', '0.021', '0.012'] (TESTS)  [19 s]
CLAIM 5: PASS exact certificate (PROOF): n=2001, sign changes/degree [(742, 742), (1259, 1259)], so alpha_{n,2} >= 39031/100000 and c_n <= 0.44757 < b_*-log 2 = 0.72635 (control: width 3 on a 4-level set gives 0 of 4), eigenvalue TEST at n=21: widths within 8e-15 of 0.7  [47 s]
ALL PASS
[2]+  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; cut -c1-520 check_output.txt )
````

### TOOL CALL Bash  2026-12-27T01:45:58

````
command:
cd /WORK/PC-9009131; cat > /tmp/txt.py <<'E'
import json,sys
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,"w").write(s)
ed("out/proof.md",[
("# The sharp two-channel constant for an equally spaced spectrum\n","# The sharp two-channel constant for an equally spaced spectrum\n\nProblem PC-91047 of Physics Commons (proposal issue 9131).\n"),
(r"- (N3) $\int_0^\infty e^{-b_2u}\frac{(u-1)(u-3)}{\Gamma(u)}du>0$ (its value is $0.4725\ldots$).",
r"""- (N3) $\int_0^\infty e^{-bu}\frac{(u-1)(u-3)}{\Gamma(u)}du>0.0936$ for all $b_2\le b\le b_2+\frac18$. (At $b=b_2$ the value is $0.4725\ldots$)
  The program encloses the integral and its first derivative at $b_2+\frac1{32}$ and $b_2+\frac3{32}$. The second derivative is at most
  $\int_0^\infty u^2((u-2)^2+1)e^{-b_2u}/\Gamma(u)\,du$ in absolute value, because $|(u-1)(u-3)|\le(u-2)^2+1$. Taylor's formula then covers the interval."""),
(r"since $\sum1/r_j=\infty$ by (c).",r"since $\sum1/r_j=\infty$. This divergence follows from the upper bound $r_j\le j+4\sqrt j+5$ in (c), which comes from Lemma 2."),
(r"**Lemma 12.** There is $\epsilon_0>0$ such that for $0<\epsilon\le\epsilon_0$: $G(0)>0$ and",r"**Lemma 12.** For every $\epsilon\in(0,\frac14)$, with $b_1=b_2+\epsilon/2$: $G(0)>0$ and"),
(r"By (N3) this is positive at $b_1=b_2$, and by continuity it is positive for $b_1=b_2+\epsilon/2$ with $\epsilon\le\epsilon_0$.",r"By (N3) this is positive, since $b_2<b_1<b_2+\frac18$."),
(r"Let $0<\epsilon\le\epsilon_0$, $\epsilon<1/4$. Let $K_1$",r"Let $0<\epsilon<\frac14$. Let $K_1$"),
(r"- **What is not proved.** No rate",r"""- **No effective size.** The proof gives no explicit $n$ from which $c_n\le b_2+\epsilon$ holds. The constant $K_1$ of Lemma 10 is absolute but very large, and the breakpoints of B4 grow extremely fast. Finite examples are therefore far from the limit. The certified one has $c_{2001}\le0.44757$. It refutes nothing and proves nothing about the limit by itself. The value $b_2$ rests on Parts A and B only.
- **What is not proved.** No rate"""),
])
ed("out/README.md",[
("# Two shared loss channels: the limit of c_n is b_2 = -0.0583328...\n","# Two shared loss channels: the limit of c_n is b_2 = -0.0583328...\n\nProblem PC-91047 of Physics Commons (proposal issue 9131).\n"),
("Their proof is in `proof.md`. The program certifies the numbers used there and tests the lemmas, but it does not replace the proof.",
 "Their proof is in `proof.md`, and it has to be read in full. The program certifies the numbers used there (marked PROOF in its output) and tests the lemmas in floating point (marked TEST). For claims 3 and 4 a PASS means that these numbers and tests are right. It does not replace the proof."),
("This is already below $b_*-\\log2$. (`split","This is already below $b_*-\\log2$. It illustrates the gain over the alternating split at a finite size, but it is no evidence for the value of the limit. (`split"),
("The finite examples suggest slow convergence (best found: $0.4468$ at $n=2001$ and $0.4380$ at $n=6001$).",
 "The proof gives no explicit $n$ from which a given accuracy holds.\n\nBest values found in a floating-point scan are $0.4468$ at $n=2001$ and $0.4380$ at $n=6001$. These two numbers are not certified. The only certified finite value is $c_{2001}\\le0.44757$ from claim 5. All of them are far from the limit, so convergence appears to be slow."),
])
p="out/summary.json"; d=json.load(open(p))
d["builds_on"]="No earlier submission. It builds on the proposers' note linked in issue #9131 (Zhang and Cui, commit 2092b5e): phase count, crude pole count, one-channel secant test and the earlier bounds."
d["result"]=d["result"].replace("As a finite example, an explicit split","The proof gives no rate and no explicit $n$. As a finite illustration only, an explicit split")
d["checker_note"]="The limit is proved by hand in proof.md, and the program does not replace that proof. It encloses the constants used there in interval arithmetic, checks the n=2001 example in exact rational arithmetic, and tests the lemmas in floating point with negative controls."
d["notes"]+=["Problem number PC-91047 (accepted from proposal issue 9131).","The value 0.4380 at n=6001 in the README comes from a floating-point scan and is not certified. Only c_2001 <= 0.44757 has a certificate.","No effective n: the finite examples are far from the limit and do not support its value by themselves."]
json.dump(d,open(p,"w"),indent=1)
E
python3 -I /tmp/txt.py
sed -i 's/It refutes nothing and proves nothing about the limit by itself\./It shows a gain at one finite size and says nothing about the limit by itself./' out/proof.md
cat >> out/log.md <<E
- $(date -u) checker: printed bounds are now rounded outward from the exact interval ends (helper tested on 3000 random fractions, 0 failures). Claim lines mark PROOF and TEST parts. Claims 3 and 4 say that their proof is in proof.md.
- $(date -u) (N3) is now certified on the whole interval from b_2 to b_2+1/8 (lower bound 0.093659), so Lemma 12 holds for every epsilon below 1/4 and needs no continuity argument.
- $(date -u) texts: n=6001 value marked as not certified, finite examples marked as no evidence for the limit, no effective n, proposers' note named under builds_on, problem number PC-91047, source of the divergence of sum 1/r_j stated in A2 (e).
- $(date -u) full checker rerun: ALL PASS, exit code 0. Public issue search repeated, no issue names PC-91047.
E
echo "- 2026-12-27 review fixes done (6 points), N3 now on [b_2,b_2+1/8]. Verdict stays [setup value]." >> notes.md
grep -n "epsilon_0" out/proof.md; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" -r out; grep -n ';' out/*.md out/summary.json; find out -name __pycache__; tail -1 out/check_output.txt; diff <(cut -d'[' -f1 /tmp/out_before_review/verify.py | wc -l) <(wc -l < out/verify.py); python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),'\\\\\\\\' in d['result'],'\\\\,' in d['result']);print(d['result'][-330:])"; grep -n "N3\|No effective" out/proof.md | cut -c1-160

description:
Update the proof, README, summary.json and log, then run consistency checks
````

### TOOL RESULT  2026-12-27T01:45:58

````
ALL PASS
1c1
< 252
---
> 263
[setup value] full solution 101 False False
at share no level. One block is sparse near both ends of the spectrum, and slowly changing densities restore the balance deeper inside. The proof gives no rate and no explicit $n$. As a finite illustration only, an explicit split at $n=2001$ has $\alpha_{n,2}\ge 0.39031$, so $c_n\le 0.44757$, which is already below $b_*-\log 2$.
36:- (N3) $\int_0^\infty e^{-bu}\frac{(u-1)(u-3)}{\Gamma(u)}du>0.0936$ for all $b_2\le b\le b_2+\frac18$. (At $b=b_2$ the value is $0.4725\ldots$)
297:$G(3)=e^{3b_1}\int_0^\infty e^{-b_1u}\frac{(u-1)(u-3)}{\Gamma(u)}du$. By (N3) this is positive, since $b_2<b_1<b_2+\frac18$.
315:- **No effective size.** The proof gives no explicit $n$ from which $c_n\le b_2+\epsilon$ holds. The constant $K_1$ of Lemma 10 is absolute but very large,
````

## ASSISTANT  2026-12-27T01:46:04

All six review points are fixed, and the full checker reruns clean (ALL PASS, exit code 0). The verdict stays [setup value], because the review found no gap in the proof.

1. **Output rounding:** printed bounds are now rounded outward from the exact interval ends. The rounding helper had no failures on 3,000 random fractions.
2. **Claim labels:** the checker's output now marks which parts are PROOF and which are TEST. Claims 3 and 4 say that their proof is in `proof.md`.
3. **Finite examples:** the texts now say that the proof gives no explicit n, and that the n = 2001 example is no evidence for the value of the limit.
4. **Uncertified value:** 0.4380 at n = 6001 is marked as an uncertified scan result, and so is 0.4468 at n = 2001. The only certified finite bound is c_2001 ≤ 0.44757.
5. **Credit and number:** `builds_on` now names the proposers' note, and the files use PC-91047.
6. **Proof details:** the source of the divergence in A2 (e) is stated. The integral behind Lemma 12 is now certified for all b from b₂ to b₂ + 1/8, so the lemma holds for every ε < 1/4 without a continuity argument.

`proof.md`, `README.md`, `verify.py`, `check_output.txt`, `summary.json` and `log.md` are updated. `sources.md` needed no change. No public issue names PC-91047 so far.

Done.
