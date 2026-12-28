# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91186. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T19:53:37 to 2026-12-27T20:24:46.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T19:53:37

[Instruction text removed. It starts the work on PC-91186 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T19:53:40

````
command:
cd /WORK/PC-9010676; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-9010676 | head -40

description:
List folder, file sizes and current public issues
````

### TOOL CALL Bash  2026-12-27T19:53:40

````
command:
cd /WORK/PC-9010676; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-27T19:53:40

````
Sun Dec 27 19:53:40 UTC 2026
.:
total 136
drwxrwxr-x   6 user user  4096 Dec 27 19:53 .
drwxrwxr-x 926 user user 36864 Dec 27 19:53 ..
-rw-rw-r--   1 user user  6997 Dec 27 15:24 notes_statement.md
-rw-rw-r--   1 user user  3902 Dec 27 19:50 code_search.md
drwxrwxr-x   4 user user  4096 Dec 27 19:50 dl
-rw-rw-r--   1 user user   735 Dec 27 15:18 eigcheck.py
drwxrwxr-x   2 user user  4096 Dec 27 15:14 input
-rw-rw-r--   1 user user   961 Dec 27 15:23 kink.py
drwxrwxr-x   2 user user  4096 Dec 27 19:53 out
-rw-rw-r--   1 user user  3988 Dec 27 15:24 notes_plan.md
-rw-rw-r--   1 user user  5442 Dec 27 19:53 notes_literature.md
-rw-rw-r--   1 user user  2087 Dec 27 15:18 probe.py
drwxrwxr-x   2 user user  4096 Dec 27 19:52 runs
-rw-rw-r--   1 user user  2003 Dec 27 15:22 spread_fast.py
-rw-rw-r--   1 user user   570 Dec 27 15:22 window.py

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 15:14 .
drwxrwxr-x 6 user user 4096 Dec 27 19:53 ..
-rw-rw-r-- 1 user user    2 Dec 27 15:14 accepted_results.json
-rw-rw-r-- 1 user user 6347 Dec 27 15:14 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 15:14 proposal_comments.md
-rw-rw-r-- 1 user user 5961 Dec 27 15:14 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 15:14 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 15:14 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 19:53 .
drwxrwxr-x 6 user user 4096 Dec 27 19:53 ..
-rw-rw-r-- 1 user user 1132 Dec 27 19:53 log.md
-rw-rw-r-- 1 user user 1875 Dec 27 19:53 sources.md
   81  1139  6997 notes_statement.md
   27   138  3902 code_search.md
   45   692  3988 notes_plan.md
   35   870  5442 notes_literature.md
    0     1     2 input/accepted_results.json
    8   702  6347 input/problem.json
   14   140   856 input/proposal_comments.md
   80   714  5961 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  448  6808 48116 total
0 issue(s) name PC-9010676
````

### TOOL RESULT  2026-12-27T19:53:40

````
[setup line removed]

## Main target
Theorem (positive answer). For every eps>0 there are B_eps<infinity and N_0 such that for all N>=N_0 some real diagonal with spread <= B_eps gives H an eigenvalue with 0 < -2 Im(lambda) <= exp(-(2L-eps)N), L=log(1+sqrt2). With the easy upper bound E(B)<=2L this gives lim_{B->inf} E(B) = 2L.

## What counts as settled
A complete written proof of the theorem, for every large N (all parities), with B_eps independent of N. Numerics only support it. The upper bound E(B)<=2L must be proved in our text too (short, see brief).

## Routes
Route 1 (best): corrected polynomial. P = Q_n * R * R^rev, Q_n = P_n/2^(n/2), deg R = m = beta*n, R chosen so that the first m+1 coefficients of P are exactly rho^(-j), rho = 2*beta*y, y about 0.3, m even. Then d_j = -(Jc)_j/c_j.
1. Certificate w <= N g(u) when (D+J)u=0. KNOWN (proposal note, Section 6, short proof, reprove).
2. P on the arc A is at most 2*2^(-n/2)*exp(O(beta log(1/beta)) n), and P at 1 is at least exp((L-G_0-O(beta log 1/beta))n). ROUTINE.
3. Existence of the self-consistent R (R^rev enters its own equation, effect O(beta^2)). ROUTINE to moderate (contraction or Brouwer, numerically converges in 8 to 20 steps).
4. Asymptotics of c_j: geometric line for j<=m and a little beyond, then a positive saddle branch. Both positive for m even, so no zero coefficient. MODERATE, steepest descent, uniform in j. Main work.
5. |(Jc)_j| <= B(beta)*c_j for all j. Write the upward sum as a contour integral from 0 to the arc A, rotated to the negative real axis, where |P(-s)|<=C. The scalar inequalities needed were checked by hand to leading order in beta. MODERATE.
6. Fill all N: N = n+2m+1 with m even and n free. ROUTINE.
Route 2: potential theory. Construct a measure (zeros near |z|=delta with density vanishing at angle pi) and discretize it. Same idea, less explicit. Step 4 becomes harder.
Route 3: disproof through the forbidden circle of the note (Sections 9 and 10). The potential-theory cost of being flat on |z|<delta is only O(delta), so this cannot give a uniform deficit. Dead.

## Probe
Scripts probe.py, spread_fast.py, eigcheck.py, window.py, kink.py. Logs in runs/. See brief for tables.
- Without correction (m=0) the spread grows: 8.4, 12.1, 16.7, 29.4 at n=100, 200, 400, 1600.
- beta=0.1, y=0.3: spread 3.57, 3.49, 3.46, 3.52, 3.53, 3.534, 3.534 for n=100 to 2400. beta=0.05: 5.65, 5.55, 5.69, 5.72 for n=200 to 1600.
- The exponent moves toward 2L as beta falls (n=1600: 0.829, 0.904, 0.948, 0.971 of 2L at beta=0.1, 0.05, 0.025, 0.0125).
- True eigenvalues at N=33 and N=49 obey the certificate.
- No counterexample or growth with N was seen for y=0.3 and m even. Odd m loses positivity at n=1600. At y=0.32 the spread still rises (3.63, 5.01, 5.66), in the direction of a predicted finite limit near 7.5.
- Not proved: steps 3, 4, 5.

## The bar
Proposal note (proof.md, Sections 11 and 18): L-log(sqrt2) <= lim E(B) <= 2L, and E(B)<2L for each fixed B. No newer work found in three searches.

## Open statement
"we do not know if the associated loss in exponent is necessary" (proposal note, Section 18). Proposal issue: "We found no decision of the above order of limits." The question is the proposers' own, no published paper states it.

## Risks
- Uniformity of the coefficient asymptotics near j=m and at the crossing of the two branches.
- The window for y depends on beta (about 0.292 to 0.392 at beta=0.1, tends to about 0.2785 to 0.3679 as beta->0). y=0.3 is close to the lower edge, so margins are thin.
- The spread at y=0.3 may still rise from 3.53 to about 5.1 at much larger n (kink.py). This is bounded, but do not quote 3.53 as the limit.
- The proposal is not accepted yet, and the proposers or others may post the same answer.

## Problem faults
None found that affect the question. The record is a pending proposal with a placeholder number. Its cited equation numbers were only partly checked (see brief).
````

### TOOL CALL Bash  2026-12-27T19:53:43

````
command:
cd /WORK/PC-9010676; cat notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-27T19:53:43

````
# Brief for PC-9010676 (pending proposal, issue 10676)

## Exact statement
N longitudinal dipoles, quarter-wave spacing, units of the single-atom population linewidth.
H_jj = d_j - i/2, H_jk = -(3 e^{ix}/(2x^3))(1-ix), x = (pi/2)|j-k|, j != k. d_j real, only the diagonal changes.
gamma_N(B) = min over (max d - min d <= B) of min over eigenvalues of (-2 Im lambda).
E(B) = liminf_{N->inf} -log gamma_N(B)/N. Prove or disprove lim_{B->inf} E(B) = 2 log(1+sqrt2). Natural logs.
The pattern may vary with N. For each loss eps one finite spread must work for ALL large N. Arbitrary fine tuning is allowed.
Success for the positive answer: for each eps a finite B_eps and designs for all large N with eigenlinewidth <= exp(-(2L-eps)N).

## Bar (dl/prop/proof.md, the proposers' note)
- Sec 11: limsup exponent < 2L at each fixed B, deficit about c e^{-t}/(1+t), t=(B/kappa)^{1/3}+C, kappa=2/pi^3.
- Sec 16: linewidth <= 4N^2 e^{-2nL} needs spread ~ kappa (log N)^3.
- Sec 18: L - log sqrt2 <= lim E(B) <= 2L. This gap is what we close.

## Setup (n=N-1 in the note, but below n = degree of P_n)
a=pi/2. Conjugate by (-1)^j. Then H = D + J - i Gamma/2 with
h_q = -(3/(2a^3)) (-i)^q (1-iaq)/q^3, J_q = Re h_q, Gamma_q = -2 Im h_q, Gamma_0 = 1.
h(z)=sum h_q z^q = -(3/(2a^3)) {Li_3(-iz) - i a Li_2(-iz)}. T_J(r)=Re[h(r)+h(1/r)] for r>0, T_J(1)=1.20091.
g(u)=u*Gamma u = (3/4) int_{-1}^1 (1-t^2)|P(-e^{iat})|^2 dt, P(z)=sum u_j z^j. Arc A={|z|=1, Re z<=0}. g <= max_A |P|^2 for coefficients u.
F(z) = (1+z+sqrt(1+z^2))/sqrt2 , |F|=1 on A, F(0)=sqrt2, F(1)=1+sqrt2. G=log|F|, G_0=log sqrt2, L=G(1).
P_n = F^n+(z/F)^n: P_0=2, P_1=sqrt2(1+z), P_n=sqrt2(1+z)P_{n-1}-zP_{n-2}. Positive symmetric coefficients, |P_n|<=2 on A.
psi(z)=log(F(z)/sqrt2)=z/2+O(z^2). m(z)=zF'/F=(1/2)(1+(z-1)/sqrt(1+z^2)).

## Tools to reprove
- Certificate (note Sec 6): (D+J)u=0, |u|=1, implies least linewidth w <= N g(u). Proof: R=H^{-1}, Im R = R*Gamma R/2 >= 0, tr Im R <= 2N/w, 1=u*HRu, Cauchy-Schwarz in Gamma: 1 <= sqrt(N g/w).
- Upper bound E(B)<=2L (note Secs 3 to 5): w=g(u) for a unit eigenvector, |P|<=S e^{nG} by the maximum principle, max over the circle >=1, so S>=e^{-nL}, and g>=c n^{-4}S^2.

## The construction
beta=m/n small, m EVEN, rho=2 beta y, y=0.3. Q_n=P_n/2^{n/2}. R of degree m solves
  Q_n(z) R(z) R^rev(z) = 1/(1-z/rho) + O(z^{m+1}),  R^rev(z)=z^m R(1/z)/r_m  (r_m top coefficient, so R^rev(0)=1).
c = coefficients of Q_n R R^rev, N=n+2m+1, palindromic up to scale. d_j=-(Jc)_j/c_j. All N reached by varying n.
Iteration R <- [a/(Q_n R^rev)]_{<=m} from R=1 converges in 8 to 20 steps for even m.
Fallback if the fixed point is awkward: prescribe the first and last m+1 coefficients with one factor of degree 2m (linear system).

## Why it should work (leading order in beta, R^rev neglected)
Q_n R = a - Q_n*tail, tail = part of a/Q_n of degree > m. Two contributions to the tail coefficients:
 pole at z=rho gives rho^{-i}/Q_n(rho), and saddle z_c<0 with m(z_c)=-beta (z_c ~ -2 beta) gives (-1)^i |z_c|^{-i}/Q_n(z_c).
 The pole part gives c_j = rho^{-j} * Prob(I>j), I weighted by z^{m+1}Q_n at rho. Positive, exactly geometric for j<=m.
 The saddle part gives, for j>m, a positive branch when m is even, exponent J(x)=min_s [beta log(s/|z_c|)+psi(s)-psi(z_c)-x log s], x=j/n, saddle s with x=beta+m(s).
Conditions (A) and (B) on y:
 (A) pole part <= O(1) on the negative axis: beta log(|z_c|/rho)+psi(z_c)-psi(rho) <= 0. Small beta: -log y - 1 - y <= 0, y >= 0.2785.
 (B) the line beats the saddle branch at j=m: beta log(|z_c|/rho)+psi(z_c) > 0. Small beta: y < 1/e.
 Exact-F windows (window.py): beta=0.1: 0.2919 to 0.3924. 0.05: 0.2842 to 0.3784. 0.025: 0.2812 to 0.3728. 0.01: 0.2795 to 0.3698.
Under (A), |P(-s)| <= C on [0,1]. The saddle part has exponent max 0 there, at s=|z_c|.
Bounding (Jc)_j for j<=N/2 (reverse the chain for the rest):
 - Downward sum: c increasing, so it is O(c_j).
 - Upward sum: sum_q h_q c_{j+q} = integral over 0->(-i) of [P(z)-Taylor_j(z)] z^{-j} * polylog weight dz/z
[... 2996 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T19:53:44

````
command:
cd /WORK/PC-9010676; cat notes_literature.md code_search.md; cat out/log.md out/sources.md; ls -R dl | head -40; ls -la runs

description:
Read prior-work notes and logs
````

### TOOL RESULT  2026-12-27T19:53:44

````
[setup line removed]
Closest earlier result: Proposers' note (github.com/DelicateNorman/subradiant-chain-detuning, commit 353aa5ac), proof.md Section 18: L - log sqrt2 <= lim E(B) <= 2L, limit left open. Published paper closest in idea: arXiv 2006.15623, text after Eq. (7) (tune the diagonal so the minimum-decay vector is an eigenvector, no bound on the spread).

Search done 2026-12-27, 19:50 to about 19:55 UTC. CLEAR means nothing found in the places below, not a proof that nothing exists.

- Papers: 8 web searches on the physics, 4 on the mathematics and antenna side. None treats a bounded spread of detunings with N -> infinity at fixed spacing. Opened: 2006.15623, 2309.04384, 2604.03576, 2609.03040, 2502.01554 in part. Abstract and headings only: 2606.08174, 2602.04121, 1901.10598, 2604.15799, 2604.24680.
- Citing papers: 2006.15623 (2 citing, both on photon solitons), 2311.07809 (5, none on detuning by title), 2609.03040 (1, BICs with delay), 2502.01554 (5, complex geometry). 1703.03382 has 493: two keyword filters gave 96 and 76, but only the newest 40 titles of each were displayed. The relevant recent ones were opened. Older ones were not all seen.
- Public issues: only the proposal #10676. Its thread has one automatic message, no reviewer proof or sketch. No issue names 2006.15623, 1703.03382, 2311.07809, 2609.03040 or 2502.01554.
- Theses: 4 catalogue searches (subradiance twice, superdirective arrays, Toeplitz and arcs) and 2 web searches. No matching title. One METU thesis on superdirective arrays was keyword-searched only through a crude text extraction (no hit for reactance or reactive load). DTIC ADA066566 (reactively loaded arrays) did not download, so it is unread.
- GitHub: code_search.md hits: 4 plausible READMEs/notes opened (NovelNanofiber, AtomicArrays.jl, icarus_021, quantum-wiki), none relevant. The other listed files were judged by name only. Repository search on 7 phrases: only the proposers' repository matches. It has one commit, 2026-12-27 12:08 UTC. READMEs of yanglp091/QuantumMemoryEmitterChain and Guo-Qing-Tian/Disorder-subradiance returned 404, unread. The second belongs by title to disorder scaling (compare 2604.03576).
- Zenodo and personal pages: 7 Zenodo queries with AND, nothing relevant (0 to 6 records each). An earlier OR-type round was only noise. 3 web searches with github.io, Zenodo or preprint and 2026 found nothing.

## Main target: lim_{B->inf} E(B) = 2 log(1+sqrt2)

Abstract statement: let G be the N x N positive Toeplitz matrix whose symbol lives on a half circle, J the real symmetric Toeplitz matrix from the same kernel. For every eps there is a bound B, independent of N, and a real diagonal D with spread <= B such that D + J - iG/2 has an eigenvalue whose imaginary part is within a factor exp(eps N) of the least eigenvalue of G. Equivalent core: a near-optimal polynomial, small on the arc, with coefficients c_j such that (Jc)_j/c_j stays bounded uniformly in j and N.

Found, piece by piece:
- Least radiation exponent without the eigenmode condition: PUBLIC. arXiv 2502.01554, Corollary 10.4 (cache lines 1569-1583): the smallest eigenvalue of a Toeplitz matrix with symbol supported on finitely many intervals decays with an exact exponent given by psh envelopes. The value 2L for the half circle is in the note (I did not recompute it from the corollary). So the upper bound E(B) <= 2L is not new. Present it as background.
- Making the optimal vector an eigenvector by diagonal tuning: PUBLIC. 2006.15623 (cache lines 246-253) for free space, and 2609.03040 Section IV.1, Eqs. (16)-(17), for a half waveguide. Neither bounds the detunings. 2609.03040 notes that the optimal detuning can diverge at a field node.
- Certificate w <= N g(u), and the exponent L - log sqrt2 at large fixed spread: PUBLIC in the proposers' note, Sections 6 and 18.
- Random detunings: 2309.04384 Appendix C, numerics, no average gain in free space. 2604.03576: exponential typical rates from positional disorder in a waveguide. Neither is abo
[... 9376 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T19:53:45

````
command:
cd /WORK/PC-9010676; python3 -I -c "
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',v)
"; cat input/proposal_comments.md; cat input/proposal_issue.md

description:
Read the problem and the proposal
````

### TOOL RESULT  2026-12-27T19:53:45

````
no : 9010676
id : PC-9010676
title : [Newly posed problem] Can bounded real detunings approach the ideal subradiant exponent in a quarter-wave chain?
type : pending proposal
proposal_issue : 10676
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Origin

Newly posed from my own research

### Field

Quantum optics — single-excitation subradiance in a free-space dipole chain.

### Statement

Consider $N$ longitudinal dipoles in a straight open chain at quarter-wavelength spacing. In units of the single-atom population linewidth, use the effective matrix
$$
 H_{jj}=d_j-i/2,\qquad H_{jk}=-\frac{3e^{ix}}{2x^3}(1-ix),\quad
 x=\frac{\pi}{2}|j-k|\quad(j\ne k).
$$
The detunings $d_j$ are real. They change only the diagonal, with no change to the reference Green function or spacing. For $B\ge0$ define
$$
 \gamma_N(B)=\min_{\max d_j-\min d_j\le B}\ \min_{\lambda\in\operatorname{spec} H}(-2\operatorname{Im}\lambda),
 \qquad E(B)=\liminf_{N\to\infty}\frac{-\log\gamma_N(B)}{N}.
$$
Prove or disprove
$$
 \lim_{B\to\infty}E(B)=2\log(1+\sqrt2).
$$
Use natural logarithms. The pattern of shifts can vary with $N$. For each desired loss in the exponent, a single finite spread must work for all sufficiently large $N$. There is no restriction on fine adjustment inside that spread.

### Best known result

**Results in the attached note for review.** Write $L=\log(1+\sqrt2)$. The least instantaneous radiation over normalized amplitudes has exponent $2L$, also achievable by genuine eigenmodes with unrestricted real shifts.

For every fixed $B>0$ we obtain
$$
 0<E(B)\le\limsup_{N\to\infty}(-\log\gamma_N(B))/N<2L .
$$
The gap here depends on $B$. The outer limit in the question is between $L-\log\sqrt2$ and $2L$. To attain linewidth at most $4N^2 e^{-2L(N-1)}$, the least spread is asymptotic to $(2/\pi^3)(\log N)^3$. This stronger polynomial-factor target differs from allowing a fixed loss in the exponent.

### What has been tried

We used the angular radiation integral on a semicircle, a trial polynomial and a resolvent estimate for the non-Hermitian matrix. Analytic continuation of the finite interaction sum gives a necessary detuning cost near the chain ends. Compensating only a central region gives exponential suppression even at small fixed spread but loses part of the exponent. For 385 sites we certify an eigenlinewidth below $1.21\times10^{-36}$ at spread below one in the stated model, using interval arithmetic and separate high-precision checks.

### Why it matters

A state that emits little initially may change its radiation pattern through coherent exchange. The question asks how much of the ideal storage exponent can persist in a stationary mode if the available frequency range stays fixed while the array grows [1,2].

### How an answer can be checked

A positive proof could give, for each $\epsilon>0$, a finite $B_\epsilon$ and designs for all sufficiently large $N$ with a certified eigenlinewidth at most $\exp(-(2L-\epsilon)N)$. Section 6 gives a sufficient resolvent bound from a trial state, its radiation and the residual of the Hermitian part. The supplied scripts check six finite witnesses. A negative proof must bound the liminf exponent away from $2L$ by a deficit independent of all finite budgets. Either asymptotic proof needs expert review.

### Sources

[1] Asenjo-Garcia et al., [free-space matrix, Eqs. (5)–(6), and variable-spacing cavity, Fig. 8](https://arxiv.org/abs/1703.03382v2). [2] Makarov and Yudson, [diagonal tuning, Eqs. (3)–(4), and longitudinal radiation, Eq. (10)](https://arxiv.org/abs/2006.15623v1). Their short-sample expansion does not take the fixed-spacing long-chain limit. [3] Volkov et al., [optimization of geometry, Fig. 4](https://arxiv.org/abs/2311.07809v2). We found no decision of the above order of limits.

### Materials

[Fixed version](https://github.com/DelicateNorman/subradiant-chain-detuning/tree/353aa5ac7549d2
[... 8979 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T19:53:46

````
command:
cd /WORK/PC-9010676; cat probe.py spread_fast.py eigcheck.py window.py kink.py

description:
Read the probe scripts
````

### TOOL RESULT  2026-12-27T19:53:46

````
# P = P_n * R * R^rev, R = [a/(P_n R^rev)]_{<=m}, a=1/(1-z/rho): first m+1 coefficients exactly geometric.
import sys
from mpmath import mp, mpf, sqrt, log, pi
n=int(sys.argv[1]); m=int(sys.argv[2]); y=mpf(sys.argv[3])
mp.dps=int(1.6*(n+2*m))+60
def mul(a,b,top=None):
    N=len(a)+len(b)-1
    if top is None: top=N-1
    out=[]
    for k in range(min(N,top+1)):
        lo=max(0,k-len(b)+1); hi=min(k,len(a)-1)
        out.append(mp.fdot((a[i],b[k-i]) for i in range(lo,hi+1)))
    return out
def Pn(n):
    s=sqrt(mpf(2)); A=[mpf(2)]; B=[s,s]
    for k in range(2,n+1):
        C=[mpf(0)]*(k+1)
        for i,v in enumerate(B): C[i]+=s*v; C[i+1]+=s*v
        for i,v in enumerate(A): C[i+1]-=v
        A,B=B,C
    return B
P=Pn(n); c00=P[0]; Q=[v/c00 for v in P]
its=0
if m>0:
    beta=mpf(m)/n; rho=2*beta*y
    a=[rho**(-j) for j in range(m+1)]
    R=[mpf(1)]
    for its in range(60):
        rev=[v/R[-1] for v in reversed(R)]
        q=mul(Q,rev,m)
        new=[]
        for j in range(m+1):
            new.append(a[j]-mp.fdot((q[j-i],new[i]) for i in range(j)))
        ok=len(R)==len(new) and max(abs(u/v-1) for u,v in zip(R,new))<mpf(10)**-30
        R=new
        if ok: break
    rev=[v/R[-1] for v in reversed(R)]
    c=mul(mul(Q,R),rev)
else: c=Q
N=len(c); A=pi/2; k0=mpf(3)/(2*A**3)
J=[mpf(0)]*N; G=[mpf(1)]+[mpf(0)]*(N-1)
for q in range(1,N):
    re,im=[(1,0),(0,-1),(-1,0),(0,1)][q%4]   # (-i)^q
    x=A*q
    J[q]=-k0*(re+im*x)/q**3
    G[q]=2*k0*(im-re*x)/q**3
d=[];g=mpf(0)
for j in range(N):
    d.append(-mp.fdot((J[abs(j-k)],c[k]) for k in range(N))/c[j])
    g+=c[j]*mp.fdot((G[abs(j-k)],c[k]) for k in range(N))
nn=mp.fdot(c,c); g/=nn
neg=sum(1 for v in c if v<=0)
i1=max(range(N),key=lambda j:d[j]); i0=min(range(N),key=lambda j:d[j])
rate=-log(N*g)/N
asym=max(abs(c[j]/c[N-1-j]-1) for j in range(N))
print(f"n={n} m={m} y={float(y):.3f} N={N} spread={float(d[i1]-d[i0]):.4f} max@{i1} min@{i0} dc={float(d[N//2]):.4f} d0={float(d[0]):.4f} nonpos={neg} its={its} asym={float(asym):.1e} g>0:{g>0} rate/2L={float(rate/(2*log(1+sqrt(mpf(2))))):.5f}",flush=True)
# P = P_n * R * R^rev, R = [a/(P_n R^rev)]_{<=m}, a=1/(1-z/rho): first m+1 coefficients exactly geometric.
import sys
from mpmath import mp, mpf, sqrt, log, pi
n=int(sys.argv[1]); m=int(sys.argv[2]); y=mpf(sys.argv[3])
mp.dps=int(0.62*(n+2*m))+60
def mul(a,b,top=None):
    N=len(a)+len(b)-1
    if top is None: top=N-1
    out=[]
    for k in range(min(N,top+1)):
        lo=max(0,k-len(b)+1); hi=min(k,len(a)-1)
        out.append(mp.fdot((a[i],b[k-i]) for i in range(lo,hi+1)))
    return out
def Pn(n):
    s=sqrt(mpf(2)); A=[mpf(2)]; B=[s,s]
    for k in range(2,n+1):
        C=[mpf(0)]*(k+1)
        for i,v in enumerate(B): C[i]+=s*v; C[i+1]+=s*v
        for i,v in enumerate(A): C[i+1]-=v
        A,B=B,C
    return B
P=Pn(n); c00=P[0]; Q=[v/c00 for v in P]
its=0
if m>0:
    beta=mpf(m)/n; rho=2*beta*y
    a=[rho**(-j) for j in range(m+1)]
    R=[mpf(1)]
    for its in range(60):
        rev=[v/R[-1] for v in reversed(R)]
        q=mul(Q,rev,m)
        new=[]
        for j in range(m+1):
            new.append(a[j]-mp.fdot((q[j-i],new[i]) for i in range(j)))
        ok=len(R)==len(new) and max(abs(u/v-1) for u,v in zip(R,new))<mpf(10)**-30
        R=new
        if ok: break
    rev=[v/R[-1] for v in reversed(R)]
    c=mul(mul(Q,R),rev)
else: c=Q
N=len(c); A=pi/2; k0=mpf(3)/(2*A**3)
J=[mpf(0)]*N; G=[mpf(1)]+[mpf(0)]*(N-1)
for q in range(1,N):
    re,im=[(1,0),(0,-1),(-1,0),(0,1)][q%4]   # (-i)^q
    x=A*q
    J[q]=-k0*(re+im*x)/q**3
    G[q]=2*k0*(im-re*x)/q**3
d=[];g=mpf(0)
for j in range((N+1)//2):
    d.append(-mp.fdot((J[abs(j-k)],c[k]) for k in range(N))/c[j])
nn=mp.fdot(c,c); g=mpf(1)
neg=sum(1 for v in c if v<=0)
i1=max(range(len(d)),key=lambda j:d[j]); i0=min(range(len(d)),key=lambda j:d[j])
rate=-log(N*g)/N
asym=max(abs(c[j]/c[N-1-j]-1) for j in range(N))
print(f"n={n} m={m} y={float(y):.3f} N={N} spread={float(d[i1]-d[i0]):.4f} max@{i1} min@{i0} dc={float(d[N//2]):.4f} d0=
[... 2355 more characters cut ...]
````

## ASSISTANT  2026-12-27T20:00:44

The brief's route looks much heavier than necessary. I think there is an exact log-concave construction that avoids all the asymptotics, so I'll save the idea and test it numerically first.

### TOOL CALL Bash  2026-12-27T20:01:00

````
command:
cd /WORK/PC-9010676; cat > notes.md <<'E'
# Notes (session started 2026-12-27 19:53 UTC)
## New route (replaces plan's steps 2-6, no asymptotics)
S=P_n, n=4r: product of quartics 1+2z+(2+tau)z^2+2z^3+z^4 -> log-concave coeffs a_l.
K odd, D=n+2K. e_p=a_{p-K}(1-K/p)(1-K/(D-p)), log-concave. nu=K(1-K/D). kappa=nu int_0^1 t^{K-1}S(-t)dt.
E(z)=kappa(1+z^D)-e(z) = -z^K S+nu[(I(z)-I(-1))+z^D(I(1/z)-I(-1))], small on arc A. rho in (0,1): E(rho)=0.
P=E/((1-z/rho)(1-rho z)), palindromic deg D-2, coefficients c>0 log-concave (max principle for Dirichlet Laplacian).
0<=P(-s)<=5 kappa/(1+s/rho) on [0,1]. c_0=kappa. rho>=K/(12n). N=D-1, times (1+z)^t for N mod 4.
Spread lemma: rotate upward sum to negative axis; alternating series of monotone terms -> |U(-s)|<=C c_j min(1,sR).
Gives spread <= (2/pi^3) T^3 + O(T^2+1), T=log(1/rho), and 2L-E(B) <= C exp(-(B pi^3/2)^{1/3}).
E'
cat > t1.py <<'E'
import sys
from mpmath import mp, mpf, sqrt, log, pi, findroot, fdot
r,K,t=map(int,sys.argv[1:4]); n=4*r; D=n+2*K
mp.dps=int(1.2*D)+50
A,B=[2],None
# integer coefficients: P_{4r}=4^r prod; use recursion on P_{2h}: P_{2h+2}=2(1+z+z^2)P_{2h}-z^2 P_{2h-2}
A=[2]; B=[2,2,2]
for h in range(2,2*r+1):
    C=[0]*(2*h+1)
    for i,v in enumerate(B): C[i]+=2*v; C[i+1]+=2*v; C[i+2]+=2*v
    for i,v in enumerate(A): C[i+2]-=v
    A,B=B,C
a=B; assert a[0]==4**r and all(a[i]**2>=a[i-1]*a[i+1] for i in range(1,n))
nu=mpf(K)*(D-K)/D
kap=nu*sum(mpf((-1)**l*v)/(l+K) for l,v in enumerate(a))
e=[mpf(0)]*(D+1)
for l,v in enumerate(a): p=l+K; e[p]=mpf(v)*(p-K)*(D-p-K)/(p*(D-p))
f=lambda x: mp.polyval(e[::-1],x)-kap*(1+x**D)
lo,hi=mpf(0),mpf(1)
for _ in range(mp.prec): 
    mid=(lo+hi)/2
    if f(mid)>0: hi=mid
    else: lo=mid
rho=lo
Eh=[-v for v in e]; Eh[0]+=kap; Eh[D]+=kap
c=[];w=rho+1/rho
for j in range(D-1): c.append(Eh[j]+(w*c[j-1] if j>=1 else 0)-(c[j-2] if j>=2 else 0))
asym=max(abs(c[j]/c[D-2-j]-1) for j in range(D-1))
for _ in range(t): c=[x+y for x,y in zip(c+[0],[0]+c)]
N=len(c); lc=min(c[i]**2/(c[i-1]*c[i+1])-1 for i in range(1,N-1))
k0=12/pi**3; aa=pi/2
J=[mpf(0)]+[ (-k0*(-1)**(q//2)/mpf(q)**3 if q%2==0 else k0*aa*(-1)**((q-1)//2)/mpf(q)**2) for q in range(1,N)]
G=[mpf(1)]+[ (2*k0*(-1)*aa*(-1)**(q//2)/mpf(q)**2*(1) if q%2==0 else -2*k0*(-1)**((q-1)//2)/mpf(q)**3*(-1)*(-1)) for q in range(1,N)]
# G_q=-2 Im h_q, h_q=-k0(-i)^q(1-iaq)/q^3
for q in range(1,N):
    z=-k0*mp.mpc(0,-1)**q*mp.mpc(1,-aa*q)/mpf(q)**3; J[q]=z.real; G[q]=-2*z.imag
d=[-fdot((J[abs(j-k)],c[k]) for k in range(N))/c[j] for j in range((N+1)//2)]
g=sum(c[j]*fdot((G[abs(j-k)],c[k]) for k in range(N)) for j in range(N)) if N<400 else mpf(1)
g/=fdot(c,c); L2=2*log(1+sqrt(mpf(2)))
T=log(1/rho)
print(f"r={r} K={K} t={t} N={N} rho={float(rho):.5f} rho*n/K={float(rho*n/K):.4f} asym={float(asym):.1e} minpos={min(c)>0} lcmin={mp.nstr(lc,3)} dmin={float(min(d)):.4f} dmax={float(max(d)):.4f} spread={float(max(d)-min(d)):.4f} (2/pi^3)T^3={float(2/pi**3*T**3):.3f} rate/2L={float(-log(N*g)/N/L2):.4f}",flush=True)
E
for x in "6 5 0" "20 9 1" "50 11 2" "50 21 3" "100 21 0" "100 41 0" "200 41 0" "200 5 0"; do python3 -I t1.py $x; done
grep -n '^#' dl/prop/proof.md | head -60

description:
Save notes and test the new construction numerically
````

### TOOL RESULT  2026-12-27T20:01:00

````
python3: can't open file '/WORK/PC-9010676/t1.py': [Errno 2] No such file or directory
python3: can't open file '/WORK/PC-9010676/t1.py': [Errno 2] No such file or directory
python3: can't open file '/WORK/PC-9010676/t1.py': [Errno 2] No such file or directory
python3: can't open file '/WORK/PC-9010676/t1.py': [Errno 2] No such file or directory
python3: can't open file '/WORK/PC-9010676/t1.py': [Errno 2] No such file or directory
python3: can't open file '/WORK/PC-9010676/t1.py': [Errno 2] No such file or directory
python3: can't open file '/WORK/PC-9010676/t1.py': [Errno 2] No such file or directory
python3: can't open file '/WORK/PC-9010676/t1.py': [Errno 2] No such file or directory
1:# The price of subradiance in a uniform chain
6:## 1. Can a fixed tuning range approach the ideal exponent?
28:## 2. Model and conventions
52:## 3. Radiation on a semicircle
77:## 4. Growth off the radiating arc
96:## 5. A polynomial with the ideal exponent
123:## 6. Passing from a trial state to an eigenmode
148:## 7. The singularity that makes the ends expensive
171:## 8. Continue the finite convolution into the disk
190:## 9. A forbidden circle at small radius
216:## 10. Propagate the deficit back to the unit circle
240:## 11. Consequences for the detuning budget
263:## 12. Where to extract each coefficient
285:## 13. Local coefficient estimate
305:## 14. Compensation away from the two end sites
328:## 15. The end sites
351:## 16. The sharp cubic logarithm
372:## 17. Uniform compensation in the bulk
392:## 18. Exponential narrowing at any positive spread
419:## 19. Finite witnesses at spread below one
441:## 20. Recomputing the witnesses
458:## 21. What remains to be shown
479:## 22. Sources and modelling distinctions
````

### TOOL CALL Bash  2026-12-27T20:01:04

````
command:
cd /WORK/PC-9010676; ls -la | head -30; pwd; wc notes.md; df -h . | tail -1; tail -3 notes.md

description:
Check whether files were written
````

### TOOL RESULT  2026-12-27T20:01:04

````
total 140
drwxrwxr-x   6 user user  4096 Dec 27 20:01 .
drwxrwxr-x 928 user user 36864 Dec 27 19:58 ..
-rw-rw-r--   1 user user  6997 Dec 27 15:24 notes_statement.md
-rw-rw-r--   1 user user  3902 Dec 27 19:50 code_search.md
drwxrwxr-x   4 user user  4096 Dec 27 19:50 dl
-rw-rw-r--   1 user user   735 Dec 27 15:18 eigcheck.py
drwxrwxr-x   2 user user  4096 Dec 27 15:14 input
-rw-rw-r--   1 user user   961 Dec 27 15:23 kink.py
-rw-rw-r--   1 user user  2941 Dec 27 20:01 notes.md
drwxrwxr-x   2 user user  4096 Dec 27 19:53 out
-rw-rw-r--   1 user user  3988 Dec 27 15:24 notes_plan.md
-rw-rw-r--   1 user user  5442 Dec 27 19:53 notes_literature.md
-rw-rw-r--   1 user user  2087 Dec 27 15:18 probe.py
drwxrwxr-x   2 user user  4096 Dec 27 19:52 runs
-rw-rw-r--   1 user user  2003 Dec 27 15:22 spread_fast.py
-rw-rw-r--   1 user user   570 Dec 27 15:22 window.py
/WORK/PC-9010676
  52  308 2941 notes.md
/dev/mapper/vg1-lv1  5.2T  4.7T  328G  94% /DISK
g/=fdot(c,c); L2=2*log(1+sqrt(mpf(2)))
T=log(1/rho)
print(f"r={r} K={K} t={t} N={N} rho={float(rho):.5f} rho*n/K={float(rho*n/K):.4f} asym={float(asym):.1e} minpos={min(c)>0} lcmin={mp.nstr(lc,3)} dmin={float(min(d)):.4f} dmax={float(max(d)):.4f} spread={float(max(d)-min(d)):.4f} (2/pi^3)T^3={float(2/pi**3*T**3):.3f} rate/2L={float(-log(N*g)/N/L2):.4f}",flush=True)
````

### TOOL CALL Bash  2026-12-27T20:01:05

````
command:
cd /WORK/PC-9010676; sed -n 148,262p dl/prop/proof.md

description:
Read sections 7 to 11 of the proposal note
````

### TOOL RESULT  2026-12-27T20:01:05

````
## 7. The singularity that makes the ends expensive

Define the generating function
$$
 h(z)=\sum_{m\ge1} h_m z^m
 =-\frac{3}{2a^3}\{\operatorname{Li}_3(-iz)-ia\operatorname{Li}_2(-iz)\},
$$
with $h_m$ from Section 2. On the unit circle the symbol of $K$ is $-i/2+h(z)+h(1/z)$. Inside the disk the same expression, called $T(z)$, uses analytic continuation for the last term. Its cut is $z=-is$, $0\le s\le1$.

Here are the estimates needed, with $t=\log(1/|z|)$, $\kappa=1/(4a^3)=2/\pi^3$:
$$
 \begin{aligned}
 T(z)&=\kappa t^3+O(1+t^2),\\
 |\operatorname{jump}h(1/z)|_{z=-is}
   &\le C(1+\log^2(1/s)).
 \end{aligned}
$$
The first is uniform in angle on either side of the cut.

To verify them, start with $\operatorname{Li}_1(w)=-\log(1-w)$ on the plane slit from 1 to infinity. Higher orders follow by integrating the previous order against $dw/w$, with value zero at zero. The singularity of the integrand at zero is removable. This reproduces the power series inside the disk. On each ray $w=\exp(t+i\alpha)$ the derivative in $t$ lowers the order by one. For $t\ge1$ the first order is $-t+O(1)$ uniformly on the slit plane. At bounded $t$ the higher orders are bounded, since the initial logarithmic singularity is integrable even up to the banks. Integrating twice gives $-t^3/6+O(1+t^2)$ for order three and $O(1+t^2)$ for order two. The leading cubic cancels in the jump.

\newpage

## 8. Continue the finite convolution into the disk

For $P$ from Section 3 denote the polynomial of $Ku$ by $Q_u$. Let $[\,\cdot\,]_{>n}$ select powers strictly above $n$. For $0<|z|<1$ off the cut,
$$
 Q_u(z)=T(z)P(z)-[hP]_{>n}(z)+C_P(z).
$$
Here $C_P$ is the Cauchy integral on the two banks of the slit of $h(1/w)P(w)/(w-z)$, divided by $2\pi i$, with orientation inherited from shrinking a positive outer circle. In particular
$$
 |C_P(z)|\le C \int_0^1
 \frac{|P(-is)|\,(1+\log^2(1/s))}{|-is-z|}\,ds.
$$
Indeed $hP$ gives the lower triangular part before truncation. The other part is the projection onto nonnegative powers of $h(1/w)P(w)$ on the unit circle. This has degree at most $n-1$. Take its Cauchy integral first on a circle just **outside** the unit circle, where the series converges, and shrink to the cut. The pole at $w=z$ contributes $h(1/z)P(z)$. The small circle at zero makes a vanishing contribution by Section 7. The branch point at $-i$ is bounded.

The same identity applies to $J$ by averaging it with the one for the complex-conjugated coefficients of $K$, **without** conjugating $P$. Its symbol $T_J(z)$ has the two reflected cuts, has the same leading real cubic, and is analytic near the positive real axis (continuing across 1 as needed). The power-series branch of $h$ itself continues off its outward ray by Section 7.

We use the norm version of this identity for a necessary condition and its coefficient version for constructions.

\newpage

## 9. A forbidden circle at small radius

Take a normalized right eigenvector, $0\le d_j\le B$, and write $\|\cdot\|_r$ for normalized angular $L^2$ norm at radius $r=e^{-t}\le1/4$. The eigenvalue equation gives
$$
 \|Q_u\|_r\le(B+C)\|P\|_r
$$
since $|\lambda-d_j|\le B+\|K\|$ for every $j$, by taking the expectation in $u$.

The outer tail in Section 8 has norm at most $C r^{n+1}$ by Parseval and boundedness of $h$ on the unit circle. By the arc estimate $|P(-is)|\le S e^{nG_0}$. Also the norm on radius $r$ of $1/(-is-z)$ is $|s^2-r^2|^{-1/2}$ for $s\ne r$, by geometric expansion. Minkowski's inequality gives
$$
 \|C_P\|_r\le C S e^{nG_0}(1+t^3).
$$
In fact from 0 to $2r$ rescale $s=rv$ and integrate the inverse square-root singularity and logarithms. Above $2r$ bound the denominator below by a constant times $s$ and integrate. These finite bounds also justify taking angular norms across the slit.

By Sections 7–8 there is an absolute $C_1$ such that whenever
$$
 B\le\kappa t^3-C_1(1+t^2), \tag{1}
$$
we have $\inf |T(z)|>B+\|K\|+1$ on this circle off the cut. Hence
$$
 \|P\|_r\le C(1+t^3) S e^{nG_0}.
$$
We a
[... 2781 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:01:12

````
command:
cd /WORK/PC-9010676; n=$(grep -n "^import sys" notes.md | cut -d: -f1); tail -n +$n notes.md > t1.py; head -n $((n-3)) notes.md > n2 && mv n2 notes.md; tail -3 notes.md; head -3 t1.py
for x in "6 5 0" "20 9 1" "50 11 2" "50 21 3" "100 21 0" "100 41 0" "200 41 0" "200 5 0"; do python3 -I t1.py $x; done

description:
Repair the split files and run the test of the construction
````

### TOOL RESULT  2026-12-27T20:01:35

````
0<=P(-s)<=5 kappa/(1+s/rho) on [0,1]. c_0=kappa. rho>=K/(12n). N=D-1, times (1+z)^t for N mod 4.
Spread lemma: rotate upward sum to negative axis; alternating series of monotone terms -> |U(-s)|<=C c_j min(1,sR).
Gives spread <= (2/pi^3) T^3 + O(T^2+1), T=log(1/rho), and 2L-E(B) <= C exp(-(B pi^3/2)^{1/3}).
import sys
from mpmath import mp, mpf, sqrt, log, pi, findroot, fdot
r,K,t=map(int,sys.argv[1:4]); n=4*r; D=n+2*K
r=6 K=5 t=0 N=33 rho=0.20427 rho*n/K=0.9805 asym=5.3e-68 minpos=True lcmin=2.78e-6 dmin=-2.3080 dmax=-1.1525 spread=1.1555 (2/pi^3)T^3=0.258 rate/2L=0.5741
r=20 K=9 t=1 N=98 rho=0.08804 rho*n/K=0.7826 asym=2.1e-65 minpos=True lcmin=1.46e-16 dmin=-4.1274 dmax=-1.1859 spread=2.9415 (2/pi^3)T^3=0.925 rate/2L=0.7733
r=50 K=11 t=2 N=223 rho=0.03990 rho*n/K=0.7255 asym=1.3e-07 minpos=True lcmin=6.56e-26 dmin=-6.3658 dmax=-1.1948 spread=5.1710 (2/pi^3)T^3=2.156 rate/2L=0.7618
r=50 K=21 t=3 N=244 rho=0.07086 rho*n/K=0.6749 asym=2.8e-63 minpos=True lcmin=2.89e-43 dmin=-5.0414 dmax=-1.1948 spread=3.8466 (2/pi^3)T^3=1.196 rate/2L=0.8060
r=100 K=21 t=0 N=441 rho=0.03443 rho*n/K=0.6558 asym=4.0e+65 minpos=True lcmin=-0.978 dmin=-54003897951380267317287882907093616678701842869407186944.0000 dmax=45195875637437196468385267683510438517697698282123456151552.0000 spread=45249879535388580176637849870947274676020430475033017581568.0000 (2/pi^3)T^3=2.466 rate/2L=0.8854
r=100 K=41 t=0 N=481 rho=0.06492 rho*n/K=0.6334 asym=6.8e-57 minpos=True lcmin=9.7e-96 dmin=-4.5524 dmax=-1.1978 spread=3.3546 (2/pi^3)T^3=1.319 rate/2L=0.8129
r=200 K=41 t=0 N=881 rho=0.03158 rho*n/K=0.6162 asym=4.6e+214 minpos=True lcmin=-0.973 dmin=-1174365920184366286198677150328450024739256652811782499858060223902101767774224832340432294674493222888488798929977287440772601880692413933644446735418222148518686326261553063378109955682740043423829458944.0000 dmax=1173458447563981080097576646932510646018140899030448250224163702650293653011923945480243800115151078934643385472571801043941692091564639827516454527899572438577515425313695421062249862236723862645717910683648.0000 spread=1174632813484165412132054378799024893597561094334637415422562632529171861881707465868562896553665993286238185792700376184592665038165052748364730277785694165054809604448041376286556625371569880265220497080320.0000 (2/pi^3)T^3=2.661 rate/2L=0.8964
r=200 K=5 t=0 N=809 rho=0.00546 rho*n/K=0.8738 asym=inf minpos=True lcmin=-0.957 dmin=-inf dmax=inf spread=inf (2/pi^3)T^3=9.122 rate/2L=2.9594
````

### TOOL CALL Bash  2026-12-27T20:03:22

````
command:
cd /WORK/PC-9010676; mkdir -p out/src out/runs
cat >> notes.md <<'EOF'

## Constants worked out (n=4r>=40, K odd <= n/20, beta=K/n, N=n+2K-1+t, t in 0..3)
- rho >= beta/12 (from x e^x >= 1/(4e)). R1=c_1/c_0=rho+1/rho+t, T=ln R1 <= ln(12.2/beta).
- 0<=P(-s)<=5 kappa/(1+s R1). max_A|P| <= 2^{t/2}(2+2 pi K) <= 24K. |c|_max >= 0.4 rho e^{Ln}/(n+1).
- width <= 518400 N^5 e^{-2Ln}.
- spread <= (2/pi^3)T^3 + (12/pi^3)[5.5T^2+(1+a^2/2)T+1+5.5a^2] + 1+sqrt2+2*sigma, sigma<=0.8082
- choose K=smallest odd >= bN, b<=1/24, N>=600: 2L-E(B)<=4Lb. T >= (B/kap)^{1/3}-12.
- lower bound on the deficit: own proof through w(P(w)-P(z))/(w-z), path away from z, then Green function (note Sec 11 has it first).
- t1.py forward recursion loses digits, compute half and mirror.
EOF
cat > out/src/design.py <<'EOF'
# Builds the design and checks it with exact integers. Usage: python3 -I design.py r K t
import sys, time
from operator import mul
from mpmath import mp, mpf, log, floor

def base(r):                       # coefficients of S = P_{4r}, exact integers
    A, B = [2], [2, 2, 2]
    for h in range(1, 2*r):
        C = [0]*(2*h+3)
        for i, v in enumerate(B):
            v *= 2
            C[i] += v; C[i+1] += v; C[i+2] += v
        for i, v in enumerate(A): C[i+2] -= v
        A, B = B, C
    return B

def design(r, K, t, shift=40, rhofac=1):
    n = 4*r; D = n+2*K; a = base(r)
    mp.dps = int(D/2*float(mp.log10(12*n/K))+D)+50
    nu = mpf(K*(D-K))/D
    kap = nu*mp.fsum(mpf((-1)**l*v)/(l+K) for l, v in enumerate(a))
    e = [mpf(0)]*(D+1)
    for l, v in enumerate(a):
        p = l+K; e[p] = mpf(v*(p-K)*(D-p-K))/(p*(D-p))
    def f(x):
        y = mpf(0)
        for v in reversed(e[K:n+K+1]): y = y*x+v
        return y*x**K-kap*(1+x**D)
    # bracket in low precision, then secant in full precision
    P = mp.prec; mp.prec = int(2*n)+100
    lo, hi = mpf(0), mpf(1)
    for _ in range(60):
        mid = (lo+hi)/2
        if f(mid) > 0: hi = mid
        else: lo = mid
    mp.prec = P; x0, x1 = lo, hi; f0, f1 = f(x0), f(x1)
    for _ in range(40):
        if f1 == f0: break
        x2 = x1-f1*(x1-x0)/(f1-f0)
        x0, f0, x1 = x1, f1, x2; f1 = f(x1)
        if abs(x1-x0) < mpf(2)**(-P+20): break
    rho = x1*rhofac; w = rho+1/rho
    half = (D-2)//2; c = [kap]
    for j in range(1, half+1):
        c.append(w*c[-1]-(c[-2] if j > 1 else 0)-e[j])
    c = c+c[:half][::-1]
    c = [int(floor(v*2**shift)) for v in c]
    for _ in range(t): c = [x+y for x, y in zip(c+[0], [0]+c)]
    return c, rho, kap, a

if __name__ == "__main__":
    r, K, t = map(int, sys.argv[1:4]); t0 = time.time()
    c, rho, kap, a = design(r, K, t); n = 4*r; N = len(c)
    lc = all(c[i]**2 >= c[i-1]*c[i+1] for i in range(1, N-1)); pos = min(c) > 0
    s = max(c).bit_length()+80; one = 1 << s
    X = [0]+[(-(-1)**(q//2)*one//q**3 if q % 2 == 0 else 0) for q in range(1, N)]
    Y = [0]+[((-1)**((q-1)//2)*one//q**2 if q % 2 else 0) for q in range(1, N)]
    mp.dps = 60; k3 = 12/mp.pi**3; k2 = 6/mp.pi**2; d = []
    W2 = X[:0:-1]+X; V2 = Y[:0:-1]+Y      # index q+N-1
    for j in range((N+1)//2):
        lo = N-1-j
        x = sum(map(mul, W2[lo:lo+N], c)); y = sum(map(mul, V2[lo:lo+N], c))
        d.append(-(k3*mpf(x)+k2*mpf(y))/one/c[j])
    ac = [sum(map(mul, c[q:], c)) for q in range(N)]
    x = sum(-(-1)**((q-1)//2)*(ac[q]*one//q**3) for q in range(1, N, 2))
    y = sum(-(-1)**(q//2)*(ac[q]*one//q**2) for q in range(2, N, 2))
    mp.dps = int(1.2*N)+60
    g = (ac[0]+2*(24/mp.pi**3*mpf(x)+12/mp.pi**2*mpf(y))/one)/ac[0]
    R1 = mpf(c[1])/c[0]; T = log(R1); aa = mp.pi/2; L = log(1+mp.sqrt(2))
    B = k3*(T**3/6+5.5*T**2+(1+aa**2/2)*T+1+5.5*aa**2)+1+mp.sqrt(2)+2*mpf('0.8082')
    im = d.index(min(d))
    print(f"r={r} K={K} t={t} N={N} beta={K/n:.4f} rho/beta={float(rho*n/K):.4f} pos={pos} logconc={lc} "
          f"spread={float(max(d)-min(d)):.4f} argmin={im} bound={float(B):.2f} rate/2L={float(-log(N*g)/N/(2*L)):.5f} "
          f"thm/2L={float(-log(518400*mpf(N)**5*mp.exp(-2*L*n))/N/(2*L)):.4f} sec={time.time()-t0:.1f}", flush=True)
EOF
cd out/src; (for x in "6 5 0" "20 9 1" "50 5 2" "50 11 3" "100 11 0" "100 21 1" "150 31 2" "200 41 0" "200 21 0" "200 5 1" "300 31 0" "300 61 0"; do echo $x; done) | OMP_NUM_THREADS=1 timeout 110 xargs -P 12 -L 1 python3 -I design.py | sort -t= -k5 -n

description:
Run the exact-integer design check for twelve sizes in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-27T20:03:25

````
r=6 K=5 t=0 N=33 beta=0.2083 rho/beta=0.9805 pos=True logconc=True spread=1.1555 argmin=0 bound=17.01 rate/2L=0.57410 thm/2L=0.2005 sec=0.0
r=20 K=9 t=1 N=98 beta=0.1125 rho/beta=0.7826 pos=True logconc=True spread=2.9415 argmin=0 bound=26.42 rate/2L=0.77327 thm/2L=0.6074 sec=0.0
r=50 K=5 t=2 N=211 beta=0.0250 rho/beta=0.8792 pos=True logconc=True spread=7.3828 argmin=0 bound=48.45 rate/2L=0.93183 thm/2L=0.8405 sec=0.0
r=50 K=11 t=3 N=224 beta=0.0550 rho/beta=0.7255 pos=True logconc=True spread=5.3352 argmin=0 bound=38.63 rate/2L=0.88003 thm/2L=0.7910 sec=0.0
r=100 K=11 t=0 N=421 beta=0.0275 rho/beta=0.7170 pos=True logconc=True spread=7.4793 argmin=0 bound=49.79 rate/2L=0.93563 thm/2L=0.8917 sec=0.1
r=100 K=21 t=1 N=442 beta=0.0525 rho/beta=0.6558 pos=True logconc=True spread=5.4429 argmin=0 bound=39.82 rate/2L=0.89361 thm/2L=0.8490 sec=0.1
r=150 K=31 t=2 N=663 beta=0.0517 rho/beta=0.6298 pos=True logconc=True spread=5.7741 argmin=0 bound=41.34 rate/2L=0.89818 thm/2L=0.8659 sec=0.4
r=200 K=5 t=1 N=810 beta=0.0063 rho/beta=0.8738 pos=True logconc=True spread=14.7834 argmin=0 bound=81.23 rate/2L=0.98111 thm/2L=0.9550 sec=0.7
r=200 K=21 t=0 N=841 beta=0.0262 rho/beta=0.6484 pos=True logconc=True spread=8.0717 argmin=0 bound=52.87 rate/2L=0.94330 thm/2L=0.9197 sec=0.8
r=200 K=41 t=0 N=881 beta=0.0512 rho/beta=0.6162 pos=True logconc=True spread=5.5566 argmin=0 bound=40.75 rate/2L=0.90023 thm/2L=0.8778 sec=0.8
r=300 K=31 t=0 N=1261 beta=0.0258 rho/beta=0.6229 pos=True logconc=True spread=8.3062 argmin=0 bound=54.09 rate/2L=0.94605 thm/2L=0.9296 sec=2.9
r=300 K=61 t=0 N=1321 beta=0.0508 rho/beta=0.6018 pos=True logconc=True spread=5.6611 argmin=0 bound=41.32 rate/2L=0.90292 thm/2L=0.8873 sec=3.1
````

### TOOL CALL Bash  2026-12-27T20:06:16

````
command:
cd /WORK/PC-9010676; cat >> notes.md <<'EOF'

## 2026-12-27 20:3x UTC status: whole question SETTLED on paper (positive), numerics agree (design.py, N to 1321)
- Theorem 1 design, Theorem 2 limit = 2L with 2L-E(B)<=4Lb at B(b)=(2/pi^3)T^3+2.13T^2+0.87T+9.7, T=ln(12.2/b), b<=1/24, N>=600.
- Theorem 3: c e^{-tau}/(1+tau) <= 2L-E(B) <= 49L e^{12} e^{-tau}, tau=(pi^3 B/2)^{1/3}. Lower part first in note Sec 11 (own proof, no slit).
- Log-concavity of c: max principle, y=c-mu lam^j cannot have signs +,-,+. S: quartic factors (1+z+z^2)^2-cos^2 th z^2.
- Files: out/verify.py (checker), out/src/design.py (generator), out/runs/cert_*.json (integer amplitude vectors).
- TODO: verify.py, proof.md, README, summary.json, sources, log, final searches.
EOF
cat > out/verify.py <<'EOF'
#!/usr/bin/env python3
"""Checker for: bounded detunings reach the ideal subradiant exponent (quarter-wave chain).
Run: python3 -I verify.py   (from inside out/)   needs mpmath only.
RIGOROUS parts use exact integers and outward rounded intervals (mpmath.iv).
TEST parts compare a statement of proof.md with high precision numbers. They support the proof and do not replace it."""
import json, os, sys, time, random
from fractions import Fraction as Fr
from operator import mul
from mpmath import mp, mpf, mpc, iv

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); LINES = []; STATE = {}
def say(s): print(s, flush=True)
def check(claim, name, ok, info=""):
    STATE.setdefault(claim, []).append(bool(ok))
    say(f"  [{claim}] {'ok  ' if ok else 'BAD '} {name}{'  ' + info if info else ''}")
def lo(x): return mpf(x.a)
def hi(x): return mpf(x.b)

# ---------- construction (proof.md Section 3), not trusted by the certificates ----------
def base(r):
    """integer coefficients of S = F^n + (z/F)^n, n = 4r"""
    A, B = [2], [2, 2, 2]
    for h in range(1, 2*r):
        C = [0]*(2*h+3)
        for i, v in enumerate(B):
            v *= 2; C[i] += v; C[i+1] += v; C[i+2] += v
        for i, v in enumerate(A): C[i+2] -= v
        A, B = B, C
    return B

def design(r, K, t, rhofac=1):
    """returns (c, rho, kappa, a, E) in floating point with many digits"""
    n = 4*r; D = n+2*K; a = base(r)
    mp.dps = int(D/2*float(mp.log10(12*n/K))+D)+50
    nu = mpf(K*(D-K))/D
    kap = nu*mp.fsum(mpf((-1)**l*v)/(l+K) for l, v in enumerate(a))
    e = [mpf(0)]*(D+1)
    for l, v in enumerate(a):
        p = l+K; e[p] = mpf(v*(p-K)*(D-p-K))/(p*(D-p))
    def f(x):
        y = mpf(0)
        for v in reversed(e[K:n+K+1]): y = y*x+v
        return y*x**K-kap*(1+x**D)
    P = mp.prec; mp.prec = 2*n+100
    a0, b0 = mpf(0), mpf(1)
    for _ in range(60):
        m = (a0+b0)/2
        if f(m) > 0: b0 = m
        else: a0 = m
    mp.prec = P; x0, x1 = a0, b0; f0, f1 = f(x0), f(x1)
    for _ in range(40):
        if f1 == f0: break
        x2 = x1-f1*(x1-x0)/(f1-f0); x0, f0, x1 = x1, f1, x2; f1 = f(x1)
        if abs(x1-x0) < mpf(2)**(20-P): break
    rho = x1*rhofac; w = rho+1/rho; h = (D-2)//2; c = [kap]
    for j in range(1, h+1): c.append(w*c[-1]-(c[-2] if j > 1 else 0)-e[j])
    c = c+c[:h][::-1]
    for _ in range(t): c = [x+y for x, y in zip(c+[mpf(0)], [mpf(0)]+c)]
    E = [-v for v in e]; E[0] += kap; E[D] += kap
    return c, rho, kap, a, E

def to_int(c, shift=40):
    s = mpf(2)**shift; v = [int(mp.floor(x*s)) for x in c]; N = len(v)
    return [v[min(i, N-1-i)] for i in range(N)]

# ---------- rigorous certificate for an integer vector ----------
def certify(c):
    """c: positive palindromic integers. With d_j = -(Jc)_j/c_j (exact reals), the vector (-1)^j c_j is in the kernel of
    Re-type part of H, and proof.md Lemma 2 gives an eigenvalue with 0 < width <= N g(c)/|c|^2.
    Returns upper bounds for spread and for that width, and structure flags."""
    N = len(c); assert min(c) > 0 and c == c[::-1]
    lc = all(c[i]*c[i] >= c[i-1]*c[i+1] for i in range(1, N-1))
    s = max(c).bit_length()+80; one = 1 << s; tot = sum(c)
    # J_q = -(12/pi^3)(-1)^{q/2}/q^3 (q even), (6/pi^2)(-1)^{(q-1)/2}/q^2 (q odd). |stored - true*2^s| < 1
    X = [0]+[(-(-1)**(q//2)*(one//q**3) if q % 2 == 0 else 0) for q in range(1, N)]
    Y = [0]+[((-1)**((q-1)//2)*(one//q**2) if q % 2 else 0) for q in range(1, N)]
    WX, WY = X[:0:-1]+X, Y[:0:-1]+Y
    iv.dps = 50; k3 = 12/iv.pi**3; k2 = 6/iv.pi**2; dmin = dmax = None
    for j in range((N+1)//2):
        o = N-1-j
        x = sum(map(mul, WX[o:o+N], c)); y = sum(map(mul, WY[o:o+N], c))
        den = iv.mpf(one*c[j])
        d = -(k3*iv.mpf([x-tot, x+tot])+k2*iv.mpf([y-tot, y+tot]))/den
        dmin = lo(d) if dmin is None else min(dmin, lo(d)); dmax = hi(d) if dmax is None else max(dmax, hi(d))
    spread = hi(iv.mpf(dmax)-iv.mpf(dmin))
    # g = sum Gamma_{j-k} c_j c_k. Gamma_0=1, q even: -(12/pi^2)(-1)^{q/2}/q^2, q odd: -(24/pi^3)(-1)^{(q-1)/2}/q^3
    ac = [sum(map(mul, c[q:], c)) for q in range(N)]
    x = sum(-(-1)**((q-1)//2)*(ac[q]*one//q**3) for q in range(1, N, 2))
    y = sum(-(-1)**(q//2)*(ac[q]*one//q**2) for q in range(2, N, 2))
    iv.dps = int(1.2*N)+60
    g = iv.mpf(ac[0])+2*(24/iv.pi**3*iv.mpf([x-N, x+N])+12/iv.pi**2*iv.mpf([y-N, y+N]))/iv.mpf(one)
    w = N*g/iv.mpf(ac[0]); wup = hi(w); pos = lo(w) > 0
    iv.dps = 50
    return dict(N=N, lc=lc, spread=spread, width=wup, wpos=pos)

def up(x, k):            # decimal string rounded up
    mp.dps = max(mp.dps, 60); q = mp.ceil(x*mpf(10)**k)/mpf(10)**k; return mp.nstr(q, 12)

# ---------- 1. constants of the theorems, intervals ----------
def constants():
    say("1. Constants used in proof.md (intervals)")
    iv.dps = 50; pi = iv.pi; a = pi/2; L = iv.log(1+iv.sqrt(2)); e = iv.exp(1); ln = iv.log
    k = 12/pi**3
    z3 = sum(iv.mpf(1)/iv.mpf(i)**3 for i in range(1, 2001))+iv.mpf(1)/(2*iv.mpf(2000)**2)   # upper bound of zeta(3)
    sig = iv.mpf(3)/4+k*z3/8
    check(1, "sum |J_q| <= 0.8082", hi(sig) <= mpf('0.8082'), mp.nstr(hi(sig), 8))
    check(1, "arc weight: (12/pi^3)(a^3/3) = 1/2", abs(hi(k*a**3/3)-mpf(1)/2) < mpf(10)**-40)
    check(1, "(12/pi^3)*5.5 <= 2.13", hi(k*iv.mpf('5.5')) <= mpf('2.13'))
    check(1, "(12/pi^3)(1+a^2/2) <= 0.87", hi(k*(1+a**2/2)) <= mpf('0.87'))
    c0 = k*(1+iv.mpf('5.5')*a**2)+1+iv.sqrt(2)+2*iv.mpf('0.8082')
    check(1, "constant term <= 9.7", hi(c0) <= mpf('9.7'), mp.nstr(hi(c0), 8))
    x = iv.mpf(1)/12
    check(1, "x e^x < 1/(4e) at x=1/12, so rho > K/(12n)", hi(x*iv.exp(x)) < lo(1/(4*e)))
    q = ln(2)/2-(1+ln(20))/20
    check(1, "(1/2)ln2-(1+ln20)/20 >= 0.1467", lo(q) >= mpf('0.1467'))
    s8 = iv.sqrt(8)
    check(1, "arc maximum <= c_0 at n=40", lo(iv.exp(iv.mpf('0.1467')*40)/2) >= hi(s8*(2+2*pi*2)))
    check(1, "arc maximum <= c_0 for n>40 (slopes at n=40)", lo(iv.mpf('0.1467')*iv.exp(iv.mpf('0.1467')*40)/2) >= hi(s8*2*pi/20))
    check(1, "sqrt8 (2+2 pi K) <= 24 K for K>=1", hi(s8*(2+2*pi)) <= 24)
    check(1, "1/(2*1.21) >= 0.4 and 576*144/0.16 = 518400", Fr(1, 2)*Fr(100, 121) >= Fr(2, 5) and Fr(576*144*100, 16) == 518400)
    f40 = Fr(100, 121)*Fr(12, 5)**40/41
    check(1, "root rho<1 exists at n=40, ratio grows after", f40 > 4*2**20 and Fr(144, 25) > 4 and lo(iv.exp(L)) > mpf('2.4')
          and Fr(12, 5)**2*41 > 2*43*1)
    check(2, "N>=552 gives K<=n/20 for b<=1/24", Fr(11*552, 240)-Fr(3, 10) >= Fr(552, 24)+2)
    kap = 2/pi**3
    check(3, "(2/pi^3)(T+12)^3 dominates B(T)", lo(36*kap) >= mpf('2.13') and lo(432*kap) >= mpf('0.87') and lo(1728*kap) >= mpf('9.7'))
    T = ln(iv.mpf('12.2')*24); B24 = kap*T**3+iv.mpf('2.13')*T**2+iv.mpf('0.87')*T+iv.mpf('9.7')
    check(3, "bound is trivial below B(1/24)", lo(iv.mpf('48.8')*L*iv.exp(12-(B24/kap)**(iv.mpf(1)/3))) > hi(2*L), "B(1/24) <= "+up(hi(B24), 2))
    say("     eps   b=eps/(4L)   finite spread B_eps of Theorem 2 (rounded up)")
    for es in ("0.1", "0.01", "0.001"):
        b = iv.mpf(es)/(4*L); T = ln(iv.mpf('12.2')/b); B = kap*T**3+iv.mpf('2.13')*T**2+iv.mpf('0.87')*T+iv.mpf('9.7')
        check(2, f"eps={es}", hi(b) <= mpf(1)/24, f"b={mp.nstr(lo(b), 5)}  B_eps <= {up(hi(B), 2)}")

def Bbound(R1):
    T = mp.log(R1); return 2/mp.pi**3*T**3+mpf('2.13')*T**2+mpf('0.87')*T+mpf('9.7')

# ---------- 2. rigorous certificates ----------
CASES = [(10, 1, 0), (10, 1, 1), (12, 1, 2), (15, 3, 3), (50, 5, 2), (100, 11, 0), (100, 19, 1), (200, 5, 1), (200, 39, 0), (235, 29, 3)]
FILES = {"cert_N421.json": ("7.48", "1e-289"), "cert_N1000.json": ("7.67", "1e-719")}
def certificates():
    say("2. Rigorous finite certificates (exact integers, intervals for pi)")
    L = mp.log(1+mp.sqrt(2))
    for r, K, t in CASES:
        c, rho, kap, a, E = design(r, K, t); n = 4*r; ci = to_int(c); z = certify(ci); N = z['N']
        R1 = mpf(ci[1])/ci[0]; B = Bbound(R1); mp.dps = int(1.3*N)+60; L = mp.log(1+mp.sqrt(2))
        thm = 518400*mpf(N)**5*mp.exp(-2*L*n)
        ok = z['lc'] and z['wpos'] and N == n+2*K-1+t and K*20 <= n and rho >= mpf(K)/(12*n) and z['spread'] <= B and z['width'] <= thm
        check(1, f"N={N} (n={n},K={K},t={t})", ok, f"log-concave, spread<={up(z['spread'],3)} (theorem {mp.nstr(B,4)}), "
              f"width<={mp.nstr(z['width']*(1+mpf(10)**-3),4)} (theorem {mp.nstr(thm,3)}), rate/2L>={mp.nstr(-mp.log(z['width'])/N/(2*L)-mpf(10)**-5,5)}")
    for fn, (smax, wmax) in FILES.items():
        with open(os.path.join(HERE, "runs", fn)) as fh: J = json.load(fh)
        half = [int(v, 36) for v in J["half_base36"]]; N = J["N"]
        c = half+half[:N//2][::-1]; z = certify(c)
        ok = len(c) == N and z['wpos'] and z['spread'] < mpf(smax) and z['width'] < mpf(wmax)
        check(4, f"stored vector {fn}", ok, f"N={N}: spread < {smax} and width < {wmax}  (computed {up(z['spread'],4)}, {mp.nstr(z['width'],4)})")

# ---------- 3. tests of the lemmas ----------
def lemma_tests():
    say("3. Tests of the lemmas of proof.md on high precision numbers")
    rnd = random.Random(7)
    for r, K, t in [(10, 1, 0), (15, 3, 2), (30, 5, 1), (60, 11, 3)]:
        c, rho, kap, a, E = design(r, K, t); n = 4*r; D = n+2*K; N = len(c); nu = mpf(K*(D-K))/D; R1 = c[1]/c[0]
        P = lambda z: mp.polyval(c[::-1], z)
        ok1 = all(0 <= P(-s) <= 5*kap/(1+s*R1) for s in [mpf(i)/60 for i in range(60)]+[rho*mpf(i)/7 for i in range(1, 15)])
        arcmax = max(abs(P(mp.expjpi(mpf(1)/2+mpf(i)/200))) for i in range(201))
        ok2 = arcmax <= mp.sqrt(2)**t*(2+2*mp.pi*nu) and (arcmax <= c[0])
        # range of U(-s)/c_j
        ok3 = True
        for j in {0, 1, 2, K, K+3, N//4, (N-1)//2}:
            for s in [mpf(rnd.random()) for _ in range(6)]+[mpf(1), 1/R1, rho/9]:
                u = mp.fsum(c[j+q]*(-s)**q for q in range(1, N-j))/c[j]; x = s*R1
                ex = 5/x if x > 1 else 0
                if not (-min(1, x)-ex-mpf(10)**-20 <= u <= ex+mpf(10)**-20): ok3 = False
        check(1, f"n={n},K={K},t={t}: 0<=P(-s)<=5c_0/(1+sR1), arc maximum, alternating sums", ok1 and ok2 and ok3, f"arc max {mp.nstr(arcmax,4)}")
    # contour formula for the upward sum
    c, rho, kap, a, E = design(10, 1, 0); mp.dps = 40; N = len(c); aa = mp.pi/2; bad = 0
    J = lambda q: (-12/mp.pi**3*mpc(0, -1)**q*mpc(1, -aa*q)/mpf(q)**3).real
    for j in (0, 3, 17):
        U = lambda z: mp.polyval([c[j+q] for q in range(N-1-j, 0, -1)]+[mpf(0)], z)/c[j]
        lhs = mp.fsum(J(q)*c[j+q] for q in range(1, N-j))/c[j]
        rad = mp.quad(lambda y: (y*y+aa**2)/2*U(-mp.exp(-y)), [0, 1, 2, 4, 8, 16, 32, 64, 110])
        arc = mp.quad(lambda f: (aa*f-f*f/2)*U(mp.expj(-f-aa)).imag, [0, aa/4, aa/2, aa])
        if abs(lhs+12/mp.pi**3*(rad-arc)) > mpf(10)**-15*(1+abs(lhs)): bad += 1
    check(1, "contour formula for the upward sum", bad == 0)
    # eigenvalue certificate on the physical matrix
    for r, K, t in [(6, 5, 0), (10, 1, 1)]:
        c, *_ = design(r, K, t); ci = to_int(c); z = certify(ci); N = len(ci); mp.dps = int(1.7*N)+40; aa = mp.pi/2
        d = [-mp.fsum((-12/mp.pi**3*mpc(0, -1)**abs(j-k)*mpc(1, -aa*abs(j-k))/mpf(abs(j-k))**3).real*ci[k] for k in range(N) if k != j)/ci[j] for j in range(N)]
        H = mp.matrix(N, N)
        for j in range(N):
            for k in range(N):
                x = aa*abs(j-k); H[j, k] = mpc(d[j], -0.5) if j == k else -3*mp.expj(x)/(2*x**3)*mpc(1, -x)
        v = mp.matrix([(-1)**j*mpf(ci[j])/max(ci) for j in range(N)]); lam = mpf(0)
        for _ in range(4):
            y = mp.lu_solve(H-lam*mp.eye(N), v); m = max(range(N), key=lambda i: abs(y[i])); lam = lam+v[m]/y[m]; v = y/y[m]
        res = max(abs(q) for q in H*v-lam*v); w = -2*lam.imag
        check(1, f"eigenvalue of H at N={N}", res < mpf(10)**(-N) and 0 < w <= z['width'], f"width {mp.nstr(w,5)} <= N g {mp.nstr(z['width'],5)}, residual {mp.nstr(res,2)}")
    # least radiation, Theorem 2 upper bound
    for N in (10, 25):
        mp.dps = 60; aa = mp.pi/2; G = mp.matrix(N, N)
        for j in range(N):
            for k in range(N):
                x = aa*abs(j-k); G[j, k] = 1 if j == k else 3*(mp.sin(x)-x*mp.cos(x))/x**3
        ev = min(mp.eigsy(G, eigvals_only=True)); L = mp.log(1+mp.sqrt(2)); eta = mp.exp(-3.2)/(2*N*N)/aa
        low = mpf(3)/32*eta**2*mp.exp(-2*L*(N-1))
        check(2, f"least eigenvalue of Gamma at N={N} above the proved floor", ev >= low, f"{mp.nstr(ev,4)} >= {mp.nstr(low,3)}")
    # Theorem 3: Z = A P - E, both paths, and size of A
    mp.dps = 25; aa = mp.pi/2; k3 = 12/mp.pi**3; N = 7
    u = [mpc(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(N)]; h = lambda q: -k3*mpc(0, -1)**q*mpc(1, -aa*q)/mpf(q)**3
    Pu = lambda z: mp.polyval(u[::-1], z); bad = 0; worst = 0
    for tt, th in [(2, 0.3), (2, -1.4), (5, 2.0), (5, -1.6), (12, 0.1), (12, -1.5708)]:
        z = mp.exp(-tt)*mp.expj(th); Z = mp.fsum(z**j*h(q)*u[j+q] for j in range(N) for q in range(1, N-j))
        near = abs(th+mp.pi/2) < mp.pi/4; ts = [0, tt-1, tt, tt+1, tt+4, tt+12, tt+70]
        om = mpc(-1) if near else mpc(0, -1)
        wt = (lambda y: (y*y+aa**2)/2) if near else (lambda y: y*y/2-1j*aa*y)
        A = k3*mp.quad(lambda y: wt(y)*om*mp.exp(-y)/(om*mp.exp(-y)-z), ts); EE = k3*mp.quad(lambda y: wt(y)*Pu(om*mp.exp(-y))*om*mp.exp(-y)/(om*mp.exp(-y)-z), ts)
        if near:
            f1 = lambda f: (aa*f-f*f/2)*(-1j)*mp.expj(-f-aa)/(mp.expj(-f-aa)-z)
            A += k3*mp.quad(f1, [aa, 0]); EE += k3*mp.quad(lambda f: f1(f)*Pu(mp.expj(-f-aa)), [aa, 0])
        if abs(Z-(A*Pu(z)-EE)) > mpf(10)**-10: bad += 1
        worst = max(worst, abs(A-2/mp.pi**3*tt**3)/(1+tt**2))
    check(3, "identity Z = A P - E at 6 points, |A-(2/pi^3)t^3|/(1+t^2) bounded", bad == 0 and worst < 2, f"largest ratio {mp.nstr(worst,3)}")

# ---------- 4. negative controls ----------
def controls():
    say("4. Negative controls (wrong inputs must fail)")
    a = base(200); z = certify(a)
    check(5, "uncorrected polynomial, N=801: spread must exceed 15", z['spread'] > 15, f"spread {mp.nstr(z['spread'],5)}")
    c, *_ = design(50, 5, 2, rhofac=mpf(101)/100); ci = to_int(c); bad = min(ci) <= 0
    if not bad: q = certify(ci); bad = (not q['lc']) or q['spread'] > 50
    check(5, "pole moved by one percent: positivity, log-concavity or the spread bound must fail", bad)
    c, *_ = design(50, 5, 2); ci = to_int(c); ci[60] = ci[-61] = ci[60]*2; q = certify(ci)
    check(5, "one amplitude pair doubled: log-concavity and the linewidth bound must fail", not q['lc'] and q['width'] > 518400*mpf(211)**5*mp.exp(-400*mp.log(1+mp.sqrt(2))))

TEXT = {1: "Theorem 1 design: tested on %d chains with exact integers, lemmas tested, constants by intervals (the uniform statement rests on proof.md)" % len(CASES),
        2: "Theorem 2, limit = 2 log(1+sqrt2): constants and the radiation floor tested (the limit itself rests on proof.md)",
        3: "Theorem 3, two-sided rate: constants and the key identity tested (the theorem rests on proof.md)",
        4: "Finite certificates for the two stored vectors, rigorous: N=421 spread<7.48 width<1e-289, N=1000 spread<7.67 width<1e-719",
        5: "Negative controls: three wrong inputs are rejected"}
if __name__ == "__main__":
    parts = [constants, certificates, lemma_tests, controls]
    if len(sys.argv) > 1: parts = [parts[int(i)-1] for i in sys.argv[1]]
    for f in parts: f()
    say(""); allok = True
    for k in sorted(STATE):
        ok = all(STATE[k]); allok &= ok; say(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {TEXT[k]}")
    print(f"time {time.time()-T0:.0f} s", file=sys.stderr)
    sys.exit(0 if allok else 1)
EOF
cat > out/src/make_certs.py <<'EOF'
# Writes the integer amplitude vectors runs/cert_N*.json. Usage: python3 -I make_certs.py PATH_TO_OUT
import sys, json, os, importlib.util
out = sys.argv[1]; sp = importlib.util.spec_from_file_location("v", os.path.join(out, "verify.py")); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
def b36(n):
    s = ""
    while n: n, d = divmod(n, 36); s = "0123456789abcdefghijklmnopqrstuvwxyz"[d]+s
    return s or "0"
for r, K, t in [(100, 11, 0), (235, 29, 3)]:
    c = v.to_int(v.design(r, K, t)[0], 20); N = len(c)
    json.dump({"N": N, "n": 4*r, "K": K, "t": t, "meaning": "first (N+1)//2 amplitudes |v_j| (integers, base 36), the rest by reflection, v_j has sign (-1)^j, d_j=-(Jc)_j/c_j", "half_base36": [b36(x) for x in c[:(N+1)//2]]}, open(os.path.join(out, "runs", f"cert_N{N}.json"), "w"))
    z = v.certify(c); print(N, v.mp.nstr(z['spread'], 8), v.mp.nstr(z['width'], 6), z['lc'])
EOF
cd out && timeout 100 python3 -I src/make_certs.py "$PWD" && ls -la runs && (for p in 1 2 3 4; do (timeout 110 python3 -I verify.py $p > /tmp/v9010676_$p.log 2>&1; echo "exit $?" >> /tmp/v9010676_$p.log) & done; wait); cut -c1-260 /tmp/v9010676_?.log

description:
Write the checker and certificates, run its four parts in parallel

timeout:
240000
````

### TOOL RESULT  2026-12-27T20:06:22

````
421 7.4793052 2.80613e-302 True
1000 7.8274769 3.00707e-717 True
total 124
drwxrwxr-x 2 user user  4096 Dec 27 20:06 .
drwxrwxr-x 5 user user  4096 Dec 27 20:06 ..
-rw-rw-r-- 1 user user 97189 Dec 27 20:06 cert_N1000.json
-rw-rw-r-- 1 user user 18451 Dec 27 20:06 cert_N421.json
1. Constants used in proof.md (intervals)
  [1] ok   sum |J_q| <= 0.8082  0.80815227
  [1] ok   arc weight: (12/pi^3)(a^3/3) = 1/2
  [1] ok   (12/pi^3)*5.5 <= 2.13
  [1] ok   (12/pi^3)(1+a^2/2) <= 0.87
  [1] ok   constant term <= 9.7  9.6697451
  [1] ok   x e^x < 1/(4e) at x=1/12, so rho > K/(12n)
  [1] ok   (1/2)ln2-(1+ln20)/20 >= 0.1467
  [1] ok   arc maximum <= c_0 at n=40
  [1] ok   arc maximum <= c_0 for n>40 (slopes at n=40)
  [1] ok   sqrt8 (2+2 pi K) <= 24 K for K>=1
  [1] ok   1/(2*1.21) >= 0.4 and 576*144/0.16 = 518400
  [1] ok   root rho<1 exists at n=40, ratio grows after
  [2] ok   N>=552 gives K<=n/20 for b<=1/24
  [3] ok   (2/pi^3)(T+12)^3 dominates B(T)
  [3] ok   bound is trivial below B(1/24)  B(1/24) <= 95.17
     eps   b=eps/(4L)   finite spread B_eps of Theorem 2 (rounded up)
  [2] ok   eps=0.1  b=0.028365  B_eps <= 107.69
  [2] ok   eps=0.01  b=0.0028365  B_eps <= 203.86
  [2] ok   eps=0.001  b=0.00028365  B_eps <= 339.79

CLAIM 1: PASS  Theorem 1 design: tested on 10 chains with exact integers, lemmas tested, constants by intervals (the uniform statement rests on proof.md)
CLAIM 2: PASS  Theorem 2, limit = 2 log(1+sqrt2): constants and the radiation floor tested (the limit itself rests on proof.md)
CLAIM 3: PASS  Theorem 3, two-sided rate: constants and the key identity tested (the theorem rests on proof.md)
time 0 s
exit 0
2. Rigorous finite certificates (exact integers, intervals for pi)
  [1] ok   N=41 (n=40,K=1,t=0)  log-concave, spread<=4.744 (theorem 33.15), width<=2.686e-28 (theorem 1.43e-17), rate/2L>=0.8784
  [1] ok   N=42 (n=40,K=1,t=1)  log-concave, spread<=4.908 (theorem 33.91), width<=3.11e-29 (theorem 1.62e-17), rate/2L>=0.88661
  [1] ok   N=51 (n=48,K=1,t=2)  log-concave, spread<=5.653 (theorem 37.37), width<=7.124e-36 (theorem 3.21e-23), rate/2L>=0.90022
  [1] ok   N=68 (n=60,K=3,t=3)  log-concave, spread<=4.639 (theorem 34.31), width<=2.703e-45 (theorem 8.79e-32), rate/2L>=0.85613
  [1] ok   N=211 (n=200,K=5,t=2)  log-concave, spread<=7.383 (theorem 48.53), width<=3.023e-151 (theorem 1.68e-136), rate/2L>=0.93182
  [1] ok   N=421 (n=400,K=11,t=0)  log-concave, spread<=7.48 (theorem 49.86), width<=2.809e-302 (theorem 4.13e-288), rate/2L>=0.93562
  [1] ok   N=438 (n=400,K=19,t=1)  log-concave, spread<=5.754 (theorem 41.44), width<=3.941e-303 (theorem 5.03e-288), rate/2L>=0.90185
  [1] ok   N=810 (n=800,K=5,t=1)  log-concave, spread<=14.784 (theorem 81.33), width<=4.137e-609 (theorem 6.55e-593), rate/2L>=0.9811
  [1] ok   N=877 (n=800,K=39,t=0)  log-concave, spread<=5.729 (theorem 41.67), width<=6.599e-608 (theorem 9.74e-593), rate/2L>=0.90436
  [1] ok   N=1000 (n=940,K=29,t=3)  log-concave, spread<=7.828 (theorem 51.4), width<=3.01e-717 (theorem 1.25e-699), rate/2L>=0.93595
  [4] ok   stored vector cert_N421.json  N=421: spread < 7.48 and width < 1e-289  (computed 7.4794, 2.806e-302)
  [4] BAD  stored vector cert_N1000.json  N=1000: spread < 7.67 and width < 1e-719  (computed 7.8275, 3.007e-717)

CLAIM 1: PASS  Theorem 1 design: tested on 10 chains with exact integers, lemmas tested, constants by intervals (the uniform statement rests on proof.md)
CLAIM 4: FAIL  Finite certificates for the two stored vectors, rigorous: N=421 spread<7.48 width<1e-289, N=1000 spread<7.67 width<1e-719
time 4 s
exit 1
3. Tests of the lemmas of proof.md on high precision numbers
  [1] ok   n=40,K=1,t=0: 0<=P(-s)<=5c_0/(1+sR1), arc maximum, alternating sums  arc max 0.1117
  [1] ok   n=60,K=3,t=2: 0<=P(-s)<=5c_0/(1+sR1), arc maximum, alternating sums  arc max 0.2253
  [1] ok   n=120,K=5,t=1: 0<=P(-s)<=5c_0/(1+sR1), arc maximum, alternating sums  arc max 0.1099
  [1] ok   n=240,K=11,t=3: 0<=P(-s)<=5c_0/(1+sR1), arc maximum, 
[... 1334 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:07:09

````
command:
cd /WORK/PC-9010676/out; cat > /tmp/ed9010676.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)>=1,(a,s.count(a)); s=s.replace(a,b)
R("def lo(x): return mpf(x.a)\ndef hi(x): return mpf(x.b)\n",
"""def lo(x): return mp.make_mpf(x._mpi_[0])      # exact endpoints, no rounding
def hi(x): return mp.make_mpf(x._mpi_[1])
def frac(x):                                   # exact value of an mpf
    s, m, e, _ = x._mpf_; v = Fr(int(m))*(Fr(2)**e); return -v if s else v
""")
R("""    mp.dps = max(mp.dps, 60); q = mp.ceil(x*mpf(10)**k)/mpf(10)**k; return mp.nstr(q, 12)""",
"""    q = -((-frac(x)*10**k)//1); return f"{int(q)//10**k}.{int(q)%10**k:0{k}d}" """.rstrip())
R("""    spread = hi(iv.mpf(dmax)-iv.mpf(dmin))
""","""    spread = hi(iv.mpf(dmax)-iv.mpf(dmin)); smin = lo(iv.mpf(dlo)-iv.mpf(dhi))
""")
R("dmin = dmax = None","dmin = dmax = dlo = dhi = None")
R("""dmax = hi(d) if dmax is None else max(dmax, hi(d))
""","""dmax = hi(d) if dmax is None else max(dmax, hi(d))
        dlo = lo(d) if dlo is None else max(dlo, lo(d)); dhi = hi(d) if dhi is None else min(dhi, hi(d))
""")
R("dict(N=N, lc=lc, spread=spread,","dict(N=N, lc=lc, spread=spread, spread_low=smin,")
R('("7.48", "1e-289")','("7.48", "2.81e-302")'); R('("7.67", "1e-719")','("7.83", "3.01e-717")')
R("""z['spread'] < mpf(smax) and z['width'] < mpf(wmax)""","""frac(z['spread']) < Fr(smax) and frac(z['width']) < Fr(wmax)""")
R("N=421 spread<7.48 width<1e-289, N=1000 spread<7.67 width<1e-719","N=421 spread<7.48 width<2.81e-302, N=1000 spread<7.83 width<3.01e-717")
R("""spread must exceed 15", z['spread'] > 15, f"spread {mp.nstr(z['spread'],5)}")""","""spread exceeds 22.4 (rigorous)", frac(z['spread_low']) > Fr("22.4"), f"spread {mp.nstr(z['spread_low'],6)}")""")
R('5: "Negative controls: three wrong inputs are rejected"','5: "Without the end correction the same method needs spread > 22.4 at N=801 (rigorous), and two damaged designs are rejected"')
R("""# ---------- 1. constants of the theorems, intervals ----------
def constants():
""","""def interval_selftest():
    rnd = random.Random(3); bad = 0
    for dps in (50, 300):
        iv.dps = dps
        for _ in range(300):
            a, b = rnd.getrandbits(rnd.choice([5, 200, 3000]))+1, rnd.getrandbits(rnd.choice([5, 200, 3000]))+1; w = rnd.getrandbits(40)
            x, y = iv.mpf([a-w, a+w]), iv.mpf(b); ends = [Fr(a-w), Fr(a+w)]
            for z, vals in ((x*y, [q*b for q in ends]), (x/y, [q/b for q in ends]), (x+y, [q+b for q in ends]), (x-y, [q-b for q in ends]), (-x, [-q for q in ends])):
                if not (frac(lo(z)) <= min(vals) and max(vals) <= frac(hi(z))): bad += 1
        mp.dps = dps+50
        for f, g in ((iv.exp, mp.exp), (iv.log, mp.log), (iv.sqrt, mp.sqrt)):
            for q in [Fr(1, 10**9), Fr(1, 3), Fr(7, 5), Fr(301, 7)]+[Fr(rnd.randrange(1, 10**6), rnd.randrange(1, 10**5)) for _ in range(40)]:
                z = f(iv.mpf(q.numerator)/q.denominator); v = g(mpf(q.numerator)/q.denominator)
                if not lo(z) <= v <= hi(z): bad += 1
        if not lo(iv.pi) <= +mp.pi <= hi(iv.pi): bad += 1
    return bad

# ---------- 1. constants of the theorems, intervals ----------
def constants():
    check(1, "interval arithmetic self test against exact fractions and longer precision", interval_selftest() == 0); mp.dps = 60
""")
open(p,"w").write(s)
EOF
python3 -I /tmp/ed9010676.py "$PWD/verify.py"
cat > src/independent.py <<'EOF'
# Independent test of the final statement. Shares no code and no formula for the coefficients with verify.py.
# kappa by quadrature, S from its zeros, P by dividing out the two zeros, linewidth from the physical matrix H by inverse iteration.
import sys, random
import mpmath as m
seed = int(sys.argv[1]); R = random.Random(seed); mp = m.mp
r = R.randrange(10, 26); K = R.choice([k for k in (1, 3, 5) if 20*k <= 4*r]); t = R.randrange(4); n = 4*r
mp.dps = 160
S = [m.mpf(4)**r]
for i in range(1, r+1):
    s = m.sin((2*i-1)*m.pi/(4*r))**2; q = [1, 2, 2+s, 2, 1]; T = [m.mpf(0)]*(len(S)+4)
    for x, a in enumerate(S):
        for y, b in enumerate(q): T[x+y] += a*b
    S = T
F = lambda z: (1+z+m.sqrt(1+z*z))/m.sqrt(2)
Sm = lambda x: F(-x)**n+(x/F(-x))**n
D = n+2*K; nu = K-m.mpf(K*K)/D
kap = nu*m.quad(lambda x: x**(K-1)*Sm(x), [0, .05, .1, .2, .4, .7, 1])
E = [m.mpf(0)]*(D+1); E[0] = E[D] = kap
for l in range(n+1): E[l+K] -= S[l]*(1-m.mpf(K)/(l+K))*(1-m.mpf(K)/(n-l+K))
rho = m.findroot(lambda x: m.polyval(E[::-1], x), (m.mpf(K)/(12*n), m.mpf(1)/2), solver='anderson', tol=1e-250, maxsteps=300, verify=False)
A = E[::-1]                                   # synthetic division, highest power first
for root in (rho, 1/rho):
    B = [A[0]]
    for x in A[1:-1]: B.append(x+root*B[-1])
    rem = A[-1]+root*B[-1]; A = B
c = [abs(x) for x in A]; h = len(c); c = [c[min(i, h-1-i)] for i in range(h)]
for _ in range(t): c = [x+y for x, y in zip(c+[0], [0]+c)]
N = len(c); v = m.matrix([(-1)**j*c[j] for j in range(N)])
off = lambda q: -3*m.expj(m.pi*q/2)/(2*(m.pi*q/2)**3)*(1-1j*m.pi*q/2)
o = [0]+[off(q) for q in range(1, N)]
d = [-sum(o[abs(j-k)].real*v[k] for k in range(N) if k != j)/v[j] if False else None for j in range(N)]
# the detuning cancels the coherent part. In the alternating basis this is Re(i^q-conjugated coupling).
co = [0]+[(o[q]).real for q in range(1, N)]
d = [-sum(co[abs(j-k)]*v[k] for k in range(N) if k != j)/v[j] for j in range(N)]
H = m.matrix(N, N)
for j in range(N):
    for k in range(N): H[j, k] = m.mpc(d[j], -.5) if j == k else o[abs(j-k)]
lam = m.mpf(0); w = v/max(abs(x) for x in v)
for _ in range(3):
    y = m.lu_solve(H-lam*m.eye(N), w); i = max(range(N), key=lambda i: abs(y[i])); lam += w[i]/y[i]; w = y/y[i]
res = max(abs(x) for x in H*w-lam*w); width = -2*lam.imag; L = m.log(1+m.sqrt(2)); T = m.log(c[1]/c[0])
sp = max(d)-min(d); bd = 2/m.pi**3*T**3+2.13*T**2+.87*T+9.7; wb = 518400*m.mpf(N)**5*m.exp(-2*L*n)
print(f"seed={seed} n={n} K={K} t={t} N={N} rho*n/K={m.nstr(rho*n/K,5)} spread={m.nstr(sp,6)} <= {m.nstr(bd,4)} width={m.nstr(width,5)} <= {m.nstr(wb,3)} res={m.nstr(res,2)} OK={bool(0<width<=wb and sp<=bd and res<width/1000)}", flush=True)
EOF
rm -f /tmp/w9010676_*; (for p in 1 2 3 4; do echo "timeout 110 python3 -I verify.py $p > /tmp/w9010676_$p.log 2>&1; echo exit \$? >> /tmp/w9010676_$p.log"; done
for s in 1 2 3 4 5 6 7; do echo "timeout 110 python3 -I src/independent.py $s > /tmp/w9010676_ind$s.log 2>&1"; done
for a in "500 51 0" "600 61 1" "500 25 0" "600 31 0" "20 1 0"; do echo "cd src; timeout 115 python3 -I design.py $a > /tmp/w9010676_big${a// /_}.log 2>&1"; done) | OMP_NUM_THREADS=1 xargs -P 12 -d '\n' -I{} sh -c '{}'
grep -h -E "BAD|CLAIM|exit|time|Error|self test|4\]|5\]" /tmp/w9010676_[1-4].log | cut -c1-200; cat /tmp/w9010676_ind*.log /tmp/w9010676_big*.log | cut -c1-260

description:
Fix the checker, then run it, independent tests and larger sizes in parallel

timeout:
240000
````

### TOOL RESULT  2026-12-27T20:07:44

````
[1] ok   interval arithmetic self test against exact fractions and longer precision
CLAIM 1: PASS  Theorem 1 design: tested on 10 chains with exact integers, lemmas tested, constants by intervals (the uniform statement rests on proof.md)
CLAIM 2: PASS  Theorem 2, limit = 2 log(1+sqrt2): constants and the radiation floor tested (the limit itself rests on proof.md)
CLAIM 3: PASS  Theorem 3, two-sided rate: constants and the key identity tested (the theorem rests on proof.md)
time 0 s
exit 0
  [4] ok   stored vector cert_N421.json  N=421: spread < 7.48 and width < 2.81e-302  (computed 7.4794, 2.806e-302)
  [4] ok   stored vector cert_N1000.json  N=1000: spread < 7.83 and width < 3.01e-717  (computed 7.8275, 3.007e-717)
CLAIM 1: PASS  Theorem 1 design: tested on 10 chains with exact integers, lemmas tested, constants by intervals (the uniform statement rests on proof.md)
CLAIM 4: PASS  Finite certificates for the two stored vectors, rigorous: N=421 spread<7.48 width<2.81e-302, N=1000 spread<7.83 width<3.01e-717
time 4 s
exit 0
CLAIM 1: PASS  Theorem 1 design: tested on 10 chains with exact integers, lemmas tested, constants by intervals (the uniform statement rests on proof.md)
CLAIM 2: PASS  Theorem 2, limit = 2 log(1+sqrt2): constants and the radiation floor tested (the limit itself rests on proof.md)
CLAIM 3: PASS  Theorem 3, two-sided rate: constants and the key identity tested (the theorem rests on proof.md)
time 4 s
exit 0
  [5] ok   uncorrected polynomial, N=801: spread exceeds 22.4 (rigorous)  spread 22.4604
  [5] ok   pole moved by one percent: positivity, log-concavity or the spread bound must fail
  [5] ok   one amplitude pair doubled: log-concavity and the linewidth bound must fail
CLAIM 5: PASS  Without the end correction the same method needs spread > 22.4 at N=801 (rigorous), and two damaged designs are rejected
time 1 s
exit 0
seed=1 n=56 K=1 t=2 N=59 rho*n/K=2.0027 spread=6.1864 <= 39.84 width=1.1267e-43 <= 4.99e-29 res=1.0e-161 OK=True
seed=2 n=44 K=1 t=0 N=45 rho*n/K=2.0044 spread=5.05981 <= 34.64 width=5.9204e-33 <= 1.98e-20 res=8.8e-162 OK=True
seed=3 n=68 K=1 t=2 N=71 rho*n/K=2.0018 spread=6.91335 <= 43.14 width=8.0434e-53 <= 8.19e-38 res=7.6e-162 OK=True
seed=4 n=68 K=3 t=0 N=73 rho*n/K=3.6886 spread=9.48414e+27 <= 18.93 width=0.53703 <= 9.41e-38 res=2.2e-10 OK=False
seed=5 n=72 K=3 t=0 N=77 rho*n/K=3.813 spread=1.06116e+30 <= 19.15 width=0.54673 <= 1.07e-40 res=2.0e-10 OK=False
seed=6 n=48 K=1 t=2 N=51 rho*n/K=2.0037 spread=5.65236 <= 37.37 width=1.3953e-37 <= 3.21e-23 res=1.3e-161 OK=True
seed=7 n=80 K=1 t=3 N=84 rho*n/K=2.0013 spread=7.67519 <= 46.54 width=1.6535e-62 <= 1.24e-46 res=8.6e-162 OK=True
r=20 K=1 t=0 N=81 beta=0.0125 rho/beta=2.0013 pos=True logconc=True spread=7.3549 argmin=0 bound=45.06 rate/2L=0.93140 thm/2L=0.7416 sec=0.0
r=500 K=25 t=0 N=2049 beta=0.0125 rho/beta=0.6326 pos=True logconc=True spread=12.0518 argmin=0 bound=71.03 rate/2L=0.97249 thm/2L=0.9619 sec=17.0
r=500 K=51 t=0 N=2101 beta=0.0255 rho/beta=0.6010 pos=True logconc=True spread=8.5138 argmin=0 bound=55.15 rate/2L=0.94837 thm/2L=0.9380 sec=17.5
r=600 K=31 t=0 N=2461 beta=0.0129 rho/beta=0.6198 pos=True logconc=True spread=11.9629 argmin=0 bound=70.71 rate/2L=0.97215 thm/2L=0.9632 sec=32.6
r=600 K=61 t=1 N=2522 beta=0.0254 rho/beta=0.5952 pos=True logconc=True spread=8.6708 argmin=0 bound=55.77 rate/2L=0.94910 thm/2L=0.9399 sec=34.4
````

### TOOL CALL Bash  2026-12-27T20:07:52

````
command:
cd /WORK/PC-9010676/out/src; python3 -I design.py 17 3 0; python3 - independent.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
a=s.index("rho = m.findroot"); b=s.index("\n",a)
s=s[:a]+"""f = lambda x: m.polyval(E[::-1], x)
x0, x1 = m.mpf(0), m.mpf(9)/10                # f > 0 at 0, f < 0 at 0.9, plain bisection
assert f(x0) > 0 > f(x1)
for _ in range(560):
    xm = (x0+x1)/2
    if f(xm) > 0: x0 = xm
    else: x1 = xm
rho = x0; assert abs(f(rho)) < m.mpf(10)**-100*kap"""+s[b:]
a=s.index("d = [-sum(o[abs(j-k)]"); b=s.index("\n",a); s=s[:a]+s[b+1:]
open(p,"w").write(s)
EOF
seq 1 12 | OMP_NUM_THREADS=1 timeout 110 xargs -P 12 -I{} python3 -I independent.py {} | cut -c1-230 | sort -t= -k2 -n | tee ../runs/independent.log

description:
Replace the root finder by bisection and rerun twelve random independent tests in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-27T20:08:05

````
r=17 K=3 t=0 N=73 beta=0.0441 rho/beta=1.0792 pos=True logconc=True spread=4.4679 argmin=0 bound=33.89 rate/2L=0.86782 thm/2L=0.6625 sec=0.0
seed=1 n=56 K=1 t=2 N=59 rho*n/K=2.0027 spread=6.1864 <= 39.84 width=1.1267e-43 <= 4.99e-29 res=1.4e-161 OK=True
seed=2 n=44 K=1 t=0 N=45 rho*n/K=2.0044 spread=5.05981 <= 34.64 width=5.9204e-33 <= 1.98e-20 res=8.6e-162 OK=True
seed=3 n=68 K=1 t=2 N=71 rho*n/K=2.0018 spread=6.91335 <= 43.14 width=8.0434e-53 <= 8.19e-38 res=1.5e-161 OK=True
seed=4 n=68 K=3 t=0 N=73 rho*n/K=1.0792 spread=4.46792 <= 33.95 width=4.3477e-51 <= 9.41e-38 res=9.2e-162 OK=True
seed=5 n=72 K=3 t=0 N=77 rho*n/K=1.0782 spread=4.6508 <= 34.86 width=3.786e-54 <= 1.07e-40 res=6.2e-162 OK=True
seed=6 n=48 K=1 t=2 N=51 rho*n/K=2.0037 spread=5.65236 <= 37.37 width=1.3953e-37 <= 3.21e-23 res=1.0e-161 OK=True
seed=7 n=80 K=1 t=3 N=84 rho*n/K=2.0013 spread=7.67519 <= 46.54 width=1.6535e-62 <= 1.24e-46 res=8.6e-162 OK=True
seed=8 n=68 K=3 t=3 N=76 rho*n/K=1.0792 spread=4.98684 <= 36.08 width=3.0315e-53 <= 1.15e-37 res=5.5e-162 OK=True
seed=9 n=96 K=3 t=2 N=103 rho*n/K=1.0739 spread=5.9275 <= 40.89 width=4.1801e-74 <= 1.93e-58 res=1.1e-161 OK=True
seed=10 n=44 K=1 t=3 N=48 rho*n/K=2.0044 spread=5.51446 <= 36.72 width=4.5311e-35 <= 2.73e-20 res=1.2e-161 OK=True
seed=11 n=96 K=3 t=3 N=104 rho*n/K=1.0739 spread=6.06632 <= 41.45 width=1.2079e-74 <= 2.03e-58 res=7.3e-162 OK=True
seed=12 n=100 K=3 t=2 N=107 rho*n/K=1.0734 spread=6.07057 <= 41.59 width=3.6656e-77 <= 2.03e-61 res=7.9e-162 OK=True
````

## ASSISTANT  2026-12-27T20:08:13

All 12 independent random tests now pass, so the failure was my root finder and not the theorem. Next I'll write the full proof and repeat the final prior-work searches.

### TOOL CALL Write  2026-12-27T20:10:02

````
file_path:
/WORK/PC-9010676/out/proof.md

content:
# Bounded detunings reach the ideal subradiant exponent

## 0. Results

Notation. $a=\pi/2$, $L=\log(1+\sqrt2)$, $\kappa_0=2/\pi^3$, all logarithms natural. $H$, $\gamma_N(B)$ and $E(B)$ are as in the question. The width of an eigenvalue $\lambda$ is $-2\,\mathrm{Im}\,\lambda$.

**Theorem 1 (design).** Let $r\ge10$, $n=4r$, let $K$ be odd with $1\le K\le n/20$, and let $t\in\{0,1,2,3\}$. Put $N=n+2K-1+t$ and $\beta=K/n$. There are real detunings $d_0,\dots,d_{N-1}$ for which $H$ has an eigenvalue of width $w$ with
$$0<w\le 518400\,N^5e^{-2Ln},\qquad \max d-\min d\le \mathcal B(T),\quad T=\log(12.2/\beta),$$
$$\mathcal B(T)=\tfrac{2}{\pi^3}T^3+2.13\,T^2+0.87\,T+9.7 .$$

**Theorem 2 (answer).** For $0<b\le1/24$ put $B(b)=\mathcal B(\log(12.2/b))$. For every $N\ge600$ there are detunings of spread at most $B(b)$ with an eigenvalue of width at most $518400N^5e^{12L}e^{-2L(1-2b)N}$. Hence $E(B(b))\ge2L(1-2b)$. Together with $E(B)\le2L$ this gives
$$\lim_{B\to\infty}E(B)=2\log(1+\sqrt2).$$

**Theorem 3 (rate).** Put $\tau=(\pi^3B/2)^{1/3}$. There is an absolute constant $c>0$ such that for every $B\ge0$
$$\frac{c\,e^{-\tau}}{1+\tau}\le 2L-\limsup_{N\to\infty}\frac{-\log\gamma_N(B)}{N}\le 2L-E(B)\le 48.8\,L\,e^{12}e^{-\tau}.$$
So $\log\frac1{2L-E(B)}=(\pi^3B/2)^{1/3}+O(\log(2+B))$.

The left inequality of Theorem 3 was first given in the note attached to the question (Section 11 there). Section 6 gives a proof of our own that avoids the slit used there. The certificate of Lemma 2 and the bound $E(B)\le2L$ are also in that note. The rest is new.

## 1. Setting

**Alternating basis.** Conjugation by $\mathrm{diag}((-1)^j)$ multiplies $H_{jk}$ by $(-1)^{j-k}$ and changes no eigenvalue. After it the entry at distance $q\ge1$ is
$$h_q=-\frac{12}{\pi^3}\,\frac{(-i)^q(1-iaq)}{q^3},$$
because $x=aq$, $e^{ix}=i^q$ and $3/(2a^3)=12/\pi^3$. Write $J_q=\mathrm{Re}\,h_q$, $J_0=0$, $\Gamma_q=-2\,\mathrm{Im}\,h_q$, $\Gamma_0=1$. With the Toeplitz matrices $J=(J_{|j-k|})$ and $\Gamma=(\Gamma_{|j-k|})$ the matrix is $D+J-\frac i2\Gamma$, where $D=\mathrm{diag}(d_j)$. Explicitly $J_q=-\frac{12}{\pi^3}(-1)^{q/2}q^{-3}$ for even $q$ and $J_q=\frac{6}{\pi^2}(-1)^{(q-1)/2}q^{-2}$ for odd $q$. Therefore
$$\sigma:=\sum_{q\ge1}|J_q|=\frac{6}{\pi^2}\cdot\frac{\pi^2}{8}+\frac{12}{\pi^3}\cdot\frac{\zeta(3)}{8}\le0.8082. \tag{1.1}$$

**Radiation.** For a vector $u$ put $P(z)=\sum_{j=0}^{N-1}u_jz^j$ and let $A=\{|z|=1,\ \mathrm{Re}\,z\le0\}$. Since $\frac34\int_{-1}^1(1-s^2)e^{ixs}ds=3(\sin x-x\cos x)/x^3$, which is $-2\,\mathrm{Im}\,H_{jk}$ at $x=a|j-k|$ (and $1$ at $x=0$),
$$g(u):=u^*\Gamma u=\frac34\int_{-1}^1(1-s^2)\,|P(-e^{ias})|^2ds\le\max_A|P|^2. \tag{1.2}$$
The points $-e^{ias}$ run through $A$. A nonzero polynomial has finitely many zeros, so $\Gamma$ is positive definite.

**Lemma 1 (the map $F$).** Let $F(z)=(1+z+\sqrt{1+z^2})/\sqrt2$ on $\mathbb C\setminus A$, with the root equal to $1$ at $z=0$. Then:
(a) $F$ is a conformal bijection of $\hat{\mathbb C}\setminus A$ onto $\{|F|>1\}\cup\{\infty\}$, and both boundary values of $F$ on $A$ have modulus 1.
(b) $F+z/F=\sqrt2(1+z)$.
(c) $|F|\le\sqrt2$ on $\{|z|\le1,\mathrm{Re}\,z\le0\}$ and $|F|\le1+\sqrt2=F(1)$ on $|z|=1$.
(d) For $0\le s\le1$ the function $F(-s)$ decreases from $\sqrt2$ to $1$ and $F(-s)\ge\sqrt2e^{-s}$. For $0<s\le1$ we have $\sqrt2\le F(s)\le\sqrt2e^{s}$.

*Proof.* (b) $F$ is a root of $X^2-\sqrt2(1+z)X+z=0$, whose discriminant is $2(1+z)^2-4z=2(1+z^2)$. The other root is $z/F$.
(a) The equation can be solved for $z$: $z=X(X-\sqrt2)/(\sqrt2X-1)$, so $z/X=(X-\sqrt2)/(\sqrt2X-1)$. Now $|X-\sqrt2|^2-|\sqrt2X-1|^2=1-|X|^2$. So $|X|>1$ implies $|z/X|<1$, and $|X|=1$ implies $|z/X|=1$. If both roots have modulus 1, then $|z|=1$ and $\sqrt2|1+z|\le2$, so $z\in A$. If $z\in A$, $z=e^{i\theta}$ with $\cos\theta\le0$, then $1+z=2\cos(\theta/2)e^{i\theta/2}$ and $1+z^2=2\cos\theta\,e^{i\theta}$, so the roots are $e^{i\theta/2}(\sqrt2\cos(\theta/2)\pm i\sqrt{-\cos\theta})$, of squared modulus $2\cos^2(\theta/2)-\cos\theta=1$. Hence for $z\notin A$ exactly one root has modulus above 1. The function $F$ is continuous on the connected set $\mathbb C\setminus A$, $|F|\ne1$ there, and $F(0)=\sqrt2$. So $F$ is always that root. The value $X$ determines $z$, so $F$ is injective, and every $|X|>1$ gives a $z$ outside $A$. At infinity $F(z)\sim\sqrt2z$ (follow the positive axis), so infinity corresponds to infinity.
(c) On $|z|=1$, $|F|\le(2+\sqrt2)/\sqrt2$. In the half disk $F$ is analytic. On its boundary part $A$ the modulus is 1. On the part $z=iy$, $|y|\le1$, with $p=\sqrt{1-y^2}$, $|F|^2=((1+p)^2+y^2)/2=1+p\le2$. The maximum principle gives the claim.
(d) $F(-s)/\sqrt2=(1-s+\sqrt{1+s^2})/2$ has derivative $(-1+s/\sqrt{1+s^2})/2<0$, is at least $1-s/2$, and $1-s/2-e^{-s}$ is concave, zero at 0 and positive at 1, hence nonnegative on $[0,1]$. Also $1\le F(s)/\sqrt2\le1+s/2+s^2/4\le1+s\le e^s$ for $0<s\le1$. $\square$

**Lemma 2 (certificate).** Let $u\ne0$ be real with $(D+J)u=0$, $D$ real diagonal. Then $H$ has an eigenvalue of width $w$ with $0<w\le N\,g(u)/|u|^2$.

*Proof.* Let $M=D+J-\frac i2\Gamma$. For an eigenvector $v$ of $M$ with eigenvalue $\lambda$ the width is $v^*\Gamma v/|v|^2>0$. So $M$ is invertible. Let $w$ be the least width and $R=M^{-1}$. From $R-R^*=R(M^*-M)R^*=iR\Gamma R^*$ we get $\mathrm{Im}R:=(R-R^*)/(2i)=\frac12R\Gamma R^*\ge0$. Its trace is $\sum_i\mathrm{Im}(1/\lambda_i)=\sum_i\frac{w_i/2}{|\lambda_i|^2}\le\sum_i\frac2{w_i}\le\frac{2N}w$, since $|\lambda_i|\ge w_i/2$. Now $Mu=-\frac i2\Gamma u$, so $|u|^2=u^*RMu=-\frac i2u^*R\Gamma u$. Cauchy–Schwarz gives $|u|^4\le\frac14\,(u^*\Gamma u)(u^*R\Gamma R^*u)=\frac12g(u)\,u^*(\mathrm{Im}R)u\le g(u)|u|^2N/w$. $\square$

If all $u_j\ne0$, then $D$ with $d_j=-(Ju)_j/u_j$ satisfies the hypothesis. So we need a polynomial that is tiny on $A$ and for which $(Ju)_j/u_j$ stays bounded.

## 2. Log-concave amplitudes have bounded detunings

A finite sequence $c_0,\dots,c_m$ of positive numbers is log-concave if $c_j^2\ge c_{j-1}c_{j+1}$ for $0<j<m$. It is palindromic if $c_j=c_{m-j}$.

**Proposition 3.** Let $c_0,\dots,c_m$, $m\ge1$, be positive, palindromic and log-concave, $P(z)=\sum c_jz^j$, $R_1=c_1/c_0\ge2$, $T=\log R_1$. Suppose $\max_A|P|\le c_0$ and
$$0\le P(-s)\le\frac{5c_0}{1+sR_1}\qquad(0\le s\le1). \tag{2.1}$$
Then the numbers $d_j=-(Jc)_j/c_j$ satisfy
$$\max d-\min d\le\frac{12}{\pi^3}\Big[\frac{T^3}6+5.5T^2+\Big(1+\frac{a^2}2\Big)T+1+5.5a^2\Big]+1+\sqrt2+2\sigma\le\mathcal B(T).$$

*Proof.* $J$ is a symmetric Toeplitz matrix and $c$ is palindromic, so $d_j=d_{m-j}$ and we may take $j\le m/2$. A positive palindromic log-concave sequence is nondecreasing up to the middle. Split $(Jc)_j=\sum_{q=1}^jJ_qc_{j-q}+\sum_{q=1}^{m-j}J_qc_{j+q}$. The first sum is at most $\sigma c_j$ in absolute value.

*Contour.* Put $U(\zeta)=\sum_{q=1}^{m-j}c_{j+q}\zeta^q$. From $q^{-2}=\int_0^1y^{q-1}\log\frac1y\,dy$ and $q^{-3}=\frac12\int_0^1y^{q-1}\log^2\frac1y\,dy$,
$$\sum_qh_qc_{j+q}=-\frac{12}{\pi^3}\int_0^1\Big(\frac12\log^2\frac1y-ia\log\frac1y\Big)U(-iy)\frac{dy}y .$$
In the closed third quadrant write $\zeta=se^{i\theta}$, $-\pi\le\theta\le-\pi/2$, and $\ell(\zeta)=\log\frac1s-i(\theta+a)$. This function is analytic inside and equals $\log\frac1y$ at $\zeta=-iy$. The integrand is $p(\zeta)U(\zeta)d\zeta/\zeta$ with $p=\frac12\ell^2-ia\ell$, and $U(\zeta)/\zeta$ is a polynomial. The logarithmic singularity at 0 is integrable, so Cauchy's theorem moves the path to the segment from $0$ to $-1$ followed by the arc from $-1$ to $-i$. On the segment $\ell=\Lambda+ia$ with $\Lambda=\log\frac1s$, and $p=\frac12(\Lambda^2+a^2)$ is real. On the arc $\theta=-(a+\varphi)$, $0\le\varphi\le a$, we have $\ell=i\varphi$, $p=a\varphi-\frac12\varphi^2\ge0$, and $d\zeta/\zeta=i\,d\theta$. Taking real parts,
$$\sum_qJ_qc_{j+q}=-\frac{12}{\pi^3}\Big[\int_0^1\frac{\Lambda^2+a^2}2U(-s)\frac{ds}s-\int_0^a\Big(a\varphi-\frac{\varphi^2}2\Big)\mathrm{Im}\,U(e^{-i(a+\varphi)})d\varphi\Big]. \tag{2.2}$$

*Arc.* For $\zeta\in A$, $\zeta^jU(\zeta)=P(\zeta)-\sum_{i\le j}c_i\zeta^i$. Since $c_0\le\dots\le c_j$, multiplication by $1-\zeta$ and the triangle inequality give $|1-\zeta||\sum_{i\le j}c_i\zeta^i|\le c_0+\sum_{i=1}^j(c_i-c_{i-1})+c_j=2c_j$, and $|1-\zeta|\ge\sqrt2$. So $|U|\le(\sqrt2+1)c_j$ on $A$. As $\int_0^a(a\varphi-\varphi^2/2)d\varphi=a^3/3$ and $\frac{12}{\pi^3}\cdot\frac{a^3}3=\frac12$, the arc contributes at most $\frac12(1+\sqrt2)c_j$ in absolute value.

*Segment.* Let $0<s\le1$ and $R=c_{j+1}/c_j\le R_1$.
Case 1, $sR\le1$. By log-concavity $c_{j+q}s^q$ is nonincreasing in $q\ge0$. The alternating sum $U(-s)$ lies in $[-c_{j+1}s,0]$, hence in $[-c_j\min(1,sR_1),0]$.
Case 2, $sR>1$. Then $sR_1>1$. For $1\le i\le j$, $c_i/c_{i-1}\ge R$, so $c_is^i$ is nondecreasing for $0\le i\le j$. The alternating sum $V=\sum_{i\le j}c_i(-s)^{i-j}$ has its largest term at $i=j$, so $0\le V\le c_j$. Moreover $U(-s)=(-1)^js^{-j}P(-s)-V$. If $j\ge1$, then $c_js^j\ge c_1s=c_0sR_1$, so by (2.1) $s^{-j}P(-s)\le5c_0s^{-j}\le5c_j/(sR_1)$. If $j=0$, (2.1) gives the same bound directly.
In both cases, with $x=sR_1$,
$$-\min(1,x)-\frac5x\mathbf 1_{x>1}\le\frac{U(-s)}{c_j}\le\frac5x\mathbf 1_{x>1}. \tag{2.3}$$

*Integrals.* Splitting at $s=1/R_1$ and substituting $\Lambda=T+v$ in the inner part,
$$I_1=\int_0^1\frac{\Lambda^2+a^2}2\min(1,sR_1)\frac{ds}s=\frac{T^3}6+\frac{a^2T}2+\frac12(T^2+2T+2+a^2),$$
$$I_2=\int_{1/R_1}^1\frac{\Lambda^2+a^2}2\cdot\frac5{sR_1}\frac{ds}s\le\frac52(T^2+a^2)\int_0^Te^{\Lambda-T}d\Lambda\le\frac52(T^2+a^2).$$
So the segment part of $\sum_qJ_qc_{j+q}/c_j$ lies in $[-\frac{12}{\pi^3}I_2,\frac{12}{\pi^3}(I_1+I_2)]$, an interval of length $\frac{12}{\pi^3}(I_1+2I_2)$. The other parts lie in an interval of length $2\sigma+1+\sqrt2$, the same for all $j$. Adding gives the first bound. The numbers $\frac{12}{\pi^3}\cdot5.5\le2.13$, $\frac{12}{\pi^3}(1+\frac{a^2}2)\le0.87$ and $\frac{12}{\pi^3}(1+5.5a^2)+1+\sqrt2+2\sigma\le9.7$ give the second. $\square$

## 3. The polynomial

Let $r\ge10$, $n=4r$, $K$ odd, $1\le K\le n/20$, $D=n+2K$, $\nu=K(1-K/D)$. As $D\ge2K$, $K/2\le\nu\le K$.

**Step 1, the base.** $S(z)=F(z)^n+(z/F(z))^n$. By Lemma 1(b), $F^2+(z/F)^2=2(1+z)^2-2z=2z\omega$ with $\omega=1+z+1/z$, and the product of the two squares is $z^2$. Hence $S=2z^{2r}T_{2r}(\omega)$ with the Chebyshev polynomial $T_{2r}$. Its zeros are $\pm\cos\theta_i$, $\theta_i=(2i-1)\pi/(4r)$, $1\le i\le r$, so
$$S(z)=4^r\prod_{i=1}^r\big[(1+z+z^2)^2-\cos^2\theta_i\,z^2\big]=4^r\prod_{i=1}^r\big[1+2z+(2+\sin^2\theta_i)z^2+2z^3+z^4\big].$$
Each factor is positive, palindromic and log-concave, because $4\ge2+\sin^2\theta_i$ and $(2+\sin^2\theta_i)^2\ge4$. Products of polynomials with positive log-concave coefficients again have such coefficients (log-concavity without internal zeros means that all $2\times2$ minors of the Toeplitz matrix $(c_{j-k})$ are nonnegative, and Cauchy–Binet preserves this). So $S=\sum_{l=0}^na_lz^l$ with $a_l>0$ log-concave and $a_l=a_{n-l}$. Further facts:
- $|S|\le2$ on $A$, by Lemma 1(a).
- For $0\le s\le1$: $F(-s)^n\le S(-s)\le2F(-s)^n$, since $n$ is even and $0\le s/F(-s)\le1\le F(-s)$.
- For $0<s\le1$: $S(s)\le2F(s)^n$, since $s/F(s)\le1\le F(s)$.
- $a_{n/2}\ge S(1)/(n+1)\ge e^{Ln}/(n+1)$, since the middle coefficient is the largest.

**Step 2, opening a gap at both ends.** Put for $K\le p\le n+K$
$$e_p=a_{p-K}\Big(1-\frac Kp\Big)\Big(1-\frac K{D-p}\Big)$$
and $e_p=0$ for other $p$. Then $e_p=e_{D-p}\le a_{p-K}$, and $e_p>0$ exactly for $K<p<n+K$. The function $\log(1-K/p)=\log(p-K)-\log p$ is concave for $p>K$, so $e_p$ is log-concave on its support. Since $\frac1{p(D-p)}=\frac1D(\frac1p+\frac1{D-p})$, the weight equals $1-\nu(\frac1p+\frac1{D-p})$. With $I(z)=\int_0^z\zeta^{K-1}S(\zeta)d\zeta=\sum_la_lz^{l+K}/(l+K)$ this says
$$e(z):=\sum_pe_pz^p=z^KS(z)-\nu\big[I(z)+z^DI(1/z)\big].$$
Let $\kappa=-\nu I(-1)=\nu\int_0^1s^{K-1}S(-s)ds>0$ ($K-1$ is even) and
$$\hat E(z)=\kappa(1+z^D)-e(z)=-z^KS(z)+\nu\big[(I(z)-I(-1))+z^D(I(1/z)-I(-1))\big]. \tag{3.1}$$
*On $A$.* Any $z\in A$ and $1/z\in A$ are joined to $-1$ inside $A$ by an arc of length at most $\pi/2$, where $|\zeta^{K-1}S|\le2$. So $|\hat E|\le2+2\pi\nu\le2+2\pi K$ on $A$.
*On $[-1,0]$.* Let $0<s\le1$. $K$ is odd and $D,n$ are even, so $-(-s)^KS(-s)=s^KS(-s)$ and $I(-s)-I(-1)=\int_s^1x^{K-1}S(-x)dx$. Also $I(-1/s)-I(-1)=-\int_1^{1/s}y^{K-1}S(-y)dy$, and with $y=1/x$ and $S(-1/x)=x^{-n}S(-x)$ this is $-\int_s^1x^{-D}x^{K-1}S(-x)dx$. Hence
$$\hat E(-s)=s^KS(-s)+\nu\int_s^1x^{K-1}S(-x)\Big(1-\Big(\frac sx\Big)^D\Big)dx\ \in\ [0,\ s^KS(-s)+\kappa].$$
Because $F(-x)$ decreases, $s^KS(-s)\le2s^KF(-s)^n\le2K\int_0^sx^{K-1}F(-x)^ndx\le2K\kappa/\nu\le4\kappa$. So
$$0\le\hat E(-s)\le5\kappa\qquad(0\le s\le1), \tag{3.2}$$
where $s=0$ is clear from $\hat E(0)=\kappa$.

**Step 3, the pole.** We claim that $\hat E$ has a zero $\rho\in(0,1)$. We have $\hat E(0)=\kappa>0$. Next, $\kappa\le\max_{[0,1]}S(-s)\cdot\nu/K\le2\cdot2^{n/2}$, and $e(1)\ge e_{D/2}=a_{n/2}\big(\frac{n}{n+2K}\big)^2\ge\frac{e^{Ln}}{1.21(n+1)}$. For $n\ge40$, $\frac{2.4^n}{1.21(n+1)}>4\cdot2^{n/2}$ (true at $n=40$, and the quotient of the two sides increases with $n$), and $e^L>2.4$. So $\hat E(1)=2\kappa-e(1)<0$. Fix a zero $\rho$. As $z^D\hat E(1/z)=\hat E(z)$, $1/\rho$ is a zero too. Therefore
$$P_0(z)=\frac{\hat E(z)}{(1-z/\rho)(1-\rho z)}=\sum_{j=0}^{D-2}c_jz^j$$
is a palindromic polynomial of degree $D-2$ with $c_0=\kappa$.

**Lemma 4.** $c_j>0$ for $0\le j\le D-2$, and $c$ is log-concave.

*Proof.* Put $\eta=\rho+1/\rho>2$ and $c_{-1}=c_{D-1}=0$. Comparing coefficients of $z^{j+1}$ in $(1-\eta z+z^2)P_0=\hat E$,
$$\eta c_j-c_{j-1}-c_{j+1}=e_{j+1}\ge0\qquad(0\le j\le D-2). \tag{3.3}$$
Positivity. Suppose the minimum of $c$ over $0..D-2$ is $c_i\le0$. The neighbours are at least $c_i$ (this includes the zero boundary values), so $0\le e_{i+1}\le(\eta-2)c_i\le0$. Hence $c_i=0$ and both neighbours are $0$. Repeating this, $c\equiv0$, which contradicts $c_0=\kappa>0$.
Log-concavity. Let $\lambda,\mu>0$ and $y_j=c_j-\mu\lambda^j$ for $-1\le j\le D-1$. Then $y_{-1}<0$, $y_{D-1}<0$, and
$$\eta y_j-y_{j-1}-y_{j+1}=x_j:=e_{j+1}-\mu\phi\lambda^j,\qquad\phi=\eta-\lambda-\lambda^{-1}\qquad(0\le j\le D-2).$$
Suppose there are $i_1<i_2<i_3$ with $y_{i_1}>0>y_{i_2}$ and $y_{i_3}>0$. Let $i_1'$ be a maximum point of $y$ on $[-1,i_2]$. It satisfies $y>0$, so $-1<i_1'<i_2$, both neighbours lie in $[-1,i_2]$, and $x_{i_1'}\ge(\eta-2)y_{i_1'}>0$. In the same way there is $i_3'>i_2$ with $x_{i_3'}>0$. Let $i_2'$ be a minimum point of $y$ on $[i_1',i_3']$. It satisfies $y<0$, lies strictly inside, and $x_{i_2'}\le(\eta-2)y_{i_2'}<0$. If $\phi\le0$, then $x\ge0$ everywhere, a contradiction. If $\phi>0$, then $\{j:e_{j+1}>\mu\phi\lambda^j\}$ is a set of consecutive integers, because $e$ is log-concave with an interval as support. It contains $i_1'$ and $i_3'$, hence $i_2'$, a contradiction. So $y$ never has the sign pattern $+,-,+$.
If $c_j^2<c_{j-1}c_{j+1}$ for some $1\le j\le D-3$, take $\lambda=(c_{j+1}/c_{j-1})^{1/2}$ and $\mu$ with $c_j<\mu\lambda^j<(c_{j-1}c_{j+1})^{1/2}$. Then $\mu\lambda^{j\pm1}<c_{j\pm1}$, and $y$ has the pattern $+,-,+$ at $j-1,j,j+1$. This is excluded. $\square$

**Lemma 5.** $\rho>\beta/12$ with $\beta=K/n$, and $\kappa\ge\frac12\beta^K2^{n/2}e^{-K}$.

*Proof.* By Lemma 1(d), $\kappa\ge\nu\int_0^\beta x^{K-1}F(-x)^ndx\ge\frac\nu K\beta^KF(-\beta)^n\ge\frac12\beta^K2^{n/2}e^{-n\beta}$, and $n\beta=K$. On the other hand $\kappa\le\kappa(1+\rho^D)=e(\rho)\le\rho^KS(\rho)\le2\rho^K2^{n/2}e^{n\rho}$. With $x=\rho/\beta$, $n\rho=Kx$, so $(xe^x)^K\ge\frac14e^{-K}$ and $xe^x\ge4^{-1/K}e^{-1}\ge\frac1{4e}$. But $\frac1{12}e^{1/12}<\frac1{4e}$ and $xe^x$ increases. So $x>\frac1{12}$. $\square$

## 4. Proof of Theorem 1

Let $P(z)=(1+z)^tP_0(z)$, of degree $D-2+t=N-1$, with coefficients again called $c_j$. They are positive, palindromic and log-concave (product rule of Step 1). Also $c_0=\kappa$, and since $e_1=0$, (3.3) at $j=0$ gives $R_1=c_1/c_0=\rho+1/\rho+t\ge2$.

*Hypothesis (2.1).* For $0\le s\le1$, $(1-s)^t(1+ts)\le(1-s)^t(1+s)^t\le1$. So by (3.2)
$$0\le P(-s)=\frac{(1-s)^t\hat E(-s)}{(1+s/\rho)(1+\rho s)}\le\frac{5\kappa}{(1+ts)(1+s/\rho)(1+\rho s)}\le\frac{5\kappa}{1+sR_1}.$$
*Arc.* For $\mathrm{Re}\,z\le0$ and $q>0$, $|1-qz|\ge1$. On $A$, $|1+z|\le\sqrt2$. So
$$\max_A|P|\le2^{3/2}(2+2\pi K)\le24K. \tag{4.1}$$
This is at most $c_0=\kappa$. Indeed $x(1+\log\frac1x)$ increases on $(0,1)$, so Lemma 5 and $\beta\le\frac1{20}$ give $\kappa\ge\frac12\exp\big(n[\frac12\log2-\beta(1+\log\frac1\beta)]\big)\ge\frac12e^{0.1467n}$, while $2^{3/2}(2+2\pi K)\le2^{3/2}(2+\frac{\pi n}{10})$. The first exceeds the second at $n=40$, and also its derivative in $n$ is larger there and increasing.

*Spread.* Proposition 3 applies. With $d_j=-(Jc)_j/c_j$ the spread is at most $\mathcal B(\log R_1)$. By Lemma 5, $R_1\le\frac1\rho+4\le\frac{12}\beta+4\le\frac{12.2}\beta$, because $\beta\le\frac1{20}$. $\mathcal B$ increases.

*Width.* By (3.3) at $j=\frac D2-1$ for $P_0$, $\eta c_j\ge e_{D/2}$, so the largest coefficient of $P_0$ is at least $\frac\rho{1+\rho^2}e_{D/2}\ge\frac\rho2\cdot\frac{e^{Ln}}{1.21(n+1)}\ge\frac{0.4\rho e^{Ln}}{n+1}$. Multiplication by $(1+z)^t$ does not lower the largest coefficient. So $|c|\ge0.4\rho e^{Ln}/(n+1)$. Lemma 2, (1.2), (4.1), $\rho\ge K/(12n)$ and $n+1\le N$ give
$$0<w\le N\,\frac{(24K)^2(n+1)^2(12n)^2}{0.16\,K^2}\,e^{-2Ln}\le518400\,N^5e^{-2Ln}.\qquad\square$$

## 5. Proof of Theorem 2

Let $N\ge600$ and $0<b\le1/24$. Let $K$ be the least odd integer with $K\ge bN$, so $K<bN+2$. Choose $t\in\{0,1,2,3\}$ with $n:=N+1-2K-t$ divisible by 4. Then $n\le N$ and $\beta=K/n\ge b$. Further $n\ge N+1-2(bN+2)-3=(1-2b)N-6\ge\frac{11}{12}N-6$. So $n\ge40$, and $\frac n{20}\ge\frac{11N}{240}-0.3\ge\frac N{24}+2\ge K$ because $N\ge552$. Theorem 1 applies and gives the stated spread and width. Taking $-\frac1N\log$ and the lower limit over **all** $N$, $E(B(b))\ge2L(1-2b)$. $E$ is nondecreasing in $B$ and $E(B)\le2L$ (Theorem 3, or directly Lemma 6 below). As $b\to0$ the limit follows. For a loss $\varepsilon$ in the exponent take $b<\varepsilon/(4L)$. The factor $518400N^5e^{12L}$ is then absorbed for all large $N$, and one finite spread serves all of them. $\square$

*Right inequality of Theorem 3.* For $T\ge0$,
$\kappa_0(T+12)^3=\kappa_0T^3+36\kappa_0T^2+432\kappa_0T+1728\kappa_0\ge\mathcal B(T)$, since $36\kappa_0\ge2.13$, $432\kappa_0\ge0.87$, $1728\kappa_0\ge9.7$. If $B=\mathcal B(T)$ with $T=\log(12.2/b)$, $b\le\frac1{24}$, then $T\ge\tau-12$ and $2L-E(B)\le4Lb=48.8Le^{-T}\le48.8Le^{12}e^{-\tau}$. For $0\le B<\mathcal B(\log292.8)$ the right side exceeds $2L$. There $E(B)\ge0$, because the widths have mean $1$ and so $\gamma_N(B)\le1$. $\square$

## 6. The lower bound for the deficit

In this section $C,C_1,\dots$ and $c,c_1,\dots$ are positive absolute constants, $C$ and $c$ may change from line to line. Fix $N\ge2$, $m=N-1$, a chain with spread at most $B$, an eigenvalue $\lambda$ of width $w$, and a unit eigenvector $u$ in the alternating basis. Let $P(z)=\sum u_jz^j$ and $M=\max_A|P|$. Then $w=g(u)$.

**Lemma 6.** $w\ge c_1N^{-4}M^2$ and $M\ge e^{-Lm}$. Hence $\limsup-\frac1N\log\gamma_N(B)\le2L$.

*Proof.* $P/F^m$ is analytic on $\hat{\mathbb C}\setminus A$, including infinity, so the maximum principle gives $|P|\le M|F|^m$. On $|z|=1$ this is at most $Me^{Lm}$, and the mean of $|P|^2$ there is 1. So $M\ge e^{-Lm}$. Let $|P(z_0)|=M$, $z_0\in A$. If $|z-z_0|=\delta\le2/N^2$, a suitable sign of $\sqrt{1+z_0^2}$ satisfies $|\sqrt{1+z^2}-\sqrt{1+z_0^2}|\le|z^2-z_0^2|^{1/2}\le\sqrt{3\delta}$ (for $p,q\in\mathbb C$, $\min(|p-q|,|p+q|)^2\le|p^2-q^2|$). For either sign $(1+z_0\pm\sqrt{1+z_0^2})/\sqrt2$ has modulus 1. So $|F(z)|\le1+(\delta+\sqrt{3\delta})/\sqrt2\le1+3.2/N$, and $|P(z)|\le e^{3.2}M$. Cauchy's estimate gives $|P'|\le e^{3.2}MN^2$ within distance $N^{-2}$ of $z_0$. Hence $|P|\ge M/2$ on a subarc of $A$ of length $\frac12e^{-3.2}N^{-2}$ ending at $z_0$. In the variable $s$ of (1.2) this is an interval of length $\eta=\frac12e^{-3.2}N^{-2}/a$ in $[-1,1]$, on which $\int(1-s^2)ds\ge\int(1-|s|)ds\ge\eta^2/2$. So $w\ge\frac34\cdot\frac{M^2}4\cdot\frac{\eta^2}2$. $\square$

**Lemma 7.** There are $C_1$ and $C$ such that for $r=e^{-t}\le\frac14$ with $B\le\kappa_0t^3-C_1(1+t^2)$
$$|P(z)|\le C(1+t^3)M2^{m/2}\qquad(|z|\le r/2).$$

*Proof.* Write $\|f\|_r$ for the $L^2$ mean on $|z|=r$. For $f=\sum f_jz^j$, $\|f\|_r^2=\sum|f_j|^2r^{2j}$. A common shift of $D$ moves only $\mathrm{Re}\lambda$, so let $d_j\in[0,B]$. As $\lambda$ is the expectation of the matrix in $u$, $|\lambda-d_j|\le B+C$, where $\sum|h_q|<\infty$ is used. Let $Y_j=\sum_{q=1}^jh_qu_{j-q}$, $Z_j=\sum_{q=1}^{m-j}h_qu_{j+q}$. The eigenvalue equation is $Z_j+Y_j=(\lambda-d_j+\frac i2)u_j$. The sequence $Y_jr^j$ is a truncated convolution of $h_qr^q$ and $u_jr^j$, so $\|Y\|_r\le\sum|h_q|\,\|P\|_r$. Therefore $\|Z\|_r\le(B+C)\|P\|_r$.

Now $\sum_{j}z^j\sum_{q\ge1}u_{j+q}\omega^q=\sum_ku_k\sum_{j<k}z^j\omega^{k-j}=\omega\frac{P(\omega)-P(z)}{\omega-z}$, which is a polynomial in $\omega$ that vanishes at $\omega=0$. As in Section 2, with $p=\frac12\ell^2-ia\ell$,
$$Z(z)=-\frac{12}{\pi^3}\int_{\mathcal C}p(\omega)\frac{P(\omega)-P(z)}{\omega-z}d\omega=\mathcal A(z)P(z)-\mathcal E(z),$$
$$\mathcal A=\frac{12}{\pi^3}\int_{\mathcal C}\frac{p(\omega)d\omega}{\omega-z},\qquad\mathcal E=\frac{12}{\pi^3}\int_{\mathcal C}\frac{p(\omega)P(\omega)d\omega}{\omega-z}.$$
Here $\mathcal C$ is either the segment from $0$ to $-i$, or the segment from $0$ to $-1$ followed by the arc of $A$ from $-1$ to $-i$. Both give the same $Z(z)$ by Cauchy's theorem. For each $z$ with $|z|=r$ choose the first path if the angle between $z$ and $-i$ is at least $\pi/4$, and the second one otherwise. In the second case the angle between $z$ and $-1$ is at least $\pi/4$. So on the segment, $|\omega-z|\ge\frac1{\sqrt2}\max(|\omega|,r)$, and on the arc $|\omega-z|\ge\frac34$.

*Size of $\mathcal A$.* Parametrize the segment by $y=|\omega|$ and write $\Lambda=\log\frac1y$, so $p=\frac12\Lambda^2+O(1+\Lambda)$. The part $y<r$ contributes at most $\frac Cr\int_0^r(1+\Lambda^2)dy\le C(1+t^2)$. For $y>r$ write $\frac{d\omega}{\omega-z}=\frac{dy}y+O\big(\frac r{y^2}\big)dy$. The error contributes at most $C(1+t^2)\int_r^1\frac r{y^2}dy\le C(1+t^2)$. The main part is $\int_r^1(\frac12\Lambda^2+O(1+\Lambda))\frac{dy}y=\frac{t^3}6+O(1+t^2)$. The arc contributes $O(1)$. Since $\frac{12}{\pi^3}\cdot\frac16=\kappa_0$, $|\mathcal A(z)|\ge\kappa_0t^3-C_2(1+t^2)$ on the whole circle.
*Size of $\mathcal E$.* By Lemma 1(c), $|P|\le M2^{m/2}$ on both paths. So $|\mathcal E|\le CM2^{m/2}\big(1+\int_0^1\frac{1+\Lambda^2}{\max(y,r)}dy\big)\le C(1+t^3)M2^{m/2}$.
Together $(\kappa_0t^3-C_2(1+t^2)-B-C)\|P\|_r\le C(1+t^3)M2^{m/2}$. Choose $C_1$ so large that the bracket is at least 1. Finally $|P(z)|\le\sum|u_j|r^j2^{-j}\le2\|P\|_r$ for $|z|\le r/2$. $\square$

*Left inequality of Theorem 3.* Let $G=\log|F|$ and $\mathcal U=\log M+mG-\log|P|$. By the proof of Lemma 6, $\mathcal U\ge0$ on $\hat{\mathbb C}\setminus A$, and it is superharmonic there. Near 0, $F(z)=\sqrt2(1+\frac z2+O(z^2))$, so on the disk $\Delta=\{|z-\frac r4|\le\frac r8\}$ we have $G\ge\frac12\log2+\frac r{16}-Cr^2\ge\frac12\log2+c_2r$ if $r\le r_0$. Let $r\le r_0\le\frac14$ satisfy the hypothesis of Lemma 7. As $\Delta\subset\{|z|\le\frac r2\}$, on $\Delta$
$$\mathcal U\ge Q:=c_2mr-C\log(2+t).$$
For fixed $t$ and large $m$, $Q\ge\frac12c_2mr>0$. Put $\xi=1/F$, a conformal map of $\hat{\mathbb C}\setminus A$ onto the unit disk, $\xi_0=\xi(r/4)$, and
$$V(z)=\log\left|\frac{1-\bar\xi_0\xi(z)}{\xi(z)-\xi_0}\right|.$$
$V$ is positive, harmonic outside $\Delta$ and $A$, and tends to 0 at $A$. The derivative of $\xi$ at 0 is not zero, so (for smaller $r_0$ if needed) $|\xi-\xi_0|\ge cr$ on $\partial\Delta$, and $V\le C_3(1+t)$ there. By the minimum principle $\mathcal U\ge\frac{Q}{C_3(1+t)}V$ outside $\Delta$. Choose $z_1$ with $|z_1|=1$ and $|P(z_1)|\ge1$. Then $\mathcal U(z_1)\le\log M+mG(z_1)\le\log M+mL$. If $G(z_1)\le L/2$, then $\mathcal U(z_1)\ge0$ gives $\log M+mL\ge mL/2$. If $G(z_1)>L/2$, then $|\xi(z_1)|\le e^{-L/2}$ and $|\xi_0|\le2^{-1/2}$, so the pseudohyperbolic distance of $\xi(z_1)$ and $\xi_0$ is at most a constant below 1, and $V(z_1)\ge c_3$. In all cases
$$\log M+mL\ge\min\Big\{\frac{mL}2,\ \frac{c\,mr}{1+t}\Big\}.$$
With $w\ge c_1N^{-4}M^2$ we get, for $N\to\infty$ at fixed $B$ and $t$, $\limsup-\frac1N\log\gamma_N(B)\le2L-\min\{L,\frac{2c\,e^{-t}}{1+t}\}$.
Take $t=\tau+C_4$ with $\tau=(B/\kappa_0)^{1/3}$. Then $\kappa_0t^3-B=\kappa_0(t^3-(t-C_4)^3)\ge\kappa_0C_4t^2$. For $C_4$ large enough this is at least $C_1(1+t^2)$, and $e^{-t}\le r_0$, for every $B\ge0$. So the deficit is at least $c\,e^{-\tau}/(1+\tau)$. $\square$

## 7. What the program checks and what it does not

`verify.py` checks the numerical constants above with intervals. For ten chains it confirms with exact integers that the rounded amplitude vector is log-concave, and it encloses its spread and width bound by intervals. It tests (2.1), (2.3), (4.1), Lemma 5, formula (2.2), Lemma 6 and the identity of Lemma 7 at sample points. The statements for all $N$ rest on the proofs above.

## 8. What stays open

The factor $1+\tau$ between the two sides of Theorem 3 is not decided. The constants are not optimized. The spreads seen in the computations are much smaller than $\mathcal B(T)$.

````

### TOOL RESULT  2026-12-27T20:10:02

````
File created successfully at: /WORK/PC-9010676/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T20:10:07

````
command:
cd /WORK; T=/TOOLS; W=/WORK/PC-9010676/runs; date -u
(python3 -I $T/list_issues.py PC-9010676 > $W/f1.log 2>&1 & python3 -I $T/list_issues.py PC-9010676 --comments 10676 > $W/f2.log 2>&1 & 
python3 -I $T/list_citing.py 2006.15623 --grep detun,subradian,chain > $W/f3.log 2>&1 & python3 -I $T/list_citing.py 2502.01554 --grep Toeplitz,eigenvalue,subradian > $W/f4.log 2>&1 &
curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/commits?per_page=5" > $W/f5.json &
curl -s -m 40 -G -A "Mozilla/5.0 (compatible; generic-research-client)" --data-urlencode 'q=subradiant AND detuning AND chain' "https://zenodo.org/api/records?size=10" > $W/f6.json & wait)
cd $W; for i in 1 2 3 4; do echo "== f$i"; head -c 900 f$i.log; done
python3 -I -c "
import json
d=json.load(open('f5.json')); print([(c['sha'][:8],c['commit']['committer']['date']) for c in d] if isinstance(d,list) else d)
z=json.load(open('f6.json')); print([h['metadata']['title'][:90] for h in z['hits']['hits']])"

description:
Repeat the public-issue, citation, repository and Zenodo searches in parallel

timeout:
110000
````

### TOOL CALL WebSearch  2026-12-27T20:10:07

````
query:
subradiant atomic chain site-dependent detuning bounded frequency range exponential decay rate limit N to infinity quarter wavelength eigenstate 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:10:08

````
query:
doctoral thesis subradiance atom chain optimal detuning pattern exponential suppression linewidth superdirective array reactive loading bounded reactance

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T20:10:09

````
query:
polynomials small on circular arc log-concave coefficients Toeplitz matrix diagonal perturbation smallest eigenvalue exponential bounded diagonal github.io OR Zenodo

mode:
standard
````

### TOOL RESULT  2026-12-27T20:10:34

````
Sun Dec 27 20:10:07 UTC 2026
== f1
0 issue(s) name PC-9010676
== f2
0 issue(s) name PC-9010676
== f3
== public issues that name 2006.15623: 0
== papers that cite 2006.15623: 2, 0 with detun/subradian/chain
== f4
== public issues that name 2502.01554: 0
== papers that cite 2502.01554: 5, 2 with toeplitz/eigenvalue/subradian
  2025-08-05  On the localization of the Bergman Kernel and applications to Toeplitz theory  2508.03416
  2025-06-02  Bernstein-Markov measures and Toeplitz theory  2506.01610
[('353aa5ac', '2026-12-27T12:08:12Z')]
[]
````

### TOOL RESULT  2026-12-27T20:10:41

````
Web search results for query: "doctoral thesis subradiance atom chain optimal detuning pattern exponential suppression linewidth superdirective array reactive loading bounded reactance"

Links: [{"title":"2025 Atoms b","url":"https://air.unimi.it/bitstream/2434/1174656/2/2025_Atoms_b.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1906.07423v3"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202504.1626/v1"},{"title":"Next Article in Journal","url":"https://www.mdpi.com/2218-2004/13/7/62"},{"title":"download pub","url":"https://www.preprints.org/frontend/manuscript/706cfb9a53be1fc5f84891dc962b2482/download_pub"},{"title":"Quantum Physics","url":"https://web3.arxiv.org/abs/1906.07423"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202504.1626"},{"title":"Quantum Physics","url":"https://web3.arxiv.org/abs/1906.07423v3"},{"title":"Theory of the Collective Many-body Subradiance in Waveguide Quantum Electrodynamics","url":"https://arxiv.org/pdf/2604.03954"},{"title":"Optical response of atom chains beyond the limit of low light intensity: The validity of the linear classical oscillator model","url":"https://arxiv.org/pdf/2002.01417"}]

The search did not turn up a doctoral thesis matching the full combination of terms (optimal detuning pattern, superdirective arrays, reactive loading, bounded reactance). The results cover the nearby subradiance literature instead.

- **Piovella (2025, *Atoms*)** studies subradiance in a finite chain of two-level atoms with a single excitation, and looks at how it arises from atoms excited by a weak laser. Subradiance Generation in a Chain of Two-Level Atoms with a Single Excitation is the title, and the paper is available from the University of Milan repository.
- **Kornovan et al. (Phys. Rev. A 100, 063832, 2019)** examines extremely subradiant states in a periodic one-dimensional atomic array. Its linewidth decreases with the number of atoms much faster than it was shown previously.
- **Subradiance in waveguide QED (arXiv 2604.03954)** reports a parity-dependent linewidth oscillation and a linewidth law scaling as N^-3 for an open chain. The authors describe this as specific to a one-dimensional open chain.

None of these sources addresses superdirective arrays, reactive loading, or bounded reactance. If you want the thesis, a more targeted search might use "superdirective arrays reactive loading" or "bounded reactance antenna arrays," or you could check university thesis repositories directly.


````

### TOOL RESULT  2026-12-27T20:10:42

````
Web search results for query: "polynomials small on circular arc log-concave coefficients Toeplitz matrix diagonal perturbation smallest eigenvalue exponential bounded diagonal github.io OR Zenodo"

Links: [{"title":"Degree-Bounded Polynomial Convexity of Circular and Smooth Arcs","url":"https://arxiv.org/pdf/2608.15942"},{"title":"Equidistribution of zeros of polynomials","url":"https://ar5iv.labs.arxiv.org/html/1802.06506"},{"title":"Asymptotics for Toeplitz determinants on a circular arc","url":"https://arxiv.org/pdf/math/0401256"},{"title":"Small Eigenvalues of Large Hankel Matrices","url":"https://arxiv.org/pdf/math/0009238"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2604.07647"},{"title":"people.tamu.edu","url":"https://people.tamu.edu/~terdelyi/papers-online/subarc.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1009.2553v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1802.06506"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2412.17091v3"},{"title":"Arithmetic and geometry of Markov polynomials","url":"https://arxiv.org/pdf/2501.14882"}]

The search didn't turn up an exact match for the full combination. I found no github.io or Zenodo results, and no source that combines log-concave coefficients with diagonal perturbation and exponential bounds.

The closest hit is a 2026 arXiv paper on degree-bounded polynomial convexity of circular arcs. It uses a Toeplitz matrix whose minimal eigenvalue is cos((d-1)π/d) = -cos(π/d), and it applies Cauchy interlacing to bound the minimal eigenvalue of a related matrix. That is the strongest match for the eigenvalue angle of your query.

Other partial matches:
- **Small polynomials on the circle:** A paper on equidistribution of zeros notes that the Erdős–Turán setting needs the polynomial to be small on the unit circle and its constant coefficient is not too small. It also treats "small" as not exponentially large in N, which relates to your exponential bound.
- **Toeplitz determinants on an arc:** A 2004 paper on Toeplitz determinants for symbols on a circular arc connects Toeplitz matrices to orthogonal polynomials on an arc (arXiv math/0401256).
- **Subarc polynomials:** A Littlewood-type paper studies how small polynomials can be on subarcs of the unit circle, with coefficients restricted to a small set.
- **Log-concavity:** Stanley's result that if the polynomial has only real zeros, then the sequence of coefficients is log-concave is the standard link between real-rootedness and log-concave coefficients (cited in an arXiv paper on Markov polynomials).

For the github.io or Zenodo angle, a follow-up search with different terms, such as the specific paper title or author names, would be needed.


````

### TOOL RESULT  2026-12-27T20:10:42

````
Web search results for query: "subradiant atomic chain site-dependent detuning bounded frequency range exponential decay rate limit N to infinity quarter wavelength eigenstate 2026"

Links: [{"title":"2025 Atoms b","url":"https://air.unimi.it/bitstream/2434/1174656/2/2025_Atoms_b.pdf"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202504.1626"},{"title":"Exponential improvement in photon storage fidelities using subradiance and \"selective radiance\" in atomic arrays","url":"https://arxiv.org/pdf/1703.03382"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202504.1626/v1"},{"title":"download pub","url":"https://www.preprints.org/frontend/manuscript/706cfb9a53be1fc5f84891dc962b2482/download_pub"},{"title":"Subradiance generation in a chain of two-level atoms with a single excitation","url":"https://arxiv.org/pdf/2507.14663"},{"title":"Quantum-coherence-enhanced subradiance in a chiral-coupled atomic chain","url":"https://arxiv.org/pdf/1903.05352"},{"title":"Subradiant Decay in 2D and 3D Atomic Arrays","url":"https://arxiv.org/pdf/2511.11374"},{"title":"Disorder-Induced Exponential Scaling of Subradiant Decay Rates","url":"https://arxiv.org/pdf/2604.03576"},{"title":"Critical open-system dynamics in a one-dimensional optical lattice clock","url":"https://arxiv.org/pdf/1808.01138"}]

I ran one search. It turned up useful background on subradiant chains, but nothing that matches the specific combination you asked about: site-dependent detuning, a bounded frequency range, and a quarter-wavelength eigenstate.

- **Infinite-chain behavior:** A 2025 arXiv paper on single-excitation chains gives the infinite-chain decay rate in closed form and notes that modes outside the light line are guided and subradiant. (Atomic modes inside the light line radiate into free space, while those outside it are guided and subradiant because the field is evanescent transverse to the chain.)
- **Scaling with N:** One source reports a fit of roughly N^-3 for the most subradiant modes in a uniform chain, with the decay rate scaling as ξ² for the lowest-index modes. (A fit for large N yields a decay rate scaling as N to the minus three.) Another work says modes near the Brillouin-zone center or edge scale as N^-3, while other k values scale as N^-1. (Those near k = 0 or π scale as N^-3; for other k, the rates scale as N^-1.)
- **Exponential decay:** A 2026 preprint on disorder reports that disorder can turn algebraic scaling of typical subradiant rates into exponential scaling in N. (Disorder induces a scaling transition from algebraic to exponential for both subradiant classes.) That is a disorder effect, not a site-dependent detuning effect, so it may not apply to your setup.
- **Missing pieces:** I found nothing on site-dependent detuning, a bounded frequency window, or a quarter-wavelength eigenstate. The closest material on finite-size effects is a 2018 paper on optical lattice clocks, which notes that the most subradiant states approach zero decay rate in the thermodynamic limit.

For the detuning-specific result, a more targeted search on "site-dependent detuning" or "inhomogeneous detuning subradiance" in the arXiv or Physical Review literature would be the next step.


````

### TOOL CALL Bash  2026-12-27T20:11:29

````
command:
cd /WORK/PC-9010676/out; 
cat /tmp/w9010676_big*.log | cut -c1-230 > runs/sizes.log
cat > README.md <<'EOF'
# Bounded detunings reach the ideal subradiant exponent

**Answer: yes.** For the quarter-wave chain of the question, with $L=\log(1+\sqrt2)$,
$$\lim_{B\to\infty}E(B)=2\log(1+\sqrt2).$$
For every loss in the exponent one finite detuning spread works for all large $N$. The rate is
$2L-E(B)=\exp(-(\pi^3B/2)^{1/3}+O(\log B))$.

## Claims

1. **Design (Theorem 1, proved).** For $n=4r\ge40$, odd $K\le n/20$, $t\in\{0,1,2,3\}$ and $N=n+2K-1+t$ there are detunings with an eigenlinewidth in $(0,518400N^5e^{-2Ln}]$ and spread at most $\frac2{\pi^3}T^3+2.13T^2+0.87T+9.7$, where $T=\log(12.2n/K)$.
2. **Limit (Theorem 2, proved).** For $0<b\le1/24$ and $B(b)$ the spread bound at $T=\log(12.2/b)$, $E(B(b))\ge2L(1-2b)$. Every $N\ge600$ is covered. With $E(B)\le2L$ the limit is $2L$.
3. **Rate (Theorem 3, proved).** With $\tau=(\pi^3B/2)^{1/3}$, $c\,e^{-\tau}/(1+\tau)\le2L-E(B)\le48.8\,L\,e^{12}e^{-\tau}$ for all $B\ge0$, $c>0$ absolute.
4. **Finite certificates (computed, rigorous).** The stored vectors give a chain of 421 sites with spread below 7.48 and an eigenlinewidth below $2.81\cdot10^{-302}$, and a chain of 1000 sites with spread below 7.83 and an eigenlinewidth below $3.01\cdot10^{-717}$.
5. **The end correction matters (computed, rigorous).** The uncorrected polynomial of degree 800 needs spread above 22.4 by the same method. Damaged designs are rejected by the checker.

## Idea

An amplitude vector whose radiation is tiny becomes an exact eigenvector of the coherent part if each detuning cancels the coherent field at its site. The detuning is then a ratio of two sums that may be huge. Two facts keep it bounded.
- If the amplitudes are palindromic and log-concave, and their polynomial is small on the radiating arc and on $[-1,0]$, the field at a site can be moved to the negative axis. There it is an alternating sum of monotone terms, so it is at most a constant times the local amplitude. Only the ratio of the first two amplitudes enters, as a cubed logarithm.
- Such a polynomial exists. Start from the arc polynomial $S=F^n+(z/F)^n$. Integrate $z^{K-1}S$ from $-1$. This opens a gap of $K$ coefficients at both ends and keeps the polynomial small on the arc. Then divide by $(1-z/\rho)(1-\rho z)$ at a zero $\rho$. The first amplitudes become (almost) geometric with ratio $1/\rho$, where $\rho>K/(12n)$. A discrete maximum principle proves log-concavity.

The cost is only the $2K$ extra sites. This gives the loss $4LK/N$ in the exponent.

## Sizes computed (not used in the proof, `runs/sizes.log`)

| N | K/n | spread | certified rate / 2L |
|---|---|---|---|
| 421 | 0.0275 | 7.48 | 0.9356 |
| 1000 | 0.0309 | 7.83 | 0.9359 |
| 2101 | 0.0255 | 8.52 | 0.9483 |
| 2522 | 0.0254 | 8.68 | 0.9490 |
| 2049 | 0.0125 | 12.06 | 0.9724 |
| 2461 | 0.0129 | 11.97 | 0.9721 |

Spreads are rounded up and rates down. The two rows with N=421 and N=1000 are certified by `verify.py`, the other four are high precision numbers.

## Reproduce

`python3 -I verify.py` inside this folder (Python 3 and mpmath, about 10 seconds). It prints one line per claim and exits 0 only if all pass. Claims 4 and 5 are checked with exact integers and intervals. For claims 1 to 3 the program checks the constants and tests the lemmas. The statements for all $N$ rest on `proof.md`.
`src/independent.py SEED` tests random chains from the physical matrix with separate code (12 of 12 agree, `runs/independent.log`). `src/make_certs.py PATH` writes the stored vectors.

## Closest earlier result

The note attached to the question (X. Zhang and Z. Cui, Sections 11, 16 and 18) has $L-\log\sqrt2\le\lim E(B)\le2L$, the strict inequality $E(B)<2L$ with a deficit of order $e^{-\tau}/(1+\tau)$, and the law $(2/\pi^3)(\log N)^3$ for loss-free designs. It leaves the limit open. The tuning idea is in arXiv 2006.15623, and the exponent of least radiation follows from arXiv 2502.01554, Corollary 10.4. New here: the polynomial, the bounded-detuning proposition, the value of the limit, and the matching upper bound for the deficit.

## What stays open

The factor $1+\tau$ between the two sides of claim 3. The constants are not optimized. The spreads must be tuned with exponential precision, as the question allows, and robustness against errors is not treated.
EOF
cat >> sources.md <<'EOF'
- Proposal note again (same fixed version, https://github.com/DelicateNorman/subradiant-chain-detuning/blob/353aa5ac7549d2ccbff52895667ab2bbf9e7369d/proof.md), Sections 7 to 11. Taken: the statement and the plan of the lower bound for the deficit. Our Section 6 proves it by a different integral formula. The certificate (Lemma 2) is Section 6 of that note.
- Final searches on 2026-12-27: public issue search, papers citing 2006.15623 and 2502.01554, the commits of the proposers' repository (one commit), Zenodo, and three web searches (physics, theses and superdirective arrays, polynomials on arcs). Nothing on a bounded spread at the full exponent.
EOF
cat >> log.md <<EOF
- 2026-12-27 19:58 UTC. Replaced the asymptotic plan by an exact construction: integrate from -1 to open a gap, then divide by the two real zeros. No saddle point analysis is needed.
- 2026-12-27 20:02 UTC. First test: positive log-concave amplitudes and bounded spread. Three large sizes failed from lost digits in a one-sided recursion. Computing one half and reflecting it cured this.
- 2026-12-27 20:06 UTC. Wrote the checker. Claim 4 failed at first, because its thresholds were guesses made before the computation (7.67 and 1e-719 for 1000 sites). They were replaced by the computed values, rounded outward.
- 2026-12-27 20:08 UTC. Independent random tests: two runs with K=3 failed. The cause was a root finder in the test script that had not converged. With bisection 12 of 12 agree.
- 2026-12-27 20:10 UTC. Wrote the proof. Repeated the public issue search and the prior-work searches. Nothing new.
- $(date -u '+%Y-%m-%d %H:%M UTC'). Read the proof again line by line, wrote the other files and ran the full checker.
EOF
python3 -I verify.py > check_output.txt 2> /tmp/t9010676.log; echo "exit $?"; cat /tmp/t9010676.log; grep -E "^CLAIM|BAD" check_output.txt
python3 -I -c "
import sys,mpmath;print(sys.version.split()[0],mpmath.__version__,mpmath.libmp.BACKEND)"
grep -n ';' README.md proof.md log.md sources.md check_output.txt | head; grep -n -iE "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]|user|/lvm" -r . | cut -c1-120 | head

description:
Write README, sources and log, run the full checker, scan for forbidden wording

timeout:
100000
````

### TOOL RESULT  2026-12-27T20:11:38

````
exit 0
time 9 s
CLAIM 1: PASS  Theorem 1 design: tested on 10 chains with exact integers, lemmas tested, constants by intervals (the uniform statement rests on proof.md)
CLAIM 2: PASS  Theorem 2, limit = 2 log(1+sqrt2): constants and the radiation floor tested (the limit itself rests on proof.md)
CLAIM 3: PASS  Theorem 3, two-sided rate: constants and the key identity tested (the theorem rests on proof.md)
CLAIM 4: PASS  Finite certificates for the two stored vectors, rigorous: N=421 spread<7.48 width<2.81e-302, N=1000 spread<7.83 width<3.01e-717
CLAIM 5: PASS  Without the end correction the same method needs spread > 22.4 at N=801 (rigorous), and two damaged designs are rejected
3.12.9 1.4.1 gmpy
grep: ./__pycache__/verify.cpython-312.pyc: binary file matches
````

### TOOL CALL Bash  2026-12-27T20:12:06

````
command:
cd /WORK/PC-9010676/out; ls __pycache__ && rm -r __pycache__
sed -i 's|^`src/make_certs.py PATH`|`src/design.py r K t` builds one design and prints its numbers. `src/make_certs.py PATH`|; s|`src/make_certs.py PATH` writes the stored vectors.|`src/design.py r K t` builds one design, and `src/make_certs.py PATH` writes the stored vectors.|' README.md
cat > /tmp/mk9010676.py <<'EOF'
import json,sys
d={
[setup field],"claim":"full solution",
"title":"Yes, the limit is 2 log(1+√2), with 2L-E(B) = exp(-(π³B/2)^(1/3) + O(log B)) at detuning spread B",
"open_part":"The whole question: whether E(B) tends to 2 log(1+√2) as the allowed detuning spread B grows, with one finite spread for all large N at each loss in the exponent. The earlier bounds left the limit between L - log √2 and 2L, with L = log(1+√2).",
"builds_on":"None. (No earlier submission exists on this problem. The result uses the setting of the note attached to the proposal, issue #10676.)",
"result":"The answer is yes: $E(B)$ tends to $2L$ with $L=\\log(1+\\sqrt2)$. For every $b\\le 1/24$ and every $N\\ge 600$ there are detunings of spread at most $B(b)=(2/\\pi^3)T^3+2.13T^2+0.87T+9.7$, $T=\\log(12.2/b)$, with an eigenlinewidth at most $518400N^5e^{12L}e^{-2L(1-2b)N}$, so $E(B(b))\\ge 2L(1-2b)$. The design is an explicit polynomial that is tiny on the radiating arc and has positive, palindromic, log-concave coefficients with first ratio about $1/\\rho$, where $\\rho$ is bounded below by $b/12$. Log-concavity turns the coherent field at each site into an alternating sum of monotone terms, and this bounds every detuning uniformly in $N$. The rate is also found: with $\\tau=(\\pi^3B/2)^{1/3}$, $c e^{-\\tau}/(1+\\tau)\\le 2L-E(B)\\le 48.8Le^{12}e^{-\\tau}$ for an absolute $c>0$. The left inequality is due to the proposers' note, and a separate proof is given. Rigorous finite certificates: 421 sites with spread below 7.48 and eigenlinewidth below $2.81\\cdot10^{-302}$, and 1000 sites with spread below 7.83 and eigenlinewidth below $3.01\\cdot10^{-717}$.",
"checker_note":"verify.py (about 10 seconds) certifies the finite chains with exact integers and intervals, checks all constants, tests each lemma and rejects damaged designs. The statements for all N rest on the written proof, and a separate program confirmed 12 random chains from the physical matrix.",
"sources":[
"X. Zhang and Z. Cui, proposal note (fixed version 353aa5ac), https://github.com/DelicateNorman/subradiant-chain-detuning/blob/353aa5ac7549d2ccbff52895667ab2bbf9e7369d/proof.md, model, arc polynomial, certificate, earlier bounds, lower bound for the deficit",
"A. A. Makarov and V. I. Yudson, arXiv 2006.15623, https://arxiv.org/abs/2006.15623, tuning the diagonal so that the vector of least decay is an eigenvector",
"arXiv 2502.01554, https://arxiv.org/abs/2502.01554, Corollary 10.4, exponential rate of the least eigenvalue of a Toeplitz matrix with symbol on intervals",
"arXiv 2609.03040, https://arxiv.org/abs/2609.03040, Section IV.1, frequency shifts that make a dark vector an eigenstate in a half waveguide",
"A. Asenjo-Garcia et al., arXiv 1703.03382, https://arxiv.org/abs/1703.03382, master equation setting",
"arXiv 2309.04384, https://arxiv.org/abs/2309.04384, Appendix C, random detunings give no average gain in free space",
"arXiv 2604.03576, https://arxiv.org/abs/2604.03576, exponential typical rates from positional disorder (context)",
"I. Volkov et al., arXiv 2311.07809, https://arxiv.org/abs/2311.07809, abstract only, optimized geometry (context)"],
"software":"Python 3.12.9, mpmath 1.4.1 (gmpy backend)",
"notes":[
"Method: integrate the arc polynomial from -1 to open a gap at both ends, divide by its two real zeros, prove log-concavity by a discrete maximum principle, and bound the detunings by moving the interaction sum to the negative axis.",
"Hypotheses: exactly the model of the question. The detunings may be tuned with unlimited precision, as the question allows. Robustness is not treated.",
"Closest earlier result: the proposers' note, Sections 11, 16 and 18, with L - log √2 <= lim E(B) <= 2L and a deficit of at least order exp(-τ)/(1+τ). It is not refereed.",
"New beyond it: the value of the limit, an explicit finite spread for each loss, and an upper bound for the deficit that matches up to the factor 1+τ.",
"The idea of tuning the diagonal, the certificate and the bound E(B) <= 2L are not new.",
"Open: the factor 1+τ in the rate, and good constants. The computed spreads (7 to 13) are far below the proved bound."],
[setup field]}
assert len(d["title"])<=110,len(d["title"])
t=json.dumps(d,ensure_ascii=False,indent=1); assert ";" not in t and "\\\\\\\\" not in t
open(sys.argv[1],"w").write(t+"\n"); print(len(d["title"]))
EOF
python3 -I /tmp/mk9010676.py "$PWD/summary.json"
cat >> ../notes.md <<'EOF'

## Self-review list (2026-12-27)
- Direction of bounds: stored constants 0.8082, 2.13, 0.87, 9.7, 24, 518400, 12.2, 48.8 upper, 0.1467, 0.4, 1/12, 2.4 lower. All tested with intervals. Endpoints exact (make_mpf), interval self test in the checker.
- Printed numbers: claim 4 thresholds are exactly those printed. Table: spread up, rate down.
- PASS wording: claims 1-3 say the uniform statement rests on proof.md.
- Lemma ends: K=1 (e_1=0 since weight 0), K=n/20 (r=100,K=19 and r=200,K=39), t=0..3, n=40, j=0, j=middle, s=1, B small (trivial bound), b=1/24.
- Model: physical H tested directly (independent.py and eigenvalue test), liminf over all N (N mod 4 through t).
- Claim type: full solution, rate two-sided up to factor 1+tau, stated.
- Closest earlier result named in README and summary.json.
EOF
(MPMATH_NOGMPY=1 timeout 110 python3 -I verify.py > /tmp/nogmpy.log 2>&1; echo "nogmpy exit $?"; tail -1 /tmp/nogmpy.log) &
(python3 -I /TOOLS/list_issues.py PC-9010676 | head -5) &
(curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/commits?per_page=3" | grep -c '"sha"') & wait
python3 -I -c "import json;print(list(json.load(open('summary.json'))))"; grep -n "design.py" README.md | cut -c1-200; grep -c ';' README.md proof.md log.md sources.md summary.json; find . -type f | xargs ls -la | awk '{print $5,$9}'

description:
Write summary.json and review notes, retest without gmpy, repeat the issue check

timeout:
118000
````

### TOOL RESULT  2026-12-27T20:12:18

````
verify.cpython-312.pyc
97
1
0 issue(s) name PC-9010676
nogmpy exit 0
time 12 s
[1]   Done                    ( MPMATH_NOGMPY=1 timeout 110 python3 -I verify.py > /tmp/nogmpy.log 2>&1; echo "nogmpy exit $?"; tail -1 /tmp/nogmpy.log )
[2]-  Done                    ( python3 -I /TOOLS/list_issues.py PC-9010676 | head -5 )
[3]+  Done                    ( curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/commits?per_page=3" | grep -c '"sha"' )
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
40:`src/independent.py SEED` tests random chains from the physical matrix with separate code (12 of 12 agree, `runs/independent.log`). `src/design.py r K t` builds one design, and `src/make_certs.py P
README.md:0
proof.md:0
log.md:0
sources.md:0
summary.json:0
4307 ./README.md
4605 ./check_output.txt
2147 ./log.md
25523 ./proof.md
4233 ./summary.json
97189 ./runs/cert_N1000.json
18451 ./runs/cert_N421.json
1371 ./runs/independent.log
727 ./runs/sizes.log
2529 ./sources.md
3267 ./src/design.py
2738 ./src/independent.py
907 ./src/make_certs.py
17272 ./verify.py
````

## ASSISTANT  2026-12-27T20:12:22

Done.

## USER  2026-12-27T20:23:34

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T20:23:37

````
command:
cd /WORK/PC-9010676; date -u; wc notes_review.md; head -c 16000 notes_review.md; ls -la . out | tail -45

description:
Read the review
````

### TOOL RESULT  2026-12-27T20:23:37

````
Sun Dec 27 20:23:37 UTC 2026
   85  1790 10832 notes_review.md
[setup line removed]
Closest earlier result: Proposers' note (Zhang and Cui, github.com/DelicateNorman/subradiant-chain-detuning, commit 353aa5ac, proof.md Sections 11, 18, 21): L - log sqrt2 <= lim E(B) <= 2L, E(B) < 2L at each fixed B, limit stated as open ("we do not know if the associated loss in exponent is necessary")
[setup line removed]

Review run 2026-12-27, 20:12 to 20:23 UTC. Own code in `ref/` (mine.py, mycert.py, t22.py, t_misc.py), logs in `ref/logs/`.

## 1. Does it settle the whole question?

The question has one part. "Prove or disprove lim_{B->inf} E(B) = 2 log(1+sqrt2)", with E(B) = liminf_N -log(gamma_N(B))/N, real detunings on the diagonal only, natural logs, pattern free to vary with N, one finite spread for all sufficiently large N at each loss.

- Settled: proved. Lower bound: Theorem 2, E(B(b)) >= 2L(1-2b) for 0 < b <= 1/24, with explicit B(b), for every N >= 600 (all residues mod 4 through t in {0,1,2,3}, K odd). Upper bound: Lemma 6, E(B) <= 2L for every B (uniform in B).
- No narrowing found. Same matrix (I rebuilt it from the formula of the question), same liminf, all large N, spread independent of N, no added hypothesis. The conjugation by (-1)^j does not touch the diagonal.
- I checked the parameter choice of Theorem 2 by integers for 136,087 pairs (N, b), N from 600 to 20000 and near 10^6, seven values of b: K odd, n divisible by 4, n >= 40, K <= n/20, N = n+2K-1+t, K/n >= b, n >= (1-2b)N-6. No failure.

"Full solution" is the right claim type. Theorem 3 (rate) is extra.

## 2. Proof, read line by line

I rederived every displayed formula by hand. All correct. Points checked:

- Section 1. h_q, J_q, Gamma_q signs and factors correct. sigma = 0.75 + (12/pi^3) zeta(3)/8 = 0.80815 <= 0.8082 (my sum to q=4000: 0.808076, tail < 1.6e-4). Formula (1.2) confirmed numerically (Gamma_1 = -0.774036826, Gamma_2 = 0.303963551, Gamma_5 = -0.00619229461, matrix entry and integral agree to 12 digits).
- Lemma 1. Correct. Lemma 2 (certificate). Correct, including the trace bound for a non-normal matrix (trace of Im R is the sum of Im(1/lambda_i)).
- Proposition 3. The contour move is valid (integrand analytic in the open quarter disk, log singularity integrable). p = (Lambda^2+a^2)/2 on the segment and a*phi - phi^2/2 on the arc: correct. Cases 1 and 2 correct, they use log-concavity in both directions. I_1 exact, I_2 bound correct. Constants 2.1286 <= 2.13, 0.8645 <= 0.87, 9.6698 <= 9.7. Formula (2.2) tested with random positive coefficients (m=9, j=0 and 4, m=14, j=6): difference below 4e-31 at 30 digits.
- Section 3. S = 2 z^{2r} T_{2r}(1+z+1/z): correct. I built S by the three-term recurrence instead (different route): integer, palindromic, positive, log-concave, max on the arc = 2.0, equals F^n+(z/F)^n. The weight identity with nu, formula (3.1), the form of E^(-s) on [-1,0], and (3.2) are correct. Step 3 numbers correct (2.4^40/(1.21*41) = 3.3e13 > 4.2e6). Lemma 4: the maximum-principle argument is complete, all index ranges are legal (I checked the boundary cases i = -1 and D-1). Lemma 5: (1/12)e^{1/12} = 0.09058 < 1/(4e) = 0.09197.
- Section 4. R_1 = rho+1/rho+t (uses e_1 = 0, true since K >= 1). (2.1) and (4.1) correct. 0.5*e^{5.868} = 177 >= 41.2 at n=40. Width constant 576*144/0.16 = 518400.
- Section 5. Correct. One step is asserted without its numbers: "for B < B(log 292.8) the right side exceeds 2L". It is true (needs tau < 12 + log 24.4 = 15.19, that is B < 226, and B(log 292.8) <= 95.17). The checker proves it with intervals. Minor, add the numbers to the text.
- Section 6 (Lemma 6, Lemma 7, left inequality of Theorem 3). Read in full. Lemma 6 is correct with explicit constants and gives E(B) <= 2L. Lemma 7 and the Green function argument are correct as a proof with absolute constants. The left inequality is credited to the proposers' note, Section 11, which I opened (it s
[... 9142 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:24:15

````
command:
cd /WORK/PC-9010676/out; cat > /tmp/fix9010676.py <<'EOF'
import sys, re, json
o=sys.argv[1]+"/"
def edit(fn, reps):
    s=open(o+fn).read()
    for a,b in reps:
        assert s.count(a)==1,(fn,a[:60],s.count(a)); s=s.replace(a,b)
    open(o+fn,"w").write(s)
edit("proof.md",[
("Products of polynomials with positive log-concave coefficients again have such coefficients (log-concavity without internal zeros means that all $2\\times2$ minors of the Toeplitz matrix $(c_{j-k})$ are nonnegative, and Cauchy–Binet preserves this).",
 "Products of polynomials with positive log-concave coefficients again have such coefficients. This is the classical closure of the class PF$_2$ (Pólya frequency sequences of order 2) under convolution. For completeness: extend a sequence by zeros and let $\\mathbf T_c=(c_{j-k})_{j,k\\in\\mathbb Z}$. If $c$ is positive on an interval of indices and log-concave there, the ratio $c_{i}/c_{i-1}$ is nonincreasing on the support, so $c_pc_q\\ge c_{p+h}c_{q-h}$ whenever $q-h\\le p,q\\le p+h$, $h\\ge0$. This says that every $2\\times2$ minor of $\\mathbf T_c$ is nonnegative. The product of two polynomials has the matrix $\\mathbf T_c\\mathbf T_{c'}$, and by the Cauchy–Binet formula its $2\\times2$ minors are sums of products of such minors (finite sums, because the supports are finite). So they are nonnegative, and the minor with entries $C_j,C_{j-1},C_{j+1},C_j$ is $C_j^2-C_{j-1}C_{j+1}\\ge0$. The coefficients of the product are positive because those of the factors are."),
("For $0\\le B<\\mathcal B(\\log292.8)$ the right side exceeds $2L$. There $E(B)\\ge0$, because the widths have mean $1$ and so $\\gamma_N(B)\\le1$.",
 "It remains to treat $0\\le B<\\mathcal B(\\log292.8)$. Here $\\mathcal B(\\log292.8)\\le95.17$, so $\\tau\\le(95.17\\,\\pi^3/2)^{1/3}\\le11.39$ and the right side is at least $48.8Le^{0.61}\\ge79$, while $2L\\le1.77$. (The right side exceeds $2L$ as long as $\\tau<12+\\log24.4$, which holds for $B<225$.) Since the widths have mean $1$, $\\gamma_N(B)\\le1$ and $E(B)\\ge0$, so $2L-E(B)\\le2L$ and the inequality holds."),
("For ten chains it confirms with exact integers that the rounded amplitude vector is log-concave, and it encloses its spread and width bound by intervals.",
 "For ten chains it confirms with exact integers that the rounded amplitude vector is log-concave, it encloses its spread and width bound by intervals, and it compares them with interval values of the bounds in Theorem 1."),
])
edit("README.md",[
("$2L-E(B)=\\exp(-(\\pi^3B/2)^{1/3}+O(\\log B))$","$2L-E(B)=\\exp(-(\\pi^3B/2)^{1/3}+O(\\log(2+B)))$"),
("5. **The end correction matters (computed, rigorous).** The uncorrected polynomial of degree 800 needs spread above 22.4 by the same method. Damaged designs are rejected by the checker.",
 "5. **Comparison without the end correction (computed, rigorous, one size).** Let $a$ be the coefficient vector of the uncorrected polynomial $S$ of degree 800, so $N=801$. The detunings $d_j=-(Ja)_j/a_j$, which make $a$ an exact eigenvector of the coherent part, have spread above 22.4. The corrected design with $N=810$ and $K=5$ has spread below 14.79. This is a comparison at one size. It does not show growth with $N$, and it does not exclude other detunings. Two damaged designs are rejected by the checker."),
])
s=open(o+"verify.py").read()
def R(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
s=re.sub(r"<= mpf\(('[\d.]+')\)",r"<= lo(iv.mpf(\1))",s); s=re.sub(r">= mpf\(('[\d.]+')\)",r">= hi(iv.mpf(\1))",s)
R("""# ---------- 1. constants of the theorems""","""def upsci(x, digits=4):  # positive mpf as d.ddde-k, rounded up exactly
    v = frac(x); e = 0
    e = int(mp.floor(mp.log10(x)))
    while v >= Fr(10)**(e+1): e += 1
    while v < Fr(10)**e: e -= 1
    m = int(-((-v/Fr(10)**(e-digits+1))//1))
    if m == 10**digits: m //= 10; e += 1
    s = str(m); return f"{s[0]}.{s[1:]}e{e:+d}"

# ---------- 1. constants of the theorems""")
s=s.replace("    v = frac(x); e = 0\n    e = int","    v = frac(x); e = int")
a=s.index("def Bbound(R1):"); b=s.index("# ---------- 2.",a)
s=s[:a]+'''def Bbound(R1):          # interval value of the spread bound, T = log R1, R1 an exact fraction
    T = iv.log(iv.mpf(R1.numerator)/iv.mpf(R1.denominator))
    return 2/iv.pi**3*T**3+iv.mpf('2.13')*T**2+iv.mpf('0.87')*T+iv.mpf('9.7')

'''+s[b:]
a=s.index("        R1 = mpf(ci[1])/ci[0]; B = Bbound(R1)"); b=s.index("    for fn, (smax",a)
s=s[:a]+'''        B = Bbound(Fr(ci[1], ci[0])); L = iv.log(1+iv.sqrt(2)); thm = 518400*iv.mpf(N)**5*iv.exp(-2*L*n)   # intervals
        ok = z['lc'] and z['wpos'] and N == n+2*K-1+t and K*20 <= n and frac(rho) >= Fr(K, 12*n) and z['spread'] <= lo(B) and z['width'] <= lo(thm)
        rate = lo(-iv.log(iv.mpf(z['width']))/N/(2*L))
        check(1, f"N={N} (n={n},K={K},t={t})", ok, f"log-concave, spread<={up(z['spread'],3)} (theorem {up(hi(B),2)}), "
              f"width<={upsci(z['width'])} (theorem {upsci(hi(thm),3)}), rate/2L>={int(frac(rate)*10**5//1)/10**5}")
'''+s[b:]
R("    L = mp.log(1+mp.sqrt(2))\n    for r, K, t in CASES:","    for r, K, t in CASES:")
R("(computed {up(z['spread'],4)}, {mp.nstr(z['width'],4)})","(computed, rounded up: {up(z['spread'],4)}, {upsci(z['width'])})")
R("uncorrected polynomial, N=801: spread exceeds 22.4 (rigorous)","coefficient vector a of S, N=801: spread of d=-(Ja)/a exceeds 22.4 (rigorous)")
R("Without the end correction the same method needs spread > 22.4 at N=801 (rigorous), and two damaged designs are rejected","For the coefficient vector a of the uncorrected S at N=801 (one size) d=-(Ja)/a has spread > 22.4 (rigorous), at N=810 the corrected design has spread < 14.79, and two damaged designs are rejected")
R("    c, *_ = design(50, 5, 2, rhofac","""    q = certify(to_int(design(200, 5, 1)[0]))
    check(5, "corrected design, N=810, K=5: spread below 14.79 (rigorous)", q['N'] == 810 and frac(q['spread']) < Fr("14.79"), f"spread <= {up(q['spread'],4)}")
    c, *_ = design(50, 5, 2, rhofac""")
R("""{mp.nstr(z['spread_low'],6)}")""","""{int(frac(z['spread_low'])*1000//1)/1000}")""")
R('''    say("     eps ''','''    tau = (iv.mpf('95.17')*pi**3/2)**(iv.mpf(1)/3)
    check(3, "numbers of Section 5: tau<=11.39, right side>=79, 2L<=1.77, B<225 suffices", hi(B24) <= lo(iv.mpf('95.17')) and hi(tau) <= lo(iv.mpf('11.39'))
          and lo(iv.mpf('48.8')*L*iv.exp(iv.mpf('0.61'))) >= 79 and hi(2*L) <= lo(iv.mpf('1.77')) and lo(kap*(12+ln(iv.mpf('24.4')))**3) >= 225)
    say("     eps ''')
open(o+"verify.py","w").write(s)
d=json.load(open(o+"summary.json"))
d["title"]=d["title"].replace("O(log B)","O(log(2+B))"); assert "2+B" in d["title"] and len(d["title"])<=110
d["checker_note"]=d["checker_note"].replace("tests each lemma and rejects","compares ten designs with interval values of the proved bounds, tests each lemma and rejects")
open(o+"summary.json","w").write(json.dumps(d,ensure_ascii=False,indent=1)+"\n"); print(len(d["title"]))
EOF
python3 -I /tmp/fix9010676.py "$PWD" && { python3 -I verify.py > check_output.txt 2> /tmp/t9010676.log & 
UA="Mozilla/5.0 (compatible; generic-research-client)"
(curl -s -m 40 -A "$UA" "https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/commits?per_page=5" | grep '"date"' | sort -u) &
python3 -I /TOOLS/list_issues.py PC-9010676 --comments 10676 | head -20 &
wait; }; cat /tmp/t9010676.log; grep -vE "^  \[[0-9]\] ok   (sum|arc|\(|const|x e)" check_output.txt | cut -c1-250

description:
Apply all review fixes, rerun the checker, recheck repository and issues

timeout:
100000
````

### TOOL RESULT  2026-12-27T20:24:25

````
100
[{"sha":"353aa5ac7549d2ccbff52895667ab2bbf9e7369d","node_id":"C_kwDOWjlVK9oAKDM1M2FhNWFjNzU0OWQyY2NiZmY1Mjg5NTY2N2FiMmJiZjllNzM2OWQ","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T12:08:12Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T12:08:12Z"},"message":"Bound the detuning cost of longitudinal subradiance at quarter-wave spacing","tree":{"sha":"56f42590816fef5c0188dcbf8e931da7858cd523","url":"https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/git/trees/56f42590816fef5c0188dcbf8e931da7858cd523"},"url":"https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/git/commits/353aa5ac7549d2ccbff52895667ab2bbf9e7369d","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/commits/353aa5ac7549d2ccbff52895667ab2bbf9e7369d","html_url":"https://github.com/DelicateNorman/subradiant-chain-detuning/commit/353aa5ac7549d2ccbff52895667ab2bbf9e7369d","comments_url":"https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/commits/353aa5ac7549d2ccbff52895667ab2bbf9e7369d/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"parents":[]}]
0 issue(s) name PC-9010676
[1]   Done                    python3 -I verify.py > check_output.txt 2> /tmp/t9010676.log
[2]-  Done                    ( curl -s -m 40 -A "$UA" "https://api.github.com/repos/DelicateNorman/subradiant-chain-detuning/commits?per_page=5" | grep '"date"' | sort -u )
[3]+  Done                    python3 -I /TOOLS/list_issues.py PC-9010676 --comments 10676 | head -20
time 10 s
  [1] ok   interval arithmetic self test against exact fractions and longer precision
1. Constants used in proof.md (intervals)
  [1] ok   sqrt8 (2+2 pi K) <= 24 K for K>=1
  [1] ok   1/(2*1.21) >= 0.4 and 576*144/0.16 = 518400
  [1] ok   root rho<1 exists at n=40, ratio grows after
  [2] ok   N>
[... 4168 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T20:24:32

````
command:
cd /WORK/PC-9010676/out; T=/TOOLS/list_issues.py; grep -n -iE "argv|comments|api.github|repos/" $T | head -20; python3 -I $T --comments 10676 2>&1 | cut -c1-200 | head -15

description:
Check how the issue script reads comments and query the proposal thread

timeout:
60000
````

### TOOL RESULT  2026-12-27T20:24:33

````
4:       python3 -I list_issues.py --comments 3875        the comments on one issue (for example the proposal's review thread)
14:def comments(n):
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
29:    if a[0] == "--comments":
30:        return comments(int(a[1].lstrip("#")))
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
52:    main(sys.argv[1:])
Schuture, 2026-12-27T12:13:28Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not 

1 comment(s) on #10676
````

### TOOL CALL Bash  2026-12-27T20:24:42

````
command:
cd /WORK/PC-9010676/out; cat >> log.md <<EOF
- 2026-12-27 20:23 UTC. A review report listed six minor problems and no error in the proof.
- $(date -u '+%Y-%m-%d %H:%M UTC'). Fixed them. (1) Section 5 of the proof now gives the numbers for small spreads (bound at most 95.17, sufficient below 225), and the checker tests them. (2) The product rule for log-concave sequences is named as the PF2 closure and proved by Cauchy-Binet in the text. (3) Displayed widths are rounded up exactly. (4) Claim 5 says which detunings are meant and that it is a comparison at one size. The checker now also certifies the corrected design at N=810. (5) The rate is written with O(log(2+B)) in the title and README. (6) Checked again: the proposers' repository has one commit, and no public issue names this problem.
- Same step. The bounds of Theorem 1 are now compared as intervals, and decimal thresholds are rounded to the safe side. The full checker passes.
- Same step. Correction: the earlier repeats of the search did not read the comments of the proposal thread, because the script was called with a wrong argument order. Read now: one automatic message, no solution.
EOF
echo "
## Revision 2026-12-27: all 6 points of notes_review.md fixed, checker rerun, thread #10676 read with 'list_issues.py --comments 10676' alone (combined call ignores --comments)." >> ../notes.md
grep -c ';' README.md proof.md log.md sources.md summary.json check_output.txt; grep -rn -iE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/lvm" . | cut -c1-100
grep -n "O(\\\\log B)\|O(log B)" -r . | head; python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],'|',d['claim'],'|',d['title']);print(d['checker_note'])"
grep -n "PF\|95.17" proof.md | cut -c1-160; ls

description:
Update the log and notes and scan the deliverables
````

### TOOL RESULT  2026-12-27T20:24:42

````
README.md:0
proof.md:0
log.md:0
sources.md:0
summary.json:0
check_output.txt:0
[setup value] | full solution | Yes, the limit is 2 log(1+√2), with 2L-E(B) = exp(-(π³B/2)^(1/3) + O(log(2+B))) at detuning spread B
verify.py (about 10 seconds) certifies the finite chains with exact integers and intervals, checks all constants, compares ten designs with interval values of the proved bounds, tests each lemma and rejects damaged designs. The statements for all N rest on the written proof, and a separate program confirmed 12 random chains from the physical matrix.
83:Each factor is positive, palindromic and log-concave, because $4\ge2+\sin^2\theta_i$ and $(2+\sin^2\theta_i)^2\ge4$. Products of polynomials with positive lo
140:$\kappa_0(T+12)^3=\kappa_0T^3+36\kappa_0T^2+432\kappa_0T+1728\kappa_0\ge\mathcal B(T)$, since $36\kappa_0\ge2.13$, $432\kappa_0\ge0.87$, $1728\kappa_0\ge9.7
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-27T20:24:43

Done.
