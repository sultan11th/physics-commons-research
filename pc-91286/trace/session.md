# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91286. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T11:58:47 to 2026-12-28T12:29:01.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T11:58:47

[Instruction text removed. It starts the work on PC-91286 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T11:58:50

````
command:
cd /WORK/PC-9011453; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | cut -c1-3000 | head -80; python3 -I /TOOLS/list_issues.py PC-9011453 | cut -c1-300 | head -30

description:
List the folder, show the plan and list public issues
````

### TOOL RESULT  2026-12-28T11:58:51

````
Mon Dec 28 11:58:50 UTC 2026
.:
total 120
drwxrwxr-x    7 user user  4096 Dec 28 11:58 .
drwxrwxr-x 1103 user user 36864 Dec 28 11:56 ..
-rw-rw-r--    1 user user  5000 Dec 28 11:50 notes_statement.md
-rw-rw-r--    1 user user  3394 Dec 28 11:53 code_search.md
drwxrwxr-x    4 user user  4096 Dec 28 11:56 dl
drwxrwxr-x    2 user user  4096 Dec 28 11:39 input
drwxrwxr-x    2 user user  4096 Dec 28 11:50 out
-rw-rw-r--    1 user user  3505 Dec 28 11:50 notes_plan.md
-rw-rw-r--    1 user user  5703 Dec 28 11:58 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 28 11:55 runs
drwxrwxr-x    2 user user  4096 Dec 28 11:49 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 11:39 .
drwxrwxr-x 7 user user 4096 Dec 28 11:58 ..
-rw-rw-r-- 1 user user    2 Dec 28 11:39 accepted_results.json
-rw-rw-r-- 1 user user 6539 Dec 28 11:39 problem.json
-rw-rw-r-- 1 user user 1228 Dec 28 11:39 proposal_comments.md
-rw-rw-r-- 1 user user 6598 Dec 28 11:39 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 11:39 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 11:39 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 11:50 .
drwxrwxr-x 7 user user 4096 Dec 28 11:58 ..
-rw-rw-r-- 1 user user 1151 Dec 28 11:58 log.md
-rw-rw-r-- 1 user user 1975 Dec 28 11:58 sources.md
   51   596  3505 notes_plan.md
   59   951  5000 notes_statement.md
   43   887  5703 notes_literature.md
  153  2434 14208 total
[setup line removed]

## Main target
Answer the question with NO. Theorem: every sequence with sup N G_N < infinity has
limsup J_N/log N >= 1/log(9/8) + 1/log 2 = 9.932882..., so the infimum is strictly above 1/log(9/8) = 8.490187...
The gap 1/log 2 does not depend on the bound C on N G_N.

## What counts as settled
The statement asks for either near-optimal designs or "a positive gap independent of that finite bound". The theorem is the second.

## Routes
A. Split identity plus Jensen under a tilted measure (chosen, full chain in notes_statement.md):
 1. T_J = T_U T_V/|1+qg|^2 at a cut between jumps j1 and j1+1 (routine, checked exactly).
 2. W = (1-|qg|^2)/|1+qg|^2 is a probability density with no Fourier modes 1..L-1, L = the gap at the cut (routine, checked exactly).
 3. E_W log|A_U|^2 <= 2 log2 * deg(A_U)/L (known: Carneiro-Vaaler II majorant of log|1-e(x)|, plus zero-freeness of A_U).
 4. mean T_J >= (1/(2(m+1))) min(e^{-m-1}, 2^{-j2}), m = Gamma j1 + 2 log2 * deg/L (routine).
 5. A long gap exists near j1 = kappa J, kappa = log2/(log2+Gamma) (routine growth argument).
 6. Conclusion for limsup (routine).
 No open step is left. I derived all of it in this session. It still needs a careful write-up and an independent re-check.
B. Energy of log|F| over dyadic scales plus compactness: two open steps (clusters of short gaps, rigidity). Not needed.
C. Equality by low-autocorrelation run lengths: the beam search shows a persistent loss, and route A rules it out.

## Probe
- scripts/greedy.py (runs/g012.log, g03.log, g10.log): beam search on run lengths, up to 60 jumps. The local slope dJ/dlog(1/A) is about
  14 to 16.6, well below the proposers' 33.71 and well above 8.49. Numerical only. N*A grows in these runs, so they are not qualifying designs.
  They suggest that 33.71 is not the infimum. They do not prove it.
- scripts/split_test.py (runs/split.log): 400 random words, including clustered and periodic ones. Factorisation holds to 2e-13. The bound in step 
[... 1503 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:58:51

````
command:
cd /WORK/PC-9011453; head -c 14000 notes_statement.md; ls [agent-state path redacted] ls notes.md

description:
Show the brief and check memory and notes
````

### TOOL RESULT  2026-12-28T11:58:51

````
Exit code 2
# Brief for PC-9011453 (pending proposal #11453)

## Exact statement
Infinite sequence a_i in {1,2}. M_a = [[cos t, sin t / a],[-a sin t, cos t]], P_N = M_{a_N}...M_{a_1}, T_N = 4/(2+||P_N||_F^2),
G_N = (1/2) int_0^pi T_N(t) cos(t/2) dt. J_N = number of unequal adjacent pairs in 1,a_1,...,a_N,1. Natural logs.
Question: is inf over sequences with sup_N N G_N < infinity of limsup J_N/log N equal to 1/log(9/8)?
Success for "no": "prove a positive gap independent of that finite bound" (statement, section How an answer can be checked).

## Claim to prove
inf >= 1/Gamma + 1/log 2 = 9.932882056..., Gamma = log(9/8). So the answer is NO.

## Notation
r = 1/3, g0 = sqrt(9/8), z on the unit circle (z = e^{-2it}), E = mean over the circle. Jumps at 0 <= x_1 < x_2 < ... (cells passed).
Jump matrix g0 [[1, s r],[s r, 1]] with s = +1, -1 alternating, run matrix diag(1, z^gap). T = 1/|a|^2 with a the (1,1) entry.
a_J = g0^J A_J, A_J a polynomial, A_J(0) = 1, zero-free on the closed disk, degree <= x_J - x_1. So E log T = -Gamma J.
G_N >= (pi/4) E T_N (fold t -> pi - t, cos + sin >= 1). T has real coefficients, so it is symmetric.
A terminated prefix of length N has the jumps at positions < N plus possibly one terminal jump.

## Proof chain (complete, needs a clean write-up)
1. Cut between jumps j1 and j1+1. L = x_{j1+1} - x_{j1}. U = first j1 jumps, entries a, c in the first column. V = remaining j2 jumps (starting with
   jump j1+1, no phase before it), entries alpha, beta in the first row, |alpha|^2 - |beta|^2 = 1. g = z^L c/a, q = beta/alpha.
   Then a_J = alpha a (1 + q g), so T_J = T_U T_V/|1+qg|^2, |g|^2 = 1 - T_U, |q|^2 = 1 - T_V =: R_V.
   alpha and a are zero-free on the closed disk, so qg is analytic there, |qg| < 1, and qg is divisible by z^L.
2. W = (1-|qg|^2)/|1+qg|^2 = Re (1-qg)/(1+qg) > 0, E W = 1, Fourier modes 1..L-1 vanish. Let nu = W dt/(2 pi).
   Since 1-|qg|^2 = T_V + R_V T_U:  E T_J = E_nu [ 1/(1/T_U + R_V/T_V) ].
3. T_V >= 2^{-j2}, because each jump has norm g0(1+r) = sqrt 2. Hence E T_J >= (1/2) E_nu min(T_U, 2^{-j2}).
4. log|A_U|^2 = sum over zeros zeta (|zeta| > 1) of log|1 - z/zeta|^2. Each term has a trigonometric majorant of degree L-1 with mean
   2 log2/L (Carneiro-Vaaler for |zeta| = 1, Poisson average for |zeta| > 1). nu and E agree on degree <= L-1. So
   E_nu log T_U >= -m, m = Gamma j1 + 2 log2 (x_{j1}-x_1)/L.
5. log T_U <= 0 and mean >= -m give nu(log T_U >= -m-1) >= 1/(m+1). So E T_J >= (1/(2(m+1))) min(e^{-m-1}, 2^{-j2}).
6. Growth. Infinitely many jumps are forced by sup N G_N <= C. Put rl = liminf log x_j / j, R = limsup log x_j / j.
   Prefix N = x_{j+1} and G_N >= (pi/4) e^{-Gamma(j+1)} give R <= Gamma. Prefix N = x_j + 1 has J_N >= j, so limsup J_N/log N >= 1/rl.
   kappa = log2/(log2+Gamma) = 0.854756, so (1-kappa) log2 = kappa Gamma. Note 1/(Gamma kappa) = 1/Gamma + 1/log2.
7. Suppose rl > Gamma kappa. Then kappa R/rl < 1. Take any s in (max(kappa, kappa R/rl), 1). If x_{i+1}-x_i <= h x_i for all i in [kappa J, sJ], then
   log x_{sJ} <= kappa J (R+o(1)) + ((s-kappa)J+1) log(1+h), against log x_{sJ} >= sJ (rl-o(1)). For small fixed h this fails for large J.
   So some j1 in [kappa J, sJ] has L >= h x_{j1}, and m <= Gamma j1 + 2 log2/h.
8. Step 5 on the prefix N = x_{J+1} (j2 <= J+1-j1) gives E T >= (const/J) e^{-Gamma s J}. With N G_N <= C: R <= Gamma s.
   Let s decrease: R <= Gamma max(kappa, kappa R/rl). First case: R <= Gamma kappa < rl <= R, impossible. Second: rl <= Gamma kappa, impossible.
   Hence rl <= Gamma kappa and limsup J_N/log N >= 1/Gamma + 1/log 2. The constant C only entered as an additive term.

## The bar
Proposal proof.md (dl/prop/proof.md, section 2, lines 57-96): 8.490187 <= inf <= 33.712597. Its gap (4) depends on C and vanishes as C grows.

## Sources opened
- dl/prop/proof.md: sections 2, 4, 5, 8, 9 read. Polynomial recurrence (6), T = e^{-Gamma J}|f|^2 (7), prefix trace (9), open step in section 8.
- arXiv:0809.4050 (Carneiro, Vaaler, Some extremal functions
[... 1067 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:58:55

````
command:
cd /WORK/PC-9011453; cat notes_literature.md; echo; echo ------; cat code_search.md; cat out/log.md out/sources.md

description:
Show the prior-work notes and current logs
````

### TOOL RESULT  2026-12-28T11:58:55

````
[setup line removed]
Closest earlier result: proposal #11453 itself, DelicateNorman/phonon-switch-cost proof.md section 2 (8.490187 <= inf <= 33.712597, with a liminf gap that vanishes like 1/C) and section 8 (uniform gap left open)

## By source type
- Papers: 7 web searches on the physics and the mathematics, 1 of them extended. No statement of the target. Opened or grepped the ones listed below.
- Papers cited in the problem: searched 1911.00591, 2601.09683, 1509.03923, 1603.02304 for transmission, interface and bound statements. For 2511.06829 only the abstract. Not opened: Ju et al. 1609.04972 and Hu et al. PRX 10 021050 (numerical design papers by title). None of the opened ones bounds the number of material changes against length.
- Citing papers: 1911.00591, 2601.09683, 2511.06829 have none listed. 1609.04972 (226, 15 matching titles), 1603.02304 (6), 1509.03923 (13), 1902.10504 (6), math-ph/0210054 (34), 0908.0560 (4), 0809.4050 (40), 2310.12683 (41), 2104.11196 (7), 1112.5478 (0), 2006.00932 (2). Filtered by title words, not read one by one. Nothing on the target.
- Public issues: none names the problem. The proposal thread has only the automatic intake message. Four keyword searches of the issue tracker (harmonic chain conductance, superlattice interfaces, thermal insulator phonon, multilayer reflection) gave only #11453 on this topic. #11064 (plate count, same style) is about polarization retarders, a different SU(2) question.
- Theses: about 9 wordings through the thesis search, plus 3 web searches. No matching title. The wording "layered media scattering reflection" FAILED twice in the service, so it was done on the web only. No thesis was opened. The nearest title is Song (MIT, phonon transport through interfaces, seen as a search result only).
- GitHub: read the hits of code_search.md that could match by a grep of their theorem and transmission lines (FTF-BH THEORY.md, magnetic-tomography PROOF.md, cormack followup). All unrelated. The other hits were dismissed by name. The proposal repository still has one commit (a1c9960, 2026-12-28 07:38 UTC). None of the proposer's 40 most recently pushed repositories answers the question by title. One repository search and one web search with "github": nothing.
- Zenodo and personal pages: Zenodo API with "harmonic chain" and "conductance", and with "layered media", "transmission" and "lower bound": 0 records each. A loose query returned only unrelated records. Web searches with "Zenodo 2026 preprint" and "github.io 2026 preprint": nothing.

## Main target
Abstract statement: let F_J be a product of J fixed hyperbolic SU(1,1) steps of alternating sign, separated by diag(1, z^{gap}). Let a_J be its (1,1) entry.
If x_N times the circle mean of 1/|a|^2 stays bounded along all prefixes of one infinite word, then limsup J/log N >= 1/Gamma + 1/log 2, with Gamma the log mean per step.
So the Jensen bound 1/Gamma is not approached, whatever the constant.

Searched: mean transmission against number of interfaces, SU(1,1) lacunary products and 1/|a|^2, sparse barriers and fractional dimension, sparse Verblunsky coefficients with a change of measure,
Schur parameters with long gaps, optimal binary multilayers and the Jensen gap, theses and 2026 pages.

Closest mathematics found (paper cache line numbers):
- Zlatos, math-ph/0210054, section 2, lines 250-345. Sparse equal barriers with gaps growing by a factor gamma. Growth exponents of eigenfunctions for almost every energy. This is typical (log mean) growth.
  It does not bound the mean of 1/|a|^2 from below and does not optimise over gap sequences. Exact-dimension follow-ups: 0908.0560 (abstract), 1507.02041 (Theorems 1.1 to 1.3, CMV version, lines 156-183).
- Rupcic, 1902.10504, Theorems 1.1 to 1.3, lines 127-141, and 2606.06661, Theorem 1.1. Lacunary or sparse SU(1,1) products. They treat convergence, essentially for square-summable coefficients. Here the coefficients are constant.
- Denisov and Kupin, 1112.5478, Theorem 1.1, lines 122-142. Entropy grow
[... 8230 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:58:56

````
command:
cd /WORK/PC-9011453; python3 -I -c "
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print('##',k,':',v)
"; echo; cat input/proposal_comments.md; diff <(cat input/proposal_issue.md) /dev/null | head -5; ls -R dl | head -30; wc dl/prop/*

description:
Show the problem statement and downloads
````

### TOOL RESULT  2026-12-28T11:58:56

````
## no : 9011453
## id : PC-9011453
## title : [Newly posed problem] Can a growing harmonic thermal insulator approach the log-transmission bound on material changes?
## type : pending proposal
## proposal_issue : 11453
## note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
## statement : ### Origin

Newly posed from my own research

### Field

Thermal transport — coherent phonon scattering in one-dimensional harmonic lattices.

### Statement

Choose one infinite sequence $a_i\in\{1,2\}$. For every $N$, place the first $N$ cells between two semi-infinite type-1 leads. Cell $a$ has spring stiffness $a$ with half masses $a/2$ on the two endpoints. Add masses where endpoints meet. Thus the materials share a dispersion but have different impedances.

For $0<\theta<\pi$ define
$$
 M_a=\begin{pmatrix}\cos\theta&a^{-1}\sin\theta\\-a\sin\theta&\cos\theta\end{pmatrix},
 \quad P_N=M_{a_N}\cdots M_{a_1},\quad
 T_N(\theta)=\frac{4}{2+\|P_N\|_F^2}
$$
with Frobenius norm. The normalized classical conductance, using $\omega=2\sin(\theta/2)$, is
$$
 G_N=\frac12\int_0^\pi T_N(\theta)\cos(\theta/2)\,d\theta .
$$
Let $J_N$ count unequal adjacent pairs in $1,a_1,\ldots,a_N,1$ including the contacts. There is no fraction constraint. Logs are natural.

**Is**
$$
 \inf_{(a_i):\,\sup_{N\ge1}NG_N<\infty}
 \limsup_{N\to\infty}\frac{J_N}{\log N}
 =\frac{1}{\log(9/8)}\ ?
$$
The conductance bound can depend on the sequence. The sample cannot be redesigned for each length.

### Best known result

For $\Gamma=\log(9/8)$ the phase mean of $\log T_N$ is $-\Gamma J_N$. This implies $G_N\ge(\pi/4)e^{-\Gamma J_N}$. The acoustic window also gives an order $1/N$ lower bound without any restriction on changes.

**New bounds for review:** the infimum is between $8.490187\ldots$ and $33.712597\ldots$. For any fixed $C\ge1$, all sequences satisfying $NG_N\le C$ at every length have even their **liminf** strictly above $1/\Gamma$, by a positive amount depending on $C$. So no single qualifying sequence attains the proposed lower coefficient. The upper bound uses alternating runs with integer lengths between two exponential envelopes, controlling every partial cut inside a run.

### What has been tried

The normalized reciprocal of the transmission denominator retains lower bounds at real disk points set by earlier prefixes. Summing them gives a strict penalty, but the penalty vanishes as the allowed conductance constant grows. The construction contracts an angular average of inverse stretch, which can overestimate transmission. At 12 cells the best 10-change sample conducts less heat than the best 12-change sample.

### Why it matters

The question measures how sparsely impedance changes can be placed to maintain inverse-length heat transmission in a growing coherent device. Unlike statistical disorder laws or a single optimized superlattice, the constraint must survive every termination of one design.

### How an answer can be checked

For equality, give for every positive tolerance an infinite design or existence proof within that tolerance of the proposed coefficient, with a finite bound on $NG_N$ uniform in length. For strict inequality prove a positive gap independent of that finite bound. The checker uses exact rational phase coefficients and a rigorous tail bound for frequency integration. Finite comparisons alone cannot decide the infimum.

### Sources

- Herrera-González and Méndez-Bermúdez, [correlated chains](https://arxiv.org/abs/1911.00591v1), Section III; Herrera-González, [mass and bond disorder](https://arxiv.org/abs/2601.09683v1), (15)–(18).
- Ong, [targeted frequency windows](https://arxiv.org/abs/2511.06829v2); Ju et al., [finite designs](https://arxiv.org/abs/1609.04972); Hu et al., [optimized aperiodic superlattices](https://doi.org/10.1103/PhysRevX.10.021050).
- Rostem et al., [multistage phononic filters](https://arxiv.org/abs/1509.03923v2); Gibson, [disk automorphisms 
[... 4013 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:01:43

````
command:
cd /WORK/PC-9011453; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes (started 2026-12-28 11:58 UTC)
- Re-derived route A by hand, all steps hold. Improvements to the brief:
  * Works for any impedance ratio rho != 1: Gamma=log((1+rho)^2/(4rho)), jump norm^2 = max(rho,1/rho). inf >= 1/Gamma + 1/|log rho|.
  * Step 3 self-contained (no Carneiro-Vaaler needed): log|1-wz|^2 = -int_0^1 (P_{t w}(z)-1) dt/t, P_s = (1-s^2)/|1-sz|^2.
    Minorant m_s = P_s (1 - k|1+z^L|^2), k = s^L/(1+s^L)^2, is a trig polynomial of degree <= L-1 with mean 1-2s^L/(1+s^L).
    So E_nu log|1-wz|^2 <= (2/L) log(1+|w|^L) <= 2 log2/L. Equality for nu = uniform on z^L=-1 (w real).
  * Exact E T_J by Schur-Cohn/Levinson step-down (rational).
- Not pursued: better constant (T_V bound rho^{-j2} is the lossy step; if replaced by the typical rate Gamma one would get 2/Gamma=16.98).
E
for p in python3 /OTHER_ENV/bin/python3; do $p -I -c "
import sys;print(sys.version.split()[0])
for m in ('numpy','mpmath','scipy','sympy'):
  try: print(m,__import__(m).__version__)
  except Exception as e: print(m,e)"; done
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: the infimum of limsup J_N/log N is at least 1/log(9/8) + 1/log 2.

Everything called exact uses Python fractions. Inequalities with logarithms use
mpmath interval arithmetic (outward rounding). The limit argument of the main
theorem is a written proof (proof.md) and is not tested by this program.
Run: python3 -I verify.py
"""
import random
import sys
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf

iv.dps = 40
random.seed(20261228)
RATIOS = [Fr(2), Fr(3), Fr(3, 2), Fr(10), Fr(1, 2)]


# ---------- polynomials in z with rational coefficients (lists, low degree first)
def padd(p, q, c=1):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + c * (q[i] if i < len(q) else 0) for i in range(n)]


def pmul(p, q):
    out = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] += a * b
    return out


def shift(p, n):
    return [Fr(0)] * n + list(p)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def refl(rho):
    """signed reflection number of the change 1 -> rho in the wave basis"""
    return (rho - 1) / (rho + 1)


def column(gaps, sign, r):
    """First column (a, c) of B_n D(g_{n-1}) ... D(g_1) B_1 without the factor g0^n.
    B_i = [[1, s_i r], [s_i r, 1]], s_1 = sign, signs alternate, D(g) = diag(1, z^g)."""
    a, c, s = [Fr(1)], [sign * r], sign
    for g in gaps:
        s = -s
        zc = shift(c, g)
        a, c = padd(a, zc, s * r), padd(zc, a, s * r)
    return trim(a), trim(c)


def row(gaps, sign, r):
    """First row (alpha, beta) of the same kind of product, without g0^n."""
    n = len(gaps) + 1
    s = sign * (-1) ** (n - 1)
    al, be = [Fr(1)], [s * r]
    for g in reversed(gaps):
        s = -s
        zb = shift(be, g)
        al, be = padd(al, zb, s * r), padd(zb, al, s * r)
    return trim(al), trim(be)


def mean_inverse_square(A):
    """Exact circle mean of 1/|A|^2 for A(0)=1 zero-free on the closed disk.
    Step-down recursion. Raises ValueError if A has a zero in the closed disk."""
    A = trim(A)
    if A[0] != 1:
        raise ValueError("A(0) != 1")
    v = Fr(1)
    while len(A) > 1:
        k = A[-1]
        if abs(k) >= 1:
            raise ValueError("zero in the closed disk")
        d = 1 - k * k
        v *= d
        A = [(x - k * y) / d for x, y in zip(A[:-1], A[:0:-1])]
    return 1 / v


# ---------- complex rational numbers as pairs
def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cabs2(x):
    return x[0] * x[0] + x[1] * x[1]


def peval(p, z):
    v = (Fr(0), Fr(0))
    for c in reversed(p):
        v = cmul(v, z)
        v = (v[0] + c, v[1])
    return v


def direct_T(cells, co, si):
    """T_N from the definition in the problem, exact."""
    P = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]
    for a in cells:
        M = [[co, si / a], [-a * si, co]]
        P = [[sum(M[i][k] * P[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return Fr(4) / (2 + sum(x * x for R in P for x in R))


def word_from_cells(cells, rho):
    """positions of the changes in 1, a_1..a_N, 1 (cells passed)"""
    full = [Fr(1)] + list(cells) + [Fr(1)]
    return [i for i in range(len(full) - 1) if full[i] != full[i + 1]]


def random_cells(rho, nmax):
    n = random.randint(2, nmax)
    kind = random.randrange(4)
    if kind == 0:
        return [random.choice([Fr(1), rho]) for _ in range(n)]
    cells, cur = [], random.choice([Fr(1), rho])
    k = 0
    while len(cells) < n:
        g = {1: random.choice([1, 1, 1, 2, 9]), 2: 2, 3: int(1.7 ** k) + random.randint(0, 1)}[kind]
        cells += [cur] * max(g, 1)
        cur = rho if cur == 1 else Fr(1)
        k += 1
    return cells[:n]


def report(n, ok, text):
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
    return ok


def control(ok, text):
    print(f"  negative control {'rejected as it should be' if ok else 'NOT REJECTED'}: {text}")
    return ok


# ---------- claim 1: constants of the main theorem
def claim1():
    G, l2 = iv.log(iv.mpf(9) / 8), iv.log(iv.mpf(2))
    old, new = 1 / G, 1 / G + 1 / l2
    kap = l2 / (l2 + G)
    ok = old.a > mpf('8.490186') and old.b < mpf('8.490188')
    ok &= new.a > mpf('9.932882') and new.b < mpf('9.932883')
    ok &= (new - old).a > mpf('1.442695') and (new - old).b < mpf('1.442696')
    ok &= kap.a > mpf('0.854756') and kap.b < mpf('0.854757')
    # the two exponents balance at kappa, and 1/(kappa Gamma) is the new constant
    ok &= 0 in ((1 - kap) * l2 - kap * G) and 0 in (1 / (kap * G) - new)
    ok &= abs(((1 - kap) * l2 - kap * G).delta) < mpf('1e-30')
    bad = control(not (new.a > mpf('9.932883')), "constant above 9.932883")
    return report(1, ok and bad, "constants only: 8.490186 < 1/log(9/8) < 8.490188, new constant in "
                  "(9.932882, 9.932883), gap in (1.442695, 1.442696). The limit argument rests on proof.md")


# ---------- claim 2: split identity at rational phases, against the definition
def claim2():
    ok, cases, cuts, wrong = True, 0, 0, 0
    for rho in RATIOS:
        r = refl(rho)
        g2 = 1 / (1 - r * r)                       # g0^2
        ok &= g2 == (1 + rho) ** 2 / (4 * rho) and g2 * (1 + abs(r)) ** 2 == max(rho, 1 / rho)
        for _ in range(24):
            cells = random_cells(rho, 22)
            x = word_from_cells(cells, rho)
            if len(x) < 2:
                continue
            p, q = random.randint(1, 30), random.randint(1, 30)
            co, si = Fr(p * p - q * q, p * p + q * q), Fr(2 * p * q, p * p + q * q)
            z = cmul((co, -si), (co, -si))
            T = direct_T(cells, co, si)
            J = len(x)
            gaps = [x[i + 1] - x[i] for i in range(J - 1)]
            A, _ = column(gaps, 1, r)
            ok &= T == 1 / (g2 ** J * cabs2(peval(A, z)))
            cases += 1
            for j1 in range(1, J):
                j2, L = J - j1, gaps[j1 - 1]
                a, c = (peval(p_, z) for p_ in column(gaps[:j1 - 1], 1, r))
                al, be = (peval(p_, z) for p_ in row(gaps[j1:], (-1) ** j1, r))
                TU, TV = 1 / (g2 ** j1 * cabs2(a)), 1 / (g2 ** j2 * cabs2(al))
                zL = (Fr(1), Fr(0))
                for _ in range(L):
                    zL = cmul(zL, z)
                top, bot = cmul(cmul(be, c), zL), cmul(al, a)
                h2 = cabs2(top) / cabs2(bot)
                onep = cabs2((bot[0] + top[0], bot[1] + top[1])) / cabs2(bot)
                W = (1 - h2) / onep
                ok &= h2 == (1 - TU) * (1 - TV) and W > 0
                ok &= T == TU * TV / onep == W / (1 / TU + (1 - TV) / TV)
                ok &= TV >= max(rho, 1 / rho) ** (-j2) and 2 * T >= W * min(TU, TV)
                wrong += T != TU * TV
                cuts += 1
    bad = control(wrong > 0, f"T = T_U T_V without the interference factor (fails at {wrong} of {cuts} cuts)")
    return report(2, ok and bad, f"exact on {cases} samples and {cuts} cuts, against the transfer matrices of the statement")


# ---------- claim 3: the density has no modes 1..L-1
def claim3():
    ok, n, sharp = True, 0, 0
    for rho in RATIOS:
        r = refl(rho)
        for _ in range(24):
            u = [random.randint(1, 6) for _ in range(random.randint(0, 6))]
            v = [random.randint(1, 6) for _ in range(random.randint(0, 6))]
            L = random.randint(1, 12)
            a, c = column(u, 1, r)
            al, be = row(v, (-1) ** (len(u) + 1), r)
            den0, num = pmul(al, a), shift(pmul(be, c), L)
            # zero-free on the closed disk (raises otherwise)
            for poly in (a, al, padd(den0, num)):
                mean_inverse_square(poly)
            # H = (den0 - num)/(den0 + num) as a power series up to z^L
            N, D = padd(den0, num, -1), padd(den0, num)
            H = []
            for k in range(L + 1):
                t = N[k] if k < len(N) else Fr(0)
                t -= sum(D[i] * H[k - i] for i in range(1, min(k, len(D) - 1) + 1))
                H.append(t / D[0])
            ok &= H[0] == 1 and all(x == 0 for x in H[1:L])
            sharp += H[L] != 0
            n += 1
    bad = control(sharp > 0, f"the mode L vanishes too (it does not in {sharp} of {n} words)")
    return report(3, ok and bad, f"exact on {n} words: mean 1, modes 1..L-1 zero, polynomials zero-free on the closed disk")


# ---------- claim 4: kernel minorant of degree L-1
def minorant(s, L, kfac=1):
    """Divide z^L (1-s^2)(1-k(2+z^L+z^-L)) by z|1-sz|^2 = (1-sz)(z-s).
    Returns (coefficients of z^(L-1) m, remainder is zero)."""
    k = kfac * s ** L / (1 + s ** L) ** 2
    num = [Fr(0)] * (2 * L + 1)
    num[0] = num[2 * L] = -k * (1 - s * s)
    num[L] += (1 - 2 * k) * (1 - s * s)
    den = [-s, 1 + s * s, -s]
    quo = [Fr(0)] * (2 * L - 1)
    for i in range(2 * L - 2, -1, -1):
        quo[i] = num[i + 2] / den[2]
        for j in range(3):
            num[i + j] -= quo[i] * den[j]
    return quo, all(x == 0 for x in num)


def claim4():
    ok, n = True, 0
    svals = [Fr(1, 1000), Fr(1, 3), Fr(1, 2), Fr(9, 10), Fr(999, 1000)] + \
            [Fr(random.randint(1, 98), 99) for _ in range(5)]
    for L in list(range(1, 13)) + [25]:
        for s in svals:
            m, exact = minorant(s, L)
            ok &= exact and m == m[::-1] and m[L - 1] == 1 - 2 * s ** L / (1 + s ** L)
            n += 1
    # integrated form: int_0^1 2 (t|w|)^L/(1+(t|w|)^L) dt/t = (2/L) log(1+|w|^L), by derivative at rational points
    for L in (1, 2, 7):
        for t in (Fr(1, 5), Fr(2, 3)):
            y = t ** L                                 # d/dt (2/L) log(1+t^L) = 2 t^(L-1)/(1+t^L)
            ok &= Fr(2, L) * L * t ** (L - 1) / (1 + y) == 2 * y / (1 + y) / t
    _, exact = minorant(Fr(1, 2), 4, kfac=2)
    bad = control(not exact, "doubled correction factor (the quotient is no longer a polynomial)")
    return report(4, ok and bad, f"exact polynomial division for {n} pairs (s, L): degree at most L-1 and the stated mean. "
                  "The integration over s rests on proof.md")


# ---------- claim 5: lower bound on the mean transmission
def bound(j1, j2, deg, L, rho):
    """enclosure of min(e^(-m-1), max(rho,1/rho)^(-j2)) / (2(m+1)) (a number that must stay below E T)"""
    lam = max(rho, 1 / rho)
    G = iv.log(iv.mpf(((1 + rho) ** 2 / (4 * rho)).numerator) / ((1 + rho) ** 2 / (4 * rho)).denominator)
    m = G * j1 + 2 * iv.log(iv.mpf(2)) * deg / L
    e = iv.exp(-m - 1)
    p = (iv.mpf(lam.denominator) / lam.numerator) ** j2
    return min(e.b, p.b) / (2 * (m + 1)).a * (1 + mpf('1e-12'))


def claim5():
    ok, n, cuts, best, wrong = True, 0, 0, None, 0
    for rho in RATIOS:
        r = refl(rho)
        g2 = 1 / (1 - r * r)
        words = [[1], [1, 1], [1] * 12, [2] * 10, [1, 2, 4, 8, 16], [16, 8, 4, 2, 1], [30], [1, 30, 1], [1] * 6 + [24] + [1] * 6]
        words += [[random.choice([1, 1, 2, 3, 5, 8]) for _ in range(random.randint(2, 10))] for _ in range(16)]
        for gaps in words:
            J = len(gaps) + 1
            A, _ = column(gaps, 1, r)
            ET = mean_inverse_square(A) / g2 ** J      # exact mean of T
            ok &= ET >= 1 / g2 ** J                     # mean of the logarithm (Jensen)
            lowET = (iv.mpf(ET.numerator) / ET.denominator).a
            n += 1
            for j1 in range(1, J):
                deg, L = sum(gaps[:j1 - 1]), gaps[j1 - 1]
                b = bound(j1, J - j1, deg, L, rho)
                ok &= lowET > b
                best = lowET / b if best is None else min(best, lowET / b)
                wrong += lowET <= mpf(1) / 2
                cuts += 1
    # wrong version: drop the cost of U altogether, E T >= 1/2 min(1, ...)
    bad = control(wrong > 0, f"E T > 1/2 for all words (fails at {wrong} of {cuts} cuts)")
    try:
        mean_inverse_square([Fr(1), Fr(2)])
        z = False
    except ValueError:
        z = True
    bad &= control(z, "mean of 1/|1+2z|^2 by the step-down recursion (zero inside the disk)")
    mp.dps = 6
    return report(5, ok and bad, f"exact mean transmission of {n} words against the bound at {cuts} cuts, "
                  f"smallest ratio {best} (display only)")


# ---------- claim 6: general impedance ratio
def claim6():
    ok = True
    for rho in RATIOS + [Fr(101, 100), Fr(1000)]:
        r = abs(refl(rho))
        lam = max(rho, 1 / rho)
        ok &= (1 + r) / (1 - r) == lam and 1 / (1 - r * r) == (1 + rho) ** 2 / (4 * rho)
        G = iv.log(iv.mpf(((1 + rho) ** 2).numerator) / ((1 + rho) ** 2).denominator / 4 * rho.denominator / rho.numerator)
        l = iv.log(iv.mpf(lam.numerator) / lam.denominator)
        k = l / (l + G)
        ok &= G.a > 0 and 0 in ((1 - k) * l - k * G) and 0 in (1 / (k * G) - 1 / G - 1 / l)
    r = Fr(1, 3)
    bad = control((1 + r) / (1 - r) != 3, "jump norm squared equal to 3 for ratio 2")
    return report(6, ok and bad, "constants only, for 7 ratios. Claims 2, 3 and 5 above were run for ratios 2, 3, 3/2, 10, 1/2. "
                  "The limit argument rests on proof.md")


if __name__ == "__main__":
    res = [claim1(), claim2(), claim3(), claim4(), claim5(), claim6()]
    print("ALL CLAIMS PASS" if all(res) else "SOME CLAIM FAILED")
    sys.exit(0 if all(res) else 1)
E
cd out; time python3 -I verify.py 2>&1 | tail -30

description:
Write notes and the exact checker, then run it

timeout:
600000
````

### TOOL RESULT  2026-12-28T12:01:44

````
3.12.9
numpy 2.3.4
mpmath 1.4.1
scipy 1.16.3
sympy 1.14.0
3.12.9
numpy 2.5.5
mpmath No module named 'mpmath'
scipy 1.18.1
sympy No module named 'sympy'
  negative control rejected as it should be: constant above 9.932883
CLAIM 1: FAIL  constants only: 8.490186 < 1/log(9/8) < 8.490188, new constant in (9.932882, 9.932883), gap in (1.442695, 1.442696). The limit argument rests on proof.md
  negative control rejected as it should be: T = T_U T_V without the interference factor (fails at 559 of 565 cuts)
CLAIM 2: PASS  exact on 117 samples and 565 cuts, against the transfer matrices of the statement
  negative control rejected as it should be: the mode L vanishes too (it does not in 120 of 120 words)
CLAIM 3: PASS  exact on 120 words: mean 1, modes 1..L-1 zero, polynomials zero-free on the closed disk
  negative control rejected as it should be: doubled correction factor (the quotient is no longer a polynomial)
CLAIM 4: PASS  exact polynomial division for 130 pairs (s, L): degree at most L-1 and the stated mean. The integration over s rests on proof.md
Traceback (most recent call last):
  File "/WORK/PC-9011453/out/verify.py", line 335, in <module>
    res = [claim1(), claim2(), claim3(), claim4(), claim5(), claim6()]
                                                   ^^^^^^^^
  File "/WORK/PC-9011453/out/verify.py", line 301, in claim5
    best = lowET / b if best is None else min(best, lowET / b)
                                          ^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 139, in __lt__
    def __lt__(s, t): return s._compare(t, libmp.mpi_lt)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 135, in _compare
    return cmpfun(s._mpi_, t._mpi_)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/libmp/libmpi.py", line 40, in mpi_lt
    raise ValueError
ValueError

real	0m0.717s
user	0m0.708s
sys	0m0.011s
````

### TOOL CALL Bash  2026-12-28T12:01:50

````
command:
cd /WORK/PC-9011453; python3 -I -c "
from mpmath import *
mp.dps=50
G=log(mpf(9)/8);l=log(mpf(2))
print(nstr(1/G,20),nstr(1/G+1/l,20),nstr(l/(l+G),20),nstr(1/l,20))
print(type(iv.mpf(2).a), iv.mpf(2).a)
a=iv.mpf(1)/3
print(repr(a.a), float(mpf(a.a._mpi_[0])))"; grep -rn "9\.9328\|0\.8547\|8\.4901" notes_plan.md notes_statement.md out/log.md dl/prop/proof.md | cut -c1-160

description:
Recompute the constants at 50 digits
````

### TOOL RESULT  2026-12-28T12:01:51

````
8.4901870157037617255 9.9328820565927251329 0.85475564567572738849 1.4426950408889634074
<class 'mpmath.ctx_iv.ivmpf'> [2.0, 2.0]
mpi('0.33333333333333331', '0.33333333333333331') 0.3333333333333333
notes_plan.md:8:limsup J_N/log N >= 1/log(9/8) + 1/log 2 = 9.932882..., so the infimum is strictly above 1/log(9/8) = 8.490187...
notes_plan.md:37:Proposal (Theorem A and B of its proof.md, section 2): 8.490187 <= infimum <= 33.712597, and a liminf gap that vanishes like 1/C.
notes_statement.md:10:inf >= 1/Gamma + 1/log 2 = 9.932882056..., Gamma = log(9/8). So the answer is NO.
notes_statement.md:33:   kappa = log2/(log2+Gamma) = 0.854756, so (1-kappa) log2 = kappa Gamma. Note 1/(Gamma kappa) = 1/Gamma + 1/log2.
notes_statement.md:42:Proposal proof.md (dl/prop/proof.md, section 2, lines 57-96): 8.490187 <= inf <= 33.712597. Its gap (4) depends on C and vanishes as C grows.
out/log.md:7:- 2026-12-28 11:50 UTC. Wrote down the full argument for strict inequality with the constant 1/log(9/8) + 1/log 2 = 9.932882.
dl/prop/proof.md:12:We give a construction using logarithmically many changes, and a lower bound that remembers **all earlier lengths**. For a single length the
dl/prop/proof.md:90: 8.490187\ldots=\Gamma^{-1}\le\mathcal C
dl/prop/proof.md:412: 8.49018701&<\Gamma^{-1}<8.49018702,\\
````

### TOOL CALL Bash  2026-12-28T12:03:02

````
command:
cd /WORK/PC-9011453; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("from mpmath import iv, mp, mpf\n\niv.dps = 40\n","from mpmath import iv, mp, mpf\n\niv.dps = 40\nmp.dps = 40\n")
rep("# ---------- polynomials in z","""def lo(x):
    return mp.make_mpf(iv.mpf(x)._mpi_[0])


def hi(x):
    return mp.make_mpf(iv.mpf(x)._mpi_[1])


def inside(x, a, b):
    \"\"\"the enclosure x lies strictly between the decimal numbers a and b (given as strings)\"\"\"
    return lo(x) > hi(iv.mpf(a)) and hi(x) < lo(iv.mpf(b))


# ---------- polynomials in z""")
a=s.index("    ok = old.a > mpf("); b=s.index("    # the two exponents balance")
s=s[:a]+"""    ok = inside(old, '8.490187', '8.490188') and inside(new, '9.932882', '9.932883')
    ok &= inside(new - old, '1.442695', '1.442696') and inside(kap, '0.854755', '0.854756')
"""+s[b:]
rep("    ok &= abs(((1 - kap) * l2 - kap * G).delta) < mpf('1e-30')\n","    ok &= inside((1 - kap) * l2 - kap * G, '-1e-30', '1e-30') and inside(1 / (kap * G) - new, '-1e-30', '1e-30')\n")
rep("control(not (new.a > mpf('9.932883'))","control(not lo(new) > mpf('9.932883')")
rep("8.490186 < 1/log(9/8) < 8.490188","8.490187 < 1/log(9/8) < 8.490188")
rep('''    """enclosure of min(e^(-m-1), max(rho,1/rho)^(-j2)) / (2(m+1)) (a number that must stay below E T)"""''','''    """upper bound for min(e^(-m-1), max(rho,1/rho)^(-j2)) / (2(m+1)), rounded up"""''')
rep("""    e = iv.exp(-m - 1)
""","")
rep("    return min(e.b, p.b) / (2 * (m + 1)).a * (1 + mpf('1e-12'))\n","    return min(hi(iv.exp(-m - 1) / (2 * (m + 1))), hi(p / (2 * (m + 1))))\n")
rep("lowET = (iv.mpf(ET.numerator) / ET.denominator).a","lowET = lo(iv.mpf(ET.numerator) / ET.denominator)")
rep("ok &= G.a > 0 and","ok &= lo(G) > 0 and")
rep("""    mp.dps = 6
""","")
rep("smallest ratio {best} (display only)","smallest ratio about {float(best):.3f} (display only)")
open(p,'w').write(s)
E
(cd out; time python3 -I verify.py 2>&1 | tail -20)
cat > out/src/independent_test.py <<'E'
"""Independent floating point test of the finite bound, straight from the problem statement.
Random infinite-type words, every prefix N, direct transfer matrices, midpoint rule for G_N."""
import numpy as np
rng = np.random.default_rng(7)
M = 40000
th = (np.arange(M) + .5) * np.pi / M
c, s, w = np.cos(th), np.sin(th), np.cos(th / 2)
Gam = np.log(9 / 8)
worst, tests = np.inf, 0
for trial in range(60):
    kind, seq, cur, k = trial % 5, [], int(rng.integers(1, 3)), 0
    while len(seq) < 260:
        g = [int(rng.integers(1, 4)), int(1.5 ** k) + 1, 3, int(rng.choice([1, 1, 1, 1, 40])), int(1.12 ** k) + int(rng.integers(0, 2))][kind]
        seq += [cur] * g
        cur, k = 3 - cur, k + 1
    seq = seq[:260]
    P = [np.ones(M), np.zeros(M), np.zeros(M), np.ones(M)]
    for N in range(1, 261):
        a = seq[N - 1]
        P = [c * P[0] + s / a * P[2], c * P[1] + s / a * P[3], -a * s * P[0] + c * P[2], -a * s * P[1] + c * P[3]]
        if N % 13 and N > 12:
            continue
        T = 4 / (2 + sum(p * p for p in P))
        G = .5 * np.mean(T * w) * np.pi
        full = [1] + seq[:N] + [1]
        x = [i for i in range(N + 1) if full[i] != full[i + 1]]
        J = len(x)
        if J < 2:
            continue
        best = 0
        for i in range(1, J):
            m = Gam * i + 2 * np.log(2) * (x[i - 1] - x[0]) / (x[i] - x[i - 1])
            best = max(best, min(np.exp(-m - 1), .5 ** (J - i)) / (2 * (m + 1)))
        worst = min(worst, G / (np.pi / 4 * best))
        tests += 1
        assert abs(np.mean(np.log(T)) + Gam * J) < 1e-2 * J
print("prefixes tested", tests, "smallest G_N / bound", worst)
E
python3 -I out/src/independent_test.py | tee out/runs/independent_test.log
grep -n "^#" dl/prop/proof.md; sed -n 230,400p dl/prop/proof.md

description:
Fix the checker, run the independent test, read the proposers' construction

timeout:
600000
````

### TOOL RESULT  2026-12-28T12:03:08

````
negative control rejected as it should be: constant above 9.932883
CLAIM 1: PASS  constants only: 8.490187 < 1/log(9/8) < 8.490188, new constant in (9.932882, 9.932883), gap in (1.442695, 1.442696). The limit argument rests on proof.md
  negative control rejected as it should be: T = T_U T_V without the interference factor (fails at 559 of 565 cuts)
CLAIM 2: PASS  exact on 117 samples and 565 cuts, against the transfer matrices of the statement
  negative control rejected as it should be: the mode L vanishes too (it does not in 120 of 120 words)
CLAIM 3: PASS  exact on 120 words: mean 1, modes 1..L-1 zero, polynomials zero-free on the closed disk
  negative control rejected as it should be: doubled correction factor (the quotient is no longer a polynomial)
CLAIM 4: PASS  exact polynomial division for 130 pairs (s, L): degree at most L-1 and the stated mean. The integration over s rests on proof.md
  negative control rejected as it should be: E T > 1/2 for all words (fails at 343 of 728 cuts)
  negative control rejected as it should be: mean of 1/|1+2z|^2 by the step-down recursion (zero inside the disk)
CLAIM 5: PASS  exact mean transmission of 125 words against the bound at 728 cuts, smallest ratio about 5.239 (display only)
  negative control rejected as it should be: jump norm squared equal to 3 for ratio 2
CLAIM 6: PASS  constants only, for 7 ratios. Claims 2, 3 and 5 above were run for ratios 2, 3, 3/2, 10, 1/2. The limit argument rests on proof.md
ALL CLAIMS PASS

real	0m0.918s
user	0m0.909s
sys	0m0.012s
prefixes tested 1853 smallest G_N / bound 6.857576456870228
1:# How many material changes does a growing thermal insulator need?
8:## Abstract
16:## What is measured
22:# 1. The question
57:# 2. Bounds for review
97:# 3. From cells to transmission
116:## Two useful comparisons
133:## Changes of basis
148:# 4. The transmission polynomial
173:# 5. Earlier prefixes leave a trace
181:## Positivity on a radius
209:## Sampling the same polynomial reciprocal at all scales
230:## A strict penalty for each finite budget
243:## Quantifier check
253:# 6. A construction that works for all cuts
268:## One choice of run length contracts the average
301:## Building the infinite word
324:# 7. Short chains: a certified comparison
349:## Exact phase coefficients
368:## Integrating in frequency
390:## How the exhaustive result is certified
400:# 8. Constants and open step
418:## What remains
426:# 9. References and scope
## A strict penalty for each finite budget

For a word satisfying $NG_N\le C$ put
$$
 b_j=2^{-j}e^{\Gamma J_{2^j}},\qquad S_j=\sum_{k=0}^j b_k,
 \qquad \eta=d_*/C\in(0,1).
$$
The second bound of (3) at $N=2^j$ implies $b_j\ge\eta S_j$. Consequently $S_j\ge S_{j-1}/(1-\eta)$ and
$$
 \Gamma J_{2^j}\ge j\log2+j\log(1/(1-\eta))+\log(\eta S_0).
$$
The terminated count is nondecreasing: extending a binary sample either leaves its final contact cost unchanged in total or introduces two jumps in place of none. Hence for $2^j\le N<2^{j+1}$ we may use $J_N\ge J_{2^j}$. This proves (4) and finishes Theorem A.

## Quantifier check

The estimate rules out even an infinite design with $\liminf J_N/\log N=1/\Gamma$ under a finite budget. But the lower gap we have obtained goes to zero like a constant times $1/C$. In particular a hypothetical family approaching the lower bound within $\epsilon$ would have to satisfy
$$
 C\ \ge\ \frac{d_*}{1-2^{-\Gamma\epsilon}} .
$$
A fixed-length search, however precise, neither enforces (3) simultaneously across an infinite sequence nor constructs such a family.

\newpage

# 6. A construction that works for all cuts

For real determinant-one matrices use the functional
$$
 \Psi(P)=\frac1\pi\int_0^\pi\|P e_u\|^{-1}\,du,\qquad
 e_u=(\cos u,\sin u)^t .
$$
It is invariant under rotations on either side. Let $s\ge1$ be the largest singular value. The average of $\|P e_u\|^{-2}$ is exactly 1: diagonalize by rotations and integrate $(s^2\cos^2 u+s^{-2}\sin^2 u)^{-1}$ by tangent substitution. Thus
$$
 s^{-1}\le
[... 7801 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:03:45

````
command:
cd /WORK/PC-9011453; cat >> notes.md <<'E'
- 12:2x UTC: checker claims 1-6 pass, independent test out/src/independent_test.py ok (min ratio 6.86).
- NEW upper bound idea (cluster design): block B(phi) = k alternating jumps (k even) with gaps m*g_i, scale m in [M,2M) and leading gap l in [L,2L)
  both chosen by averaging. (m theta, l theta) equidistributes on the 2-torus off a set of measure O(1/M). Gives
  F(B(m.)R(l.)P) <= (K_B+eps)F(P)+C_eps/M, K_B = mean over phi,v of ||B(phi)e_v||^-1 = mean_phi (1/|a|) (2/pi)K(|b/a|).
  So inf <= k/(-log K_B). Method barrier by Jensen: >= 2/Gamma = 16.98.
E
cat > out/src/cluster_search.py <<'E'
"""Search for clusters g=(g_1..g_{k-1}) that minimise k/(-log K_B). Simulated annealing, one process per seed.
usage: cluster_search.py K GMAX SECONDS SEED"""
import sys, time
import numpy as np
from scipy.special import ellipk
k, gmax, secs, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed)
r, g0 = 1 / 3, np.sqrt(9 / 8)
def cost(g, over=6):
    D = sum(g); M = max(512, over * D)
    t = (np.arange(M) + .5) * np.pi / M          # half circle, symmetric
    z = np.exp(1j * t)
    a, c, s = np.ones(M, complex), np.full(M, r, complex), 1
    for x in g:
        s = -s; c = c * z ** int(x)
        a, c = a + s * r * c, c + s * r * a
    a, c = np.abs(a), np.abs(c)
    K = np.mean(ellipk((c / a) ** 2) / a) * 2 / np.pi / g0 ** k
    return k / -np.log(K)
t0 = time.time(); best = (99, None)
while time.time() - t0 < secs:
    g = list(rng.integers(1, gmax + 1, k - 1)); c = cost(g); T = .5; mine = c
    for it in range(3000):
        if time.time() - t0 > secs: break
        h = list(g); u = rng.random()
        if u < .6: i = rng.integers(k - 1); h[i] = max(1, h[i] + int(rng.choice([-3, -2, -1, 1, 2, 3])))
        elif u < .8: i, j = rng.integers(k - 1, size=2); h[i], h[j] = h[j], h[i]
        elif u < .9: h[rng.integers(k - 1)] = int(rng.integers(1, gmax + 1))
        else: i, j = rng.integers(k - 1, size=2); h.insert(j, h.pop(i))
        d = cost(h)
        if d < c or rng.random() < np.exp((c - d) / T): g, c = h, d
        if c < best[0]: best = (c, list(map(int, g)))
        T = max(.01, T * .998)
c = cost(best[1], 40)
print(k, gmax, seed, round(c, 5), sum(best[1]), best[1], flush=True)
E
export OMP_NUM_THREADS=1
parallel_run(){ xargs -P 12 -L 1 python3 -I out/src/cluster_search.py; }
{ for k in 4 6 8 10 12 16 20 24 32 40; do echo $k 6 100 1; echo $k 20 100 2; done; } | parallel_run > out/runs/cluster1.log 2>&1; sort -n out/runs/cluster1.log | cut -c1-260

description:
Search for good clusters of changes numerically

timeout:
600000
````

### TOOL RESULT  2026-12-28T12:07:05

````
4 20 2 33.50174 8 [3, 1, 4]
4 6 1 33.50174 8 [4, 1, 3]
6 20 2 33.0967 21 [8, 4, 1, 3, 5]
6 6 1 33.0967 21 [5, 3, 1, 4, 8]
8 20 2 32.71766 43 [10, 1, 4, 7, 5, 5, 11]
8 6 1 32.6972 40 [14, 6, 3, 2, 1, 5, 9]
10 20 2 32.50576 44 [10, 10, 5, 5, 4, 2, 3, 1, 4]
10 6 1 32.42939 44 [7, 3, 3, 7, 5, 2, 1, 6, 10]
12 20 2 32.31156 112 [13, 10, 6, 2, 16, 5, 8, 21, 7, 3, 21]
12 6 1 32.26934 47 [10, 3, 2, 1, 4, 1, 5, 5, 3, 8, 5]
16 20 2 32.03502 170 [24, 18, 6, 3, 11, 9, 7, 5, 1, 22, 19, 4, 14, 12, 15]
16 6 1 31.86589 87 [9, 1, 4, 4, 9, 5, 2, 8, 1, 3, 6, 7, 5, 10, 13]
20 20 2 31.80308 164 [10, 18, 4, 3, 17, 1, 3, 7, 6, 8, 10, 7, 9, 6, 5, 1, 20, 14, 15]
20 6 1 31.77924 90 [5, 1, 1, 6, 1, 4, 2, 2, 6, 2, 3, 5, 5, 6, 4, 7, 8, 9, 13]
24 20 2 31.68356 249 [9, 1, 11, 6, 9, 21, 23, 15, 3, 6, 20, 17, 9, 12, 8, 7, 2, 4, 5, 9, 14, 15, 23]
24 6 1 31.63473 123 [5, 5, 18, 12, 5, 2, 5, 2, 3, 1, 3, 2, 8, 4, 4, 4, 1, 1, 7, 2, 11, 10, 8]
32 20 2 31.1799 355 [22, 19, 22, 4, 14, 6, 5, 9, 3, 3, 11, 29, 8, 23, 16, 1, 2, 7, 12, 7, 15, 19, 6, 14, 3, 12, 11, 18, 20, 1, 13]
32 6 1 31.62139 173 [8, 1, 2, 3, 6, 13, 1, 3, 2, 5, 6, 7, 5, 7, 7, 15, 5, 1, 5, 5, 4, 4, 2, 3, 7, 6, 1, 5, 9, 9, 16]
40 20 2 31.29223 460 [29, 17, 11, 20, 16, 15, 21, 4, 14, 17, 1, 3, 18, 17, 18, 11, 9, 19, 12, 3, 12, 16, 13, 17, 6, 10, 7, 3, 18, 4, 9, 18, 1, 13, 5, 1, 2, 15, 15]
40 6 1 31.80479 232 [14, 15, 3, 5, 4, 10, 8, 5, 5, 12, 4, 10, 1, 1, 7, 2, 2, 1, 5, 15, 3, 2, 3, 4, 2, 3, 6, 5, 1, 7, 10, 6, 11, 1, 3, 7, 6, 6, 17]
````

### TOOL CALL Bash  2026-12-28T12:07:20

````
command:
cd /WORK/PC-9011453; cat > out/src/cluster_greedy.py <<'E'
"""Greedy growth of one long cluster. usage: cluster_greedy.py GMAX GROWTH SECONDS SEED
Each step tries up to 40 gaps in [1, min(GMAX, 6*GROWTH^j)] and keeps the smallest mean of 1/|a|."""
import sys, time
import numpy as np
from scipy.special import ellipk
gmax, gr, secs, seed = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed)
M = 60000; r = 1 / 3; g0 = np.sqrt(9 / 8)
w = np.pi * (np.arange(M) + .5) / M
a, c, s, D, t0, out = np.ones(M, complex), np.full(M, r, complex), 1, 0, time.time(), []
a *= g0; c *= g0
k = 1
while time.time() - t0 < secs and D < M / 8:
    top = int(min(gmax, 6 * gr ** k)); s = -s
    cand = np.arange(1, top + 1) if top <= 40 else rng.choice(np.arange(1, top + 1), 40, replace=False)
    best = None
    for g in cand:
        zc = c * np.exp(1j * int(g) * w)
        v = np.mean(1 / np.abs(a + s * r * zc))
        if best is None or v < best[0]: best = (v, int(g))
    zc = c * np.exp(1j * best[1] * w); D += best[1]
    a, c = g0 * (a + s * r * zc), g0 * (zc + s * r * a); k += 1
    if k % 2 == 0:
        A, B = np.abs(a), np.abs(c)
        K = np.mean(ellipk((B / A) ** 2) / A) * 2 / np.pi
        out.append((k, D, k / -np.log(K)))
m = min(out, key=lambda t: t[2])
print(gmax, gr, "best", m[0], m[1], round(m[2], 3), "| course", [(q[0], q[1], round(q[2], 2)) for q in out[::max(1, len(out) // 7)]], flush=True)
E
export OMP_NUM_THREADS=1
printf '%s\n' "10 1.0 50 1" "40 1.0 50 1" "30 1.05 50 2" "100 1.05 50 1" "100 1.1 50 2" "400 1.05 50 1" "400 1.08 50 2" "1000 1.05 50 1" "1000 1.03 50 2" "1000 1.1 50 3" "3000 1.06 50 1" "3000 1.04 50 2" | xargs -P 12 -L 1 python3 -I out/src/cluster_greedy.py > out/runs/cluster2.log 2>&1; sort -k5 -n out/runs/cluster2.log | cut -c1-330; date -u

description:
Probe long greedy clusters for under a minute

timeout:
150000
````

### TOOL RESULT  2026-12-28T12:07:40

````
10 1.0 best 20 69 32.839 | course [(2, 3, np.float64(33.71)), (280, 1188, np.float64(nan)), (558, 2300, np.float64(nan)), (836, 3383, np.float64(nan)), (1114, 4422, np.float64(nan)), (1392, 5452, np.float64(nan)), (1670, 6479, np.float64(nan)), (1948, 7504, np.float64(nan))]
40 1.0 best 20 69 32.839 | course [(2, 3, np.float64(33.71)), (280, 1188, np.float64(nan)), (558, 2300, np.float64(nan)), (836, 3383, np.float64(nan)), (1114, 4422, np.float64(nan)), (1392, 5452, np.float64(nan)), (1670, 6479, np.float64(nan)), (1948, 7504, np.float64(nan))]
400 1.08 best 44 1735 30.958 | course [(2, 3, np.float64(33.71)), (10, 49, np.float64(32.89)), (18, 166, np.float64(32.17)), (26, 383, np.float64(31.71)), (34, 764, np.float64(31.26)), (42, 1483, np.float64(30.96)), (50, 2822, np.float64(30.97)), (58, 4979, np.float64(30.98)), (66, 6796, np.float64(31.02))]
1000 1.03 best 84 1997 31.036 | course [(2, 3, np.float64(33.71)), (20, 106, np.float64(32.45)), (38, 298, np.float64(31.92)), (56, 707, np.float64(31.36)), (74, 1408, np.float64(31.09)), (92, 2617, np.float64(31.13)), (110, 4632, np.float64(31.12))]
30 1.05 best 152 2803 -0.0 | course [(2, 3, np.float64(33.71)), (60, 987, np.float64(31.14)), (118, 2159, np.float64(34.22)), (176, 3341, np.float64(nan)), (234, 4468, np.float64(nan)), (292, 5499, np.float64(nan)), (350, 6505, np.float64(nan))]
100 1.05 best 76 3044 30.728 | course [(2, 3, np.float64(33.71)), (22, 183, np.float64(32.54)), (42, 715, np.float64(31.5)), (62, 2051, np.float64(31.07)), (82, 3519, np.float64(30.81)), (102, 4821, np.float64(31.0)), (122, 6135, np.float64(31.51)), (142, 7546, np.float64(32.65))]
1000 1.1 best 46 3381 31.389 | course [(2, 3, np.float64(33.71)), (8, 39, np.float64(33.1)), (14, 102, np.float64(32.7)), (20, 250, np.float64(32.1)), (26, 518, np.float64(31.88)), (32, 970, np.float64(31.69)), (38, 1686, np.float64(31.52)), (44, 2804, np.float64(31.39)), (50, 4824, np.float64(31.4))]
3000 1.06 best 64 3437 30.627 | course [(2, 3, np.float64(33.71)), (12, 67, np.float64(32.9)), (22, 168, np.float64(32.1)), (32, 384, np.float64(31.61)), (42, 825, np.float64(31.04)), (52, 1643, np.float64(30.79)), (62, 3027, np.float64(30.67)), (72, 5641, np.float64(30.68))]
100 1.1 best 92 4634 30.674 | course [(2, 3, np.float64(33.71)), (20, 250, np.float64(32.1)), (38, 1410, np.float64(31.55)), (56, 2315, np.float64(31.04)), (74, 3461, np.float64(30.73)), (92, 4634, np.float64(30.67)), (110, 5734, np.float64(30.87)), (128, 7132, np.float64(31.49))]
3000 1.04 best 100 6746 30.396 | course [(2, 3, np.float64(33.71)), (16, 93, np.float64(33.09)), (30, 249, np.float64(31.78)), (44, 562, np.float64(31.16)), (58, 1117, np.float64(30.75)), (72, 2086, np.float64(30.43)), (86, 3797, np.float64(30.43)), (100, 6746, np.float64(30.4))]
1000 1.05 best 88 7690 30.652 | course [(2, 3, np.float64(33.71)), (14, 78, np.float64(32.82)), (26, 255, np.float64(32.32)), (38, 573, np.float64(31.65)), (50, 1138, np.float64(31.25)), (62, 2071, np.float64(31.03)), (74, 3886, np.float64(30.83)), (86, 6910, np.float64(30.68))]
400 1.05 best 88 7702 30.672 | course [(2, 3, np.float64(33.71)), (14, 78, np.float64(32.82)), (26, 255, np.float64(32.32)), (38, 573, np.float64(31.65)), (50, 1138, np.float64(31.25)), (62, 2071, np.float64(31.03)), (74, 3886, np.float64(30.83)), (86, 6910, np.float64(30.68))]
Mon Dec 28 12:07:40 UTC 2026
````

### TOOL CALL Bash  2026-12-28T12:07:51

````
command:
cd /WORK/PC-9011453; mv out/src/cluster_*.py scripts/; mv out/runs/cluster*.log runs/
cat >> notes.md <<'E'
- 12:08 UTC cluster probe: K_B route gives numerically 33.71 -> 33.10 (k=6), 32.70 (k=8), about 31.2 (k=32), about 30.4 (k=100, greedy, saturates). Dropped, not in deliverables (scripts/cluster_*.py, runs/cluster*.log).
- Next: write proof.md, README, summary.json, repeat prior search.
E
T=/TOOLS
(python3 -I $T/list_issues.py PC-9011453 | cut -c1-200 | head -5) & 
(python3 -I $T/list_issues.py PC-9011453 --comments 11453 2>&1 | cut -c1-400 | tail -8 > runs/c.txt) &
(timeout 100 python3 -I $T/list_citing.py 0809.4050 --grep scatter,transmission,SU,layered,interface,conductance 2>&1 | cut -c1-200 | tail -15 > runs/cit.txt) &
(timeout 100 python3 -I $T/list_citing.py 2104.11196 --grep scatter,transmission,lacunary,sparse,layered 2>&1 | cut -c1-200 | tail -10 > runs/cit2.txt) &
(for i in 0809.4050 2104.11196 1306.2871 math-ph/0210054 1603.02304; do python3 -I $T/read_paper.py $i | head -4 | cut -c1-200; done > runs/tit.txt) &
wait; for f in c cit cit2 tit; do echo "== $f"; cat runs/$f.txt; done
python3 -I $T/read_paper.py 0809.4050 --lines 560-602 | cut -c1-300; python3 -I $T/read_paper.py 2104.11196 --lines 138-160 | cut -c1-300

description:
Repeat the issue and citation searches and re-open the cited theorems

timeout:
180000
````

### TOOL CALL WebSearch  2026-12-28T12:07:52

````
query:
lower bound mean transmission number of interfaces logarithm of length one-dimensional harmonic chain aperiodic superlattice thermal conductance theorem 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T12:07:53

````
query:
SU(1,1) product transfer matrices long gap mean of 1/|a|^2 lower bound Schur function Poisson density vanishing Fourier coefficients layered media transmission doctoral thesis

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T12:07:53

````
query:
"harmonic" thermal insulator "log-transmission" bound impedance changes "log(9/8)" github.io OR zenodo phonon switch cost

mode:
standard
````

### TOOL RESULT  2026-12-28T12:08:05

````
0 issue(s) name PC-9011453
[1]   Done                    ( python3 -I $T/list_issues.py PC-9011453 | cut -c1-200 | head -5 )
[5]+  Done                    ( for i in 0809.4050 2104.11196 1306.2871 math-ph/0210054 1603.02304;
do
    python3 -I $T/read_paper.py $i | head -4 | cut -c1-200;
done > runs/tit.txt )
[2]   Done                    ( python3 -I $T/list_issues.py PC-9011453 --comments 11453 2>&1 | cut -c1-400 | tail -8 > runs/c.txt )
[3]-  Done                    ( timeout 100 python3 -I $T/list_citing.py 0809.4050 --grep scatter,transmission,SU,layered,interface,conductance 2>&1 | cut -c1-200 | tail -15 > runs/cit.txt )
[4]+  Done                    ( timeout 100 python3 -I $T/list_citing.py 2104.11196 --grep scatter,transmission,lacunary,sparse,layered 2>&1 | cut -c1-200 | tail -10 > runs/cit2.txt )
== c
0 issue(s) name PC-9011453
== cit
== public issues that name 0809.4050: 0
== papers that cite 0809.4050: 40, 4 with scatter/transmission/su/layered/interface/conductance
  2019-03-12  The prime geodesic theorem for PSL2(ℤ[i]) and spectral exponential sums  1903.05111
  2019-03-12  Second moment of the prime geodesic theorem for $PSL_{2}(\mathbb{Z}[i])$ and bounds on a spectral exponential sum  
  2011-10-01  L1-approximation to Laplace transforms of signed measures  10.1016/j.jat.2011.05.009
  2010-08-29  Gaussian subordination for the Beurling-Selberg extremal problem  1008.4969
== cit2
== public issues that name 2104.11196: 0
== papers that cite 2104.11196: 7, 2 with scatter/transmission/lacunary/sparse/layered
  2027  Weak L2 bound of the lacunary Carleson operator for the nonlinear Fourier transform  10.1016/j.jmaa.2026.131276
  2022-10-01  Weak $L^2$ bound of the lacunary Carleson operator for the non-linear Fourier transform  2210.00309
== tit
cache file: /PAPERS/0809.4050.txt (2795 lines)
# Some extremal functions in Fourier analysis, II

arXiv:0809.4050 (fetched 2026-12-28)
cache file: /PAPERS/2104.11196.txt (850 lines)
# Entropy function and orthogonal polynomials

arXiv:2104.11196 (fetched 2026-12-28)
cache file: /PAPERS/1306.2871.txt (1178 lines)
# Hardy space on the polydisk and scattering in layered media

arXiv:1306.2871 (fetched 2026-12-28)
cache file: /PAPERS/math_ph_0210054.txt (1494 lines)
# Sparse Potentials With Fractional Hausdorff Dimension

arXiv:math-ph/0210054 (fetched 2026-12-28)
cache file: /PAPERS/1603.02304.txt (907 lines)
# Fourier expansion of disk automorphisms via scattering in layered media

arXiv:1603.02304 (fetched 2026-12-28)
  560: polynomials. This is accomplished by applying the Poisson summation formula to the functions that occur
  561: in the inequality ( 1.6 ), and then integrating the parameter $\lambda$ with respect to a measure $\mu$.
  562: We give a general account of this method in section 6.
  563: For example, if $\mu$ is the Haar measure defined by ( 1.37 ), we obtain extremal trigonometric polynomials that
  564: majorize the periodic function $x\mapsto\log\bigl|1-e(x)\bigr|$. Here is the precise result.
  565: 
  566: ###### Theorem 1.5 .
  567: 
  568: Let $N$ be a nonnegative integer. Then there exists a real valued trigonometric
  569: polynomial
  570: 
  571: $u_{N}(x)=\sum_{n=-N}^{N}\widehat{u}_{N}(n)e(nx),$
  572: 
  573: (1.46)
  574: 
  575: such that
  576: 
  577: $\log\bigl|1-e(x)\bigr|\leq u_{N}(x)$
  578: 
  579: (1.47)
  580: 
  581: at each point $x$ in $\mathbb{R}/\mathbb{Z}$,
  582: 
  583: $\frac{\log 2}{N+1}=\int_{\mathbb{R}/\mathbb{Z}}u_{N}(x)\ \text{\rm d}x,$
  584: 
  585: (1.48)
  586: 
  587: and
  588: 
  589: $-\frac{1}{2|n|}\leq\widehat{u}_{N}(n)\leq 0$
  590: 
  591: (1.49)
  592: 
  593: for each integer $n$ with $1\leq|n|\leq N$. If $\widetilde{u}(x)$ is a real trigonometric polynomial of degree at
  594: most $N$ such that
  595: 
  596: $\log\bigl|1-e(x)\bigr|\leq\widetilde{u}(x)$
  597: 
  598: at each point $x$ in $\mathbb{R}/\mathbb{Z}$, then
  599: 
  600: $\frac{\log 2}
[... 1501 more characters cut ...]
````

### TOOL RESULT  2026-12-28T12:08:10

````
Web search results for query: ""harmonic" thermal insulator "log-transmission" bound impedance changes "log(9/8)" github.io OR zenodo phonon switch cost"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2006.00932.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2006.00932"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2606.11072"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/1505.05566"},{"title":"2020 11 Kern","url":"https://millergroup.yale.edu/sites/default/files/files/2020_11-Kern.pdf"},{"title":"Multi-layer phononic crystal thermal insulators","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9291297"},{"title":"Impedance Matching of Atomic Thermal Interfaces Using Primitive Block Decomposition","url":"https://arxiv.org/pdf/1505.05564"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10146290"},{"title":"Storage apparatus having a recording medium with a thermal insulation barrier","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7663840"},{"title":"Storage device having multiple tracks formed between under layer trenches","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8018681"}]

The search didn't turn up the specific source you described. I found no document on a "harmonic" thermal insulator with a log-transmission bound involving log(9/8), and no github.io or Zenodo pages on phonon switch cost.

What came back is related background on phonon transmission limits:

- **Transmission bounds:** One arXiv paper (2006.00932) notes that per-channel transmission is bounded by unity, yet typical systems fall far below that. It also derives tighter bounds on the number of nonzero transmission eigenvalues for junctions, using a 1D harmonic-oscillator chain as an example. The transmission through each channel has been known to be bounded above by unity, yet actual transmissions in typical systems often fall far below these limits.
- **Impedance matching:** Other arXiv papers (1505.05566 and 1505.05564) tie maximal interfacial phonon transmission to matching acoustic impedance, with the arithmetic mean of masses and harmonic mean of spring constants as the matching condition. Those papers may be the closest match to "impedance" in your query.
- **Recent insulator work:** A June 2026 arXiv preprint (2606.11072) describes a high-throughput search for crystalline thermal insulators, but it doesn't mention a log-transmission bound.

Nothing I found matches the log(9/8) bound or the switch-cost framing. Searching for the exact phrase with the author or paper title, or searching Zenodo directly, may be more productive.


````

### TOOL RESULT  2026-12-28T12:08:11

````
Web search results for query: "lower bound mean transmission number of interfaces logarithm of length one-dimensional harmonic chain aperiodic superlattice thermal conductance theorem 2026"

Links: [{"title":"Export citation","url":"https://journals.aps.org/pre/abstract/10.1103/6z35-4kph"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2405.18647"},{"title":"skip to main content","url":"https://par.nsf.gov/biblio/10654220"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2405.18647"},{"title":"skip to main content","url":"https://par.nsf.gov/biblio/10526039"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2405.18647"},{"title":"skip to main content","url":"https://par.nsf.gov/biblio/10632649"},{"title":"Prominent phonon transmission across aperiodic superlattice through coherent mode-conversion","url":"https://arxiv.org/pdf/2405.18647"},{"title":"Prominent phonon transmission across aperiodic superlattice through coherent mode-conversion","url":"https://arxiv.org/html/2405.18647v1"},{"title":"Role of interface mixing on coherent heat conduction in periodic and aperiodic superlattices","url":"https://arxiv.org/pdf/2501.17346"}]

I ran one search, and it did not find a paper stating a lower bound on the mean transmission number of interfaces that scales with the logarithm of length for a 1D harmonic chain or aperiodic superlattice. The closest matches were these:

- **Harmonic chain, thermal conductance (PRE, 2026):** A paper by Herrera-González studies a central harmonic chain coupled to two harmonic leads using nonequilibrium Green's functions. For a homogeneous central chain, it derives an integral expression for the thermal conductance G, which explicitly reveals its size-independent behavior in the thermodynamic limit. That is a conductance-scaling result, not a logarithmic lower bound on interface transmission. The listing gives a publication date of October 2026, which I could not independently confirm.

- **Aperiodic superlattices (Maranets and Wang, arXiv 2405.18647):** This work argues that coherent modes propagating in the aperiodic superlattice can convert, through interference, into coherent modes defined by an approximate dispersion relation, which leads to high transmission across structures with hundreds of interfaces. It is a simulation-based study, not a theorem with a length-dependent bound.

- **Interface mixing (arXiv 2501.17346):** This paper examines how interface mixing in periodic and aperiodic superlattices changes transmission and coherent heat conduction. It does not appear to contain the bound you describe.

If you're looking for the specific theorem, I'd suggest searching for "Anderson localization harmonic chain transmission" or "Thouless formula disordered harmonic chain," or checking arXiv directly with the exact title words. I can run another search with those terms if you'd like.


````

### TOOL RESULT  2026-12-28T12:08:11

````
Web search results for query: "SU(1,1) product transfer matrices long gap mean of 1/|a|^2 lower bound Schur function Poisson density vanishing Fourier coefficients layered media transmission doctoral thesis"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/physics/0104050"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1205.1318"},{"title":"Rigorous bounds on Transmission, Reflection, and Bogoliubov coefficients","url":"https://arxiv.org/pdf/0907.0045"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/physics/0104050"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1205.1318.pdf"},{"title":"A geometrical setting for the classification of multilayers","url":"https://ar5iv.labs.arxiv.org/html/physics/0202053"},{"title":"Simple trace criterion for classification of multilayers","url":"https://arxiv.org/pdf/quant-ph/0108028"},{"title":"A geometrical setting for the classification of multilayers","url":"https://arxiv.org/pdf/physics/0202053"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0411081"},{"title":"The transfer matrix: a geometrical perspective","url":"https://ar5iv.arxiv.org/html/1205.1318"}]

The search didn't find the specific thesis you're describing. None of the results mention long-gap means, the 1/|a|² bound, Schur functions, Poisson densities, or Fourier coefficients. What came back is general background on SU(1,1) transfer matrices for layered media.

- **Group structure:** One paper shows that the matrix representing any lossless multilayer belongs to the group SU(1,1), and that the condition det M = +1 is equivalent to |R|² + |T|² = 1.
- **Factorization:** The same line of work uses the Iwasawa decomposition to write any multilayer's transfer matrix as the product of three matrices of simple interpretation.
- **Geometric view:** A transfer matrix can be read as a bilinear (or Möbius) transformation on the unit disc, which is the setting for the transfer-function papers.
- **Closest thesis match:** A thesis titled "Rigorous bounds on Transmission, Reflection, and Bogoliubov coefficients" notes that it is in fact an element of the group SU(1,1), and that the path-ordered exponentials it studies are effectively transfer matrices built out of an infinite number of infinitesimally small steps. It is the most likely place to find the long-product and bound material you mention, but I haven't confirmed that from the search results.

For the specific long-gap and Schur-function results, try searching the thesis title directly, or searching for "Schur function Poisson random matrix products" in math-ph or random-matrix literature.


````

## ASSISTANT  2026-12-28T12:08:27

No public answer or earlier proof turned up. I'll check the one thesis-type hit (rigorous transmission bounds), then write the proof and deliverables.

### TOOL CALL Bash  2026-12-28T12:09:25

````
command:
cd /WORK/PC-9011453
python3 -I /TOOLS/read_paper.py 0907.0045 | cut -c1-160 | head -12
python3 -I /TOOLS/read_paper.py 0907.0045 --grep sech | cut -c1-200 | head -8
python3 -I /TOOLS/read_paper.py 0907.0045 --grep logarithm | cut -c1-200 | head -5
cat > out/proof.md <<'E'
# The logarithmic transmission bound on material changes is not approached

## 1. Statement

Let $\rho>0$, $\rho\ne1$. Choose an infinite sequence $a_i\in\{1,\rho\}$. As in the question,

$$M_a=\begin{pmatrix}\cos\theta&a^{-1}\sin\theta\\-a\sin\theta&\cos\theta\end{pmatrix},\quad P_N=M_{a_N}\cdots M_{a_1},\quad T_N=\frac{4}{2+\|P_N\|_F^2},\quad G_N=\frac12\int_0^\pi T_N(\theta)\cos(\theta/2)\,d\theta,$$

and $J_N$ is the number of unequal adjacent pairs in $1,a_1,\dots,a_N,1$. The question is the case $\rho=2$. Logarithms are natural. Put

$$\Gamma=\log\frac{(1+\rho)^2}{4\rho}>0,\qquad \Lambda=\max(\rho,1/\rho)>1,\qquad \ell=\log\Lambda>0 .$$

For $\rho=2$ these are $\Gamma=\log(9/8)$ and $\ell=\log2$.

**Theorem 1.** If $\sup_{N\ge1}NG_N<\infty$, then
$$\limsup_{N\to\infty}\frac{J_N}{\log N}\ \ge\ \frac1\Gamma+\frac1\ell .$$

For $\rho=2$ the right side is $1/\log(9/8)+1/\log2$, which lies in $(9.932882,\,9.932883)$, while $1/\log(9/8)$ lies in $(8.490187,\,8.490188)$. The bound does not depend on the value of $\sup_N NG_N$. So the infimum in the question is larger than $1/\log(9/8)$ by at least $1/\log 2>1.442695$, and **the answer to the question is no**.

The proof uses one finite estimate, which may be of independent use.

**Theorem 2.** Take a finite sample with $J\ge2$ changes at positions $0\le x_1<\dots<x_J$ (the position is the number of cells already passed). Let $1\le j_1<J$, $j_2=J-j_1$, $L=x_{j_1+1}-x_{j_1}$ and
$$m=\Gamma j_1+2\log2\,\frac{x_{j_1}-x_1}{L}.$$
Then the mean of $T$ over $\theta\in(0,\pi)$ satisfies
$$\frac1\pi\int_0^\pi T\,d\theta\ \ge\ \frac{1}{2(m+1)}\min\bigl(e^{-m-1},\Lambda^{-j_2}\bigr).$$

**What is known and what is new.** The bounds $G_N\ge(\pi/4)e^{-\Gamma J_N}$ and $1/\Gamma\le\inf$ are from the proposal of this problem (issue #11453). The proposal also has a lower gap for each fixed bound on $NG_N$ that tends to zero as that bound grows. The density in Lemma 3 is the standard Schur function formula for a density on the circle (for example arXiv:2104.11196, section 2). The estimate in Lemma 4 at $|w|=1$ is equivalent in strength to the extremal majorant of $\log|1-e(x)|$ of Carneiro and Vaaler (arXiv:0809.4050, Theorem 1.5). A short direct proof is given here, so nothing is taken on trust. New are the use of these tools at a long run, Theorem 2, and Theorem 1.

## 2. Wave coordinates

$E$ is the mean over $|z|=1$ with respect to normalized arc length. Put $z=e^{-2i\theta}$. When $\theta$ runs through $(0,\pi)$, $z$ runs once around the circle, so $E$ is also the mean over $\theta\in(0,\pi)$.

Let $S_a=\begin{pmatrix}1&1\\ia&-ia\end{pmatrix}$. A direct multiplication gives $M_aS_a=S_a\,\mathrm{diag}(e^{i\theta},e^{-i\theta})=e^{i\theta}S_a\,D(1)$ with $D(g)=\mathrm{diag}(1,z^g)$. The change from material $a$ to $a'$ is $S_{a'}^{-1}S_a=\frac12\begin{pmatrix}1+q&1-q\\1-q&1+q\end{pmatrix}$ with $q=a/a'$. Its determinant is $q$. Divided by $\sqrt q$ it is

$$B=g_0\begin{pmatrix}1&\sigma r\\\sigma r&1\end{pmatrix},\qquad r=\frac{|\rho-1|}{\rho+1}\in(0,1),\quad g_0=(1-r^2)^{-1/2},\quad \sigma=\pm1,$$

and $\sigma$ alternates from one change to the next, because $q$ alternates between $1/\rho$ and $\rho$. We have

$$g_0^2=\frac{(1+\rho)^2}{4\rho}=e^{\Gamma},\qquad \|B\|^2=g_0^2(1+r)^2=\frac{1+r}{1-r}=\Lambda. \tag{1}$$

The sample $1,a_1,\dots,a_N,1$ starts and ends in material 1, so the number of changes is even and the product of the factors $q$ is 1. Hence $S_1^{-1}P_NS_1$ equals a phase times the product $F$ of the matrices $B$ and $D(g)$ in order. The matrix $S_1/\sqrt2$ is unitary, so $\|P_N\|_F=\|F\|_F$. The matrices $B$ and $D(g)$ belong to $U(1,1)$, the group of $X$ with $X^*\mathrm{diag}(1,-1)X=\mathrm{diag}(1,-1)$. This group is closed under products and adjoints. Its elements $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ satisfy

$$|a|^2-|c|^2=1,\quad |a|^2-|b|^2=1,\quad |d|=|a| . \tag{2}$$

So $\|F\|_F^2=4|a|^2-2$ and $T_N=1/|a|^2$. Cells before the first change and after the last one multiply $a$ by a number of modulus one and do not matter.

For any finite product of matrices $B$ (alternating signs) and $D(g)$, $g\ge1$, starting and ending with a $B$, define $T=1/|a|^2$ with $a$ the upper left entry. For an odd number of changes this is only notation.

**Lemma 1.** Let $a,c$ be the first column of a product with $n\ge1$ changes at positions $y_1<\dots<y_n$, and $a,b$ its first row. All three are polynomials in $z$. Moreover $a(0)=g_0^n$, $\deg a\le y_n-y_1$, $a$ has no zero in $|z|\le1$, and $|c/a|<1$ and $|b/a|<1$ in $|z|\le1$. Hence $E\log T=-\Gamma n$.

*Proof.* Column: for $n=1$, $(a,c)=g_0(1,\sigma r)$. Adding a run of $g\ge1$ cells and a change gives $a'=g_0(a+\sigma rz^gc)$ and $c'=g_0(\sigma ra+z^gc)$. By induction, with $f=c/a$ and $|f|<1$ on the closed disk, $a'=g_0a(1+\sigma rz^gf)$ has no zero there, and $c'/a'=(\sigma r+z^gf)/(1+\sigma rz^gf)$ has modulus below 1, because the map $u\mapsto(\sigma r+u)/(1+\sigma ru)$ sends the open unit disk into itself. The value at 0 and the degree bound (for both $a$ and $c$) follow from the same recursion. Row: build the product from the left instead. The row $(a,b)$ becomes $g_0(a+\sigma rz^gb,\ \sigma ra+z^gb)$, which is the same recursion. Finally $\log|a|^2$ is harmonic in a neighbourhood of the closed disk, so $E\log|a|^2=\log|a(0)|^2=n\log g_0^2=\Gamma n$. $\square$

**Lemma 2.** $G_N\ge\frac\pi4\,E\,T_N\ge\frac\pi4e^{-\Gamma J_N}$.

*Proof.* The polynomial $a$ has real coefficients, so $T_N$ takes equal values at $z$ and $\bar z$, that is, at $\theta$ and $\pi-\theta$. Averaging the integral over this reflection gives $G_N=\frac14\int_0^\pi T_N\,(\cos(\theta/2)+\sin(\theta/2))\,d\theta$. For $\theta/2\in[0,\pi/2]$ the bracket is at least 1, since its square is $1+\sin\theta$. This is the first inequality. The second is Jensen's inequality with $E\log T_N=-\Gamma J_N$ (for $J_N=0$ we have $T_N=1$). $\square$

## 3. Cutting at a run

Use the notation of Theorem 2. Let $U$ be the product of the first $j_1$ changes and the runs between them, and $V$ the product of the last $j_2$ changes and the runs between them. Then $F=V\,D(L)\,U$. Let $(a,c)$ be the first column of $U$, $(\alpha,\beta)$ the first row of $V$, $T_U=1/|a|^2$, $T_V=1/|\alpha|^2$ and $h=z^L\dfrac{\beta}{\alpha}\dfrac ca$.

**Lemma 3.** On $|z|=1$ put $W=\dfrac{1-|h|^2}{|1+h|^2}$. Then

1. $T=\dfrac{W}{1/T_U+(1-T_V)/T_V}\ \ge\ \tfrac12W\min(T_U,T_V)$.
2. $W>0$, $E\,W=1$, and $E(Wz^k)=0$ for $1\le|k|\le L-1$.
3. $T_V\ge\Lambda^{-j_2}$ at every point of the circle.

*Proof.* The upper left entry of $F$ is $\alpha a+\beta z^Lc=\alpha a(1+h)$, so $T=T_UT_V/|1+h|^2$. By (2), $|c/a|^2=1-T_U$ and $|\beta/\alpha|^2=1-T_V$. Hence
$$1-|h|^2=1-(1-T_U)(1-T_V)=T_V+(1-T_V)T_U .$$
Dividing $T_UT_V$ by this gives the equality in item 1. The denominator is at most $1/T_U+1/T_V\le2/\min(T_U,T_V)$.

By Lemma 1, $h$ is analytic in a neighbourhood of the closed disk, $|h|<1$ on the closed disk, and $h$ has a zero of order at least $L$ at 0. So $H=(1-h)/(1+h)$ is analytic there and $H=1+O(z^L)$ at 0. On the circle $W=\mathrm{Re}\,H$. The Fourier coefficients of $\mathrm{Re}\,H$ are the real part of the Taylor coefficient at 0, and half of the Taylor coefficients (or their conjugates) at the other orders. This proves item 2.

Item 3: $|\alpha|\le\|V\|\le\Lambda^{j_2/2}$, because every $D(g)$ is unitary on the circle and every change has norm $\Lambda^{1/2}$ by (1). $\square$

By item 2, $d\nu=W\,dE$ is a probability measure on the circle. Write $E_\nu$ for its mean.

## 4. A logarithm under a measure without low modes

**Lemma 4.** Let $L\ge1$ and let $\nu$ be a probability measure on the circle with a bounded density and $E_\nu z^k=0$ for $1\le|k|\le L-1$. Then for $|w|<1$
$$E_\nu\log|1-wz|^2\ \le\ \frac2L\log(1+|w|^L)\ \le\ \frac{2\log2}{L}.$$

*Proof.* Let $0<s<1$ and $P_s(\zeta)=\dfrac{1-s^2}{|1-s\zeta|^2}=1+2\,\mathrm{Re}\sum_{k\ge1}s^k\zeta^k$ for $|\zeta|=1$. Put $\kappa_s=\dfrac{s^L}{(1+s^L)^2}$ and
$$m_s(\zeta)=P_s(\zeta)\bigl(1-\kappa_s|1+\zeta^L|^2\bigr)\le P_s(\zeta).$$

*$m_s$ is a trigonometric polynomial of degree at most $L-1$.* On the circle $\zeta|1-s\zeta|^2=(1-s\zeta)(\zeta-s)$ and $|1+\zeta^L|^2=2+\zeta^L+\zeta^{-L}$. So
$$\zeta^{L-1}m_s(\zeta)=(1-s^2)\,\frac{Q(\zeta)}{(1-s\zeta)(\zeta-s)},\qquad Q(\zeta)=\zeta^L-\kappa_s(1+\zeta^L)^2 .$$
$Q$ is a polynomial of degree $2L$. At $\zeta=s$ and at $\zeta=1/s$ we have $(1+\zeta^L)^2/\zeta^L=2+s^L+s^{-L}=1/\kappa_s$, so $Q=0$. These are the two distinct simple zeros of the denominator. The quotient is a polynomial of degree $2L-2$, which is the assertion.

*Its mean is $1-2s^L/(1+s^L)$.* The mean of a trigonometric polynomial of degree at most $L-1$ equals its average over the $L$ points with $\zeta^L=-1$. At these points $m_s=P_s$. The average of $\zeta^k$ over them is $0$ if $L\nmid k$ and $(-1)^n$ if $k=nL$. So the average of $P_s$ is $1+2\sum_{n\ge1}(-1)^ns^{nL}=1-2s^L/(1+s^L)$.

*Conclusion.* The case $w=0$ is trivial. Otherwise write $w=|w|e^{i\varphi}$ and $\zeta=e^{i\varphi}z$. Integrating the series term by term (it converges uniformly, since $|w|<1$) gives
$$-\log|1-wz|^2=2\,\mathrm{Re}\sum_{k\ge1}\frac{w^kz^k}{k}=\int_0^1\bigl(P_{t|w|}(\zeta)-1\bigr)\frac{dt}{t}.$$
The integrand is bounded by $2\sum_{k\ge1}|w|^k$, so $E_\nu$ and the integral may be exchanged. The rotation by $\varphi$ keeps the vanishing modes, so $E_\nu m_s(\zeta)$ is the mean of $m_s$. With $s=t|w|$,
$$E_\nu\log|1-wz|^2\le\int_0^1\frac{2(t|w|)^L}{1+(t|w|)^L}\frac{dt}{t}=\frac2L\log(1+|w|^L).\qquad\square$$

**Lemma 5.** With $m$ as in Theorem 2 and $\nu$ as in section 3, $E_\nu\log T_U\ge-m$.

*Proof.* By Lemma 1, $a=g_0^{j_1}\prod_i(1-w_iz)$ with at most $x_{j_1}-x_1$ factors and $0<|w_i|<1$. The density $W$ is continuous on the circle, hence bounded. Lemma 4 for each factor gives $E_\nu\log|a|^2\le\Gamma j_1+(x_{j_1}-x_1)\,2\log2/L=m$. $\square$

*Proof of Theorem 2.* Let $X=-\log T_U$. By (2) $X\ge0$, and $E_\nu X\le m$. Markov's inequality gives $\nu(X>m+1)\le m/(m+1)$, so $\nu(T_U\ge e^{-m-1})\ge1/(m+1)$. By Lemma 3,
$$E\,T\ge\tfrac12E_\nu\min(T_U,T_V)\ge\tfrac12E_\nu\min(T_U,\Lambda^{-j_2})\ge\frac{1}{2(m+1)}\min(e^{-m-1},\Lambda^{-j_2}).\qquad\square$$

Edge cases. If $j_1=1$, then $a$ is constant and $m=\Gamma$. If $L=1$, item 2 of Lemma 3 says only $E\,W=1$, and $m_s$ in Lemma 4 is the constant $(1-s)/(1+s)$, the minimum of $P_s$. If $j_2=1$, $V$ is a single change. The first change may be at position 0.

## 5. Proof of Theorem 1

Let $NG_N\le C$ for all $N\ge1$. By Lemma 2, $e^{-\Gamma J_N}\le 4C/(\pi N)$, so $J_N\to\infty$ and the sequence $1,a_1,a_2,\dots$ has infinitely many changes. Let $0\le x_1<x_2<\dots$ be their positions, where the change between $a_i$ and $a_{i+1}$ has position $i$ and $a_0=1$. Put
$$\lambda=\liminf_{j\to\infty}\frac{\log x_j}{j},\qquad R=\limsup_{j\to\infty}\frac{\log x_j}{j}.$$

The sample of length $N$ contains exactly the changes with positions at most $N-1$, and one more at position $N$ if $a_N=\rho$.

**(a) $R\le\Gamma$.** For $N=x_{j+1}$ the sample has $j$ changes of the sequence and at most one more. So $J_N\le j+1$ and $\log x_{j+1}\le\Gamma(j+1)+\log(4C/\pi)$ by Lemma 2.

**(b) $\limsup J_N/\log N\ge1/\lambda$**, read as $+\infty$ if $\lambda=0$. For $N=x_j+1$ we have $J_N\ge j$, so $J_N/\log N\ge j/\log(x_j+1)$. Take the limsup over $j$.

**(c) Claim: $\lambda\le\kappa\Gamma$ with $\kappa=\ell/(\ell+\Gamma)\in(0,1)$.** Since $1/(\kappa\Gamma)=1/\Gamma+1/\ell$, the claim and (b) prove the theorem. Note that
$$(1-\kappa)\ell=\frac{\Gamma\ell}{\ell+\Gamma}=\kappa\Gamma. \tag{3}$$

Suppose $\lambda>\kappa\Gamma$. Then $0<\lambda\le R\le\Gamma$ and $\kappa R/\lambda<R/\Gamma\le1$. Put $\sigma_0=\max(\kappa,\kappa R/\lambda)<1$ and take any $s\in(\sigma_0,1)$.

*There is a long run in the window.* There are $\eta>0$ and $J_0$ such that for every $J\ge J_0$ some integer $i\in[\kappa J,sJ]$ has $x_{i+1}-x_i>\eta x_i$. To see this, choose $\varepsilon>0$ and $\eta>0$ so small that
$$\kappa(R+\varepsilon)+(s-\kappa)\log(1+\eta)<s(\lambda-\varepsilon), \tag{4}$$
which is possible because $\kappa R<s\lambda$. Let $p=\lceil\kappa J\rceil$ and $u=\lfloor sJ\rfloor$, with $J$ so large that $2\le p\le u$ and $\lambda-\varepsilon\le(\log x_j)/j\le R+\varepsilon$ for all $j\ge p$. If all $i\in[p,u]$ had $x_{i+1}\le(1+\eta)x_i$, then
$$(\lambda-\varepsilon)sJ\le(\lambda-\varepsilon)(u+1)\le\log x_{u+1}\le\log x_p+(u-p+1)\log(1+\eta)\le(R+\varepsilon)(\kappa J+1)+((s-\kappa)J+1)\log(1+\eta).$$
(We take $\varepsilon<\lambda$.) Dividing by $J$ and letting $J\to\infty$ contradicts (4). So this fails for all large $J$.

*Use Theorem 2 there.* Let $J\ge J_0$ and take $i$ as above. Consider the sample of length $N=x_{J+1}$. It contains the changes $1,\dots,J$ and possibly one terminal change at position $N>x_J$. Its number of changes $J'$ is $J$ or $J+1$. Since $i\le sJ<J$, we can apply Theorem 2 with $j_1=i$. Then $L=x_{i+1}-x_i>\eta x_i$ and $j_2=J'-i\le J+1-\kappa J$. So
$$m\le\Gamma i+\frac{2\log2}{\eta}\le\Gamma sJ+\frac{2\log2}{\eta},\qquad j_2\ell\le(1-\kappa)\ell J+\ell=\kappa\Gamma J+\ell\le\Gamma sJ+\ell ,$$
by (3) and $\kappa<s$. With $c=1+\ell+2\log2/\eta$, which does not depend on $J$, Theorem 2 and Lemma 2 give
$$\frac{C}{x_{J+1}}\ge G_N\ge\frac\pi4\cdot\frac{1}{2(\Gamma sJ+c)}\,e^{-\Gamma sJ-c}.$$
Therefore $\log x_{J+1}\le\Gamma sJ+O(\log J)$ and $R\le\Gamma s$.

*Contradiction.* Let $s$ decrease to $\sigma_0$. Then $R\le\Gamma\max(\kappa,\kappa R/\lambda)$. If the maximum is $\kappa$, then $R\le\kappa\Gamma<\lambda\le R$, which is impossible. If it is $\kappa R/\lambda$, then $\lambda\le\kappa\Gamma$, because $R>0$, against the assumption. This proves the claim and Theorem 1. $\square$

The constant $C$ entered only through additive terms in $\log x_{J+1}$, so it does not appear in the result.

## 6. What stays open

- The exact infimum for $\rho=2$. It is at least $9.932882$ by Theorem 1. The proposal gives an upper bound $33.712597\ldots$ by a construction. That construction was read here but not checked again, and Theorem 1 does not use it.
- Item 3 of Lemma 3 is the lossy step. It charges the full norm $\Lambda^{1/2}$ to every change after the long run. A better estimate of $T_V$ under $\nu$ would raise the constant.
- Theorem 1 is about the limsup. It makes no new statement about the liminf.
E
grep -n ";" out/proof.md out/verify.py out/src/*.py | grep -v "^out/[a-z/_]*py:[0-9]*: *[A-Za-z]* *= " | head

description:
Check one related thesis and write the full proof
````

### TOOL RESULT  2026-12-28T12:09:26

````
cache file: /PAPERS/0907.0045.txt (9417 lines)
# Rigorous bounds on Transmission, Reflection, and Bogoliubov coefficients

arXiv:0907.0045 (fetched 2026-12-28)

## Abstract

This thesis describes the development of some basic mathematical tools of wide relevance to mathematical physics. Transmission and reflection coefficients are a

1) Bounding the Bogoliubov coefficients;

2) Bounding the greybody factors for Schwarzschild black holes;
   95: By taking specific cases of these bounds and related results it is possible to reproduce many analytically known results, such as those for the delta-function potential, double-delta-function p
 1123: In this chapter we shall collect a number of known analytic results in a form amenable to comparison with the general results presented in subsequent chapters. We shall review and briefly descr
 1709: ### 3.6 Sech 2 potential
 1711: For a sech 2 potential of the form
 1713: $V(x)=V_{e}\;\mathrm{sech}^{2}(x/L)\,,$
 1724: the bound $T\geq\mathrm{sech}^{2}\bigg(\int_{-\infty}^{+\infty}\vartheta\,{\mathrm{d}}x\bigg)$, and the separate bound $T\geq(4k_{+\infty}k_{-\infty})/(k_{+\infty}+k_{-\infty})^{2}$. (Though pr
 1732: $\mathrm{tanh}^{2}\,x>{x^{2}\over 1+x^{2}}>\mathrm{sech}^{2}\,(1/x)\,.$
 1740: $\displaystyle\mathrm{sech}^{2}[\hbar/(\pi\sqrt{2mE}L)]\,,$
 6496: However, in terms of statistical mechanics, the entropy should be the logarithm of the number of independent states of the black hole. Understanding how to count these states would constitute a
````

### TOOL CALL Bash  2026-12-28T12:09:57

````
command:
cd /WORK/PC-9011453
cat > out/src/lemma_test.py <<'E'
"""Floating point attack on Lemmas 4 and 5 with the actual densities W of random words."""
import numpy as np
rng = np.random.default_rng(11)
M = 1 << 18
z = np.exp(2j * np.pi * (np.arange(M) + .5) / M)
w4, w5, n, skipped = -np.inf, -np.inf, 0, 0
for t in range(250):
    rho = [2, 2, 3, 1.5, 10][t % 5]
    r, g2 = (rho - 1) / (rho + 1), (1 + rho) ** 2 / 4 / rho
    def grow(gaps, s):
        a, c = np.ones(M, complex), np.full(M, s * r, complex)
        for g in gaps:
            s = -s; c = c * z ** int(g)
            a, c = a + s * r * c, c + s * r * a
        return a, c
    top = int(rng.choice([2, 4, 9]))
    u, v = (rng.integers(1, top, rng.integers(0, 7)) for _ in range(2))
    L = int(rng.choice([1, 2, 5, 12, 40]))
    a, c = grow(u, 1); al, be = grow(v[::-1], (-1) ** (len(u) + 1 + len(v)))
    h = z ** L * be * c / al / a
    W = (1 - abs(h) ** 2) / abs(1 + h) ** 2
    if abs(W.mean() - 1) > 1e-9:            # peak too sharp for the grid
        skipped += 1; continue
    n += 1
    m = np.log(g2) * (len(u) + 1) + 2 * np.log(2) * sum(u) / L
    w5 = max(w5, np.mean(W * np.log(g2 ** (len(u) + 1) * abs(a) ** 2)) - m)
    for q in (.3, .9, .99, .999):
        x = q * np.exp(2j * np.pi * rng.random())
        w4 = max(w4, np.mean(W * np.log(abs(1 - x * z) ** 2)) - 2 / L * np.log1p(q ** L))
# equality case: uniform measure on z^L = -1, real w
eq = max(abs(np.mean(np.log(abs(1 - q * np.exp(1j * np.pi * (2 * np.arange(L) + 1) / L)) ** 2)) - 2 / L * np.log1p(q ** L)) for L in (1, 2, 7, 30) for q in (.2, .9, .999))
print("words", n, "skipped for resolution", skipped)
print("largest (left - right) in Lemma 4:", w4, " Lemma 5:", w5, " (must be <= 0)")
print("equality case of Lemma 4, largest error", eq)
E
python3 -I out/src/lemma_test.py | tee out/runs/lemma_test.log
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -1 check_output.txt)
cat > out/README.md <<'E'
# Material changes in a growing harmonic insulator: the logarithmic bound is not approached

**Question.** Is the infimum of limsup J_N/log N, over all infinite designs with N G_N bounded, equal to 1/log(9/8)?

**Answer: no.** Every design with sup N G_N finite satisfies

limsup J_N/log N >= 1/log(9/8) + 1/log 2, a number in (9.932882, 9.932883).

The proposed value 1/log(9/8) lies in (8.490187, 8.490188). The gap 1/log 2 > 1.442695 does not depend on the bound on N G_N.
The question names exactly this (a positive gap independent of that finite bound) as the way to settle the negative side.

## Claims

1. Main theorem (proof.md, Theorem 1 with ratio 2). `verify.py` checks only the constants. The limit argument is a written proof.
2. Split identity. At any run, T = W / (1/T_U + (1-T_V)/T_V), where U and V are the parts before and after the run (proof.md, Lemma 3). Checked exactly at rational phases against the transfer matrices of the question.
3. The weight W is a probability density on the circle with no Fourier modes 1 to L-1, where L is the length of the run (Lemma 3). Checked exactly on 120 words.
4. For such a density the mean of log|1-wz|^2 is at most (2/L) log(1+|w|^L) (Lemma 4). The polynomial identity behind it is checked exactly for 130 parameter pairs. The integration step is in proof.md.
5. Finite estimate. For J changes cut after the first j1, the phase mean of T is at least min(e^(-m-1), 2^(-(J-j1))) / (2(m+1)), with m = j1 log(9/8) + 2 log 2 (x_j1 - x_1)/L (Theorem 2). Proved for all words. Checked with exact means at 728 cuts of 125 words, for five impedance ratios.
6. The same theorem for any two materials with impedance ratio rho: limsup >= 1/log((1+rho)^2/(4 rho)) + 1/|log rho|. `verify.py` checks only the constants. The proof is the same.

## Idea

If changes accumulate almost as slowly as 1/log(9/8) allows, then after about 85.5 percent of the changes there is a run that is long
compared with everything before it. Interference across this run gives a weight W that the earlier part cannot distinguish from the
uniform one. Under W the earlier part costs only its logarithmic mean, and the later changes cost at most a factor 2 each. This keeps the
transmission too high for the required 1/N law.

## Reproduce

`python3 -I verify.py` (about one second, needs mpmath). The saved output is `check_output.txt`.
Two floating point tests that are not part of the proof are in `src/`, with their output in `runs/`.
`src/independent_test.py` uses only the definitions in the question, on 1853 prefixes. The conductance was never below 6.8 times the bound.

## Closest earlier result and what is new

The closest earlier result is the analysis that comes with the problem itself (issue #11453,
https://github.com/DelicateNorman/phonon-switch-cost, proof.md, sections 2, 5 and 8). It proves the lower value 1/log(9/8), and for each fixed
bound C on N G_N a gap that vanishes as C grows. It states the uniform gap as open. New here is a gap that does not depend on C.
The density formula (Bessonov and Denisov, arXiv:2104.11196, section 2) and an extremal majorant equivalent to claim 4 at |w| = 1 (Carneiro and
Vaaler, arXiv:0809.4050, Theorem 1.5) are known tools. Their use on this question, claim 5 and the theorem are new as far as the search showed.

## What stays open

The exact infimum. It is at least 9.932882. The problem's own analysis gives the upper bound 33.712597..., which was read but not rechecked here.
Nothing new is said about the liminf.
E
python3 -I /TOOLS/read_paper.py 2104.11196 --lines 1-30 | cut -c1-250; grep -n -i "bessonov\|denisov" /PAPERS/2104.11196.txt | head -5; sed -n 400,436p dl/prop/proof.md

description:
Attack the lemmas numerically, save checker output, write the README

timeout:
300000
````

### TOOL RESULT  2026-12-28T12:10:03

````
words 235 skipped for resolution 15
largest (left - right) in Lemma 4: 1.2767564175306028e-15  Lemma 5: 2.220446049250313e-16  (must be <= 0)
equality case of Lemma 4, largest error 5.412337245047638e-16
exit 0
ALL CLAIMS PASS
    1: # Entropy function and orthogonal polynomials
    2: 
    3: arXiv:2104.11196 (fetched 2026-12-28)
    4: 
    5: ## Abstract
    6: 
    7: We give a simple proof of a classical theorem by A.Máté, this http URL , and this http URL on asymptotic behavior of orthogonal polynomials on the unit circle. It is based on a new real-variable approach involving an entropy estimate for the
    8: 
    9: Full text source: arxiv html
   10: 
   11: #
   12: Entropy function and orthogonal polynomials
   13: Thanks:
   14: The work is supported by the Russian Science Foundation grant 19-71-30002.
   15: 
   16: R. V. Bessonov
   17: 
   18: Address:
   19: 
   20: [email redacted]
   21: St. Petersburg State University
   22: Universitetskaya nab. 7-9, 199034 St. Petersburg, RUSSIA
   23: St. Petersburg Department of Steklov Mathematical Institute
   24: Russian Academy of Sciences
   25: Fontanka 27, 191023 St.Petersburg, RUSSIA
   26: 
   27: ###### Abstract.
   28: 
   29: We give a simple proof of a classical theorem by A. Máté, P. Nevai, and V. Totik on asymptotic behavior of orthogonal polynomials on the unit circle. It is based on a new real-variable approach involving an entropy estimate for the ort
   30: 
16:R. V. Bessonov
20:[email redacted]
65:It worth be mentioned that even in the situation where $\mu$ has the form $\mu=w\,dm$ with a positive continuous weight $w$ on $\mathbb{T}$, we may have $\limsup|\varphi_{n}(\xi_{0})|=+\infty$ at some points $\xi_{0}\in\mathbb{T}$ (in particular, one cannot omit Cesàro averaging in ( 1 ) in general). This result was proved by M. Ambroladze [ 1 ] using ideas of E. Rahmanov’s work [ 21 ] , see also A. Aptekarev, S. Denisov, D. Tulyakov [ 2 ] for recent advances in estimating $\max_{\xi\in\mathbb{T}}|\varphi_{n}(\xi)|$ as $n\to+\infty$.
650:A. Aptekarev, S. Denisov, and D. Tulyakov.
659:R. Bessonov.
# 8. Constants and open step

By quadrant symmetry and the positive binomial series,
$$
 \Lambda=\frac1{\sqrt2}\sum_{j=0}^{\infty}
 \left(\frac{\binom{2j}{j}}{4^j}\right)^2(3/4)^j.
$$
One central binomial factor comes from the expansion of $(1-\tfrac34\sin^2 u)^{-1/2}$, the other from the mean of $\sin^{2j} u$. Ratios of successive terms are below $3/4$. Thus the omitted tail after index 400 is bounded by three times the last retained term. With real balls this gives
$$
 \begin{aligned}
 0.9707731117460&<\Lambda<0.9707731117461,\\
 33.71259722&< b_*^{-1}<33.71259723,\\
 8.49018701&<\Gamma^{-1}<8.49018702,\\
 0.00109692&<d_*<0.00109693 .
 \end{aligned}
$$
The script **constants.py** checks the angular factor independently against the complete elliptic integral evaluation $1/(\sqrt2\,\mathrm{AGM}(1,1/2))$.

## What remains

The lower estimate combines values of the analytic reciprocal at many distances from one point of the unit circle. It retains all earlier scales, but loses a factor depending on the allowed heat leak $C$. The construction contracts an angular average of inverse stretch. It does not show that suppressing the arithmetic transmission requires as many jumps as suppressing that auxiliary average.

Resolving (2) calls for either an obstruction uniform across all finite budgets or new infinite designs whose costs approach the single-length log bound. The finite examples show why simply adding every possible interface is not a substitute for this control.

\newpage

# 9. References and scope

1. I. F. Herrera-González and J. A. Méndez-Bermúdez, [Non-standard anomalous heat conduction in harmonic chains with correlated isotopic disorder](https://arxiv.org/abs/1911.00591v1), in particular Section III for the classical frequency integral and transfer matrices. See also [correlated mass and spring disorder](https://arxiv.org/abs/2210.12561v2) and Herrera-Gonzá
[... 1662 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:10:30

````
command:
cd /WORK/PC-9011453
sed -i 's/(Bessonov and Denisov, arXiv:2104.11196, section 2)/(for example R. V. Bessonov, arXiv:2104.11196, section 2)/' out/README.md
sed -i 's/(for example arXiv:2104.11196, section 2)/(for example R. V. Bessonov, arXiv:2104.11196, section 2)/' out/proof.md
sed -i 's/^- Entropy function and orthogonal polynomials,/- R. V. Bessonov, Entropy function and orthogonal polynomials,/' out/sources.md
sed -i 's/It proves the lower value 1\/log(9\/8), and/It proves the lower value 1\/log(9\/8) and/' out/README.md
cat >> out/sources.md <<'E'
- Rigorous bounds on Transmission, Reflection, and Bogoliubov coefficients (a doctoral thesis), https://arxiv.org/abs/0907.0045. Abstract and a word search. Pointwise bounds on transmission. Nothing on the number of interfaces against length. Not used.
- Final web searches on 2026-12-28 (transmission against interfaces, SU(1,1) products with long gaps, personal pages and Zenodo). Search results only, nothing on the question.
E
N=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/log.md <<E
- $N. Entry covers the whole second session, which started at 11:58 UTC. Derived every step of the argument again by hand. Replaced the cited majorant by a short direct proof (Lemma 4). Extended the theorem to every impedance ratio.
- $N. Wrote the exact checker. Its first run failed at claim 1, because the printed interval for the balance point 0.8547556... was wrong. The interval was corrected. The theorem was not affected. An ad hoc padding factor in claim 5 was replaced by outward rounding.
- $N. Independent transfer matrix test on 1853 prefixes and a numerical attack on Lemmas 4 and 5 with 235 densities (15 more skipped, peaks too sharp for the grid). No violation beyond rounding (1.3e-15).
- $N. Side probe, not used. Replacing single changes by scaled clusters in the known construction lowers the upper value numerically from 33.71 to about 30.4 (longest clusters, about 100 changes) and then levels off. This was not proved and is not claimed.
- $N. Repeated the search for earlier answers (public issue search, citing papers, thesis, personal pages, web). None found.
E
cat > out/summary.json <<'E'
{
 [setup field],
 "claim": "full solution",
 "title": "No. Every qualifying design has limsup J_N/log N >= 1/log(9/8) + 1/log 2 > 9.93",
 "open_part": "The question whether the infimum of limsup J_N/log N equals 1/log(9/8). The answer is no, by a positive gap that does not depend on the bound on N G_N, which is the form of strict inequality the statement asks for.",
 "builds_on": "The problem proposal itself, issue #11453 (the bound 1/log(9/8) and the setting). No other submission exists.",
 "result": "The answer is no. For every infinite sequence with $\\sup_N N G_N$ finite, $\\limsup J_N/\\log N$ is at least $1/\\log(9/8)+1/\\log 2$, which lies in (9.932882, 9.932883). The proposed value $1/\\log(9/8)$ lies in (8.490187, 8.490188). The gap $1/\\log 2$ is larger than 1.442695 and does not depend on the bound on $N G_N$. The proof cuts the sample at a run that is long compared with everything before it. Interference across this run gives a probability weight without low Fourier modes, under which the earlier part costs only its logarithmic mean. This yields an explicit lower bound for the phase mean of the transmission of every finite sample. The same proof gives $1/\\log((1+\\rho)^2/(4\\rho))+1/|\\log\\rho|$ for any impedance ratio $\\rho$ other than 1.",
 "checker_note": "verify.py checks the split identity, the vanishing modes, the kernel identity and the finite transmission bound in exact rational arithmetic with outward rounded logarithms, and encloses the constants. The limit argument of the main theorem is a written proof in proof.md and is not tested by the program.",
 "sources": [
  "X. Zhang and Z. Cui, analysis accompanying issue #11453, https://github.com/DelicateNorman/phonon-switch-cost (commit a1c9960, proof.md), setting, bounds 8.490187 and 33.712597, statement of the open step",
  "E. Carneiro and J. D. Vaaler, Some extremal functions in Fourier analysis II, https://arxiv.org/abs/0809.4050, Theorem 1.5, known majorant equivalent to Lemma 4 at |w| = 1",
  "R. V. Bessonov, Entropy function and orthogonal polynomials, https://arxiv.org/abs/2104.11196, section 2, known density formula for Schur functions",
  "A. Zlatos, Sparse potentials with fractional Hausdorff dimension, https://arxiv.org/abs/math-ph/0210054, part of section 2, compared, typical growth for sparse barriers",
  "Hardy space on the polydisk and scattering in layered media, https://arxiv.org/abs/1306.2871, Theorem 3.1, compared, bound in the opposite direction"
 ],
 "software": "Python 3.12.9, mpmath 1.4.1, numpy 2.3.4 (numpy only in the two extra tests in src)",
 "notes": [
  "Method: split at a long run, tilted density without low modes, Poisson kernel minorant of degree L-1, growth argument for the positions of the changes.",
  "Hypothesis: sup N G_N is finite. Nothing else is assumed about the design.",
  "Open: the exact infimum. It is at least 9.932882. The upper bound 33.712597 from the proposal was read but not rechecked.",
  "No new statement about the liminf.",
  "Closest earlier result: the analysis in issue #11453, with a gap that vanishes as the bound on N G_N grows. New here: a gap independent of that bound, the finite transmission bound, and general impedance ratios.",
  "Known tools: the Schur function density formula and the Carneiro-Vaaler majorant. A direct proof of the needed estimate is included."
 ],
 [setup field]
}
E
cat >> notes.md <<'E'
## Self-review checklist
- Direction of bounds: only stored decimals are printed enclosures (outward) and tested via inside(). Claim 5 right side rounded up, exact E T rounded down. No padding left.
- Printed numbers: README/proof/summary.json digits = those tested in claim 1 (1/log2>1.442695, intervals). 50-digit recompute ok.
- PASS meaning: claims 1, 6 say "constants only", claim 4 says integration in proof.
- Ends of ranges: L=1, j1=1, j2=1, x_1=0, w->1 (.999), rho<1 and rho=10 tested. lambda=0 handled in (b). Finitely many changes excluded.
- Model: T_N compared exactly with transfer matrices of the statement, terminal contact included. G_N vs phase mean in Lemma 2.
- Claim type: question is yes/no and success criterion met -> full solution. Exact inf open, said so.
- Closest result: proposal #11453, named in README and summary.json.
E
cp out/check_output.txt runs/prev_check.txt; (cd out && python3 -I verify.py > check_output.txt; echo exit $?; cmp check_output.txt ../runs/prev_check.txt && echo same)
python3 -I - <<'E'
import json,re,glob
d=json.load(open('out/summary.json')); print(len(d['title']), d['setup field'], '\\,' in d['result'], '\\\\' in d['result'])
for f in glob.glob('out/*.md')+['out/summary.json','out/check_output.txt']:
    t=open(f).read()
    print(f, 'semicolons', t.count(';'), [w for w in ('notes_plan.md','brief','notes_literature.md','list_issues.py','notes_review.md','[setup file]') if w in t])
E
python3 -I /TOOLS/list_issues.py PC-9011453 | head -3; python3 -I /TOOLS/list_issues.py PC-9011453 --comments 11453 | cut -c1-200 | tail -4; find out -type f | xargs ls -la; date -u

description:
Finish the deliverables, rerun the checker, repeat the issue search

timeout:
200000
````

### TOOL RESULT  2026-12-28T12:10:32

````
exit 0
same
79 [setup value] False False
out/log.md semicolons 0 []
out/sources.md semicolons 0 []
out/proof.md semicolons 0 []
out/README.md semicolons 0 []
out/summary.json semicolons 0 []
out/check_output.txt semicolons 0 []
0 issue(s) name PC-9011453
0 issue(s) name PC-9011453
-rw-rw-r-- 1 user user  3511 Dec 28 12:10 out/README.md
-rw-rw-r-- 1 user user  1496 Dec 28 12:10 out/check_output.txt
-rw-rw-r-- 1 user user  2328 Dec 28 12:10 out/log.md
-rw-rw-r-- 1 user user 14404 Dec 28 12:10 out/proof.md
-rw-rw-r-- 1 user user  3400 Dec 28 12:10 out/summary.json
-rw-rw-r-- 1 user user    60 Dec 28 12:03 out/runs/independent_test.log
-rw-rw-r-- 1 user user   204 Dec 28 12:10 out/runs/lemma_test.log
-rw-rw-r-- 1 user user  2420 Dec 28 12:10 out/sources.md
-rw-rw-r-- 1 user user  1634 Dec 28 12:03 out/src/independent_test.py
-rw-rw-r-- 1 user user  1731 Dec 28 12:09 out/src/lemma_test.py
-rw-rw-r-- 1 user user 13582 Dec 28 12:03 out/verify.py
Mon Dec 28 12:10:32 UTC 2026
````

## ASSISTANT  2026-12-28T12:10:36

The `--comments` call printed only the issue count, so I need to confirm it really reads the proposal thread before I rely on it.

### TOOL CALL Bash  2026-12-28T12:10:37

````
command:
cd /WORK/PC-9011453; T=/TOOLS/list_issues.py; grep -n "comments\|argv\|argparse\|add_arg" $T | head -20; python3 -I $T --comments 11453 2>&1 | cut -c1-250 | tail -12; echo "rc $?"

description:
Check how the comment option works and read the thread
````

### TOOL RESULT  2026-12-28T12:10:38

````
4:       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
14:def comments(n):
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
29:    if a[0] == "--comments":
30:        return comments(int(a[1].lstrip("#")))
52:    main(sys.argv[1:])
Schuture, 2026-12-28T07:42:37Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, i

1 comment(s) on #11453
rc 0
````

## ASSISTANT  2026-12-28T12:10:41

The option has to be used on its own, so my earlier calls hadn't read the thread. Read properly, it has only the automatic intake message, with no target change and no competing answer.

The answer to the question is **no**: every qualifying design has limsup J_N/log N ≥ 1/log(9/8) + 1/log 2 > 9.9328. The gap above the proposed 8.4902 does not depend on the bound on N·G_N.

- **Checks:** the exact checks in `out/verify.py` pass for all six claims. The final limit argument is a written proof in `out/proof.md`, which the program does not test.
- **Still open:** the exact value of the infimum. The upper bound of 33.71 comes from the proposal, and I read it but did not recheck it.

Done.

## USER  2026-12-28T12:25:52

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T12:25:55

````
command:
cd /WORK/PC-9011453; date -u; ls -la . out | head -50; wc notes_review.md; head -c 15000 notes_review.md

description:
Read the review and list the folder
````

### TOOL RESULT  2026-12-28T12:25:56

````
Mon Dec 28 12:25:56 UTC 2026
.:
total 140
drwxrwxr-x    7 user user  4096 Dec 28 12:25 .
drwxrwxr-x 1120 user user 36864 Dec 28 12:24 ..
-rw-rw-r--    1 user user  5000 Dec 28 11:50 notes_statement.md
-rw-rw-r--    1 user user  3394 Dec 28 11:53 code_search.md
drwxrwxr-x    4 user user  4096 Dec 28 11:56 dl
drwxrwxr-x    2 user user  4096 Dec 28 11:39 input
-rw-rw-r--    1 user user  2489 Dec 28 12:10 notes.md
drwxrwxr-x    4 user user  4096 Dec 28 12:10 out
-rw-rw-r--    1 user user  3505 Dec 28 11:50 notes_plan.md
-rw-rw-r--    1 user user  5703 Dec 28 11:58 notes_literature.md
-rw-rw-r--    1 user user  8650 Dec 28 12:25 notes_review.md
drwxrwxr-x    3 user user  4096 Dec 28 12:10 runs
drwxrwxr-x    2 user user  4096 Dec 28 12:07 scripts

out:
total 68
drwxrwxr-x 4 user user  4096 Dec 28 12:10 .
drwxrwxr-x 7 user user  4096 Dec 28 12:25 ..
-rw-rw-r-- 1 user user  3511 Dec 28 12:10 README.md
-rw-rw-r-- 1 user user  1496 Dec 28 12:10 check_output.txt
-rw-rw-r-- 1 user user  2328 Dec 28 12:10 log.md
-rw-rw-r-- 1 user user 14404 Dec 28 12:10 proof.md
-rw-rw-r-- 1 user user  3400 Dec 28 12:10 summary.json
drwxrwxr-x 2 user user  4096 Dec 28 12:09 runs
-rw-rw-r-- 1 user user  2420 Dec 28 12:10 sources.md
drwxrwxr-x 2 user user  4096 Dec 28 12:09 src
-rw-rw-r-- 1 user user 13582 Dec 28 12:03 verify.py
  82 1461 8650 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, analysis with proposal #11453 (github.com/DelicateNorman/phonon-switch-cost, commit a1c9960, proof.md sections 2 and 8): 8.490187 <= inf <= 33.712597, a liminf gap that vanishes as C grows, uniform gap named as the open step
[setup line removed]

## Does it settle the whole question?

Question, part by part (input/problem.json, section Statement):

1. Model: a_i in {1,2}, M_a, P_N = M_{a_N}...M_{a_1}, T_N = 4/(2+||P_N||_F^2), G_N = (1/2) int_0^pi T_N cos(theta/2) dtheta,
   J_N = unequal adjacent pairs in 1,a_1..a_N,1, natural logs. Submission: same objects, word for word (proof.md section 1). Not narrowed.
   It adds a general ratio rho, with rho = 2 the question.
2. Class: all sequences with sup_{N>=1} N G_N finite, bound may depend on the sequence, one sequence for all lengths.
   Submission: hypothesis of Theorem 1 is exactly sup N G_N < infinity. No extra hypothesis. Settled.
3. "Is inf limsup J_N/log N = 1/log(9/8)?" Settled: NO. Theorem 1 gives limsup >= 1/log(9/8) + 1/log 2 for every qualifying sequence,
   so inf >= 9.932882 > 8.490188. The statement's own test for the negative side ("prove a positive gap independent of that finite bound")
   is met: the gap 1/log 2 does not depend on C.
4. Not asked, and left open by the submission (said so): the exact infimum, the proposal's upper bound 33.7126 (not rechecked), the liminf.

No "for all" was turned into "for large", the norm is Frobenius as stated, limsup as stated. "full solution" is the right type for the yes/no question.

## What I checked and how

Proof (submission/proof.md, read line by line, each step redone by hand):
- Section 2: M_a S_a = S_a diag(e^{i t}, e^{-i t}), change matrix (1/2)[[1+q,1-q],[1-q,1+q]], g0^2 = 9/8, r = 1/3, ||B||^2 = 2, S_1/sqrt2 unitary,
  ||F||_F^2 = 4|
[... 6688 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:26:41

````
command:
cd /WORK/PC-9011453; echo "- 12:26 UTC: revising after notes_review.md (8 minor items). Plan: real integral test in claim 4, explicit designs for claims 1 and 6, longer words claim 5, grid-free lemma_test, authors, wording." >> notes.md
P=/TOOLS/read_paper.py
for i in 0809.4053 1902.10504 2606.06661 1306.2871 1112.5478 1507.02041 0907.0045 1911.00591 2601.09683 1509.03923 1603.02304; do echo "== $i"; python3 -I $P $i >/dev/null 2>&1; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://export.arxiv.org/api/query?id_list=$i" | grep -o "<name>[^<]*\|<title>[^<]*" | tail -n +2 | sed 's/<[a-z]*>//' | tr '\n' '|'; echo; sleep 1; done
cat > /tmp/t_$$.py <<'E'
from fractions import Fraction as Fr
from mpmath import mp, mpf, log, floor
import time
mp.dps=30
def run(rho,p,q,J):
    lam=max(rho,1/rho); G=log(mpf((1+rho)**2/(4*rho)*1).real) if 0 else log(mpf(((1+rho)**2/(4*rho)).numerator)/((1+rho)**2/(4*rho)).denominator)
    l=log(mpf(lam.numerator)/lam.denominator); k=l/(l+G)
    t=time.time(); x=[1]
    while len(x)<J+1: x.append(-(-x[-1]*p//q))
    out=[]
    for JJ in (J//4*2//2*1, J//2, J):
        JJ-=JJ%2
        best=None
        c=int(k*JJ)
        for i in range(max(1,c-40),min(JJ,c+40)):
            m=G*i+2*log(2)*mpf(x[i-1]-x[0])/(x[i]-x[i-1])
            v=log(mpf(x[JJ]))-log(2*(m+1))+min(-m-1,-l*(JJ-i))
            best=v if best is None else max(best,v)
        out.append((JJ,round(float(best/log(10)),1)))
    print(rho,p,q,'coef',float(1/log(mpf(p)/q)),'const',float(1/G+1/l),out,round(time.time()-t,2))
run(Fr(2),10,9,16000); run(Fr(2),9,8,4000); run(Fr(2),19,17,6000); run(Fr(2),11,10,8000)
run(Fr(3),9,7,3000); run(Fr(3,2),26,25,40000); run(Fr(10),5,2,1000); run(Fr(1,2),10,9,16000)
E
python3 -I /tmp/t_$$.py

description:
Look up author names and test the explicit-design certificate

timeout:
120000
````

### TOOL RESULT  2026-12-28T12:27:06

````
== 0809.4053
Some extremal functions in Fourier analysis, III|Emanuel Carneiro|Jeffrey D. Vaaler|
== 1902.10504
Convergence of lacunary SU(1,1)-valued trigonometric products|Jelena Rupčić|
== 2606.06661
Convergence of sparse square-summable NLFT|Sergey A. Denisov|
== 1306.2871
Hardy space on the polydisk and scattering in layered media|Peter C. Gibson|
== 1112.5478
On the growth of the polynomial entropy integrals for the measures in the Szego class|S. Denisov|S. Kupin|
== 1507.02041
Quantum Intermittency for Sparse CMV Matrices with an Application to Quantum Walks on the Half-Line|David Damanik|Jon Erickson|Jake Fillman|Gerhardt Hinkle|Alan Vu|
== 0907.0045
Rigorous bounds on Transmission, Reflection, and Bogoliubov coefficients|Petarpa Boonserm|
== 1911.00591
Non-standard anomalous heat conduction in harmonic chains with correlated isotopic disorder|I. F. Herrera-Gonzalez|J. A. Mendez-Bermudez|
== 2601.09683
Controlling thermal conductivity in harmonic chains with correlated mass and bond disorder: Analytical approach|I. F. Herrera-González|
== 1509.03923
Wide-Stopband Aperiodic Phononic Filters|K. Rostem|D. T. Chuss|K. L. Denis|E. J. Wollack|
== 1603.02304
Fourier expansion of disk automorphisms via scattering in layered media|Peter C. Gibson|
2 10 9 coef 9.491221581029903 const 9.932882056592724 [(4000, 0.9), (8000, 8.8), (16000, 24.8)] 0.01
2 9 8 coef 8.490187015703762 const 9.932882056592724 [(1000, 1.3), (2000, 8.4), (4000, 23.0)] 0.01
2 19 17 coef 8.990733107606012 const 9.932882056592724 [(1500, 0.3), (3000, 6.9), (6000, 20.4)] 0.01
2 11 10 coef 10.492058687257071 const 9.932882056592724 [(2000, -12.1), (4000, -17.0), (8000, -26.6)] 0.01
3 9 7 coef 3.9790791433679744 const 4.386298723409045 [(750, 3.4), (1500, 10.7), (3000, 25.6)] 0.01
3/2 26 25 coef 25.49673169102836 const 26.96290172397823 [(10000, -7.3), (20000, 1.7), (40000, 20.0)] 0.02
10 5 2 coef 1.0913566679372915 const 1.3377094062766377 [(250, 15.0), (500, 33.2), (1000, 69.5)] 0.01
1/2 10 9 coef 9.491221581029903 const 9.932882056592724 [(4000, 0.9), (8000, 8.8), (16000, 24.8)] 0.01
````

## ASSISTANT  2026-12-28T12:27:18

The certificate works. For designs below the constant, Theorem 2 forces N·G_N past 10^20, and for a design above it nothing is excluded, which makes a good control. Now I'll apply all the edits.

### TOOL CALL Bash  2026-12-28T12:27:55

````
command:
cd /WORK/PC-9011453
python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep('''mpmath interval arithmetic (outward rounding). The limit argument of the main
theorem is a written proof (proof.md) and is not tested by this program.
''','''mpmath interval arithmetic (outward rounding). The limit argument of the main
theorem, for all designs at once, is a written proof (proof.md). This program
tests its constants and its conclusion on explicit designs only.
''')
rep('''# ---------- polynomials in z''','''def ivq(q):
    """enclosure of a rational number"""
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def exponents(rho):
    """enclosures of Gamma, l = |log rho| and kappa"""
    G = iv.log(ivq((1 + rho) ** 2 / (4 * rho)))
    l = iv.log(ivq(max(rho, 1 / rho)))
    return G, l, l / (l + G)


def positions(factor, J, burst=1):
    """Positions of J+1 changes, exact integers. Growth by the rational factor per change on average.
    With burst b, b-1 changes follow at distance 1 and then one long run makes up for them."""
    x = [1]
    f = factor ** burst
    while len(x) < J + 1:
        start = x[-1]
        x += [start + i for i in range(1, burst)]
        x.append(max(x[-1] + 1, -(-start * f.numerator // f.denominator)))
    return x[:J + 1]


def log10_NG(x, rho, J):
    """Certified lower bound for log10(N G_N) at N = x_(J+1), J even, from Theorem 2 and Lemma 2.
    Every cut is allowed, so it is enough to look at cuts near kappa J."""
    G, l, k = exponents(rho)
    logN, c, best = iv.log(iv.mpf(x[J])), int(k.mid * J), None
    for i in range(max(1, c - 30), min(J, c + 31)):
        m = G * i + 2 * iv.log(iv.mpf(2)) * ivq(Fr(x[i - 1] - x[0], x[i] - x[i - 1]))
        base = logN + iv.log(iv.pi / 4) - iv.log(2 * (m + 1))
        v = min(lo(base - m - 1), lo(base - l * (J - i)))
        best = v if best is None else max(best, v)
    return best / mp.log(10), J / logN


def designs(cases):
    """each case (rho, factor, burst, J): J/log N is below the constant and N G_N is above 10^6"""
    ok, vals = True, []
    for rho, f, b, J in cases:
        G, l, _ = exponents(rho)
        v, coef = log10_NG(positions(f, J, b), rho, J)
        ok &= hi(coef) < lo(1 / G + 1 / l) and v > mpf('6.001')
        vals.append(float(v))
    return ok, vals


# ---------- polynomials in z''')
rep('''    return report(1, ok and bad, "constants only:''','''    good, vals = designs([(Fr(2), Fr(9, 8), 1, 4000), (Fr(2), Fr(19, 17), 1, 6000), (Fr(2), Fr(10, 9), 1, 16000),
                          (Fr(2), Fr(10, 9), 7, 16000), (Fr(2), Fr(19, 17), 25, 8000)])
    ok &= good
    above, _ = log10_NG(positions(Fr(11, 10), 8000), Fr(2), 8000)
    bad &= control(above < 0, "exclusion of a design with coefficient about 10.49, above the constant (the estimate gives nothing there)")
    return report(1, ok and bad, f"{len(vals)} explicit designs with J/log N below the constant have N G_N > 10^6 at an explicit N. Constants:''')
rep('''The limit argument rests on proof.md")


# ---------- claim 2''','''The limit argument for all designs rests on proof.md")


# ---------- claim 2''')
rep("int(1.7 ** k)","17 ** k // 10 ** k")
a=s.index("    # integrated form:"); b=s.index("    _, exact = minorant(Fr(1, 2), 4, kfac=2)")
s=s[:a]+'''    # The two integrals over t in (0,1) used in the proof, enclosed by step sums with a proved error.
    n_int, wrong = 0, 0
    for w in (Fr(1, 3), Fr(2, 3), Fr(19, 20)):
        for L in (1, 2, 5, 12):
            # f(t) = 2 (tw)^L / (1+(tw)^L) / t is monotone (decreasing for L = 1, increasing for L >= 2)
            f = [2 * w * (t * w) ** (L - 1) / (1 + (t * w) ** L) for t in (Fr(i, 400) for i in range(401))]
            left, right = sum(map(ivq, f[:-1])) / 400, sum(map(ivq, f[1:])) / 400
            low, high = min(lo(left), lo(right)), max(hi(left), hi(right))
            val = iv.log(1 + ivq(w ** L)) * 2 / L
            ok &= low <= hi(val) and lo(val) <= high and high - low < mpf(1) / 100
            half = val / 2
            wrong += hi(half) < low
            n_int += 1
    for w in (Fr(1, 3), Fr(2, 3)):
        for p, q in ((1, 0), (0, 1), (2, 1), (3, 5)):
            x = Fr(p * p - q * q, p * p + q * q)       # real part of zeta, |zeta| = 1
            # g(t) = (P_(tw)(zeta) - 1)/t, |g'| <= 2 w^2/(1-w)^2, midpoint error at most max|g'|/(4 n)
            tot = iv.mpf(0)
            for i in range(400):
                t = Fr(2 * i + 1, 800)
                u = t * w
                tot += ivq(((1 - u * u) / (1 - 2 * u * x + u * u) - 1) / t)
            err = ivq(2 * w * w / (1 - w) ** 2 / 1600)
            diff = tot / 400 + iv.log(ivq(1 - 2 * w * x + w * w))
            ok &= lo(diff) <= hi(err) and hi(diff) >= -hi(err) and hi(err) < mpf(1) / 100
            n_int += 1
'''+s[b:]
rep('''(the quotient is no longer a polynomial)")
''','''(the quotient is no longer a polynomial)")
    bad &= control(wrong > 0, f"closed form of the integral with half the constant (outside the enclosure in {wrong} of 12 cases)")
''')
rep('''"The integration over s rests on proof.md")''','''f"The closed forms of the two integrals lie within 0.01 of rigorous step sums in {n_int} cases. The general statement rests on proof.md")''')
rep('''for _ in range(random.randint(2, 10))] for _ in range(16)]
''','''for _ in range(random.randint(2, 10))] for _ in range(16)]
        words += [[random.choice([1, 1, 1, 2, 4]) for _ in range(random.randint(25, 45))] for _ in range(3)]
        words += [[1] * 15 + [40] + [1] * 5, [1, 1, 2, 2, 3, 4, 5, 7, 9, 12, 16, 21]]
''')
rep("ok, n, cuts, best, wrong = True, 0, 0, None, 0","ok, n, cuts, best, wrong, longest = True, 0, 0, None, 0, 0")
rep("            n += 1\n            for j1 in range(1, J):\n                deg","            n += 1\n            longest = max(longest, J)\n            for j1 in range(1, J):\n                deg")
rep('''exact mean transmission of {n} words against''','''exact mean transmission of {n} words with up to {longest} changes against''')
a=s.index("    for rho in RATIOS + [Fr(101, 100)"); b=s.index("    r = Fr(1, 3)\n    bad = control((1 + r)")
s=s[:a]+'''    for rho in RATIOS + [Fr(101, 100), Fr(1000)]:
        r = abs(refl(rho))
        ok &= (1 + r) / (1 - r) == max(rho, 1 / rho) and 1 / (1 - r * r) == (1 + rho) ** 2 / (4 * rho)
        G, l, k = exponents(rho)
        ok &= lo(G) > 0 and inside((1 - k) * l - k * G, '-1e-30', '1e-30') and inside(1 / (k * G) - 1 / G - 1 / l, '-1e-30', '1e-30')
    good, vals = designs([(Fr(3), Fr(9, 7), 1, 2000), (Fr(3, 2), Fr(26, 25), 1, 40000), (Fr(10), Fr(5, 2), 1, 500),
                          (Fr(1, 2), Fr(10, 9), 1, 16000)])
    ok &= good
'''+s[b:]
rep('''"constants only, for 7 ratios. Claims 2, 3 and 5 above were run for ratios 2, 3, 3/2, 10, 1/2. "
                  "The limit argument rests on proof.md")''','''f"constants for 7 ratios, and {len(vals)} explicit designs below the constant (ratios 3, 3/2, 10, 1/2) have "
                  "N G_N > 10^6 at an explicit N. Claims 2, 3 and 5 were run for ratios 2, 3, 3/2, 10, 1/2. "
                  "The limit argument for all designs rests on proof.md")''')
open(p,'w').write(s)
E
cat > out/src/lemma_test.py <<'E'
"""Floating point attack on Lemmas 4 and 5 with the actual densities W of random words, without a grid on the circle.

W = Re H on the circle, H = (1-h)/(1+h) analytic on the closed disk with real Taylor coefficients, H(0) = 1. Hence
    E_nu log|1-wz|^2 = -Re int_0^1 (H(tw)-1)/t dt   for |w| < 1.
The integrand is analytic in the disk. Panels that halve towards t = 1 resolve it for every word, so no word is skipped,
also for large ratios, where a grid on the circle fails on very sharp peaks. Exit status 0 only if all tests pass."""
import sys
import numpy as np
TOL = 1e-10
rng = np.random.default_rng(11)
x, wt = np.polynomial.legendre.leggauss(24)
edge = np.concatenate([1 - .5 ** np.arange(0, 48), [1.]])
T = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(edge, edge[1:])])
Q = np.concatenate([(b - a) / 2 * wt for a, b in zip(edge, edge[1:])])


def grow(gaps, s, r, z):
    a, c = np.ones_like(z), np.full_like(z, s * r)
    for g in gaps:
        s = -s
        c = c * z ** int(g)
        a, c = a + s * r * c, c + s * r * a
    return a, c


def poly(gaps, r):
    a, c, s = np.array([1.]), np.array([r]), 1
    for g in gaps:
        s = -s
        c = np.concatenate([np.zeros(int(g)), c])
        a = np.pad(a, (0, len(c) - len(a)))
        a, c = a + s * r * c, c + s * r * a
    return np.trim_zeros(a, 'b')


w4, w5, cross, n, compared = -np.inf, -np.inf, 0, 0, 0
M = 1 << 14
circle = np.exp(2j * np.pi * (np.arange(M) + .5) / M)
for t in range(250):
    rho = [2, 2, 3, 1.5, 10][t % 5]
    r, g2 = (rho - 1) / (rho + 1), (1 + rho) ** 2 / 4 / rho
    top = int(rng.choice([2, 4, 9]))
    u, v = (rng.integers(1, top, rng.integers(0, 7)) for _ in range(2))
    L = int(rng.choice([1, 2, 5, 12, 40]))

    def h(z):
        a, c = grow(u, 1, r, z)
        al, be = grow(v[::-1], (-1) ** (len(u) + 1 + len(v)), r, z)
        return z ** L * be * c / al / a

    def mean_log(w):
        """E_nu log|1-wz|^2, with (H-1)/t = -2h/((1+h)t)"""
        k = h(T * w)
        return np.sum(Q * (2 * k / (1 + k) / T).real)

    A = poly(u, r)
    zeros = 1 / np.roots(A[::-1]) if len(A) > 1 else np.array([])
    assert np.all(abs(zeros) < 1)
    left = np.log(g2) * (len(u) + 1) + sum(mean_log(w) for w in zeros)
    if len(zeros):                              # without zeros both sides are equal
        w5 = max(w5, left - np.log(g2) * (len(u) + 1) - 2 * np.log(2) * sum(u) / L)
    for q in (.3, .9, .99, .999, .999999):
        w = q * np.exp(2j * np.pi * rng.random())
        w4 = max(w4, mean_log(w) - 2 / L * np.log1p(q ** L))
    k = h(circle)
    W = (1 - abs(k) ** 2) / abs(1 + k) ** 2
    if abs(W.mean() - 1) < 1e-12:               # cross-check with a grid where the grid resolves the density
        a, _ = grow(u, 1, r, circle)
        cross = max(cross, abs(np.mean(W * np.log(g2 ** (len(u) + 1) * abs(a) ** 2)) - left))
        compared += 1
    n += 1
eq = max(abs(np.mean(np.log(abs(1 - q * np.exp(1j * np.pi * (2 * np.arange(L) + 1) / L)) ** 2)) - 2 / L * np.log1p(q ** L))
         for L in (1, 2, 7, 30) for q in (.2, .9, .999))
ok = w4 <= TOL and w5 <= TOL and cross <= 1e-8 and eq <= TOL and compared > 50
print("words", n, "skipped 0")
print("largest (left - right), Lemma 4: %.2e, Lemma 5 (words with zeros): %.2e, allowed rounding %.0e" % (w4, w5, TOL))
print("cross-check with a grid on %d words, largest difference %.1e" % (compared, cross))
print("equality case of Lemma 4, largest error %.1e" % eq)
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
E
export OMP_NUM_THREADS=1
(cd out && { time python3 -I verify.py > ../runs/v2.txt 2>&1; echo "rc $?"; } 2>&1 | grep "real\|rc") & (time python3 -I out/src/lemma_test.py > runs/l2.txt 2>&1) 2>&1 | grep real & 
python3 -I -c "
from mpmath import iv
iv.dps=40
print('big int outward:', iv.mpf(10**80+1).delta, iv.mpf(10**80+1).a <= 10**80+1 <= iv.mpf(10**80+1).b)" &
wait; tail -25 runs/v2.txt; cat runs/l2.txt

description:
Apply the checker and lemma-test fixes, run both in parallel

timeout:
300000
````

### TOOL RESULT  2026-12-28T12:27:56

````
big int outward: [1361129467683753853853498429727072845824.0, 1361129467683753853853498429727072845824.0] True
real	0m0.089s
rc 1
[1]   Done                    ( cd out && { time python3 -I verify.py > ../runs/v2.txt 2>&1; echo "rc $?"; } 2>&1 | grep "real\|rc" )
[3]+  Done                    python3 -I -c "
from mpmath import iv
iv.dps=40
print('big int outward:', iv.mpf(10**80+1).delta, iv.mpf(10**80+1).a <= 10**80+1 <= iv.mpf(10**80+1).b)"
real	0m0.885s
[2]+  Done                    ( time python3 -I out/src/lemma_test.py > runs/l2.txt 2>&1 ) 2>&1 | grep real
  negative control rejected as it should be: constant above 9.932883
Traceback (most recent call last):
  File "/WORK/PC-9011453/out/verify.py", line 425, in <module>
    res = [claim1(), claim2(), claim3(), claim4(), claim5(), claim6()]
           ^^^^^^^^
  File "/WORK/PC-9011453/out/verify.py", line 221, in claim1
    good, vals = designs([(Fr(2), Fr(9, 8), 1, 4000), (Fr(2), Fr(19, 17), 1, 6000), (Fr(2), Fr(10, 9), 1, 16000),
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011453/out/verify.py", line 76, in designs
    v, coef = log10_NG(positions(f, J, b), rho, J)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011453/out/verify.py", line 62, in log10_NG
    logN, c, best = iv.log(iv.mpf(x[J])), int(k.mid * J), None
                                          ^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 53, in __int__
    return self.cast(int, libmp.to_int)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 50, in cast
    raise ValueError
ValueError
words 250 skipped 0
largest (left - right), Lemma 4: -2.67e-23, Lemma 5 (words with zeros): -3.47e-02, allowed rounding 1e-10
cross-check with a grid on 218 words, largest difference 1.1e-11
equality case of Lemma 4, largest error 5.4e-16
PASS
````

### TOOL CALL Bash  2026-12-28T12:28:05

````
command:
cd /WORK/PC-9011453
sed -i 's/int(k.mid \* J), None/int((lo(k) + hi(k)) \/ 2 * J), None/; s/return best \/ mp.log(10), J \/ logN/return lo(iv.mpf(best) \/ iv.log(iv.mpf(10))), J \/ logN/' out/verify.py
export OMP_NUM_THREADS=1
(cd out && { time python3 -I verify.py > ../runs/v2.txt 2>&1; echo "rc $?"; } 2>&1 | grep "real\|rc"); cat runs/v2.txt
sed 's/^if __name__.*/if False:/' out/verify.py > runs/vmod.py; cat > runs/probe.py <<'E'
import sys, importlib.util as u
sp=u.spec_from_file_location('v',sys.argv[1]); v=u.module_from_spec(sp); sp.loader.exec_module(v)
F=v.Fr
for c in [(F(2),F(9,8),1,4000),(F(2),F(19,17),1,6000),(F(2),F(10,9),1,16000),(F(2),F(10,9),7,16000),(F(2),F(19,17),25,8000),(F(3),F(9,7),1,2000),(F(3,2),F(26,25),1,40000),(F(10),F(5,2),1,500),(F(1,2),F(10,9),1,16000),(F(2),F(11,10),1,8000)]:
    a,b=v.log10_NG(v.positions(c[1],c[3],c[2]),c[0],c[3]); print(*map(str,c),float(a),float(v.lo(b)))
E
python3 -I runs/probe.py runs/vmod.py

description:
Fix the cast, rerun the checker, print the design values

timeout:
300000
````

### TOOL RESULT  2026-12-28T12:28:08

````
real	0m2.448s
rc 0
  negative control rejected as it should be: constant above 9.932883
  negative control rejected as it should be: exclusion of a design with coefficient about 10.49, above the constant (the estimate gives nothing there)
CLAIM 1: PASS  5 explicit designs with J/log N below the constant have N G_N > 10^6 at an explicit N. Constants: 8.490187 < 1/log(9/8) < 8.490188, new constant in (9.932882, 9.932883), gap in (1.442695, 1.442696). The limit argument for all designs rests on proof.md
  negative control rejected as it should be: T = T_U T_V without the interference factor (fails at 559 of 565 cuts)
CLAIM 2: PASS  exact on 117 samples and 565 cuts, against the transfer matrices of the statement
  negative control rejected as it should be: the mode L vanishes too (it does not in 120 of 120 words)
CLAIM 3: PASS  exact on 120 words: mean 1, modes 1..L-1 zero, polynomials zero-free on the closed disk
  negative control rejected as it should be: doubled correction factor (the quotient is no longer a polynomial)
  negative control rejected as it should be: closed form of the integral with half the constant (outside the enclosure in 12 of 12 cases)
CLAIM 4: PASS  exact polynomial division for 130 pairs (s, L): degree at most L-1 and the stated mean. The closed forms of the two integrals lie within 0.01 of rigorous step sums in 20 cases. The general statement rests on proof.md
  negative control rejected as it should be: E T > 1/2 for all words (fails at 945 of 1449 cuts)
  negative control rejected as it should be: mean of 1/|1+2z|^2 by the step-down recursion (zero inside the disk)
CLAIM 5: PASS  exact mean transmission of 150 words with up to 46 changes against the bound at 1449 cuts, smallest ratio about 5.239 (display only)
  negative control rejected as it should be: jump norm squared equal to 3 for ratio 2
CLAIM 6: PASS  constants for 7 ratios, and 4 explicit designs below the constant (ratios 3, 3/2, 10, 1/2) have N G_N > 10^6 at an explicit N. Claims 2, 3 and 5 were run for ratios 2, 3, 3/2, 10, 1/2. The limit argument for all designs rests on proof.md
ALL CLAIMS PASS
2 9/8 1 4000 22.889920255736506 8.460596110003387
2 19/17 1 6000 20.268893927700486 8.968135806496367
2 10/9 1 16000 24.65615794523451 9.481525379373439
2 10/9 7 16000 28.228426420920897 9.486392356830105
2 19/17 25 8000 32.46332949613565 8.985895031251292
3 9/7 1 2000 15.611164671388087 3.9706897066369478
3/2 26/25 1 40000 19.67208478297538 25.4533678236787
10 5/2 1 500 33.09840043937021 1.090762889232294
1/2 10/9 1 16000 24.65615794523451 9.481525379373439
2 11/10 1 8000 -26.70053696291988 10.467029193348667
````

### TOOL CALL Bash  2026-12-28T12:28:44

````
command:
cd /WORK/PC-9011453
N=$(date -u '+%Y-%m-%d %H:%M UTC')
python3 -I - "$N" <<'E'
import json,sys
now=sys.argv[1]
def edit(p,reps):
    s=open(p).read()
    for a,b in reps:
        assert s.count(a)==1,(p,a[:70],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
edit('out/proof.md',[
("Row: build the product from the left instead. The row $(a,b)$ becomes","Row: start from the last change and append the earlier runs and changes on the right, one at a time. When a run of $g\\ge1$ cells and a change are appended on the right, the first row $(a,b)$ becomes"),
("## 6. What stays open",r"""## 6. What the checker adds, and its error allowances

The program `verify.py` does not test the limit argument of section 5. Its checks use the following facts.

**Explicit designs (claims 1 and 6).** Fix integer positions $x_1<\dots<x_{J+1}$ with $x_1=1$ and $J$ even, and take $N=x_{J+1}$. The sample has exactly the $J$ changes $x_1,\dots,x_J$ and ends in material 1. Lemma 2 and Theorem 2 give, for every cut $i$ with $1\le i<J$,
$$NG_N\ \ge\ \frac{\pi N}{8(m_i+1)}\min\bigl(e^{-m_i-1},\Lambda^{-(J-i)}\bigr),\qquad m_i=\Gamma i+2\log2\,\frac{x_i-x_1}{x_{i+1}-x_i}.$$
Any choice of cuts gives a valid lower bound, so the program takes the best of about 60 cuts near $\kappa J$. The positions are exact integers and the logarithms are intervals. The designs grow by a rational factor per change on average. Some have bursts of changes at distance 1 followed by one long run. For nine designs with $J/\log N$ below the constant of Theorem 1 the program certifies $NG_N>10^6$ at this one length. This shows the mechanism on examples. It does not replace the proof for all designs.

**Integrals in Lemma 4 (claim 4).** For $0<w<1$ let $f(t)=2w^Lt^{L-1}/(1+(tw)^L)$ on $[0,1]$. For $L=1$ it is decreasing. For $L\ge2$ and $0<t\le1$,
$$\frac{f'(t)}{f(t)}=\frac{(L-1)-(tw)^L}{t\,(1+(tw)^L)}>0,$$
so it is increasing. In both cases the left and right step sums enclose $\int_0^1f\,dt$, which must equal $(2/L)\log(1+w^L)$. For the other integral let $g(t)=(P_{tw}(\zeta)-1)/t=2\,\mathrm{Re}\,\dfrac{w\zeta}{1-tw\zeta}$. Then $|g'(t)|\le K$ with $K=2w^2/(1-w)^2$. On a cell of width $1/n$ the midpoint rule is wrong by at most $2\int_0^{1/(2n)}Ku\,du=K/(4n^2)$, so by at most $K/(4n)$ in total. The program uses $n=400$, hence the allowance $K/1600$.

**Exact means (claim 5).** Let $A(z)=\sum_{k=0}^na_kz^k$ be real with $a_0=1$ and no zeros in the closed disk. Put $k_n=a_n$ and $A_{n-1}=(A-k_nA^*)/(1-k_n^2)$ with $A^*(z)=z^nA(1/z)$. The product of the inverse zeros gives $|k_n|<1$. On the circle $|A^*|=|A|$, so $A-k_nA^*$ has no zero in the closed disk by Rouché's theorem. Its coefficient of $z^n$ is $a_n-k_n=0$, and $A_{n-1}(0)=1$. The mean satisfies
$$E\,\frac1{|A|^2}=\frac{1}{1-k_n^2}\,E\,\frac{1}{|A_{n-1}|^2}.$$
Indeed, let $\phi=A^*/A$, which is analytic on the closed disk with $\phi(0)=k_n$ and $|\phi|=1$ on the circle. Then
$$\frac{1}{|A_{n-1}|^2}=\frac{(1-k_n^2)^2}{|A|^2\,|1-k_n\phi|^2},\qquad \frac{1-k_n^2}{|1-k_n\phi|^2}=1+2\,\mathrm{Re}\sum_{j\ge1}k_n^j\phi^j .$$
On the circle $\phi^j/|A|^2=\phi^{j-1}\,z^n/A^2$, because $A^*=z^n\bar A$ there. For $j\ge1$ and $n\ge1$ this is analytic with value 0 at 0, so its mean is 0. Hence $E|A_{n-1}|^{-2}=(1-k_n^2)E|A|^{-2}$. Repeating this down to degree 0 gives $E|A|^{-2}=\prod_i(1-k_i^2)^{-1}$, a rational number.

## 7. What stays open"""),
])
edit('out/README.md',[
("`verify.py` checks only the constants. The limit argument is a written proof.\n","`verify.py` encloses the constants and certifies N G_N > 10^6 at an explicit length for five explicit designs whose J/log N is below the constant. The limit argument for all designs is a written proof.\n"),
("The integration step is in proof.md.","The two integrals in the proof are compared with rigorous step sums in 20 cases. The general statement is in proof.md."),
("Checked with exact means at 728 cuts of 125 words, for five impedance ratios.","Checked with exact means at 1449 cuts of 150 words with up to 46 changes, for five impedance ratios."),
("`verify.py` checks only the constants. The proof is the same.","`verify.py` encloses the constants and certifies four explicit designs, with ratios 3, 3/2, 10 and 1/2, as in claim 1. The proof is the same."),
("(about one second, needs mpmath)","(a few seconds, needs mpmath)"),
("The conductance was never below 6.8 times the bound.","The conductance was never below 6.8 times the bound.\n`src/lemma_test.py` tests Lemmas 4 and 5 on 250 random words without a grid on the circle. A grid fails on very sharp peaks of W, which occur for large ratios."),
])
s=open('out/sources.md').read()
for a,b in [("- Some extremal functions in Fourier analysis III,","- E. Carneiro and J. D. Vaaler, Some extremal functions in Fourier analysis III,"),
 ("- Convergence of lacunary SU(1,1)-valued","- J. Rupčić, Convergence of lacunary SU(1,1)-valued"),
 ("- Convergence of sparse square-summable NLFT,","- S. A. Denisov, Convergence of sparse square-summable NLFT,"),
 ("- On the growth of the polynomial entropy,","- S. Denisov and S. Kupin, On the growth of the polynomial entropy integrals for the measures in the Szego class,"),
 ("- Hardy space on the polydisk","- P. C. Gibson, Hardy space on the polydisk"),
 ("- Quantum intermittency for sparse CMV matrices,","- D. Damanik, J. Erickson, J. Fillman, G. Hinkle and A. Vu, Quantum intermittency for sparse CMV matrices with an application to quantum walks on the half-line,"),
 ("- Rigorous bounds on Transmission, Reflection, and Bogoliubov coefficients (a doctoral thesis),","- P. Boonserm, Rigorous bounds on transmission, reflection, and Bogoliubov coefficients (doctoral thesis),"),
 ("- Proposal analysis,","- X. Zhang and Z. Cui, analysis accompanying the proposal (issue #11453),"),
 ("none found: https://arxiv.org/abs/1911.00591, https://arxiv.org/abs/2601.09683, https://arxiv.org/abs/1509.03923, https://arxiv.org/abs/1603.02304.",
  "none found: I. F. Herrera-González and J. A. Méndez-Bermúdez, https://arxiv.org/abs/1911.00591. I. F. Herrera-González, https://arxiv.org/abs/2601.09683. K. Rostem, D. T. Chuss, K. L. Denis and E. J. Wollack, https://arxiv.org/abs/1509.03923. P. C. Gibson, https://arxiv.org/abs/1603.02304.")]:
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open('out/sources.md','w').write(s)
d=json.load(open('out/summary.json'))
d['checker_note']="verify.py checks the split identity, the vanishing modes, the kernel identity and the finite transmission bound in exact rational arithmetic with outward rounded logarithms, encloses the constants, and certifies N G_N > 10^6 at an explicit length for nine explicit designs below the constant. The limit argument for all designs is a written proof in proof.md and is not tested by the program."
i=[k for k,x in enumerate(d['sources']) if x.startswith('Hardy')][0]; d['sources'][i]='P. C. Gibson, '+d['sources'][i]
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('out/log.md','a').write(f"""- {now}. Revision after an independent review, which confirmed the result and listed smaller points. All were addressed.
  - Claim 4 contained a comparison of two forms of the same expression, which could not fail. It was replaced by rigorous step sums for the two integrals of the proof, with a control that must fail.
  - Claims 1 and 6 tested constants only. They now also certify N G_N > 10^6 at an explicit length for nine explicit designs below the constant. A design above the constant serves as a control. The limit argument for all designs is still a written proof.
  - Claim 5 now includes words with up to 46 changes (before, at most 13).
  - The numerical test of Lemmas 4 and 5 used a grid on the circle and had skipped 15 words with very sharp peaks. It was rewritten without a grid. All 250 words are tested and none is skipped. The rounding allowance is now stated in its output.
  - Test words are built with integers only. Authors were added to the source list. The row case of Lemma 1 was reworded. proof.md has a new section 6 that derives the error allowances of the checker.
""")
E
export OMP_NUM_THREADS=1; T=/TOOLS/list_issues.py
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "verify rc $?") &
(python3 -I out/src/lemma_test.py > out/runs/lemma_test.log; echo "lemma rc $?") &
(python3 -I out/src/independent_test.py > out/runs/independent_test.log; echo "indep rc $?") &
(python3 -I $T PC-9011453 | head -3; python3 -I $T --comments 11453 | cut -c1-120) &
wait
tail -1 out/check_output.txt; grep -c "CLAIM .: PASS" out/check_output.txt; cat out/runs/independent_test.log; tail -1 out/runs/lemma_test.log
python3 -I - <<'E'
import json,glob
d=json.load(open('out/summary.json')); print(d['setup field'],d['claim'],len(d['title']))
for f in glob.glob('out/*.md')+['out/summary.json','out/check_output.txt']+glob.glob('out/runs/*'):
    t=open(f).read(); print(f,t.count(';'),[w for w in ('notes_plan.md','brief','notes_literature.md','list_issues.py','notes_review.md','[setup file]','notes.md') if w in t])
E
cat out/sources.md | cut -c1-170; date -u; echo "- revision done, all 8 items addressed" >> notes.md

description:
Update deliverables, run all tests and issue searches in parallel

timeout:
300000
````

### TOOL RESULT  2026-12-28T12:28:49

````
0 issue(s) name PC-9011453
lemma rc 0
Schuture, 2026-12-28T07:42:37Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal agains

1 comment(s) on #11453
verify rc 0
[1]   Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo "verify rc $?" )
[2]   Done                    ( python3 -I out/src/lemma_test.py > out/runs/lemma_test.log; echo "lemma rc $?" )
[4]+  Done                    ( python3 -I $T PC-9011453 | head -3; python3 -I $T --comments 11453 | cut -c1-120 )
indep rc 0
[3]+  Done                    ( python3 -I out/src/independent_test.py > out/runs/independent_test.log; echo "indep rc $?" )
ALL CLAIMS PASS
6
prefixes tested 1853 smallest G_N / bound 6.857576456870228
PASS
[setup value] full solution 79
out/log.md 0 []
out/sources.md 0 []
out/proof.md 0 []
out/README.md 0 []
out/summary.json 0 []
out/check_output.txt 0 []
out/runs/lemma_test.log 0 []
out/runs/independent_test.log 0 []
# Sources opened

- X. Zhang and Z. Cui, analysis accompanying the proposal (issue #11453), https://github.com/DelicateNorman/phonon-switch-cost (commit a1c9960, proof.md). Took the transm
- E. Carneiro and J. D. Vaaler, Some extremal functions in Fourier analysis II, https://arxiv.org/abs/0809.4050. Took Theorem 1.5, the degree N trigonometric majorant of 
- E. Carneiro and J. D. Vaaler, Some extremal functions in Fourier analysis III, https://arxiv.org/abs/0809.4053. Searched for the same function. It gives best L1 approxi
- A. Zlatos, Sparse potentials with fractional Hausdorff dimension, https://arxiv.org/abs/math-ph/0210054. Read part of section 2. Typical growth of solutions for sparse 
- J. Rupčić, Convergence of lacunary SU(1,1)-valued trigonometric products, https://arxiv.org/abs/1902.10504. Searched the theorem list. Convergence results for lacunar
- S. A. Denisov, Convergence of sparse square-summable NLFT, https://arxiv.org/abs/2606.06661. Searched the theorem list. Convergence for square-summable coefficients.
- R. V. Bessonov, Entropy function and orthogonal polynomials, https://arxiv.org/abs/2104.11196. Section 2. The Schur function formula for the density of a measure on the
- S. Denisov and S. Kupin, On the growth of the polynomial entropy integrals for the measures in the Szego class, https://arxiv.org/abs/1112.5478. Theorem 1.1. Not about 
- P. C. Gibson, Hardy space on the polydisk and scattering in layered media, https://arxiv.org/abs/1306.2871. Theorem 3.1, a lower bound on mean reflected energy.
- D. Damanik, J. Erickson, J. Fillman, G. Hinkle and A. Vu, Quantum intermittency for sparse CMV matrices with an application to quantum walks on the half-line, https://a
- Papers cited in the statement, searched for bounds on the number of interfaces, none found: I. F. Herrera-González and J. A. Méndez-Bermúdez, https://arxiv.org/abs/1
- P. Boonserm, Rigorous bounds on transmission, reflection, and Bogoliubov coefficients (doctoral thesis), https://arxiv.org/abs/0907.0045. Abstract and a word search. Po
- Final web searches on 2026-12-28 (transmission against interfaces, SU(1,1) products with long gaps, personal pages and Zenodo). Search results only, nothing on the ques
Mon Dec 28 12:28:49 UTC 2026
````

## ASSISTANT  2026-12-28T12:28:58

I fixed all eight points in the review. None of them affected the result: the answer is still **no**, with limsup J_N/log N ≥ 1/log(9/8) + 1/log 2 > 9.9328 for every qualifying design.

1. **Claim 4:** the test that could never fail is gone. The checker now encloses the proof's two integrals between rigorous sums, and a wrong constant must fail.
2. **Claims 1 and 6:** these no longer test only constants. The checker also certifies N·G_N > 10^6 at an explicit length for nine designs below the constant. The limit argument for all designs is still a written proof, and the files say so.
3. **Claim 5:** it now covers 150 words with up to 46 changes (before, at most 13), at 1449 cuts.
4. **Lemma test (review points 4 and 8):** I rewrote it without a grid on the circle. All 250 words are now tested, where 15 were skipped before, and the rounding allowance is printed.
5. **Smaller fixes (review points 5 to 7):** I added the missing authors, reworded the row case of Lemma 1, and now build the test words with integers only.

`out/proof.md` also has a new section 6 that derives every error allowance the checker uses.

After the changes, `verify.py` exits 0 with all six claims passing, and both extra tests pass. I updated the README, `summary.json`, `log.md`, `sources.md` and the saved outputs. The public issue search still shows no competing answer, and the proposal thread has only the automatic intake message. Both should be checked again right before posting.

Done.
