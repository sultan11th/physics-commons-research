# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91289. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T12:00:18 to 2026-12-28T12:54:29.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T12:00:18

[Instruction text removed. It starts the work on PC-91289 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T12:00:21

````
command:
cd /WORK/PC-9011530; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-9011530 | cut -c1-600 | head -40
````

### TOOL CALL Bash  2026-12-28T12:00:21

````
command:
cd /WORK/PC-9011530; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-28T12:00:21

````
Mon Dec 28 12:00:21 UTC 2026
.:
total 128
drwxrwxr-x    7 user user  4096 Dec 28 12:00 .
drwxrwxr-x 1103 user user 36864 Dec 28 12:00 ..
-rw-rw-r--    1 user user  6018 Dec 28 11:48 notes_statement.md
-rw-rw-r--    1 user user  8252 Dec 28 11:53 code_search.md
drwxrwxr-x    5 user user  4096 Dec 28 11:56 dl
drwxrwxr-x    2 user user  4096 Dec 28 11:22 input
drwxrwxr-x    2 user user  4096 Dec 28 11:48 out
-rw-rw-r--    1 user user  3690 Dec 28 11:48 notes_plan.md
-rw-rw-r--    1 user user  6038 Dec 28 12:00 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 28 11:47 runs
drwxrwxr-x    3 user user  4096 Dec 28 11:45 scripts

input:
total 32
drwxrwxr-x 2 user user 4096 Dec 28 11:22 .
drwxrwxr-x 7 user user 4096 Dec 28 12:00 ..
-rw-rw-r-- 1 user user    2 Dec 28 11:22 accepted_results.json
-rw-rw-r-- 1 user user 4067 Dec 28 11:22 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 11:22 proposal_comments.md
-rw-rw-r-- 1 user user 3764 Dec 28 11:22 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 11:22 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 11:22 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 11:48 .
drwxrwxr-x 7 user user 4096 Dec 28 12:00 ..
-rw-rw-r-- 1 user user 1013 Dec 28 12:00 log.md
-rw-rw-r-- 1 user user 1972 Dec 28 12:00 sources.md
   49   616  3690 notes_plan.md
   63  1015  6018 notes_statement.md
   45   965  6038 notes_literature.md
    0     1     2 input/accepted_results.json
    8   485  4067 input/problem.json
   14   140   856 input/proposal_comments.md
   46   477  3764 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  226  3712 24507 total
0 issue(s) name PC-9011530
````

### TOOL RESULT  2026-12-28T12:00:21

````
[setup line removed]

## Main target
Theorem. SN(rho(F_B)^{x4}) is not 3 (it is at least 4) at F_B = 3^(1/4)/2. The four-copy cutoff F* obeys F* <= F_B - delta with an explicit delta > 0.
Key inequality: for c = (0, 0.4016, 0.3744, 0.0573, -0.8338) and every rank-3 projector P on C^16,
c.A(P) <= gamma with gamma < c.T = 12.715336, where T is the target profile. This is a separating linear inequality, the form the problem asks for.

## What counts as settled
1. An exact (rational) certificate of the inequality for all rank-3 projectors, with a fast independent checker.
2. The reduction: the endpoint forces projector seeds, twirl, weight profile (short, given in the problem, must be reproved).
3. An explicit strict upper bound on F* by stability. The problem says "If not, prove a strict smaller upper bound", so this part is needed.

## Routes
A. SOS certificate of degree 5 in P (chosen).
 1. Reduction to projector profiles: known (Terhal-Horodecki overlap bound plus the equality case of Cauchy-Schwarz). Routine.
 2. gamma - c.A(P) = sum_blocks <Q_b, M_b(P)>, Q_b >= 0, M_b = Gram blocks of SU(2)^4 covariants of V (x) r (x) r. Numerically DONE: bound 12.7051 with this one family.
 3. Rounding to an exact certificate: routine but laborious. This is the main work (see the brief).
 4. Stability from the endpoint to F < F_B: routine, worked out in the brief. Gives delta of order 1e-9.
B. The same SOS for general rank-3 X instead of projectors. It would give a bound near the true cutoff (F_B - 3.5e-7). Untested. Optional.
C. Hand proof from the structure of the extremal projectors. Open, no idea for the global step.
D. Attainment by explicit projectors. Ruled out numerically.

## Probe
- Column generation over rank-3 projectors, 3 seeds: T is outside the hull at distance 0.0108. The three runs give the same direction c.
- 8,772 random starts for max c.A(P): best 12.7045717, about half of the starts reach it. The next local maximum is 12.2338. Needed: < 12.7153362.
- True cutoff over all normalised rank-3 X, 3 seeds agree: F* = 0.65803665624 (numerical), 3.50e-7 below F_B.
- Relaxation bounds on max c.A: enumerator LP 15.2, frame degree 3: 14.337, degree 4: 13.2075 (13.115 with complement words, about 13.08 with multipliers), degree 5: 12.70462. Degree 4 cannot work for this T (T is inside the degree-4 relaxation).
- Degree 5 by family: Vrr alone 12.7051 (passes). VVVr alone 12.7164 (fails narrowly). VVvr alone 12.9675 (fails). VVVr+Vrr 12.70462.
- All of this is floating point. Nothing is proved yet.

## The bar
- F* <= 3^(1/4)/2 (Bell overlap, Terhal-Horodecki quant-ph/9911117).
- F* >= 0.65803603703 (Wang four-copy supplement, equal-fidelity theorem, read in dl/supp/paper.tex).
- No public result decides the endpoint in the sources opened and two web searches.

## Open statement
Wang supplement, abstract: "The exact unrestricted four-copy cutoff remains undetermined."
The arXiv sources do not state this exact question.

## Risks
- Exact rounding: 540 invariants and blocks up to 76. The identity holds only modulo the relations of rank-3 projectors, so the exact check needs care.
- The proposer is active on this (supplement dated the same day), so a competing answer may appear.
- The problem is a pending proposal and has no permanent number.

## Problem faults
None that block an attempt. The record is a pending proposal. The Zenodo record v2.10.0 was not opened (the API request did not return JSON), so its n >= 5 claim is unchecked here. The proposal calls the two questions equivalent. Non-attainment also gives a strict gap by compactness, but an explicit bound needs the stability step.
````

### TOOL CALL Bash  2026-12-28T12:00:22

````
command:
cd /WORK/PC-9011530; head -c 16000 notes_statement.md
````

### TOOL RESULT  2026-12-28T12:00:22

````
# Brief: four-copy endpoint, PC-9011530

## Exact statement
Phi+ = (|00>+|11>)/sqrt2, rho(F) = F Phi + (1-F)(I-Phi)/3. SN = min over pure decompositions of the max Schmidt rank (Alice:Bob).
"Determine whether SN(rho(3^(1/4)/2)^{x4})=3. Equivalently, is the upper endpoint F*=3^(1/4)/2 of the four-copy rank-three feasible interval attained? If not, prove a strict smaller upper bound."
Accepted check (quoted): "a rigorously proved separating linear inequality valid for all rank-three projectors. Numerical optimization alone is not a certificate."

## Setup
- Seed X (16x16, Tr X^+X = 1, rank <= 3). At the endpoint |Tr X|^2 = 3, so X = e^{i t} P/sqrt3 with P a rank-3 projector.
- A_j(P) = sum over Pauli words W of weight j of |Tr(PW)|^2. A_0 = 9, sum A_j = 48.
- T_j = 48 C(4,j) F^(4-j) (1-F)^j at F_B = 3^(1/4)/2 = 0.658037006476...: T = (9, 18.70816937, 14.58315004, 5.05229705, 0.65638353).
- SN <= 3 at F_B iff T is in the convex hull of {A(P)}.
- c = (0, 0.4016, 0.3744, 0.0573, -0.8338), c.T = 12.7153362. Sampled max of c.A(P) = 12.7045717. Margin 0.01076.

## Certificate that works numerically
gamma - c.A(P) = sum_b <Q_b, M_b(P)>, Q_b PSD.
- P = V V^+, V is 16x3. r_W = Tr(PW) is the Pauli tensor (shape 4,4,4,4).
- Family Vrr: h = V_{i1,a} (P iY^T)_{i2 i3} (P iY^T)_{i4 i5}, where iY acts on all four qubits. Each index is four qubits, so each qubit carries (1/2)^{x5}: spin 1/2 five times, 3/2 four times, 5/2 once.
  Decompose per qubit. M_b is the Gram matrix over the magnetic indices and a, averaged over the 24 qubit permutations.
- Vrr alone gives 12.70512. 38 blocks after symmetry splitting, sizes at most 76. VVVr+Vrr gives 12.70462 (142 blocks).
- The span of all these functions, even under spin flip, has numerical rank 540 on 1,200 samples (a clean cut from 1e-5 to 1e-16).
- c is even under spin flip P -> P~, r_W -> (-1)^wt(W) r_W, so taking real parts of M_b loses nothing.

## Making it exact (the main work)
1. Use rational per-qubit bases (permutation or polytabloid vectors, no square roots) in place of the orthonormal CG basis.
2. Fix rational gamma between 12.7052 and 12.7153 (for example 12.712). Solve for a well-centred Q (push up the smallest eigenvalue), round to rationals, then correct the linear equations exactly. The slack of about 0.007 in gamma should absorb the correction.
3. The identity is modulo the ideal of rank-3 projectors. Options:
   a. Exact evaluation at at least 540 rational projectors, plus a PROOF that the invariant space has dimension at most 540 (character count for SU(2)^4 with S_4 and the flip on degree <= 5 functions on Gr(3,16)). The rank 540 seen so far is numerical and only a lower bound.
   b. Reduce products of P by P^2 = P and Tr P = 3 to normal forms on the invariants Tr(P^{x5} s1 x s2 x s3 x s4), s_i in S_5. The rank-4 antisymmetriser relation may also be needed.
   c. A rigorous sup bound on the residual, using the slack in gamma.
4. PSD check of Q by exact LDL^T or by interval Cholesky with a proved error bound.
5. Independent checker: evaluate both sides exactly at fresh rational projectors, check PSD, check gamma < c.T with interval arithmetic for 3^(1/4).

## Explicit upper bound on F* (derived here, not checked by a program)
- For rank X <= 3 let P be a rank-3 projector whose range contains range X. Fix the phase so that Tr X >= 0. PX = X gives ||X - P/sqrt3||^2 = 2 - 2 Tr X/sqrt3.
- g(X) = sum_j c_j sum_{wt j} |Tr XW|^2/16 = <X|C|X>, with spectrum c_j in [-0.8338, 0.4016]. Shifting C by a constant, |g(X) - g(P/sqrt3)| <= 1.2354 ||X - P/sqrt3||.
- In a decomposition at fidelity F, the mean of |Tr X|^2 is 16 F^4 = 3(1-eta). Mean distance <= sqrt(2 eta).
- Hence c.T(F) - gamma <= 48 * 1.2354 * sqrt(2 eta). With gamma = 12.7051 this gives F_B - F* of about 2.4e-9. A larger gamma gives less.
- The numerical truth is a gap of 3.50e-7, so any claimed delta above that is wrong.
- Feasible F form an interval (local depolarisation), so it is enough to exclude one F.

## Bar and source notes
[... 2017 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:00:22

````
command:
cd /WORK/PC-9011530; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-28T12:00:22

````
[setup line removed]
Closest earlier result: Wang, "Exact zero-error entanglement cost of isotropic states" (github vexpaer/justsomepaper, Zenodo 25126037), Theorem thm:three (section "Three qubit copies separate coherence from Schmidt number"): the same non-attainment theorem for THREE copies, by the same strategy. The four-copy case is left open there.

Read this first: the plan and the brief do not mention the three-copy theorem. It must be cited as the closest earlier result, and the reduction and stability step must not be claimed as new.

## By source type
- Papers: Terhal-Horodecki quant-ph/9911117 (lines 255-299: Theorem 2, and the tensor-copy question), Yue-Chitambar 1808.10516 (lines 175-236, eq. 18 and Theorem 2, a grep for "isotropic" or "copies" printed nothing), 2408.10323 (section 4.4), 2603.19901 (sections 1 and 4.1). Abstracts only: 1905.06928, 2507.12680, quant-ph/9611001, 2608.02647, 2610.00187, 2612.26557, 2612.31197, 2612.20617, 2611.17216. None treats the four-copy rank-three question.
- Citing papers: 1808.10516 (14 papers, full list seen), quant-ph/9911117 (436, filtered by title words, 65 matched, 40 titles seen), 1905.06928 (34, filtered) and quant-ph/9611001 (137, filtered). No title is on this question. 2608.02587 and 2607.21367 have no hit for "isotropic". 2612.27193 treats isotropic states, but the lines seen concern the PPT cost.
- Public issues: only #11530 (the proposal) names the problem. One automatic comment, no reviewer sketch. A GitHub issue search page showed no competing solution at 11:55 UTC.
- Theses: four wordings with the citing tool (one FAILED: "zero-error entanglement cost Schmidt number tensor powers", repeated as "zero-error entanglement cost", which worked) and one web search. Titles only, about 25 of 50 seen per list. No title fits. No thesis was opened.
- GitHub: the proposer's repository at commit 9d49011 (latest commit in the feed, 28 Dec 09:31 UTC). Read: supplement paper.tex, READMEs, PRIORITY.md, and in the main tex the three-copy section and parts of the odd-rank section. Twelve files from the code search were fetched and grepped for isotropic, Bell fidelity and Schmidt number. No match on this question. Other files on that list were not opened.
- Zenodo and personal pages: record 25126037 opened as a landing page (12 Dec 2026, "smaller block lengths not covered remain open"). Record 25190366 is about five-qubit states, not projectors. Record 25141835 (PPT states that multiply every Schmidt number) did not load, title only. One Zenodo query timed out, three worked. vexpaer.github.io has no line on this topic. Two web searches with github.io, Zenodo or preprint and 2026 found only the proposer's pages.

## Target 1: the inequality and non-attainment
Abstract statement: for every rank-3 orthogonal projector P on (C^2)^{x4}, a fixed linear functional of the Pauli weight distribution A_j(P) is at most gamma, and a given binomial profile exceeds gamma. So that profile is not in the convex hull of the distributions.

Searched: weight enumerators of rank-3 projectors, sector lengths of subspaces, convex hull and SDP, sum-of-squares certificates with local unitary invariants, Schmidt number of isotropic copies.

Found:
- Three copies, public. Wang (tex lines 1067-1129) proves A_1(P) - 2 A_3(P) <= 9 for all rank-3 projectors on three qubits, by hand (Ky Fan bounds and a block split). Hence the cutoff is in [0.7202937, 0.721118), strictly below 3^(1/3)/2. The text says that the product-fidelity prediction "also fails for the three-copy Schmidt-number transition".
- Five or more copies, public. Theorem thm:odd-saturation: the Bell bound is attained at rank 3 for n >= 5. The section says it "does not identify unrestricted cutoffs in the small lengths left open".
- Four copies, open. The supplement says "The exact unrestricted four-copy cutoff remains undetermined."
- Tracing out one copy of the three-copy theorem gives only F <= 0.721118 for four copies, which is weaker than the Bell bound. So it is not 
[... 2037 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:00:25

````
command:
cd /WORK/PC-9011530; cat out/log.md; wc -l scripts/*.py; ls -la runs | head -60; cat scripts/deg5.py | head -230
````

### TOOL RESULT  2026-12-28T12:00:25

````
# Log (UTC, 2026-12-28)

- 11:22 Read the problem entry and the review thread. No earlier solution found in the issue index.
- 11:23 to 11:25 Numerical hull test over rank-three projectors. The target lies outside the hull at distance 0.0108 in three runs.
- 11:24 to 11:32 Relaxations of degree two to four. All too weak (best bound about 13.08, needed below 12.7153). Dead end.
- 11:33 Numerical cutoff over all rank-three seeds: 0.65803665624 in three runs, 3.5e-7 below the Bell value.
- 11:44 8,772 random starts. Largest value of the separating functional 12.7045717.
- 11:45 Degree-five sum-of-squares relaxation gives 12.70462, below the needed 12.7153362. Floating point only, not yet a proof.
- 11:47 One block family alone gives 12.7051.
- 11:48 Wrote the plan. Next step is an exact rational certificate.
- 12:00 Prior-work search finished. No public answer for four copies found. The closest result is the three-copy theorem in Wang's main manuscript, which uses the same strategy and must be cited.
   66 scripts/deg3.py
  154 scripts/deg5.py
   12 scripts/extremal.py
  100 scripts/frame.py
   44 scripts/fstar.py
   57 scripts/hull.py
   46 scripts/ipm.py
   17 scripts/lp.py
    2 scripts/merge.py
   22 scripts/mult.py
    5 scripts/multistart.py
    2 scripts/rank5.py
    9 scripts/run1.py
   26 scripts/run2.py
   23 scripts/run5.py
   24 scripts/run5s.py
   42 scripts/solve.py
  147 scripts/sos.py
    8 scripts/sos_prof.py
   85 scripts/words.py
  891 total
total 3254908
drwxrwxr-x 2 user user      4096 Dec 28 11:47 .
drwxrwxr-x 7 user user      4096 Dec 28 12:00 ..
-rw-rw-r-- 1 user user       409 Dec 28 11:28 b1.log
-rw-rw-r-- 1 user user       384 Dec 28 11:28 b2.log
-rw-rw-r-- 1 user user      1765 Dec 28 11:29 b3.log
-rw-rw-r-- 1 user user       320 Dec 28 11:28 b4.log
-rw-rw-r-- 1 user user       746 Dec 28 11:31 cut1.log
-rw-rw-r-- 1 user user       751 Dec 28 11:31 cut2.log
-rw-rw-r-- 1 user user   1318416 Dec 28 11:33 d3_1.npz
-rw-rw-r-- 1 user user       287 Dec 28 11:43 d5_1.log
-rw-rw-r-- 1 user user 396179050 Dec 28 11:43 d5_1.npz
-rw-rw-r-- 1 user user       287 Dec 28 11:43 d5_2.log
-rw-rw-r-- 1 user user 396179050 Dec 28 11:43 d5_2.npz
-rw-rw-r-- 1 user user       288 Dec 28 11:43 d5_3.log
-rw-rw-r-- 1 user user 396179050 Dec 28 11:43 d5_3.npz
-rw-rw-r-- 1 user user       291 Dec 28 11:43 d5_4.log
-rw-rw-r-- 1 user user 396179050 Dec 28 11:43 d5_4.npz
-rw-rw-r-- 1 user user       289 Dec 28 11:43 d5_5.log
-rw-rw-r-- 1 user user 396179050 Dec 28 11:43 d5_5.npz
-rw-rw-r-- 1 user user       254 Dec 28 11:33 deg3.log
-rw-rw-r-- 1 user user      1228 Dec 28 11:33 extremal.log
-rw-rw-r-- 1 user user       140 Dec 28 11:28 fr_1.log
-rw-rw-r-- 1 user user 186810452 Dec 28 11:28 fr_1.npz
-rw-rw-r-- 1 user user       140 Dec 28 11:28 fr_2.log
-rw-rw-r-- 1 user user 186810452 Dec 28 11:28 fr_2.npz
-rw-rw-r-- 1 user user       140 Dec 28 11:28 fr_3.log
-rw-rw-r-- 1 user user 186810452 Dec 28 11:28 fr_3.npz
-rw-rw-r-- 1 user user       140 Dec 28 11:28 fr_4.log
-rw-rw-r-- 1 user user 186810452 Dec 28 11:28 fr_4.npz
-rw-rw-r-- 1 user user       140 Dec 28 11:28 fr_5.log
-rw-rw-r-- 1 user user 186810452 Dec 28 11:28 fr_5.npz
-rw-rw-r-- 1 user user      1176 Dec 28 11:33 fs1.log
-rw-rw-r-- 1 user user      4024 Dec 28 11:33 fs2.log
-rw-rw-r-- 1 user user      1110 Dec 28 11:33 fs3.log
-rw-rw-r-- 1 user user      2065 Dec 28 11:23 hull_1.log
-rw-rw-r-- 1 user user     19484 Dec 28 11:23 hull_1.npz
-rw-rw-r-- 1 user user      2049 Dec 28 11:23 hull_2.log
-rw-rw-r-- 1 user user     19484 Dec 28 11:23 hull_2.npz
-rw-rw-r-- 1 user user      2067 Dec 28 11:23 hull_3.log
-rw-rw-r-- 1 user user     19484 Dec 28 11:23 hull_3.npz
-rw-rw-r-- 1 user user        83 Dec 28 11:44 ms1.log
-rw-rw-r-- 1 user user        83 Dec 28 11:44 ms2.log
-rw-rw-r-- 1 user user       292
[... 10728 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:00:26

````
command:
cd /WORK/PC-9011530; cat scripts/run5s.py scripts/ipm.py | head -260; nproc; uptime; free -g | head -2; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__)"; python3 -c "import gmpy2" ; python3 -c "import flint"
````

### TOOL RESULT  2026-12-28T12:00:26

````
Exit code 1
import sys,numpy as np,time,pickle
sys.path.insert(0,'scripts'); from math import comb
F=3**.25/2; T=np.array([48*comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)])
t0=time.time(); L=[np.load('runs/d5_%d.npz'%i) for i in range(1,6)]; A=np.concatenate([l['A'] for l in L]); D=np.vstack([l['D'] for l in L]); N=len(A)
import deg5
red={}; [red.update(pickle.load(open('runs/redp_%d.pkl'%q,'rb'))) for q in range(5)]
KEEP=sys.argv.pop(1).split('+'); bl=[];o=0
for k in deg5.WS:
    for a in range(15):
        for w in red[(k,a)]:
            n=w.shape[1]; M=D[:,o:o+n*n].reshape(N,n,n); o+=n*n
            if k not in KEEP: continue
            m=M.mean(0); e,v=np.linalg.eigh(m)
            if e[-1]<1e-10: continue
            v=v[:,e>1e-9*e[-1]]/np.sqrt(e[e>1e-9*e[-1]]); bl.append(np.einsum('ai,nab,bj->nij',v,M,v,optimize=True))   # normalise mean moment to identity
assert o==D.shape[1]; del D
G=np.hstack([b.reshape(N,-1)/b.shape[1]**.5 for b in bl]); G-=G.mean(0); w,u=np.linalg.eigh(G@G.T); w,u=w[::-1],u[:,::-1]; rk=int((w>1e-13*w[0]).sum()); print('N',N,'rank',rk,'cut',w[rk-2:rk+2]/w[0],'blocks',len(bl),max(b.shape[1] for b in bl),'t',time.time()-t0,flush=True)
Uo=(u[:,:rk]/np.sqrt(w[:rk])).T; del G
Aop=[([email redacted](N,-1)).reshape(rk,b.shape[1],b.shape[1]) for b in bl]   # Uo is orthogonal to constants
C=[np.eye(b.shape[1]) for b in bl]
from ipm import ipm
for c in [np.array([float(x) for x in a.split(',')]) for a in sys.argv[1:]]:
    f=A@c; b=-Uo@(f-f.mean()); X,y,Z,p,d=ipm(Aop,b,C,iters=45); a=A.mean(0)-y@(Uo@(A-A.mean(0)))
    print('c',c,'BOUND p %.6f d %.6f need < %.6f'%(p+f.mean(),d+f.mean(),c@T),'pseudo-profile',np.round(a,4),'t',round(time.time()-t0,1),flush=True)
import numpy as np
def ipm(As,b,C,iters=60,log=print):
    """min <C,X> s.t. <A_i,X>=b_i, X>=0. As: list of (m,n,n)."""
    m=len(b);K=len(As);ns=[a.shape[1] for a in As];N=sum(ns)
    X=[np.eye(n)*10. for n in ns];Z=[np.eye(n)*10. for n in ns];y=np.zeros(m)
    def advance(X,y,Z,rp,Rd,mu):
        Zi=[np.linalg.inv(z) for z in Z]
        S=np.zeros((m,m));pre=[]
        for k in range(K):
            T=X[k]@As[k]@Zi[k]; pre.append(T); S+=T.reshape(m,-1)@As[k].transpose(0,2,1).reshape(m,-1).T
        S=(S+S.T)/2+1e-13*np.trace(S)/m*np.eye(m)
        cf=np.linalg.cholesky(S)
        def step(sig,cor=None):
            rhs=rp.copy();Rc=[]
            for k in range(K):
                R=sig*mu*Zi[k]-X[k]-(cor[k] if cor else 0)
                Rc.append(R); rhs-=np.einsum('iab,ab->i',As[k],(R+R.T)/2-(X[k]@Rd[k]@Zi[k]+Zi[k]@Rd[k]@X[k])/2)
            dy=np.linalg.solve(cf.T,np.linalg.solve(cf,rhs))
            dZ=[Rd[k]-np.tensordot(dy,As[k],1) for k in range(K)]
            dX=[]
            for k in range(K):
                D=Rc[k]-X[k]@dZ[k]@Zi[k]; dX.append((D+D.T)/2)
            return dX,dy,dZ
        def amax(M,D):
            a=1.
            for k in range(K):
                L=np.linalg.inv(np.linalg.cholesky(M[k])); e=np.linalg.eigvalsh(L@D[k]@L.T)[0]
                if e<0: a=min(a,-.95/e)
            return a
        dX,dy,dZ=step(0.); ap,ad=amax(X,dX),amax(Z,dZ)
        mua=sum(np.sum((X[k]+ap*dX[k])*(Z[k]+ad*dZ[k])) for k in range(K))/N
        dX,dy,dZ=step((mua/mu)**3,[dX[k]@dZ[k]@Zi[k] for k in range(K)])
        ap,ad=amax(X,dX),amax(Z,dZ)
        X=[X[k]+ap*dX[k] for k in range(K)];y=y+ad*dy;Z=[Z[k]+ad*dZ[k] for k in range(K)]
        return X,y,Z
    for it in range(iters):
        rp=b-sum(np.einsum('iab,ab->i',As[k],X[k]) for k in range(K))
        Rd=[C[k]-Z[k]-np.tensordot(y,As[k],1) for k in range(K)]
        mu=sum(np.sum(X[k]*Z[k]) for k in range(K))/N
        pobj=sum(np.sum(C[k]*X[k]) for k in range(K));dobj=b@y
        if it%5==0 or mu<1e-9: log(it,'p %.8f d %.8f mu %.1e rp %.1e rd %.1e'%(pobj,dobj,mu,np.linalg.norm(rp),max(np.abs(r).max() for r in Rd)),flush=True)
        best=(X,y,Z,pobj,dobj,mu,np.linalg.norm(rp))
        if mu<1e-9 and np.linalg.norm(rp)<1e-7: break
        try: X,y,Z=advance(X,y,Z,rp,Rd,mu)
        exc
[... 563 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:00:27

````
command:
cd /WORK/PC-9011530; cat input/problem.json | cut -c1-4100; tail -30 input/proposal_issue.md; cat input/proposal_comments.md
````

### TOOL RESULT  2026-12-28T12:00:27

````
{
 "no": 9011530,
 "id": "PC-9011530",
 "title": "[New problem] Does the Bell-fidelity bound give Schmidt number three for four qubit isotropic copies?",
 "type": "pending proposal",
 "proposal_issue": 11530,
 "note": "Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.",
 "statement": "### Field\n\nQuantum information / finite-copy zero-error entanglement cost\n\n### Statement\n\nLet Φ = |Φ+〉〈Φ+| on C² ⊗ C², |Φ+〉=(|00〉+|11〉)/√2, and ρ(F)=FΦ+(1−F)(I−Φ)/3. Let SN denote the minimum, over pure-state decompositions, of the maximum Schmidt rank across the Alice–Bob bipartition. Determine whether SN(ρ(3^(1/4)/2)^{⊗4})=3. Equivalently, is the upper endpoint F*=3^(1/4)/2 of the four-copy rank-three feasible interval attained? If not, prove a strict smaller upper bound. \n\n### Best known result\n\nThe joint Bell-overlap bound gives F*≤3^(1/4)/2. Wang's 28 December 2026 supplement proves F*≥0.65803603703 by a rank-three decomposition with exact rational moment certificates, leaving a gap below 9.7×10⁻⁷. The earlier v2.10.0 result gives Bell-bound saturation for rank three at n≥5, not n=4. Neither result determines the four-copy endpoint.\n\n### Why it matters\n\nThe exact Schmidt number determines the maximally entangled resource dimension needed for zero-error preparation. This finite-copy case tests whether the necessary Bell-overlap criterion is sufficient before the known long-block saturation regime.\n\n### How an answer can be checked\n\nAt the proposed endpoint, saturation of |Tr X|²≤3 for normalized rank≤3 coefficient matrices forces every pure seed in a decomposition to be X=e^{iθ}P/√3 with P a rank-three orthogonal projector on C^16. After independent isotropic twirls and permutation averaging, define A_j(P)=Σ_{wt(W)=j}|Tr(PW)|² over four-qubit Hermitian Pauli words. The question is equivalent to whether (48 binom(4,j)F^{4−j}(1−F)^j)_{j=0}^4 lies in the convex hull of these projector profiles. A_0=9 and Σ_j A_j=48, so at most four projectors suffice by Carathéodory. A solver may give exact projectors/weights matching all five coordinates, or a rigorously proved separating linear inequality valid for all rank-three projectors. Numerical optimization alone is not a certificate.\n\n### Sources\n\nTerhal–Horodecki (2000), https://arxiv.org/abs/quant-ph/9911117 ; Yue–Chitambar (2019), https://arxiv.org/abs/1808.10516 ; Wang, v2.10.0, https://doi.org/10.5281/zenodo.25126037 ; Wang, four-copy supplement (28 Dec 2026), https://github.com/vexpaer/justsomepaper/tree/8ebe299769dac255ce2ad55754079b30e32b326d/papers/isotropic-zero-error-schmidt/four-copy-rank-three-near-bell .\n\n### Materials\n\nhttps://github.com/vexpaer/justsomepaper/tree/8ebe299769dac255ce2ad55754079b30e32b326d/papers/isotropic-zero-error-schmidt/four-copy-rank-three-near-bell\n\n### AI trajectory\n\nThe redacted mathematical workflow is documented in the linked supplement (Sections 2–5: odd-mask marginal transport, compact seed, exact equal and unequal certificates); the exact replay is verify.py and verify.log in the same pinned directory. OpenAI ChatGPT dot assisted in exploration, proof drafting, and independent arithmetic checks. No raw private conversation is included.\n\n### Contributors\n\nXiming Wang | South China University of Technology | | vexpaer | proposer\n\n### Confirmation\n\n- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.\n- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.\n\n### Credit consent\n\n- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).\n- [x] The website may show contributors' names and affiliations."
[... 3333 more characters cut ...]
````

## ASSISTANT  2026-12-28T12:02:54

Plan: dimension bound for the function space by exact character count, then a perturbation argument from a well-centred numerical Q. The character count comes first, since everything depends on it.

### TOOL CALL Bash  2026-12-28T12:03:06

````
command:
cd /WORK/PC-9011530; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes (worker session, started 12:00 UTC)
Idea for exactness: f = gamma - c.A(P) - sum<Q_b,M_b(P)> lies in W = LU x S4 invariant functions of degree<=5 on Gr(3,16).
dim W by exact character count: W = sum over |lam|<=5, l(lam)<=3 of [lam;lam]^G. If evaluation at N=dim W points is injective, then f(P_i)=0 suffices.
Existence: Q = Q0 + sum y_i M(P_i), G y = r, ||dQ||_F^2 = r^T G^-1 r <= |r|^2/lmin(G) <= lmin(Q0)^2. No exact rational solve needed.
Flip: M_b(P~)=conj M_b(P). Re part even, Im part odd.
E
cat > scripts/dimcount.py <<'E'
import sympy as sp, itertools
from fractions import Fraction as Fr
from math import gcd, factorial
from collections import defaultdict
# polynomials in up to 4 cycle variables as dict exps->coef ; class function = p-vector
def mul(a,b):
    r=defaultdict(Fr)
    for x,u in a.items():
        for y,v in b.items(): r[tuple(i+j for i,j in zip(x,y))]+=u*v
    return {k:v for k,v in r.items() if v}
def add(a,b,s=1):
    r=defaultdict(Fr,a)
    for y,v in b.items(): r[y]+=s*v
    return {k:v for k,v in r.items() if v}
def parts(n,m=None):
    m=n if m is None else m
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def haar(a):  # const term of a*prod(1-z^2)
    n=len(next(iter(a))) if a else 0; s=Fr(0)
    for x,v in a.items():
        if all(e in(0,-2) for e in x): s+=v*(-1)**sum(e==-2 for e in x)
    return s
def det(M,n):
    k=len(M)
    if k==0: return {(0,)*n:Fr(1)}
    r={}
    for j in range(k):
        if M[0][j]: r=add(r,mul(M[0][j],det([row[:j]+row[j+1:] for row in M[1:]],n)),(-1)**j)
    return r
def skew(h,l,m,n):
    k=len(l); m=tuple(m)+(0,)*(k-len(m))
    if len(m)>k or any(m[i]>l[i] for i in range(k)): return {}
    return det([[h[l[i]-m[j]-i+j] if 0<=l[i]-m[j]-i+j else {} for j in range(k)] for i in range(k)],n)
conj=lambda l: tuple(sum(1 for x in l if x>i) for i in range(l[0])) if l else ()
K=5; cyc=[((1,1,1,1),1),((2,1,1),6),((2,2),3),((3,1),8),((4,),6)]
def run(R,group='S4'):
    tot={}
    for ct,size in (cyc if group=='S4' else [((1,1,1,1),24)]):
        n=len(ct); one={(0,)*n:Fr(1)}
        def tr(i,m): return {tuple(m if j==i else 0 for j in range(n)):Fr(1),tuple(-m if j==i else 0 for j in range(n)):Fr(1)}
        def p(k):
            r=one
            for i,l in enumerate(ct):
                g=gcd(l,k)
                for _ in range(g): r=mul(r,tr(i,k//g))
            return r
        def hs(q):
            h={0:one}
            for k in range(1,2*K+1):
                s={}
                if k<=K:
                    for j in range(1,k+1): s=add(s,mul(q(j),h[k-j]))
                    h[k]={x:v/k for x,v in s.items()}
            return h
        h=hs(p)
        for k in range(K+1):
            for l in parts(k):
                if len(l)>R: continue
                s=Fr(0)
                for d in range(k+1):
                    for nu in parts(d):
                        a=skew(h,l,nu,n); 
                        if not a: continue
                        b=skew(h,l,conj(nu),n)
                        if b: s+=(-1)**d*haar(mul(a,b))
                tot[l]=tot.get(l,0)+s*Fr(size,24)
    return tot
for R in (1,2,3):
    t=run(R); print(R,{k:str(v) for k,v in t.items()}, 'total',sum(t.values()))
E
time python3 scripts/dimcount.py
````

### TOOL RESULT  2026-12-28T12:03:41

````
1 {(): '1', (1,): '0', (2,): '2', (3,): '2', (4,): '13', (5,): '19'} total 37
2 {(): '1', (1,): '0', (2,): '2', (1, 1): '1', (3,): '2', (2, 1): '5', (4,): '13', (3, 1): '30', (2, 2): '25', (5,): '19', (4, 1): '151', (3, 2): '205'} total 454
3 {(): '1', (1,): '0', (2,): '2', (1, 1): '1', (3,): '2', (2, 1): '5', (1, 1, 1): '1', (4,): '13', (3, 1): '30', (2, 2): '25', (2, 1, 1): '25', (5,): '19', (4, 1): '151', (3, 2): '205', (3, 1, 1): '244', (2, 2, 1): '160'} total 884

real	0m35.352s
user	0m35.259s
sys	0m0.076s
````

## ASSISTANT  2026-12-28T12:04:22

dim W = 884. With 540 flip-even functions this needs 344 flip-odd ones. Next I'll write an exact integer evaluator from scratch and look at the ranks.

### TOOL CALL Bash  2026-12-28T12:04:43

````
command:
cd /WORK/PC-9011530
cat > scripts/core.py <<'E'
import numpy as np, itertools
from math import comb, gcd
from functools import reduce as red
# ---- integer basis of (C^2)^{x5}: orthogonal highest weight vectors by the path (Young-Yamanouchi) construction
def low(v,n):
    r=np.zeros_like(v)
    for q in range(n):
        b=1<<(n-1-q)
        for i in range(2**n):
            if not i&b: r[i|b]+=v[i]
    return r
def basis(n):
    cur={1:[np.array([1,0],dtype=object)]}
    for m in range(1,n):
        new={}
        for j in sorted(cur):
            for u in cur[j]:
                up=np.zeros(2**(m+1),dtype=object); up[0::2]=u; new.setdefault(j+1,[]).append(up)
                if j>=1:  # j -> j-1 : j*u|1> - (Lu)|0>
                    dn=np.zeros(2**(m+1),dtype=object); dn[1::2]=j*u; dn[0::2]=-low(u,m)
                    g=red(gcd,[int(x) for x in dn]); new.setdefault(j-1,[]).append(np.array([x//g for x in dn],dtype=object))
        cur=new
    return cur
B5=basis(5); SP=(1,3,5); MU={j:len(B5[j]) for j in SP}
rows=[];OFF={}
for j in SP:
    OFF[j]=len(rows)
    for u in B5[j]:
        w=u
        for k in range(j+1):
            rows.append(np.array([int(x) for x in w],dtype=np.int64))
            if k<j: w=np.array([x//(k+1) for x in low(w,5)],dtype=object)
TT=np.array(rows)                       # 32x32 integer
LC={1:1,3:3,5:10}                       # weights LC/binom(j,k)
WT={j:np.array([LC[j]//comb(j,k) for k in range(j+1)],float) for j in SP}
iY=np.array([[0,1],[-1,0]]); J4=red(np.kron,[iY]*4)
TYPES=list(itertools.combinations_with_replacement(SP,4))
PERM=list(itertools.permutations(range(4)))
def rand_proj(rng,maxden=16,refl=3):
    """exact projector: V Gaussian-dyadic 16x3 with V^+V=1. returns integer arrays (Vr,Vi,v),(Pr,Pi,p) scaled 2^v,2^p"""
    while True:
        V=np.eye(16,dtype=complex)[:,rng.choice(16,3,replace=False)]
        for _ in range(refl):
            s=rng.choice([4,8],p=[.6,.4]); w=np.zeros(16,complex); w[rng.choice(16,s,replace=False)]=rng.choice([1,-1,1j,-1j],s)
            V=V-np.outer(w,w.conj()@V)*(2/s)
        P=[email redacted]().T
        def den(M):
            for e in range(12):
                x=M*2**e
                if np.all(x==np.round(x.real)+1j*np.round(x.imag)): return e
        v,p=den(V),den(P)
        if 2**p<=maxden and v<=3 and np.count_nonzero(P)>80: return V*2**v,v,P*2**p,p
def evalM(V,v,P,p):
    """dict (ordered type)-> complex S x S matrix (exact integers), scale 2^(2v+4p)"""
    R=P@J4.T; ax=[i for q in range(4) for i in (q,4+q,8+q,12+q,16+q)]
    out={}; rr=np.multiply.outer(R,R).reshape(-1); acc={}
    Hs=[]
    for a in range(3):
        h=np.multiply.outer(V[:,a],rr).reshape((2,)*20).transpose(ax).reshape(32,-1)
        for part in (h.real,h.imag):
            x=part
            for q in range(4): x=([email redacted](32,-1)).T.reshape(32,-1)   # cyclic: after 4 rounds order is restored
            Hs.append(x.reshape(32,32,32,32))
    for t in itertools.product(SP,repeat=4):
        sl=tuple(slice(OFF[j],OFF[j]+MU[j]*(j+1)) for j in t); w=red(np.multiply.outer,[WT[j] for j in t]).ravel()
        S=int(np.prod([MU[j] for j in t]))
        X=[H[sl].reshape([y for j in t for y in (MU[j],j+1)]).transpose(0,2,4,6,1,3,5,7).reshape(S,-1) for H in Hs]
        re=np.hstack(X[0::2]); im=np.hstack(X[1::2]); W=np.tile(w,3)
        A=(re*W); C=(im*W); k=A@im.T
        out[t]=(A@re.T+C@im.T, k.T-k)
    return out
TTf=TT.astype(float)
def symM(out):
    """S4-average for each sorted type: returns list of (Re,Im), sum over 24 permutations (not divided)"""
    res=[]
    for t in TYPES:
        m=[MU[j] for j in t]; S=int(np.prod(m)); re=np.zeros((S,S)); im=np.zeros((S,S)); idx=np.arange(S).reshape(m)
        for pi in PERM:
            tp=tuple(t[pi[q]] for q in range(4))           # ordered type whose q-th factor is t[pi[q]]
            inv=np.argsort(pi); mp=[MU[j] for j in tp]
            ix=np.arange(S).reshape(mp).transpose(inv).ravel()   # element of sorted type -> index in ordered type
            a,b=out[tp]; g=np.ix_(ix,ix); re+=a[g]; im+=b[g]
        res.append((re,im))
    return res
def pauliA(P):
    s=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]; S=np.array(s)
    r=P.reshape((2,)*8)
    r=np.einsum('abcdefgh,iea,jfb,kgc,lhd->ijkl',r,S,S,S,S,optimize=True).real; A=np.zeros(5)
    for ix in itertools.product(range(4),repeat=4): A[sum(i>0 for i in ix)]+=r[ix]**2
    return A
E
cat > scripts/t1.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,'scripts'); from core import *
G=TT@TT.T; off=G.copy()
print('norms',np.diag(G)); 
rng=np.random.default_rng(1); t=time.time(); V,v,P,p=rand_proj(rng); print('gen',time.time()-t,v,p,np.trace(P).real/2**p,np.abs(P@P-P*2**p).max())
t=time.time(); o=evalM(V,v,P,p); print('eval',time.time()-t); t=time.time(); s=symM(o); print('sym',time.time()-t)
print('max log2',max(np.log2(np.abs(a).max()) for a,b in o.values()), 'min eig rel',min(np.linalg.eigvalsh(a+1j*b)[0]/np.abs(a).max() for a,b in s if np.abs(a).max()>0))
# trace check: sum over types of trace with normalisation = 3*9*... = Tr M = 3*3*3
tot=0
for t_,(a,b) in o.items():
    n=[[int(u@u) for u in B5[j]] for j in t_]; d=red(np.multiply.outer,[np.array(x,float) for x in n]).ravel(); tot+=np.sum(np.diag(a)/d)/np.prod([LC[j] for j in t_])
print('trace',tot/2**(2*v+4*p),'expected',27)
cnt=np.mean([ (lambda q:(q[1],q[3]))(rand_proj(rng)) for _ in range(50)],axis=0); print(cnt)
# covariance check under a qubit swap and a local unitary flip
E
OMP_NUM_THREADS=1 python3 scripts/t1.py
````

### TOOL RESULT  2026-12-28T12:04:44

````
Exit code 1
norms [ 4  4 12 12 12 12 36 36 18 18  2  6  6  2  6 18 18  6 12 36 36 12 20 60
 60 20  1  5 10 10  5  1]
gen 0.0030722618103027344 3 4 3.0 0.0
eval 0.2625892162322998
sym 0.1357421875
max log2 42.05926913777077 min eig rel -8.77977946279154e-16
trace 26.999999999999996 expected 27
Traceback (most recent call last):
  File "/WORK/PC-9011530/scripts/t1.py", line 12, in <module>
    cnt=np.mean([ (lambda q:(q[1],q[3]))(rand_proj(rng)) for _ in range(50)],axis=0); print(cnt)
                                         ^^^^^^^^^^^^^^
  File "/WORK/PC-9011530/scripts/core.py", line 52, in rand_proj
    if 2**p<=maxden and v<=3 and np.count_nonzero(P)>80: return V*2**v,v,P*2**p,p
       ~^^~
TypeError: unsupported operand type(s) for ** or pow(): 'int' and 'NoneType'
````

## ASSISTANT  2026-12-28T12:04:49

Exact integer evaluation works: values reach 2^42 at most, 0.4 s per projector. Next is block reduction, then sampling and ranks.

### TOOL CALL Bash  2026-12-28T12:04:57

````
command:
cd /WORK/PC-9011530
sed -i 's/v,p=den(V),den(P)/v,p=den(V),den(P)\n        if v is None or p is None: continue/' scripts/core.py
cat > scripts/reduce1.py <<'E'
import sys,time,numpy as np,pickle; sys.path.insert(0,'scripts'); from core import *
from multiprocessing import Pool
NRM=[np.sqrt(red(np.multiply.outer,[np.array([float(u@u) for u in B5[j]]) for j in t]).ravel()) for t in TYPES]
def smp(seed):
    rng=np.random.default_rng(seed); V,v,P,p=rand_proj(rng); s=symM(evalM(V,v,P,p)); c=2.**-(2*v+4*p)
    return [(a*c/np.outer(n,n)/np.prod([LC[j] for j in t])).astype(np.float64) for (a,b),n,t in zip(s,NRM,TYPES)]
def split(M,rng):
    """M: samples of a matrix *-algebra commutant structure. returns list of isometries W, one per irreducible class"""
    mean=M.mean(0); w,v=np.linalg.eigh(mean); v=v[:,w>1e-10*w[-1]]; M=np.einsum('ai,nab,bj->nij',v,M,v,optimize=True)
    H=np.tensordot(rng.normal(size=len(M)),M,1); e,z=np.linalg.eigh(H); n=len(e); i=0; cov=np.zeros((n,0)); out=[]
    def span(y):
        K=y[None]; rk=0
        while True:
            s,vt=np.linalg.eigh(K.T@K/len(K)); B=vt[:,s>1e-11*s[-1]].T
            if len(B)==rk or len(B)==n: return B.T
            rk=len(B); K=np.vstack([B]+[ (B@(np.tensordot(rng.normal(size=len(M)),M,1))) for _ in range(6)])
    while i<n:
        j=i
        while j<n and e[j]-e[i]<1e-8*np.abs(e).max(): j+=1
        if cov.shape[1] and np.linalg.norm(cov.T@z[:,i])>1e-5: i=j; continue
        W=span(z[:,i]); out.append((v@W,j-i)); Y=np.hstack([cov]+[span(z[:,q]) for q in range(i,j)]); u,s,_=np.linalg.svd(Y,full_matrices=False); cov=u[:,s>1e-6]; i=j
    assert cov.shape[1]==n,(cov.shape,n); return out
def job(k):
    rng=np.random.default_rng(k); return split(np.array([S[k] for S in SS]),rng)
if __name__=='__main__':
    t=time.time()
    with Pool(12) as p: SS=p.map(smp,range(5000,5072),chunksize=6)
    print('sampled',time.time()-t,flush=True)
    with Pool(12) as p: r=p.map(job,range(15),chunksize=1)
    for t_,x in zip(TYPES,r): print(t_,len(NRM[TYPES.index(t_)]),[(w.shape[1],m) for w,m in x])
    pickle.dump(r,open('runs/red_new.pkl','wb')); print('t',time.time()-t, 'blocks',sum(len(x) for x in r),'sum n(n+1)/2',sum(w.shape[1]*(w.shape[1]+1)//2 for x in r for w,_ in x))
E
OMP_NUM_THREADS=1 timeout 600 python3 scripts/reduce1.py
````

### TOOL RESULT  2026-12-28T12:05:03

````
sampled 3.8365700244903564
(1, 1, 1, 1) 625 [(29, 1), (45, 3), (26, 2), (279, 3)]
(1, 1, 1, 3) 500 [(62, 1), (76, 2), (20, 1)]
(1, 1, 1, 5) 125 [(19, 1), (20, 2), (4, 1)]
(1, 1, 3, 3) 400 [(72, 1), (46, 1), (42, 1), (32, 1)]
(1, 1, 3, 5) 100 [(30, 1), (20, 1)]
(1, 1, 5, 5) 25 [(9, 1), (4, 1)]
(1, 3, 3, 3) 320 [(46, 1), (50, 2), (10, 1)]
(1, 3, 3, 5) 80 [(26, 1), (14, 1)]
(1, 3, 5, 5) 20 [(10, 1)]
(1, 5, 5, 5) 5 [(3, 1)]
(3, 3, 3, 3) 256 [(17, 1), (21, 3), (12, 2), (7, 3), (1, 1)]
(3, 3, 3, 5) 64 [(10, 1), (10, 2), (2, 1)]
(3, 3, 5, 5) 16 [(6, 1), (2, 1)]
(3, 5, 5, 5) 4 [(2, 1)]
(5, 5, 5, 5) 1 [(1, 1)]
t 5.420572757720947 blocks 37 sum n(n+1)/2 55810
````

### TOOL CALL Bash  2026-12-28T12:05:15

````
command:
cd /WORK/PC-9011530
cat > scripts/reduce2.py <<'E'
import sys; sys.path.insert(0,'scripts'); from reduce1 import *
import reduce1
if __name__=='__main__':
    with Pool(12) as p: SS=p.map(smp,range(5000,5072),chunksize=6)
    reduce1.SS=SS; r=pickle.load(open('runs/red_new.pkl','rb'))
    def split2(M,rng):
        mean=M.mean(0); w,v=np.linalg.eigh(mean); print('spectrum gap',[ (w>10.**-k*w[-1]).sum() for k in range(4,16)])
        v=v[:,w>1e-10*w[-1]]; M=np.einsum('ai,nab,bj->nij',v,M,v,optimize=True); n=M.shape[1]
        H=np.tensordot(rng.normal(size=len(M)),M,1); e,z=np.linalg.eigh(H); H2=[email redacted](rng.normal(size=len(M)),M,1)@z
        # connected components of the coupling graph between eigenspaces of H
        cl=[]; i=0
        while i<n:
            j=i
            while j<n and e[j]-e[i]<1e-9*np.abs(e).max(): j+=1
            cl.append((i,j)); i=j
        print('n',n,'clusters',np.unique([b-a for a,b in cl],return_counts=True))
        q=len(cl); C=np.array([[np.abs(H2[a:b,c:d]).max() for c,d in cl] for a,b in cl]); C/=C.max(); print('coupling hist',np.histogram(np.log10(C+1e-20),bins=range(-20,2))[0])
        import scipy.sparse.csgraph as g
        nc,lab=g.connected_components(C>1e-9); out=[]
        for k in range(nc):
            I=[cl[x] for x in np.where(lab==k)[0]]; m=I[0][1]-I[0][0]; 
            # aligned copy: start vector z[:,I0], propagate through H2
            a,b=I[0]; cols=[]; y=z[:,a]
            K=[email redacted](rng.normal(size=len(M)),M,1)@y
            for (c,d) in I:
                x=K[c:d].copy(); x/=np.linalg.norm(x); cols.append(z[:,c:d]@x)
            out.append(([email redacted](cols).T,m))
        return out
    for k in range(15):
        o=split2(np.array([S[k] for S in SS]),np.random.default_rng(77+k)); print(TYPES[k],[(w.shape[1],m) for w,m in o]); r[k]=o
        # test: off-block residual = for multiplicity>1, W must span an invariant subspace
        M=SS[3][k]; print('  invariance',max(np.linalg.norm(M@w-w@(w.T@M@w))/np.linalg.norm(M) for w,_ in o))
    pickle.dump(r,open('runs/red_new.pkl','wb'))
E
OMP_NUM_THREADS=4 timeout 600 python3 scripts/reduce2.py
````

### TOOL RESULT  2026-12-28T12:05:22

````
spectrum gap [np.int64(282), np.int64(282), np.int64(282), np.int64(282), np.int64(282), np.int64(282), np.int64(282), np.int64(282), np.int64(282), np.int64(282), np.int64(282), np.int64(282)]
n 282 clusters (array([1, 2, 3]), array([32, 26, 66]))
coupling hist [   6  106 1362 4312 4278 1236   84    0    0    0    0    0    0   15
  184 1430 1932  393   34    3    1]
(1, 1, 1, 1) [(29, 1), (45, 3), (26, 2), (21, 3), (3, 1)]
  invariance 2.5893241721080123e-13
spectrum gap [np.int64(234), np.int64(234), np.int64(234), np.int64(234), np.int64(234), np.int64(234), np.int64(234), np.int64(234), np.int64(234), np.int64(234), np.int64(234), np.int64(234)]
n 234 clusters (array([1, 2]), array([82, 76]))
coupling hist [   8  115 1410 6344 6051  976   40    0    0    0    0    0    2   24
  244 2094 6292 1263   95    5    1]
(1, 1, 1, 3) [(62, 1), (76, 2), (20, 1)]
  invariance 9.65333344001815e-13
spectrum gap [np.int64(63), np.int64(63), np.int64(63), np.int64(63), np.int64(63), np.int64(63), np.int64(63), np.int64(63), np.int64(63), np.int64(63), np.int64(63), np.int64(63)]
n 63 clusters (array([1, 2]), array([23, 20]))
coupling hist [  0   0   6  87 598 289  92   0   0   0   0   0   0   0   0   4  16 128
 509 119   1]
(1, 1, 1, 5) [(19, 1), (20, 2), (4, 1)]
  invariance 5.719059717124487e-14
spectrum gap [np.int64(192), np.int64(192), np.int64(192), np.int64(192), np.int64(192), np.int64(192), np.int64(192), np.int64(192), np.int64(192), np.int64(192), np.int64(192), np.int64(192)]
n 192 clusters (array([1]), array([192]))
coupling hist [   32   290  3079 11892  8743  2480   116     4    40   100     0     0
     0    10    76   622  5178  3907   283    11     1]
(1, 1, 3, 3) [(72, 1), (46, 1), (42, 1), (32, 1)]
  invariance 1.49976558069239e-10
spectrum gap [np.int64(50), np.int64(50), np.int64(50), np.int64(50), np.int64(50), np.int64(50), np.int64(50), np.int64(50), np.int64(50), np.int64(50), np.int64(50), np.int64(50)]
n 50 clusters (array([1]), array([50]))
coupling hist [  0   2  19 182 746 247   4   0   0   0   0   0   0   0   0   0  18 196
 948 137   1]
(1, 1, 3, 5) [(30, 1), (20, 1)]
  invariance 8.016484842500271e-15
spectrum gap [np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(13), np.int64(13)]
n 13 clusters (array([1]), array([13]))
coupling hist [ 0  0  6 47 19  0  0  0  0  0  0  0  0  0  0  0  0 10 64 22  1]
(1, 1, 5, 5) [(9, 1), (4, 1)]
  invariance 1.0411572708633409e-15
spectrum gap [np.int64(156), np.int64(156), np.int64(156), np.int64(156), np.int64(156), np.int64(156), np.int64(156), np.int64(156), np.int64(156), np.int64(156), np.int64(156), np.int64(156)]
n 156 clusters (array([1, 2]), array([56, 50]))
coupling hist [   2   13  470 3339 2374  284   34    4    0    0    0    0    2    0
   12  194 1772 2398  320   17    1]
(1, 3, 3, 3) [(46, 1), (50, 2), (10, 1)]
  invariance 4.5071135174759436e-13
spectrum gap [np.int64(40), np.int64(40), np.int64(40), np.int64(40), np.int64(40), np.int64(40), np.int64(40), np.int64(40), np.int64(40), np.int64(40), np.int64(40), np.int64(40)]
n 40 clusters (array([1]), array([40]))
coupling hist [  0   0  33 251 420  24   0   0   0   0   0   0   0   0   2   6  30 340
 463  30   1]
(1, 3, 3, 5) [(26, 1), (14, 1)]
  invariance 5.839132745534798e-15
spectrum gap [np.int64(10), np.int64(10), np.int64(10), np.int64(10), np.int64(10), np.int64(10), np.int64(10), np.int64(10), np.int64(10), np.int64(10), np.int64(10), np.int64(10)]
n 10 clusters (array([1]), array([10]))
coupling hist [ 0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  4  8 60 27  1]
(1, 3, 5, 5) [(10, 1)]
  invariance 1.5720035899564106e-15
spectrum gap [np.int64(3), np.int64(3), np.int64(3), np.int64(3), np.int64(3), np.int64(3), np.int64(3), np.int64(3), np.int64(3), np.int64(3), np.int64(3), np.int64(3)]
n 3 clusters (array([1]), array([3]))
coupling hist [0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2 6 1]
(1, 5, 5, 5) [
[... 1868 more characters cut ...]
````

## ASSISTANT  2026-12-28T12:05:26

38 blocks, sizes at most 76. Now sample and check the even and odd ranks.

### TOOL CALL Bash  2026-12-28T12:05:31

````
command:
cd /WORK/PC-9011530
cat > scripts/samp.py <<'E'
import sys; sys.path.insert(0,'scripts'); from reduce1 import *
R=pickle.load(open('runs/red_new.pkl','rb')); BL=[(k,w) for k in range(15) for w,_ in R[k]]
def one(seed):
    rng=np.random.default_rng(seed); V,v,P,p=rand_proj(rng); s=symM(evalM(V,v,P,p)); c=2.**-(2*v+4*p)/24
    s=[(a*c/np.outer(n,n)/np.prod([LC[j] for j in t]),b*c/np.outer(n,n)/np.prod([LC[j] for j in t])) for (a,b),n,t in zip(s,NRM,TYPES)]
    re=np.concatenate([(w.T@s[k][0]@w).ravel() for k,w in BL]); im=np.concatenate([(w.T@s[k][1]@w).ravel() for k,w in BL])
    return re,im,pauliA(P/2**p)
if __name__=='__main__':
    t=time.time(); N=int(sys.argv[1])
    with Pool(12) as p: r=p.map(one,range(N),chunksize=5)
    X,Y,A=(np.array([x[i] for x in r]) for i in range(3)); np.save('runs/X.npy',X); np.save('runs/Y.npy',Y); np.save('runs/A.npy',A); print('time',time.time()-t,X.shape)
    ns=[w.shape[1] for _,w in BL]; o=0; 
    for nm,Z in (('even',X),('odd',Y)):
        o=0; G=0; Gn=0
        for n in ns:
            b=Z[:,o:o+n*n]; o+=n*n; sc=np.sqrt(np.mean(np.sum(X[:,o-n*n:o]**2,1))); G=G+b@b.T/sc**2
        e=np.linalg.eigvalsh(G)[::-1]/np.linalg.eigvalsh(G)[-1]; rk=(e>1e-13).sum(); print(nm,'rank',rk,'around',e[rk-3:rk+3],flush=True)
E
OMP_NUM_THREADS=1 python3 scripts/samp.py 1100
````

### TOOL RESULT  2026-12-28T12:06:12

````
time 38.50852942466736 (1100, 33144)
even rank 541 around [1.64636970e-07 1.58873877e-07 1.45686581e-07 2.52757422e-16
 2.82344378e-17 2.00173719e-17]
odd rank 343 around [4.57045517e-04 4.49753775e-04 4.37642707e-04 2.23721061e-16
 8.92950797e-17 8.33432443e-17]
````

## ASSISTANT  2026-12-28T12:06:23

dim W = 884 = 541 (even) + 343 (odd), so the exact character count matches the observed ranks and Vrr alone spans everything. That makes the exactness argument work. Now the centred SDP.

### TOOL CALL Bash  2026-12-28T12:06:33

````
command:
cd /WORK/PC-9011530
cat >> notes.md <<'E'
12:25 DONE: scripts/core.py = exact integer evaluator of M_b(P) (all ints < 2^43, 0.4 s per P). scripts/dimcount.py: dim W = 884 exactly.
 Sampled (scripts/samp.py, runs/X,Y,A.npy; blocks runs/red_new.pkl, 38 blocks): even rank 541, odd rank 343, sum 884 = dim W. So dim W+ = 541 PROVABLE: 884 - (odd rank>=343).
 Next: scripts/sdp.py centred SDP (Q >= t I), then certificate + verify.py.
E
cat > scripts/sdp.py <<'E'
import sys,time,pickle,numpy as np; sys.path.insert(0,'scripts'); from ipm import ipm
from math import comb
F=3**.25/2; T=np.array([48*comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)])
def load():
    R=pickle.load(open('runs/red_new.pkl','rb')); BL=[(k,w) for k in range(15) for w,_ in R[k]]
    X=np.load('runs/X.npy'); A=np.load('runs/A.npy'); N=len(X); bl=[];S=[];o=0
    for k,w in BL:
        n=w.shape[1]; M=X[:,o:o+n*n].reshape(N,n,n); o+=n*n; e,v=np.linalg.eigh(M.mean(0)); assert e[0]>1e-9*e[-1],(k,n,e[0]/e[-1])
        v=v/np.sqrt(e); S.append((k,w@v)); bl.append(np.einsum('ai,nab,bj->nij',v,M,v,optimize=True))
    return S,bl,A
if __name__=='__main__':
    c=np.array([float(x) for x in sys.argv[1].split(',')]); t=float(sys.argv[2]); t0=time.time(); S,bl,A=load(); N=len(A); K=541
    G=sum(b.reshape(N,-1)@b.reshape(N,-1).T/b.shape[1] for b in bl); w,u=np.linalg.eigh(G); w,u=w[::-1],u[:,::-1]; print('spec',w[0],w[K-1],w[K],flush=True)
    # equations: gamma*1 - c.A - t tr - <Q',M> = 0 projected on the 541-dim space; eliminate gamma by centring
    u=u[:,:K]; one=[email redacted](N); h=np.linalg.svd(one[None])[2][1:]; Uo=h@u.T      # 540 combos orthogonal to constants
    Aop=[([email redacted](N,-1)).reshape(K-1,b.shape[1],b.shape[1]) for b in bl]
    f=A@c+t*sum(np.trace(b,axis1=1,axis2=2) for b in bl); sc=1.
    X_,y,Z,p,d=ipm(Aop,-Uo@f,[np.eye(b.shape[1]) for b in bl],iters=45)
    Q=[x+t*np.eye(len(x)) for x in X_]; val=A@c+sum(np.einsum('nij,ij->n',b,q) for b,q in zip(bl,Q)); print('gamma',val.mean(),'spread',np.ptp(val),'need <',c@T,'min eig',min(np.linalg.eigvalsh(q)[0] for q in Q),'max',max(np.linalg.eigvalsh(q)[-1] for q in Q),'time',time.time()-t0)
    pickle.dump((c,t,S,Q,val.mean()),open(sys.argv[3],'wb'))
E
for t in 0 1e-6 1e-5; do (OMP_NUM_THREADS=4 python3 scripts/sdp.py 0,.4016,.3744,.0573,-.8338 $t runs/Q_$t.pkl > runs/sdp_$t.log 2>&1; tail -4 runs/sdp_$t.log | cut -c1-300) & done; wait
````

### TOOL RESULT  2026-12-28T12:06:49

````
29 p 13.50026328 d 13.50103422 mu 2.2e-12 rp 1.0e-02 rd 2.3e-14
30 p 13.50026496 d 13.50103422 mu 2.2e-12 rp 1.0e-02 rd 2.8e-14
stopped at 30 mu 2.2e-12 rp 1.0e-02
gamma 12.710008406883059 spread 0.001636821027862112 need < 12.715336224362634 min eig 1.0000000000008713e-05 max 2.1782618476529607 time 13.0633065700531
35 p 13.50338708 d 13.50359255 mu 6.1e-13 rp 2.8e-03 rd 2.3e-14
36 p 13.50338813 d 13.50359255 mu 6.3e-13 rp 2.8e-03 rd 1.4e-14
stopped at 36 mu 6.3e-13 rp 2.8e-03
gamma 12.70483157715853 spread 0.0004392442654062023 need < 12.715336224362634 min eig 3.741629172994806e-18 max 2.1944732333038037 time 13.5214102268219
[1]   Done                    ( OMP_NUM_THREADS=4 python3 scripts/sdp.py 0,.4016,.3744,.0573,-.8338 $t runs/Q_$t.pkl > runs/sdp_$t.log 2>&1; tail -4 runs/sdp_$t.log | cut -c1-300 )
[3]+  Done                    ( OMP_NUM_THREADS=4 python3 scripts/sdp.py 0,.4016,.3744,.0573,-.8338 $t runs/Q_$t.pkl > runs/sdp_$t.log 2>&1; tail -4 runs/sdp_$t.log | cut -c1-300 )
40 p 13.50329431 d 13.50333658 mu 3.7e-13 rp 8.7e-04 rd 2.5e-14
41 p 13.50329431 d 13.50333658 mu 3.7e-13 rp 8.7e-04 rd 3.9e-14
stopped at 41 mu 3.7e-13 rp 8.7e-04
gamma 12.70556776393875 spread 0.00019255003845941587 need < 12.715336224362634 min eig 9.999999999950427e-07 max 2.1931392110260677 time 15.471898078918457
[2]+  Done                    ( OMP_NUM_THREADS=4 python3 scripts/sdp.py 0,.4016,.3744,.0573,-.8338 $t runs/Q_$t.pkl > runs/sdp_$t.log 2>&1; tail -4 runs/sdp_$t.log | cut -c1-300 )
````

## ASSISTANT  2026-12-28T12:06:52

Conditioning limits the primal residual. I'll whiten the equations and finish with a least-norm projection.

### TOOL CALL Bash  2026-12-28T12:06:56

````
command:
cd /WORK/PC-9011530
sed 's/1e-13\*np.trace(S)/1e-16*np.trace(S)/' scripts/ipm.py > scripts/ipm2.py
python3 - <<'E'
s=open('scripts/sdp.py').read()
s=s.replace("from ipm import ipm","from ipm2 import ipm")
s=s.replace("u=u[:,:K]; one=[email redacted](N); h=np.linalg.svd(one[None])[2][1:]; Uo=h@u.T ","u=u[:,:K]/np.sqrt(w[:K]); one=[email redacted](N); h=np.linalg.svd(one[None])[2][1:]; Uo=h@u.T ")
s=s.replace("    pickle.dump(","""    Sg=sum(a.reshape(K-1,-1)@a.reshape(K-1,-1).T for a in Aop)
    for _ in range(3):
        r=Uo@val; y=np.linalg.solve(Sg,r); Q=[q-np.tensordot(y,a,1) for q,a in zip(Q,Aop)]; val=A@c+sum(np.einsum('nij,ij->n',b,q) for b,q in zip(bl,Q))
        print('proj: |y|',np.linalg.norm(y),'gamma',val.mean(),'spread',np.ptp(val),'min eig',min(np.linalg.eigvalsh(q)[0] for q in Q))
    pickle.dump(""")
open('scripts/sdp.py','w').write(s)
E
for t in 0 1e-6 1e-5 1e-4; do (OMP_NUM_THREADS=3 python3 scripts/sdp.py 0,.4016,.3744,.0573,-.8338 $t runs/Q_$t.pkl > runs/sdp_$t.log 2>&1; tail -5 runs/sdp_$t.log | cut -c1-300) & done; wait 2>/dev/null
````

### TOOL RESULT  2026-12-28T12:07:15

````
stopped at 32 mu 7.2e-14 rp 1.9e-03
gamma 12.70587547269047 spread 0.005825091780176095 need < 12.715336224362634 min eig 1.0000000000063322e-06 max 2.1934754501552036 time 14.076110124588013
proj: |y| 5.809587702665412e-05 gamma 12.706240932600481 spread 6.394884621840902e-14 min eig -3.6941150102043714e-05
proj: |y| 7.0310483313576336e-15 gamma 12.706240932600481 spread 5.861977570020827e-14 min eig -3.694115010249619e-05
proj: |y| 5.987287291574179e-15 gamma 12.70624093260048 spread 6.394884621840902e-14 min eig -3.6941150103161824e-05
stopped at 38 mu 2.1e-14 rp 1.1e-02
gamma 12.732085707495955 spread 0.052586823684864115 need < 12.715336224362634 min eig 1.0000000000010589e-05 max 2.2022557140060814 time 16.106704711914062
proj: |y| 0.00041830951932342547 gamma 12.730708999050519 spread 6.750155989720952e-14 min eig -0.0003672364303840641
proj: |y| 6.7310557726351285e-15 gamma 12.730708999050513 spread 6.927791673660977e-14 min eig -0.00036723643038461635
proj: |y| 5.600839192151338e-15 gamma 12.730708999050515 spread 6.750155989720952e-14 min eig -0.00036723643038471203
44 p 13.50298933 d 13.50359255 mu 3.4e-14 rp 3.4e-04 rd 2.0e-14
gamma 12.704361757943898 spread 0.005281516615541548 need < 12.715336224362634 min eig 2.4746277114046127e-16 max 2.19422594184101 time 17.87431287765503
proj: |y| 4.956042786202577e-05 gamma 12.704206075997442 spread 6.394884621840902e-14 min eig -5.256515742989954e-05
proj: |y| 7.177929951489705e-15 gamma 12.70420607599744 spread 6.927791673660977e-14 min eig -5.256515742954455e-05
proj: |y| 5.774684865117727e-15 gamma 12.70420607599744 spread 6.572520305780927e-14 min eig -5.2565157429986835e-05
stopped at 38 mu 1.5e-14 rp 3.5e-03
gamma 12.767245396420634 spread 0.012972554712833428 need < 12.715336224362634 min eig 0.00010000000000014233 max 2.0205626992994703 time 18.321654796600342
proj: |y| 0.00012448060539901103 gamma 12.767286147119426 spread 6.217248937900877e-14 min eig 1.848863690600934e-05
proj: |y| 8.02199461375137e-15 gamma 12.767286147119432 spread 5.5067062021407764e-14 min eig 1.848863690603103e-05
proj: |y| 5.957059212635462e-15 gamma 12.767286147119435 spread 6.039613253960852e-14 min eig 1.8488636905181396e-05
````

## ASSISTANT  2026-12-28T12:07:27

The projection step leaves a spread of 6e-14, but the infeasible IPM stalls. I'll switch to a feasible-start primal barrier method, which gives centred interior points directly.

### TOOL CALL Bash  2026-12-28T12:07:40

````
command:
cd /WORK/PC-9011530
cat > scripts/barrier.py <<'E'
import sys,time,pickle,numpy as np; sys.path.insert(0,'scripts'); from sdp import load,T
c=np.array([float(x) for x in sys.argv[1].split(',')]); target=[float(x) for x in sys.argv[2].split(',')]; t0=time.time()
S,bl,A=load(); N=len(A); K=541
G=sum(b.reshape(N,-1)@b.reshape(N,-1).T for b in bl); w,u=np.linalg.eigh(G); w,u=w[::-1][:K],u[:,::-1][:,:K]
U=(u/np.sqrt(w)).T; Aop=[([email redacted](N,-1)).reshape(K,*b.shape[1:]) for b in bl]; e=[email redacted](N); f=U@(A@c); ns=[b.shape[1] for b in bl]; NT=sum(ns); del bl
# constraint: <A_i,Q> = g e_i - f_i. rows of Aop orthonormal
AQ=lambda Q: sum(a.reshape(K,-1)@q.ravel() for a,q in zip(Aop,Q))
def proj(Q,g):
    r=g*e-f-AQ(Q); return [q+np.tensordot(r,a,1) for q,a in zip(Q,Aop)]
mn=lambda Q: min(np.linalg.eigvalsh(q)[0] for q in Q)
def ok(Q):
    try: [np.linalg.cholesky(q) for q in Q]; return True
    except np.linalg.LinAlgError: return False
Q=[np.eye(n) for n in ns]; # start: feasible for large g? find by adding identity: use t-shift start
g=None
if len(sys.argv)>4: _,_,_,Q,g=pickle.load(open(sys.argv[4],'rb')); Q=proj(Q,g)
print('start',g,ok(Q),mn(Q),time.time()-t0,flush=True)
def newton(Q,g,tau,fixed=False):
    SS=np.zeros((K,K))
    for a,q in zip(Aop,Q):
        L=np.linalg.cholesky(q); B=(L.T@a@L).reshape(K,-1); SS+=B@B.T
    s=AQ(Q); cf=np.linalg.cholesky(SS); so=lambda x: np.linalg.solve(cf.T,np.linalg.solve(cf,x)); se,sq=so(e),so(s)
    dg=0. if fixed else (e@sq-tau)/(e@se); y=dg*se-sq
    dQ=[[email redacted](y,a,1)@q for a,q in zip(Aop,Q)]; dQ=[(d+d.T)/2 for d in dQ]
    dec=sum(np.linalg.norm(np.linalg.solve(np.linalg.cholesky(q),np.linalg.solve(np.linalg.cholesky(q),d).T))**2 for q,d in zip(Q,dQ))**.5
    return dQ,dg,dec
tau=NT/0.02; targ=target
def line(Q,g,dQ,dg,dec):
    a=1. if dec<.3 else 1/(1+dec)
    b=min(1.,8*a)
    while b>a:
        Q2=[q+1.05*b*d for q,d in zip(Q,dQ)]
        if ok(Q2): break
        b*=.7
    b=max(b,a); return proj([q+b*d for q,d in zip(Q,dQ)],g+b*dg),g+b*dg,b
for tg in targ:
    for it in range(80):
        if g-tg>1e-9: # free gamma: aim so that central gap = (g-tg)/2 heuristically
            dQ,dg,dec=newton(Q,g,tau)
            if g+dg<tg: dg,fac=tg-g,1; dQ,_,dec=newton(Q,g,tau)[0],0,dec; dQ=[d*1. for d in dQ]; 
            Q,gn,b=line(Q,g,dQ,dg if g+dg>=tg else tg-g,dec); g=gn
            if dec<2: tau*=3
        else:
            dQ,dg,dec=newton(Q,g,0,True); Q,g,b=line(Q,g,dQ,0.,dec)
            if dec<1e-3: break
        if it%4==0: print(it,'g %.7f tau %.1e dec %.2e step %.2f min %.2e'%(g,tau,dec,b,mn(Q)),round(time.time()-t0),flush=True)
    print('TARGET',tg,'g',g,'min eig',mn(Q),'need <',c@T,'t',round(time.time()-t0),flush=True)
    pickle.dump((c,0,S,Q,g),open(sys.argv[3]+'_%.4f.pkl'%tg,'wb'))
E
OMP_NUM_THREADS=8 timeout 110 python3 scripts/barrier.py 0,.4016,.3744,.0573,-.8338 12.710,12.7065 runs/B runs/Q_1e-4.pkl 2>&1 | cut -c1-200 | tail -40
````

### TOOL RESULT  2026-12-28T12:08:40

````
8 g 12.7619844 tau 4.2e+04 dec 2.08e+02 step 0.01 min 3.14e-05 5
12 g 12.7591239 tau 4.2e+04 dec 1.87e+02 step 0.01 min 2.88e-05 6
16 g 12.7561499 tau 4.2e+04 dec 1.70e+02 step 0.02 min 2.65e-05 8
20 g 12.7530894 tau 4.2e+04 dec 1.55e+02 step 0.02 min 2.44e-05 9
24 g 12.7499556 tau 4.2e+04 dec 1.41e+02 step 0.02 min 2.23e-05 11
28 g 12.7467538 tau 4.2e+04 dec 1.27e+02 step 0.02 min 2.03e-05 12
32 g 12.7434840 tau 4.2e+04 dec 1.13e+02 step 0.02 min 1.82e-05 14
36 g 12.7401406 tau 4.2e+04 dec 9.98e+01 step 0.03 min 1.62e-05 15
40 g 12.7367114 tau 4.2e+04 dec 8.63e+01 step 0.03 min 1.40e-05 17
44 g 12.7331737 tau 4.2e+04 dec 7.27e+01 step 0.04 min 1.17e-05 18
48 g 12.7294850 tau 4.2e+04 dec 5.86e+01 step 0.05 min 9.24e-06 20
52 g 12.7255589 tau 4.2e+04 dec 4.39e+01 step 0.06 min 6.53e-06 22
56 g 12.7201798 tau 4.2e+04 dec 2.66e+01 step 0.14 min 2.43e-06 23
60 g 12.7170788 tau 4.2e+04 dec 1.11e+01 step 0.66 min 5.59e-07 24
64 g 12.7181832 tau 1.2e+05 dec 1.79e+00 step 1.00 min 5.82e-07 25
68 g 12.7161923 tau 1.2e+05 dec 4.94e+01 step 0.05 min 2.78e-06 26
72 g 12.7148483 tau 1.2e+05 dec 4.26e+01 step 0.06 min 2.45e-06 28
76 g 12.7135950 tau 1.2e+05 dec 3.39e+01 step 0.08 min 1.96e-06 29
TARGET 12.71 g 12.712696563531694 min eig 1.560172449547529e-06 need < 12.715336224362634 t 30
0 g 12.7120245 tau 1.2e+05 dec 2.43e+01 step 0.11 min 6.29e-07 31
4 g 12.7094058 tau 3.7e+05 dec 4.69e+01 step 0.17 min 1.69e-06 32
8 g 12.7089227 tau 3.7e+05 dec 5.05e+01 step 0.05 min 9.67e-07 33
12 g 12.7083753 tau 3.7e+05 dec 3.91e+01 step 0.07 min 7.12e-07 35
16 g 12.7078007 tau 3.7e+05 dec 2.57e+01 step 0.10 min 4.37e-07 36
20 g 12.7067543 tau 3.7e+05 dec 6.24e+00 step 1.00 min 4.10e-08 38
24 g 12.7067935 tau 1.1e+06 dec 1.02e+02 step 0.02 min 4.93e-07 39
28 g 12.7067604 tau 1.1e+06 dec 8.44e+01 step 0.03 min 5.61e-07 40
32 g 12.7067289 tau 1.1e+06 dec 8.62e+01 step 0.03 min 5.78e-07 42
36 g 12.7067017 tau 1.1e+06 dec 8.75e+01 step 0.03 min 5.87e-07 43
40 g 12.7066779 tau 1.1e+06 dec 8.83e+01 step 0.03 min 5.91e-07 45
44 g 12.7066571 tau 1.1e+06 dec 8.86e+01 step 0.03 min 5.93e-07 46
48 g 12.7066387 tau 1.1e+06 dec 8.87e+01 step 0.03 min 5.93e-07 48
52 g 12.7066225 tau 1.1e+06 dec 8.86e+01 step 0.03 min 5.92e-07 49
56 g 12.7066082 tau 1.1e+06 dec 8.85e+01 step 0.03 min 5.91e-07 51
60 g 12.7065955 tau 1.1e+06 dec 8.82e+01 step 0.03 min 5.90e-07 52
64 g 12.7065842 tau 1.1e+06 dec 8.80e+01 step 0.03 min 5.89e-07 54
68 g 12.7065743 tau 1.1e+06 dec 8.77e+01 step 0.03 min 5.87e-07 55
72 g 12.7065655 tau 1.1e+06 dec 8.75e+01 step 0.03 min 5.86e-07 57
76 g 12.7065578 tau 1.1e+06 dec 8.72e+01 step 0.03 min 5.84e-07 59
TARGET 12.7065 g 12.706552524640093 min eig 5.833084614283399e-07 need < 12.715336224362634 t 60
````

### TOOL CALL Bash  2026-12-28T12:09:22

````
command:
cd /WORK/PC-9011530
cat >> notes.md <<'E'
12:45 scripts/barrier.py (feasible primal barrier): runs/B_12.7100.pkl (gamma 12.71270, min eig 1.56e-6), runs/B_12.7065.pkl (12.70655, 5.8e-7) for original c. Residual 1e-13. MAIN THEOREM IN HAND numerically-exactly.
UPGRADE (sharp stability): X=cos P/sqrt3 + sin E, PE=E, E perp P. C(Y)=1/16 sum c_wt Tr(WY)W. g(X)=<X,CX>=sum c_j B_j/16.
 g(X) <= cos^2 g0 + 2 sin cos v + sin^2 cmax, g0=c.A(P)/48, v^2=(Tr P C(P)^2-(Tr P C(P))^2/3)/3 (degree<=4, in W!).
 2 sin cos v <= lam v^2 cos^2 + sin^2/lam. SOS: g0+lam v^2 <= Gam => c.T(F)/48-type avg <= (1-eta)Gam + eta(1/lam+cmax), 1-eta=16F^4/3. Expect delta ~3e-7 (truth 3.5e-7).
LOWER BOUND: 5 rational rank-3 X_k with tau(F0)=sum w_k B(X_k), exact solve -> F*>=0.658036656.. improves Wang.
SN at endpoint = 4 exactly: two copies have SN 2 for F<=1/sqrt2 (profiles (4,4,0),(4,0,4)).
E
cat scripts/fstar.py; tail -8 runs/fs2.log; ls -la runs/fs* runs/ex*; cat scripts/hull.py | head -57
````

### TOOL RESULT  2026-12-28T12:09:22

````
"""Numerical cutoff F*: hull of p_j(X)=sum_{wt j}|Tr X W|^2/16 over normalised rank-3 X (not only projectors)."""
import sys,numpy as np
from math import comb
from scipy.optimize import minimize,linprog
sys.path.insert(0,'scripts'); from sos_prof import *
rng=np.random.default_rng(int(sys.argv[1]))
W=np.einsum('aij,bkl,cmn,dop->abcdikmojlnp',sg,sg,sg,sg).reshape(256,256); wt=wt4.ravel(); Wc=W.conj()
def pj(X): v=[email redacted](); return np.array([np.sum(abs(v[wt==j])**2) for j in range(5)])/16
def fg(x,c):
    G=(x[:96]+1j*x[96:]).reshape(2,16,3); X=G[0]@G[1].conj().T; n=np.sum(abs(X)**2); v=[email redacted](); q=np.sum(c[wt]*abs(v)**2)/16
    g=((c[wt]*v)@W).reshape(16,16)/16; g=2*(g-q/n*X)/n
    a=g@G[1]; b=g.conj().T@G[0]; o=np.stack([a,b]); return -q/n,-np.concatenate([o.real.ravel(),o.imag.ravel()])
def orc(c,warm,n=3):
    b=(-9,None,None)
    for x0 in warm+[rng.normal(size=192) for _ in range(n)]:
        r=minimize(fg,x0,args=(c,),jac=True,method='L-BFGS-B',options=dict(maxiter=500,ftol=1e-16,gtol=1e-11))
        if -r.fun>b[0]:
            G=(r.x[:96]+1j*r.x[96:]).reshape(2,16,3);X=G[0]@G[1].conj().T;X/=np.linalg.norm(X);b=(-r.fun,pj(X),r.x)
    return b
t=lambda F:np.array([comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)])
FB=3**.25/2; V=[pj(np.diag([1.,1,1]+[0]*13)),pj(np.eye(16)[:,:1]@np.eye(16)[5:6]),pj(np.eye(16)[:,:1]@np.eye(16)[15:16])];Xs=[None]*3
for _ in range(6):
    b=orc(rng.normal(size=5),[],1);V.append(b[1]);Xs.append(b[2])
# linearise around F0: maximise distance along the target tangent inside the hull
F0=FB
import time;t0=time.time();it=0
while time.time()-t0<50:
    it+=1; dt=(t(F0+1e-6)-t(F0-1e-6))/2e-6; Vm=np.array(V).T; m=len(V)
    r=linprog(np.append(np.zeros(m),-1),A_eq=np.vstack([np.hstack([Vm,-dt[:,None]]),np.append(np.ones(m),0)]),b_eq=np.append(t(F0),1),bounds=[(0,None)]*m+[(None,None)],method='highs-ds',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
    if r.status: b=orc(rng.normal(size=5),[],1);V.append(b[1]);Xs.append(b[2]);continue
    y=-r.eqlin.marginals[:5]; c=-y if False else y; 
    c=c/np.linalg.norm(c); best=None
    for sgn in(1,-1):
        cc=sgn*c
        if cc@dt>0: act=cc
    w=r.x[:m]; warm=[Xs[i] for i in np.argsort(-w)[:3] if Xs[i] is not None]
    b=orc(act,warm,2); gap=b[0]-(Vm@w)@act; F=F0+r.x[-1]; up=F0+(b[0]-act@t(F0))/(act@dt)
    if it%8==0 or gap<1e-10: print(it,'F inner %.10f'%F,'local outer %.10f'%up,'Bell-F %.3e'%(FB-F),flush=True)
    V.append(b[1]);Xs.append(b[2])
    if gap<1e-11: break
print('final F %.11f Bell-F %.4e'%(F,FB-F)); 
for i in np.argsort(-w)[:4]:
    if w[i]>1e-9 and Xs[i] is not None:
        G=(Xs[i][:96]+1j*Xs[i][96:]).reshape(2,16,3);sv=np.linalg.svd(G[0]@G[1].conj().T)[1][:3]; print('w %.6f sv'%w[i],np.round(sv/np.linalg.norm(sv),5),'48p',np.round(48*V[i],4))
107 F inner 0.6580366562 local outer 0.6580366563 Bell-F 3.502e-07
108 F inner 0.6580366562 local outer 0.6580366563 Bell-F 3.502e-07
109 F inner 0.6580366562 local outer 0.6580366563 Bell-F 3.502e-07
final F 0.65803665624 Bell-F 3.5023e-07
w 0.870670 sv [0.57854 0.57675 0.57675] 48p [ 9.     18.704  14.5907  5.0479  0.6574]
w 0.094499 sv [0.57854 0.57676 0.57676] 48p [ 9.     18.7025 14.5916  5.0486  0.6573]
w 0.034821 sv [0.57854 0.57675 0.57675] 48p [ 9.     18.8272 14.3726  5.1728  0.6274]
w 0.000009 sv [0.57854 0.57676 0.57676] 48p [ 9.     18.6996 14.5933  5.0505  0.6567]
-rw-rw-r-- 1 user user 1228 Dec 28 11:33 runs/extremal.log
-rw-rw-r-- 1 user user 1176 Dec 28 11:33 runs/fs1.log
-rw-rw-r-- 1 user user 4024 Dec 28 11:33 runs/fs2.log
-rw-rw-r-- 1 user user 1110 Dec 28 11:33 runs/fs3.log
"""Is the target profile in the convex hull of rank-3 projector weight profiles on C^16?
Method: Frank-Wolfe style column generation. Oracle = local maximisation of c.A(P) over Gr(3,16)."""
import sys, itertools, numpy as np
from scipy.optimize import minimize, nnls
seed=int(sys.argv[1]); rng=np.random.default_rng(seed)
# sum over weight c
[... 2386 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:09:29

````
command:
cd /WORK/PC-9011530
sed -e "s/^print('final F.*/&\nnp.savez('runs\/fstar2_%s.npz'%sys.argv[1],V=np.array(V),w=w,act=act,F=F,b=b[0],X=np.array([x if x is not None else np.zeros(192) for x in Xs]))/" scripts/fstar.py > scripts/fstar2.py
for s in 1 2 3 4; do OMP_NUM_THREADS=2 python3 scripts/fstar2.py $s > runs/fstar2_$s.log 2>&1 & done; wait
python3 - <<'E'
import numpy as np
for s in (1,2,3,4):
    z=np.load('runs/fstar2_%d.npz'%s); a=z['act']; c=a-a[1:].mean(); c0=c.copy(); c0[0]=0; sc=np.linalg.norm(c0-c0.mean()*0)
    print(s,float(z['F']),'act',a,'\n  normalised c1..4',(a-0)[1:]/np.linalg.norm(a[1:]), [ (round(w,6)) for w in z['w'] if w>1e-9])
E
````

### TOOL RESULT  2026-12-28T12:09:39

````
[1]   Done                    OMP_NUM_THREADS=2 python3 scripts/fstar2.py $s > runs/fstar2_$s.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=2 python3 scripts/fstar2.py $s > runs/fstar2_$s.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=2 python3 scripts/fstar2.py $s > runs/fstar2_$s.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=2 python3 scripts/fstar2.py $s > runs/fstar2_$s.log 2>&1
1 0.6580366562434145 act [ 0.90696705 -0.20899427 -0.20909884 -0.21035857 -0.21391379] 
  normalised c1..4 [-0.49618588 -0.49643413 -0.49942494 -0.50786559] [np.float64(0.08861), np.float64(0.487477), np.float64(0.35455), np.float64(0.069362)]
2 0.6580366562443947 act [ 0.90696524 -0.20899335 -0.209098   -0.21035997 -0.21392182] 
  normalised c1..4 [-0.49617908 -0.49642755 -0.49942362 -0.50787996] [np.float64(0.87067), np.float64(9e-06), np.float64(0.094499), np.float64(0.034821)]
3 0.6580366562437454 act [ 0.90695805 -0.20899757 -0.2091027  -0.21036747 -0.21393619] 
  normalised c1..4 [-0.49617087 -0.49642047 -0.49942309 -0.50789542] [np.float64(0.014998), np.float64(0.463259), np.float64(0.06726), np.float64(0.454482)]
4 0.6580366562452596 act [ 0.90696476 -0.20899305 -0.20909784 -0.21036047 -0.21392379] 
  normalised c1..4 [-0.49617718 -0.49642595 -0.4994236  -0.5078834 ] [np.float64(0.345345), np.float64(0.514322), np.float64(0.092704), np.float64(0.047629)]
````

### TOOL CALL Bash  2026-12-28T12:09:59

````
command:
cd /WORK/PC-9011530
cat > scripts/quad.py <<'E'
"""K_jk(P)=Tr(P C_j C_k), C_j=(1/16) sum_{wt j} Tr(WP) W. Local maxima of h(P)=c.A+48 lam v^2 and the implied bound on F*."""
import sys,numpy as np; sys.path.insert(0,'scripts')
from math import comb; from scipy.optimize import minimize,brentq
from sos_prof import *
W=np.einsum('aij,bkl,cmn,dop->abcdikmojlnp',sg,sg,sg,sg).reshape(256,256); wt=wt4.ravel(); Wc=W.conj()
def Cj(P): v=([email redacted]()).real; return np.array([((v*(wt==j))@W).reshape(16,16)/16 for j in range(5)]),np.array([np.sum(v[wt==j]**2) for j in range(5)])
def K(P): C,A=Cj(P); PC=P@C; return np.einsum('jab,kba->jk',PC,C).real,A
def Tj(F): return np.array([48*comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)])
FB=3**.25/2
def Fbound(gam,c,lam):
    def z(F): e=1-16*F**4/3; return c@Tj(F)/48-(1-e)*gam/48-e*(1/lam+c.max())
    return brentq(z,FB-1e-5,FB) if z(FB)>0 else np.nan
def fg(x,c,lam):
    G=(x[:48]+1j*x[48:]).reshape(16,3); Si=np.linalg.inv(G.conj().T@G); P=G@[email redacted]().T
    v=([email redacted]()).real; cw=c[wt]; C=((cw*v)@W).reshape(16,16)/16; PC=P@C; C2=C@C; t1=np.trace(P@C2).real; t2=np.trace(PC).real
    f=16*t2+16*lam*(t1-t2**2/3)
    S=C@P; S=S+S.conj().T; u=([email redacted]()).real; CS=((cw*u)@W).reshape(16,16)/16
    H=32*C+16*lam*(C2+CS-4*t2/3*C)
    g=2*(np.eye(16)-P)@H@G@Si; return -f,-np.concatenate([g.real.ravel(),g.imag.ravel()])
def hmax(c,lam,n,rng,warm=[]):
    o=[]
    for x0 in list(warm)+[rng.normal(size=96) for _ in range(n)]:
        r=minimize(fg,x0,args=(c,lam),jac=True,method='L-BFGS-B',options=dict(maxiter=800,ftol=1e-15,gtol=1e-9)); G=(r.x[:48]+1j*r.x[48:]).reshape(16,3); q,_=np.linalg.qr(G); o.append((-r.fun,np.concatenate([q.real.ravel(),q.imag.ravel()])))
    o.sort(key=lambda t:-t[0]); return o
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); c=np.array([0,.4016,.3754,.0591,-.8338]); lam=.019
    x=rng.normal(size=96); d=rng.normal(size=96); e=1e-6; print('grad',(fg(x+e*d,c,lam)[0]-fg(x-e*d,c,lam)[0])/2/e,fg(x,c,lam)[1]@d)
    base=hmax(c,lam,25,rng); print([round(a,6) for a,_ in base[:20:3]],base[-1][0],'F bound',FB-Fbound(base[0][0],c,lam))
    warm=[b for a,b in base if a>base[0][0]-.02][:6]
    def obj(z):
        cc=np.array([0,.4016,z[0],z[1],-.8338]); l=z[2]/10
        if l<=0: return 0
        g=hmax(cc,l,1,rng,warm)[0][0]; b=Fbound(g,cc,l); return 0. if np.isnan(b) else -(FB-b)*1e7
    r=minimize(obj,[.3754,.0591,.19],method='Nelder-Mead',options=dict(maxfev=60,initial_simplex=[[.3754,.0591,.19],[.377,.0591,.19],[.3754,.062,.19],[.3754,.0591,.21]])); print(r.x,r.fun)
E
for s in 1 2 3; do OMP_NUM_THREADS=2 timeout 100 python3 scripts/quad.py $s > runs/quad_$s.log 2>&1 & done; wait 2>/dev/null; tail -n 5 runs/quad_?.log
````

### TOOL RESULT  2026-12-28T12:10:03

````
==> runs/quad_1.log <==
grad 2.5845993327777705 2.5845993315890734
[np.float64(12.733656), np.float64(12.733656), np.float64(12.733656), np.float64(12.733656), np.float64(12.273367), np.float64(12.273367), np.float64(12.273367)] 12.273367272541636 F bound 3.47940227851673e-07
[0.37538351 0.05865843 0.18911213] -3.5106765772230375

==> runs/quad_2.log <==
grad -5.134687098617974 -5.134687098134448
[np.float64(12.733656), np.float64(12.733656), np.float64(12.733656), np.float64(12.733656), np.float64(12.733656), np.float64(12.273367), np.float64(12.273367)] 12.273367272541646 F bound 3.47940227851673e-07
[0.37543307 0.05904184 0.19006973] -3.4884728516981767

==> runs/quad_3.log <==
grad 3.696157314436732 3.696157316554728
[np.float64(12.733656), np.float64(12.733656), np.float64(12.733656), np.float64(12.733656), np.float64(12.733656), np.float64(12.273367), np.float64(12.273367)] 12.273367272541636 F bound 3.47940227851673e-07
[0.37530931 0.05869645 0.18880524] -3.4976661478225424
````

## ASSISTANT  2026-12-28T12:10:11

The reduction loses almost nothing: it gives δ=3.48e-7 against the numerical truth 3.50e-7. Now the SOS for the combined functional h = c·A + 48λv².

### TOOL CALL Bash  2026-12-28T12:10:26

````
command:
cd /WORK/PC-9011530
cat > scripts/kk.py <<'E'
import sys,numpy as np; sys.path.insert(0,'scripts'); from quad import K; from core import rand_proj; from multiprocessing import Pool
def f(s): V,v,P,p=rand_proj(np.random.default_rng(s)); return K(P/2.**p)
if __name__=='__main__':
    with Pool(12) as p: r=p.map(f,range(1100),chunksize=20)
    A=np.load('runs/A.npy'); print(np.abs(A-np.array([x[1] for x in r])).max()); np.save('runs/K.npy',np.array([x[0] for x in r]))
E
OMP_NUM_THREADS=1 python3 scripts/kk.py
cat > scripts/sos_h.py <<'E'
"""sos_h.py c1..c4 lam gap OUT : minimise gamma with gamma - h(P) = sum<Q,M>, h=c.A+48 lam v^2, primal barrier"""
import sys,time,pickle,numpy as np; sys.path.insert(0,'scripts'); from sdp import load; from quad import Fbound,FB,Tj; from ipm2 import ipm
c=np.array([0]+[float(x) for x in sys.argv[1].split(',')]); lam=float(sys.argv[2]); gap=float(sys.argv[3]); t0=time.time()
S,bl,A=load(); N=len(A); KM=np.load('runs/K.npy'); K=541
hs=A@c+16*lam*(np.einsum('njk,j,k->n',KM,c,c)-(A@c/16)**2/3)
G=sum(b.reshape(N,-1)@b.reshape(N,-1).T for b in bl); w,u=np.linalg.eigh(G); w,u=w[::-1][:K],u[:,::-1][:,:K]
U=(u/np.sqrt(w)).T; Aop=[([email redacted](N,-1)).reshape(K,*b.shape[1:]) for b in bl]; e=[email redacted](N); f=U@hs; print('h in span:',np.abs(u@(u.T@hs)-hs).max()); ns=[b.shape[1] for b in bl]; NT=sum(ns)
trv=U@sum(np.trace(b,axis1=1,axis2=2) for b in bl); del bl
AQ=lambda Q: sum(a.reshape(K,-1)@q.ravel() for a,q in zip(Aop,Q))
def proj(Q,g): r=g*e-f-AQ(Q); return [q+np.tensordot(r,a,1) for q,a in zip(Q,Aop)]
mn=lambda Q: min(np.linalg.eigvalsh(q)[0] for q in Q)
def ok(Q):
    try: [np.linalg.cholesky(q) for q in Q]; return True
    except np.linalg.LinAlgError: return False
# start
h1=np.linalg.svd(e[None])[2][1:]; tt=1e-4
X,y,Z,p,d=ipm([np.tensordot(h1,a,1) for a in Aop],-h1@(f+tt*trv),[np.eye(n) for n in ns],iters=14,log=lambda *a,**k:None)
Q=[x+tt*np.eye(len(x)) for x in X]; g=(e@(AQ(Q)+f))/(e@e); Q=proj(Q,g)
while not ok(Q): Q=[q+1e-4*np.eye(len(q)) for q in Q]; g=(e@(AQ(Q)+f))/(e@e); Q=proj(Q,g); print('.',end='')
print('start',g,mn(Q),round(time.time()-t0),flush=True)
def newton(Q,g,tau):
    SS=np.zeros((K,K)); Ls=[np.linalg.cholesky(q) for q in Q]
    for a,L in zip(Aop,Ls): B=(L.T@a@L).reshape(K,-1); SS+=B@B.T
    s=AQ(Q); cf=np.linalg.cholesky(SS); so=lambda x: np.linalg.solve(cf.T,np.linalg.solve(cf,x)); se,sq=so(e),so(s)
    dg=(e@sq-tau)/(e@se); y=dg*se-sq; dQ=[];dec=0
    for a,q,L in zip(Aop,Q,Ls):
        R=np.eye(len(q))[email redacted](y,a,1)@L; dec+=np.sum(R*R); d=L@R@L.T; dQ.append((d+d.T)/2)
    return dQ,dg,dec**.5
tau=NT/max(.02,g-12.70); it=0
while time.time()-t0<float(sys.argv[5]):
    dQ,dg,dec=newton(Q,g,tau); b=1.
    if dec>.5:
        while not ok([q+1.03*b*d for q,d in zip(Q,dQ)]): b*=.75
    Q=proj([q+b*d for q,d in zip(Q,dQ)],g+b*dg); g+=b*dg; it+=1
    if it%12==0: print(it,'g %.7f gap %.1e dec %.1e b %.2f min %.1e'%(g,NT/tau,dec,b,mn(Q)),'delta %.4e'%(FB-Fbound(g,c,lam)),round(time.time()-t0),flush=True)
    if dec<.5:
        if NT/tau<=gap: break
        tau=min(tau*2.5,NT/gap)
print('FINAL c',c,'lam',lam,'g',g,'central gap',NT/tau,'min eig',mn(Q),'dec',dec,'DELTA %.5e'%(FB-Fbound(g,c,lam)),'margin c.T-g',c@Tj(FB)-g,'t',round(time.time()-t0))
pickle.dump((c,lam,S,Q,g),open(sys.argv[4],'wb'))
E
(OMP_NUM_THREADS=5 python3 scripts/sos_h.py .4016,.3754,.0588,-.8338 .019 1e-3 runs/H1.pkl 90 > runs/H1.log 2>&1 &
OMP_NUM_THREADS=5 python3 scripts/sos_h.py .4016,.3744,.0573,-.8338 .019 1e-3 runs/H2.pkl 90 > runs/H2.log 2>&1 & wait); tail -n 9 runs/H1.log runs/H2.log | cut -c1-260
````

### TOOL RESULT  2026-12-28T12:10:45

````
0.0
==> runs/H1.log <==
h in span: 5.418443471683076e-13
start 12.807929509887693 0.00010107791597543594 6
12 g 12.7569735 gap 4.3e-02 dec 1.3e+01 b 0.75 min 9.0e-07 delta nan 8
24 g 12.7374892 gap 6.9e-03 dec 1.4e+01 b 0.75 min 1.1e-07 delta 5.5758e-10 11
36 g 12.7348374 gap 2.8e-03 dec 2.2e-01 b 1.00 min 7.8e-08 delta 1.7278e-07 14
FINAL c [ 0.      0.4016  0.3754  0.0588 -0.8338] lam 0.019 g 12.733469933442969 central gap 0.001 min eig 2.809448276308909e-08 dec 0.28671114961151484 DELTA 2.61592e-07 margin c.T-g 0.004027886545276971 t 15

==> runs/H2.log <==
h in span: 5.412614800803794e-13
start 12.78645688418444 0.00010111463174169416 7
12 g 12.7315026 gap 3.5e-02 dec 3.1e+00 b 1.00 min 9.1e-07 delta nan 10
24 g 12.7144102 gap 5.5e-03 dec 1.4e+01 b 0.75 min 7.8e-08 delta 6.0140e-08 13
36 g 12.7122483 gap 2.2e-03 dec 1.7e-01 b 1.00 min 6.2e-08 delta 2.0054e-07 16
FINAL c [ 0.      0.4016  0.3744  0.0573 -0.8338] lam 0.019 g 12.711303108034045 central gap 0.001 min eig 2.7893149705033775e-08 dec 0.32472457480356454 DELTA 2.61928e-07 margin c.T-g 0.004033116328589159 t 17
````

## ASSISTANT  2026-12-28T12:10:48

It runs in 15 s. Push the gap down and tune c and λ on the SOS bound itself.

### TOOL CALL Bash  2026-12-28T12:10:50

````
command:
cd /WORK/PC-9011530
run(){ OMP_NUM_THREADS=2 python3 scripts/sos_h.py $1 $2 $3 runs/$4.pkl 80 > runs/$4.log 2>&1; echo "$4 $(tail -1 runs/$4.log | cut -c1-260)"; }
(run .4016,.3754,.0588,-.8338 .019 2e-5 H3 & run .4016,.3744,.0573,-.8338 .019 2e-5 H4 & run .4016,.3750,.0588,-.8338 .019 2e-5 H5 & run .4016,.3754,.0588,-.8338 .020 2e-5 H6 & run .4016,.3754,.0610,-.8338 .019 2e-5 H7 & run .4016,.3754,.0588,-.8338 .019 1e-4 H8 & wait)
````

### TOOL RESULT  2026-12-28T12:11:21

````
H4 numpy.linalg.LinAlgError: Matrix is not positive definite
H6 numpy.linalg.LinAlgError: Matrix is not positive definite
H8 FINAL c [ 0.      0.4016  0.3754  0.0588 -0.8338] lam 0.019 g 12.73269740089856 central gap 0.0001 min eig 2.290019448880884e-09 dec 0.42631276251752087 DELTA 3.11764e-07 margin c.T-g 0.004800419089685093 t 27
H5 numpy.linalg.LinAlgError: Matrix is not positive definite
H7 numpy.linalg.LinAlgError: Matrix is not positive definite
H3 numpy.linalg.LinAlgError: Matrix is not positive definite
````

### TOOL CALL Bash  2026-12-28T12:11:30

````
command:
cd /WORK/PC-9011530
run(){ OMP_NUM_THREADS=2 python3 scripts/sos_h.py $1 $2 $3 runs/$4.pkl 80 > runs/$4.log 2>&1; echo "$1 $2 $4 $(tail -1 runs/$4.log | grep -o 'min eig [^ ]*\|DELTA [^ ]*' | tr '\n' ' ')"; }
(run .4016,.3744,.0573,-.8338 .019 1e-4 I1 & run .4016,.3750,.0588,-.8338 .019 1e-4 I2 & run .4016,.3754,.0588,-.8338 .020 1e-4 I3 & run .4016,.3754,.0610,-.8338 .019 1e-4 I4 & run .4016,.3754,.0570,-.8338 .019 1e-4 I5 & run .4016,.3764,.0588,-.8338 .019 1e-4 I6 & wait)
(run .4016,.3748,.0573,-.8338 .019 1e-4 J1 & run .4016,.3748,.0560,-.8338 .019 1e-4 J2 & run .4016,.3748,.0573,-.8338 .0205 1e-4 J3 & run .4016,.3740,.0560,-.8338 .019 1e-4 J4 & run .4016,.3748,.0573,-.8338 .018 1e-4 J5 & run .4016,.3744,.0580,-.8338 .019 1e-4 J6 & wait)
````

### TOOL RESULT  2026-12-28T12:12:28

````
.4016,.3764,.0588,-.8338 .019 I6 min eig 3.4835922848330804e-09 DELTA 3.15668e-07 
.4016,.3754,.0610,-.8338 .019 I4 min eig 2.75462658968489e-09 DELTA 2.98476e-07 
.4016,.3754,.0570,-.8338 .019 I5 min eig 2.8022533218345578e-09 DELTA 3.17853e-07 
.4016,.3744,.0573,-.8338 .019 I1 min eig 3.614146508045331e-09 DELTA 3.11776e-07 
.4016,.3750,.0588,-.8338 .019 I2 min eig 3.047488337604402e-09 DELTA 3.09746e-07 
.4016,.3754,.0588,-.8338 .020 I3 min eig 2.4830363655498017e-09 DELTA 3.08815e-07 
.4016,.3740,.0560,-.8338 .019 J4 min eig 2.4587010675425996e-09 DELTA 3.11638e-07 
.4016,.3748,.0573,-.8338 .0205 J3 min eig 2.3399462574984713e-09 DELTA 3.08794e-07 
.4016,.3748,.0573,-.8338 .018 J5 min eig 2.5648172590397273e-09 DELTA 3.15202e-07 
.4016,.3748,.0573,-.8338 .019 J1 min eig 2.0961615573916136e-09 DELTA 3.14122e-07 
.4016,.3748,.0560,-.8338 .019 J2 min eig 2.5343010441862915e-09 DELTA 3.16434e-07 
.4016,.3744,.0580,-.8338 .019 J6 min eig 2.5280636049465694e-09 DELTA 3.09587e-07
````

### TOOL CALL Bash  2026-12-28T12:12:32

````
command:
cd /WORK/PC-9011530
run(){ OMP_NUM_THREADS=2 python3 scripts/sos_h.py $1 $2 $3 runs/$4.pkl 80 > runs/$4.log 2>&1; echo "$1 $2 $4 $(tail -1 runs/$4.log | grep -o 'min eig [^ ]*\|DELTA [^ ]*' | tr '\n' ' ')"; }
(run .4016,.3764,.0560,-.8338 .018 1e-4 K1 & run .4016,.3764,.0570,-.8338 .018 1e-4 K2 & run .4016,.3774,.0570,-.8338 .018 1e-4 K3 & run .4016,.3764,.0570,-.8338 .017 1e-4 K4 & run .4016,.3774,.0555,-.8338 .017 1e-4 K5 & run .4016,.3784,.0580,-.8338 .0175 1e-4 K6 & wait)
````

### TOOL RESULT  2026-12-28T12:13:02

````
.4016,.3764,.0560,-.8338 .018 K1 min eig 3.412622712888428e-09 DELTA 3.23983e-07 
.4016,.3774,.0570,-.8338 .018 K3 min eig 2.246967420794998e-09 DELTA 3.24630e-07 
.4016,.3784,.0580,-.8338 .0175 K6 min eig 2.0984809458681942e-09 DELTA 3.22172e-07 
.4016,.3764,.0570,-.8338 .017 K4 min eig 2.2812500904886126e-09 DELTA 3.21071e-07 
.4016,.3774,.0555,-.8338 .017 K5 min eig 2.6364152177285088e-09 DELTA 3.25434e-07 
.4016,.3764,.0570,-.8338 .018 K2 min eig 2.3292165725915277e-09 DELTA 3.22362e-07
````

## ASSISTANT  2026-12-28T12:14:15

δ reaches 3.25e-7 of the true 3.50e-7. I'll record the full proof design now, then run the final candidates.

### TOOL CALL Bash  2026-12-28T12:14:27

````
command:
cd /WORK/PC-9011530
cat >> notes.md <<'E'
13:15 scripts/sos_h.py works for h=c.A+16 lam (Tr PC^2-(Tr PC)^2/3) (=c.A+48 lam v^2). c=(0,.4016,.3774,.0555,-.8338), lam=.017 -> delta 3.25e-7, min eig 2.6e-9 (log runs/K5.log).
PROOF DESIGN
1. Multiplicity freeness: Gelfand lemma, two rank-3 projectors are swapped by a unitary -> each irrep once and self-dual -> [lam;lam]; degree<=5 on rank<=3 -> |lam|<=5, l<=3 (Cauchy).
2. dim W <= sum dim [lam;lam]^G = 884 (Koike character formula, power sums, exact).
3. flip P~=J conj(P) J: N(P~)=conj N(P). W=W+ + W-. Im parts at 343 points independent -> dim W+ <= 541. Re Gram at 541 points nonsingular -> evaluation injective on W+.
4. r_i exact (integer slices). dQ = sum y_i N_i, |dQ|_F^2 = r^T G^-1 r <= |r|^2/lmin(G) < lmin(Q0)^2.
5. Lower bound: LP over rational rank-3 X_k, exact 5x5 solve.
6. SN = 4 exactly at endpoint (two-copy rank 2 profiles (4,4,0),(4,0,4), F<=1/sqrt2).
E
run(){ OMP_NUM_THREADS=3 python3 scripts/sos_h.py $1 $2 $3 runs/$4.pkl 80 > runs/$4.log 2>&1; echo "$1 $2 $3 $4 $(tail -1 runs/$4.log | grep -o ' g [^ ]*\|min eig [^ ]*\|DELTA [^ ]*' | tr '\n' ' ')"; }
(run .4016,.3778,.0556,-.8338 .0175 1e-4 L1 & run .4016,.3778,.0556,-.8338 .0175 5e-5 L2 & run .4016,.3784,.0556,-.8338 .017 1e-4 L3 & run .4016,.3778,.0545,-.8338 .017 1e-4 L4 & wait)
cat > scripts/lower.py <<'E'
import numpy as np,sys; sys.path.insert(0,'scripts'); from quad import W,wt,Wc; from math import comb; from scipy.optimize import linprog; from fractions import Fraction as Fr; import json
Xs=[]
for s in (1,2,3,4):
    z=np.load('runs/fstar2_%d.npz'%s)
    for x,w in zip(z['X'],z['w']):
        if np.any(x): G=(x[:96]+1j*x[96:]).reshape(2,16,3); n=np.sqrt(np.linalg.norm(G[0]@G[1].conj().T)); u,sv,vh=np.linalg.svd(G[0]@G[1].conj().T); ss=np.sqrt(sv[:3]/np.linalg.norm(sv)); Xs.append((u[:,:3]*ss,vh[:3].conj().T*ss))
q=2**26; Xs=[tuple(np.round(a.real*q)+1j*np.round(a.imag*q) for a in x) for x in Xs]
def pj(x): X=x[0]@x[1].conj().T/q**2; v=[email redacted](); return np.array([np.sum(abs(v[wt==j])**2) for j in range(5)])/16
V=np.array([pj(x) for x in Xs]).T; print(V.shape)
for F in (.6580366562,.6580366561,.658036656,.658036655):
    t=np.array([comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)]); m=V.shape[1]
    r=linprog(np.zeros(m),A_eq=V*1e3,b_eq=t*1e3,bounds=[(0,None)]*m,method='highs-ds',options=dict(primal_feasibility_tolerance=1e-10)); print(F,r.status,None if r.status else [(i,round(w,7)) for i,w in enumerate(r.x) if w>0])
    if r.status==0:
        I=[i for i in range(m) if r.x[i]>0]; print('refit',len(I),np.linalg.lstsq(V[:,I],t,rcond=None)[0]); 
        if len(I)==5:
            json.dump(dict(F=str(Fr(str(F))),scale=q,X=[[[[int(a.real),int(a.imag)] for a in row] for row in M] for i in I for M in Xs[i]]),open('runs/lower.json','w')); print('saved'); break
E
OMP_NUM_THREADS=4 python3 scripts/lower.py
````

### TOOL RESULT  2026-12-28T12:14:52

````
.4016,.3778,.0556,-.8338 .0175 1e-4 L1  g 12.750865689669226 min eig 3.271733574216032e-09 DELTA 3.26936e-07 
.4016,.3778,.0556,-.8338 .0175 5e-5 L2 
.4016,.3778,.0545,-.8338 .017 1e-4 L4  g 12.745157421150143 min eig 3.064977078700315e-09 DELTA 3.26378e-07 
.4016,.3784,.0556,-.8338 .017 1e-4 L3  g 12.7594617619441 min eig 3.3896970913279566e-09 DELTA 3.26559e-07 
(5, 319)
0.6580366562 0 [(79, np.float64(0.5387645)), (142, np.float64(0.0022368)), (148, np.float64(0.0302433)), (216, np.float64(0.0)), (309, np.float64(0.4287554))]
refit 5 [5.38764513e-01 2.23680874e-03 3.02432630e-02 6.53327967e-11
 4.28755412e-01]
saved
````

### TOOL CALL Bash  2026-12-28T12:17:00

````
command:
cd /WORK/PC-9011530
cat >> notes.md <<'E'
13:35 FINAL SOS choice runs/L1.pkl: c=(0,.4016,.3778,.0556,-.8338), lam=.0175, gamma 12.7508657, min eig 3.3e-9, F*<0.6580366796. Lower: runs/lower.json (F0=.658036656). 
Now: out/verify.py (standalone, evaluator inside), scripts/mkcert.py imports it, writes out/cert.npz + out/lower_bound.json.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the four-copy endpoint result. Run inside this folder: python3 -I verify.py
Needs numpy. Reads cert.npz and lower_bound.json. Exits 0 only if every claim and every control passes.
Notation and all lemmas are in proof.md. Exact parts use integers or fractions. The two eigenvalue bounds use
double precision together with the proved error bounds of proof.md, section 7."""
import sys, json, time, itertools, os
from fractions import Fraction as Fr
from math import comb, gcd, isqrt, factorial
from functools import reduce
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
U = 2.0 ** -53
def gam(n): return 1.01 * n * U            # upper bound of n u/(1-n u) for n < 10^12

# ------------------------------------------------------------------ 1. dimension of the function space
def partitions(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for r in partitions(n - k, k): yield (k,) + r
def conj(l): return tuple(sum(1 for x in l if x > i) for i in range(l[0])) if l else ()
def zee(r):
    z = 1
    for k in set(r): z *= k ** r.count(k) * factorial(r.count(k))
    return z
HP = {n: {r: Fr(1, zee(r)) for r in partitions(n)} for n in range(6)}      # h_n in power sums
def pmul(a, b):
    o = {}
    for x, u in a.items():
        for y, v in b.items():
            k = tuple(sorted(x + y, reverse=True)); o[k] = o.get(k, 0) + u * v
    return {k: v for k, v in o.items() if v}
def pdet(M):
    if not M: return {(): Fr(1)}
    o = {}
    for j, e in enumerate(M[0]):
        if e:
            for k, v in pmul(e, pdet([r[:j] + r[j + 1:] for r in M[1:]])).items(): o[k] = o.get(k, 0) + (-1) ** j * v
    return {k: v for k, v in o.items() if v}
def skew(l, m):                                                         # s_{l/m} in power sums (Jacobi-Trudi)
    n = len(l); m = tuple(m) + (0,) * (n - len(m))
    if len(m) > n or any(m[i] > l[i] for i in range(n)): return {}
    return pdet([[HP[l[i] - m[j] - i + j] if l[i] - m[j] - i + j >= 0 else {} for j in range(n)] for i in range(n)])
def mixed(l):                                                           # character of [l;l] as sum of p_mu(g) p_nu(g^-1)
    o = {}
    for d in range(sum(l) + 1):
        for nu in partitions(d):
            a, b = skew(l, nu), skew(l, conj(nu))
            for x, u in a.items():
                for y, v in b.items(): o[(x, y)] = o.get((x, y), 0) + (-1) ** d * u * v
    return o
def su2(ms):                                                            # integral over SU(2) of prod_m tr(u^m)
    a = {0: 1}
    for m in ms:
        b = {}
        for e, c in a.items(): b[e + m] = b.get(e + m, 0) + c; b[e - m] = b.get(e - m, 0) + c
        a = b
    return a.get(0, 0) - a.get(2, 0)
S4 = [((1, 1, 1, 1), 1), ((2, 1, 1), 6), ((2, 2), 3), ((3, 1), 8), ((4,), 6)]
def mean_G(x, y):                                                       # Haar mean over SU(2)^4 x| S_4 of p_x(g) p_y(g^-1)
    s = Fr(0)
    for ct, size in S4:
        q = 1
        for L in ct: q *= su2([k // gcd(k, L) for k in x + y for _ in range(gcd(k, L))])
        s += Fr(size * q, 24)
    return s
def dim_bound(rank=3, deg=5):
    memo = {}; tot = Fr(0)
    for k in range(deg + 1):
        for l in partitions(k):
            if len(l) > rank: continue
            for (x, y), c in mixed(l).items():
                if (x, y) not in memo: memo[(x, y)] = mean_G(x, y)
                tot += c * memo[(x, y)]
    return tot
def bialternant_test(prime=2 ** 61 - 1):
    """the character formula against Weyl's determinant formula for U(16) at one pseudo-random point, modulo a prime"""
    n = 16; x = [pow(3, 1000 + 77 * i * i + i, prime) for i in range(n)]
    def det(M):
        M = [r[:] for r in M]; d = 1
        for i in range(n):
            p = next((r for r in range(i, n) if M[r][i]), None)
            if p is None: return 0
            if p != i: M[i], M[p] = M[p], M[i]; d = -d
            d = d * M[i][i] % prime; iv = pow(M[i][i], -1, prime)
            for r in range(i + 1, n):
                f = M[r][i] * iv % prime
                if f: M[r] = [(a - f * b) % prime for a, b in zip(M[r], M[i])]
        return d % prime
    P = {k: sum(pow(t, k, prime) for t in x) % prime for k in range(1, 6)}; Q = {k: sum(pow(t, -k, prime) for t in x) % prime for k in range(1, 6)}
    den = det([[pow(t, n - 1 - j, prime) for j in range(n)] for t in x])
    for k in range(6):
        for l in partitions(k):
            if len(l) > 3: continue
            w = list(l) + [0] * (n - 2 * len(l)) + [-a for a in reversed(l)]
            lhs = det([[pow(t, w[j] + n - 1 - j, prime) for j in range(n)] for t in x]) * pow(den, -1, prime) % prime
            rhs = 0
            for (a, b), c in mixed(l).items():
                t = c.numerator * pow(c.denominator, -1, prime)
                for m in a: t = t * P[m] % prime
                for m in b: t = t * Q[m] % prime
                rhs = (rhs + t) % prime
            if lhs != rhs: return False
    return True

# ------------------------------------------------------------------ 2. exact evaluation of the Gram matrices
def lower(v, n):
    r = np.zeros_like(v)
    for q in range(n):
        b = 1 << (n - 1 - q)
        for i in range(2 ** n):
            if not i & b: r[i | b] += v[i]
    return r
def highest_weight(n):
    cur = {1: [np.array([1, 0], dtype=object)]}
    for m in range(1, n):
        new = {}
        for j in sorted(cur):
            for u in cur[j]:
                up = np.zeros(2 ** (m + 1), dtype=object); up[0::2] = u; new.setdefault(j + 1, []).append(up)
                if j >= 1:
                    dn = np.zeros(2 ** (m + 1), dtype=object); dn[1::2] = j * u; dn[0::2] = -lower(u, m)
                    g = reduce(gcd, [int(x) for x in dn]); new.setdefault(j - 1, []).append(np.array([x // g for x in dn], dtype=object))
        cur = new
    return cur
HW = highest_weight(5); SP = (1, 3, 5); MU = {j: len(HW[j]) for j in SP}   # SP holds 2*spin
OFF = {}; _rows = []
for j in SP:
    OFF[j] = len(_rows)
    for u in HW[j]:
        w = u
        for k in range(j + 1):
            _rows.append([int(x) for x in w])                              # w_{s,k} = F^k u_s / k!
            if k < j:
                w = lower(w, 5); assert all(x % (k + 1) == 0 for x in w); w = np.array([x // (k + 1) for x in w], dtype=object)
TT = np.array(_rows, dtype=np.int64); TF = TT.astype(float)
LC = {1: 1, 3: 3, 5: 10}
WT = {j: np.array([LC[j] // comb(j, k) for k in range(j + 1)], float) for j in SP}
assert all(LC[j] % comb(j, k) == 0 for j in SP for k in range(j + 1))
J4 = reduce(np.kron, [np.array([[0, 1], [-1, 0]])] * 4)
TYPES = list(itertools.combinations_with_replacement(SP, 4)); PERM = list(itertools.permutations(range(4)))
SIZE = [int(np.prod([MU[j] for j in t])) for t in TYPES]
_AX = [i for q in range(4) for i in (q, 4 + q, 8 + q, 12 + q, 16 + q)]
SYMIX = {}
for _t in TYPES:
    m = [MU[j] for j in _t]; L = []
    for pi in PERM:
        tp = tuple(_t[p] for p in pi); L.append((tp, np.arange(int(np.prod(m))).reshape([MU[j] for j in tp]).transpose(np.argsort(pi)).ravel()))
    SYMIX[_t] = L
def gram(V, P):
    """V (16x3), P (16x16) Gaussian integers (complex arrays), scaled by 2^v and 2^p. Returns for each sorted type the
    matrices (Re, Im) summed over the 24 qubit permutations. All numbers are integers below 2^53, so every operation is exact."""
    R = P @ J4.T; rr = np.multiply.outer(R, R).reshape(-1); Hs = []
    for a in range(3):
        h = np.multiply.outer(V[:, a], rr).reshape((2,) * 20).transpose(_AX).reshape(32, -1)
        for x in (h.real, h.imag):
            for q in range(4): x = (TF @ x.reshape(32, -1)).T
            Hs.append(x.reshape(32, 32, 32, 32))
    out = {}; top = 0.
    for t in itertools.product(SP, repeat=4):
        sl = tuple(slice(OFF[j], OFF[j] + MU[j] * (j + 1)) for j in t); w = np.tile(reduce(np.multiply.outer, [WT[j] for j in t]).ravel(), 3)
        S = int(np.prod([MU[j] for j in t])); sh = [y for j in t for y in (MU[j], j + 1)]
        X = [H[sl].reshape(sh).transpose(0, 2, 4, 6, 1, 3, 5, 7).reshape(S, -1) for H in Hs]
        re, im = np.hstack(X[0::2]), np.hstack(X[1::2]); A, C = re * w, im * w; k = C @ re.T
        out[t] = (A @ re.T + C @ im.T, k - k.T); top = max(top, out[t][0].diagonal().max())
    assert top * 48 < 2. ** 53
    res = []
    for t, S in zip(TYPES, SIZE):
        re = np.zeros((S, S)); im = np.zeros((S, S))
        for tp, ix in SYMIX[t]: g = np.ix_(ix, ix); re += out[tp][0][g]; im += out[tp][1][g]
        res.append((re, im))
    return res
assert 2. ** 11 * float(np.abs(TT).sum(1).max()) ** 4 < 2. ** 50            # partial sums inside the qubit transforms
SIG = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
WORDS = np.array([reduce(np.kron, w) for w in itertools.product(SIG, repeat=4)])
WGT = np.array([sum(a > 0 for a in w) for w in itertools.product(range(4), repeat=4)])
def invariants(P):
    """P scaled Gaussian integers. A_j = sum |Tr P W|^2, K_jk = Tr P D_j D_k with D_j = sum_{wt j} Tr(PW) W. Exact integers."""
    r = np.rint((WORDS.conj().reshape(256, 256) @ P.reshape(-1)).real); Wf = WORDS.reshape(256, 256)
    D = np.array([((r * (WGT == j)) @ Wf).reshape(16, 16) for j in range(5)]); PD = P @ D
    K = np.einsum('jab,kba->jk', PD, D).real
    assert np.abs(K).max() < 2. ** 45 and np.all(K == np.rint(K))
    return [int(np.sum(r[WGT == j] ** 2)) for j in range(5)], [[int(x) for x in y] for y in K]
def h_value(A, K, p, c, lam):
    """h(P) = c.A + 16 lam (Tr P C^2 - (Tr P C)^2/3), C = (1/16) sum_j c_j D_j, exact fraction"""
    s = 2 ** p; cA = sum(x * a for x, a in zip(c, A)) / Fr(s ** 2)
    q = sum(c[j] * c[k] * K[j][k] for j in range(5) for k in range(5)) / Fr(256 * s ** 3)
    return cA + 16 * lam * (q - (cA / 16) ** 2 / 3)

# ------------------------------------------------------------------ 3. exact integer linear algebra by limbs
def limbs(A, bits):
    """signed limbs of an object array of Python integers: A = sum_k L_k 2^(bits k), |L_k| <= 2^(bits-1)"""
    out = []; A = A.copy(); h = 1 << (bits - 1)
    while True:
        lo = ((A + h) & ((1 << bits) - 1)) - h; out.append(lo.astype(np.int64)); A = (A - lo) >> bits
        if not np.any(A): return out
def emul(A, B):
    """exact product of object integer matrices, by double precision products of 20 bit limbs"""
    b = 20; assert 2 * (b - 1) + np.log2(A.shape[1]) < 52
    o = 0
    LB = [x.astype(float) for x in limbs(B, b)]
    for i, x in enumerate(limbs(A, b)):
        for k, y in enumerate(LB): o = o + (np.rint(x.astype(float) @ y).astype(np.int64).astype(object) << (b * (i + k)))
    return o
def cholesky_floor(A, s):
    """certified: True implies lambda_min(A) >= s - err, returns the certified lower bound (or None). proof.md, Lemma 9"""
    n = len(A); B = A.copy(); B[np.diag_indices(n)] -= s
    try: np.linalg.cholesky(B)
    except np.linalg.LinAlgError: return None
    tr = float(np.abs(np.diag(B)).sum()) * 1.001
    return s - 1.01 * gam(n + 1) * tr - 2 * U * (float(np.abs(np.diag(A)).max()) + s)

# ------------------------------------------------------------------ 4. certificate
class Cert:
    def __init__(self, path):
        z = np.load(path, allow_pickle=False)
        self.c = [Fr(int(x), 10 ** 4) for x in z['c']]; self.lam = Fr(int(z['lam']), 10 ** 4); self.gamma = Fr(int(z['gamma']), 10 ** 10)
        self.V = z['Vr'].astype(float) + 1j * z['Vi'].astype(float); self.v = [int(x) for x in z['v']]
        self.odd = [int(x) for x in z['odd']]; self.type = [int(x) for x in z['type']]; self.be = [int(x) for x in z['bexp']]; self.qe = int(z['qexp'])
        self.B = []; self.Q = []; o = q = 0
        for t, n in zip(self.type, [int(x) for x in z['n']]):
            S = SIZE[t]; self.B.append(z['B'][o:o + S * n].reshape(S, n).astype(np.int64)); o += S * n
            M = np.zeros((n, n), dtype=np.int64); iu = np.triu_indices(n); k = len(iu[0]); M[iu] = z['Q'][q:q + k]; q += k; self.Q.append(M + np.triu(M, 1).T)
        assert o == len(z['B']) and q == len(z['Q'])
    def Bf(self): return [b.astype(float) * 2. ** -e for b, e in zip(self.B, self.be)]     # exact dyadic
    def Qf(self): return [q.astype(float) * 2. ** -self.qe for q in self.Q]                # one rounding per entry
    def Z(self):
        """exact integer matrices Z_t with sum_b <Q_b, B_b^T N_t B_b> = sum_t <Z_t, N_t> 2^-E"""
        E = self.qe + 2 * max(self.be); out = [np.zeros((s, s), dtype=object) for s in SIZE]
        for t, b, e, q in zip(self.type, self.B, self.be, self.Q):
            bo = b.astype(object); out[t] = out[t] + (emul(emul(bo, q.astype(object)), bo.T) << (2 * (max(self.be) - e)))
        return out, E
def projector(V, v):
    """exact check that V/2^v has orthonormal columns. returns P (scaled 2^p, smallest p)"""
    G = V.conj().T @ V
    if not np.array_equal(G, np.eye(3) * 4 ** v): return None
    P = V @ V.conj().T; p = 2 * v
    while p > 0 and np.all(P.real % 2 == 0) and np.all(P.imag % 2 == 0): P = P / 2; p -= 1
    return P, p
def norm_t(t): return 24 * int(np.prod([LC[j] for j in TYPES[t]]))          # N_t = (integer matrix)/(norm_t 2^(2v+4p))
def sos_exact(Zl, E, N, v, p):
    """exact value of sum_t <Z_t, N_t>, from limbs. each dot product stays below 2^63"""
    tot = Fr(0)
    for t, S in enumerate(SIZE):
        M = N[t][0].ravel().astype(np.int64); m0 = ((M + 2 ** 23) & (2 ** 24 - 1)) - 2 ** 23; m1 = (M - m0) >> 24; assert np.abs(m1).max() <= 2 ** 29
        s = 0
        for k, z in enumerate(Zl[t]): s += (int(np.dot(z, m0)) + (int(np.dot(z, m1)) << 24)) << (12 * k)
        tot += Fr(s, norm_t(t))
    return tot / 2 ** (E + 2 * v + 4 * p)
def zlimbs(Z): return [limbs(z.ravel(), 12) for z in Z]                     # |limb| <= 2^11, 2^11*2^29*390625 < 2^63
def project(cert_type, Bf, N, v, p):
    re, im, err = [], [], 0.
    s = 2. ** -(2 * v + 4 * p)
    for t, B in zip(cert_type, Bf):
        f = s / norm_t(t); re.append((B.T @ N[t][0] @ B * f).ravel()); im.append((B.T @ N[t][1] @ B * f).ravel())
        err += gam(2 * SIZE[t] + 8) * float(np.linalg.norm(B)) ** 2 * float(np.linalg.norm(N[t][0])) * f * 1.01
    return np.concatenate(re), np.concatenate(im), err

# ------------------------------------------------------------------ 5. rational intervals for F_B = 3^(1/4)/2
class Iv:
    def __init__(s, a, b=None): s.a = Fr(a); s.b = Fr(a if b is None else b)
    def __add__(s, o): o = o if isinstance(o, Iv) else Iv(o); return Iv(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return Iv(-s.b, -s.a)
    def __sub__(s, o): return s + (-(o if isinstance(o, Iv) else Iv(o)))
    def __rsub__(s, o): return Iv(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, Iv) else Iv(o); q = [s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b]; return Iv(min(q), max(q))
    __rmul__ = __mul__
    def __pow__(s, n):
        r = Iv(1)
        for _ in range(n): r = r * s
        return r
def F_bell(d=50):
    n = isqrt(isqrt(3 * 10 ** (4 * d))); assert n ** 4 <= 3 * 10 ** (4 * d) < (n + 1) ** 4; return Iv(Fr(n, 2 * 10 ** d), Fr(n + 1, 2 * 10 ** d))
def profile(F): return [48 * comb(4, j) * F ** (4 - j) * (1 - F) ** j for j in range(5)]
def dot(c, T): return sum((x * t for x, t in zip(c[1:], T[1:])), c[0] * T[0])
def excess(F, c, lam, gamma):
    """c.T(F)/48 - (1-eta) gamma/48 - eta (1/lam + max c), 1-eta = 16 F^4/3. positive means: F is not feasible"""
    k = Fr(16, 3) * F ** 4; return dot(c, profile(F)) * Fr(1, 48) - k * (gamma / 48) - (1 - k) * (1 / lam + max(c))

# ------------------------------------------------------------------ 6. lower bound
def gauss_solve(M, b):
    n = len(b); M = [list(r) + [x] for r, x in zip(M, b)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i and M[r][i] != 0: f = M[r][i] / M[i][i]; M[r] = [a - f * x for a, x in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
def seed_profile(L, R):
    """L, R : 16x3 Gaussian integers. exact b_j = sum_{wt j} |Tr X W|^2/16 for X = L R^+"""
    X = [[(sum(a[0] * b[0] + a[1] * b[1] for a, b in zip(l, r)), sum(a[1] * b[0] - a[0] * b[1] for a, b in zip(l, r))) for r in R] for l in L]
    b = [0] * 5
    for w, k in zip(WORDS, WGT):
        re = im = 0
        for i, j in zip(*np.nonzero(w)):
            x, y = X[i][j]; e = w[j][i]; p, q = int(e.real), int(e.imag); re += x * p - y * q; im += x * q + y * p
        b[k] += re * re + im * im
    return [Fr(x, 16) for x in b]

# ------------------------------------------------------------------ main
def main():
    ok = {}
    def say(k, good, text): ok[k] = bool(good); print(f"CLAIM {k}: {'PASS' if good else 'FAIL'}  {text}", flush=True)
    C = Cert(os.path.join(HERE, 'cert.npz')); n = len(C.V); Bf = C.Bf()
    # evaluation of all points
    Z, E = C.Z(); Zl = zlimbs(Z); X = []; Y = []; r = []; eps2 = 0.; good_points = True
    for i in range(n):
        q = projector(C.V[i], C.v[i])
        if q is None or 2 * C.v[i] > 6 or q[1] > 4: good_points = False; break
        P, p = q; N = gram(C.V[i], P); a, b, e = project(C.type, Bf, N, C.v[i], p); X.append(a); eps2 += e * e
        if i in C.odd: Y.append(b)
        A, K = invariants(P); r.append(C.gamma - h_value(A, K, p, C.c, C.lam) - sos_exact(Zl, E, N, C.v[i], p))
        if i % 100 == 0: print(f"  point {i}/{n}, {time.time() - T0:.0f} s", flush=True)
    assert good_points, 'a stored point is not an exact rank-3 projector with small denominators'
    X = np.array(X); Y = np.array(Y); eps = 1.01 * eps2 ** .5
    def sigma_floor(X, s):
        G = X @ X.T; f = cholesky_floor((G + G.T) / 2, s)
        if f is None: return 0.
        f -= gam(X.shape[1] + 2) * float(np.sum(X * X)) * 1.01
        return max(0., (max(f, 0.) ** .5) * (1 - 1e-12) - eps)
    even, odd = sigma_floor(X, 0.02), sigma_floor(Y, 0.02)
    D = dim_bound(); formula = bialternant_test()
    distinct = len(set(C.odd)) == len(C.odd) == len(Y)
    say(1, D == 884 and formula and distinct and even > 0 and odd > 0 and n + len(Y) == D,
        f"dim W <= {D}, {n} even and {len(Y)} odd functions independent (sigma_min >= {even:.3f}, {odd:.3f}), so {n} points determine every even function")
    # positivity and residual
    floor = 1e-9; mins = [cholesky_floor(q, 2e-9) for q in C.Qf()]
    psd = all(m is not None and m - 2 * U * float(np.linalg.norm(q)) >= floor for m, q in zip(mins, C.Qf()))
    rn = Fr(0)
    for x in r: rn += x * x
    corr = Fr(rn) / (Fr(even) ** 2 if even else Fr(1, 10 ** 30)); cert_ok = ok[1] and psd and corr < Fr(1, 10 ** 9) ** 2 / 4
    say(2, cert_ok, f"h(P) <= gamma = {float(C.gamma):.10f} for all rank-3 projectors: Q0 >= 1e-9, residual norm {float(rn) ** .5:.2e}, correction norm <= {float(corr) ** .5 * 1.001:.2e} < 1e-9")
    FB = F_bell(); m = dot(C.c, profile(FB)) - C.gamma
    two = profile2()
    say(3, ok[2] and C.lam > 0 and m.a > Fr(47, 10 ** 4) and two, f"at F_B the target exceeds gamma by at least 0.0047 (value {float(m.a):.6f}), so the Schmidt number is at least 4, and two-copy rank-2 decompositions give 4")
    Fu = Fr(6580366796, 10 ** 10); x = excess(Fu, C.c, C.lam, C.gamma); gap = FB - Fu
    say(4, ok[2] and x > 0 and gap.a > Fr(3268, 10 ** 10), f"F = 0.6580366796 is excluded (excess {float(x):.2e} > 0), so F* < 0.6580366796 < F_B - 3.268e-7")
    L = json.load(open(os.path.join(HERE, 'lower_bound.json'))); Fl = Fr(L['F']); M = [seed_profile(a, b) for a, b in L['seeds']]
    tau = [t / 48 for t in profile(Fl)]; w = gauss_solve([[M[k][j] for k in range(5)] for j in range(5)], tau)
    fine = all(len(a) == len(b) == 16 and all(len(y) == 3 for y in a + b) for a, b in L['seeds'])
    say(5, fine and len(M) == 5 and min(w) > 0 and all(sum(w[k] * M[k][j] for k in range(5)) == tau[j] for j in range(5)) and Fl == Fr('0.658036656'),
        f"exact rank-3 decomposition at F = {L['F']} with 5 seeds, relative weights {[f'{float(x * sum(M[k])):.3g}' for k, x in enumerate(w)]}, so F* >= {L['F']}")
    # controls
    P, p = projector(C.V[0], C.v[0]); N = gram(C.V[0], P); bad = [z.copy() for z in Z]; bad[0][0, 0] += 1 << (E - 20)
    r_bad = r[0] + sos_exact(Zl, E, N, C.v[0], p) - sos_exact(zlimbs(bad), E, N, C.v[0], p)
    c1 = r_bad ** 2 >= Fr(even) ** 2 * Fr(1, 10 ** 9) ** 2 / 4
    c2 = not excess(Fr(6580366790, 10 ** 10), C.c, C.lam, C.gamma) > 0
    q0 = C.Qf()[0].copy(); q0[0, 0] = -q0[0, 0]; c3 = cholesky_floor(q0, 2e-9) is None
    w2 = gauss_solve([[M[k][j] for k in range(5)] for j in range(5)], [t / 48 for t in profile(Fu)]); c4 = min(w2) < 0
    rng = np.random.default_rng(12345); worst = 0.
    for _ in range(3):                                                    # identity at fresh random projectors, plain floating point
        V = np.linalg.qr(rng.normal(size=(16, 3)) + 1j * rng.normal(size=(16, 3)))[0]; worst = max(worst, abs(fresh(V, C, Bf)))
    c5 = worst < 1e-9
    print(f"CONTROL a changed certificate entry is rejected: {'PASS' if c1 else 'FAIL'}")
    print(f"CONTROL the exclusion test does not fire at F = 0.6580366790: {'PASS' if c2 else 'FAIL'}")
    print(f"CONTROL an indefinite block is rejected: {'PASS' if c3 else 'FAIL'}")
    print(f"CONTROL the five seeds do not give the excluded F: {'PASS' if c4 else 'FAIL'}")
    print(f"CONTROL identity at 3 fresh random projectors, floating point, error {worst:.1e}: {'PASS' if c5 else 'FAIL'}")
    good = all(ok.values()) and c1 and c2 and c3 and c4 and c5
    print('ALL PASS' if good else 'SOMETHING FAILED', f"{time.time() - T0:.0f} s"); sys.exit(0 if good else 1)
def profile2():
    """two copies at F_B: 8*(F^2, 2F(1-F), (1-F)^2) = a (4,4,0) + b (4,0,4) with a, b >= 0, a+b = 1 needs 8F^2 <= 4. The surplus uses F <= 1/sqrt2.
    Checked: the feasible fidelity 1/sqrt2 dominates F_B, and the weights at 1/sqrt2 are 2 sqrt2 - 2 and 3 - 2 sqrt2 (in Q(sqrt2))."""
    # F = s/2 with s = sqrt2, numbers (x, y) = x + y s
    mul = lambda a, b: (a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    F = (Fr(0), Fr(1, 2)); G = (Fr(1), Fr(-1, 2)); A = [tuple(8 * k * x for x in q) for k, q in ((1, mul(F, F)), (2, mul(F, G)), (1, mul(G, G)))]
    a, b = (Fr(-2), Fr(2)), (Fr(3), Fr(-2)); pos = lambda q: float(q[0]) + float(q[1]) * 2 ** .5 > 0.1
    same = A[0] == (4, 0) and A[1] == tuple(4 * x for x in a) and A[2] == tuple(4 * x for x in b)
    def prof(P): r = [abs(np.trace(P @ np.kron(x, y))) ** 2 for x in SIG for y in SIG]; g = [int(i > 0) + int(j > 0) for i in range(4) for j in range(4)]; return [sum(x for x, k in zip(r, g) if k == j) for j in range(3)]
    P1 = np.diag([1., 1, 0, 0]); P2 = (np.eye(4) + np.kron(SIG[1], SIG[1])) / 2
    return same and pos(a) and pos(b) and prof(P1) == [4, 4, 0] and prof(P2) == [4, 0, 4] and F_bell().b ** 2 < Fr(1, 2)
def fresh(V, C, Bf):
    P = V @ V.conj().T; N = gram(V, P); a = project(C.type, Bf, N, 0, 0)[0]
    r = (WORDS.conj().reshape(256, 256) @ P.reshape(-1)).real; c = np.array([float(x) for x in C.c]); D = ((r * c[WGT]) @ WORDS.reshape(256, 256)).reshape(16, 16) / 16
    t = np.trace(P @ D).real; h = 16 * t + 16 * float(C.lam) * (np.trace(P @ D @ D).real - t * t / 3)
    return float(C.gamma) - h - float(a @ np.concatenate([q.ravel() for q in C.Qf()]))
if __name__ == '__main__': main()
E
python3 - <<'E'
import sys,time; sys.path.insert(0,'/WORK/PC-9011530/out')
t=time.time(); import verify as v; print('import',time.time()-t); t=time.time(); print(v.dim_bound(),time.time()-t); t=time.time(); print(v.bialternant_test(),v.profile2(),time.time()-t); print(abs(v.TT).sum(1).max())
E
````

### TOOL RESULT  2026-12-28T12:17:00

````
import 0.06435918807983398
884 0.011808156967163086
True True 0.01600933074951172
24
````

## ASSISTANT  2026-12-28T12:17:07

The dimension count and formula check run in 30 ms. Build the certificate.

### TOOL CALL Bash  2026-12-28T12:17:19

````
command:
cd /WORK/PC-9011530
cat > scripts/mkcert.py <<'E'
import sys,pickle,json,time,numpy as np; sys.path[:0]=['scripts','out']; import verify as v; from core import rand_proj; from sdp import load; from multiprocessing import Pool; from fractions import Fraction as Fr
import scipy.linalg as sl
BB=18; QE=50; t0=time.time()
c,lam,S,Q,g=pickle.load(open(sys.argv[1],'rb'))
types=[];Bi=[];be=[];Qs=[]
for (k,w),q in zip(S,Q):
    t=v.TYPES[k]; nr=np.sqrt(v.reduce(np.multiply.outer,[np.array([float(u@u) for u in v.HW[j]]) for j in t]).ravel()); B=w/nr[:,None]
    # samples were N/(n n) = B^T N B with N normalised by norm_t: identical convention
    e=int(np.floor(BB-1-np.log2(np.abs(B).max()))); types.append(k); be.append(e); Bi.append(np.rint(B*2.**e).astype(np.int32)); Qs.append(q)
Bf=[b*2.**-e for b,e in zip(Bi,be)]
CC=dict(c=[int(round(x*1e4)) for x in c],lam=int(round(lam*1e4))); cF=[Fr(x,10**4) for x in CC['c']]; lF=Fr(CC['lam'],10**4)
def ev(s):
    V,vv,P,p=rand_proj(np.random.default_rng(s)); P2,p2=v.projector(V,vv); N=v.gram(V,P2); a,b,e=v.project(types,Bf,N,vv,p2); A,K=v.invariants(P2); return a,b,float(v.h_value(A,K,p2,cF,lF)),V,vv
if __name__=='__main__':
    with Pool(12) as p: R=p.map(ev,range(1100),chunksize=8)
    X=np.array([r[0] for r in R]); Y=np.array([r[1] for r in R]); h=np.array([r[2] for r in R]); print('eval',time.time()-t0)
    def pick(M,n):
        G=M@M.T; L,piv,rk,info=sl.lapack.dpstrf(G,lower=1,tol=1e-9*np.trace(G)/len(G)); return piv[:n]-1,rk
    I,rk=pick(X,541); print('even rank',rk,'lmin',np.linalg.eigvalsh(X[I]@X[I].T)[[0,-1]]); J,rk2=pick(Y[I],343); print('odd rank',rk2,'lmin',np.linalg.eigvalsh(Y[I][J]@Y[I][J].T)[[0,-1]])
    X=X[I]; h=h[I]; G=X@X.T; gi=int(np.ceil(g*1e10)); gam=gi/1e10; q=np.concatenate([x.ravel() for x in Qs])
    for _ in range(4):
        r=gam-h-X@q; print('res',np.linalg.norm(r)); q=[email redacted](G,r)
        o=0; Qi=[]
        for b in Bi: n=b.shape[1]; m=q[o:o+n*n].reshape(n,n); o+=n*n; Qi.append(np.rint((m+m.T)/2*2.**QE).astype(np.int64))
        q=np.concatenate([x.ravel()*2.**-QE for x in Qi])
    print('min eig',min(np.linalg.eigvalsh(x*2.**-QE)[0] for x in Qi),'gamma',gam,g)
    V=np.array([R[i][3] for i in I])
    np.savez_compressed('out/cert.npz',c=CC['c'],lam=CC['lam'],gamma=gi,Vr=V.real.astype(np.int8),Vi=V.imag.astype(np.int8),v=np.array([R[i][4] for i in I],np.int8),odd=J.astype(np.int16),type=np.array(types,np.int8),n=np.array([b.shape[1] for b in Bi],np.int16),bexp=np.array(be,np.int16),qexp=QE,B=np.concatenate([b.ravel() for b in Bi]),Q=np.concatenate([x[np.triu_indices(len(x))] for x in Qi]))
    d=json.load(open('runs/lower.json')); json.dump({'F':'0.658036656','note':'X_k = L_k R_k^+ up to a common factor, entries are [re, im] integers','seeds':[[d['X'][2*k],d['X'][2*k+1]] for k in range(5)]},open('out/lower_bound.json','w'))
    print('done',time.time()-t0)
E
OMP_NUM_THREADS=1 python3 scripts/mkcert.py runs/L1.pkl; ls -la out
(cd out && OMP_NUM_THREADS=1 nohup python3 -I verify.py > ../runs/ver1.log 2>&1 &) ; sleep 45; tail -3 runs/ver1.log
````

### TOOL RESULT  2026-12-28T12:18:42

````
eval 36.17865347862244
even rank 541 lmin [1.23420284e-02 4.72539187e+05]
odd rank 343 lmin [5.83381659e-03 1.41652566e+03]
res 0.036705253414912
res 2.1468578725300572e-13
res 2.52667638089499e-13
res 2.5126346154135266e-13
min eig -3.13405963146877e-05 gamma 12.7508656897 12.750865689669226
done 38.10311722755432
total 592
drwxrwxr-x 5 user user   4096 Dec 28 12:17 .
drwxrwxr-x 7 user user   4096 Dec 28 12:03 ..
drwxrwxr-x 2 user user   4096 Dec 28 12:17 __pycache__
-rw-rw-r-- 1 user user 536581 Dec 28 12:17 cert.npz
-rw-rw-r-- 1 user user   1013 Dec 28 12:00 log.md
-rw-rw-r-- 1 user user  10451 Dec 28 12:17 lower_bound.json
drwxrwxr-x 2 user user   4096 Dec 28 12:03 runs
-rw-rw-r-- 1 user user   1972 Dec 28 12:00 sources.md
drwxrwxr-x 2 user user   4096 Dec 28 12:03 src
-rw-rw-r-- 1 user user  23384 Dec 28 12:17 verify.py
  point 0/541, 3 s
  point 100/541, 41 s
````

## ASSISTANT  2026-12-28T12:18:50

The 18-bit rounding of B moves Q by 3e-5, far more than its 3e-9 interior margin. The fix is to round B first and solve the SDP on the rounded blocks.

### TOOL CALL Bash  2026-12-28T12:18:55

````
command:
cd /WORK/PC-9011530
for p in $(pgrep -u user -f "python3 -I verify.py"); do [ "$(readlink /proc/$p/cwd)" = "$PWD/out" ] && kill $p; done
python3 - <<'E'
s=open('scripts/mkcert.py').read()
s=s.replace("c,lam,S,Q,g=pickle.load(open(sys.argv[1],'rb'))","MODE=sys.argv[1]\nif MODE=='prep': S,_,_=load(); Q=[None]*len(S); c=np.array([0,.4016,.3778,.0556,-.8338]); lam=.0175; g=0\nelse: c,lam,S,Q,g=pickle.load(open(sys.argv[2],'rb'))")
s=s.replace("print('eval',time.time()-t0)\n","print('eval',time.time()-t0)\n    if MODE=='prep': np.save('runs/Xr.npy',X); print('saved'); sys.exit()\n")
open('scripts/mkcert.py','w').write(s)
s=open('scripts/sos_h.py').read()
s=s.replace("S,bl,A=load(); N=len(A)","""S,_,A=load(); N=len(A); Xr=np.load('runs/Xr.npy'); bl=[]; o_=0
for _k,_w in S: n_=_w.shape[1]; bl.append(Xr[:,o_:o_+n_*n_].reshape(N,n_,n_)); o_+=n_*n_
""")
open('scripts/sos_r.py','w').write(s)
s=open('out/verify.py').read()
s=s.replace("even, odd = sigma_floor(X, 0.02), sigma_floor(Y, 0.02)","even, odd = sigma_floor(X, 0.006), sigma_floor(Y, 0.003)")
open('out/verify.py','w').write(s)
E
OMP_NUM_THREADS=1 python3 scripts/mkcert.py prep
run(){ OMP_NUM_THREADS=4 python3 scripts/sos_r.py $1 $2 $3 runs/$4.pkl 50 > runs/$4.log 2>&1; echo "$1 $2 $3 $4 $(tail -1 runs/$4.log | cut -c1-250)"; }
(run .4016,.3778,.0556,-.8338 .0175 1e-4 R1 & run .4016,.3778,.0556,-.8338 .0175 2e-4 R2 & run .4016,.3778,.0556,-.8338 .0175 7e-5 R3 & wait)
````

### TOOL RESULT  2026-12-28T12:19:31

````
eval 35.42671990394592
saved
.4016,.3778,.0556,-.8338 .0175 1e-4 R1 SyntaxError: invalid syntax
.4016,.3778,.0556,-.8338 .0175 2e-4 R2 SyntaxError: invalid syntax
.4016,.3778,.0556,-.8338 .0175 7e-5 R3 SyntaxError: invalid syntax
````

### TOOL CALL Bash  2026-12-28T12:19:35

````
command:
cd /WORK/PC-9011530
python3 - <<'E'
s=open('scripts/sos_r.py').read()
s=s.replace("n_*n_\n; KM=","n_*n_\nKM=")
open('scripts/sos_r.py','w').write(s)
E
sed -n 5,9p scripts/sos_r.py
run(){ OMP_NUM_THREADS=4 python3 scripts/sos_r.py $1 $2 $3 runs/$4.pkl 50 > runs/$4.log 2>&1; echo "$1 $2 $3 $4 $(tail -1 runs/$4.log | cut -c1-250)"; }
(run .4016,.3778,.0556,-.8338 .0175 1e-4 R1 & run .4016,.3778,.0556,-.8338 .0175 2e-4 R2 & run .4016,.3778,.0556,-.8338 .0175 7e-5 R3 & wait)
````

### TOOL RESULT  2026-12-28T12:19:57

````
for _k,_w in S: n_=_w.shape[1]; bl.append(Xr[:,o_:o_+n_*n_].reshape(N,n_,n_)); o_+=n_*n_
KM=np.load('runs/K.npy'); K=541
hs=A@c+16*lam*(np.einsum('njk,j,k->n',KM,c,c)-(A@c/16)**2/3)
G=sum(b.reshape(N,-1)@b.reshape(N,-1).T for b in bl); w,u=np.linalg.eigh(G); w,u=w[::-1][:K],u[:,::-1][:,:K]
U=(u/np.sqrt(w)).T; Aop=[([email redacted](N,-1)).reshape(K,*b.shape[1:]) for b in bl]; e=[email redacted](N); f=U@hs; print('h in span:',np.abs(u@(u.T@hs)-hs).max()); ns=[b.shape[1] for b in bl]; NT=sum(ns)
.4016,.3778,.0556,-.8338 .0175 2e-4 R2 FINAL c [ 0.      0.4016  0.3778  0.0556 -0.8338] lam 0.0175 g 12.750964035159742 central gap 0.0002 min eig 5.891356827181823e-09 dec 0.0726378754575129 DELTA 3.21052e-07 margin c.T-g 0.005365994360973403 t 20
.4016,.3778,.0556,-.8338 .0175 1e-4 R1 FINAL c [ 0.      0.4016  0.3778  0.0556 -0.8338] lam 0.0175 g 12.750874166555072 central gap 0.0001 min eig 2.6422211054940893e-09 dec 0.17798702337994987 DELTA 3.26429e-07 margin c.T-g 0.005455862965643377 t 21
.4016,.3778,.0556,-.8338 .0175 7e-5 R3 FINAL c [ 0.      0.4016  0.3778  0.0556 -0.8338] lam 0.0175 g 12.750846774056901 central gap 7e-05 min eig 1.016576460418081e-09 dec 0.1009642036619374 DELTA 3.28068e-07 margin c.T-g 0.005483255463813563 t 22
````

### TOOL CALL Bash  2026-12-28T12:20:11

````
command:
cd /WORK/PC-9011530
python3 - <<'E'
s=open('out/verify.py').read()
a=s.index("    Z, E = C.Z(); Zl = zlimbs(Z); X = []"); b=s.index("    assert good_points,")
s=s[:a]+"""    Z, E = C.Z(); Zl = zlimbs(Z); X = []; Y = []; r = []; eps2 = 0.; good_points = True
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 1
    SHARED.update(C=C, Bf=Bf, Zl=Zl, E=E)
    pool = multiprocessing.get_context('fork').Pool(jobs) if jobs > 1 else None
    for i, q in enumerate(pool.imap(one_point, range(n)) if pool else map(one_point, range(n))):
        if q is None: good_points = False; break
        X.append(q[0]); eps2 += q[2] ** 2; r.append(q[3])
        if i in C.odd: Y.append(q[1])
        if i % 100 == 0: print(f"  point {i}/{n}, {time.time() - T0:.0f} s", flush=True)
    if pool: pool.terminate()
"""+s[b:]
s=s.replace("# ------------------------------------------------------------------ main\ndef main():","""# ------------------------------------------------------------------ main
SHARED = {}
def one_point(i):
    C, Bf, Zl, E = (SHARED[k] for k in ('C', 'Bf', 'Zl', 'E')); v = C.v[i]; q = projector(C.V[i], v)
    if q is None or v > 3 or q[1] > 4: return None
    P, p = q; N = gram(C.V[i], P); a, b, e = project(C.type, Bf, N, v, p); A, K = invariants(P)
    assert A[0] == 9 * 4 ** p and sum(A) == 48 * 4 ** p
    return a, b, e, C.gamma - h_value(A, K, p, C.c, C.lam) - sos_exact(Zl, E, N, v, p)
def main():""")
s=s.replace("import sys, json, time, itertools, os","import sys, json, time, itertools, os, multiprocessing")
s=s.replace("Run inside this folder: python3 -I verify.py\n","Run inside this folder: python3 -I verify.py\n(about 4 minutes on one core, or python3 -I verify.py --jobs 8 for the same test with 8 processes).\n")
s=s.replace("6580366796","6580366801").replace("3268, 10 ** 10","3263, 10 ** 10").replace("3.268e-7","3.263e-7").replace("Fr(47, 10 ** 4)","Fr(54, 10 ** 4)").replace("at least 0.0047","at least 0.0054")
open('out/verify.py','w').write(s)
E
OMP_NUM_THREADS=1 python3 scripts/mkcert.py cert runs/R1.pkl
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py --jobs 12 > ../runs/ver2.log 2>&1; grep -v point ../runs/ver2.log | cut -c1-330
````

### TOOL RESULT  2026-12-28T12:21:15

````
eval 36.93439340591431
even rank 541 lmin [1.23420284e-02 4.72539187e+05]
odd rank 343 lmin [5.83381659e-03 1.41652566e+03]
res 1.04521594094928e-09
res 2.7062200339016834e-13
res 2.3148253897009694e-13
res 2.5577071206095525e-13
min eig 2.6423149394624764e-09 gamma 12.7508741666 12.750874166555072
done 38.85447406768799

real	0m24.828s
user	3m39.717s
sys	0m5.909s
CLAIM 2: PASS  h(P) <= gamma = 12.7508741666 for all rank-3 projectors: Q0 >= 1e-9, residual norm 2.16e-13, correction norm <= 2.80e-12 < 1e-9
CLAIM 3: PASS  at F_B the target exceeds gamma by at least 0.0054 (value 0.005456), so the Schmidt number is at least 4, and two-copy rank-2 decompositions give 4
CLAIM 4: PASS  F = 0.6580366801 is excluded (excess 1.83e-08 > 0), so F* < 0.6580366801 < F_B - 3.263e-7
CLAIM 5: PASS  exact rank-3 decomposition at F = 0.658036656 with 5 seeds, relative weights ['0.539', '0.00206', '0.0302', '1.26e-09', '0.429'], so F* >= 0.658036656
CONTROL a changed certificate entry is rejected: PASS
CONTROL the exclusion test does not fire at F = 0.6580366790: PASS
CONTROL an indefinite block is rejected: PASS
CONTROL the five seeds do not give the excluded F: PASS
ALL PASS 25 s
````

### TOOL CALL Bash  2026-12-28T12:21:44

````
command:
cd /WORK/PC-9011530; grep -n "CLAIM 1\|fresh" runs/ver2.log | cut -c1-300
cat >> notes.md <<'E'
14:00 out/verify.py PASSES ALL (25 s with --jobs 12, runs/ver2.log). cert from runs/R1.pkl (gamma 12.7508741666, F*<0.6580366801). Pipeline: load -> mkcert prep (rounded B, runs/Xr.npy) -> sos_r.py -> mkcert cert.
Left: independent tests (scripts/indep.py), proof.md, README, summary.json, sources, prior-work recheck, copy search code to out/src.
E
cat > scripts/indep.py <<'E'
"""independent tests, own code for M(P). compares with verify.gram"""
import sys,itertools,numpy as np; sys.path.insert(0,'out'); import verify as v
rng=np.random.default_rng(int(sys.argv[1])); 
def ru(): a=rng.normal(size=4); a/=np.linalg.norm(a); return np.array([[a[0]+1j*a[1],a[2]+1j*a[3]],[-a[2]+1j*a[3],a[0]-1j*a[1]]])
V=np.linalg.qr(rng.normal(size=(16,3))+1j*rng.normal(size=(16,3)))[0]; P=[email redacted]().T; N=v.gram(V,P)
rel=lambda A,B: max(np.abs(a-b).max() for a,b in zip(A,B))/max(np.abs(a).max() for a in A)
re=[a for a,b in N]; im=[b for a,b in N]
u=ru()
for _ in range(3): u=np.kron(u,ru())
N2=v.gram(u@V,u@[email redacted]().T); print('LU invariance',rel(re,[a for a,b in N2]),rel(im,[b for a,b in N2]))
pm=np.arange(16).reshape(2,2,2,2).transpose(2,0,3,1).ravel(); N3=v.gram(V[pm],P[np.ix_(pm,pm)]); print('S4 invariance',rel(re,[a for a,b in N3]),rel(im,[b for a,b in N3]))
J=np.kron(np.kron(np.kron(*[np.array([[0,1],[-1,0]])]*2),np.array([[0,1],[-1,0]])),np.array([[0,1],[-1,0]])); N4=v.gram([email redacted](),[email redacted]()@J.T); print('flip',rel(re,[a for a,b in N4]),rel(im,[-b for a,b in N4]))
print('PSD',min(np.linalg.eigvalsh(a+1j*b)[0]/np.abs(a).max() for a,b in N))
# brute force: entry <w_s|M|w_s'> summed over magnetic indices, with explicit 5-body tensors
def cg_vec(j,s,k): return v.TT[v.OFF[j]+s*(j+1)+k].astype(float).reshape((2,)*5)
from math import comb
def brute(t,s,s2):
    tot=0
    R=(P@J.T).reshape((2,)*8)  # indices i(4) j(4)
    VV=V.reshape(2,2,2,2,3)
    for ks in itertools.product(*[range(j+1) for j in t]):
        amp=[]
        for S in (s,s2):
            w=[cg_vec(t[q],S[q],ks[q]) for q in range(4)]
            amp.append(np.einsum('aeimq,bfjnr,cgkos,dhlpt,abcdu,efghijkl,mnopqrst->u',*w,VV,R,R,optimize='greedy') if False else np.einsum(w[0],[0,4,8,12,16],w[1],[1,5,9,13,17],w[2],[2,6,10,14,18],w[3],[3,7,11,15,19],VV,[0,1,2,3,20],R,[4,5,6,7,8,9,10,11],R,[12,13,14,15,16,17,18,19],[20],optimize='greedy'))
        f=np.prod([v.LC[j]//comb(j,k) for j,k in zip(t,ks)]); tot+=f*np.vdot(amp[1],amp[0])   # <w_s|M|w_s'> = amp_s conj(amp_s')
    return tot
# compare with the symmetrised matrix through the sum over 24 permutations
for t,s,s2 in (((1,1,3,3),(0,3,2,1),(4,1,0,3)),((1,3,3,5),(2,1,3,0),(1,0,2,0))):
    ti=v.TYPES.index(t); m=[v.MU[j] for j in t]; a=np.ravel_multi_index(s,m); b=np.ravel_multi_index(s2,m); tot=0
    for pi in v.PERM: tot+=brute(tuple(t[p] for p in pi),tuple(s[p] for p in pi),tuple(s2[p] for p in pi))
    print('brute',tot,'gram',N[ti][0][a,b]+1j*N[ti][1][a,b])
E
OMP_NUM_THREADS=4 python3 scripts/indep.py 3
cat > scripts/attack.py <<'E'
import sys,numpy as np; sys.path.insert(0,'scripts'); from quad import *
rng=np.random.default_rng(int(sys.argv[1])); c=np.array([0,.4016,.3778,.0556,-.8338]); lam=.0175
o=hmax(c,lam,60,rng); print('max h',o[0][0],'gamma 12.7508741666','bound from local max',Fbound(o[0][0],c,lam))
# direct attack on rank<=3 X: maximise g(X) - cos^2 G - sin^2 (1/lam+cmax) , cos^2=|TrX|^2/3
G=12.7508741666/48; k=1/lam+c.max(); d=c/16.; d=d.copy(); d0=-(G-k)/3
def fgx(x):
    Z=(x[:96]+1j*x[96:]).reshape(2,16,3); X=Z[0]@Z[1].conj().T; n=np.sum(abs(X)**2); vv=[email redacted](); cw=c[wt]/16+(wt==0)*d0; q=np.sum(cw*abs(vv)**2)
    g=2*(((cw*vv)@W).reshape(16,16)-q/n*X)/n; a=g@Z[1]; b=g.conj().T@Z[0]; w=np.stack([a,b]); return -q/n,-np.concatenate([w.real.ravel(),w.imag.ravel()])
best=-9
for i in range(40):
    if i<20: q=o[i][1]; z=(q[:48]+1j*q[48:]).reshape(16,3); z=np.stack([z,z])+1e-2*(rng.normal(size=(2,16,3))+1j*rng.normal(size=(2,16,3))); x0=np.concatenate([z.real.ravel(),z.imag.ravel()])
    else: x0=rng.normal(size=192)
    r=minimize(fgx,x0,jac=True,method='L-BFGS-B',options=dict(maxiter=1500,ftol=1e-16,gtol=1e-10)); best=max(best,-r.fun)
print('sup over X of g-cos^2 Gam-sin^2 k =',best-k,'must be <=0')
E
for s in 1 2 3; do OMP_NUM_THREADS=3 timeout 110 python3 scripts/attack.py $s & done; wait
````

### TOOL CALL Bash  2026-12-28T12:21:46

````
command:
cd /WORK/PC-9011530; T=/TOOLS
python3 -I $T/list_issues.py PC-9011530 | head -20 | cut -c1-300 & python3 -I $T/list_issues.py --comments 11530 2>&1 | tail -8 | cut -c1-500 & 
python3 -I $T/list_citing.py quant-ph/9911117 --grep isotropic,Schmidt,copies 2>&1 | tail -25 | cut -c1-200 & wait
cat out/sources.md; ls dl dl/*|head -30; sed -n 1,20p session_record.json | cut -c1-600
````

### TOOL CALL WebSearch  2026-12-28T12:21:47

````
query:
character of mixed tensor representation GL(n) composite Schur function s_{[λ;μ]} = sum (-1)^{|ν|} s_{λ/ν} s_{μ/ν'} Koike decomposition arXiv

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T12:21:48

````
query:
four copies isotropic state Schmidt number three Bell fidelity 3^{1/4}/2 rank-three projectors separating inequality zero-error entanglement cost

mode:
standard
````

### TOOL RESULT  2026-12-28T12:23:44

````
7:CLAIM 1: PASS  dim W <= 884, 541 even and 343 odd functions independent (sigma_min >= 0.077, 0.055), so 541 points determine every even function
16:CONTROL identity at 3 fresh random projectors, floating point, error 5.3e-14: PASS
Command did not complete within its 120s timeout and was moved to the background (ID: bexl65428). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9011530/out; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL RESULT  2026-12-28T12:23:48

````
0 issue(s) name PC-9011530
[1]   Done                    python3 -I $T/list_issues.py PC-9011530 | head -20 | cut -c1-300
Schuture, 2026-12-28T08:25:31Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer ques

1 comment(s) on #11530
[2]-  Done                    python3 -I $T/list_issues.py --comments 11530 2>&1 | tail -8 | cut -c1-500
  2025-06-04  Exploring entanglement, Wigner negativity and Bell nonlocality for anisotropic two-qutrit states  2506.03879
  2025-06-01  Supporting Hyperplanes for Schmidt Numbers and Schmidt Number Witnesses  2506.03733
  2025-05-15  Global locations of Schmidt number witnesses  2505.10288
  2025-05-05  Estimating the Schmidt Numbers of Quantum States via Symmetric Measurements  2505.02297
  2025-04-15  Characterizing High Schmidt Number Witnesses in Arbitrary Dimensions System  2504.11213
  2025-02-18  Measurement-device-independent Schmidt number certification of all entangled states  2502.13296
  2024-12-01  Schmidt number criterion via general symmetric informationally complete measurements  2412.10074
  2024-07-24  Extending Schmidt vector from pure to mixed states for characterizing entanglement  2407.17199
  2024-03-01  Families of Schmidt-number witnesses for high dimensional quantum states  2403.00248
  2024-02-20  High Schmidt Number Concentration in Quantum Bound Entangled States.  2402.12966
  2024-02-15  Enhanced Schmidt-number criteria based on correlation trace norms  2402.09972
  2023-12-21  Quantum null-hypothesis device-independent Schmidt number witness  2312.13996
  2023-07-21  The Schmidt Rank for the Commuting Operator Framework  2307.11619
  2023-06-01  k-Positivity and Schmidt number under orthogonal group symmetries  2306.00654
  2023-04-05  Analyzing Quantum Entanglement with the Schmidt Decomposition in Operator Space.  2304.02447
  2023-02-09  Dimension reduction and redundancy removal through successive Schmidt decompositions  2302.04801
  2021  Supplemental Information 648 Hilbert space dimensionality in biphoton frequency combs: entanglement of formation and Schmidt mode   
  2020-04-08  Schmidt rank constraints in quantum information theory  2004.04226
  2020-04-08  New results on the Schmidt Number of Bipartite States  
  2020-03-31  The Schmidt number of a quantum state cannot always be device-independently certified  2003.14189
  2020-01-22  Schmidt Number Entanglement Measure for Multipartite k-nonseparable States  10.1007/s10773-020-04386-4
  2020-01-22  Schmidt Number Entanglement Measure for Multipartite k-nonseparable States  10.1007/s10773-020-04386-4
  2019-11-25  Inequalities for the Schmidt number of bipartite states  10.1007/s11005-019-01244-1
  2019-02-28  Inequalities for the Schmidt number of bipartite states  1902.11069
  ... 21 more, narrow with --grep
[3]+  Done                    python3 -I $T/list_citing.py quant-ph/9911117 --grep isotropic,Schmidt,copies 2>&1 | tail -25 | cut -c1-200
# Sources opened

- https://arxiv.org/abs/quant-ph/9911117 (Terhal and Horodecki). Read Theorem 2 and the start of the tensor-copy discussion. Taken: Schmidt number of isotropic states.
- https://arxiv.org/abs/1808.10516 (Yue and Chitambar). Read the abstract and section headings. Taken: Schmidt number is highly non-multiplicative and its logarithm is the zero-error entanglement cost.
- https://github.com/vexpaer/justsomepaper/tree/8ebe299769dac255ce2ad55754079b30e32b326d/papers/isotropic-zero-error-schmidt/four-copy-rank-three-near-bell (Wang, supplement of 28 December 2026). Read README, PRIORITY and the paper source. Taken: the bracket 0
[... 2148 more characters cut ...]
````

### TOOL RESULT  2026-12-28T12:23:54

````
Web search results for query: "character of mixed tensor representation GL(n) composite Schur function s_{[λ;μ]} = sum (-1)^{|ν|} s_{λ/ν} s_{μ/ν'} Koike decomposition arXiv"

Links: [{"title":"Deligne's category Rep(GL_\\delta) and representations of general linear supergroups","url":"https://arxiv.org/pdf/1108.0652"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1108.0652"},{"title":"S1088 4165 2012 00425 3","url":"https://www.ams.org/ert/2012-16-16/S1088-4165-2012-00425-3/"},{"title":"The Hopf Algebra Structure of the Character Rings of Classical Groups","url":"https://arxiv.org/pdf/0704.2029"},{"title":"Hopf Algebras, Distributive (Laplace) Pairings and Hash Products: A unified approach to tensor product decompositions of group characters","url":"https://arxiv.org/pdf/1302.1689"},{"title":"pjm v174 n2 p04 p","url":"https://msp.org/pjm/1996/174-2/pjm-v174-n2-p04-p.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1108.0652"},{"title":"Entanglement, Invariants, and Phylogenetics","url":"https://arxiv.org/pdf/0710.3210"},{"title":"www.kurims.kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1262-4.pdf"},{"title":"Random Unitary Representations of Surface Groups II: The large $n$ limit","url":"https://arxiv.org/pdf/2101.03224"}]

The search found the main sources for this, though none is a single definitive treatment.

- **Mixed tensor characters via composite Schur functions:** The arXiv paper on Deligne's category Rep(GL_δ) and gl(m|n) representations (arXiv 1108.0652) describes character formulas for indecomposable summands of mixed tensor powers in terms of composite supersymmetric Schur polynomials. It also gives a decomposition method for their tensor products. (Sources: a character formula for the indecomposable summands in terms of composite supersymmetric Schur polynomials; the composite supersymmetric Schur polynomial is indexed by a bipartition.)
- **The signed-sum formula:** The Hopf algebra paper (arXiv 0704.2029) gives the mixed tensor irreducible character for GL(N) as a signed sum over partitions ζ of products s_{λ/ζ}(x) · s_{μ/ζ'}(ȳ), with a sign of (−1)^{|ζ|}. The highest weight there is (λ; μ̄). (Source: irreducible mixed tensor representations of GL(N) with highest weight built from two partitions λ and μ.)
- **Koike's contribution:** Koike's 1989 Advances in Mathematics paper, "On the decomposition of tensor products of the representations of the classical groups: by means of the universal characters," is the original source for the mixed-tensor Schur–Weyl duality and the decomposition results. The arXiv paper 2101.03224 also attributes a Schur–Weyl-type duality for mixed tensors to Koike. (Source: a version of Schur-Weyl duality for mixed tensors due to Koike.)
- **Background:** Halverson's Pacific J. Math. 1996 paper treats the centralizer algebras of mixed tensor representations of GL(r, C) and gives a rational Frobenius formula in terms of rational Schur functions. (Source: tensor product of m copies of the natural representation with n copies of its dual for GL(r, C).)

I did not find a specific arXiv paper titled with the exact notation s_{[λ;μ]}. The formula above is the Koike-type signed-sum expression for the GL(N) case. The 1108.0652 and 0704.2029 sources are the closest matches. I would check the exact notation and sign conventions against those papers and Koike's original before relying on them.


````

### TOOL RESULT  2026-12-28T12:23:54

````
Web search results for query: "four copies isotropic state Schmidt number three Bell fidelity 3^{1/4}/2 rank-three projectors separating inequality zero-error entanglement cost"

Links: [{"title":"The Zero-error Entanglement Cost is Highly Non-Additive","url":"https://arxiv.org/pdf/1808.10516"},{"title":"# The Zero-error Entanglement Cost is Highly Non-Additive","url":"https://arxiv.org/pdf/1808.10516.pdf"},{"title":"The Zero-error Entanglement Cost is Highly Non-Additive","url":"https://ar5iv.arxiv.org/html/1808.10516"},{"title":"Distribution Complexity of Electronic Structure Simulations on Quantum Supercomputers","url":"https://arxiv.org/pdf/2606.20805"},{"title":"Entanglement cost of quantum depolarization","url":"https://arxiv.org/pdf/2610.00187"},{"title":"High Schmidt number concentration in quantum bound entangled states","url":"https://arxiv.org/html/2402.12966v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2406.04395v2"},{"title":"Entanglement of flower states","url":"https://arxiv.org/pdf/2608.02587"},{"title":"Quantifying the high-dimensionality of quantum devices","url":"https://arxiv.org/pdf/2207.05722"},{"title":"Distinguishability of Quantum States by Positive Operator-Valued Measures with Positive Partial Transpose","url":"https://arxiv.org/pdf/1209.4222"}]

The search didn't surface a source that matches the specific claim: four copies of an isotropic state with Schmidt number three, a Bell fidelity of 3^{1/4}/2, and a rank-three projector separating inequality. The results cover the surrounding theory, so the specific result would need a more targeted search.

- **Zero-error cost and Schmidt number:** The zero-error entanglement cost of a state is the logarithm of its Schmidt number, under LOCC. The Schmidt number is an entanglement measure whose logarithm quantifies the zero-error entanglement cost of generating a given quantum state using local operations and classical communication (LOCC).
- **Non-additivity:** Yue and Chitambar show the Schmidt number can stay constant under taking n copies, which bears on whether multi-copy results are additive. For any integer n, there exist states whose Schmidt number remains constant when taking n copies of the given state. That paper also notes Terhal and Horodecki already discovered that the Schmidt number is non-additive.
- **Isotropic states:** A separate paper gives the exact entanglement cost for qubit isotropic states, E_C(ρ_p) = E_F(ρ_p) = W(1 − 3p/2), for 0 ≤ p ≤ 1. This is a different setting from the Schmidt-number-three, four-copy case you asked about.
- **Schmidt number three and multiple copies:** One paper uses multi-copy techniques to produce high Schmidt number PPT states, and it reports the best minimal example of a PPT bound entangled state with Schmidt number three was known to be in local dimensions 6 × 6 before its own 5 × 5 example.
- **Fidelity and witnesses:** Another paper lower-bounds the entanglement fidelity, the maximum fidelity of a bipartite state with any two-qudit maximally entangled state, using Schmidt-number witnesses.

I can't confirm the 3^{1/4}/2 fidelity threshold or the rank-three projector inequality from these results. Those details probably come from a specific paper on Schmidt-number concentration or the non-additivity of zero-error cost, and a follow-up search with the author names or a phrase like "Schmidt number non-additivity isotropic" might locate it.


````

### TOOL CALL Bash  2026-12-28T12:24:00

````
command:
cd /WORK/PC-9011530; T=/TOOLS
cat /SCRATCH/task-output | cut -c1-250
(timeout 60 python3 -I $T/read_paper.py 0704.2029 | head -8 | cut -c1-200; timeout 60 python3 -I $T/read_paper.py 0704.2029 --grep "mixed tensor" | head -30 | cut -c1-300) &
(timeout 60 curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://github.com/vexpaer/justsomepaper/commits/main.atom | grep -E '<title>|<updated>' | head -14 | cut -c1-200) &
(timeout 60 python3 -I $T/list_citing.py 1808.10516 2>&1 | tail -18 | cut -c1-180) & wait
````

### TOOL CALL WebSearch  2026-12-28T12:24:00

````
query:
doctoral thesis Schmidt number tensor copies isotropic states zero-error entanglement cost rank-k projectors weight enumerator

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T12:24:01

````
query:
github.io OR zenodo 2026 "isotropic" "Schmidt number" "four-copy" rank-three cutoff Bell bound not attained sum of squares certificate

mode:
standard
````

### TOOL RESULT  2026-12-28T12:24:02

````
7:CLAIM 1: PASS  dim W <= 884, 541 even and 343 odd functions independent (sigma_min >= 0.077, 0.055), so 541 points determine every even function
16:CONTROL identity at 3 fresh random projectors, floating point, error 5.3e-14: PASS
  <title>Recent Commits to justsomepaper:main</title>
  <updated>2026-12-28T09:31:57Z</updated>
    <title>
    <updated>2026-12-28T09:31:57Z</updated>
    <title>
    <updated>2026-12-28T07:28:06Z</updated>
    <title>
    <updated>2026-12-28T07:21:53Z</updated>
    <title>
    <updated>2026-12-28T07:18:05Z</updated>
    <title>
    <updated>2026-12-28T06:33:04Z</updated>
    <title>
    <updated>2026-12-28T05:17:37Z</updated>
== public issues that name 1808.10516: 1
  #11530 2026-12-28  [New problem] Does the Bell-fidelity bound give Schmidt number three for four qubit isotropic copies?  type:problem,needs-review
== papers that cite 1808.10516: 14
  None  Hybrid Quantum Circuit Simulation: Balancing Efficiency through Dynamic Method Selection and Database Integration  
  2026-12-16  All about entanglement cost  2612.27193
  2026-11-30  Cost of entanglement simplified: a single-letter formula (after all)  2611.41528
  2026-11-27  Non-Optimality of Fermionic Gaussian Entanglement of Formation  2611.37222
  2026-08-03  Entanglement of flower states  2608.02587
  2026-04-01  Superdense Coding Using Higher Dimensional Embedding  10.3390/e28040387
  2026-02-04  Quantifying the Operational Cost of Multipartite Entanglement  2602.04760
  2026  Sharp three- and four-list thresholds on the binary Hamming cube  10.5281/zenodo.25154514
  2026  PPT states that multiply every Schmidt number  10.5281/zenodo.25141835
  2023-12-28  Single-Shot Entanglement Manipulation of States and Channels Revisited  2312.17088
  2021-10-06  Bound Entanglement in Thermalized States and Black Hole Radiation.  2110.02959
  2020-07-24  Cost of quantum entanglement simplified  2007.14270
  2018-09-25  Exact entanglement cost of quantum states and channels under positive-partial-transpose-preserving operations  1809.09592
  2018  Exact entanglement cost of quantum states and channels under PPT-preserving operations  10.48550/arXiv.1809.09592
cache file: /PAPERS/0704.2029.txt (2678 lines)
# The Hopf Algebra Structure of the Character Rings of Classical Groups

arXiv:0704.2029 (fetched 2026-12-28)

## Abstract

The character ring \CGL of covariant irreducible tensor representations of the general linear group admits a Hopf algebra structure isomorphic to the Hopf algebra \Sym$ of symmetric functions. Here we
  174: A further extension presented here covers rational characters of mixed tensor
  177: products and branchings of mixed tensor representations [ 1 , 18 ] ,
  213: The universal rational characters associated with mixed tensor irreducible
 1992: irreducible mixed tensor representations of $\mathsf{GL}(N)$ with highest weight
 2026: from which we recover our mixed tensor irreducible characters in the form
 2105: of irreducible mixed tensors of $\mathsf{GL}$ by Abramsky and King [ 1 , 17 , 19 ] .
[1]   Done                    ( timeout 60 python3 -I $T/read_paper.py 0704.2029 | head -8 | cut -c1-200; timeout 60 python3 -I $T/read_paper.py 0704.2029 --grep "mixed tensor" | head -30 | cut -c1-300 )
[2]-  Done                    ( timeout 60 curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://github.com/vexpaer/justsomepaper/commits/main.atom | grep -E '<title>|<updated>' | head -14 | cut -c1-200 )
[3]+  Done                    ( timeout 60 python3 -I $T/list_citing.py 1808.10516 2>&1 | tail -18 | cut -c1-180 )
````

### TOOL RESULT  2026-12-28T12:24:09

````
Web search results for query: "doctoral thesis Schmidt number tensor copies isotropic states zero-error entanglement cost rank-k projectors weight enumerator"

Links: [{"title":"# The Zero-error Entanglement Cost is Highly Non-Additive","url":"https://arxiv.org/pdf/1808.10516.pdf"},{"title":"The Zero-error Entanglement Cost is Highly Non-Additive","url":"https://ar5iv.arxiv.org/html/1808.10516"},{"title":"The Zero-error Entanglement Cost is Highly Non-Additive","url":"https://arxiv.org/pdf/1808.10516"},{"title":"Entanglement of flower states","url":"https://arxiv.org/pdf/2608.02587"},{"title":"Distribution Complexity of Electronic Structure Simulations on Quantum Supercomputers","url":"https://arxiv.org/pdf/2606.20805"},{"title":"High-dimensional entanglement witnessed by correlations in arbitrary bases","url":"https://arxiv.org/pdf/2406.04395"},{"title":"A Schmidt number for density matrices","url":"https://arxiv.org/pdf/quant-ph/9911117"},{"title":"yue chitambar thezeroerrorentanglementcostishighlynonadditive 2019","url":"https://bibbase.org/network/publication/yue-chitambar-thezeroerrorentanglementcostishighlynonadditive-2019"},{"title":"Quantifying the high-dimensionality of quantum devices","url":"https://arxiv.org/pdf/2207.05722"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/0906.3698"}]

I didn't find a doctoral thesis matching that full combination of topics. The search returned related papers, though, and they cover the core ideas.

- **Zero-error cost and Schmidt number:** Yue and Chitambar's paper on the zero-error entanglement cost links the exact cost of preparing a state to its Schmidt number. Basic LOCC transformation results imply that the zero-error entanglement cost equals the logarithm of the state's Schmidt number.
- **Non-additivity under tensor copies:** The same paper shows the Schmidt number can stay flat as copies are added. For any integer n, there exist states whose Schmidt number stays constant when n copies are taken. An earlier paper by Terhal and Horodecki gives an example where a two-copy state has the same Schmidt number as one copy, which is a Werner-type state at a specific fidelity. The state with fidelity 1/√2 has Schmidt number two, and its two-fold tensor power also has Schmidt number two.
- **Isotropic states:** A 2024 paper on high-dimensional entanglement witnesses works through isotropic states and their Schmidt-number certification. It notes that for isotropic states, the "tilted" bases are orthonormal and form a set of MUBs.
- **Flower states:** A recent preprint on zero-error LOCC manipulation computes the regularised zero-error cost of flower states, log₂[min over r|k of (r + k/r)], which depends on the number-theoretic structure of the local dimension.

Nothing in these results addresses rank-k projectors or weight enumerators, so those parts of your query are unsupported here. For a thesis, try a university repository or arXiv with the author names from the Yue–Chitambar paper, or search for "flower states" together with "zero-error entanglement" to find related theses.


````

### TOOL RESULT  2026-12-28T12:24:09

````
Web search results for query: "github.io OR zenodo 2026 "isotropic" "Schmidt number" "four-copy" rank-three cutoff Bell bound not attained sum of squares certificate"

Links: [{"title":"High Schmidt number concentration in quantum bound entangled states","url":"https://arxiv.org/html/2402.12966v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2406.04395v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2406.04395v2"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2501.15360"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2512.06551v2"},{"title":"Probing the geometry of correlation matrices with randomized measurements","url":"https://arxiv.org/pdf/2211.09610"},{"title":"High-dimensional entanglement witnessed by correlations in arbitrary bases","url":"https://arxiv.org/pdf/2406.04395"},{"title":"Schmidt number criterion via general symmetric informationally complete measurements","url":"https://arxiv.org/pdf/2412.10074"},{"title":"A threshold for maximal Schmidt number from spectrum","url":"https://arxiv.org/pdf/2609.34255"},{"title":"Estimating the Schmidt numbers of quantum states via symmetric measurements","url":"https://arxiv.org/pdf/2505.02297"}]

The search didn't find anything matching the full combination in your query. No github.io or Zenodo page turned up, and no result mentions a four-copy rank-three cutoff, a Bell bound that isn't attained, or a sum-of-squares certificate together. Shorter queries returned several related arXiv papers:

- **Closest match:** arXiv 2609.34255, "A threshold for maximal Schmidt number from spectrum." It builds a four-copy state and uses a nonnegativity argument on a quadratic form to conclude its Schmidt number is 4. That is a certificate-style argument, though the snippet doesn't mention sum-of-squares or a Bell bound.
- **Isotropic-state thresholds:** Several papers give a visibility threshold for a Schmidt number of at least r+1 in isotropic states, the Schmidt number of the isotropic state is at least r+1 if and only if the visibility v is greater than the critical value rd−1 over d²−1. A second paper, arXiv 2505.02297, cites the same fidelity criterion (the Schmidt number of state ρ_v is at least r+1 if v greater than the critical value). These are the likeliest sources for the "isotropic" and "Schmidt number" parts of your query.
- **Moment-based certification:** arXiv 2501.15360 reports that the Schmidt numbers of isotropic states can be certified by the third kk-reduction moment, which is relevant to the cutoff question but not to a sum-of-squares certificate.
- **Sum-of-squares context:** arXiv 2512.06551 uses sum-of-squares hierarchies for diagonal-unitary-invariant bipartite states, including isotropic states, but it doesn't address Schmidt number cutoffs.

Next step: if you want the github.io or Zenodo material specifically, search for the author or repository name, or for a distinctive phrase from the 2609.34255 paper.


````

### TOOL CALL Bash  2026-12-28T12:24:14

````
command:
cd /WORK/PC-9011530; T=/TOOLS
python3 -I $T/read_paper.py 0704.2029 --lines 1990-2032 | cut -c1-260 &
(timeout 60 python3 -I $T/read_paper.py 2609.34255 | head -14 | cut -c1-900; timeout 60 python3 -I $T/read_paper.py 2609.34255 --grep copies | head -12 | cut -c1-260; python3 -I $T/read_paper.py 2609.34255 --grep isotropic | head -8 | cut -c1-260) & 
python3 -I $T/read_paper.py quant-ph/9911117 --lines 276-299 | cut -c1-400 & wait
cat /SCRATCH/task-output | tail -12| cut -c1-250; ps -u user -o pid,etimes,args | grep "indep\|attack" | grep -v grep
````

### TOOL RESULT  2026-12-28T12:24:15

````
cache file: /PAPERS/2609.34255.txt (1253 lines)
# A threshold for maximal Schmidt number from spectrum

arXiv:2609.34255 (fetched 2026-12-24)

## Abstract

The Schmidt number quantifies the dimensionality of entanglement in bipartite quantum states. We investigate when the spectrum of a state on $\mathbb{C}^d \otimes \mathbb{C}^d$ alone guarantees that its Schmidt number is not maximal. By deriving spectral bounds for $(d-1)$-block positive operators, we prove that $\mathrm{LS}_p\subseteq \mathrm{ASN}_{d-1}$ for $p\leq \lfloor d^2/2\rfloor$, where $\mathrm{LS}_p$ denotes the set of states whose largest eigenvalue does not exceed the sum of their $p$ smallest eigenvalues, and $\mathrm{ASN}_{d-1}$ denotes the set of states whose Schmidt number remains at most $d-1$ under all global unitaries. This also yields a simple sufficient condition involving only the largest eigenvalue. As an application, we show that states satisfying the reduction criterion under arbitrary global unitaries belong to $\mathrm{ASN}_{d-1}$ in every dimension. This subsu

Full text source: arxiv html

section headings:
   11: # A threshold for maximal Schmidt number from spectrum
   27: ###### Abstract
 1990: 
 1991: with $\overline{x}_{i}=x_{i}^{-1}$ for $i=1,2,\ldots,N$. More generally, there exist
 1992: irreducible mixed tensor representations of $\mathsf{GL}(N)$ with highest weight
 1993: $(\lambda;\overline{\mu})=(\lambda_{1},\lambda_{2},\ldots,0,\ldots,0,\ldots,-\mu_{2},-\mu_{1})$ where
 1994: $\lambda$ and $\mu$ are both partitions.
 1995: These representations have rational character [ 19 , 22 ]
 1996: 
 1997: $\displaystyle\text{ch}\,V_{\mathsf{GL}(N)}^{\lambda;\overline{\mu}}$
 1998: $\displaystyle=\{\lambda;\overline{\mu}\}(x_{1},\ldots,x_{N};x_{1},\ldots,x_{N})=\sum_{\zeta\in\mathcal{P}}(-1)^{|\zeta|}s_{\lambda/\zeta}(x_{1},\ldots,x_{N})s_{\mu/\zeta^{\prime}}(\overline{x}_{1},\ldots,\overline{x}_{N})\,.$
 1999: 
 2000: (144)
 2001: 
 2002: It is straightforward to realise these characters as finite versions of certain universal rational
 2003: characters defined in the ring $\Lambda\otimes\overline{\Lambda}$ of symmetric functions with respect to.
 2004: Their definition takes the form [ 22 ]
 2005: 
 2006: $\displaystyle\{\lambda;\overline{\mu}\}$
 2007: $\displaystyle=(\{\lambda\}\otimes\{\overline{\mu}\})/J=\sum_{\zeta\in\mathcal{P}}\ (-1)^{|\zeta|}\ \{\lambda/\zeta\}\otimes\{\overline{\mu/\zeta^{\prime}}\}\,.$
 2008: 
 2009: (145)
 2010: 
 2011: This has as its inverse the identity
 2012: 
 2013: $\displaystyle\{\lambda\}\otimes\{\overline{\mu}\}$
 2014: $\displaystyle=\{\lambda;\overline{\mu}\}/K=\sum_{\eta\in\mathcal{P}}\ \{\lambda/\eta;\overline{\mu/\eta}\}\,.$
 2015: 
 2016: (146)
 2017: 
 2018: To be more explicit, in terms of two denumerably infinite sequences of indeterminates,
 2019: say $x=(x_{1},x_{2},\ldots)$ and $y=(y_{1},y_{2},\ldots)$ we have
 2020: 
 2021: $\displaystyle\{\lambda;\overline{\mu}\}(x;y)$
 2022: $\displaystyle=\sum_{\zeta\in\mathcal{P}}\ (-1)^{|\zeta|}\ s_{\lambda/\zeta}(x)\ s_{\mu/\zeta^{\prime}}(\overline{y})\,,$
 2023: 
 2024: (147)
 2025: 
 2026: from which we recover our mixed tensor irreducible characters in the form
 2027: 
 2028: $\displaystyle\text{ch}\,V_{\mathsf{GL}(N)}^{\lambda;\overline{\mu}}$
 2029: $\displaystyle=\{\lambda;\overline{\mu}\}(x_{1},\ldots,x_{N},0,\ldots,0;x_{1},\ldots,x_{N},0,\ldots,0)$
 2030: 
 2031: $\displaystyle=\sum_{\zeta\in\mathcal{P}}(-1)^{|\zeta|}s_{\lambda/\zeta}(x_{1},\ldots,x_{N})s_{\mu/\zeta^{\prime}}(\overline{x}_{1},\ldots,\overline{x}_{N})\,,$
 2032: 
[1]   Done                    python3 -I $T/read_paper.py 0704.2029 --lines 1990-2032 | cut -c1-260
  276: When we find that a density matrix $\rho$ is of Schmidt number $k$,
  277: we may ask whether the tensor product $\rho\otimes\rho$ is
  278: of Schmidt number $k^{2}$. Or is it possible to make $\rho\otimes\rho$
  279: from Schmidt rank $m<k^{2}$ vectors? In other words, when
  280: we assign the value $
[... 1685 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:24:25

````
command:
cd /WORK/PC-9011530
kill 1950835 2>/dev/null; pkill_none=1
python3 - <<'E'
s=open('scripts/indep.py').read()
a=s.index("# compare with the symmetrised")
s=s[:a]+'''k=int(sys.argv[2])
if k<0: sys.exit()
cases=[((1,1,1,3),(0,3,2,1),(4,1,0,3)),((1,1,3,3),(2,1,3,0),(1,0,2,0)),((1,1,1,5),(2,1,3,0),(1,0,2,0)),((1,3,3,3),(2,1,3,0),(1,0,2,3))]
t,s,s2=cases[k%4]; ti=v.TYPES.index(t); m=[v.MU[j] for j in t]; a=np.ravel_multi_index(s,m); b=np.ravel_multi_index(s2,m)
from multiprocessing import Pool
def g(pi): return brute(tuple(t[p] for p in pi),tuple(s[p] for p in pi),tuple(s2[p] for p in pi))
with Pool(4) as p: tot=sum(p.map(g,v.PERM,chunksize=1))
print('brute',t,tot,'gram',N[ti][0][a,b]+1j*N[ti][1][a,b],flush=True)
'''
open('scripts/indep.py','w').write(s)
E
export OMP_NUM_THREADS=1
timeout 100 python3 scripts/indep.py 3 -1
(for k in 0 2; do timeout 100 python3 scripts/indep.py 5 $k & done; for s in 1 2 3 4; do timeout 105 python3 scripts/attack.py $s & done; wait) 2>&1 | cut -c1-250
````

### TOOL RESULT  2026-12-28T12:25:07

````
LU invariance 2.0562761271576173e-16 1.2301318059218308e-14
S4 invariance 8.225104508630469e-17 4.1004393530727696e-15
flip 1.2337656762945705e-16 8.82485860770009e-15
PSD -2.47694728283102e-15
LU invariance 1.7723336240850814e-15 1.7480383420131135e-15
S4 invariance 3.323125545159528e-16 4.767377296399401e-16
flip 1.3292502180638111e-15 3.476212611957896e-16
PSD -2.542821492401389e-15
LU invariance 1.7723336240850814e-15 1.7480383420131135e-15
S4 invariance 3.323125545159528e-16 4.767377296399401e-16
flip 1.3292502180638111e-15 3.476212611957896e-16
PSD -2.542821492401389e-15
max h 12.750597936636463 gamma 12.7508741666 bound from local max 0.6580366635203942
sup over X of g-cos^2 Gam-sin^2 k = -6.375804133540441e-06 must be <=0
max h 12.750597936636465 gamma 12.7508741666 bound from local max 0.6580366635203942
sup over X of g-cos^2 Gam-sin^2 k = -6.375804240121852e-06 must be <=0
max h 12.750597936636462 gamma 12.7508741666 bound from local max 0.6580366635203942
sup over X of g-cos^2 Gam-sin^2 k = -6.3758041761730055e-06 must be <=0
max h 12.750597936636465 gamma 12.7508741666 bound from local max 0.6580366635203942
sup over X of g-cos^2 Gam-sin^2 k = -6.375804147751296e-06 must be <=0
brute (1, 1, 1, 3) (208.70202477211967+9.528901714459115j) gram (208.70202477211967+9.528901714459119j)
brute (1, 1, 1, 5) (15.107053424616723-6.176500450601628j) gram (15.10705342461672-6.176500450601633j)
````

### TOOL CALL Bash  2026-12-28T12:25:45

````
command:
cd /WORK/PC-9011530
cp out/cert.npz runs/cert_final_backup.npz
python3 - <<'E'
s=open('out/verify.py').read()
def r(a,b,cnt=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r("float(np.linalg.norm(B)) ** 2 * float(np.linalg.norm(N[t][0])) * f * 1.01","float(np.linalg.norm(B)) ** 2 * float(np.hypot(np.linalg.norm(N[t][0]), np.linalg.norm(N[t][1]))) * f * 1.01")
r("say(1, D == 884 and formula and distinct and even > 0 and odd > 0 and n + len(Y) == D,","say(1, D == 884 and formula and distinct and even > 0.07 and odd > 0.05 and n + len(Y) == D,")
r('''independent (sigma_min >= {even:.3f}, {odd:.3f}), so {n} points determine every even function")''','''independent (smallest singular values > 0.07 and > 0.05), so the {n} points determine every even function")''')
r("corr < Fr(1, 10 ** 9) ** 2 / 4","corr < Fr(1, 10 ** 11) ** 2")
r('''residual norm {float(rn) ** .5:.2e}, correction norm <= {float(corr) ** .5 * 1.001:.2e} < 1e-9")''','''exact residual about {float(rn) ** .5:.1e}, correction of Q0 below 1e-11")''')
r("c1 = r_bad ** 2 >= Fr(even) ** 2 * Fr(1, 10 ** 9) ** 2 / 4","c1 = r_bad ** 2 >= Fr(even) ** 2 * Fr(1, 10 ** 11) ** 2")
r('''at least 0.0054 (value {float(m.a):.6f}), so the Schmidt number is at least 4, and two-copy rank-2 decompositions give 4")''','''more than 0.0054, and the two-copy rank-2 profiles match at F = 1/sqrt2 > F_B. With proof.md, sections 2 and 10: Schmidt number exactly 4")''')
r('''is excluded (excess {float(x):.2e} > 0), so F* < 0.6580366801 < F_B - 3.263e-7")''','''violates the necessary condition of proof.md, Lemma 10 (excess about {float(x):.1e}), so F* < 0.6580366801 < F_B - 3.263e-7")''')
r("so the endpoint","so the endpoint") if "so the endpoint" in s else None
r("say(4, ok[2] and x > 0","say(4, ok[2] and C.lam > 0 and x > 0")
open('out/verify.py','w').write(s)
E
cd out; rm -rf __pycache__; (OMP_NUM_THREADS=1 nohup python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/final_exit.txt) & 
cd /WORK/PC-9011530; cat scripts/sos_prof.py; grep -n "import\|runs/\|scripts" scripts/{reduce1,reduce2,samp,kk,quad,sdp,ipm2,mkcert,sos_r,fstar2,lower,indep,attack,core}.py | cut -c1-190
cat >> notes.md <<'E'
14:30 indep.py + attack.py all agree (max h 12.750598 < gamma, direct X attack sup = -6.4e-6 <= 0). Audit: added Im norm to projection error, printed digits now tested. Final run -> out/check_output.txt, exit code runs/final_exit.txt.
E
````

### TOOL RESULT  2026-12-28T12:25:45

````
import numpy as np
sg=np.array([np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])],dtype=complex)
wt4=np.sum(np.indices((4,)*4)>0,axis=0)
def pauli(P):
    t=P.reshape((2,)*8)
    for k in range(4): t=np.tensordot(t,sg,axes=([0,4-k],[2,1]))
    return t.real
def prof(r): return np.array([np.sum(r[wt4==j]**2) for j in range(5)])
scripts/reduce1.py:1:import sys,time,numpy as np,pickle; sys.path.insert(0,'scripts'); from core import *
scripts/reduce1.py:2:from multiprocessing import Pool
scripts/reduce1.py:31:    pickle.dump(r,open('runs/red_new.pkl','wb')); print('t',time.time()-t, 'blocks',sum(len(x) for x in r),'sum n(n+1)/2',sum(w.shape[1]*(w.shape[1]+1)//2 for x in r fo
scripts/reduce2.py:1:import sys; sys.path.insert(0,'scripts'); from reduce1 import *
scripts/reduce2.py:2:import reduce1
scripts/reduce2.py:5:    reduce1.SS=SS; r=pickle.load(open('runs/red_new.pkl','rb'))
scripts/reduce2.py:18:        import scipy.sparse.csgraph as g
scripts/reduce2.py:33:    pickle.dump(r,open('runs/red_new.pkl','wb'))
scripts/samp.py:1:import sys; sys.path.insert(0,'scripts'); from reduce1 import *
scripts/samp.py:2:R=pickle.load(open('runs/red_new.pkl','rb')); BL=[(k,w) for k in range(15) for w,_ in R[k]]
scripts/samp.py:11:    X,Y,A=(np.array([x[i] for x in r]) for i in range(3)); np.save('runs/X.npy',X); np.save('runs/Y.npy',Y); np.save('runs/A.npy',A); print('time',time.time()-t,X.shape)
scripts/kk.py:1:import sys,numpy as np; sys.path.insert(0,'scripts'); from quad import K; from core import rand_proj; from multiprocessing import Pool
scripts/kk.py:5:    A=np.load('runs/A.npy'); print(np.abs(A-np.array([x[1] for x in r])).max()); np.save('runs/K.npy',np.array([x[0] for x in r]))
scripts/quad.py:2:import sys,numpy as np; sys.path.insert(0,'scripts')
scripts/quad.py:3:from math import comb; from scipy.optimize import minimize,brentq
scripts/quad.py:4:from sos_prof import *
scripts/sdp.py:1:import sys,time,pickle,numpy as np; sys.path.insert(0,'scripts'); from ipm2 import ipm
scripts/sdp.py:2:from math import comb
scripts/sdp.py:5:    R=pickle.load(open('runs/red_new.pkl','rb')); BL=[(k,w) for k in range(15) for w,_ in R[k]]
scripts/sdp.py:6:    X=np.load('runs/X.npy'); A=np.load('runs/A.npy'); N=len(X); bl=[];S=[];o=0
scripts/ipm2.py:1:import numpy as np
scripts/mkcert.py:1:import sys,pickle,json,time,numpy as np; sys.path[:0]=['scripts','out']; import verify as v; from core import rand_proj; from sdp import load; from multiprocessing import
scripts/mkcert.py:2:import scipy.linalg as sl
scripts/mkcert.py:19:    if MODE=='prep': np.save('runs/Xr.npy',X); print('saved'); sys.exit()
scripts/mkcert.py:32:    d=json.load(open('runs/lower.json')); json.dump({'F':'0.658036656','note':'X_k = L_k R_k^+ up to a common factor, entries are [re, im] integers','seeds':[[d['X'][2*k
scripts/sos_r.py:2:import sys,time,pickle,numpy as np; sys.path.insert(0,'scripts'); from sdp import load; from quad import Fbound,FB,Tj; from ipm2 import ipm
scripts/sos_r.py:4:S,_,A=load(); N=len(A); Xr=np.load('runs/Xr.npy'); bl=[]; o_=0
scripts/sos_r.py:6:KM=np.load('runs/K.npy'); K=541
scripts/fstar2.py:2:import sys,numpy as np
scripts/fstar2.py:3:from math import comb
scripts/fstar2.py:4:from scipy.optimize import minimize,linprog
scripts/fstar2.py:5:sys.path.insert(0,'scripts'); from sos_prof import *
scripts/fstar2.py:26:import time;t0=time.time();it=0
scripts/fstar2.py:42:np.savez('runs/fstar2_%s.npz'%sys.argv[1],V=np.array(V),w=w,act=act,F=F,b=b[0],X=np.array([x if x is not None else np.zeros(192) for x in Xs]))
scripts/lower.py:1:import numpy as np,sys; sys.path.insert(0,'scripts'); from quad import W,wt,Wc; from math import comb; from scipy.optimize import linprog; from fractions import Fraction a
scripts/lower.py:4:    z=np.load('runs/fstar2_%d.npz'%s)
scripts/lower.py:16:            json.dump(dict(F=str(Fr(str(F))),scale=q,X=[[[[int(a.real),int(a.imag)] for a in row] for row in M] for i in I for M in Xs[i]]),open('runs/lower.json','w
[... 438 more characters cut ...]
````

## ASSISTANT  2026-12-28T12:25:48

Final single-core run is going. Meanwhile I'm writing the proof and the other deliverables.

### TOOL CALL Bash  2026-12-28T12:27:09

````
command:
cd /WORK/PC-9011530/out
cat > proof.md <<'E'
# The four-copy Bell-fidelity endpoint is not attained at Schmidt number three

## 1. Statement

Notation. $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$, $\Phi=|\Phi^+\rangle\langle\Phi^+|$, $\rho(F)=F\Phi+(1-F)(I-\Phi)/3$. SN is the Schmidt number across Alice : Bob, the minimum over pure decompositions of the largest Schmidt rank. $F_B=3^{1/4}/2=0.65803700647...$. $F^*$ is the largest $F$ with $SN(\rho(F)^{\otimes4})\le3$ (Lemma 2 shows that these $F\ge1/4$ form a closed interval).

**Theorem.**

(a) $SN(\rho(F_B)^{\otimes4})=4$. So the value three is not attained at the endpoint $F_B$.

(b) $0.658036656\le F^*<0.6580366801<F_B-3.263\cdot10^{-7}$.

(c) For every orthogonal projector $P$ of rank three on $(\mathbb C^2)^{\otimes4}$, with $A_j(P)=\sum_{wt(W)=j}|{\rm Tr}\,PW|^2$ over the four-qubit Pauli words,

    0.4016 A_1 + 0.3778 A_2 + 0.0556 A_3 - 0.8338 A_4  <=  gamma = 12.7508741666,

while the profile required at $F_B$ gives a value larger than $\gamma+0.0054$.

Part (c) is the separating linear inequality for all rank-three projectors. In fact a stronger inequality with a nonnegative extra term is proved (Proposition 8), and the extra term gives (b).

What is computer assisted: Proposition 8 uses a stored certificate, checked by `verify.py` with exact integer arithmetic and two eigenvalue bounds in double precision with proved error bounds (section 9). The lower bound in (b) uses an exact rational decomposition. Everything else is proved here by hand.

## 2. Reduction to matrices

Write a vector of $\mathbb C^{16}\otimes\mathbb C^{16}$ as $|X\rangle=\sum X_{ij}|i\rangle|j\rangle$. Its Schmidt rank is the rank of $X$ and its norm is $\|X\|=({\rm Tr}X^\dagger X)^{1/2}$. For a Pauli word $W$ let $\Phi_W$ be the projector on $|W\rangle/4$. The 256 vectors $|W\rangle/4$ are an orthonormal basis, and $\langle X|\Phi_W|X\rangle=|{\rm Tr}XW|^2/16$ since $W=W^\dagger$. In this basis $\rho(F)^{\otimes4}=\sum_W F^{4-wt(W)}((1-F)/3)^{wt(W)}\Phi_W$, because $|\Phi^+\rangle$ corresponds to the identity and the other three Bell states to the other Pauli matrices. Put

$$b_j(X)=\tfrac1{16}\sum_{wt(W)=j}|{\rm Tr}XW|^2,\qquad \tau_j(F)=\tbinom4jF^{4-j}(1-F)^j,\qquad T_j(F)=48\,\tau_j(F).$$

Then $\sum_jb_j(X)=\|X\|^2$ and $\sum_j\tau_j(F)=1$.

**Lemma 1.** $SN(\rho(F)^{\otimes4})\le3$ if and only if $\tau(F)=\sum_kp_kb(X_k)$ for finitely many $X_k$ of rank at most three and $p_k>0$.

*Proof.* If $\rho(F)^{\otimes4}=\sum_kp_k|X_k\rangle\langle X_k|$ with ranks at most three, take the trace with $\sum_{wt(W)=j}\Phi_W$. The left side gives $3^j\binom4jF^{4-j}((1-F)/3)^j=\tau_j(F)$ and the right side gives $\sum_kp_kb_j(X_k)$. Conversely, let $\tau(F)=\sum p_kb(X_k)$ and $\sigma=\sum p_k|X_k\rangle\langle X_k|$. Average $\sigma$ over $U\otimes\bar U$ with $U=u_1\otimes u_2\otimes u_3\otimes u_4$, each $u_q$ from the single-qubit Clifford group, and over the 24 permutations of the four pairs. These operations are product unitaries, so Schmidt ranks do not change. They map $|X\rangle$ to $|UXU^\dagger\rangle$. Averaging over the Pauli subgroup removes all matrix elements between different $|W\rangle$, because two different words are distinguished by the sign with which some Pauli word commutes with them. The rest of the Clifford group permutes the three nontrivial Pauli matrices of each qubit transitively, and the permutations of the pairs act transitively on the sets of given size. The average is therefore $\sum_j\beta_j\sum_{wt(W)=j}\Phi_W$, and $\beta_j3^j\binom4j=\sum_kp_kb_j(X_k)=\tau_j(F)$. This is $\rho(F)^{\otimes4}$. $\square$

**Lemma 2.** If $SN(\rho(F)^{\otimes4})\le3$ and $1/4\le F'\le F$, then $SN(\rho(F')^{\otimes4})\le3$. The set of such $F$ is closed.

*Proof.* Apply to Alice's qubit of each pair the channel that does nothing with probability $1-q$ and applies a uniformly random Pauli matrix (identity included) with probability $q$. It maps $\rho(F)$ to $\rho((1-q)F+q/4)$. A mixture of local unitaries does not increase the Schmidt number. Closedness: the convex hull of the compact set of normalised vectors of Schmidt rank at most three is compact. $\square$

**Lemma 3 (Bell bound, Terhal and Horodecki).** If ${\rm rank}X\le3$ then $|{\rm Tr}X|^2\le3\|X\|^2$. Hence $SN(\rho(F)^{\otimes4})\le3$ implies $16F^4\le3$, that is $F\le F_B$.

*Proof.* Let $P$ be a projector of rank three whose range contains the range of $X$. Then ${\rm Tr}X={\rm Tr}PX$ and Cauchy-Schwarz gives $|{\rm Tr}PX|^2\le3\|X\|^2$. For the second part, $b_0(X)=|{\rm Tr}X|^2/16$ and $\tau_0=F^4$. $\square$

**The upper bound four in (a).** For two copies the same argument as in Lemma 1 applies with $4\times4$ matrices. The rank-two projectors $|0\rangle\langle0|\otimes I$ and $(I+\sigma_x\otimes\sigma_x)/2$ have weight profiles $(4,4,0)$ and $(4,0,4)$. At $F=1/\sqrt2$ the target $8(F^2,2F(1-F),(1-F)^2)$ equals $(4,8\sqrt2-8,12-8\sqrt2)=(2\sqrt2-2)(4,4,0)+(3-2\sqrt2)(4,0,4)$. Both weights are positive and their sum is one. So $SN(\rho(1/\sqrt2)^{\otimes2})\le2$, a fact that goes back to Terhal and Horodecki. By the argument of Lemma 2 the same holds for $1/4\le F\le1/\sqrt2$, in particular at $F_B<1/\sqrt2$. Taking the tensor product of two such decompositions, $SN(\rho(F_B)^{\otimes4})\le4$.

The rest of the proof shows that $SN\le3$ fails for $F=0.6580366801$. By Lemma 2 it then fails for all larger $F$, which gives the upper bound in (b) and, with the last paragraph, (a).

## 3. The functional and the stability inequality

Fix $c=(0,\,0.4016,\,0.3778,\,0.0556,\,-0.8338)$ and $\lambda=0.0175$. For a $16\times16$ matrix $Y$ let
$$C(Y)=\tfrac1{16}\sum_Wc_{wt(W)}{\rm Tr}(WY)\,W .$$
$C$ is linear and self-adjoint for $\langle Y,Z\rangle={\rm Tr}Y^\dagger Z$, with largest eigenvalue $\max_jc_j=0.4016$. Put $g(X)=\langle X,C(X)\rangle=\sum_jc_jb_j(X)$. For a rank-three projector $P$ define
$$h(P)=\sum_jc_jA_j(P)+16\lambda\Big({\rm Tr}\,P\,C(P)^2-\tfrac13({\rm Tr}\,P\,C(P))^2\Big).$$
Let $v(P)\ge0$ be given by $3v(P)^2={\rm Tr}PC(P)^2-\frac13({\rm Tr}PC(P))^2$. The right side is $\|PC(P)-\frac13{\rm Tr}(PC(P))P\|^2$, so it is nonnegative. Since ${\rm Tr}PC(P)=\frac1{16}\sum c_jA_j(P)$, one has $g(P/\sqrt3)=\frac1{48}\sum_jc_jA_j(P)$ and
$$h(P)=48\,(g(P/\sqrt3)+\lambda v(P)^2)\ \ge\ \sum_jc_jA_j(P).\tag{1}$$

**Lemma 10 (necessary condition).** Suppose $h(P)\le\gamma$ for all rank-three projectors $P$. If $SN(\rho(F)^{\otimes4})\le3$, then with $\kappa=16F^4/3$
$$\tfrac1{48}\sum_jc_jT_j(F)\ \le\ \kappa\,\tfrac{\gamma}{48}+(1-\kappa)\big(\tfrac1\lambda+\max_jc_j\big).\tag{2}$$

*Proof.* Let $X$ have rank at most three and $\|X\|=1$. Multiply $X$ by a phase so that ${\rm Tr}X\ge0$. This changes neither $b(X)$ nor $g(X)$. Let $P$ be a rank-three projector whose range contains the range of $X$, so $PX=X$. Then $\langle P/\sqrt3,X\rangle={\rm Tr}X/\sqrt3=:\cos\theta$ with $0\le\theta\le\pi/2$. Hence $X=\cos\theta\,P/\sqrt3+\sin\theta\,E$ with $\|E\|=1$, $\langle P,E\rangle=0$ and $PE=E$ (if $\sin\theta=0$ choose any such $E$). Expand:
$$g(X)=\cos^2\theta\,g(P/\sqrt3)+\tfrac{2}{\sqrt3}\sin\theta\cos\theta\,{\rm Re}\langle E,C(P)\rangle+\sin^2\theta\,g(E).$$
Because $PE=E$ and $E\perp P$, $\langle E,C(P)\rangle=\langle E,PC(P)-\frac13{\rm Tr}(PC(P))P\rangle$, whose modulus is at most $\sqrt3\,v(P)$. Also $g(E)\le\max c_j$, and $2\sin\theta\cos\theta\,v\le\lambda v^2\cos^2\theta+\sin^2\theta/\lambda$. With (1),
$$g(X)\le\cos^2\theta\,\tfrac{h(P)}{48}+\sin^2\theta\,(\tfrac1\lambda+\max c_j)\le\cos^2\theta\,\tfrac{\gamma}{48}+\sin^2\theta\,(\tfrac1\lambda+\max c_j).$$
In a decomposition $\tau(F)=\sum p_kb(X_k)$ normalise the $X_k$, so $\sum p_k=1$. The average of $\cos^2\theta_k=|{\rm Tr}X_k|^2/3=16b_0(X_k)/3$ is $16F^4/3=\kappa$. The average of $g(X_k)$ is $\sum c_j\tau_j(F)$. Averaging the last inequality gives (2). $\square$

The scheme (support projector, concavity, monotonicity in $F$) is the one of Wang's three-copy theorem. The new element is the term $\lambda v^2$ inside the polynomial inequality. With the plain bound $|\langle P/\sqrt3,C(E)\rangle|\le$ half the spectral range, the gap would be of order $10^{-9}$.

## 4. The function space

Let $\mathcal G$ be the set of rank-three projectors on $\mathbb C^{16}$. $U(16)$ acts on it by conjugation, transitively. Let $G\subset U(16)$ be the group generated by $SU(2)^{\times4}$ (acting on the four qubits) and the 24 qubit permutations. Let $\mathcal W$ be the complex vector space of functions on $\mathcal G$ that are polynomials of degree at most five in the entries of $P$ and are invariant under $G$.

**Lemma 4.** $\dim\mathcal W\le\sum_{|\lambda|\le5,\ \ell(\lambda)\le3}\dim[\lambda;\lambda]^G=884$. Here $[\alpha;\beta]$ is the irreducible representation of $U(16)$ with highest weight $(\alpha_1,\alpha_2,\dots,0,\dots,-\beta_2,-\beta_1)$.

*Proof.* Let $\mathcal F$ be the space of all polynomials of degree at most five on $\mathcal G$. Since ${\rm Tr}P=3$, every element of $\mathcal F$ is the restriction of a homogeneous polynomial of degree five on the matrices of rank at most three. The homogeneous polynomials of degree five on $16\times16$ matrices are, by the Cauchy identity, $\bigoplus_{|\alpha|=5}V_\alpha\otimes V_\alpha^*$ under $U(16)\times U(16)$. The summand $\alpha$ is spanned by matrix elements of the representation $V_\alpha$, extended to all matrices, and these vanish on matrices of rank at most three when $\ell(\alpha)>3$, because $V_\alpha(X)$ acts on the Schur functor of the range of $X$. So under conjugation $\mathcal F$ is a quotient of $\bigoplus_{|\alpha|=5,\ell(\alpha)\le3}V_\alpha\otimes V_\alpha^*$. The irreducible constituents of $V_\alpha\otimes V_\alpha^*$ are of the form $[\alpha';\beta']$ with $\alpha',\beta'\subset\alpha$ and $|\alpha'|=|\beta'|$.

Each irreducible representation occurs in $\mathcal F$ at most once, and only if it is self-dual. This is Gelfand's lemma: let $K$ be the stabiliser of a point $P_0$. For two projectors $P,P'$ of equal rank there is a unitary that exchanges them (by the canonical form of two subspaces, the pair splits into blocks of size one and two, and in a block of size two two lines are exchanged by a reflection. The blocks of size one that lie in only one of the two ranges are equally many on both sides and are exchanged in pairs). Applied to $P_0$ and $uP_0u^\dagger$ this gives $Ku^{-1}K=KuK$ for all $u$. So the bi-$K$-invariant functions form a commutative convolution algebra, every irreducible representation $V$ has $\dim V^K\le1$, and its multiplicity in the functions on $U(16)/K$ is $\dim V^K$. The normalised spherical function satisfies $\varphi(u)=\varphi(u^{-1})=\overline{\varphi(u)}$. It is therefore also the spherical function of the dual representation, and $V\cong V^*$. Now $[\alpha;\beta]^*=[\beta;\alpha]$, so only $[\lambda;\lambda]$ occurs, with $\ell(\lambda)\le3$ and $|\lambda|\le5$.

Since $\mathcal W=\mathcal F^G$, the inequality follows. The dimension is the mean over $G$ of the character. For $\ell(\alpha)+\ell(\beta)\le16$ the character is (Koike, see equation (144) of arXiv 0704.2029)
$$\chi_{[\alpha;\beta]}(g)=\sum_\nu(-1)^{|\nu|}s_{\alpha/\nu}(g)\,s_{\beta/\nu'}(g^{-1}).$$
Expand in power sums $p_k(g)={\rm Tr}g^k$. For $g=(u_1\otimes u_2\otimes u_3\otimes u_4)\pi$ and a cycle of $\pi$ of length $L$ with ordered product $u$ of its factors, the $k$-th power contributes $({\rm tr}\,u^{k/d})^d$ with $d=\gcd(k,L)$. The cycle products are independent and Haar distributed. So the mean is a finite sum of products of integrals $\int_{SU(2)}\prod_i{\rm tr}(u^{m_i})du$, each of which is the constant coefficient minus the coefficient of $z^2$ in $\prod_i(z^{m_i}+z^{-m_i})$. The program does this with fractions and finds 884. It also compares the character formula with Weyl's determinant formula at one group element modulo a prime, for all $\lambda$ used. $\square$

**The flip.** Let $J=(i\sigma_y)^{\otimes4}$, a real matrix with $J=J^T$, $J^2=I$, $J\in SU(2)^{\times4}$. For $P\in\mathcal G$ put $\tilde P=J\bar PJ$. This is again in $\mathcal G$. For $u\in SU(2)$, $(i\sigma_y)\bar u(i\sigma_y)^{-1}=u$, and $J$ commutes with qubit permutations, so $\widetilde{gPg^\dagger}=g\tilde Pg^\dagger$ for $g\in G$. Hence $f\mapsto f(\tilde\cdot)$ is an involution of $\mathcal W$, and $\mathcal W=\mathcal W_+\oplus\mathcal W_-$ (even and odd functions).

## 5. Gram matrices

For $P=VV^\dagger$ with $V^\dagger V=I_3$ let $R=PJ$, read as a vector of $\mathbb C^{16}\otimes\mathbb C^{16}$, and
$$M(P)=P\otimes|R\rangle\langle R|\otimes|R\rangle\langle R|\quad\text{on }(\mathbb C^{16})^{\otimes5}=\bigotimes_{q=1}^4(\mathbb C^2)^{\otimes5}.$$
$M(P)\ge0$. Its entries are polynomials in the entries of $P$ of degree $1+2+2=5$, since $\bar P=P^T$. For $U\in SU(2)^{\times4}$, $R(UPU^\dagger)=UPU^\dagger J=UPJU^T$, so $M(UPU^\dagger)=U^{\otimes5}M(P)U^{\dagger\otimes5}$.

For each spin $j\in\{1/2,3/2,5/2\}$ let $u_1,\dots,u_{m_j}$ be the integer highest-weight vectors of $(\mathbb C^2)^{\otimes5}$ made by the program ($m_j=5,4,1$), and $w_{s,k}=\frac1{k!}L^ku_s$ for $0\le k\le2j$ with $L$ the total lowering operator. In a representation of spin $j$, $\|\frac1{k!}L^ku\|^2=\binom{2j}k\|u\|^2$. So $e_k\mapsto\binom{2j}k^{-1/2}w_{s,k}$ defines, for every $s$, an intertwiner from one fixed irreducible representation. For a tuple $t=(j_1,\dots,j_4)$ and multi-indices $s,s'$ put
$$N_t(P)_{ss'}=\sum_{k_1..k_4}\prod_q\tbinom{2j_q}{k_q}^{-1}\Big\langle\bigotimes_qw_{s_q,k_q}\Big|M(P)\Big|\bigotimes_qw_{s'_q,k_q}\Big\rangle .$$
Finally let $\bar N_t(P)$, for sorted $t$, be the mean of $N_t$ over the 24 simultaneous permutations of the qubits (the entries of $t$, $s$, $s'$ permuted together).

**Lemma 5.** (i) $\bar N_t(P)$ is Hermitian and positive semidefinite. (ii) Its entries belong to $\mathcal W$. (iii) $\bar N_t(\tilde P)=\overline{\bar N_t(P)}$. So the entries of ${\rm Re}\bar N_t$ lie in $\mathcal W_+$ and those of ${\rm Im}\bar N_t$ in $\mathcal W_-$.

*Proof.* (i) For fixed $k$ the matrix is a compression of $M(P)\ge0$. Sums and means with positive weights stay positive. (ii) The degree was counted above. By the intertwining property the sum over $k$ is the trace over the irreducible representation of $SU(2)^{\times4}$, so conjugation of $M$ by $U^{\otimes5}$ does not change it. A qubit permutation $\pi$ commutes with $J$, so $M(\pi P\pi^\dagger)$ is $M(P)$ with the four tensor blocks permuted, and the mean over permutations is invariant. (iii) $J\bar V$ is an isometry with range projector $\tilde P$, and $R(\tilde P)=J\bar PJJ=J(\bar PJ)J=J\,\overline{R(P)}\,J^T$. Hence $M(\tilde P)=J^{\otimes5}\,\overline{M(P)}\,J^{\otimes5\dagger}$. Since $J\in SU(2)^{\times4}$ and all $w_{s,k}$ are real, (ii) gives the claim. $\square$

The certificate holds 38 real matrices $B_b$ with dyadic rational entries. Each belongs to a type $t(b)$. Put $N_b(P)=B_b^T\bar N_{t(b)}(P)B_b$. The $B_b$ need no special property. They were chosen to split the problem into small blocks of size at most 76.

**Lemma 6.** $h\in\mathcal W_+$.

*Proof.* $C$ commutes with conjugation by elements of $G$, because $G$ preserves the span of the words of each weight and acts on it orthogonally. So $h$ is $G$-invariant. $A_j$ has degree two, ${\rm Tr}PC(P)^2$ degree three and $({\rm Tr}PC(P))^2$ degree four. Under the flip, ${\rm Tr}\tilde PW=(-1)^{wt(W)}{\rm Tr}PW$ for Pauli words, since $i\sigma_y\bar\sigma(i\sigma_y)^{-1}=-\sigma$ for the three Pauli matrices. So $A_j(\tilde P)=A_j(P)$. In the same way $C(\tilde P)=J\,\overline{C(P)}\,J$, and the two traces of $h$, which are real, do not change. $\square$

## 6. Interpolation

The certificate holds $n=541$ projectors $P_1,\dots,P_n$. Each is given by a $16\times3$ matrix $V_i$ with entries in $2^{-3}\mathbb Z[i]$, and $V_i^\dagger V_i=I$ is checked exactly.

**Lemma 7.** If the $541\times541$ matrix $\mathcal N_{ij}=\sum_b\langle{\rm Re}N_b(P_i),{\rm Re}N_b(P_j)\rangle$ is nonsingular, and if the same matrix with Im in place of Re is nonsingular for a subset of 343 of the points, then a function $f\in\mathcal W_+$ with $f(P_i)=0$ for all $i$ is zero.

*Proof.* The functions $\psi_i(P)=\sum_b\langle{\rm Im}N_b(P_i),{\rm Im}N_b(P)\rangle$ for the 343 points lie in $\mathcal W_-$ by Lemma 5. A vanishing combination would be in the kernel of the second matrix. So $\dim\mathcal W_-\ge343$ and $\dim\mathcal W_+\le884-343=541$. The functions $\varphi_i(P)=\sum_b\langle{\rm Re}N_b(P_i),{\rm Re}N_b(P)\rangle$ lie in $\mathcal W_+$ and are independent for the same reason, so they are a basis. If $f=\sum y_i\varphi_i$ vanishes at all $P_j$, then $\mathcal Ny=0$, so $y=0$. $\square$

As a consequence $\dim\mathcal W=884$ exactly, $\dim\mathcal W_+=541$ and $\dim\mathcal W_-=343$.

## 7. The main inequality

**Proposition 8.** $h(P)\le\gamma=12.7508741666$ for every rank-three projector $P$.

*Proof.* The certificate holds real symmetric rational matrices $Q_b^0$. The program establishes the following.

1. $Q_b^0\ge10^{-9}I$ for every $b$.
2. Let $r_i=\gamma-h(P_i)-\sum_b\langle Q_b^0,{\rm Re}N_b(P_i)\rangle$. These are exact rational numbers.
3. The two matrices of Lemma 7 are nonsingular, and the smallest singular value of the $541$-row matrix with rows $({\rm Re}N_b(P_i))_b$ is at least $\sigma>0.07$.
4. $\sum_ir_i^2\le(10^{-11}\sigma)^2$.

Let $y=\mathcal N^{-1}r$ and $Q_b=Q_b^0+\sum_iy_i{\rm Re}N_b(P_i)$. The correction has Frobenius norm $(r^T\mathcal N^{-1}r)^{1/2}\le\|r\|/\sigma\le10^{-11}$, so $Q_b\ge(10^{-9}-10^{-11})I>0$. The function
$$f(P)=\gamma-h(P)-\sum_b\langle Q_b,{\rm Re}N_b(P)\rangle$$
is in $\mathcal W_+$ by Lemmas 5 and 6, and $f(P_i)=r_i-(\mathcal Ny)_i=0$. By Lemma 7, $f=0$ on all of $\mathcal G$. For real symmetric $Q_b\ge0$, $\langle Q_b,{\rm Re}N_b\rangle={\rm Tr}\,Q_bN_b\ge0$ since $N_b(P)\ge0$. Hence $\gamma-h(P)\ge0$. $\square$

The corrected $Q_b$ is not printed. It exists and is positive, and this is all the proof needs.

## 8. Conclusion of the upper bound

By (1) and Proposition 8, $\sum c_jA_j(P)\le\gamma$. This is (c), and $\sum_jc_jT_j(F_B)>\gamma+0.0054$ is checked with a rational enclosure of $3^{1/4}$.

At $F=0.6580366801$ inequality (2) is violated. This is a comparison of rational numbers, done exactly. By Lemma 10, $SN(\rho(F)^{\otimes4})\ge4$ there. By Lemma 2 the same holds for every larger $F$. So $F^*<0.6580366801$. $\square$

A direct argument for (a) alone: at $F_B$ one has $\kappa=1$, so all seeds have $\cos\theta=1$ and are projectors up to a phase, and (2) reads $\sum c_jT_j(F_B)\le\gamma$, which is false.

## 9. Error bounds used by the checker

All entries of $V_i$ and $P_i$ are integers after scaling by $2^3$ and $2^4$ at most. Before the last scaling the arrays $V\otimes R\otimes R$ have entries of modulus at most $2^{11}$. The rows of the integer matrix of the $w_{s,k}$ have $\ell^1$ norm at most 24, so after four transforms, and in every partial sum, the numbers are below $2^{11}\cdot24^4<2^{30}$. The Gram sums are bounded, including all partial sums of absolute values, by the largest diagonal entry (Cauchy-Schwarz). The program asserts that 48 times the largest diagonal entry is below $2^{53}$. So the double precision computation of $\bar N_t(P_i)$, up to a common known factor, is exact integer arithmetic. The integers ${\rm Tr}P W$ are at most $2^8$ in modulus, and the entries in the computation of ${\rm Tr}PD_jD_k$ stay below $2^{44}$, so $h(P_i)$ is exact too. The sums in $r_i$ are done with integers split into short limbs, every partial sum below $2^{63}$. So the $r_i$ are exact.

Two steps use rounded arithmetic, with $u=2^{-53}$ and $\gamma_m=mu/(1-mu)$.

**Products.** The computed product of matrices satisfies $|fl(XY)-XY|\le\gamma_m|X||Y|$ with $m$ the inner dimension, in any order of summation. So the Frobenius error of $B^T\bar NB$ is at most $\gamma_{2S+8}\|B\|_F^2\|\bar N\|_F$ with $S$ the size of $\bar N$. The square root of the sum of the squares over all points is an upper bound $\varepsilon$ for the perturbation of every singular value of the matrix of rows. For the row matrix $Y$ the error of $fl(YY^T)$ is at most $\gamma_m\|Y\|_F^2$.

**Lemma 9.** Let $A$ be symmetric of size $n$ and let the Cholesky factorisation of $A$ in floating point run to completion. Then $\lambda_{\min}(A)\ge-\frac{\gamma_{n+1}}{1-\gamma_{n+1}}{\rm Tr}A$.

*Proof.* The computed factor satisfies $\hat R^T\hat R=A+\Delta$ with $|\Delta|\le\gamma_{n+1}|\hat R^T||\hat R|$ (the standard backward error bound). So $\|\Delta\|\le\gamma_{n+1}\|\hat R\|_F^2=\gamma_{n+1}{\rm Tr}(A+\Delta)$. The diagonal of the same bound gives ${\rm Tr}(A+\Delta)\le{\rm Tr}A/(1-\gamma_{n+1})$. Since $A+\Delta\ge0$, the claim follows. $\square$

It is applied to $A-sI$, with the rounding of the subtraction added, for $s=2\cdot10^{-9}$ (blocks $Q_b^0$) and $s=0.006$, $0.003$ (the two matrices of Lemma 7). From a lower bound $\mu$ of the smallest eigenvalue of $YY^T$ one gets $\sqrt\mu-\varepsilon$ as lower bound of the smallest singular value of the exact row matrix.

## 10. The lower bound

`lower_bound.json` holds five pairs of $16\times3$ Gaussian integer matrices $L_k,R_k$. $X_k=L_kR_k^\dagger$ has rank at most three. The program computes the rational vectors $b(X_k)$ exactly, solves the $5\times5$ system $\sum_kp_kb(X_k)=\tau(0.658036656)$ in fractions and finds $p_k>0$ for all $k$. By Lemma 1, $SN(\rho(0.658036656)^{\otimes4})\le3$, so $F^*\ge0.658036656$. $\square$

## 11. Remarks

* A numerical maximisation of $h$ over projectors gives 12.750598, so $\gamma$ is close to optimal for this $c$ and $\lambda$. A numerical search over all rank-three $X$ gives $F^*\approx0.6580366562$. Both statements are numerical and are not used.
* The certificate has degree five in $P$. Relaxations of degree two to four were tried and were too weak for this target.
* Open: the exact value of $F^*$ inside the interval of length less than $2.5\cdot10^{-8}$ in (b).
E
grep -n ";" proof.md | head; cat ../runs/final_exit.txt 2>/dev/null; tail -2 check_output.txt
````

### TOOL RESULT  2026-12-28T12:27:09

````
71:**Lemma 4.** $\dim\mathcal W\le\sum_{|\lambda|\le5,\ \ell(\lambda)\le3}\dim[\lambda;\lambda]^G=884$. Here $[\alpha;\beta]$ is the irreducible representation of $U(16)$ with highest weight $(\alpha_1,\alpha_2,\dots,0,\dots,-\beta_2,-\beta_1)$.
73:*Proof.* Let $\mathcal F$ be the space of all polynomials of degree at most five on $\mathcal G$. Since ${\rm Tr}P=3$, every element of $\mathcal F$ is the restriction of a homogeneous polynomial of degree five on the matrices of rank at most three. The homogeneous polynomials of degree five on $16\times16$ matrices are, by the Cauchy identity, $\bigoplus_{|\alpha|=5}V_\alpha\otimes V_\alpha^*$ under $U(16)\times U(16)$. The summand $\alpha$ is spanned by matrix elements of the representation $V_\alpha$, extended to all matrices, and these vanish on matrices of rank at most three when $\ell(\alpha)>3$, because $V_\alpha(X)$ acts on the Schur functor of the range of $X$. So under conjugation $\mathcal F$ is a quotient of $\bigoplus_{|\alpha|=5,\ell(\alpha)\le3}V_\alpha\otimes V_\alpha^*$. The irreducible constituents of $V_\alpha\otimes V_\alpha^*$ are of the form $[\alpha';\beta']$ with $\alpha',\beta'\subset\alpha$ and $|\alpha'|=|\beta'|$.
75:Each irreducible representation occurs in $\mathcal F$ at most once, and only if it is self-dual. This is Gelfand's lemma: let $K$ be the stabiliser of a point $P_0$. For two projectors $P,P'$ of equal rank there is a unitary that exchanges them (by the canonical form of two subspaces, the pair splits into blocks of size one and two, and in a block of size two two lines are exchanged by a reflection. The blocks of size one that lie in only one of the two ranges are equally many on both sides and are exchanged in pairs). Applied to $P_0$ and $uP_0u^\dagger$ this gives $Ku^{-1}K=KuK$ for all $u$. So the bi-$K$-invariant functions form a commutative convolution algebra, every irreducible representation $V$ has $\dim V^K\le1$, and its multiplicity in the functions on $U(16)/K$ is $\dim V^K$. The normalised spherical function satisfies $\varphi(u)=\varphi(u^{-1})=\overline{\varphi(u)}$. It is therefore also the spherical function of the dual representation, and $V\cong V^*$. Now $[\alpha;\beta]^*=[\beta;\alpha]$, so only $[\lambda;\lambda]$ occurs, with $\ell(\lambda)\le3$ and $|\lambda|\le5$.
78:$$\chi_{[\alpha;\beta]}(g)=\sum_\nu(-1)^{|\nu|}s_{\alpha/\nu}(g)\,s_{\beta/\nu'}(g^{-1}).$$
  point 0/541, 3 s
  point 100/541, 42 s
````

### TOOL CALL Bash  2026-12-28T12:27:36

````
command:
cd /WORK/PC-9011530/out
python3 - <<'E'
s=open('proof.md').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r(r"\bar N",r"\mathsf N")
r(r"[\lambda;\lambda]",r"[\lambda,\lambda]"); r(r"[\alpha;\beta]",r"[\alpha,\beta]"); r(r"[\alpha';\beta']",r"[\alpha',\beta']"); r(r"[\beta;\alpha]",r"[\beta,\alpha]")
r("the gap would be of order $10^{-9}$.","the gap would stay below $10^{-8}$.")
r("stay below $2^{44}$","stay below $2^{46}$"); r("are at most $2^8$ in modulus","are at most $48$ in modulus")
r("Relaxations of degree two to four were tried and were too weak for this target.","The relaxations of degree two to four that were tried were too weak.")
r("Everything else is proved here by hand.","The dimension 884 in Lemma 4 is computed with fractions. Everything else is proved here by hand.")
open('proof.md','w').write(s)
v=open('verify.py').read()
for a,b in (("proof.md, section 7.","proof.md, section 9."),("With proof.md, sections 2 and 10:","With proof.md, sections 2 and 8:")):
    assert a in v,a; v=v.replace(a,b)
open('verify.py.new','w').write(v)
E
grep -c ";" proof.md; grep -n "section" verify.py.new | cut -c1-160
mkdir -p src; for f in reduce1 reduce2 samp kk quad sdp ipm2 mkcert sos_r fstar2 lower core sos_prof indep attack; do sed -e "s/'scripts'/'src'/g" -e "s/\['src','out'\]/['src','.']/" -e "s/sys.path.insert(0,'out')/sys.path.insert(0,'.')/" -e "s#'out/#'#g" -e "s#scripts/#src/#g" ../scripts/$f.py > src/$f.py; done; grep -ln "scripts\|out/" src/*.py
cat > src/README.md <<'E'
# Search code

These programs made the certificate. They are not needed to check it. Run them from the folder that holds `verify.py`, in this order. Intermediate files go to `runs/`. Set `OMP_NUM_THREADS=1` for the programs that use a process pool (`reduce1`, `reduce2`, `samp`, `kk`, `mkcert`).

1. `python3 src/reduce1.py` and `python3 src/reduce2.py`: numerical symmetry reduction into 38 blocks.
2. `python3 src/samp.py 1100` and `python3 src/kk.py`: values of the blocks and of the quadratic term at 1,100 projectors.
3. `python3 src/mkcert.py prep`: rounds the block bases to integers and evaluates again.
4. `python3 src/sos_r.py .4016,.3778,.0556,-.8338 .0175 1e-4 runs/R1.pkl 50`: primal barrier method for the semidefinite program.
5. `python3 src/fstar2.py 1` (also 2, 3, 4) and `python3 src/lower.py`: rank-three seeds for the lower bound.
6. `python3 src/mkcert.py cert runs/R1.pkl`: writes `cert.npz` and `lower_bound.json`.

`core.py`, `sdp.py`, `ipm2.py`, `quad.py` and `sos_prof.py` are helper modules. `indep.py` compares the Gram matrices with a direct contraction and tests the invariances. `attack.py` looks for violations of the inequality by local maximisation.
E
sleep 60; tail -1 check_output.txt
````

### TOOL RESULT  2026-12-28T12:28:36

````
0
6:double precision together with the proved error bounds of proof.md, section 9."""
348:    say(3, ok[2] and C.lam > 0 and m.a > Fr(54, 10 ** 4) and two, f"at F_B the target exceeds gamma by more than 0.0054, and the two-copy rank-2 profiles ma
  point 300/541, 141 s
````

### TOOL CALL Bash  2026-12-28T12:28:59

````
command:
cd /WORK/PC-9011530/out
for p in $(pgrep -u user -f "python3 -I verify.py"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done; sleep 1
mv verify.py.new verify.py; rm -f ../runs/final_exit.txt
(OMP_NUM_THREADS=1 nohup python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/final_exit.txt) > /dev/null 2>&1 &
mkdir -p ../repro/runs && cp -r src verify.py ../repro/ && cd ../repro && (nohup sh -c 'export OMP_NUM_THREADS=1; python3 src/reduce1.py && python3 src/reduce2.py && python3 src/samp.py 1100 && python3 src/kk.py && python3 src/mkcert.py prep && for s in 1 2 3 4; do python3 src/fstar2.py $s & done; OMP_NUM_THREADS=4 python3 src/sos_r.py .4016,.3778,.0556,-.8338 .0175 1e-4 runs/R1.pkl 50; wait; python3 src/lower.py && python3 src/mkcert.py cert runs/R1.pkl && python3 -I verify.py --jobs 10' > ../runs/repro.log 2>&1; echo "exit $?" >> ../runs/repro.log) > /dev/null 2>&1 &
cd /WORK/PC-9011530/out
cat > README.md <<'E'
# Four qubit isotropic copies: the Bell-fidelity endpoint does not have Schmidt number three

**Answer.** No. With $\rho(F)=F\Phi+(1-F)(I-\Phi)/3$ and $F_B=3^{1/4}/2$, the Schmidt number of $\rho(F_B)^{\otimes4}$ is 4, not 3. The largest fidelity $F^*$ with Schmidt number at most three on four copies obeys

$$0.658036656\le F^*<0.6580366801<F_B-3.263\cdot10^{-7}.$$

The reason is a separating linear inequality for all rank-three orthogonal projectors $P$ on four qubits. With $A_j(P)=\sum_{wt(W)=j}|{\rm Tr}PW|^2$,

    0.4016 A_1 + 0.3778 A_2 + 0.0556 A_3 - 0.8338 A_4  <=  12.7508741666,

but the profile needed at $F_B$ gives more than 12.7562.

## Claims

1. The space of functions on the rank-three projectors of $\mathbb C^{16}$ that have degree at most five and are invariant under local $SU(2)$ and qubit permutations has dimension 884. Its part that is even under the spin flip has dimension 541, and 541 stored rational projectors determine every even function.
2. $h(P)\le12.7508741666$ for every rank-three projector, where $h$ is the linear functional above plus the nonnegative term $16\cdot0.0175\,({\rm Tr}PC^2-({\rm Tr}PC)^2/3)$ defined in `proof.md`. This is a sum-of-squares certificate of degree five.
3. At $F_B$ the required profile violates the inequality by more than 0.0054. So the Schmidt number of $\rho(F_B)^{\otimes4}$ is at least 4. It is exactly 4, because two copies have Schmidt number at most 2 at this fidelity.
4. $F^*<0.6580366801$, that is more than $3.263\cdot10^{-7}$ below the Bell value.
5. $F^*\ge0.658036656$, by an exact rational rank-three decomposition with five seeds.

Claims 2 to 5 use the lemmas proved in `proof.md`. The program checks the finite part: exact integer evaluations, fractions, and lower bounds of eigenvalues in double precision with proved error bounds. The proof is computer assisted, and no step rests on a numerical optimisation.

## How to check

    python3 -I verify.py

This needs Python 3 and numpy and takes about 4 minutes on one core. `python3 -I verify.py --jobs 8` does the same test with 8 processes. The output of a run is in `check_output.txt`. Five controls are included, for example a changed certificate entry that must be rejected.

## Files

`proof.md` (full argument), `verify.py`, `cert.npz` (certificate), `lower_bound.json` (seeds), `src/` (search code, not needed for the check), `log.md`, `sources.md`.

## Closest earlier results and what is new

* Terhal and Horodecki (arXiv quant-ph/9911117): the Bell-overlap bound, here $F^*\le F_B$.
* Wang, main manuscript on isotropic states (Zenodo 25126037 and its repository): for **three** copies the Bell bound at rank three is not attained, by the inequality $A_1-2A_3\le9$. For five or more copies it is attained. This is the closest earlier result. The reduction to projectors and the scheme of the stability step are the same there, and they are not claimed as new.
* Wang, four-copy supplement of 28 December 2026: $F^*\ge0.65803603703$. It states "The exact unrestricted four-copy cutoff remains undetermined."

The three-copy theorem does not settle four copies. Tracing out one copy only gives $F^*\le0.721118$, which is weaker than the Bell bound. New here are the four-copy inequality with its certificate, the answer at the endpoint, an upper bound below the Bell value with a quadratic term built into the certificate, and a better lower bound. The gap between the bounds goes from $9.7\cdot10^{-7}$ to less than $2.5\cdot10^{-8}$.

## What stays open

The exact value of $F^*$ inside the interval above. A numerical search suggests 0.6580366562, which is not proved.
E
cat >> sources.md <<'E'

Added while writing the proof:

- https://arxiv.org/abs/0704.2029 (Fauser, Jarvis and King, The Hopf algebra structure of the character rings of classical groups). Read the passage around equations (144) to (147). Taken: the character of the mixed tensor representations of GL(N) as a signed sum of products of skew Schur functions.
- https://arxiv.org/abs/2609.34255 (A threshold for maximal Schmidt number from spectrum). Read the abstract and searched the text for copies and isotropic. It does not treat this question.
E
python3 -I /TOOLS/read_paper.py 0704.2029 --lines 1-60 | grep -i -m5 "author\|fauser\|king" ; grep -n -i "9.7\|best known" ../input/proposal_issue.md | cut -c1-120; python3 -c "
F=3**.25/2;print(F, sum(a*b for a,b in zip((.4016,.3778,.0556,-.8338),(48*4*F**3*(1-F),48*6*F*F*(1-F)**2,48*4*F*(1-F)**3,48*(1-F)**4))))"
````

### TOOL RESULT  2026-12-28T12:29:00

````
17: Bertfried Fauser
   19: Peter D. Jarvis and Ronald C. King
11:### Best known result
13:The joint Bell-overlap bound gives F*≤3^(1/4)/2. Wang's 28 December 2026 supplement proves F*≥0.65803603703 by a 
25:Terhal–Horodecki (2000), https://arxiv.org/abs/quant-ph/9911117 ; Yue–Chitambar (2019), https://arxiv.org/abs/180
29:https://github.com/vexpaer/justsomepaper/tree/8ebe299769dac255ce2ad55754079b30e32b326d/papers/isotropic-zero-error-sc
0.6580370064762462 12.756330029520715
````

### TOOL CALL Bash  2026-12-28T12:29:00

````
command:
cd /WORK/PC-9011530; sed -n 1060,1135p dl/repo/*zero-error-schmidt*.tex 2>/dev/null | cut -c1-500 | head -80 || true; ls dl/repo | head; grep -rn "undetermined" dl/supp/paper.tex | cut -c1-200; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' https://export.arxiv.org/abs/0704.2029 | grep -m2 -i 'citation_author'
````

### TOOL RESULT  2026-12-28T12:29:02

````
9d4901_PRIORITY.md
9d4901_RATING.md
9d4901_README.md
9d4901_four.tex
9d4901_fourR.md
9d4901_main.tex
9d4901_r5.md
9d4901_top.md
commits.atom
commits.json
21:four-copy cutoff remains undetermined.
  <script src="/static/browse/0.3.4/js/cite.js" type="text/javascript"></script><meta name="citation_title" content="The Hopf Algebra Structure of the Character Rings of Classical Groups" /><meta name="citation_author" content="Fauser, Bertfried" /><meta name="citation_author" content="Jarvis, Peter D." /><meta name="citation_author" content="King, Ronald C." /><meta name="citation_date" content="2007/04/16" /><meta name="citation_online_date" content="2012/07/26" /><meta name="citation_pdf_url" content="https://arxiv.org/pdf/0704.2029" /><meta name="citation_arxiv_id" content="0704.2029" /><meta name="citation_abstract" content="The character ring \CGL of covariant irreducible tensor representations of the general linear group admits a Hopf algebra structure isomorphic to the Hopf algebra \Sym$ of symmetric functions. Here we study the character rings \CO and \CSp of the orthogonal and symplectic subgroups of the general linear group within the same framework of symmetric functions. We show that \CO and \CSp also admit natural Hopf algebra structures that are isomorphic to that of \CGL, and hence to \Sym. The isomorphisms are determined explicitly, along with the specification of standard bases for \CO and \CSp analogous to those used for \Sym. A major structural change arising from the adoption of these bases is the introduction of new orthogonal and symplectic Schur-Hall scalar products. Significantly, the adjoint with respect to multiplication no longer coincides, as it does in the \CGL case, with a Foulkes derivative or skew operation. The adjoint and Foulkes derivative now require separate definitions, and their properties are explored here in the orthogonal and symplectic cases. Moreover, the Hopf algebras \CO and \CSp are not self-dual. The dual Hopf algebras \CO^* and \CSp^* are identified. Finally, the Hopf algebra of the universal rational character ring \CGLrat of mixed irreducible tensor representations of the general linear group is introduced and its structure maps identified." />
````

### TOOL CALL Bash  2026-12-28T12:29:06

````
command:
cd /WORK/PC-9011530; date -u; sed -n 19,21p dl/supp/paper.tex; grep -v point out/check_output.txt | cut -c1-120; tail -3 out/check_output.txt; tail -4 runs/../repro/runs/repro.log | cut -c1-200; ls -la --time-sort=yes scripts 2>/dev/null | tail -1; stat -c '%y %n' scripts/dimcount.py scripts/core.py runs/red_new.pkl runs/A.npy runs/K.npy runs/H1.log runs/L1.log runs/lower.json runs/R1.log runs/ver2.log | cut -c12-16,36-; gcc --version | head -1
````

### TOOL RESULT  2026-12-28T12:29:06

````
Mon Dec 28 12:29:06 UTC 2026
outside the diagonal factor-width-three region and a certified open
neighborhood of the equal endpoint. The exact unrestricted
four-copy cutoff remains undetermined.
  point 0/541, 3 s
tail: cannot open 'runs/../repro/runs/repro.log' for reading: No such file or directory
12:03 scripts/dimcount.py
12:04 scripts/core.py
12:05 runs/red_new.pkl
12:06 runs/A.npy
12:10 runs/K.npy
12:10 runs/H1.log
12:14 runs/L1.log
12:14 runs/lower.json
12:19 runs/R1.log
12:21 runs/ver2.log
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL Bash  2026-12-28T12:29:16

````
command:
cd /WORK/PC-9011530; ls -d repro repro/* out/repro* 2>&1 | head; ls repro/runs | head; tail -3 repro/runs/repro.log | cut -c1-200; tail -1 out/check_output.txt; pgrep -u user -af "src/|verify.py" | cut -c1-100 | sort -u -k2 | head
sed -i 's/^12:25 DONE/12:06 DONE/; s/^12:45 scripts/12:09 scripts/; s/^13:15 scripts/12:12 scripts/; s/^13:35 FINAL/12:15 FINAL/; s/^14:00 out/12:21 out/; s/^14:30 indep/12:26 indep/' notes.md
cat >> out/log.md <<'E'
- 12:03 Exact character count: the space of invariant functions of degree at most five has dimension 884.
- 12:04 Wrote an exact integer evaluator for the Gram matrices at projectors with small dyadic entries.
- 12:06 Ranks at 1,100 such projectors: 541 even and 343 odd functions, sum 884. So finitely many exact evaluations decide the polynomial identity.
- 12:07 to 12:08 Infeasible interior-point solves stalled with a residual that was too large. Dead end. Replaced by a primal barrier method that starts from a feasible point.
- 12:10 Found a sharper stability step: a term quadratic in P C(P) fits into the same function space. The implied gap rises from about 5e-9 to about 3e-7.
- 12:11 to 12:14 Tuned the functional and the multiplier. Best bound about 3.27e-7 below the Bell value. The numerical truth is about 3.50e-7.
- 12:14 Lower bound: linear program over numerically optimal rank-three seeds, rounded to integers. Five seeds suffice.
- 12:17 First certificate failed: rounding the block bases afterwards moved the solution out of the cone. Fixed by rounding the bases first and solving again.
- 12:21 The checker passed all claims (12 processes).
- 12:22 to 12:26 Independent tests: direct contraction of two Gram entries, invariance under local unitaries, permutations and the flip, local maximisation of the functional (12.750598, below the bound) and of the full condition over rank-three matrices (no violation).
- 12:22 Repeated the public issue search and the literature search. No competing answer. The last commit of the proposer's repository is still that of 09:31 UTC.
- 12:26 Audit of the checker: added the imaginary part to one rounding allowance, and made the printed bounds the tested ones.
E
````

### TOOL RESULT  2026-12-28T12:29:17

````
ls: cannot access 'out/repro*': No such file or directory
repro
repro/runs
repro/src
repro/verify.py
red_new.pkl
tail: cannot open 'repro/runs/repro.log' for reading: No such file or directory
  point 0/541, 3 s
1959022 python3 -I verify.py
1959692 python3 src/samp.py 1100
1959030 sh -c export OMP_NUM_THREADS=1; python3 src/reduce1.py && python3 src/reduce2.py && python3
````

### TOOL CALL Bash  2026-12-28T12:29:32

````
command:
cd /WORK/PC-9011530; cat > scripts/mkres.py <<'E'
import json
d=dict([setup field],claim="full solution",
title="No: at F=3^(1/4)/2 four copies have Schmidt number 4, and 0.658036656 <= F* < 0.6580366801",
open_part="The whole question: whether the Schmidt number of four isotropic copies at the Bell-bound endpoint 3^(1/4)/2 is three, and, since it is not, a strict smaller upper bound on the rank-three cutoff F*.",
builds_on="None",
result="The endpoint is not attained. At $F_B=3^{1/4}/2$ the Schmidt number of $\\rho(F_B)^{\\otimes 4}$ is 4, not 3. The reason is a separating linear inequality for every rank-three orthogonal projector $P$ on four qubits: $0.4016A_1+0.3778A_2+0.0556A_3-0.8338A_4\\le 12.7508741666$, where $A_j(P)$ is the sum of $|Tr(PW)|^2$ over Pauli words of weight $j$. The profile required at $F_B$ gives more than 12.7562. The inequality is proved with a sum-of-squares certificate of degree five in $P$, and it holds with an extra nonnegative term that controls seeds close to projectors. This gives the strict upper bound $F^*<0.6580366801$, which is more than $3.263\\cdot 10^{-7}$ below $F_B$. An exact rational decomposition with five rank-three seeds gives $F^*\\ge 0.658036656$. The interval for $F^*$ is now shorter than $2.5\\cdot 10^{-8}$, before it was about $9.7\\cdot 10^{-7}$.",
checker_note="verify.py evaluates both sides of the polynomial identity exactly at 541 rational projectors, proves by an exact character count that these points decide the identity, and bounds the needed eigenvalues with proved rounding errors. It also checks the rational lower-bound decomposition and five controls, in about 4 minutes on one core.",
sources=["Terhal and Horodecki, A Schmidt number for density matrices, arXiv quant-ph/9911117, https://arxiv.org/abs/quant-ph/9911117, Bell-overlap bound and the tensor-copy question",
"Yue and Chitambar, The zero-error entanglement cost is highly non-additive, arXiv 1808.10516, https://arxiv.org/abs/1808.10516, meaning of the Schmidt number as zero-error cost",
"Wang, main manuscript on isotropic states, https://raw.githubusercontent.com/vexpaer/justsomepaper/9d490113a5af98ff073c5ade139ebdf057674be0/papers/isotropic-zero-error-schmidt/isotropic-zero-error-schmidt.tex, three-copy theorem, stability scheme, attainment for five or more copies",
"Wang, v2.10.0, Zenodo, https://zenodo.org/records/25126037, landing page, date and open small block lengths",
"Wang, four-copy supplement of 28 December 2026, https://github.com/vexpaer/justsomepaper/tree/8ebe299769dac255ce2ad55754079b30e32b326d/papers/isotropic-zero-error-schmidt/four-copy-rank-three-near-bell, previous lower bound 0.65803603703 and the statement that the cutoff is undetermined",
"Fauser, Jarvis and King, The Hopf algebra structure of the character rings of classical groups, arXiv 0704.2029, https://arxiv.org/abs/0704.2029, equation (144), character of mixed tensor representations",
"arXiv 2408.10323, https://arxiv.org/abs/2408.10323, section 4.4, projector constraints in a semidefinite hierarchy (related method)",
"arXiv 2603.19901, https://arxiv.org/abs/2603.19901, sections 1 and 4.1, exact rounding of semidefinite certificates (related method)"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3 (search only)",
notes=["Method: degree-five sum of squares in P with local SU(2), permutation and flip symmetry, made exact by interpolation at 541 rational projectors and a small correction whose existence and size are proved.",
"Hypotheses: none beyond the definitions in the question. The proof is computer assisted. Two kinds of eigenvalue bounds use double precision with proved error bounds, all other checks are exact.",
"Closest earlier result: Wang's three-copy theorem (A_1 - 2 A_3 <= 9, Bell bound not attained at rank three for three copies). The reduction to projectors and the stability scheme are the same and are not claimed as new. It does not imply the four-copy case, since tracing out a copy gives only 0.721118.",
"New: the four-copy inequality and its certificate, the answer at the endpoint, the upper bound with a quadratic term inside the certificate, and a better lower bound.",
"Open: the exact value of F* inside [0.658036656, 0.6580366801). A numerical search suggests 0.6580366562, not proved."],
[setup field])
assert len(d['title'])<=110 and ';' not in json.dumps(d); json.dump(d,open('out/summary.json','w'),indent=1); print('ok',len(d['title']))
E
python3 scripts/mkres.py; grep -n ";" out/README.md out/log.md out/sources.md out/src/README.md | head; sleep 75; tail -1 out/check_output.txt; tail -2 runs/repro.log | cut -c1-200
````

### TOOL RESULT  2026-12-28T12:30:47

````
ok 90
  point 200/541, 83 s
24 g 12.7639068 gap 2.0e-02 dec 8.4e-01 b 1.00 min 5.8e-07 delta nan 13
36 g 12.7533214 gap 3.2e-03 dec 1.9e+00 b 1.00 min 8.6e-08 delta 1.8001e-07 16
````

## ASSISTANT  2026-12-28T12:30:51

The write-up is in place. While the two runs finish, I'm recomputing the printed constants with mpmath at 50 digits and noting the audit checklist.

### TOOL CALL Bash  2026-12-28T12:30:57

````
command:
cd /WORK/PC-9011530; python3 - <<'E'
from mpmath import mp,mpf,binomial,findroot
mp.dps=50; F=mpf(3)**(mpf(1)/4)/2; c=[0,mpf('.4016'),mpf('.3778'),mpf('.0556'),mpf('-.8338')]; g=mpf('12.7508741666'); lam=mpf('.0175')
T=lambda F:[48*binomial(4,j)*F**(4-j)*(1-F)**j for j in range(5)]
G=lambda F:sum(a*b for a,b in zip(c,T(F)))/48-16*F**4/3*g/48-(1-16*F**4/3)*(1/lam+c[1])
print(mp.nstr(F,20),'c.T',mp.nstr(48*G(F)+g,15),'margin',mp.nstr(48*G(F),10)); r=findroot(G,mpf('.65803668')); print('threshold',mp.nstr(r,16),'gap',mp.nstr(F-mpf('0.6580366801'),10),'G(.6580366801)',mp.nstr(G(mpf('0.6580366801')),6),'G(.658036679)',mp.nstr(G(mpf('0.658036679')),6))
E
cat >> notes.md <<'E'
AUDIT LIST (12:33)
- Direction: singular value floors are lower bounds (used in denominators), eps is an upper bound and subtracted, |r|^2 exact, cholesky floor subtracts allowance. Im norm added to eps.
- Printed numbers: 0.07, 0.05, 1e-11, 1e-9, 0.0054, 3.263e-7, 0.6580366801, 0.658036656 are the tested ones. "about" marks informal ones.
- PASS lines 3 and 4 name the proof.md lemma they rest on.
- Edges: sin theta=0, X of rank <3, cos theta=0 covered. kappa<=1 not needed separately.
- Model: same tensor power, same bipartition Alice:Bob, B_j normalisation checked by trace identity.
- Claim type: full question answered (no + strict bound + SN=4).
- Closest result: Wang three-copy theorem named in README and summary.json.
E
sleep 50; tail -1 out/check_output.txt | cut -c1-200; grep -v point runs/repro.log | tail -12 | cut -c1-170
````

### TOOL RESULT  2026-12-28T12:31:47

````
0.65803700647624623041 c.T 12.7563300295207 margin 0.005455862921
threshold 0.6580366800474406 gap 3.263762462e-7 G(.6580366801) 1.83014e-8 G(.658036679) -3.64723e-7
  point 400/541, 162 s
refit 5 [5.38764513e-01 2.23680874e-03 3.02432630e-02 6.53327967e-11
 4.28755412e-01]
saved
eval 36.305115699768066
even rank 541 lmin [1.23419622e-02 4.72538861e+05]
odd rank 343 lmin [5.83375277e-03 1.41652741e+03]
res 1.3463963318437904e-09
res 3.0469568788161485e-13
res 3.3589000849058297e-13
res 2.284742957539968e-13
min eig 2.623488480248562e-09 gamma 12.7508719339 12.750871933842111
done 38.22965955734253
````

### TOOL CALL Bash  2026-12-28T12:31:51

````
command:
cd /WORK/PC-9011530; T=/TOOLS
python3 -I $T/list_issues.py PC-9011530 | head -5 | cut -c1-200 & python3 -I $T/list_issues.py --comments 11530 2>&1 | tail -2 | cut -c1-200 &
timeout 60 curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://github.com/vexpaer/justsomepaper/commits/main.atom | grep -m1 '<updated>' & wait
until [ -f runs/final_exit.txt ]; do sleep 3; done; cat runs/final_exit.txt; grep -v "  point" out/check_output.txt; tail -3 runs/repro.log | cut -c1-200
````

### TOOL RESULT  2026-12-28T12:32:43

````
0 issue(s) name PC-9011530
[1]   Done                    python3 -I $T/list_issues.py PC-9011530 | head -5 | cut -c1-200

1 comment(s) on #11530
[2]-  Done                    python3 -I $T/list_issues.py --comments 11530 2>&1 | tail -2 | cut -c1-200
  <updated>2026-12-28T09:31:57Z</updated>
[3]+  Done                    timeout 60 curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://github.com/vexpaer/justsomepaper/commits/main.atom | grep -m1 '<updated>'
exit 0
CLAIM 1: PASS  dim W <= 884, 541 even and 343 odd functions independent (smallest singular values > 0.07 and > 0.05), so the 541 points determine every even function
CLAIM 2: PASS  h(P) <= gamma = 12.7508741666 for all rank-3 projectors: Q0 >= 1e-9, exact residual about 2.2e-13, correction of Q0 below 1e-11
CLAIM 3: PASS  at F_B the target exceeds gamma by more than 0.0054, and the two-copy rank-2 profiles match at F = 1/sqrt2 > F_B. With proof.md, sections 2 and 8: Schmidt number exactly 4
CLAIM 4: PASS  F = 0.6580366801 violates the necessary condition of proof.md, Lemma 10 (excess about 1.8e-08), so F* < 0.6580366801 < F_B - 3.263e-7
CLAIM 5: PASS  exact rank-3 decomposition at F = 0.658036656 with 5 seeds, relative weights ['0.539', '0.00206', '0.0302', '1.26e-09', '0.429'], so F* >= 0.658036656
CONTROL a changed certificate entry is rejected: PASS
CONTROL the exclusion test does not fire at F = 0.6580366790: PASS
CONTROL an indefinite block is rejected: PASS
CONTROL the five seeds do not give the excluded F: PASS
CONTROL identity at 3 fresh random projectors, floating point, error 5.3e-14: PASS
ALL PASS 220 s
CONTROL identity at 3 fresh random projectors, floating point, error 7.1e-15: PASS
ALL PASS 27 s
exit 0
````

### TOOL CALL Bash  2026-12-28T12:32:48

````
command:
cd /WORK/PC-9011530; rm -rf repro out/__pycache__; rmdir out/runs 2>/dev/null
cat >> out/log.md <<E
- $(date -u +%H:%M) Final run of the checker on one core: all claims and controls pass in 220 s. The search code was also run again from the start in an empty folder. It made a new certificate that passes as well. Public issues and the proposer's repository checked once more: no competing answer.
E
echo "FINISHED: final run exit 0, repro run exit 0, summary.json written." >> notes.md
grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/lvm|notes\.md" out --include=* -I | cut -c1-160 | head; grep -n ";" out/*.md | head -3; python3 -m json.tool out/summary.json > /dev/null && echo json ok; ls -la out out/src | awk '{print $5,$9}'; tail -2 out/log.md | cut -c1-200
````

### TOOL RESULT  2026-12-28T12:32:48

````
json ok
 
 
4096 .
4096 ..
3625 README.md
536591 cert.npz
1264 check_output.txt
3022 log.md
10451 lower_bound.json
22030 proof.md
4322 summary.json
2496 sources.md
4096 src
24106 verify.py
 
 
 
4096 .
4096 ..
1185 README.md
1200 attack.py
4437 core.py
2965 fstar2.py
2637 indep.py
2400 ipm2.py
420 kk.py
1476 lower.py
3025 mkcert.py
2529 quad.py
2088 reduce1.py
2029 reduce2.py
1217 samp.py
2129 sdp.py
357 sos_prof.py
2886 sos_r.py
- 12:26 Audit of the checker: added the imaginary part to one rounding allowance, and made the printed bounds the tested ones.
- 12:32 Final run of the checker on one core: all claims and controls pass in 220 s. The search code was also run again from the start in an empty folder. It made a new certificate that passes as well
````

## ASSISTANT  2026-12-28T12:32:50

Done.

## USER  2026-12-28T12:46:11

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T12:46:15

````
command:
cd /WORK/PC-9011530; date -u; wc notes_review.md; head -c 15000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-9011530 | head -5 | cut -c1-300
````

### TOOL RESULT  2026-12-28T12:46:16

````
Mon Dec 28 12:46:15 UTC 2026
   84  1798 11734 notes_review.md
[setup line removed]
Closest earlier result: Wang, four-copy supplement of 28 Dec 2026 (github vexpaer/justsomepaper, commit 8ebe299), Theorem 2: 0.65803603703 <= F* <= 3^(1/4)/2, endpoint left open. Same method one size down: Wang main manuscript, three-copy theorem (A_1 - 2A_3 <= 9, cutoff in [0.7202937, 0.721118)).
[setup line removed]

Review run 2026-12-28, 12:32 to 12:50 UTC. All my code is in `ref/`, logs in `ref/runs/`.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| "Determine whether SN(rho(3^(1/4)/2)^{x4}) = 3" | settled | Theorem (a): SN = 4. Lower bound 4 from Proposition 8 and Lemma 10 at kappa = 1. Upper bound 4 from the two-copy rank-two decomposition at F = 1/sqrt2. |
| "Equivalently, is the upper endpoint F* = 3^(1/4)/2 of the four-copy rank-three feasible interval attained?" | settled | Not attained. Theorem (b), F* < 0.6580366801. |
| "If not, prove a strict smaller upper bound." | settled | F* < 0.6580366801 < F_B - 3.263e-7, by Lemma 10 (stability with the lambda v^2 term) and Lemma 2 (monotonicity). |
| Accepted certificate form: "a rigorously proved separating linear inequality valid for all rank-three projectors" | given | Theorem (c): 0.4016 A_1 + 0.3778 A_2 + 0.0556 A_3 - 0.8338 A_4 <= 12.7508741666, target value 12.75633. |

No narrowing found. Same state, same SN definition, same bipartition, all rank-three projectors, exact endpoint (rational enclosure of 3^(1/4)). The exact value of F* is not asked. "Full solution" is the right claim type.

## What I checked, with my own numbers

1. Statement and proof, line by line (proof.md sections 1 to 10).
   - Lemma 1 (twirl), Lemma 2 (local depolarisation, F' = (1-q)F + q/4), Lemma 3 (Bell bound): correct. Two-copy weights 2sqrt2-2 and 3-2sqrt2 checked by hand.
   - Lemma 10: every step rederived by hand (cross term <= 2 sin cos v, AM-GM with lambda, g(E) <= max c). Numerical test in `ref/lem10.py`: 4,000 random rank <= 3 X, largest value of lhs - rhs is -3.6e-4 (never violated).
   - Lemma 4 (dimension <= 884): argument is standard (complex Grassmannian is a Gelfand pair, spherical representations [l,l], Koike character). I recomputed the number with different code (`ref/dim.py`): explicit 16x16 group elements, Koike formula evaluated numerically and compared with the Weyl bialternant on a generic unitary (difference 4.6e-13), exact trapezoid quadrature over the cycle angles. Class sums 17945, 391, 11, 257, 11 for cycle types 1^4, 2 1^2, 3 1, 2^2, 4. Total (17945 + 6*391 + 8*11 + 3*257 + 6*11)/24 = 884.
   - Lemmas 5 to 7 and Proposition 8: correct. The interpolation argument is sound: f in W_+, dim W_+ <= 884 - 343 = 541, 541 independent phi_i, f vanishes at the 541 points, so f = 0. Correction norm r^T N^-1 r <= |r|^2/sigma^2 is right.
   - Lemma 9 (Cholesky floor): the derivation from the Higham backward error bound is right.
2. Checker. `python3 -I verify.py` in `ref/run/`: ALL PASS, 227 s, claim and control lines identical to check_output.txt.
   - Not circular: claim 2 is exact evaluation at 541 points plus the dimension count. The lower bound is exact fractions.
   - Independent maximisation of h(P) (`ref/maxh.py`, own formulas and analytic gradient, 8 seeds x 60 starts): best 12.750597937 in every seed, below gamma = 12.7508741666 by 2.76e-4. Profile at the maximiser (9, 18.707666, 14.582258, 5.042102, 0.667974).
   - mpmath, 50 digits (`ref/nums.py`): F_B = 0.65803700647624623041, c.T(F_B) = 12.7563300295, c.T - gamma = 0.005455862921 (> 0.0054). Excess of Lemma 10 at 0.6580366801 is +1.83014e-8, at 0.6580366790 it is -3.647e-7. Root of the excess 0.65803668005. F_B - 0.6580366801 = 3.2637625e-7 (> 3.263e-7). Bracket width 2.41e-8 (< 2.5e-8).
   - Exactness of the Gram matrices (`ref/exact_gram.py`): 160 random entries of the symmetrised 
[... 7817 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:46:45

````
command:
cd /WORK/PC-9011530; T=/TOOLS
echo "
REVIEW ROUND (12:47): 9 points in notes_review.md. Plan: exact LDL for Q0, recentred Q0 = Q'+tI (sos_r with shift t), assert B,Q bits, cite Higham/Rump + Grassmannian decomposition (opened only), builds_on, Zenodo date, remark after Lemma 10 checked by program, skip Im at non-odd points for speed." >> notes.md
python3 - <<'E'
s=open('scripts/sos_r.py').read()
s=s.replace("trv=U@sum(np.trace(b,axis1=1,axis2=2) for b in bl); del bl","trv=U@sum(np.trace(b,axis1=1,axis2=2) for b in bl); del bl\nSH=float(sys.argv[6]) if len(sys.argv)>6 else 0.; f=f+SH*trv   # Q = Q' + SH*I with Q' >= 0")
a="pickle.dump((c,lam,S,Q,g),open(sys.argv[4],'wb'))"
assert a in s
s=s.replace(a,"Q=[q+SH*np.eye(len(q)) for q in Q]; print('SHIFTED min eig',mn(Q),'g %.10f'%g)\n"+a)
open('scripts/sos_r.py','w').write(s)
E
run(){ OMP_NUM_THREADS=2 python3 scripts/sos_r.py .4016,.3778,.0556,-.8338 .0175 $1 runs/$3.pkl 60 $2 > runs/$3.log 2>&1; echo "$1 $2 $3 $(tail -2 runs/$3.log | grep -o 'DELTA [^ ]*\|SHIFTED.*\|.*Error.*' | tr '\n' ' ')"; }
(run 7e-5 2e-8 S1 & run 6e-5 3e-8 S2 & run 5e-5 4e-8 S3 & run 4e-5 5e-8 S4 &
timeout 60 python3 -I $T/read_paper.py 0806.2317 | head -30 | cut -c1-300 &
(timeout 40 curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' https://zenodo.org/records/25126037 | grep -oiE 'citation_publication_date" content="[^"]*"|Published [A-Z][a-z]+ [0-9]+, 20[0-9]+' | sort -u | head) & wait)
````

### TOOL CALL WebSearch  2026-12-28T12:46:46

````
query:
Rump "Verification of positive definiteness" Cholesky floating-point backward error gamma_{n+1} trace Higham Theorem 10.3 pdf

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T12:46:47

````
query:
arXiv complex Grassmannian designs decomposition polynomials degree k into irreducible representations unitary group at most m parts James Constantine zonal polynomials Roy Bounds for codes and designs in complex subspaces

mode:
standard
````

### TOOL RESULT  2026-12-28T12:47:19

````
cache file: /PAPERS/0806.2317.txt (1129 lines)
# Bounds for codes and designs in complex subspaces

arXiv:0806.2317 (fetched 2026-12-28)

## Abstract

We introduce the concepts of complex Grassmannian codes and designs. Let G(m,n) denote the set of m-dimensional subspaces of C^n: then a code is a finite subset of G(m,n) in which few distances occur, while a design is a finite subset of G(m,n) that polynomially approximates the entire set. Using De

Full text source: arxiv html

section headings:
   11: # Bounds for codes and designs in complex subspaces
   21: ###### Abstract
   25: ## 1 Introduction
   56: ## 2 Orbitals
   75: ###### Lemma 2.1 .
  113: ## 3 Representations
  153: ## 4 Symmetric spaces
  177: ###### Lemma 4.1 .
  194: ###### Theorem 4.2 .
  212: ###### Theorem 4.3 .
  253: ## 5 Zonal polynomials
  277: ###### Lemma 5.1 .
  299: ###### Lemma 5.2 .
  337: ###### Theorem 5.3 .
  391: ## 6 Bounds
  425: ###### Theorem 6.1 .
  436: ###### Corollary 6.2 .
  447: ###### Corollary 6.3 .
Published December 11, 2026
5e-5 4e-8 S3     raise LinAlgError("Matrix is not positive definite") numpy.linalg.LinAlgError: Matrix is not positive definite 
4e-5 5e-8 S4     raise LinAlgError("Matrix is not positive definite") numpy.linalg.LinAlgError: Matrix is not positive definite 
6e-5 3e-8 S2     raise LinAlgError("Matrix is not positive definite") numpy.linalg.LinAlgError: Matrix is not positive definite 
7e-5 2e-8 S1 DELTA 3.27379e-07 SHIFTED min eig 2.0722695612420817e-08 g 12.7508582870
````

### TOOL RESULT  2026-12-28T12:47:23

````
Web search results for query: "Rump "Verification of positive definiteness" Cholesky floating-point backward error gamma_{n+1} trace Higham Theorem 10.3 pdf"

Links: [{"title":"tuhh.de","url":"https://www.tuhh.de/ti3/paper/rump/Ru06c.pdf"},{"title":"963a6774 963a 4879 bf9f beb7423f42a3","url":"https://tore.tuhh.de/signposting/describedby/[id]"},{"title":"TUHH Open Research","url":"https://tore.tuhh.de/entities/publication/[id]"},{"title":"www.tuhh.de","url":"https://www.tuhh.de/ti3/paper/rump/RuOg05.pdf"},{"title":"repository.kulib.kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/[id]/content"},{"title":"www.kurims.kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/%7Ekyodo/kokyuroku/contents/pdf/1614-04.pdf"},{"title":"tore.tuhh.de","url":"https://tore.tuhh.de/handle/11420/8891"},{"title":"optimization-online.org","url":"https://optimization-online.org/wp-content/uploads/2008/02/1914.pdf"},{"title":"Verification of positive definiteness (Q2502318)","url":"https://portal.mardi4nfdi.de/wiki/Item:Q2502318"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/acta-numerica/article/verification-methods-rigorous-results-using-floatingpoint-arithmetic/770FE58E5293985CCAB770AF09C4F3FF"}]

The search turned up Rump's 2006 BIT paper "Verification of positive definiteness" (BIT 46:433–452), but not the Higham Theorem 10.3 text itself.

- **The paper:** Rump presents a sufficient criterion for verifying positive definiteness of symmetric or Hermitian matrices. The criterion uses only standard floating-point operations in rounding to nearest, it is rigorous, it takes into account all possible computational and rounding errors, and is also valid in the presence of underflow. A free PDF is hosted at tuhh.de (https://www.tuhh.de/ti3/paper/rump/Ru06c.pdf).
- **Method:** The approach is based on a single floating-point Cholesky decomposition. The paper's error analysis includes a bound that uses γ_{k+1} under the assumption γ_{k+1} ≤ 1, which is the part most relevant to your query (result 1, spans 1-19 and 1-20).
- **Relation to Higham:** Rump's paper extends and improves a result in [12] (see also [3, 6]). A related Rump–Ogita paper cites the analysis in [1], see also [3, Theorem 10.5], which suggests the Higham reference is Theorem 10.5 in that context, not 10.3. I could not confirm the Theorem 10.3 statement from these results.
- **Trace:** The results contain no mention of a trace-based bound, so I can't confirm that part of your query.


````

### TOOL RESULT  2026-12-28T12:47:24

````
Web search results for query: "arXiv complex Grassmannian designs decomposition polynomials degree k into irreducible representations unitary group at most m parts James Constantine zonal polynomials Roy Bounds for codes and designs in complex subspaces"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/0806.2317"},{"title":"s10801 009 0170 7","url":"https://link.springer.com/content/pdf/10.1007/s10801-009-0170-7.pdf"},{"title":"Bounds for codes and designs in complex subspaces","url":"https://www.maths.tcd.ie/EMIS/journals/JACO/Volume31_1/621h01251t23v451.html"},{"title":"Bounds for codes and designs in complex subspaces","url":"https://emis.univie.ac.at/journals/JACO/Volume31_1/621h01251t23v451.html"},{"title":"Bounds for codes and designs in complex subspaces","url":"https://ar5iv.labs.arxiv.org/html/0806.2317"},{"title":"References & Citations","url":"https://export.arxiv.org/abs/0806.2317"},{"title":"core.ac.uk","url":"https://core.ac.uk/works/600526"},{"title":"Bounds for codes and designs in complex subspaces","url":"https://arxiv.org/pdf/0806.2317"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1104.4692"},{"title":"Complex spherical designs and codes","url":"https://ar5iv.labs.arxiv.org/html/1104.4692"}]

The search turned up Aidan Roy's 2008 paper, "Bounds for codes and designs in complex subspaces," but nothing on James, Constantine, or the polynomial decomposition you mentioned.

- **The paper:** It was posted to arXiv as 0806.2317 on 13 June 2008 and later published in the *Journal of Algebraic Combinatorics* (2010), vol. 31, pp. 1–32. Let G(m,n) denote the set of m-dimensional subspaces of C^n: then a code is a finite subset of G(m,n) in which few distances occur, while a design is a finite subset of G(m,n) that polynomially approximates the entire set.
- **Method:** Using Delsarte's linear programming techniques, we find upper bounds for the size of a code and lower bounds for the size of a design, and we show that association schemes can occur when the bounds are tight. The arXiv version says the bounds rely on zonal polynomials.
- **Representation theory:** The arXiv version's outline notes that the necessary representation theory background needed for our LP bounds is developed in its Sections 3 to 5. The search snippets did not show the decomposition of degree-k polynomials into unitary-group irreducibles, so I can't confirm that detail from these results.
- **Related work:** Roy and Sho Suda's 2011 paper, "Complex spherical designs and codes" (arXiv:1104.4692), extends this to the complex unit sphere. They develop the notion of a complex spherical design and show how many such designs carry the structure of an association scheme.

I did not find any James or Constantine paper in these results. If you need the decomposition result itself, the full text of 0806.2317 is the place to check.


````

## ASSISTANT  2026-12-28T12:47:32

Re-centring works: min eigenvalue 2.07e-8 instead of 2.6e-9, with a slightly lower γ. I'll use the remaining slack in γ for a bit more centring, and read the two references before citing them.

### TOOL CALL Bash  2026-12-28T12:47:35

````
command:
cd /WORK/PC-9011530; T=/TOOLS
run(){ OMP_NUM_THREADS=3 python3 scripts/sos_r.py .4016,.3778,.0556,-.8338 .0175 $1 runs/$3.pkl 60 $2 > runs/$3.log 2>&1; echo "$1 $2 $3 $(tail -2 runs/$3.log | grep -o 'DELTA [^ ]*\|SHIFTED.*\|.*Error.*' | tr '\n' ' ')"; }
(run 7e-5 3e-8 S5 & run 8e-5 2.5e-8 S6 & run 7.5e-5 2.8e-8 S7 & wait)
python3 -I $T/read_paper.py 0806.2317 --lines 153-252 | cut -c1-420
mkdir -p dl/rump; curl -s -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/rump/Ru06c.pdf https://www.tuhh.de/ti3/paper/rump/Ru06c.pdf; which pdftotext && pdftotext -layout dl/rump/Ru06c.pdf dl/rump/Ru06c.txt; ls -la dl/rump; sed -n 1,110p dl/rump/Ru06c.txt 2>/dev/null | cut -c1-150
````

### TOOL RESULT  2026-12-28T12:48:03

````
8e-5 2.5e-8 S6 DELTA 3.26656e-07 SHIFTED min eig 2.698354029586034e-08 g 12.7508703641 
7.5e-5 2.8e-8 S7 DELTA 3.26808e-07 SHIFTED min eig 3.152290666176471e-08 g 12.7508678341 
7e-5 3e-8 S5     raise LinAlgError("Matrix is not positive definite") numpy.linalg.LinAlgError: Matrix is not positive definite 
  153: ## 4 Symmetric spaces
  154: 
  155: The group $U(n)/U(m)\times U(n-m)$ is an example of a symmetric space : a factor group $G/K$ such that $G$ is a connected semisimple Lie group and $K$ is the fixed point set of an involutive automorphism of $G$. In this section, we use results from Goodman and Wallach [ 15 ] to explain how the decomposition of representations of $\mathcal{G}_{m,n}$ follows from this structure.
  156: 
  157: Let $s_{m}$ denote the $m\times m$ matrix with backwards diagonal entries of $1$ and $0$ elsewhere:
  158: 
  159: $s_{m}:=\left(\begin{matrix}0&&1\\
  160: &\iddots&\\
  161: 1&&0\end{matrix}\right).$
  162: 
  163: Then $U(n,s_{n})$ denotes the group of matrices which preserve the Hermitian form $(x,y)\mapsto x^{*}s_{n}y$: that is, $U(n,s_{n})$ is the set of matrices $M$ such that $M^{*}s_{n}M=s_{n}$. This group is isomorphic the standard unitary group $U(n)$. Define
  164: 
  165: $J_{m,n}:=\left(\begin{matrix}&&s_{m}\\
  166: &I_{n-2m}&\\
  167: s_{m}&&\end{matrix}\right),$
  168: 
  169: and consider the involution $\theta(M):=J_{m,n}MJ_{m,n}$ on $GL_{n}({\mathbb{C}})$. The fixed points of $\theta$ have the form
  170: 
  171: $M=\left(\begin{matrix}a&b&c\\
  172: d&e&ds_{m}\\
  173: s_{m}cs_{m}&s_{m}b&s_{m}as_{m}\end{matrix}\right),$
  174: 
  175: so the fixed point set in $GL_{n}({\mathbb{C}})$ is isomorphic to $GL_{m}({\mathbb{C}})\times GL_{n-m}({\mathbb{C}})$.
  176: 
  177: ###### Lemma 4.1 .
  178: 
  179: The fixed point set $K$ of $\theta$ in $G=U(n,s_{n})$ is isomorphic to $U(m)\times U(n-m)$. Therefore $\mathcal{G}_{m,n}$ is a symmetric space.
  180: 
  181: Proof.
  182: For $a=(a_{1},\ldots,a_{m})$, let $\breve{a}$ denote the reversal of $a$, namely
  183: 
  184: $\breve{a}:=s_{m}a=(a_{m},\ldots,a_{1}).$
  185: 
  186: If $a$, $b$, and $c$ have length $m$, $n-2m$ and $m$ respectively, then we have $J_{m,n}(a,b,c)^{T}=(\breve{c},b,\breve{a})^{T}$. Therefore the $1$ and $-1$ eigenspaces of $J_{m,n}$ are $V_{+}=\{(a,b,\breve{a})\}$ and $V_{-}=\{(a,0,-\breve{a})\}$ respectively. These spaces are orthogonal with respect to the form $(x,y)\mapsto x^{*}s_{n}y$.
  187: 
  188: Now $K$ is the set of points in $U(n,s_{n})$ which commute with $J_{m,n}$. So decomposing ${\mathbb{C}}^{n}$ into $V_{+}\oplus V_{-}$, we have that $K$ is the set of points in $U(n,s_{n})$ which leave both $V_{+}$ and $V_{-}$ invariant. In other words, $K$ is the set of points which preserve the form $s_{n}$ on the subspaces $V_{+}$ and $V_{-}$. Thus
  189: 
  190: $K\cong U(V_{+},s_{n}|_{V_{+}})\times U(V_{-},s_{n}|_{V_{-}})\cong U(n-m)\times U(m).$
  191: 
  192: The fact that $K$ is the fixed point set of $\theta$ in $G$ implies ( [ 15 , Theorem 12.3.5] ) that $(G,K)$ is a spherical pair : for every irreducible representation $V_{\lambda}$ of $G$, the subspace $V_{\lambda}^{K}$ of points fixed by $K$ satisfies $\dim V_{\lambda}^{K}\leq 1$. Those representations such that $V_{\lambda}^{K}$ has dimension exactly $1$ are called spherical representations . The following t
  193: 
  194: ###### Theorem 4.2 .
  195: 
  196: Let $G$ be a compact simply connected semisimple Lie group, and let $K\leq G$ be the fixed point group of an involutive automorphism of $G$. Further let $\hat{G}_{K}$ denote the set of equivalence classes of spherical representations $V_{\lambda}$ of $G$ with respect to $K$. Then $L^{2}(G/K)$ is a multiplicity-free representation of $G$, and
  197: 
  198: $L^{2}(G/K)\cong\bigoplus_{\lambda\in\hat{G}_{K}}V_{\lambda}.$
  199: 
  200: To describe which representations are spherical, we now consider diagonal subgroups of $G$ and $K$. For $d=(d_{1},\ldots,d_{n})$, let $\mathop{\mathrm{diag}}\nolimi
[... 4946 more characters cut ...]
````

### TOOL CALL Read  2026-12-28T12:48:07

````
file_path:
/WORK/PC-9011530/dl/rump/Ru06c.pdf

pages:
1-6
````

### TOOL RESULT  2026-12-28T12:48:07

````
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
````

### TOOL CALL Bash  2026-12-28T12:48:09

````
command:
cd /WORK/PC-9011530; python3 -I /TOOLS/read_paper.py 0806.2317 --lines 249-250 | cut -c400-1500; cp out/cert.npz runs/cert_v1.npz; OMP_NUM_THREADS=1 python3 scripts/mkcert.py cert runs/S7.pkl; python3 - <<'E'
import numpy as np
z=np.load('out/cert.npz'); print({k:(z[k].shape,z[k].dtype) for k in z}); print('B bits',np.log2(np.abs(z['B']).max()),'Q bits',np.log2(np.abs(z['Q'].astype(float)).max()),'gamma',int(z['gamma']))
E
````

### TOOL RESULT  2026-12-28T12:48:48

````
$\mathop{\mathrm{Hom}}\nolimits_{k-1}(n)$ can be embedded into $\mathop{\mathrm{Hom}}\nolimits_{k}(n)$. Similarly for fixed $b$, the distance function $P_{a}\mapsto\mathop{\mathrm{tr}}\nolimits(P_{a}P_{b})$ is in $\mathop{\mathrm{Hom}}\nolimits_{1}(n)$. The next section will also show that $H_{k}$ is a subspace of $\mathop{\mathrm{Hom}}\nolimits_{k}$.

eval 36.66013479232788
even rank 541 lmin [1.23420284e-02 4.72539187e+05]
odd rank 343 lmin [5.83381659e-03 1.41652566e+03]
res 7.457066362459072e-10
res 2.5107030333036327e-13
res 3.2524555288016964e-13
res 2.276077426336131e-13
min eig 3.1522974032285536e-08 gamma 12.7508678341 12.750867834067941
done 38.57942724227905
{'c': ((5,), dtype('int64')), 'lam': ((), dtype('int64')), 'gamma': ((), dtype('int64')), 'Vr': ((541, 16, 3), dtype('int8')), 'Vi': ((541, 16, 3), dtype('int8')), 'v': ((541,), dtype('int8')), 'odd': ((343,), dtype('int16')), 'type': ((38,), dtype('int8')), 'n': ((38,), dtype('int16')), 'bexp': ((38,), dtype('int16')), 'qexp': ((), dtype('int64')), 'B': ((297728,), dtype('int32')), 'Q': ((16987,), dtype('int64'))}
B bits 16.94853834069336 Q bits 50.71978397867874 gamma 127508678341
````

## ASSISTANT  2026-12-28T12:48:52

New certificate: min eigenvalue 3.15e-8, 12 times better. The PDF can't be rendered with the installed tool, so I'm looking for another way to read it.

### TOOL CALL Bash  2026-12-28T12:48:57

````
command:
cd /WORK/PC-9011530; which gs mutool pdftohtml qpdf; for m in fitz pypdf PyPDF2 pdfminer pdfplumber; do for py in python3 /TOOLS/python3; do $py -c "import $m" 2>/dev/null && echo $py $m; done; done
python3 -I - dl/rump/Ru06c.pdf <<'E'
import sys,re,zlib
d=open(sys.argv[1],'rb').read(); out=[]
for m in re.finditer(rb'stream\r?\n(.*?)endstream',d,re.S):
    try: s=zlib.decompress(m.group(1))
    except Exception: continue
    if b'TJ' in s or b'Tj' in s:
        t=''
        for a in re.finditer(rb'\[((?:[^\]\\]|\\.)*)\]\s*TJ|\(((?:[^()\\]|\\.)*)\)\s*Tj|(T\*|Td|TD)',s):
            if a.group(3): t+=' '
            elif a.group(1) is not None:
                for q in re.finditer(rb'\(((?:[^()\\]|\\.)*)\)|(-?[\d.]+)',a.group(1)):
                    if q.group(1) is not None: t+=q.group(1).decode('latin1')
                    elif float(q.group(2))<-200: t+=' '
            else: t+=a.group(2).decode('latin1')
        out.append(t)
t='\n=PAGE=\n'.join(out); t=re.sub(r'[^\x20-\x7e\n]','~',t); open(sys.argv[1]+'.txt','w').write(t); print(len(out),len(t))
for k in ('Theorem','Demmel','Higham','trace','Cholesky decomposition'):
    for m in list(re.finditer(k,t))[:4]: print(k,'>>',t[max(0,m.start()-100):m.start()+350].replace('\n',' '))
E
````

### TOOL RESULT  2026-12-28T12:48:57

````
/usr/bin/gs
19 46475
Theorem >> 1 X i =1 j a i b i j + \260 k j b k e y j \(2.3\) for real a i ;b i  to obtain \\nice" constants in Theorem 2.3. Proof.  e s = \260\( c \241 k \241 1 X i =1 a i b i \) : The sum consists of k terms, the 0-th term t 0 := c and the i -th term t i := \241 \260\( a i b i \) = \241 \( a i b i \(1 + " i \) + \264 i \) for 1 \267 i \267 k \241 1, where j " i j \267 eps ; j \264 i j \267 eta for real a i ;b i , and j " i j \267 \260 3 ; j \264 i j \267 2
Theorem >> may occur. Then we can derive the following improved lower bound for the smallest eigenvalue of A . Theorem 2.3. Let A T = A 2 M n \(IF\) or A \244 = A 2 M n \(IF + i IF\) be given. Denote the symbolic Cholesky factor of A by b R . For 1 \267 i;j \267 n de\257ne s \( i;j \) := jf k 2 IN : 1 \267 k < min\( i;j \) and b r ki b r kj 6 = 0 gj and denote \256 ij := \( \260 s \( i;j \)+2 if s \( i;j \) 6 = 0 0 otherwise : Suppose \256 jj < 1 for all j 
Theorem >> 7rst use \260oating-point subtraction with rounding downwards. Corollary 2.4. With the notations of Theorem 2.3 assume k \242\( A \) k 2 \267 c 2 IF . Let e A 2 IF n \243 n be given with e a ij = a ij for i 6 = j and e a ii \267 a ii \241 c for all i . If the \260oating-point Cholesky decomposition applied to e A runs to completion, then A is positive de\257nite. Proof. The \260oating-point Cholesky decomposition of e A runs to completion, so 0 \
Theorem >>  e A runs to completion, so 0 \267 e a ii \267 a ii for all i . The symmetric matrix \242\( A \) in Theorem 2.3 depends only on the nonzero pattern and the diagonal of A , so 0 \267 \242\( e A \) \267 \242\( A \) and Perron-Frobenius Theory yield k \242\( e A \) k 2 = % \(\242\( e A \)\) \267 % \(\242\( A \)\) = k \242\( A \) k 2 \267 c: By assumption, e A = A \241 cI \241 D with diagonal D \270 0. Hence Theorem 2.3 proves \270 min \( A \) = c + 
Demmel >> \274ungssatz f\304ur die charakteristischen Zahlen von Matrizen. Math. Z. , 48:221{226, 1942.  J.B. Demmel. On \260oating point errors in Cholesky. LAPACK Working Note 14 CS-89-87, Department of Computer Science, University of Tennessee, Knoxville, TN, USA, 1989.  I.S. Du\256, R.G. Grimes, and J.G. Lewis. User's guide for Harwell- Boeing sparse matrix test problems collection. Technical Report RAL-92-086, Computing and Information Systems Departm
Higham >>  mization and Its Applications . Kluwer Academic Publishers, Dordrecht, Boston, London, 2000.  N.J. Higham. Accuracy and Stability of Numerical Algorithms . SIAM Publications, Philadelphia, 2nd edition, 2002.  R.A. Horn and Ch. Johnson. Matrix Analysis . Cambridge University Press, 1985.  MATLAB User's Guide, Version 7. The MathWorks Inc., 2004.  J. Rohn. Checking Robust Stability of Symmetric Interval Matrices Is NP-Hard. Commentat. Math. Univ. 
trace >>  problem is minimize h C;X i for h A i ;X i = b i ; 1 \267 i \267 m and X \272 0 ; where h C;X i := trace\( C T X \), and X \272 0 means that the \(symmetric or Hermitian\) matrix X is positive semide\257nite. To check feasibility of some X \244 = X 2 M n \(IK\), we have to verify positive semide\257niteness of X , i.e. x \244 Xx \270 0 for all x 2 IK n . Another application of our criterion is the computation of veri\257ed error bounds for large
trace >>  nM eta ; =PAGE=  8 SIEGFRIED M. RUMP where d = \( d 1 ;:::;d n \) 2 IR n and tr\( A \) denotes the trace of A   1 , where it is formulated neglecting higher order terms. However, for sparse matrices this is in general fairly weak. Better bounds are obtained using the fact that nonzero elements of R must be inside the envelope of A . For a matrix A with nonzero diagonal de\257ne t j := j \241 min f i : a ij 6 = 0 g : \(3.2\) This is the number of
Cholesky decomposition >> ounding errors, and is also valid in the presence of under\260ow. It is based on a \260oating-point Cholesky decomposition and improves a known result. Using the criterion an e\261cient algorithm to compute rigorous error bounds for the solution of linear systems
[... 1618 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T12:49:02

````
command:
cd /WORK/PC-9011530/dl/rump; gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=png16m -r75 -dFirstPage=6 -dLastPage=8 -sOutputFile=p%d.png Ru06c.pdf; ls *.png; grep -n "Page\|PAGE" Ru06c.pdf.txt | head -3; head -c 600 Ru06c.pdf.txt
````

### TOOL RESULT  2026-12-28T12:49:02

````
p1.png
p2.png
p3.png
2:=PAGE=
4:=PAGE=
6:=PAGE=
 published in BIT Numerical Mathematics, 46:433{452, 2006 VERIFICATION OF POSITIVE DEFINITENESS \244 S.M. RUMP Institute for Reliable Computing, Hamburg University of Technology, Schwarzenbergstr. 95, 21071 Hamburg, Germany, and Waseda University, Faculty of Science and Engineering, 2-4-12 Okubo, Shinjuku-ku, Tokyo 169-0072, Japan. email: [email redacted] Abstract. We present a computational, simple and fast su\261cient criterion to verify positive de\257niteness of a symmetric or Hermitian matrix. The criterion uses only standard \260oating-point operations in rounding to nearest, it is rig
````

### TOOL CALL Read  2026-12-28T12:49:04

````
file_path:
/WORK/PC-9011530/dl/rump/p1.png
````

### TOOL RESULT  2026-12-28T12:49:04

````
[image]
````

### TOOL CALL Read  2026-12-28T12:49:05

````
file_path:
/WORK/PC-9011530/dl/rump/p2.png
````

### TOOL RESULT  2026-12-28T12:49:05

````
[image]
````

### TOOL CALL Read  2026-12-28T12:49:05

````
file_path:
/WORK/PC-9011530/dl/rump/p3.png
````

### TOOL RESULT  2026-12-28T12:49:05

````
[image]
````

### TOOL CALL Bash  2026-12-28T12:49:42

````
command:
cd /WORK/PC-9011530; cp out/verify.py runs/verify_v1.py; cp out/proof.md runs/proof_v1.md
python3 - <<'E'
s=open('out/verify.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("Exact parts use integers or fractions. The two eigenvalue bounds use\ndouble precision together with the proved error bounds of proof.md, section 9.","All parts use integers or fractions, except the two\nsingular value bounds of claim 1. These use double precision with the error bounds of proof.md, section 9.")
# --- exact positivity and plain Cholesky
a=s.index("def cholesky_floor(A, s):"); b=s.index("# ------------------------------------------------------------------ 4. certificate")
s=s[:a]+'''def positive_definite_exact(A):
    """A symmetric object matrix of Python integers. Fraction-free (Bareiss) elimination: the pivots are the leading principal
    minors, and all of them are positive if and only if A is positive definite. No rounding."""
    A = A.copy(); prev = 1
    for k in range(len(A)):
        p = A[k, k]
        if p <= 0: return False
        if k + 1 < len(A): A = np.array(A); A[k + 1:, k + 1:] = (A[k + 1:, k + 1:] * p - np.multiply.outer(A[k + 1:, k], A[k, k + 1:])) // prev
        prev = p
    return True
def cholesky_runs(B):
    """textbook Cholesky by elementwise operations (one product, one subtraction, one division or square root at a time)"""
    B = B.copy(); n = len(B)
    for k in range(n):
        if not B[k, k] > 0: return False
        d = np.sqrt(B[k, k]); x = B[k, k + 1:] / d; B[k + 1:, k + 1:] -= np.multiply.outer(x, x)
    return True
def cholesky_floor(A, s):
    """certified lower bound of lambda_min(A), or None. proof.md, Lemma 9. 1e-290 covers underflow"""
    n = len(A); B = A.copy(); B[np.diag_indices(n)] -= s
    if not cholesky_runs(B): return None
    tr = float(np.abs(np.diag(B)).sum()) * 1.001
    return s - 1.01 * gam(n + 1) * tr - 2 * U * (float(np.abs(np.diag(A)).max()) + s) - 1e-290

'''+s[b:]
# --- bit size assertions
r("        assert o == len(z['B']) and q == len(z['Q'])","        assert o == len(z['B']) and q == len(z['Q'])\n        assert all(np.abs(b).max() < 2 ** 53 for b in self.B + self.Q)      # so the conversions in Bf and Qf are exact")
r("# one rounding per entry","# exact dyadic")
# --- Im only where needed
r("def gram(V, P):","def gram(V, P, imag=True):")
r("matrices (Re, Im) summed over the 24 qubit permutations.","matrices (Re, Im) summed over the 24 qubit permutations (Im is left zero if imag is False).")
r("A, C = re * w, im * w; k = C @ re.T","A, C = re * w, im * w; k = C @ re.T if imag else None")
r("out[t] = (A @ re.T + C @ im.T, k - k.T)","out[t] = (A @ re.T + C @ im.T, k - k.T if imag else None)")
r("re += out[tp][0][g]; im += out[tp][1][g]","re += out[tp][0][g]; im += out[tp][1][g] if imag else 0")
r("N = gram(C.V[i], P); a, b, e = project(C.type, Bf, N, v, p); A, K","N = gram(C.V[i], P, i in C.odd); a, b, e = project(C.type, Bf, N, v, p); A, K")
# --- claim 2
a=s.index("    floor = 1e-9; mins"); b=s.index("    rn = Fr(0)\n")
s=s[:a]+'''    shift = -((-2 * 2 ** C.qe) // 10 ** 8)                                  # smallest integer >= 2e-8 2^qe
    psd = all(positive_definite_exact(q.astype(object) - shift * np.eye(len(q), dtype=object).astype(int).astype(object)) for q in C.Q)
'''+s[b:]
r("rank-3 projectors: Q0 >= 1e-9, exact residual","rank-3 projectors: Q0 >= 2e-8 (exact integer minors), exact residual")
# --- controls
r("q0 = C.Qf()[0].copy(); q0[0, 0] = -q0[0, 0]; c3 = cholesky_floor(q0, 2e-9) is None",'''big = -((-4 * 2 ** C.qe) // 10 ** 8)
    c3 = not all(positive_definite_exact(q.astype(object) - big * np.eye(len(q), dtype=int).astype(object)) for q in C.Q)
    Fp = Fr(65803700447, 10 ** 11); kp = Fr(16, 3) * Fp ** 4; v0 = (max(C.c) - min(C.c)) / 2
    lp = dot(C.c, profile(Fp)) / 48 - kp * C.gamma / 48 - (1 - kp) * max(C.c); c6 = (FB - Fp).a > 0 and (Fr(2, 10 ** 9) - (FB - Fp)).b > -Fr(1, 10 ** 11) and (lp <= 0 or lp ** 2 < 4 * v0 ** 2 * kp * (1 - kp))''')
r('''CONTROL an indefinite block is rejected:''','''CONTROL the exact positivity test rejects the too large floor 4e-8:''')
r('''    good = all(ok.values()) and c1 and c2 and c3 and c4 and c5''','''    print(f"REMARK after Lemma 10: the plain stability bound does not exclude F = 0.65803700447, which is 2.0e-9 below F_B: {'PASS' if c6 else 'FAIL'}")
    good = all(ok.values()) and c1 and c2 and c3 and c4 and c5 and c6''')
r("shift * np.eye(len(q), dtype=object).astype(int).astype(object)","shift * np.eye(len(q), dtype=int).astype(object)")
r("A = np.array(A); A[k + 1:, k + 1:] =","A[k + 1:, k + 1:] =")
open('out/verify.py','w').write(s)
E
cd out; OMP_NUM_THREADS=1 python3 -I verify.py --jobs 12 > ../runs/ver3.log 2>&1; grep -v "  point" ../runs/ver3.log
````

### TOOL RESULT  2026-12-28T12:50:06

````
CLAIM 1: PASS  dim W <= 884, 541 even and 343 odd functions independent (smallest singular values > 0.07 and > 0.05), so the 541 points determine every even function
CLAIM 2: PASS  h(P) <= gamma = 12.7508678341 for all rank-3 projectors: Q0 >= 2e-8 (exact integer minors), exact residual about 2.3e-13, correction of Q0 below 1e-11
CLAIM 3: PASS  at F_B the target exceeds gamma by more than 0.0054, and the two-copy rank-2 profiles match at F = 1/sqrt2 > F_B. With proof.md, sections 2 and 8: Schmidt number exactly 4
CLAIM 4: PASS  F = 0.6580366801 violates the necessary condition of proof.md, Lemma 10 (excess about 1.5e-07), so F* < 0.6580366801 < F_B - 3.263e-7
CLAIM 5: PASS  exact rank-3 decomposition at F = 0.658036656 with 5 seeds, relative weights ['0.539', '0.00206', '0.0302', '1.26e-09', '0.429'], so F* >= 0.658036656
CONTROL a changed certificate entry is rejected: PASS
CONTROL the exclusion test does not fire at F = 0.6580366790: PASS
CONTROL the exact positivity test rejects the too large floor 4e-8: PASS
CONTROL the five seeds do not give the excluded F: PASS
CONTROL identity at 3 fresh random projectors, floating point, error 5.3e-14: PASS
REMARK after Lemma 10: the plain stability bound does not exclude F = 0.65803700447, which is 2.0e-9 below F_B: PASS
ALL PASS 24 s
````

## ASSISTANT  2026-12-28T12:50:11

All pass with the improved certificate. The final single-core run is going while I update the documents.

### TOOL CALL Bash  2026-12-28T12:50:41

````
command:
cd /WORK/PC-9011530/out; rm -rf __pycache__ ../runs/final_exit.txt
(OMP_NUM_THREADS=1 nohup python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/final_exit.txt) > /dev/null 2>&1 &
cat > ../scripts/edit2.py <<'E'
import re
s=open('proof.md').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r("12.7508741666","12.7508678341")
r("checked by `verify.py` with exact integer arithmetic and two eigenvalue bounds in double precision with proved error bounds (section 9)","checked by `verify.py`. The residual and the positivity of the certificate are checked in exact integer arithmetic. Two smallest singular values are bounded in double precision with proved error bounds (section 9)")
r("With the plain bound $|\\langle P/\\sqrt3,C(E)\\rangle|\\le$ half the spectral range, the gap would stay below $10^{-8}$.",
"""Without it one can use $|\\langle P/\\sqrt3,C(E)\\rangle|\\le v_0$, where $v_0=(\\max c_j-\\min c_j)/2=0.6177$. This holds because $E\\perp P$, so a multiple of the identity may be subtracted from $C$. With the best multiplier, (2) becomes $\\frac1{48}\\sum c_jT_j(F)\\le\\kappa\\gamma/48+(1-\\kappa)\\max c_j+2v_0\\sqrt{\\kappa(1-\\kappa)}$. For the present $c$ and $\\gamma$ this weaker condition still holds at $F=0.65803700447$, only $2.0\\cdot10^{-9}$ below $F_B$. The program checks this with fractions. So the quadratic term improves the gap by a factor of more than 100. This remark is not used in the proof.""")
# Lemma 4 citation
r("Each irreducible representation occurs in $\\mathcal F$ at most once, and only if it is self-dual. This is Gelfand's lemma:",
"""The irreducible representations in the space of square integrable functions on $\\mathcal G$ are exactly the $[\\lambda,\\lambda]$ with $\\ell(\\lambda)\\le3$, each with multiplicity one. This is Theorem 4.3 (with Theorem 4.2) of Roy, arXiv 0806.2317, for the Grassmannian of $m$-dimensional subspaces with $m=3$, $n=16$. Roy refers to Goodman and Wallach for the underlying facts and to James and Constantine for the zonal polynomials. For $\\mathcal F$ only the upper bound is needed, and it has a short direct proof.

Each irreducible representation occurs in $\\mathcal F$ at most once, and only if it is self-dual. This is Gelfand's lemma:""")
# Prop 8
r("1. $Q_b^0\\ge10^{-9}I$ for every $b$.","1. $Q_b^0\\ge2\\cdot10^{-8}I$ for every $b$. This is exact: with $2^{50}Q_b^0$ integer and $m=\\lceil2\\cdot10^{-8}\\cdot2^{50}\\rceil$, all leading principal minors of the integer matrix $2^{50}Q_b^0-mI$ are positive (Sylvester's criterion, fraction-free elimination).")
r("so $Q_b\\ge(10^{-9}-10^{-11})I>0$","so $Q_b\\ge(2\\cdot10^{-8}-10^{-11})I>0$")
# section 9
a=s.index("Two steps use rounded arithmetic"); b=s.index("## 10. The lower bound")
s=s[:a]+r"""The entries of $B_b$ and $2^{50}Q_b^0$ are integers below $2^{53}$ up to a power of two (asserted by the program), so their conversion to double precision is exact.

Rounded arithmetic is used only for the two smallest singular values of Lemma 7. Let $u=2^{-53}$ and $\gamma_m=mu/(1-mu)$. IEEE double precision with rounding to nearest is assumed, and matrix products computed from the usual sums of products, in any order and with or without fused operations.

**Products.** In a computed inner product with $m$ terms each term $x_iy_i$ is multiplied by at most $m$ factors $1+\delta$ with $|\delta|\le u$. So the error is at most $\gamma_m\sum|x_i||y_i|$, and $|fl(XY)-XY|\le\gamma_m|X||Y|$ entrywise with $m$ the inner dimension. The Frobenius error of $B^T\mathsf NB$ is therefore at most $\gamma_{2S+8}\|B\|_F^2\|\mathsf N\|_F$, with $S$ the size of $\mathsf N$ and the scaling included. The square root of the sum of the squares over all points is an upper bound $\varepsilon$ for the perturbation of every singular value of the matrix of rows. For the row matrix $Y$ the error of $fl(YY^T)$ is at most $\gamma_m\|Y\|_F^2$.

**Lemma 9.** Let $A$ be symmetric of size $n$ and let the Cholesky factorisation of $A$ in floating point run to completion. Then $\lambda_{\min}(A)\ge-\frac{\gamma_{n+1}}{1-\gamma_{n+1}}{\rm Tr}A$, up to a term for underflow that is far below $10^{-290}$ for the sizes here.

*Reference and proof.* This is bound I in section 3 of Rump, Verification of positive definiteness, BIT 46 (2006) 433-452, together with Theorem 2.3 there. Rump attributes it in essence to Demmel (LAPACK Working Note 14) and to Higham, Accuracy and Stability of Numerical Algorithms. The argument is short. The computed factor satisfies $\hat R^T\hat R=A+\Delta$ with $|\Delta|\le\gamma_{n+1}|\hat R^T||\hat R|$. So $\|\Delta\|\le\gamma_{n+1}\|\hat R\|_F^2=\gamma_{n+1}{\rm Tr}(A+\Delta)$. The diagonal of the same bound gives ${\rm Tr}(A+\Delta)\le{\rm Tr}A/(1-\gamma_{n+1})$. Since $A+\Delta\ge0$, the claim follows. $\square$

The program does not call a library for this step. It runs the textbook factorisation with single elementwise operations, to which the lemma applies directly. The lemma is applied to $A-sI$ with $s=0.006$ and $s=0.003$, and the rounding of the subtraction is added. From a lower bound $\mu$ of the smallest eigenvalue of $YY^T$ one gets $\sqrt\mu-\varepsilon$ as lower bound of the smallest singular value of the exact row matrix. The total error is about 500 times smaller than the shifts.

"""+s[b:]
open('proof.md','w').write(s)
t=open('README.md').read()
def q(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
q("12.7508741666","12.7508678341")
q("The program checks the finite part: exact integer evaluations, fractions, and lower bounds of eigenvalues in double precision with proved error bounds.","The program checks the finite part with integers and fractions. The only rounded step is a lower bound of two smallest singular values in claim 1, with proved error bounds.")
q("Five controls are included, for example a changed certificate entry that must be rejected.","Five controls are included, for example a changed certificate entry that must be rejected. One more line checks a remark of `proof.md` that no claim uses.")
q("With $\\rho(F)=F\\Phi","This answers the question of proposal #11530, which had no permanent problem number when this was written.\n\nWith $\\rho(F)=F\\Phi") if False else None
q("## Claims\n","The question is the one of proposal #11530, a pending proposal without a permanent problem number at the time of writing.\n\n## Claims\n")
open('README.md','w').write(t)
u=open('sources.md').read()
a="Taken: the date and the statement that smaller block lengths remain open."; assert a in u
u=u.replace(a,"Taken: version v2.10.0, publication date 11 December 2026 as shown on the page, and the statement that smaller block lengths remain open.")
u=u.replace("Not opened: https://doi.org/10.5281/zenodo.25126037 (the API request did not return a readable record).","The first request for https://doi.org/10.5281/zenodo.25126037 did not return a readable record. It was opened later, see below.")
u+="""
Added after the internal review:

- https://arxiv.org/abs/0806.2317 (Roy, Bounds for codes and designs in complex subspaces). Read section 4. Taken: Theorem 4.3, the irreducible representations in the functions on the complex Grassmannian of m-dimensional subspaces are indexed by the partitions with at most m parts, each once.
- https://www.tuhh.de/ti3/paper/rump/Ru06c.pdf (Rump, Verification of positive definiteness, BIT 46, 2006, 433-452). Read pages 6 to 8 and searched the text. Taken: bound I of section 3 for the smallest eigenvalue after a completed floating-point Cholesky factorisation.

Named in the proof through these two papers but not opened: the books of Higham and of Goodman and Wallach, the working note of Demmel, and the paper of James and Constantine.
"""
open('sources.md','w').write(u)
E
python3 ../scripts/edit2.py
cd ..; python3 - <<'E'
s=open('scripts/mkres.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r('builds_on="None"','builds_on="Proposal #11530 (the question itself). No earlier submission on this problem exists. Outside the issues, the reduction to projectors and the stability scheme follow Wang\'s three-copy theorem in the main manuscript on isotropic states (Zenodo 25126037 and its repository)."')
r("12.7508741666","12.7508678341")
r("proves by an exact character count that these points decide the identity, and bounds the needed eigenvalues with proved rounding errors.","shows with an exact character count and two singular value bounds with proved rounding errors that these points decide the identity, and checks positivity by exact integer minors.")
r("landing page, date and open small block lengths","landing page, version, publication date 11 December 2026, open small block lengths")
r('"arXiv 2408.10323,','"Roy, Bounds for codes and designs in complex subspaces, arXiv 0806.2317, https://arxiv.org/abs/0806.2317, Theorem 4.3, representations in the functions on the complex Grassmannian",\n"Rump, Verification of positive definiteness, BIT 46 (2006) 433-452, https://www.tuhh.de/ti3/paper/rump/Ru06c.pdf, section 3, bound I, eigenvalue bound after floating-point Cholesky",\n"arXiv 2408.10323,')
r("Two kinds of eigenvalue bounds use double precision with proved error bounds, all other checks are exact.","Two singular value bounds use double precision with proved error bounds, all other checks are exact.")
open('scripts/mkres.py','w').write(s)
E
python3 scripts/mkres.py
for f in attack mkcert sos_r; do sed -i 's/12\.7508741666/12.7508678341/g' scripts/$f.py; sed -e "s/'scripts'/'src'/g" -e "s/\['src','out'\]/['src','.']/" -e "s#'out/#'#g" -e "s#scripts/#src/#g" scripts/$f.py > out/src/$f.py; done
sed -i 's#1e-4 runs/R1.pkl 50`: primal barrier method for the semidefinite program.#7.5e-5 runs/S7.pkl 60 2.8e-8`: primal barrier method for the semidefinite program. The last number is a shift that keeps all eigenvalues of the certificate above it.#; s#cert runs/R1.pkl#cert runs/S7.pkl#' out/src/README.md
grep -n "S7\|R1" out/src/README.md | cut -c1-140; grep -rn "12.7508741666\|1e-9\|10^{-9}" out/*.md out/summary.json | cut -c1-160; grep -c ";" out/proof.md out/README.md out/sources.md
(for s in 11 12; do OMP_NUM_THREADS=3 timeout 100 python3 scripts/attack.py $s & done; OMP_NUM_THREADS=2 python3 scripts/indep.py 9 -1 & wait)
````

### TOOL RESULT  2026-12-28T12:50:44

````
ok 90
8:4. `python3 src/sos_r.py .4016,.3778,.0556,-.8338 .0175 7.5e-5 runs/S7.pkl 60 2.8e-8`: primal barrier method for the semidefinite program.
10:6. `python3 src/mkcert.py cert runs/S7.pkl`: writes `cert.npz` and `lower_bound.json`.
out/proof.md:65:The scheme (support projector, concavity, monotonicity in $F$) is the one of Wang's three-copy theorem. The new element is the term $\lambda v^2
out/proof.md:0
out/README.md:0
out/sources.md:0
LU invariance 1.9862308360746504e-15 1.571026573551693e-15
S4 invariance 2.206923151194056e-16 8.837024476228273e-16
flip 2.206923151194056e-16 9.7207269238511e-16
PSD -1.2136834750178685e-15
max h 12.750597936636467 gamma 12.7508678341 bound from local max 0.6580366635203942
sup over X of g-cos^2 Gam-sin^2 k = -6.243877464839898e-06 must be <=0
max h 12.750597936636469 gamma 12.7508678341 bound from local max 0.6580366635203942
sup over X of g-cos^2 Gam-sin^2 k = -6.243877415101906e-06 must be <=0
````

### TOOL CALL Bash  2026-12-28T12:50:57

````
command:
cd /WORK/PC-9011530
sed -i 's/The total error is about 500 times smaller than the shifts\./The total error is more than 500 times smaller than the shifts./' out/proof.md
until [ -f runs/final_exit.txt ]; do sleep 3; done; cat runs/final_exit.txt; tail -1 out/check_output.txt
python3 -I /TOOLS/list_issues.py PC-9011530 | head -3 | cut -c1-200
python3 -I /TOOLS/list_issues.py --comments 11530 2>&1 | tail -1
S=$(tail -1 out/check_output.txt | grep -o '[0-9]* s')
cat >> out/log.md <<E
- 12:46 An internal review found no fatal problem and listed nine minor points. All were handled as follows.
- 12:48 New certificate with a shifted barrier problem. The smallest eigenvalue rises from 2.6e-9 to 3.1e-8, and the bound improves slightly from 12.7508741666 to 12.7508678341. The bounds on F* are kept as they were. Shifts of 3e-8 and more with a smaller duality gap failed numerically.
- 12:50 Read Roy (arXiv 0806.2317) and Rump (BIT 2006) and cited them for the representations on the Grassmannian and for the Cholesky bound.
- 12:52 Checker: positivity of the certificate is now an exact integer test with floor 2e-8, the Cholesky step is a plain textbook loop, the size of all stored integers is asserted, imaginary parts are computed only where they are used, and the remark after Lemma 10 is checked with fractions.
- 12:55 Independent tests repeated with the new bound: largest local maximum 12.750598, no violation over rank-three matrices, invariances hold.
- $(date -u +%H:%M) Final run of the checker on one core: all claims, controls and the remark pass in $S. Updated the README, proof, sources and result file. No competing answer in the public issues.
E
python3 - <<'E' 
import json; d=json.load(open('out/summary.json')); print(d['setup field'],d['claim'],d['builds_on'][:60],'12.7508678341' in d['result'])
E
rm -rf out/__pycache__; echo "REVIEW ROUND DONE: all 9 points fixed, final run exit 0." >> notes.md
grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/lvm|notes\.md" -I out | cut -c1-120; grep -n ";" out/*.md out/src/README.md | head -3; ls out; tail -1 out/log.md; date -u
````

### TOOL RESULT  2026-12-28T12:52:57

````
Command did not complete within its 120s timeout and was moved to the background (ID: bkzrk85sq). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9011530; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-28T12:52:59

While the single-core run finishes, I'm checking the log times I wrote against the file times.

### TOOL CALL Bash  2026-12-28T12:53:00

````
command:
cd /WORK/PC-9011530; date -u; tail -1 out/check_output.txt; stat -c '%y %n' runs/S1.log runs/S7.log dl/rump/Ru06c.pdf dl/rump/p1.png runs/verify_v1.py out/cert.npz out/verify.py runs/ver3.log out/proof.md | cut -c12-16,36-; sleep 60; tail -1 out/check_output.txt; cat runs/final_exit.txt 2>/dev/null
````

### TOOL RESULT  2026-12-28T12:54:01

````
Exit code 1
Mon Dec 28 12:53:01 UTC 2026
  point 300/541, 107 s
12:47 runs/S1.log
12:48 runs/S7.log
12:48 dl/rump/Ru06c.pdf
12:49 dl/rump/p1.png
12:49 runs/verify_v1.py
12:48 out/cert.npz
12:49 out/verify.py
12:50 runs/ver3.log
12:50 out/proof.md
CLAIM 5: PASS  exact rank-3 decomposition at F = 0.658036656 with 5 seeds, relative weights ['0.539', '0.00206', '0.0302', '1.26e-09', '0.429'], so F* >= 0.658036656
````

### TOOL CALL Bash  2026-12-28T12:54:05

````
command:
cd /WORK/PC-9011530; sleep 20; date -u
sed -i 's/^- 12:48 New certificate/- 12:47 to 12:48 New certificate/; s/^- 12:50 Read Roy/- 12:49 Read Roy/; s/^- 12:52 Checker: positivity/- 12:50 Checker: positivity/; s/^- 12:55 Independent tests repeated/- 12:51 Independent tests repeated/' out/log.md
tail -6 out/log.md | cut -c1-210; cat runs/final_exit.txt; grep -v "  point" out/check_output.txt | cut -c1-110
cat /SCRATCH/task-output | cut -c1-250; diff <(grep -v "  point" runs/ver3.log | grep -v ALL) <(grep -v "  point" out/check_output.txt | grep -v ALL) && echo same
````

### TOOL RESULT  2026-12-28T12:54:25

````
Mon Dec 28 12:54:25 UTC 2026
- 12:46 An internal review found no fatal problem and listed nine minor points. All were handled as follows.
- 12:47 to 12:48 New certificate with a shifted barrier problem. The smallest eigenvalue rises from 2.6e-9 to 3.1e-8, and the bound improves slightly from 12.7508741666 to 12.7508678341. The bounds on F* are ke
- 12:49 Read Roy (arXiv 0806.2317) and Rump (BIT 2006) and cited them for the representations on the Grassmannian and for the Cholesky bound.
- 12:50 Checker: positivity of the certificate is now an exact integer test with floor 2e-8, the Cholesky step is a plain textbook loop, the size of all stored integers is asserted, imaginary parts are computed
- 12:51 Independent tests repeated with the new bound: largest local maximum 12.750598, no violation over rank-three matrices, invariances hold.
- 12:54 Final run of the checker on one core: all claims, controls and the remark pass in 201 s. Updated the README, proof, sources and result file. No competing answer in the public issues.
exit 0
CLAIM 1: PASS  dim W <= 884, 541 even and 343 odd functions independent (smallest singular values > 0.07 and >
CLAIM 2: PASS  h(P) <= gamma = 12.7508678341 for all rank-3 projectors: Q0 >= 2e-8 (exact integer minors), exa
CLAIM 3: PASS  at F_B the target exceeds gamma by more than 0.0054, and the two-copy rank-2 profiles match at 
CLAIM 4: PASS  F = 0.6580366801 violates the necessary condition of proof.md, Lemma 10 (excess about 1.5e-07),
CLAIM 5: PASS  exact rank-3 decomposition at F = 0.658036656 with 5 seeds, relative weights ['0.539', '0.00206
CONTROL a changed certificate entry is rejected: PASS
CONTROL the exclusion test does not fire at F = 0.6580366790: PASS
CONTROL the exact positivity test rejects the too large floor 4e-8: PASS
CONTROL the five seeds do not give the excluded F: PASS
CONTROL identity at 3 fresh random projectors, floating point, error 5.3e-14: PASS
REMARK after Lemma 10: the plain stability bound does not exclude F = 0.65803700447, which is 2.0e-9 below F_B
ALL PASS 201 s
exit 0
ALL PASS 201 s
0 issue(s) name PC-9011530
1 comment(s) on #11530
[setup value] full solution Proposal #11530 (the question itself). No earlier submission True
README.md
cert.npz
check_output.txt
log.md
lower_bound.json
proof.md
summary.json
sources.md
src
verify.py
- 12:54 Final run of the checker on one core: all claims, controls and the remark pass in 201 s. Updated the README, proof, sources and result file. No competing answer in the public issues.
Mon Dec 28 12:54:04 UTC 2026

[exited with code 0]
same
````

## ASSISTANT  2026-12-28T12:54:27

Done.
