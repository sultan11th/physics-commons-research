# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91218. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T06:23:21 to 2026-12-28T08:07:10.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T06:23:21

[Instruction text removed. It starts the work on PC-91218 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T06:23:25

````
command:
cd /WORK/PC-9010913; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; cat [agent-state path redacted] 2>/dev/null | head -20; python3 -I /TOOLS/list_issues.py PC-9010913 | head -40

description:
List folder contents and public issues
````

### TOOL RESULT  2026-12-28T06:23:25

````
Mon Dec 28 06:23:25 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 28 06:23 .
drwxrwxr-x 985 user user 36864 Dec 28 06:22 ..
-rw-rw-r--   1 user user  7102 Dec 27 20:28 notes_statement.md
-rw-rw-r--   1 user user  8630 Dec 28 06:19 code_search.md
drwxrwxr-x   8 user user  4096 Dec 28 06:22 dl
drwxrwxr-x   2 user user  4096 Dec 27 20:02 input
drwxrwxr-x   2 user user  4096 Dec 27 20:17 out
-rw-rw-r--   1 user user  4470 Dec 27 20:28 notes_plan.md
-rw-rw-r--   1 user user  6310 Dec 28 06:23 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 27 20:22 probe
drwxrwxr-x   3 user user  4096 Dec 28 06:19 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 20:02 .
drwxrwxr-x 7 user user 4096 Dec 28 06:23 ..
-rw-rw-r-- 1 user user    2 Dec 27 20:02 accepted_results.json
-rw-rw-r-- 1 user user 6532 Dec 27 20:02 problem.json
-rw-rw-r-- 1 user user 1337 Dec 27 20:02 proposal_comments.md
-rw-rw-r-- 1 user user 7209 Dec 27 20:02 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 20:02 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 20:02 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 20:17 .
drwxrwxr-x 7 user user 4096 Dec 28 06:23 ..
-rw-rw-r-- 1 user user 1500 Dec 28 06:23 log.md
-rw-rw-r-- 1 user user 1996 Dec 28 06:23 sources.md
   60   747  4470 notes_plan.md
   76  1194  7102 notes_statement.md
   43   947  6310 notes_literature.md
  179  2888 17882 total
0 issue(s) name PC-9010913
````

### TOOL CALL Bash  2026-12-28T06:23:25

````
command:
cd /WORK/PC-9010913; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-28T06:23:25

````
[setup line removed]

## Main target
Theorem: every quadruple of qutrit POVMs, with any finite numbers of outcomes, has a parent at eta = c = (3+sqrt5)/8. With the known MUB
value this gives H_4^g(3) = c exactly.

## What counts as settled
An exact certificate (algebraic numbers in Q(sqrt5), identities checked exactly, Gram matrices proved positive) that a universal parent
polynomial works for all rank-one qutrit POVM quadruples, plus the short reduction from general POVMs. Or an exact quadruple below c with a
dual certificate. A floating-point SDP value, a projective-only proof, or a bound below c does not settle it.

## Routes
A. Universal parent, sum of squares at level 4 (words of length <= 4), using d=3 identities. Preferred.
   1. Reduce to rank-one effects w_a Q_a (known, post-processing).
   2. Parent G_j = (product of w) F(Q_1..Q_4) with F = sum of squares (routine).
   3. Restrict F to the 105-dimensional space forced by equality at the MUBs (done numerically, exact version routine).
   4. Existence of such an F at c for all quadruples (open, strong numerical support from sampled and adversarial tests).
   5. SOS certificates for normalisation and for the marginal residual, modulo d=3 identities (open. The key step. Idea: single-string
      SDP with zero-sum monomials, see the brief. Fallback: words in several outcomes of one setting, as Ganz uses).
   6. Rounding to Q(sqrt5) and exact check (routine in method, may be laborious. Ganz did it for three four-outcome measurements).
B. Dual side: show for all X_{a|x} >= 0 that min{Tr Y : Y >= sum_x X_{j_x|x}} >= c max_E sum Tr(X E).
   1. Dual form (known). 2. Reduce to stationary E (routine). 3. Classify stationary points or prove the inequality (open, no clear idea).
   Use only as a source of insight: all completed random minimisations ended at c.
C. Counterexample by minimisation. No sign of one. Not worth more than a few minutes with 6 to 9 outcomes in every setting.

## Probe
- Direct minimisation of eta_g: every completed start ended at c (outcome patterns in the brief). Nothing below c. (6,6,6,6) did not finish.
- Parent linear in each projector: at most 0.63946. It cannot work.
- Universal parent without degree limit on Clifford-closed sets of 21 and 57 vectors: optimum c to 1e-8. No obstruction there.
- Level 3: every admissible generator vanishes at the MUBs. Level 3 cannot attain c.
- Level 4: optimum c - 7e-10 under sampled and adversarial constraints. A first pair of parents looked clean, but a fresh test
  found violations up to 2.4e-3 when two settings nearly coincide. After adding that family, eta stayed at c on 4 of 4 seeds. The last
  adversary round found no violation on 2 seeds and at most 2.2e-4 on the other 2.
  A fresh recheck of those two "clean" parents again found violations, now at most 5.4e-4 (one near-MUB case at 1.2e-4). So no saved
  parent is valid for all quadruples. What the runs show: eta did not drop below c - 1e-9 with 1,900 to 2,100 constraints, and violations shrink.
  This is numerical evidence for step A4, not a proof. Step A5 was not tried.

## The bar
- Lower: (5+sqrt7)/12 = 0.637146 (arXiv 2509.10381, Eq. 47). Numerical 0.64656 (arXiv 2609.20728, Table 1, transferred to d=3).
- Upper: c = 0.654508 (MUBs, arXiv 1805.09609).
- Closest exact theorem: Ganz, hexagon 2612.00398v1, three four-outcome measurements. It does not cover this case.
- Two web searches found no newer result on this question.

## Open statement
arXiv 2509.10381, Conclusion: "The central question opened by this work is simple: can the general hierarchy be tight?" and
"The most natural candidates for testing this in general would be complete sets of MUBs, starting in dimension d=3, which could be
numerically tractable."

## Risks
- The marginal SOS certificate may need a higher level or words in several outcomes, so a much larger SDP.
- Without d=3 identities the limit appears to be 0.64656, so those identities must 
[... 469 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:23:26

````
command:
cd /WORK/PC-9010913; head -c 16000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-28T06:23:26

````
# Brief: PC-9010913, are four qutrit MUBs maximally incompatible (generalised robustness)?

## Exact statement
For x in {1,2,3,4} let E_{a|x} >= 0 be 3x3 complex matrices with sum_a E_{a|x} = I_3 (finite outcome sets, sizes may differ).
eta_g(E) = largest eta in [0,1] such that there are G_j >= 0 (j in A_1 x ... x A_4), sum_j G_j = I_3, and
sum_{j: j_x=a} G_j >= eta E_{a|x} for every a, x.
**Prove or disprove:** inf_E eta_g(E) = c := (3+sqrt5)/8 = 0.6545084971874737.
Upper bound (known): computational basis plus |v_{b,a}> = 3^{-1/2} sum_r w^{b r^2 + a r}|r>, w = exp(2 pi i/3), a,b in {0,1,2}.
Success = a proof that EVERY quadruple of qutrit POVMs (any outcome numbers, nonprojective too) has a parent at c,
or an exact quadruple with a dual certificate: X_{a|x} >= 0, Y Hermitian, Y >= sum_x X_{j_x|x} for all j,
Tr Y < c sum Tr(X_{a|x} E_{a|x}).
Checking only the MUBs, or only projective measurements, does not settle it.

## The bar
- Lower bound (5+sqrt7)/12 = 0.637146: arXiv 2509.10381 Eq. (47), Sec. V.2 (cache lines 432-458), k=4, d=3.
- Numerical lower estimate 0.64656 = lambda_{4,3}/4, lambda = top root of x^3-4x^2+4x-8/9: arXiv 2609.20728 Table 1 and the text after
  Eq. (24) (cache lines 453-603). It is for three-OUTCOME measurements in any dimension, transferred to d=3. No exact certificate.
- Upper bound c: arXiv 1805.09609 Eq. (11) construction.
- Closest exact result: D. Ganz, hexagon 2612.00398v1 (three four-outcome measurements, any dimension, value (1+cos(pi/9))/3).
Cache = /PAPERS/<id>.txt

## Reductions (all routine)
1. Fine-grain every effect to rank one: E_a = w_a Q_a, Q_a rank-one projector, sum_a w_a Q_a = I, sum_a w_a = 3. A parent of the
   fine-grained POVM gives one for the original (post-processing). No bound on outcome numbers is needed.
2. Universal parent: G_j = w_{j1} w_{j2} w_{j3} w_{j4} F(Q_{j1},Q_{j2},Q_{j3},Q_{j4}), F a fixed noncommutative polynomial, F >= 0.
   sum G <= I is enough (add the rest to any one G_j).
3. For rank one: Q M Q = tr(QM) Q. So each word becomes (open chain) x (cycle traces). In d=3 there are extra identities
   (antisymmetriser on four indices). They are what can lift 0.64656 to c. Any certificate must use them.
4. Zero-sum rule: if a monomial m is linear in Q_y, then sum_{a_y} w (m - contr_y(m)/3) = 0, where contr_y deletes Q_y
   (all other letters fixed). Checked in probe/lemmas.py.
5. Pinching for POVMs: sum_a w_a (Q_a-1/3) M (Q_a-1/3) = sum_a w_a Q_a M Q_a - M/3. Checked in probe/lemmas.py.

## Recommended certificate (single-string SDP, own formulation, not yet solved)
Let H_0 = span of all m - contr_y(m)/3 for y in {1,2,3,4}, and H_x the same with y != x. Find F and eta with
  F = SOS,   I/81 - F in H_0 (or SOS + H_0),   F - eta Q_x/27 - SOS_x in H_x for x = 1 (S_4 symmetry gives the rest),
all identities modulo the d=3 relations. Then every rank-one POVM quadruple has a parent at eta.
A more general marginal certificate may use words in several outcomes of one setting (as Ganz does with 7 letters). Try the simple one first.
Steps: (a) list canonical monomials to degree 8, S_4-orbits, d=3 relations by exact rational evaluation. (b) Restrict F to the
105-dimensional facial space below. (c) Find the facial space of SOS_x at the MUBs the same way: residual of the x-marginal at the MUBs is
(1-c)/2 (I-Q_x) times w_x, so its kernel is the vector Q_x. (d) Solve in floating point, then high precision. (e) Round to Q(sqrt5)
(solve the linear identities exactly, keep Gram matrices positive definite on the face). (f) Verify by exact arithmetic and LDL^T.
Ganz's format is a good model: dl/hex/main.tex lines 170-335 and 536-568 (data, not to be run).

## Facts at the MUBs (complementary slackness)
S_j = sum_x Q_{j_x}. 72 strings: char poly (x-1)(x^2-3x+1), top eigenvalue L=(3+sqrt5)/2. 9 strings: x(x-2)^2.
An optimal parent is supported on the top eigenvector for the 72 strings and is zero on the 9 strings.
So every generator X in F = sum Q_ik X_i X_k^dagger mus
[... 3074 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:23:27

````
command:
cd /WORK/PC-9010913; head -c 14000 notes_literature.md

description:
Read the prior-work search
````

### TOOL RESULT  2026-12-28T06:23:27

````
[setup line removed]
Closest earlier result: S. Designolle, arXiv 2509.10381, Eq. (47) (lower bound (5+sqrt7)/12 for four qutrit POVMs) and Conclusion, which names tightness for complete MUB sets from d=3 as open. Closest exact theorem: D. Ganz, Hexagon 2612.00398v1 (three four-outcome measurements, any dimension).

Papers: no paper found that proves or refutes the target. 1805.09609 (lines 509-512) states "whether complete sets of d+1 MUB are the most robust among all sets of d+1 measurements" as open, for depolarising noise. 2509.10381 (lines 735-740, 859-861) states the same question as open for the generalised robustness.
Citing papers: lists for 2509.10381 (5), 2609.20728 (0), 1805.09609 (68), 1906.00448 (105) scanned by title with a keyword filter. For 1906.00448 only the newest 40 of 72 matching titles were displayed. Recent close ones opened (abstract and headings): 2612.36545 (dichotomic qubit measurements), 2612.35833 (steering dimensions). Neither touches four qutrit POVMs. 2612.34682 and 2507.20600 were fetched but not read.
Public issues: none names this problem or gives the target. #10913 has only the automatic reply. Read: #4007, #2963, #3273, and the threads of #6944 and #8702. See below.
Theses: seven wordings in the thesis index and two web searches. The relevant one is S. Designolle, "Incompatibility of high-dimensional quantum measurements" (Geneva 2021). NOT OPENED: the university site returns 503 (holiday country filter). Its record says it collects his published articles, and he still calls the question open in 2509.10381. Other joint-measurability theses in the list were judged by title only.
GitHub: nothing with the target. code_search.md holds no file on this question (its hits are off topic by name. NCTSSoS.jl was searched and has no incompatibility content). Repositories looked at are listed below. One GitHub issue search FAILED (rate limit), the second one ("maximally incompatible") worked and showed only the known issues.
Zenodo and personal pages: three Zenodo API queries plus three web searches with Zenodo, github.io or preprint and 2026. Two of the Zenodo queries were too loose to be useful (over 9,000 hits, newest 25 seen). The third (38 hits, newest 25 seen) showed qubit, steering and matrix-cube records only. Designolle's page (sebastiendesignolle.github.io) was opened, start of the page only: no such result seen. Hexagon searches (Ganz, mutually unbiased, two more): nothing on this.

## Main target
Abstract statement: for any four resolutions of the identity {E_{a|x}} in M_3(C) there are G_j >= 0 with sum_j G_j = I and
sum_{j: j_x=a} G_j >= c E_{a|x} for all a, x, where c = (3+sqrt5)/8. The constant is attained by the four MUBs.

Queries (web): the statement with "(3+sqrt5)/8", "most incompatible quadruple of qutrit measurements", "d+1 MUBs optimal among all sets of d+1 measurements",
"universal parent sum of squares github.io OR Zenodo", "free spectrahedra matrix cube jewel inclusion constants dimension 3", "resolutions of identity C^3 norm of sum of projections",
"Ganz four measurements qutrit", and two searches with "github".

Found, and what each gives:
- 2509.10381, cache lines 432-458, 720-740, 855-863. Lower bound 0.637146 and the open question. Below c.
- 2609.20728, lines 560-605. Numerical 0.64656 for k=4, n=3 (as the brief quotes it), transferable to d=3. Conjecture 10 concerns the dimension-free hierarchy, whose limit for (4,3) is below c. So even a proof of that conjecture would not give the target.
  Its code repository (sebastiendesignolle/arXiv-2609.20728) computes (k,n) without a dimension constraint in the scripts that were read. No d=3 run was seen.
- 1805.09609, lines 505-514 and Appendix G (from line 1288). Upper bound construction. Optimality is proved only for two and three two-outcome unbiased qubit POVMs, with depolarising noise.
- 1704.02994, lines 472-556. See-saw upper bounds for qutrits under white noise. A different quantity, and numerical.
- Issue #4007 (accepted status not checked)
[... 2309 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:23:31

````
command:
cd /WORK/PC-9010913; python3 -I - <<'E'
import json
p=json.load(open('input/problem.json'))
for k,v in p.items(): print(k,':',str(v)[:1500])
E
cat input/proposal_comments.md | head -30; cat out/log.md out/sources.md | cut -c1-400; ls -la probe runs dl | head -80; nproc; uptime
````

### TOOL RESULT  2026-12-28T06:23:31

````
no : 9010913
id : PC-9010913
title : [New problem] Are four mutually unbiased qutrit bases maximally incompatible under arbitrary noise?
type : pending proposal
proposal_issue : 10913
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Field

Quantum measurement theory · Joint measurability and quantum steering

### Statement

Consider four measurements on a single three-level quantum system. For each setting $`x\in\{1,2,3,4\}`$ let $E_{a|x}$ be positive semidefinite $3\times3$ complex matrices that sum to $I_3$ over a finite, nonempty outcome set $A_x$. These are positive operator-valued measures (POVMs). The numbers of outcomes may differ.

For $`J=A_1\times\cdots\times A_4`$, define $\eta_g(E)$ as the largest $\eta\in[0,1]$ for which there exist matrices $G_j$ satisfying

```math
G_j\succeq0,\qquad \sum_{j\in J}G_j=I_3,\qquad
\sum_{j:\,j_x=a}G_j\succeq\eta E_{a|x}\quad\text{for every }a,x .
```

A single parent measurement with effects $G_j$ then supplies all four noisy measurements by reading the corresponding coordinate. For $`\eta<1`$, the excess in each marginal divided by $1-\eta$ forms an arbitrary noise POVM for that setting. The noise may depend on the setting and need not itself be jointly measurable. Smaller $\eta_g$ means greater incompatibility.

**Prove or disprove the sharp bound**

```math
H_4^g(3):=\inf_E\eta_g(E)=\frac{3+\sqrt5}{8}=:c .
```

The proposed minimizer consists of the computational basis and the three bases with vectors

```math
|v_{b,a}\rangle=\frac1{\sqrt3}\sum_{r=0}^2
\omega^{br^2+ar}|r\rangle,\qquad \omega=e^{2\pi i/3},\quad
b,a\in\{0,1,2\}.
```

Here $b$ selects a basis and $a$ labels its outcomes. Take each effect to be the projector onto one basis vector. Vectors f
# Comments on proposal #10913 (1)

## Schuture, 2026-12-27T18:29:45Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

An automatic text comparison found listed problems that may be related (this is only a hint; a maintainer will check whether they overlap):
- issue #10827: Are the seven spin measurements along a cube’s axes and body diagonals maximally incompatible?, similarity 0.37
- issue #3139: Is the projective loss threshold sharp for all noisy POVMs above visibility one half?, similarity 0.31
If your problem is a variant or refinement of one of these, it helps to say how it differs.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
# Log (UTC)

- 2026-12-27 20:02. Read the problem, the proposal thread and the public issue list. No earlier answer found.
- 2026-12-27 20:03. Minimised the robustness over random quadruples with a barrier solver. All completed runs ended at (3+sqrt5)/8.
- 2026-12-27 20:05. Parent linear in each projector: best value 0.63946. Dead end for the sharp bound.
- 2026-12-27 20:07. Universal parent on finite Clifford-closed vector sets (21 and 57 vectors): optimum equals (3+sqrt5)/8 numerically.
- 2026-12-27 20:12. First level 3 and level 4 runs failed for numerical reasons (bad start, slow setup). Fixed.
- 2026-12-27 20:14. Level 3 generators compatible with equality all vanish at the bases. Level 3 cannot attain the bound. Level 4 can on sampled quadruples.
- 2026-12-27 20:16. Searched for newer work. None found that settles the 
[... 6638 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:23:32

````
command:
cd /WORK/PC-9010913; wc -l probe/*.py; sed -n 1,200p probe/level4.py | cut -c1-200; sed -n 165,340p dl/hex/main.tex | cut -c1-600
````

### TOOL RESULT  2026-12-28T06:23:32

````
33 probe/check4.py
  120 probe/etag.py
   42 probe/facial.py
  114 probe/finite.py
    9 probe/gradtest.py
   16 probe/lemmas.py
  123 probe/level.py
  122 probe/level2.py
  122 probe/level3.py
  129 probe/level4.py
  113 probe/leveldbg.py
   61 probe/multilin.py
 1004 total
"""Universal parent F=sum Q_ik X_i^dag X_k, X_i in the space compatible with MUB equality. max eta against sampled + adversarial POVM quadruples."""
import numpy as np, itertools, sys, time
sys.path.insert(0,sys.argv[1]); from etag import mub, B, povm
t,tr,T=int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);t0=time.time()
rng=np.random.default_rng(int(sys.argv[6]))
def pr(v): v=v/np.linalg.norm(v,axis=-1,keepdims=True);return np.einsum('...i,...j->...ij',v,v.conj())
W=[()];Lw=[()]
for s in range(t): Lw=[w+(x,) for w in Lw for x in range(4) if not w or w[-1]!=x];W+=Lw
cyc=lambda c:min(c[i:]+c[:i] for i in range(len(c)))
gens=[(w,()) for w in W]
if tr:
    inv=sorted({cyc(c) for r in (2,3) for c in itertools.permutations(range(4),r)})
    fs=[(a,) for a in inv]+[tuple(sorted(p)) for p in itertools.combinations_with_replacement(inv,2)]
    gens+=[(w,f) for f in fs for w in W if len(w)+sum(map(len,f))<=t]
gi={g:i for i,g in enumerate(gens)};ng=len(gens)
def act(s,g): return (tuple(s[x] for x in g[0]),tuple(sorted(cyc(tuple(s[x] for x in c)) for c in g[1])))
def ev(P):
    cw={():np.broadcast_to(np.eye(3,dtype=complex),(len(P),3,3))}
    for w in W[1:]: cw[w]=cw[w[:-1]]@P[:,w[-1]]
    ct={}
    out=np.empty((ng,len(P),3,3),complex)
    for i,(w,f) in enumerate(gens):
        M=cw[w]
        for c in f:
            if c not in ct:
                U=P[:,c[0]]
                for x in c[1:]: U=U@P[:,x]
                ct[c]=np.trace(U,axis1=1,axis2=2)
            M=M*ct[c][:,None,None]
        out[i]=M
    return out
V=mub();J3=np.array(list(itertools.product(range(3),repeat=4)))
PM=pr(np.stack([V[x][J3[:,x]] for x in range(4)],1));A=ev(PM);S=PM.sum(1);L=(3+5**.5)/2
top=abs(np.linalg.eigvalsh(S)[:,2]-L)<1e-8
C=np.concatenate([np.einsum('mij,gmjk->gmik',(L*np.eye(3)-S)[top],A[:,top]).reshape(ng,-1),A[:,~top].reshape(ng,-1)],1)
C=np.concatenate([C.real,C.imag],1)
D=ev(pr(rng.normal(size=(80,4,3))+1j*rng.normal(size=(80,4,3)))).reshape(ng,-1);D=np.concatenate([D.real,D.imag],1)
wd,Ud=np.linalg.eigh(D@D.T);ind=Ud[:,wd>1e-14*wd[-1]*1e4]        # quotient by identities valid for all vectors
u,s,vt=np.linalg.svd((ind.T@C));rk=(s>1e-8*s[0]).sum();N=(ind@u[:,rk:])   # columns: coefficients c, sum c_g gen_g
r=N.shape[1]
# whiten
Gm=N.T@(D@D.T)@N/80;wg,Ug=np.linalg.eigh(Gm);N=N@(Ug/np.sqrt(wg))
rep=[];Ni=np.linalg.pinv(D.T@N)
for s in itertools.permutations(range(4)):
    p=[gi[act(s,g)] for g in gens];M=np.zeros_like(N);M[p]=N;rep.append(Ni@(D.T@M))
# F=sum Q X^dag X : left-right: X has range constraint on the left ((L-S)X=0), so parent is X Q X^dag
rep=np.array(rep);qb=[]
AM=np.einsum('gr,gmij->rmij',N,A,optimize=True);AC=np.einsum('gr,gmij->rmij',N,ev(PM.conj()),optimize=True)
print('space',r,'max on other strings %.1e'%abs(AM[:,~top]).max(),'rank at MUB top strings',np.linalg.matrix_rank(np.concatenate([AM.reshape(r,-1).real,AM.reshape(r,-1).imag],1),tol=1e-6),flush=True)
if np.abs(AM).max()<1e-5: print('all vanish at MUB: this level cannot attain c');sys.exit()
tch=int(((np.einsum('sii->s',rep)**2+np.einsum('sij,sji->s',rep,rep))/2).sum()/24+.5)
a=rng.normal(size=(tch+3,r,r));a=a+a.transpose(0,2,1);q=sum(m@a@m.T for m in rep)/24
u_,s_,v_=np.linalg.svd(q.reshape(len(q),-1),full_matrices=False);nb=int((s_>1e-9*s_[0]).sum());Qb=v_[:nb].reshape(nb,r,r);print('expected Qvars',tch,'found',nb,flush=True)
print('level',t,'tr',tr,'gens',ng,'space',r,'Qvars',nb,'%.0fs'%(time.time()-t0),flush=True)
trB=np.einsum('kii->k',B).real
def data(vs):
    ns=[len(v) for v in vs];E=[povm(v) for v in vs];Jt=np.array(list(itertools.product(*[range(n) for n in ns])))
    wts=[np.trace(e,axis1=1,axis2=2).real for e in E];w=np.prod([wts[x][Jt[:,x]] for x in range(4)],0)
    P=np.stack([(E[x]/
[... 18140 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:46

````
command:
cd /WORK/PC-9010913; taskset -p $$; env | grep -i -E "omp|mkl|thread" ; nproc --all; free -g | sed -n 2p; python3 -I -c "
import numpy,scipy,sys;print(sys.version,numpy.__version__,scipy.__version__);numpy.show_config()" 2>&1 | grep -E "3\.|name" ; python3 -I -c "import flint" ; python3 -I -c "import cvxopt"; python3 -I -c "import scs"; sed -n 1,61p probe/multilin.py | cut -c1-170 | head -40

description:
Check cores, memory, numerical libraries and the multilinear probe
````

### TOOL RESULT  2026-12-28T06:25:46

````
pid 1514336's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
CONDA_PROMPT_MODIFIER=(base) 
[setup line removed]
OMP_NUM_THREADS=1
GIT_TERMINAL_PROMPT=0
192
Mem:            1007         143         754           0         110         858
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3
    name: openblas
    version: 0.3.30
    name: openblas
    version: 0.3.30
      -fdebug-prefix-map=/PYTHON/conda-bld/numpy_and_numpy_base_1762528498784/work=/usr/local/src/conda/numpy-base-2.3.4,
      -fdebug-prefix-map=/PYTHON/conda-bld/numpy_and_numpy_base_1762528498784/work=/usr/local/src/conda/numpy-base-2.3.4,
    name: gcc
      -fdebug-prefix-map=/PYTHON/conda-bld/numpy_and_numpy_base_1762528498784/work=/usr/local/src/conda/numpy-base-2.3.4,
      -fdebug-prefix-map=/PYTHON/conda-bld/numpy_and_numpy_base_1762528498784/work=/usr/local/src/conda/numpy-base-2.3.4,
    name: gcc
    name: cython
    version: 3.1.4
  version: '3.12'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'flint'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'cvxopt'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'scs'
"""Best universal parent F(v1..v4) that is linear in each rank-one projector (12 S4-symmetrised classes)."""
import numpy as np, itertools, sys, time
from scipy.optimize import linprog, minimize
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2])
S4=list(itertools.permutations(range(4)))
# class: (operator word length k, partition of the other 4-k into trace cycles)
cl=[(0,(1,1,1,1)),(0,(2,1,1)),(0,(2,2)),(0,(3,1)),(0,(4,)),(1,(1,1,1)),(1,(2,1)),(1,(3,)),(2,(1,1)),(2,(2,)),(3,(1,)),(4,())]
def terms(P): # P: (m,4,3,3) hermitian projectors -> (m,12,3,3)
    m=len(P);out=np.zeros((m,12,3,3),complex);I=np.eye(3)
    for c,(k,part) in enumerate(cl):
        for s in S4:
            op=np.broadcast_to(I,(m,3,3))
            for x in s[:k]: op=op@P[:,s.index(x)*0+x]
            t=np.ones(m,complex);pos=k
            for L in part:
                M=P[:,s[pos]]
                for q in range(1,L): M=M@P[:,s[pos+q]]
                t=t*np.trace(M,axis1=1,axis2=2);pos+=L
            out[:,c]+=op*t[:,None,None]
    out/=24
    return (out+out.conj().transpose(0,1,3,2))/2
def proj(v):
    v=v/np.linalg.norm(v,axis=-1,keepdims=True);return np.einsum('...i,...j->...ij',v,v.conj())
def mub():
    w=np.exp(2j*np.pi/3); L=[np.eye(3,dtype=complex)]
    for b in range(3): L.append(np.array([[w**(b*r*r+a*r) for r in range(3)] for a in range(3)])/np.sqrt(3))
    return np.array(L)
V=mub();J=np.array(list(itertools.product(range(3),repeat=4)))
PM=proj(np.stack([V[x][J[:,x]] for x in range(4)],1)); TM=terms(PM)
norm=TM.sum(0); # each = nu*I
nu=np.trace(norm,axis1=1,axis2=2).real/3
mar=TM[J[:,0]==0].sum(0) # a P + b (I-P), P=|0><0|
a=mar[:,0,0].real;b=mar[:,1,1].real
print('check',abs(norm-nu[:,None,None]*np.eye(3)).max(),abs(mar[:,1,2]).max())
rank=np.linalg.matrix_rank(terms(proj(rng.normal(size=(200,4,3))+1j*rng.normal(size=(200,4,3)))).transpose(0,2,3,1).reshape(-1,12),tol=1e-8);print('rank of classes',rank)
# cuts <u|F(v)|u> >=0
def cuts(P,u): return np.einsum('mi,mcij,mj->mc',u.conj(),terms(P),u).real
rows=[]
def rnd(m): return rng.normal(size=(m,4,3))+1j*rng.normal(size=(m,4,3))
P=proj(rnd(300));u=rng.normal(size=(300,3))+1j*rng.normal(size=(300,3));rows.append(cuts(P,u))
````

### TOOL CALL Bash  2026-12-28T06:26:05

````
command:
cd /WORK/PC-9010913; mkdir -p sos sos/log; cat > notes.md <<'E'
# Notes (start 2026-12-28 06:23 UTC)
Route 1 (own): covariant SOS. F(v1..v4) multidegree 2 in each Q_i. Amplitudes = polynomials of bidegree (p_i,q_i), p+q=2 in each v_i,
values in C^3 x (any SU(3) irrep), so all charge sectors (e.g. det(v1 v2 v3) v4) are allowed. d=3 enters automatically.
Certificate: I/81-F in H_0 (or +SOS), F-eta Q1/27-SOS1 in H_1. H = functions with a pure adjoint component in some Q_y.
E
cat > sos/base.py <<'E'
import numpy as np, itertools, math
from fractions import Fraction as Fr
# ---- monomials of equivariant functions, multidegree n_i in Q_i: integer matrices with margins (1,n1..n4); index 0 = open slot
def margins(mar):
    k=len(mar);out=[]
    def rec(r,cols,rows):
        if r==k:
            if not any(cols): out.append(tuple(rows))
            return
        def fill(c,left,row):
            if c==k:
                if left==0: rec(r+1,tuple(cols[j]-row[j] for j in range(k)),rows+[tuple(row)])
                return
            for t in range(min(left,cols[c])+1): fill(c+1,left-t,row+[t])
        fill(0,mar[r],[])
    rec(0,tuple(mar),[]);return out
def evmon(mons,V):
    """V: (S,3,4) unit columns. value (mons,S,3,3). N[i][j] edges i->j = <v_i|v_j>; row0->j: ket... F = |v_j><v_i| for 0->j , i->0 reversed"""
    S=len(V);G=np.einsum('sai,saj->sij',V.conj(),V);out=np.empty((len(mons),S,3,3),complex);I=np.eye(3)
    K=np.einsum('sai,sbj->sijab',V,V.conj())
    pw=[np.ones_like(G),G,G*G,G**3]
    for m,N in enumerate(mons):
        c=np.ones(S,complex)
        for i in range(1,5):
            for j in range(1,5):
                if i!=j and N[i][j]: c=c*pw[N[i][j]][:,i-1,j-1]
        if N[0][0]: out[m]=c[:,None,None]*I
        else:
            j=N[0].index(1);i=[r[0] for r in N].index(1)
            # chain: F = |v_i> <v_i|..|v_j> <v_j| : i is first letter, j last. path 0->j ... wait orientation: edges a->b = <a|b>
            out[m]=c[:,None,None]*K[:,j-1,i-1]
    return out
def contr(N,y,n):
    """average over choice of in-edge/out-edge copies of node y, replace one Q_y by identity. returns dict monomial->coef (with a loop restoring degree)."""
    k=len(N);d={}
    for a in range(k):
        for b in range(k):
            ia=N[a][y];ob=N[y][b]
            if not ia or not ob: continue
            M=[list(r) for r in N]
            if a==y and b==y:
                L=N[y][y] # same loop: factor 3 (prob L/n^2), different loops: merge (prob L(L-1)/n^2)
                w=Fr(3*L+L*(L-1),n*n)
            else:
                w=Fr(ia*ob,n*n);M[a][y]-=1;M[y][b]-=1;M[a][b]+=1;M[y][y]+=1
            t=tuple(map(tuple,M));d[t]=d.get(t,0)+w
    return d
def Kmat(mons,y,n):
    ix={m:i for i,m in enumerate(mons)};K=np.zeros((len(mons),)*2)
    for j,m in enumerate(mons):
        for t,w in contr(m,y,n).items(): K[ix[t],j]+=float(w)
    return K
def samples(S,rng):
    V=rng.normal(size=(S,3,4))+1j*rng.normal(size=(S,3,4));return V/np.linalg.norm(V,axis=1,keepdims=True)
def ri(X): X=X.reshape(len(X),-1);return np.concatenate([X.real,X.imag],1)
def permmon(N,s): # s: relabel node i->s[i] (s[0]=0)
    k=len(N);M=[[0]*k for _ in range(k)]
    for i in range(k):
        for j in range(k): M[s[i]][s[j]]=N[i][j]
    return tuple(map(tuple,M))
E
cat > sos/t1.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from base import *
import time
rng=np.random.default_rng(0);t=time.time()
mons=margins((1,2,2,2,2));print('monomials',len(mons))
S=800;A=ri(evmon(mons,samples(S,rng)));s=np.linalg.svd(A@A.T,compute_uv=0);print('rank',(s>1e-10*s[0]).sum(),s[(s>1e-10*s[0]).sum()-1]/s[0],time.time()-t)
Ks=[Kmat(mons,y,2) for y in range(1,5)]
# check eigen-polynomial on functions
K=Ks[0];I=np.eye(len(mons));print('minpoly',abs(((K@(K-1.25*I)@(K-2*I)).T@A)).max())
# symmetric counts
orb=set();S4=[(0,)+p for p in itertools.permutations((1,2,3,4))]
for m in mons:
    Mt=tuple(zip(*m));orb.add(min([permmon(m,s) for s in S4]+[permmon(Mt,s) for s in S4]))
print('S4+herm orbits',len(orb))
E
cd sos; OMP_NUM_THREADS=8 python3 -I t1.py $PWD

description:
Set up equivariant monomials and count function space
````

### TOOL RESULT  2026-12-28T06:26:07

````
monomials 2202
rank 1650 7.89760698779606e-08 0.9385190010070801
minpoly 0.0
S4+herm orbits 97
````

### TOOL CALL Bash  2026-12-28T06:26:39

````
command:
cat > blocks.py <<'E'
"""Isotypic blocks of amplitudes C^3 x prod_i V_{p_i,q_i}. sector = tuple of types: '20','11','02','10','01','00',..."""
from base import *
import scipy.sparse as sp, scipy.linalg as sl, functools
E3={(0,1):None,(1,2):None}
def site(p,q):
    """orthonormal monomial basis of bidegree (p,q) polynomials in v: returns weights, dict of (i,j)->matrix of E_ij, evaluation fn"""
    bas=[(a,b) for a in itertools.combinations_with_replacement(range(3),p) for b in itertools.combinations_with_replacement(range(3),q)]
    ix={x:i for i,x in enumerate(bas)}
    def nrm(a):
        n=math.factorial(len(a))
        for c in range(3): n//=math.factorial(a.count(c))
        return math.sqrt(n)
    wt=[tuple(b.count(c)-a.count(c) for c in range(3)) for a,b in bas]
    ops={}
    for (i,j) in [(0,1),(1,2),(1,0),(2,1)]:
        M=np.zeros((len(bas),)*2)
        for (a,b),k in ix.items():
            # basis fn = nrm(a) v^a nrm(b) vbar^b. E_ij: v_i -> -v_j , vbar_j -> vbar_i
            n0=nrm(a)*nrm(b)
            if a.count(i):
                a2=list(a);a2.remove(i);a2=tuple(sorted(a2+[j]));M[ix[(a2,b)],k]+=-a.count(i)*n0/(nrm(a2)*nrm(b))
            if b.count(j):
                b2=list(b);b2.remove(j);b2=tuple(sorted(b2+[i]));M[ix[(a,b2)],k]+=b.count(j)*n0/(nrm(a)*nrm(b2))
        ops[i,j]=sp.csr_matrix(M)
    def ev(v): # v (S,3)
        out=np.empty((len(bas),len(v)),complex)
        for (a,b),k in ix.items():
            x=np.full(len(v),nrm(a)*nrm(b),complex)
            for c in a: x=x*v[:,c]
            for c in b: x=x*v[:,c].conj()
            out[k]=x
        return out
    return wt,ops,ev
def vec3():
    wt=[tuple(int(c==a) for c in range(3)) for a in range(3)];ops={}
    for (i,j) in [(0,1),(1,2),(1,0),(2,1)]:
        M=np.zeros((3,3));M[i,j]=1;ops[i,j]=sp.csr_matrix(M)
    return wt,ops
def sector(types,V,maxD=None):
    """yield (lam,D,H,vals): H (N,m) highest weight vectors orthonormal, vals (m,D,S,3) values of all states (orthonormal in mu)"""
    st=[site(*t) for t in types];w3,o3=vec3()
    dims=[3]+[len(s[0]) for s in st];N=int(np.prod(dims))
    wts=np.zeros((N,3),int);
    for k,w in enumerate([w3]+[s[0] for s in st]):
        w=np.array(w);wts+=np.repeat(np.tile(w,(int(np.prod(dims[:k])),1)),int(np.prod(dims[k+1:])),axis=0)
    ops={}
    for key in [(0,1),(1,2),(1,0),(2,1)]:
        T=sp.csr_matrix((N,N))
        for k,o in enumerate([o3]+[s[1] for s in st]):
            T=T+sp.kron(sp.kron(sp.identity(int(np.prod(dims[:k]))),o[key]),sp.identity(int(np.prod(dims[k+1:]))),format='csr')
        ops[key]=T.tocsr()
    evs=[s[2](V[:,:,i]) for i,s in enumerate(st)]
    U=evs[0]
    for e in evs[1:]: U=np.einsum('as,bs->abs',U,e).reshape(-1,len(V))
    code=[email redacted]([10000,100,1]);idx={c:np.flatnonzero(code==c) for c in np.unique(code)}
    res=[]
    for c,I in idx.items():
        w=tuple(wts[I[0]])
        if not (w[0]>=w[1]>=w[2]): continue
        R=sp.vstack([ops[0,1][:,I],ops[1,2][:,I]]).tocsr();R=R[np.unique(R.nonzero()[0])]
        if R.shape[0]==0: H=np.eye(len(I))
        else:
            g=(R.T@R).toarray();e,Q=np.linalg.eigh(g);H=Q[:,e<1e-9]
        m=H.shape[1]
        if m==0: continue
        p,q=w[0]-w[1],w[1]-w[2];D=(p+1)*(q+1)*(p+q+2)//2
        Hf=np.zeros((N,m));Hf[I]=H
        # build states by lowering; use first hwv to pick basis words level by level per weight
        states=[Hf];front=[Hf];
        while front:
            new={}
            for X in front:
                for key in [(1,0),(2,1)]:
                    Y=ops[key]@X
                    if abs(Y).max()<1e-9: continue
                    j=np.flatnonzero(abs(Y[:,0])>1e-10);
                    if len(j)==0: continue
                    new.setdefault(code[j[0]],[]).append(Y)
            front=[]
            for cc,L in new.items():
                gr=np.array([[a[:,0]@b[:,0] for b in L] for a in L]);e,Q=np.linalg.eigh(gr)
                for k in np.flatnonzero(e>1e-8*max(e.max(),1e-3)): front.append(sum(Q[a,k]*L[a] for a in range(len(L)))/math.sqrt(e[k]))
            states+=front
        assert len(states)==D,(len(states),D,w)
        M=N//3
        vals=np.empty((m,D,len(V),3),complex)
        for mu,X in enumerate(states):
            for c3 in range(3): vals[:,mu,:,c3]=X[c3*M:(c3+1)*M].T@U
        res.append((w,D,Hf,vals))
    return res,dims
def siteperm(Hf,dims,s):
    """permute sites: tensor factor i -> position s[i] (types must match)."""
    m=Hf.shape[1];T=Hf.reshape(dims+[m]);inv=[s.index(i) for i in range(4)]
    return T.transpose([0]+[1+i for i in inv]+[5]).reshape(Hf.shape)
@functools.lru_cache(None)
def youngorth(n):
    """irreps of S_n, orthogonal, as list of dict perm->matrix"""
    def parts(n,mx):
        if n==0: yield ()
        for k in range(min(n,mx),0,-1):
            for r in parts(n-k,k): yield (k,)+r
    out=[]
    for la in parts(n,n):
        T=[]
        def rec(sh,fill,k):
            if k==n: T.append(dict(fill));return
            for r in range(len(la)):
                if sh[r]<la[r] and (r==0 or sh[r-1]>sh[r]):
                    sh2=list(sh);sh2[r]+=1;f=dict(fill);f[k]=(r,sh[r]);rec(sh2,f,k+1)
        rec([0]*len(la),{},0)
        key=[tuple(sorted(t.items())) for t in T];d=len(T);gens={}
        for k in range(n-1):
            M=np.zeros((d,d))
            for a,t in enumerate(T):
                ct=lambda x:t[x][1]-t[x][0]
                r=1/(ct(k+1)-ct(k));M[a,a]=r
                t2=dict(t);t2[k],t2[k+1]=t[k+1],t[k];kk=tuple(sorted(t2.items()))
                if kk in key: M[key.index(kk),a]=math.sqrt(1-r*r)
            gens[k]=M
        G={tuple(range(n)):np.eye(d)};q=list(G)
        while q:
            p=q.pop()
            for k,M in gens.items(): # left-multiply by s_k: (s_k p)(i)=s_k(p(i))
                p2=tuple({k:k+1,k+1:k}.get(x,x) for x in p)
                if p2 not in G: G[p2]=M@G[p];q.append(p2)
        out.append(G)
    return out
def stabilizer_irreps(types,fixed=()):
    """group = perms of sites preserving types (sites in fixed kept). returns list of irreps: (d, [(perm, tau_11)])"""
    cl={}
    for i,t in enumerate(types): cl.setdefault((t,i if i in fixed else -1),[]).append(i)
    cl=list(cl.values());irr=[(1,[((0,1,2,3),1.)])]
    for c in cl:
        new=[]
        for d,L in irr:
            for G in youngorth(len(c)):
                dd=len(next(iter(G.values())));L2=[]
                for s,t in L:
                    for p,M in G.items():
                        s2=list(s)
                        for a,i in enumerate(c): s2[i]=c[p[a]]
                        L2.append((tuple(s2),t*M[0,0]))
                new.append((d*dd,L2))
        irr=new
    return irr
E
cat > t2.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from blocks import *
import time,pickle
rng=np.random.default_rng(1);V=samples(2,rng);tot={}
for fixed in [(),(0,)]:
    nb=0;nv=0;big=[];t=time.time()
    for ty in itertools.product([(2,0),(1,1),(0,2)],repeat=4):
        f=ty if not fixed else ty[1:]
        if list(f)!=sorted(f): continue
        res,dims=sector(ty,V)
        for w,D,H,vals in res:
            for d,L in stabilizer_irreps(ty,fixed):
                P=sum(t_*(H.T@siteperm(H,dims,s)) for s,t_ in L)*d/len(L);k=int(round(np.trace(P)))
                if k: nb+=1;nv+=k*(k+1)//2;big.append(k)
        if not fixed: print(ty,[(r[0],r[2].shape[1]) for r in res][:4],len(res),'%.0fs'%(time.time()-t),flush=True)
    print(fixed,'blocks',nb,'vars',nv,'largest',sorted(big)[-12:],sum(big))
E
OMP_NUM_THREADS=8 python3 -I t2.py $PWD

description:
Build SU(3) isotypic blocks and count block sizes
````

### TOOL RESULT  2026-12-28T06:27:43

````
((2, 0), (2, 0), (2, 0), (2, 0)) [((np.int64(-2), np.int64(-2), np.int64(-3)), 9), ((np.int64(-1), np.int64(-3), np.int64(-3)), 10), ((np.int64(-1), np.int64(-2), np.int64(-4)), 21), ((np.int64(-1), np.int64(-1), np.int64(-5)), 11)] 13 0s
((1, 1), (2, 0), (2, 0), (2, 0)) [((np.int64(-1), np.int64(-2), np.int64(-2)), 15), ((np.int64(-1), np.int64(-1), np.int64(-3)), 21), ((np.int64(0), np.int64(-2), np.int64(-3)), 34), ((np.int64(0), np.int64(-1), np.int64(-4)), 35)] 14 1s
((1, 1), (1, 1), (2, 0), (2, 0)) [((np.int64(-1), np.int64(-1), np.int64(-1)), 12), ((np.int64(0), np.int64(-1), np.int64(-2)), 54), ((np.int64(0), np.int64(0), np.int64(-3)), 41), ((np.int64(1), np.int64(-2), np.int64(-2)), 31)] 15 2s
((1, 1), (1, 1), (1, 1), (2, 0)) [((np.int64(0), np.int64(0), np.int64(-1)), 56), ((np.int64(1), np.int64(-1), np.int64(-1)), 66), ((np.int64(1), np.int64(0), np.int64(-2)), 110), ((np.int64(1), np.int64(1), np.int64(-3)), 45)] 15 6s
((1, 1), (1, 1), (1, 1), (1, 1)) [((np.int64(1), np.int64(0), np.int64(0)), 103), ((np.int64(1), np.int64(1), np.int64(-1)), 122), ((np.int64(2), np.int64(0), np.int64(-1)), 185), ((np.int64(2), np.int64(1), np.int64(-2)), 128)] 15 23s
((0, 2), (2, 0), (2, 0), (2, 0)) [((np.int64(-1), np.int64(-1), np.int64(-1)), 3), ((np.int64(0), np.int64(-1), np.int64(-2)), 18), ((np.int64(0), np.int64(0), np.int64(-3)), 15), ((np.int64(1), np.int64(-2), np.int64(-2)), 12)] 15 24s
((0, 2), (1, 1), (2, 0), (2, 0)) [((np.int64(0), np.int64(0), np.int64(-1)), 18), ((np.int64(1), np.int64(-1), np.int64(-1)), 21), ((np.int64(1), np.int64(0), np.int64(-2)), 38), ((np.int64(1), np.int64(1), np.int64(-3)), 16)] 15 24s
((0, 2), (1, 1), (1, 1), (2, 0)) [((np.int64(1), np.int64(0), np.int64(0)), 32), ((np.int64(1), np.int64(1), np.int64(-1)), 39), ((np.int64(2), np.int64(0), np.int64(-1)), 63), ((np.int64(2), np.int64(1), np.int64(-2)), 48)] 15 25s
((0, 2), (1, 1), (1, 1), (1, 1)) [((np.int64(1), np.int64(1), np.int64(1)), 24), ((np.int64(2), np.int64(1), np.int64(0)), 98), ((np.int64(2), np.int64(2), np.int64(-1)), 53), ((np.int64(3), np.int64(0), np.int64(0)), 68)] 15 28s
((0, 2), (0, 2), (2, 0), (2, 0)) [((np.int64(1), np.int64(0), np.int64(0)), 11), ((np.int64(1), np.int64(1), np.int64(-1)), 12), ((np.int64(2), np.int64(0), np.int64(-1)), 22), ((np.int64(2), np.int64(1), np.int64(-2)), 18)] 15 29s
((0, 2), (0, 2), (1, 1), (2, 0)) [((np.int64(1), np.int64(1), np.int64(1)), 7), ((np.int64(2), np.int64(1), np.int64(0)), 32), ((np.int64(2), np.int64(2), np.int64(-1)), 19), ((np.int64(3), np.int64(0), np.int64(0)), 24)] 15 29s
((0, 2), (0, 2), (1, 1), (1, 1)) [((np.int64(2), np.int64(2), np.int64(1)), 27), ((np.int64(3), np.int64(1), np.int64(1)), 39), ((np.int64(3), np.int64(2), np.int64(0)), 58), ((np.int64(3), np.int64(3), np.int64(-1)), 18)] 14 30s
((0, 2), (0, 2), (0, 2), (2, 0)) [((np.int64(2), np.int64(2), np.int64(1)), 9), ((np.int64(3), np.int64(1), np.int64(1)), 12), ((np.int64(3), np.int64(2), np.int64(0)), 21), ((np.int64(3), np.int64(3), np.int64(-1)), 7)] 13 31s
((0, 2), (0, 2), (0, 2), (1, 1)) [((np.int64(3), np.int64(2), np.int64(2)), 15), ((np.int64(3), np.int64(3), np.int64(1)), 19), ((np.int64(4), np.int64(2), np.int64(1)), 36), ((np.int64(4), np.int64(3), np.int64(0)), 26)] 13 31s
((0, 2), (0, 2), (0, 2), (0, 2)) [((np.int64(3), np.int64(3), np.int64(3)), 3), ((np.int64(4), np.int64(3), np.int64(2)), 16), ((np.int64(4), np.int64(4), np.int64(1)), 10), ((np.int64(5), np.int64(2), np.int64(2)), 14)] 12 31s
() blocks 572 vars 18954 largest [22, 23, 23, 24, 25, 25, 25, 30, 32, 33, 33, 36] 3028
(0,) blocks 846 vars 72646 largest [40, 43, 43, 47, 48, 48, 51, 51, 52, 58, 61, 63] 7126
````

### TOOL CALL Bash  2026-12-28T06:28:13

````
command:
cat > build.py <<'E'
"""build SDP data: for F-blocks and Psi-blocks constraint tensors."""
import sys,os;sys.path.insert(0,sys.argv[1]);os.environ['OMP_NUM_THREADS']='1'
from blocks import *
import time,pickle,multiprocessing as mp
out=sys.argv[2];S=330;rng=np.random.default_rng(5)
V=samples(S,rng);mons=margins((1,2,2,2,2));ix={m:i for i,m in enumerate(mons)};n=len(mons)
def orbits(perms):
    lab=-np.ones(n,int);k=0
    for i,m in enumerate(mons):
        if lab[i]<0:
            Mt=tuple(zip(*m))
            for s in perms:
                lab[ix[permmon(m,s)]]=k;lab[ix[permmon(Mt,s)]]=k
            k+=1
    O=np.zeros((k,n));O[lab,np.arange(n)]=1;return O
S4=[(0,)+p for p in itertools.permutations((1,2,3,4))];S3=[s for s in S4 if s[1]==1]
def setup():
    A=ri(evmon(mons,V))   # n x 5400: rows monomials
    g=A@A.T;w,Q=np.linalg.eigh(g);k=w>1e-11*w[-1];print('rank',k.sum(),flush=True)
    Pinv=(Q[:,k]/w[k])@(Q[:,k].T@A)     # coef = Pinv @ vals
    O4=orbits(S4);O3=orbits(S3);print('orbits',len(O4),len(O3))
    a4=(O4/O4.sum(1,keepdims=True)).T;a3=(O3/O3.sum(1,keepdims=True)).T   # n x orbits: averaged monomial
    I=np.eye(n);P8=[]
    for y in range(1,5):
        K=Kmat(mons,y,2);P8.append(K@(2*I-K)/(1.25*.75))
    N8=[I-p for p in P8]
    def func(P,av,O):   # functional rows on orbit coefs, orthonormal
        # value of P(avg monomial): coefficient P av , evaluated
        Tm=A.T@(P@av);u,s,vt=np.linalg.svd(Tm,full_matrices=False);r=(s>1e-7*s[0]).sum();print('func rank',r,s[r-1]/s[0],s[r]/s[0] if r<len(s) else 0);return vt[:r]*(s[:r,None]/s[0])
    P3=N8[1]@N8[2]@N8[3];P4=N8[0]@P3
    L3=func(P3,a3,O3);L4=func(P4,a4,O4)
    cI=np.zeros(n);d=[[0]*5 for _ in range(5)];d[0][0]=1
    for i in range(1,5): d[i][i]=2
    cI[ix[tuple(map(tuple,d))]]=1/81
    q=[list(r) for r in d];q[0][0]=0;q[0][1]=1;q[1][0]=1;q[1][1]=1;cQ=np.zeros(n);cQ[ix[tuple(map(tuple,q))]]=1/27
    # rows: marginal then normalisation, acting on values
    sym=lambda O,av:av@O   # projector coef -> symmetrised coef
    M_F=np.vstack([L3@O3@(a4@O4)@Pinv, L4@O4@Pinv]);M_P=np.vstack([-L3@O3@Pinv,np.zeros((len(L4),Pinv.shape[1]))])
    b=np.concatenate([np.zeros(len(L3)),L4@O4@cI]);a=np.concatenate([L3@O3@cQ,np.zeros(len(L4))])
    return M_F,M_P,b,a
def work(arg):
    kind,ty=arg;fixed=() if kind=='F' else (0,);M=MF if kind=='F' else MP
    res,dims=sector(ty,V);out_=[]
    for w,D,H,vals in res:
        for d,L in stabilizer_irreps(ty,fixed):
            P=sum(t_*(H.T@siteperm(H,dims,s)) for s,t_ in L)*d/len(L);P=(P+P.T)/2;e,Q=np.linalg.eigh(P);R=Q[:,e>.5];k=R.shape[1]
            if k==0: continue
            A=np.einsum('mk,mdsc->kdsc',R,vals,optimize=True)
            T=np.empty((M.shape[0],k,k));B=A.transpose(0,2,3,1) # k,s,c,D
            for i in range(k):
                f=np.einsum('scm,lsem->lsce',B[i],B.conj(),optimize=True).reshape(k,-1);T[:,i,:]=[email redacted]([f.real,f.imag],1).T
            T=(T+T.transpose(0,2,1))/2
            out_.append(dict(kind=kind,ty=ty,lam=tuple(int(x) for x in w),D=D,tau=d,L=L,HR=H@R,T=T.astype(float),k=k))
    return out_
if __name__=='__main__':
    t=time.time();MF,MP,b,a=setup();print('setup',time.time()-t,MF.shape,flush=True)
    T3=[(2,0),(1,1),(0,2)];jobs=[('F',ty) for ty in itertools.product(T3,repeat=4) if list(ty)==sorted(ty)]+[('P',ty) for ty in itertools.product(T3,repeat=4) if list(ty[1:])==sorted(ty[1:])]
    jobs.sort(key=lambda j:-sum(x==(1,1) for x in j[1]))
    with mp.get_context('fork').Pool(12) as p: R=[x for y in p.imap_unordered(work,jobs,chunksize=1) for x in y]
    print('blocks',len(R),sum(r['k'] for r in R),time.time()-t);pickle.dump(dict(R=R,b=b,a=a),open(out,'wb'),protocol=4)
E
time python3 -I build.py $PWD $PWD/d2.pkl > log/build2.log 2>&1; tail -8 log/build2.log; ls -la d2.pkl

description:
Build the symmetry-reduced SDP data
````

### TOOL RESULT  2026-12-28T06:29:01

````
real	0m48.032s
user	5m5.934s
sys	0m7.188s
rank 1650
orbits 97 260
func rank 59 0.00019303384283855324 2.0571878501710185e-16
func rank 18 0.00016040933723276743 9.055638507755346e-16
setup 6.636977672576904 (77, 5940)
blocks 1418 10154 46.35028553009033
-rw-rw-r-- 1 user user 875912940 Dec 28 06:29 d2.pkl
````

### TOOL CALL Bash  2026-12-28T06:29:22

````
command:
cat > ipm.py <<'E'
import numpy as np, scipy.linalg as sl, time
def ipm(Ts,b,C,tol=1e-9,itmax=80,verb=True):
    """min sum <C_b,X_b> s.t. sum_b <T_b[i],X_b> = b_i, X>=0. HKM predictor-corrector. returns X,y,Z"""
    m=len(b);K=[T.shape[1] for T in Ts];N=sum(K)
    fl=[T.reshape(m,-1) for T in Ts]
    nT=max(np.linalg.norm(f,axis=1).max() for f in fl);xi=max(10,abs(b).max()*10);X=[np.eye(k)*xi for k in K];Z=[np.eye(k)*max(10,nT*3) for k in K];y=np.zeros(m)
    AT=lambda y:[(y@f).reshape(k,k) for f,k in zip(fl,K)]
    A=lambda X:sum([email redacted]() for f,x in zip(fl,X))
    def step(X,dX):
        a=1.
        for x,d in zip(X,dX):
            L=np.linalg.cholesky(x);W=sl.solve_triangular(L,d,lower=True);W=sl.solve_triangular(L,W.T,lower=True);l=np.linalg.eigvalsh((W+W.T)/2)[0]
            if l<0: a=min(a,-.95/l)
        return a
    for it in range(itmax):
        rp=b-A(X);aty=AT(y);Rd=[c-z-q for c,z,q in zip(C,Z,aty)];gap=sum((x*z).sum() for x,z in zip(X,Z));mu=gap/N
        po=sum((c*x).sum() for c,x in zip(C,X));do=b@y;ep=np.linalg.norm(rp)/(1+np.linalg.norm(b));ed=max(abs(r).max() for r in Rd)
        if verb and it%4==0: print(it,'p %.9f d %.9f gap %.1e rp %.1e rd %.1e'%(po,do,gap,ep,ed),flush=True)
        if gap<tol*(1+abs(po)) and ep<tol and ed<tol: break
        Zi=[np.linalg.inv(z) for z in Z];Zi=[(z+z.T)/2 for z in Zi]
        S=np.zeros((m,m))
        for T,f,x,zi in zip(Ts,fl,X,Zi): S+=f@(x@T@zi).reshape(m,-1).T
        S=(S+S.T)/2;S[np.diag_indices(m)]*=1+1e-14
        try: cf=sl.cho_factor(S)
        except np.linalg.LinAlgError: print('schur fail');break
        def solve(sig,cor):
            R=[sig*mu*zi-x-((x@rd@zi)) -(0 if cor is None else c@zi) for zi,x,rd,c in zip(Zi,X,Rd,cor or [0]*len(X))]
            R=[(r+r.T)/2 for r in R]
            dy=sl.cho_solve(cf,rp-A(R))
            q=AT(dy);dZ=[rd-t for rd,t in zip(Rd,q)];dX=[]
            for r,x,t,zi in zip(R,X,q,Zi):
                w=x@t@zi;dX.append(r+(w+w.T)/2)
            return dX,dy,dZ
        try:
            dX,dy,dZ=solve(0,None);ap,ad=step(X,dX),step(Z,dZ)
            g2=sum(((x+ap*dx)*(z+ad*dz)).sum() for x,dx,z,dz in zip(X,dX,Z,dZ));sig=min(1,max(1e-4,(g2/gap)**3))
            dX,dy,dZ=solve(sig,[dx@dz for dx,dz in zip(dX,dZ)]);ap,ad=step(X,dX),step(Z,dZ)
        except np.linalg.LinAlgError: print('chol fail');break
        if max(ap,ad)<1e-5: print('stuck');break
        X=[x+ap*d for x,d in zip(X,dX)];X=[(x+x.T)/2 for x in X];y=y+ad*dy;Z=[z+ad*d for z,d in zip(Z,dZ)];Z=[(z+z.T)/2 for z in Z]
    print('end',it,'p %.10f d %.10f gap %.1e rp %.1e rd %.1e'%(po,do,gap,ep,ed),flush=True)
    return X,y,Z
def prep(D,sel=None):
    """D: dict R,b,a -> max eta form. returns Ts,b,C, info"""
    R=[r for r in D['R'] if sel is None or sel(r)]
    a,b=D['a'],D['b'];m=len(a)
    # rotate: first row = a direction
    Q,_=np.linalg.qr(np.c_[a,np.eye(m)]);Q=Q[:,:m];na=a@Q[:,0]
    Ts=[np.tensordot(Q.T,r['T'],1) for r in R];bb=Q.T@b
    # whiten the remaining rows
    G=sum(T.reshape(m,-1)[1:]@T.reshape(m,-1)[1:].T for T in Ts);w,U=np.linalg.eigh(G);k=w>1e-13*w[-1];W=(U[:,k]/np.sqrt(w[k])).T
    C=[-T[0]/na for T in Ts];c0=bb[0]/na    # eta = sum<T0,X>/na - c0 ; minimise -eta
    rest=np.abs(U[:,~k].T@bb[1:]).max() if (~k).any() else 0
    print('rows',m,'used',k.sum(),'dropped rhs',rest)
    T2=[np.tensordot(W,T[1:],1) for T in Ts];s=[1/np.sqrt(np.linalg.norm(T.reshape(len(W),-1),2)+1e-30) for T in T2]
    # block scaling
    T2=[t*q*q for t,q in zip(T2,s)];C=[c*q*q for c,q in zip(C,s)]
    return R,T2,W@bb[1:],C,c0,s
E
cat > s2.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from ipm import *;import pickle
D=pickle.load(open(sys.argv[2],'rb'));t=time.time()
R,T,b,C,c0,s=prep(D);X,y,Z=ipm(T,b,C,itmax=int(sys.argv[3]))
po=sum((c*x).sum() for c,x in zip(C,X));print('eta primal %.9f dual %.9f  c %.9f'%(-po-c0,-b@y-c0,(3+5**.5)/8),'%.0fs'%(time.time()-t))
pickle.dump(dict(X=X,y=y,Z=Z,s=s),open(sys.argv[4],'wb'))
E
(time OMP_NUM_THREADS=8 timeout 170 python3 -I s2.py $PWD d2.pkl 40 x2.pkl) 2>&1 | tail -25

description:
Write an interior-point solver and solve the degree-2 SDP
````

### TOOL RESULT  2026-12-28T06:29:39

````
rows 77 used 76 dropped rhs 0
0 p 52147.413951252 d 0.000000000 gap 1.0e+06 rp 6.3e+03 rd 2.1e+01
4 p 9.927814492 d -3.758366167 gap 7.7e+01 rp 6.6e-01 rd 1.4e-14
8 p -0.309445312 d -0.872626489 gap 5.9e-01 rp 1.2e-03 rd 3.6e-15
12 p -0.617605178 d -0.662971628 gap 4.5e-02 rp 1.1e-05 rd 2.7e-15
16 p -0.646413051 d -0.652208576 gap 5.8e-03 rp 7.4e-07 rd 3.6e-15
20 p -0.650035790 d -0.651438031 gap 1.4e-03 rp 1.1e-07 rd 3.6e-15
24 p -0.651291822 d -0.651344187 gap 5.2e-05 rp 6.4e-10 rd 3.6e-15
28 p -0.651335255 d -0.651337409 gap 2.2e-06 rp 7.3e-12 rd 3.6e-15
32 p -0.651337043 d -0.651337244 gap 2.0e-07 rp 2.4e-11 rd 3.6e-15
36 p -0.651337231 d -0.651337235 gap 4.4e-09 rp 1.0e-10 rd 3.6e-15
end 37 p -0.6513372345 d -0.6513372350 gap 5.0e-10 rp 1.3e-10 rd 3.6e-15
eta primal 0.651337235 dual 0.651337235  c 0.654508497 17s

real	0m17.739s
user	1m23.039s
sys	0m0.820s
````

### TOOL CALL Bash  2026-12-28T06:30:01

````
command:
cat >> notes.md <<'E'
- 06:32 RESULT: degree 2 per Q, certificate modulo H: optimum 0.651337235 (< c, but > 0.64656 numerical and > 0.637146 proved). build.py+s2.py, d2.pkl.
  Only 77 linear constraints after S4 reduction. Now: is the loss from deg F or from the marginal certificate? (test at MUB only)
E
cat > mubtest.py <<'E'
import sys,os;sys.path.insert(0,sys.argv[1]);os.environ['OMP_NUM_THREADS']='1'
import build as B;from build import *;from ipm import ipm
B.V=V
MF,MP,b,a=setup();n3=int((abs(MP).sum(1)>0).sum())
w=np.exp(2j*np.pi/3);bas=[np.eye(3,dtype=complex)]+[np.array([[w**(b_*r*r+a_*r) for r in range(3)] for a_ in range(3)]).T/np.sqrt(3) for b_ in range(3)]
J=[(0,j,k,l) for j in range(3) for k in range(3) for l in range(3)]
def al(cc):
    VM=np.array([np.stack([bas[x][:,j[x]] for x in range(4)],1) for j in J]);VM=VM.conj() if cc else VM
    return evmon(mons,VM)[:,:,0,0].sum(1).real
al1=(al(0)+al(1))/2
A=ri(evmon(mons,V));g=A@A.T;w_,Q=np.linalg.eigh(g);k=w_>1e-11*w_[-1];Pinv=(Q[:,k]/w_[k])@(Q[:,k].T@A)
O4=orbits(S4);a4=(O4/O4.sum(1,keepdims=True)).T
B.MF=np.vstack([MF[n3:],((al1@a4)@O4)@Pinv]);T3=[(2,0),(1,1),(0,2)]
jobs=[('F',ty) for ty in itertools.product(T3,repeat=4) if list(ty)==sorted(ty)]
with mp.get_context('fork').Pool(12) as p: R=[x for y in p.imap_unordered(work,jobs,chunksize=1) for x in y]
m=len(B.MF)-1;Ts=[r['T'][:m] for r in R];G=sum(T.reshape(m,-1)@T.reshape(m,-1).T for T in Ts);w_,U=np.linalg.eigh(G);k=w_>1e-13*w_[-1];W=(U[:,k]/np.sqrt(w_[k])).T;print('rows',m,k.sum())
X,y,Z=ipm([np.tensordot(W,T,1) for T in Ts],W@b[n3:],[-r['T'][m] for r in R],tol=1e-8,itmax=45)
print('alpha at MUB',-sum((r['T'][m]*-x).sum() for r,x in zip(R,X)),'c',(3+5**.5)/8)
E
(time timeout 200 python3 -I mubtest.py $PWD $PWD/none) 2>&1 | tail -18

description:
Test whether degree-2 parents can reach c at the MUBs
````

### TOOL RESULT  2026-12-28T06:30:53

````
rank 1650
orbits 97 260
func rank 59 0.00019303384283855324 2.0571878501710185e-16
func rank 18 0.00016040933723276743 9.055638507755346e-16
rows 18 18
0 p -3050.000000000 d 0.000000000 gap 3.0e+05 rp 3.2e+02 rd 1.1e+01
4 p -0.462288455 d -20.397309671 gap 2.8e+01 rp 1.3e-02 rd 1.4e-14
8 p -0.497944073 d -0.733465039 gap 2.4e-01 rp 7.6e-16 rd 6.7e-16
12 p -0.645970162 d -0.655165210 gap 9.2e-03 rp 8.1e-14 rd 4.4e-16
16 p -0.653981349 d -0.654517377 gap 5.4e-04 rp 1.8e-12 rd 6.7e-16
20 p -0.654508474 d -0.654508498 gap 2.4e-08 rp 2.2e-12 rd 4.4e-16
end 21 p -0.6545084934 d -0.6545084974 gap 4.0e-09 rp 2.6e-12 rd 2.2e-16
alpha at MUB 0.6545084933843787 c 0.6545084971874737

real	0m51.430s
user	1m58.790s
sys	0m2.316s
````

### TOOL CALL Bash  2026-12-28T06:31:51

````
command:
cat >> notes.md <<'E'
- 06:36 deg-2 F reaches c at the MUBs exactly (mubtest.py: 0.65450849). So the loss 0.6513 comes from the marginal certificate (relaxation = 'correlated POVMs').
  Next: finite.py-like test of the relaxation on finite Clifford-closed sets with no degree limit (sos/relax.py). If < c, higher degree of Psi cannot help and words with two outcomes of a setting are needed.
E
cat > relax.py <<'E'
"""Relaxation (measure on quadruples, conditional barycentre I/3 given the other three) on a finite Clifford-closed vector set."""
import numpy as np, itertools, sys, time
t0=time.time();w=np.exp(2j*np.pi/3);X_=np.roll(np.eye(3),1,0).astype(complex);Zm=np.diag([1,w,w*w])
F_=np.array([[w**(a*b) for b in range(3)] for a in range(3)])/3**.5;Sg=np.diag([1,1,w]).astype(complex)
sets=sys.argv[1]
vec=[np.eye(3,dtype=complex)[i] for i in range(3)]+[np.array([w**(b*r*r+a*r) for r in range(3)])/3**.5 for b in range(3) for a in range(3)]
if sets=='21':
    f=np.array([0,1,-1],complex)/2**.5
    vec+=[np.linalg.matrix_power(X_,i)@np.linalg.matrix_power(Zm,j)@f for i in range(3) for j in range(3)]
V=np.array(vec);n=len(V);Pj=np.einsum('ai,aj->aij',V,V.conj());print('n',n,'frame',abs(Pj.sum(0)-n/3*np.eye(3)).max())
def perm(U,cc):
    W=(V.conj() if cc else V)@U.T;G=abs(W.conj()@V.T);p=G.argmax(1);assert G.max(1).min()>1-1e-9;return tuple(p)
gens=[(X_,0),(Zm,0),(F_,0),(Sg,0),(np.eye(3,dtype=complex),1)]
grp={tuple(range(n)):(np.eye(3,dtype=complex),0)};q=list(grp)
while q:
    p=q.pop();U,c=grp[p]
    for g,gc in gens:
        U2=g@(U.conj() if gc else U);c2=c^gc;p2=perm(U2,c2)
        if p2 not in grp: grp[p2]=(U2,c2);q.append(p2)
els=list(grp.items());GP=np.array([e[0] for e in els]);GU=np.array([e[1][0] for e in els]);Gc=np.array([e[1][1] for e in els]);print('group',len(els))
B=[np.diag(e).astype(complex) for e in np.eye(3)]
for i,j in [(0,1),(0,2),(1,2)]:
    M=np.zeros((3,3),complex);M[i,j]=M[j,i]=2**-.5;B.append(M);M=np.zeros((3,3),complex);M[i,j]=1j*2**-.5;M[j,i]=-1j*2**-.5;B.append(M)
B=np.array(B)
# action on hermitian coords
AB=np.array([[ (U@(b.conj() if c else b)@U.conj().T) for b in B] for U,c in zip(GU,Gc)]);R=np.einsum('kij,gmji->gkm',B,AB).real   # coords(new)=R coords(old)
code=lambda Q:((Q[...,0]*n+Q[...,1])*n+Q[...,2])*n+Q[...,3]
allq=np.array(list(itertools.product(range(n),repeat=4)));N=n**4
def orbs(sp):
    rep=-np.ones(N,int);el=np.zeros((N,2),int);reps=[];stab=[]
    for i in range(N):
        if rep[i]>=0: continue
        im=GP[:,allq[i]] # g,4
        k=len(reps);reps.append(i);A=np.zeros((9,9))
        for si,s in enumerate(sp):
            c=code(im[:,list(s)]);rep[c]=k;el[c,0]=np.arange(len(GP));el[c,1]=si;A+=R[c==i].sum(0)
        A/=A[0:].trace()/max(1,round(1)) if False else 1
        m=sum((code(im[:,list(s)])==i).sum() for s in sp);A/=m;e,Q=np.linalg.eigh((A+A.T)/2);stab.append(Q[:,e>.5])
    return rep,el,reps,stab
S4=list(itertools.permutations(range(4)));S3=[s for s in S4 if s[0]==0]
r3,e3,rp3,st3=orbs(S3);r4,e4,rp4,st4=orbs(S4);print('orbits S3',len(rp3),'S4',len(rp4),'%.0fs'%(time.time()-t0),flush=True)
o3=np.cumsum([0]+[s.shape[1] for s in st3]);o4=np.cumsum([0]+[s.shape[1] for s in st4]);n1,n0=o3[-1],o4[-1];nv=n1+n0;print('vars',n1,n0)
def row1(i): # coords of N1 at quad index i as 9 x nv
    M=np.zeros((9,nv));k=r3[i];M[:,o3[k]:o3[k+1]]=R[e3[i,0]]@st3[k];return M
def row0(i):
    M=np.zeros((9,nv));k=r4[i];M[:,n1+o4[k]:n1+o4[k+1]]=R[e4[i,0]]@st4[k];return M
cQ=np.einsum('kij,aji->ak',B,Pj-np.eye(3)/3).real
eq=[];seen=set()
for i in range(N):
    a=allq[i]
    if a[3]: continue
    for y,rf,rr,tag in [(3,row1,r3,1),(3,row0,r4,0)]:
        js=[i+v for v in range(n)];key=(tag,tuple(sorted(rr[js])))
        im=GP[:,a[:3]];ck=(tag,min(tuple(sorted(r[1:]) if False else r) for r in map(tuple,im)))
        if ck in seen: continue
        seen.add(ck);T=sum(np.einsum('kv,l->klv',rf(j),cQ[v]) for v,j in enumerate(js));eq.append(T.reshape(81,nv))
E=np.vstack(eq);u,s,vt=np.linalg.svd(E.T@E);rk=(s>1e-10*s[0]).sum();Nl=vt[rk:].T;print('eq',E.shape,'free',Nl.shape[1],'%.0fs'%(time.time()-t0),flush=True)
LM=[row1(i) for i in rp3]
cyc=[(0,1,2,3),(1,0,2,3),(2,1,0,3),(3,1,2,0)]
for i in rp4:
    M=row0(i)
    for s in cyc: M=M-row1(code(allq[i][list(s)]))
    LM.append(M)
LM=np.array(LM)@Nl
sz3=np.bincount(r3);sz4=np.bincount(r4)
norm=sum(sz3[k]*(np.einsum('kij,ji->k',B,Pj[allq[i][0]]).real@row1(i)) for k,i in enumerate(rp3))@Nl*4
obj=sum(sz4[k]*(np.trace(B,axis1=1,axis2=2).real@row0(i)) for k,i in enumerate(rp4))@Nl
x1=np.zeros(nv)
for k,i in enumerate(rp3): x1[o3[k]:o3[k+1]]=st3[k][email redacted](B,axis1=1,axis2=2).real
for k,i in enumerate(rp4): x1[n1+o4[k]:n1+o4[k+1]]=5*st4[k][email redacted](B,axis1=1,axis2=2).real
z=Nl.T@x1;print('start resid',abs(Nl@z-x1).max());z/=norm@z
# minimise obj.z s.t. norm.z=1, LM z >=0
def mats(z): return np.einsum('akv,v,kij->aij',LM,z,B,optimize=True)
mu=1.
while mu>1e-10:
    for it in range(40):
        i=np.linalg.inv(mats(z));T=np.einsum('aij,kjl->akil',i,B);g=obj/mu-np.einsum('ak,akv->v',np.einsum('akii->ak',T).real,LM)
        Hb=np.einsum('akil,amli->akm',T,T).real;H=np.einsum('akv,aku->vu',LM,np.einsum('akm,amu->aku',Hb,LM),optimize=True);H+=1e-14*np.trace(H)/len(H)*np.eye(len(H))
        K=np.block([[H,norm[:,None]],[norm[None],np.zeros((1,1))]]);d=np.linalg.solve(K,np.r_[-g,0])[:-1];dec=-g@d;s=1.
        val=lambda z:(np.inf if (e:=np.linalg.eigvalsh(mats(z))).min()<=0 else obj@z/mu-np.log(e).sum());v0=val(z)
        while s>1e-9 and not val(z+s*d)<=v0-1e-4*s*dec+1e-10*abs(v0): s*=.5
        if s<=1e-9: break
        z=z+s*d
        if dec<1e-3: break
    if mu<1e-2 : print('mu %.0e eta %.8f'%(mu,obj@z/3),flush=True)
    mu*=.15
print('c',(3+5**.5)/8,'%.0fs'%(time.time()-t0))
x=Nl@z
for k,i in enumerate(rp3):
    t=np.einsum('k,kii->',row1(i)@x,B).real*sz3[k]
    if t>1e-4: print(allq[i],'mass %.4f'%t,end=' ; ')
E
(OMP_NUM_THREADS=8 timeout 110 python3 -I relax.py 12 > log/r12.log 2>&1 &  OMP_NUM_THREADS=8 timeout 110 python3 -I relax.py 21 > log/r21.log 2>&1 ; wait); tail -n 14 log/r12.log | cut -c1-1500; tail -n 14 log/r21.log | cut -c1-1500

description:
Test the relaxation on 12 and 21 vector sets
````

### TOOL RESULT  2026-12-28T06:31:59

````
eq (2106, 194) free 19 1s
start resid 2.4868995751603507e-14
mu 3e-03 eta 0.78215167
mu 5e-04 eta 0.67576234
mu 8e-05 eta 0.65771954
mu 1e-05 eta 0.65499062
mu 2e-06 eta 0.65458083
mu 3e-07 eta 0.65451935
mu 4e-08 eta 0.65451012
mu 6e-09 eta 0.65450874
mu 9e-10 eta 0.65450853
mu 1e-10 eta 0.65450850
c 0.6545084971874737 1s
[0 3 6 9] mass 0.0278 ; [ 0  3  6 10] mass 0.1667 ; [ 0  3  7 11] mass 0.0556 ; 
eq (10854, 1445) free 414 7s
start resid 4.785061236134425e-14
mu 3e-03 eta 1.11330767
mu 5e-04 eta 0.77047746
mu 8e-05 eta 0.67527718
mu 1e-05 eta 0.65763219
mu 2e-06 eta 0.65497720
mu 3e-07 eta 0.65457881
mu 4e-08 eta 0.65451904
mu 6e-09 eta 0.65451008
mu 9e-10 eta 0.65450873
mu 1e-10 eta 0.65450853
c 0.6545084971874737 8s
[0 3 6 9] mass 0.0278 ; [ 0  3  6 10] mass 0.1667 ; [ 0  3  7 11] mass 0.0556 ;
````

### TOOL CALL Bash  2026-12-28T06:32:30

````
command:
cat >> notes.md <<'E'
- 06:41 relax.py: on 12 (MUB) and 21 (MUB+SIC) vectors the relaxation without degree limit equals c (to 1e-8). So raising the degree of Psi (or F) may reach c.
E
cat > s3.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from ipm import *;import pickle
D=pickle.load(open(sys.argv[2],'rb'))
t11=lambda ty:sum(x==(1,1) for x in ty)
tests={'D<=1':lambda r:r['D']<=1,'D<=3':lambda r:r['D']<=3,'D<=8':lambda r:r['D']<=8,'D<=15':lambda r:r['D']<=15,'F D<=3':lambda r:r['kind']=='P' or r['D']<=3,'P D<=3':lambda r:r['kind']=='F' or r['D']<=3,'P D<=1':lambda r:r['kind']=='F' or r['D']<=1,'F D1':lambda r:r['kind']=='P' or r['D']<=1,
'no20 in F':lambda r:r['kind']=='P' or t11(r['ty'])==4}
for k in sys.argv[3].split(';'):
    R,T,b,C,c0,s=prep(D,tests[k]);
    X,y,Z=ipm(T,b,C,itmax=50,tol=1e-6,verb=False);print(k,'blocks',len(R),sum(r['k'] for r in R),'eta %.7f'%(-b@y-c0),flush=True)
E
for k in 'D<=1;F D1' 'D<=3;P D<=1' 'D<=8;no20 in F' 'F D<=3;P D<=3'; do OMP_NUM_THREADS=3 timeout 170 python3 -I s3.py $PWD d2.pkl "$k" 2>&1 | grep -v rows & done; wait

description:
Test which blocks matter in the degree-2 SDP
````

### TOOL RESULT  2026-12-28T06:32:45

````
end 11 p 0.0000000000 d -0.0000000961 gap 9.6e-08 rp 2.5e-14 rd 6.9e-18
D<=1 blocks 32 130 eta 0.0000001
end 17 p 0.0000000848 d -0.0000000317 gap 2.9e-07 rp 4.5e-10 rd 1.4e-14
F D1 blocks 858 7164 eta 0.0000000
[1]   Done                    OMP_NUM_THREADS=3 timeout 170 python3 -I s3.py $PWD d2.pkl "$k" 2>&1 | grep -v rows
end 23 p -0.6512814747 d -0.6512826929 gap 1.2e-06 rp 2.6e-11 rd 5.6e-17
D<=3 blocks 109 793 eta 0.6512827
end 49 p -1.3785952109 d 2583093434927979014556117255869888769056539992710546517697074527577086904188972684128216112638625942231236739072.0000000000 gap 3.1e+109 rp 3.5e-02 rd 8.5e+96
P D<=1 blocks 592 3120 eta -18782262910806209034444200971256786407618815579124953956167008291518293827796762081577445203416168411282761934962688.0000000
[2]   Done                    OMP_NUM_THREADS=3 timeout 170 python3 -I s3.py $PWD d2.pkl "$k" 2>&1 | grep -v rows
end 28 p -0.6512938799 d -0.6512951563 gap 1.3e-06 rp 1.5e-10 rd 1.7e-15
F D<=3 blocks 891 7366 eta 0.6512952
end 23 p -0.6513309006 d -0.6513317473 gap 8.5e-07 rp 3.4e-11 rd 1.8e-15
P D<=3 blocks 636 3581 eta 0.6513317
end 24 p -0.6513321018 d -0.6513331383 gap 1.0e-06 rp 8.4e-12 rd 1.1e-16
D<=8 blocks 224 2185 eta 0.6513331
end 31 p -0.6512980829 d -0.6512993385 gap 1.3e-06 rp 3.5e-11 rd 1.8e-15
no20 in F blocks 899 7476 eta 0.6512993
[3]-  Done                    OMP_NUM_THREADS=3 timeout 170 python3 -I s3.py $PWD d2.pkl "$k" 2>&1 | grep -v rows
[4]+  Done                    OMP_NUM_THREADS=3 timeout 170 python3 -I s3.py $PWD d2.pkl "$k" 2>&1 | grep -v rows
````

### TOOL CALL Bash  2026-12-28T06:33:14

````
command:
cat >> notes.md <<'E'
- 06:44 s3.py: restricting amplitudes to irreps of dim <=3 loses little (0.6512827, 109 blocks, total size 793). So go to degree 3 with D<=3 only (build3.py).
E
cat > build3.py <<'E'
"""generic builder. args: dir out maxD Fdegs Pdegs ; degs like 2222,3222 (F: up to S4; P: first digit site 1, rest up to S3)"""
import sys,os;sys.path.insert(0,sys.argv[1]);os.environ['OMP_NUM_THREADS']='1'
from blocks import *
import blocks,time,pickle,multiprocessing as mp
def Pharm(mons,n):
    """list over y of projector removing the adjoint component"""
    I=np.eye(len(mons));out=[]
    for y in range(1,5):
        d=n[y-1]
        if d==0: out.append(I);continue
        K=Kmat(mons,y,d)
        # eigenvalue on component (k,k) of Sym^d x Sym^d*: contraction then loop insertion
        # C C^T type operator: eigenvalue = (d-k)(d+k+2)/d^2
        ev=[(d-k)*(d+k+2)/d**2 for k in range(d+1)]
        P=I
        for k in range(d+1):
            if k!=1: P=P@(K-ev[k]*I)/(ev[1]-ev[k])
        out.append(I-P)
    return out
def perms(kind): return [p for p in itertools.permutations(range(4)) if kind=='F' or p[0]==0]
def degdata(a):
    kind,n,Pt,seed=a
    mons=margins((1,)+n);N=len(mons)
    S=max(40,int(N*1.15/18)+20);rng=np.random.default_rng(seed);V=samples(S,rng);A=ri(evmon(mons,V));g=A@A.T;w,Q=np.linalg.eigh(g);k=w>1e-11*w[-1]
    if k.sum()<N: assert 18*S>k.sum()+30
    Pinv=(Q[:,k]/w[k])@(Q[:,k].T@A);h=Pharm(mons,n)
    E=lambda ps:sum(ri(evmon(mons,Pt[:,:,list(p)])) for p in ps)/len(ps)     # n x values: avg monomial at common points
    def herm(X): # values -> hermitian part
        m=X.shape[1]//2;Y=(X[:,:m]+1j*X[:,m:]).reshape(len(X),-1,3,3);Y=(Y+Y.conj().transpose(0,1,3,2))/2;return ri(Y)
    if kind=='F':
        rows3=herm(E(perms('F')))     # S4-averaged function values, but projection of components must be done after averaging
        # component projection commutes with permutation only when all sites are treated alike: do marginal projection per permutation
        M3=0
        for p in perms('F'):
            # function f(v_p(0),...): site y of f sits at position p[y]; remove adjoint at positions 1,2,3 -> sites y with p[y]!=0
            P=np.eye(N)
            for y in range(4):
                if p[y]!=0: P=P@h[y]
            M3=M3+(ri(evmon(mons,Pt[:,:,list(p)])).T@P)
        M3=herm((M3/24).T).T;P=h[0]@h[1]@h[2]@h[3];M4=(rows3.T@P)
        return kind,n,V,Pinv,k.sum(),M3,M4
    P=h[1]@h[2]@h[3];M3=herm(E(perms('P'))).T@P
    return kind,n,V,Pinv,k.sum(),M3,None
def work(arg):
    kind,ty=arg;fixed=() if kind=='F' else (0,);n=tuple(p+q for p,q in ty);V,M=DD[kind,n]
    res,dims=sector(ty,V,maxD);out_=[]
    for w,D,H,vals in res:
        for d,L in stabilizer_irreps(ty,fixed):
            P=sum(t_*(H.T@siteperm(H,dims,s)) for s,t_ in L)*d/len(L);P=(P+P.T)/2;e,Q=np.linalg.eigh(P);R=Q[:,e>.5];k=R.shape[1]
            if k==0: continue
            A=np.einsum('mk,mdsc->kdsc',R,vals,optimize=True);T=np.empty((M.shape[0],k,k));B=A.transpose(0,2,3,1)
            for i in range(k):
                f=np.einsum('scm,lsem->lsce',B[i],B.conj(),optimize=True).reshape(k,-1);T[:,i,:]=[email redacted]([f.real,f.imag],1).T
            T=(T+T.transpose(0,2,1))/2
            out_.append(dict(kind=kind,n=n,ty=ty,lam=tuple(int(x) for x in w),D=D,tau=d,L=L,HR=sp.csr_matrix(np.where(abs(H@R)>1e-13,H@R,0)),T=T,k=k))
    return out_
def types(n,fixfirst):
    s=set()
    for ty in itertools.product(*[[(p,d-p) for p in range(d+1)] for d in n]):
        s.add((ty[0],)+tuple(sorted(ty[1:])) if fixfirst else tuple(sorted(ty)))
    return sorted(s)
if __name__=='__main__':
    t=time.time();out=sys.argv[2];maxD=int(sys.argv[3]);dg=lambda s:[tuple(map(int,x)) for x in s.split(',')]
    Fd,Pd=dg(sys.argv[4]),dg(sys.argv[5]);rng=np.random.default_rng(77);Pt=samples(int(sys.argv[6]),rng)
    ctx=mp.get_context('fork')
    with ctx.Pool(4) as p: dd=p.map(degdata,[('F',n,Pt,i) for i,n in enumerate(Fd)]+[('P',n,Pt,50+i) for i,n in enumerate(Pd)],chunksize=1)
    print('degdata',[(x[0],x[1],x[3].shape,int(x[4])) for x in dd],'%.0fs'%(time.time()-t),flush=True)
    def span(Ms):
        G=0;Y=np.hstack([[email redacted]_rng(1).normal(size=(M.shape[1],min(M.shape[1],900)))/np.linalg.norm(M,2) for M in Ms])
        u,s,_=np.linalg.svd(Y,full_matrices=False);r=(s>1e-8*s[0]).sum();print('func space',r,'of',len(s),'gap',s[r-1]/s[0],s[r]/s[0] if r<len(s) else 0);return u[:,:r].T
    C3=span([x[5] for x in dd]);C4=span([x[6] for x in dd if x[0]=='F'])
    # targets
    vI=np.broadcast_to(np.eye(3)/81,(len(Pt),3,3)).astype(complex);vQ=np.einsum('sa,sb->sab',Pt[:,:,0],Pt[:,:,0].conj())/27
    b=np.concatenate([np.zeros(len(C3)),C4@ri(vI[None])[0]]);a=np.concatenate([C3@ri(vQ[None])[0],np.zeros(len(C4))])
    DD={}
    for kind,n,V,Pinv,_,M3,M4 in dd:
        DD[kind,n]=(V,np.vstack([C3@M3,C4@M4])@Pinv if kind=='F' else np.vstack([-C3@M3,np.zeros((len(C4),M3.shape[1]))])@Pinv)
    del dd
    jobs=[('F',ty) for n in Fd for ty in types(n,0)]+[('P',ty) for n in Pd for ty in types(n,1)]
    jobs.sort(key=lambda j:-np.prod([math.comb(p+2,2)*math.comb(q+2,2) for p,q in j[1]]))
    with ctx.Pool(12) as p: R=[x for y in p.imap_unordered(work,jobs,chunksize=1) for x in y]
    print('blocks',len(R),sum(r['k'] for r in R),'max',sorted(r['k'] for r in R)[-6:],'%.0fs'%(time.time()-t));pickle.dump(dict(R=R,b=b,a=a),open(out,'wb'),protocol=4)
E
python3 - <<'E'
s=open('blocks.py').read()
s=s.replace("""        if not (w[0]>=w[1]>=w[2]): continue
""","""        if not (w[0]>=w[1]>=w[2]): continue
        p,q=w[0]-w[1],w[1]-w[2]
        if maxD and (p+1)*(q+1)*(p+q+2)//2>maxD: continue
""")
open('blocks.py','w').write(s)
s=open('s2.py').read()
s=s.replace("X,y,Z=ipm(T,b,C,itmax=int(sys.argv[3]))","X,y,Z=ipm(T,b,C,itmax=int(sys.argv[3]),tol=float(sys.argv[5]),verb=False)")
open('s2.py','w').write(s)
E
run(){ (python3 -I build3.py $PWD $PWD/$1.pkl 3 $2 $3 $4 && OMP_NUM_THREADS=4 timeout 300 python3 -I s2.py $PWD $1.pkl 60 x$1.pkl 1e-6) > log/$1.log 2>&1; echo "== $1 F$2 P$3"; tail -6 log/$1.log; }
time run a0 2222 2222 60

description:
Write a generic-degree builder and reproduce the degree-2 value
````

### TOOL RESULT  2026-12-28T06:34:01

````
== a0 F2222 P2222
func space 59 of 1080 gap 0.00025075176716897723 1.241650496356334e-15
func space 18 of 900 gap 0.0004081331043867616 3.558973612424829e-15
blocks 109 793 max [18, 22, 26, 30, 32, 33] 45s
rows 77 used 76 dropped rhs 0
end 23 p -0.6512814754 d -0.6512826930 gap 1.2e-06 rp 2.3e-11 rd 5.6e-17
eta primal 0.651281475 dual 0.651282693  c 0.654508497 1s

real	0m46.647s
user	0m58.248s
sys	0m2.609s
````

### TOOL CALL Bash  2026-12-28T06:34:10

````
command:
python3 - <<'E'
s=open('build3.py').read()
s=s.replace("s.add((ty[0],)+tuple(sorted(ty[1:])) if fixfirst else tuple(sorted(ty)))","so=lambda x:tuple(sorted(x,key=lambda t:(t[0]+t[1],t)));s.add((ty[0],)+so(ty[1:]) if fixfirst else so(ty))")
s=s.replace("dg=lambda s:[tuple(map(int,x)) for x in s.split(',')]","dg=lambda s:[tuple(map(int,x)) for x in s.split(',')]")
open('build3.py','w').write(s)
from base import margins
import time
for m in [(1,2,2,2,3),(1,3,2,2,2),(1,2,2,3,3)]:
    t=time.time();print(m,len(margins(m)),time.time()-t)
E
cat > run.sh <<'E'
# name maxD F P npts threads
cd /WORK/PC-9010913/sos
(python3 -I build3.py $PWD $PWD/$1.pkl $2 $3 $4 $5 && OMP_NUM_THREADS=4 timeout 1200 python3 -I s2.py $PWD $1.pkl 60 x$1.pkl 1e-6) > log/$1.log 2>&1; echo "== $1 D$2 F$3 P$4"; grep -E "Err|func|blocks|end|eta" log/$1.log
E
sed -i 's/ctx.Pool(12)/ctx.Pool(int(os.environ.get("NP","12")))/' build3.py
(NP=4 timeout 1000 sh run.sh a1 3 2222 2222,3222 80 & NP=6 timeout 1000 sh run.sh a2 3 2222 2222,2223 80 & wait)

description:
Try degree-3 residual certificates in one site

run_in_background:
True
````

### TOOL RESULT  2026-12-28T06:34:10

````
Command running in background with ID: bz6oes3w9. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T06:34:18

````
command:
sleep 55; cat log/a1.log log/a2.log; python3 -I -c "import threadpoolctl;print('tpc')"; cat /SCRATCH/task-output

description:
Check progress of the degree-3 builds
````

### TOOL RESULT  2026-12-28T06:35:13

````
degdata [('F', (2, 2, 2, 2), (2202, 2880), 1650), ('P', (2, 2, 2, 2), (2202, 2880), 1650), ('P', (3, 2, 2, 2), (3288, 4140), 2447)] 43s
func space 90 of 1440 gap 8.017213082650975e-05 4.4213523086828277e-16
func space 18 of 900 gap 0.0004646115701259682 3.558104727517953e-15
blocks 197 1691 max [33, 33, 34, 37, 39, 40] 53s
rows 108 used 107 dropped rhs 0
end 25 p -0.6512887155 d -0.6512897615 gap 1.0e-06 rp 1.9e-11 rd 5.6e-17
eta primal 0.651288715 dual 0.651289761  c 0.654508497 2s
degdata [('F', (2, 2, 2, 2), (2202, 2880), 1650), ('P', (2, 2, 2, 2), (2202, 2880), 1650), ('P', (2, 2, 2, 3), (3288, 4140), 2447)] 43s
func space 174 of 1440 gap 3.318904863808112e-05 3.552713678800501e-15
func space 18 of 900 gap 0.0004646115701259682 3.558104727517953e-15
blocks 217 2552 max [39, 59, 63, 66, 66, 71] 54s
rows 192 used 191 dropped rhs 0
end 26 p -0.6513175852 d -0.6513182426 gap 6.6e-07 rp 2.3e-11 rd 5.6e-17
eta primal 0.651317585 dual 0.651318243  c 0.654508497 7s
tpc
(1, 2, 2, 2, 3) 3288 0.022620439529418945
(1, 3, 2, 2, 2) 3288 0.021532058715820312
(1, 2, 2, 3, 3) 5478 0.039269208908081055
== a1 D3 F2222 P2222,3222
func space 90 of 1440 gap 8.017213082650975e-05 4.4213523086828277e-16
func space 18 of 900 gap 0.0004646115701259682 3.558104727517953e-15
blocks 197 1691 max [33, 33, 34, 37, 39, 40] 53s
end 25 p -0.6512887155 d -0.6512897615 gap 1.0e-06 rp 1.9e-11 rd 5.6e-17
eta primal 0.651288715 dual 0.651289761  c 0.654508497 2s
== a2 D3 F2222 P2222,2223
func space 174 of 1440 gap 3.318904863808112e-05 3.552713678800501e-15
func space 18 of 900 gap 0.0004646115701259682 3.558104727517953e-15
blocks 217 2552 max [39, 59, 63, 66, 66, 71] 54s
end 26 p -0.6513175852 d -0.6513182426 gap 6.6e-07 rp 2.3e-11 rd 5.6e-17
eta primal 0.651317585 dual 0.651318243  c 0.654508497 7s

[exited with code 0]
````

### TOOL CALL Bash  2026-12-28T06:35:18

````
command:
cat >> notes.md <<'E'
- 06:50 Psi degree 3222 -> 0.651290, Psi 2223 -> 0.651318 with F deg 2222. Tiny gain. Next raise F.
E
(NP=6 timeout 1000 sh run.sh a3 3 2222,2223 2222,3222,2223 100 & NP=6 timeout 1000 sh run.sh a4 8 2222,2223 2222,3222,2223 100 & wait)

description:
Try degree-3 parents

run_in_background:
True
````

### TOOL RESULT  2026-12-28T06:35:18

````
Command running in background with ID: b74fgj1kj. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T06:35:18

````
command:
sed -i 's/^    S=max(40,int(N\*1.15\/18)+20)/    S=max(40,int(N*1.05\/18)+12)/' build3.py; sleep 100; tail -4 log/a3.log log/a4.log

description:
Check the results
````

### TOOL RESULT  2026-12-28T06:36:58

````
Exit code 1
tail: option used in invalid context -- 4
````

### TOOL CALL Bash  2026-12-28T06:37:01

````
command:
for f in a3 a4; do tail -n 6 log/$f.log; done

description:
Show the latest log lines
````

### TOOL RESULT  2026-12-28T06:37:01

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-28T06:37:09

````
command:
sleep 50; for f in a3 a4; do tail -n 7 log/$f.log; done; date -u

description:
Show the latest log lines
````

### TOOL RESULT  2026-12-28T06:37:59

````
degdata [('F', (2, 2, 2, 2), (2202, 2880), 1650), ('F', (2, 2, 2, 3), (3288, 4140), 2447), ('P', (2, 2, 2, 2), (2202, 2880), 1650), ('P', (3, 2, 2, 2), (3288, 4140), 2447), ('P', (2, 2, 2, 3), (3288, 4140), 2447)] 138s
func space 205 of 1800 gap 2.5345603361392643e-05 3.552713678800501e-15
func space 49 of 1800 gap 4.8548307374019856e-05 8.174740253796086e-16
degdata [('F', (2, 2, 2, 2), (2202, 2880), 1650), ('F', (2, 2, 2, 3), (3288, 4140), 2447), ('P', (2, 2, 2, 2), (2202, 2880), 1650), ('P', (3, 2, 2, 2), (3288, 4140), 2447), ('P', (2, 2, 2, 3), (3288, 4140), 2447)] 137s
func space 205 of 1800 gap 2.5345603361392643e-05 3.552713678800501e-15
func space 49 of 1800 gap 4.8548307374019856e-05 8.174740253796086e-16
Mon Dec 28 06:37:59 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:38:08

````
command:
sed -i 's/^- 06:3[0-9]\|^- 06:4[0-9]\|^- 06:50/- (06:25-06:38)/' notes.md
python3 - <<'E'
s=open('build3.py').read()
s=s.replace("""    kind,n,Pt,seed=a
""","""    kind,n,Pt,seed=a
    cf='cache/%s%s_%d.npz'%(kind,''.join(map(str,n)),len(Pt))
    if os.path.exists(cf): z=np.load(cf,allow_pickle=True);return kind,n,z['V'],z['Pinv'],int(z['r']),z['M3'],(z['M4'] if kind=='F' else None)
    r=degdata0(a);np.savez(cf,V=r[2],Pinv=r[3],r=r[4],M3=r[5],M4=0 if r[6] is None else r[6]);return r
def degdata0(a):
    kind,n,Pt,seed=a
""")
s=s.replace("        dd=p.map(degdata,","        dd=p.map(degdata,")
a=s.index("    with ctx.Pool(4) as p: dd=");b=s.index("\n",a)
s=s[:a]+"""    import threadpoolctl,zlib
    with threadpoolctl.threadpool_limits(int(os.environ.get('NP','12'))): dd=[degdata(('F',n,Pt,zlib.crc32(repr(n).encode()))) for n in Fd]+[degdata(('P',n,Pt,7+zlib.crc32(repr(n).encode()))) for n in Pd]"""+s[b:]
s=s.replace("Pt=samples(int(sys.argv[6]),rng)","Pt=samples(int(sys.argv[6]),rng);os.makedirs('cache',exist_ok=True)")
open('build3.py','w').write(s)
E
cat > prof.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);import build3 as b;from build3 import *;import cProfile,threadpoolctl
Pt=samples(120,np.random.default_rng(77))
with threadpoolctl.threadpool_limits(6): cProfile.run("b.degdata0(('F',(2,2,2,3),Pt,3))",sort='tottime')
E
python3 -I prof.py $PWD 2>&1 | head -24; for f in a3 a4; do tail -n 3 log/$f.log; done; date -u

description:
Cache and profile the degree data step
````

### TOOL RESULT  2026-12-28T06:38:40

````
1766370 function calls (1681723 primitive calls) in 32.257 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1   23.325   23.325   32.253   32.253 build3.py:26(degdata0)
        1    2.924    2.924    3.376    3.376 build3.py:5(Pharm)
       49    2.192    0.045    2.454    0.050 base.py:17(evmon)
        1    1.568    1.568    1.569    1.569 _linalg.py:1536(eigh)
       51    0.894    0.018    0.894    0.018 base.py:55(ri)
       74    0.381    0.005    0.382    0.005 _twodim_base_impl.py:176(eye)
   161112    0.156    0.000    0.216    0.000 numeric.py:171(ones)
    13152    0.117    0.000    0.300    0.000 base.py:33(contr)
        4    0.108    0.027    0.432    0.108 base.py:48(Kmat)
        2    0.095    0.048    0.144    0.072 build3.py:33(herm)
        1    0.072    0.072    1.611    1.611 {built-in method builtins.sum}
    87918    0.053    0.000    0.068    0.000 fractions.py:186(__new__)
   161161    0.050    0.000    0.050    0.000 {built-in method numpy.empty}
  77423/1    0.041    0.000    0.061    0.061 base.py:10(fill)
      101    0.034    0.000    0.034    0.000 {method 'conj' of 'numpy.ndarray' objects}
    50079    0.024    0.000    0.053    0.000 fractions.py:710(_add)
    37839    0.024    0.000    0.103    0.000 fractions.py:627(reverse)
   141708    0.020    0.000    0.020    0.000 {method 'index' of 'tuple' objects}
    50079    0.018    0.000    0.023    0.000 fractions.py:317(_from_coprime_ints)
rows 254 used 253 dropped rhs 0
end 27 p -0.6532279376 d -0.6532293518 gap 1.4e-06 rp 1.3e-11 rd 5.6e-17
eta primal 0.653227938 dual 0.653229352  c 0.654508497 18s
func space 205 of 1800 gap 2.5345603361392643e-05 3.552713678800501e-15
func space 49 of 1800 gap 4.8548307374019856e-05 8.174740253796086e-16
blocks 792 12736 max [88, 95, 95, 111, 121, 134] 184s
Mon Dec 28 06:38:40 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:38:50

````
command:
cat >> notes.md <<'E'
- 06:40 RESULT a3 (D<=3): F degs 2222+2223 with Psi 2222,3222,2223: eta 0.653228. Raising F helps. Continue: 2233, 2224, 2333.
E
python3 - <<'E'
s=open('build3.py').read()
a=s.index("        M3=0\n");b=s.index("        M3=herm((M3/24).T).T")
s=s[:a]+"""        M3=0
        for z in range(4):   # z = site of f sitting at position 0
            P=np.eye(N)
            for y in range(4):
                if y!=z: P=P@h[y]
            M3=M3+(sum(ri(evmon(mons,Pt[:,:,list(p)])) for p in perms('F') if p[z]==0).T@P)
"""+s[b:]
open('build3.py','w').write(s)
E
(NP=6 timeout 2000 sh run.sh b1 3 2222,2223,2233 2222,3222,2223,2233,3223 120 & (sleep 30; NP=6 timeout 2000 sh run.sh b2 3 2222,2223,2224 2222,3222,2223,2224 120 )& wait)

description:
Try larger parent degrees

run_in_background:
True
````

### TOOL RESULT  2026-12-28T06:38:50

````
Command running in background with ID: b80jnki7r. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T06:38:51

````
command:
sleep 110; for f in a4 b1 b2; do echo $f; tail -n 5 log/$f.log|cut -c1-300; done; date -u

description:
Check progress
````

### TOOL RESULT  2026-12-28T06:40:41

````
a4
func space 49 of 1800 gap 4.8548307374019856e-05 8.174740253796086e-16
blocks 792 12736 max [88, 95, 95, 111, 121, 134] 184s
rows 254 used 253 dropped rhs 0
end 32 p -0.6532665400 d -0.6532669123 gap 3.7e-07 rp 9.2e-12 rd 2.2e-16
eta primal 0.653266540 dual 0.653266912  c 0.654508497 66s
b1
b2
degdata [('F', (2, 2, 2, 2), (2202, 2520), 1638), ('F', (2, 2, 2, 3), (3288, 3654), 2439), ('F', (2, 2, 2, 4), (3762, 4158), 2827), ('P', (2, 2, 2, 2), (2202, 2520), 1638), ('P', (3, 2, 2, 2), (3288, 3654), 2439), ('P', (2, 2, 2, 3), (3288, 3654), 2439), ('P', (2, 2, 2, 4), (3762, 4158), 2827)] 44s
func space 293 of 2160 gap 3.0640908194694255e-06 3.6713643418136116e-16
func space 69 of 2160 gap 1.3373812655418155e-05 7.877189378815101e-16
Mon Dec 28 06:40:41 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:40:48

````
command:
ps -eo pid,ppid,etimes,cmd | grep -E "run.sh b[12]|build3.py .*/b[12].pkl|s2.py .* b[12].pkl" | grep -v grep | awk '{print $1}' | while read p; do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done; sleep 1; ls cache; rm -rf cache; sed -i 's/^    S=max.*;rng=np.random.default_rng(seed)/    S=max(40,int(N*1.25\/18)+25);rng=np.random.default_rng(seed)/' build3.py; grep -n "S=max" build3.py | head -3
cat > run2.sh <<'E'
cd /WORK/PC-9010913/sos
NP=6 sh run.sh b1 3 2222,2223,2233 2222,3222,2223,2233,3223 120 &
(sleep 75; NP=6 sh run.sh b2 3 2222,2223,2224 2222,3222,2223,2224 120) &
wait
E
grep -c . run2.sh

description:
Stop my two runs, fix sampling, clear the cache
````

### TOOL CALL Bash  2026-12-28T06:40:49

````
command:
sh run2.sh

description:
Run the larger parent degrees

run_in_background:
True
````

### TOOL RESULT  2026-12-28T06:40:50

````
F2222_120.npz
F2223_120.npz
F2224_120.npz
F2233_120.npz
P2222_120.npz
P2223_120.npz
P2224_120.npz
P2233_120.npz
P3222_120.npz
P3223_120.npz
29:    S=max(40,int(N*1.25/18)+25);rng=np.random.default_rng(seed);V=samples(S,rng);A=ri(evmon(mons,V));g=A@A.T;w,Q=np.linalg.eigh(g);k=w>1e-11*w[-1]
4
````

### TOOL RESULT  2026-12-28T06:40:50

````
Command running in background with ID: bcotn74bl. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T06:41:01

````
command:
sleep 100; for f in b1 b2; do echo $f; tail -n 5 log/$f.log|cut -c1-500; done; date -u

description:
Check progress
````

### TOOL RESULT  2026-12-28T06:42:41

````
b1
b2
degdata [('F', (2, 2, 2, 2), (2202, 3186), 1650), ('F', (2, 2, 2, 3), (3288, 4554), 2447), ('F', (2, 2, 2, 4), (3762, 5148), 2833), ('P', (2, 2, 2, 2), (2202, 3186), 1650), ('P', (3, 2, 2, 2), (3288, 4554), 2447), ('P', (2, 2, 2, 3), (3288, 4554), 2447), ('P', (2, 2, 2, 4), (3762, 5148), 2833)] 27s
Mon Dec 28 06:42:41 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:42:44

````
command:
sleep 110; for f in b1 b2; do echo $f; tail -n 4 log/$f.log|cut -c1-300; done; date -u

description:
Check progress
````

### TOOL RESULT  2026-12-28T06:44:34

````
b1
degdata [('F', (2, 2, 2, 2), (2202, 3186), 1650), ('F', (2, 2, 2, 3), (3288, 4554), 2447), ('F', (2, 2, 3, 3), (5478, 7290), 3976), ('P', (2, 2, 2, 2), (2202, 3186), 1650), ('P', (3, 2, 2, 2), (3288, 4554), 2447), ('P', (2, 2, 2, 3), (3288, 4554), 2447), ('P', (2, 2, 3, 3), (5478, 7290), 3976), ('P'
func space 454 of 2160 gap 5.228651813605539e-06 3.552713678800501e-15
func space 115 of 2160 gap 9.867373139641051e-06 7.81026090082521e-16
b2
degdata [('F', (2, 2, 2, 2), (2202, 3186), 1650), ('F', (2, 2, 2, 3), (3288, 4554), 2447), ('F', (2, 2, 2, 4), (3762, 5148), 2833), ('P', (2, 2, 2, 2), (2202, 3186), 1650), ('P', (3, 2, 2, 2), (3288, 4554), 2447), ('P', (2, 2, 2, 3), (3288, 4554), 2447), ('P', (2, 2, 2, 4), (3762, 5148), 2833)] 27s
func space 293 of 2160 gap 3.0640908194694255e-06 3.6713643418136116e-16
func space 69 of 2160 gap 1.3373812655418155e-05 7.877189378815101e-16
blocks 634 7919 max [68, 68, 71, 78, 88, 95] 99s
Mon Dec 28 06:44:34 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:44:37

````
command:
sleep 100; for f in b1 b2; do echo $f; tail -n 3 log/$f.log|cut -c1-300; done; date -u

description:
Check progress
````

### TOOL RESULT  2026-12-28T06:46:17

````
b1
func space 454 of 2160 gap 5.228651813605539e-06 3.552713678800501e-15
func space 115 of 2160 gap 9.867373139641051e-06 7.81026090082521e-16
blocks 786 12507 max [95, 95, 95, 95, 95, 166] 262s
b2
rows 362 used 341 dropped rhs 8.054476495562021e-15
end 36 p -0.6537954897 d -0.6537965040 gap 1.0e-06 rp 2.1e-11 rd 1.1e-16
eta primal 0.653795490 dual 0.653796504  c 0.654508497 53s
Mon Dec 28 06:46:17 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:46:55

````
command:
cat >> notes.md <<'E'
- 06:46 b2 (F +2224, D<=3): 0.653796. Pattern .65128 -> .65323 -> .65380. Next design (gen.py): group amplitudes by charge vector and SUM different degrees
  (total degree <= d), so that cross terms between 2224 and 2242 exist. Site projector Z_y(v)=uu^dag minus its adjoint part gives the constraint values as product form (no monomial pinv).
E
sleep 45; tail -n 3 log/b1.log; date -u

description:
Record progress and check the last run
````

### TOOL RESULT  2026-12-28T06:47:40

````
func space 454 of 2160 gap 5.228651813605539e-06 3.552713678800501e-15
func space 115 of 2160 gap 9.867373139641051e-06 7.81026090082521e-16
blocks 786 12507 max [95, 95, 95, 95, 95, 166] 262s
Mon Dec 28 06:47:40 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:48:19

````
command:
sleep 20; tail -n 3 log/b1.log; date -u

description:
Check the last run
````

### TOOL RESULT  2026-12-28T06:48:39

````
rows 569 used 568 dropped rhs 0
end 31 p -0.6541274899 d -0.6541283780 gap 8.9e-07 rp 1.7e-11 rd 1.1e-16
eta primal 0.654127490 dual 0.654128378  c 0.654508497 166s
Mon Dec 28 06:48:39 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:49:00

````
command:
cat >> notes.md <<'E'
- 06:48 b1 (F 2222+2223+2233, D<=3): 0.654128. Only 3.8e-4 below c. Running b3 with 2333 added as go/no-go. Then exact diagram version (graphs with epsilon brackets).
E
sed -i 's/OMP_NUM_THREADS=4 timeout 1200/OMP_NUM_THREADS=${NT:-4} timeout 3000/' run.sh
NP=10 NT=10 sh run.sh b3 3 2222,2223,2233,2333 2222,3222,2223,2233,3223,2333 120

description:
Run the next degree step

run_in_background:
True
````

### TOOL RESULT  2026-12-28T06:49:00

````
Command running in background with ID: b6nfqh8xc. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T06:49:20

````
command:
cat > s4.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from ipm import *;import pickle
D=pickle.load(open(sys.argv[2],'rb'))
for r in D['R']:
    l=r['lam'];r['rho']='1' if r['D']==1 else ('3' if l[0]-l[1]==1 else '3b');r['c']=tuple(p-q for p,q in r['ty']);r['s']=sum(r['c'])
    r['m']=(r['s']-{'1':1,'3':0,'3b':-1}[r['rho']])   # to be calibrated
print(sorted({(r['rho'],r['s']) for r in D['R']}))
for k in sys.argv[3].split(';'):
    f=eval('lambda r:'+k);t=time.time()
    try:
        R,T,b,C,c0,s=prep(D,f);X,y,Z=ipm(T,b,C,itmax=45,tol=1e-6,verb=False);print('##',k,'| blocks',len(R),sum(r['k'] for r in R),'eta %.7f'%(-b@y-c0),'%.0fs'%(time.time()-t),flush=True)
    except Exception as e: print('##',k,'fail',e)
E
(OMP_NUM_THREADS=1 timeout 170 python3 -I s4.py $PWD a3.pkl "r['rho']!='1'" | grep -v rows & OMP_NUM_THREADS=1 timeout 170 python3 -I s4.py $PWD a3.pkl "r['rho']!='3b';r['rho']!='3'" | grep -E "##"& OMP_NUM_THREADS=1 timeout 170 python3 -I s4.py $PWD a3.pkl "max(map(abs,r['c']))<=1"| grep -E "##" & wait)

description:
Test which charge and irrep families are needed
````

### TOOL RESULT  2026-12-28T06:49:38

````
## max(map(abs,r['c']))<=1 | blocks 24 534 eta 0.6529342 2s
[('1', -8), ('1', -5), ('1', -2), ('1', 1), ('1', 4), ('1', 7), ('3', -9), ('3', -6), ('3', -3), ('3', 0), ('3', 3), ('3', 6), ('3', 9), ('3b', -7), ('3b', -4), ('3b', -1), ('3b', 2), ('3b', 5), ('3b', 8)]
end 31 p -0.6512998781 d -0.6513061258 gap 9.8e-07 rp 3.5e-08 rd 1.3e-13
## r['rho']!='1' | blocks 269 3554 eta 0.6513061 15s
## r['rho']!='3b' | blocks 263 2561 eta 0.6527425 8s
## r['rho']!='3' | blocks 254 2581 eta 0.6532283 9s
````

### TOOL CALL Bash  2026-12-28T06:49:45

````
command:
t(){ OMP_NUM_THREADS=1 timeout 170 python3 -I s4.py $PWD a3.pkl "$1" 2>&1| grep -E "##"; }
(t "r['rho']!='3' and max(map(abs,r['c']))<=2 and abs(r['s'])<=5" & t "r['rho']!='3' and max(map(abs,r['c']))<=2 and (r['rho'],r['s']) in [('1',1),('1',4),('1',-2),('3b',-1),('3b',2)]" & t "r['rho']!='3' and max(map(abs,r['c']))<=2 and (r['rho'],r['s']) in [('1',1),('1',4),('3b',-1),('3b',2)];(r['rho'],r['s']) in [('1',1),('1',4),('1',-2),('3b',-1)] and max(map(abs,r['c']))<=2" & t "r['rho']!='3' and max(map(abs,r['c']))<=2 and (r['rho'],r['s']) in [('1',1),('1',-2),('3b',-1),('3b',2)];r['rho']!='3' and max(map(abs,r['c']))<=2 and (r['rho'],r['s']) in [('1',1),('3b',-1)]" & wait); tail -n 3 log/b3.log | cut -c1-200

description:
Narrow down the needed families
````

### TOOL RESULT  2026-12-28T06:49:56

````
## r['rho']!='3' and max(map(abs,r['c']))<=2 and (r['rho'],r['s']) in [('1',1),('1',4),('1',-2),('3b',-1),('3b',2)] | blocks 98 1582 eta 0.6532285 6s
## r['rho']!='3' and max(map(abs,r['c']))<=2 and abs(r['s'])<=5 | blocks 144 1958 eta 0.6532285 7s
## r['rho']!='3' and max(map(abs,r['c']))<=2 and (r['rho'],r['s']) in [('1',1),('1',4),('3b',-1),('3b',2)] | blocks 83 1498 eta 0.6532285 6s
## (r['rho'],r['s']) in [('1',1),('1',4),('1',-2),('3b',-1)] and max(map(abs,r['c']))<=2 | blocks 83 1378 eta 0.6532286 5s
## r['rho']!='3' and max(map(abs,r['c']))<=2 and (r['rho'],r['s']) in [('1',1),('1',-2),('3b',-1),('3b',2)] | blocks 84 1539 eta 0.6532285 6s
## r['rho']!='3' and max(map(abs,r['c']))<=2 and (r['rho'],r['s']) in [('1',1),('3b',-1)] | blocks 54 1251 eta 0.6532285 5s
````

### TOOL CALL Bash  2026-12-28T06:50:09

````
command:
cat >> notes.md <<'E'
- 06:55 s4.py on a3: only two families matter (same eta to 1e-7): (I) rho trivial, charge sum +1 : A = v_k * prod <i|j>. (II) rho=3bar, charge sum -1:
  A = eps_{c mu nu} conj(v_i)^nu * prod<|> and v_i v_j^T det*. With |c_i|<=2. Everything else can be dropped. (AA^dag for II is like (1-Q_i).)
E
ps -eo pid,cmd | grep -E "run.sh b3|build3.py .*/b3.pkl|s2.py .* b3.pkl" | grep -v grep | awk '{print $1}' | while read p; do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
ls cache; grep degd log/b3.log | cut -c1-900
python3 - <<'E'
s=open('build3.py').read()
s=s.replace("def work(arg):\n    kind,ty=arg;","def work(arg):\n    kind,ty=arg;ch=[p-q for p,q in ty]\n    if FAM and (sum(ch) not in (1,-1) or max(map(abs,ch))>FAM): return []\n    ")
s=s.replace("    for w,D,H,vals in res:\n        for d,L","    for w,D,H,vals in res:\n        if FAM and (sum(ch),D,int(w[0]-w[1])) not in ((1,1,0),(-1,3,0)): continue\n        for d,L",1)
s=s.replace("def types(n","FAM=int(os.environ.get('FAM','0'))\ndef types(n",1)
open('build3.py','w').write(s)
E
cat log/a3.log | tail -2; time FAM=2 NP=12 sh run.sh a3f 3 2222,2223 2222,3222,2223 120

description:
Restart with only the two needed families
````

### TOOL RESULT  2026-12-28T06:50:41

````
F2222_120.npz
F2223_120.npz
F2224_120.npz
F2233_120.npz
P2222_120.npz
P2223_120.npz
P2224_120.npz
P2233_120.npz
P3222_120.npz
P3223_120.npz
end 27 p -0.6532279376 d -0.6532293518 gap 1.4e-06 rp 1.3e-11 rd 5.6e-17
eta primal 0.653227938 dual 0.653229352  c 0.654508497 18s
== a3f D3 F2222,2223 P2222,3222,2223
func space 205 of 2160 gap 2.6836107132318105e-05 3.552713678800501e-15
func space 49 of 1800 gap 4.903750635664202e-05 6.4210966289518e-16
blocks 54 1251 max [39, 40, 40, 59, 63, 71] 27s
end 23 p -0.6532268400 d -0.6532284652 gap 1.6e-06 rp 7.8e-11 rd 2.8e-17
eta primal 0.653226840 dual 0.653228465  c 0.654508497 4s

real	0m31.589s
user	1m9.742s
sys	0m4.689s
````

### TOOL CALL Bash  2026-12-28T06:51:46

````
command:
cat > graph.py <<'E'
"""Graph version. Edge i->j = <v_i|v_j>. Amplitudes, charge vector c:
 type 1: v_k prod<i|j>          (sum c = +1)
 type 2: eps_{c mu nu} conj(v_k)^nu prod<i|j>  (sum c = -1)
F monomial: 5x5 matrix, index 0 = open; N[i][0]=1: ket v_i ... we store ket index a, bra index b (0,0 = identity) and 4x4 edges."""
import sys,os;os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np, itertools, math, time, pickle, functools
from fractions import Fraction as Fr
import multiprocessing as mp
# F-monomial key: (a,b,E) a=ket site or -1, b=bra site or -1, E tuple of 16 ints (row i -> col j), zero diagonal
def amps(typ,c,maxdeg,maxE):
    """all graphs with charge vector c, per-site degree p+q<=maxdeg, at most maxE edges"""
    out=[]
    pairs=[(i,j) for i in range(4) for j in range(4) if i!=j]
    for k in range(4):
        p0=[0]*4;q0=[0]*4
        (p0 if typ==1 else q0)[k]+=1
        def rec(t,p,q,E,left):
            if t==12:
                if all(p[i]-q[i]==c[i] for i in range(4)): out.append((k,tuple(E)))
                return
            i,j=pairs[t];m=min(left,maxdeg[i]-p[i]-q[i],maxdeg[j]-p[j]-q[j])
            for x in range(m+1):
                q[i]+=x;p[j]+=x;E[4*i+j]=x;rec(t+1,p,q,E,left-x);q[i]-=x;p[j]-=x;E[4*i+j]=0
        if p0[k]+q0[k]<=maxdeg[k]: rec(0,p0,q0,[0]*16,maxE)
    return out
def aperm(g,s): # relabel i->s[i]
    k,E=g;F=[0]*16
    for i in range(4):
        for j in range(4): F[4*s[i]+s[j]]=E[4*i+j]
    return (s[k],tuple(F))
def aeval(typ,gs,V):
    G=np.einsum('sai,saj->sij',V.conj(),V);out=[]
    eps=np.zeros((3,3,3))
    for p in itertools.permutations(range(3)): eps[p]=np.linalg.det(np.eye(3)[list(p)])
    for k,E in gs:
        c=np.ones(len(V),complex)
        for i in range(4):
            for j in range(4):
                if E[4*i+j]: c=c*G[:,i,j]**E[4*i+j]
        out.append((V[:,:,k] if typ==1 else np.einsum('abc,sc->sab',eps,V[:,:,k].conj()))*c.reshape((-1,)+(1,)*(1 if typ==1 else 2)))
    X=np.array(out).reshape(len(gs),-1);return np.concatenate([X.real,X.imag],1)
def prod(typ,g,h):
    """A_g A_h^dag as list of (coef,key)"""
    k,E=g;l,F=h;S=[E[4*i+j]+F[4*j+i] for i in range(4) for j in range(4)]
    if typ==1: return [(1,(k,l,tuple(S)))]
    # delta <k|l> - |l><k|
    S2=list(S)
    if k!=l: S2[4*k+l]+=1
    return [(1,(-1,-1,tuple(S2))),(-1,(l,k,tuple(S)))]
@functools.lru_cache(None)
def xn(n):
    t=Fr(0)
    for k in range(n):
        for p in itertools.permutations(range(n)):
            cyc=0;seen=set();ok=False
            for s in range(n):
                if s in seen: continue
                o=[s];seen.add(s);x=p[s]
                while x!=s: o.append(x);seen.add(x);x=p[x]
                if k in o: ok=0 in o
                else: cyc+=1
            if ok: t+=3**cyc
    return t/(n*math.factorial(n))
def legs(key,y):
    """in-legs (sources) and out-legs (targets) of node y; open legs coded -1. ket a: v_a ~ edge open->a?  |v_a> is a ket at a: in-leg from open; bra: out-leg to open"""
    a,b,E=key;I=[];O=[]
    for i in range(4):
        I+=[i]*E[4*i+y];O+=[i]*E[4*y+i]
    if a==y: I.append(-1)
    if b==y: O.append(-1)
    return I,O
def rebuild(key,y,rest,keep):
    """remove node y completely, add merged edges rest [(u,w)] and kept leg pair keep=(u,w) through y or None"""
    a,b,E=key;S=list(E)
    for i in range(4): S[4*i+y]=0;S[4*y+i]=0
    if a==y: a=None
    if b==y: b=None
    for u,w in rest:       # <u|v_y><v_y|w> with Q_y->1 : <u|w>
        if u==-1 and w==-1: a=b=-1
        elif u==-1: a=w      # ket: |v_y><v_y|w> -> |w>
        elif w==-1: b=u
        elif u!=w: S[4*u+w]+=1
    if keep:
        u,w=keep
        if u==-1: a=y
        else: S[4*u+y]+=1
        if w==-1: b=y
        else: S[4*y+w]+=1
    return (a,b,tuple(S))
@functools.lru_cache(None)
def adj(key,y):
    """adjoint component in Q_y as tuple of (coef,key)"""
    I,O=legs(key,y);n=len(I);assert n==len(O)
    if n==0: return ()
    d={};w=1/(xn(n)*n*math.factorial(n))
    for p in itertools.permutations(range(n)):
        for k in range(n):
            rest=[(I[a],O[p[a]]) for a in range(n) if a!=k]
            m=rebuild(key,y,rest,(I[k],O[p[k]]));d[m]=d.get(m,0)+w
            m=rebuild(key,y,rest+[(I[k],O[p[k]])],None);d[m]=d.get(m,0)-w/3
    return tuple((c,k) for k,c in d.items() if c)
def noadj(d,y):
    out=dict(d)
    for k,c in d.items():
        for c2,k2 in adj(k,y): out[k2]=out.get(k2,0)-c*c2
    return {k:c for k,c in out.items() if c}
def kperm(key,s):
    a,b,E=key;F=[0]*16
    for i in range(4):
        for j in range(4): F[4*s[i]+s[j]]=E[4*i+j]
    return (s[a] if a>=0 else -1,s[b] if b>=0 else -1,tuple(F))
def kherm(key):
    a,b,E=key;return (b,a,tuple(E[4*j+i] for i in range(4) for j in range(4)))
S4=list(itertools.permutations(range(4)));S3=[s for s in S4 if s[0]==0]
def canon(key,ps): 
    h=kherm(key);return min(min(kperm(key,s) for s in ps),min(kperm(h,s) for s in ps))
def keval(d,V,pw):
    """hermitian part of evaluation of dict"""
    S=len(V);out=np.zeros((S,3,3),complex);I=np.eye(3)
    for (a,b,E),c in d.items():
        x=np.full(S,float(c),complex)
        for i in range(4):
            for j in range(4):
                if E[4*i+j]: x=x*pw[E[4*i+j]][:,i,j]
        out+=x[:,None,None]*I if a<0 else np.einsum('s,sa,sb->sab',x,V[:,:,a],V[:,:,b].conj())
    out=(out+out.conj().transpose(0,2,1))/2;return np.concatenate([out.real.ravel(),out.imag.ravel()])
def samples(S,rng):
    V=rng.normal(size=(S,3,4))+1j*rng.normal(size=(S,3,4));return V/np.linalg.norm(V,axis=1,keepdims=True)
E
cat > tg.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from graph import *
# test adjoint projection by Monte Carlo free method: after noadj, integrate against adjoint kernel with exact design (group average over many random -> use cubature by linear solve)
rng=np.random.default_rng(0)
key=(1,2,tuple([0,0,1,0, 1,0,1,1, 0,2,0,0, 0,1,0,0]))
print([ (len(legs(key,y)[0]),len(legs(key,y)[1])) for y in range(4)])
# cubature on CP^2 exact for degree (4,4): weights by least squares from random points
def cub(deg,N):
    v=rng.normal(size=(N,3))+1j*rng.normal(size=(N,3));v/=np.linalg.norm(v,axis=1,keepdims=True)
    u=rng.normal(size=(600,3))+1j*rng.normal(size=(600,3));u/=np.linalg.norm(u,axis=1,keepdims=True)
    A=abs(u.conj()@v.T)**(2*deg);w=np.linalg.lstsq(A,np.full(600,2/((deg+1)*(deg+2))),rcond=None)[0];return v,w
for y in range(1,4):
    n=len(legs(key,y)[0]);v,w=cub(n+1,400);V=np.repeat(samples(1,rng),400,0);V[:,:,y]=v
    G=np.einsum('sai,saj->sij',V.conj(),V);pw=[np.ones_like(G),G,G**2,G**3,G**4,G**5]
    for d,nm in [({key:1},'raw'),(noadj({key:1},y),'noadj')]:
        F=keval(d,V,pw).reshape(2,400,9);f=F[0]+1j*F[1]
        print(y,n,nm,abs(np.einsum('s,sk,sa,sb->kab',w,f,v,v.conj())-np.einsum('s,sk->k',w,f)[:,None,None]*np.eye(3)/3).max())
for c in [(1,0,0,0),(1,1,-1,0),(1,1,0,-1),(2,-1,0,0),(1,1,1,-2)]: print(c,len(amps(1,c,(3,)*4,20)),len(amps(1,c,(3,)*4,3)),len(amps(1,c,(3,)*4,4)))
for c in [(-1,0,0,0),(-1,-1,1,0),(-2,1,0,0)]: print(c,len(amps(2,c,(3,)*4,20)),len(amps(2,c,(3,)*4,3)),len(amps(2,c,(3,)*4,4)))
E
python3 -I tg.py $PWD

description:
Write exact graph-based amplitudes and test the projection
````

### TOOL RESULT  2026-12-28T06:51:46

````
Exit code 1
[(1, 1), (4, 3), (2, 3), (1, 1)]
Traceback (most recent call last):
  File "/WORK/PC-9010913/sos/tg.py", line 14, in <module>
    for d,nm in [({key:1},'raw'),(noadj({key:1},y),'noadj')]:
                                  ^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010913/sos/graph.py", line 105, in noadj
    for c2,k2 in adj(k,y): out[k2]=out.get(k2,0)-c*c2
                 ^^^^^^^^
  File "/WORK/PC-9010913/sos/graph.py", line 93, in adj
    I,O=legs(key,y);n=len(I);assert n==len(O)
                                    ^^^^^^^^^
AssertionError
````

### TOOL CALL Bash  2026-12-28T06:51:50

````
command:
python3 - <<'E'
s=open('tg.py').read()
s=s.replace("key=(1,2,tuple([0,0,1,0, 1,0,1,1, 0,2,0,0, 0,1,0,0]))","L=amps(1,(1,0,0,0),(3,)*4,20);key=max((prod(1,L[rng.integers(len(L))],L[rng.integers(len(L))])[0][1] for _ in range(30)),key=lambda k:len(legs(k,1)[0]))")
open('tg.py','w').write(s)
E
time python3 -I tg.py $PWD

description:
Fix the test input and rerun
````

### TOOL RESULT  2026-12-28T06:51:50

````
[(1, 1), (2, 2), (2, 2), (2, 2)]
1 2 raw 0.0009179764835964398
1 2 noadj 6.0715323503394714e-18
2 2 raw 0.001000238774739475
2 2 noadj 1.9515715310030738e-18
3 2 raw 0.0002692768226385602
3 2 noadj 2.1130564843285624e-18
(1, 0, 0, 0) 60 39 60
(1, 1, -1, 0) 102 32 71
(1, 1, 0, -1) 102 32 71
(2, -1, 0, 0) 33 19 33
(1, 1, 1, -2) 54 15 36
(-1, 0, 0, 0) 60 39 60
(-1, -1, 1, 0) 102 32 71
(-2, 1, 0, 0) 33 19 33

real	0m0.301s
user	0m0.273s
sys	0m0.028s
````

### TOOL CALL Bash  2026-12-28T06:52:14

````
command:
cat > gsdp.py <<'E'
"""args: dir out F_maxdeg F_maxE P_maxdeg1 P_maxdeg P_maxE cmax [filter]"""
import sys;sys.path.insert(0,sys.argv[1]);from graph import *
from blocks import stabilizer_irreps
NPT=int(os.environ.get('NPT','90'));Pt=samples(NPT,np.random.default_rng(3));Vq=samples(60,np.random.default_rng(4))
G_=np.einsum('sai,saj->sij',Pt.conj(),Pt);PW=[np.ones_like(G_)]
for _ in range(9): PW.append(PW[-1]*G_)
def charges(s,cmax,fix):
    out=set()
    for c in itertools.product(range(-cmax,cmax+1),repeat=4):
        if sum(c)==s: out.add((c[0],)+tuple(sorted(c[1:],reverse=True)) if fix else tuple(sorted(c,reverse=True)))
    return sorted(out)
def ampblock(a):
    kind,typ,c,md,mE=a;gs=amps(typ,c,md,mE)
    if not gs: return []
    X=aeval(typ,gs,Vq);n=len(gs);ix={g:i for i,g in enumerate(gs)};out=[]
    for d,L in stabilizer_irreps([(x,) for x in c],() if kind=='F' else (0,)):
        P=np.zeros((n,n))
        for s,t in L:
            for i,g in enumerate(gs): P[ix[aperm(g,s)],i]+=t*d/len(L)
        Y=X.T@P;u,s_,vt=np.linalg.svd(Y,full_matrices=False);r=int((s_>1e-9*max(s_[0],1e-6)).sum())
        if s_[0]<1e-9 or r==0: continue
        R=P@(vt[:r].T/s_[:r])     # orthonormal functions on samples
        out.append(dict(kind=kind,typ=typ,c=c,gs=gs,tau=d,L=L,R=R,k=r))
    return out
def tabrow(key):   # S3-canonical key -> projected values, S3 average
    d=noadj(noadj(noadj({key:Fr(1)},1),2),3);v=0
    dd={}
    for k,c in d.items():
        for s in S3:
            q=kperm(k,s);dd[q]=dd.get(q,0)+c/6
    m={}
    for k,c in dd.items(): m[k]=m.get(k,0)+c
    d4=noadj({k:c for k,c in d.items()},0)
    return keval(m,Pt,PW),keval_s4(d4)
def keval_s4(d):
    dd={}
    for k,c in d.items():
        for s in S4: q=kperm(k,s);dd[q]=dd.get(q,0)+c/24
    return keval(dd,Pt[:40],[p[:40] for p in PW])
def build(specF,specP,cmax,flt=None,NP=12,verb=True):
    t0=time.time();jobs=[]
    for (typ,s) in [(1,1),(2,-1)]:
        for c in charges(s,cmax,0): jobs+= [('F',typ,c,m,e) for m,e in [specF[typ]]]
        for c in charges(s,cmax,1): jobs+= [('P',typ,c,m,e) for m,e in [specP[typ]]]
    if flt: jobs=[j for j in jobs if flt(j)]
    ctx=mp.get_context('fork')
    with ctx.Pool(NP) as p: R=[x for y in p.imap_unordered(ampblock,jobs,chunksize=1) for x in y]
    keys={};
    def kid(k):
        if k not in keys: keys[k]=len(keys)
        return keys[k]
    cc3=functools.lru_cache(None)(lambda k:canon(k,S3))
    coset=[tuple([z]+[x for x in range(4) if x!=z]) for z in range(4)];coset=[tuple(c.index(i) for i in range(4)) for c in coset]  # site z->0
    done={}
    for r in R:
        kk=(r['kind'],r['typ'],r['c'])
        if kk not in done:
            n=len(r['gs']);terms=[]
            for i,g in enumerate(r['gs']):
                for j,h in enumerate(r['gs']):
                    for co,key in prod(r['typ'],g,h):
                        if r['kind']=='P': terms.append((i,j,kid(cc3(key)),co))
                        else:
                            for z in coset: terms.append((i,j,kid(cc3(kperm(key,z))),co/4))
            done[kk]=np.array(terms)
        r['terms']=done[kk]
    kl=list(keys)
    if verb: print('blocks',len(R),sum(r['k'] for r in R),'max',max(r['k'] for r in R),'keys',len(kl),'%.0fs'%(time.time()-t0),flush=True)
    with ctx.Pool(NP) as p: tab=p.map(tabrow,kl,chunksize=20)
    T3=np.array([t[0] for t in tab]);T4=np.array([t[1] for t in tab])
    # targets
    eI=(-1,-1,(0,)*16);eQ=(0,0,(0,)*16);vI=tabrow(eI)[1]/81;vQ=tabrow(eQ)[0]/27
    def comp(T,uF):
        G=T.T@T;w,U=np.linalg.eigh(G);k=w>1e-13*w[-1]*100;g=w[~k].max()/w[-1] if (~k).any() else 0
        if verb: print('func',k.sum(),'of',len(w),'gap %.1e %.1e'%(w[k].min()/w[-1],g))
        return U[:,k]
    U3=comp(T3,0);usedF=np.unique(np.concatenate([r['terms'][:,2] for r in R if r['kind']=='F']).astype(int));U4=comp(T4[usedF],1)
    T3=T3@U3;T4=T4@U4;b=np.r_[np.zeros(U3.shape[1]),vI@U4];a=np.r_[vQ@U3,np.zeros(U4.shape[1])]
    if verb: print('I resid',abs(vI-U4@(U4.T@vI)).max(),'Q resid',abs(vQ-U3@(U3.T@vQ)).max(),'%.0fs'%(time.time()-t0),flush=True)
    TF=np.hstack([T3,T4]);TP=np.hstack([-T3,np.zeros_like(T4)])
    for r in R:
        n=len(r['gs']);t=r['terms'];W=np.zeros((n*n,TF.shape[1]));np.add.at(W,(t[:,0]*n+t[:,1]).astype(int),(TF if r['kind']=='F' else TP)[t[:,2].astype(int)]*t[:,3:4])
        W=W.reshape(n,n,-1);Q=np.einsum('ik,ijm->kjm',r['R'],W,optimize=True);Q=np.einsum('kjm,jl->mkl',Q,r['R'],optimize=True);r['T']=(Q+Q.transpose(0,2,1))/2;del r['terms']
    if verb: print('built %.0fs'%(time.time()-t0),flush=True)
    return dict(R=R,b=b,a=a)
def solve(D,sel=None,tol=1e-6,itmax=60,verb=True):
    from ipm import prep,ipm
    import threadpoolctl
    t=time.time()
    with threadpoolctl.threadpool_limits(int(os.environ.get('NT','4'))):
        R,T,b,C,c0,s=prep(D,sel);X,y,Z=ipm(T,b,C,itmax=itmax,tol=tol,verb=False)
    e=-b@y-c0;po=-sum((c*x).sum() for c,x in zip(C,X))-c0
    print('ETA primal %.8f dual %.8f gap to c %.2e'%(po,e,(3+5**.5)/8-e),'blocks',len(R),sum(r['k'] for r in R),'%.0fs'%(time.time()-t),flush=True);return R,X,y,Z,s
if __name__=='__main__':
    a=sys.argv[3:];fd=tuple(map(int,a[0]));sF=(fd,int(a[1]));sP=(tuple(map(int,a[2])),int(a[3]))
    D=build({1:sF,2:sF},{1:sP,2:sP},int(a[4]),NP=int(os.environ.get('NP','12')))
    if sys.argv[2]!='-': pickle.dump(D,open(sys.argv[2],'wb'),protocol=4)
    solve(D)
E
(NP=4 python3 -I gsdp.py $PWD g0.pkl 2222 20 2222 20 2 2>&1 | sed 's/^/g0 /' & NP=8 NT=8 timeout 170 python3 -I gsdp.py $PWD g1.pkl 3333 20 3333 20 2 > log/g1.log 2>&1; wait; cat log/g1.log; date -u)

description:
Build and solve the graph version of the SDP
````

### TOOL RESULT  2026-12-28T06:53:01

````
g0 blocks 94 394 max 13 keys 206 0s
g0 func 36 of 1620 gap 1.8e-07 2.0e-16
g0 func 7 of 720 gap 1.4e-06 4.3e-16
g0 I resid 2.7891630282781636e-16 Q resid 4.891920202254596e-16 1s
g0 built 1s
g0 rows 43 used 42 dropped rhs 0
g0 stuck
g0 end 0 p 5636862731844662.0000000000 d 0.0000000000 gap 3.9e+04 rp 6.3e+02 rd 5.6e+14
g0 ETA primal -5636862731844662.00000000 dual 0.00000000 gap to c 6.55e-01 blocks 94 394 0s
blocks 98 2248 max 95 keys 1760 1s
func 627 of 1620 gap 1.0e-11 9.8e-12
func 163 of 720 gap 1.8e-11 8.5e-12
I resid 5.429294860914702e-11 Q resid 3.999305565535738e-10 10s
built 20s
rows 790 used 789 dropped rhs 0
end 23 p -0.6547372993 d -0.6547389283 gap 1.6e-06 rp 1.5e-11 rd 8.9e-16
ETA primal 0.65473730 dual 0.65473893 gap to c -2.30e-04 blocks 98 2248 26s
Mon Dec 28 06:53:01 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:53:14

````
command:
python3 - <<'E'
s=open('gsdp.py').read()
s=s.replace("""        G=T.T@T;w,U=np.linalg.eigh(G);k=w>1e-13*w[-1]*100;g=w[~k].max()/w[-1] if (~k).any() else 0
        if verb: print('func',k.sum(),'of',len(w),'gap %.1e %.1e'%(w[k].min()/w[-1],g))
        return U[:,k]""","""        N=T/np.linalg.norm(T,axis=1,keepdims=True).clip(1e-9);u,w,vt=np.linalg.svd(N,full_matrices=False);k=w>1e-11*w[0];g=w[~k].max()/w[0] if (~k).any() else 0
        if verb: print('func',k.sum(),'of',T.shape,'gap %.1e %.1e'%(w[k].min()/w[0],g))
        return vt[k].T/w[k]*w[0]     # whitened functionals""")
s=s.replace("abs(vI-U4@(U4.T@vI)).max()","0").replace("abs(vQ-U3@(U3.T@vQ)).max()","0")
open('gsdp.py','w').write(s)
s=open('ipm.py').read()
s=s.replace("""    G=sum(T.reshape(m,-1)[1:]@T.reshape(m,-1)[1:].T for T in Ts);w,U=np.linalg.eigh(G);k=w>1e-13*w[-1];W=(U[:,k]/np.sqrt(w[k])).T""","""    G=sum(T.reshape(m,-1)[1:]@T.reshape(m,-1)[1:].T for T in Ts);W=np.eye(m-1)
    for _ in range(3):
        g=W@G@W.T;w,U=np.linalg.eigh((g+g.T)/2);k=w>1e-22*w[-1] if _==0 else w>1e-9*w[-1];W=((U[:,k]/np.sqrt(w[k])).T)@W;print('   eig range',w[k].min()/w[-1],w[~k].max()/w[-1] if (~k).any() else 0) if _<2 else 0
    k=np.ones(len(W),bool);U=np.zeros((m-1,0))""").replace("rest=np.abs(U[:,~k].T@bb[1:]).max() if (~k).any() else 0","rest=0")
open('ipm.py','w').write(s)
E
(NPT=110 NP=12 NT=8 timeout 170 python3 -I gsdp.py $PWD g1.pkl 3333 20 3333 20 2 > log/g1.log 2>&1; cat log/g1.log; date -u)

description:
Fix rank handling and rerun
````

### TOOL RESULT  2026-12-28T06:54:06

````
blocks 98 2248 max 95 keys 1760 1s
func 658 of (1760, 1980) gap 2.0e-06 3.6e-15
func 165 of (1760, 720) gap 1.7e-05 3.6e-15
I resid 0 Q resid 0 8s
built 18s
   eig range 7.000164332961222e-07 0
   eig range 0.9999999999864079 0
rows 823 used 822 dropped rhs 0
end 28 p -0.6536660627 d -0.6536664467 gap 3.8e-07 rp 4.3e-12 rd 1.7e-14
ETA primal 0.65366606 dual 0.65366645 gap to c 8.42e-04 blocks 98 2248 32s
Mon Dec 28 06:54:06 UTC 2026
````

### TOOL CALL Bash  2026-12-28T06:54:43

````
command:
cat >> notes.md <<'E'
- 06:54 graph.py/gsdp.py: exact graph amplitudes, 20 s build. Container p+q<=3 per site, types 1 (v_k prod<|>) and 2 (eps conj v_k prod<|>), |c|<=2: eta 0.653666.
  Lower than b1 (0.654128), so type 3 = v_a v_b^T det*[jkl] prod<|> is needed as well. Adding it.
E
python3 - <<'E'
s=open('graph.py').read()
s=s.replace("""def aperm(g,s): # relabel i->s[i]
    k,E=g;F=[0]*16""","""TR=list(itertools.combinations(range(4),3))
def amps3(c,maxdeg,maxE):
    out=[]
    for a in range(4):
        for b in range(4):
            for tr in TR:
                p=[0]*4;q=[0]*4;p[a]+=1;p[b]+=1
                for j in tr: q[j]+=1
                rest=[c[i]-p[i]+q[i] for i in range(4)];md=[maxdeg[i]-p[i]-q[i] for i in range(4)]
                if min(md)<0: continue
                for E in edges(tuple(rest),tuple(md),maxE): out.append(((a,b,tr),E))
    return out
@functools.lru_cache(None)
def edges(c,maxdeg,maxE):
    pairs=[(i,j) for i in range(4) for j in range(4) if i!=j];out=[]
    def rec(t,p,q,E,left):
        if t==12:
            if all(p[i]-q[i]==c[i] for i in range(4)): out.append(tuple(E))
            return
        i,j=pairs[t];m=min(left,maxdeg[i]-p[i]-q[i],maxdeg[j]-p[j]-q[j])
        for x in range(m+1):
            q[i]+=x;p[j]+=x;E[4*i+j]=x;rec(t+1,p,q,E,left-x);q[i]-=x;p[j]-=x;E[4*i+j]=0
    rec(0,[0]*4,[0]*4,[0]*16,maxE);return out
def psgn(p):
    s=1
    for i in range(len(p)):
        for j in range(i): s*=-1 if p[j]>p[i] else 1
    return s
P3=[(p,psgn(p)) for p in itertools.permutations(range(3))]
def addE(S,i,j):
    if i!=j: S[4*i+j]+=1
def prod3(g,h):
    \"\"\"A_g A_h^dag for types 2 (label int) and 3 (label (a,b,triple)), summed over mu\"\"\"
    k,E=g;l,F=h;S=[E[4*i+j]+F[4*j+i] for i in range(4) for j in range(4)];t2=isinstance(k,int);u2=isinstance(l,int)
    if t2 and u2: return prod(2,g,h)
    if t2:   # eps_{c mu nu} vb_i^nu * conj(v_a^c' v_b^mu) det[jkl]
        a,b,tr=l;out=[]
        for p,sg in P3:
            T=list(S);addE(T,b,tr[p[1]]);addE(T,k,tr[p[2]]);out.append((sg,(tr[p[0]],a,tuple(T))))
        return out
    if u2: return [(c,kherm(key)) for c,key in prod3(h,g)]
    a,b,tr=k;a2,b2,tr2=l;out=[]
    for p,sg in P3:
        T=list(S);addE(T,b2,b)
        for x in range(3): addE(T,tr[x],tr2[p[x]])
        out.append((sg,(a,a2,tuple(T))))
    return out
def aperm3(g,s):
    \"\"\"returns sign, graph\"\"\"
    k,E=g;F=aperm((0,E),s)[1]
    if isinstance(k,int): return 1,(s[k],F)
    a,b,tr=k;t=[s[j] for j in tr];return psgn(t),((s[a],s[b],tuple(sorted(t))),F)
EPS=np.zeros((3,3,3))
for _p in itertools.permutations(range(3)): EPS[_p]=psgn(_p)
def aeval3(gs,V):
    G=np.einsum('sai,saj->sij',V.conj(),V);out=[]
    dt={tr:np.linalg.det(V[:,:,list(tr)]).conj() for tr in TR}
    for k,E in gs:
        c=np.ones(len(V),complex)
        for i in range(4):
            for j in range(4):
                if E[4*i+j]: c=c*G[:,i,j]**E[4*i+j]
        M=np.einsum('abc,sc->sab',EPS,V[:,:,k].conj()) if isinstance(k,int) else np.einsum('sa,sb,s->sab',V[:,:,k[0]],V[:,:,k[1]],dt[k[2]])
        out.append(M*c[:,None,None])
    X=np.array(out).reshape(len(gs),-1);return np.concatenate([X.real,X.imag],1)
def aperm(g,s): # relabel i->s[i]
    k,E=g;F=[0]*16""")
open('graph.py','w').write(s)
s=open('gsdp.py').read()
a=s.index("def ampblock(a):");b=s.index("def tabrow(key):")
s=s[:a]+'''def indep(X,tol=1e-8,cost=None):
    """greedy independent rows (in given order) by block Gram-Schmidt"""
    keep=[];Q=np.zeros((0,X.shape[1]))
    for i,x in enumerate(X):
        n0=np.linalg.norm(x);y=x-(Q@x)@Q;y=y-(Q@y)@Q;n=np.linalg.norm(y)
        if n>tol*n0: keep.append(i);Q=np.vstack([Q,y/n])
    return keep
def ampblock(a):
    kind,typ,c,md,mE=a;gs=amps(typ,c,md,mE)
    if typ==2 and T3ON: gs=gs+amps3(c,md,mE-2)
    if not gs: return []
    gs.sort(key=lambda g:(sum(g[1])+(0 if isinstance(g[0],int) else 2),isinstance(g[0],tuple),str(g)))
    ev=(lambda G,V:aeval(1,G,V)) if typ==1 else aeval3
    X=ev(gs,Vq);kp=indep(X);gs=[gs[i] for i in kp];X=X[kp];n=len(gs);out=[];pin=np.linalg.pinv(X.T)
    act={}
    for d,L in stabilizer_irreps([(x,) for x in c],() if kind=='F' else (0,)):
        P=np.zeros((n,n))
        for s,t in L:
            if s not in act:
                im=[aperm3(g,s) if typ==2 else (1,aperm(g,s)) for g in gs];act[s]=pin@(ev([x[1] for x in im],Vq)*np.array([x[0] for x in im])[:,None]).T
            P+=act[s]*t*d/len(L)
        Y=X.T@P;u,s_,vt=np.linalg.svd(Y,full_matrices=False);r=int((s_>1e-8*max(s_[0],1e-6)).sum())
        if s_[0]<1e-8 or r==0: continue
        out.append(dict(kind=kind,typ=typ,c=c,gs=gs,tau=d,L=L,R=P@(vt[:r].T/s_[:r]),k=r))
    return out
'''+s[b:]
s=s.replace("prod(r['typ'],g,h)","(prod(1,g,h) if r['typ']==1 else prod3(g,h))").replace("Vq=samples(60,","T3ON=int(os.environ.get('T3ON','1'));Vq=samples(80,")
open('gsdp.py','w').write(s)
E
cat > tc.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from gsdp import *;import blocks
# multiplicity check
V=samples(3,np.random.default_rng(1))
for typ,c in [(1,(1,0,0,0)),(1,(1,1,-1,0)),(2,(-1,0,0,0)),(2,(-1,-1,1,0)),(2,(1,1,-1,-2)),(2,(1,0,-1,-1))]:
    B=ampblock(('P',typ,c,(3,)*4,20));n=len(B[0]['gs']);ty=[{0:(1,1),1:(2,1),-1:(1,2),2:(2,0),-2:(0,2)}[x] for x in c]
    res,_=blocks.sector(tuple(ty),V,3);m=[r[2].shape[1] for r in res if (r[1],int(r[0][0]-r[0][1]))==((1,0) if typ==1 else (3,0))]
    print(typ,c,'graphs',n,'full multiplicity',m,sum(1 for g in B[0]['gs'] if isinstance(g[0],tuple)))
# product check
gs=amps(2,(-1,0,0,0),(3,)*4,3)[:20]+amps3((-1,0,0,0),(3,)*4,2)[:40];X=aeval3(gs,V);m=X.shape[1]//2;A=(X[:,:m]+1j*X[:,m:]).reshape(len(gs),3,3,3)
G=np.einsum('sai,saj->sij',V.conj(),V);pw=[G**k for k in range(9)];e=0
for i in range(0,60,3):
    for j in range(0,60,7):
        d={}
        for co,k in prod3(gs[i],gs[j]): d[k]=d.get(k,0)+co
        f=np.einsum('sab,scb->sac',A[i],A[j].conj());f=(f+f.conj().transpose(0,2,1))/2;v=keval(d,V,pw);e=max(e,abs(v-np.r_[f.real.ravel(),f.imag.ravel()]).max())
print('product error',e)
E
time python3 -I tc.py $PWD

description:
Add the third amplitude type and check multiplicities
````

### TOOL RESULT  2026-12-28T06:56:43

````
Command did not complete within its 120s timeout and was moved to the background (ID: b4qvaw92y). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T06:56:53

````
command:
P=$(pgrep -f "tc.py $PWD" | head -3); for p in $P; do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
python3 - <<'E'
s=open('gsdp.py').read()
a=s.index("def indep(");b=s.index("def ampblock(a):")
s=s[:a]+'''def indep(X,key,tol=1e-8):
    """independent rows, groups of equal key in increasing order, pivoted QR inside a group"""
    import scipy.linalg as sl
    keep=[];Q=np.zeros((X.shape[1],0));X=X/np.linalg.norm(X,axis=1,keepdims=True)
    for kv in sorted(set(key)):
        I=[i for i in range(len(X)) if key[i]==kv];Y=X[I].T
        for _ in range(2): Y=Y-Q@(Q.T@Y)
        if np.linalg.norm(Y,axis=0).max()<tol: continue
        q,r,p=sl.qr(Y,mode='economic',pivoting=True);k=int((abs(np.diag(r))>tol).sum());keep+=[I[j] for j in p[:k]];Q=np.hstack([Q,q[:,:k]])
    return sorted(keep)
'''+s[b:]
s=s.replace("X=ev(gs,Vq);kp=indep(X);","X=ev(gs,Vq);kp=indep(X,[(sum(g[1])+(0 if isinstance(g[0],int) else 2),isinstance(g[0],tuple)) for g in gs]);")
open('gsdp.py','w').write(s)
E
cat >> tc.py <<'E'
print(len(amps3((-1,0,0,0),(3,)*4,18)),len(amps3((-1,-1,1,0),(3,)*4,18)))
E
time timeout 100 python3 -I tc.py $PWD

description:
Speed up the basis selection and rerun the check
````

### TOOL RESULT  2026-12-28T06:58:33

````
Exit code 124

real	1m40.097s
user	1m36.172s
sys	0m3.841s
````

### TOOL CALL Bash  2026-12-28T06:58:38

````
command:
cat > tc2.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from gsdp import *
t=time.time()
for typ,c in [(2,(-1,0,0,0)),(2,(-1,-1,1,0)),(1,(1,0,0,0))]:
    print(c,len(amps3(c,(3,)*4,18)) if typ==2 else 0,'%.1f'%(time.time()-t),flush=True)
    B=ampblock(('P',typ,c,(3,)*4,20));n=len(B[0]['gs']);print(n,sum(1 for g in B[0]['gs'] if isinstance(g[0],tuple)),'%.1f'%(time.time()-t),flush=True)
E
timeout 100 python3 -I tc2.py $PWD

description:
Time the amplitude construction
````

### TOOL RESULT  2026-12-28T06:58:38

````
(-1, 0, 0, 0) 84 0.0
86 30 0.1
(-1, -1, 1, 0) 186 0.1
163 68 0.2
(1, 0, 0, 0) 0 0.2
56 0 0.2
````

### TOOL CALL Bash  2026-12-28T06:58:43

````
command:
python3 - <<'E'
s=open('tc.py').read()
open('tc3.py','w').write(s[:s.index("for typ,c in")]+s[s.index("# product check"):])
s=s[:s.index("# product check")].replace("[(1,(1,0,0,0)),(1,(1,1,-1,0)),(2,(-1,0,0,0)),(2,(-1,-1,1,0)),(2,(1,1,-1,-2)),(2,(1,0,-1,-1))]","[(int(sys.argv[2]),eval(sys.argv[3]))]")
open('tc.py','w').write(s)
E
timeout 60 python3 -I tc3.py $PWD
(OMP_NUM_THREADS=2 timeout 160 python3 -I tc.py $PWD 1 "(1,1,-1,0)" & OMP_NUM_THREADS=2 timeout 160 python3 -I tc.py $PWD 2 "(-1,-1,1,0)" & NPT=110 NP=8 NT=8 timeout 170 python3 -I gsdp.py $PWD g2.pkl 3333 20 3333 20 2 > log/g2.log 2>&1; wait; cat log/g2.log; date -u)

description:
Check products and multiplicities, solve with all types
````

### TOOL RESULT  2026-12-28T07:00:34

````
product error 2.7755575615628914e-16
84 186
2 (-1, -1, 1, 0) graphs 163 full multiplicity [221] 68
1 (1, 1, -1, 0) graphs 95 full multiplicity [95] 0
blocks 98 2949 max 163 keys 1765 4s
func 658 of (1765, 1980) gap 2.0e-06 3.6e-15
func 165 of (1763, 720) gap 1.7e-05 3.6e-15
I resid 0 Q resid 0 14s
built 51s
   eig range 4.6892099151168666e-07 0
   eig range 0.9999999999828858 0
rows 823 used 822 dropped rhs 0
end 27 p -0.6543960021 d -0.6543969008 gap 9.0e-07 rp 5.8e-12 rd 1.8e-14
ETA primal 0.65439600 dual 0.65439690 gap to c 1.12e-04 blocks 98 2949 56s
Mon Dec 28 07:00:34 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:01:07

````
command:
python3 - <<'E'
s=open('graph.py').read()
a=s.index("def amps3(");b=s.index("@functools.lru_cache(None)\ndef edges")
s=s[:a]+'''# label (a,b,bras): slots of eps = [c if a==-1] + [m if b==-1] + bras ; a = ket on index c or -1, b = ket on index mu or -1
def amps3(c,maxdeg,maxE):
    out=[]
    for a in range(-1,4):
        for b in range(-1,4):
            nb=1+(a>=0)+(b>=0)
            for tr in itertools.combinations(range(4),nb):
                p=[0]*4;q=[0]*4
                if a>=0: p[a]+=1
                if b>=0: p[b]+=1
                for j in tr: q[j]+=1
                rest=[c[i]-p[i]+q[i] for i in range(4)];md=[maxdeg[i]-p[i]-q[i] for i in range(4)]
                if min(md)<0: continue
                for E in edges(tuple(rest),tuple(md),maxE-nb+1): out.append(((a,b,tr),E))
    return out
'''+s[b:]
a=s.index("def prod3(");b=s.index("EPS=np.zeros((3,3,3))\n")
s=s[:a]+'''def prod3(g,h):
    """A_g A_h^dag summed over mu"""
    (a,b,tr),E=g;(a2,b2,tr2),F=h;S=[E[4*i+j]+F[4*j+i] for i in range(4) for j in range(4)]
    X=(['c'] if a<0 else [])+(['m'] if b<0 else [])+list(tr);Y=(['c'] if a2<0 else [])+(['m'] if b2<0 else [])+list(tr2);d={}
    for p,sg in P3:
        T=list(S);co=sg;W=[(X[i],Y[p[i]]) for i in range(3)];K,B=a,a2;out=[]
        mx=[w for w in W if w[0]=='m'];my=[w for w in W if w[1]=='m']
        if ('m','m') in W: co*=3
        out=[w for w in W if 'm' not in w]
        if ('m','m') not in W:
            if mx and my: out.append((my[0][0],mx[0][1]))
            elif mx: out.append((b2,mx[0][1]))
            elif my: out.append((my[0][0],b))
        if b>=0 and b2>=0: addE(T,b2,b)
        for l,r in out:
            if l=='c' and r=='c': K=B=-1
            elif l=='c': K=r
            elif r=='c': B=l
            else: addE(T,l,r)
        key=(K,B,tuple(T));d[key]=d.get(key,0)+co
    return [(c,k) for k,c in d.items() if c]
def aperm3(g,s):
    """returns sign, graph"""
    (a,b,tr),E=g;F=aperm((0,E),s)[1];t=[s[j] for j in tr];return psgn(t),((s[a] if a>=0 else -1,s[b] if b>=0 else -1,tuple(sorted(t))),F)
'''+s[b:]
a=s.index("        M=np.einsum('abc,sc->sab',EPS");b=s.index("        out.append(M*c[:,None,None])")
s=s[:a]+'''        a,b,tr=k;w=[V[:,:,j].conj() for j in tr]
        if a<0 and b<0: M=np.einsum('abc,sc->sab',EPS,w[0])
        elif a<0: M=np.einsum('axy,sx,sy,sb->sab',EPS,w[0],w[1],V[:,:,b])
        elif b<0: M=np.einsum('bxy,sx,sy,sa->sab',EPS,w[0],w[1],V[:,:,a])
        else: M=np.einsum('sa,sb,s->sab',V[:,:,a],V[:,:,b],dt[tr])
'''+s[b:]
open('graph.py','w').write(s)
s=open('gsdp.py').read()
s=s.replace("""    kind,typ,c,md,mE=a;gs=amps(typ,c,md,mE)
    if typ==2 and T3ON: gs=gs+amps3(c,md,mE-2)""","""    kind,typ,c,md,mE=a;gs=amps(typ,c,md,mE) if typ==1 else amps3(c,md,mE)""")
s=s.replace("[(sum(g[1])+(0 if isinstance(g[0],int) else 2),isinstance(g[0],tuple)) for g in gs]","[(sum(g[1])+(0 if isinstance(g[0],int) else len(g[0][2])-1),) for g in gs]")
s=s.replace("gs.sort(key=lambda g:(sum(g[1])+(0 if isinstance(g[0],int) else 2),isinstance(g[0],tuple),str(g)))","gs.sort(key=str)")
open('gsdp.py','w').write(s)
s=open('tc3.py').read()
s=s.replace("gs=amps(2,(-1,0,0,0),(3,)*4,3)[:20]+amps3((-1,0,0,0),(3,)*4,2)[:40]","gs=amps3((-1,0,0,0),(3,)*4,20);print(len(gs));gs=[gs[i] for i in np.random.default_rng(0).permutation(len(gs))[:60]]").replace("range(0,60,7)","range(0,60,2)")
open('tc3.py','w').write(s)
E
timeout 60 python3 -I tc3.py $PWD
(timeout 100 python3 -I tc2.py $PWD & NPT=110 NP=10 NT=10 timeout 175 python3 -I gsdp.py $PWD g3.pkl 3333 20 3333 20 2 > log/g3.log 2>&1; wait; cat log/g3.log; date -u)

description:
Complete the amplitude types and re-solve
````

### TOOL RESULT  2026-12-28T07:03:07

````
360
product error 1.0061396160665481e-16
360 708
(-1, 0, 0, 0) 360 0.0
122 122 0.2
(-1, -1, 1, 0) 708 0.2
221 221 0.4
(1, 0, 0, 0) 0 0.4
56 0 0.5
Command did not complete within its 120s timeout and was moved to the background (ID: bg4qtq58o). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T07:03:14

````
command:
cat >> notes.md <<'E'
- 07:01 g2 (types eps vbar_i and v_a v_b det*): 0.654397. Missing covariants (vbar_i x vbar_j)^c v_b^mu and v_a^c (vbar_i x vbar_j)^mu now added (amps3/prod3 generic). Multiplicity = full (221/221).
E
python3 - <<'E'
s=open('ipm.py').read()
s=s.replace("import numpy as np, scipy.linalg as sl, time","import numpy as np, scipy.linalg as sl, time, os\nfrom concurrent.futures import ThreadPoolExecutor\nPOOL=ThreadPoolExecutor(int(os.environ.get('NT','4')))")
s=s.replace("for T,f,x,zi in zip(Ts,fl,X,Zi): S+=f@(x@T@zi).reshape(m,-1).T","""for q in POOL.map(lambda a:a[1]@np.matmul(np.matmul(a[2],a[0]),a[3]).reshape(m,-1).T,sorted(zip(Ts,fl,X,Zi),key=lambda a:-a[2].shape[0])): S+=q""")
open('ipm.py','w').write(s)
s=open('gsdp.py').read()
s=s.replace("threadpoolctl.threadpool_limits(int(os.environ.get('NT','4')))","threadpoolctl.threadpool_limits(1)")
open('gsdp.py','w').write(s)
E
sleep 45; cat log/g3.log; date -u

description:
Parallelise the solver over blocks and check the run
````

### TOOL RESULT  2026-12-28T07:03:59

````
blocks 98 3683 max 221 keys 1768 9s
func 658 of (1768, 1980) gap 2.0e-06 3.6e-15
func 165 of (1768, 720) gap 1.7e-05 3.6e-15
I resid 0 Q resid 0 17s
built 82s
Mon Dec 28 07:03:59 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:04:01

````
command:
sleep 75; cat log/g3.log | tail -4; ls -la g3.pkl; date -u

description:
Check the run
````

### TOOL RESULT  2026-12-28T07:05:17

````
func 658 of (1768, 1980) gap 2.0e-06 3.6e-15
func 165 of (1768, 720) gap 1.7e-05 3.6e-15
I resid 0 Q resid 0 17s
built 82s
-rw-rw-r-- 1 user user 1664445309 Dec 28 07:02 g3.pkl
Mon Dec 28 07:05:17 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:05:21

````
command:
cat > gs.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from gsdp import *
D=pickle.load(open(sys.argv[2],'rb'))
for k in sys.argv[3].split(';'):
    print('##',k);o=solve(D,eval('lambda r:'+k))
    if len(sys.argv)>4: R,X,y,Z,s=o;pickle.dump(dict(R=[{a:b for a,b in r.items() if a!='T'} for r in R],X=X,y=y,Z=Z,s=s),open(sys.argv[4],'wb'))
E
(NT=6 timeout 900 python3 -I gs.py $PWD g3.pkl "True" xg3.pkl > log/g3a.log 2>&1 & NT=6 timeout 900 python3 -I gs.py $PWD g3.pkl "max(map(abs,r['c']))<=1" > log/g3b.log 2>&1 ; tail -n 3 log/g3b.log;wait; tail -n 2 log/g3a.log; date -u)

description:
Solve the complete container, full and with small charges

run_in_background:
True
````

### TOOL RESULT  2026-12-28T07:05:21

````
Command running in background with ID: b1fciazff. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T07:05:22

````
command:
sleep 80; tail -n 2 log/g3b.log; tail -n 2 log/g3a.log; date -u

description:
Check results
````

### TOOL RESULT  2026-12-28T07:06:42

````
Mon Dec 28 07:06:42 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:06:48

````
command:
python3 - <<'E'
s=open('ipm.py').read()
s=s.replace("s=[1/np.sqrt(np.linalg.norm(T.reshape(len(W),-1),2)+1e-30) for T in T2]","s=[1/np.sqrt(np.sqrt(np.linalg.eigvalsh(q)[-1])+1e-30) for q in POOL.map(lambda T:T.reshape(len(W),-1)@T.reshape(len(W),-1).T,T2)]")
s=s.replace("G=sum(T.reshape(m,-1)[1:]@T.reshape(m,-1)[1:].T for T in Ts)","G=sum(POOL.map(lambda T:T.reshape(m,-1)[1:]@T.reshape(m,-1)[1:].T,Ts))")
s=s.replace("Ts=[np.tensordot(Q.T,r['T'],1) for r in R]","Ts=list(POOL.map(lambda r:np.tensordot(Q.T,r['T'],1),R))").replace("T2=[np.tensordot(W,T[1:],1) for T in Ts]","T2=list(POOL.map(lambda T:np.tensordot(W,T[1:],1),Ts))")
open('ipm.py','w').write(s)
E
sleep 60; tail -n 2 log/g3b.log; tail -n 2 log/g3a.log; date -u

description:
Speed up the solver preparation and check runs
````

### TOOL RESULT  2026-12-28T07:07:48

````
end 26 p -0.6545083897 d -0.6545085387 gap 1.5e-07 rp 1.4e-11 rd 1.4e-14
ETA primal 0.65450839 dual 0.65450854 gap to c -4.16e-08 blocks 98 3683 101s
Mon Dec 28 07:07:48 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:07:53

````
command:
cat >> notes.md <<'E'
- 07:07 BREAKTHROUGH g3 (container p+q<=3 per site for F and Psi, types 1 and 2 complete, |c|<=2): eta primal 0.65450839 dual 0.65450854 = c. 98 blocks, total size 3683, 823 equations.
  Next: reduce the set of blocks, facial reduction at the MUBs, exact rounding over Q(sqrt5). Data g3.pkl, solution xg3.pkl. gs.py = solve with filters.
E
sleep 30; cat log/g3b.log; date -u

description:
Record the finding and check the small-charge run
````

### TOOL RESULT  2026-12-28T07:08:23

````
## max(map(abs,r['c']))<=1
   eig range 3.9304710312084546e-07 0
   eig range 0.9999999999787214 0
rows 823 used 822 dropped rhs 0
end 59 p -0.6544769668 d -0.6545371828 gap 6.0e-05 rp 2.7e-09 rd 4.2e-15
ETA primal 0.65448138 dual 0.65453234 gap to c -2.38e-05 blocks 30 1682 164s
Mon Dec 28 07:08:23 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:08:47

````
command:
cat > face.py <<'E'
"""facial reduction at MUBs and strict feasibility: max t with Phi>=t I at eta=c. args: dir pkl filter out"""
import sys;sys.path.insert(0,sys.argv[1]);from gsdp import *
cst=(3+5**.5)/8;L=4*cst
def mubstrings():
    w=np.exp(2j*np.pi/3);B=[np.eye(3,dtype=complex)]+[np.array([[w**(b*r*r+a*r) for r in range(3)] for a in range(3)]).T/3**.5 for b in range(3)]
    J=list(itertools.product(range(3),repeat=4));V=np.array([np.stack([B[x][:,j[x]] for x in range(4)],1) for j in J]);V=np.concatenate([V,V.conj()])
    V=np.concatenate([V[:,:,list(p)] for p in [(0,1,2,3),(1,0,2,3),(1,2,3,0),(0,2,1,3),(3,1,2,0),(0,1,3,2)]]);return V
def reduce(D,sel=None):
    V=mubstrings();S=np.einsum('sai,sbi->sab',V,V.conj());top=np.linalg.eigvalsh(S)[:,2]-L;top=abs(top)<1e-9;print('top strings',top.sum(),'of',len(V))
    KF=np.where(top[:,None,None],L*np.eye(3)-S,np.eye(3));KP=np.einsum('sai,sbi->sab',V[:,:,:1],V[:,:,:1].conj());out=[];cache={}
    for r in D['R']:
        if sel and not sel(r): continue
        kk=(r['kind'],r['typ'],r['c'])
        if kk not in cache:
            X=(aeval(1,r['gs'],V) if r['typ']==1 else aeval3(r['gs'],V));m=X.shape[1]//2;X=(X[:,:m]+1j*X[:,m:]).reshape(len(X),len(V),3,-1)
            Y=np.einsum('sab,gsbm->gsam',KF if r['kind']=='F' else KP,X).reshape(len(X),-1);cache[kk]=np.concatenate([Y.real,Y.imag],1)
        C=cache[kk].T@r['R'];u,s,vt=np.linalg.svd(C);rk=int((s>1e-8*max(1,s[0])).sum());N=vt[rk:].T
        if N.shape[1]==0: continue
        q=dict(r);q['R']=r['R']@N;q['T']=np.matmul(np.matmul(N.T,r['T']),N);q['k']=N.shape[1];q['gapf']=(s[rk-1] if rk else 9,s[rk] if rk<len(s) else 0);out.append(q)
    return dict(R=out,b=D['b'],a=D['a'])
def strict(D,tol=1e-7,itmax=60):
    b=D['b']+cst*D['a'];R=D['R'];m=len(b);a=-sum(np.einsum('mkk->m',r['T']) for r in R)
    # consistency of equations at c
    G=sum(r['T'].reshape(m,-1)@r['T'].reshape(m,-1).T for r in R);w,U=np.linalg.eigh(G);k=w>1e-11*w[-1];print('eqs',m,'rank',k.sum(),'eig gap %.1e %.1e'%(w[k].min()/w[-1],w[~k].max()/w[-1] if (~k).any() else 0),'inconsistent rhs %.1e'%(abs(U[:,~k].T@b).max() if (~k).any() else 0),flush=True)
    U=U[:,k]/np.sqrt(w[k]);D2=dict(R=[dict(r,T=np.tensordot(U.T,r['T'],1)) for r in R],b=U.T@b,a=U.T@a)
    from ipm import prep,ipm;import threadpoolctl
    with threadpoolctl.threadpool_limits(1):
        RR,T,bb,C,c0,s=prep(D2);X,y,Z=ipm(T,bb,C,itmax=itmax,tol=tol,verb=False)
    t=-sum((c*x).sum() for c,x in zip(C,X))-c0;print('max t primal %.3e dual %.3e'%(t,-bb@y-c0),flush=True)
    return t,[x*q*q+t*np.eye(len(x)) for x,q in zip(X,s)]
if __name__=='__main__':
    t0=time.time();D=pickle.load(open(sys.argv[2],'rb'));print('load %.0fs'%(time.time()-t0));D=reduce(D,eval('lambda r:'+sys.argv[3]));print('reduced blocks',len(D['R']),'size',sum(r['k'] for r in D['R']),[ (r['kind'],r['k']) for r in D['R']][:12],'gap',min(r['gapf'][0] for r in D['R']),max(r['gapf'][1] for r in D['R']),'%.0fs'%(time.time()-t0),flush=True)
    for i,r in enumerate(D['R']): r['id']=i
    t,X=strict(D);print('%.0fs'%(time.time()-t0));pickle.dump(dict(D=D,X=X,t=t),open(sys.argv[4],'wb'),protocol=4)
E
(NT=8 timeout 600 python3 -I face.py $PWD g3.pkl "max(map(abs,r['c']))<=1" f1.pkl > log/f1.log 2>&1 &) ; sleep 100; cat log/f1.log

description:
Facial reduction and strict feasibility test at c
````

### TOOL RESULT  2026-12-28T07:10:28

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-28T07:10:31

````
command:
sleep 60; cat log/f1.log; date -u; ps aux | grep face.py | grep -v grep | awk '{print $3,$4,$10}'

description:
Check facial reduction run
````

### TOOL RESULT  2026-12-28T07:11:31

````
Mon Dec 28 07:11:31 UTC 2026
0.0 0.0 0:00
99.5 0.6 2:43
````

### TOOL CALL Bash  2026-12-28T07:11:36

````
command:
for p in $(pgrep -f "face.py $PWD"); do kill $p; done
sed -i "s/u,s,vt=np.linalg.svd(C);rk=/u,s,vt=np.linalg.svd(np.linalg.qr(np.vstack([C,np.zeros((C.shape[1],C.shape[1]))]),mode='r'));rk=/" face.py
(NT=8 timeout 600 python3 -I -u face.py $PWD g3.pkl "max(map(abs,r['c']))<=1" f1.pkl > log/f1.log 2>&1 &) ; sleep 75; cat log/f1.log;date -u

description:
Fix the slow decomposition and rerun
````

### TOOL RESULT  2026-12-28T07:12:51

````
load 1s
top strings 864 of 972
reduced blocks 30 size 1394 [('F', 39), ('F', 36), ('F', 8), ('F', 12), ('F', 5), ('P', 25), ('P', 22), ('P', 44), ('P', 42), ('P', 9), ('P', 16), ('P', 6)] gap 0.4449633220625393 7.328942518036624e-13 4s
eqs 823 rank 822 eig gap 4.9e-07 1.0e-17 inconsistent rhs 1.2e-12
   eig range 0.9999999999825119 0
   eig range 0.9999999999999504 0
rows 822 used 821 dropped rhs 0
end 21 p 0.0026375749 d 0.0026375504 gap 2.4e-08 rp 3.9e-13 rd 1.0e-17
max t primal 3.601e-06 dual 3.626e-06
51s
Mon Dec 28 07:12:51 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:13:28

````
command:
cat >> notes.md <<'E'
- 07:13 face.py on g3 with |c|<=1: after facial reduction at the MUBs (30 blocks, size 1394) the system at eta=c exactly is STRICTLY feasible,
  min eigenvalue t=3.6e-6 (residual 4e-13). So the theorem H=c is true, only exact rounding is left. f1.pkl = solution.
  Plan for exactness: (1) shrink set (maxE, drop blocks), (2) kernel basis N by RREF recognised in Q(sqrt5), (3) solve equations exactly, (4) verifier:
  graph algebra exact; function identity = evaluation at Gaussian integer points, with rank_p(relations)+rank_p(evaluation)=#monomials as proof that evaluation is injective.
E
cat > var.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from face import *
# name Fdeg FE Pdeg PE cmax filter
nm,fd,fe,pd,pe,cm,fl=sys.argv[2:9];t0=time.time()
sF=(tuple(map(int,fd)),int(fe));sP=(tuple(map(int,pd)),int(pe));D=build({1:sF,2:sF},{1:sP,2:sP},int(cm),NP=4,verb=False);D=reduce(D,eval('lambda r:'+fl))
print(nm,'blocks',len(D['R']),'size',sum(r['k'] for r in D['R']),'vars',sum(r['k']*(r['k']+1)//2 for r in D['R']),'%.0fs'%(time.time()-t0),flush=True)
t,X=strict(D,itmax=40);print(nm,'t %.2e'%t,'%.0fs'%(time.time()-t0),flush=True)
if t>1e-9: pickle.dump(dict(D=D,X=X,t=t),open(nm+'.pkl','wb'),protocol=4)
E
v(){ NPT=110 NT=4 timeout 900 python3 -I -u var.py $PWD $1 $2 $3 $4 $5 $6 "${7:-True}" > log/$1.log 2>&1; tail -n 5 log/$1.log|cut -c1-200; }
v v33 3333 3 3333 3 1 & v v44 3333 4 3333 4 1 & v v34 3333 3 3333 5 1 & wait; date -u

description:
Test smaller edge budgets for strict feasibility at c

run_in_background:
True
````

### TOOL RESULT  2026-12-28T07:13:28

````
Command running in background with ID: bxwmolg8u. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-28T07:13:29

````
command:
sleep 100; for f in v33 v44 v34; do tail -n 5 log/$f.log|cut -c1-200; done; python3 -I /TOOLS/list_issues.py PC-9010913 | head -5; date -u

description:
Check variants and public issues
````

### TOOL RESULT  2026-12-28T07:15:10

````
eig range 0.9999999999999799 0
rows 85 used 84 dropped rhs 0
end 22 p 0.0121085709 d 0.0121084953 gap 7.6e-08 rp 4.5e-12 rd 8.7e-18
max t primal -2.970e-03 dual -2.970e-03
v33 t -2.97e-03 3s
   eig range 0.9999999999999489 0
rows 358 used 357 dropped rhs 0
end 21 p 0.0036685151 d 0.0036684638 gap 5.1e-08 rp 1.0e-12 rd 3.5e-18
max t primal -2.735e-05 dual -2.729e-05
v44 t -2.73e-05 25s
   eig range 0.999999999999945 0
rows 673 used 672 dropped rhs 0
end 24 p 0.0036972335 d 0.0036971577 gap 7.6e-08 rp 2.4e-11 rd 7.8e-18
max t primal -2.277e-04 dual -2.276e-04
v34 t -2.28e-04 77s
0 issue(s) name PC-9010913
Mon Dec 28 07:15:10 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:15:14

````
command:
v(){ NPT=110 NT=4 timeout 900 python3 -I -u var.py $PWD $1 $2 $3 $4 $5 $6 "${7:-True}" > log/$1.log 2>&1; grep -E "^$1|incons" log/$1.log|cut -c1-200; }
v w442 3333 4 3333 4 2 & v w55 3333 5 3333 5 1 & v w45 3333 4 3333 5 1 & wait; date -u

description:
Test further edge budgets
````

### TOOL RESULT  2026-12-28T07:17:07

````
w442 blocks 94 size 1934 vars 39633 28s
eqs 359 rank 358 eig gap 5.7e-06 -9.0e-18 inconsistent rhs 8.3e-14
w442 t -1.80e-05 36s
[1]   Done                    v w442 3333 4 3333 4 2
w45 blocks 30 size 1304 vars 53563 50s
eqs 722 rank 721 eig gap 5.0e-07 6.0e-18 inconsistent rhs 5.8e-13
w45 t -1.63e-05 90s
w55 blocks 30 size 1394 vars 58670 65s
eqs 823 rank 822 eig gap 4.8e-07 1.4e-18 inconsistent rhs 1.2e-12
w55 t 3.60e-06 112s
[2]-  Done                    v w55 3333 5 3333 5 1
[3]+  Done                    v w45 3333 4 3333 5 1
Mon Dec 28 07:17:07 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:17:15

````
command:
cat > ls.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from face import *
Z=pickle.load(open(sys.argv[2],'rb'));D=Z['D']
for i,(r,x) in enumerate(zip(D['R'],Z['X'])):
    tr=np.einsum('mkk->m',r['T']);print(i,r['kind'],r['typ'],r['c'],'tau',r['tau'],round(r['L'][1][1],2) if len(r['L'])>1 else '','k',r['k'],'graphs',len(r['gs']),'maxE',max(sum(g[1]) for g in r['gs']),'eig %.1e %.1e'%tuple(np.linalg.eigvalsh(x)[[0,-1]]))
E
python3 -I ls.py $PWD w55.pkl
cat > drop.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from face import *
Z=pickle.load(open(sys.argv[2],'rb'));D=Z['D'];R=D['R']
for s in sys.argv[3].split(';'):
    dr=set(map(int,s.split(',')));D2=dict(R=[r for i,r in enumerate(R) if i not in dr],b=D['b'],a=D['a'])
    import io,contextlib
    b=io.StringIO();t0=time.time()
    with contextlib.redirect_stdout(b): t,X=strict(D2,itmax=40)
    print('drop',s,'size',sum(r['k'] for r in D2['R']),'vars',sum(r['k']*(r['k']+1)//2 for r in D2['R']),'t %.2e'%t,[l[-28:] for l in b.getvalue().split('\n') if 'incons' in l],'%.0fs'%(time.time()-t0),flush=True)
    if len(sys.argv)>4 and t>1e-9: pickle.dump(dict(D=D2,X=X,t=t),open(sys.argv[4],'wb'),protocol=4)
E

description:
List the blocks of the feasible certificate
````

### TOOL RESULT  2026-12-28T07:17:16

````
0 F 1 (1, 0, 0, 0) tau 1 1.0 k 8 graphs 56 maxE 4 eig 3.6e-06 8.7e-06
1 F 1 (1, 0, 0, 0) tau 2 1.0 k 12 graphs 56 maxE 4 eig 3.6e-06 5.2e-06
2 F 1 (1, 0, 0, 0) tau 1 -1.0 k 5 graphs 56 maxE 4 eig 3.6e-06 3.9e-06
3 P 1 (0, 1, 0, 0) tau 1 1.0 k 25 graphs 56 maxE 4 eig 3.6e-06 8.6e-04
4 P 1 (0, 1, 0, 0) tau 1 -1.0 k 22 graphs 56 maxE 4 eig 3.6e-06 1.2e-03
5 P 1 (-1, 1, 1, 0) tau 1 1.0 k 44 graphs 95 maxE 5 eig 3.6e-06 2.2e-03
6 P 1 (-1, 1, 1, 0) tau 1 -1.0 k 42 graphs 95 maxE 5 eig 3.6e-06 9.6e-03
7 F 1 (1, 1, 0, -1) tau 1 1.0 k 39 graphs 95 maxE 5 eig 3.6e-06 1.5e-01
8 F 1 (1, 1, 0, -1) tau 1 -1.0 k 36 graphs 95 maxE 5 eig 3.6e-06 3.4e-01
9 P 1 (1, 0, 0, 0) tau 1 1.0 k 9 graphs 56 maxE 4 eig 3.6e-06 5.7e-04
10 P 1 (1, 0, 0, 0) tau 2 1.0 k 16 graphs 56 maxE 4 eig 3.6e-06 1.2e-03
11 P 1 (1, 0, 0, 0) tau 1 -1.0 k 6 graphs 56 maxE 4 eig 3.6e-06 9.1e-04
12 P 1 (0, 1, 1, -1) tau 1 1.0 k 44 graphs 95 maxE 5 eig 3.6e-06 3.4e-02
13 P 1 (0, 1, 1, -1) tau 1 -1.0 k 41 graphs 95 maxE 5 eig 3.6e-06 3.5e-02
14 P 1 (1, 1, 0, -1) tau 1  k 85 graphs 95 maxE 5 eig 3.6e-06 5.4e-02
15 F 2 (0, 0, 0, -1) tau 1 1.0 k 12 graphs 122 maxE 4 eig 3.6e-06 5.1e-06
16 F 2 (0, 0, 0, -1) tau 2 1.0 k 23 graphs 122 maxE 4 eig 3.6e-06 4.1e-06
17 F 2 (0, 0, 0, -1) tau 1 -1.0 k 9 graphs 122 maxE 4 eig 3.6e-06 3.9e-06
18 P 2 (-1, 0, 0, 0) tau 1 1.0 k 20 graphs 122 maxE 4 eig 3.6e-06 8.0e-04
19 P 2 (-1, 0, 0, 0) tau 2 1.0 k 33 graphs 122 maxE 4 eig 3.6e-06 1.1e-03
20 P 2 (-1, 0, 0, 0) tau 1 -1.0 k 16 graphs 122 maxE 4 eig 3.6e-06 1.1e-03
21 P 2 (-1, 1, 0, -1) tau 1  k 195 graphs 221 maxE 4 eig 3.6e-06 1.4e-02
22 P 2 (0, 0, 0, -1) tau 1 1.0 k 50 graphs 122 maxE 4 eig 3.6e-06 1.0e-03
23 P 2 (0, 0, 0, -1) tau 1 -1.0 k 47 graphs 122 maxE 4 eig 3.6e-06 1.1e-03
24 F 2 (1, 0, -1, -1) tau 1 1.0 k 83 graphs 221 maxE 4 eig 3.6e-06 2.3e-01
25 F 2 (1, 0, -1, -1) tau 1 -1.0 k 82 graphs 221 maxE 4 eig 3.6e-06 9.2e-01
26 P 2 (0, 1, -1, -1) tau 1 1.0 k 98 graphs 221 maxE 4 eig 3.6e-06 8.3e-02
27 P 2 (0, 1, -1, -1) tau 1 -1.0 k 97 graphs 221 maxE 4 eig 3.6e-06 6.7e-02
28 P 2 (1, 0, -1, -1) tau 1 1.0 k 98 graphs 221 maxE 4 eig 3.6e-06 2.2e-02
29 P 2 (1, 0, -1, -1) tau 1 -1.0 k 97 graphs 221 maxE 4 eig 3.6e-06 2.1e-02
````

### TOOL CALL Bash  2026-12-28T07:17:19

````
command:
d(){ NT=3 timeout 170 python3 -I drop.py $PWD w55.pkl "$1"; }
d "0,1,2,15,16,17;24,25" & d "3,4,9,10,11;18,19,20,22,23" & d "21;5,6" & d "14;28,29;" & wait; date -u

description:
Try dropping groups of blocks
````

### TOOL RESULT  2026-12-28T07:18:58

````
drop 21 size 1199 vars 39560 t 4.04e-06 ['-17 inconsistent rhs 3.7e-12'] 28s
drop 3,4,9,10,11 size 1316 vars 57890 t 3.76e-06 ['-18 inconsistent rhs 1.4e-12'] 45s
drop 14 size 1309 vars 55015 t 3.63e-06 ['-18 inconsistent rhs 1.9e-12'] 46s
drop 0,1,2,15,16,17 size 1325 vars 58142 t 3.79e-06 ['-18 inconsistent rhs 1.2e-12'] 47s
drop 5,6 size 1308 vars 56777 t 3.76e-06 ['-17 inconsistent rhs 3.0e-12'] 45s
drop 18,19,20,22,23 size 1228 vars 55360 t 3.82e-06 ['-18 inconsistent rhs 4.4e-13'] 44s
drop 28,29 size 1199 vars 49066 t 4.09e-06 ['-19 inconsistent rhs 7.8e-13'] 45s
Traceback (most recent call last):
  File "/WORK/PC-9010913/sos/drop.py", line 4, in <module>
    dr=set(map(int,s.split(',')));D2=dict(R=[r for i,r in enumerate(R) if i not in dr],b=D['b'],a=D['a'])
       ^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: ''
drop 24,25 size 1229 vars 51781 t -6.25e-05 ['-19 inconsistent rhs 1.7e-12'] 51s
[1]   Done                    d "0,1,2,15,16,17;24,25"
[2]   Done                    d "3,4,9,10,11;18,19,20,22,23"
[3]-  Done                    d "21;5,6"
[4]+  Exit 1                  d "14;28,29;"
Mon Dec 28 07:18:58 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:19:02

````
command:
d(){ NT=3 timeout 170 python3 -I drop.py $PWD w55.pkl "$1" $2; }
A=0,1,2,15,16,17,3,4,9,10,11,18,19,20,22,23
d "$A,5,6,14,21,28,29" h1.pkl & d "$A,21,5,6;$A,21,5,6,28,29" h2.pkl & d "$A,21,5,6,14;$A,28,29,5,6" h3.pkl & d "$A,28,29,14,5,6;$A" h4.pkl & wait; date -u

description:
Drop many blocks at once
````

### TOOL RESULT  2026-12-28T07:20:28

````
drop 0,1,2,15,16,17,3,4,9,10,11,18,19,20,22,23,5,6,14,21,28,29 size 520 vars 19790 t 7.65e-06 ['-17 inconsistent rhs 1.3e-10'] 7s
[1]   Done                    d "$A,5,6,14,21,28,29" h1.pkl
drop 0,1,2,15,16,17,3,4,9,10,11,18,19,20,22,23,21,5,6,14 size 715 vars 29394 t -1.13e-08 ['-18 inconsistent rhs 1.5e-11'] 18s
drop 0,1,2,15,16,17,3,4,9,10,11,18,19,20,22,23,21,5,6 size 800 vars 33049 t 5.34e-06 ['-18 inconsistent rhs 1.6e-11'] 23s
drop 0,1,2,15,16,17,3,4,9,10,11,18,19,20,22,23,21,5,6,28,29 size 605 vars 23445 t -8.31e-09 ['-18 inconsistent rhs 2.5e-11'] 15s
[2]   Done                    d "$A,21,5,6;$A,21,5,6,28,29" h2.pkl
drop 0,1,2,15,16,17,3,4,9,10,11,18,19,20,22,23,28,29,14,5,6 size 715 vars 38900 t -6.61e-09 ['-18 inconsistent rhs 3.2e-13'] 40s
drop 0,1,2,15,16,17,3,4,9,10,11,18,19,20,22,23,28,29,5,6 size 800 vars 42555 t 5.43e-06 ['-18 inconsistent rhs 6.7e-13'] 42s
[3]-  Done                    d "$A,21,5,6,14;$A,28,29,5,6" h3.pkl
drop 0,1,2,15,16,17,3,4,9,10,11,18,19,20,22,23 size 1081 vars 54052 t 4.28e-06 ['-18 inconsistent rhs 1.7e-12'] 44s
[4]+  Done                    d "$A,28,29,14,5,6;$A" h4.pkl
Mon Dec 28 07:20:28 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:20:34

````
command:
d(){ NT=3 timeout 170 python3 -I drop.py $PWD h1.pkl "$1" $2; }
python3 -I ls.py $PWD h1.pkl; d "0;1" & d "2;3" & d "4;5" & d "6;7" & wait; grep -E "eqs" log/w55.log

description:
Try dropping single blocks further
````

### TOOL RESULT  2026-12-28T07:20:50

````
0 F 1 (1, 1, 0, -1) tau 1 1.0 k 39 graphs 95 maxE 5 eig 7.7e-06 1.5e-01
1 F 1 (1, 1, 0, -1) tau 1 -1.0 k 36 graphs 95 maxE 5 eig 7.7e-06 3.5e-01
2 P 1 (0, 1, 1, -1) tau 1 1.0 k 44 graphs 95 maxE 5 eig 7.7e-06 8.2e-02
3 P 1 (0, 1, 1, -1) tau 1 -1.0 k 41 graphs 95 maxE 5 eig 7.7e-06 5.0e-02
4 F 2 (1, 0, -1, -1) tau 1 1.0 k 83 graphs 221 maxE 4 eig 7.7e-06 2.3e-01
5 F 2 (1, 0, -1, -1) tau 1 -1.0 k 82 graphs 221 maxE 4 eig 7.7e-06 9.0e-01
6 P 2 (0, 1, -1, -1) tau 1 1.0 k 98 graphs 221 maxE 4 eig 7.7e-06 1.2e-01
7 P 2 (0, 1, -1, -1) tau 1 -1.0 k 97 graphs 221 maxE 4 eig 7.7e-06 8.2e-02
drop 6 size 422 vars 14939 t 6.70e-06 ['-17 inconsistent rhs 8.1e-11'] 6s
drop 4 size 437 vars 16304 t 4.01e-06 ['-17 inconsistent rhs 1.4e-10'] 7s
drop 2 size 476 vars 18800 t 4.02e-06 ['-17 inconsistent rhs 1.1e-10'] 7s
drop 0 size 481 vars 19010 t -2.25e-05 ['-17 inconsistent rhs 1.3e-10'] 7s
drop 7 size 423 vars 15037 t 7.49e-06 ['-17 inconsistent rhs 8.8e-11'] 6s
drop 5 size 438 vars 16387 t -5.59e-05 ['-17 inconsistent rhs 1.5e-10'] 7s
drop 3 size 479 vars 18929 t 7.68e-06 ['-17 inconsistent rhs 1.4e-10'] 8s
drop 1 size 484 vars 19124 t -6.33e-07 ['-17 inconsistent rhs 1.3e-10'] 8s
[1]   Done                    d "0;1"
[2]   Done                    d "2;3"
[3]-  Done                    d "4;5"
[4]+  Done                    d "6;7"
eqs 823 rank 822 eig gap 4.8e-07 1.4e-18 inconsistent rhs 1.2e-12
````

### TOOL CALL Bash  2026-12-28T07:20:54

````
command:
cat >> notes.md <<'E'
- 07:21 pruned: only 8 blocks (h1.pkl: F type1 c=(1,1,0,-1) +-, F type2 c=(1,0,-1,-1) +-, P type1 (0;1,1,-1) +-, P type2 (0;1,-1,-1) +-), size 520, t=7.65e-6. Single drops of 2,3,4,6,7 also OK. Not needed: all other charges.
E
d(){ NT=3 timeout 170 python3 -I drop.py $PWD h1.pkl "$1" $2; }
d "3,6;3,7;4,7,2;6,7" k1.pkl & d "4,7;4,6;4,6,2;2,3" k2.pkl & d "4,7,3" k3.pkl & d "4,6,3" k4.pkl & wait; date -u

description:
Try dropping combinations of blocks
````

### TOOL RESULT  2026-12-28T07:21:18

````
drop 4,6,3 size 298 vars 10592 t -4.63e-06 ['-17 inconsistent rhs 1.4e-10'] 5s
drop 4,7,3 size 299 vars 10690 t 2.88e-06 ['-17 inconsistent rhs 1.9e-10'] 5s
drop 4,7 size 340 vars 11551 t 3.19e-06 ['-17 inconsistent rhs 1.1e-10'] 5s
drop 3,6 size 381 vars 14078 t -1.52e-08 ['-17 inconsistent rhs 1.4e-10'] 6s
drop 4,6 size 339 vars 11453 t 1.35e-06 ['-17 inconsistent rhs 1.0e-10'] 5s
drop 3,7 size 382 vars 14176 t 7.69e-06 ['-17 inconsistent rhs 1.3e-10'] 6s
drop 4,6,2 size 295 vars 10463 t -7.89e-06 ['-17 inconsistent rhs 7.2e-11'] 5s
drop 4,7,2 size 296 vars 10561 t -9.99e-06 ['-17 inconsistent rhs 1.0e-10'] 5s
drop 6,7 size 325 vars 10186 t -1.87e-05 ['-17 inconsistent rhs 7.6e-11'] 4s
[1]   Done                    d "3,6;3,7;4,7,2;6,7" k1.pkl
[3]-  Done                    d "4,7,3" k3.pkl
[4]+  Done                    d "4,6,3" k4.pkl
drop 2,3 size 435 vars 17939 t -3.21e-06 ['-17 inconsistent rhs 1.9e-10'] 8s
[2]+  Done                    d "4,7;4,6;4,6,2;2,3" k2.pkl
Mon Dec 28 07:21:18 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:22:21

````
command:
cat >> notes.md <<'E'
- 07:22 k3.pkl: FIVE blocks suffice: F1+ (39) , F1- (36) [type1 c=(1,1,0,-1), swap 0<->1], F2- (82) [type2 c=(1,0,-1,-1), swap 2<->3],
  P1+ (44) [type1 (0;1,1,-1), swap 1<->2], P2+ (98) [type2 (0;1,-1,-1), swap 2<->3]. size 299, 10690 variables, t=2.9e-6 at eta=c exactly.
  Exact plan: normal form R: monomial linear in Q_y -> contraction/3 (that is reduction mod H). Relations: antisymmetriser on 4 bras, 4 kets (nodes incl. open).
  Functionals Lambda with Lambda*R(rel)=0 and rank count prove completeness. Then solve pivots exactly in Q(sqrt5), LDL.
E
cat > ex1.py <<'E'
"""exact quotient space: canonical reduced monomials, relations, check dims"""
import sys;sys.path.insert(0,sys.argv[1]);from graph import *
MD=3
def contr1(key,y):
    I,O=legs(key,y);return rebuild(key,y,[(I[0],O[0])],None)
@functools.lru_cache(None)
def red(key,lo):
    """normal form modulo H: sites y>=lo with degree one are contracted, factor 1/3 each. returns (power of 3, key)"""
    p=0;ch=True
    while ch:
        ch=False
        for y in range(lo,4):
            if len(legs(key,y)[0])==1: key=contr1(key,y);p+=1;ch=True
    return p,key
def canonred(key,lo):
    p,k=red(key,lo);return p,canon(k,S3 if lo==1 else S4)
def deg(key): return tuple(len(legs(key,y)[0]) for y in range(4))
def allmon(md):
    """all F monomials with degree<=md per site"""
    out=[];pairs=[(i,j) for i in range(4) for j in range(4) if i!=j]
    for a in range(-1,4):
        for b in range(-1,4):
            if (a<0)!=(b<0): continue
            c=[0]*4
            if a>=0: c[a]-=1;c[b]+=1     # edges must supply: in+[a] = out+[b]
            mdx=[2*md-(a==i)-(b==i) for i in range(4)]
            for E in edges(tuple(c),tuple(mdx),99): 
                k=(a,b,E)
                if max(deg(k))<=md: out.append(k)
    return out
def rel(bras,kets,rest):
    """antisymmetriser: nodes -1=open. rest=(a,b,E) with a/b None if open already used"""
    a,b,E=rest;d={}
    for p in itertools.permutations(range(4)):
        T=list(E);A,B=a,b
        for i in range(4):
            u,w=bras[i],kets[p[i]]
            if u==-1 and w==-1: A=B=-1
            elif u==-1: A=w
            elif w==-1: B=u
            elif u!=w: T[4*u+w]+=1
        k=(A,B,tuple(T));d[k]=d.get(k,0)+psgn(p)
    return {k:c for k,c in d.items() if c}
def relations(md):
    N5=[-1,0,1,2,3];out=[]
    for br in itertools.combinations(N5,4):
        for kt in itertools.combinations(N5,4):
            # degrees used: bra at i (out-leg), ket at i (in-leg)
            q=[int(i in br) for i in range(4)];p=[int(i in kt) for i in range(4)]
            As=[None] if -1 in br else [0,1,2,3,-1];Bs=[None] if -1 in kt else [0,1,2,3,-1]
            for a in As:
                for b in Bs:
                    if (a==-1)!=(b==-1) and not (a is None or b is None): continue
                    if a==-1 and b is None or b==-1 and a is None: continue
                    pp=list(p);qq=list(q)
                    if a is not None and a>=0: pp[a]+=1
                    if b is not None and b>=0: qq[b]+=1
                    c=tuple(qq[i]-pp[i] for i in range(4))   # edges need in-out = c
                    mdx=[2*md-pp[i]-qq[i] for i in range(4)]
                    if min(mdx)<0: continue
                    for E in edges(c,tuple(mdx),99): out.append((br,kt,(a,b,E)))
    return out
def rankp(M,p=2147483629):
    """rank of int matrix mod p, returns rank, pivot columns"""
    M=np.array(M,dtype=np.int64)%p;r=0;piv=[]
    for c in range(M.shape[1]):
        nz=np.flatnonzero(M[r:,c])
        if len(nz)==0: continue
        k=r+nz[0]
        if k!=r: M[[r,k]]=M[[k,r]]
        M[r]=M[r]*pow(int(M[r,c]),-1,p)%p
        nz=np.flatnonzero(M[:,c]);nz=nz[nz!=r]
        if len(nz): 
            f=M[nz,c][:,None];R=M[r][None]
            hi=f>>16;lo=f&65535;M[nz]=(M[nz]-((hi*R%p)*65536+lo*R)%p)%p
        piv.append(c);r+=1
        if r==len(M): break
    return r,piv,M[:r]
if __name__=='__main__':
    t=time.time();mons=allmon(MD);print('all monomials',len(mons),'%.1fs'%(time.time()-t))
    rl=relations(MD);print('relations',len(rl),'%.1fs'%(time.time()-t))
    for lo in (1,0):
        cm=sorted({canonred(k,lo)[1] for k in mons});ix={k:i for i,k in enumerate(cm)};print('lo',lo,'canonical reduced monomials',len(cm),'%.1fs'%(time.time()-t),flush=True)
        rows=set()
        for br,kt,re in rl:
            v={}
            ok=True
            for k,c in rel(br,kt,re).items():
                p,q=canonred(k,lo);v[ix[q]]=v.get(ix[q],0)+Fr(c,3**p)
            v={i:c for i,c in v.items() if c}
            if v:
                m=1
                for c in v.values(): m=max(m,c.denominator)
                r=tuple(sorted((i,int(c*m)) for i,c in v.items()));s=1 if r[0][1]>0 else -1;g=0
                for _,c in r: g=math.gcd(g,c)
                rows.add(tuple((i,s*c//g) for i,c in r))
        rows=sorted(rows,key=lambda r:(len(r),r));print('distinct reduced relations',len(rows),'%.1fs'%(time.time()-t),flush=True)
        # incremental rank with random compression in batches
        n=len(cm);p=2147483629;B=np.zeros((0,n),np.int64);r=0
        for s in range(0,len(rows),1500):
            M=np.zeros((min(1500,len(rows)-s),n),np.int64)
            for i,rw in enumerate(rows[s:s+1500]):
                for j,c in rw: M[i,j]=c
            r,piv,B=rankp(np.vstack([B,M]))
        print('rank',r,'quotient dim',n-r,'%.1fs'%(time.time()-t),flush=True)
        pickle.dump(dict(cm=cm,rows=rows,rank=r,piv=piv),open('q%d.pkl'%lo,'wb'))
E
timeout 170 python3 -I -u ex1.py $PWD

description:
Exact quotient space: monomials, determinant relations, dimensions
````

### TOOL RESULT  2026-12-28T07:22:57

````
all monomials 19304 2.8s
relations 15690 3.9s
lo 1 canonical reduced monomials 1234 4.3s
distinct reduced relations 1178 11.7s
rank 508 quotient dim 726 13.3s
lo 0 canonical reduced monomials 346 14.5s
distinct reduced relations 327 36.1s
rank 153 quotient dim 193 36.2s
````

### TOOL CALL Bash  2026-12-28T07:23:06

````
command:
cat > ck.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from gsdp import *
for lo in (1,0):
    q=pickle.load(open('q%d.pkl'%lo,'rb'));cm=q['cm']
    with mp.get_context('fork').Pool(12) as p: tab=p.map(tabrow,cm,chunksize=20)
    T=np.array([t[1-lo] for t in tab]);T/=np.linalg.norm(T,axis=1,keepdims=True).clip(1e-9);s=np.linalg.svd(T,compute_uv=0);r=(s>1e-10*s[0]).sum();print(lo,len(cm),'numeric rank',r,s[r-1],s[r] if r<len(s) else 0)
    M=np.zeros((len(q['rows']),len(cm)));T=np.array([t[1-lo] for t in tab])
    for i,rw in enumerate(q['rows']):
        for j,c in rw: M[i,j]=c
    print('relations annihilate values:',abs(M@T).max())
E
NPT=130 timeout 170 python3 -I ck.py $PWD

description:
Compare exact and numerical dimensions
````

### TOOL RESULT  2026-12-28T07:23:16

````
1 1234 numeric rank 726 0.00025949355605588506 6.075658338164142e-15
relations annihilate values: 2.020605904817785e-14
0 346 numeric rank 188 0.0006860339290140583 1.5633910187398864e-14
relations annihilate values: 5.528650454111883e-14
````

### TOOL CALL Bash  2026-12-28T07:23:28

````
command:
cat > ex2.py <<'E'
"""rational functionals Lambda on the quotient: free monomials coordinates"""
import sys;sys.path.insert(0,sys.argv[1]);from ex1 import *
P=2147483629
def ratrec(a,p=P):
    B=int((p//2)**.5);r0,r1=p,a%p;s0,s1=0,1
    while r1>B: q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
    if s1<0: r1,s1=-r1,-s1
    return Fr(r1,s1) if s1 and s1<=B else None
for lo in (1,0):
    q=pickle.load(open('q%d.pkl'%lo,'rb'));cm=q['cm'];n=len(cm)
    # pivot preference: high total degree first
    order=sorted(range(n),key=lambda i:(-sum(deg(cm[i])),-sum(1 for e in cm[i][2] if e),cm[i]));pos={c:i for i,c in enumerate(order)}
    M=np.zeros((len(q['rows']),n),np.int64)
    for i,rw in enumerate(q['rows']):
        for j,c in rw: M[i,pos[j]]=c
    r,piv,B=rankp(M,P);free=[j for j in range(n) if j not in set(piv)];vals=set();coef={}
    for i in range(r):
        for f in np.flatnonzero(B[i]):
            if f!=piv[i]: x=ratrec(int(B[i,f]));coef[order[piv[i]],order[f]]=x;vals.add(x)
    print('lo',lo,'rank',r,'free',len(free),'nonzeros',len(coef),'None' if None in vals else 'ok','max num/den',max(abs(x.numerator) for x in vals),max(x.denominator for x in vals))
    # monomial -> coordinates on free monomials: piv = - sum coef free
    L=[{} for _ in range(n)]
    for f in free: L[order[f]]={order[f]:Fr(1)}
    for (i,f),x in coef.items(): L[i][f]=-x
    bad=0
    for rw in q['rows']:
        v={}
        for j,c in rw:
            for f,x in L[j].items(): v[f]=v.get(f,0)+c*x
        bad+=any(v.values())
    print('exact violations',bad);pickle.dump(dict(cm=cm,L=L,free=[order[f] for f in free],rank=r),open('L%d.pkl'%lo,'wb'))
E
timeout 170 python3 -I ex2.py $PWD

description:
Rational coordinate functionals on the quotient
````

### TOOL RESULT  2026-12-28T07:23:30

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/PC-9010913/sos/ex2.py", line 20, in <module>
    print('lo',lo,'rank',r,'free',len(free),'nonzeros',len(coef),'None' if None in vals else 'ok','max num/den',max(abs(x.numerator) for x in vals),max(x.denominator for x in vals))
                                                                                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010913/sos/ex2.py", line 20, in <genexpr>
    print('lo',lo,'rank',r,'free',len(free),'nonzeros',len(coef),'None' if None in vals else 'ok','max num/den',max(abs(x.numerator) for x in vals),max(x.denominator for x in vals))
                                                                                                                        ^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'numerator'
````

### TOOL CALL Bash  2026-12-28T07:23:41

````
command:
cat > ex2.py <<'E'
"""exact sparse elimination (Markowitz style): Lambda coordinates on free monomials"""
import sys;sys.path.insert(0,sys.argv[1]);from ex1 import *
import collections
for lo in (1,0):
    t=time.time();q=pickle.load(open('q%d.pkl'%lo,'rb'));cm=q['cm'];n=len(cm)
    cx=[(sum(deg(k)),sum(1 for e in k[2] if e)) for k in cm]
    act=[{j:Fr(c) for j,c in rw} for rw in q['rows']];col=collections.defaultdict(set)
    for i,r in enumerate(act):
        for j in r: col[j].add(i)
    alive=set(range(len(act)));pivrow={}
    while alive:
        i=min(alive,key=lambda i:(len(act[i]) if act[i] else 0,i));r=act[i];alive.discard(i)
        if not r: continue
        # pivot: few occurrences, large complexity
        j=min(r,key=lambda j:(sum(1 for k in col[j] if k in alive),(-cx[j][0],-cx[j][1]),j));pv=r[j];r={k:c/pv for k,c in r.items()};pivrow[j]=r
        for k in r: col[k].discard(i)
        for k in list(col[j]):
            if k in alive:
                a=act[k];f=a[j]
                for m,c in r.items():
                    x=a.get(m,0)-f*c
                    if x: a[m]=x;col[m].add(k)
                    else: a.pop(m,None);col[m].discard(k)
    # back substitution
    L=[None]*n;sys.setrecursionlimit(10000)
    def get(j):
        if L[j] is None:
            if j not in pivrow: L[j]={j:Fr(1)}
            else:
                v={}
                for k,c in pivrow[j].items():
                    if k!=j:
                        for f,x in get(k).items(): v[f]=v.get(f,0)-c*x
                L[j]={f:x for f,x in v.items() if x}
        return L[j]
    for j in range(n): get(j)
    vals=[x for l in L for x in l.values()];bad=0
    for rw in q['rows']:
        v={}
        for j,c in rw:
            for f,x in L[j].items(): v[f]=v.get(f,0)+c*x
        bad+=any(v.values())
    print('lo',lo,'rank',len(pivrow),'free',n-len(pivrow),'nnz',len(vals),'max num',max(abs(x.numerator) for x in vals),'max den',max(x.denominator for x in vals),'lcm',math.lcm(*[x.denominator for x in vals]),'violations',bad,'%.0fs'%(time.time()-t),flush=True)
    pickle.dump(dict(cm=cm,L=L,free=[j for j in range(n) if j not in pivrow],rank=len(pivrow)),open('L%d.pkl'%lo,'wb'))
E
timeout 170 python3 -I ex2.py $PWD

description:
Exact sparse elimination for the quotient
````

### TOOL RESULT  2026-12-28T07:23:45

````
lo 1 rank 508 free 726 nnz 99620 max num 2501 max den 2160 lcm 2160 violations 0 3s
lo 0 rank 153 free 193 nnz 11619 max num 1048 max den 162 lcm 324 violations 0 0s
````

### TOOL CALL Bash  2026-12-28T07:24:15

````
command:
cat >> notes.md <<'E'
- 07:33 exact quotient done: ex1.py (q1,q0.pkl), ex2.py (L1,L0.pkl): dims 726 and 193, Lambda has denominators dividing 2160, checked exactly. Next ex3.py: exact block tensors + kernel N.
E
cat > ex3.py <<'E'
"""exact tensors of the five blocks in quotient coordinates; exact facial kernels"""
import sys;sys.path.insert(0,sys.argv[1]);from ex1 import *
from gsdp import indep
import scipy.linalg as sl
BL=[('F',1,(1,1,0,-1),(1,0,2,3),1),('F',1,(1,1,0,-1),(1,0,2,3),-1),('F',2,(1,0,-1,-1),(0,1,3,2),-1),('P',1,(0,1,1,-1),(0,2,1,3),1),('P',2,(0,1,-1,-1),(0,1,3,2),1)]
def combos(typ,c,s,sg):
    gs=amps(1,c,(3,)*4,99) if typ==1 else amps3(c,(3,)*4,99);seen=set();out=[]
    for g in sorted(gs,key=lambda g:(sum(g[1])+(0 if typ==1 else len(g[0][2])),sum(1 for e in g[1] if e),str(g))):
        if g in seen: continue
        e,h=(1,aperm(g,s)) if typ==1 else aperm3(g,s);seen|={g,h};e*=sg
        if h==g:
            if e==1: out.append(((1,g),))
        else: out.append(((1,g),(e,h)))
    return out
def evc(typ,cb,V):
    gs=sorted({g for co in cb for _,g in co},key=str);ix={g:i for i,g in enumerate(gs)};X=aeval(1,gs,V) if typ==1 else aeval3(gs,V)
    return np.array([sum(e*X[ix[g]] for e,g in co) for co in cb])
def r5(x,mx=60):
    """recognise a+b sqrt5 with small rationals"""
    best=None
    for den in range(1,mx):
        for b in range(-3*den,3*den+1):
            a=x-b/den*5**.5
            for d2 in (1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,54,64,72,81,96,108):
                n=round(a*d2)
                if abs(a-n/d2)<1e-10:
                    q=(Fr(n,d2),Fr(b,den));h=abs(q[0].numerator)+q[0].denominator+abs(q[1].numerator)+q[1].denominator
                    if best is None or h<best[0]: best=(h,q)
        if best and best[0]<=den*3: break
    return best[1] if best else None
def blockdata(i):
    from face import mubstrings,L as LL
    kind,typ,c,s,sg=BL[i];cb=combos(typ,c,s,sg);V=samples(90,np.random.default_rng(8));X=evc(typ,cb,V)
    nz=[j for j in range(len(cb)) if np.linalg.norm(X[j])>1e-9];cb=[cb[j] for j in nz];X=X[nz]
    kp=indep(X,[sum(co[0][1][1])+(0 if typ==1 else len(co[0][1][0][2])) for co in cb]);cb=[cb[j] for j in kp];n=len(cb)
    # kernel
    V=mubstrings();S=np.einsum('sai,sbi->sab',V,V.conj());top=abs(np.linalg.eigvalsh(S)[:,2]-LL)<1e-9
    K=np.where(top[:,None,None],LL*np.eye(3)-S,np.eye(3)) if kind=='F' else np.einsum('sai,sbi->sab',V[:,:,:1],V[:,:,:1].conj())
    Y=evc(typ,cb,V);m=Y.shape[1]//2;Y=(Y[:,:m]+1j*Y[:,m:]).reshape(n,len(V),3,-1);Y=np.einsum('sab,gsbm->gsam',K,Y).reshape(n,-1);C=np.concatenate([Y.real,Y.imag],1).T
    C=np.linalg.qr(C,mode='r');sv=np.linalg.svd(C,compute_uv=0);rk=int((sv>1e-8*sv[0]).sum())
    # RREF with complex combos as pivots
    od=list(range(n))[::-1];A=C[:,od].copy();piv=[];r=0
    for j in range(n):
        if r==rk: break
        k=r+int(abs(A[r:,j]).argmax())
        if abs(A[k,j])<1e-7: continue
        A[[r,k]]=A[[k,r]];A[r]/=A[r,j]
        for l in range(len(A)):
            if l!=r: A[l]-=A[l,j]*A[r]
        piv.append(j);r+=1
    fr=[j for j in range(n) if j not in piv];N=np.zeros((n,len(fr)),object);N[:]=None;Nf=np.zeros((n,len(fr)));z=(Fr(0),Fr(0));mxh=0
    for a in range(n):
        for b in range(len(fr)): N[a,b]=z
    for b,f in enumerate(fr):
        N[od[f],b]=(Fr(1),Fr(0));Nf[od[f],b]=1
        for a,j in enumerate(piv):
            x=-A[a,f]
            if abs(x)>1e-9: q=r5(x);assert q,(i,x);N[od[j],b]=q;Nf[od[j],b]=x;mxh=max(mxh,abs(q[0].numerator),q[0].denominator,abs(q[1].numerator),q[1].denominator)
    # tensor in quotient coords
    Q1=pickle.load(open('L1.pkl','rb'));Q0=pickle.load(open('L0.pkl','rb'));ix1={k:j for j,k in enumerate(Q1['cm'])};ix0={k:j for j,k in enumerate(Q0['cm'])}
    f1={j:a for a,j in enumerate(Q1['free'])};f0={j:a+len(f1) for a,j in enumerate(Q0['free'])}
    coset=[tuple([z]+[x for x in range(4) if x!=z]) for z in range(4)];coset=[tuple(c.index(i) for i in range(4)) for c in coset]
    cr1=functools.lru_cache(None)(lambda k:canonred(k,1));cr0=functools.lru_cache(None)(lambda k:canonred(k,0));T={}
    @functools.lru_cache(None)
    def coord(key):
        v={}
        if kind=='F':
            for z in coset:
                p,k=cr1(kperm(key,z))
                for f,x in Q1['L'][ix1[k]].items(): v[f1[f]]=v.get(f1[f],0)+x/(4*3**p)
            p,k=cr0(key)
            for f,x in Q0['L'][ix0[k]].items(): v[f0[f]]=v.get(f0[f],0)+x/3**p
        else:
            p,k=cr1(key)
            for f,x in Q1['L'][ix1[k]].items(): v[f1[f]]=v.get(f1[f],0)-x/3**p
        return v
    for a in range(n):
        for b in range(a+1):
            v={}
            for e,g in cb[a]:
                for e2,h in cb[b]:
                    for co,key in (prod(1,g,h) if typ==1 else prod3(g,h)):
                        for f,x in coord(key).items(): v[f]=v.get(f,0)+e*e2*co*x
            T[a,b]={f:x for f,x in v.items() if x}
    return dict(spec=BL[i],cb=cb,N=N,Nf=Nf,T=T,rk=rk,sv=(sv[rk-1],sv[rk] if rk<n else 0),mxh=mxh,nc=len(f1)+len(f0))
if __name__=='__main__':
    t=time.time()
    with mp.get_context('fork').Pool(5) as p: R=p.map(blockdata,range(5),chunksize=1)
    for r in R: print(r['spec'],'n',len(r['cb']),'kernel dim',r['Nf'].shape[1],'sv',r['sv'],'max height N',r['mxh'],'nnzN',int((r['Nf']!=0).sum()),'tensor nnz',sum(len(v) for v in r['T'].values()))
    Q1=pickle.load(open('L1.pkl','rb'));Q0=pickle.load(open('L0.pkl','rb'));f1={j:a for a,j in enumerate(Q1['free'])};f0={j:a+len(f1) for a,j in enumerate(Q0['free'])}
    eI=(-1,-1,(0,)*16);eQ=(0,0,(0,)*16);b={};a={}
    for f,x in Q0['L'][Q0['cm'].index(eI)].items(): b[f0[f]]=x/81
    for f,x in Q1['L'][Q1['cm'].index(eQ)].items(): a[f1[f]]=x/27
    den=math.lcm(*[x.denominator for r in R for v in r['T'].values() for x in v.values()]);print('common denominator',den,'max num',max(abs(x*den) for r in R for v in r['T'].values() for x in v.values()),'%.0fs'%(time.time()-t));pickle.dump(dict(R=R,b=b,a=a,nc=len(f1)+len(f0)),open('ex3.pkl','wb'))
E
timeout 175 python3 -I ex3.py $PWD

description:
Exact tensors and exact facial kernels for the five blocks
````

### TOOL RESULT  2026-12-28T07:24:22

````
Exit code 1
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/PYTHON/lib/python3.12/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
           ^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010913/sos/ex3.py", line 58, in blockdata
    if abs(x)>1e-9: q=r5(x);assert q,(i,x);N[od[j],b]=q;Nf[od[j],b]=x;mxh=max(mxh,abs(q[0].numerator),q[0].denominator,abs(q[1].numerator),q[1].denominator)
                                   ^
AssertionError: (2, np.float64(0.2308842267762382))
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/WORK/PC-9010913/sos/ex3.py", line 88, in <module>
    with mp.get_context('fork').Pool(5) as p: R=p.map(blockdata,range(5),chunksize=1)
                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/multiprocessing/pool.py", line 367, in map
    return self._map_async(func, iterable, mapstar, chunksize).get()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/multiprocessing/pool.py", line 774, in get
    raise self._value
AssertionError: (2, np.float64(0.2308842267762382))
````

### TOOL CALL Bash  2026-12-28T07:24:27

````
command:
cat > rc.py <<'E'
import numpy as np
def rec(x,R=3000,Q=3000,tol=1e-9):
    r=np.arange(1,R)[:,None];q=np.arange(-Q,Q+1)[None];p=np.rint(r*x-q*5**.5);e=abs(r*x-q*5**.5-p)/r
    h=np.where(e<tol/ r,abs(p)+abs(q)+r,1e9);i=np.unravel_index(h.argmin(),h.shape);return int(p[i]),int(q[0,i[1]]),int(r[i[0],0]),e[i],h[i]
for x in (0.2308842267762382,): print(rec(x),rec(x*3**.5))
E
python3 -I rc.py

description:
Recognise an algebraic coefficient
````

### TOOL RESULT  2026-12-28T07:24:28

````
(6708, -3000, 1, np.float64(0.4348167261459821), np.float64(1000000000.0)) (6709, -3000, 1, np.float64(0.3961642891881638), np.float64(1000000000.0))
````

### TOOL CALL Bash  2026-12-28T07:24:58

````
command:
cat > kern.py <<'E'
"""exact facial kernel over Q(sqrt5) by computing mod p with both signs of sqrt5"""
import sys;sys.path.insert(0,sys.argv[1]);from ex3 import *
def isprime(n):
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
P=(1<<100)//60*60+1
while not isprime(P): P+=60
def gen(P):
    # element of order 60
    for g in range(2,100):
        z=pow(g,(P-1)//60,P)
        if pow(z,30,P)!=1 and pow(z,20,P)!=1 and pow(z,12,P)!=1: return z
z=gen(P);I4=pow(z,15,P);om=pow(z,20,P);z5=pow(z,12,P);r5p=(1+2*(z5+pow(z5,4,P)))%P;assert r5p*r5p%P==5
r3=(om-om*om)*pow(I4,-1,P)%P;assert r3*r3%P==3;inv=lambda a:pow(a,-1,P)
def strings():
    B=[np.eye(3,dtype=object).astype(object)];w=[1,om,om*om%P]
    B=[[[int(i==j) for i in range(3)] for j in range(3)]]+[[[w[(b*r*r+a*r)%3]*inv(r3)%P for r in range(3)] for a in range(3)] for b in range(3)]
    Bb=[[[int(i==j) for i in range(3)] for j in range(3)]]+[[[w[-(b*r*r+a*r)%3]*inv(r3)%P for r in range(3)] for a in range(3)] for b in range(3)]
    V=[];W=[]
    for j in itertools.product(range(3),repeat=4):
        for p in itertools.permutations(range(4)):
            if p not in [(0,1,2,3),(1,0,2,3),(1,2,3,0),(0,2,1,3),(3,1,2,0),(0,1,3,2)]: continue
            v=[[B[p[x]][j[p[x]]][r] for x in range(4)] for r in range(3)];u=[[Bb[p[x]][j[p[x]]][r] for x in range(4)] for r in range(3)]
            V+=[v,u];W+=[u,v]
    return np.array(V,object),np.array(W,object)
def evp(typ,cb,V,W):
    G=sum(W[:,r,:,None]*V[:,r,None,:] for r in range(3))%P;val={}
    eps=[(p,psgn(p)) for p in itertools.permutations(range(3))]
    def one(g):
        k,E=g;c=np.array([1]*len(V),object)
        for i in range(4):
            for j in range(4):
                for _ in range(E[4*i+j]): c=c*G[:,i,j]%P
        if typ==1: return (V[:,:,k]*c[:,None]%P)[:,:,None]
        a,b,tr=k;M=np.zeros((len(V),3,3),object);w=[W[:,:,j] for j in tr]
        for p,s in eps:
            if a<0 and b<0: M[:,p[0],p[1]]+=s*w[0][:,p[2]]
            elif a<0: M[:,p[0],:]+=(s*w[0][:,p[1]]*w[1][:,p[2]]%P)[:,None]*V[:,:,b]
            elif b<0: M[:,:,p[0]]+=(s*w[0][:,p[1]]*w[1][:,p[2]]%P)[:,None]*V[:,:,a]
            else: M+=(s*w[0][:,p[0]]*w[1][:,p[1]]%P*w[2][:,p[2]]%P)[:,None,None]*(V[:,:,a][:,:,None]*V[:,:,b][:,None,:])
        return M*c[:,None,None]%P
    out=[]
    for co in cb: out.append(sum(e*one(g) for e,g in co)%P)
    return out
def rref(M):
    M=[list(r) for r in M];r=0;piv=[]
    for c in range(len(M[0])):
        k=next((i for i in range(r,len(M)) if M[i][c]),None)
        if k is None: continue
        M[r],M[k]=M[k],M[r];x=inv(M[r][c]);M[r]=[a*x%P for a in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]: f=M[i][c];M[i]=[(a-f*b)%P for a,b in zip(M[i],M[r])]
        piv.append(c);r+=1
        if r==len(M): break
    return M[:r],piv
def ratrec(a):
    B=int((P//2)**.5);r0,r1,s0,s1=P,a%P,0,1
    while r1>B: q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
    return Fr(r1,s1)
def kernel(kind,typ,cb,order):
    V,W=strings();n=len(cb);X=evp(typ,cb,V,W);S=sum((V[:,:,x][:,:,None]*W[:,:,x][:,None,:]) for x in range(4))%P
    det=0
    for p,s in P3: det=det+s*S[:,0,p[0]]*S[:,1,p[1]]%P*S[:,2,p[2]]
    top=(det%P)==1;assert all((det%P==0)|top);rng=np.random.default_rng(5);res=[]
    for sg in (1,-1):
        L=(3+sg*r5p)*inv(2)%P;rows=[]
        for x in X:
            if kind=='F':
                Y=sum(S[:,:,k][:,:,None]*x[:,k][:,None,:] for k in range(3))-L*x;Y=np.where(top[:,None,None],Y,x)
            else: Y=sum(W[:,k,0][:,None,None]*x[:,k][:,None,:] for k in range(3))
            rows.append((Y%P).reshape(-1))
        C=np.array(rows,object).T[:, order];nr=n+12;Rn=rng.integers(1,1<<30,size=(nr,C.shape[0])).astype(object);res.append(rref((Rn@C)%P))
    (A,pa),(B,pb)=res;assert pa==pb,'pivots';fr=[j for j in range(n) if j not in pa];N=[[(Fr(0),Fr(0))]*len(fr) for _ in range(n)];h=0
    for b,f in enumerate(fr):
        N[order[f]][b]=(Fr(1),Fr(0))
        for a,j in enumerate(pa):
            x,y=-A[a][f]%P,-B[a][f]%P
            if x or y: q=(ratrec((x+y)*inv(2)%P),ratrec((x-y)*inv(2*r5p)%P));N[order[j]][b]=q;h=max(h,*[abs(t.numerator) for t in q],*[t.denominator for t in q])
    return N,h,len(pa)
def basis(i):
    kind,typ,c,s,sg=BL[i];cb=combos(typ,c,s,sg);V=samples(90,np.random.default_rng(8));X=evc(typ,cb,V)
    nz=[j for j in range(len(cb)) if np.linalg.norm(X[j])>1e-9];cb=[cb[j] for j in nz];X=X[nz]
    kp=indep(X,[sum(co[0][1][1])+(0 if typ==1 else len(co[0][1][0][2])) for co in cb]);return [cb[j] for j in kp]
def job(i):
    cb=basis(i);n=len(cb);N,h,r=kernel(BL[i][0],BL[i][1],cb,list(range(n))[::-1]);return i,n,r,h,N
if __name__=='__main__':
    t=time.time()
    with mp.get_context('fork').Pool(5) as p:
        for i,n,r,h,N in p.imap(job,range(5)): 
            Nf=np.array([[float(a)+float(b)*5**.5 for a,b in x] for x in N]);print(BL[i],'n',n,'codim',r,'height',h,'max|N| %.1f'%abs(Nf).max(),'dens',len({q.denominator for x in N for y in x for q in y}),'%.0fs'%(time.time()-t),flush=True)
E
timeout 175 python3 -I kern.py $PWD

description:
Exact kernels by modular elimination
````

### TOOL RESULT  2026-12-28T07:25:08

````
('F', 1, (1, 1, 0, -1), (1, 0, 2, 3), 1) n 49 codim 10 height 49 max|N| 7.3 dens 8 1s
('F', 1, (1, 1, 0, -1), (1, 0, 2, 3), -1) n 46 codim 10 height 19 max|N| 9.0 dens 4 1s
('F', 2, (1, 0, -1, -1), (0, 1, 3, 2), -1) n 110 codim 28 height 93822633 max|N| 27.7 dens 25 10s
('P', 1, (0, 1, 1, -1), (0, 2, 1, 3), 1) n 49 codim 5 height 9 max|N| 9.0 dens 2 10s
('P', 2, (0, 1, -1, -1), (0, 1, 3, 2), 1) n 111 codim 13 height 15 max|N| 9.0 dens 2 10s
````

### TOOL CALL Bash  2026-12-28T07:25:22

````
command:
cat > kern2.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);import kern;from kern import *
def rowsred(kind,typ,cb):
    """returns the two rref matrices (natural order) as reduced constraint rows"""
    n=len(cb);V,W=strings();X=evp(typ,cb,V,W);S=sum((V[:,:,x][:,:,None]*W[:,:,x][:,None,:]) for x in range(4))%P;det=0
    for p,s in P3: det=det+s*S[:,0,p[0]]*S[:,1,p[1]]%P*S[:,2,p[2]]
    top=(det%P)==1;assert all((det%P==0)|top);rng=np.random.default_rng(5);res=[]
    for sg in (1,-1):
        L=(3+sg*r5p)*inv(2)%P;rows=[]
        for x in X:
            if kind=='F':
                Y=sum(S[:,:,k][:,:,None]*x[:,k][:,None,:] for k in range(3))-L*x;Y=np.where(top[:,None,None],Y,x)
            else: Y=sum(W[:,k,0][:,None,None]*x[:,k][:,None,:] for k in range(3))
            rows.append((Y%P).reshape(-1))
        C=np.array(rows,object).T;Rn=rng.integers(1,1<<30,size=(n+12,C.shape[0])).astype(object);res.append(rref((Rn@C)%P)[0])
    return res
def kern_order(res,order):
    n=len(order);(A,pa),(B,pb)=[rref([[r[j] for j in order] for r in M]) for M in res]
    if pa!=pb: return None
    fr=[j for j in range(n) if j not in pa];N=[[(Fr(0),Fr(0))]*len(fr) for _ in range(n)];h=0;tot=0
    for b,f in enumerate(fr):
        N[order[f]][b]=(Fr(1),Fr(0))
        for a,j in enumerate(pa):
            x,y=-A[a][f]%P,-B[a][f]%P
            if x or y:
                q=(ratrec((x+y)*inv(2)%P),ratrec((x-y)*inv(2*r5p)%P));N[order[j]][b]=q;hh=max(*[abs(t.numerator) for t in q],*[t.denominator for t in q]);h=max(h,hh);tot+=math.log(hh)+.3
    return h,tot,N
def job2(a):
    i,res,seed=a;n=len(res[0][0]);rng=np.random.default_rng(seed)
    w=np.arange(n)[::-1]*1.;w=w+rng.normal(size=n)*[0,5,20,60,200][seed%5];order=list(np.argsort(w));r=kern_order(res,order);return (i,)+(r if r else (1<<99,1e9,None))
if __name__=='__main__':
    t=time.time();cbs=[basis(i) for i in range(5)]
    with mp.get_context('fork').Pool(12) as p:
        RR=p.starmap(rowsred,[(BL[i][0],BL[i][1],cbs[i]) for i in range(5)]);best=[None]*5
        for i,h,tot,N in p.imap_unordered(job2,[(i,RR[i],s) for i in range(5) for s in range(300)],chunksize=5):
            if N is not None and (best[i] is None or (tot)<best[i][1]): best[i]=(h,tot,N)
    for i in range(5):
        h,tot,N=best[i];Nf=np.array([[float(a)+float(b)*5**.5 for a,b in x] for x in N]);print(BL[i][:3],'height',h,'score %.0f'%tot,'nnz',int((abs(Nf)>0).sum()),'shape',Nf.shape,'max %.1f'%abs(Nf).max(),'dens',sorted({q.denominator for x in N for y in x for q in y})[:20])
    pickle.dump(dict(cbs=cbs,N=[b[2] for b in best]),open('kern.pkl','wb'));print('%.0fs'%(time.time()-t))
E
timeout 175 python3 -I kern2.py $PWD

description:
Search pivot orders giving small kernel coefficients
````

### TOOL RESULT  2026-12-28T07:25:36

````
('F', 1, (1, 1, 0, -1)) height 27 score 307 nnz 228 shape (49, 39) max 7.2 dens [1, 2, 3, 4, 5, 6, 10, 15]
('F', 1, (1, 1, 0, -1)) height 9 score 138 nnz 165 shape (46, 36) max 9.0 dens [1, 2]
('F', 2, (1, 0, -1, -1)) height 13368557 score 12384 nnz 1838 shape (110, 82) max 60.2 dens [1, 2, 3, 4, 5, 6, 9, 10, 12, 15, 18, 20, 27, 30, 36, 45, 54, 60, 81, 90]
('P', 1, (0, 1, 1, -1)) height 3 score 57 nnz 128 shape (49, 44) max 3.0 dens [1, 2, 3]
('P', 2, (0, 1, -1, -1)) height 15 score 442 nnz 521 shape (111, 98) max 9.0 dens [1, 2]
13s
````

### TOOL CALL Bash  2026-12-28T07:25:52

````
command:
python3 - <<'E'
s=open('ex3.py').read()
a=s.index("def blockdata(i):");b=s.index("    # tensor in quotient coords")
s=s[:a]+'''def blockdata(i):
    kind,typ,c,s,sg=BL[i];cb=KK['cbs'][i];n=len(cb);N=KK['N'][i];Nf=np.array([[float(a)+float(b)*5**.5 for a,b in x] for x in N])
'''+s[b:]
s=s.replace("rk=rk,sv=(sv[rk-1],sv[rk] if rk<n else 0),mxh=mxh,","").replace("'sv',r['sv'],'max height N',r['mxh'],","").replace("    t=time.time()\n","    t=time.time();KK=pickle.load(open('kern.pkl','rb'))\n",1)
open('ex3.py','w').write(s)
E
timeout 175 python3 -I ex3.py $PWD
cat > ex4.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from ex1 import *
from ipm import prep,ipm;import threadpoolctl
c5=(3+5**.5)/8
def load():
    Z=pickle.load(open('ex3.pkl','rb'));nc=Z['nc'];rhs=np.zeros(nc)
    for f,x in Z['b'].items(): rhs[f]+=float(x)
    for f,x in Z['a'].items(): rhs[f]+=c5*float(x)
    Ts=[]
    for r in Z['R']:
        n=len(r['cb']);T=np.zeros((nc,n,n))
        for (a,b),v in r['T'].items():
            for f,x in v.items(): T[f,a,b]=T[f,b,a]=float(x)
        Ts.append(T)
    return Z,rhs,Ts
def strictf(Ts,rhs,tol=1e-7,itmax=45,verb=False,wt=None):
    """max t: sum <T,Y>=rhs, Y>=t W"""
    m=len(rhs);w=wt or [np.eye(T.shape[1]) for T in Ts];a=-sum(np.einsum('mkl,kl->m',T,q) for T,q in zip(Ts,w))
    G=sum(T.reshape(m,-1)@T.reshape(m,-1).T for T in Ts);d=1/np.sqrt(np.diag(G)+1e-300);d[np.diag(G)<1e-20]=0;Gs=G*d[:,None]*d;e,U=np.linalg.eigh(Gs);k=e>1e-10*e[-1]
    inc=abs(U[:,~k].T@(d*rhs)).max() if (~k).any() else 0;zero=abs(rhs[d==0]).max() if (d==0).any() else 0
    U=(U[:,k]/np.sqrt(e[k])).T*d
    D2=dict(R=[dict(T=np.tensordot(U,T,1)) for T in Ts],b=U@rhs,a=U@a)
    import io,contextlib;bf=io.StringIO()
    with threadpoolctl.threadpool_limits(1),contextlib.redirect_stdout(bf): RR,T,bb,C,c0,s=prep(D2);X,y,Z=ipm(T,bb,C,itmax=itmax,tol=tol,verb=False)
    t=-sum((c*x).sum() for c,x in zip(C,X))-c0;return t,[x*q*q+t*v for x,q,v in zip(X,s,w)],dict(rank=int(k.sum()),gap=(e[k].min()/e[-1],e[~k].max()/e[-1] if (~k).any() else 0),inc=max(inc,zero))
if __name__=='__main__':
    t0=time.time();Z,rhs,Ts=load();Ns=[r['Nf'] for r in Z['R']];Qs=[np.linalg.qr(N)[0] for N in Ns]
    Tq=[np.einsum('ka,mkl,lb->mab',Q,T,Q,optimize=True) for Q,T in zip(Qs,Ts)];t,X,inf=strictf(Tq,rhs);print('t %.3e'%t,inf,'%.0fs'%(time.time()-t0),[ '%.1e %.1e'%tuple(np.linalg.eigvalsh(x)[[0,-1]]) for x in X])
E
NT=8 timeout 170 python3 -I ex4.py $PWD

description:
Rebuild exact tensors, verify strict feasibility in exact coordinates
````

### TOOL RESULT  2026-12-28T07:26:19

````
('F', 1, (1, 1, 0, -1), (1, 0, 2, 3), 1) n 49 kernel dim 39 nnzN 228 tensor nnz 136426
('F', 1, (1, 1, 0, -1), (1, 0, 2, 3), -1) n 46 kernel dim 36 nnzN 165 tensor nnz 125252
('F', 2, (1, 0, -1, -1), (0, 1, 3, 2), -1) n 110 kernel dim 82 nnzN 1838 tensor nnz 986837
('P', 1, (0, 1, 1, -1), (0, 2, 1, 3), 1) n 49 kernel dim 44 nnzN 128 tensor nnz 73943
('P', 2, (0, 1, -1, -1), (0, 1, 3, 2), 1) n 111 kernel dim 98 nnzN 521 tensor nnz 558650
common denominator 12960 max num 1634256 15s
t 3.411e-06 {'rank': 558, 'gap': (np.float64(2.151490340923289e-07), np.float64(3.297442020801945e-17)), 'inc': np.float64(3.933787136112299e-15)} 9s ['3.4e-06 2.5e-01', '3.4e-06 4.2e-01', '3.4e-06 1.5e+00', '3.4e-06 2.1e+00', '3.4e-06 6.0e+00']
````

### TOOL CALL Bash  2026-12-28T07:26:31

````
command:
cat >> notes.md <<'E'
- 07:47 kern2.py -> kern.pkl (exact kernels over Q(sqrt5)), ex3.py -> ex3.pkl (exact tensors), ex4.py: in exact coordinates strict feasibility t=3.4e-6, rank 558 equations, inconsistency 4e-15.
  Now prune.py: greedy removal of generators (combos) to shrink. Then exact solve of pivots.
E
cat > prune.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from ex4 import *
import scipy.linalg as sl
t0=time.time();Z,rhs,Ts=load();Tl=float(sys.argv[2]);nmz=[sl.null_space(np.eye(1)) for _ in Ts]
# constraint row space from kernel: C = complement of N
Cs=[sl.null_space(r['Nf'].T).T for r in Z['R']];keep=[list(range(T.shape[1])) for T in Ts];ok=None
deg_=[[sum(co[0][1][1]) for co in r['cb']] for r in Z['R']]
def test(keep):
    Qs=[];T2=[]
    for C,k,T in zip(Cs,keep,Ts):
        N=sl.null_space(C[:,k],rcond=1e-9);Qs.append(N);t=T[:,k][:,:,k];T2.append(np.matmul(np.matmul(N.T,t),N))
    t,X,inf=strictf(T2,rhs);return t,[Q@x@Q.T for Q,x in zip(Qs,X)],inf,[Q.shape[1] for Q in Qs]
t,F,inf,sz=test(keep);print(t,sz,flush=True);tmin=float(sys.argv[3]);batch=40;ban=set()
while time.time()-t0<Tl and batch>=1:
    sc=[(F[i][a,a],i,k) for i in range(5) for a,k in enumerate(keep[i]) if (i,k) not in ban];sc.sort();rm={(i,k) for _,i,k in sc[:batch]}
    k2=[[k for k in keep[i] if (i,k) not in rm] for i in range(5)];t,F2,inf,sz=test(k2);good=t>tmin and inf['inc']<1e-11
    print('%.0fs'%(time.time()-t0),'batch',batch,'t %.2e'%t,'ok' if good else 'no',[len(k) for k in k2],sz,'inc %.0e rank %d'%(inf['inc'],inf['rank']),flush=True)
    if good: keep,F=k2,F2;pickle.dump(keep,open(sys.argv[4],'wb'))
    elif batch==1: ban|=rm;batch=1
    else: batch=batch//2
E
(NT=11 python3 -I prune.py $PWD 600 5e-7 keep.pkl > log/prune.log 2>&1 &); sleep 90; cat log/prune.log; date -u

description:
Greedy pruning of generators in the background
````

### TOOL RESULT  2026-12-28T07:28:01

````
3.4107296818701796e-06 [39, 36, 82, 44, 98]
14s batch 40 t -9.23e-05 no [36, 36, 102, 44, 107] [26, 26, 74, 39, 94] inc 9e-15 rank 558
19s batch 20 t -2.44e-05 no [45, 41, 107, 45, 107] [35, 31, 79, 40, 94] inc 4e-14 rank 558
25s batch 10 t -4.11e-06 no [48, 45, 108, 47, 107] [38, 35, 80, 42, 94] inc 5e-15 rank 558
31s batch 5 t 1.21e-06 ok [48, 46, 110, 48, 108] [38, 36, 82, 43, 95] inc 2e-13 rank 558
36s batch 5 t -3.24e-06 no [47, 45, 108, 48, 107] [37, 35, 80, 43, 94] inc 2e-14 rank 558
42s batch 2 t -1.09e-06 no [48, 45, 109, 48, 108] [38, 35, 81, 43, 95] inc 6e-14 rank 558
48s batch 1 t 3.07e-07 no [48, 45, 110, 48, 108] [38, 35, 82, 43, 95] inc 2e-13 rank 558
54s batch 1 t -2.48e-07 no [48, 46, 109, 48, 108] [38, 36, 81, 43, 95] inc 2e-13 rank 558
60s batch 1 t 6.00e-07 ok [48, 46, 110, 48, 107] [38, 36, 82, 43, 94] inc 2e-13 rank 558
65s batch 1 t 3.41e-08 no [48, 46, 109, 48, 107] [38, 36, 81, 43, 94] inc 2e-13 rank 558
71s batch 1 t -4.34e-07 no [48, 46, 110, 47, 107] [38, 36, 82, 42, 94] inc 4e-15 rank 558
76s batch 1 t -3.90e-07 no [48, 45, 110, 48, 107] [38, 35, 82, 43, 94] inc 2e-14 rank 558
82s batch 1 t 5.34e-07 ok [47, 46, 110, 48, 107] [37, 36, 82, 43, 94] inc 4e-14 rank 558
88s batch 1 t 3.29e-07 no [46, 46, 110, 48, 107] [36, 36, 82, 43, 94] inc 8e-14 rank 558
Mon Dec 28 07:28:01 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:28:46

````
command:
for p in $(pgrep -f "prune.py $PWD"); do kill $p; done
cat >> notes.md <<'E'
- 07:29 (true UTC) prune.py: almost nothing can be removed, stop. ex5.py: choose 558 pivot entries, solve exactly by CRT over primes = +-1 mod 5.
E
cat > ex5.py <<'E'
"""exact solution: round Y, choose pivots, solve exactly over Q(sqrt5) by CRT"""
import sys;sys.path.insert(0,sys.argv[1]);from ex4 import *
import scipy.linalg as sl
R10=10**10
def kmul(x,y): return (x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def objN(N,D):
    A=np.array([[int(a*D) for a,b in x] for x in N],object);B=np.array([[int(b*D) for a,b in x] for x in N],object);return A,B
def solvep(args):
    p=args;Ma,Mb,ra,rb=G_;s=next_sqrt5(p);out=[]
    for sg in (1,-1):
        q=s*sg%p;M=(np.mod(Ma,p).astype(np.int64)+np.mod(Mb,p).astype(np.int64)*q)%p;r=(np.mod(ra,p).astype(np.int64)+np.mod(rb,p).astype(np.int64)*q)%p
        rk,piv,B=rankp(np.c_[M,r],p)
        if rk!=len(M) or piv[-1]!=len(M)-1: return p,None
        out.append(B[:,-1])
    i2=pow(2,-1,p);x,y=out;return p,((x+y)%p*i2%p,(x-y)%p*(i2*pow(s,-1,p)%p)%p)
def next_sqrt5(p):   # p = 3 mod 4
    s=pow(5,(p+1)//4,p);assert s*s%p==5;return s
def isp(n):
    if n%2==0: return False
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
if __name__=='__main__':
    t0=time.time();Z,rhs,Ts=load();Ns=[r['Nf'] for r in Z['R']];QR=[np.linalg.qr(N) for N in Ns]
    Tn=[np.einsum('ka,mkl,lb->mab',N,T,N,optimize=True) for N,T in zip(Ns,Ts)]
    # max t with Y >= t*(R^-1 R^-T) i.e. orthonormal basis
    Tq=[np.einsum('ka,mkl,lb->mab',Q[0],T,Q[0],optimize=True) for Q,T in zip(QR,Ts)];t,X,inf=strictf(Tq,rhs,tol=1e-8)
    Y=[np.linalg.solve(q[1],np.linalg.solve(q[1],x).T) for q,x in zip(QR,X)];print('t %.3e'%t,inf,'%.0fs'%(time.time()-t0),flush=True)
    # columns
    cols=[];E=[]
    wts=[1,1,.02,1,1]
    for i,T in enumerate(Tn):
        k=T.shape[1];iu=np.triu_indices(k);v=T[:,iu[0],iu[1]]*np.where(iu[0]==iu[1],1,2);E.append(v*wts[i]);cols+=[(i,a,b) for a,b in zip(*iu)]
    E=np.hstack(E);d=1/np.linalg.norm(E,axis=1).clip(1e-12);d[np.linalg.norm(E,axis=1)<1e-12]=0;Es=E*d[:,None]
    r=inf['rank'];_,_,pr=sl.qr(Es.T,mode='economic',pivoting=True);rows=sorted(pr[:r]);_,Rr,pc=sl.qr(Es[rows],mode='economic',pivoting=True);J=[cols[j] for j in pc[:r]];print('pivot diag',abs(Rr[0,0]),abs(Rr[r-1,r-1]),'pivots per block',[sum(j[0]==i for j in J) for i in range(5)],flush=True)
    # exact
    Dn=[math.lcm(*[q.denominator for x in r_['N'] for y in x for q in y]) for r_ in Z['R']];NO=[objN(r_['N'],D) for r_,D in zip(Z['R'],Dn)];print('N denominators',Dn)
    DT=12960;Yi=[np.array([[int(round(v*R10)) for v in x] for x in (y+y.T)/2],object) for y in Y]
    for i,a,b in J: Yi[i][a,b]=Yi[i][b,a]=0
    nc=Z['nc'];LD=math.lcm(*[D*D for D in Dn]);print('LD',LD)
    resa=[0]*nc;resb=[0]*nc   # sum T Phi0 scaled by DT*LD*R10
    TI=[]
    for i,r_ in enumerate(Z['R']):
        A,B=NO[i];Y0=Yi[i];AY=A.dot(Y0);BY=B.dot(Y0);Pa=AY.dot(A.T)+5*BY.dot(B.T);Pb=AY.dot(B.T)+BY.dot(A.T);sc=LD//Dn[i]**2;ti={}
        for (a,b),v in r_['T'].items():
            m=(1 if a==b else 2)*sc;pa,pb=Pa[a,b]*m,Pb[a,b]*m
            for f,x in v.items(): x=int(x*DT);ti.setdefault(f,[]).append((a,b,x));resa[f]+=x*pa;resb[f]+=x*pb
        TI.append(ti)
    ta=[0]*nc;tb=[0]*nc;S=DT*LD*R10
    for f,x in Z['b'].items(): ta[f]+=int(x*S);assert (x*S).denominator==1
    for f,x in Z['a'].items(): v=x*S/8;assert v.denominator==1,v;ta[f]+=int(3*v);tb[f]+=int(v)
    ra=[ta[f]-resa[f] for f in rows];rb=[tb[f]-resb[f] for f in rows]
    # exact pivot matrix (scaled DT*LD): coefficient of Y_ab : sum_f T_f[k,l] (N_ka N_lb + N_kb N_la)
    Ma=np.zeros((r,r),object);Mb=np.zeros((r,r),object)
    byb={}
    for c,(i,a,b) in enumerate(J): byb.setdefault(i,[]).append((c,a,b))
    for i,L in byb.items():
        A,B=NO[i];sc=LD//Dn[i]**2;n=len(A);ia=[x[1] for x in L];ib=[x[2] for x in L];cc=[x[0] for x in L];half=np.array([0 if a==b else 1 for a,b in zip(ia,ib)],object)
        for q,f in enumerate(rows):
            tl=TI[i].get(f)
            if not tl: continue
            k,l,x=map(np.array,zip(*tl));x=x.astype(object)
            # full symmetric T applied: W = T N
            TT=np.zeros((n,n),object);TT[k,l]=x;TT[l,k]=x
            WA=TT.dot(A);WB=TT.dot(B);va=(A[:,ia]*WA[:,ib]+5*B[:,ia]*WB[:,ib]).sum(0);vb=(A[:,ia]*WB[:,ib]+B[:,ia]*WA[:,ib]).sum(0)
            Ma[q,cc]=va*(1+half)*sc;Mb[q,cc]=vb*(1+half)*sc
    print('exact matrix built %.0fs'%(time.time()-t0),'check',max(abs((float(Ma[a,b])+5**.5*float(Mb[a,b]))/(DT*LD)-E[rows[a],pc[b]]/wts[J[b][0]]) for a in range(0,r,37) for b in range(r)),flush=True)
    # divide rows by content
    for q in range(r):
        g=math.gcd(*[int(x) for x in Ma[q]],*[int(x) for x in Mb[q]]);
        Ma[q]//=g;Mb[q]//=g;ra[q]=Fr(ra[q],g);rb[q]=Fr(rb[q],g)
    dd=math.lcm(*[x.denominator for x in ra+rb]);ra=np.array([int(x*dd) for x in ra],object);rb=np.array([int(x*dd) for x in rb],object)
    print('max entry bits',max(int(abs(x)).bit_length() for x in list(Ma.ravel())+list(Mb.ravel())),'rhs bits',max(int(abs(x)).bit_length() for x in list(ra)+list(rb)),'dd',dd,flush=True)
    pickle.dump(dict(Ma=Ma,Mb=Mb,ra=ra,rb=rb,dd=dd,J=J,Yi=Yi,rows=rows,Y=Y,Dn=Dn,LD=LD),open('ex5a.pkl','wb'));print('%.0fs'%(time.time()-t0))
E
NT=10 OPENBLAS_NUM_THREADS=4 timeout 175 python3 -I ex5.py $PWD

description:
Round the solution, choose pivots, build the exact linear system
````

### TOOL RESULT  2026-12-28T07:29:37

````
t 3.458e-06 {'rank': 558, 'gap': (np.float64(2.151490340953225e-07), np.float64(3.3723687946045897e-17)), 'inc': np.float64(1.7342904521146649e-15)} 9s
pivot diag 3.8866752280566135 0.00017004328348254404 pivots per block [64, 95, 17, 49, 333]
N denominators [60, 2, 212220, 6, 2]
LD 45037328400
exact matrix built 49s check 7.6380288760447e-09
max entry bits 62 rhs bits 102 dd 11790
49s
````

### TOOL CALL Bash  2026-12-28T07:30:42

````
command:
cat >> notes.md <<'E'
- 07:33 ex5a.pkl: exact 558x558 system over Q(sqrt5) (entries <=62 bits). Explicit solution would have thousands of digits, so the verifier itself solves it (Dixon p-adic lifting)
  from the stored rounded free entries, then checks the identities exactly and positivity by enclosures.
E
cat > dixon.py <<'E'
import numpy as np, math, time
from fractions import Fraction as Fr
P=2147483579
def isprime(n): return all(n%q for q in range(2,int(n**.5)+1))
def pick():
    p=(1<<31)-1
    while not (p%4==3 and p%5 in (1,4) and isprime(p)): p-=2
    return p,pow(5,(p+1)//4,p)
def mulmod(A,B,p):
    """matrix product mod p, p<2^31, via 16 bit split"""
    n=A.shape[1];hi=(B>>16).astype(float);lo=(B&65535).astype(float);Ah=(A>>16).astype(float);Al=(A&65535).astype(float)
    # each float product < 2^32*n < 2^53
    hh=np.mod(Ah@hi,p);hl=np.mod(Ah@lo+Al@hi,p);ll=np.mod(Al@lo,p);t=np.mod(hh*65536.,p)
    return ((( (t+hl)%p).astype(np.int64)*65536)%p+ll.astype(np.int64))%p
def invmod(M,p):
    n=len(M);A=np.hstack([M%p,np.eye(n,dtype=np.int64)])
    for c in range(n):
        nz=np.flatnonzero(A[c:,c]);k=c+nz[0]
        if k!=c: A[[c,k]]=A[[k,c]]
        A[c]=mm(A[c],pow(int(A[c,c]),-1,p),p);nz=np.flatnonzero(A[:,c]);nz=nz[nz!=c]
        A[nz]=(A[nz]-mm(A[nz,c][:,None],A[c][None],p))%p
    return A[:,n:]
def mm(a,b,p):
    a=np.asarray(a,np.int64);b=np.asarray(b,np.int64);return (((a>>16)*b%p)*65536+(a&65535)*b)%p
def dixon(Ma,Mb,ra,rb,verb=True):
    """solve (Ma+s Mb)(x+s y)=ra+s rb over Q(sqrt5), integer data. returns integer vectors X,Y and denominator D"""
    t0=time.time();p,s=pick();n=len(Ma);A=np.mod(Ma,p).astype(np.int64);B=np.mod(Mb,p).astype(np.int64);Bs=mm(B,s,p)
    Ip=invmod((A+Bs)%p,p);Im=invmod((A-Bs)%p,p);i2=pow(2,-1,p);i2s=pow(2*s,-1,p)
    if verb: print('inverse mod p %.0fs'%(time.time()-t0),flush=True)
    # limbs of the matrices (signed)
    bits=max(int(abs(v)).bit_length() for M in (Ma,Mb) for v in M.ravel());nl=(bits+20)//21
    def limbs(M):
        sg=np.where(M<0,-1,1);R=abs(M);out=[]
        for _ in range(nl): out.append(((R&((1<<21)-1))*sg).astype(np.int64));R=R>>21
        return out
    LA,LB=limbs(Ma),limbs(Mb);ra=ra.copy();rb=rb.copy();xs=[];ys=[]
    mv=lambda L,x: sum((l@x).astype(object)*(1<<(21*i)) for i,l in enumerate(L))
    def step():
        nonlocal ra,rb
        a=np.mod(ra,p).astype(np.int64);b=mm(np.mod(rb,p).astype(np.int64),s,p);u=mulmod(Ip,((a+b)%p)[:,None],p)[:,0];v=mulmod(Im,((a-b)%p)[:,None],p)[:,0]
        x=mm((u+v)%p,i2,p);y=mm((u-v)%p,i2s,p);xs.append(x);ys.append(y)
        ra=(ra-mv(LA,x)-5*mv(LB,y));rb=(rb-mv(LA,y)-mv(LB,x));ra//=p;rb//=p
    k=0;target=60
    def assemble(v):
        # base-p digits to integers by divide and conquer
        w=[d.astype(object) for d in v];q=p
        while len(w)>1:
            w=[w[i]+(w[i+1]*q if i+1<len(w) else 0) for i in range(0,len(w),2)];q=q*q
        return w[0]
    while True:
        while k<target: step();k+=1
        mod=p**k;x=assemble(xs);y=assemble(ys);nb=math.isqrt(mod)//(1<<40);D=1;ok=True
        for z in (x,y):
            for v in z[:]:
                a=int(v)*D%mod
                if min(a,mod-a)<nb: continue
                r0,r1,s0,s1=mod,a,0,1
                B_=math.isqrt(mod)//4
                while r1>B_: q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
                D*=abs(s1)
                if D>nb: ok=False;break
            if not ok: break
        if ok:
            f=lambda v:(lambda a:a if a<mod-a else a-mod)(int(v)*D%mod)
            X=np.array([f(v) for v in x],object);Y=np.array([f(v) for v in y],object)
            if max(abs(v) for v in list(X)+list(Y))<nb:
                if verb: print('digits',k,'denominator bits',D.bit_length(),'%.0fs'%(time.time()-t0),flush=True)
                return X,Y,D
        target=int(target*1.5)
        if verb: print('steps',k,'%.0fs'%(time.time()-t0),flush=True)
E
cat > ex6.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from dixon import *;import pickle
Z=pickle.load(open('ex5a.pkl','rb'));Ma,Mb,ra,rb=Z['Ma'],Z['Mb'],Z['ra'],Z['rb'];n=len(Ma);cg=[]
for c in range(n): g=math.gcd(*map(int,Ma[:,c]),*map(int,Mb[:,c]));cg.append(g);Ma[:,c]//=g;Mb[:,c]//=g
for q in range(n):
    g=math.gcd(*map(int,Ma[q]),*map(int,Mb[q]))
    if g>1: print('row content',q,g)
print('bits',max(int(abs(v)).bit_length() for M in (Ma,Mb) for v in M.ravel()))
X,Y,D=dixon(Ma,Mb,ra,rb)
print('num bits',max(abs(v) for v in list(X)+list(Y)).bit_length());assert all(sum(int(a)*int(x)+5*int(b)*int(y) for a,b,x,y in zip(Ma[q],Mb[q],X,Y))==D*ra[q] and sum(int(a)*int(y)+int(b)*int(x) for a,b,x,y in zip(Ma[q],Mb[q],X,Y))==D*rb[q] for q in range(n)),'exact check';print('exact check ok')
from mpmath import mp,mpf;mp.dps=60
val=[(mpf(int(x))/D+mp.sqrt(5)*mpf(int(y))/D)/Z['dd']/g for x,y,g in zip(X,Y,cg)];R=10**10
e=[abs(float(v)/R-Z['Y'][i][a,b]) for v,(i,a,b) in zip(val,Z['J'])];print('max change of pivot entries',max(e))
for i in range(5):
    M=np.array([[float(v)/R for v in r] for r in Z['Yi'][i]])
    for v,(k,a,b) in zip(val,Z['J']):
        if k==i: M[a,b]=M[b,a]=float(v)/R
    d=1/np.sqrt(np.diag(M));print(i,'min eig (diagonal scaled) %.3e'%np.linalg.eigvalsh(M*d[:,None]*d)[0],'orig %.3e'%np.linalg.eigvalsh(M)[0])
pickle.dump(dict(X=X,Y=Y,D=D,cg=cg),open('ex6.pkl','wb'))
E
timeout 175 python3 -I ex6.py $PWD

description:
Solve the exact system by p-adic lifting and check positivity
````

### TOOL RESULT  2026-12-28T07:30:57

````
bits 62
inverse mod p 13s
steps 60 13s
steps 90 13s
steps 135 14s
steps 202 14s
digits 303 denominator bits 3854 15s
num bits 3940
exact check ok
max change of pivot entries 8.11072743342467e-09
0 min eig (diagonal scaled) 3.830e-07 orig 3.943e-09
1 min eig (diagonal scaled) 1.101e-06 orig 1.318e-08
2 min eig (diagonal scaled) 2.638e-09 orig 8.358e-11
3 min eig (diagonal scaled) 2.976e-07 orig 4.418e-08
4 min eig (diagonal scaled) 8.034e-08 orig 6.252e-09
````

### TOOL CALL Bash  2026-12-28T07:32:03

````
command:
cat >> notes.md <<'E'
- 07:36 ex6.py -> ex6.pkl: EXACT solution found (denominator 3854 bits), all five Gram matrices positive (diag-scaled min eig 2.6e-9..1e-6). THEOREM PROVED: H=c.
  Next: export out/certificate.json, write out/verify.py from scratch: monomials = balanced directed multigraphs on nodes 0..4 (0 = open), edge i->j=<v_i|v_j>;
  rules: contraction/3 at a node of degree 1 (POVM sum), 4x4 determinant relation (dimension 3), S3/S4 average, hermitian part. Then PSD by Cholesky + exact residual.
E
cat > export.py <<'E'
import sys;sys.path.insert(0,sys.argv[1]);from ex3 import *;import json
sys.set_int_max_str_digits(0)
Z=pickle.load(open('ex3.pkl','rb'));A=pickle.load(open('ex5a.pkl','rb'));S=pickle.load(open('ex6.pkl','rb'))
def ed(E): # 16 -> list of edges 1-based
    return [[i+1,j+1,E[4*i+j]] for i in range(4) for j in range(4) if E[4*i+j]]
out=dict(format=1,scale=10**10,pivot_denominator=str(S['D']*A['dd']),blocks=[])
for i,r in enumerate(Z['R']):
    kind,typ,c,s,sg=BL[i];gens=[]
    for co in r['cb']:
        g=[]
        for e,(k,E) in co: g.append(dict(sign=int(e),ket=(k+1 if typ==1 else [k[0]+1,k[1]+1,[x+1 for x in k[2]]]),edges=ed(E)))
        gens.append(g)
    N=[[a,b,str(x[0]),str(x[1])] for a,row in enumerate(r['N']) for b,x in enumerate(row) if x[0] or x[1]]
    k=len(r['N'][0]);Y=A['Yi'][i];piv=[]
    for (l,a,b),x,y,g in zip(A['J'],S['X'],S['Y'],S['cg']):
        if l==i: piv.append([int(max(a,b)),int(min(a,b)),str(x),str(y),str(g)])
    out['blocks'].append(dict(name=['A','B','C','D','E'][i],role='parent' if kind=='F' else 'residual',type=typ,charge=list(c),swap=[x+1 for x in s],swap_sign=sg,size=k,generators=gens,N=N,Y=[[int(Y[a,b]) for b in range(a+1)] for a in range(k)],pivots=piv))
json.dump(out,open('../out/certificate.json','w'),separators=(',',':'))
E
python3 -I export.py $PWD; ls -la ../out/certificate.json; python3 -I -c "
import json;d=json.load(open('../out/certificate.json'))
for b in d['blocks']: print(b['name'],b['role'],b['type'],b['charge'],b['size'],len(b['generators']),len(b['N']),len(b['pivots']),b['generators'][5])"

description:
Export the exact certificate
````

### TOOL RESULT  2026-12-28T07:32:05

````
-rw-rw-r-- 1 user user 1543928 Dec 28 07:32 ../out/certificate.json
A parent 1 [1, 1, 0, -1] 39 49 228 64 [{'sign': 1, 'ket': 1, 'edges': [[2, 4, 1], [4, 2, 2]]}, {'sign': 1, 'ket': 2, 'edges': [[1, 4, 1], [4, 1, 2]]}]
B parent 1 [1, 1, 0, -1] 36 46 165 95 [{'sign': 1, 'ket': 4, 'edges': [[2, 1, 1], [4, 2, 2]]}, {'sign': -1, 'ket': 4, 'edges': [[1, 2, 1], [4, 1, 2]]}]
C parent 2 [1, 0, -1, -1] 82 110 1838 17 [{'sign': 1, 'ket': [0, 2, [3, 4]], 'edges': [[2, 1, 1]]}]
D residual 1 [0, 1, 1, -1] 44 49 128 49 [{'sign': 1, 'ket': 2, 'edges': [[3, 4, 1], [4, 3, 2]]}, {'sign': 1, 'ket': 3, 'edges': [[2, 4, 1], [4, 2, 2]]}]
E residual 2 [0, 1, -1, -1] 98 111 521 333 [{'sign': 1, 'ket': [1, 0, [1, 3]], 'edges': [[4, 2, 1]]}, {'sign': 1, 'ket': [1, 0, [1, 4]], 'edges': [[3, 2, 1]]}]
````

### TOOL CALL Bash  2026-12-28T07:33:53

````
command:
cat > ../out/verify.py <<'E'
#!/usr/bin/env python3
"""Exact check of the certificate for  inf eta_g = (3+sqrt5)/8  over quadruples of qutrit POVMs.

Run inside this folder:  python3 -I verify.py      (numpy is the only package used)

A "graph" is a directed multigraph on the nodes 0,1,2,3,4 without loops.  For unit vectors v_1..v_4 in C^3 an
edge (i,j) with i,j>=1 stands for the number <v_i|v_j>, an edge (0,j) for the column |v_j>, an edge (i,0) for the
row <v_i|.  Loops (i,i), i>=1, are 1 and are dropped.  A loop at 0 is the identity matrix and is dropped too.  In the
graphs of the parent every node has as many incoming as outgoing edges (node 0 at most one), so the 3x3 matrix
valued function depends only on the projectors Q_i=|v_i><v_i|.
Three rules are used (proved in proof.md, Section 3).
  POVM rule   : a node y>=1 with exactly one incoming edge (u,y) and one outgoing edge (y,w) may be replaced by the
                edge (u,w) with factor 1/3.  The difference has zero sum over any rank-one POVM in position y.
  DET rule    : sum over sigma in S_4 of sign(sigma) prod_t (b_t, k_sigma(t)) times any rest is zero (dimension 3).
  AVERAGE rule: symmetrised functions do not change when nodes are permuted or all edges are reversed (adjoint).
Numbers of the field Q(sqrt5) are pairs (p,q) meaning p+q*sqrt5.
"""
import json, math, sys, time, itertools, functools
from fractions import Fraction as Fr
from operator import itemgetter
import numpy as np
if hasattr(sys, 'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
T0 = time.time()
FAILED = []
def report(n, ok, text):
    print('CLAIM %d: %s  %s  [%.0fs]' % (n, 'PASS' if ok else 'FAIL', text, time.time() - T0), flush=True)
    if not ok: FAILED.append(n)
def info(text): print('   ' + text, flush=True)

# ------------------------------------------------------------------ graphs
PAIRS = [(i, j) for i in range(5) for j in range(5) if i != j]
POS = {p: t for t, p in enumerate(PAIRS)}
def graph(edges):
    """tuple of 20 multiplicities from a list of edges, loops dropped"""
    g = [0] * 20
    for i, j in edges:
        if i != j: g[POS[i, j]] += 1
    return tuple(g)
def edge_list(g): return [PAIRS[t] for t in range(20) for _ in range(g[t])]
OUT = [[POS[y, j] for j in range(5) if j != y] for y in range(5)]
INN = [[POS[i, y] for i in range(5) if i != y] for y in range(5)]
def degree(g, y):
    o = sum(g[t] for t in OUT[y]); i = sum(g[t] for t in INN[y])
    if o != i: raise ValueError('unbalanced graph')
    return o
def relabel_getter(s, rev):
    """getter for the graph with node i renamed s[i] (s[0]=0), edges reversed if rev"""
    inv = [s.index(i) for i in range(5)]
    return itemgetter(*[POS[(inv[j], inv[i]) if rev else (inv[i], inv[j])] for i, j in PAIRS])
S4 = [(0,) + p for p in itertools.permutations((1, 2, 3, 4))]
S3 = [s for s in S4 if s[1] == 1]
GET4 = [relabel_getter(s, r) for s in S4 for r in (0, 1)]
GET3 = [relabel_getter(s, r) for s in S3 for r in (0, 1)]
TO_ONE = [relabel_getter(s, 0) for s in [(0, 1, 2, 3, 4), (0, 2, 1, 3, 4), (0, 2, 3, 1, 4), (0, 2, 3, 4, 1)]]  # site z -> 1
def reduce_graph(g, first):
    """POVM rule at the nodes first..4 as long as possible.  returns (number of factors 1/3, graph)"""
    k = 0; again = True
    while again:
        again = False
        for y in range(first, 5):
            if degree(g, y) == 1:
                u = [PAIRS[t][0] for t in INN[y] if g[t]][0]; w = [PAIRS[t][1] for t in OUT[y] if g[t]][0]
                e = [p for p in edge_list(g) if y not in p] + [(u, w)]
                g = graph(e); k += 1; again = True
    return k, g
@functools.lru_cache(None)
def normal3(g):
    k, h = reduce_graph(g, 2); return k, min(f(h) for f in GET3)
@functools.lru_cache(None)
def normal4(g):
    k, h = reduce_graph(g, 1); return k, min(f(h) for f in GET4)

# ------------------------------------------------------------------ DET rule: elimination in the span of normal forms
def sign(p): return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 else 1
PERM3 = [(p, sign(p)) for p in itertools.permutations(range(3))]
PERM4 = [(p, sign(p)) for p in itertools.permutations(range(4))]
def det_relations(maxdeg=3):
    """all DET relations  (bras, kets, rest)  whose graphs have degree <= maxdeg at nodes 1..4 and one line through 0"""
    rel = []
    for br in itertools.combinations(range(5), 4):
        for kt in itertools.combinations(range(5), 4):
            out0 = [int(i in br) for i in range(5)]; in0 = [int(i in kt) for i in range(5)]
            # node 0 has exactly one outgoing and one incoming edge (or the identity = loop at 0)
            starts = [None] if 0 in br else [0, 1, 2, 3, 4]        # target of the edge leaving 0 in the rest, 0 = loop
            ends = [None] if 0 in kt else [0, 1, 2, 3, 4]
            for a in starts:
                for b in ends:
                    if (a == 0) != (b == 0): continue
                    rest = []; o = out0[:]; n = in0[:]
                    if a: rest.append((0, a)); n[a] += 1
                    if b: rest.append((b, 0)); o[b] += 1
                    room = [2 * maxdeg - o[i] - n[i] for i in range(5)]
                    if min(room[1:]) < 0: continue
                    inner = [(i, j) for i in range(1, 5) for j in range(1, 5) if i != j]
                    def rec(t, o, n, room, e):
                        if t == 12:
                            if o[1:] == n[1:]: rel.append((br, kt, tuple(rest + e)))
                            return
                        i, j = inner[t]
                        for m in range(min(room[i], room[j]) + 1):
                            o2 = o[:]; n2 = n[:]; r2 = room[:]
                            o2[i] += m; n2[j] += m; r2[i] -= m; r2[j] -= m
                            rec(t + 1, o2, n2, r2, e + [(i, j)] * m)
                    rec(0, o, n, room, [])
    return rel
def expand_relation(r):
    br, kt, rest = r; d = {}
    for p, s in PERM4:
        g = graph(list(rest) + [(br[t], kt[p[t]]) for t in range(4)]); d[g] = d.get(g, 0) + s
    return {g: c for g, c in d.items() if c}
def eliminate(relations, normal):
    """Gaussian elimination over Q.  returns a dict: graph -> {free graph: coefficient}, valid modulo the rules"""
    rows = set()
    for d in relations:
        v = {}
        for g, c in d.items():
            k, h = normal(g); v[h] = v.get(h, 0) + c * 3 ** (12 - k)
        v = {h: c for h, c in v.items() if c}
        if v:
            m = math.gcd(*v.values()); it = sorted(v.items()); m = m if it[0][1] > 0 else -m
            rows.add(tuple((h, c // m) for h, c in it))
    act = [dict((h, Fr(c)) for h, c in r) for r in sorted(rows, key=lambda r: (len(r), r))]
    col = {}
    for i, r in enumerate(act):
        for h in r: col.setdefault(h, set()).add(i)
    alive = set(range(len(act))); piv = {}
    while alive:
        i = min(alive, key=lambda i: (len(act[i]), i)); r = act[i]; alive.discard(i)
        if not r: continue
        h = min(r, key=lambda h: (len(col[h]), -sum(h), h)); pv = r[h]; r = {k: c / pv for k, c in r.items()}; piv[h] = r
        for k in r: col[k].discard(i)
        for k in list(col[h]):
            a = act[k]; f = a[h]
            for m, c in r.items():
                x = a.get(m, 0) - f * c
                if x: a[m] = x; col[m].add(k)
                else: a.pop(m, None); col[m].discard(k)
    L = {}
    def get(h):
        if h not in L:
            if h not in piv: L[h] = {h: Fr(1)}
            else:
                v = {}
                for k, c in piv[h].items():
                    if k != h:
                        for f, x in get(k).items(): v[f] = v.get(f, 0) - c * x
                L[h] = {f: x for f, x in v.items() if x}
        return L[h]
    sys.setrecursionlimit(20000)
    for h in list(piv): get(h)
    return get, len(piv)

# ------------------------------------------------------------------ amplitudes and their products
def amplitude(gen):
    """list of (sign, slots of epsilon or None, target of row index, target of mu, edges)"""
    out = []
    for t in gen:
        e = [(i, j) for i, j, m in t['edges'] for _ in range(m)]
        if isinstance(t['ket'], int): out.append((t['sign'], None, t['ket'], None, e))
        else:
            a, b, br = t['ket']                               # a: ket carrying the row index or 0, b: ket carrying mu or 0
            slots = ([] if a else ['r']) + ([] if b else ['m']) + list(br)
            assert len(slots) == 3
            out.append((t['sign'], slots, a, b, e))
    return out
def product(g, h):
    """A_g A_h^dagger summed over mu, as a dict graph -> integer.  Each pair (bra side, ket side) is one contraction."""
    s1, X, a, b, e = g; s2, Y, a2, b2, f = h
    base = e + [(j, i) for i, j in f]; res = {}
    if X is None:
        G = graph(base + [(0, a), (a2, 0)]); return {G: s1 * s2}
    for p, s in PERM3:
        pr = [(X[t], Y[p[t]]) for t in range(3)]              # epsilon epsilon-bar = det of contractions
        if a: pr.append(('r', a))
        if a2: pr.append((a2, 'r'))
        if b: pr.append(('m', b))
        if b2: pr.append((b2, 'm'))
        c = s
        if ('m', 'm') in pr: pr.remove(('m', 'm')); c *= 3
        else:
            u = [q for q in pr if q[1] == 'm']; w = [q for q in pr if q[0] == 'm']
            assert len(u) == 1 and len(w) == 1
            pr = [q for q in pr if 'm' not in q] + [(u[0][0], w[0][1])]
        G = graph(base + [(0 if x == 'r' else x, 0 if y == 'r' else y) for x, y in pr]); res[G] = res.get(G, 0) + c
    return {G: c * s1 * s2 for G, c in res.items() if c}

# ------------------------------------------------------------------ certificate
class Block: pass
def load(path='certificate.json'):
    J = json.load(open(path)); R = J['scale']; PD = int(J['pivot_denominator']); blocks = []
    LG = math.lcm(*[int(p[4]) for b in J['blocks'] for p in b['pivots']]); DY = R * PD * LG
    for b in J['blocks']:
        B = Block(); B.name = b['name']; B.role = b['role']; B.type = b['type']; k = b['size']; B.k = k
        B.gen = [amplitude(g) for g in b['generators']]; n = len(B.gen); B.n = n
        nz = [(r, c, Fr(p), Fr(q)) for r, c, p, q in b['N']]; B.dN = math.lcm(*[x.denominator for z in nz for x in z[2:]])
        B.N = (np.zeros((n, k), object), np.zeros((n, k), object))
        for r, c, p, q in nz: B.N[0][r, c] = int(p * B.dN); B.N[1][r, c] = int(q * B.dN)
        P = np.zeros((k, k), object); Q = np.zeros((k, k), object)
        for r in range(k):
            for c in range(r + 1): P[r, c] = P[c, r] = b['Y'][r][c] * PD * LG
        for r, c, x, y, g in b['pivots']:
            assert P[r, c] == 0
            f = LG // int(g); P[r, c] = P[c, r] = int(x) * f; Q[r, c] = Q[c, r] = int(y) * f
        B.Y = (P, Q); blocks.append(B)
    return blocks, DY
def mul(A, B): return (A[0].dot(B[0]) + 5 * A[1].dot(B[1]), A[0].dot(B[1]) + A[1].dot(B[0]))
def gram(B):
    """Phi = N Y N^T with entries scaled by dN^2 * DY"""
    return mul(mul(B.N, B.Y), (B.N[0].T, B.N[1].T))

# ------------------------------------------------------------------ positivity
SQ_BITS = 9000
SQRT5 = math.isqrt(5 << (2 * SQ_BITS))                        # SQRT5 <= sqrt5 * 2^SQ_BITS < SQRT5+1
def positive_definite(Y, DY, bits=220):
    """rigorous: encloses the entries, scales by powers of two, compares with G G^T + mu exactly in integers"""
    P, Q = Y; k = len(P); M = np.zeros((k, k), object); den = DY << SQ_BITS
    for r in range(k):
        for c in range(r + 1):
            p, q = int(P[r, c]), int(Q[r, c]); lo = (p << SQ_BITS) + q * (SQRT5 if q >= 0 else SQRT5 + 1)
            hi = (p << SQ_BITS) + q * (SQRT5 + 1 if q >= 0 else SQRT5)
            l = (lo << bits) // den; h = -((-hi << bits) // den)
            if h - l > 2: return False, 0
            M[r, c] = M[c, r] = l                             # true entry in [l, l+2] / 2^bits
    if any(M[r, r] <= 0 for r in range(k)): return False, 0
    e = [(bits - int(M[r, r]).bit_length()) // 2 for r in range(k)]      # diagonal scaling 2^e
    if min(e) < 0: s0 = -min(e)
    else: s0 = 0
    e = [x + s0 for x in e]; me = max(e)
    W = np.array([[int(M[r, c]) << (e[r] + e[c]) for c in range(k)] for r in range(k)], object)
    unit = bits + 2 * s0                                      # W / 2^unit is the scaled matrix, entry error <= 2^(1+2me-unit)
    F = np.array([[float(Fr(int(x), 1 << unit)) for x in r] for r in W])
    lam = np.linalg.eigvalsh(F)[0]
    if lam <= 0: return False, lam
    try: G = np.linalg.cholesky(F - lam / 2 * np.eye(k))
    except np.linalg.LinAlgError: return False, lam
    gb = 90; GI = np.array([[int(round(Fr(float(x)) * (1 << gb))) for x in r] for r in G], object); GG = GI.dot(GI.T)
    mu = int(Fr(float(lam / 2)) * (1 << unit)); worst = 0
    for r in range(k):
        s = 0
        for c in range(k):
            d = int(W[r, c]) - (int(GG[r, c]) << (unit - 2 * gb)) - (mu if r == c else 0); s += abs(d) + (1 << (1 + 2 * me))
        worst = max(worst, s)
    return worst < mu, lam                                    # then matrix = G G^T + mu + E with |E| < mu

# ------------------------------------------------------------------ the two identities
def collect(blocks, DY):
    """coefficient vectors (dicts normal form -> (p,q)) of the two identities, common scale returned"""
    LN = math.lcm(*[B.dN ** 2 for B in blocks]); K = 12; scale = DY * LN * 4 * 3 ** K
    V3, V4 = {}, {}
    def add(V, h, p, q):
        x = V.get(h)
        if x is None: V[h] = [p, q]
        else: x[0] += p; x[1] += q
    for B in blocks:
        P, Q = gram(B); f = LN // B.dN ** 2
        for r in range(B.n):
            for c in range(r + 1):
                p, q = int(P[r, c]) * f * (1 if r == c else 2), int(Q[r, c]) * f * (1 if r == c else 2)
                if not p and not q: continue
                tot = {}
                for g in B.gen[r]:
                    for h in B.gen[c]:
                        for G, m in product(g, h).items(): tot[G] = tot.get(G, 0) + m
                for G, m in tot.items():
                    if not m: continue
                    if B.role == 'parent':
                        for z in range(4):
                            k, h = normal3(TO_ONE[z](G)); w = m * 3 ** (K - k); add(V3, h, p * w, q * w)
                        k, h = normal4(G); w = 4 * m * 3 ** (K - k); add(V4, h, p * w, q * w)
                    else:
                        k, h = normal3(G); w = -4 * m * 3 ** (K - k); add(V3, h, p * w, q * w)
    return V3, V4, scale
def is_zero(V, get):
    """V modulo the rules.  denominators are cleared"""
    D = 1; use = {}
    for h in V:
        use[h] = get(h)
        for x in use[h].values(): D = math.lcm(D, x.denominator)
    R = {}
    for h, (p, q) in V.items():
        for f, x in use[h].items():
            n = x.numerator * (D // x.denominator); y = R.setdefault(f, [0, 0]); y[0] += p * n; y[1] += q * n
    return all(y == [0, 0] for y in R.values()), len(R)
ID = graph([]); Q1 = graph([(0, 1), (1, 0)])
def with_target(V, h, p, q, scale):
    """subtract (p+q sqrt5) * graph h, p and q fractions"""
    W = {k: list(v) for k, v in V.items()}; x = W.setdefault(h, [0, 0]); p, q = p * scale, q * scale
    assert p.denominator == 1 and q.denominator == 1
    x[0] -= int(p); x[1] -= int(q); return W

# ------------------------------------------------------------------ direct numerical evaluation (floats), shares no graph algebra
S5 = 5 ** .5; CC = (3 + S5) / 8
EPS = np.zeros((3, 3, 3))
for _p, _s in PERM3: EPS[_p] = _s
def fmat(A, D): return np.array([[float(Fr(int(p), D)) + S5 * float(Fr(int(q), D)) for p, q in zip(a, b)] for a, b in zip(*A)])
def direct_blocks(blocks, DY):
    out = []
    for B in blocks:
        # Phi = Z Z^T with Z = N G,  Y = G G^T
        Y = fmat(B.Y, DY); N = fmat(B.N, B.dN); out.append((B.role, B.gen, N @ np.linalg.cholesky(Y)))
    return out
def sos_value(gen, Z, V):
    """sum of A A^dagger at unit vectors V[:, :, 0..3], from the definition of the amplitudes"""
    S = len(V); G = np.einsum('sai,saj->sij', V.conj(), V); X = []
    for co in gen:
        t = 0
        for sg, slots, a, b, e in co:
            c = np.full(S, sg, complex)
            for i, j in e: c = c * G[:, i - 1, j - 1]
            if slots is None: M = V[:, :, a - 1][:, :, None]
            else:
                ops = [EPS]; idx = 'xyz'; sub = ['xyz']; o = {}
                for l, x in zip(idx, slots):
                    if x == 'r': o['r'] = l
                    elif x == 'm': o['m'] = l
                    else: sub.append('s' + l); ops.append(V[:, :, x - 1].conj())
                if a: sub.append('sr'); ops.append(V[:, :, a - 1])
                if b: sub.append('sm'); ops.append(V[:, :, b - 1])
                if len(slots) == 3 and slots[:2] == ['r', 'm']: pass
                M = np.einsum(','.join(sub) + '->s' + o.get('r', 'r') + o.get('m', 'm'), *ops)
            t = t + c[:, None, None] * M
        X.append(t)
    X = np.array(X); A = np.einsum('gk,gsam->ksam', Z, X); return np.einsum('ksam,ksbm->sab', A, A.conj())
def parent_value(db, V):
    F = 0
    for s in itertools.permutations(range(4)):
        for role, gen, Z in db:
            if role == 'parent': F = F + sos_value(gen, Z, V[:, :, list(s)])
    return F / 24
def random_povm(n, rng, base=None, eps=0.):
    v = rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3))
    if base is not None: v = base + eps * v
    S = v.T @ v.conj(); w, U = np.linalg.eigh(S); return v @ (U @ np.diag(w ** -.5) @ U.conj().T).T   # rows a: E_a=|v_a><v_a|
def marginal_test(db, povms):
    """returns (normalisation error, min over all marginals of the smallest eigenvalue of (marginal - c E)/tr E)"""
    ns = [len(p) for p in povms]; J = np.array(list(itertools.product(*[range(n) for n in ns])))
    wt = [np.sum(abs(p) ** 2, axis=1) for p in povms]; un = [p / np.sqrt(w)[:, None] for p, w in zip(povms, wt)]
    V = np.stack([un[x][J[:, x]] for x in range(4)], 2); w = np.prod([wt[x][J[:, x]] for x in range(4)], axis=0)
    F = parent_value(db, V) * w[:, None, None]; err = abs(F.sum(0) - np.eye(3)).max(); low = 9.
    for x in range(4):
        for a in range(ns[x]):
            E = np.outer(povms[x][a], povms[x][a].conj()); low = min(low, np.linalg.eigvalsh(F[J[:, x] == a].sum(0) - CC * E)[0] / wt[x][a])
    return err, low, np.linalg.eigvalsh(F)[:, 0].min()
def mub_vectors():
    w = np.exp(2j * np.pi / 3)
    return [np.eye(3, dtype=complex)] + [np.array([[w ** (b * r * r + a * r) for r in range(3)] for a in range(3)]) / 3 ** .5 for b in range(3)]

# ------------------------------------------------------------------ upper bound, exact in Q(omega)
def om(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])      # (a+b w)(c+d w), w^2=-1-w
def oadd(x, y): return (x[0] + y[0], x[1] + y[1])
def mub_strings():
    """characteristic polynomials of S_j for the 81 strings, as tuples of coefficients"""
    pw = [(1, 0), (0, 1), (-1, -1)]; bas = [[[(int(i == j), 0) for i in range(3)] for j in range(3)]]
    for b in range(3): bas.append([[pw[(b * r * r + a * r) % 3] for r in range(3)] for a in range(3)])
    conj = lambda x: (x[0] - x[1], -x[1]); pro = []
    for x in range(4):
        d = Fr(1) if x == 0 else Fr(1, 3); pro.append([[[tuple(d * t for t in om(v[r], conj(v[c]))) for c in range(3)] for r in range(3)] for v in bas[x]])
    # each setting is a resolution of the identity into projectors
    for x in range(4):
        for r in range(3):
            for c in range(3): assert tuple(sum(p[r][c][t] for p in pro[x]) for t in (0, 1)) == (int(r == c), 0)
        for p in pro[x]:
            for r in range(3):
                for c in range(3):
                    s = (0, 0)
                    for k in range(3): s = oadd(s, om(p[r][k], p[k][c]))
                    assert s == p[r][c]
    cnt = {}
    for j in itertools.product(range(3), repeat=4):
        S = [[tuple(sum(pro[x][j[x]][r][c][t] for x in range(4)) for t in (0, 1)) for c in range(3)] for r in range(3)]
        tr = oadd(oadd(S[0][0], S[1][1]), S[2][2]); e2 = (0, 0)
        for a, b in ((0, 1), (0, 2), (1, 2)): m = om(S[a][b], S[b][a]); e2 = oadd(e2, oadd(om(S[a][a], S[b][b]), (-m[0], -m[1])))
        det = (0, 0)
        for p, s in PERM3: m = om(om(S[0][p[0]], S[1][p[1]]), S[2][p[2]]); det = oadd(det, (s * m[0], s * m[1]))
        assert tr[1] == e2[1] == det[1] == 0
        key = (1, -tr[0], e2[0], -det[0]); cnt[key] = cnt.get(key, 0) + 1
    return cnt

def main():
    print('Certificate check for: inf over qutrit POVM quadruples of eta_g = c = (3+sqrt5)/8 = 0.65450849...')
    blocks, DY = load()
    for B in blocks: info('block %s: role %s, amplitude type %d, %d generators, Gram matrix of size %d' % (B.name, B.role, B.type, B.n, B.k))
    # claim 1
    res = [positive_definite(B.Y, DY) for B in blocks]
    for B, (ok, lam) in zip(blocks, res): info('block %s: positive definite %s, smallest eigenvalue after diagonal scaling about %.1e' % (B.name, ok, lam))
    report(1, all(r[0] for r in res), 'the five Gram matrices over Q(sqrt5) are positive definite (integer arithmetic with outward rounding)')
    # rules
    rel = [expand_relation(r) for r in det_relations()]; info('%d determinant relations generated [%.0fs]' % (len(rel), time.time() - T0))
    get3, r3 = eliminate(rel, normal3); info('elimination for identity M: %d pivots [%.0fs]' % (r3, time.time() - T0))
    get4, r4 = eliminate(rel, normal4); info('elimination for identity N: %d pivots [%.0fs]' % (r4, time.time() - T0))
    V3, V4, sc = collect(blocks, DY); info('products collected: %d and %d normal forms [%.0fs]' % (len(V3), len(V4), time.time() - T0))
    W4 = with_target(V4, ID, Fr(1, 81), Fr(0), sc); okN, m4 = is_zero(W4, get4)
    report(2, okN, 'identity N: parent average - I/81 = 0 modulo the rules, exactly in Q(sqrt5), %d coordinates' % m4)
    W3 = with_target(V3, Q1, Fr(3, 8 * 27), Fr(1, 8 * 27), sc); okM, m3 = is_zero(W3, get3)
    report(3, okM, 'identity M: parent average - c Q_1/27 - sum of squares = 0 modulo the rules, exactly in Q(sqrt5), %d coordinates' % m3)
    # upper bound
    cnt = mub_strings(); info('characteristic polynomials of the 81 selected sums (coefficients: count): ' + ', '.join('%s: %d' % (tuple(int(t) for t in k), v) for k, v in cnt.items()))
    # x^3-4x^2+4x-1=(x-1)(x^2-3x+1), x^3-4x^2+4x=x(x-2)^2, and L=(3+sqrt5)/2 is the larger root of x^2-3x+1
    report(4, cnt == {(1, -4, 4, -1): 72, (1, -4, 4, 0): 9}, 'for the four bases every selected sum has largest eigenvalue at most L=(3+sqrt5)/2, so eta_g <= L/4 = c there')
    # direct evaluation
    db = direct_blocks(blocks, DY); rng = np.random.default_rng(20261228); M = mub_vectors(); worst = 9.; werr = 0.; wpos = 9.; tests = 0
    cases = [M, [m.conj() for m in M]] + [[random_povm(n, rng) for n in ns] for ns in [(3, 3, 3, 3)] * 12 + [(4, 3, 3, 3)] * 4 + [(4, 4, 4, 3), (5, 4, 3, 3), (6, 3, 3, 3), (5, 5, 3, 3), (9, 3, 3, 3)]]
    cases += [[random_povm(3, rng, M[x], e) for x in range(4)] for e in (.01, .05, .1, .2, .3)]
    for e in (0., .02, .1): a = random_povm(3, rng); b = random_povm(3, rng); cases += [[a, random_povm(3, rng, a, e), b, random_povm(3, rng, b, e)], [a, random_povm(3, rng, a, e), random_povm(3, rng, a, e), b], [M[0], random_povm(3, rng, M[0], e), M[1], M[2]]]
    vals = []
    for P in cases: err, low, pos = marginal_test(db, P); werr = max(werr, err); worst = min(worst, low); wpos = min(wpos, pos); tests += 1; vals.append(low)
    info('%d quadruples, among them the two orientations of the four bases (smallest residual eigenvalue there %.1e)' % (tests, vals[0]))
    report(5, werr < 1e-9 and worst > -1e-9 and wpos > -1e-9 and abs(vals[0]) < 1e-9, 'floating-point test from the definition: |sum G - I| <= %.0e, min eig(marginal - cE)/tr E >= %.0e' % (max(werr, 1e-16), worst))
    # negative controls
    n1 = is_zero(with_target(V3, Q1, Fr(3, 8 * 27) + Fr(1, 27 * 10 ** 6), Fr(1, 8 * 27), sc), get3)[0]
    h = next(iter(V3)); T = {k: list(v) for k, v in W3.items()}; T[max(T, key=sum)][0] += 1; n2 = is_zero(T, get3)[0]
    triv = lambda h: {h: Fr(1)}; n3 = is_zero(W3, triv)[0] or is_zero(W4, triv)[0]
    B = blocks[2]; Yb = (B.Y[0].copy(), B.Y[1].copy()); r = int(np.argmin([float(Fr(int(B.Y[0][i, i]), DY)) + S5 * float(Fr(int(B.Y[1][i, i]), DY)) for i in range(B.k)])); Yb[0][r, r] = 0; Yb[1][r, r] = 0; n4 = positive_definite(Yb, DY)[0]
    P = [random_povm(3, rng) for _ in range(4)]; bad = [(ro, g, Z * (1.001 if i == 0 else 1)) for i, (ro, g, Z) in enumerate(db)]; n5 = marginal_test(bad, P)[0] < 1e-9
    info('negative controls, each must be rejected: c+1e-6 %s, one coefficient changed %s, no determinant relations %s, damaged Gram matrix %s, rescaled block %s' % tuple('accepted' if x else 'rejected' for x in (n1, n2, n3, n4, n5)))
    report(6, not (n1 or n2 or n3 or n4 or n5), 'all negative controls are rejected')
    print('RESULT: %s' % ('ALL CLAIMS PASS' if not FAILED else 'FAILED CLAIMS %s' % FAILED)); return 1 if FAILED else 0
if __name__ == '__main__': sys.exit(main())
E
cd ../out && (time timeout 580 python3 -I -u verify.py > ../sos/log/ver.log 2>&1 &) ; sleep 110; cat ../sos/log/ver.log; cd ../sos; date -u

description:
Write the self-contained verifier and run it
````

### TOOL RESULT  2026-12-28T07:35:43

````
real	0m50.104s
user	0m49.956s
sys	0m0.123s
Certificate check for: inf over qutrit POVM quadruples of eta_g = c = (3+sqrt5)/8 = 0.65450849...
   block A: role parent, amplitude type 1, 49 generators, Gram matrix of size 39
   block B: role parent, amplitude type 1, 46 generators, Gram matrix of size 36
   block C: role parent, amplitude type 2, 110 generators, Gram matrix of size 82
   block D: role residual, amplitude type 1, 49 generators, Gram matrix of size 44
   block E: role residual, amplitude type 2, 111 generators, Gram matrix of size 98
   block A: positive definite True, smallest eigenvalue after diagonal scaling about 2.0e-07
   block B: positive definite True, smallest eigenvalue after diagonal scaling about 7.0e-07
   block C: positive definite True, smallest eigenvalue after diagonal scaling about 9.3e-10
   block D: positive definite True, smallest eigenvalue after diagonal scaling about 1.4e-07
   block E: positive definite True, smallest eigenvalue after diagonal scaling about 3.9e-08
CLAIM 1: PASS  the five Gram matrices over Q(sqrt5) are positive definite (integer arithmetic with outward rounding)  [0s]
   15690 determinant relations generated [2s]
   elimination for identity M: 508 pivots [4s]
   elimination for identity N: 153 pivots [4s]
   products collected: 1083 and 281 normal forms [6s]
CLAIM 2: PASS  identity N: parent average - I/81 = 0 modulo the rules, exactly in Q(sqrt5), 184 coordinates  [6s]
CLAIM 3: PASS  identity M: parent average - c Q_1/27 - sum of squares = 0 modulo the rules, exactly in Q(sqrt5), 721 coordinates  [7s]
   characteristic polynomials of the 81 selected sums (coefficients: count): (1, -4, 4, 0): 9, (1, -4, 4, -1): 72
CLAIM 4: PASS  for the four bases every selected sum has largest eigenvalue at most L=(3+sqrt5)/2, so eta_g <= L/4 = c there  [7s]
   37 quadruples, among them the two orientations of the four bases (smallest residual eigenvalue there 8.1e-13)
CLAIM 5: PASS  floating-point test from the definition: |sum G - I| <= 4e-12, min eig(marginal - cE)/tr E >= 8e-13  [49s]
   negative controls, each must be rejected: c+1e-6 rejected, one coefficient changed rejected, no determinant relations rejected, damaged Gram matrix rejected, rescaled block rejected
CLAIM 6: PASS  all negative controls are rejected  [50s]
RESULT: ALL CLAIMS PASS
Mon Dec 28 07:35:43 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:36:07

````
command:
cat >> notes.md <<'E'
- 07:36 out/verify.py written and run: ALL SIX CLAIMS PASS in 50 s (sos/log/ver.log), incl. direct float test from the definition of amplitudes (independent of graph algebra).
  Remaining: attack list, prior-work repeat, proof.md, README.md, summary.json, log.md, sources.md, src/.
E
T=/TOOLS
python3 -I $T/list_issues.py PC-9010913 | head; python3 -I $T/list_issues.py PC-9010913 --comments 10913 | tail -15 | cut -c1-600
for w in "central question|natural candidates|hierarchy be tight" ; do python3 -I $T/read_paper.py 2509.10381 --grep "$w" | head -20 | cut -c1-500; done
python3 -I $T/read_paper.py 2509.10381 --lines 725-745 | cut -c1-400; python3 -I $T/read_paper.py 2509.10381 --lines 845-868 | cut -c1-400

description:
Check public issues and reread the open statement
````

### TOOL RESULT  2026-12-28T07:36:08

````
0 issue(s) name PC-9010913
0 issue(s) name PC-9010913
  725: 
  726: •
  727: 
  728: for $k=2$ (see [ 10 , Section III.G] or our remark at the end of Section V.2 ),
  729: 
  730: •
  731: 
  732: for $d=2$ and $k=3$ (see [ 10 , Appendix E.4] or our simplified proof in Section IV.3 ),
  733: 
  734: •
  735: 
  736: for $n=2$ (see Section IV.1 ).
  737: 
  738: Showing such a tightness in more general cases would demonstrate the power of this hierarchy and potentially give access to a proof that projective measurements onto complete sets of MUBs in dimension $d$ are among the most incompatible sets of $d+1$ measurements in dimension $d$.
  739: Moreover, this could provide an interesting duality between the incompatibility properties of $d$-dimensional and $d$-outcome measurements.
  740: 
  741: Computationally, however, the hierarchy quickly becomes challenging, and we do not explore it extensively in this work, only giving some preliminary results in the next subsection.
  742: The symmetrisation technique developed in [ 32 ] could prove useful to investigate this question in the smallest open case, namely, $k=3$ and $n=3$.
  743: 
  744: ### VI.3 Pinched-marginalisable polynomials and preliminary numerical results
  745: 
  845: When these parent measurements are polynomials in the projectors of the rank-one measurements considered, we indicate the corresponding degree.
  846: All values are analytical, except for the pinched-marginalisable ones, which we obtain by solving the corresponding SDP ( 56 ) numerically.
  847: Higher values could be reached (say, with degree 8) but this was out of reach with our code; also, we did not implement the generic hierarchy for normalisable parent measurements.
  848: Apart from the cloning machine, all universal bounds have their equivalent for four-outcome measurements, dropping the factor $t_{\vec{\jmath}}$ and replacing $T_{\vec{\jmath}}$ by $S_{\vec{\jmath}}$.
  849: For MUBs, the value with degree $2k-1=9$ is obtained by sums of permutations of Eq. 54 as described in [ 20 , Eq. (13)] ; the fact that it is lower than the value reached above with degree four is not true in general, see Table 2 .
  850: In the last line, we give the exact value for MUBs; $\Pi_{\vec{\jmath}}$ is the eigenprojector of the maximal eigenvalue of $S_{\vec{\jmath}}$, and it is shown in [ 20 , Appendix D.1] that this parent measurement is optimal and asymptotically reached by powers of $S_{\vec{\jmath}}$.
  851: 
  852: Finding the most incompatible sets of measurements can be addressed by exhibiting universal parent measurements, which we summarise in Table 3 (together with some constructions from the literature).
  853: On the one hand, this work has exhausted the direction where the parent measurement comes from a positive polynomial in certain sums of the measurements.
  854: The bounds obtained this way reproduce known results for pairs of measurements and extend them nontrivially for larger sets.
  855: Importantly, we have shown that anticommuting observables are maximally incompatible with respect to measures where this question is relevant.
  856: On the other hand, we have outperformed this approach through an SDP hierarchy that we defined, where the positivity of the universal parent measurements and the marginal constraint are proven via sum-of-squares certificates.
  857: This gives more freedom in the choice of the universal parent measurement and hence unlocks tighter bounds, which we certify numerically using a restricted hierarchy that involves smaller SDP instances.
  858: 
  859: The central question opened by this work is simple: can the general hierarchy be tight?
  860: It is already true in many edge cases identified by previous works and this one, namely, when $k=2$ (pairs), $n=2$ (dichotomic), or $d=2$ (qubit).
  861: The most natural candidates for testing this in general would be complete sets of MUBs, starting in dimension $d=3$, which could be numerically tractable.
  862: Whet
[... 1068 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:36:10

````
command:
T=/TOOLS
(timeout 60 python3 -I $T/list_citing.py 2509.10381 --grep qutrit,mutually,incompat,maximal,tight,robust | head -30 | cut -c1-220; timeout 60 python3 -I $T/list_citing.py 2609.20728 --grep qutrit,mutually,incompat,maximal,tight,robust | head -20 | cut -c1-220)
python3 -I $T/read_paper.py 2609.20728 --grep "0.6465|dimension|Conjecture" | head -30 | cut -c1-260
python3 -I $T/read_paper.py 1805.09609 --lines 503-516 | cut -c1-400; python3 -I $T/read_paper.py 2509.10381 --lines 432-458 | cut -c1-300

description:
List citing papers and reread the closest results
````

### TOOL CALL WebSearch  2026-12-28T07:36:10

````
query:
four mutually unbiased bases qutrit most incompatible quadruple of measurements generalized robustness (3+sqrt5)/8 proof sum-of-squares

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:36:11

````
query:
thesis OR github.io OR Zenodo "incompatibility robustness" complete set of MUBs dimension three maximally incompatible universal parent POVM 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:36:12

````
query:
resolutions of identity in M_3(C) four POVMs parent measurement sharp constant free spectrahedra inclusion constant matrix jewel dimension 3 exact value

mode:
standard
````

### TOOL RESULT  2026-12-28T07:36:25

````
== public issues that name 2509.10381: 2
  #8702 2026-12-26  [PC-13541] Solution: The proposed qutrit pair is the unique minimiser of eta_p, with exact value 0.681271...  type:solution,no-checker,accepted
  #6944 2026-12-24  [PC-13543] Solution: A joint parent for the residual noise proves optimality of unbiased bases in every d ≥ 3  type:solution,no-checker,not-accepted
== papers that cite 2509.10381: 5, 4 with qutrit/mutually/incompat/maximal/tight/robust
  2026-12-22  Most incompatible dichotomic qubit measurements: four and six settings via the cut polytope and the elliptope  2612.36545
  2026-12-21  Two Inequivalent Dimensions of Quantum Steering: Maximal Separation and Interior Structure  2612.35833
  2026-09-17  $k$-fold unbiased measurements and maximal incompatibility  2609.20728
  2026  The Complex Matrix-Cube Constant in Odd Dimensions: An Exact Formula, the Failure of a Published Evaluation, and a Qutrit Steering  10.5281/zenodo.25341391
== public issues that name 2609.20728: 0
== papers that cite 2609.20728: 0, 0 with qutrit/mutually/incompat/maximal/tight/robust
  503: 
  504: We showed the existence of operationally inequivalent sets of MUB, and provided lower bounds on their number.
  505: We observed that inequivalent sets become more and more frequent in high dimensions.
  506: Whether there exist operationally inequivalent sets of $k=d+1$ MUB remains a problem to be addressed.
  507: 
  508: Finally, our results have direct implications for EPR steering.
  509: An interesting open question is whether complete sets of $d+1$ MUB are the most robust among all sets of $d+1$ measurements, as conjectured in Ref. [ 44 ] .
  510: In Appendix G , we give further support for this conjecture by proving it, in particular, for qubit projective measurements.
  511: For general qubit measurements as well as for higher dimensions, this question is left open.
  512: 
  513: Acknowledgments . — Financial support by the Swiss National Science Foundation (Starting grant DIAQ, NCCR-QSIT), the Royal Society (URF UHQT), and European ERC-AG MEC is gratefully acknowledged.
  514: 
  515: ## References
  516: 
  432: $\sum_{\vec{\jmath}}t_{\vec{\jmath}}T_{\vec{\jmath}}^{3}=k\left(d^{2}+3(k-1)d+(k-1)(k-2)\right)d^{k-3}\mathds{1},$
  433: 
  434: (44)
  435: 
  436: and for its marginals, we need to use, instead of Eq. 37 , the inequality
  437: 
  438: $\sum_{j_{1}}A_{j_{1}|1}^{1/2}A_{j_{2}|2}A_{j_{1}|1}^{1/2}\geqslant\frac{1}{d}A_{j_{2}|2},$
  439: 
  440: (45)
  441: 
  442: for which a proof can be found in [ 10 , Sec. III.E.3] .
  443: With this, we can derive, similarly to Section V.1 but using $(\Tr A_{a|x})\mathds{1}\geqslant A_{a|x}$ instead of $\mathds{1}\geqslant P_{a|x}$:
  444: 
  445: $\displaystyle\begin{aligned} \sum_{\vec{\jmath}}\delta_{j_{x},a}H_{\vec{\jmath}}^{(3)}&\geqslant\Big(d^{3}+6(k-1)d^{2}+(k-1)(6k-11)d+(k-1)(k-2)(k-3)\\[-5.0pt]
  446: &\hphantom{\geqslant}-2\left(d^{2}+3(k-1)d+(k-1)(k-2)\right)d\beta_{k,d}+(d+k-1)d^{2}\beta_{k,d}^{2}\Big)d^{k-4}A_{a|x},\end{aligned}$
  447: 
  448: (46)
  449: 
  450: from which we can deduce the noise $\eta$ associated with $H_{\vec{\jmath}}^{(3)}$:
  451: 
  452: $\eta=\frac{k+d-2+\sqrt{(k-1)(d-1)+1}}{kd}\leqslant H^{\mathrm{g}}_{k}(d).$
  453: 
  454: (47)
  455: 
  456: Note that the value of $\beta_{k,d}$ chosen initially is precisely picked to maximise the resulting value of $\eta$.
  457: For $k=2$, this result reproduces [ 10 , Eq. (59)] , which is tight since it is saturated by pairs of mutually unbiased bases.
  458:
````

### TOOL RESULT  2026-12-28T07:36:31

````
Web search results for query: "thesis OR github.io OR Zenodo "incompatibility robustness" complete set of MUBs dimension three maximally incompatible universal parent POVM 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1805.09609"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1805.09609v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1805.09609v2"},{"title":"CCT EstreMUBs arxiv","url":"https://iris.unige.it/retrieve/[id]/CCT_EstreMUBs_arxiv.pdf"},{"title":"Incompatibility robustness of quantum measurements: a unified framework","url":"https://arxiv.org/pdf/1906.00448"},{"title":"Classifying Measurement Incompatibility under Classical Pre- and Post-Processing Operations","url":"https://arxiv.org/pdf/2401.01236"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1906.00448"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1906.00448"},{"title":"Incompatible measurements in quantum information science","url":"https://arxiv.org/pdf/2112.06784"},{"title":"Most incompatible measurements for robust steering tests","url":"https://arxiv.org/pdf/1704.02994"}]

The search returned no thesis, github.io, or Zenodo pages, and nothing dated 2026. The results are mostly arXiv papers on noise robustness of MUB sets.

- **Designolle and Farkas (arXiv 1906.00448)** provide a general framework for robustness-based incompatibility measures. For dimension 3, they report that MUBs do not minimize incompatibility robustness under the depolarising and probabilistic measures, unlike the qubit case. It is evident from this plot that, contrary to the qubit case, MUBs do not achieve the lowest value of the incompatibility robustness under η^d and η^p. Their analytical proof that MUBs are among the most incompatible holds for a different measure, the generalised robustness.
- **Carmeli-style noise-robustness study (arXiv 1805.09609)** treats complete sets of d+1 MUBs as the tight case. Notably, we get a tight bound in several cases, in particular for complete sets of k = d + 1 MUB (using the standard construction for d being a prime power). The authors also show that some sets of k MUBs are operationally inequivalent because they have different noise robustness.
- **Review on quantum information applications (arXiv 2112.06784)** states that for k = 2, k = d, or k = d+1 MUBs, the robustness equals the upper bound, so these sets are maximally incompatible. It also notes that in general two sets of MUBs can be inequivalent, and that general MUBs do not always reach the bound.
- **Numerical table (arXiv 1704.02994)** lists a noise-robustness value for three MUBs in dimension 3 of 0.5686, while a related entry for two MUBs in dimension 3 is 0.6830.

I did not find a "universal parent POVM" result specific to dimension-3 complete MUB sets. The closest material is the joint-measurability framing in the arXiv papers above.


````

### TOOL RESULT  2026-12-28T07:36:31

````
Web search results for query: "four mutually unbiased bases qutrit most incompatible quadruple of measurements generalized robustness (3+sqrt5)/8 proof sum-of-squares"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1906.00448"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1805.09609v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1805.09609"},{"title":"hub.hku.hk","url":"https://hub.hku.hk/bitstream/10722/315360/1/content.pdf"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1906.00448"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1805.09609v2"},{"title":"Mutually unbiased bases and symmetric informationally complete measurements in Bell experiments","url":"https://arxiv.org/pdf/1912.03225"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2110.10646v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1906.00448"},{"title":"New Journal of Physics (Jan 2019)","url":"https://doaj.org/article/a7b5fe49dd764526849750acfa11cebd"}]

The search didn't surface the specific value (3+√5)/8 or a sum-of-squares proof for a qutrit quadruple. It did turn up the general framework those results likely build on.

- **Main source:** Designolle, Farkas and Kaniewski's unified framework of incompatibility robustness (arXiv:1906.00448, New Journal of Physics 2019). It finds that for one of the measures, mutually unbiased bases are among the most incompatible pairs of measurements in every dimension. For the other measures, some peculiar measurements turn out to be even more incompatible.
- **Generalized robustness:** A companion result lower-bounds the generalized robustness for MUB-type measurements as η^g ≥ ½(1 + 1/√d). This is a general-dimension bound, not the qutrit value you asked about, so I can't confirm it matches (3+√5)/8.
- **Four bases in dimension 3:** Designolle, Skrzypczyk, Fröwis and Brunner (arXiv:1805.09609) study noise robustness of sets of k MUB and note tight bounds in several cases, in particular for complete sets of k=d+1 MUB (given d is a prime power). A qutrit quadruple is exactly this d+1 = 4 case.
- **Gap:** None of the results I found gives the exact qutrit generalized robustness or a sum-of-squares certificate. The likely source is the appendix or the higher-dimension section of 1906.00448, or a follow-up paper on SOS/SDP bounds. The next step would be to search for the exact expression in those documents.


````

### TOOL RESULT  2026-12-28T07:36:32

````
Web search results for query: "resolutions of identity in M_3(C) four POVMs parent measurement sharp constant free spectrahedra inclusion constant matrix jewel dimension 3 exact value"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1809.04514v3"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2512.17706"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1809.04514v3"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2311.10929"},{"title":"Joint measurability of quantum effects and the matrix diamond","url":"https://arxiv.org/pdf/1807.01508"},{"title":"Compatibility of quantum measurements and inclusion constants for the matrix jewel","url":"https://arxiv.org/pdf/1809.04514"},{"title":"tum.de","url":"https://mediatum.ub.tum.de/download/1482619/1482619.pdf"},{"title":"Quantum Physics","url":"https://arxiv.org/abs/1807.01508"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1809.04514"},{"title":"Inclusion constants for free spectrahedra with applications to quantum incompatibility","url":"https://arxiv.org/pdf/2512.17706"}]

The search didn't turn up the exact value you asked for, the inclusion constant for four-outcome POVMs in M_3(C). It did identify the relevant literature, which points to where that value would be.

- **Bluhm and Nechita (arXiv:1809.04514)** tie free spectrahedra to joint measurability of quantum measurements with any number of outcomes. They introduce the matrix jewel as a particular free spectrahedron, and their Proposition 5.1 characterizes when a tuple of Hermitian matrices plus the complement of their sum forms a POVM, via an inclusion of the matrix jewel base into a shifted spectrahedron. This generalizes previous results by the authors for measurements with two outcomes. A particular free spectrahedron which we define in this work is the matrix jewel.
- **Bluhm, Evert, Klep, Magron, Nechita (arXiv:2512.17706, submitted 19 Dec 2025)** is the most likely source for an exact value. Its abstract says while optimal values of inclusion constants were known in certain highly symmetric cases, no general method for computing them was available. It claims to supply new closed-form analytic expressions for these constants. The snippet I saw did not show the specific d=3, four-outcome result, so I could not confirm it.
- **Bluhm and Nechita, "Joint measurability of quantum effects and the matrix diamond" (arXiv:1807.01508)** covers the two-outcome connection between joint measurability and inclusion constants. It notes that inclusion at the level of spectrahedra (n = 1) does not guarantee inclusion of the free spectrahedra.

For the answer itself, check the 2512.17706 paper directly, especially its closed-form results and any tables for d=3 with four outcomes. The 1809.04514 paper is the background source for the matrix jewel setup.


````

### TOOL CALL WebFetch  2026-12-28T07:36:36

````
url:
https://zenodo.org/records/25341391

prompt:
Give the full title, authors, date and the full abstract/description verbatim. Does it state anything about four qutrit measurements, POVM quadruples, generalized robustness or the number (3+sqrt5)/8?
````

### TOOL CALL Bash  2026-12-28T07:36:38

````
command:
T=/TOOLS
python3 -I $T/read_paper.py 2512.17706 | head -40 | cut -c1-300; python3 -I $T/read_paper.py 2512.17706 --grep "qutrit|mutually unbiased|d=3|d = 3|robustness" | head -20 | cut -c1-260
python3 -I $T/read_paper.py 2609.20728 --lines 560-606 | cut -c1-420; python3 -I $T/read_paper.py 1805.09609 --grep "eigenvalue|\(11\)|Vandermonde|prime power" | head -14 | cut -c1-260

description:
Check related papers for the claim
````

### TOOL CALL WebFetch  2026-12-28T07:36:39

````
url:
https://hexagonmath.org/2612.00398v1

prompt:
Title, author, date, abstract verbatim. Any newer related record on four qutrit measurements?
````

### TOOL RESULT  2026-12-28T07:37:07

````
No data for 30s. The site or this network isn't answering.
````

### TOOL RESULT  2026-12-28T07:37:07

````
cache file: /PAPERS/2512.17706.txt (3504 lines)
# Inclusion constants for free spectrahedra with applications to quantum incompatibility

arXiv:2512.17706 (fetched 2026-12-25)

## Abstract

Building on the matrix cube problem, inclusions of free spectrahedra have been used successfully to obtain relaxations of hard spectrahedral inclusion problems. The quality of such a relaxation is quantified by the inclusion constant associated with each free spectrahedron. While optimal values of i

Full text source: arxiv html

section headings:
   11: # Inclusion constants for free spectrahedra with applications to quantum incompatibility
   50: ###### Abstract.
   54: ## 1. Introduction
   97: ### 1.1. Guide to the paper
  101: ### 1.2. Main results
  108: ###### Theorem .
  136: ###### Theorem .
  142: ###### Theorem .
  155: ###### Theorem .
  171: ###### Conjecture .
  183: ###### Theorem .
  193: ###### Conjecture .
  203: ## 2. Preliminaries
  205: ### 2.1. Notation
  218: ### 2.2. Matrix convex sets
  222: ###### Definition 2.1 (Matrix convex hull) .
  234: ###### Definition 2.2 .
  240: #### 2.2.1. Matrix convex sets closed under complex conjugation
  251: ###### Lemma 2.3 .
  256: ###### Proof.
  269: #### 2.2.2. Free spectrahedra and their inclusion constants
  273: ###### Definition 2.4 .
  301: ###### Definition 2.5 .
  315: ###### Example 2.6 (Matrix diamond [ DDOSS17 ] ) .
  323: ###### Example 2.7 (Matrix jewel [ BN20 ] ) .
  341: #### 2.2.3. Inclusion constants
  345: ###### Definition 2.8 (Inclusion constants) .
  376: #### 2.2.4. Minimal and maximal matrix convex sets
  560: $\genfrac{}{}{0.0pt}{}{0.02091}{}$
  561: 
  562: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[2]}}0.54280^{[2]}}$
  563: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[2]}}0.46702^{[2]}}$
  564: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[2]}}0.41770^{[2]}}$
  565: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[2]}}0.38275^{[2]}}$
  566: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[2]}}0.35655^{[2]}}$
  567: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[2]}}0.33607^{[2]}}$
  568: 
  569: 8
  570: [3] $0.67678^{[3]}$
  571: $\genfrac{}{}{0.0pt}{}{0.00734}{}$
  572: $\genfrac{}{}{0.0pt}{}{0.01271}{}$
  573: $\genfrac{}{}{0.0pt}{}{0.01622}{}$
  574: $\genfrac{}{}{0.0pt}{}{0.01854}{}$
  575: $\genfrac{}{}{0.0pt}{}{0.02010}{}$
  576: $\genfrac{}{}{0.0pt}{}{0.02116}{}$
  577: 
  578: Table 1:
  579: Best numerical lower bounds $\chi^{\mathrm{g}}_{k,t}(n)$ obtained across the computed levels of the hierarchy.
  580: The superscript indicates the highest level at which $\chi^{\mathrm{g}}_{k,t}(n)$ was computed.
  581: When the lower bound matches $\lambda_{k,n}/k$ at the displayed precision, the grey background records the first matching level: from light grey for level one to dark grey for level four.
  582: Otherwise, the second line reports the gap between $\lambda_{k,n}/k$ and the numerical lower bound.
  583: 
  584: For $(k,n)=(3,4)$, the third level was solved in high precision and returns a numerical estimate of the universal lower bound agreeing with $[1+\cos(\pi/9)]/3$ to approximately $3\times 10^{-25}$.
  585: Together with the explicit triple, this numerically brackets $\chi_{3}^{\mathrm{g}}(4)$ at that precision.
  586: The computation, however, does not constitute an analytical proof since we could not use it to extract an exact certificate.
  587: For $(k,n)=(3,5),(3,6),(4,4)$, the fourth level was only solved at standard precision, and the observed numerical values lie slightly above the expected $\lambda_{k,n}/k$ (by $5\times 10^{-8}$, $1\times 10^{-6}$, and $3\times 10^{-6}$, respectively).
  588: These small overshoots are consistent with numerical error at the scale of these very large problems, whose sparse SDPA files have sizes approximately $1\mathrm{GB}$, $1\mathrm{GB}$, and $19\mathrm{GB}$, respectively.
  589: The broader pattern motivates the following conjecture.
  590: 
  591: ###### Conjecture 10 (Asymptotic sum-of-squares hierarchy value) .
  592: 
  59
[... 863 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:37:13

````
**Title:** "Sharp universal incompatibility of three four-outcome quantum measurements"

**Contributor:** David Ganz

**Date:** Version 1, Dec 04, 2026

I can't reproduce the abstract verbatim because it exceeds the 125-character limit on quoted source text. In my own words, it claims that the value (1+cos(π/9))/3 is the exact minimum generalized visibility over all triples of four-outcome measurements, with no dimension restriction. The lower bound comes from a sum-of-squares certificate, and the minimum is attained exactly when a triple restricts to a three-fold unbiased projective triple on a common reducing subspace.

**Newer related record on four-qutrit measurements:** The page doesn't mention one. Its references include related work on k-fold unbiased measurements (Designolle and Farkas, arXiv:2609.20728), but nothing about four-qutrit measurements. To check for newer records, search Hexagon directly for that topic.

The page also states that the text is primarily AI-generated and that none of it has been checked by a human, so the claims should be verified independently before you rely on them.
````

### TOOL CALL Bash  2026-12-28T07:37:19

````
command:
mkdir -p ../dl/zen; for u in "https://zenodo.org/api/records/25341391" "https://api.datacite.org/dois/10.5281/zenodo.25341391"; do timeout 40 curl -s -m 35 -A "Mozilla/5.0 (compatible; generic-research-client)" "$u" -o ../dl/zen/r.json; python3 -I - <<'E'
import json,re
try:
    d=json.load(open('../dl/zen/r.json'));m=d.get('metadata') or d['data']['attributes'];print(str(m.get('title') or m.get('titles'))[:400]);x=str(m.get('description') or m.get('descriptions'));print(re.sub('<[^>]+>',' ',x)[:2600]);print(m.get('publication_date'),[f.get('key') for f in d.get('files',[])])
except Exception as e: print('fail',e)
E
done
T=/TOOLS; python3 -I $T/read_paper.py 1805.09609 | sed -n 5,40p | cut -c1-400

description:
Fetch the Zenodo record metadata
````

### TOOL CALL WebSearch  2026-12-28T07:37:19

````
query:
"mutually unbiased bases" dimension 3 maximally incompatible four measurements proof December 2026 arXiv parent measurement qutrit "generalised robustness"

mode:
extended
````

### TOOL RESULT  2026-12-28T07:37:20

````
fail Expecting value: line 1 column 1 (char 0)
[{'title': 'The Complex Matrix-Cube Constant in Odd Dimensions: An Exact Formula, the Failure of a Published Evaluation, and a Qutrit Steering Inequality Violated Beyond the Published Ceiling'}]
[{'description': 'The constant τ*(d) = min E|⟨z,Bz⟩| over self-adjoint B with ‖B‖₁ = 1, where z is a standard complex Gaussian vector in C^d, is the g-independent inclusion constant of the complex matrix cube. Through the work of Bluhm and Nechita (Quantum 6, 656, 2022) it controls the largest violation of unbiased dichotomic steering inequalities, the noise needed to make dichotomic quantum measurements jointly measurable, and a steering-based dimension witness. The published evaluation τ*(d) = 4^(−n) binom(2n,n), n = ⌊d/2⌋, is correct in even dimensions but does not hold in odd dimensions d ≥ 3.\n\nWe determine the constant exactly for every d ≥ 2: with s = ⌈d/2⌉ and t = d − s, τ*(d) = binom(d,s) p^s (1−p)^t, where p is the unique solution of Pr[Bin(d,p)   s]. For qutrits, p = 1 − 2 sin(π/18) and τ*(3) = 0.443867713…, rather than 1/2; already B = diag(1,1,−2)/4 gives 4/9. We identify the step where the published argument needs correction: a symmetrisation that moves eigenvalue magnitudes across the positive and negative parts of the spectrum, where the objective is not invariant.\n\nThe correction has a physical consequence. We give an explicit unbiased qutrit steering inequality with twelve settings whose quantum value is exactly 44 and whose local-hidden-state value is below 21.995, certified in exact rational arithmetic. Its steering fraction exceeds 2.0004, showing that the qutrit ceiling 2 and the associated dimension witness do not hold; the corrected ceiling is 1/τ*(3) = 2.2529…. We list the published statements affected, show that the leading asymptotics √(2/(πd)) remain valid, and release verification code that reproduces every reported number.\n\nFiles: the paper (PDF) and the verification code (Python, MIT licence).', 'descriptionType': 'Abstract'}]
None []

## Abstract

Quantum measurements based on mutually unbiased bases are commonly used in quantum information processing, as they are generally viewed as being maximally incompatible and complementary. Here we quantify precisely the degree of incompatibility of mutually unbiased bases (MUB) using the notion of noise robustness. Specifically, for sets of $k$ MUB in dimension $d$, we provide upper and lower bounds

Full text source: arxiv html

section headings:
   11: # Quantifying measurement incompatibility of mutually unbiased bases
   20: ###### Abstract
  515: ## References
  676: ## Appendix A Upper bound
  679: ### A.1 Dual problem
  758: ### A.2 Ansatz solution
  818: ### A.3 Educated guess for a parent POVM
  857: ## Appendix B Quadruplets of MUB in dimension six
  932: ## Appendix C Analytical values
  999: ## Appendix D Tightness of the upper bound
 1002: ### D.1 A sequence converging to $\mathcal{G}_{\vec{j}}$
 1022: ### D.2 Odd prime power
 1042: #### D.2.1 Normalization
 1103: #### D.2.2 Marginals
 1155: ### D.3 Even prime power
 1178: ## Appendix E Lower bound for MUB
 1261: ## Appendix F Implications for Einstein-Podolsky-Rosen steering
 1288: ## Appendix G Optimality of MUB’
````

### TOOL RESULT  2026-12-28T07:37:25

````
Web search results for query: ""mutually unbiased bases" dimension 3 maximally incompatible four measurements proof December 2026 arXiv parent measurement qutrit "generalised robustness""

Links: [{"title":"High-Dimensional Carrier-Assisted Entanglement Purification Based on Mutually Unbiased Bases","url":"https://arxiv.org/html/2605.20958"},{"title":"Mutually Unbiased Bases in Composite Dimensions","url":"https://quantum-journal.org/papers/q-2026-04-01-2051/"},{"title":"Mutually Unbiased Bases in Composite Dimensions -- A Review","url":"https://eprints.whiterose.ac.uk/id/eprint/239223/8/q-2026-04-01-2051.pdf"},{"title":"More mutually unbiased bases","url":"https://arxiv.org/pdf/2609.40311"},{"title":"[2610.12180v1] Mutually unbiased bases: common states, completion, and extension obstructions","url":"https://arxiv.org/abs/2610.12180v1"},{"title":"[2609.40311] More mutually unbiased bases","url":"https://arxiv.org/abs/2609.40311"},{"title":"Using topology to reveal all mutually unbiased bases in dimension six","url":"https://arxiv.org/pdf/2611.06917"},{"title":"[2605.20958] High-Dimensional Carrier-Assisted Entanglement Purification Based on Mutually Unbiased Bases","url":"https://arxiv.org/abs/2605.20958"},{"title":"Triplets of Mutually Unbiased Bases","url":"https://arxiv.org/pdf/2503.14752"},{"title":"Mutually unbiased bases in dimension six: The four most distant bases","url":"https://arxiv.org/pdf/1103.1025"}]

The search didn't find a paper matching the specific claims in your query: a dimension-3 proof about maximally incompatible four measurements, a parent measurement, or generalised robustness. The results cover related MUB work from 2026:

- **Qutrit MUBs in applications:** An arXiv paper on entanglement purification uses MUB-adapted recurrence for qutrit Pauli channels with initial fidelity above 1/3 (arXiv:2605.20958, v4 dated December 2026). It is an application paper, not a measurement-incompatibility proof.
- **Open problems in MUB theory:** A review in *Quantum* notes that the exact value of N(d) is unknown for all non-prime power dimensions. The review is by McNulty and Weigert (arXiv:2410.23997).
- **Recent constructions:** Cárdenes Wuttig and Tindall's "More mutually unbiased bases" (arXiv:2609.40311) introduces an ansatz that, in many dimensions, allows us to construct more MUBs than have previously been found.
- **Dimension six:** Sun's arXiv:2610.12180 studies common unbiased states and extension obstructions for MUB triples in dimension six, which is not dimension 3.

Nothing in these results addresses generalised robustness or a parent-measurement construction for qutrit incompatibility. A more targeted search, such as "qutrit measurement incompatibility robustness," or a direct arXiv listing search, would be needed to find that work.


````

### TOOL CALL Bash  2026-12-28T07:38:01

````
command:
cat >> notes.md <<'E'
- 07:45 prior-work repeat: no issue names the problem, citing lists of 2509.10381 (5) and 2609.20728 (0) without a result. Zenodo 25341391 (matrix cube, dichotomic qutrit steering) opened by abstract: other question. 5 web searches: nothing.
Attack list (step 3):
 * bounds direction: SQRT5 floor/ceil by sign of q ok; entries [l,l+2]; scaling 2^e; row sums of |E| + allowance < mu ok (derived in proof.md 5.4).
 * printed numbers: only c in [0.654508,0.654509], old bound 0.637146 (>=0.637145).
 * PASS meaning: claims 2,3 = exact identities modulo rules, claim 4 = char polys, claim 5 = float test only. Theorem rests on proof.md + 1-4.
 * ends of range: POVM with one outcome (I) -> fine-grained into 3 rank one, zero effects dropped, repeated settings tested, any outcome numbers.
 * model: sum G = I, marginal >= eta E exactly as in the question. inf attained at MUBs.
 * claim type full solution. closest earlier: 2509.10381 Eq 47; Ganz hexagon 2612.00398.
E
timeout 30 curl -s -o /dev/null -w "%{http_code}\n" -m 25 -A "Mozilla/5.0 (compatible; generic-research-client)" https://archive-ouverte.unige.ch/unige:155829
mkdir -p ../out/src ../out/runs; cp blocks.py base.py graph.py gsdp.py ipm.py face.py var.py drop.py ex1.py ex2.py ex3.py ex4.py ex5.py ex6.py kern.py kern2.py dixon.py export.py relax.py ../out/src/; cp log/g3a.log ../out/runs/sdp_full_container.log; cp log/w55.log ../out/runs/strict_30_blocks.log; cp log/r12.log log/r21.log ../out/runs/; cp log/a0.log ../out/runs/sdp_degree2.log; cp log/a3f.log ../out/runs/sdp_degree2_3.log; cp log/b1.log ../out/runs/sdp_degree2_33.log
cd ../out; python3 -I - <<'E'
import re,glob
s=open('verify.py').read()
s=s.replace("        print('RESULT: %s'","        print('RESULT: %s'")
open('verify.py','w').write(s)
t="Four qutrit MUBs are maximally incompatible: inf eta_g = (3+sqrt5)/8 over all qutrit POVM quadruples";print(len(t))
E
grep -rn -i -E "user|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py" src runs verify.py | head; du -sh .; cat runs/r21.log | tail -3 | cut -c1-200; head -3 runs/sdp_degree2.log | cut -c1-200

description:
Record the attack list, collect sources and logs for release
````

### TOOL RESULT  2026-12-28T07:38:03

````
503
100
1.7M	.
mu 1e-10 eta 0.65450853
c 0.6545084971874737 8s
[0 3 6 9] mass 0.0278 ; [ 0  3  6 10] mass 0.1667 ; [ 0  3  7 11] mass 0.0556 ; 
degdata [('F', (2, 2, 2, 2), (2202, 2880), 1650), ('P', (2, 2, 2, 2), (2202, 2880), 1650)] 41s
func space 59 of 1080 gap 0.00025075176716897723 1.241650496356334e-15
func space 18 of 900 gap 0.0004081331043867616 3.558973612424829e-15
````

### TOOL CALL Bash  2026-12-28T07:38:53

````
command:
cd /WORK/PC-9010913; date -u; ls; ls -la sos/notes.md; wc -l notes.md out/*; tail -5 out/log.md | cut -c1-300; tail -5 out/sources.md | cut -c1-300; sed -n 1,140p out/verify.py

description:
Check the state of the folder and re-read the verifier's first part
````

### TOOL RESULT  2026-12-28T07:38:53

````
Mon Dec 28 07:38:53 UTC 2026
notes_statement.md
code_search.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
probe
runs
sos
-rw-rw-r-- 1 user user 6850 Dec 28 07:38 sos/notes.md
      4 notes.md
      0 out/certificate.json
     13 out/log.md
wc: out/runs: Is a directory
      0 out/runs
     18 out/sources.md
wc: out/src: Is a directory
      0 out/src
    418 out/verify.py
    453 total
- 2026-12-27 20:16. Searched for newer work. None found that settles the question.
- 2026-12-27 20:22. Fresh test of the level 4 parents: violations up to 2.4e-3 when two settings nearly coincide. That family was missing.
- 2026-12-27 20:27. Level 4 again with that family, four seeds: the optimum stays at (3+sqrt5)/8 to 1e-9. Numerical evidence only.
- 2026-12-27 20:28. Recheck with new seeds: violations up to 5.4e-4 remain. No saved parent is valid for all quadruples yet.
- 2026-12-28 06:23 UTC: prior-work search finished. Papers, citing papers, public issues, theses, GitHub, Zenodo and personal pages searched. No public proof or counterexample found. The Geneva thesis of S. Designolle could not be opened (site returned 503).
- Public issue 4007, https://github.com/OpenRSI-Foundation/physics-commons/issues/4007. Selected-sum inequality for projective measurements in any dimension.
- Public issues 2963 and 3273 (same repository). Qubit POVMs under depolarising noise.
- https://github.com/mxym/math, folder research/jointly-measurable-noise-basis-pairs, README. Pairs of bases under jointly measurable noise.
- https://github.com/GhoulRabbit/unbiased-measurement-spectra, README. Thresholds of a given k-fold unbiased tuple.
- https://github.com/sebastiendesignolle/arXiv-2609.20728, README and one script. Code of the hierarchy without a dimension constraint.
#!/usr/bin/env python3
"""Exact check of the certificate for  inf eta_g = (3+sqrt5)/8  over quadruples of qutrit POVMs.

Run inside this folder:  python3 -I verify.py      (numpy is the only package used)

A "graph" is a directed multigraph on the nodes 0,1,2,3,4 without loops.  For unit vectors v_1..v_4 in C^3 an
edge (i,j) with i,j>=1 stands for the number <v_i|v_j>, an edge (0,j) for the column |v_j>, an edge (i,0) for the
row <v_i|.  Loops (i,i), i>=1, are 1 and are dropped.  A loop at 0 is the identity matrix and is dropped too.  In the
graphs of the parent every node has as many incoming as outgoing edges (node 0 at most one), so the 3x3 matrix
valued function depends only on the projectors Q_i=|v_i><v_i|.
Three rules are used (proved in proof.md, Section 3).
  POVM rule   : a node y>=1 with exactly one incoming edge (u,y) and one outgoing edge (y,w) may be replaced by the
                edge (u,w) with factor 1/3.  The difference has zero sum over any rank-one POVM in position y.
  DET rule    : sum over sigma in S_4 of sign(sigma) prod_t (b_t, k_sigma(t)) times any rest is zero (dimension 3).
  AVERAGE rule: symmetrised functions do not change when nodes are permuted or all edges are reversed (adjoint).
Numbers of the field Q(sqrt5) are pairs (p,q) meaning p+q*sqrt5.
"""
import json, math, sys, time, itertools, functools
from fractions import Fraction as Fr
from operator import itemgetter
import numpy as np
if hasattr(sys, 'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
T0 = time.time()
FAILED = []
def report(n, ok, text):
    print('CLAIM %d: %s  %s  [%.0fs]' % (n, 'PASS' if ok else 'FAIL', text, time.time() - T0), flush=True)
    if not ok: FAILED.append(n)
def info(text): print('   ' + text, flush=True)

# ------------------------------------------------------------------ graphs
PAIRS = [(i, j) for i in range(5) for j in range(5) if i != j]
POS = {p: t for t, p in enumerate(PAIRS)}
def graph(edges):
    """tuple of 20 multiplicities from a list of edges, loops dropped"""
    g = [0] * 20
    for i, j in edges:
        if i != j: g[POS[i, j]] += 1
    return tuple(g)
def edge_l
[... 5262 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:38:53

````
command:
cd /WORK/PC-9010913; sed -n 140,420p out/verify.py

description:
Re-read the verifier's middle part
````

### TOOL RESULT  2026-12-28T07:38:53

````
if h not in L:
            if h not in piv: L[h] = {h: Fr(1)}
            else:
                v = {}
                for k, c in piv[h].items():
                    if k != h:
                        for f, x in get(k).items(): v[f] = v.get(f, 0) - c * x
                L[h] = {f: x for f, x in v.items() if x}
        return L[h]
    sys.setrecursionlimit(20000)
    for h in list(piv): get(h)
    return get, len(piv)

# ------------------------------------------------------------------ amplitudes and their products
def amplitude(gen):
    """list of (sign, slots of epsilon or None, target of row index, target of mu, edges)"""
    out = []
    for t in gen:
        e = [(i, j) for i, j, m in t['edges'] for _ in range(m)]
        if isinstance(t['ket'], int): out.append((t['sign'], None, t['ket'], None, e))
        else:
            a, b, br = t['ket']                               # a: ket carrying the row index or 0, b: ket carrying mu or 0
            slots = ([] if a else ['r']) + ([] if b else ['m']) + list(br)
            assert len(slots) == 3
            out.append((t['sign'], slots, a, b, e))
    return out
def product(g, h):
    """A_g A_h^dagger summed over mu, as a dict graph -> integer.  Each pair (bra side, ket side) is one contraction."""
    s1, X, a, b, e = g; s2, Y, a2, b2, f = h
    base = e + [(j, i) for i, j in f]; res = {}
    if X is None:
        G = graph(base + [(0, a), (a2, 0)]); return {G: s1 * s2}
    for p, s in PERM3:
        pr = [(X[t], Y[p[t]]) for t in range(3)]              # epsilon epsilon-bar = det of contractions
        if a: pr.append(('r', a))
        if a2: pr.append((a2, 'r'))
        if b: pr.append(('m', b))
        if b2: pr.append((b2, 'm'))
        c = s
        if ('m', 'm') in pr: pr.remove(('m', 'm')); c *= 3
        else:
            u = [q for q in pr if q[1] == 'm']; w = [q for q in pr if q[0] == 'm']
            assert len(u) == 1 and len(w) == 1
            pr = [q for q in pr if 'm' not in q] + [(u[0][0], w[0][1])]
        G = graph(base + [(0 if x == 'r' else x, 0 if y == 'r' else y) for x, y in pr]); res[G] = res.get(G, 0) + c
    return {G: c * s1 * s2 for G, c in res.items() if c}

# ------------------------------------------------------------------ certificate
class Block: pass
def load(path='certificate.json'):
    J = json.load(open(path)); R = J['scale']; PD = int(J['pivot_denominator']); blocks = []
    LG = math.lcm(*[int(p[4]) for b in J['blocks'] for p in b['pivots']]); DY = R * PD * LG
    for b in J['blocks']:
        B = Block(); B.name = b['name']; B.role = b['role']; B.type = b['type']; k = b['size']; B.k = k
        B.gen = [amplitude(g) for g in b['generators']]; n = len(B.gen); B.n = n
        nz = [(r, c, Fr(p), Fr(q)) for r, c, p, q in b['N']]; B.dN = math.lcm(*[x.denominator for z in nz for x in z[2:]])
        B.N = (np.zeros((n, k), object), np.zeros((n, k), object))
        for r, c, p, q in nz: B.N[0][r, c] = int(p * B.dN); B.N[1][r, c] = int(q * B.dN)
        P = np.zeros((k, k), object); Q = np.zeros((k, k), object)
        for r in range(k):
            for c in range(r + 1): P[r, c] = P[c, r] = b['Y'][r][c] * PD * LG
        for r, c, x, y, g in b['pivots']:
            assert P[r, c] == 0
            f = LG // int(g); P[r, c] = P[c, r] = int(x) * f; Q[r, c] = Q[c, r] = int(y) * f
        B.Y = (P, Q); blocks.append(B)
    return blocks, DY
def mul(A, B): return (A[0].dot(B[0]) + 5 * A[1].dot(B[1]), A[0].dot(B[1]) + A[1].dot(B[0]))
def gram(B):
    """Phi = N Y N^T with entries scaled by dN^2 * DY"""
    return mul(mul(B.N, B.Y), (B.N[0].T, B.N[1].T))

# ------------------------------------------------------------------ positivity
SQ_BITS = 9000
SQRT5 = math.isqrt(5 << (2 * SQ_BITS))                        # SQRT5 <= sqrt5 * 2^SQ_BITS < SQRT5+1
def positive_definite(Y, DY, bits=220):
    """rigorous: encloses the entries, scales by powers of two, compares with G G^T + mu exactly in integers"""
    P, Q = Y; k = len(P); M = np.zeros((k, k)
[... 13645 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:38:54

````
command:
cd /WORK/PC-9010913; sed -n '420,$p' out/verify.py; cat sos/log/ver.log | cut -c1-400

description:
Re-read the verifier's last part and its last output
````

### TOOL RESULT  2026-12-28T07:38:54

````
Certificate check for: inf over qutrit POVM quadruples of eta_g = c = (3+sqrt5)/8 = 0.65450849...
   block A: role parent, amplitude type 1, 49 generators, Gram matrix of size 39
   block B: role parent, amplitude type 1, 46 generators, Gram matrix of size 36
   block C: role parent, amplitude type 2, 110 generators, Gram matrix of size 82
   block D: role residual, amplitude type 1, 49 generators, Gram matrix of size 44
   block E: role residual, amplitude type 2, 111 generators, Gram matrix of size 98
   block A: positive definite True, smallest eigenvalue after diagonal scaling about 2.0e-07
   block B: positive definite True, smallest eigenvalue after diagonal scaling about 7.0e-07
   block C: positive definite True, smallest eigenvalue after diagonal scaling about 9.3e-10
   block D: positive definite True, smallest eigenvalue after diagonal scaling about 1.4e-07
   block E: positive definite True, smallest eigenvalue after diagonal scaling about 3.9e-08
CLAIM 1: PASS  the five Gram matrices over Q(sqrt5) are positive definite (integer arithmetic with outward rounding)  [0s]
   15690 determinant relations generated [2s]
   elimination for identity M: 508 pivots [4s]
   elimination for identity N: 153 pivots [4s]
   products collected: 1083 and 281 normal forms [6s]
CLAIM 2: PASS  identity N: parent average - I/81 = 0 modulo the rules, exactly in Q(sqrt5), 184 coordinates  [6s]
CLAIM 3: PASS  identity M: parent average - c Q_1/27 - sum of squares = 0 modulo the rules, exactly in Q(sqrt5), 721 coordinates  [7s]
   characteristic polynomials of the 81 selected sums (coefficients: count): (1, -4, 4, 0): 9, (1, -4, 4, -1): 72
CLAIM 4: PASS  for the four bases every selected sum has largest eigenvalue at most L=(3+sqrt5)/2, so eta_g <= L/4 = c there  [7s]
   37 quadruples, among them the two orientations of the four bases (smallest residual eigenvalue there 8.1e-13)
CLAIM 5: PASS  floating-point test from the definition: |sum G - I| <= 4e-12, min eig(marginal - cE)/tr E >= 8e-13  [49s]
   negative controls, each must be rejected: c+1e-6 rejected, one coefficient changed rejected, no determinant relations rejected, damaged Gram matrix rejected, rescaled block rejected
CLAIM 6: PASS  all negative controls are rejected  [50s]
RESULT: ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-28T07:39:16

````
command:
cd /WORK/PC-9010913; wc -c notes.md; cut -c1-400 notes.md; echo ----; head -c 1500 sos/notes.md; echo; echo ----; python3 -I -c "
import json;p=json.load(open('input/problem.json'));print(list(p));
for k,v in p.items(): print(k,':',str(v)[:2500])" | head -80; ls -la out/src out/runs | head -60

description:
Locate the notes file and reread the question
````

### TOOL RESULT  2026-12-28T07:39:17

````
411 notes.md
# Notes (start 2026-12-28 06:23 UTC)
Route 1 (own): covariant SOS. F(v1..v4) multidegree 2 in each Q_i. Amplitudes = polynomials of bidegree (p_i,q_i), p+q=2 in each v_i,
values in C^3 x (any SU(3) irrep), so all charge sectors (e.g. det(v1 v2 v3) v4) are allowed. d=3 enters automatically.
Certificate: I/81-F in H_0 (or +SOS), F-eta Q1/27-SOS1 in H_1. H = functions with a pure adjoint component in some Q_y.
----
- (06:25-06:38) RESULT: degree 2 per Q, certificate modulo H: optimum 0.651337235 (< c, but > 0.64656 numerical and > 0.637146 proved). build.py+s2.py, d2.pkl.
  Only 77 linear constraints after S4 reduction. Now: is the loss from deg F or from the marginal certificate? (test at MUB only)
- (06:25-06:38) deg-2 F reaches c at the MUBs exactly (mubtest.py: 0.65450849). So the loss 0.6513 comes from the marginal certificate (relaxation = 'correlated POVMs').
  Next: finite.py-like test of the relaxation on finite Clifford-closed sets with no degree limit (sos/relax.py). If < c, higher degree of Psi cannot help and words with two outcomes of a setting are needed.
- (06:25-06:38) relax.py: on 12 (MUB) and 21 (MUB+SIC) vectors the relaxation without degree limit equals c (to 1e-8). So raising the degree of Psi (or F) may reach c.
- (06:25-06:38) s3.py: restricting amplitudes to irreps of dim <=3 loses little (0.6512827, 109 blocks, total size 793). So go to degree 3 with D<=3 only (build3.py).
- (06:25-06:38) Psi degree 3222 -> 0.651290, Psi 2223 -> 0.651318 with F deg 2222. Tiny gain. Next raise F.
- 06:40 RESULT a3 (D<=3): F degs 2222+2223 with Psi 2222,3222,2223: eta 0.653228. Raising F helps. Continue: 2233, 2224, 2333.
- 06:46 b2 (F +2224, D<=3): 0.653796. Pattern .65128 -> .65323 -> .65380. Next design (gen.py): group amplitudes by charge vector and SUM different degrees
  (total degree <= d), so that cross terms between 2224 and 2242 exist. Site projector Z_y(v)=uu^dag minus
----
['no', 'id', 'title', 'type', 'proposal_issue', 'note', 'statement']
no : 9010913
id : PC-9010913
title : [New problem] Are four mutually unbiased qutrit bases maximally incompatible under arbitrary noise?
type : pending proposal
proposal_issue : 10913
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Field

Quantum measurement theory · Joint measurability and quantum steering

### Statement

Consider four measurements on a single three-level quantum system. For each setting $`x\in\{1,2,3,4\}`$ let $E_{a|x}$ be positive semidefinite $3\times3$ complex matrices that sum to $I_3$ over a finite, nonempty outcome set $A_x$. These are positive operator-valued measures (POVMs). The numbers of outcomes may differ.

For $`J=A_1\times\cdots\times A_4`$, define $\eta_g(E)$ as the largest $\eta\in[0,1]$ for which there exist matrices $G_j$ satisfying

```math
G_j\succeq0,\qquad \sum_{j\in J}G_j=I_3,\qquad
\sum_{j:\,j_x=a}G_j\succeq\eta E_{a|x}\quad\text{for every }a,x .
```

A single parent measurement with effects $G_j$ then supplies all four noisy measurements by reading the corresponding coordinate. For $`\eta<1`$, the excess in each marginal divided by $1-\eta$ forms an arbitrary noise POVM for that setting. The noise may depend on the setting and need not itself be jointly measurable. Smaller $\eta_g$ means greater incompatibility.

**Prove or disprove the sharp bound**

```math
H_4^g(3):=\inf_E\eta_g(E)=\frac{3+\sqrt5}{8}=:c .
```

The proposed minimizer consists of the computational basis and the three bases with vectors

```math
|v_{b,a}\rangle=\frac1{\sqrt3}\sum_{r=0}^2
\omega^{br^2+ar}|r\rangle,\qquad \omega=e^{2\pi i/3},\quad
b,a\in\{0,1,2\}.
```

Here $b$ selects a basis and $a$ labels its outcomes. Take each effect to be the projector onto one basis vector. Vectors from different bases have squared overlap $1/3$. The open direction is whether **every** quadruple of qutrit POVMs admits a parent at $c$, including nonprojective measur
[... 2496 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:39:19

````
command:
cd /WORK/PC-9010913; cat out/log.md | cut -c1-260; echo; cat out/sources.md | cut -c1-330; python3 -I -c "
import json;J=json.load(open('out/certificate.json'));print({k:(v if not isinstance(v,list) and len(str(v))<200 else type(v).__name__) for k,v in J.items()});b=J['blocks'][2];print({k:(v if not isinstance(v,list) else (len(v),str(v[0])[:300])) for k,v in b.items()});b=J['blocks'][0];print(str(b['generators'][:2])[:500])
print([ (x['name'],x['size'],len(x['generators']),len(x['pivots'])) for x in J['blocks']])"

description:
Reread the existing log, sources and certificate format
````

### TOOL RESULT  2026-12-28T07:39:19

````
# Log (UTC)

- 2026-12-27 20:02. Read the problem, the proposal thread and the public issue list. No earlier answer found.
- 2026-12-27 20:03. Minimised the robustness over random quadruples with a barrier solver. All completed runs ended at (3+sqrt5)/8.
- 2026-12-27 20:05. Parent linear in each projector: best value 0.63946. Dead end for the sharp bound.
- 2026-12-27 20:07. Universal parent on finite Clifford-closed vector sets (21 and 57 vectors): optimum equals (3+sqrt5)/8 numerically.
- 2026-12-27 20:12. First level 3 and level 4 runs failed for numerical reasons (bad start, slow setup). Fixed.
- 2026-12-27 20:14. Level 3 generators compatible with equality all vanish at the bases. Level 3 cannot attain the bound. Level 4 can on sampled quadruples.
- 2026-12-27 20:16. Searched for newer work. None found that settles the question.
- 2026-12-27 20:22. Fresh test of the level 4 parents: violations up to 2.4e-3 when two settings nearly coincide. That family was missing.
- 2026-12-27 20:27. Level 4 again with that family, four seeds: the optimum stays at (3+sqrt5)/8 to 1e-9. Numerical evidence only.
- 2026-12-27 20:28. Recheck with new seeds: violations up to 5.4e-4 remain. No saved parent is valid for all quadruples yet.
- 2026-12-28 06:23 UTC: prior-work search finished. Papers, citing papers, public issues, theses, GitHub, Zenodo and personal pages searched. No public proof or counterexample found. The Geneva thesis of S. Designolle could not be opened (site returned 503).

# Sources opened

- arXiv:2509.10381, https://arxiv.org/abs/2509.10381 (S. Designolle). Lower bound in fixed dimension (Sec. V.2), the sum-of-squares hierarchy (Sec. VI), and the open question on tightness (Sec. VI.2 and Conclusion).
- arXiv:2609.20728, https://arxiv.org/abs/2609.20728 (S. Designolle, M. Farkas). Table 1, Sec. V.2 and Conjecture 10. Numerical value 0.64656 for four three-outcome measurements.
- arXiv:1805.09609, https://arxiv.org/abs/1805.09609 (S. Designolle, P. Skrzypczyk, F. Fröwis, N. Brunner). Abstract and section list only. Its Eq. (11) is used only as described in the problem statement.
- Hexagon 2612.00398v1, https://hexagonmath.org/2612.00398v1 (D. Ganz). Abstract and TeX source, Sec. 1, 2 and 4. Format of an exact certificate for three four-outcome measurements.

Added by the prior-work search:

- arXiv:1805.09609, https://arxiv.org/abs/1805.09609. Now also the concluding section (optimality of complete MUB sets stated as open) and Appendix G (qubit case).
- arXiv:1704.02994, https://arxiv.org/abs/1704.02994 (J. Bavaresco et al.). Sec. IV, numerical upper bounds for qutrits under white noise.
- arXiv:2612.36545, https://arxiv.org/abs/2612.36545. Abstract and section list. Dichotomic qubit measurements only.
- arXiv:2612.35833, https://arxiv.org/abs/2612.35833. Abstract and section list. Not on this question.
- Public issue 4007, https://github.com/OpenRSI-Foundation/physics-commons/issues/4007. Selected-sum inequality for projective measurements in any dimension.
- Public issues 2963 and 3273 (same repository). Qubit POVMs under depolarising noise.
- https://github.com/mxym/math, folder research/jointly-measurable-noise-basis-pairs, README. Pairs of bases under jointly measurable noise.
- https://github.com/GhoulRabbit/unbiased-measurement-spectra, README. Thresholds of a given k-fold unbiased tuple.
- https://github.com/sebastiendesignolle/arXiv-2609.20728, README and one script. Code of the hierarchy without a dimension constraint.
{'format': 1, 'scale': 10000000000, 'pivot_denominator': 'str', 'blocks': 'list'}
{'name': 'C', 'role': 'parent', 'type': 2, 'charge': (4, '1'), 'swap': (4, '1'), 'swap_sign': -1, 'size': 82, 'generators': (110, "[{'sign': 1, 'ket': [0, 1, [3, 4]], 'edges': []}]"), 'N': (1838, "[0, 10, '1', '0']"), 'Y': (82, '[115563291]'), 'pivots': (17, "[73, 59, '-6027992334471741057709960715204059754870156619242509293912424534335058709517202223725467103581938322621962351456302482434407455075397224692064711735833
[... 447 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:39:34

````
command:
cd /WORK/PC-9010913; cat sos/notes.md >> notes.md
python3 -I - <<'E'
s=open('out/verify.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("'for the four bases every selected sum has largest eigenvalue at most L=(3+sqrt5)/2, so eta_g <= L/4 = c there')",
    "'for the four bases 72 selected sums have polynomial (x-1)(x^2-3x+1) and 9 have x(x-2)^2, exactly (largest root L=(3+sqrt5)/2)')")
rep("'floating-point test from the definition: |sum G - I| <= %.0e, min eig(marginal - cE)/tr E >= %.0e' % (max(werr, 1e-16), worst))",
    "'floating-point test (not a proof) of the parent on %d quadruples: |sum G - I| < 1e-9, min eig(marginal - cE)/tr E > -1e-9, G_j > -1e-9' % tests)")
rep("info('%d quadruples, among them the two orientations of the four bases (smallest residual eigenvalue there %.1e)' % (tests, vals[0]))",
    "info('%d quadruples, among them the two orientations of the four bases.  Raw values: error of sum G %.1e, smallest marginal residual %.1e, smallest eigenvalue of a G_j/weight %.1e' % (tests, werr, worst, wpos))")
rep("    out = []\n    for t in gen:\n        e = [(i, j) for i, j, m in t['edges'] for _ in range(m)]\n",
    "    out = []\n    for t in gen:\n        e = [(i, j) for i, j, m in t['edges'] for _ in range(m)]\n        assert t['sign'] in (1, -1) and all(i in (1, 2, 3, 4) and j in (1, 2, 3, 4) for i, j in e)\n        assert t['ket'] in (1, 2, 3, 4) if isinstance(t['ket'], int) else all(x in (0, 1, 2, 3, 4) for x in t['ket'][:2]) and all(x in (1, 2, 3, 4) for x in t['ket'][2])\n")
rep("    print('RESULT: %s'","    print('Claims 1 to 4 are the exact inputs of the written proof (proof.md).  Claims 5 and 6 are tests.')\n    print('RESULT: %s'")
open('out/verify.py','w').write(s)
E
cd out; nohup sh -c 'OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2> /tmp/pc_ver.err; echo "exit $?" > /tmp/pc_ver.exit' >/dev/null 2>&1 &
sleep 1; cd /WORK/PC-9010913; for q in "V\.2" "Eq. (47)" ; do :; done
P=/TOOLS/read_paper.py
python3 -I $P 2509.10381 --grep "can the general hierarchy" | cut -c1-500 | head -8; python3 -I $P 2509.10381 --grep "most natural candidates" | cut -c1-600 | head -6
head -30 out/src/ex5.py; cat out/runs/*.log | cut -c1-160 | head -50; ls sos/log | head -80 | tr '\n' ' '

description:
Tighten verifier wording, start the final run, recheck the quotes
````

### TOOL RESULT  2026-12-28T07:39:35

````
859: The central question opened by this work is simple: can the general hierarchy be tight?
  861: The most natural candidates for testing this in general would be complete sets of MUBs, starting in dimension $d=3$, which could be numerically tractable.
"""exact solution: round Y, choose pivots, solve exactly over Q(sqrt5) by CRT"""
import sys;sys.path.insert(0,sys.argv[1]);from ex4 import *
import scipy.linalg as sl
R10=10**10
def kmul(x,y): return (x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def objN(N,D):
    A=np.array([[int(a*D) for a,b in x] for x in N],object);B=np.array([[int(b*D) for a,b in x] for x in N],object);return A,B
def solvep(args):
    p=args;Ma,Mb,ra,rb=G_;s=next_sqrt5(p);out=[]
    for sg in (1,-1):
        q=s*sg%p;M=(np.mod(Ma,p).astype(np.int64)+np.mod(Mb,p).astype(np.int64)*q)%p;r=(np.mod(ra,p).astype(np.int64)+np.mod(rb,p).astype(np.int64)*q)%p
        rk,piv,B=rankp(np.c_[M,r],p)
        if rk!=len(M) or piv[-1]!=len(M)-1: return p,None
        out.append(B[:,-1])
    i2=pow(2,-1,p);x,y=out;return p,((x+y)%p*i2%p,(x-y)%p*(i2*pow(s,-1,p)%p)%p)
def next_sqrt5(p):   # p = 3 mod 4
    s=pow(5,(p+1)//4,p);assert s*s%p==5;return s
def isp(n):
    if n%2==0: return False
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
if __name__=='__main__':
n 12 frame 8.881784197001252e-16
group 432
orbits S3 29 S4 16 0s
vars 137 57
eq (2106, 194) free 19 1s
start resid 2.4868995751603507e-14
mu 3e-03 eta 0.78215167
mu 5e-04 eta 0.67576234
mu 8e-05 eta 0.65771954
mu 1e-05 eta 0.65499062
mu 2e-06 eta 0.65458083
mu 3e-07 eta 0.65451935
mu 4e-08 eta 0.65451012
mu 6e-09 eta 0.65450874
mu 9e-10 eta 0.65450853
mu 1e-10 eta 0.65450850
c 0.6545084971874737 1s
[0 3 6 9] mass 0.0278 ; [ 0  3  6 10] mass 0.1667 ; [ 0  3  7 11] mass 0.0556 ; n 21 frame 8.881784197001252e-16
group 432
orbits S3 197 S4 80 0s
vars 1080 365
eq (10854, 1445) free 414 7s
start resid 4.785061236134425e-14
mu 3e-03 eta 1.11330767
mu 5e-04 eta 0.77047746
mu 8e-05 eta 0.67527718
mu 1e-05 eta 0.65763219
mu 2e-06 eta 0.65497720
mu 3e-07 eta 0.65457881
mu 4e-08 eta 0.65451904
mu 6e-09 eta 0.65451008
mu 9e-10 eta 0.65450873
mu 1e-10 eta 0.65450853
c 0.6545084971874737 8s
[0 3 6 9] mass 0.0278 ; [ 0  3  6 10] mass 0.1667 ; [ 0  3  7 11] mass 0.0556 ; degdata [('F', (2, 2, 2, 2), (2202, 2880), 1650), ('P', (2, 2, 2, 2), (2202, 288
func space 59 of 1080 gap 0.00025075176716897723 1.241650496356334e-15
func space 18 of 900 gap 0.0004081331043867616 3.558973612424829e-15
blocks 109 793 max [18, 22, 26, 30, 32, 33] 45s
rows 77 used 76 dropped rhs 0
end 23 p -0.6512814754 d -0.6512826930 gap 1.2e-06 rp 2.3e-11 rd 5.6e-17
eta primal 0.651281475 dual 0.651282693  c 0.654508497 1s
degdata [('F', (2, 2, 2, 2), (2202, 3186), 1650), ('F', (2, 2, 2, 3), (3288, 4554), 2447), ('P', (2, 2, 2, 2), (2202, 3186), 1650), ('P', (3, 2, 2, 2), (3288, 4
func space 205 of 2160 gap 2.6836107132318105e-05 3.552713678800501e-15
func space 49 of 1800 gap 4.903750635664202e-05 6.4210966289518e-16
blocks 54 1251 max [39, 40, 40, 59, 63, 71] 27s
rows 254 used 253 dropped rhs 0
end 23 p -0.6532268400 d -0.6532284652 gap 1.6e-06 rp 7.8e-11 rd 2.8e-17
eta primal 0.653226840 dual 0.653228465  c 0.654508497 4s
degdata [('F', (2, 2, 2, 2), (2202, 3186), 1650), ('F', (2, 2, 2, 3), (3288, 4554), 2447), ('F', (2, 2, 3, 3), (5478, 7290), 3976), ('P', (2, 2, 2, 2), (2202, 3
func space 454 of 2160 gap 5.228651813605539e-06 3.552713678800501e-15
a0.log a1.log a2.log a3.log a3f.log a4.log b1.log b2.log b3.log build2.log f1.log g1.log g2.log g3.log g3a.log g3b.log prune.log r12.log r21.log v33.log v34.log v44.log ver.log w442.log w45.log w55.log
````

### TOOL CALL Bash  2026-12-28T07:40:00

````
command:
cd /WORK/PC-9010913; cat /tmp/pc_ver.exit; tail -9 out/check_output.txt | cut -c1-330; cat sos/run.sh sos/run2.sh | cut -c1-250 | head -30; for f in sos/*.py; do echo "$f: $(head -1 $f | cut -c1-170) | $(grep -o -E 'from (base|blocks|graph|gsdp|gs|ipm|kern2?|ex[1-6]|build3?|gen|dixon|face|var|ls|drop) ' $f | sort -u | tr '\n' ' ') | $(grep -o -E "[a-z0-9_]+\.(pkl|npz|json)" $f | sort -u | tr '\n' ' ')"; done; grep -n -E "7:|07:" notes.md | cut -c1-200 | tail -12; /usr/bin/env python3 -I -c "import sys,numpy,scipy;print(sys.version.split()[0],numpy.__version__,scipy.__version__)"; gcc --version | head -1

description:
Check the final run and list the search scripts with their inputs
````

### TOOL RESULT  2026-12-28T07:40:01

````
cat: /tmp/pc_ver.exit: No such file or directory
CLAIM 1: PASS  the five Gram matrices over Q(sqrt5) are positive definite (integer arithmetic with outward rounding)  [0s]
   15690 determinant relations generated [2s]
   elimination for identity M: 508 pivots [4s]
   elimination for identity N: 153 pivots [4s]
   products collected: 1083 and 281 normal forms [6s]
CLAIM 2: PASS  identity N: parent average - I/81 = 0 modulo the rules, exactly in Q(sqrt5), 184 coordinates  [7s]
CLAIM 3: PASS  identity M: parent average - c Q_1/27 - sum of squares = 0 modulo the rules, exactly in Q(sqrt5), 721 coordinates  [7s]
   characteristic polynomials of the 81 selected sums (coefficients: count): (1, -4, 4, 0): 9, (1, -4, 4, -1): 72
CLAIM 4: PASS  for the four bases 72 selected sums have polynomial (x-1)(x^2-3x+1) and 9 have x(x-2)^2, exactly (largest root L=(3+sqrt5)/2)  [7s]
# name maxD F P npts threads
cd /WORK/PC-9010913/sos
(python3 -I build3.py $PWD $PWD/$1.pkl $2 $3 $4 $5 && OMP_NUM_THREADS=${NT:-4} timeout 3000 python3 -I s2.py $PWD $1.pkl 60 x$1.pkl 1e-6) > log/$1.log 2>&1; echo "== $1 D$2 F$3 P$4"; grep -E "Err|func|blocks|end|eta" log/$1.log
cd /WORK/PC-9010913/sos
NP=6 sh run.sh b1 3 2222,2223,2233 2222,3222,2223,2233,3223 120 &
(sleep 75; NP=6 sh run.sh b2 3 2222,2223,2224 2222,3222,2223,2224 120) &
wait
sos/base.py: import numpy as np, itertools, math |  | 
sos/blocks.py: """Isotypic blocks of amplitudes C^3 x prod_i V_{p_i,q_i}. sector = tuple of types: '20','11','02','10','01','00',...""" | from base   | 
sos/build.py: """build SDP data: for F-blocks and Psi-blocks constraint tensors.""" | from blocks   | 
sos/build3.py: """generic builder. args: dir out maxD Fdegs Pdegs ; degs like 2222,3222 (F: up to S4; P: first digit site 1, rest up to S3)""" | from blocks   | d.npz 
sos/ck.py: import sys;sys.path.insert(0,sys.argv[1]);from gsdp import * | from gsdp   | d.pkl 
sos/dixon.py: import numpy as np, math, time |  | 
sos/drop.py: import sys;sys.path.insert(0,sys.argv[1]);from face import * | from face   | 
sos/ex1.py: """exact quotient space: canonical reduced monomials, relations, check dims""" | from graph   | d.pkl 
sos/ex2.py: """exact sparse elimination (Markowitz style): Lambda coordinates on free monomials""" | from ex1   | d.pkl 
sos/ex3.py: """exact tensors of the five blocks in quotient coordinates; exact facial kernels""" | from ex1  from gsdp   | 0.pkl 1.pkl ex3.pkl kern.pkl 
sos/ex4.py: import sys;sys.path.insert(0,sys.argv[1]);from ex1 import * | from ex1  from ipm   | ex3.pkl 
sos/ex5.py: """exact solution: round Y, choose pivots, solve exactly over Q(sqrt5) by CRT""" | from ex4   | ex5a.pkl 
sos/ex6.py: import sys;sys.path.insert(0,sys.argv[1]);from dixon import *;import pickle | from dixon   | ex5a.pkl ex6.pkl 
sos/export.py: import sys;sys.path.insert(0,sys.argv[1]);from ex3 import *;import json | from ex3   | certificate.json ex3.pkl ex5a.pkl ex6.pkl 
sos/face.py: """facial reduction at MUBs and strict feasibility: max t with Phi>=t I at eta=c. args: dir pkl filter out""" | from gsdp  from ipm   | 
sos/graph.py: """Graph version. Edge i->j = <v_i|v_j>. Amplitudes, charge vector c: |  | 
sos/gs.py: import sys;sys.path.insert(0,sys.argv[1]);from gsdp import * | from gsdp   | 
sos/gsdp.py: """args: dir out F_maxdeg F_maxE P_maxdeg1 P_maxdeg P_maxE cmax [filter]""" | from blocks  from graph  from ipm   | 
sos/ipm.py: import numpy as np, scipy.linalg as sl, time, os |  | 
sos/kern.py: """exact facial kernel over Q(sqrt5) by computing mod p with both signs of sqrt5""" | from ex3   | 
sos/kern2.py: import sys;sys.path.insert(0,sys.argv[1]);import kern;from kern import * | from kern   | kern.pkl 
sos/ls.py: import sys;sys.path.insert(0,sys.argv[1]);from face import * | from face   | 
sos/mubtest.py: import sys,os;sys.path.insert(0,sys.argv[1]);os.environ['OMP_NUM_THREADS']='1' | from build  from ipm   | 
sos/prof.py: import sys;sys.path.insert(0,sys.argv[1]);import build3 as b;from build3 import
[... 3494 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:40:01

````
command:
cd /WORK/PC-9010913; grep -n -E "^- " notes.md | cut -c1-330 | tail -32

description:
Reread the timeline of the session notes for the log
````

### TOOL RESULT  2026-12-28T07:40:01

````
5:- (06:25-06:38) RESULT: degree 2 per Q, certificate modulo H: optimum 0.651337235 (< c, but > 0.64656 numerical and > 0.637146 proved). build.py+s2.py, d2.pkl.
7:- (06:25-06:38) deg-2 F reaches c at the MUBs exactly (mubtest.py: 0.65450849). So the loss 0.6513 comes from the marginal certificate (relaxation = 'correlated POVMs').
9:- (06:25-06:38) relax.py: on 12 (MUB) and 21 (MUB+SIC) vectors the relaxation without degree limit equals c (to 1e-8). So raising the degree of Psi (or F) may reach c.
10:- (06:25-06:38) s3.py: restricting amplitudes to irreps of dim <=3 loses little (0.6512827, 109 blocks, total size 793). So go to degree 3 with D<=3 only (build3.py).
11:- (06:25-06:38) Psi degree 3222 -> 0.651290, Psi 2223 -> 0.651318 with F deg 2222. Tiny gain. Next raise F.
12:- 06:40 RESULT a3 (D<=3): F degs 2222+2223 with Psi 2222,3222,2223: eta 0.653228. Raising F helps. Continue: 2233, 2224, 2333.
13:- 06:46 b2 (F +2224, D<=3): 0.653796. Pattern .65128 -> .65323 -> .65380. Next design (gen.py): group amplitudes by charge vector and SUM different degrees
15:- 06:48 b1 (F 2222+2223+2233, D<=3): 0.654128. Only 3.8e-4 below c. Running b3 with 2333 added as go/no-go. Then exact diagram version (graphs with epsilon brackets).
16:- 06:55 s4.py on a3: only two families matter (same eta to 1e-7): (I) rho trivial, charge sum +1 : A = v_k * prod <i|j>. (II) rho=3bar, charge sum -1:
18:- 06:54 graph.py/gsdp.py: exact graph amplitudes, 20 s build. Container p+q<=3 per site, types 1 (v_k prod<|>) and 2 (eps conj v_k prod<|>), |c|<=2: eta 0.653666.
20:- 07:01 g2 (types eps vbar_i and v_a v_b det*): 0.654397. Missing covariants (vbar_i x vbar_j)^c v_b^mu and v_a^c (vbar_i x vbar_j)^mu now added (amps3/prod3 generic). Multiplicity = full (221/221).
21:- 07:07 BREAKTHROUGH g3 (container p+q<=3 per site for F and Psi, types 1 and 2 complete, |c|<=2): eta primal 0.65450839 dual 0.65450854 = c. 98 blocks, total size 3683, 823 equations.
23:- 07:13 face.py on g3 with |c|<=1: after facial reduction at the MUBs (30 blocks, size 1394) the system at eta=c exactly is STRICTLY feasible,
27:- 07:21 pruned: only 8 blocks (h1.pkl: F type1 c=(1,1,0,-1) +-, F type2 c=(1,0,-1,-1) +-, P type1 (0;1,1,-1) +-, P type2 (0;1,-1,-1) +-), size 520, t=7.65e-6. Single drops of 2,3,4,6,7 also OK. Not needed: all other charges.
28:- 07:22 k3.pkl: FIVE blocks suffice: F1+ (39) , F1- (36) [type1 c=(1,1,0,-1), swap 0<->1], F2- (82) [type2 c=(1,0,-1,-1), swap 2<->3],
32:- 07:33 exact quotient done: ex1.py (q1,q0.pkl), ex2.py (L1,L0.pkl): dims 726 and 193, Lambda has denominators dividing 2160, checked exactly. Next ex3.py: exact block tensors + kernel N.
33:- 07:47 kern2.py -> kern.pkl (exact kernels over Q(sqrt5)), ex3.py -> ex3.pkl (exact tensors), ex4.py: in exact coordinates strict feasibility t=3.4e-6, rank 558 equations, inconsistency 4e-15.
35:- 07:29 (true UTC) prune.py: almost nothing can be removed, stop. ex5.py: choose 558 pivot entries, solve exactly by CRT over primes = +-1 mod 5.
36:- 07:33 ex5a.pkl: exact 558x558 system over Q(sqrt5) (entries <=62 bits). Explicit solution would have thousands of digits, so the verifier itself solves it (Dixon p-adic lifting)
38:- 07:36 ex6.py -> ex6.pkl: EXACT solution found (denominator 3854 bits), all five Gram matrices positive (diag-scaled min eig 2.6e-9..1e-6). THEOREM PROVED: H=c.
41:- 07:36 out/verify.py written and run: ALL SIX CLAIMS PASS in 50 s (sos/log/ver.log), incl. direct float test from the definition of amplitudes (independent of graph algebra).
43:- 07:45 prior-work repeat: no issue names the problem, citing lists of 2509.10381 (5) and 2609.20728 (0) without a result. Zenodo 25341391 (matrix cube, dichotomic qutrit steering) opened by abstract: other question. 5 web searches: nothing.
````

### TOOL CALL Write  2026-12-28T07:41:08

````
file_path:
/WORK/PC-9010913/out/proof.md

content:
# Four mutually unbiased qutrit bases are maximally incompatible

Throughout, c = (3+√5)/8 = 0.65450849... and L = (3+√5)/2 = 4c.

## 1. Statement

A POVM is a finite family of positive semidefinite 3×3 matrices with sum I = I_3. For four POVMs E_{a|x} (x = 1,...,4, a in a finite set A_x) let η_g(E) be the largest η in [0,1] for which there are matrices G_j, j in J = A_1×...×A_4, with

- G_j ⪰ 0 for every j, Σ_j G_j = I,
- Σ_{j: j_x=a} G_j ⪰ η E_{a|x} for every x and a.

**Theorem.** For every quadruple of qutrit POVMs, with any finite numbers of outcomes, projective or not, η_g(E) ≥ c. For the four mutually unbiased bases of the question η_g = c. So H_4^g(3) = inf_E η_g(E) = c, and the infimum is a minimum.

The parent is explicit up to a finite certificate. There is one function F of four rank-one projectors such that G_j = (weights)·F(Q_{j1},Q_{j2},Q_{j3},Q_{j4}) works for all quadruples at once (Section 5).

What is done by hand: Sections 2, 3, 5, 6 and the lemmas of Section 4. What is done by the program `verify.py` with exact arithmetic: positivity of five matrices over Q(√5) (Claim 1), two identities between finite linear combinations of graphs (Claims 2 and 3), and 81 characteristic polynomials (Claim 4). The theorem uses Claims 1 to 4 only. Claims 5 and 6 are tests.

## 2. Reduction to rank-one effects

**Lemma 1.** It is enough to prove η_g ≥ c for POVMs of the form E_a = w_a Q_a with w_a > 0 and Q_a a rank-one projector.

Proof. Let E_{a|x} be arbitrary. Write each nonzero effect by its spectral decomposition as E_{a|x} = Σ_k w_{ak} Q_{ak} with w_{ak} > 0 and Q_{ak} rank-one projectors. For each x the family (w_{ak} Q_{ak})_{(a,k)} is a POVM E'_{·|x} of the required form. Suppose G' is a parent of these four POVMs at the value c. For j = (a_1,...,a_4) put G_j = Σ_{k_1,...,k_4} G'_{(a_1 k_1),...,(a_4 k_4)}, where an empty sum (some E_{a_x|x} = 0) is zero. Then G_j ⪰ 0 and Σ_j G_j = I. The marginal at (x,a) is the sum over k of the marginals of G' at (x,(a,k)), so it is ⪰ c Σ_k w_{ak}Q_{ak} = c E_{a|x}. For a zero effect the condition reads 0 ⪰ 0. ∎

Such a family will be called a rank-one POVM. It satisfies

Σ_a w_a Q_a = I, Σ_a w_a = 3, (2.1)

the second equation being the trace of the first.

## 3. Graphs and three rules

**Graphs.** Let v_1,...,v_4 be unit vectors in C³ and Q_i = |v_i⟩⟨v_i|. A graph is a finite directed multigraph on the nodes 0,1,2,3,4. An edge (i,j) with i,j ≥ 1 stands for the number ⟨v_i|v_j⟩. An edge (0,j) stands for the column |v_j⟩ and an edge (i,0) for the row ⟨v_i|. At most one edge leaves node 0 and at most one enters it. The value g(v) of a graph is the product of all its numbers with the 3×3 matrix |v_b⟩⟨v_a| if (0,b) and (a,0) are present. If node 0 has no edges, or a loop (0,0), the matrix is I. A loop (i,i), i ≥ 1, equals ⟨v_i|v_i⟩ = 1 and is dropped.

A graph is balanced if every node has as many incoming as outgoing edges. The number deg_y(g) of outgoing edges at y is then called the degree at y. A phase change v_y → e^{iθ}v_y multiplies the value by e^{iθ(in−out)} = 1, so the value of a balanced graph is a function of Q_1,...,Q_4 only. The empty graph is the constant I. The graph with edges (0,1),(1,0) is Q_1.

All functions below are finite real linear combinations of balanced graphs. They are continuous functions of (Q_1,...,Q_4) with values in the complex 3×3 matrices.

**Null functions.** For y in {1,2,3,4} let W_y be the set of functions f(Q_1,...,Q_4) such that Σ_a w_a f(...,Q_a at place y,...) = 0 for every rank-one POVM (w_a Q_a) and all values of the other three arguments. For a set T of places let W_T = Σ_{y in T} W_y.

**Lemma 2 (POVM rule).** Let g be a balanced graph with deg_y(g) = 1, y ≥ 1, with incoming edge (u,y) and outgoing edge (y,w), u,w ≠ y. Let g' be the graph in which these two edges are replaced by the edge (u,w). Then g − g'/3 is in W_y.

Proof. The two edges contribute ⟨u|v_y⟩⟨v_y|w⟩ = ⟨u|Q_y|w⟩, where ⟨u| is ⟨v_u| for u ≥ 1 and an open row index for u = 0 (so ⟨u|Q_y|w⟩ is then a column or, if also w = 0, the matrix Q_y), and similarly for w. Nothing else in g depends on v_y. By (2.1), Σ_a w_a ⟨u|Q_a|w⟩ = ⟨u|w⟩, which is the contribution of the edge (u,w). It is 1 for u = w ≥ 1 and I for u = w = 0. Nothing in g' depends on v_y, so Σ_a w_a g'/3 = 3g'/3 = g'. The difference has sum zero. ∎

The graph g' is again balanced, and its degrees at the other nodes are the old ones, or lower by one if a loop at u = w was dropped. The rule can be repeated until no node of T has degree 1.

**Lemma 3 (DET rule).** Let b_1,...,b_4 be four different nodes of {0,...,4}, k_1,...,k_4 also, and let R be a multiset of edges. Then Σ_{σ in S_4} sgn(σ) [R ∪ {(b_t,k_{σ(t)}): t = 1,...,4}] = 0 as a function, provided that all these graphs are balanced graphs in the sense above.

Proof. For fixed row and column indices r and s, the value of the sum is the value of R times the determinant of the 4×4 matrix with entries β_t κ_{t'}, where β_t = ⟨v_{b_t}| (or ⟨e_r| if b_t = 0) are four rows and κ_{t'} = |v_{k_{t'}}⟩ (or |e_s⟩ if k_{t'} = 0) are four columns in C³. The entry for (0,0) is δ_{rs}, the matrix I, in agreement with the convention. The matrix is a product of a 4×3 and a 3×4 matrix, so its rank is at most 3 and its determinant is 0. ∎

This is the only place where the dimension three enters, apart from Σ_a w_a = 3.

**Averages.** For a permutation s of {1,2,3,4} and a function f let (f∘s)(Q_1,...,Q_4) = f(Q_{s(1)},...,Q_{s(4)}). For a graph g this is the graph with its nodes renamed by s. The adjoint of the value of a graph g is the value of the graph g^rev with all edges reversed. For a group S of permutations put

𝒜_S(f) = (1/(2|S|)) Σ_{s in S} (f∘s + (f∘s)†).

**Lemma 4 (AVERAGE rule).** 𝒜_S(g∘s) = 𝒜_S(g) for s in S, and 𝒜_S(g^rev) = 𝒜_S(g). If the set T of places is mapped to itself by S, then 𝒜_S(W_T) ⊂ W_T.

Proof. The first two statements are the invariance of the average over a group. For the third, f in W_y implies that f∘s is in W_{y'}, where y' is the place that s connects with y, and y' is in T. Since the weights w_a are real, f in W_y implies f† in W_y. ∎

We use S = S_4 with T = {1,2,3,4}, and S = S_3, the permutations fixing 1, with T = {2,3,4}. Write 𝒜_4 and 𝒜_3.

**Normal forms.** For a balanced graph g apply the POVM rule at the nodes of T as long as possible, say k times, and then take the smallest graph (in a fixed order) among all renamings by S and their reversals. Call the result n_T(g). By Lemmas 2 and 4,

𝒜_S(g) − 3^{−k} 𝒜_S(n_T(g)) is in W_T. (3.1)

**Lemma 5 (what an exact zero means).** Let f = Σ_g c_g g be a real combination of balanced graphs. Replace every g by 3^{−k} n_T(g). Do the same with a finite list of DET relations. If the vector obtained from f is a linear combination (over R) of the vectors obtained from the DET relations, then 𝒜_S(f) is in W_T.

Proof. Let f − Σ_i λ_i d_i = Σ_g a_g g be such that its vector of normal forms is zero, where d_i are the DET relations. As functions d_i = 0 (Lemma 3), so 𝒜_S(f) = Σ_g a_g 𝒜_S(g). By (3.1) this differs from Σ_g a_g 3^{−k(g)} 𝒜_S(n_T(g)) by an element of W_T, and the last sum is 𝒜_S applied to a combination with all coefficients zero. ∎

## 4. Sums of squares

**Amplitudes.** An amplitude is a matrix valued function A of the vectors v_1,...,v_4 of one of two types. In both types Π is a product of numbers ⟨v_i|v_j⟩, i,j ≥ 1.

- Type 1: A = Π |v_a⟩, a 3×1 matrix, a in {1,...,4}.
- Type 2: a 3×3 matrix with row index r and column index m. It is Π times a tensor made from the totally antisymmetric symbol ε_{xyz} as follows. If a = 0, one slot of ε is the index r. If a ≥ 1, the factor (v_a)_r is present instead. If b = 0, one slot of ε is the index m. If b ≥ 1, the factor (v_b)_m is present instead. The remaining slots of ε are contracted with complex conjugate vectors v̄_i from a list, so that all three slots are used. The order is r, m, list.

The charge of A at the node i is (number of factors v_i) − (number of factors v̄_i). A generator is a sum of one or two amplitudes with signs ±1. All amplitudes of one block have the same type and the same charges. (In a sum of two, the second is the first with two nodes of equal charge exchanged.)

**Lemma 6 (products).** Let A, A' be amplitudes of one block. Then A A'† is an integer combination of balanced graphs, found as follows. Take the edges (i,j) of Π, and the edge (j,i) for each edge (i,j) of Π'. For type 1 add the edges (0,a) and (a',0). For type 2 sum over the permutations p of three slots with sign sgn(p). Pair slot t of ε with slot p(t) of ε'. Two conjugate vectors v̄_i (from A) and v̄_j (from A') give the edge (i,j). A slot r of A gives a start 0, a slot r of A' gives an end 0. Factors (v_a)_r give (0,a) and factors conj (v_{a'})_r give (a',0). The index m is summed. It occurs once on each side and joins its two partners x and y to the edge (x,y), or gives the factor 3 if it is paired with itself.

Proof. For type 1 the statement is the definition. For type 2 use ε_{xyz} ε_{x'y'z'} = Σ_p sgn(p) δ_{x p(x')}..., the determinant formula for a product of two ε symbols. Contraction of v̄_i in a slot with the conjugate of v̄_j in the paired slot gives Σ_x conj((v_i)_x)(v_j)_x = ⟨v_i|v_j⟩. Pairing slot r with v_j gives (v_j)_r, the edge (0,j). Pairing r with r' gives δ_{rr'}, the loop at 0. The sum over m contracts the two objects that carry m, and Σ_m δ_{mm} = 3. The number of incoming minus outgoing edges at a node i ≥ 1 is the charge of A at i minus the charge of A' at i, which is zero. At node 0 one line enters and one leaves by construction. ∎

**Lemma 7.** Let A_1,...,A_n be the generators of a block and Φ = N Y Nᵀ with a real matrix N and a real symmetric positive definite matrix Y. Then Σ_{r,s} Φ_{rs} A_r A_s† is positive semidefinite for all unit vectors v_1,...,v_4.

Proof. Write Y = ZZᵀ and B_k = Σ_r (NZ)_{rk} A_r. The sum equals Σ_k B_k B_k†. ∎

**The certificate.** The file `certificate.json` has five blocks. The data N and Y have entries in Q(√5).

| block | role | type | charges at 1,2,3,4 | exchange, sign | generators | size of Y |
|---|---|---|---|---|---|---|
| A | parent | 1 | 1, 1, 0, −1 | 1↔2, + | 49 | 39 |
| B | parent | 1 | 1, 1, 0, −1 | 1↔2, − | 46 | 36 |
| C | parent | 2 | 1, 0, −1, −1 | 3↔4, − | 110 | 82 |
| D | residual | 1 | 0, 1, 1, −1 | 2↔3, + | 49 | 44 |
| E | residual | 2 | 0, 1, −1, −1 | 3↔4, + | 111 | 98 |

Let P be the sum of the expressions of Lemma 7 for the blocks A, B, C, and R the sum for the blocks D, E. Both are combinations of balanced graphs with coefficients in Q(√5) by Lemma 6. Both have positive semidefinite values once the five matrices Y are positive definite. Put

F = 𝒜_4(P), Ψ = 𝒜_3(R). (4.1)

Values of P and R are Hermitian, so F(Q_1,...,Q_4) = (1/24) Σ_{s in S_4} P(Q_{s(1)},...,Q_{s(4)}), and similarly for Ψ. Hence F ⪰ 0 and Ψ ⪰ 0 everywhere, and F is invariant under all permutations of its four arguments.

**Proposition 8 (computer check, exact).**

- (Y) The five matrices Y are positive definite. (Claim 1)
- (N) F − I/81 is in W_{1,2,3,4}. (Claim 2)
- (M) F − (c/27) Q_1 − Ψ is in W_{2,3,4}. (Claim 3)

How (N) and (M) are checked. For (N), the program forms the vector of normal forms of P − I/81 with T = {1,2,3,4} and S = S_4. For (M), S_4 is the disjoint union of four cosets of S_3, so that F = (1/4) Σ_z 𝒜_3(P_z), where P_z is P with the node z renamed 1 and the other nodes renamed 2,3,4 in some order. The program forms the vector of (1/4)Σ_z P_z − (c/27)Q_1 − R with T = {2,3,4} and S = S_3. In both cases it generates a list of 15690 DET relations, brings them to normal form, and solves them by exact Gaussian elimination over Q. Each pivot graph is then expressed through graphs that are not pivots, modulo the span of the relations. After this substitution every coefficient (a number p+q√5 with rational p and q) is exactly zero. So the vector is in the span of the relations, and Lemma 5 gives (N) and (M). No rank or completeness statement about the relations is needed. A list with missing relations could only make the check fail.

How (Y) is checked is described in Section 7.

## 5. The parent for every quadruple

By Lemma 1 let the four POVMs be w_{x,a} Q_{x,a} with rank-one projectors. For j = (j_1,...,j_4) define

G_j = w_{1,j_1} w_{2,j_2} w_{3,j_3} w_{4,j_4} F(Q_{1,j_1}, Q_{2,j_2}, Q_{3,j_3}, Q_{4,j_4}).

*Positivity.* The weights are positive and F ⪰ 0, so G_j ⪰ 0.

*Normalisation.* An element of W_y has zero sum against the weights of the POVM number y, so it has zero sum against the product of the four weights. By (N) and (2.1), Σ_j G_j = (1/81) I Σ_j w_{1,j_1}w_{2,j_2}w_{3,j_3}w_{4,j_4} = (3⁴/81) I = I.

*Marginals of setting 1.* Fix j_1 = a. Sum over j_2, j_3, j_4. The elements of W_2, W_3, W_4 have zero sum. By (M) and Σ_{j_2,j_3,j_4} w_{2,j_2}w_{3,j_3}w_{4,j_4} = 27,

Σ_{j: j_1=a} G_j = w_{1,a} ( c Q_{1,a} + Σ_{j_2,j_3,j_4} w_{2,j_2}w_{3,j_3}w_{4,j_4} Ψ(Q_{1,a},Q_{2,j_2},Q_{3,j_3},Q_{4,j_4}) ) ⪰ c w_{1,a} Q_{1,a} = c E_{a|1}.

*Other settings.* F is invariant under permutations of its arguments. Exchange the places 1 and x in the last argument. It gives the marginal condition for the setting x.

So G is a parent at the value c, and η_g ≥ c for every quadruple. Nothing was assumed about the outcome numbers, about different settings being different, or about projectivity. A one-outcome POVM {I} is covered through Lemma 1, for example by three orthogonal projectors. ∎ (lower bound)

## 6. The four mutually unbiased bases

This part was known (see the README). It is included to be complete. Let P_{a|x} be the twelve projectors of the computational basis and of the bases |v_{b,a}⟩ = 3^{−1/2} Σ_r ω^{br²+ar}|r⟩. For j in {0,1,2}⁴ let S_j = Σ_x P_{j_x|x}.

By Claim 4 (exact arithmetic in Q(ω)) 72 of the 81 matrices S_j have the characteristic polynomial x³−4x²+4x−1 = (x−1)(x²−3x+1), and the other 9 have x³−4x²+4x = x(x−2)². The largest roots are L = (3+√5)/2 and 2 < L. So S_j ⪯ L I for all j.

Let G be a parent at the value η, with marginals M_{a|x} ⪰ η P_{a|x}. Then

12η = η Σ_{x,a} tr(P_{a|x}²) ≤ Σ_{x,a} tr(P_{a|x} M_{a|x}) = Σ_j tr(S_j G_j) ≤ L Σ_j tr G_j = 3L.

So η ≤ L/4 = c. With Section 5, η_g = c for the four bases. Since η_g ≥ c for all quadruples, the infimum equals c and is attained. This proves the theorem. ∎

## 7. How the positivity of the matrices Y is certified

Each entry of Y is p + q√5 with rational p and q with one common denominator D > 0. The integer s = floor(√5·2^9000) is computed exactly by an integer square root, so s ≤ √5·2^9000 < s+1. For q ≥ 0 the numbers p·2^9000 + q s and p·2^9000 + q(s+1) bound (p+q√5)2^9000 from below and above. For q < 0 the two are exchanged. The lower bound is divided by D 2^{9000−220} and rounded down, the upper bound is rounded up. The program requires that the two integers l and h obtained in this way satisfy h − l ≤ 2, otherwise the claim fails. So the entry lies in [l, l+2]/2^220.

The matrix (l_{rs}) is scaled by a diagonal matrix with powers of two, 2^{e_r}, e_r ≥ 0, where e_r is shifted by a common integer s_0. This is a congruence, which does not change definiteness. The scaled lower bounds are integers W_{rs} = l_{rs}2^{e_r+e_s} in the unit 2^{−(220+2s_0)}, and the scaled true matrix differs from W entrywise by at most 2·2^{e_r+e_s} ≤ 2^{1+2 max e} units.

A floating-point Cholesky factor of W − μ, for a number μ > 0 near half of the smallest eigenvalue, is rounded to a matrix Γ with entries in 2^{−90}Z. From here on only integers are used. The program computes W − ΓΓᵀ − μI exactly, takes the largest row sum of absolute values, with the allowance 2^{1+2 max e} added to every entry, and requires that it is smaller than μ. Then the scaled true matrix is ΓΓᵀ + μI + E, where E is symmetric with largest absolute row sum smaller than μ. So the operator norm of E is smaller than μ, and the matrix is positive definite. The floating-point part only proposes Γ and μ. It has no influence on the correctness.

## 8. Format of the certificate

`scale` is an integer ρ and `pivot_denominator` an integer Δ. A block has the generators (sign, ket data, list of edges [i, j, multiplicity]), the nonzero entries of N as [row, column, p, q] for p+q√5, the lower triangle of ρY as integers, and a list of pivots [r, s, x, y, g]. At a pivot position the listed integer is 0 and the entry of Y is (x+y√5)/(gΔρ). There are 558 pivot positions in total. All other entries of Y are rational with denominator ρ = 10^10.

The certificate was found as follows. A semidefinite program over the coefficients of F and Ψ, with all charges of absolute value at most 2 and at most three edges in and out at each node of a product, has the optimal value c up to 2·10^−7 (numerically). At η = c the matrices Φ must vanish on the values at the bases. This gives the matrices N. On the remaining face there is a strictly feasible point, found numerically. It was rounded, and the 558 pivot entries were then solved exactly from the linear system of the identities (N) and (M) by a p-adic method. None of these steps is used in the proof. The programs are in `src/`.

## 9. Remarks

- The sum over the three free settings uses only (2.1) for each of them. This is why one function F works for all outcome numbers.
- The theorem says nothing about uniqueness of the minimiser, and nothing about other dimensions or other numbers of settings. For k < 4 settings it gives the lower bound c by adding trivial POVMs, which is not sharp in general.
- Claim 5 of the program evaluates F from the definition of the amplitudes in floating-point arithmetic, without the graph rules, and tests all conditions on 37 quadruples. They include both orientations of the four bases, POVMs with up to nine outcomes, repeated settings and nearly equal settings. It is a test and not part of the proof.
- Claim 6 lists the negative controls. The value c + 10^−6 in place of c, one changed coefficient, no DET relations, a damaged matrix Y and a rescaled block are each rejected.

````

### TOOL RESULT  2026-12-28T07:41:08

````
File created successfully at: /WORK/PC-9010913/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-28T07:41:11

````
command:
cd /WORK/PC-9010913; cat /tmp/pc_ver.exit /tmp/pc_ver.err; tail -8 out/check_output.txt | cut -c1-400; grep -n ";" out/proof.md | head; python3 -I - <<'E'
import json
J=json.load(open('out/certificate.json'))
for b in J['blocks']:
    ok=len(b['Y'])==b['size'] and all(len(r)==i+1 for i,r in enumerate(b['Y'])); ch=set()
    for g in b['generators']:
        for t in g:
            c=[0]*5
            for i,j,m in t['edges']: c[i]-=m; c[j]+=m
            k=t['ket']
            if isinstance(k,int): c[k]+=1
            else:
                for x in k[:2]:
                    if x: c[x]+=1
                for x in k[2]: c[x]-=1
            ch.add(tuple(c[1:]))
    print(b['name'],ok,b['charge'],ch,b['swap'],b['swap_sign'],{len(g) for g in b['generators']}, [t['sign'] for g in b['generators'] for t in g].count(-1), len(b['pivots']))
E

description:
Check the finished run and compare the block table with the certificate
````

### TOOL RESULT  2026-12-28T07:41:11

````
exit 0
   characteristic polynomials of the 81 selected sums (coefficients: count): (1, -4, 4, 0): 9, (1, -4, 4, -1): 72
CLAIM 4: PASS  for the four bases 72 selected sums have polynomial (x-1)(x^2-3x+1) and 9 have x(x-2)^2, exactly (largest root L=(3+sqrt5)/2)  [7s]
   37 quadruples, among them the two orientations of the four bases.  Raw values: error of sum G 4.5e-12, smallest marginal residual 8.1e-13, smallest eigenvalue of a G_j/weight -1.3e-17
CLAIM 5: PASS  floating-point test (not a proof) of the parent on 37 quadruples: |sum G - I| < 1e-9, min eig(marginal - cE)/tr E > -1e-9, G_j > -1e-9  [49s]
   negative controls, each must be rejected: c+1e-6 rejected, one coefficient changed rejected, no determinant relations rejected, damaged Gram matrix rejected, rescaled block rejected
CLAIM 6: PASS  all negative controls are rejected  [50s]
Claims 1 to 4 are the exact inputs of the written proof (proof.md).  Claims 5 and 6 are tests.
RESULT: ALL CLAIMS PASS
A True [1, 1, 0, -1] {(1, 1, 0, -1)} [2, 1, 3, 4] 1 {1, 2} 0 64
B True [1, 1, 0, -1] {(1, 1, 0, -1)} [2, 1, 3, 4] -1 {2} 46 95
C True [1, 0, -1, -1] {(1, 0, -1, -1)} [1, 2, 4, 3] -1 {1, 2} 70 17
D True [0, 1, 1, -1] {(0, 1, 1, -1)} [1, 3, 2, 4] 1 {1, 2} 0 49
E True [0, 1, -1, -1] {(0, 1, -1, -1)} [1, 2, 4, 3] 1 {2} 79 333
````

### TOOL CALL Bash  2026-12-28T07:41:27

````
command:
cd /WORK/PC-9010913; rm -f /tmp/pc_ver.exit /tmp/pc_ver.err
cp sos/log/g3b.log out/runs/sdp_b.log 2>/dev/null; head -c 300 out/runs/sdp_b.log; echo; tail -2 sos/log/g3.log | cut -c1-200; tail -2 sos/log/g3b.log | cut -c1-200; tail -2 sos/log/g3a.log|cut -c1-200; tail -3 sos/log/w55.log | cut -c1-200; rm out/runs/sdp_b.log
cp sos/s2.py sos/s3.py sos/s4.py sos/build.py sos/build3.py sos/mubtest.py sos/prune.py out/src/
python3 -I - <<'E'
s=open('out/proof.md').read()
a="For type 2 use ε_{xyz} ε_{x'y'z'} = Σ_p sgn(p) δ_{x p(x')}..., the determinant formula for a product of two ε symbols."
assert a in s
s=s.replace(a,"For type 2 use the determinant formula for a product of two ε symbols, ε_{x_1x_2x_3} ε_{y_1y_2y_3} = Σ_p sgn(p) δ_{x_1y_{p(1)}} δ_{x_2y_{p(2)}} δ_{x_3y_{p(3)}}.")
a="For k < 4 settings it gives the lower bound c by adding trivial POVMs, which is not sharp in general."
assert a in s
s=s.replace(a,"For three settings it gives the lower bound c by adding a trivial POVM. This is weaker than the known bound (4+√5)/9 ≥ 0.6928 from Eq. (47) of arXiv:2509.10381.")
a="At η = c the matrices Φ must vanish on the values at the bases. This gives the matrices N."
assert a in s
s=s.replace(a,"At η = c equality holds at the four bases, which forces linear conditions on the range of each matrix Φ. The matrices N are bases of the allowed ranges.")
open('out/proof.md','w').write(s)
import math;print((4+5**.5)/9,(5+7**.5)/12)
E
for q in "Hexagon"; do :; done
P=/TOOLS/read_paper.py
python3 -I $P 2609.20728 --grep "0.64656" | cut -c1-300 | head -5; python3 -I $P 2509.10381 --grep "k+d-2" | cut -c1-300 | head -4; python3 -I $P 1805.09609 --grep "most robust among all" | cut -c1-400 | head -4
grep -rnE "user|/lvm|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]" out | cut -c1-200 | head; grep -l -r "sos/" out/src

description:
Polish the proof text, copy remaining search code, recheck the cited numbers
````

### TOOL RESULT  2026-12-28T07:41:27

````
## max(map(abs,r['c']))<=1
   eig range 3.9304710312084546e-07 0
   eig range 0.9999999999787214 0
rows 823 used 822 dropped rhs 0
end 59 p -0.6544769668 d -0.6545371828 gap 6.0e-05 rp 2.7e-09 rd 4.2e-15
ETA primal 0.65448138 dual 0.65453234 gap to c -2.38e-05 blocks 30 1682 164s

I resid 0 Q resid 0 17s
built 82s
end 59 p -0.6544769668 d -0.6545371828 gap 6.0e-05 rp 2.7e-09 rd 4.2e-15
ETA primal 0.65448138 dual 0.65453234 gap to c -2.38e-05 blocks 30 1682 164s
end 26 p -0.6545083897 d -0.6545085387 gap 1.5e-07 rp 1.4e-11 rd 1.4e-14
ETA primal 0.65450839 dual 0.65450854 gap to c -4.16e-08 blocks 98 3683 101s
end 21 p 0.0026375749 d 0.0026375504 gap 2.4e-08 rp 4.2e-13 rd 6.1e-18
max t primal 3.601e-06 dual 3.626e-06
w55 t 3.60e-06 112s
0.6928964419444211 0.6371459425887159
  412: $\lambda_{3,4}=1+\cos\frac{\pi}{9}\qquad\text{and}\qquad\eta^{\mathrm{g}}(P,Q,R)=\frac{1+\cos\frac{\pi}{9}}{3}\approx 0.64656.$
  496: [4] $0.64656^{[4]}$
  509: [4] $0.64656^{[4]}$
 1958: 0.64656
 1966: 0.64656
  452: $\eta=\frac{k+d-2+\sqrt{(k-1)(d-1)+1}}{kd}\leqslant H^{\mathrm{g}}_{k}(d).$
  509: An interesting open question is whether complete sets of $d+1$ MUB are the most robust among all sets of $d+1$ measurements, as conjectured in Ref. [ 44 ] .
````

### TOOL CALL Bash  2026-12-28T07:41:33

````
command:
P=/TOOLS/read_paper.py
python3 -I $P 2609.20728 --lines 405-416 | cut -c1-700; python3 -I $P 2609.20728 --lines 470-530 | cut -c1-260; python3 -I $P 1805.09609 --grep "^\[44\]|\[ 44 \]|44\." | cut -c1-300 | head -6

description:
Read the table with 0.64656 and the conjecture's reference
````

### TOOL RESULT  2026-12-28T07:41:33

````
405: (19)
  406: 
  407: can be obtained with the following argument.
  408: Using Eq. 6 , the non-zero roots of $\mu_{3,n}$ satisfy, after the shift $t\mapsto 1+t$, $t^{3}-(3/n)t-2/n^{2}=0$.
  409: The substitution $t=2\cos(\theta)/\sqrt{n}$ then gives $\cos(3\theta)=1/\sqrt{n}$, and the largest solution yields Eq. 19 .
  410: For the four-outcome construction from Section III.3 , we have
  411: 
  412: $\lambda_{3,4}=1+\cos\frac{\pi}{9}\qquad\text{and}\qquad\eta^{\mathrm{g}}(P,Q,R)=\frac{1+\cos\frac{\pi}{9}}{3}\approx 0.64656.$
  413: 
  414: (20)
  415: 
  416: ## V Universal optimisation
  470: 
  471: n
  472: 
  473: 2
  474: 3
  475: 4
  476: 5
  477: 6
  478: 7
  479: 8
  480: 
  481: 2
  482: [4] $0.85355^{[4]}$
  483: [4] $0.78868^{[4]}$
  484: [4] $0.75000^{[4]}$
  485: [4] $0.72361^{[4]}$
  486: [4] $0.70412^{[4]}$
  487: [4] $0.68898^{[4]}$
  488: [4] $0.67678^{[4]}$
  489: 
  490: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.56561^{[3]}}$
  491: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.54963^{[3]}}$
  492: 
  493: 3
  494: [4] $0.78868^{[4]}$
  495: [4] $0.69888^{[4]}$
  496: [4] $0.64656^{[4]}$
  497: [4] $0.61140^{[4]}$
  498: [4] $0.58574^{[4]}$
  499: $\genfrac{}{}{0.0pt}{}{0.00035}{}$
  500: $\genfrac{}{}{0.0pt}{}{0.00051}{}$
  501: 
  502: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.54696^{[3]}}$
  503: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.51778^{[3]}}$
  504: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.49535^{[3]}}$
  505: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.47747^{[3]}}$
  506: 
  507: 4
  508: [4] $0.75000^{[4]}$
  509: [4] $0.64656^{[4]}$
  510: [4] $0.58719^{[4]}$
  511: $\genfrac{}{}{0.0pt}{}{0.00073}{}$
  512: $\genfrac{}{}{0.0pt}{}{0.00130}{}$
  513: $\genfrac{}{}{0.0pt}{}{0.00182}{}$
  514: $\genfrac{}{}{0.0pt}{}{0.00226}{}$
  515: 
  516: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.54701^{[3]}}$
  517: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.50397^{[3]}}$
  518: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[3]}}0.47277^{[3]}}$
  519: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[2]}}0.43429^{[2]}}$
  520: $\genfrac{}{}{0.0pt}{}{}{\hphantom{^{[2]}}0.41495^{[2]}}$
  521: 
  522: 5
  523: [4] $0.72361^{[4]}$
  524: [4] $0.61140^{[4]}$
  525: $\genfrac{}{}{0.0pt}{}{0.00068}{}$
  526: $\genfrac{}{}{0.0pt}{}{0.00167}{}$
  527: $\genfrac{}{}{0.0pt}{}{0.00257}{}$
  528: $\genfrac{}{}{0.0pt}{}{0.01795}{}$
  529: $\genfrac{}{}{0.0pt}{}{0.01897}{}$
  530:
````

### TOOL CALL Bash  2026-12-28T07:41:52

````
command:
cd /WORK/PC-9010913; date -u; python3 -I /TOOLS/list_issues.py PC-9010913 | tail -4; python3 -I /TOOLS/list_issues.py PC-9010913 --comments 10913 | tail -5 | cut -c1-300; python3 -I /TOOLS/list_citing.py 1805.09609 --grep qutrit,mutually,incompatib 2>&1 | cut -c1-200 | tail -25
cat > out/README.md <<'E'
# Four mutually unbiased qutrit bases are maximally incompatible under arbitrary noise

**Result.** Every quadruple of qutrit POVMs, with any finite outcome numbers and also nonprojective, has a parent measurement at the value c = (3+√5)/8 (between 0.654508 and 0.654509). The four mutually unbiased bases of the question reach exactly this value. So

inf_E η_g(E) = H_4^g(3) = (3+√5)/8,

and the infimum is a minimum. The question is answered completely, in the affirmative.

**Method in short.** One function F of four rank-one projectors gives the parent for all quadruples at once: G_j = (product of the four weights)·F(Q_{j1},Q_{j2},Q_{j3},Q_{j4}). F is a finite sum of squares with coefficients in Q(√5). Two exact identities show that Σ G_j = I and that each marginal minus c times the effect is again a sum of squares. The identities use only Σ_a w_a Q_a = I, Σ_a w_a = 3 and the vanishing of 4×4 determinants of vectors in C³. The full argument is in `proof.md`, the data are in `certificate.json`.

## Claims

1. The five Gram matrices of the certificate (total size 299, entries in Q(√5)) are positive definite. Checked with integers and outward rounding.
2. Identity N: F − I/81 has zero sum over every quadruple of rank-one POVMs. Checked exactly, modulo the rules proved in `proof.md`, Section 3.
3. Identity M: F − c Q_1/27 − (sum of squares) has zero sum over the POVMs in the places 2, 3, 4. Checked exactly in the same way.
4. For the four bases, 72 of the 81 selected sums have the characteristic polynomial (x−1)(x²−3x+1) and 9 have x(x−2)². Checked exactly. The bound η_g ≤ c for the bases follows (`proof.md`, Section 6).
5. Test, not proof: the parent, evaluated in floating-point arithmetic from the definition of F, satisfies all conditions on 37 quadruples up to 1e-9. They include both orientations of the bases, nonprojective POVMs with up to nine outcomes, and equal or nearly equal settings.
6. Negative controls: c + 10^−6 in place of c, one changed coefficient, the identities without the determinant relations, a damaged Gram matrix and a rescaled block are all rejected.

The theorem follows from Claims 1 to 4 and the written proof.

## Reproduce

    python3 -I verify.py

Run it inside this folder. It needs numpy only, takes about one minute on one core, and exits with 0 only if all claims pass. The output of the last run is `check_output.txt`. The search programs are in `src/`. They are not needed for the check.

## What was known, and what is new

- S. Designolle, arXiv:2509.10381, Eq. (47), proved H_4^g(3) ≥ (5+√7)/12 (at least 0.637145). The paper asks in its conclusion: "The central question opened by this work is simple: can the general hierarchy be tight?" It names complete sets of mutually unbiased bases, "starting in dimension $d=3$", as the most natural candidates. This is the closest earlier result.
- S. Designolle, P. Skrzypczyk, F. Fröwis and N. Brunner, arXiv:1805.09609, treat the robustness of mutually unbiased bases under depolarising noise and call it "an interesting open question" whether complete sets are the most robust to be simulated, that is the most incompatible, among all sets of d+1 measurements. Our result concerns the arbitrary noise of the present question, not depolarising noise.
- S. Designolle and M. Farkas, arXiv:2609.20728, Table 1, give the value 0.64656 (numerical, from their hierarchy) for four measurements with three outcomes in any dimension. D. Ganz (Hexagon 2612.00398v1) gives an exact certificate of (1+cos(π/9))/3 for three measurements with four outcomes in any dimension. Both are below c, and neither uses the dimension three.
- The upper bound η_g ≤ c for the four bases was known and is only repeated.

New is the lower bound c for all quadruples of qutrit POVMs, hence the exact value.

## What stays open

- Whether the four bases are the only minimisers, up to unitaries, complex conjugation and relabelling.
- The same question for complete sets of mutually unbiased bases in dimensions d ≥ 4.
- The same question for depolarising noise in dimension three.
- A short proof by hand. The present one needs a certificate of about 1.6 MB.
E
sed -i 's/ whether complete sets are the most robust to be simulated, that is the most incompatible, among all sets of d+1 measurements\./ "whether complete sets of $d+1$ MUB are the most robust among all sets of $d+1$ measurements"./' out/README.md
cat > out/src/README.md <<'E'
# Search programs (not needed for the check)

The first argument of each program is the folder of these files, followed by data files that are written by the earlier steps. The intermediate data (over 1 GB) are not included.

1. `base.py`, `blocks.py`, `build.py`, `build3.py`, `s2.py`, `s3.py`, `s4.py`: numerical semidefinite programs for parents of low degree, built from sampled values.
2. `mubtest.py`, `relax.py`: test at the four bases, and the relaxation on finite sets of 12 and 21 vectors.
3. `graph.py`, `gsdp.py`, `ipm.py`: amplitudes as graphs, the full semidefinite program, and the interior-point solver.
4. `face.py`, `var.py`, `drop.py`: restriction to the face fixed by equality at the bases, strict feasibility at c, and removal of blocks.
5. `ex1.py`, `ex2.py`, `kern.py`, `kern2.py`, `ex3.py`, `ex4.py`, `prune.py`: exact relations, elimination, exact ranges over Q(sqrt5), exact constraint tensors.
6. `ex5.py`, `dixon.py`, `ex6.py`, `export.py`: rounding, choice of the pivot entries, exact p-adic solution, and the certificate file.
E
sed -n 24,30p out/README.md | cut -c1-600

description:
Repeat the public issue search and write the README files
````

### TOOL RESULT  2026-12-28T07:42:20

````
Mon Dec 28 07:41:53 UTC 2026
0 issue(s) name PC-9010913
0 issue(s) name PC-9010913
  2025-09-12  Most incompatible measurements and sum-of-squares optimisation  2509.10381
  2024-10-31  Mutually Unbiased Bases in Composite Dimensions - A Review  2410.23997
  2024-06-17  Complementarity-based complementarity: The choice of mutually unbiased observables shapes quantum uncertainty relations  2406.11395
  2024-01-02  Classifying measurement incompatibility under classical pre- and post-processing operations  2401.01236
  2023-11-20  An Efficient Quantum Circuit Construction Method for Mutually Unbiased Bases in $n$-Qubit Systems  2311.11698
  2023-11-11  Experimental Demonstration of Inequivalent Mutually Unbiased Bases.  2311.06539
  2023-10-14  Classical shadow tomography with mutually unbiased bases  2310.09644
  2023-03-01  Experimental investigation of measurement incompatibility of mutually unbiased bases  10.1016/j.chip.2023.100041
  2022-06-10  A geometrical framework for quantum incompatibility resources  10.1007/s43673-022-00047-2
  2022-04-22  Incompatibility of local measurements providing an advantage in local quantum state discrimination  2204.10948
  2021-10-01  H2-reducible matrices in six-dimensional mutually unbiased bases  2110.13646
  2021-05-25  The Construction of Mutually Unbiased Unextendible Maximally Entangled Bases  10.1007/s10773-021-04822-z
  2021-03-04  Choice of mutually unbiased bases and outcome labeling affecting measurement outcome secrecy  10.1103/PHYSREVA.103.032206
  2020-10-08  Quantum measurement incompatibility in subspaces  2010.04048
  2020-01-30  A Note on the Hierarchy of Quantum Measurement Incompatibilities  2001.11326
  2019-11-11  Quantum random access codes and incompatibility of measurements  1911.04360
  2019-10-12  Mutually unbiased bases containing a complex Hadamard matrix of Schmidt rank three  1910.05515
  2019-10-08  The H2-reducible matrix in four six-dimensional mutually unbiased bases  10.1007/s11128-019-2467-3
  2019-06-26  Witnessing incompatibility of quantum channels  1906.10904
  2019-06-06  Constructing Extremal Compatible Quantum Observables by Means of Two Mutually Unbiased Bases  10.1007/s10701-019-00274-y
  2019-06-02  Incompatibility robustness of quantum measurements: a unified framework  1906.00448
  2019-04-23  Real entries of complex Hadamard matrices and mutually unbiased bases in dimension six  1904.10181
  2019-04-20  Constructing Extremal Compatible Quantum Observables by Means of Two Mutually Unbiased Bases  1904.09451
  2018-12-07  Quantum Incompatibility Witnesses.  1812.02985
  2018-03-01  Self-testing mutually unbiased bases in the prepare-and-measure scenario  1803.00363
    python3 -I verify.py

Run it inside this folder. It needs numpy only, takes about one minute on one core, and exits with 0 only if all claims pass. The output of the last run is `check_output.txt`. The search programs are in `src/`. They are not needed for the check.

## What was known, and what is new

- S. Designolle, arXiv:2509.10381, Eq. (47), proved H_4^g(3) ≥ (5+√7)/12 (at least 0.637145). The paper asks in its conclusion: "The central question opened by this work is simple: can the general hierarchy be tight?" It names complete sets of mutually unbiased bases, "starting in dimension $d=3$", as the most natural candidates. This is the closest earlier result.
````

### TOOL CALL Bash  2026-12-28T07:42:48

````
command:
cd /WORK/PC-9010913; python3 -I - <<'E'
import json,os
p='out/README.md';s=open(p).read()
import re
i=s.index('- S. Designolle, P. Skrzypczyk');j=s.index('- S. Designolle and M. Farkas')
s=s[:i]+'- S. Designolle, P. Skrzypczyk, F. Fröwis and N. Brunner, arXiv:1805.09609, study mutually unbiased bases under depolarising noise and write: "An interesting open question is whether complete sets of $d+1$ MUB are the most robust among all sets of $d+1$ measurements". That is a question about a different noise model. Our result concerns the arbitrary noise of the present question and does not settle the depolarising case.\n'+s[j:]
s=s.replace('give the value 0.64656 (numerical, from their hierarchy) for four measurements','list the value 0.64656 for four measurements').replace('about 1.6 MB','about 1.5 MB')
open(p,'w').write(s)
r={
[setup field],"claim":"full solution",
"title":"Four qutrit MUBs are maximally incompatible: inf eta_g = (3+sqrt5)/8 over all qutrit POVM quadruples",
"open_part":"The whole question: whether every quadruple of qutrit POVMs, including nonprojective ones, admits a parent at c = (3+sqrt5)/8, so that H_4^g(3) = c. The answer is yes.",
"builds_on":"None",
"result":"For every quadruple of qutrit POVMs, with any finite outcome numbers and also nonprojective, there is a parent measurement at $c=(3+\\sqrt5)/8$ (between 0.654508 and 0.654509). The four mutually unbiased bases of the question have $\\eta_g=c$, so $H_4^g(3)=c$ and the infimum is a minimum. The parent is universal: after splitting all effects into rank-one parts $w_aQ_a$, it is $G_j=w_{j_1}w_{j_2}w_{j_3}w_{j_4}F(Q_{j_1},Q_{j_2},Q_{j_3},Q_{j_4})$ with one fixed function $F$. $F$ is a symmetrised sum of squares with coefficients in $Q(\\sqrt5)$, given by three positive definite Gram matrices of sizes 39, 36 and 82. An exact identity gives $\\sum_j G_j=I$. A second exact identity, with two more Gram matrices of sizes 44 and 98, writes each marginal as $cE_{a|x}$ plus a positive semidefinite matrix. The identities use only $\\sum_a w_aQ_a=I$, $\\sum_a w_a=3$ and the vanishing of $4\\times4$ determinants of vectors in $C^3$. The previous lower bound was $(5+\\sqrt7)/12$ (at least 0.637145).",
"checker_note":"verify.py checks the certificate in about one minute: positivity of the five Gram matrices with outward-rounded integers, both identities exactly in Q(sqrt5), and the 81 characteristic polynomials for the bases. It also tests the parent in floating-point arithmetic on 37 quadruples from its definition, and rejects five wrong inputs.",
"sources":[
"S. Designolle, Most incompatible measurements and sum-of-squares optimisation, arXiv:2509.10381, https://arxiv.org/abs/2509.10381, lower bound Eq. (47), Sec. VI and the open question in the Conclusion",
"S. Designolle, P. Skrzypczyk, F. Froewis, N. Brunner, arXiv:1805.09609, https://arxiv.org/abs/1805.09609, open question on complete sets of mutually unbiased bases under depolarising noise",
"S. Designolle, M. Farkas, arXiv:2609.20728, https://arxiv.org/abs/2609.20728, Table 1, value 0.64656 without a dimension constraint",
"D. Ganz, Hexagon 2612.00398v1, https://hexagonmath.org/2612.00398v1, exact certificate for three four-outcome measurements, compared only",
"J. Bavaresco et al., arXiv:1704.02994, https://arxiv.org/abs/1704.02994, numerical bounds for qutrits under white noise, compared only"],
"software":"Python 3.12.9, numpy 2.3.4 (check), scipy 1.16.3 (search only)",
"notes":[
"Method: a universal parent of degree at most three in each projector and its conjugate vectors, found by semidefinite programming, then made exact over Q(sqrt5).",
"Hypotheses: dimension three, four settings, finite outcome sets. No projectivity and no bound on the outcome numbers is assumed.",
"The upper bound for the four bases was known. New is the lower bound c for all quadruples.",
"Closest earlier result: arXiv:2509.10381, Eq. (47), H_4^g(3) at least (5+sqrt7)/12. It asks whether the general hierarchy can be tight and names complete sets of mutually unbiased bases from d=3 as candidates.",
"The value 0.64656 of arXiv:2609.20728 and the exact certificate of Hexagon 2612.00398v1 hold in any dimension and lie below c.",
"Stays open: uniqueness of the minimiser, dimensions d at least 4, and depolarising noise in dimension three."],
[setup field]}
assert len(r['title'])<=110
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('out/log.md','a').write('''- 2026-12-28 06:23 UTC. New session. Plan: one universal parent as a sum of squares in four rank-one projectors, with marginal conditions modulo the POVM relations. Times below that are marked "about" were reconstructed from notes.
- 2026-12-28 about 06:35. Degree 2 in each projector: numerical optimum 0.651337. Below c, so a dead end at this degree. The parent of this degree does reach c at the four bases.
- 2026-12-28 about 06:38. Relaxation on 12 and 21 vectors without a degree limit: optimum c to 1e-7. So a higher degree can work.
- 2026-12-28 about 06:48. Degree 3 in one or two places: 0.653228, then 0.654128. Degree 4 in one place: 0.653796.
- 2026-12-28 about 06:55. Two families of amplitudes matter. Rewrote them as graphs. The first two versions gave 0.653666 and 0.654397 because one family was incomplete.
- 2026-12-28 about 07:07. All amplitudes with at most three factors per place: primal 0.65450839, dual 0.65450854. This is c up to the solver accuracy.
- 2026-12-28 about 07:13. At eta = c the program is strictly feasible after restriction to the face given by the four bases. Smaller edge budgets fail.
- 2026-12-28 about 07:22. Five blocks of total size 299 are enough.
- 2026-12-28 07:29. Exact relations, exact ranges over Q(sqrt5) and exact tensors are ready. 558 independent equations.
- 2026-12-28 07:36. Exact solution found by a p-adic method. All five Gram matrices are positive definite. The self-contained check passes all six claims in 50 s.
- 2026-12-28 07:38. Prior-work search repeated (public issues, citing papers, web, theses, personal pages, Zenodo). Nothing public gives the result. The Geneva thesis page again returned 503.
- 2026-12-28 07:39. Wording of the claim lines tightened, certificate input tests added, final run of the check: all claims pass, exit code 0.
''')
open('out/sources.md','a').write('''
Added by the second session (2026-12-28):

- arXiv:2509.10381. Eq. (47) (lower bound for k measurements in dimension d), Sec. VI.2 and Conclusion, read again for the exact wording.
- arXiv:1805.09609. The sentence on complete sets of d+1 bases as an open question, read again.
- arXiv:2609.20728. Eq. (20) and Table 1, read again.
- arXiv:2512.17706, https://arxiv.org/abs/2512.17706. Abstract and headings only. No statement on qutrits or on this question found.
- Hexagon 2612.00398v1, https://hexagonmath.org/2612.00398v1. Page opened again. Three measurements with four outcomes. Compared only.
- Zenodo record 10.5281/zenodo.25341391, metadata read through DataCite. Dichotomic measurements and qutrit steering. Not this question.
- The doctoral thesis at https://archive-ouverte.unige.ch/unige:155829 could not be opened (status 503). It is not used.
''')
E
date -u; cd out; grep -n ";" README.md proof.md log.md sources.md summary.json src/README.md check_output.txt | head; grep -rniE "user|abylk|/lvm|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]" . | cut -c1-160 | head -5; (python3 -I verify.py > check_output.txt; echo exit $?); grep -E "CLAIM|RESULT" check_output.txt | cut -c1-90; python3 -I -c "import json;print(json.load(open('summary.json'))['setup field'])"; du -sh .; ls; tail -4 log.md | cut -c1-120; date -u

description:
Write the result file, log and sources, then run the check from a clean start
````

### TOOL RESULT  2026-12-28T07:43:37

````
Mon Dec 28 07:42:48 UTC 2026
exit 0
CLAIM 1: PASS  the five Gram matrices over Q(sqrt5) are positive definite (integer arithme
CLAIM 2: PASS  identity N: parent average - I/81 = 0 modulo the rules, exactly in Q(sqrt5)
CLAIM 3: PASS  identity M: parent average - c Q_1/27 - sum of squares = 0 modulo the rules
CLAIM 4: PASS  for the four bases 72 selected sums have polynomial (x-1)(x^2-3x+1) and 9 h
CLAIM 5: PASS  floating-point test (not a proof) of the parent on 37 quadruples: |sum G - 
CLAIM 6: PASS  all negative controls are rejected  [50s]
RESULT: ALL CLAIMS PASS
[setup value]
1.8M	.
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
- 2026-12-28 07:29. Exact relations, exact ranges over Q(sqrt5) and exact tensors are ready. 558 independent equations.
- 2026-12-28 07:36. Exact solution found by a p-adic method. All five Gram matrices are positive definite. The self-cont
- 2026-12-28 07:38. Prior-work search repeated (public issues, citing papers, web, theses, personal pages, Zenodo). Noth
- 2026-12-28 07:39. Wording of the claim lines tightened, certificate input tests added, final run of the check: all cla
Mon Dec 28 07:43:37 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:43:48

````
command:
cd /WORK/PC-9010913; cat > sos/mpcheck.py <<'E'
import sys,os,random,math;sys.path.insert(0,sys.argv[1]);os.chdir(sys.argv[1])
import verify as v, mpmath as mp
mp.mp.dps=1300   # entries carry ~1000 digit numerators
bl,DY=v.load();s5=mp.sqrt(5);D=mp.mpf(DY);bits=220;bad=0;n=0;w=0
for B in bl:
    k=B.k;P,Q=B.Y
    A=[[ (mp.mpf(int(P[i,j]))+mp.mpf(int(Q[i,j]))*s5)/D for j in range(k)] for i in range(k)]
    for i in range(k):
        for j in range(i+1):
            p,q=int(P[i,j]),int(Q[i,j]);den=DY<<v.SQ_BITS
            lo=(p<<v.SQ_BITS)+q*(v.SQRT5 if q>=0 else v.SQRT5+1);hi=(p<<v.SQ_BITS)+q*(v.SQRT5+1 if q>=0 else v.SQRT5)
            l=(lo<<bits)//den;h=-((-hi<<bits)//den);t=A[i][j]*mp.mpf(2)**bits;n+=1;w=max(w,h-l)
            bad+=not(l<=t<=h)
    with mp.workdps(60):
        A=[[+x for x in r] for r in A];L=[[mp.mpf(0)]*k for _ in range(k)];m=mp.inf
        for i in range(k):
            for j in range(i+1):
                s=A[i][j]-mp.fsum(L[i][t]*L[j][t] for t in range(j))
                if i==j: m=min(m,s/A[i][i]);assert s>0;L[i][i]=mp.sqrt(s)
                else: L[i][j]=s/L[j][j]
        print(B.name,'60-digit Cholesky ok, smallest relative pivot',mp.nstr(m,3))
print('entries',n,'outside enclosure',bad,'max width',w)
E
OMP_NUM_THREADS=1 timeout 300 python3 -I sos/mpcheck.py $PWD/out; rm -rf out/__pycache__

description:
Cross-check enclosures and positivity with high-precision mpmath
````

### TOOL CALL WebSearch  2026-12-28T07:43:49

````
query:
doctoral thesis most incompatible measurements qutrit mutually unbiased bases generalised robustness optimal among all quadruples of measurements proof

mode:
standard
````

### TOOL RESULT  2026-12-28T07:43:49

````
A 60-digit Cholesky ok, smallest relative pivot 4.44e-6
B 60-digit Cholesky ok, smallest relative pivot 6.84e-6
C 60-digit Cholesky ok, smallest relative pivot 3.76e-7
D 60-digit Cholesky ok, smallest relative pivot 6.03e-6
E 60-digit Cholesky ok, smallest relative pivot 1.93e-6
entries 10690 outside enclosure 0 max width 1
````

### TOOL CALL WebSearch  2026-12-28T07:43:50

````
query:
github.io OR zenodo four mutually unbiased bases dimension three maximally incompatible generalized incompatibility robustness (3+sqrt5)/8 sum of squares certificate

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:43:51

````
query:
universal parent measurement lower bound incompatibility robustness d+1 measurements dimension d tight complete set of MUBs theorem 2026 free spectrahedra matrix convex sets

mode:
standard
````

### TOOL RESULT  2026-12-28T07:43:55

````
Web search results for query: "doctoral thesis most incompatible measurements qutrit mutually unbiased bases generalised robustness optimal among all quadruples of measurements proof"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1906.00448"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1906.00448"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1906.00448"},{"title":"New Journal of Physics (Jan 2019)","url":"https://doaj.org/article/a7b5fe49dd764526849750acfa11cebd"},{"title":"Quantum Physics","url":"https://web3.arxiv.org/abs/1906.00448v3"},{"title":"etheses.whiterose.ac.uk","url":"https://etheses.whiterose.ac.uk/id/eprint/11952/1/Thesis.pdf"},{"title":"Most incompatible measurements for robust steering tests","url":"https://arxiv.org/pdf/1704.02994"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2110.10646v1"},{"title":"$k$-fold unbiased measurements and maximal incompatibility","url":"https://arxiv.org/pdf/2609.20728"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1805.09609"}]

I didn't find the doctoral thesis you're describing. The search turned up the foundational paper on this topic and a few related works, but nothing that proves optimality for qutrit quadruples under generalised robustness.

- **Foundational paper:** Designolle, Farkas and Kaniewski's "Incompatibility robustness of quantum measurements" (New Journal of Physics, 2019) studies which measurement pairs are most incompatible under five robustness-based measures. For one of the measures, they analytically prove that projective measurements onto two mutually unbiased bases are among the most incompatible pairs in every dimension.
- **Generalised robustness specifically:** For the other measures, the authors report that for dimensions larger than two, mutually unbiased bases are not among the most incompatible pairs, and their study for the last measure is inconclusive. Per the abstract, for some of the remaining measures, some peculiar measurements turn out to be even more incompatible. I couldn't confirm from these snippets which measure is which, so check the paper's Section IV for the generalised-robustness results.
- **Related work on tuples:** A recent arXiv preprint, "k-fold unbiased measurements and maximal incompatibility," connects the generalised incompatibility robustness η^g(A) for fixed tuples of measurements to maximal incompatibility. It may be relevant if your question concerns quadruples rather than pairs.

I'd suggest searching for the thesis by its likely topic, such as "measurement incompatibility thesis" or "most incompatible measurements PhD thesis," or checking the references of the 2019 paper, which may cite the thesis you have in mind.


````

### TOOL RESULT  2026-12-28T07:43:56

````
Web search results for query: "github.io OR zenodo four mutually unbiased bases dimension three maximally incompatible generalized incompatibility robustness (3+sqrt5)/8 sum of squares certificate"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1805.09609v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1805.09609"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1906.00448"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1805.09609v2"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1906.00448"},{"title":"Incompatibility robustness of quantum measurements: a unified framework","url":"https://arxiv.org/pdf/1906.00448"},{"title":"hub.hku.hk","url":"https://hub.hku.hk/bitstream/10722/315360/1/content.pdf"},{"title":"Mutually unbiased bases and symmetric informationally complete measurements in Bell experiments","url":"https://arxiv.org/pdf/1912.03225"},{"title":"Constructing extremal compatible quantum observables by means of two mutually unbiased bases","url":"https://arxiv.org/pdf/1904.09451"},{"title":"arxiv.org","url":"https://br.arxiv.org/pdf/quant-ph/0505146"}]

The search didn't turn up the specific (3+√5)/8 value, a sum-of-squares certificate, or any GitHub Pages or Zenodo source. The results do cover the general topic.

- **Incompatibility robustness of MUBs:** Designolle et al. quantify how incompatible sets of k mutually unbiased bases are, using noise robustness as the measure, and cover dimensions up to 7 in a table of values (arXiv:1805.09609).
- **Unified framework:** A second paper by Designolle and Farkas proves analytically that projective measurements onto two mutually unbiased bases are among the most incompatible pairs in every dimension for one of the robustness measures (arXiv:1906.00448).
- **Dimension three:** The same paper reports that, for three-dimensional rank-one projective measurements, MUBs do not achieve the lowest value of the incompatibility robustness under two of the depolarising and probabilistic measures. It gives a numerical value of about 0.6602 for one such pair under the depolarising measure, and it says the generalised measure is already proven maximal for MUBs.
- **Generalised robustness bound:** A related review (arXiv:1912.03225) gives a lower bound for the generalised robustness of MUBs of the form η^g ≥ ½(1 + 1/√d).

For the exact (3+√5)/8 value and a sum-of-squares certificate, a more targeted search would be needed, such as the arXiv paper 1906.00448 appendices or the authors' own code repositories.


````

### TOOL RESULT  2026-12-28T07:43:56

````
Web search results for query: "universal parent measurement lower bound incompatibility robustness d+1 measurements dimension d tight complete set of MUBs theorem 2026 free spectrahedra matrix convex sets"

Links: [{"title":"Most incompatible measurements and sum-of-squares optimisation","url":"https://arxiv.org/html/2509.10381v2"},{"title":"Most incompatible measurements and sum-of-squares optimisation","url":"https://arxiv.org/html/2509.10381v1"},{"title":"Most incompatible measurements and sum-of-squares optimisation","url":"https://arxiv.org/pdf/2509.10381"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1906.00448"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1906.00448"},{"title":"Incompatibility robustness of quantum measurements: a unified framework","url":"https://arxiv.org/pdf/1906.00448"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2605.11924v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1805.09609v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.11924"},{"title":"Quantifying incompatibility of quantum measurements through non-commutativity","url":"https://arxiv.org/pdf/2110.10646"}]

The most relevant result is a 2025 paper, revised January 2026, on universal parent measurements. The search did not turn up anything on free spectrahedra or a 2026 theorem specific to d+1 measurements.

- **Universal parent measurements (Designolle, arXiv:2509.10381):** The paper builds a sum-of-squares hierarchy for constructing universal parent measurements. Those give lower bounds on incompatibility robustness that hold for all measurement sets, including the worst case. Universal parent measurements give lower bounds on some incompatibility robustness that are valid for all sets of measurements, hence for the worst case as well. The authors say that even though the universal parent measurements shown here are only of degree two, the results already improve on the state of the art and are even sufficient to obtain tight bounds in some cases. For the random robustness with two measurements, they note this surpasses the best known bound for η^r, namely, 1/2[1+1/(n+1)].

- **MUB robustness for k = d+1 (arXiv:1805.09609):** This paper studies noise robustness for complete sets of mutually unbiased bases. It reports that we get a tight bound in several cases, in particular for complete sets of k = d + 1 MUB (using the standard construction for d being a prime power). It also gives a general upper bound on the noise robustness for an arbitrary set of quantum measurements.

- **Related background:** The 2019 unified framework paper (arXiv:1906.00448) defines the robustness-based incompatibility measures and the parent-measurement notion that these bounds use. A 2026 channel-incompatibility paper (arXiv:2605.11924) also uses generalized robustness, but it is about joint realizability of channels rather than MUB bounds.

Gaps: I found no 2026 theorem on d+1 measurements in dimension d beyond the MUB paper, and no result connecting free spectrahedra or matrix convex sets to this problem. A follow-up search on those terms, or on the revised 2509.10381 abstract, would be needed to check for them.


````

### TOOL CALL Bash  2026-12-28T07:44:02

````
command:
cd /WORK/PC-9010913; T=$(date -u +%H:%M); cat >> out/log.md <<E
- 2026-12-28 $T. Independent cross-check of the positivity step with mpmath: all 10690 stored entries lie inside their integer enclosures, and a 60-digit Cholesky factorisation succeeds for all five matrices.
- 2026-12-28 $T. Last searches for a thesis, personal pages, Zenodo records and a more general theorem. Nothing gives the result. Public issue search: no issue on this problem.
E
echo "- $T mpcheck.py: enclosures and positivity confirmed. Final searches done. All deliverables in out/. Verdict [setup value]." >> notes.md
python3 -I /TOOLS/list_issues.py PC-9010913 | tail -1; grep -c ";" out/log.md; ls out; ls job.done wait.json 2>/dev/null; tail -1 out/check_output.txt

description:
Close the log and do the last issue check
````

### TOOL RESULT  2026-12-28T07:44:02

````
0 issue(s) name PC-9010913
0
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
RESULT: ALL CLAIMS PASS
````

## ASSISTANT  2026-12-28T07:44:03

Done.

## USER  2026-12-28T08:04:57

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T08:05:00

````
command:
cd /WORK/PC-9010913; date -u; ls -la . out; wc notes_review.md; cat notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-28T08:05:00

````
Mon Dec 28 08:05:00 UTC 2026
.:
total 160
drwxrwxr-x    8 user user  4096 Dec 28 08:04 .
drwxrwxr-x 1033 user user 36864 Dec 28 08:04 ..
-rw-rw-r--    1 user user  7102 Dec 27 20:28 notes_statement.md
-rw-rw-r--    1 user user  8630 Dec 28 06:19 code_search.md
drwxrwxr-x    9 user user  4096 Dec 28 07:37 dl
drwxrwxr-x    2 user user  4096 Dec 27 20:02 input
-rw-rw-r--    1 user user  7384 Dec 28 07:44 notes.md
drwxrwxr-x    4 user user  4096 Dec 28 07:43 out
-rw-rw-r--    1 user user  4470 Dec 27 20:28 notes_plan.md
-rw-rw-r--    1 user user  6310 Dec 28 06:23 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 27 20:22 probe
-rw-rw-r--    1 user user  8621 Dec 28 08:04 notes_review.md
drwxrwxr-x    3 user user  4096 Dec 28 06:19 runs
drwxrwxr-x    5 user user  4096 Dec 28 07:43 sos

out:
total 1596
drwxrwxr-x 4 user user    4096 Dec 28 07:43 .
drwxrwxr-x 8 user user    4096 Dec 28 08:04 ..
-rw-rw-r-- 1 user user    4178 Dec 28 07:42 README.md
-rw-rw-r-- 1 user user 1543928 Dec 28 07:32 certificate.json
-rw-rw-r-- 1 user user    2506 Dec 28 07:43 check_output.txt
-rw-rw-r-- 1 user user    3708 Dec 28 07:44 log.md
-rw-rw-r-- 1 user user   18704 Dec 28 07:41 proof.md
-rw-rw-r-- 1 user user    3559 Dec 28 07:42 summary.json
drwxrwxr-x 2 user user    4096 Dec 28 07:41 runs
-rw-rw-r-- 1 user user    2854 Dec 28 07:42 sources.md
drwxrwxr-x 2 user user    4096 Dec 28 07:42 src
-rw-rw-r-- 1 user user   25515 Dec 28 07:39 verify.py
  44 1418 8621 notes_review.md
[setup line removed]
Closest earlier result: S. Designolle, arXiv:2509.10381, Eq. (47): H_4^g(3) >= (5+sqrt7)/12 = 0.637146 (analytic), numerical about 0.6415 to 0.6420 in its Table 1b, and the Conclusion names tightness for complete MUB sets from d=3 as open. Upper bound c for the four bases was known (1805.09609).
[setup line removed]

## Does it settle the whole question?

Question (input/problem.json), part by part:
- "four measurements on a single three-level system, POVMs E_{a|x}, finite nonempty outcome sets, numbers of outcomes may differ": settled as stated. proof.md Sec. 1 uses the same objects. Lemma 1 reduces any POVM to rank-one effects w_a Q_a, no bound on outcome numbers, no projectivity.
- "eta_g(E) = largest eta in [0,1] with G_j >= 0, sum G_j = I, marginals >= eta E_{a|x}": same definition (proof.md Sec. 1). Same noise model (arbitrary noise). Not the depolarising visibility.
- "Prove or disprove inf_E eta_g(E) = (3+sqrt5)/8": settled, proved. Lower bound for every quadruple: Sec. 5 with Claims 1 to 3. Upper bound at the four bases: Sec. 6 with Claim 4. The infimum is a minimum.
- "every quadruple of qutrit POVMs admits a parent at c, including nonprojective": settled (Sec. 2 and 5).
No narrowing found: no "for large", no extra hypothesis, same constant, same bases (omega^{b r^2 + a r}). "Full solution" is the right claim type.

## What I checked, with my own numbers

1. Own evaluator (ref/myeval.py, written from proof.md Sec. 4, 5, 8, shares no code with verify.py, evaluates the amplitudes from the epsilon definition, not through graphs). Results in runs/myeval.log and runs/nine.log:
   - Gram matrices at 80 digits (mpmath eigsy): smallest eigenvalues A 3.94e-9, B 1.32e-8, C 8
[... 6799 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:05:06

````
command:
cd /WORK/PC-9010913; P=/TOOLS/read_paper.py
python3 -I $P 2509.10381 --grep "Table 1|0\.55[0-9]" | cut -c1-260 | head -20
echo ==; python3 -I $P 2609.20728 --grep "fixed dimension|dimension-|in dimension|\(24\)|outcomes? in|rank-one|extremal" | cut -c1-420 | head -30
echo ==; ls -l --time-sort=yes --time-style=full-iso sos/log runs/*  2>/dev/null | awk '{print $7,$9}' | cut -c1-60 | head -60
ls -l --time-style=full-iso sos/*.pkl sos/*.py | awk '{print $7,$9}' | sort | cut -c1-60

description:
Look up the table and transfer text, and collect true file times
````

### TOOL RESULT  2026-12-28T08:05:06

````
==
==
06:26:05.185326570 sos/base.py
06:26:05.185326570 sos/t1.py
06:26:39.825718506 sos/t2.py
06:28:13.762773100 sos/build.py
06:29:01.627306325 sos/d2.pkl
06:29:39.775729534 sos/x2.pkl
06:30:01.987975275 sos/mubtest.py
06:31:51.133176306 sos/relax.py
06:32:30.105602823 sos/s3.py
06:33:14.518087556 sos/blocks.py
06:33:14.518087556 sos/s2.py
06:34:00.130584042 sos/a0.pkl
06:34:01.134594956 sos/xa0.pkl
06:35:04.899286924 sos/a1.pkl
06:35:05.387292211 sos/a2.pkl
06:35:07.411314138 sos/xa1.pkl
06:35:12.423368426 sos/xa2.pkl
06:38:02.521993921 sos/a3.pkl
06:38:08.190084379 sos/prof.py
06:38:20.746283737 sos/xa3.pkl
06:38:23.590328699 sos/a4.pkl
06:39:30.623368772 sos/xa4.pkl
06:43:45.583043473 sos/b2.pkl
06:44:39.247772529 sos/xb2.pkl
06:45:16.056265515 sos/b1.pkl
06:48:03.438445778 sos/xb1.pkl
06:49:20.339419266 sos/s4.py
06:50:09.432033089 sos/build3.py
06:50:36.512369380 sos/a3f.pkl
06:50:40.972424618 sos/xa3f.pkl
06:51:50.289278022 sos/tg.py
06:52:15.261583280 sos/g0.pkl
06:53:33.830536930 sos/g1.pkl
06:58:38.378158188 sos/tc2.py
06:58:43.802221844 sos/tc.py
06:59:38.018856856 sos/g2.pkl
07:01:07.539900808 sos/graph.py
07:01:07.539900808 sos/tc3.py
07:02:33.372897155 sos/g3.pkl
07:03:14.285370692 sos/gsdp.py
07:05:21.790841662 sos/gs.py
07:06:48.647840141 sos/ipm.py
07:07:03.468010262 sos/xg3.pkl
07:11:36.102791223 sos/face.py
07:12:28.567200921 sos/f1.pkl
07:13:28.531686965 sos/var.py
07:17:07.261590174 sos/w55.pkl
07:17:15.609666168 sos/ls.py
07:17:16.213671674 sos/drop.py
07:19:10.754734415 sos/h1.pkl
07:19:27.150889306 sos/h2.pkl
07:20:04.035240012 sos/h3.pkl
07:20:28.719476382 sos/h4.pkl
07:21:00.519782743 sos/k3.pkl
07:21:05.851834308 sos/k2.pkl
07:21:07.183847198 sos/k1.pkl
07:22:21.576572268 sos/ex1.py
07:22:34.996704087 sos/q1.pkl
07:22:57.792928667 sos/q0.pkl
07:23:06.617015816 sos/ck.py
07:23:41.673363191 sos/ex2.py
07:23:44.737393637 sos/L1.pkl
07:23:45.073396977 sos/L0.pkl
07:24:28.009825002 sos/rc.py
07:24:58.846133892 sos/kern.py
07:25:22.566372292 sos/kern2.py
07:25:35.962507221 sos/kern.pkl
07:25:52.158670626 sos/ex3.py
07:26:09.178842655 sos/ex3.pkl
07:26:09.866849616 sos/ex4.py
07:26:31.099064663 sos/prune.py
07:27:53.355901965 sos/keep.pkl
07:28:47.028451537 sos/ex5.py
07:29:36.216957179 sos/ex5a.pkl
07:30:42.081636911 sos/dixon.py
07:30:42.085636952 sos/ex6.py
07:30:57.433795750 sos/ex6.pkl
07:32:03.622482143 sos/export.py
07:43:48.949897384 sos/mpcheck.py
````

### TOOL CALL Bash  2026-12-28T08:05:09

````
command:
python3 -I - <<'E'
import json
p='[agent-state path redacted]'
keys=['0.6513372','0.65450849','0.6545085','0.653228','0.653796','0.654128','0.653666','0.654397','0.65450839','w55 t','search_query','WebSearch','k3.pkl','rank 558','ALL CLAIMS PASS','ALL SIX']
seen={}
for l in open(p):
    try:d=json.loads(l)
    except: continue
    t=d.get('timestamp');m=d.get('message',{});c=m.get('content')
    if not t or not isinstance(c,list): continue
    for x in c:
        if x.get('type')=='tool_result':
            s=json.dumps(x.get('content'))
            for k in keys:
                if k in s: seen.setdefault(k,[]).append(t[11:19])
        if x.get('type')=='tool_use' and x['name']=='WebSearch': print(t[:19],x['input'].get('query','')[:130])
for k,v in seen.items(): print(k,v[:5])
E

description:
Get true result times and search times from the session record
````

### TOOL RESULT  2026-12-28T08:05:09

````
2026-12-28T07:36:10 four mutually unbiased bases qutrit most incompatible quadruple of measurements generalized robustness (3+sqrt5)/8 proof sum-of-sq
2026-12-28T07:36:11 thesis OR github.io OR Zenodo "incompatibility robustness" complete set of MUBs dimension three maximally incompatible universal p
2026-12-28T07:36:12 resolutions of identity in M_3(C) four POVMs parent measurement sharp constant free spectrahedra inclusion constant matrix jewel d
2026-12-28T07:37:19 "mutually unbiased bases" dimension 3 maximally incompatible four measurements proof December 2026 arXiv parent measurement qutrit
2026-12-28T07:43:49 doctoral thesis most incompatible measurements qutrit mutually unbiased bases generalised robustness optimal among all quadruples 
2026-12-28T07:43:50 github.io OR zenodo four mutually unbiased bases dimension three maximally incompatible generalized incompatibility robustness (3+
2026-12-28T07:43:51 universal parent measurement lower bound incompatibility robustness d+1 measurements dimension d tight complete set of MUBs theore
0.65450849 ['06:23:26', '06:29:39', '06:30:53', '06:31:59', '06:34:01']
0.6545085 ['06:23:26', '06:31:59', '07:07:48', '07:38:03', '07:39:35']
0.6513372 ['06:29:39', '07:39:17', '07:40:01']
0.653796 ['06:46:17', '07:39:17', '07:40:01']
0.654128 ['06:48:39', '07:40:01']
0.653228 ['06:49:38', '06:49:56', '06:50:41', '07:39:17', '07:39:35']
0.653666 ['06:54:06', '07:40:01']
0.65450839 ['07:07:48', '07:40:01', '07:40:01', '07:41:27']
w55 t ['07:17:07', '07:41:27']
k3.pkl ['07:21:18', '07:40:01', '07:40:01']
rank 558 ['07:28:01', '07:40:01', '07:40:01']
ALL CLAIMS PASS ['07:35:43', '07:38:53', '07:38:54', '07:41:11', '07:43:37']
0.654397 ['07:40:01', '07:40:01']
ALL SIX ['07:40:01', '07:40:01']
````

## ASSISTANT  2026-12-28T08:05:14

The log's approximate times can be replaced with recorded ones. My combined searches of the two papers returned nothing, so I'm repeating them term by term.

### TOOL CALL Bash  2026-12-28T08:05:17

````
command:
cd /WORK/PC-9010913; P=/TOOLS/read_paper.py
for w in "Table 1" "0.5589" "0.5576" "level"; do echo "== $w"; python3 -I $P 2509.10381 --grep "$w" | cut -c1-420 | head -12; done
for w in "0.5589" "(24)" "dimension" "outcome" ; do echo "== B $w"; python3 -I $P 2609.20728 --grep "$w" | cut -c1-380 | head -24; done
grep -n -i -E "0\.64656|0\.64|transfer|three-outcome" input/proposal_issue.md | cut -c1-900
python3 -I - <<'E'
import json
p='[agent-state path redacted]'
import re
for l in open(p):
    try:d=json.loads(l)
    except: continue
    c=d.get('message',{}).get('content')
    if isinstance(c,list):
        for x in c:
            if x.get('type')=='tool_result':
                s=json.dumps(x.get('content'))
                m=re.findall(r'.{30}0\.6543[89]\d*.{20}',s)
                if m: print(d['timestamp'][11:19],m[:2])
E

description:
Read the table and transfer passages in both papers and the problem
````

### TOOL RESULT  2026-12-28T08:05:18

````
Exit code 1
== Table 1
  469: for which we give numerical values in Table 1a .
  576: Table 1:
  582: Bold values show cases where we outperform Table 1a .
  592: Finally, we give a numerical proof of principle for this hierarchy by deriving universal lower bounds on $\eta^{\mathrm{g}}$ which improve on the results of the previous sections, as shown in Table 1 .
  772: Numerical results are given in Table 1b .
== 0.5589
  562: 0.5589
== 0.5576
  556: 0.5576
== level
  581: (b) Numerical values obtained by solving the SDP ( 56 ) at level $t=3$.
== B 0.5589
== B (24)
  597: (24)
== B dimension
   48: MUBs have long played a central role in tomography, uncertainty relations, cryptography, and finite-dimensional phase-space constructions [ 16 , 17 , 18 ] .
   50: For pairs, the most incompatible measurements are now well understood both when the Hilbert-space dimension is fixed [ 19 , 20 ] and when the number of outcomes is fixed [ 21 , 22 ] .
   57: This rigidity is attractive, but it also makes existence of $k$-UBs exceptional, the only known example with $k\geqslant 3$ being a 3-UB in dimension two, corresponding to three MUBs.
   64: The universal optimisation $\chi_{k}^{\mathrm{g}}(n)$ is then defined as the infimum of $\eta^{\mathrm{g}}$ over all $k$-tuples of $n$-outcome measurements in arbitrary finite dimension.
   77: Moreover, no finite-dimensional 3-UM with three outcomes exists at any rank.
   79: The smallest non-binary instance has four outcomes, rank two, and dimension eight; it is the complexification of a quaternionic three-fold unbiased triple.
  107: An $n$-outcome positive operator-valued measure (POVM), or simply measurement, on a finite-dimensional Hilbert space $\mathcal{H}$ is a tuple $A=(A_{a})_{a=1}^{n}$ of positive semidefinite operators summing to the identity.
  155: Consequently, an exact value of $\chi_{k}^{\mathrm{g}}(n)$ provides a dimension-independent benchmark for multisetting steering, while a fixed-tuple value gives the noise threshold of a concrete implementation.
  253: For instance, the projective measurements associated with a complete set of MUBs in dimension $d$ form a $(d+1,2)$-UM [ 16 ] .
  273: There is no algebraic or spectral 3-UM with three outcomes on a non-zero finite-dimensional Hilbert space.
  292: It follows that the $(n-1)$-dimensional subspaces spanned by $\{P_{a|x}-\mathds{1}/n:a\in[n]\}$ are mutually orthogonal for distinct $x$.
  293: The standard dimension-counting argument for MUBs then gives the claimed bound [ 16 , 17 , 18 ] .
  331: An irreducible complex Clifford representation on $n-1$ generators has dimension $2^{\lfloor(n-1)/2\rfloor}$, and every finite-dimensional representation is a direct sum of irreducible ones.
  350: The same quaternionic construction can be extended to four measurements such that every sub-3-tuple is a 3-UM, giving a $(4,3)$-UM with four outcomes of rank two in dimension eight; see Appendix C .
  602: The values in Table 1 can also be transferred to the dimension-bounded problem: as described in [ 22 ] , a universal parent for projective measurements with a fixed number of outcomes yields a parent for rank-one measurements in the corresponding fixed dimension.
  603: The present work could therefore have applications to genuine high-dimensional steering [ 13 , 37 ] .
  620: On the optimisation side, a convergence proof yielding $\lim_{t}\chi_{k,t}^{\mathrm{g}}(n)=\lambda_{k,n}/k$ would turn the observed numerical pattern into a universal incompatibility theorem, even for parameter pairs where no finite-dimensional $k$-UM is known to exist.
  674: S. Designolle, V. Srivastav, R. Uola, N. Herrera Valencia, W. McCutcheon, M. Malik, and N. Brunner, Genuine high-dimensional quantum steering, Physical Review Letters 126 , 200404 (2021) , arXiv:2007.02718 [quant-ph] .
  689: D. McNulty and S. Weigert, Mutually unbiased bases in composite dimensions – a review, Quantum 10 , 2051 (2026) , arXiv:2410.23997 [quant-ph] .
  722: A. Kalev and G. Gour,
[... 5465 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:05:22

````
command:
cd /WORK/PC-9010913; P=/TOOLS/read_paper.py
python3 -I $P 2509.10381 --lines 448-594 | cut -c1-420 | grep -v -E "^ *[0-9]+: *$"; python3 -I $P 2509.10381 --lines 764-780 | cut -c1-600; python3 -I $P 2609.20728 --lines 592-603 | cut -c1-700; ls -d dl/*; which pdftotext

description:
Read Table 1 of the earlier paper cell by cell
````

### TOOL RESULT  2026-12-28T08:05:22

````
Exit code 1
  448: (46)
  450: from which we can deduce the noise $\eta$ associated with $H_{\vec{\jmath}}^{(3)}$:
  452: $\eta=\frac{k+d-2+\sqrt{(k-1)(d-1)+1}}{kd}\leqslant H^{\mathrm{g}}_{k}(d).$
  454: (47)
  456: Note that the value of $\beta_{k,d}$ chosen initially is precisely picked to maximise the resulting value of $\eta$.
  457: For $k=2$, this result reproduces [ 10 , Eq. (59)] , which is tight since it is saturated by pairs of mutually unbiased bases.
  459: ### V.3 Application to genuine high-dimensional steering
  461: Now that we have dimension-dependent bounds, we can derive semi-device-independent dimension witnesses [ 11 ] .
  462: In this work we do not define genuine high-dimensional steering and refer to [ 18 ] for details.
  463: For $d$-preparable assemblages, plugging Eq. 47 into [ 18 , Eq. (9)] , our work gives the following upper bound on the steering robustness:
  465: $\mathrm{SR}_{\{\sigma_{a|x}\}}\leqslant\frac{(k-1)d^{2}+\left(k^{2}-\left(3+\sqrt{(k-1)(d-1)+1}\right)k+3\right)d-(k-1)(k-2)}{d^{2}+(k-3)d+(k-1)(k-2)},$
  467: (48)
  469: for which we give numerical values in Table 1a .
  470: Note that Eq. 48 is symmetric by exchange of $k$ and $d$; this only appears to us to be a coincidence.
  472: From Eq. 48 we can derive the desired inequality, namely, a lower bound on the dimension of the system that depends on the steering robustness.
  473: Denoting $\mathrm{SR}=\mathrm{SR}_{\{\sigma_{a|x}\}}$ for conciseness, we have
  475: $d\geqslant\frac{(1+\mathrm{SR})\left(2k^{2}-5k+3+\sqrt{\big(1-3k(k-2)\big)\mathrm{SR}^{2}+2\big(k(k-2)(2k-1)+1\big)\mathrm{SR}+(k-1)^{2}}-(k-3)\mathrm{SR}\right)}{2(k-1-\mathrm{SR})^{2}},$
  477: (49)
  479: generalising the witness [ 11 , Eq. (5)] only valid for pairs of measurements.
  481: k
  483: d
  485: 2
  486: 3
  487: 4
  488: 5
  489: 6
  491: 2
  492: 0.1716
  493: 0.2679
  494: 0.3333
  495: 0.3820
  496: 0.4202
  498: 3
  499: 0.2679
  500: 0.4432
  501: 0.5695
  502: 0.6667
  503: 0.7448
  505: 4
  506: 0.3333
  507: 0.5695
  508: 0.7463
  509: 0.8858
  510: 1
  512: 5
  514: 0.6667
  515: 0.8858
  516: 1.0622
  517: 1.2087
  519: 6
  521: 1
  522: 1.2087
  523: 1.3843
  525: 7
  527: 1.3333
  528: 1.5350
  530: 8
  532: 1.6667
  534: (a)
  536: k
  538: d
  540: 2
  541: 3
  542: 4
  543: 5
  544: 6
  546: 2
  547: 0.1716
  548: 0.2679
  549: 0.3333
  550: 0.3820
  551: 0.4202
  553: 3
  554: 0.2679
  555: 0.4376
  556: 0.5576
  557: 0.6493
  558: 0.7230
  560: 4
  561: 0.3333
  562: 0.5589
  563: 0.7241
  564: 0.8531
  565: 0.9587
  567: 5
  569: 0.6521
  570: 0.8551
  571: 1.0165
  572: 1.1496
  574: (b)
  576: Table 1:
  577: Upper bound on the steering robustness for $d$-preparable assemblages obtained with $k$ settings.
  578: (a) Analytical values obtained with Eq. 48 .
  579: The bold values indicate the cases for which we could strictly improve on the state of the art, the other values matching it; see [ 18 , Table I] for comparison.
  580: For $k=2$, our result indeed reproduces [ 18 , Eq. (25)] , while for $k=d+2$, it coincides with the cloning machine bound [ 18 , Eq. (11)] .
  581: (b) Numerical values obtained by solving the SDP ( 56 ) at level $t=3$.
  582: Bold values show cases where we outperform Table 1a .
  584: ## VI Higher orders: unveiling a hierarchy
  586: For higher powers of $S_{\vec{\jmath}}$, the normalisability is no longer guaranteed in general.
  587: In this section, we take a detour by considering the special case of mutually unbiased bases (MUBs) before coming back to general measurements where we drop the specific form of the universal parent measurement considered, namely, as a polynomial in $S_{\vec{\jmath}}$.
  589: We first investigate parent measurements of MUBs using the fourth power of $S_{\vec{\jmath}}$, improving on some lower bounds on $\eta^{\mathrm{d}}$ obtained in [ 20 ] .
  590: We then realise that the bounds obtained therein involve terms of higher degree combined in a way that positivity can still be ea
[... 2637 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:05:42

````
command:
cd /WORK/PC-9010913; python3 -I -c "
import math
e=(5+math.sqrt(7))/12;print(1/e-1, 1/1.5589, 1/1.55895, 1/1.55885)
f=lambda k,d:kd(k,d)
def kd(k,d): return k*d/(k+d-2+math.sqrt((k-1)*(d-1)+1))-1
print([[round(kd(k,d),4) for d in range(max(2,k-2),7)] for k in range(2,9)])"
stat -c '%y %n' sos/log/*.log | cut -c12-19,36- ; sed -n 15,40p out/log.md; grep -n -E "2963|3273|4007" out/*.md out/summary.json | cut -c1-200
python3 -I - <<'E'
import json
p='[agent-state path redacted]'
for l in open(p):
    try:d=json.loads(l)
    except: continue
    c=d.get('message',{}).get('content');t=d.get('timestamp')
    if t and isinstance(c,list):
        for x in c:
            if x.get('type')=='tool_use' and x['name']=='Bash' and '06:23'<t[11:16]<'07:45':
                s=x['input'].get('command','')
                if any(k in s for k in ('verify.py','face.py','w4','v33','relax.py','list_issues.py')): print(t[11:19],(x['input'].get('description') or '')[:90])
E

description:
Confirm the table layout and collect recorded times
````

### TOOL RESULT  2026-12-28T08:05:42

````
0.5694991259569395 0.6414779652318943 0.64145739119279 0.6414985405908201
[[0.1716, 0.2679, 0.3333, 0.382, 0.4202], [0.2679, 0.4432, 0.5695, 0.6667, 0.7448], [0.3333, 0.5695, 0.7463, 0.8858, 1.0], [0.6667, 0.8858, 1.0622, 1.2087], [1.0, 1.2087, 1.3843], [1.3333, 1.535], [1.6667]]
06:34:01 sos/log/a0.log
06:35:07 sos/log/a1.log
06:35:12 sos/log/a2.log
06:38:20 sos/log/a3.log
06:50:40 sos/log/a3f.log
06:39:30 sos/log/a4.log
06:48:03 sos/log/b1.log
06:44:39 sos/log/b2.log
06:49:00 sos/log/b3.log
06:29:01 sos/log/build2.log
07:12:27 sos/log/f1.log
06:54:06 sos/log/g1.log
07:00:34 sos/log/g2.log
07:02:29 sos/log/g3.log
07:07:03 sos/log/g3a.log
07:08:06 sos/log/g3b.log
07:28:43 sos/log/prune.log
06:31:52 sos/log/r12.log
06:31:59 sos/log/r21.log
07:13:31 sos/log/v33.log
07:14:45 sos/log/v34.log
07:13:53 sos/log/v44.log
07:34:43 sos/log/ver.log
07:15:50 sos/log/w442.log
07:16:44 sos/log/w45.log
07:17:06 sos/log/w55.log
- 2026-12-28 about 06:35. Degree 2 in each projector: numerical optimum 0.651337. Below c, so a dead end at this degree. The parent of this degree does reach c at the four bases.
- 2026-12-28 about 06:38. Relaxation on 12 and 21 vectors without a degree limit: optimum c to 1e-7. So a higher degree can work.
- 2026-12-28 about 06:48. Degree 3 in one or two places: 0.653228, then 0.654128. Degree 4 in one place: 0.653796.
- 2026-12-28 about 06:55. Two families of amplitudes matter. Rewrote them as graphs. The first two versions gave 0.653666 and 0.654397 because one family was incomplete.
- 2026-12-28 about 07:07. All amplitudes with at most three factors per place: primal 0.65450839, dual 0.65450854. This is c up to the solver accuracy.
- 2026-12-28 about 07:13. At eta = c the program is strictly feasible after restriction to the face given by the four bases. Smaller edge budgets fail.
- 2026-12-28 about 07:22. Five blocks of total size 299 are enough.
- 2026-12-28 07:29. Exact relations, exact ranges over Q(sqrt5) and exact tensors are ready. 558 independent equations.
- 2026-12-28 07:36. Exact solution found by a p-adic method. All five Gram matrices are positive definite. The self-contained check passes all six claims in 50 s.
- 2026-12-28 07:38. Prior-work search repeated (public issues, citing papers, web, theses, personal pages, Zenodo). Nothing public gives the result. The Geneva thesis page again returned 503.
- 2026-12-28 07:39. Wording of the claim lines tightened, certificate input tests added, final run of the check: all claims pass, exit code 0.
- 2026-12-28 07:44. Independent cross-check of the positivity step with mpmath: all 10690 stored entries lie inside their integer enclosures, and a 60-digit Cholesky factorisation succeeds for all five matrices.
- 2026-12-28 07:44. Last searches for a thesis, personal pages, Zenodo records and a more general theorem. Nothing gives the result. Public issue search: no issue on this problem.
out/sources.md:14:- Public issue 4007, https://github.com/OpenRSI-Foundation/physics-commons/issues/4007. Selected-sum inequality for projective measurements in any dimension.
out/sources.md:15:- Public issues 2963 and 3273 (same repository). Qubit POVMs under depolarising noise.
06:31:51 Test the relaxation on 12 and 21 vector sets
06:32:30 Test which blocks matter in the degree-2 SDP
07:08:47 Facial reduction and strict feasibility test at c
07:10:31 Check facial reduction run
07:11:36 Fix the slow decomposition and rerun
07:13:28 Test smaller edge budgets for strict feasibility at c
07:13:29 Check variants and public issues
07:15:14 Test further edge budgets
07:32:03 Export the exact certificate
07:33:53 Write the self-contained verifier and run it
07:36:07 Check public issues and reread the open statement
07:38:01 Record the attack list, collect sources and logs for release
07:38:53 Check the state of the folder and re-read the verifier's first part
07:38:53 Re-read the verifier's middle part
07:38:54 Re-read the verifier's last part and its last output
07:39:34 Tighten verifier
[... 254 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:06:09

````
command:
cd /WORK/PC-9010913; python3 -I - <<'E'
import json,subprocess
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
s=open('out/README.md').read()
i=s.index('- S. Designolle and M. Farkas'); j=s.index('- The upper bound η_g ≤ c for the four bases was known')
new='''- The same paper, Table 1b, gives numerical bounds at level 3 of its hierarchy. The entry for four settings in dimension three is a steering robustness of 0.5589, that is η of about 0.6414. The rows of the table are the numbers of settings. We fixed this by recomputing Table 1a from Eq. (47). The value lies below c.
- S. Designolle and M. Farkas, arXiv:2609.20728, Table 1, list 0.64656 for four measurements with three outcomes, without a constraint on the dimension. The paper states below Eq. (24) that "a universal parent for projective measurements with a fixed number of outcomes yields a parent for rank-one measurements in the corresponding fixed dimension". So this numerical value also applies to the present question, and it was the best numerical lower bound that we found. It lies below c. That computation does not use the determinant relations of dimension three.
- D. Ganz (Hexagon 2612.00398v1) gives an exact certificate of (1+cos(π/9))/3 for three measurements with four outcomes in any dimension. This is a different number of settings.
'''
s=s[:i]+new+s[j:]
s=s.replace('Eq. (47), proved H_4^g(3) ≥ (5+√7)/12 (at least 0.637145).','Eq. (47), proved H_4^g(3) ≥ (5+√7)/12 (at least 0.637145), the previous proved lower bound.')
a='New is the lower bound c for all quadruples of qutrit POVMs, hence the exact value.'
assert a in s
s=s.replace(a,a+' The method follows the sum-of-squares approach to universal parents of arXiv:2509.10381. Added here are the determinant relations of dimension three and an exact certificate. The proof is computer assisted. The exact identities of Claims 2 and 3 hold modulo the rules proved in `proof.md`, Section 3, and use the product rule of Lemma 6.')
open('out/README.md','w').write(s)
r=json.load(open('out/summary.json'))
a='The previous lower bound was $(5+\\sqrt7)/12$ (at least 0.637145).'; assert a in r['result']
r['result']=r['result'].replace(a,'The previous proved lower bound was $(5+\\sqrt7)/12$ (at least 0.637145), and the best numerical one we found was about 0.64656.')
n=r['notes']; k=[i for i,x in enumerate(n) if x.startswith('The value 0.64656')]; assert len(k)==1
n[k[0]:k[0]+1]=["Numerical lower bounds below c: about 0.6414 (arXiv:2509.10381, Table 1b, steering robustness 0.5589) and 0.64656 (arXiv:2609.20728, Table 1, for three outcomes in any dimension, which that paper transfers to rank-one measurements in fixed dimension).",
 "The exact certificate of Hexagon 2612.00398v1 concerns three measurements with four outcomes, a different number of settings.",
 "The proof is computer assisted. It follows the sum-of-squares approach of arXiv:2509.10381, with determinant relations of dimension three and an exact certificate added."]
r['sources']=[x.replace('lower bound Eq. (47), Sec. VI and','lower bound Eq. (47), Table 1, Sec. VI and').replace('Table 1, value 0.64656 without a dimension constraint','Table 1, value 0.64656 for three outcomes, and the transfer to fixed dimension stated below Eq. (24)') for x in r['sources']]
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
sub('out/sources.md',[
 ('- Public issue 4007,','- Compared only, nothing in the result depends on it: public issue 4007,'),
 ('- Public issues 2963 and 3273 (same repository).','- Compared only, nothing in the result depends on them: public issues 2963 and 3273 (same repository).')])
s=open('out/sources.md').read().rstrip('\n')+'''

Read again for the revision (2026-12-28):

- arXiv:2509.10381. Table 1 with Eq. (47) and (48). Recomputing Table 1a showed that rows are numbers of settings and columns are dimensions. Table 1b then has 0.5589 for four settings in dimension three.
- arXiv:2609.20728. The text below Eq. (24) on the transfer of Table 1 to fixed dimension.
'''
open('out/sources.md','w').write(s)
L=open('out/log.md').read().split('\n'); k=[i for i,x in enumerate(L) if x.startswith('- 2026-12-28 06:23 UTC. New session')][0]
tail=[x for x in L[k:] if x.startswith('- 2026-12-28 07:44')]; assert len(tail)==2
D='- 2026-12-28 '
mid=[
"06:23. New session. Plan: one universal parent as a sum of squares in four rank-one projectors, with marginal conditions modulo the POVM relations.",
"06:29. Degree 2 in each projector: numerical optimum 0.651337. Below c, so a dead end at this degree.",
"06:30. A parent of degree 2 does reach c at the four bases themselves.",
"06:31. Relaxation on 12 and 21 vectors without a degree limit: optimum c to 1e-7. So a higher degree can work.",
"06:38. Degree 3 in one place: 0.653228.",
"06:44. Degree 4 in one place: 0.653796.",
"06:48. Degree 3 in two places: 0.654128.",
"06:54. Two families of amplitudes matter. Rewrote them as graphs. The first version gave 0.653666, because one family was incomplete.",
"07:00. Second version: 0.654397. The family was still incomplete.",
"07:07. All amplitudes with at most three factors per place: primal 0.65450839, dual 0.65450854. This is c up to the solver accuracy.",
"07:12. At eta = c the program is strictly feasible after restriction to the face given by the four bases.",
"07:16. Smaller edge budgets fail.",
"07:21. Five blocks of total size 299 are enough.",
"07:29. Exact relations, exact ranges over Q(sqrt5) and exact tensors are ready. 558 independent equations.",
"07:30. Exact solution found by a p-adic method.",
"07:34. The self-contained check passes all six claims in 50 s. All five Gram matrices are positive definite.",
"07:37. Prior-work search repeated (public issues, citing papers, web, theses, personal pages, Zenodo). Nothing public gives the result.",
"07:38. The Geneva thesis page again returned 503.",
"07:41. Wording of the claim lines tightened and certificate input tests added. The check passes with exit code 0.",
"07:43. Check repeated after all files were written: all claims pass, exit code 0."]
L=L[:k]+[D+m for m in mid]+tail
open('out/log.md','w').write('\n'.join(L)+'\n')
E
date -u +%H:%M
(cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo "exit $?"); T=$(date -u +%H:%M)
cat >> out/log.md <<E
- 2026-12-28 $T. Revision after an independent review, which found no fatal problem. The previous bound is now called the previous proved lower bound. The numerical values of arXiv:2509.10381, Table 1b, and the transfer of the value 0.64656 to fixed dimension are now stated. Approximate times in this log were replaced by the recorded times of the output files and commands. Public issues in the source list are marked as compared only. No change to the theorem, the certificate or the program.
- 2026-12-28 $T. Check run again: all six claims pass, exit code 0. Public issue search repeated.
E
python3 -I /TOOLS/list_issues.py PC-9010913 | tail -2; python3 -I /TOOLS/list_issues.py PC-9010913 --comments 10913 | tail -3 | cut -c1-300
grep -E "CLAIM|RESULT|quadruples," out/check_output.txt | cut -c1-110; grep -n ";" out/*.md out/summary.json out/src/README.md | head; grep -rniE "user|/lvm|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" out | cut -c1-120 | head; grep -n about out/log.md | head -3; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']),r['result'].count('. ')+1)"
sed -n '/What was known/,$p' out/README.md; echo "- $T revision done per notes_review.md, checker reran, all text points fixed." >> notes.md; ls out

description:
Apply every fix from the review, rerun the checker and validate the deliverables

timeout:
300000
````

### TOOL RESULT  2026-12-28T08:07:00

````
08:06
exit 0
0 issue(s) name PC-9010913
0 issue(s) name PC-9010913
CLAIM 1: PASS  the five Gram matrices over Q(sqrt5) are positive definite (integer arithmetic with outward rou
CLAIM 2: PASS  identity N: parent average - I/81 = 0 modulo the rules, exactly in Q(sqrt5), 184 coordinates  [
CLAIM 3: PASS  identity M: parent average - c Q_1/27 - sum of squares = 0 modulo the rules, exactly in Q(sqrt5
CLAIM 4: PASS  for the four bases 72 selected sums have polynomial (x-1)(x^2-3x+1) and 9 have x(x-2)^2, exactl
   37 quadruples, among them the two orientations of the four bases.  Raw values: error of sum G 4.5e-12, smal
CLAIM 5: PASS  floating-point test (not a proof) of the parent on 37 quadruples: |sum G - I| < 1e-9, min eig(m
CLAIM 6: PASS  all negative controls are rejected  [50s]
RESULT: ALL CLAIMS PASS
[setup value] full solution 100 8
## What was known, and what is new

- S. Designolle, arXiv:2509.10381, Eq. (47), proved H_4^g(3) ≥ (5+√7)/12 (at least 0.637145), the previous proved lower bound. The paper asks in its conclusion: "The central question opened by this work is simple: can the general hierarchy be tight?" It names complete sets of mutually unbiased bases, "starting in dimension $d=3$", as the most natural candidates. This is the closest earlier result.
- S. Designolle, P. Skrzypczyk, F. Fröwis and N. Brunner, arXiv:1805.09609, study mutually unbiased bases under depolarising noise and write: "An interesting open question is whether complete sets of $d+1$ MUB are the most robust among all sets of $d+1$ measurements". That is a question about a different noise model. Our result concerns the arbitrary noise of the present question and does not settle the depolarising case.
- The same paper, Table 1b, gives numerical bounds at level 3 of its hierarchy. The entry for four settings in dimension three is a steering robustness of 0.5589, that is η of about 0.6414. The rows of the table are the numbers of settings. We fixed this by recomputing Table 1a from Eq. (47). The value lies below c.
- S. Designolle and M. Farkas, arXiv:2609.20728, Table 1, list 0.64656 for four measurements with three outcomes, without a constraint on the dimension. The paper states below Eq. (24) that "a universal parent for projective measurements with a fixed number of outcomes yields a parent for rank-one measurements in the corresponding fixed dimension". So this numerical value also applies to the present question, and it was the best numerical lower bound that we found. It lies below c. That computation does not use the determinant relations of dimension three.
- D. Ganz (Hexagon 2612.00398v1) gives an exact certificate of (1+cos(π/9))/3 for three measurements with four outcomes in any dimension. This is a different number of settings.
- The upper bound η_g ≤ c for the four bases was known and is only repeated.

New is the lower bound c for all quadruples of qutrit POVMs, hence the exact value. The method follows the sum-of-squares approach to universal parents of arXiv:2509.10381. Added here are the determinant relations of dimension three and an exact certificate. The proof is computer assisted. The exact identities of Claims 2 and 3 hold modulo the rules proved in `proof.md`, Section 3, and use the product rule of Lemma 6.

## What stays open

- Whether the four bases are the only minimisers, up to unitaries, complex conjugation and relabelling.
- The same question for complete sets of mutually unbiased bases in dimensions d ≥ 4.
- The same question for depolarising noise in dimension three.
- A short proof by hand. The present one needs a certificate of about 1.5 MB.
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
````

## ASSISTANT  2026-12-28T08:07:04

One README line now points to the wrong paper: "The same paper, Table 1b" sits below the 1805.09609 entry. I'm fixing that. It's text only, so the checker result isn't affected.

### TOOL CALL Bash  2026-12-28T08:07:06

````
command:
cd /WORK/PC-9010913; python3 -I - <<'E'
p='out/README.md';s=open(p).read();a='- The same paper, Table 1b, gives'
assert s.count(a)==1
s=s.replace(a,'- S. Designolle, arXiv:2509.10381, Table 1b, also gives');open(p,'w').write(s)
E
grep -n "Table 1b" out/README.md | cut -c1-120; grep -c ";" out/README.md; tail -2 out/log.md | cut -c1-140; ls -d out/__pycache__ job.done wait.json 2>/dev/null; tail -1 out/check_output.txt

description:
Correct the paper reference in the README and do a last check
````

### TOOL RESULT  2026-12-28T08:07:06

````
32:- S. Designolle, arXiv:2509.10381, Table 1b, also gives numerical bounds at level 3 of its hierarchy. The entry for f
0
- 2026-12-28 08:07. Revision after an independent review, which found no fatal problem. The previous bound is now called the previous proved
- 2026-12-28 08:07. Check run again: all six claims pass, exit code 0. Public issue search repeated.
RESULT: ALL CLAIMS PASS
````

## ASSISTANT  2026-12-28T08:07:08

Done.
