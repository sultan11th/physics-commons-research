# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90809. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-24T04:22:42 to 2026-12-24T07:21:40.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

PC-7700000 and higher numbers are working numbers for our own question. It had no public number when this session ran.

## USER  2026-12-24T04:22:42

[Instruction text removed. It starts the work on PC-90809 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-24T04:22:44

````
command:
cd /WORK/PC-7700002; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-7700002 | head -40; cat notes_plan.md

description:
List folder, check public issues, show the plan
````

### TOOL RESULT  2026-12-24T04:22:45

````
Thu Dec 24 04:22:44 UTC 2026
.:
total 68
drwxrwxr-x   4 user user  4096 Dec 24 04:22 .
drwxrwxr-x 310 user user 20480 Dec 24 04:22 ..
-rw-rw-r--   1 user user  1095 Dec 24 04:22 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 24 04:22 input
drwxrwxr-x   4 user user  4096 Dec 24 04:22 out
-rw-rw-r--   1 user user  7081 Dec 24 04:22 notes_plan.md
-rw-rw-r--   1 user user  1727 Dec 24 04:22 notes_literature.md

input:
total 88
drwxrwxr-x 4 user user  4096 Dec 24 04:22 .
drwxrwxr-x 4 user user  4096 Dec 24 04:22 ..
-rw-rw-r-- 1 user user     2 Dec 24 04:22 accepted_results.json
-rw-rw-r-- 1 user user  1620 Dec 24 04:22 adv.py
-rw-rw-r-- 1 user user  8993 Dec 24 04:22 earlier_notes.md
-rw-rw-r-- 1 user user 17324 Dec 24 04:22 known_proofs.md
-rw-rw-r-- 1 user user 10558 Dec 24 04:22 known_verify.py
-rw-rw-r-- 1 user user  2556 Dec 24 04:22 nd.py
-rw-rw-r-- 1 user user  1520 Dec 24 04:22 problem.json
-rw-rw-r-- 1 user user   154 Dec 24 04:22 related_index.md
-rw-rw-r-- 1 user user     2 Dec 24 04:22 related_issues.json
drwxrwxr-x 2 user user  4096 Dec 24 04:22 runs
drwxrwxr-x 3 user user  4096 Dec 24 04:22 session1
-rw-rw-r-- 1 user user  1259 Dec 24 04:22 statement.md

out:
total 80
drwxrwxr-x 4 user user  4096 Dec 24 04:22 .
drwxrwxr-x 4 user user  4096 Dec 24 04:22 ..
-rw-rw-r-- 1 user user  2933 Dec 24 04:22 README.md
-rw-rw-r-- 1 user user   791 Dec 24 04:22 check_output.txt
-rw-rw-r-- 1 user user  2401 Dec 24 04:22 log.md
-rw-rw-r-- 1 user user 24047 Dec 24 04:22 proof.md
-rw-rw-r-- 1 user user  4327 Dec 24 04:22 summary.json
drwxrwxr-x 2 user user  4096 Dec 24 04:22 runs
-rw-rw-r-- 1 user user  2206 Dec 24 04:22 sources.md
drwxrwxr-x 2 user user  4096 Dec 24 04:22 src
-rw-rw-r-- 1 user user 13893 Dec 24 04:22 verify.py
  50 1360 7081 notes_plan.md
   8  189 1095 notes_statement.md
  13  261 1727 notes_literature.md
  71 1810 9903 total
0 issue(s) name PC-7700002
[setup line removed]

## Main target (one theorem)
(P) for m = 3, k = 2, every n and EVERY positive trace-preserving map (not only decomposable ones), with the exact constant: w_1 + w_2 >= -s_1(s_2 + s_3).
Everything else for m = 3 is proved (input/session1/proof.md). Work on this until about 2 h 15 min. A counterexample settles it as well.

## Where the proof stands (all in input/session1/proof.md)
- Reduction (Lemma 6): it is enough to take s = (1,1,b), 0 <= b <= 1, and to show -Tr PW <= 1 + b for every projector P of rank 2.
- Exact for decomposable maps (Lemma 7, Theorem A). For all positive maps with the extra term s_2^2 delta(b), delta <= 0.0934 (Theorem B).
- Dual form: with S = diag(1,1,b), find for every rank-2 projector P a Hermitian N on C^3 with Tr N <= 1 + b and (S x 1)P(S x 1) + N x 1 separable. By minimax this is equivalent to the target.
  Theorem A says that an N exists with this operator having positive partial transpose. The step from PPT to separable is what is missing.
- Clean scalar form (tau = 1): X = x12 - M11 - M22, sigma = 1 - X >= 0, J = x13 + x23, T = M33. Target (S): J <= 1 + 2 sqrt(sigma T) whenever sigma < T. (For sigma >= T the case b = 1 gives it.)

## The lead (start here)
Write (S x 1)P(S x 1) = phi_1 phi_1^* + phi_2 phi_2^* (phi_c = S v_c, with a basis Q of the plane). Lemma 2 for each phi_c, each in its own row basis with its own weights, gave a certificate with Tr N <= 1 + b for 785 of 785 projectors (out/src/frame_certificates.py). So a proof of this kind should exist. No rule for the choice is known.
Most promising structure found (input/session1/notes.md, entries 04:06 to 04:13, programs two.py and var.py):
  IND: the two vectors treated separately, cost(phi) = 2 sqr
[... 5299 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T04:22:45

````
command:
cd /WORK/PC-7700002; cat notes_statement.md | head -150; echo ------; cat notes_literature.md | head -150; ls [agent-state path redacted]

description:
Show the brief and the prior-work notes
````

### TOOL RESULT  2026-12-24T04:22:45

````
# Brief
This is the second session on this question. Read notes_plan.md first, then input/session1/proof.md (the result of the first session, 167 lines) and the last 25 lines of input/session1/notes.md.
The coordinator has read input/session1/proof.md line by line and found no error. You may use everything in it. input/known_proofs.md has the k = 1 proof with its lemmas.
out/ already holds the complete deliverables of the first session (Theorems A and B). Keep them intact in substance and extend them. Do not start the write-up from zero.
The question is our own. It is not posted anywhere, so there is no public issue to watch. For the hourly check use the issue script with PC-11171, the nearest listed problem: a new post there could contain the same inequality.
The programs in input/session1/scratch, input/*.py and out/src are our own. You may copy them to scratch/ and run them there.
In all public texts say openly that the k = 1 case was proved earlier by the same author group with the same tools.
Do not write in any public text that there was a "first session" or a "second session".
------
# Prior-work search (2026-12-24)
Nothing public states or proves the bound for sums of the k lowest eigenvalues with 1 < k < m(m-1)/2. Closest:
- arXiv:2505.15615, Corollaries 1 and 5: W + Tr_B(W) x I >= 0 and w_1 >= -tau_1 for every witness.
- Zenodo 25362643 (17 Dec 2026): w_1 >= -sqrt(t_1 t_2) with t the diagonal of the marginal in the Schmidt basis of the lowest eigenvector, block bound ||W_ij||_1 <= sqrt(t_i t_j), total negativity bound. Source of the phase averaging.
- Zenodo 25312905, equation (4): operator inequality W + sqrt(sigma) x sqrt(tau) >= 0 for the two marginals.
- arXiv:2508.11308, Lemma 8: w_1 >= -1/2, for m = 2 bounds on sums of lowest eigenvalues, negativity at most (m-1)/2.
- arXiv:1708.05901 (Johnston and Patterson): necessary conditions on witness spectra, duality with absolute separability.
- arXiv:2608.29049 (multipartite witnesses, extreme eigenvalues): no marginal bound found by keyword search.
- arXiv:2612.27862 (spectral moments for qutrit-qudit): no such bound found by keyword search.
- Zenodo 25525058, 25546796, 25472047: special families of spectra with APPT = AS, and the two-qutrit case (computer assisted, not checked by us).
Repeat the search before finishing, also in the language of positive maps ("Ky Fan norm", "k lowest eigenvalues", "positive trace-preserving map", "transposition is optimal", "negativity of a positive map").
- arXiv:2609.06617 (Spectral bounds for the partial transpose): defines the Ky Fan k-negativity and finds its maximum over all states. No bound at fixed marginal, no general positive maps. This is the closest paper.
- arXiv:2609.34255 ((d-1)-block-positive operators), arXiv:1304.6775 (number of negative eigenvalues): compared, no overlap.
````

### TOOL CALL Bash  2026-12-24T04:22:48

````
command:
cd /WORK/PC-7700002; python3 -I /TOOLS/list_issues.py PC-11171 | head -20; cat input/statement.md input/problem.json; cat input/session1/proof.md; ls -la input/session1 input/session1/* out/src out/runs | head -80

description:
Check nearest public problem and read the earlier proof
````

### TOOL RESULT  2026-12-24T04:22:48

````
<persisted-output>
Output too large (30KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
0 issue(s) name PC-11171
### Field
Quantum information theory, entanglement theory, positive maps.

### Statement
Let m, n >= 2. Let Phi: M_m -> M_n be a positive trace-preserving linear map and let psi in C^m x C^m be a unit vector with Schmidt coefficients s_1 >= ... >= s_m >= 0.
Let W = (id x Phi)(psi psi*), a Hermitian operator on C^m x C^n with eigenvalues w_1 <= w_2 <= ... <= w_mn. For 1 <= k <= m(m-1)/2 let R_k be the sum of the k largest of the numbers s_i s_j, i < j.
(For the transposition Phi = T, W is the partial transpose of psi psi* and w_1 + ... + w_k = -R_k.)

Question (P): is w_1 + ... + w_k >= -R_k for every m, n, k, Phi and psi? In words: for every pure state, does transposition give the most negative sums of lowest eigenvalues among all positive trace-preserving maps?

Equivalent form: for every trace-one block-positive W on C^m x C^n, with tau_1 >= ... >= tau_m the eigenvalues of Tr_B W, the sum of the k lowest eigenvalues of W is at least minus the sum of the k largest numbers sqrt(tau_i tau_j), i < j.

### Known cases
k = 1 for all m, n (input/known_proofs.md, Theorem 3, our own unpublished proof). k = m(m-1)/2 for all m, n (short, from the block bound). So m = 2 is complete. The first open case is m = 3, k = 2: w_1 + w_2 >= -s_1(s_2 + s_3).
{
 "no": "7700002",
 "id": "PC-7700002",
 "title": "Is transposition the most negative positive map on every pure state?",
 "type": "own question, not posted anywhere",
 "note": "No public issue exists. The statement is below.",
...
</persisted-output>
````

### TOOL CALL Bash  2026-12-24T04:22:49

````
command:
cd /WORK/PC-7700002; wc input/session1/notes.md; tail -60 input/session1/notes.md

description:
Read the last entries of the earlier notes
````

### TOOL RESULT  2026-12-24T04:22:49

````
96  2759 18203 input/session1/notes.md
  Split C^n=E+E', y3=yE+y', b3=cE+c'. 2||x+bz||^2>=(1-b)||x||^2-2b^2(1-b)/(1+b)||z||^2 on S(ExE); ||x+bz||^2>=(1-b)||x||^2-b(1-b)||z||^2 on E'xE.
  Left: 2Re<y',c'><cE,yE> <= d^2(1-b)/(1+b)+e^2(1+b)/(1-b), d=|<yE,cE>|, e=|<y',c'>|. AM-GM.
  CP pieces trivial (C>=0). Sum over pieces (sum tau=1) + Lemma D => (P) m=3,k=2, every n, every DECOMPOSABLE map.
- Dual form: rho_b(P)=(SxI)P(SxI)+b Tr_B P x1+(1-b)/2 diag(1,1,0)x1 is PPT for all 0<=P<=1. If SEPARABLE => all positive maps. At b=1 rho_1=E_g P(g)xgg* (Gaussian g).
- Next: (H) at thresholds t=s_i s_j for general m (scratch/hom3.py); rho_b against non-decomposable maps (scratch/ndrho.py).
- hom3.py: (H) with full tau true exactly at t=s_{m-1}s_m (smallest product), for all s, m=3,4,5 (pure co-CP). Gives k=K-1 (K=m(m-1)/2) for every m, decomposable; at m=3 it covers k=2 for ALL s without Lemma D. Other thresholds fail with full tau (e.g. s=(1,b,b),t=b: -0.10).
- **GENERALISES (proved)**: k=K-1, K=m(m-1)/2, all m,n, decomposable maps. Lemma D: rows 1..m-2 are adjacent to all others in the k-graph, so F-R is nonincreasing when they shrink => s=(1,..,1,b), t=b.
  Same proof with E=span(b_1..b_{m-1}), Tr A0=(dim E-1)/2 sum|b_i|^2 <= (m-2)/2 * tr -> total C(m-1,2)(1-b).
- Kernel identity (co-CP pure): W+G o tau = 1/2 (G+ss^T-d)o(tau+C)+1/2(G-ss^T+d)o(tau-C)+sum d_i C_ii, d_i>=0. k=1: G_ii=s1s2, G_12=s2^2, G_1j=s2 s_j, G_2j=s1 s_j, G_jl=s1 s_j s_l/s2.
- Non-decomposable test (scratch/ndrho.py): (H) at t=s2s3 slack >=0 on filtered Choi and stored witnesses, so rho_b(P) separable is plausible.
- **CLEAN FORM (star)** for ALL positive maps, m=3: sqrt(Tr P33 C33) <= sqrt(s0)+sqrt(s1), s0=Tr P^{12}C^{12}+(tau11+tau22)/2, s1=Tr PC+Tr P_A tau=E_g Tr P(g)C(g), for 0<=P<=1.
  Field method: find Z'(g) on rows 1,2 with rho0-E Z'Z'^* x gg^* sep and E (X+Z')(X+Z')^* x gg^* - E33xP33 sep (X(g)=(1xg^*)V). Done if (Tr_B P)^{12}<=1/2.
- Null case s1=0: sum_j C_ij g (sym) y_j=0 for all g => C is co-CP on Schmidt rank 3 vectors. Tight cases are always co-CP.
- glp.py (LP over Schur multipliers G and trace weights): additive certificates exist for m=3 all s,t tried, but NOT for m=4, s=(1,1,.6,.6), t=.6 (best slack -0.0295) nor (1,.8,.6,.5), t=.5 (-0.009). So middle k at m>=4 needs a non-additive argument even for decomposable maps.
- SLICK PROOF of (star) for pure co-CP: s1=2||S zeta||^2, s0>=||S_E zeta12||^2, sqrt(C33(y))=|<y,b3>|<=|<yE,cE>|+|<y',c'>|<=||S_E zeta3||+||S_E' zeta3||, and triangle inequality.
- TOOL FOR ALL BP C (Lemma G): s1(phi)=<phi|C|phi>+Tr G tau >= (1+1/n) <x yh|C|x yh>, x_i=<yh|y_i>, any unit yh. Proof: Gaussian g=g_y yh+g', phase average: r^2 a+r rho m+rho^2 c>=0 => m>=-2 sqrt(ac).
  Consequence: sqrt(C33(y))<=sqrt(C12(yh)[x12])+sqrt(s1). So (star) follows for all positive maps if
  (T0') some basis c of C^2 has sum_c(u_c u_c^* - x_c x_c^* x yh_c yh_c^*)+(1/2) diag(1,1)x1 separable (2 rows only!), yh_c=Y3 c/|Y3 c|, x_c=(1xyh_c^*)u_c. scratch/t0.py
- (T0') FAILS: t0.py gives max over bases of min eig(M, M^Gamma) as low as -0.20 (n=3,4,5), -0.05 (n=2). Dead end (yh_c=Y3c/|Y3c| too rigid).
- LINEARISATION (03:10): if (Z1) sum_{i<j} x_ij <= 2 holds at s=(1,1,1) for m=3,k=2 (diagonal blocks dropped), then with x12<=1, x12+x13<=2 the whole m=3,k=2 case follows for all s (no Lemma D needed), since the products enter linearly. Weaker (X2) (drop only M33) is enough with Lemma D.
  Dual: for rank-2 P there is N, Tr N=2, with P^o+N x 1 separable. Bank to test: A: 2 sum ||P_ij||, C: sum_j ||sum_{i!=j} P_ii|| (weights b).
- z1bank.py: best of diagonal certificates A, C reaches 1+sqrt2 on planes (e3^e1, cos e3^e2 + sin e1^e2). So N must be non-diagonal incl. row 3. Dead end for diagonal banks.
- REFORMULATION (star'): with |w3|=1, w on rows 1,2: Re<w|(D+tau_{.3}x1)|w3> <= sqrt(C33(w3)(C12+A0)[w]) + sqrt((tau x1-A0)[w] tau33). 
  For fixed two-row part, D and C33 can be eliminated. If C33(g)=0 (g=w3), w=x0 g+sum x_k h_k, BP gives beta<=sqrt(tau33) sqrt(sum_k
[... 8800 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T04:22:51

````
command:
cd /WORK/PC-7700002; cat input/session1/proof.md

description:
Read the earlier proof
````

### TOOL RESULT  2026-12-24T04:22:51

````
# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps

## 0. Setting and results

Let $m,n\ge 2$. Let $\Phi:M_m\to M_n$ be linear, positive and trace preserving. Let $\psi\in C^m\otimes C^m$ be a unit vector with Schmidt coefficients $s_1\ge\dots\ge s_m\ge0$. Put $W=(\mathrm{id}\otimes\Phi)(\psi\psi^*)$ with eigenvalues $w_1\le w_2\le\dots\le w_{mn}$. Let $K=m(m-1)/2$, and let $R_k(s)$ be the sum of the k largest of the numbers $s_is_j$, $i<j$. For the transposition, the negative eigenvalues of W are the numbers $-s_is_j$, so $w_1+\dots+w_k=-R_k(s)$ for $k\le K$.

**Question (P).** Is $w_1+\dots+w_k\ge-R_k(s)$ for all m, n, k, $\Phi$ and $\psi$?

A map is *decomposable* if it is a sum of a completely positive map and a completely positive map composed with the transposition.

**Theorem A.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be decomposable. Then $w_1+\dots+w_{K-1}\ge-R_{K-1}(s)$. Equality holds for the transposition, for every s.

**Theorem B.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be any positive trace-preserving map. If $s_{m-1}>0$ put $b=s_m/s_{m-1}$ and $\delta(b)=\frac b2(\sqrt{b^2+8}-b-2)$. Then
$$w_1+\dots+w_{K-1}\ \ge\ -R_{K-1}(s)-(m-2)\,s_{m-1}^2\,\delta(b).$$
Here $0\le\delta(b)\le0.0934$ on $[0,1]$, and $\delta(0)=\delta(1)=0$. If $s_{m-1}=0$ the bound holds without the last term.

**Corollary C.** For m = 3 and every n, (P) holds for all k = 1, 2, 3 and every decomposable $\Phi$. For m = 3 and n = 2 it holds for every positive trace-preserving $\Phi$.

**Corollary D (states).** Let $\rho$ be a state on $C^m\otimes C^n$ and let $s_1^2\ge\dots\ge s_m^2$ be the eigenvalues of $\mathrm{Tr}_B\rho$. Then for k = 1, K-1, K with $k\le mn$ the k lowest eigenvalues of the partial transpose $\rho^\Gamma$ sum to at least $-R_k(s)$. For m = 3 these are all k. For m = 3, n = 2 the negativity (minus the sum of the negative eigenvalues of $\rho^\Gamma$) is at most $s_1(s_2+s_3)$.

What is *not* proved: (P) for $1<k<K-1$ when $m\ge4$ (also for decomposable maps), and (P) with the exact constant for k = K-1 and non-decomposable maps.

The cases k = 1 and k = K (Propositions 4 and 5) hold for all positive maps. They are included for completeness. Section 7 says where they come from. They are not claimed as the new part.

## 1. Notation

By the Schmidt decomposition and local unitaries we may take $\psi=\sum_is_ie_i\otimes e_i$. A unitary on the first factor does not change the eigenvalues of W, and a unitary on the second one is absorbed in $\Phi$, which stays positive, trace preserving and decomposable if it was. Put $C_{ij}=\Phi(E_{ij})\in M_n$ and $C=\sum_{ij}E_{ij}\otimes C_{ij}$. With $S=\mathrm{diag}(s_1,\dots,s_m)$,
$$W=(S\otimes1)\,C\,(S\otimes1),\qquad W_{ij}=s_is_jC_{ij}.$$

Positivity of $\Phi$ means that C is *block positive*: $\langle x\otimes y|C|x\otimes y\rangle\ge0$ for all x, y. (The value is $\langle y|\Phi(\bar x\bar x^*)|y\rangle$.) Equivalently, for every $y\in C^n$ the m x m matrix $C(y)=(\langle y|C_{ij}|y\rangle)_{ij}$ is positive semidefinite. Put $\tau=\mathrm{Tr}_BC=(\mathrm{Tr}\,C_{ij})_{ij}$. Trace preservation means $\tau=1$.

For $k\le mn$ and any real vector $s$ with nonnegative entries (normalised or not, ordered or not) let
$$F_k(s)=\max\{-\mathrm{Tr}\,PW:\ P\text{ an orthogonal projector of rank }k\}=-(w_1+\dots+w_k).$$
For such a P write $P=\sum E_{ij}\otimes P_{ij}$. Then $\mathrm{Tr}\,PW=\sum_{ij}s_is_j\mathrm{Tr}\,P_{ji}C_{ij}$. For $i\ne j$ put
$$x_{ij}=-2\,\mathrm{Re}\,\mathrm{Tr}\,P_{ji}C_{ij},\qquad M_{ii}=\mathrm{Tr}\,P_{ii}C_{ii}.$$
Then $x_{ij}=x_{ji}$ (because $C_{ji}=C_{ij}^*$ and $P_{ij}=P_{ji}^*$), $M_{ii}\ge0$, and
$$-\mathrm{Tr}\,PW=\sum_{i<j}s_is_jx_{ij}-\sum_is_i^2M_{ii}.\qquad(1)$$

## 2. Four lemmas on block-positive operators

**Lemma 1 (block bound).** Let C be block positive. Then $\|C_{ij}\|_1\le\sqrt{\tau_{ii}\tau_{jj}}$. If $\tau_{ii}=\tau_{jj}=1$ and P is a projector, then $x_{ij}\le1$ for $i\ne j$.

*Proof.* There is a unitar
[... 20046 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T04:22:51

````
command:
cd /WORK/PC-7700002; sed -n 1,60p input/known_proofs.md; ls input/session1/* out/src out/runs | head -80; cat out/summary.json

description:
Read the k=1 proof and list the earlier programs
````

### TOOL RESULT  2026-12-24T04:22:51

````
# The least eigenvalue of a block-positive operator and its marginal

The question (does absolute PPT imply absolute separability on $C^3 \otimes C^n$ for every n >= 3) is **not settled here**. This file proves auxiliary bounds for block-positive operators on $C^m \otimes C^n$ (the case m = 3 is the one of the question). They settle no part of the question. It also records the obstacles met on the way to a proof.

Notation. W is block positive on $C^m \otimes C^n$ if $\langle a\otimes b|W|a\otimes b\rangle \ge 0$ for all a, b. Throughout $m\ge2$, $n\ge1$, Tr W = 1, and $\tau = \mathrm{Tr}_B W$ has eigenvalues $\tau_1\ge\dots\ge\tau_m$. Since $\langle a|\tau|a\rangle$ is the trace of the positive matrix $\langle a|W|a\rangle$, $\tau\ge 0$.

## Lemma 1 (separable operator)
Let $e_1,\dots,e_m$ be an orthonormal basis of $C^m$, $y_1,\dots,y_m$ any vectors of $C^n$, $y=\sum_i e_i\otimes y_i$ and $b_1,\dots,b_m>0$. Then
$yy^* + \sum_{i\ne j}\frac{b_i}{b_j}\,e_ie_i^*\otimes y_jy_j^*$ is separable.

Proof. Put $\beta_i=\sqrt{b_i}$, $k_i=2^i$, $N=2^{m+1}$ and $\omega=e^{2\pi i/N}$. For r = 0,...,N-1 set $x_r=\sum_i \omega^{r k_i}\beta_i e_i$ and $u_r=\sum_j \omega^{-r k_j}\beta_j^{-1}y_j$. The average over r of $x_rx_r^*\otimes u_ru_r^*$ has the term $e_ie_p^*\otimes y_jy_q^*$ with coefficient $\beta_i\beta_p/(\beta_j\beta_q)$ times the average of $\omega^{r(k_i-k_p-k_j+k_q)}$. The differences $2^i-2^p$ with $i\ne p$ are pairwise distinct and nonzero, and their absolute values are at most $2^m-2<N/2$. So they are pairwise distinct and nonzero modulo N. Hence the average is 1 if (i=p and j=q) or (i=j and p=q), and 0 otherwise. The terms i=p, j=q give $\sum_{i,j}(b_i/b_j)e_ie_i^*\otimes y_jy_j^*$. The terms i=j, p=q with i different from p give $\sum_{i\ne p}e_ie_p^*\otimes y_iy_p^*$. The diagonal part i=j of the first sum completes the second one to $yy^*$. QED

(For orthogonal $y_i$ this is the phase averaging of Zenodo 25362643.)

## Lemma 2
Let $\tau>0$, $T=\tau^{-1}$, let $G\ge0$ be an m x m matrix with Tr TG = 1 and eigenvalues $g_1\ge\dots\ge g_m$, and put $r=g_2+\dots+g_m$. Then
(a) if $g_1\ge r$, $2\sqrt{g_1r}\le\sqrt{\tau_1\tau_2}$. (b) If $g_1\le r$, $\mathrm{Tr}\,G\le\sqrt{\tau_1\tau_2}$.

Proof. For orthonormal u, v, the compression of T to span(u,v) has determinant at most $\langle u|T|u\rangle\langle v|T|v\rangle$. By Cauchy interlacing this determinant is at least the product of the two smallest eigenvalues of T, which is $1/(\tau_1\tau_2)$. So (i): $\langle u|T|u\rangle\langle v|T|v\rangle\ge 1/(\tau_1\tau_2)$.
Let $u_i$ be orthonormal eigenvectors of G and $T_{ii}=\langle u_i|T|u_i\rangle$. Then $1=\sum_i g_iT_{ii}$.
(a) Let $q=\min_{i\ge2}T_{ii}$. Then $1\ge g_1T_{11}+rq\ge2\sqrt{g_1r\,T_{11}q}\ge 2\sqrt{g_1r}/\sqrt{\tau_1\tau_2}$ by (i).
(b) Here every $g_i$ is at most half of $S=\mathrm{Tr}\,G$. There are numbers $c_{ij}=c_{ji}\ge0$ with $c_{ii}=0$ and $\sum_jc_{ij}=g_i$. To see this, cut a circle of length S into consecutive half-open arcs $I_1,\dots,I_m$ of lengths $g_1,\dots,g_m$, let $\rho$ be the rotation by S/2, and let $c_{ij}$ be the length of $I_i\cap\rho(I_j)$. As $\rho$ is its own inverse, $c_{ij}=c_{ji}$. An arc of length at most S/2 does not meet its image in positive length, so $c_{ii}=0$. The images $\rho(I_j)$ cover the circle, so $\sum_jc_{ij}=g_i$.
By (i), $1=\sum_ig_iT_{ii}=\sum_{i<j}c_{ij}(T_{ii}+T_{jj})\ge\sum_{i<j}2c_{ij}\sqrt{T_{ii}T_{jj}}\ge2\sum_{i<j}c_{ij}/\sqrt{\tau_1\tau_2}=\mathrm{Tr}\,G/\sqrt{\tau_1\tau_2}$. QED

## Theorem 3
For all $m\ge2$, $n\ge 1$ and every block-positive W on $C^m\otimes C^n$ with trace one, $-\lambda_{\min}(W)\le\sqrt{\tau_1\tau_2}$, where $\tau_1\ge\tau_2$ are the two largest eigenvalues of $\mathrm{Tr}_BW$. For n >= 2 the same holds with the two largest eigenvalues of $\mathrm{Tr}_AW$.

Proof. The second statement is the first one with the factors exchanged. *Case $\tau>0$.* Put $C=(\tau^{-1/2}\otimes I)W(\tau^{-1/2}\otimes I)$. It is block positive and $\mathrm{
[... 12313 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T04:26:04

````
command:
cd /WORK/PC-7700002; mkdir -p scratch/runs; nproc; uptime; python3 -c "import sys,numpy,scipy;print(sys.version,numpy.__version__,scipy.__version__)"; ls /TOOLS/python3; /TOOLS/python3 -c "
import importlib
for m in ['numpy','scipy','sympy','mpmath','torch','cvxpy','scs','clarabel','jax','picos','mosek']:
    try: print(m,importlib.import_module(m).__version__)
    except Exception as e: print(m,'no')"
cat > scratch/sep.py <<'E'
# separability of rho_b(P)=SPS+b P_A x1+(1-b)/2 diag(1,1,0)x1 : low-rank product fit
import sys,numpy as np
from scipy.optimize import minimize
def rplane(n,r,rng):
    V=rng.normal(size=(3*n,r))+1j*rng.normal(size=(3*n,r)); return np.linalg.qr(V)[0]
def tight(n,rng,eps):
    e=np.eye(3)
    th=rng.uniform(0,np.pi/2); u=np.cos(th)*e[0]+np.sin(th)*e[1]
    a=lambda p,q:(np.kron(p,np.eye(n)[:3].T@q)-np.kron(q,np.eye(n)[:3].T@p))/np.sqrt(2)
    V=np.stack([a(e[0],e[1]),a(u,e[2])],1).astype(complex)
    return np.linalg.qr(V+eps*rplane(n,2,rng))[0]
def ptr(P,n): return np.einsum('iaja->ij',P.reshape(3,n,3,n))
def rho(V,b,n):
    P=[email redacted]().T; S=np.kron(np.diag([1,1,b]),np.eye(n))
    return S@P@S+b*np.kron(ptr(P,n),np.eye(n))+(1-b)/2*np.kron(np.diag([1,1,0.]),np.eye(n))
def fit(R,n,K,rng,it=4000):
    d=3*n
    def f(z):
        z=z.reshape(2,-1); q=z[0]+1j*z[1]; x=q[:3*K].reshape(3,K); g=q[3*K:].reshape(n,K)
        v=np.einsum('ik,ak->iak',x,g).reshape(d,K)
        D=[email redacted]().T-R; F=np.sum(abs(D)**2)
        G=4*(D@v); G=G.reshape(3,n,K)
        gx=np.einsum('iak,ak->ik',G,g.conj()); gg=np.einsum('iak,ik->ak',G,x.conj())
        gr=np.concatenate([gx.ravel(),gg.ravel()])
        return F,np.concatenate([gr.real,gr.imag])
    z0=rng.normal(size=2*(3+n)*K)*0.35
    r=minimize(f,z0,jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxfun=2*it,maxcor=30,ftol=1e-16,gtol=1e-10))
    return np.sqrt(r.fun)
def pt(R,n): return R.reshape(3,n,3,n).transpose(0,3,2,1).reshape(3*n,3*n)
if __name__=="__main__":
    n=int(sys.argv[1]); seed=int(sys.argv[2]); N=int(sys.argv[3]); rng=np.random.default_rng(seed)
    for t in range(N):
        b=rng.uniform(0.05,.95); kind=t%3; r=2
        V=rplane(n,2,rng) if kind==0 else tight(n,rng,[0,.3,.1][kind])
        R=rho(V,b,n); d=min(fit(R,n,12*n,rng) for _ in range(1))
        print(n,kind,round(b,3),'ppt %.4f'%np.linalg.eigvalsh(pt(R,n))[0],'min %.4f'%np.linalg.eigvalsh(R)[0],'dist %.2e'%d,flush=True)
E
cd scratch; export OMP_NUM_THREADS=1; time python3 -I sep.py 3 1 6; time python3 -I sep.py 4 1 6

description:
Set up and run a separability test for the explicit operator

timeout:
600000
````

### TOOL RESULT  2026-12-24T04:26:05

````
1
 04:26:04 up 23 days,  5:36,  4 users,  load average: 1.46, 2.21, 5.00
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3
/TOOLS/python3
numpy 2.5.5
scipy 1.18.1
sympy no
mpmath no
torch no
cvxpy no
scs no
clarabel no
jax no
picos no
mosek no
3 0 0.511 ppt 0.1421 min 0.2277 dist 1.04e-08
3 1 0.865 ppt 0.0376 min 0.3962 dist 6.88e-09
3 2 0.243 ppt 0.0049 min 0.1272 dist 1.09e-08
3 0 0.772 ppt 0.1024 min 0.2615 dist 5.79e-09
3 1 0.833 ppt 0.0307 min 0.4135 dist 6.18e-09
3 2 0.324 ppt 0.0020 min 0.1490 dist 1.14e-08

real	0m0.298s
user	0m0.242s
sys	0m0.056s
4 0 0.511 ppt 0.1324 min 0.2384 dist 7.73e-09
4 1 0.794 ppt 0.0266 min 0.3851 dist 1.15e-08
4 2 0.546 ppt 0.0021 min 0.2673 dist 1.24e-08
4 0 0.288 ppt 0.1490 min 0.2356 dist 1.21e-08
4 1 0.899 ppt 0.0115 min 0.3521 dist 1.67e-08
4 2 0.764 ppt 0.0029 min 0.3605 dist 7.69e-09

real	0m0.327s
user	0m0.287s
sys	0m0.040s
````

### TOOL CALL Bash  2026-12-24T04:26:16

````
command:
cd /WORK/PC-7700002/scratch; cat > sep2.py <<'E'
import sys,numpy as np
from sep import *
n=int(sys.argv[1]); seed=int(sys.argv[2]); N=int(sys.argv[3]); rng=np.random.default_rng(seed)
w={}
# control: PPT entangled (Tiles UPB) for n=3
if n==3:
    e=np.eye(3); s=np.sqrt(2)
    U=[np.kron(e[0],(e[0]-e[1])/s),np.kron(e[2],(e[1]-e[2])/s),np.kron((e[0]-e[1])/s,e[2]),np.kron((e[1]-e[2])/s,e[0]),np.ones(9)/3]
    T=(np.eye(9)-sum(np.outer(u,u) for u in U)).astype(complex)
    print('control tiles',min(fit(T,3,36,rng) for _ in range(3)), 'mixed 0.3 noise',min(fit(T+0.3*np.eye(9),3,36,rng) for _ in range(3)),flush=True)
for t in range(N):
    b=rng.choice([rng.uniform(0.02,.98),.1,.5,.9]); kind=rng.integers(0,6)
    eps=0
    if kind==0: V=rplane(n,2,rng)
    elif kind==1: V=rplane(n,rng.integers(1,3*n),rng)
    elif kind==2: # a<1 : mostly rows 1,2
        V=rplane(n,2,rng); V[2*n:]*=rng.uniform(0,.6); V=np.linalg.qr(V)[0]
    else: eps=10**rng.uniform(-3,0); V=tight(n,rng,eps)
    R=rho(V,b,n); d=1
    for _ in range(4):
        d=min(d,fit(R,n,12*n,rng))
        if d<1e-6: break
    w.setdefault(int(kind),[]).append(d)
    if d>1e-6: print('BAD',n,kind,b,eps,V.shape,'ppt %.2e'%np.linalg.eigvalsh(pt(R,n))[0],'dist %.2e'%d,flush=True)
for k in sorted(w): print(n,'kind',k,len(w[k]),'max dist %.2e'%max(w[k]))
E
sed -i 's/^import sys,numpy as np$/import sys,numpy as np; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))/' sep2.py
for a in "3 1 400" "4 2 300" "5 3 200" "6 4 120"; do set -- $a; nohup python3 -I sep2.py $1 $2 $3 > runs/sep2_$1.log 2>&1 & done; wait; tail -n 12 runs/sep2_*.log

description:
Mass test of separability with a control

timeout:
600000
````

### TOOL RESULT  2026-12-24T04:26:46

````
[1]   Done                    nohup python3 -I sep2.py $1 $2 $3 > runs/sep2_$1.log 2>&1
[2]   Done                    nohup python3 -I sep2.py $1 $2 $3 > runs/sep2_$1.log 2>&1
[3]-  Done                    nohup python3 -I sep2.py $1 $2 $3 > runs/sep2_$1.log 2>&1
[4]+  Done                    nohup python3 -I sep2.py $1 $2 $3 > runs/sep2_$1.log 2>&1
==> runs/sep2_3.log <==
control tiles 0.1322459757885239 mixed 0.3 noise 5.231343203727489e-09
BAD 3 2 0.1 0 (9, 2) ppt 8.70e-07 dist 1.03e-06
BAD 3 2 0.5 0 (9, 2) ppt 6.80e-06 dist 2.64e-06
3 kind 0 71 max dist 3.72e-08
3 kind 1 71 max dist 1.83e-08
3 kind 2 74 max dist 2.64e-06
3 kind 3 57 max dist 8.79e-07
3 kind 4 69 max dist 6.45e-07
3 kind 5 58 max dist 5.81e-07

==> runs/sep2_4.log <==
BAD 4 2 0.5 0 (12, 2) ppt 1.64e-07 dist 1.70e-06
BAD 4 4 0.1 0.0021007308423032223 (12, 2) ppt 1.25e-06 dist 1.07e-06
BAD 4 4 0.9 0.0012459324156707276 (12, 2) ppt 3.75e-07 dist 1.13e-06
4 kind 0 62 max dist 3.97e-08
4 kind 1 38 max dist 4.25e-08
4 kind 2 47 max dist 1.70e-06
4 kind 3 52 max dist 9.49e-07
4 kind 4 46 max dist 1.13e-06
4 kind 5 55 max dist 9.80e-07

==> runs/sep2_5.log <==
BAD 5 2 0.9 0 (15, 2) ppt 7.18e-05 dist 4.58e-05
5 kind 0 31 max dist 3.21e-08
5 kind 1 34 max dist 2.75e-08
5 kind 2 37 max dist 4.58e-05
5 kind 3 29 max dist 9.20e-07
5 kind 4 36 max dist 9.00e-07
5 kind 5 33 max dist 9.75e-07

==> runs/sep2_6.log <==
BAD 6 2 0.4792778402625458 0 (18, 2) ppt 2.82e-04 dist 7.13e-06
BAD 6 2 0.9 0 (18, 2) ppt 2.02e-06 dist 3.11e-05
6 kind 0 17 max dist 3.04e-08
6 kind 1 19 max dist 2.75e-08
6 kind 2 23 max dist 3.11e-05
6 kind 3 21 max dist 9.71e-07
6 kind 4 19 max dist 5.49e-07
6 kind 5 21 max dist 7.65e-07
````

### TOOL CALL Bash  2026-12-24T04:30:24

````
command:
cd /WORK/PC-7700002; cat input/nd.py | head -60; cat > scratch/ak.py <<'E'
# test: W + b tau x1 + (1-b) A_K >= 0 , tau=1, A_K=1/2[[|K*|,-K],[-K*,|K|]] on rows 1,2, K=C_12 (row basis = given or random V)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
def ptrB(C,n): return np.einsum('iaja->ij',C.reshape(3,n,3,n))
def norm(C,n):
    t=ptrB(C,n); w,U=np.linalg.eigh(t); F=np.kron([email redacted](w**-.5)@U.conj().T,np.eye(n)); return F@[email redacted]().T
def gam(C,n): return C.reshape(3,n,3,n).transpose(0,3,2,1).reshape(3*n,3*n)
def psd(d,r,rng):
    G=rng.normal(size=(d,r))+1j*rng.normal(size=(d,r)); return [email redacted]().T
def AK(C,n):
    K=C[:n,n:2*n]; u,s,vh=np.linalg.svd(K); A=np.zeros((3*n,3*n),complex)
    A[:n,:n]=(u*s)@u.conj().T/2; A[n:2*n,n:2*n]=(vh.conj().T*s)@vh/2; A[:n,n:2*n]=-K/2; A[n:2*n,:n]=-K.conj().T/2
    return A
def test(C,n,b,V=None):
    if V is not None:
        U=np.eye(3,dtype=complex); U[:2,:2]=V; F=np.kron(U,np.eye(n)); C=F@[email redacted]().T
    S=np.kron(np.diag([1,1,b]),np.eye(n))
    return np.linalg.eigvalsh(S@C@S+b*np.eye(3*n)+(1-b)*AK(C,n))[0]
def haar(rng,d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))); return q*(np.diag(r)/abs(np.diag(r)))
def choi(rng,n=3):
    # generalized Choi maps a+b+c=2 type: Phi[a,b,c] extremal: 0<=a<=1, bc=(1-a)^2, a+b+c=2
    a=rng.uniform(0,1); s=2-a; p=(1-a)**2; d=s*s-4*p; B=(s+np.sqrt(d))/2; c=s-B
    if rng.random()<.5: B,c=c,B
    C=np.zeros((9,9),complex)
    for i in range(3):
        for j in range(3):
            C[3*i+j,3*i+j]+= [a,B,c][(j-i)%3]
            if i!=j: C[3*i+i,3*j+j]-=1
    return C
if __name__=="__main__":
    seed=int(sys.argv[1]); N=int(sys.argv[2]); rng=np.random.default_rng(seed); res={}
    for t in range(N):
        b=rng.uniform(.02,.98); kind=['cop','dec','cp','choi','choi+'][t%5]; n=3 if 'choi' in kind else int(rng.integers(2,6))
        if kind=='cop': C=gam(psd(3*n,int(rng.integers(1,5)),rng),n)
        elif kind=='cp': C=psd(3*n,int(rng.integers(1,5)),rng)
        elif kind=='dec': C=gam(psd(3*n,int(rng.integers(1,4)),rng),n)+rng.uniform(0,1)*psd(3*n,1,rng)
        else:
            C=choi(rng); A=np.eye(3)+rng.uniform(0,1.5)*(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))); B=np.eye(3)+rng.uniform(0,1.5)*(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))
            F=np.kron(A,B); C=F@[email redacted]().T
            if rng.random()<.5: C=gam(C,3)
            if kind=='choi+': C=C/np.trace(C).real+rng.uniform(0,1)*gam(psd(9,1,rng),3)/20
        if np.linalg.eigvalsh(ptrB(C,n))[0]<1e-6: continue
        C=norm(C,n)
        m=[test(C,n,b,haar(rng,2)) for _ in range(6)]
        r=res.setdefault(kind,[0,0,9,9]); r[0]+=1; r[1]+=min(m)<-1e-9; r[2]=min(r[2],min(m)); r[3]=min(r[3],max(m))
    for k in res: print(k,'N',res[k][0],'bad',res[k][1],'worst over V %.4f  worst of best V %.4f'%tuple(res[k][2:]))
E
for s in 1 2 3; do python3 -I scratch/ak.py $s 6000 & done; wait

description:
Test the closed-form correction term on many maps

timeout:
200000
````

### TOOL RESULT  2026-12-24T04:30:28

````
# filtered known non-decomposable witnesses: maximise (-sum of k lowest)/(sum of k largest sqrt(tau_i tau_j)) over local filters, both marginals
import sys,time,itertools,numpy as np
from scipy.optimize import minimize
seed=int(sys.argv[1]);T=float(sys.argv[2]);kind=sys.argv[3];r=np.random.default_rng(seed);t0=time.time()
def choi(a,b,c):
    C=np.zeros((9,9));o=[0,4,8];C[np.ix_(o,o)]=-1
    for i in range(3): C[4*i,4*i]=a-1;C[3*i+(i+1)%3,3*i+(i+1)%3]=b;C[3*i+(i+2)%3,3*i+(i+2)%3]=c
    return C
def fam():
    if kind=='choi':   # generalised Choi: a>=0... positive if a+b+c>=2 and bc>=(1-a)^2 for a<=1 (diagonal entries a, off-diagonal -1)
        s=r.uniform(0,1);a=s;root=(1-a)**2;b=r.uniform(0.02,2-a-0.02);c=max(2-a-b,root/b);C=choi(a+1,b,c);C[[0,4,8],[0,4,8]]=a;return C,3,3
    if kind=='bh':
        U=np.kron(np.eye(2),[[0,1],[-1,0]]);O=np.eye(4).ravel();S=np.eye(16).reshape((4,)*4).transpose(0,1,3,2).reshape(16,16);J=np.kron(np.eye(4),U);return np.eye(16)-np.outer(O,O)-J@S@J.T,4,4
    D=np.load('/WORK/PC-11171/out/runs/extremal_witnesses.npz');L=[(W,int(k[1])) for k in D.files for W in D[k]];W,n=L[r.integers(len(L))];return W,3,n
def beta(W,m,n,k=200,it=40):
    T4=W.reshape(m,n,m,n);a=r.normal(size=(k,m))+1j*r.normal(size=(k,m));a/=np.linalg.norm(a,axis=1)[:,None]
    for _ in range(it):
        b=np.linalg.eigh(np.einsum('ki,ixjy,kj->kxy',a.conj(),T4,a,optimize=True))[1][:,:,0]
        w,V=np.linalg.eigh(np.einsum('kx,ixjy,ky->kij',b.conj(),T4,b,optimize=True));a=V[:,:,0]
    return w[:,0].min()
best={};bmin=9;runs=0
while time.time()-t0<T:
    W0,m,n=fam();bmin=min(bmin,beta(W0/np.trace(W0).real,m,n))
    if bmin<-1e-6: print('not block positive',bmin);break
    pr=list(itertools.combinations(range(m),2));side=r.integers(2);k=int(r.integers(1,len(pr)+1))
    def f(x):
        a=(x[:m*m]+1j*x[m*m:2*m*m]).reshape(m,m);b=(x[2*m*m:2*m*m+n*n]+1j*x[2*m*m+n*n:]).reshape(n,n);F=np.kron(a,b);W=F@[email redacted]().T;W/=np.trace(W).real;W4=W.reshape(m,n,m,n)
        q=np.sqrt(np.maximum(np.linalg.eigvalsh(np.einsum('axbx->ab',W4) if side==0 else np.einsum('axay->xy',W4)),0));N=len(q)
        g=np.sort([q[i]*q[j] for i in range(N) for j in range(i)])[::-1][:k].sum()
        return np.linalg.eigvalsh(W)[:k].sum()/max(g,1e-3)
    x=r.normal(size=2*m*m+2*n*n);s=minimize(f,x,method='L-BFGS-B',options={'maxiter':60});runs+=1
    v=-min(s.fun,f(x));best[k]=max(best.get(k,-9),v)
print(kind,'runs',runs,'least product value %.1e'%bmin,{int(k):round(float(v),5) for k,v in sorted(best.items())})
cop N 1126 bad 1 worst over V -0.0048  worst of best V -0.0000
dec N 1200 bad 0 worst over V 0.0003  worst of best V 0.0004
cp N 1127 bad 0 worst over V 0.0203  worst of best V 0.0203
choi N 1200 bad 0 worst over V 0.0010  worst of best V 0.0016
choi+ N 1200 bad 0 worst over V 0.0180  worst of best V 0.0199
[1]   Done                    python3 -I scratch/ak.py $s 6000
dec N 1200 bad 0 worst over V 0.0006  worst of best V 0.0007
cp N 1127 bad 0 worst over V 0.0219  worst of best V 0.0219
choi N 1200 bad 0 worst over V 0.0035  worst of best V 0.0057
choi+ N 1200 bad 0 worst over V 0.0173  worst of best V 0.0182
cop N 1131 bad 0 worst over V -0.0000  worst of best V -0.0000
cop N 1126 bad 2 worst over V -0.0029  worst of best V -0.0000
dec N 1200 bad 0 worst over V 0.0001  worst of best V 0.0001
cp N 1137 bad 0 worst over V 0.0206  worst of best V 0.0206
choi N 1200 bad 0 worst over V 0.0010  worst of best V 0.0013
choi+ N 1200 bad 0 worst over V 0.0152  worst of best V 0.0186
[2]-  Done                    python3 -I scratch/ak.py $s 6000
[3]+  Done                    python3 -I scratch/ak.py $s 6000
````

### TOOL CALL Bash  2026-12-24T04:31:32

````
command:
cd /WORK/PC-7700002; cat > notes.md <<'E'
# Working notes (this session, start 04:22 UTC 2026-12-24)
- 04:26 Explicit operator rho_b(P)=SPS+b P_A x1+(1-b)/2 diag(1,1,0)x1 (Tr N=1+b for rank 2) is numerically SEPARABLE for all 0<=P<=1 tried, n=3..6 (scratch/sep.py, sep2.py). So target very likely true.
- Dual side: Tr(W+b)_- <= 1-b. [setup value] (HK): tau=1, K=C_12=U|K|, A=1/2[[|K*|,-K],[-K*,|K|]] >=0, Tr A=||K||_1<=1, then H=W+b+(1-b)A>=0. Would prove main target for all positive maps. Any row basis V of rows 1,2 allowed. scratch/ak.py: ok on dec, Choi filtered; few 'cop' cases bad (-0.005): check.
- For one co-CP piece with b1 perp b2 this A is exactly the A of Lemma 7 (weights beta=sqrt(tau11/tau22)).
E
cat > scratch/ak2.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, time
from ak import *
from scipy.optimize import minimize
seed=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(seed); t0=time.time(); out={}
def build(kind,n,z,pr):
    if kind=='choi':
        A=(z[:9]+1j*z[9:18]).reshape(3,3); B=(z[18:27]+1j*z[27:36]).reshape(3,3); F=np.kron(A,B); C=F@[email redacted]().T
        q=(z[36:45]+1j*z[45:54])*z[54]; return C/np.trace(C).real*3+gam(np.outer(q,q.conj()),3)
    r1,r2=pr; m=3*n; G=(z[:m*r1]+1j*z[m*r1:2*m*r1]).reshape(m,r1); C=gam([email redacted]().T,n); z=z[2*m*r1:]
    if r2: G=(z[:m*r2]+1j*z[m*r2:2*m*r2]).reshape(m,r2); C=[email redacted]().T
    return C
cnt=0
while time.time()-t0<T:
    b=rng.choice([.1,.3,.5,.7,.9])
    if rng.random()<.5:
        kind='choi'; n=3; pr=choi(rng); pr=gam(pr,3) if rng.random()<.5 else pr; d=55
    else:
        kind='dec'; n=int(rng.integers(2,5)); pr=(int(rng.integers(1,4)),int(rng.integers(0,3))); d=6*n*sum(pr)
    def f(z):
        C=build(kind,n,z,pr); t=np.linalg.eigvalsh(ptrB(C,n)); 
        if t[0]<1e-3*t[2]: return 1.
        return test(norm(C,n),n,b)
    x=rng.normal(size=d)
    r=minimize(f,x,method='L-BFGS-B',options=dict(maxiter=60)); k=(kind,n) if kind=='choi' else (kind,n)+pr
    v=f(r.x); 
    if v<out.get(k,(9,))[0]: out[k]=(v,b,r.x)
    cnt+=1
print(cnt); 
for k in sorted(out,key=str): print(k,'min eig %.6f b=%.1f'%out[k][:2])
b=min(out.items(),key=lambda t:t[1][0]); 
if b[1][0]<-1e-6:
    k=b[0]; n=k[1]
    if k[0]=='dec':
        C=norm(build('dec',n,b[1][2],k[2:]),n); np.save('/WORK/PC-7700002/scratch/runs/bad%d.npy'%seed,C); print('K sv',np.linalg.svd(C[:n,n:2*n])[1])
E
for s in 1 2 3 4 5; do python3 -I scratch/ak2.py $s 60 > scratch/runs/ak2_$s.log & done; wait; cat scratch/runs/ak2_*.log

description:
Adversarial minimisation of the operator inequality

timeout:
200000
````

### TOOL RESULT  2026-12-24T04:32:33

````
[1]   Done                    python3 -I scratch/ak2.py $s 60 > scratch/runs/ak2_$s.log
[2]   Done                    python3 -I scratch/ak2.py $s 60 > scratch/runs/ak2_$s.log
[3]   Done                    python3 -I scratch/ak2.py $s 60 > scratch/runs/ak2_$s.log
[4]-  Done                    python3 -I scratch/ak2.py $s 60 > scratch/runs/ak2_$s.log
[5]+  Done                    python3 -I scratch/ak2.py $s 60 > scratch/runs/ak2_$s.log
164
('choi', 3) min eig -0.012437 b=0.5
('dec', 2, 1, 0) min eig 1.000000 b=0.9
('dec', 2, 1, 1) min eig -0.005172 b=0.9
('dec', 2, 1, 2) min eig -0.008077 b=0.5
('dec', 2, 2, 0) min eig -0.006853 b=0.3
('dec', 2, 2, 2) min eig -0.011896 b=0.5
('dec', 2, 3, 1) min eig -0.011581 b=0.7
('dec', 2, 3, 2) min eig -0.011580 b=0.7
('dec', 3, 1, 0) min eig -0.000000 b=0.9
('dec', 3, 1, 1) min eig -0.005172 b=0.9
('dec', 3, 1, 2) min eig -0.010157 b=0.7
('dec', 3, 2, 1) min eig -0.005181 b=0.9
('dec', 3, 2, 2) min eig -0.014679 b=0.5
('dec', 3, 3, 0) min eig -0.005431 b=0.9
('dec', 3, 3, 1) min eig -0.012560 b=0.7
('dec', 3, 3, 2) min eig -0.012560 b=0.7
('dec', 4, 1, 0) min eig -0.000000 b=0.3
('dec', 4, 1, 1) min eig -0.008077 b=0.5
('dec', 4, 1, 2) min eig -0.010156 b=0.7
('dec', 4, 2, 0) min eig -0.014679 b=0.5
('dec', 4, 2, 1) min eig -0.005430 b=0.9
('dec', 4, 2, 2) min eig 0.000000 b=0.3
('dec', 4, 3, 0) min eig -0.014679 b=0.5
('dec', 4, 3, 1) min eig -0.005430 b=0.9
('dec', 4, 3, 2) min eig -0.005429 b=0.9
K sv [6.43506592e-01 1.19595237e-01 5.23904789e-17 1.38940234e-17]
173
('choi', 3) min eig -0.011745 b=0.5
('dec', 2, 1, 1) min eig -0.005172 b=0.9
('dec', 2, 1, 2) min eig -0.005172 b=0.9
('dec', 2, 2, 0) min eig -0.000512 b=0.1
('dec', 2, 2, 1) min eig 0.000000 b=0.1
('dec', 2, 2, 2) min eig -0.006852 b=0.3
('dec', 2, 3, 0) min eig -0.011581 b=0.7
('dec', 2, 3, 1) min eig 0.000308 b=0.5
('dec', 2, 3, 2) min eig -0.011581 b=0.7
('dec', 3, 1, 0) min eig -0.000000 b=0.5
('dec', 3, 1, 1) min eig -0.010157 b=0.7
('dec', 3, 1, 2) min eig -0.008077 b=0.5
('dec', 3, 2, 0) min eig -0.014679 b=0.5
('dec', 3, 2, 1) min eig -0.014679 b=0.5
('dec', 3, 2, 2) min eig -0.014678 b=0.5
('dec', 3, 3, 0) min eig -0.014679 b=0.5
('dec', 3, 3, 1) min eig -0.002302 b=0.1
('dec', 3, 3, 2) min eig -0.014679 b=0.5
('dec', 4, 1, 0) min eig 0.000000 b=0.5
('dec', 4, 1, 1) min eig -0.001255 b=0.3
('dec', 4, 1, 2) min eig -0.005172 b=0.9
('dec', 4, 2, 0) min eig -0.014679 b=0.5
('dec', 4, 2, 1) min eig -0.014679 b=0.5
('dec', 4, 2, 2) min eig -0.014679 b=0.5
('dec', 4, 3, 0) min eig -0.014679 b=0.5
('dec', 4, 3, 1) min eig -0.014678 b=0.5
('dec', 4, 3, 2) min eig -0.012559 b=0.7
K sv [0.643245   0.11972663 0.        ]
169
('choi', 3) min eig -0.013117 b=0.5
('dec', 2, 1, 0) min eig 1.000000 b=0.1
('dec', 2, 1, 1) min eig 0.000662 b=0.1
('dec', 2, 1, 2) min eig -0.010157 b=0.7
('dec', 2, 2, 0) min eig -0.011896 b=0.5
('dec', 2, 2, 1) min eig -0.005327 b=0.9
('dec', 2, 2, 2) min eig 0.000002 b=0.9
('dec', 2, 3, 0) min eig -0.011581 b=0.7
('dec', 2, 3, 1) min eig -0.011896 b=0.5
('dec', 2, 3, 2) min eig -0.005198 b=0.9
('dec', 3, 1, 0) min eig -0.000000 b=0.3
('dec', 3, 1, 1) min eig -0.008077 b=0.5
('dec', 3, 1, 2) min eig -0.010157 b=0.7
('dec', 3, 2, 0) min eig -0.014679 b=0.5
('dec', 3, 2, 2) min eig -0.014679 b=0.5
('dec', 3, 3, 0) min eig -0.014679 b=0.5
('dec', 3, 3, 1) min eig -0.004858 b=0.1
('dec', 3, 3, 2) min eig -0.012559 b=0.7
('dec', 4, 1, 0) min eig -0.000000 b=0.3
('dec', 4, 1, 1) min eig 0.000000 b=0.1
('dec', 4, 1, 2) min eig -0.010156 b=0.7
('dec', 4, 2, 0) min eig -0.014679 b=0.5
('dec', 4, 2, 1) min eig -0.005423 b=0.9
('dec', 4, 2, 2) min eig -0.014679 b=0.5
('dec', 4, 3, 0) min eig -0.014679 b=0.5
('dec', 4, 3, 1) min eig -0.014679 b=0.5
('dec', 4, 3, 2) min eig -0.011940 b=0.3
K sv [6.43544190e-01 1.19646334e-01 3.73963721e-17]
174
('choi', 3) min eig -0.011593 b=0.5
('dec', 2, 1, 0) min eig 1.000000 b=0.1
('dec', 2, 1, 1) min eig 0.000029 b=0.9
('dec', 2, 1, 2) min eig -0.010157 b=0.7
('dec', 2, 2,
[... 1986 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T04:32:42

````
command:
cd /WORK/PC-7700002; cat > scratch/ak3.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from ak import *
np.set_printoptions(precision=3,suppress=True,linewidth=160)
rng=np.random.default_rng(0)
for s in (1,3):
    C=np.load(os.path.dirname(os.path.abspath(__file__))+'/runs/bad%d.npy'%s); n=C.shape[0]//3; b=.5
    m=[]
    for _ in range(400):
        V=haar(rng,2); U=np.eye(3,dtype=complex);U[:2,:2]=V;F=np.kron(U,np.eye(n));D=F@[email redacted]().T
        m.append((test(C,n,b,V),np.abs(np.linalg.svd(D[:n,n:2*n])[1]).sum()))
    m=np.array(m); print(s,n,'V=1 %.4f'%test(C,n,b),'worst %.4f best %.4f'%(m[:,0].min(),m[:,0].max()),'corr with trace norm',np.corrcoef(m.T)[0,1]); i=m[:,0].argmax(); print(m[i],m[m[:,1].argmax()],m[:,1].min())
    S=np.kron(np.diag([1,1,b]),np.eye(n)); w=np.linalg.eigvalsh(S@C@S); print('W eig',w[:4],'Tr(W+b)_-',-np.minimum(w+b,0).sum())
    w,Q=np.linalg.eigh(gam(C,n)); print('gam eig',w); 
    print('C11',np.linalg.eigvalsh(C[:n,:n]),'C22',np.linalg.eigvalsh(C[n:2*n,n:2*n]),'C33',np.linalg.eigvalsh(C[2*n:,2*n:]))
E
python3 -I scratch/ak3.py

description:
Look at the failing maps and the choice of row basis
````

### TOOL RESULT  2026-12-24T04:32:42

````
1 4 V=1 -0.0147 worst -0.0147 best 0.0142 corr with trace norm 0.3064166387130603
[0.014 0.783] [0.001 0.85 ] 0.7631182181917294
W eig [-0.762 -0.018 -0.012 -0.   ] Tr(W+b)_- 0.2615449599576165
gam eig [-0.    -0.    -0.    -0.    -0.     0.     0.     0.     0.     0.     1.045  1.955]
C11 [-0.     0.     0.084  0.916] C22 [0.    0.    0.084 0.916] C33 [-0.     0.     0.431  0.569]
3 3 V=1 -0.0147 worst -0.0147 best 0.0142 corr with trace norm 0.3315388023541088
[0.014 0.782] [0.001 0.849] 0.7633034720254223
W eig [-0.762 -0.018 -0.012  0.014] Tr(W+b)_- 0.26156231124942386
gam eig [-0.    -0.    -0.     0.     0.     0.     0.     1.045  1.955]
C11 [0.    0.084 0.916] C22 [0.    0.084 0.916] C33 [-0.     0.431  0.569]
````

### TOOL CALL Bash  2026-12-24T04:33:51

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- HK is false for fixed V (-0.0147, n=3, two co-CP pieces, ||K||_1<1).
- 04:45 KEY REPLACEMENT (linear in C): Chat = 1_2 x (C11+C22) - C^{12} (= sigma_y C^{T_A} sigma_y on rows 1,2; equals 2*A of Lemma 7 on co-CP pieces). Then need
  (I)  W + b tau x1 + (1-b)/2 Chat >= 0 for ALL BP C. Dual (rank-one v=(y1,y2,y3) in C^3 x C^3 suffices):
       X(v)=Svv*S + b rho_A(v) x 1 + (1-b)/2 (1_2 x (y1y1*+y2y2*) - v12 v12*) SEPARABLE.
  (II) Tr P Chat <= Tr C^{12} (=2) for rank-2 P, i.e. 1 - (1 x P_B - P) separable on C^2 x C^n for 0<=P<=1, Tr P<=2.
  (I)+(II) => main target for all positive maps. PPT version of (I) is proved (Lemma 7 + CP pieces).
E
cat > scratch/i1.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from sep import fit,rplane
from ak import choi,gam
def Xv(v,b,n):
    Y=v.reshape(3,n); s=np.array([1,1,b]); Sv=(s[:,None]*Y).ravel(); v12=v.copy(); v12[2*n:]=0
    B=Y[:2].T@Y[:2].conj(); A=[email redacted]().T
    return np.outer(Sv,Sv.conj())+b*np.kron(A,np.eye(n))+(1-b)/2*(np.kron(np.diag([1,1,0]),B)-np.outer(v12,v12.conj()))
def pt(R,m,n): return R.reshape(m,n,m,n).transpose(0,3,2,1).reshape(m*n,m*n)
def fit2(R,m,n,K,rng):
    if m==3: return fit(R,n,K,rng)
    Z=np.zeros((3*n,3*n),complex); Z[:m*n,:m*n]=R; return fit(Z,n,K,rng)
if __name__=="__main__":
    seed=int(sys.argv[1]); N=int(sys.argv[2]); rng=np.random.default_rng(seed); w=[0,9,9]; z=[0,9]; wc=9; cc=9
    for t in range(N):
        b=rng.uniform(.05,.95); sc=np.exp(rng.normal(size=3)*rng.choice([0,1])); v=(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))*sc[:,None]
        v=v.ravel(); v/=np.linalg.norm(v); R=Xv(v,b,3)
        w[1]=min(w[1],np.linalg.eigvalsh(R)[0]); w[2]=min(w[2],np.linalg.eigvalsh(pt(R,3,3))[0])
        for _ in range(300):
            C=choi(rng); F=np.kron(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)),rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))); C=F@[email redacted]().T; C/=np.trace(C).real
            wc=min(wc,np.trace(C@R).real)
        d=1
        for _ in range(4):
            d=min(d,fit(R,3,40,rng))
            if d<1e-6: break
        w[0]=max(w[0],d)
        if d>1e-6: print('I?',b,'d %.2e'%d,'ppt %.2e'%np.linalg.eigvalsh(pt(R,3,3))[0])
        n=int(rng.integers(2,5)); r=2; V=np.linalg.qr(rng.normal(size=(2*n,r))+1j*rng.normal(size=(2*n,r)))[0]; P=[email redacted]().T
        PB=np.einsum('iaib->ab',P.reshape(2,n,2,n)); D=np.eye(2*n)-np.kron(np.eye(2),PB)+P
        d=1
        for _ in range(4):
            d=min(d,fit2(D,2,n,12*n,rng))
            if d<1e-6: break
        z[0]=max(z[0],d); z[1]=min(z[1],np.linalg.eigvalsh(D)[0],np.linalg.eigvalsh(pt(D,2,n))[0])
        if d>1e-6: print('II?',n,'d %.2e'%d,'min',np.linalg.eigvalsh(D)[0],np.linalg.eigvalsh(pt(D,2,n))[0])
    print('I: max dist %.1e min eig %.1e min pt eig %.1e, choi pairing min %.2e'%(*w,wc),' II: max dist %.1e, min eig(both) %.1e'%tuple(z))
E
for s in 1 2 3 4 5; do timeout 100 python3 -I scratch/i1.py $s 60 > scratch/runs/i1_$s.log & done; wait; tail -qn 6 scratch/runs/i1_*.log

description:
Test the two linear statements for separability

timeout:
200000
````

### TOOL RESULT  2026-12-24T04:35:31

````
[1]   Exit 124                timeout 100 python3 -I scratch/i1.py $s 60 > scratch/runs/i1_$s.log
[2]   Exit 124                timeout 100 python3 -I scratch/i1.py $s 60 > scratch/runs/i1_$s.log
[5]+  Exit 124                timeout 100 python3 -I scratch/i1.py $s 60 > scratch/runs/i1_$s.log
[3]-  Exit 124                timeout 100 python3 -I scratch/i1.py $s 60 > scratch/runs/i1_$s.log
[4]+  Exit 124                timeout 100 python3 -I scratch/i1.py $s 60 > scratch/runs/i1_$s.log
````

## ASSISTANT  2026-12-24T04:35:33

The run timed out because its output was buffered, so I learned nothing from it. I'm rerunning with separate short jobs, flushed output and a time limit inside the program.

### TOOL CALL Bash  2026-12-24T04:35:42

````
command:
cd /WORK/PC-7700002; cat > scratch/i2.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from sep import fit
from ak import choi,gam
from i1 import Xv,pt,fit2
mode=sys.argv[1]; rng=np.random.default_rng(int(sys.argv[2])); T=float(sys.argv[3]); t0=time.time(); k=0
if mode=='eig':
    w=[9,9]; wc=9
    while time.time()-t0<T:
        k+=1; b=rng.uniform(.02,.98); sc=np.exp(rng.normal(size=3)*rng.choice([0,1,2])); v=((rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))*sc[:,None]).ravel(); v/=np.linalg.norm(v); R=Xv(v,b,3)
        w[0]=min(w[0],np.linalg.eigvalsh(R)[0]); w[1]=min(w[1],np.linalg.eigvalsh(pt(R,3,3))[0])
        for _ in range(20):
            C=choi(rng); F=np.kron(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)),rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))); C=F@[email redacted]().T; wc=min(wc,np.trace(C@R).real/np.trace(C).real)
    print('eig N',k,'min eig %.2e min PT eig %.2e choi pairing %.2e'%(*w,wc)); sys.exit()
ds=[]
while time.time()-t0<T:
    k+=1
    if mode=='I':
        b=rng.choice([.2,.5,.8]); v=rng.normal(size=9)+1j*rng.normal(size=9); v/=np.linalg.norm(v); R=Xv(v,b,3); d=fit(R,3,27,rng,3000); m=np.linalg.eigvalsh(pt(R,3,3))[:2]; q=np.linalg.eigvalsh(R)[0]
    else:
        n=int(rng.integers(2,5)); V=np.linalg.qr(rng.normal(size=(2*n,2))+1j*rng.normal(size=(2*n,2)))[0]; P=[email redacted]().T; b=n
        PB=np.einsum('iaib->ab',P.reshape(2,n,2,n)); D=np.eye(2*n)-np.kron(np.eye(2),PB)+P; d=fit2(D,2,n,10*n,rng); m=np.linalg.eigvalsh(pt(D,2,n))[:2]; q=np.linalg.eigvalsh(D)[0]
    ds.append(d)
    if k<=12: print(mode,b,'dist %.1e'%d,'PT eigs',m.round(5),'min eig %.4f'%q,flush=True)
print(mode,'N',k,'max dist %.1e'%max(ds))
E
python3 -I scratch/i2.py eig 1 25 & python3 -I scratch/i2.py I 1 40 > scratch/runs/i2a.log & python3 -I scratch/i2.py I 2 40 > scratch/runs/i2b.log & python3 -I scratch/i2.py II 1 40 >scratch/runs/i2c.log & wait; cat scratch/runs/i2[abc].log

description:
Rerun the two tests in short parallel jobs

timeout:
90000
````

### TOOL RESULT  2026-12-24T04:36:22

````
eig N 31774 min eig -1.30e-05 min PT eig -1.38e-02 choi pairing 1.76e-03
[1]   Done                    python3 -I scratch/i2.py eig 1 25
[2]   Done                    python3 -I scratch/i2.py I 1 40 > scratch/runs/i2a.log
[3]-  Done                    python3 -I scratch/i2.py I 2 40 > scratch/runs/i2b.log
[4]+  Done                    python3 -I scratch/i2.py II 1 40 > scratch/runs/i2c.log
I 0.5 dist 8.1e-03 PT eigs [-0.00815  0.01054] min eig 0.0136
I 0.5 dist 5.7e-03 PT eigs [-0.00571  0.00727] min eig 0.0404
I 0.8 dist 3.3e-03 PT eigs [-0.00327  0.00371] min eig 0.0166
I 0.8 dist 4.9e-03 PT eigs [-0.00486  0.00603] min eig 0.0368
I 0.2 dist 6.9e-03 PT eigs [-0.00685  0.01083] min eig 0.0073
I 0.8 dist 2.5e-03 PT eigs [-0.00249  0.00262] min eig 0.0029
I 0.5 dist 6.8e-03 PT eigs [-0.00683  0.00371] min eig 0.0015
I 0.2 dist 7.4e-03 PT eigs [-0.00739  0.00976] min eig 0.0029
I 0.5 dist 3.8e-03 PT eigs [-0.00375  0.00418] min eig 0.0378
I 0.2 dist 4.9e-03 PT eigs [-0.0049   0.00779] min eig 0.0161
I 0.2 dist 3.2e-03 PT eigs [-0.00316  0.00062] min eig 0.0001
I 0.2 dist 5.7e-03 PT eigs [-0.00575  0.00814] min eig 0.0070
I N 576 max dist 1.3e-02
I 0.8 dist 3.0e-03 PT eigs [-0.00297  0.00423] min eig 0.0379
I 0.2 dist 5.7e-03 PT eigs [-0.0057   0.00838] min eig 0.0033
I 0.5 dist 6.1e-03 PT eigs [-0.00612  0.00735] min eig 0.0224
I 0.2 dist 3.4e-03 PT eigs [-0.00341  0.003  ] min eig 0.0011
I 0.5 dist 2.7e-03 PT eigs [-0.0027   0.00333] min eig 0.0510
I 0.5 dist 2.6e-03 PT eigs [-0.00256  0.00293] min eig 0.0808
I 0.2 dist 5.3e-03 PT eigs [-0.00533  0.00717] min eig 0.0045
I 0.5 dist 5.8e-03 PT eigs [-0.00575  0.00678] min eig 0.0163
I 0.8 dist 7.8e-03 PT eigs [-0.00779  0.01132] min eig 0.0103
I 0.8 dist 2.2e-03 PT eigs [-0.00223  0.00249] min eig 0.0469
I 0.8 dist 6.8e-03 PT eigs [-0.00679  0.01007] min eig 0.0070
I 0.5 dist 1.2e-02 PT eigs [-0.01211  0.00913] min eig 0.0033
I N 570 max dist 1.3e-02
II 3 dist 8.7e-02 PT eigs [-0. -0.] min eig -0.0874
II 3 dist 7.9e-06 PT eigs [-0.  0.] min eig 0.0090
II 2 dist 1.3e-01 PT eigs [0. 0.] min eig -0.1274
II 3 dist 1.2e-01 PT eigs [-0. -0.] min eig -0.1156
II 2 dist 1.5e-01 PT eigs [-0.  0.] min eig -0.1458
II 4 dist 9.2e-02 PT eigs [0. 0.] min eig -0.0925
II 4 dist 7.0e-06 PT eigs [-0.  0.] min eig 0.1054
II 2 dist 1.3e-01 PT eigs [0. 0.] min eig -0.1348
II 4 dist 5.7e-03 PT eigs [-0.  0.] min eig -0.0057
II 4 dist 1.3e-05 PT eigs [-0.  0.] min eig 0.0076
II 3 dist 8.8e-02 PT eigs [-0. -0.] min eig -0.0882
II 4 dist 6.4e-06 PT eigs [-0.  0.] min eig 0.0307
II N 99 max dist 2.0e-01
````

### TOOL CALL Bash  2026-12-24T04:36:46

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- CORRECTION: Chat equals 2A of Lemma 7 only when |b1|=|b2| (Schmidt weights are swapped otherwise). (I) and (II) without multiplier are FALSE (PT eig -0.01 resp. min eig -0.1). Must use tau=1, i.e. multiplier M x 1, Tr M=0.
E
cat > scratch/hl.py <<'E'
# tau=1. h1=min eig(W+b+(1-b)Chat/2), h2 = 2 - top2(Chat), h3 = 1+b+w1+w2 (target), adversarial
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from ak import *
from scipy.optimize import minimize
def hat(C,n):
    Z=np.zeros_like(C); D=C[:n,:n]+C[n:2*n,n:2*n]; Z[:2*n,:2*n]=np.kron(np.eye(2),D)-C[:2*n,:2*n]; return Z
def h(C,n,b):
    S=np.kron(np.diag([1,1,b]),np.eye(n)); W=S@C@S; Z=hat(C,n); e=np.linalg.eigvalsh(Z)
    return np.linalg.eigvalsh(W+b*np.eye(3*n)+(1-b)/2*Z)[0], 2-e[-2:].sum(), 1+b+np.linalg.eigvalsh(W)[:2].sum()
def build(kind,n,z,pr):
    if kind=='choi':
        A=(z[:9]+1j*z[9:18]).reshape(3,3); B=(z[18:27]+1j*z[27:36]).reshape(3,3); F=np.kron(A,B); return F@[email redacted]().T
    r1,r2=pr; m=3*n; C=np.zeros((m,m),complex)
    if r1: G=(z[:m*r1]+1j*z[m*r1:2*m*r1]).reshape(m,r1); C=C+gam([email redacted]().T,n); z=z[2*m*r1:]
    if r2: G=(z[:m*r2]+1j*z[m*r2:2*m*r2]).reshape(m,r2); C=[email redacted]().T
    return C
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); out={}
    while time.time()-t0<T:
        b=rng.choice([.1,.3,.5,.7,.9]); i=int(rng.integers(0,3))
        if rng.random()<.4: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
        else:
            kind='dec'; n=int(rng.integers(2,5)); pr=(int(rng.integers(0,4)),int(rng.integers(0,4))); d=6*n*sum(pr)
            if d==0: continue
        def f(z):
            C=build(kind,n,z,pr); t=np.linalg.eigvalsh(ptrB(C,n))
            return 1. if t[0]<1e-3*t[2] else h(norm(C,n),n,b)[i]
        r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=50)); k=(i+1,kind,'%d%d'%(pr[0]>0,pr[1]>0) if kind=='dec' else '')
        c=out.setdefault(k,[0,9]); c[0]+=1; c[1]=min(c[1],f(r.x))
    for k in sorted(out): print(k,out[k][0],'%.5f'%out[k][1])
E
for s in 1 2 3 4 5; do python3 -I scratch/hl.py $s 50 > scratch/runs/hl_$s.log & done; wait; sort scratch/runs/hl_*.log

description:
Test the linear correction under the trace-preserving constraint

timeout:
100000
````

### TOOL RESULT  2026-12-24T04:37:36

````
[1]   Done                    python3 -I scratch/hl.py $s 50 > scratch/runs/hl_$s.log
[5]+  Done                    python3 -I scratch/hl.py $s 50 > scratch/runs/hl_$s.log
[2]   Done                    python3 -I scratch/hl.py $s 50 > scratch/runs/hl_$s.log
[3]-  Done                    python3 -I scratch/hl.py $s 50 > scratch/runs/hl_$s.log
[4]+  Done                    python3 -I scratch/hl.py $s 50 > scratch/runs/hl_$s.log
(1, 'choi', '') 26 0.00360
(1, 'choi', '') 28 0.00436
(1, 'choi', '') 29 0.00125
(1, 'choi', '') 30 0.00590
(1, 'choi', '') 30 0.00814
(1, 'dec', '01') 12 0.09712
(1, 'dec', '01') 13 0.09713
(1, 'dec', '01') 6 0.09715
(1, 'dec', '01') 6 0.09843
(1, 'dec', '01') 8 0.09713
(1, 'dec', '10') 10 -0.00000
(1, 'dec', '10') 12 -0.00000
(1, 'dec', '10') 7 -0.00000
(1, 'dec', '10') 8 -0.00000
(1, 'dec', '10') 8 -0.00000
(1, 'dec', '11') 19 0.00000
(1, 'dec', '11') 23 0.00000
(1, 'dec', '11') 30 0.00000
(1, 'dec', '11') 32 0.00000
(1, 'dec', '11') 34 0.00000
(2, 'choi', '') 26 -0.15454
(2, 'choi', '') 34 -0.15459
(2, 'choi', '') 35 -0.15468
(2, 'choi', '') 37 -0.15470
(2, 'choi', '') 38 -0.15470
(2, 'dec', '01') 10 -0.00000
(2, 'dec', '01') 4 -0.00000
(2, 'dec', '01') 4 0.00000
(2, 'dec', '01') 8 -0.00000
(2, 'dec', '01') 9 -0.00000
(2, 'dec', '10') 10 -0.00000
(2, 'dec', '10') 13 -0.00000
(2, 'dec', '10') 14 -0.00000
(2, 'dec', '10') 6 0.00000
(2, 'dec', '10') 7 -0.00000
(2, 'dec', '11') 16 -0.15470
(2, 'dec', '11') 26 -0.15470
(2, 'dec', '11') 27 -0.15470
(2, 'dec', '11') 28 -0.15470
(2, 'dec', '11') 28 -0.15470
(3, 'choi', '') 21 0.16387
(3, 'choi', '') 31 0.20483
(3, 'choi', '') 32 0.11159
(3, 'choi', '') 35 0.22156
(3, 'choi', '') 38 0.14221
(3, 'dec', '01') 14 1.00000
(3, 'dec', '01') 3 1.30000
(3, 'dec', '01') 6 1.00000
(3, 'dec', '01') 6 1.10000
(3, 'dec', '01') 8 1.10000
(3, 'dec', '10') 11 -0.00000
(3, 'dec', '10') 13 -0.00000
(3, 'dec', '10') 5 0.00000
(3, 'dec', '10') 5 0.00000
(3, 'dec', '10') 7 -0.00000
(3, 'dec', '11') 21 0.00000
(3, 'dec', '11') 23 0.00000
(3, 'dec', '11') 27 0.00000
(3, 'dec', '11') 30 0.00000
(3, 'dec', '11') 32 0.00000
````

### TOOL CALL Bash  2026-12-24T04:38:11

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 04:55 (hl.py, tau=1, adversarial dec + filtered Choi): (H1) W+b+(1-b)Chat/2 >= 0 HOLDS (min 0.000, tight). (II) top2(Chat)<=2 FAILS: sup 2.1547=1+2/sqrt3 (needs both CP and coCP part). Target follows if A=Chat/2 can be corrected so that Tr PA<=1 for rank 2.
E
cat > scratch/v1.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from ak import *
from scipy.optimize import minimize
np.set_printoptions(precision=3,suppress=True,linewidth=170)
# two-row problem alone: C12 on C^2 x C^n, tau=1_2, maximise top2(hat)
def pB(C,n): return np.einsum('iaja->ij',C.reshape(2,n,2,n))
def gm(C,n): return C.reshape(2,n,2,n).transpose(0,3,2,1).reshape(2*n,2*n)
def bld(z,n,r1,r2):
    m=2*n; G=(z[:m*r1]+1j*z[m*r1:2*m*r1]).reshape(m,r1); C=gm([email redacted]().T,n); z=z[2*m*r1:]
    G=(z[:m*r2]+1j*z[m*r2:2*m*r2]).reshape(m,r2); C=[email redacted]().T
    w,U=np.linalg.eigh(pB(C,n)); F=np.kron([email redacted](w**-.5)@U.conj().T,np.eye(n)); return F@[email redacted]().T
rng=np.random.default_rng(1)
for n,k in ((2,2),(3,2),(3,3),(4,2),(4,3)):
    best=(9,)
    for _ in range(12):
        f=lambda z:-np.linalg.eigvalsh(np.kron(np.eye(2),(C:=bld(z,n,2,2))[:n,:n]+C[n:,n:])-C)[-k:].sum()
        r=minimize(f,rng.normal(size=16*n),method='L-BFGS-B',options=dict(maxiter=80))
        if r.fun<best[0]: best=(r.fun,r.x)
    C=bld(best[1],n,2,2); H=np.kron(np.eye(2),C[:n,:n]+C[n:,n:])-C
    print('n',n,'k',k,'max top-k(hat)',-best[0]); print(' eig hat',np.linalg.eigvalsh(H),'\n eig C',np.linalg.eigvalsh(C),'\n eig C^G',np.linalg.eigvalsh(gm(C,n)),'\n Tr_A',np.linalg.eigvalsh(C[:n,:n]+C[n:,n:]))
    w=np.linalg.eigvalsh(C); print(' sv K',np.linalg.svd(C[:n,n:])[1],'C11',np.linalg.eigvalsh(C[:n,:n]))
E
timeout 80 python3 -I scratch/v1.py

description:
Study the two-row violation of the companion bound

timeout:
90000
````

### TOOL RESULT  2026-12-24T04:38:15

````
n 2 k 2 max top-k(hat) 2.154700538040709
 eig hat [-0.366  0.211  0.789  1.366] 
 eig C [-0.366  0.211  0.789  1.366] 
 eig C^G [-0.366  0.211  0.789  1.366] 
 Tr_A [0.423 1.577]
 sv K [0.556 0.26 ] C11 [0.022 0.978]
n 3 k 2 max top-k(hat) 2.1547005346412003
 eig hat [-0.366  0.     0.     0.211  0.789  1.366] 
 eig C [-0.366  0.     0.     0.211  0.789  1.366] 
 eig C^G [-0.366  0.     0.     0.211  0.789  1.366] 
 Tr_A [0.    0.423 1.577]
 sv K [0.658 0.158 0.   ] C11 [0.    0.067 0.933]
n 3 k 3 max top-k(hat) 2.9999999986736103
 eig hat [-1.  0.  0.  1.  1.  1.] 
 eig C [-0.  0.  0.  0.  0.  2.] 
 eig C^G [-1.  0.  0.  1.  1.  1.] 
 Tr_A [0. 1. 1.]
 sv K [1. 0. 0.] C11 [0. 0. 1.]
n 4 k 2 max top-k(hat) 2.154700538032733
 eig hat [-0.366 -0.     0.     0.     0.     0.211  0.789  1.366] 
 eig C [-0.366 -0.     0.     0.     0.     0.211  0.789  1.366] 
 eig C^G [-0.366 -0.     0.     0.     0.     0.211  0.789  1.366] 
 Tr_A [0.    0.    0.423 1.577]
 sv K [0.788 0.028 0.    0.   ] C11 [0.    0.    0.175 0.825]
n 4 k 3 max top-k(hat) 2.9999999983492978
 eig hat [-1. -0.  0.  0.  0.  1.  1.  1.] 
 eig C [-0. -0.  0.  0.  0.  0.  0.  2.] 
 eig C^G [-1. -0.  0.  0.  0.  1.  1.  1.] 
 Tr_A [0. 0. 1. 1.]
 sv K [1. 0. 0. 0.] C11 [0. 0. 0. 1.]
````

### TOOL CALL Bash  2026-12-24T04:38:52

````
command:
cd /WORK/PC-7700002; cat > scratch/co.py <<'E'
# two-row data (C12 tau=1, P12=V12 V12*), T free in [0,a]: maximise min(J1,J2)-(1+2sqrt(sig T)) for sig<T
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from v1 import bld
from scipy.optimize import minimize
def vals(C,V,n):
    H=np.kron(np.eye(2),C[:n,:n]+C[n:,n:])-C; P=[email redacted]().T
    X=-np.trace(P@C).real; ph=np.trace(P@H).real/2; a=2-np.trace(P).real; return X,ph,a
Ts=np.linspace(0.02,1,50)
def viol(X,ph,a,full=False):
    s=1-X; sh=max(ph-X,0); T=Ts*a
    J1=np.where(T>=sh,1+s+T-(np.sqrt(T)-np.sqrt(sh))**2,1+s+T); J2=2*np.sqrt(np.maximum((a+T)*(1+s-a),0))
    g=np.minimum(J1,J2)-1-2*np.sqrt(np.maximum(s*T,0)); g=np.where(s<T,g,-1-s); i=g.argmax(); return (g[i],s,ph,a,T[i],J1[i],J2[i]) if full else g[i]
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); best={}
    while time.time()-t0<T0:
        n=int(rng.integers(2,5)); d=16*n
        def dec(z):
            C=bld(z[:d],n,2,2); G=(z[d:d+4*n]+1j*z[d+4*n:d+8*n]).reshape(2*n,2); w=np.linalg.svd(G,compute_uv=True,full_matrices=False)
            s=np.cos(z[-2:]); return C,w[0]*s
        def f(z): C,V=dec(z); return -viol(*vals(C,V,n))
        z=rng.normal(size=d+8*n+2)
        for _ in range(2):
            r=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=60)); z=r.x+1e-3*rng.normal(size=len(z))
        c=best.setdefault(n,[0,9,None]); c[0]+=1
        if r.fun<c[1]: C,V=dec(r.x); c[1]=r.fun; c[2]=viol(*vals(C,V,n),full=True)
    for n in best: print(n,best[n][0],'max viol %.5f'%-best[n][1],np.round(best[n][2],4))
E
sed -i 's/^rng=np.random.default_rng(1)$/if __name__!="__main__": raise SystemExit/' scratch/v1.py
python3 - <<'E'
p='/WORK/PC-7700002/scratch/v1.py'
s=open(p).read(); i=s.index('if __name__!='); open(p,'w').write(s[:i])
E
for s in 1 2 3 4 5; do python3 -I scratch/co.py $s 50 > scratch/runs/co_$s.log & done; wait; cat scratch/runs/co_*.log

description:
Test whether the two inequalities together suffice

timeout:
90000
````

### TOOL RESULT  2026-12-24T04:39:43

````
[1]   Done                    python3 -I scratch/co.py $s 50 > scratch/runs/co_$s.log
[2]   Done                    python3 -I scratch/co.py $s 50 > scratch/runs/co_$s.log
[3]   Done                    python3 -I scratch/co.py $s 50 > scratch/runs/co_$s.log
[4]-  Done                    python3 -I scratch/co.py $s 50 > scratch/runs/co_$s.log
[5]+  Done                    python3 -I scratch/co.py $s 50 > scratch/runs/co_$s.log
3 20 max viol -0.04972 [-0.05   0.557  0.717  0.558  0.558  2.065  2.111]
2 11 max viol -0.07437 [-0.074  0.81   0.676  0.81   0.81   2.579  2.545]
4 12 max viol -0.09695 [-0.097  0.7    0.576  0.7    0.7    2.304  2.367]
4 9 max viol -0.05328 [-0.053  0.5    0.727  0.5    0.5    1.947  2.   ]
2 12 max viol -0.26098 [-0.261  1.141  0.333  1.141  1.141  3.139  3.022]
3 20 max viol -0.04199 [-0.039  0.585  0.737  0.598  0.586  2.132  2.162]
4 13 max viol -0.00926 [-0.009  0.195  0.924  0.424  0.195  1.381  1.382]
2 20 max viol -0.04578 [-0.046  0.736  0.756  0.737  0.737  2.449  2.427]
3 14 max viol -0.01522 [-0.015  0.192  0.907  0.481  0.192  1.37   1.384]
4 15 max viol -0.06653 [-0.067  0.443  0.723  0.515  0.443  1.819  1.886]
3 11 max viol -0.02079 [-0.021  0.294  0.865  0.377  0.294  1.567  1.568]
2 15 max viol -0.15585 [-0.156  0.973  0.528  0.973  0.973  2.868  2.789]
4 14 max viol -0.04867 [-0.049  0.101  0.916  0.314  0.126  1.177  1.177]
2 14 max viol -0.07429 [-0.074  0.809  0.665  0.809  0.809  2.574  2.544]
3 12 max viol -0.06406 [-0.064  0.163  0.861  0.295  0.165  1.264  1.264]
````

### TOOL CALL Bash  2026-12-24T04:41:23

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:10 Combination test co.py: (H1)+(rescaled C+tau>=0) seem to imply target: J1=1+s+T-(sqrt T - sqrt sh)^2, sh=p-X, p=Tr P Chat/2; J2=2sqrt((a+T)(1+s-a)); min(J1,J2)<=1+2sqrt(sT) for s<T: no violation found (weak optimiser, recheck near tight).
- PROOF IDEA for (H1) in "star" form: C33[y3] <= (sqrt q + sqrt s0')^2, q=C[v]+|v|^2, s0'=(C12[v12]+rho[v12])/2, rho=C11+C22.
  E=span(y1,y2), y3=z+z'. q >= Q_E[v_E]+2C33[z'] (relative phase average), C33[z]<=Q_E[e3 z]/2, triangle inequality in Q_E.
  Works if <v12|tau_E x 1|v12> <= <v12|1 x rho|v12>; with y1=p f1,y2=q f2 the difference is (p^2-q^2)(C22(f1)-C11(f2)). So p=q is proved; p!=q needs multiplier M=diag(m,-m,0).
E
cat > scratch/m1.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from i1 import Xv,pt
from scipy.optimize import minimize
np.set_printoptions(precision=4,suppress=True,linewidth=170)
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2])
def H3(z): return np.array([[z[0],z[2]+1j*z[3],z[4]+1j*z[5]],[z[2]-1j*z[3],z[1],z[6]+1j*z[7]],[z[4]-1j*z[5],z[6]-1j*z[7],-z[0]-z[1]]])
def lam(R): return min(np.linalg.eigvalsh(R)[0],np.linalg.eigvalsh(pt(R,3,n))[0])
for t in range(10):
    b=rng.choice([.2,.5,.8]); p,q=np.sort(rng.uniform(.1,1,2))[::-1]; Y=np.zeros((3,n),complex); Y[0,0]=p; Y[1,1]=q; Y[2]=(rng.normal(size=n)+1j*rng.normal(size=n))*rng.uniform(.1,1)
    R=Xv(Y.ravel(),b,n); I=np.eye(n)
    best=-9
    for _ in range(4):
        r=minimize(lambda z:-lam(R+np.kron(H3(z),I)),rng.normal(size=8)*.1,method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,xatol=1e-9,fatol=1e-11))
        if -r.fun>best: best=-r.fun; M=H3(r.x)
    ms=np.linspace(-1,1,4001)*(p*p-q*q)*b*(1-b); ok=[m for m in ms if lam(R+np.kron(np.diag([m,-m,0]),I))>=-1e-10]
    s=(p*p-q*q)*b*(1-b)
    print('b%.1f p%.2f q%.2f'%(b,p,q),'z',np.abs(Y[2]).round(2),'M=0: %.4f best %.5f'%(lam(R),best),'diag m/((p2-q2)b(1-b)) in',[round(ok[0]/s,3),round(ok[-1]/s,3)] if ok else None)
    if t<3: print(M)
E
python3 -I scratch/m1.py 1 2 & python3 -I scratch/m1.py 2 3 > scratch/runs/m13.log & wait; echo; cat scratch/runs/m13.log

description:
Measure feasible multipliers for n=2 and n=3

timeout:
100000
````

### TOOL RESULT  2026-12-24T04:41:31

````
b0.5 p0.96 q0.23 z [0.65 0.49] M=0: -0.0194 best 0.09787 diag m/((p2-q2)b(1-b)) in None
[[-0.0926+0.j      0.0272-0.0103j  0.2586+0.0785j]
 [ 0.0272+0.0103j  0.0873+0.j      0.0138+0.0072j]
 [ 0.2586-0.0785j  0.0138-0.0072j  0.0053+0.j    ]]
b0.5 p0.87 q0.63 z [0.09 0.74] M=0: -0.0009 best 0.01020 diag m/((p2-q2)b(1-b)) in [np.float64(0.043), np.float64(0.752)]
[[ 0.0402+0.j     -0.01  -0.0204j  0.0111+0.011j ]
 [-0.01  +0.0204j -0.0175+0.j      0.002 +0.0001j]
 [ 0.0111-0.011j   0.002 -0.0001j -0.0227+0.j    ]]
b0.2 p0.79 q0.32 z [0.46 0.34] M=0: -0.0043 best 0.03413 diag m/((p2-q2)b(1-b)) in [np.float64(0.211), np.float64(0.823)]
[[-0.0007+0.j     -0.0028+0.0036j  0.0479+0.0228j]
 [-0.0028-0.0036j -0.0198+0.j     -0.0057-0.0062j]
 [ 0.0479-0.0228j -0.0057+0.0062j  0.0205+0.j    ]]
b0.5 p0.86 q0.63 z [0.33 0.7 ] M=0: -0.0064 best 0.01462 diag m/((p2-q2)b(1-b)) in [np.float64(0.374), np.float64(0.952)]
b0.8 p0.72 q0.66 z [0.09 0.26] M=0: -0.0006 best 0.00077 diag m/((p2-q2)b(1-b)) in [np.float64(0.465), np.float64(0.625)]
b0.8 p0.81 q0.64 z [1.7  1.65] M=0: -0.0092 best 0.82089 diag m/((p2-q2)b(1-b)) in [np.float64(0.536), np.float64(0.625)]
b0.5 p0.64 q0.18 z [0.17 1.24] M=0: -0.0022 best 0.06667 diag m/((p2-q2)b(1-b)) in None
b0.5 p0.67 q0.65 z [0.54 0.63] M=0: -0.0001 best 0.03402 diag m/((p2-q2)b(1-b)) in [np.float64(0.395), np.float64(1.0)]
b0.8 p0.43 q0.10 z [0.26 0.16] M=0: -0.0024 best 0.03274 diag m/((p2-q2)b(1-b)) in None
b0.8 p0.84 q0.83 z [0.44 0.55] M=0: -0.0001 best 0.01463 diag m/((p2-q2)b(1-b)) in [np.float64(0.485), np.float64(0.625)]
[1]-  Done                    python3 -I scratch/m1.py 1 2
[2]+  Done                    python3 -I scratch/m1.py 2 3 > scratch/runs/m13.log

b0.8 p0.83 q0.37 z [1.7  1.36 0.81] M=0: -0.0187 best 0.85967 diag m/((p2-q2)b(1-b)) in None
[[ 1.2821+0.j      0.3396+0.1111j  0.9886-0.0684j]
 [ 0.3396-0.1111j  1.0195+0.j     -0.1935+0.1066j]
 [ 0.9886+0.0684j -0.1935-0.1066j -2.3016+0.j    ]]
b0.2 p0.85 q0.55 z [1.05 1.54 0.84] M=0: -0.0138 best 0.13029 diag m/((p2-q2)b(1-b)) in None
[[ 0.2475+0.j      0.0398+0.0031j  0.0517+0.1221j]
 [ 0.0398-0.0031j  0.1593+0.j     -0.0245-0.0475j]
 [ 0.0517-0.1221j -0.0245+0.0475j -0.4068+0.j    ]]
b0.2 p0.37 q0.11 z [0.56 0.65 0.59] M=0: -0.0025 best 0.03642 diag m/((p2-q2)b(1-b)) in None
[[ 0.0752+0.j      0.0064+0.001j   0.0204-0.033j ]
 [ 0.0064-0.001j   0.0415+0.j     -0.0009-0.0018j]
 [ 0.0204+0.033j  -0.0009+0.0018j -0.1167+0.j    ]]
b0.2 p0.81 q0.59 z [0.15 0.41 0.4 ] M=0: -0.0046 best 0.00015 diag m/((p2-q2)b(1-b)) in None
b0.2 p0.48 q0.37 z [0.38 1.23 1.  ] M=0: -0.0024 best 0.09059 diag m/((p2-q2)b(1-b)) in None
b0.2 p0.76 q0.70 z [0.37 0.19 0.18] M=0: -0.0015 best 0.00311 diag m/((p2-q2)b(1-b)) in None
b0.5 p0.76 q0.34 z [0.64 0.71 0.42] M=0: -0.0195 best 0.03892 diag m/((p2-q2)b(1-b)) in None
b0.5 p0.83 q0.21 z [1.52 1.77 0.75] M=0: -0.0221 best 0.57846 diag m/((p2-q2)b(1-b)) in None
b0.8 p0.88 q0.47 z [0.17 0.25 0.44] M=0: -0.0039 best 0.02340 diag m/((p2-q2)b(1-b)) in None
b0.2 p0.67 q0.11 z [0.45 0.06 0.2 ] M=0: -0.0013 best 0.02752 diag m/((p2-q2)b(1-b)) in None
````

### TOOL CALL Bash  2026-12-24T04:42:25

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- H1 with p!=q: multiplier M not just diag(m,-m,0). Alternative avoiding H1: per vector v_c (free basis of the plane) use beta_c=(C12[v_c12]+<v_c12|tau_{E_c} x 1|v_c12>)/2, E_c=span(y1^c,y2^c), tau_E=Tr_E C <= 1 (PROVED step: C33[y3^c] <= (sqrt q_c+sqrt beta_c)^2). Then J1 with sh'=sum beta_c. Test whether min(J1',J2)<=1+2sqrt(sT) (scratch/co2.py).
E
cat > scratch/co2.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from v1 import pB,gm
from scipy.optimize import minimize
th=np.linspace(0,np.pi/2,9); ph=np.linspace(0,2*np.pi,12,endpoint=False)
BAS=np.array([[[np.cos(t),-np.sin(t)*np.exp(-1j*f)],[np.sin(t)*np.exp(1j*f),np.cos(t)]] for t in th for f in ph])
def nrm(C,n):
    w,U=np.linalg.eigh(pB(C,n)); F=np.kron([email redacted](w**-.5)@U.conj().T,np.eye(n)); return F@[email redacted]().T
def betas(C,V,n):   # sum over c of beta_c, minimised over plane bases
    W=np.einsum('ik,bkc->bic',V,BAS); W4=W.reshape(len(BAS),2,n,2)
    q=np.einsum('bic,ij,bjc->b',W.conj(),C,W).real
    Y=W4.transpose(0,3,2,1)                      # b,c,n,2
    U,s,_=np.linalg.svd(Y,full_matrices=False)   # E projector U U*
    C4=C.reshape(2,n,2,n); tE=np.einsum('bcak,iajd,bcdk->bcij',U.conj(),C4,U,optimize=True)
    G=np.einsum('bcai,bcaj->bcij',Y.conj(),Y)   # <y_i|y_j>
    d=np.einsum('bcij,bcij->b',tE,G).real
    return (q+d)/2, q
def hatp(C,V,n):
    H=np.kron(np.eye(2),C[:n,:n]+C[n:,n:])-C; return np.trace(V.conj().T@H@V).real/2
def viol(C,V,n,tf,mode,full=False):
    X=-np.trace(V.conj().T@C@V).real; s=1-X; a=2-np.sum(abs(V)**2); T=tf*a
    if s>=T: return (-1+(T-s),s,0,a,T) if full else -1+(T-s)
    L=[]
    if mode in 'AC': L.append(hatp(C,V,n)-X)
    if mode in 'BC': L.append(betas(C,V,n)[0].min())
    sh=max(min(L),0); J1=1+s+T-(np.sqrt(T)-np.sqrt(sh))**2 if T>sh else 1+s+T; J2=2*np.sqrt(max((a+T)*(1+s-a),0))
    g=min(J1,J2)-1-2*np.sqrt(max(s*T,0)); return (g,s,sh+X,a,T,J1,J2) if full else g
def start(n,rng):
    e=np.eye(n); eps=10**rng.uniform(-2,.3); r1,r2=int(rng.integers(1,4)),int(rng.integers(1,3))
    G=np.zeros((2*n,r1),complex); G[0,0]=1; G[n+1,0]=1
    c=lambda *s:rng.normal(size=s)+1j*rng.normal(size=s)
    G=G+eps*c(2*n,r1); K=eps*c(2*n,r2)
    V=np.zeros((2*n,2),complex); V[1,0]=.7071; V[n,0]=-.7071; V=V+min(eps,1)*c(2*n,2); V[:,1]+=rng.choice([0,.3])*c(2*n)
    return G,K,V,rng.uniform(.2,1)
def dec(z,n,r1,r2):
    i=0; M=[]
    for r in (r1,r2,2): k=2*n*r; M.append((z[i:i+k]+1j*z[i+k:i+2*k]).reshape(2*n,r)); i+=2*k
    G,K,V=M; C=nrm(gm([email redacted]().T,n)[email redacted]().T,n); u,s,vh=np.linalg.svd(V,full_matrices=False); return C,(u*np.minimum(s,1))@vh,np.sin(z[-1])**2
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); mode=sys.argv[3]; t0=time.time(); best=(-9,); cnt=0
    while time.time()-t0<T0:
        n=int(rng.choice([2,3])); G,K,V,tf=start(n,rng); r1,r2=G.shape[1],K.shape[1]
        z=np.concatenate([np.concatenate([M.real.ravel(),M.imag.ravel()]) for M in (G,K,V)]+[[np.arcsin(np.sqrt(tf))]])
        f=lambda z:viol(*(lambda d:(d[0],d[1],n,d[2]))(dec(z,n,r1,r2)),mode)
        v=f(z); st=.1; cnt+=1
        for it in range(500):   # hill climbing
            z2=z+st*rng.normal(size=len(z))*(rng.random(len(z))<.3); w=f(z2)
            if w>v: v,z=w,z2; st*=1.3
            else: st*=.95
            if st<1e-6: break
        if v>best[0]: d=dec(z,n,r1,r2); best=(v,n,np.round(viol(d[0],d[1],n,d[2],mode,True),4))
    print(mode,cnt,best)
E
for m in A B C; do for s in 1 2; do [ $m$s = C2 ] || python3 -I scratch/co2.py $s 55 $m > scratch/runs/co2_$m$s.log & done; done; wait; cat scratch/runs/co2_*.log

description:
Test which scalar combinations imply the target

timeout:
100000
````

### TOOL RESULT  2026-12-24T04:43:20

````
[1]   Done                    [ $m$s = C2 ] || python3 -I scratch/co2.py $s 55 $m > scratch/runs/co2_$m$s.log
[2]   Done                    [ $m$s = C2 ] || python3 -I scratch/co2.py $s 55 $m > scratch/runs/co2_$m$s.log
[6]+  Done                    [ $m$s = C2 ] || python3 -I scratch/co2.py $s 55 $m > scratch/runs/co2_$m$s.log
[3]   Done                    [ $m$s = C2 ] || python3 -I scratch/co2.py $s 55 $m > scratch/runs/co2_$m$s.log
[4]-  Done                    [ $m$s = C2 ] || python3 -I scratch/co2.py $s 55 $m > scratch/runs/co2_$m$s.log
[5]+  Done                    [ $m$s = C2 ] || python3 -I scratch/co2.py $s 55 $m > scratch/runs/co2_$m$s.log
A 1272 (np.float64(-0.0010636194448029324), 3, array([-0.001,  0.372,  0.961,  0.53 ,  0.372,  1.743,  1.743]))
A 1292 (np.float64(-0.00032236890821518704), 3, array([-0.   ,  0.165,  0.999,  0.34 ,  0.284,  1.433,  1.435]))
B 316 (np.float64(0.21887048403084958), 3, array([0.219, 0.013, 1.13 , 0.489, 0.436, 1.37 , 1.393]))
B 300 (np.float64(0.05154132494752345), 3, array([0.051, 0.109, 1.106, 0.429, 0.347, 1.44 , 1.453]))
C 296 (np.float64(-0.006834628544398147), 3, array([-0.007,  0.152,  0.943,  0.433,  0.152,  1.296,  1.296]))
````

### TOOL CALL Bash  2026-12-24T04:44:07

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:25 co2.py: (H1)+J2 imply target numerically (2,500 climbs from near-tight, max -0.0003). Without H1 (beta_c version) fails (+0.22).
- So TODO: (1) prove H1 for all BP C, tau=1. (2) Two-row lemma: p>1 => (a+T)(1+s-a)<=(1/2+sqrt(sT))^2; enough: s<a => p<=1 (p=Tr P12 Chat/2, s=1+Tr P12 C12, a=2-Tr P12).
E
cat > scratch/ph.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from co2 import start,dec,hatp
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); mode=sys.argv[3]; t0=time.time(); res={}
grid={'X':[.3,.4,.5,.6,.7,.8,.9,.97],'sa':[0,.05,.1,.2,.4],'a':[0,.05,.1,.15,.2]}[mode]
while time.time()-t0<T0:
    g=float(rng.choice(grid)); n=int(rng.choice([2,3])); G,K,V,tf=start(n,rng); r1,r2=G.shape[1],K.shape[1]
    z=np.concatenate([np.concatenate([M.real.ravel(),M.imag.ravel()]) for M in (G,K,V)]+[[0.]])
    def f(z,full=False):
        C,V,_=dec(z,n,r1,r2); X=-np.trace(V.conj().T@C@V).real; a=2-np.sum(abs(V)**2); p=hatp(C,V,n); s=1-X
        pen={'X':max(g-X,0),'sa':max(s-a+g,0),'a':max(g-a,0)}[mode]
        return (p,X,a) if full else p-20*pen
    v=f(z); st=.1
    for it in range(1500):
        z2=z+st*rng.normal(size=len(z))*(rng.random(len(z))<.3); w=f(z2)
        if w>v: v,z=w,z2; st*=1.3
        else: st*=.95
        if st<1e-6: break
    if v>res.get(g,(-9,))[0]: res[g]=(v,)+tuple(round(float(t),4) for t in f(z,True))+(n,)
for g in sorted(res): print(mode,g,'max p %.5f'%res[g][0],'(p,X,a,n)',res[g][1:])
E
for m in "1 X" "2 X" "1 sa" "2 sa" "1 a"; do set -- $m; python3 -I scratch/ph.py $1 50 $2 > scratch/runs/ph_$2$1.log & done; wait; cat scratch/runs/ph_*.log

description:
Map the extreme values for the two-row lemma

timeout:
90000
````

### TOOL RESULT  2026-12-24T04:44:57

````
[1]   Done                    python3 -I scratch/ph.py $1 50 $2 > scratch/runs/ph_$2$1.log
[2]   Done                    python3 -I scratch/ph.py $1 50 $2 > scratch/runs/ph_$2$1.log
[3]   Done                    python3 -I scratch/ph.py $1 50 $2 > scratch/runs/ph_$2$1.log
[4]-  Done                    python3 -I scratch/ph.py $1 50 $2 > scratch/runs/ph_$2$1.log
[5]+  Done                    python3 -I scratch/ph.py $1 50 $2 > scratch/runs/ph_$2$1.log
X 0.3 max p 1.01819 (p,X,a,n) (1.0182, 0.3001, 0.0, 3)
X 0.4 max p 1.01792 (p,X,a,n) (1.0179, 0.4, 0.0, 3)
X 0.5 max p 1.01245 (p,X,a,n) (1.0124, 0.5, -0.0, 3)
X 0.6 max p 1.00733 (p,X,a,n) (1.0073, 0.6008, 0.0, 3)
X 0.7 max p 1.00508 (p,X,a,n) (1.0051, 0.7001, -0.0, 3)
X 0.8 max p 1.00201 (p,X,a,n) (1.002, 0.8, 0.0, 3)
X 0.9 max p 1.00022 (p,X,a,n) (1.0002, 0.9014, -0.0, 3)
X 0.97 max p 1.00001 (p,X,a,n) (1.0, 0.9827, -0.0, 3)
X 0.3 max p 1.02079 (p,X,a,n) (1.0208, 0.3, 0.0, 3)
X 0.4 max p 1.01606 (p,X,a,n) (1.0161, 0.4, 0.0, 3)
X 0.5 max p 1.00906 (p,X,a,n) (1.0091, 0.5001, -0.0, 3)
X 0.6 max p 1.00824 (p,X,a,n) (1.0082, 0.6, 0.0, 3)
X 0.7 max p 1.00371 (p,X,a,n) (1.0037, 0.7004, 0.0, 3)
X 0.8 max p 1.00087 (p,X,a,n) (1.0009, 0.8005, -0.0, 3)
X 0.9 max p 1.00033 (p,X,a,n) (1.0003, 0.9002, -0.0, 3)
X 0.97 max p 1.00000 (p,X,a,n) (1.0, 0.9898, 0.9898, 2)
a 0.0 max p 1.07735 (p,X,a,n) (1.0774, -0.6151, 0.0, 2)
a 0.05 max p 1.01778 (p,X,a,n) (1.0178, -0.157, 0.05, 2)
a 0.1 max p 1.00033 (p,X,a,n) (1.0003, 0.0852, 0.1, 2)
a 0.15 max p 1.00050 (p,X,a,n) (1.0005, 0.1265, 0.15, 2)
a 0.2 max p 1.00000 (p,X,a,n) (1.0, 0.999, 0.999, 2)
sa 0.0 max p 1.00000 (p,X,a,n) (1.0, 0.906, 0.906, 2)
sa 0.05 max p 1.00000 (p,X,a,n) (1.0, 0.6739, 0.6739, 2)
sa 0.1 max p 1.00000 (p,X,a,n) (1.0, 0.6719, 0.6719, 2)
sa 0.2 max p 1.00000 (p,X,a,n) (1.0, 0.971, 0.971, 2)
sa 0.4 max p 1.00000 (p,X,a,n) (1.0, 0.872, 0.872, 2)
sa 0.0 max p 1.00000 (p,X,a,n) (1.0, 0.9696, 0.9696, 2)
sa 0.05 max p 1.00000 (p,X,a,n) (1.0, 0.9508, 0.9508, 2)
sa 0.1 max p 1.00000 (p,X,a,n) (1.0, 0.5575, 0.5575, 2)
sa 0.2 max p 1.00000 (p,X,a,n) (1.0, 0.8523, 0.8523, 2)
sa 0.4 max p 1.00000 (p,X,a,n) (1.0, 0.9974, 0.9974, 2)
````

### TOOL CALL Bash  2026-12-24T04:46:16

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:35 LEMMA L (numerically true): s<=a => p<=1. As s<T<=a in the open case, H1 + L => target (J2 not needed). Reduction by LP in the eigenvalues of P12 (needs h1+h2>=1, known): L follows from
  (L') for orthonormal v1,v2 in C^2xC^n, h_c=C[v_c]+1, e_c=Chat[v_c], h1<=1:  e2(1-h1) <= h2(2-e1).  (e_c<=2 also needed.)
  Trivial if e1+e2<=2. 
E
cat > scratch/lp.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from v1 import gm
from co2 import nrm
np.set_printoptions(precision=4,suppress=True,linewidth=170)
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); best={}; cnt=0
c=lambda *s:rng.normal(size=s)+1j*rng.normal(size=s)
while time.time()-t0<T0:
    n=int(rng.choice([2,3,4])); r1,r2=int(rng.integers(1,4)),int(rng.integers(1,3)); m=2*n
    xmin=float(rng.choice([.05,.3,.6,.9]))
    def dec(z):
        G=z[:m*r1].reshape(m,r1); K=z[m*r1:m*(r1+r2)].reshape(m,r2); V=z[-2*m:].reshape(m,2)
        C=nrm(gm([email redacted]().T,n)[email redacted]().T,n); V=np.linalg.qr(V)[0]; H=np.kron(np.eye(2),C[:n,:n]+C[n:,n:])-C
        q=np.einsum('ic,ij,jc->c',V.conj(),C,V).real; e=np.einsum('ic,ij,jc->c',V.conj(),H,V).real; return C,V,q+1,e
    def f(z):
        C,V,h,e=dec(z); x=1-h[0]
        return e[1]*x/max(h[1]*(2-e[0]),1e-7) - 20*max(xmin-x,0) if 2-e[0]>1e-3 else -5
    z=np.concatenate([c(m*r1),c(m*r2)*rng.choice([.1,1]),c(2*m)]); v=f(z); st=.2; cnt+=1
    for it in range(1500):
        z2=z+st*c(len(z))*(rng.random(len(z))<.3); w=f(z2)
        if w>v: v,z=w,z2; st*=1.3
        else: st*=.95
        if st<1e-6: break
    k=(xmin,n)
    if v>best.get(k,(-9,))[0]: _,_,h,e=dec(z); best[k]=(v,h,e)
print(cnt)
for k in sorted(best): print(k,'ratio %.5f'%best[k][0],'h',best[k][1],'e',best[k][2])
E
for s in 1 2 3 4 5; do python3 -I scratch/lp.py $s 50 > scratch/runs/lp_$s.log & done; wait; sort scratch/runs/lp_*.log | grep ratio

description:
Measure the slack in the scalar two-vector inequality

timeout:
90000
````

### TOOL RESULT  2026-12-24T04:47:07

````
[1]   Done                    python3 -I scratch/lp.py $s 50 > scratch/runs/lp_$s.log
[2]   Done                    python3 -I scratch/lp.py $s 50 > scratch/runs/lp_$s.log
[3]   Done                    python3 -I scratch/lp.py $s 50 > scratch/runs/lp_$s.log
[5]+  Done                    python3 -I scratch/lp.py $s 50 > scratch/runs/lp_$s.log
[4]+  Done                    python3 -I scratch/lp.py $s 50 > scratch/runs/lp_$s.log
(0.05, 2) ratio 0.64551 h [0.0363 1.9869] e [1.9644 0.0474]
(0.05, 2) ratio 0.65167 h [0.0224 1.9923] e [1.9778 0.0295]
(0.05, 2) ratio 0.65364 h [0.0224 1.9919] e [1.9778 0.0295]
(0.05, 2) ratio 0.65403 h [0.0208 1.9925] e [1.9794 0.0275]
(0.05, 2) ratio 0.65598 h [0.0185 1.9937] e [1.9817 0.0245]
(0.05, 3) ratio 0.99602 h [0.2122 0.7905] e [1.5768 0.423 ]
(0.05, 3) ratio 0.99866 h [0.26   0.7409] e [1.4805 0.5194]
(0.05, 3) ratio 0.99995 h [0.2242 0.7758] e [1.5516 0.4484]
(0.05, 3) ratio 0.99999 h [0.3729 0.6271] e [1.2542 0.7458]
(0.05, 3) ratio 0.99999 h [0.4058 0.5942] e [1.1885 0.8115]
(0.05, 4) ratio 0.99973 h [0.3849 0.6152] e [1.2302 0.7697]
(0.05, 4) ratio 0.99978 h [0.3421 0.658 ] e [1.3158 0.6841]
(0.05, 4) ratio 0.99979 h [0.4339 0.5662] e [1.1323 0.8677]
(0.05, 4) ratio 0.99982 h [0.3931 0.607 ] e [1.2138 0.7861]
(0.05, 4) ratio 0.99982 h [0.4357 0.5644] e [1.1287 0.8712]
(0.3, 2) ratio 0.64791 h [0.032  1.9886] e [1.9685 0.0419]
(0.3, 2) ratio 0.64821 h [0.0288 1.9896] e [1.9716 0.0377]
(0.3, 2) ratio 0.65022 h [0.0287 1.9899] e [1.9717 0.0377]
(0.3, 2) ratio 0.65112 h [0.0273 1.9904] e [1.9731 0.0359]
(0.3, 2) ratio 0.65686 h [0.0169 1.9942] e [1.9833 0.0223]
(0.3, 3) ratio 0.99973 h [0.2749 0.7253] e [1.4503 0.5496]
(0.3, 3) ratio 0.99983 h [0.2697 0.7304] e [1.4606 0.5394]
(0.3, 3) ratio 0.99988 h [0.3143 0.6858] e [1.3715 0.6284]
(0.3, 3) ratio 0.99994 h [0.2677 0.7323] e [1.4646 0.5354]
(0.3, 3) ratio 0.99999 h [0.1338 0.8662] e [1.7325 0.2675]
(0.3, 4) ratio 0.99817 h [0.2727 0.728 ] e [1.4552 0.5444]
(0.3, 4) ratio 0.99868 h [0.3434 0.6572] e [1.3137 0.686 ]
(0.3, 4) ratio 0.99974 h [0.4676 0.5325] e [1.065  0.9349]
(0.3, 4) ratio 0.99976 h [0.293  0.7071] e [1.414  0.5859]
(0.3, 4) ratio 0.99995 h [0.3912 0.6088] e [1.2176 0.7824]
(0.6, 2) ratio 0.64761 h [0.0313 1.9886] e [1.9692 0.041 ]
(0.6, 2) ratio 0.65229 h [0.0247 1.9914] e [1.9756 0.0325]
(0.6, 2) ratio 0.65586 h [0.0181 1.9935] e [1.982 0.024]
(0.6, 2) ratio 0.65586 h [0.0189 1.9937] e [1.9813 0.0249]
(0.6, 2) ratio 0.65812 h [0.0146 1.995 ] e [1.9855 0.0193]
(0.6, 3) ratio 0.99673 h [0.2097 0.7927] e [1.5815 0.4184]
(0.6, 3) ratio 0.99875 h [0.1819 0.8188] e [1.6365 0.3633]
(0.6, 3) ratio 0.99981 h [0.2215 0.7786] e [1.5571 0.4429]
(0.6, 3) ratio 0.99989 h [0.3054 0.6947] e [1.3893 0.6107]
(0.6, 3) ratio 0.99994 h [0.3445 0.6556] e [1.3111 0.6889]
(0.6, 4) ratio 0.99283 h [0.3138 0.6891] e [1.3735 0.6246]
(0.6, 4) ratio 0.99899 h [0.3996 0.6008] e [1.201  0.7986]
(0.6, 4) ratio 0.99929 h [0.3369 0.6634] e [1.3264 0.6734]
(0.6, 4) ratio 0.99962 h [0.2433 0.7569] e [1.5135 0.4864]
(0.6, 4) ratio 0.99974 h [0.3224 0.6777] e [1.3552 0.6448]
(0.9, 2) ratio 0.65210 h [0.0257 1.9913] e [1.9746 0.0338]
(0.9, 2) ratio 0.65256 h [0.0221 1.9921] e [1.9781 0.0291]
(0.9, 2) ratio 0.65412 h [0.0165 1.9942] e [1.9836 0.0218]
(0.9, 2) ratio 0.65611 h [0.0177 1.9936] e [1.9824 0.0234]
(0.9, 2) ratio 0.65740 h [0.0147 1.9948] e [1.9854 0.0194]
(0.9, 3) ratio 0.98752 h [0.089  0.9209] e [1.8242 0.1755]
(0.9, 3) ratio 0.98933 h [0.0948 0.9144] e [1.812  0.1879]
(0.9, 3) ratio 0.99297 h [0.0947 0.9112] e [1.8118 0.1881]
(0.9, 3) ratio 0.99703 h [0.0752 0.9272] e [1.8501 0.1498]
(0.9, 3) ratio 0.99783 h [0.0989 0.9029] e [1.8027 0.1972]
(0.9, 4) ratio 0.96631 h [0.0971 0.9227] e [1.8108 0.1869]
(0.9, 4) ratio 0.98329 h [0.09   0.9208] e [1.8216 0.1775]
(0.9, 4) ratio 0.98716 h [0.0887 0.9194] e [1.8242 0.1751]
(0.9, 4) ratio 0.99029 h [0.095  0.9122] e [1.812  0.1877]
(0.9, 4) ratio 0.99106 h [0.0825 0.9213] e [1.8361 0.1631]
````

### TOOL CALL Bash  2026-12-24T04:51:07

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:00 (H1) for n=2, v=(p f1,q f2,z), M=0: PT matrix Schur complement exact: middle block R (rows e1f2,e2f1) has det=b(1-b)/2 (p^2-q^2)^2 and (p,q)R^{-1}(p,q)=1/b. M=0 is exactly on the PPT boundary if z parallel f1 or f2, slightly negative if z1 z2 !=0.
  With M=diag(m,-m,0), m=(1-b)/2 (p^2-q^2) mu: theta=2/(2b+(1-b)mu); mu=2b/(1+b) works iff b(p^2-q^2)<=(1-b)q^2. For larger p/q need other M (rows 13,23,33).
- Reformulation: with R=rho_A(v), H1 <=> map Y -> SYS+(1-b)/2 (Tr Y12 - Y12) + N Tr(R^{-1}Y) entanglement breaking for some N, Tr N = b Tr R.
- p=q case of H1 proved for all n (E/E' argument).
E
cat > scratch/m2.py <<'E'
# n=2: maximise t with X+M-t>=0 and PT(X+M)-t>=0 over multiplier families (real, z>0)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from i1 import Xv,pt
from scipy.optimize import minimize
np.set_printoptions(precision=4,suppress=True,linewidth=170)
def E(i,j): M=np.zeros((3,3)); M[i,j]=M[j,i]=1; return M
D1=np.diag([1.,-1,0]); D2=np.diag([.5,.5,-1]); FAM={'d12':[D1],'d33':[D2],'diag':[D1,D2],'diag+23':[D1,D2,E(1,2)],'diag+13':[D1,D2,E(0,2)],'d12+23':[D1,E(1,2)],'d12+13':[D1,E(0,2)],'d12+12':[D1,E(0,1)],'13+23':[E(0,2),E(1,2)],'12':[E(0,1)],'d33+12':[D2,E(0,1)],'full':[D1,D2,E(0,1),E(0,2),E(1,2)]}
def solve(R,n,B):
    A0=[R.real,pt(R,3,n).real]; I=np.eye(n); BB=[[np.kron(b,I) for b in B]]*2; k=len(B); d=3*n
    x=np.zeros(k+1); x[-1]=min(np.linalg.eigvalsh(a)[0] for a in A0)-.1; mu=.1
    while mu>1e-9:
        for _ in range(30):
            g=np.zeros(k+1); g[-1]=-1; H=np.zeros((k+1,k+1))
            for a,bb in zip(A0,BB):
                Mx=a+sum(c*b for c,b in zip(x,bb))-x[-1]*np.eye(d); inv=np.linalg.inv(Mx); L=[inv@b for b in bb]+[-inv]
                g-=mu*np.array([np.trace(l) for l in L]); H+=mu*np.array([[np.sum(l*m.T) for m in L] for l in L])
            H+=1e-14*np.eye(k+1); s=-np.linalg.solve(H,g); dec=-g@s; al=1.
            while al>1e-12:
                y=x+al*s
                if all(np.linalg.eigvalsh(a+sum(c*b for c,b in zip(y,bb))-y[-1]*np.eye(d))[0]>0 for a,bb in zip(A0,BB)): break
                al/=2
            x=x+al*s*(1 if al==1 else .9)
            if dec<1e-3*mu: break
        mu/=6
    return x[-1],x[:-1]
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); n=int(sys.argv[3]); bad={k:0 for k in FAM}; w={k:9 for k in FAM}
    for t in range(N):
        b=rng.uniform(.05,.95); q=1; p=np.exp(rng.uniform(0,2)); Y=np.zeros((3,n)); Y[0,0]=p; Y[1,1]=q; Y[2]=abs(rng.normal(size=n))*np.exp(rng.uniform(-1.5,2)); s=np.linalg.norm(Y); Y/=s
        R=Xv(Y.ravel().astype(complex),b,n)
        for k,B in FAM.items():
            v,_=solve(R,n,B); bad[k]+=v<-1e-8; w[k]=min(w[k],v)
    for k in FAM: print(k,'infeasible',bad[k],'of',N,'worst %.5f'%w[k])
E
(timeout 80 python3 -I scratch/m2.py 1 120 2 > scratch/runs/m2_2.log) & (timeout 80 python3 -I scratch/m2.py 1 80 3 > scratch/runs/m2_3.log) & wait; cat scratch/runs/m2_2.log; echo; cat scratch/runs/m2_3.log

description:
Solve small SDPs for multiplier families

timeout:
90000
````

### TOOL RESULT  2026-12-24T04:51:21

````
[1]-  Done                    ( timeout 80 python3 -I scratch/m2.py 1 120 2 > scratch/runs/m2_2.log )
[2]+  Done                    ( timeout 80 python3 -I scratch/m2.py 1 80 3 > scratch/runs/m2_3.log )
d12 infeasible 54 of 120 worst -0.00793
d33 infeasible 26 of 120 worst -0.01035
diag infeasible 9 of 120 worst -0.00632
diag+23 infeasible 4 of 120 worst -0.00267
diag+13 infeasible 0 of 120 worst 0.00029
d12+23 infeasible 41 of 120 worst -0.00557
d12+13 infeasible 0 of 120 worst 0.00000
d12+12 infeasible 0 of 120 worst 0.00000
13+23 infeasible 0 of 120 worst 0.00000
12 infeasible 115 of 120 worst -0.00614
d33+12 infeasible 17 of 120 worst -0.00592
full infeasible 0 of 120 worst 0.00065

d12 infeasible 69 of 80 worst -0.01138
d33 infeasible 29 of 80 worst -0.01097
diag infeasible 15 of 80 worst -0.01097
diag+23 infeasible 11 of 80 worst -0.00834
diag+13 infeasible 0 of 80 worst 0.00002
d12+23 infeasible 67 of 80 worst -0.00836
d12+13 infeasible 0 of 80 worst 0.00000
d12+12 infeasible 0 of 80 worst -0.00000
13+23 infeasible 0 of 80 worst 0.00000
12 infeasible 78 of 80 worst -0.00496
d33+12 infeasible 10 of 80 worst -0.00241
full infeasible 0 of 80 worst 0.00013
````

### TOOL CALL Bash  2026-12-24T04:52:24

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:15 m2.py: multiplier families {m(E11-E22)+eps(E12+E21)} (rows 1,2 only), also {d12,13}, {13,23} are ALWAYS PPT feasible (n=2,3); diag alone is not.
  Triangular gauge n=2: y1=(al,be), y2=(0,ga), y3=(ze,0) (rotate rows 1,2 and C^2). N=b rho_A+M, M=[[m,M12],[M12,-m]] on rows 1,2. Eliminating rows 31,32 from the PT matrix leaves (order 11,12,21,22), c=(1-b)/2:
  [4c^2/(1+b) al^2+m, 2c al be, M12, 0; ., (1+b)be^2+c ga^2+m, c al ga, (1+3b)/2 be ga+M12; ., ., c al^2-m, c al be; ., ., ., (1+b)ga^2+c be^2-m] >= 0. Independent of ze. be=0: M=0 works.
E
cat > scratch/k4.py <<'E'
import numpy as np
np.set_printoptions(precision=4,suppress=True,linewidth=170)
def K(b,x,y,m,M12):
    c=(1-b)/2; be,ga=np.sqrt(x),np.sqrt(y)
    A=np.array([[4*c*c/(1+b)+m,2*c*be,M12,0],[0,(1+b)*x+c*y+m,c*ga,(1+3*b)/2*be*ga+M12],[0,0,c-m,c*be],[0,0,0,(1+b)*y+c*x-m]]); return A+np.triu(A,1).T
for b in (.2,.5,.8):
  c=(1-b)/2
  for x in (.1,1,5):
    for y in (.1,.5,1,2,8):
        mm=np.linspace(-(4*c*c/(1+b)),c,241); mu=np.linspace(-.5,3,241)
        ok=np.array([[np.linalg.eigvalsh(K(b,x,y,m,u*2*c*np.sqrt(x*y)))[0]>-1e-12 for u in mu] for m in mm])
        i,j=np.nonzero(ok)
        if len(i)==0: print(b,x,y,'EMPTY'); continue
        k=[(round(mm[a]/c,3),(round(mu[ok[a]].min(),2),round(mu[ok[a]].max(),2))) for a in sorted(set(i))][::max(1,len(set(i))//4)]
        print('b%.1f x%.1f y%.1f'%(b,x,y),'m/c in [%.3f,%.3f]'%(mm[i.min()]/c,mm[i.max()]/c),'M12/(2c be ga) in [%.2f,%.2f]'%(mu[j.min()],mu[j.max()]),k)
E
timeout 100 python3 -I scratch/k4.py

description:
Map the feasible multiplier region of the 4x4 matrix

timeout:
110000
````

### TOOL RESULT  2026-12-24T04:53:03

````
b0.2 x0.1 y0.1 m/c in [0.028,0.261] M12/(2c be ga) in [-0.50,0.30] [(np.float64(0.028), (np.float64(-0.46), np.float64(-0.05))), (np.float64(0.086), (np.float64(-0.5), np.float64(0.24))), (np.float64(0.144), (np.float64(-0.5), np.float64(0.3))), (np.float64(0.203), (np.float64(-0.5), np.float64(0.23))), (np.float64(0.261), (np.float64(-0.38), np.float64(-0.15)))]
b0.2 x0.1 y0.5 m/c in [0.018,0.650] M12/(2c be ga) in [-0.33,1.16] [(np.float64(0.018), (np.float64(0.24), np.float64(0.32))), (np.float64(0.174), (np.float64(-0.27), np.float64(0.94))), (np.float64(0.329), (np.float64(-0.32), np.float64(1.12))), (np.float64(0.485), (np.float64(-0.18), np.float64(1.15))), (np.float64(0.64), (np.float64(0.38), np.float64(0.8)))]
b0.2 x0.1 y1.0 m/c in [-0.157,0.358] M12/(2c be ga) in [0.04,1.00] [(np.float64(-0.157), (np.float64(0.43), np.float64(0.67))), (np.float64(-0.031), (np.float64(0.11), np.float64(0.96))), (np.float64(0.096), (np.float64(0.04), np.float64(0.99))), (np.float64(0.222), (np.float64(0.08), np.float64(0.9))), (np.float64(0.349), (np.float64(0.35), np.float64(0.61)))]
b0.2 x0.1 y2.0 m/c in [-0.896,0.144] M12/(2c be ga) in [-0.03,1.02] [(np.float64(-0.896), (np.float64(0.89), np.float64(1.0))), (np.float64(-0.633), (np.float64(0.2), np.float64(1.02))), (np.float64(-0.371), (np.float64(0.01), np.float64(0.99))), (np.float64(-0.108), (np.float64(-0.02), np.float64(0.84)))]
b0.2 x0.1 y8.0 m/c in [-1.275,0.028] M12/(2c be ga) in [-0.21,0.46] [(np.float64(-1.275), (np.float64(0.14), np.float64(0.14))), (np.float64(-0.954), (np.float64(-0.15), np.float64(0.42))), (np.float64(-0.633), (np.float64(-0.21), np.float64(0.46))), (np.float64(-0.313), (np.float64(-0.18), np.float64(0.42))), (np.float64(0.008), (np.float64(0.03), np.float64(0.2)))]
b0.2 x1.0 y0.1 m/c in [0.047,0.135] M12/(2c be ga) in [-0.22,-0.09] [(np.float64(0.047), (np.float64(-0.18), np.float64(-0.12))), (np.float64(0.067), (np.float64(-0.21), np.float64(-0.09))), (np.float64(0.086), (np.float64(-0.22), np.float64(-0.09))), (np.float64(0.106), (np.float64(-0.21), np.float64(-0.09))), (np.float64(0.125), (np.float64(-0.19), np.float64(-0.12)))]
b0.2 x1.0 y0.5 m/c in [0.125,0.494] M12/(2c be ga) in [-0.14,0.11] [(np.float64(0.125), (np.float64(-0.03), np.float64(0.01))), (np.float64(0.212), (np.float64(-0.12), np.float64(0.1))), (np.float64(0.3), (np.float64(-0.14), np.float64(0.11))), (np.float64(0.387), (np.float64(-0.12), np.float64(0.1))), (np.float64(0.475), (np.float64(-0.06), np.float64(0.05)))]
b0.2 x1.0 y1.0 m/c in [0.096,0.660] M12/(2c be ga) in [-0.05,0.24] [(np.float64(0.096), (np.float64(0.05), np.float64(0.11))), (np.float64(0.232), (np.float64(-0.03), np.float64(0.21))), (np.float64(0.368), (np.float64(-0.05), np.float64(0.24))), (np.float64(0.504), (np.float64(-0.02), np.float64(0.23))), (np.float64(0.64), (np.float64(0.05), np.float64(0.17)))]
b0.2 x1.0 y2.0 m/c in [-0.118,0.631] M12/(2c be ga) in [0.01,0.30] [(np.float64(-0.118), (np.float64(0.13), np.float64(0.19))), (np.float64(0.067), (np.float64(0.04), np.float64(0.29))), (np.float64(0.251), (np.float64(0.01), np.float64(0.3))), (np.float64(0.436), (np.float64(0.04), np.float64(0.29))), (np.float64(0.621), (np.float64(0.13), np.float64(0.2)))]
b0.2 x1.0 y8.0 m/c in [-0.867,0.271] M12/(2c be ga) in [-0.00,0.19] [(np.float64(-0.867), (np.float64(0.1), np.float64(0.11))), (np.float64(-0.585), (np.float64(0.03), np.float64(0.19))), (np.float64(-0.303), (np.float64(0.01), np.float64(0.19))), (np.float64(-0.021), (np.float64(0.01), np.float64(0.17))), (np.float64(0.261), (np.float64(0.08), np.float64(0.11)))]
b0.2 x5.0 y0.1 m/c in [0.028,0.037] M12/(2c be ga) in [-0.05,-0.05] [(np.float64(0.028), (np.float64(-0.05), np.float64(-0.05))), (np.float64(0.037), (np.float64(-0.05), np.float64(-0.05)))]
b0.2 x5.0 y0.5 m/c in [0.086,0.193] M12/(2c be ga) in [-0.05,-0.03] [(np.float64(0.086), (np.float64(-0.03), np.float64(-0.03))), (np.float64(0.115), (np.float64(-0.05), np.float64(-0.03))), (np.float64(0.
[... 10546 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T04:53:28

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:30 CLOSED FORM GUESS for M (n=2, triangular gauge): M = tau c al^2 (u u^T - E22), u=(2 be ga, ga^2-be^2)/(be^2+ga^2), c=(1-b)/2, tau=2b/(1+b). (Exact in the limit b->1.) Test/prove K>=0.
E
cat > scratch/k5.py <<'E'
import numpy as np, sympy as sp
def K(b,be,ga,t):
    c=(1-b)/2; s=be*be+ga*ga; S=2*be*ga/s; C=(ga*ga-be*be)/s; m=t*c*S*S; M=t*c*S*C; Z=0*b
    A=np.array([[4*c*c/(1+b)+m,2*c*be,M,Z],[2*c*be,(1+b)*be**2+c*ga**2+m,c*ga,(1+3*b)/2*be*ga+M],[M,c*ga,c-m,c*be],[Z,(1+3*b)/2*be*ga+M,c*be,(1+b)*ga**2+c*be**2-m]]); return np.moveaxis(A,(0,1),(-2,-1))
rng=np.random.default_rng(0); N=400000
b=rng.uniform(.001,.999,N); be=np.exp(rng.uniform(-4,4,N)); ga=np.exp(rng.uniform(-4,4,N))
for name,t in (('2b/(1+b)',2*b/(1+b)),('1',1+0*b),('b',b),('4b/(1+b)^2',4*b/(1+b)**2)):
    e=np.linalg.eigvalsh(K(b,be,ga,t))[:,0]/(1+be**2+ga**2); i=e.argmin(); print(name,'min scaled eig %.2e'%e[i],'bad',(e<-1e-12).sum(),b[i],be[i],ga[i])
B,x,g=sp.symbols('b x g',positive=True); c=(1-B)/2; s=x*x+g*g; t=2*B/(1+B); m=t*c*4*x*x*g*g/s**2; M=t*c*2*x*g*(g*g-x*x)/s**2
A=sp.Matrix([[4*c*c/(1+B)+m,2*c*x,M,0],[2*c*x,(1+B)*x**2+c*g**2+m,c*g,(1+3*B)/2*x*g+M],[M,c*g,c-m,c*x],[0,(1+3*B)/2*x*g+M,c*x,(1+B)*g**2+c*x**2-m]])
for idx in ([0,1,2,3],[1,2,3],[0,1,2],[0,2,3],[0,1,3],[2,3],[1,2],[0,2]): print(idx,sp.factor(A.extract(idx,idx).det()))
E
timeout 100 python3 -I scratch/k5.py

description:
Test the closed form on a wide grid and factor minors

timeout:
110000
````

### TOOL RESULT  2026-12-24T04:55:08

````
Exit code 124
````

## ASSISTANT  2026-12-24T04:55:13

The numerics got stuck behind slow symbolic factoring. I'm splitting them into separate jobs and using a lighter parametrisation for the determinants.

### TOOL CALL Bash  2026-12-24T04:55:19

````
command:
cd /WORK/PC-7700002; python3 - <<'E'
s=open('scratch/k5.py').read(); i=s.index('B,x,g=sp'); open('scratch/k5n.py','w').write(s[:i].replace(', sympy as sp',''))
E
cat > scratch/k5s.py <<'E'
import sympy as sp
B,x,g,s,C=sp.symbols('b x g s C'); c=(1-B)/2
# keep t2 = tau; M entries: m=t c S^2, M12 = t c S C, with x g = s S/2, x^2=s(1-C)/2, g^2=s(1+C)/2, S^2=1-C^2 ; M12 = t c C * 2 x g/s
t=2*B/(1+B); m=t*c*(1-C**2); M=t*c*C*2*x*g/s
A=sp.Matrix([[4*c*c/(1+B)+m,2*c*x,M,0],[2*c*x,(1+B)*x**2+c*g**2+m,c*g,(1+3*B)/2*x*g+M],[M,c*g,c-m,c*x],[0,(1+3*B)/2*x*g+M,c*x,(1+B)*g**2+c*x**2-m]])
def red(e):
    e=sp.expand(e); P=sp.Poly(e,x,g); r=0
    for (i,j),co in P.terms():
        k=min(i%2,j%2); assert i%2==j%2,(i,j)
        r+=co*(s*(1-C)/2)**(i//2)*(s*(1+C)/2)**(j//2)*(x*g if i%2 else 1)
    r=sp.expand(r); r=r.coeff(x,1).coeff(g,1)*x*g+r.coeff(x,0) if r.has(x) else r
    return sp.factor(sp.together(r))
for idx in ([2,3],[1,2],[0,2],[0,1],[1,3],[1,2,3],[0,1,2],[0,2,3],[0,1,3],[0,1,2,3]):
    print(idx,red(A.extract(idx,idx).det(method='berkowitz')),flush=True)
E
timeout 60 python3 -I scratch/k5n.py & timeout 60 python3 -I scratch/k5s.py > scratch/runs/k5s.log 2>&1 & wait; cut -c1-1500 scratch/runs/k5s.log

description:
Run numeric grid and symbolic minors in parallel

timeout:
70000
````

### TOOL RESULT  2026-12-24T04:55:23

````
2b/(1+b) min scaled eig -1.71e-01 bad 160501 0.4040577785611828 0.019322347780376597 0.019735956743681615
1 min scaled eig -4.98e-01 bad 399336 0.002790146011388415 0.020309979419808916 0.020154401842482083
b min scaled eig -1.24e-01 bad 349913 0.5019842328153962 0.019106124343025315 0.019237263372734615
4b/(1+b)^2 min scaled eig -2.49e-01 bad 368238 0.3376147145841665 0.021100232226116962 0.020909766365002785
[1]-  Done                    timeout 60 python3 -I scratch/k5n.py
[2]+  Done                    timeout 60 python3 -I scratch/k5s.py > scratch/runs/k5s.log 2>&1
[2, 3] -(C + 1)*(b - 1)*(-4*C**3*b**3 + 4*C**3*b**2 + 3*C**2*b**3*s + 4*C**2*b**3 + 4*C**2*b**2*s - 4*C**2*b**2 + C**2*b*s - 2*C*b**3*s + 2*C*b**3 - 4*C*b**2 + 2*C*b*s + 2*C*b - 2*b**3 - b**2*s + 4*b**2 - 2*b + s)/(4*(b + 1)**2)
[1, 2] (C - 1)*(b - 1)*(-4*C**3*b**3 + 4*C**3*b**2 + 3*C**2*b**3*s - 4*C**2*b**3 + 4*C**2*b**2*s + 4*C**2*b**2 + C**2*b*s + 2*C*b**3*s + 2*C*b**3 - 4*C*b**2 - 2*C*b*s + 2*C*b + 2*b**3 - b**2*s - 4*b**2 + 2*b + s)/(4*(b + 1)**2)
[0, 2] -(b - 1)**3*(C**2*b + 1)/(2*(b + 1)**2)
[0, 1] -(C + 1)*(b - 1)*(-4*C**3*b**3 + 4*C**3*b**2 + 3*C**2*b**3*s + 4*C**2*b**3 + 4*C**2*b**2*s - 4*C**2*b**2 + C**2*b*s - 4*C*b**3*s - 8*C*b**2*s + 4*C*b**2 - 4*C*b*s - 4*C*b + 2*b**3*s + 3*b**2*s - 4*b**2 + 2*b*s + 4*b + s)/(4*(b + 1)**2)
[1, 3] -(b - 1)*(-2*C**2*b**3 + 2*C**2*b**2 + b**3*s**2 + 2*b**3 + 3*b**2*s**2 - 2*b**2 + 3*b*s**2 + s**2)/(2*(b + 1)**2)
[1, 2, 3] (C - 1)*(C + 1)*(b - 1)**3*(-8*C**2*b**3 + 4*C*b**3*s + 8*C*b**2*s + 4*C*b*s + b**3*s**2 + 4*b**3 + 3*b**2*s**2 - 4*b**2 + 3*b*s**2 + s**2)/(8*(b + 1)**3)
[0, 1, 2] b*(C - 1)*(C + 1)*(b - 1)**3*(-2*C**2*b**2 + 2*C**2*b + C*b**2*s + C*b*s + b**2*s + b*s - 2*b + 2)/(4*(b + 1)**3)
[0, 2, 3] -(C + 1)*(b - 1)**3*(-2*C**3*b**3 + 2*C**3*b**2 + C**2*b**3*s + 2*C**2*b**3 + C**2*b**2*s - 2*C**2*b**2 + 2*C*b**2*s - 2*C*b**2 + 2*C*b*s + 2*C*b + 2*b**2 + b*s - 2*b + s)/(4*(b + 1)**3)
[0, 1, 3] -(C + 1)*(b - 1)**3*(-8*C**3*b**3 + 4*C**2*b**3*s + 8*C**2*b**3 + 8*C**2*b**2*s + 4*C**2*b*s + C*b**3*s**2 - 8*C*b**3*s + 3*C*b**2*s**2 - 16*C*b**2*s + 8*C*b**2 + 3*C*b*s**2 - 8*C*b*s + C*s**2 + b**3*s**2 + 4*b**3*s + 3*b**2*s**2 + 8*b**2*s - 8*b**2 + 3*b*s**2 + 4*b*s + s**2)/(8*(b + 1)**3)
[0, 1, 2, 3] b*(C - 1)*(C + 1)*(b - 1)**5*(-2*C**2*b**2 + C*b**2*s + 2*C*b*s + C*s + b**2*s + 2*b*s - 2*b + s)/(4*(b + 1)**4)
````

### TOOL CALL Bash  2026-12-24T04:56:25

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:45 Guess fails for small s=be^2+ga^2 (det = b S^2 (1-b)^5 [s(1+C)(1+b)^2-2b(1+bC^2)]/..). K structure: K=[[M+D e1e1'+c e2e2', F'],[F, M+(1+b)vv'+c ww']], v=(be,ga), w=(ga,-be), D=(1-b)^2/(1+b), F=c(v e1'+J).
  Try multiplier M13=mu1 al ze, M23=mu2 ze instead (traceless automatically, covariant vector): kp.py.
E
cat > scratch/kp.py <<'E'
import numpy as np
def Kp(b,be,ga,m1,m2):   # al=1
    c=(1-b)/2; k=(1+b)/2; x,y=be*be,ga*ga; m1,m2=np.broadcast_arrays(m1,m2); o=np.ones_like(m1)
    a11=(1+b)-(2*b+m1)**2/(b*(1+b)); a22=(1+b)*x+b+c*y-(b+m1)**2/b; a33=c-m2**2/(b*(1+b)); a44=(1+b)*y+c*x-m2**2/b
    a12=be*(2*c-m1); a13=-(2*b+m1)*m2/(b*(1+b)); a14=-be*m2; a23=ga*(c-m1); a24=(k+b)*be*ga-(b+m1)*m2/b; a34=(c*be-ga*m2)*o
    return np.moveaxis(np.array([[a11,a12,a13,a14],[a12,a22,a23,a24],[a13,a23,a33,a34],[a14,a24,a34,a44]]),(0,1),(-2,-1))
if __name__=="__main__":
    for b in (.2,.5,.8):
        m2=np.linspace(-1,1,4001)*np.sqrt(b*(1+b)*(1-b)/2)
        for x in (.03,.3,1,5):
            r=[]
            for y in (.03,.3,1,5):
                e=np.linalg.eigvalsh(Kp(b,x**.5,y**.5,0*m2,m2))[:,0]; ok=m2[e>-1e-11]; f=2*(x*y)**.5/(x+y)
                r.append('[%.3f,%.3f]'%(ok.min()/f,ok.max()/f) if len(ok) else 'none(%.0e)'%e.max())
            print('b',b,'x',x,'m1=0: m2/S for y=.03,.3,1,5:',*r)
    M1,M2=np.meshgrid(np.linspace(-.6,.6,241),np.linspace(-.6,.6,241)); 
    for b,x,y in ((.5,.3,.3),(.5,1,.3),(.5,.3,1),(.5,5,1),(.8,.3,.3),(.8,1,1),(.2,1,1)):
        e=np.linalg.eigvalsh(Kp(b,x**.5,y**.5,M1,M2))[...,0]; ok=e>-1e-11; print(b,x,y,'m1 [%.3f,%.3f] m2 [%.3f,%.3f]'%(M1[ok].min(),M1[ok].max(),M2[ok].min(),M2[ok].max()) if ok.any() else 'none')
E
timeout 60 python3 -I scratch/kp.py

description:
Check one-parameter off-diagonal multipliers

timeout:
70000
````

### TOOL RESULT  2026-12-24T04:56:25

````
b 0.2 x 0.03 m1=0: m2/S for y=.03,.3,1,5: none(-2e-03) [-0.090,-0.029] [-0.253,-0.015] [-0.265,-0.013]
b 0.2 x 0.3 m1=0: m2/S for y=.03,.3,1,5: none(-9e-03) none(-2e-02) [-0.211,-0.020] [-0.255,-0.014]
b 0.2 x 1 m1=0: m2/S for y=.03,.3,1,5: none(-1e-02) none(-4e-02) [-0.098,-0.046] [-0.229,-0.016]
b 0.2 x 5 m1=0: m2/S for y=.03,.3,1,5: none(-7e-03) none(-4e-02) none(-5e-02) [-0.129,-0.035]
b 0.5 x 0.03 m1=0: m2/S for y=.03,.3,1,5: none(-6e-03) none(-9e-03) [-0.276,-0.053] [-0.316,-0.042]
b 0.5 x 0.3 m1=0: m2/S for y=.03,.3,1,5: none(-2e-02) none(-6e-02) none(-2e-02) [-0.267,-0.047]
b 0.5 x 1 m1=0: m2/S for y=.03,.3,1,5: none(-3e-02) none(-8e-02) none(-8e-02) [-0.175,-0.063]
b 0.5 x 5 m1=0: m2/S for y=.03,.3,1,5: none(-2e-02) none(-6e-02) none(-1e-01) none(-9e-02)
b 0.8 x 0.03 m1=0: m2/S for y=.03,.3,1,5: none(-1e-02) none(-1e-02) [-0.115,-0.058] [-0.139,-0.044]
b 0.8 x 0.3 m1=0: m2/S for y=.03,.3,1,5: none(-2e-02) none(-4e-02) none(-3e-02) [-0.087,-0.061]
b 0.8 x 1 m1=0: m2/S for y=.03,.3,1,5: none(-2e-02) none(-5e-02) none(-6e-02) none(-3e-02)
b 0.8 x 5 m1=0: m2/S for y=.03,.3,1,5: none(-1e-02) none(-4e-02) none(-6e-02) none(-6e-02)
0.5 0.3 0.3 m1 [-0.560,-0.045] m2 [-0.225,0.115]
0.5 1 0.3 m1 [-0.600,-0.060] m2 [-0.190,0.135]
0.5 0.3 1 m1 [-0.220,-0.015] m2 [-0.210,-0.015]
0.5 5 1 m1 [-0.600,-0.075] m2 [-0.180,0.105]
0.8 0.3 0.3 m1 [-0.505,-0.035] m2 [-0.185,0.065]
0.8 1 1 m1 [-0.325,-0.045] m2 [-0.175,0.005]
0.2 1 1 m1 [-0.210,0.000] m2 [-0.180,0.015]
````

### TOOL CALL Bash  2026-12-24T04:58:42

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 07:00 GAUSSIAN ANSATZ for separability of X(v)+M x 1 (all n): with Y=(y1,y2,y3) rows, D=diag(1,1,b/kappa), kappa=(1+b)/2, any G>0 on C^n:
  joint Gaussian (x,g) gives kappa*(Dv)(Dv)* + A x G separable, A=kappa D Y G^{-1} Y* D. So need N x 1 + c 1_2 x Sigma - A x G - (b^2 c/kappa) E33 x y3y3* separable, Tr N = b|v|^2.
  With G diagonal in the basis f (y1=p f1,y2=q f2): blockwise PSD conditions for each f_a (sufficient). Rows 1,2 alone: M=0 ok since kappa^2p^2q^2<=(bp^2+cq^2)(bq^2+cp^2). Test with row 3: ga.py.
E
cat > scratch/ga.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
B3=[]
for i in range(3):
    for j in range(i,3): M=np.zeros((3,3)); M[i,j]=M[j,i]=1; B3.append(M)
TR=np.array([np.trace(M) for M in B3])
def minN(p,q,z,b,g):   # min Tr N given G=diag(g)
    c=(1-b)/2; k=(1+b)/2; Y=np.zeros((3,3)); Y[0,0]=p; Y[1,1]=q; Y[2]=z; D=np.diag([1,1,b/k]); A=k*D@[email redacted](1/g)@Y.T@D; sg=[p*p,q*q,0]; P=np.diag([1,1,0.])
    F=[c*sg[a]*P-g[a]*A for a in range(3)]; zz=b*b*c/k*np.outer(z,z)+1e-13*np.eye(3)
    # vars N(6), w(3): F_a+N-w_a E33>=0, Diag(w)-zz>=0
    x=np.zeros(9); w0=3*np.max(np.linalg.eigvalsh(zz))+1e-3; x[6:]=w0; x[[0,3,5]]=max(-min(np.linalg.eigvalsh(f)[0] for f in F),0)+w0+1
    E33=np.diag([0,0,1.]); L=[]
    for a in range(3): L.append((F[a],B3+[-E33*(a==j) for j in range(3)]))
    L.append((-zz,[np.zeros((3,3))]*6+[np.diag(np.eye(3)[j]) for j in range(3)]))
    L=[(f,np.array(bb)) for f,bb in L]; cost=np.concatenate([TR,np.zeros(3)]); mu=1.
    ok=lambda y:all(np.linalg.eigvalsh(f+np.tensordot(y,bb,1))[0]>0 for f,bb in L)
    while mu>1e-9:
        for _ in range(25):
            gr=cost.copy(); H=np.zeros((9,9))
            for f,bb in L:
                inv=np.linalg.inv(f+np.tensordot(x,bb,1)); T=inv@bb; gr-=mu*np.trace(T,axis1=1,axis2=2); H+=mu*np.einsum('aij,bji->ab',T,T)
            s=-np.linalg.solve(H+1e-15*np.eye(9),gr); al=1.
            while al>1e-10 and not ok(x+al*s): al/=2
            x=x+(al if al==1 else .9*al)*s
            if -gr@s<1e-2*mu: break
        mu/=8
    N=sum(t*m for t,m in zip(x,B3)); return x[:6]@TR,N
def best(p,q,z,b):
    f=lambda u:minN(p,q,z,b,np.exp([u[0],0,u[1]]))[0]
    r=min((minimize(f,u0,method='Nelder-Mead',options=dict(maxiter=60,xatol=1e-4,fatol=1e-9)) for u0 in ([np.log(p/q),-1.],)),key=lambda r:r.fun); return r.fun,r.x
if __name__=="__main__":
    np.set_printoptions(precision=4,suppress=True); rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); worst=-9
    for t in range(N):
        b=rng.choice([.2,.5,.8]); q=1.; p=np.exp(rng.uniform(0,1.5)); z=abs(rng.normal(size=3))*np.exp(rng.uniform(-1,1.5)); z*= rng.random(3)<.8
        v,u=best(p,q,z,b); T=b*(p*p+q*q+z@z); s=v/T-1; worst=max(worst,s)
        if t<8 or s>1e-6: print('b%.1f p%.2f z'%(b,p),z,'TrN/bound-1 = %.5f'%s,'g1/g2 %.3f g3/g2 %.3f'%tuple(np.exp(u)),flush=True)
    print('worst',worst)
E
for s in 1 2 3 4; do timeout 60 python3 -I scratch/ga.py $s 25 > scratch/runs/ga_$s.log 2>&1 & done; wait; head -12 scratch/runs/ga_1.log; tail -qn 2 scratch/runs/ga_[234].log

description:
Test the Gaussian covariance ansatz numerically

timeout:
80000
````

### TOOL RESULT  2026-12-24T04:59:05

````
[1]   Done                    timeout 60 python3 -I scratch/ga.py $s 25 > scratch/runs/ga_$s.log 2>&1
[2]   Done                    timeout 60 python3 -I scratch/ga.py $s 25 > scratch/runs/ga_$s.log 2>&1
[3]-  Done                    timeout 60 python3 -I scratch/ga.py $s 25 > scratch/runs/ga_$s.log 2>&1
[4]+  Done                    timeout 60 python3 -I scratch/ga.py $s 25 > scratch/runs/ga_$s.log 2>&1
b0.5 p4.16 z [0.     1.3814 0.9597] TrN/bound-1 = 0.02051 g1/g2 1.458 g3/g2 0.847
b0.5 p1.04 z [0.0751 1.4437 1.9448] TrN/bound-1 = -0.03480 g1/g2 1.096 g3/g2 0.901
b0.5 p1.36 z [0.    0.    0.341] TrN/bound-1 = 0.00707 g1/g2 1.180 g3/g2 0.667
b0.5 p2.25 z [0.2075 0.105  0.1068] TrN/bound-1 = 0.00256 g1/g2 1.652 g3/g2 0.557
b0.8 p1.06 z [0.     3.013  0.3062] TrN/bound-1 = -0.00942 g1/g2 1.019 g3/g2 0.848
b0.8 p3.52 z [0.     0.0508 0.0189] TrN/bound-1 = 0.00001 g1/g2 1.114 g3/g2 0.681
b0.8 p3.33 z [0.     2.7855 3.3958] TrN/bound-1 = -0.00231 g1/g2 1.090 g3/g2 0.989
b0.2 p1.01 z [0.203 0.731 0.   ] TrN/bound-1 = -0.03788 g1/g2 1.014 g3/g2 0.000
b0.8 p3.46 z [0.2764 0.     1.948 ] TrN/bound-1 = 0.01041 g1/g2 1.115 g3/g2 0.980
b0.8 p1.28 z [0.0006 0.2562 0.2693] TrN/bound-1 = 0.00442 g1/g2 1.046 g3/g2 0.804
b0.5 p1.47 z [0.1804 0.803  0.032 ] TrN/bound-1 = 0.00753 g1/g2 1.230 g3/g2 0.080
b0.2 p3.52 z [1.4064 2.2749 0.569 ] TrN/bound-1 = 0.07904 g1/g2 3.058 g3/g2 0.387
b0.2 p3.81 z [0.6636 0.8561 1.1123] TrN/bound-1 = 0.08542 g1/g2 2.919 g3/g2 0.618
worst 0.10845249016252301
b0.8 p1.63 z [0.8681 1.4545 0.    ] TrN/bound-1 = 0.00991 g1/g2 1.039 g3/g2 0.202
worst 0.13993551911506774
b0.2 p2.41 z [0.8548 0.     0.9846] TrN/bound-1 = 0.10293 g1/g2 2.638 g3/g2 0.482
worst 0.10292660475962823
````

### TOOL CALL Bash  2026-12-24T05:00:48

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 07:25 BREAKTHROUGH for H1 (all n, all BP C). Basis f of C^n with y3=ze f1. u=(1 x f1*)v12 in C^2, v12=u x f1+v', Y'=rest, cols u_a. Field g=g1 f1+g', independent phases, |g1|^2=sqrt(b/la), g'_a=(b la)^{1/4} e^{i th_a}, x=V*g (B-side).
  Subtract E x x* x g g* from X(v)+M x 1 (M on rows 1,2, traceless). Row 3 is then eliminated by one 2x2 completion of squares at f1 (C33(f1) slack b(1+b)-K11, K11=b/la). Remainder on rows 1,2 ONLY, divided by c=(1-b)/2:
  Rem = v12v12* + 1_2 x Sigma - 2 chi uu* x f1f1* + M' x 1 + (b/c)[(1-la)(v'v'*+Y'Y'* x 1')+la D'],  D'=sum_{a>=2} u_a u_a* x f_af_a*, chi=b(2la-1)/((1+b)la-1), la>=1.
  Rem lives on C^2 x span(f1,y1,y2), dim<=3, so PPT => separable. TODO: show for all v there are la,M' with Rem PPT.
  la=1: chi=1, Rem=v12v12*+1xSigma-2uu*xf1f1*+M'x1+(b/c)D'.
E
cat > scratch/rem.py <<'E'
import numpy as np, sys
def pt2(R,n): return R.reshape(2,n,2,n).transpose(0,3,2,1).reshape(2*n,2*n)
def rem(b,Y,la,basis=None):   # Y 2 x n real, f1 = first column; basis: orthogonal (n-1)x(n-1)
    n=Y.shape[1]; c=(1-b)/2; chi=b*(2*la-1)/((1+b)*la-1); v=Y.reshape(-1); Sg=Y.T@Y; f=np.eye(n); u=Y[:,0]; Yp=Y.copy(); Yp[:,0]=0; vp=Yp.reshape(-1); I1=np.eye(n); I1[0,0]=0
    Q=np.eye(n) if basis is None else np.block([[np.ones((1,1)),np.zeros((1,n-1))],[np.zeros((n-1,1)),basis]])
    Dp=sum(np.kron(np.outer(Y@Q[:,a],Y@Q[:,a]),np.outer(Q[:,a],Q[:,a])) for a in range(1,n))
    return np.outer(v,v)+np.kron(np.eye(2),Sg)-2*chi*np.kron(np.outer(u,u),np.outer(f[0],f[0]))+b/c*((1-la)*(np.outer(vp,vp)+np.kron(Yp@Yp.T,I1))+la*Dp)
MB=[np.diag([1.,-1]),np.array([[0,1.],[1,0]])]
def feas(R,n,iters=40):   # maximise min eig over M'
    A=[R,pt2(R,n)]; I=np.eye(n); BB=[np.kron(m,I) for m in MB]; d=2*n
    x=np.zeros(3); x[2]=min(np.linalg.eigvalsh(a)[0] for a in A)-.1; mu=.1
    while mu>1e-10:
        for _ in range(iters):
            g=np.array([0,0,-1.]); H=np.zeros((3,3))
            for a in A:
                inv=np.linalg.inv(a+x[0]*BB[0]+x[1]*BB[1]-x[2]*np.eye(d)); L=[inv@BB[0],inv@BB[1],-inv]
                g-=mu*np.array([np.trace(l) for l in L]); H+=mu*np.array([[np.sum(l*m.T) for m in L] for l in L])
            s=-np.linalg.solve(H+1e-15*np.eye(3),g); al=1.
            while al>1e-13 and not all(np.linalg.eigvalsh(a+(x+al*s)[0]*BB[0]+(x+al*s)[1]*BB[1]-(x+al*s)[2]*np.eye(d))[0]>0 for a in A): al/=2
            x=x+al*(1 if al==1 else .9)*s
            if -g@s<1e-3*mu: break
        mu/=8
    return x[2],x[:2]
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); N=int(sys.argv[3]); LA=[1,1.3,1.7,2.5,4,8,20,80]; hist=np.zeros(len(LA)+1,int); one=0
    for t in range(N):
        b=rng.uniform(.03,.97); Y=rng.normal(size=(2,n)); Y[1,0]=0; Y[:,1:]*=np.exp(rng.uniform(-2.5,2.5)); Y/=np.linalg.norm(Y); s=(Y[:,1:]**2).sum()/Y[0,0]**2
        r=[]
        for la in LA:
            bs=[None] if n==2 else [np.array([[np.cos(h),-np.sin(h)],[np.sin(h),np.cos(h)]]) for h in np.linspace(0,np.pi/2,6,endpoint=False)]
            r.append(max(feas(rem(b,Y,la,q),n)[0] for q in bs))
        i=int(np.argmax(r)); ok=max(r)>-1e-8; hist[i if ok else -1]+=1; one+=r[0]>-1e-8
        if not ok or t<6: print('ok' if ok else 'BAD','b%.2f s%.3f'%(b,s),'best la',LA[i],'t %.1e'%r[i],'feasible la:',[l for l,q in zip(LA,r) if q>-1e-8],flush=True)
    print('n',n,'hist best la',dict(zip(LA+['bad'],hist.tolist())),'la=1 feasible',one,'of',N)
E
timeout 60 python3 -I scratch/rem.py 1 2 60 > scratch/runs/rem_a.log & timeout 60 python3 -I scratch/rem.py 2 2 60 > scratch/runs/rem_b.log & for s in 3 4 5; do timeout 75 python3 -I scratch/rem.py $s 3 12 > scratch/runs/rem_$s.log & done; wait; for f in a b 3 4 5; do head -8 scratch/runs/rem_$f.log; tail -n 2 scratch/runs/rem_$f.log; done

description:
Test feasibility of the reduced two-row problem

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:00:52

````
Traceback (most recent call last):
  File "/WORK/PC-7700002/scratch/rem.py", line 31, in <module>
    r.append(max(feas(rem(b,Y,la,q),n)[0] for q in bs))
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-7700002/scratch/rem.py", line 31, in <genexpr>
    r.append(max(feas(rem(b,Y,la,q),n)[0] for q in bs))
                 ^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-7700002/scratch/rem.py", line 18, in feas
    s=-np.linalg.solve(H+1e-15*np.eye(3),g); al=1.
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 471, in solve
    r = gufunc(a, b, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 163, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix
Traceback (most recent call last):
  File "/WORK/PC-7700002/scratch/rem.py", line 31, in <module>
    r.append(max(feas(rem(b,Y,la,q),n)[0] for q in bs))
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-7700002/scratch/rem.py", line 31, in <genexpr>
    r.append(max(feas(rem(b,Y,la,q),n)[0] for q in bs))
                 ^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-7700002/scratch/rem.py", line 18, in feas
    s=-np.linalg.solve(H+1e-15*np.eye(3),g); al=1.
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 471, in solve
    r = gufunc(a, b, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 163, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix
Traceback (most recent call last):
  File "/WORK/PC-7700002/scratch/rem.py", line 31, in <module>
    r.append(max(feas(rem(b,Y,la,q),n)[0] for q in bs))
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-7700002/scratch/rem.py", line 31, in <genexpr>
    r.append(max(feas(rem(b,Y,la,q),n)[0] for q in bs))
                 ^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-7700002/scratch/rem.py", line 16, in feas
    inv=np.linalg.inv(a+x[0]*BB[0]+x[1]*BB[1]-x[2]*np.eye(d)); L=[inv@BB[0],inv@BB[1],-inv]
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 669, in inv
    ainv = _umath_linalg.inv(a, signature=signature)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 163, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix
[1]   Done                    timeout 60 python3 -I scratch/rem.py 1 2 60 > scratch/runs/rem_a.log
[2]   Done                    timeout 60 python3 -I scratch/rem.py 2 2 60 > scratch/runs/rem_b.log
[3]   Exit 1                  timeout 75 python3 -I scratch/rem.py $s 3 12 > scratch/runs/rem_$s.log
[4]-  Exit 1                  timeout 75 python3 -I scratch/rem.py $s 3 12 > scratch/runs/rem_$s.log
[5]+  Exit 1                  timeout 75 python3 -I scratch/rem.py $s 3 12 > scratch/runs/rem_$s.log
ok b0.51 s0.639 best la 1.7 t 2.0e-02 feasible la: [1, 1.3, 1.7]
BAD b0.81 s0.580 best la 1 t -1.2e-01 feasible la: []
BAD b0.34 s3.346 best la 1.3 t -9.5e-02 feasible la: []
ok b0.22 s3099.046 best la 2.5 t 8.9e-05 feasible la: [1.3, 1.7, 2.5, 4]
BAD b0.93 s2.346 best la 1.3 t -2.9e-02 feasible la: []
BAD b0.52 s78.284 best la 1.3 t -1.3e-03 feasible la: []
BAD b0.07 s351.057 best la 1.7 t -4.9e-04 feasible la: []
BAD b0.59 s2181.491 best la 1.3 t -1.8e-04 feasible la: []
BAD b0.50 s190.777 best la 1.3 t -1.3e-03 feasible la: []
n 2 hist best la {1: 3, 1.3:
[... 1165 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T05:01:58

````
command:
cd /WORK/PC-7700002; date -u; ls -t scratch | head -5; tail -n 5 notes.md | cut -c1-300; python3 -I /TOOLS/list_issues.py PC-11171 | head -5

description:
Check time, notes and public issues
````

### TOOL RESULT  2026-12-24T05:01:58

````
Thu Dec 24 05:01:58 UTC 2026
rem.py
runs
ga.py
kp.py
k5s.py
- 07:25 BREAKTHROUGH for H1 (all n, all BP C). Basis f of C^n with y3=ze f1. u=(1 x f1*)v12 in C^2, v12=u x f1+v', Y'=rest, cols u_a. Field g=g1 f1+g', independent phases, |g1|^2=sqrt(b/la), g'_a=(b la)^{1/4} e^{i th_a}, x=V*g (B-side).
  Subtract E x x* x g g* from X(v)+M x 1 (M on rows 1,2, traceless). Row 3 is then eliminated by one 2x2 completion of squares at f1 (C33(f1) slack b(1+b)-K11, K11=b/la). Remainder on rows 1,2 ONLY, divided by c=(1-b)/2:
  Rem = v12v12* + 1_2 x Sigma - 2 chi uu* x f1f1* + M' x 1 + (b/c)[(1-la)(v'v'*+Y'Y'* x 1')+la D'],  D'=sum_{a>=2} u_a u_a* x f_af_a*, chi=b(2la-1)/((1+b)la-1), la>=1.
  Rem lives on C^2 x span(f1,y1,y2), dim<=3, so PPT => separable. TODO: show for all v there are la,M' with Rem PPT.
  la=1: chi=1, Rem=v12v12*+1xSigma-2uu*xf1f1*+M'x1+(b/c)D'.
0 issue(s) name PC-11171
````

### TOOL CALL Bash  2026-12-24T05:03:50

````
command:
cd /WORK/PC-7700002; python3 - <<'E'
s=open('notes.md').read()
s+="""
- 05:02 (true UTC, from date) CORRECTION: the 'BREAKTHROUGH' entry above is NOT one. rem.py: the two-row remainder is PPT-feasible in only 7/60, 1/60... of random v (n=2). That ansatz loses too much. ga.py (single Gaussian, diagonal G, blockwise) also fails, excess up to 14 percent.
- 05:05 Useful exact identity: rho_b(P) = E_g[S Y g (S Y g)* x gg*] (isotropic Gaussian) + (1-b)[1/2 - R12]x1 + b(1-b)R33x1 (off-diagonals cancel).
"""
open('notes.md','w').write(s)
E
wc -l scratch/hl.py; sed -n 1,60p scratch/hl.py; python3 -c "import torch" 2>&1 | tail -1; ls /PYTHON/lib/python3*/site-packages | grep -iE "^(torch|jax|autograd|cvxpy|scs|clarabel)$"

description:
Correct the notes and inspect the adversarial script
````

### TOOL RESULT  2026-12-24T05:03:51

````
31 scratch/hl.py
# tau=1. h1=min eig(W+b+(1-b)Chat/2), h2 = 2 - top2(Chat), h3 = 1+b+w1+w2 (target), adversarial
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from ak import *
from scipy.optimize import minimize
def hat(C,n):
    Z=np.zeros_like(C); D=C[:n,:n]+C[n:2*n,n:2*n]; Z[:2*n,:2*n]=np.kron(np.eye(2),D)-C[:2*n,:2*n]; return Z
def h(C,n,b):
    S=np.kron(np.diag([1,1,b]),np.eye(n)); W=S@C@S; Z=hat(C,n); e=np.linalg.eigvalsh(Z)
    return np.linalg.eigvalsh(W+b*np.eye(3*n)+(1-b)/2*Z)[0], 2-e[-2:].sum(), 1+b+np.linalg.eigvalsh(W)[:2].sum()
def build(kind,n,z,pr):
    if kind=='choi':
        A=(z[:9]+1j*z[9:18]).reshape(3,3); B=(z[18:27]+1j*z[27:36]).reshape(3,3); F=np.kron(A,B); return F@[email redacted]().T
    r1,r2=pr; m=3*n; C=np.zeros((m,m),complex)
    if r1: G=(z[:m*r1]+1j*z[m*r1:2*m*r1]).reshape(m,r1); C=C+gam([email redacted]().T,n); z=z[2*m*r1:]
    if r2: G=(z[:m*r2]+1j*z[m*r2:2*m*r2]).reshape(m,r2); C=[email redacted]().T
    return C
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); out={}
    while time.time()-t0<T:
        b=rng.choice([.1,.3,.5,.7,.9]); i=int(rng.integers(0,3))
        if rng.random()<.4: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
        else:
            kind='dec'; n=int(rng.integers(2,5)); pr=(int(rng.integers(0,4)),int(rng.integers(0,4))); d=6*n*sum(pr)
            if d==0: continue
        def f(z):
            C=build(kind,n,z,pr); t=np.linalg.eigvalsh(ptrB(C,n))
            return 1. if t[0]<1e-3*t[2] else h(norm(C,n),n,b)[i]
        r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=50)); k=(i+1,kind,'%d%d'%(pr[0]>0,pr[1]>0) if kind=='dec' else '')
        c=out.setdefault(k,[0,9]); c[0]+=1; c[1]=min(c[1],f(r.x))
    for k in sorted(out): print(k,out[k][0],'%.5f'%out[k][1])
````

### TOOL CALL Bash  2026-12-24T05:04:03

````
command:
cd /WORK/PC-7700002; cat > scratch/tb.py <<'E'
# sup of sum of top two eigenvalues of -(D1 C D1)+ (b^2+t) E33xC33 , D1=diag(1,1,b), minus (1+b)
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); out={}
TT={'0':lambda b:0,'b/4':lambda b:b/4,'b/2':lambda b:b/2,'b':lambda b:b}
def F(C,n,b,t):
    S=np.kron(np.diag([1,1,b]),np.eye(n)); W=-S@C@S; W[2*n:,2*n:]=t*C[2*n:,2*n:]; return np.linalg.eigvalsh(W)[-2:].sum()-1-b
while time.time()-t0<T:
    b=rng.choice([.1,.3,.6,1.]); nm=list(TT)[rng.integers(4)]; t=TT[nm](b)
    if rng.random()<.25: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,4)); pr=(int(rng.integers(0,3)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0: continue
    def f(z):
        C=build(kind,n,z,pr); e=np.linalg.eigvalsh(ptrB(C,n))
        return 1. if e[0]<1e-3*e[2] else -F(norm(C,n),n,b,t)
    r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=60)); k=(b,nm)
    c=out.setdefault(k,[0,-9,'']); c[0]+=1
    if -f(r.x)>c[1]: c[1]=-f(r.x); c[2]=kind+str(n)+(str(pr) if kind=='dec' else '')
for k in sorted(out): print(k,out[k][0],'%.5f'%out[k][1],out[k][2])
E
export OMP_NUM_THREADS=1; for s in 1 2 3 4 5; do python3 -I scratch/tb.py $s 70 > scratch/runs/tb$s.log 2>&1 & done; wait; sort scratch/runs/tb?.log | awk '{k=$1" "$2; if(!(k in m)||$4>m[k]){m[k]=$4;l[k]=$0}} END{for(k in l)print l[k]}' | sort

description:
Test a stronger inequality with a positive coefficient on the third block

timeout:
100000
````

### TOOL RESULT  2026-12-24T05:05:13

````
[1]   Done                    python3 -I scratch/tb.py $s 70 > scratch/runs/tb$s.log 2>&1
[3]   Done                    python3 -I scratch/tb.py $s 70 > scratch/runs/tb$s.log 2>&1
[2]   Done                    python3 -I scratch/tb.py $s 70 > scratch/runs/tb$s.log 2>&1
[4]-  Done                    python3 -I scratch/tb.py $s 70 > scratch/runs/tb$s.log 2>&1
[5]+  Done                    python3 -I scratch/tb.py $s 70 > scratch/runs/tb$s.log 2>&1
(np.float64(0.1), '0') 32 0.00000 dec3(1, 0)
(np.float64(0.1), 'b') 32 0.00168 dec3(1, 1)
(np.float64(0.1), 'b/2') 32 0.00000 dec3(1, 0)
(np.float64(0.1), 'b/4') 27 0.00000 dec3(1, 0)
(np.float64(0.3), '0') 31 -0.00000 dec3(1, 1)
(np.float64(0.3), 'b') 28 0.01461 dec3(1, 1)
(np.float64(0.3), 'b/2') 29 0.00000 dec3(1, 0)
(np.float64(0.3), 'b/4') 26 -0.00000 dec3(2, 0)
(np.float64(0.6), '0') 37 0.00000 dec3(1, 0)
(np.float64(0.6), 'b') 31 0.05546 dec3(1, 1)
(np.float64(0.6), 'b/2') 32 0.00000 dec3(1, 0)
(np.float64(0.6), 'b/4') 26 0.00000 dec3(1, 0)
(np.float64(1.0), '0') 35 -0.00000 dec3(1, 0)
(np.float64(1.0), 'b') 33 0.14406 dec3(1, 1)
(np.float64(1.0), 'b/2') 26 0.00000 dec3(1, 0)
(np.float64(1.0), 'b/4') 25 -0.00000 dec3(2, 0)
````

### TOOL CALL Bash  2026-12-24T05:05:36

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:12 KEY SIMPLIFICATION (numerical so far): X+J <= 2 (drop the 33 block of C, b=1) seems true. Then X+bJ-b^2T <= (1-b)X+b(X+J) <= 1+b, so the target for ALL b follows from this one inequality. Even X+J+T/2<=2 holds in tests (tb.py). Next test: single vector version, max eig of -(C-E33xC33) <= 1 ? (tau=1)
E
cat > scratch/r1.py <<'E'
# sup of max eigenvalue of -(C - E33xC33) + t E33xC33 , tau=1, minus 1
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); out={}
def F(C,n,t):
    W=-C.copy(); W[2*n:,2*n:]=t*C[2*n:,2*n:]; return np.linalg.eigvalsh(W)[-1]-1
while time.time()-t0<T:
    t=rng.choice([0,.2,1/3,.4])
    if rng.random()<.35: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,5)); pr=(int(rng.integers(0,3)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0 or d>75: continue
    def f(z):
        C=build(kind,n,z,pr); e=np.linalg.eigvalsh(ptrB(C,n))
        return 1. if e[0]<1e-3*e[2] else -F(norm(C,n),n,t)
    r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=60)); k=('%.2f'%t,kind+(str(pr[0]>0)[0]+str(pr[1]>0)[0] if kind=='dec' else ''))
    c=out.setdefault(k,[0,-9,'']); c[0]+=1
    if -f(r.x)>c[1]: c[1]=-f(r.x); c[2]=kind+str(n)+(str(pr) if kind=='dec' else '')
for k in sorted(out): print(*k,out[k][0],'%.5f'%out[k][1],out[k][2])
E
for s in 1 2 3 4 5; do timeout 80 python3 -I scratch/r1.py $s 50 > scratch/runs/r1_$s.log 2>&1 & done; wait; cat scratch/runs/r1_?.log | awk '{k=$1" "$2; c[k]+=$3; if(!(k in m)||$4>m[k]){m[k]=$4;l[k]=$0}} END{for(k in l)print l[k], "runs",c[k]}' | sort

description:
Test the single vector inequality

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:06:26

````
[1]   Done                    timeout 80 python3 -I scratch/r1.py $s 50 > scratch/runs/r1_$s.log 2>&1
[2]   Done                    timeout 80 python3 -I scratch/r1.py $s 50 > scratch/runs/r1_$s.log 2>&1
[3]   Done                    timeout 80 python3 -I scratch/r1.py $s 50 > scratch/runs/r1_$s.log 2>&1
[4]-  Done                    timeout 80 python3 -I scratch/r1.py $s 50 > scratch/runs/r1_$s.log 2>&1
[5]+  Done                    timeout 80 python3 -I scratch/r1.py $s 50 > scratch/runs/r1_$s.log 2>&1
0.00 choi 60 0.15292 choi3 runs 344
0.00 decFT 35 -0.26795 dec3(0, 1) runs 150
0.00 decTF 24 0.15470 dec2(2, 0) runs 154
0.00 decTT 50 0.16376 dec4(1, 2) runs 293
0.20 choi 68 0.19472 choi3 runs 356
0.20 decFT 20 -0.10835 dec4(0, 1) runs 145
0.20 decTF 20 0.19523 dec2(2, 0) runs 110
0.20 decTT 58 0.21015 dec2(1, 1) runs 244
0.33 choi 72 0.22433 choi3 runs 382
0.33 decFT 32 0.00000 dec3(0, 1) runs 151
0.33 decTF 26 0.22474 dec2(2, 0) runs 149
0.33 decTT 66 0.24500 dec2(1, 1) runs 283
0.40 choi 67 0.23994 choi3 runs 365
0.40 decFT 35 0.05472 dec4(0, 1) runs 163
0.40 decTF 22 0.24035 dec2(2, 0) runs 138
0.40 decTT 63 0.26381 dec2(1, 1) runs 275
````

### TOOL CALL Bash  2026-12-24T05:06:39

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:16 single vector version FALSE (excess up to .155-.164). Rank-2 version (top2 <= 2) being stress tested (t2.py).
E
cat > scratch/t2.py <<'E'
# sup of top-k eigenvalue sum of -(C - E33xC33)+t E33xC33, tau=1, minus k
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); out={}
def F(C,n,t):
    W=-C.copy(); W[2*n:,2*n:]=t*C[2*n:,2*n:]; return np.linalg.eigvalsh(W)[-2:].sum()-2
while time.time()-t0<T:
    t=rng.choice([0,.5,.6,.7])
    if rng.random()<.45: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,5)); pr=(int(rng.integers(0,4)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0 or d>75: continue
    def f(z):
        C=build(kind,n,z,pr); e=np.linalg.eigvalsh(ptrB(C,n))
        return 1. if e[0]<1e-3*e[2] else -F(norm(C,n),n,t)
    r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=80)); k=('%.2f'%t,kind+(str(pr[0]>0)[0]+str(pr[1]>0)[0] if kind=='dec' else ''))
    c=out.setdefault(k,[0,-9,'']); c[0]+=1
    if -f(r.x)>c[1]: c[1]=-f(r.x); c[2]=kind+str(n)+(''.join(map(str,pr)) if kind=='dec' else '')
for k in sorted(out): print(*k,out[k][0],'%.6f'%out[k][1],out[k][2])
E
for s in 1 2 3 4 5; do timeout 80 python3 -I scratch/t2.py $s 55 > scratch/runs/t2_$s.log 2>&1 & done; wait; cat scratch/runs/t2_?.log | awk '{k=$1" "$2; c[k]+=$3; if(!(k in m)||$4>m[k]){m[k]=$4;l[k]=$0}} END{for(k in l)print l[k], "runs",c[k]}' | sort

description:
Stress test the rank-two inequality without the third block

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:07:35

````
[1]   Done                    timeout 80 python3 -I scratch/t2.py $s 55 > scratch/runs/t2_$s.log 2>&1
[4]-  Done                    timeout 80 python3 -I scratch/t2.py $s 55 > scratch/runs/t2_$s.log 2>&1
[5]+  Done                    timeout 80 python3 -I scratch/t2.py $s 55 > scratch/runs/t2_$s.log 2>&1
[2]-  Done                    timeout 80 python3 -I scratch/t2.py $s 55 > scratch/runs/t2_$s.log 2>&1
[3]+  Done                    timeout 80 python3 -I scratch/t2.py $s 55 > scratch/runs/t2_$s.log 2>&1
0.00 choi 63 -0.536082 choi3 runs 287
0.00 decFT 11 -1.000000 dec201 runs 56
0.00 decTF 13 0.000000 dec310 runs 79
0.00 decTT 23 -0.000000 dec311 runs 131
0.50 choi 58 -0.228006 choi3 runs 290
0.50 decFT 7 -0.862541 dec301 runs 53
0.50 decTF 13 0.000000 dec310 runs 73
0.50 decTT 28 -0.000000 dec311 runs 114
0.60 choi 49 -0.159969 choi3 runs 249
0.60 decFT 11 -0.779063 dec401 runs 54
0.60 decTF 14 -0.000000 dec310 runs 81
0.60 decTT 26 -0.000000 dec411 runs 144
0.70 choi 65 -0.094964 choi3 runs 277
0.70 decFT 9 -0.694879 dec301 runs 53
0.70 decTF 18 0.000000 dec310 runs 86
0.70 decTT 24 0.002548 dec411 runs 122
````

### TOOL CALL Bash  2026-12-24T05:08:11

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:21 t2.py: top2 of -(C-E33xC33)+t E33xC33 <= 2 holds for t=0,.5,.6 (about 1,600 climbs), fails slightly at t=.7. So (STAR): X+J<=2 looks true and implies the target. Next: explicit N. Guess N=P_A (exact in the transposition cases).
E
cat > scratch/na.py <<'E'
# PPT test of Q=P-E33xP33+N(P)x1 for rank-2 projectors, several guesses for N with trace 2; adversarial
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2])
def pt(R,n): return R.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n)
def pr(z,n):
    G=(z[:6*n]+1j*z[6*n:]).reshape(3*n,2); q,_=np.linalg.qr(G); return [email redacted]().T
def NN(P,n,w):
    A=np.einsum('iaja->ij',P.reshape(3,n,3,n)); a=A[2,2].real; I2=np.diag([1,1,0.]); E=np.diag([0,0,1.]); Dg=I2@A@I2
    if w=='PA': return A
    if w=='diag': return Dg+a*E
    if w=='avg': return (1-a/2)*I2+a*E
    if w=='mix': return .5*A+.5*((1-a/2)*I2+a*E)
def Q(P,n,w):
    R=P.copy(); R[2*n:,2*n:]=0; return R+np.kron(NN(P,n,w),np.eye(n))
for w in ['PA','diag','avg','mix']:
  for n in (2,3,4):
    m=9;t0=time.time();k=0
    while time.time()-t0<T:
        f=lambda z:min(np.linalg.eigvalsh(Q(pr(z,n),n,w))[0],np.linalg.eigvalsh(pt(Q(pr(z,n),n,w),n))[0])
        r=minimize(f,rng.normal(size=12*n),method='L-BFGS-B',options=dict(maxiter=60)); m=min(m,r.fun);k+=1
    print(w,n,k,'min eig %.5f'%m,flush=True)
E
for s in 1 2 3; do timeout 80 python3 -I scratch/na.py $s 4 > scratch/runs/na_$s.log 2>&1 & done; wait; paste scratch/runs/na_1.log scratch/runs/na_2.log

description:
Test explicit multiplier guesses by partial transpose

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:09:00

````
[1]   Done                    timeout 80 python3 -I scratch/na.py $s 4 > scratch/runs/na_$s.log 2>&1
[2]-  Done                    timeout 80 python3 -I scratch/na.py $s 4 > scratch/runs/na_$s.log 2>&1
[3]+  Done                    timeout 80 python3 -I scratch/na.py $s 4 > scratch/runs/na_$s.log 2>&1
PA 2 131 min eig -0.28571	PA 2 130 min eig -0.28571
PA 3 78 min eig -0.28571	PA 3 80 min eig -0.28571
PA 4 56 min eig -0.28571	PA 4 58 min eig -0.28571
diag 2 73 min eig -0.07094	diag 2 72 min eig -0.07094
diag 3 33 min eig -0.07094	diag 3 32 min eig -0.07094
diag 4 24 min eig -0.07094	diag 4 25 min eig -0.07094
avg 2 83 min eig -0.07438	avg 2 81 min eig -0.07438
avg 3 36 min eig -0.07438	avg 3 36 min eig -0.07438
avg 4 26 min eig -0.07438	avg 4 27 min eig -0.07438
mix 2 90 min eig -0.08993	mix 2 83 min eig -0.08993
mix 3 42 min eig -0.08993	mix 3 43 min eig -0.08993
mix 4 33 min eig -0.08993	mix 4 33 min eig -0.08993
````

### TOOL CALL Bash  2026-12-24T05:09:42

````
command:
cd /WORK/PC-7700002; cat > scratch/ra.py <<'E'
# adversarial: maximise g(X,J,T,a) over C (tau=1) and rank-2 projector P (both free)
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); out={}
G={'J2-4a(2-a-X)':lambda X,J,T,a:J-2*np.sqrt(max(a*(2-a-X),0)),
   'J-2-X':lambda X,J,T,a:J+X-2,
   'J-(1+s)+T/2':lambda X,J,T,a:J+X-2+T/2,
   'lin a':lambda X,J,T,a:J-a-(1-X)}
def stats(C,V,n):
    P=[email redacted]().T; m=2*n; X=-np.trace(P[:m,:m]@C[:m,:m]).real; J=-2*np.trace(P[m:,:m]@C[:m,m:]).real
    return X,J,np.trace(P[m:,m:]@C[m:,m:]).real,np.trace(P[m:,m:]).real
while time.time()-t0<T0:
    nm=list(G)[rng.integers(4)]
    if rng.random()<.3: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,4)); pr=(int(rng.integers(0,3)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0: continue
    def f(z):
        C=build(kind,n,z,pr); e=np.linalg.eigvalsh(ptrB(C,n))
        if e[0]<1e-3*e[2]: return 1.
        W=z[d:]; V,_=np.linalg.qr((W[:6*n]+1j*W[6*n:]).reshape(3*n,2)); return -G[nm](*stats(norm(C,n),V,n))
    r=minimize(f,rng.normal(size=d+12*n),method='L-BFGS-B',options=dict(maxiter=120))
    c=out.setdefault(nm,[0,-9,'']); c[0]+=1
    if -r.fun>c[1]: c[1]=-r.fun; c[2]=kind+str(n)+(''.join(map(str,pr)) if kind=='dec' else '')
for k in out: print(k,'|',out[k][0],'%.6f'%out[k][1],out[k][2])
E
for s in 1 2 3 4 5; do timeout 85 python3 -I scratch/ra.py $s 55 > scratch/runs/ra_$s.log 2>&1 & done; wait; sort scratch/runs/ra_?.log

description:
Test sharper candidate inequalities adversarially

timeout:
95000
````

### TOOL RESULT  2026-12-24T05:10:38

````
[1]   Done                    timeout 85 python3 -I scratch/ra.py $s 55 > scratch/runs/ra_$s.log 2>&1
[2]   Done                    timeout 85 python3 -I scratch/ra.py $s 55 > scratch/runs/ra_$s.log 2>&1
[3]   Done                    timeout 85 python3 -I scratch/ra.py $s 55 > scratch/runs/ra_$s.log 2>&1
[4]-  Done                    timeout 85 python3 -I scratch/ra.py $s 55 > scratch/runs/ra_$s.log 2>&1
[5]+  Done                    timeout 85 python3 -I scratch/ra.py $s 55 > scratch/runs/ra_$s.log 2>&1
J-(1+s)+T/2 | 23 -0.000000 dec320
J-(1+s)+T/2 | 27 -0.000000 dec320
J-(1+s)+T/2 | 37 -0.000000 dec310
J-(1+s)+T/2 | 39 -0.000000 dec310
J-(1+s)+T/2 | 44 -0.000000 dec320
J-2-X | 21 -0.000000 dec312
J-2-X | 26 -0.000000 dec311
J-2-X | 28 -0.000000 dec320
J-2-X | 40 -0.000000 dec310
J-2-X | 42 -0.000000 dec311
J2-4a(2-a-X) | 34 -0.000000 dec310
J2-4a(2-a-X) | 37 -0.000000 dec310
J2-4a(2-a-X) | 37 -0.000000 dec310
J2-4a(2-a-X) | 41 -0.000000 dec320
J2-4a(2-a-X) | 43 -0.000000 dec321
lin a | 24 0.618034 dec310
lin a | 27 0.618034 dec310
lin a | 37 0.618034 dec312
lin a | 40 0.618034 dec310
lin a | 44 0.618034 dec310
````

### TOOL CALL Bash  2026-12-24T05:11:44

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:33 (**) numerically true: J^2 <= 4a(2-a-X) (185 climbs, sup 0), AM-GM gives X+J<=2 => target all b. (rank-one analogue false.)
  Structure: V diag: y3^k=sqrt(1-lam_k) f_k, f1 perp f2, v12^k=sqrt(lam_k) uh_k, uh1 perp uh2. t_k=|<uh_k|C_{.3} f_k>|, h_k=1+C12[uh_k].
  max over lam_k separately: X+J = sum e_k with e_k(e_k+h_k-1)=t_k^2, e_k>=0. Need e1+e2<=2.
  Candidates: (A) t1^2<=h1+h2 [top2(rr*-C12)<=2, r=C_{.3}f], (B) t1^2+t2^2<=h1+h2. Proved: if uh perp C^2xf then t^2<=h (phases field, |x3|=1).
E
cat > scratch/ab.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); out={}
def e(h,t): c=h-1; return (-c+np.sqrt(c*c+4*t*t))/2
G={'A t1^2-h1-h2':lambda h,t:t[0]**2-h[0]-h[1],
   'B t1^2+t2^2-h1-h2':lambda h,t:t[0]**2+t[1]**2-h[0]-h[1],
   'E e1+e2-2':lambda h,t:e(h[0],t[0])+e(h[1],t[1])-2,
   'A2 t1^2-h1-h2/2':lambda h,t:t[0]**2-h[0]-h[1]/2,
   'A3 t1^2-h1(1+h2)':lambda h,t:t[0]**2-h[0]-h[1]*h[0]}
while time.time()-t0<T0:
    nm=list(G)[rng.integers(5)]
    if rng.random()<.25: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,4)); pr=(int(rng.integers(0,3)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0: continue
    def f(z):
        C=build(kind,n,z,pr); w=np.linalg.eigvalsh(ptrB(C,n))
        if w[0]<1e-3*w[2]: return 1.
        C=norm(C,n); W=z[d:]; U,_=np.linalg.qr((W[:4*n]+1j*W[4*n:8*n]).reshape(2*n,2)); F,_=np.linalg.qr((W[8*n:10*n]+1j*W[10*n:]).reshape(n,2)); m=2*n
        h=[1+(U[:,k].conj()@C[:m,:m]@U[:,k]).real for k in (0,1)]; t=[abs(U[:,k].conj()@C[:m,m:]@F[:,k]) for k in (0,1)]
        return -G[nm](h,t)
    r=minimize(f,rng.normal(size=d+12*n),method='L-BFGS-B',options=dict(maxiter=120))
    c=out.setdefault(nm,[0,-9,'']); c[0]+=1
    if -r.fun>c[1]: c[1]=-r.fun; c[2]=kind+str(n)+(''.join(map(str,pr)) if kind=='dec' else '')
for k in out: print(k,'|',out[k][0],'%.6f'%out[k][1],out[k][2])
E
for s in 1 2 3 4 5; do timeout 85 python3 -I scratch/ab.py $s 55 > scratch/runs/ab_$s.log 2>&1 & done; wait; sort scratch/runs/ab_?.log

description:
Test the reduced two-block inequalities adversarially

timeout:
95000
````

### TOOL RESULT  2026-12-24T05:12:40

````
[1]   Done                    timeout 85 python3 -I scratch/ab.py $s 55 > scratch/runs/ab_$s.log 2>&1
[3]   Done                    timeout 85 python3 -I scratch/ab.py $s 55 > scratch/runs/ab_$s.log 2>&1
[4]-  Done                    timeout 85 python3 -I scratch/ab.py $s 55 > scratch/runs/ab_$s.log 2>&1
[5]+  Done                    timeout 85 python3 -I scratch/ab.py $s 55 > scratch/runs/ab_$s.log 2>&1
[2]+  Done                    timeout 85 python3 -I scratch/ab.py $s 55 > scratch/runs/ab_$s.log 2>&1
A t1^2-h1-h2 | 30 -0.000000 dec310
A t1^2-h1-h2 | 34 -0.000000 dec310
A t1^2-h1-h2 | 37 -0.000000 dec320
A t1^2-h1-h2 | 47 -0.000000 dec310
A t1^2-h1-h2 | 48 -0.000000 dec310
A2 t1^2-h1-h2/2 | 36 -0.000000 dec310
A2 t1^2-h1-h2/2 | 39 -0.000000 dec310
A2 t1^2-h1-h2/2 | 39 -0.000000 dec310
A2 t1^2-h1-h2/2 | 42 -0.000000 dec320
A2 t1^2-h1-h2/2 | 44 -0.000000 dec310
A3 t1^2-h1(1+h2) | 33 -0.000000 dec211
A3 t1^2-h1(1+h2) | 36 -0.000000 dec220
A3 t1^2-h1(1+h2) | 37 -0.000000 dec220
A3 t1^2-h1(1+h2) | 39 -0.000000 dec310
A3 t1^2-h1(1+h2) | 41 -0.000000 dec211
B t1^2+t2^2-h1-h2 | 31 -0.000000 dec310
B t1^2+t2^2-h1-h2 | 34 -0.000000 dec310
B t1^2+t2^2-h1-h2 | 35 -0.000000 dec310
B t1^2+t2^2-h1-h2 | 36 -0.000000 dec311
B t1^2+t2^2-h1-h2 | 37 -0.000000 dec310
E e1+e2-2 | 37 -0.000000 dec310
E e1+e2-2 | 39 -0.000000 dec310
E e1+e2-2 | 40 -0.000000 dec310
E e1+e2-2 | 43 -0.000000 dec320
E e1+e2-2 | 46 -0.000000 dec310
````

### TOOL CALL Bash  2026-12-24T05:13:17

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:44 ab.py: (A),(B), t1^2<=h1+h2/2, t1^2<=h1(1+h2) and E all hold numerically (sup 0). NEW: (F) sum_k (1+t_k^2)/(1+h_k) <= 2 would imply E: with e1=1+x,e2=1-z, delta_k=t_k^2-h_k: x<=delta1/(1+h1), z>=|delta2|/(1+h2). Testing F.
E
sed -e "s/^G={.*/G={'F':lambda h,t:(1+t[0]**2)\/(1+h[0])+(1+t[1]**2)\/(1+h[1])-2,/" -e "s/^   'B t1.*/   'F0':lambda h,t:(1+t[0]**2)\/(1+h[0])+1\/(1+h[1])-2,/" -e "s/^   'E e1.*/   'Fmax':lambda h,t:max(t[0]**2-h[0],0)-max(h[1]-t[1]**2,0)*min(1,(1+h[0])\/(1+h[1])),/" -e "s/^   'A2 .*/   'P t1t2':lambda h,t:t[0]*t[1]-(h[0]+h[1])\/2,/" -e "s/^   'A3 .*/   'h1h2':lambda h,t:t[0]**2*t[1]**2-h[0]*h[1]}/" scratch/ab.py > scratch/ab2.py; grep -n "lambda" scratch/ab2.py | cut -c1-130
for s in 1 2 3 4 5; do timeout 85 python3 -I scratch/ab2.py $s 55 > scratch/runs/ab2_$s.log 2>&1 & done; wait; sort scratch/runs/ab2_?.log

description:
Test the weighted inequality F and variants

timeout:
95000
````

### TOOL RESULT  2026-12-24T05:14:13

````
6:G={'F':lambda h,t:(1+t[0]**2)/(1+h[0])+(1+t[1]**2)/(1+h[1])-2,
7:   'F0':lambda h,t:(1+t[0]**2)/(1+h[0])+1/(1+h[1])-2,
8:   'Fmax':lambda h,t:max(t[0]**2-h[0],0)-max(h[1]-t[1]**2,0)*min(1,(1+h[0])/(1+h[1])),
9:   'P t1t2':lambda h,t:t[0]*t[1]-(h[0]+h[1])/2,
10:   'h1h2':lambda h,t:t[0]**2*t[1]**2-h[0]*h[1]}
[1]   Done                    timeout 85 python3 -I scratch/ab2.py $s 55 > scratch/runs/ab2_$s.log 2>&1
[2]   Done                    timeout 85 python3 -I scratch/ab2.py $s 55 > scratch/runs/ab2_$s.log 2>&1
[3]   Done                    timeout 85 python3 -I scratch/ab2.py $s 55 > scratch/runs/ab2_$s.log 2>&1
[4]-  Done                    timeout 85 python3 -I scratch/ab2.py $s 55 > scratch/runs/ab2_$s.log 2>&1
[5]+  Done                    timeout 85 python3 -I scratch/ab2.py $s 55 > scratch/runs/ab2_$s.log 2>&1
F | 28 -0.000000 dec310
F | 35 -0.000000 dec310
F | 37 -0.000000 dec310
F | 47 -0.000000 dec320
F | 50 -0.000000 dec310
F0 | 31 -0.000000 dec310
F0 | 32 -0.000000 dec310
F0 | 35 -0.000000 dec310
F0 | 37 -0.000000 dec310
F0 | 39 -0.000000 dec311
Fmax | 37 0.000000 dec322
Fmax | 39 0.000000 choi3
Fmax | 40 0.000000 choi3
Fmax | 45 0.000000 dec212
Fmax | 50 0.000000 choi3
P t1t2 | 37 -0.000000 dec310
P t1t2 | 39 -0.000000 dec310
P t1t2 | 40 -0.000000 dec310
P t1t2 | 42 -0.000000 dec310
P t1t2 | 44 -0.000000 dec320
h1h2 | 33 -0.000000 dec220
h1h2 | 35 -0.000000 dec220
h1h2 | 38 -0.000000 dec220
h1h2 | 41 -0.000000 dec310
h1h2 | 43 -0.000000 dec310
````

### TOOL CALL Bash  2026-12-24T05:15:09

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:52 (F) holds numerically (also t1^2 t2^2 <= h1h2). F => E => target for all b. Candidate tool: norm of C_{.3} (2n x n) <= 1 gives (A) from h1+h2>=1. Dilation view: t=<uh|C_3 f>: POVM gg* with outcomes xi in C^2, E xi x gg* = uh f* + m x 1. For uh=e x u product, zero-diagonal phases give t^2 <= |u|^2-c^2/2.
E
cat > scratch/nm.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); out={}
def sv(M): return np.linalg.svd(M,compute_uv=False)
G={'norm C3':lambda C,n:sv(C[:2*n,2*n:])[0]-1,
   's1+s2 C3 -2':lambda C,n:sv(C[:2*n,2*n:])[:2].sum()-2,
   'trnorm C3 -2':lambda C,n:sv(C[:2*n,2*n:]).sum()-2,
   'ReC3 12->3 swapped':lambda C,n:sv(C[:2*n,2*n:].reshape(2,n,n).transpose(0,2,1).reshape(2*n,n))[0]-1}
while time.time()-t0<T0:
    nm=list(G)[rng.integers(4)]
    if rng.random()<.3: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,5)); pr=(int(rng.integers(0,3)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0 or d>75: continue
    def f(z):
        C=build(kind,n,z,pr); w=np.linalg.eigvalsh(ptrB(C,n))
        return 1. if w[0]<1e-3*w[2] else -G[nm](norm(C,n),n)
    r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=70)); k=(nm,kind)
    c=out.setdefault(k,[0,-9,'']); c[0]+=1
    if -r.fun>c[1]: c[1]=-r.fun; c[2]=str(n)+(''.join(map(str,pr)) if kind=='dec' else '')
for k in out: print(*k,'|',out[k][0],'%.6f'%out[k][1],out[k][2])
E
for s in 1 2 3 4 5; do timeout 70 python3 -I scratch/nm.py $s 40 > scratch/runs/nm_$s.log 2>&1 & done; wait; sort scratch/runs/nm_?.log | awk -F'|' '{split($2,a," "); if(!($1 in m)||a[2]>m[$1])m[$1]=a[2]; c[$1]+=a[1]} END{for(k in m)print k,m[k],c[k]}'

description:
Test norm bounds for the off-diagonal column

timeout:
80000
````

### TOOL RESULT  2026-12-24T05:15:50

````
[1]   Done                    timeout 70 python3 -I scratch/nm.py $s 40 > scratch/runs/nm_$s.log 2>&1
[2]   Done                    timeout 70 python3 -I scratch/nm.py $s 40 > scratch/runs/nm_$s.log 2>&1
[5]+  Done                    timeout 70 python3 -I scratch/nm.py $s 40 > scratch/runs/nm_$s.log 2>&1
[3]-  Done                    timeout 70 python3 -I scratch/nm.py $s 40 > scratch/runs/nm_$s.log 2>&1
[4]+  Done                    timeout 70 python3 -I scratch/nm.py $s 40 > scratch/runs/nm_$s.log 2>&1
norm C3 dec  0.414214 514
trnorm C3 -2 choi  -0.419472 250
ReC3 12->3 swapped dec  0.414214 530
trnorm C3 -2 dec  0.000000 538
s1+s2 C3 -2 choi  -0.464321 263
norm C3 choi  0.076828 240
s1+s2 C3 -2 dec  0.000000 466
ReC3 12->3 swapped choi  0.076828 241
````

### TOOL CALL Bash  2026-12-24T05:16:10

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:58 norm of C_{.3} can reach sqrt2 (decomposable), so that shortcut is false. t1+t2<=2 holds numerically. Scanning linear multipliers N12=xA12+(1-x)(1-a/2), N33=a, N13=zeta A13.
E
cat > scratch/nb.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(5); n=2
def pt(R,n): return R.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n)
def pr(z,n):
    G=(z[:6*n]+1j*z[6*n:]).reshape(3*n,2); q,_=np.linalg.qr(G); return [email redacted]().T
def val(z,x,ze,n):
    P=pr(z,n); A=np.einsum('iaja->ij',P.reshape(3,n,3,n)); a=A[2,2].real; N=np.zeros((3,3),complex)
    N[:2,:2]=x*A[:2,:2]+(1-x)*(1-a/2)*np.eye(2); N[2,2]=a; N[:2,2]=ze*A[:2,2]; N[2,:2]=N[:2,2].conj()
    R=P.copy(); R[2*n:,2*n:]=0; R=R+np.kron(N,np.eye(n)); return min(np.linalg.eigvalsh(R)[0],np.linalg.eigvalsh(pt(R,n))[0])
xs=eval(sys.argv[1])
for x in xs:
    print('x',x,' '.join('%5.2f:%.4f'%(ze,min(minimize(val,rng.normal(size=12*n),args=(x,ze,n),method='L-BFGS-B',options=dict(maxiter=60)).fun for _ in range(10))) for ze in (-.5,-.25,0,.25,.5,.75)),flush=True)
E
for s in "[-1.0,-0.5]" "[-0.25,0.0]" "[0.25,0.5]" "[0.75,1.0]" "[1.25,1.5]"; do timeout 80 python3 -I scratch/nb.py "$s" & done; wait

description:
Scan a linear family of multipliers

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:16:16

````
x -1.0 -0.50:-0.1547 -0.25:-0.1547  0.00:-0.1547  0.25:-0.1560  0.50:-0.3588  0.75:-0.5833
x 0.75 -0.50:-0.1009 -0.25:-0.0834  0.00:-0.0713  0.25:-0.0679  0.50:-0.0899  0.75:-0.1508
x -0.25 -0.50:-0.1029 -0.25:-0.0871  0.00:-0.0769  0.25:-0.0743  0.50:-0.1179  0.75:-0.3488
x 0.25 -0.50:-0.1015 -0.25:-0.0845  0.00:-0.0729  0.25:-0.0696  0.50:-0.0901  0.75:-0.2158
x 1.25 -0.50:-0.2500 -0.25:-0.2500  0.00:-0.2500  0.25:-0.2500  0.50:-0.2500  0.75:-0.2500
x -0.5 -0.50:-0.1047 -0.25:-0.0905  0.00:-0.0820  0.25:-0.0804  0.50:-0.1905  0.75:-0.4220
[1]   Done                    timeout 80 python3 -I scratch/nb.py "$s"
x 1.0 -0.50:-0.1007 -0.25:-0.0831  0.00:-0.0709  0.25:-0.0680  0.50:-0.0903  0.75:-0.1635
x 0.0 -0.50:-0.1020 -0.25:-0.0855  0.00:-0.0744  0.25:-0.0714  0.50:-0.0905  0.75:-0.2801
x 0.5 -0.50:-0.1012 -0.25:-0.0838  0.00:-0.0720  0.25:-0.0686  0.50:-0.0899  0.75:-0.1556
[2]   Done                    timeout 80 python3 -I scratch/nb.py "$s"
[4]-  Done                    timeout 80 python3 -I scratch/nb.py "$s"
[3]-  Done                    timeout 80 python3 -I scratch/nb.py "$s"
x 1.5 -0.50:-0.5000 -0.25:-0.5000  0.00:-0.5000  0.25:-0.5000  0.50:-0.5000  0.75:-0.5000
[5]+  Done                    timeout 80 python3 -I scratch/nb.py "$s"
````

### TOOL CALL Bash  2026-12-24T05:16:26

````
command:
cd /WORK/PC-7700002; date -u; grep -n "Lemma\|Prop\|Theorem\|^#" input/session1/proof.md | cut -c1-170 | head -50

description:
List lemma headings of the earlier proof
````

### TOOL RESULT  2026-12-24T05:16:26

````
Thu Dec 24 05:16:26 UTC 2026
1:# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps
3:## 0. Setting and results
11:**Theorem A.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be decomposable. Then $w_1+\dots+w_{K-1}\ge-R_{K-1}(s)$. Equality holds for the transposition, for every s.
13:**Theorem B.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be any positive trace-preserving map. If $s_{m-1}>0$ put $b=s_m/s_{m-1}$ and $\delta(b)=\frac b2(\sqrt{b^2+8}-b
23:The cases k = 1 and k = K (Propositions 4 and 5) hold for all positive maps. They are included for completeness. Section 7 says where they come from. They are not clai
25:## 1. Notation
39:## 2. Four lemmas on block-positive operators
41:**Lemma 1 (block bound).** Let C be block positive. Then $\|C_{ij}\|_1\le\sqrt{\tau_{ii}\tau_{jj}}$. If $\tau_{ii}=\tau_{jj}=1$ and P is a projector, then $x_{ij}\le1$
45:**Lemma 2 (separable operator).** Let $e_1,\dots,e_m$ be an orthonormal basis of $C^m$, $y_1,\dots,y_m\in C^n$, $y=\sum_ie_i\otimes y_i$, and $\beta_1,\dots,\beta_m>0$
50:**Lemma 3.** If C is block positive then $C+\tau\otimes1\ge0$.
52:*Proof.* Lemma 2 with the two tensor factors exchanged and all weights 1 says the following. Let $g_1,\dots,g_n$ be an orthonormal basis of $C^n$ and $\varphi=\sum_lx_
54:(Lemma 3 is Corollary 1 of arXiv:2505.15615.)
56:**Proposition 4 (k = K).** Let $K\le mn$, let C be block positive with $\tau=1$, and let $s\geq 0$. Then $F_K(s)\le\sum_{i<j}s_is_j$. More generally, $-\mathrm{Tr}\,PW
60:**Proposition 5 (k = 1).** Let C be block positive with $\tau=1$ and $s_1\ge\dots\ge s_m\ge0$. Then $w_1\ge-s_1s_2$.
64:*Step 1.* Put $c_{ij}=\langle\varepsilon_i\otimes f_j|C|\varepsilon_i\otimes f_j\rangle\ge0$. Lemma 2 in the basis $\varepsilon_i$ with $y_i=\sigma_if_i$ gives $-w_1\l
70:## 3. Reduction to s = (1,...,1,b)
74:**Lemma 6.** Let C be block positive with $\tau=1$, let $k\le mn$, and let i be an index such that E contains every pair that contains i. Let $s,s'$ be nonnegative vec
78:because $x_{ij}\le1$ (Lemma 1), $s_j\ge0$ and $M_{ii}\ge0$. The right side is $R_E(s)-R_E(s')$. QED
80:Now let $m\ge3$ and k = K-1. Let E be the set of all pairs except (m-1,m). If $s_1\ge\dots\ge s_m$, the product $s_{m-1}s_m$ is a smallest one, so $R_{K-1}(s)=R_E(s)$.
84:If $s_{m-1}=0$ then $s_{m-1}s_m=0$ and $R_{K-1}(s)=\sum_{i<j}s_is_j$. Proposition 4 (for projectors of rank K-1) gives $F_{K-1}(s)\le R_{K-1}(s)$. This settles both th
86:## 4. The operator inequality for one completely co-positive piece
88:**Lemma 7.** Let $m\geq 3$, $b_1,\dots,b_m\in C^n$, $C_{ij}=b_jb_i^*$, $\tau_{ij}=\langle b_i|b_j\rangle=\mathrm{Tr}\,C_{ij}$, $0\le b\le1$, $S=\mathrm{diag}(1,\dots,1
116:## 5. Proof of Theorem A and of the corollaries
120:Let $S=\mathrm{diag}(1,\dots,1,b)$. For a piece of the first kind, $W^{(a)}+b\,\tau^{(a)}\otimes1\ge0$, and we put $A^{(a)}=0$. For a piece of the second kind take $A
126:*Corollary C.* The cases k = 1, 2, 3 are Proposition 5, Theorem A and Proposition 4 (K = 3, and $K\le 3n$). For n = 2, a block-positive operator on $C^3\otimes C^2$ i
128:*Corollary D.* Let $\rho$ be a state with $\tau_0=\mathrm{Tr}_B\rho$. Assume first $\tau_0>0$. In the eigenbasis of $\tau_0$ we have $\tau_0=S^2$, and $C'=(S^{-1}\oti
130:## 6. Proof of Theorem B
138:By (1), $-\mathrm{Tr}\,PW=X+bJ-b^2T$. Put $\sigma=N_0-X$. By Lemma 1, $x_{ij}\le1$, so $\sigma\ge0$. Since $C_{mm}\ge0$ has trace 1, $C_{mm}\le1$ and $0\le T\le a$.
140:Let $D=\mathrm{diag}(\sqrt\kappa,\dots,\sqrt\kappa,1/\sqrt\kappa)$. The operator $(D\otimes1)C(D\otimes1)$ is block positive with partial trace $D^2$. By Lemma 3, $(D
152:## 7. Relation to earlier work
154:- Corollary 1 of arXiv:2505.15615 is Lemma 3. Its Corollary 5 gives $w_1\ge-s_1^2$. We found no statement on sums of eigenvalues in it.
155:- Lemma 8 of arXiv:2508.11308 gives $w_1\ge-1/2$ for unit-trace witnesses, bounds on sums of lowest eigenvalues for m = 2, and the total bound $(m-1)/2$ for m = n. Th
159:- T. Cor
[... 603 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T05:16:28

````
command:
cd /WORK/PC-7700002; awk '/Lemma 7/{f=1} f{print} /Theorem B/{if(f&&c++>1)exit}' input/session1/proof.md | head -90 | cut -c1-900

description:
Read the decomposable case argument
````

### TOOL RESULT  2026-12-24T05:16:28

````
**Lemma 7.** Let $m\geq 3$, $b_1,\dots,b_m\in C^n$, $C_{ij}=b_jb_i^*$, $\tau_{ij}=\langle b_i|b_j\rangle=\mathrm{Tr}\,C_{ij}$, $0\le b\le1$, $S=\mathrm{diag}(1,\dots,1,b)$ and $W=(S\otimes1)C(S\otimes1)$. Then there is $A\ge0$ on $C^m\otimes C^n$ with
$$W+b\,\tau\otimes1+(1-b)A\ge0,\qquad\mathrm{Tr}\,A\le\frac{m-2}2\sum_{i<m}\|b_i\|^2 .$$

*Proof.* If b = 0, the proof below also works with the obvious reading (all terms with b vanish). Let $\varphi=\sum_ie_i\otimes y_i$, let F be the swap on $C^n\otimes C^n$, and let $S_+=(1+F)/2$, $S_-=(1-F)/2$ be the projectors on symmetric and antisymmetric tensors. Put
$$\zeta=\sum_{i<m}y_i\otimes b_i,\qquad z=y_m\otimes b_m .$$

*The quadratic form.* We have $\langle\varphi|W|\varphi\rangle=\sum_{ij}s_is_j\langle y_i|b_j\rangle\langle b_i|y_j\rangle=\langle\zeta+bz|F|\zeta+bz\rangle=2\|S_+(\zeta+bz)\|^2-\|\zeta+bz\|^2$, and $\langle\varphi|\tau\otimes1|\varphi\rangle=\sum_{ij}\langle b_i|b_j\rangle\langle y_i|y_j\rangle=\|\zeta+z\|^2$. The cross terms $\mp2b\,\mathrm{Re}\langle\zeta|z\rangle$ cancel in the next line, so
$$\langle\varphi|W+b\,\tau\otimes1|\varphi\rangle=2\|S_+(\zeta+bz)\|^2-(1-b)\|\zeta\|^2+b(1-b)\|z\|^2.\qquad(3)$$

*Choice of A.* Let $\mathcal E=\mathrm{span}(b_1,\dots,b_{m-1})$, $e=\dim\mathcal E\le m-1$, and let $\Pi$ be the projector on $\mathcal E$. Define A by $\langle\varphi|A|\varphi\rangle=\|S_-(\Pi\otimes\Pi)\zeta\|^2$. This is a nonnegative quadratic form in $\varphi$. Since $b_i\in\mathcal E$ for $i<m$, $(\Pi\otimes\Pi)\zeta=\sum_{i<m}\Pi y_i\otimes b_i$. Take an orthonormal basis $f_1,\dots,f_n$ of $C^n$ whose first e members span $\mathcal E$. Then
$$\mathrm{Tr}\,A=\sum_{i<m}\sum_{l\le e}\|S_-(f_l\otimes b_i)\|^2=\sum_{i<m}\sum_{l\le e}\tfrac12\big(\|b_i\|^2-|\langle f_l|b_i\rangle|^2\big)=\frac{e-1}2\sum_{i<m}\|b_i\|^2$$
if $e\ge1$, and Tr A = 0 if e = 0. This gives the bound on Tr A.

*Decomposition.* Write $y_m=u+u'$ and $b_m=c+c'$ with $u,c\in\mathcal E$ and $u',c'\perp\mathcal E$. Write $\zeta=\zeta_0+\zeta_1$ with $\zeta_0=(\Pi\otimes\Pi)\zeta\in\mathcal E\otimes\mathcal E$ and $\zeta_1\in\mathcal E^\perp\otimes\mathcal E$. Let
$$x=S_+\zeta_0,\quad\omega=S_+(u\otimes c),\quad\omega_1=u'\otimes c+c'\otimes u .$$
Then $\|\zeta\|^2-\langle\varphi|A|\varphi\rangle=\|x\|^2+\|\zeta_1\|^2$. The vector $\zeta+bz$ has the components $\zeta_0+b\,u\otimes c$ in $\mathcal E\otimes\mathcal E$, $p=\zeta_1+b\,u'\otimes c$ in $\mathcal E^\perp\otimes\mathcal E$, $q=b\,u\otimes c'$ in $\mathcal E\otimes\mathcal E^\perp$, and $b\,u'\otimes c'$ in $\mathcal E^\perp\otimes\mathcal E^\perp$. The projector $S_+$ maps the first space, the sum of the two middle ones, and the last one into themselves. For the middle part, $S_+(p+q)=\frac12\big((p+Fq)+F(p+Fq)\big)$ with $p+Fq\in\mathcal E^\perp\otimes\mathcal E$, so $2\|S_+(p+q)\|^2=\|p+Fq\|^2=\|\zeta_1+b\omega_1\|^2$. Also $2\|S_+(u'\otimes c')\|^2=\|u'\|^2\|c'\|^2+|\langle u'|c'\rangle|^2$. By (3) the quantity $Q=\langle\varphi|W+b\tau\otimes1+(1-b)A|\varphi\rangle$ is
$$Q=\big[2\|x+b\omega\|^2-(1-b)\|x\|^2\big]+\big[\|\zeta_1+b\omega_1\|^2-(1-b)\|\zeta_1\|^2\big]+b^2\big(\|u'\|^2\|c'\|^2+|\langle u'|c'\rangle|^2\big)+b(1-b)\|y_m\|^2\|b_m\|^2.$$

*Two elementary bounds.* For all vectors,
$$2\|x+b\omega\|^2-(1-b)\|x\|^2=(1+b)\Big\|x+\tfrac{2b}{1+b}\omega\Big\|^2-\tfrac{2b^2(1-b)}{1+b}\|\omega\|^2\ge-\tfrac{2b^2(1-b)}{1+b}\|\omega\|^2,$$
$$\|\zeta_1+b\omega_1\|^2-(1-b)\|\zeta_1\|^2=b\|\zeta_1+\omega_1\|^2-b(1-b)\|\omega_1\|^2\ge-b(1-b)\|\omega_1\|^2.$$

*End.* Put $U=\|u\|^2$, $U'=\|u'\|^2$, $V=\|c\|^2$, $V'=\|c'\|^2$, $\delta=|\langle u|c\rangle|$, $\varepsilon=|\langle u'|c'\rangle|$. Then $\|\omega\|^2=\frac12(UV+\delta^2)$ and $\|\omega_1\|^2\le U'V+UV'+2\delta\varepsilon$ (the cross term is $2\mathrm{Re}\langle u'|c'\rangle\langle c|u\rangle$). Hence
$$Q\ge-\tfrac{b^2(1-b)}{1+b}(UV+\delta^2)-b(1-b)(U'V+UV'+2\delta\varepsilon)+b^2(U'V'+\varepsilon^2)+b(1-b)(U+U')(V+V').$$
Expanding the right side gives
$$\tfrac{b(1-b)}{1+b}
[... 8536 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T05:17:06

````
command:
cd /WORK/PC-7700002; ls out/src out/runs; wc -l out/src/frame_certificates.py; grep -v "^#" out/src/frame_certificates.py | head -90; tail -5 out/runs/*frame* | cut -c1-300

description:
Look at our earlier frame certificate search
````

### TOOL RESULT  2026-12-24T05:17:06

````
out/runs:
additive_lp_a.log
additive_lp_b.log
frame_1.log
frame_2.log
frame_3.log
frame_4.log
frame_5.log
frame_6.log
frame_7.log
frame_8.log
independent_1.log
independent_2.log
search_dec_1_3_3_20.log
search_dec_1_4_3_20.log
search_dec_1_4_4_20.log
search_dec_1_5_3_20.log
search_nondec_1_3.log
search_nondec_1_4.log
search_nondec_1_5.log
search_nondec_2_4.log

out/src:
additive_lp.py
frame_certificates.py
independent_test.py
search_decomposable.py
search_nondecomposable.py
74 out/src/frame_certificates.py
"""Search for separable certificates for m = 3, k = 2 and ALL positive maps (observation of Section 8, not part of a proof).
For a rank-2 projector P on C^3 x C^n and S = diag(1,1,b), write (S x 1)P(S x 1) = phi_1 phi_1^* + phi_2 phi_2^* and use Lemma 2 for each
phi_c in its own row basis with its own weights. If N x 1 >= M (sum of the two diagonal terms of Lemma 2), then -Tr PW <= Tr N for every
positive trace-preserving map. The program minimises Tr N and compares with the target 1 + b.
Usage: python3 -I frame_certificates.py SEED n SECONDS"""
import sys, time, numpy as np
m=3
es=lambda s,*a:np.einsum(s,*a,optimize=True)
def pol(A):
  U,_,V=np.linalg.svd(A,full_matrices=False);return U@V
def dual(M,R,it):  # max Tr M rho, rho=AA*, rho_A=1
  B,D=M.shape[:2];n=D//m
  for _ in range(it):
    R=M@R+.02*R;X=R.reshape(B,m,-1);l,U=np.linalg.eigh([email redacted]().swapaxes(1,2))
    H=(U*np.maximum(l,1e-14)[:,None,:]**-.5)@U.conj().swapaxes(1,2);R=(H@X).reshape(B,D,D)
  return R
off=1-np.eye(m)
def cells(Y,Q,E,be):
  phi=es('bpas,bcs->bcpa',Y,Q.conj());y=es('bcpj,bcpa->bcja',E.conj(),phi);r=np.exp(be[...,:,None]-be[...,None,:])*off
  return phi,y,r
def Mof(Y,Q,E,be):
  phi,y,r=cells(Y,Q,E,be);B,n=len(Y),Y.shape[2]
  S=es('bcij,bcja,bcjd->bciad',r,y,y.conj());return es('bcpi,bcqi,bciad->bpaqd',E,E.conj(),S).reshape(B,m*n,m*n)
def grad(Y,Q,E,be,rho):
  B,n=len(Y),Y.shape[2];r4=rho.reshape(B,m,n,m,n);phi,y,r=cells(Y,Q,E,be)
  rE=es('bpaqd,bcqi->bcipad',r4,E)                       # rho acting on eps_i
  K=es('bcpi,bcipad->bciad',E.conj(),rE);Ky=es('bciad,bcjd->bcija',K,y);t=es('bcja,bcija->bcij',y.conj(),Ky).real
  yy=es('bcij,bcja,bcjd->bciad',r,y.conj(),y);g1=es('bcipad,bciad->bcpi',rE,yy)
  h=es('bcij,bcija->bcja',r,Ky);gE=g1+es('bcpa,bcia->bcpi',phi.conj(),h).conj()
  gP=es('bcpj,bcja->bcpa',E,h);gQ=es('bpas,bcpa->bcs',Y.conj(),gP).conj()
  rt=r*t;return rt.sum((1,2,3)),2*gQ,2*gE,rt.sum(3)-rt.sum(2)
def optimise(P,b,L,rg,B,steps):
  n=P.shape[0]//3;bb=np.full(B,b);S=np.stack([np.ones(B),np.ones(B),bb],1);Y=S[:,:,None,None]*np.broadcast_to(P,(B,)+P.shape).reshape(B,3,n,2)
  c=lambda *s:rg.standard_normal(s)+1j*rg.standard_normal(s)
  Q=pol(c(B,L,2));E=pol(c(B,L,3,3));be=.3*rg.standard_normal((B,L,3));h=B//2
  phi=es('bpas,bcs->bcpa',Y,Q.conj());U,s,_=np.linalg.svd(phi[:h],full_matrices=True)
  s=np.concatenate([s,np.zeros(s.shape[:-1]+(3-s.shape[-1],))],-1);g=s**2+1e-4*(s**2).sum(-1,keepdims=True);E[:h]=U;a=np.minimum(1,np.sqrt((g[...,1]+g[...,2])/g[...,0]))
  be[:h]=np.log(g);be[:h,:,0]+=np.log(a);be-=be.mean(-1,keepdims=True);be=np.clip(be,-6,6)
  # a quarter of the starts: explicit solution at b = 0. Rows (V + e3), H = 2 Y_1^* Y_1, columns of the frame = eigenvectors of H
  for j in range(h,h+B//4):
    V=pol(c(2,2)) if j>h else np.eye(2);W=np.eye(3,dtype=complex);W[:2,:2]=V;yr=es('pj,pas->jas',W.conj(),P.reshape(3,n,2));A=yr[0].conj().T@yr[0];l,q=np.linalg.eigh(A)
    if L!=2:break
    Q[j]=q.conj().T;E[j]=W;r=np.sqrt(np.maximum(2*l,1e-2))        # beta_1/beta_2 = 2 l
    be[j]=np.log(np.stack([r,1/r,np.full(2,max(b,1e-3))],-1))
  x=[Q,E,be];mo=[0*q for q in x];ve=[0*q.real for q in x];R=np.broadcast_to(np.eye(3*n),(B,3*n,3*n))+.05*c(B,3*n,3*n)
  for k in range(1,steps+1):
    R=dual(Mof(Y,*x),R,5);_,*gr=grad(Y,*x,[email redacted]().swapaxes(1,2));lr=.03*(.5+.5*np.cos(np.pi*k/steps))+2e-4
    for i in range(3):
      mo[i]=.9*mo[i]+.1*gr[i];ve[i]=.98*ve[i]+.02*abs(gr[i])**2;x[i]=x[i]-lr*(mo[i]/(1-.9**k))/np.sqrt(ve[i]/(1-.98**
[... 2008 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T05:17:14

````
command:
cd /WORK/PC-7700002; echo "- NOTE: true time is 05:18 UTC at this point, all stamps above after 04:26 are too late." >> notes.md
python3 - <<'E'
s=open('out/src/frame_certificates.py').read()
s=s.replace("def dual(M,R,it):","EX=None\ndef dual(M,R,it):",1)
s=s.replace(".reshape(B,m*n,m*n)\ndef grad",".reshape(B,m*n,m*n)+EX\ndef grad",1)
s=s.replace("  c=lambda *s:rg.standard_normal(s)+1j*rg.standard_normal(s)\n  Q=pol","  global EX;EX=np.zeros((3*n,3*n),complex);EX[2*n:,2*n:]=P[2*n:]@P[2*n:].conj().T\n  c=lambda *s:rg.standard_normal(s)+1j*rg.standard_normal(s)\n  Q=pol",1)
s=s.replace("P,b=sample(rg,n);z=9","P,b=sample(rg,n);b=1.0;z=9").replace("(300,800,2000,4000)","(300,800,2000)")
open('scratch/fr.py','w').write(s)
E
grep -c EX scratch/fr.py
for s in 1 2 3; do timeout 110 python3 -I scratch/fr.py $s 2 60 & done; for s in 4 5; do timeout 110 python3 -I scratch/fr.py $s 3 60 & done; wait

description:
Test frame certificates for the simplified inequality

timeout:
118000
````

### TOOL RESULT  2026-12-24T05:18:15

````
3
seed 5 n 3: 73 projectors, certificate with Tr N <= 1+b found for 70, largest (Tr N)-(1+b) = 1.75e-02 at b = 1.000, frame error 1e-15
seed 3 n 2: 134 projectors, certificate with Tr N <= 1+b found for 134, largest (Tr N)-(1+b) = -1.46e-01 at b = 1.000, frame error 1e-15
seed 1 n 2: 134 projectors, certificate with Tr N <= 1+b found for 134, largest (Tr N)-(1+b) = -4.08e-02 at b = 1.000, frame error 1e-15
[1]   Done                    timeout 110 python3 -I scratch/fr.py $s 2 60
[3]   Done                    timeout 110 python3 -I scratch/fr.py $s 2 60
[5]+  Done                    timeout 110 python3 -I scratch/fr.py $s 3 60
seed 2 n 2: 132 projectors, certificate with Tr N <= 1+b found for 132, largest (Tr N)-(1+b) = -9.68e-02 at b = 1.000, frame error 2e-15
[2]-  Done                    timeout 110 python3 -I scratch/fr.py $s 2 60
seed 4 n 3: 89 projectors, certificate with Tr N <= 1+b found for 85, largest (Tr N)-(1+b) = 9.74e-03 at b = 1.000, frame error 1e-15
[4]+  Done                    timeout 110 python3 -I scratch/fr.py $s 3 60
````

### TOOL CALL Bash  2026-12-24T05:20:20

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- Normal form: rows 1,2 can be rotated so that y_i^1 perp y_i^2 for each i=1,2,3 (zero of a traceless 2x2 numerical range).
- (A) certificate attempt: N12=1/2+G, G=Gram(uh) (trace 1), N3=1. PPT is immediate. Field: uh=u1 x f+z', s=|u1|^2; direct part g=f weight th, xi=u1/th; phase part |f-amplitude|^2=1-th, others 1, basis=SVD of z'.
  L=1/2+ww*+uh uh*+G x 1 - moment. With (1/th-1)s=1/2 : L>=0 by 2s(1-s)<=1/2. Need L separable (2 x n) for all w perp uh.
E
cat > scratch/la.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); R=int(sys.argv[3])
def pt(M): return M.reshape(2,n,2,n).transpose(2,1,0,3).reshape(2*n,2*n)
def setup(z):
    c=z[:n*4]+1j*z[n*4:]; u=c[:2*n]/np.linalg.norm(c[:2*n]); w=c[2*n:]; w=w-u*(u.conj()@w); return u,w/np.linalg.norm(w)
def mom(u,th):   # f=first basis vector, returns second moment
    U=u.reshape(2,n); u1=U[:,0]; Z=U.copy(); Z[:,0]=0; A,sg,Vh=np.linalg.svd(Z[:,1:],full_matrices=True); F=np.zeros((n,n),complex); F[0,0]=1; F[1:,1:]=Vh.T  # columns basis
    k=min(2,n-1); ff=np.outer(F[:,0],F[:,0].conj()); I1=np.eye(n)-ff; zz=Z.reshape(-1); GZ=[email redacted]().T
    Dg=sum(sg[a]**2*np.kron(np.outer(A[:,a],A[:,a].conj()),np.outer(F[:,1+a],F[:,1+a].conj())) for a in range(k))
    return np.kron(np.outer(u1,u1.conj())/th+GZ,ff)+(np.outer(zz,zz.conj())+np.kron(GZ,I1)-Dg)/(1-th)
def L(z,th):
    u,w=setup(z); U=u.reshape(2,n); return .5*np.eye(2*n)+np.outer(w,w.conj())+np.outer(u,u.conj())+np.kron([email redacted]().T,np.eye(n))-mom(u,th)
def best(z,full=False):
    u,_=setup(z); s=np.sum(abs(u.reshape(2,n)[:,0])**2); r=[]
    g=lambda th:min(np.linalg.eigvalsh(L(z,th))[0],np.linalg.eigvalsh(pt(L(z,th)))[0])
    th0=2*s/(1+2*s); r=[(g(th),th) for th in [th0]+list(np.linspace(.02,.98,25))]
    m=max(r); return (r[0][0],m[0],s,m[1],np.linalg.eigvalsh(L(z,th0))[0]) if full else -0+m[0]
o=[]
for _ in range(R):
    z=rng.normal(size=8*n); z[[0,n,4*n,5*n]]*=np.exp(rng.uniform(-1,2)); o.append(best(z,True))
o=np.array(o); print('random: min over samples, th0',o[:,0].min(),'best th',o[:,1].min(),'L>=0 at th0:',o[:,4].min(),'bad frac',(o[:,1]<-1e-9).mean())
m=9
for _ in range(6):
    r=minimize(best,rng.normal(size=8*n),method='Nelder-Mead',options=dict(maxiter=600)); 
    if r.fun<m: m=r.fun; zz=r.x
print('adversarial best-th',m,best(zz,True))
E
for a in "1 2" "2 3" "3 4"; do timeout 90 python3 -I scratch/la.py $a 300 & done; wait

description:
Check positivity and partial transpose of the explicit remainder

timeout:
95000
````

### TOOL RESULT  2026-12-24T05:20:50

````
Thu Dec 24 05:20:20 UTC 2026
random: min over samples, th0 -0.05239750822591635 best th 0.067259968138112 L>=0 at th0: 0.037182067279903204 bad frac 0.0
adversarial best-th 9.103310032502669e-11 (np.float64(9.103283582231556e-11), np.float64(9.103310032502669e-11), np.float64(0.49999487952979726), np.float64(0.5), np.float64(9.103283582231556e-11))
[1]   Done                    timeout 90 python3 -I scratch/la.py $a 300
random: min over samples, th0 -0.30727080629646475 best th -0.3011560678212532 L>=0 at th0: -0.04237057791204085 bad frac 0.2966666666666667
adversarial best-th -0.3987520250164629 (np.float64(-0.4132338697259986), np.float64(-0.3987520250164629), np.float64(0.3446275226647706), np.float64(0.38), np.float64(-0.039424452863875324))
random: min over samples, th0 -0.2596256464693401 best th -0.22343845045199187 L>=0 at th0: -0.02302850907235116 bad frac 0.12666666666666668
adversarial best-th -0.4214135669118565 (np.float64(-0.42742618122648507), np.float64(-0.4214135669118565), np.float64(0.3211124577555748), np.float64(0.34), np.float64(-0.052640344888412904))
[2]-  Done                    timeout 90 python3 -I scratch/la.py $a 300
[3]+  Done                    timeout 90 python3 -I scratch/la.py $a 300
````

### TOOL CALL Bash  2026-12-24T05:21:48

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:21 (true time) la.py: n=2 the explicit L is PPT for all w (tight at s=1/2), so (A) has a clean n=2 certificate. n>=3 fails when z' has rank 2 (PT eig down to -.42). Checking whether N=1/2+G is valid at all for nondecomposable BP C (gn.py).
E
cat > scratch/gn.py <<'E'
# homogeneous: t^2 <= Tr C33 * ( C12[Pi] + 1/2 Tr C12 + Tr C (G x 1) ), any BP C (no tau condition). report min of rhs-lhs normalised
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); out={}
def val(C,z,n):
    m=2*n; tr=np.trace(C[m:,m:]).real; C=C/np.trace(C).real; c=z[:5*n]+1j*z[5*n:]; u=c[:m]/np.linalg.norm(c[:m]); w=c[m:2*m]; w=w-u*(u.conj()@w); w/=np.linalg.norm(w); f=c[2*m:]/np.linalg.norm(c[2*m:])
    C2=C[:m,:m]; U=u.reshape(2,n); G=[email redacted]().T; q=lambda x:(x.conj()@C2@x).real; t=abs(u.conj()@C[:m,m:]@f)
    rhs=q(u)+q(w)+.5*np.trace(C2).real+np.trace([email redacted](G,np.eye(n))).real
    return rhs*np.trace(C[m:,m:]).real-t*t
while time.time()-t0<T0:
    n=3
    if rng.random()<.75: kind,pr,d='choi',choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else: kind='dec'; pr=(int(rng.integers(0,3)),int(rng.integers(0,3))); d=6*n*sum(pr)
    if d==0: continue
    f=lambda z:val(build(kind,n,z,pr),z[d:],n)*100
    r=minimize(f,rng.normal(size=d+10*n),method='L-BFGS-B',options=dict(maxiter=150)); C=build(kind,n,r.x,pr)
    c=out.setdefault(kind,[0,9]); c[0]+=1; c[1]=min(c[1],r.fun/100)
for k in out: print(k,out[k][0],'min rhs-lhs %.3e'%out[k][1])
E
for s in 1 2 3 4 5; do timeout 75 python3 -I scratch/gn.py $s 45 & done; wait

description:
Test the multiplier on non-decomposable maps

timeout:
80000
````

### TOOL RESULT  2026-12-24T05:22:34

````
choi 422 min rhs-lhs 2.708e-16
dec 148 min rhs-lhs 5.191e-18
dec 135 min rhs-lhs 5.196e-18
choi 452 min rhs-lhs 1.365e-17
choi 434 min rhs-lhs 2.465e-17
dec 132 min rhs-lhs 4.285e-18
[1]   Done                    timeout 75 python3 -I scratch/gn.py $s 45
dec 121 min rhs-lhs 1.947e-18
choi 449 min rhs-lhs 1.446e-16
choi 448 min rhs-lhs 1.845e-17
dec 143 min rhs-lhs 4.060e-18
[2]   Done                    timeout 75 python3 -I scratch/gn.py $s 45
[3]   Done                    timeout 75 python3 -I scratch/gn.py $s 45
[4]-  Done                    timeout 75 python3 -I scratch/gn.py $s 45
[5]+  Done                    timeout 75 python3 -I scratch/gn.py $s 45
````

### TOOL CALL Bash  2026-12-24T05:23:07

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:27 gn.py: (A') t^2 <= TrC33*(C12[Pi]+1/2 TrC12+TrC(Gx1)) holds for filtered Choi (2,200 climbs) and decomposable, NO tau condition. So N12=1/2+G, N3=1, M13=0 is an explicit multiplier for (A). Now slack as function of uh (sl.py).
E
cat > scratch/sl.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); n=3; m=6; T0=float(sys.argv[2]); part=int(sys.argv[3])
def rat(C,z,u):
    w=z[:m]+1j*z[m:]; w=w-u*(u.conj()@w); w/=np.linalg.norm(w); C2=C[:m,:m]; U=u.reshape(2,n); q=lambda x:(x.conj()@C2@x).real; t=abs(u.conj()@C[:m,m])
    rhs=(q(u)+q(w)+.5*np.trace(C2).real+np.trace([email redacted]([email redacted]().T,np.eye(n))).real)*np.trace(C[m:,m:]).real
    return t*t/max(rhs,1e-12)
cases=[]
for s in (.1,.33,.5,.7):
    for nm,vec in (('aligned e1f+e1f2+e2f3',lambda s:[np.sqrt(s),np.sqrt((1-s)/2),0,0,0,np.sqrt((1-s)/2)]),('rank1 e1f+e2f2',lambda s:[np.sqrt(s),0,0,0,np.sqrt(1-s),0]),('rank1 e1(f+f2)',lambda s:[np.sqrt(s),np.sqrt(1-s),0,0,0,0]),('skew',lambda s:[np.sqrt(s),np.sqrt((1-s)*.8),0,0,0,np.sqrt((1-s)*.2)])): cases.append((s,nm,np.array(vec(s),complex)))
for s,nm,u in cases[part::5]:
    t0=time.time(); best=0; k=0
    while time.time()-t0<T0:
        if rng.random()<.3: kind,pr,d='choi',choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
        else: kind='dec'; pr=[(1,0),(2,0),(1,1),(2,1),(1,2)][rng.integers(5)]; d=6*n*sum(pr)
        r=minimize(lambda z:-rat(build(kind,n,z,pr),z[d:],u),rng.normal(size=d+2*m),method='L-BFGS-B',options=dict(maxiter=150)); k+=1
        if -r.fun>best: best=-r.fun; bk=kind+str(pr if kind=='dec' else '')
    print('s%.2f %-22s max t^2/rhs %.4f'%(s,nm,best),bk,k,flush=True)
E
for p in 0 1 2 3 4; do timeout 85 python3 -I scratch/sl.py $p 15 $p & done; wait

description:
Measure slack of the explicit inequality by vector shape

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:24:09

````
s0.10 skew                   max t^2/rhs 0.7536 dec(1, 0) 104
s0.10 rank1 e1(f+f2)         max t^2/rhs 0.9500 dec(1, 0) 123
s0.33 aligned e1f+e1f2+e2f3  max t^2/rhs 0.5563 dec(2, 0) 65
s0.10 rank1 e1f+e2f2         max t^2/rhs 0.9153 dec(1, 0) 124
s0.10 aligned e1f+e1f2+e2f3  max t^2/rhs 0.6034 dec(1, 0) 68
s0.33 skew                   max t^2/rhs 0.6882 dec(1, 0) 100
s0.50 aligned e1f+e1f2+e2f3  max t^2/rhs 0.5357 dec(2, 0) 63
s0.33 rank1 e1f+e2f2         max t^2/rhs 0.7712 dec(1, 0) 90
s0.33 rank1 e1(f+f2)         max t^2/rhs 0.8350 dec(1, 0) 112
s0.50 rank1 e1f+e2f2         max t^2/rhs 0.6667 dec(1, 0) 72
s0.70 rank1 e1f+e2f2         max t^2/rhs 0.4894 dec(1, 1) 85
s0.50 skew                   max t^2/rhs 0.6409 dec(1, 0) 99
s0.70 aligned e1f+e1f2+e2f3  max t^2/rhs 0.5154 dec(1, 0) 83
s0.70 rank1 e1(f+f2)         max t^2/rhs 0.6500 dec(1, 0) 104
s0.50 rank1 e1(f+f2)         max t^2/rhs 0.7500 dec(1, 0) 109
s0.70 skew                   max t^2/rhs 0.5856 dec(1, 0) 87
[1]   Done                    timeout 85 python3 -I scratch/sl.py $p 15 $p
[2]   Done                    timeout 85 python3 -I scratch/sl.py $p 15 $p
[3]   Done                    timeout 85 python3 -I scratch/sl.py $p 15 $p
[4]-  Done                    timeout 85 python3 -I scratch/sl.py $p 15 $p
[5]+  Done                    timeout 85 python3 -I scratch/sl.py $p 15 $p
````

### TOOL CALL Bash  2026-12-24T05:24:59

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:31 sl.py: max t^2/rhs in (A') = 1-s/2 for product uh, less otherwise: much slack when s>0.
  GUESS for whole (STAR), no tau_13 needed: N3=a=mu1+mu2, N12=(lam1 mu2+lam2 mu1)/(2a) 1 + sum_c (lam_c mu_c/a) G_c, N13=0, trace = 2. (lam_c+mu_c=1, G_c=Gram(uh_c)). Reduces to (A') at mu2=0. Test PPT (ng.py), then BP test.
E
cat > scratch/ng.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); T=float(sys.argv[3]); md=sys.argv[4]
def pt(R,n): return R.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n)
def Q(z,n):
    G=(z[:6*n]+1j*z[6*n:]).reshape(3*n,2); V,_=np.linalg.qr(G); V3=V[2*n:]; mu,U=np.linalg.eigh(V3.conj().T@V3); V=V@U; mu=np.clip(mu,0,1); lam=1-mu; a=mu.sum()
    N=np.zeros((3,3),complex); N[2,2]=a; r=(lam[0]*mu[1]+lam[1]*mu[0])/(2*a); N[:2,:2]=r*np.eye(2)
    for c in (0,1):
        Y=V[:2*n,c].reshape(2,n); N[:2,:2]+=mu[c]/a*([email redacted]().T)
    P=[email redacted]().T; P[2*n:,2*n:]=0; return P+np.kron(N,np.eye(n)),np.trace(N).real
f=lambda z:min(np.linalg.eigvalsh(Q(z,n)[0])[0],np.linalg.eigvalsh(pt(Q(z,n)[0],n))[0])
rn=[f(rng.normal(size=12*n)*np.exp(rng.normal(size=12*n))) for _ in range(3000)]
m=9;t0=time.time();k=0
while time.time()-t0<T:
    r=minimize(f,rng.normal(size=12*n)*np.exp(rng.normal(size=12*n)),method='L-BFGS-B',options=dict(maxiter=100)); m=min(m,r.fun);k+=1
print('n',n,'random min %.5f'%min(rn),'adversarial min %.3e'%m,k,'trN',Q(r.x,n)[1])
E
for a in "1 2" "2 2" "3 3" "4 3" "5 4"; do timeout 80 python3 -I scratch/ng.py $a 45 x & done; wait

description:
Test the explicit nonlinear multiplier by partial transpose

timeout:
85000
````

### TOOL RESULT  2026-12-24T05:25:45

````
n 2 random min -0.02158 adversarial min -7.426e-02 643 trN 2.0
n 2 random min -0.02083 adversarial min -7.426e-02 655 trN 2.0000000000000004
n 4 random min -0.01352 adversarial min -7.426e-02 230 trN 2.0
[1]   Done                    timeout 80 python3 -I scratch/ng.py $a 45 x
[2]   Done                    timeout 80 python3 -I scratch/ng.py $a 45 x
n 3 random min -0.03544 adversarial min -7.426e-02 311 trN 2.0
n 3 random min -0.01245 adversarial min -7.426e-02 304 trN 2.0
[3]   Done                    timeout 80 python3 -I scratch/ng.py $a 45 x
[4]-  Done                    timeout 80 python3 -I scratch/ng.py $a 45 x
[5]+  Done                    timeout 80 python3 -I scratch/ng.py $a 45 x
````

## ASSISTANT  2026-12-24T05:25:50

It fails by −0.074. I'll look at the minimiser, compute the truly optimal multiplier there, and read off what the formula is missing.

### TOOL CALL Bash  2026-12-24T05:26:01

````
command:
cd /WORK/PC-7700002; cat > scratch/op.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
np.set_printoptions(precision=4,suppress=True,linewidth=150)
def pt(R,n): return R.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n)
def basis(real=False):
    B=[]
    for i in range(3):
        for j in range(i,3):
            M=np.zeros((3,3),complex); M[i,j]=M[j,i]=1; B.append(M)
            if i<j and not real: M=np.zeros((3,3),complex); M[i,j]=1j; M[j,i]=-1j; B.append(M)
    return B
def optN(P,n,W=np.eye(3),drop33=True,real=False):
    # minimise Tr(W N) s.t. R+N x 1 >=0 and PT >=0
    R=P.copy()
    if drop33: R[2*n:,2*n:]=0
    B=basis(real); K=[np.kron(b,np.eye(n)) for b in B]; KT=[pt(k,n) for k in K]; c=np.array([np.trace(W@b).real for b in B]); RT=pt(R,n)
    x=np.array([2.*(np.allclose(b,np.diag(np.diag(b)))) for b in B]); mu=1.
    F=lambda x:(R+sum(a*k for a,k in zip(x,K)),RT+sum(a*k for a,k in zip(x,KT)))
    while mu>1e-9:
        for _ in range(30):
            A1,A2=F(x); I1,I2=np.linalg.inv(A1),np.linalg.inv(A2); L1=[I1@k for k in K]; L2=[I2@k for k in KT]
            g=c-mu*np.array([(np.trace(a)+np.trace(b)).real for a,b in zip(L1,L2)])
            H=mu*np.array([[np.sum(a*b.T).real+np.sum(a2*b2.T).real for b,b2 in zip(L1,L2)] for a,a2 in zip(L1,L2)])
            d=-np.linalg.solve(H,g); t=1.
            while min(np.linalg.eigvalsh(M)[0] for M in F(x+t*d))<=0: t/=2
            x=x+t*d*(1 if t==1 else .95)
            if -g@d<1e-4*mu: break
        mu/=6
    return sum(a*b for a,b in zip(x,B)),c@x
def nf(V,n):  # canonical: diag mu, return V
    V3=V[2*n:]; mu,U=np.linalg.eigh(V3.conj().T@V3); return V@U,np.clip(mu,0,1)
if __name__=="__main__":
    import importlib.util; n=2; rng=np.random.default_rng(1)
    src=open('scratch/ng.py').read().split("rn=[")[0].replace("int(sys.argv[1])","1").replace("int(sys.argv[2])","2").replace("float(sys.argv[3])","1.").replace("sys.argv[4]","'x'"); exec(src)
    best=9
    for _ in range(40):
        r=minimize(f,rng.normal(size=12*n)*np.exp(rng.normal(size=12*n)),method='L-BFGS-B',options=dict(maxiter=200))
        if r.fun<best: best=r.fun; z=r.x
    G=(z[:6*n]+1j*z[6*n:]).reshape(3*n,2); V,_=np.linalg.qr(G); V,mu=nf(V,n); print('min',best,'mu',mu)
    # rotate B so V3 diagonal, A12 so u1 real
    F=V[2*n:]/np.sqrt(np.maximum(mu,1e-12)); V=np.kron(np.eye(3),F.conj().T)@V; print('V3',V[2*n:]); 
    A,s,B=np.linalg.svd(V[:2*n,0].reshape(2,n)); V[:2*n]=np.kron(A.conj().T,np.eye(n))@V[:2*n]
    for c in (0,1): print('Y',c); print(V[:2*n,c].reshape(2,n))
    P=[email redacted]().T; N,t=optN(P,n); print('opt trace',t); print(N)
    for c in (0,1): Y=V[:2*n,c].reshape(2,n); print('Gram',c); print([email redacted]().T)
E
timeout 60 python3 -I scratch/op.py

description:
Inspect the failing case and the optimal multiplier

timeout:
65000
````

### TOOL RESULT  2026-12-24T05:26:04

````
min -0.07425867366107299 mu [0.3894 0.9418]
V3 [[0.6241-0.j 0.    +0.j]
 [0.    -0.j 0.9704+0.j]]
Y 0
[[ 0.    -0.j     -0.2225+0.5618j]
 [ 0.4954-0.j      0.    -0.j    ]]
Y 1
[[-0.    +0.j -0.    -0.j]
 [ 0.    +0.j -0.2413+0.j]]
opt trace 1.3554992446841072
[[ 0.4769+0.j -0.    -0.j  0.    +0.j]
 [-0.    +0.j  0.3309+0.j  0.2468-0.j]
 [ 0.    -0.j  0.2468+0.j  0.5477+0.j]]
Gram 0
[[0.3651+0.j 0.    -0.j]
 [0.    +0.j 0.2455+0.j]]
Gram 1
[[0.    -0.j 0.    +0.j]
 [0.    -0.j 0.0582-0.j]]
````

### TOOL CALL Bash  2026-12-24T05:27:26

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:40 ng.py: that explicit N fails (-.074), wasteful when both mu large (optimal trace 1.36 there). Tight planes for (STAR): w^C^3 in antisym space, N=P_A, incl. N13.
- NEW ROUTE: scalar reduction. Exact: sigma = lam1 h1+lam2 h2-1+a, J=2 sum sqrt(lam mu) t_k, T=mu1T1+mu2T2 (T_k=C33[f_k], T1+T2<=1). Known: t_k^2<=h_k(1+T_k), h1+h2>=1, h_k>=0. Missing: (A) t_k^2<=h1+h2. Is target implied? (sc.py)
E
cat > scratch/sc.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); mode=sys.argv[3]
def val(z,full=False):
    s=lambda x:.5+.5*np.sin(x)
    m1,m2=s(z[0]),s(z[1]); h2=z[2]**2; h1=max(0,1-h2)+z[3]**2; T1=s(z[4]); T2=(1-T1)*s(z[5]); b=s(z[6]); l1,l2=1-m1,1-m2
    H=h1+h2; t1=h1*(1+T1); t2=h2*(1+T2)
    if 'A' in mode: t1=min(t1,H); t2=min(t2,H)
    if 'B' in mode:  # t1^2+t2^2<=H: optimise split
        A=l1*m1;B=l2*m2; a1=min(t1,H*A/(A+B+1e-15)); a2=min(t2,H-a1); a1=min(t1,H-a2); t1,t2=a1,a2
    X=-(l1*(h1-1)+l2*(h2-1)); J=2*np.sqrt(l1*m1*t1)+2*np.sqrt(l2*m2*t2); T=m1*T1+m2*T2
    v=X+b*J-b*b*T-1-b
    return (v,dict(m1=m1,m2=m2,h1=h1,h2=h2,T1=T1,T2=T2,b=b,t1=t1**.5,t2=t2**.5)) if full else -v
best=9;t0=time.time();k=0
while time.time()-t0<T0:
    r=minimize(val,rng.uniform(-3,3,7),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-8,fatol=1e-11)); k+=1
    if r.fun<best: best=r.fun; z=r.x
v,d=val(z,True); print(mode,k,'max %.6f'%v,{a:round(float(x),4) for a,x in d.items()})
E
for m in none A AB; do timeout 50 python3 -I scratch/sc.py 1 30 $m & done; timeout 50 python3 -I scratch/sc.py 2 30 A & wait

description:
Test whether scalar inequalities already imply the target

timeout:
60000
````

### TOOL RESULT  2026-12-24T05:27:57

````
AB 1788 max 0.000000 {'m1': 0.8967, 'm2': 0.7555, 'h1': 8.68, 'h2': 3.0896, 'T1': 0.0, 'T2': 0.0, 'b': 1.0, 't1': 2.9462, 't2': 1.7577}
A 2028 max 0.000512 {'m1': 0.3316, 'm2': 0.1576, 'h1': 0.7027, 'h2': 0.2973, 'T1': 0.4231, 'T2': 0.5769, 'b': 0.9526, 't1': 1.0, 't2': 0.6847}
A 1948 max 0.000467 {'m1': 0.3107, 'm2': 0.1786, 'h1': 0.6694, 'h2': 0.3306, 'T1': 0.494, 'T2': 0.506, 'b': 0.9554, 't1': 1.0, 't2': 0.7057}
none 1631 max 0.093348 {'m1': 0.4176, 'm2': 0.0, 'h1': 1.0, 'h2': 0.0, 'T1': 1.0, 'T2': 0.0, 'b': 0.4728, 't1': 1.4142, 't2': 0.0}
[1]   Done                    timeout 50 python3 -I scratch/sc.py 1 30 $m
[2]   Done                    timeout 50 python3 -I scratch/sc.py 1 30 $m
[4]+  Done                    timeout 50 python3 -I scratch/sc.py 2 30 A
[3]+  Done                    timeout 50 python3 -I scratch/sc.py 1 30 $m
````

### TOOL CALL Bash  2026-12-24T05:28:20

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 05:43 RESULT sc.py: scalar system with (A) gives defect .0005 (instead of .0934), with (A)+(B: t1^2+t2^2<=h1+h2) max 0 => target follows from known + A + B. 
  Candidate (C): t^2 <= 1+max(0,C12[uh]) = max(1,h1) implies (A) because h1+h2>=max(1,h1). Certificates known: s=0: t^2<=h1 (theta=1). product uh=e x (cf+sp): zero-diagonal phases with M13: t^2<=c^2/2+s^2 (theta=0).
E
cat > scratch/cc.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); out={}
def ht(C,n,z,k=1):
    m=2*n; c=z.reshape(2,-1); c=c[0]+1j*c[1]; U,_=np.linalg.qr(c[:m*k].reshape(m,k)); F,_=np.linalg.qr(c[m*k:(m+n)*k].reshape(n,k))
    return [(1+(U[:,j].conj()@C[:m,:m]@U[:,j]).real,abs(U[:,j].conj()@C[:m,m:]@F[:,j])**2) for j in range(k)]
G={'C: t2-max(1,h)':(1,lambda q:q[0][1]-max(1,q[0][0])),
   'C-: t2-1 -(h-1)/2 if h<1':(1,lambda q:q[0][1]-max((1+q[0][0])/2,q[0][0])),
   'B2: t1+t2 -max(1,h1,h1+h2)':(2,lambda q:q[0][1]+q[1][1]-q[0][0]-q[1][0]),
   'D: sum(t-max(1,h))':(2,lambda q:q[0][1]+q[1][1]-1-max(0,q[0][0]-1+q[1][0]-1))}
while time.time()-t0<T0:
    nm=list(G)[rng.integers(4)]; k,g=G[nm]
    if rng.random()<.35: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,4)); pr=(int(rng.integers(0,3)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0: continue
    def f(z):
        C=build(kind,n,z,pr); w=np.linalg.eigvalsh(ptrB(C,n))
        return 1. if w[0]<1e-3*w[2] else -g(ht(norm(C,n),n,z[d:],k))
    r=minimize(f,rng.normal(size=d+6*n*k),method='L-BFGS-B',options=dict(maxiter=120))
    c=out.setdefault((nm,kind),[0,-9,'']); c[0]+=1
    if -r.fun>c[1]: c[1]=-r.fun; c[2]=str(n)+str(pr if kind=='dec' else '')
for k in out: print(*k,'|',out[k][0],'%.6f'%out[k][1],out[k][2],sep='|')
E
for s in 1 2 3 4 5; do timeout 80 python3 -I scratch/cc.py $s 50 > scratch/runs/cc_$s.log 2>&1 & done; wait; sort scratch/runs/cc_?.log | awk -F'|' '{k=$1" "$2; c[k]+=$4; if(!(k in m)||$5>m[k]){m[k]=$5;l[k]=$6}} END{for(k in m)print k,c[k],m[k],l[k]}' | sort; grep -il error scratch/runs/cc_?.log

description:
Test the single-vector sufficient condition

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:29:12

````
Thu Dec 24 05:28:20 UTC 2026
[1]   Done                    timeout 80 python3 -I scratch/cc.py $s 50 > scratch/runs/cc_$s.log 2>&1
[2]   Done                    timeout 80 python3 -I scratch/cc.py $s 50 > scratch/runs/cc_$s.log 2>&1
[3]   Done                    timeout 80 python3 -I scratch/cc.py $s 50 > scratch/runs/cc_$s.log 2>&1
[4]-  Done                    timeout 80 python3 -I scratch/cc.py $s 50 > scratch/runs/cc_$s.log 2>&1
[5]+  Done                    timeout 80 python3 -I scratch/cc.py $s 50 > scratch/runs/cc_$s.log 2>&1
B2: t1+t2 -max(1,h1,h1+h2) choi 0 16 -0.757712
B2: t1+t2 -max(1,h1,h1+h2) dec 0 25 -0.000000
C-: t2-1 -(h-1)/2 if h<1 choi 0 11 0.098055
C-: t2-1 -(h-1)/2 if h<1 dec 0 29 0.157151
C: t2-max(1,h) choi 0 12 0.094676
C: t2-max(1,h) dec 0 26 0.154700
D: sum(t-max(1,h)) choi 0 15 0.118586
D: sum(t-max(1,h)) dec 0 23 1.000000
````

### TOOL CALL Bash  2026-12-24T05:30:19

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:32 true. (C) false (.1547). But (A) stronger than needed: at mu2=0,h2=1-h1 only t1^2<=2-h1 needed. Try single-vector family t^2 <= kap*h + d_kap (no w). Compute d_kap(PPT) = max over uh of min TrN-(kap) with Q=[kap uh uh*+N x1, uh f*; ., 1] (dk.py), then scalar system.
E
cat > scratch/dk.py <<'E'
# d_k: t^2 <= k*C12[uh] + g_k ; g_k = max_uh min TrN12 (N33 absorbed: 33 block fixed 1, scaled SDP)
import numpy as np, sys
from scipy.optimize import minimize
np.set_printoptions(precision=4,suppress=True)
def pt(R,n): return R.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n)
E=np.zeros
B=[]
for (i,j) in ((0,0),(1,1),(0,1),(0,2),(1,2)): M=E((3,3)); M[i,j]=M[j,i]=1; B.append(M)
def optN(u,n,k,ret=False):   # real data
    m=2*n; R=E((3*n,3*n)); R[:m,:m]=k*np.outer(u,u); R[:m,m]=R[m,:m]=u; R[m:,m:]=np.eye(n)
    K=[np.kron(b,np.eye(n)) for b in B]; KT=[pt(a,n) for a in K]; RT=pt(R,n); c=np.array([1,1,0,0,0.]); x=3*c; mu=.3
    F=lambda x:(R+sum(a*b for a,b in zip(x,K)),RT+sum(a*b for a,b in zip(x,KT)))
    while mu>1e-8:
        for _ in range(25):
            A1,A2=F(x); I1,I2=np.linalg.inv(A1),np.linalg.inv(A2); L1=[I1@a for a in K]; L2=[I2@a for a in KT]
            g=c-mu*np.array([np.trace(a)+np.trace(b) for a,b in zip(L1,L2)]); H=mu*np.array([[np.sum(a*b.T)+np.sum(p*q.T) for b,q in zip(L1,L2)] for a,p in zip(L1,L2)])
            d=-np.linalg.solve(H,g); t=1.
            while min(np.linalg.eigvalsh(M)[0] for M in F(x+t*d))<=0: t/=2
            x=x+t*d*(1 if t==1 else .95)
            if -g@d<1e-3*mu: break
        mu/=8
    return (c@x,x) if ret else c@x
if __name__=="__main__":
    n=int(sys.argv[1]); rng=np.random.default_rng(0)
    for k in eval(sys.argv[2]):
        best=0
        for _ in range(int(sys.argv[3])):
            r=minimize(lambda z:-optN(z/np.linalg.norm(z),n,k),rng.normal(size=2*n),method='Nelder-Mead',options=dict(maxiter=120,xatol=1e-4,fatol=1e-6))
            if -r.fun>best: best=-r.fun; u=r.x/np.linalg.norm(r.x)
        U=u.reshape(2,n); print('n',n,'k %.2f g_k %.5f d=g-k %.5f'%(k,best,best-k),'s %.3f'%(U[:,0]@U[:,0]),'svd',np.linalg.svd(U)[1],flush=True)
E
timeout 80 python3 -I scratch/dk.py 2 "[0,.2,.4,.5]" 4 & timeout 80 python3 -I scratch/dk.py 2 "[.6,.7,.8,.9,1.]" 4 & timeout 80 python3 -I scratch/dk.py 3 "[0,.5]" 3 & timeout 80 python3 -I scratch/dk.py 3 "[.8,1.]" 3 & wait

description:
Compute the exact single-vector tradeoff curve

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:30:53

````
n 2 k 0.00 g_k 1.25000 d=g-k 1.25000 s 0.200 svd [0.8944 0.4472]
n 2 k 0.60 g_k 1.16716 d=g-k 0.56716 s 0.234 svd [0.8755 0.4832]
n 3 k 0.00 g_k 1.99979 d=g-k 1.99979 s 0.000 svd [0.714  0.7002]
n 3 k 0.80 g_k 1.20865 d=g-k 0.40865 s 0.271 svd [0.8536 0.5208]
n 2 k 0.20 g_k 1.17828 d=g-k 0.97828 s 0.201 svd [0.8941 0.4479]
n 2 k 0.70 g_k 1.18441 d=g-k 0.48441 s 0.251 svd [0.8654 0.501 ]
n 3 k 0.50 g_k 1.15715 d=g-k 0.65715 s 0.220 svd [0.8834 0.4687]
n 3 k 1.00 g_k 1.27771 d=g-k 0.27771 s 0.316 svd [0.8268 0.5625]
n 2 k 0.40 g_k 1.15492 d=g-k 0.75492 s 0.209 svd [0.8892 0.4576]
n 2 k 0.80 g_k 1.20865 d=g-k 0.40865 s 0.271 svd [0.8537 0.5208]
n 2 k 0.50 g_k 1.15715 d=g-k 0.65715 s 0.219 svd [0.8835 0.4685]
[1]   Done                    timeout 80 python3 -I scratch/dk.py 2 "[0,.2,.4,.5]" 4
[3]-  Done                    timeout 80 python3 -I scratch/dk.py 3 "[0,.5]" 3
[4]+  Done                    timeout 80 python3 -I scratch/dk.py 3 "[.8,1.]" 3
n 2 k 0.90 g_k 1.23977 d=g-k 0.33977 s 0.293 svd [0.8406 0.5416]
n 2 k 1.00 g_k 1.27771 d=g-k 0.27771 s 0.316 svd [0.8268 0.5625]
[2]+  Done                    timeout 80 python3 -I scratch/dk.py 2 "[.6,.7,.8,.9,1.]" 4
````

### TOOL CALL Bash  2026-12-24T05:30:59

````
command:
cd /WORK/PC-7700002; python3 - <<'E'
s=open('scratch/sc.py').read()
s=s.replace("    if 'B' in mode:","    if 'S' in mode:\n        KG=[(0,2.),(.2,1.17828),(.4,1.15492),(.5,1.15715),(.6,1.16716),(.7,1.18441),(.8,1.20865),(.9,1.23977),(1.,1.27771)]\n        t1=min([t1]+[k*(h1-1)+g for k,g in KG]); t2=min([t2]+[k*(h2-1)+g for k,g in KG])\n    if 'H' in mode:\n        t1=min(t1,h1+1); t2=min(t2,h2+1)\n    if 'B' in mode:",1)
open('scratch/sc2.py','w').write(s)
E
for m in S S A; do timeout 50 python3 -I scratch/sc2.py $RANDOM 35 $m & done; timeout 50 python3 -I scratch/sc2.py 7 35 SA & timeout 50 python3 -I scratch/sc2.py 7 35 H & wait

description:
Scalar system with single-vector constraints

timeout:
60000
````

### TOOL RESULT  2026-12-24T05:31:35

````
A 2357 max 0.000504 {'m1': 0.3231, 'm2': 0.166, 'h1': 0.6891, 'h2': 0.3109, 'T1': 0.4511, 'T2': 0.5487, 'b': 0.9533, 't1': 1.0, 't2': 0.6939}
SA 1533 max 0.000463 {'m1': 0.3542, 'm2': 0.1361, 'h1': 0.7392, 'h2': 0.2608, 'T1': 0.3528, 'T2': 0.6463, 'b': 0.9548, 't1': 1.0, 't2': 0.6553}
H 1708 max 0.093348 {'m1': 0.4176, 'm2': 0.0, 'h1': 1.0, 'h2': 0.0, 'T1': 1.0, 'T2': 0.0, 'b': 0.4728, 't1': 1.4142, 't2': 0.0}
S 997 max 0.018322 {'m1': 0.4822, 'm2': 0.0, 'h1': 1.0, 'h2': 0.0, 'T1': 0.1549, 'T2': 0.0007, 'b': 0.4953, 't1': 1.0747, 't2': 0.0}
[1]   Done                    timeout 50 python3 -I scratch/sc2.py $RANDOM 35 $m
[3]   Done                    timeout 50 python3 -I scratch/sc2.py $RANDOM 35 $m
S 999 max 0.018322 {'m1': 0.4822, 'm2': 0.0, 'h1': 1.0, 'h2': 0.0, 'T1': 0.1549, 'T2': 0.5528, 'b': 0.4953, 't1': 1.0747, 't2': 0.0}
[2]   Done                    timeout 50 python3 -I scratch/sc2.py $RANDOM 35 $m
[4]-  Done                    timeout 50 python3 -I scratch/sc2.py 7 35 SA
[5]+  Done                    timeout 50 python3 -I scratch/sc2.py 7 35 H
````

### TOOL CALL Bash  2026-12-24T05:32:23

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:37 true. dk.py: g_.4=1.1549,g_.5=1.1572,g_1=1.2777 (n=2 and 3 same). Scalar system with single-vector family only: defect .0183 at h1=1,h2=0. So w needed, prove (A) (or A+B) for n>=3.
- Richer field (one-parameter family of atoms): g=al e^{i ph} f+be sum e_a f_a, xi=A u1+B e^{-i ph} sum_a z_a e_a. Conditions E al^2=E be^2=1, E A al^2=1, E A be^2=0, E B al be=1.
  Cost = a1 u1u1 ff + a2 Z ff + a3 u1u1 1' + a4 (z'z'*+Z1'-D) + c cross, a1=E A^2al^2, a2=E B^2al^2, a3=E A^2be^2, a4=E B^2be^2, c=E AB al be. Test ma.py vs all w.
E
cat > scratch/ma.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); T0=float(sys.argv[3])
def pt(M): return M.reshape(2,n,2,n).transpose(2,1,0,3).reshape(2*n,2*n)
def mats(u):
    U=u.reshape(2,n); u1=U[:,0]; Z=U.copy(); Z[:,0]=0; A,sg,Vh=np.linalg.svd(Z[:,1:],full_matrices=True); F=np.zeros((n,n)); F[0,0]=1; F[1:,1:]=Vh.T
    ff=np.outer(F[:,0],F[:,0]); I1=np.eye(n)-ff; zz=Z.reshape(-1); GZ=Z@Z.T; D=sum(sg[a]**2*np.kron(np.outer(A[:,a],A[:,a]),np.outer(F[:,1+a],F[:,1+a])) for a in range(min(2,n-1)))
    uf=np.kron(u1,F[:,0]); cr=np.outer(uf,zz); g1=np.outer(u1,u1)
    return np.outer(u,u)+np.kron(U@U.T,np.eye(n))+.5*np.eye(2*n),[np.kron(g1,ff),np.kron(GZ,ff),np.kron(g1,I1),np.outer(zz,zz)+np.kron(GZ,I1)-D,cr+cr.T]
def moments(p):   # 3 atoms
    q=np.exp(p[:3]); q/=q.sum(); al,be=np.abs(p[3:6])+1e-6,np.abs(p[6:9])+1e-6; al/=np.sqrt(q@al**2); be/=np.sqrt(q@be**2); A,B=p[9:12].copy(),p[12:15].copy()
    M=np.array([q*al**2,q*be**2]); A=[email redacted](M@M.T+1e-9*np.eye(2),np.array([1,0])-M@A); k=q*al*be; B=B+k*(1-k@B)/(k@k)
    pen=np.sum((M@A-[1,0])**2)*1e3
    return np.array([q@(A*al)**2,q@(B*al)**2,q@(A*be)**2,q@(B*be)**2,q@(A*B*al*be)]),pen
def marg(R,w): L=R+np.outer(w,w); return min(np.linalg.eigvalsh(L)[0],np.linalg.eigvalsh(pt(L))[0])
def worst(R,u):
    b=9
    def f(z): w=z-u*(u@z); return marg(R,w/np.linalg.norm(w))
    for _ in range(5):
        r=minimize(f,rng.normal(size=2*n),method='L-BFGS-B',options=dict(maxiter=60))
        if r.fun<b: b=r.fun; w=r.x-u*(u@r.x); w/=np.linalg.norm(w)
    return b,w
t0=time.time()
while time.time()-t0<T0:
    s=rng.uniform(.05,.8); z=rng.normal(size=(2,n)); z[:,0]=0; z[1]*=rng.choice([1,1,.4]); z*=np.sqrt(1-s)/np.linalg.norm(z); th=rng.uniform(0,np.pi); z[:,0]=np.sqrt(s)*np.array([np.cos(th),np.sin(th)]); u=z.reshape(-1)
    R0,M=mats(u); W=[worst(R0-sum(M),u)[1]]; p=np.concatenate([[0,0,0],[1,1,.5],[1,.5,1.],rng.normal(size=3)*.3,[1,1,1]]); hist=-9
    for it in range(7):
        def f(p):
            a,pen=moments(p); R=R0-sum(x*m for x,m in zip(a,M)); return pen-min(marg(R,w) for w in W)
        r=min((minimize(f,p+sg*rng.normal(size=15),method='Nelder-Mead',options=dict(maxiter=500)) for sg in (0,.5)),key=lambda r:r.fun); p=r.x
        a,pen=moments(p); R=R0-sum(x*m for x,m in zip(a,M)); b,w=worst(R,u); hist=max(hist,b)
        if b>-1e-6 or -r.fun<-1e-3: break
        W.append(w)
    sv=np.linalg.svd(u.reshape(2,n)[:,1:])[1]; print('OK ' if hist>-1e-6 else 'BAD','s%.2f sv %.2f %.2f'%(s,*(list(sv)+[0])[:2]),'upper %.4f found %.4f'%(-r.fun,hist),'a',np.round(a,2),flush=True)
E
for s in 1 2 3; do timeout 85 python3 -I scratch/ma.py $s 3 60 > scratch/runs/ma_$s.log 2>&1 & done; for s in 4 5; do timeout 85 python3 -I scratch/ma.py $s 4 60 > scratch/runs/ma_$s.log 2>&1 & done; wait; cat scratch/runs/ma_?.log | cut -c1-110 | sort | head -40

description:
Test the richer explicit field against adversarial w

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:33:25

````
[1]   Done                    timeout 85 python3 -I scratch/ma.py $s 3 60 > scratch/runs/ma_$s.log 2>&1
[2]   Done                    timeout 85 python3 -I scratch/ma.py $s 3 60 > scratch/runs/ma_$s.log 2>&1
[3]   Done                    timeout 85 python3 -I scratch/ma.py $s 3 60 > scratch/runs/ma_$s.log 2>&1
[5]+  Done                    timeout 85 python3 -I scratch/ma.py $s 4 60 > scratch/runs/ma_$s.log 2>&1
[4]+  Done                    timeout 85 python3 -I scratch/ma.py $s 4 60 > scratch/runs/ma_$s.log 2>&1
BAD s0.05 sv 0.86 0.46 upper -0.0475 found -0.1429 a [1.02 1.42 2.41 1.   1.  ]
BAD s0.05 sv 0.91 0.34 upper -0.1008 found -0.2431 a [3.92 1.01 0.24 1.31 0.05]
BAD s0.05 sv 0.91 0.35 upper -0.0904 found -0.1135 a [2.79 1.19 2.42 1.06 0.68]
BAD s0.05 sv 0.92 0.32 upper -0.0466 found -0.3877 a [5.54 1.55 1.42 1.   0.89]
BAD s0.05 sv 0.96 0.18 upper -0.0284 found -0.2308 a [7.48 1.   0.   1.15 0.  ]
BAD s0.05 sv 0.97 0.06 upper -0.0167 found -0.3556 a [1.183e+01 1.000e+00 1.000e-02 1.090e+00 0.000e+00]
BAD s0.05 sv 0.97 0.07 upper -0.0210 found -0.3382 a [11.64  1.1   0.3   1.06  0.17]
BAD s0.06 sv 0.78 0.57 upper -0.0251 found -0.3827 a [10.15  1.05  0.25  1.09  0.11]
BAD s0.06 sv 0.82 0.53 upper -0.0540 found -0.1297 a [1.01 1.44 2.28 1.   1.  ]
BAD s0.06 sv 0.84 0.48 upper -0.0078 found -0.3143 a [8.72 1.32 0.55 1.04 0.42]
BAD s0.06 sv 0.86 0.46 upper -0.1130 found -0.2653 a [3.48 1.04 0.75 1.28 0.17]
BAD s0.06 sv 0.89 0.37 upper -0.0610 found -0.1921 a [2.51 1.46 1.79 1.01 0.91]
BAD s0.06 sv 0.90 0.35 upper -0.0092 found -0.3262 a [9.41 1.16 0.43 1.07 0.26]
BAD s0.06 sv 0.91 0.34 upper -0.0529 found -0.1697 a [1.   1.36 2.74 1.   1.  ]
BAD s0.06 sv 0.93 0.25 upper -0.0705 found -0.1668 a [4.46 1.26 1.33 1.05 0.59]
BAD s0.06 sv 0.94 0.25 upper -0.0445 found -0.3032 a [9.34 1.08 0.47 1.08 0.19]
BAD s0.06 sv 0.95 0.17 upper -0.0174 found -0.4708 a [1.09 1.86 1.17 1.   1.  ]
BAD s0.06 sv 0.95 0.20 upper -0.0370 found -0.4857 a [7.6  1.43 0.94 1.02 0.64]
BAD s0.06 sv 0.96 0.09 upper -0.0214 found -0.5004 a [11.58  1.15  0.29  1.06  0.21]
BAD s0.06 sv 0.96 0.09 upper -0.0237 found -0.4984 a [10.9   1.21  0.44  1.05  0.3 ]
BAD s0.06 sv 0.96 0.09 upper -0.0851 found -0.0865 a [2.75 1.13 2.33 1.11 0.56]
BAD s0.06 sv 0.96 0.12 upper -0.0290 found -0.4875 a [11.47  1.14  0.25  1.06  0.19]
BAD s0.06 sv 0.97 0.07 upper -0.0106 found -0.4975 a [14.19  1.05  0.07  1.07  0.06]
BAD s0.07 sv 0.75 0.60 upper -0.0486 found -0.1842 a [4.22 1.5  1.3  1.01 0.81]
BAD s0.07 sv 0.78 0.57 upper -0.0511 found -0.1434 a [1.2  1.66 1.51 1.   1.  ]
BAD s0.07 sv 0.83 0.50 upper -0.0339 found -0.3524 a [7.47 1.34 0.79 1.04 0.52]
BAD s0.07 sv 0.84 0.47 upper -0.0688 found -0.4075 a [10.52  1.14  0.7   1.05  0.31]
BAD s0.07 sv 0.87 0.42 upper -0.1117 found -0.1496 a [2.34 1.14 2.72 1.12 0.6 ]
BAD s0.07 sv 0.91 0.32 upper -0.0279 found -0.4866 a [11.36  1.05  0.14  1.08  0.09]
BAD s0.07 sv 0.93 0.25 upper -0.1154 found -0.2487 a [3.62 1.   0.01 1.38 0.  ]
BAD s0.07 sv 0.93 0.26 upper -0.0402 found -0.2528 a [6.82 1.28 0.98 1.04 0.52]
BAD s0.07 sv 0.94 0.19 upper -0.0168 found -0.5002 a [10.48  1.1   0.13  1.09  0.11]
BAD s0.07 sv 0.95 0.17 upper -0.0274 found -0.3873 a [9.74 1.01 0.01 1.11 0.01]
BAD s0.07 sv 0.95 0.18 upper -0.1010 found -0.1126 a [3.6  1.26 1.07 1.09 0.53]
BAD s0.07 sv 0.95 0.18 upper -0.1222 found -0.1574 a [4.12 1.3  0.94 1.08 0.52]
BAD s0.07 sv 0.96 0.01 upper -0.1087 found -0.1342 a [2.86 1.1  1.67 1.2  0.4 ]
BAD s0.07 sv 0.96 0.03 upper -0.0086 found -0.4896 a [2.07 1.79 1.07 1.01 0.92]
BAD s0.08 sv 0.81 0.51 upper -0.0620 found -0.1056 a [2.09 1.42 1.7  1.02 0.85]
BAD s0.08 sv 0.82 0.50 upper -0.0896 found -0.1405 a [2.38 1.18 1.95 1.12 0.6 ]
BAD s0.08 sv 0.90 0.34 upper -0.0182 found -0.3209 a [3.35 1.54 1.12 1.02 0.78]
````

### TOOL CALL Bash  2026-12-24T05:33:52

````
command:
cd /WORK/PC-7700002; python3 - <<'E'
s=open('scratch/ma.py').read()
s=s.replace("ff=np.outer(F[:,0],F[:,0]); I1=np.eye(n)-ff;","ff=np.outer(F[:,0],F[:,0]); I1=sum(np.outer(F[:,1+a],F[:,1+a]) for a in range(min(2,n-1)) if sg[a]>1e-6);")
s=s.replace("z[1]*=rng.choice([1,1,.4]);","z[1]*=rng.choice([1,.4]); z=(np.outer(z[:,1],z[0]) if RK==1 else z); z[:,0]=0;")
s=s.replace("n=int(sys.argv[2]);","n=int(sys.argv[2]); RK=int(sys.argv[4]);")
open('scratch/mb.py','w').write(s)
E
for a in "1 3 60 1" "2 3 60 1" "3 4 60 1" "4 3 60 2" "5 3 60 2"; do set -- $a; timeout 85 python3 -I scratch/mb.py $a > scratch/runs/mb_$1.log 2>&1 & done; wait; for r in "1 2 3" "4 5"; do for i in $r; do cat scratch/runs/mb_$i.log; done | sort | awk '{c[$1]++; if(c[$1]<=7)print} END{for(k in c)print k,c[k]}' | cut -c1-120; done

description:
Retest the field restricted to the used directions

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:34:53

````
[1]   Done                    timeout 85 python3 -I scratch/mb.py $a > scratch/runs/mb_$1.log 2>&1
[2]   Done                    timeout 85 python3 -I scratch/mb.py $a > scratch/runs/mb_$1.log 2>&1
[3]   Done                    timeout 85 python3 -I scratch/mb.py $a > scratch/runs/mb_$1.log 2>&1
[4]-  Done                    timeout 85 python3 -I scratch/mb.py $a > scratch/runs/mb_$1.log 2>&1
[5]+  Done                    timeout 85 python3 -I scratch/mb.py $a > scratch/runs/mb_$1.log 2>&1
BAD s0.05 sv 0.97 0.00 upper -0.0002 found -0.0003 a [ 1.27  1.05 11.67  1.24  0.74]
BAD s0.05 sv 0.97 0.00 upper -0.0017 found -0.0046 a [ 1.    1.06 18.59  1.    1.  ]
BAD s0.05 sv 0.97 0.00 upper -0.0035 found -0.0067 a [ 1.09  1.06 14.21  1.12  0.9 ]
BAD s0.05 sv 0.97 0.00 upper -0.0039 found -0.0104 a [ 1.08  1.06 14.12  1.13  0.91]
BAD s0.06 sv 0.97 0.00 upper -0.0004 found -0.0005 a [ 1.28  1.05 11.    1.24  0.74]
BAD s0.06 sv 0.97 0.00 upper -0.0012 found -0.0032 a [ 1.23  1.06 10.42  1.19  0.79]
BAD s0.06 sv 0.97 0.00 upper -0.0014 found -0.0020 a [ 1.05  1.06 14.69  1.09  0.93]
OK  s0.05 sv 0.97 0.00 upper 0.0006 found 0.0006 a [ 1.    1.05 18.67  1.01  1.  ]
OK  s0.05 sv 0.97 0.00 upper 0.0140 found 0.0081 a [1.64 1.03 8.97 1.34 0.53]
OK  s0.05 sv 0.97 0.00 upper 0.0231 found 0.0106 a [1.58 1.02 9.96 1.51 0.46]
OK  s0.05 sv 0.97 0.00 upper 0.0285 found 0.0242 a [2.24 1.   0.59 1.77 0.03]
OK  s0.06 sv 0.97 0.00 upper 0.0013 found 0.0005 a [ 1.02  1.06 15.68  1.02  0.98]
OK  s0.06 sv 0.97 0.00 upper 0.0015 found 0.0013 a [ 1.01  1.06 15.81  1.01  0.99]
OK  s0.06 sv 0.97 0.00 upper 0.0016 found 0.0016 a [ 1.    1.06 15.89  1.    1.  ]
BAD 53
OK 544
BAD s0.05 sv 0.97 0.02 upper -0.0033 found -0.4983 a [15.31  1.02  0.04  1.07  0.02]
BAD s0.05 sv 0.97 0.12 upper -0.0282 found -0.5032 a [13.02  1.21  0.44  1.04  0.3 ]
BAD s0.06 sv 0.76 0.60 upper -0.0488 found -0.2013 a [3.87 1.56 1.5  1.   0.92]
BAD s0.06 sv 0.85 0.46 upper -0.0546 found -0.2537 a [2.76 1.62 1.58 1.   0.99]
BAD s0.06 sv 0.90 0.35 upper -0.0598 found -0.1626 a [1.29 1.37 2.48 1.   0.96]
BAD s0.06 sv 0.91 0.34 upper -0.0473 found -0.1689 a [1.   1.36 2.78 1.   1.  ]
BAD s0.06 sv 0.91 0.34 upper -0.0614 found -0.1704 a [2.11 1.41 2.03 1.01 0.91]
OK  s0.50 sv 0.70 0.09 upper 0.0158 found 0.0085 a [1.55 1.49 0.84 1.23 0.65]
OK  s0.51 sv 0.63 0.30 upper 0.0054 found 0.0012 a [1.09 2.05 0.83 1.05 0.93]
OK  s0.51 sv 0.69 0.09 upper 0.0073 found 0.0041 a [1.51 1.54 0.78 1.24 0.65]
OK  s0.52 sv 0.69 0.05 upper 0.0223 found 0.0015 a [1.49 1.56 0.8  1.23 0.67]
OK  s0.54 sv 0.62 0.29 upper 0.0104 found 0.0010 a [1.49 1.74 0.68 1.17 0.71]
OK  s0.54 sv 0.64 0.22 upper 0.0251 found 0.0012 a [1.08 2.21 0.87 1.01 1.02]
OK  s0.54 sv 0.65 0.20 upper 0.0273 found 0.0085 a [1.48 1.69 0.69 1.23 0.69]
BAD 259
OK 144
````

### TOOL CALL Bash  2026-12-24T05:35:22

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 05:45 mb.py: field restricted to span(f,z dirs): rank-1 z' works (544 OK, BAD only -.0003.. noise), rank 2 fails to first order in s (tight at s=0 against flips F_U). Fix: use N13=m=eta*u1 (tau_13=0): condition E A al^2 - E A be^2 = 1, extra dims carry xi=eta u1 (cost eta^2 u1u1* x rest <= G x rest).
E
python3 - <<'E'
s=open('scratch/mb.py').read()
s=s.replace("M=np.array([q*al**2,q*be**2]); A=[email redacted](M@M.T+1e-9*np.eye(2),np.array([1,0])-M@A);","k0=q*(al**2-be**2); A=A+k0*(1-k0@A)/(k0@k0+1e-12); eta=q@(A*be**2);")
s=s.replace("pen=np.sum((M@A-[1,0])**2)*1e3","pen=1e3*(k0@A-1)**2")
s=s.replace("q@(A*B*al*be)]),pen","q@(A*B*al*be),eta**2]),pen")
s=s.replace("cr+cr.T]","cr+cr.T,np.kron(g1,np.eye(n)-ff-I1)]")
open('scratch/mc.py','w').write(s)
E
for a in "1 3 60 2" "2 3 60 2" "3 4 60 2" "4 5 60 2" "5 3 60 1"; do set -- $a; timeout 85 python3 -I scratch/mc.py $a > scratch/runs/mc_$1.log 2>&1 & done; wait; for i in 1 2 3 4 5; do echo "== $i"; sort scratch/runs/mc_$i.log | awk '{c[$1]++; if(c[$1]<=5)print} END{for(k in c)print k,c[k]}' | cut -c1-125; done

description:
Add the off-diagonal multiplier to the field and retest

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:36:23

````
Thu Dec 24 05:35:22 UTC 2026
[1]   Done                    timeout 85 python3 -I scratch/mc.py $a > scratch/runs/mc_$1.log 2>&1
[5]+  Done                    timeout 85 python3 -I scratch/mc.py $a > scratch/runs/mc_$1.log 2>&1
[2]   Done                    timeout 85 python3 -I scratch/mc.py $a > scratch/runs/mc_$1.log 2>&1
[3]-  Done                    timeout 85 python3 -I scratch/mc.py $a > scratch/runs/mc_$1.log 2>&1
[4]+  Done                    timeout 85 python3 -I scratch/mc.py $a > scratch/runs/mc_$1.log 2>&1
== 1
BAD s0.05 sv 0.97 0.09 upper -0.0433 found -0.2855 a [2.38 1.48 1.69 1.01 0.95 0.  ]
BAD s0.06 sv 0.96 0.17 upper -0.0083 found -0.4681 a [2.06 1.78 1.44 1.   1.4  0.16]
BAD s0.06 sv 0.97 0.02 upper -0.0867 found -0.0937 a [2.56 1.12 2.2  1.13 0.35 0.03]
BAD s0.07 sv 0.85 0.45 upper -0.0443 found -0.2337 a [3.09 1.52 1.95 1.   1.44 0.24]
BAD s0.07 sv 0.85 0.45 upper -0.0596 found -0.1927 a [2.06 1.51 1.92 1.   1.26 0.08]
OK  s0.47 sv 0.71 0.17 upper 0.0038 found 0.0010 a [1.34 1.53 0.88 1.18 0.53 0.02]
OK  s0.49 sv 0.66 0.27 upper 0.0097 found 0.0095 a [1.43 1.63 0.81 1.14 0.62 0.01]
OK  s0.49 sv 0.68 0.22 upper 0.0075 found 0.0021 a [1.32 1.63 0.82 1.15 0.55 0.02]
OK  s0.49 sv 0.71 0.08 upper 0.0397 found 0.0253 a [1.36 1.44 0.84 1.23 0.37 0.05]
OK  s0.51 sv 0.65 0.26 upper 0.0384 found 0.0051 a [1.34 1.59 0.85 1.16 0.57 0.02]
BAD 135
OK 94
== 2
BAD s0.05 sv 0.95 0.20 upper -0.0481 found -0.1782 a [5.44 1.05 0.64 1.15 0.09 0.01]
BAD s0.06 sv 0.94 0.23 upper -0.0660 found -0.1717 a [3.95 1.3  1.64 1.03 0.69 0.  ]
BAD s0.06 sv 0.97 0.05 upper -0.1962 found -0.1968 a [ 4.2   1.    0.37  1.25 -0.61  0.37]
BAD s0.07 sv 0.93 0.25 upper -0.0645 found -0.1062 a [2.8  1.15 1.77 1.11 0.15 0.12]
BAD s0.07 sv 0.96 0.07 upper -0.0474 found -0.3004 a [3.87 1.39 1.13 1.04 0.54 0.01]
OK  s0.44 sv 0.75 0.04 upper 0.0080 found 0.0013 a [1.42 1.4  0.93 1.24 0.46 0.02]
OK  s0.46 sv 0.67 0.30 upper 0.0042 found 0.0032 a [1.42 1.63 0.83 1.12 0.58 0.02]
OK  s0.49 sv 0.67 0.25 upper 0.0230 found 0.0073 a [0.79 2.33 0.76 1.01 0.83 0.03]
OK  s0.51 sv 0.62 0.33 upper 0.0519 found 0.0114 a [0.85 2.54 0.65 1.   0.92 0.01]
OK  s0.51 sv 0.67 0.22 upper 0.0151 found 0.0084 a [1.3  1.65 0.78 1.15 0.54 0.03]
BAD 125
OK 113
== 3
BAD s0.05 sv 0.95 0.22 upper -0.0189 found -0.3963 a [3.42 1.61 1.91 1.   1.58 0.38]
BAD s0.05 sv 0.96 0.16 upper -0.0693 found -0.1205 a [3.65 1.17 1.8  1.07 0.31 0.06]
BAD s0.05 sv 0.97 0.12 upper -0.0402 found -0.2936 a [8.83 1.18 0.81 1.05 0.46 0.01]
BAD s0.06 sv 0.81 0.53 upper -0.0130 found -0.2104 a [2.87 1.58 2.21 1.   1.69 0.47]
BAD s0.06 sv 0.83 0.50 upper -0.0643 found -0.1390 a [3.02 1.44 1.75 1.01 0.99 0.01]
OK  s0.43 sv 0.75 0.08 upper 0.0131 found 0.0062 a [1.4  1.37 0.9  1.24 0.36 0.04]
OK  s0.48 sv 0.72 0.06 upper 0.0135 found 0.0085 a [1.29 1.48 0.83 1.25 0.46 0.03]
OK  s0.49 sv 0.70 0.15 upper 0.0266 found 0.0066 a [1.36 1.5  0.91 1.22 0.56 0.01]
OK  s0.49 sv 0.70 0.17 upper 0.0240 found 0.0089 a [1.3  1.52 0.85 1.19 0.46 0.04]
OK  s0.49 sv 0.71 0.07 upper 0.0496 found 0.0332 a [1.36 1.44 0.92 1.24 0.5  0.02]
BAD 120
OK 89
== 4
BAD s0.07 sv 0.80 0.54 upper -0.0134 found -0.2587 a [2.87 1.68 1.92 1.   1.68 0.46]
BAD s0.08 sv 0.81 0.51 upper -0.0335 found -0.2203 a [2.32 1.62 1.89 1.   1.52 0.27]
BAD s0.08 sv 0.81 0.52 upper -0.0590 found -0.1135 a [1.13 1.5  1.85 1.01 0.54 0.15]
BAD s0.08 sv 0.81 0.52 upper -0.0678 found -0.1225 a [1.95 1.47 1.77 1.01 0.82 0.01]
BAD s0.08 sv 0.86 0.43 upper -0.0722 found -0.1382 a [2.12 1.44 1.68 1.01 0.72 0.02]
OK  s0.48 sv 0.70 0.16 upper 0.0285 found 0.0107 a [1.31 1.47 0.93 1.2  0.47 0.03]
OK  s0.49 sv 0.69 0.16 upper 0.0058 found 0.0007 a [1.17 1.58 0.85 1.21 0.54 0.02]
OK  s0.51 sv 0.65 0.26 upper 0.0172 found 0.0104 a [1.36 1.68 0.78 1.13 0.56 0.02]
OK  s0.52 sv 0.60 0.34 upper 0.0275 found 0.0190 a [0.81 2.36 0.71 1.01 0.81 0.02]
OK  s0.52 sv 0.68 0.13 upper 0.0055 found 0.0008 a [1.12 1.7  0.7  1.22 0.49 0.04]
BAD 100
OK 78
== 5
BAD s0.05 sv 0.97 0.00 upper
[... 825 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T05:37:04

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:55 mc.py: eta alone does not fix rank 2, small s. KEY: at s=0 two tight fields: (i) independent phases all at once, (ii) time sharing (one z direction at a time, amplitude sqrt2 half the time; cost Zff+2D). Tight for different flips F_U, so a mixture is strictly slack at s=0. Dual test for ww*: E|<g,U xi>|^2 <= 1+F_U[uh] for antiunitary isometries U with w_U perp uh.
  General atoms (q,al,be1,be2,A,B1,B2): E al^2=E be_a^2=1, E A al^2=1+eta, E A be_a^2=eta, E B_a al be_a=1. Test md.py.
E
cat > scratch/md.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); T0=float(sys.argv[3]); K=4
def pt(M): return M.reshape(2,n,2,n).transpose(2,1,0,3).reshape(2*n,2*n)
e=np.eye(n); 
def mats(u1,sg):   # f=e0, z1=sg0*eps1 at e1, z2=sg1*eps2 at e2
    Z=[np.array([sg[0],0.]),np.array([0,sg[1]])]; u=np.kron(u1,e[0])+sum(np.kron(Z[a],e[1+a]) for a in (0,1)); U=u.reshape(2,n)
    o=lambda a,b,c,d:np.kron(np.outer(a,b),np.outer(c,d)); sy=lambda M:M+M.T
    M=[o(u1,u1,e[0],e[0])]+[o(u1,u1,e[1+a],e[1+a]) for a in (0,1)]+[o(Z[a],Z[a],e[0],e[0]) for a in (0,1)]+[o(Z[a],Z[a],e[1+b],e[1+b]) for a in (0,1) for b in (0,1)]+[sy(o(Z[0],Z[1],e[1],e[2]))]+[sy(o(u1,Z[a],e[0],e[1+a])) for a in (0,1)]+[np.kron(np.outer(u1,u1),np.diag([0.]*3+[1.]*(n-3)))]
    return u,np.outer(u,u)+np.kron(U@U.T,np.eye(n))+.5*np.eye(2*n),np.array(M)
def moments(p):
    p=p.reshape(7,K); q=np.exp(p[0]); q/=q.sum(); al,b1,b2=[np.sqrt(x*x+1e-9) for x in p[1:4]]; al,b1,b2=[x/np.sqrt(q@x**2) for x in (al,b1,b2)]; A=p[4]
    V=np.array([q*(al**2-b1**2),q*(al**2-b2**2)]); r=np.array([1.,1.])-V@A; A=[email redacted](V@V.T+1e-8*np.eye(2),r); pen=1e4*np.sum((V@A-1)**2); eta=q@(A*b1**2)
    B=[]
    for x,b in ((p[5],b1),(p[6],b2)): k=q*al*b; B.append(x+k*(1-k@x)/(k@k))
    bb=(b1,b2); m=[q@(A*al)**2]+[q@(A*b)**2 for b in bb]+[q@(B[a]*al)**2 for a in (0,1)]+[q@(B[a]*bb[b])**2 for a in (0,1) for b in (0,1)]+[q@(B[0]*B[1]*b1*b2)]+[q@(A*B[a]*al*bb[a]) for a in (0,1)]+[eta**2]
    return np.array(m),pen
def ev(R,W):
    L=np.array([R+np.outer(w,w) for w in W]); LT=L.reshape(-1,2,n,2,n).transpose(0,3,2,1,4).reshape(-1,2*n,2*n); return np.linalg.eigvalsh(np.concatenate([L,LT]))
def worst(R,u,m=6):
    b=9
    def f(z): w=z-u*(u@z)/(u@u); return ev(R,[w/np.linalg.norm(w)]).min()
    out=[]
    for _ in range(m):
        r=minimize(f,rng.normal(size=2*n),method='L-BFGS-B',options=dict(maxiter=50)); w=r.x-u*(u@r.x)/(u@u); out.append((r.fun,w/np.linalg.norm(w)))
    out.sort(key=lambda t:t[0]); return out[0][0],[o[1] for o in out[:3]]
P0=np.array([[0,0,0,-1.],[1,1,1,1.],[1,1.4,.05,.1],[1,.05,1.4,.1],[0,0,0,2.],[1,1,.1,0],[1,.1,1,0]]).reshape(-1)
def solve(u1,sg,T=12):
    u,R0,M=mats(u1,sg); W=[]; p=P0.copy(); t0=time.time(); best=-9
    a,_=moments(p); W+=worst(R0-np.tensordot(a,M,1),u)[1]
    while time.time()-t0<T:
        def f(p,be=400.):
            a,pen=moments(p); E=ev(R0-np.tensordot(a,M,1),W).ravel(); mn=E.min(); return pen-mn+np.log(np.sum(np.exp(-be*(E-mn))))/be
        r=min((minimize(f,p+sc*rng.normal(size=p.size),method='L-BFGS-B',options=dict(maxiter=60)) for sc in (0,.2)),key=lambda r:r.fun); p=r.x
        a,pen=moments(p); R=R0-np.tensordot(a,M,1); b,ws=worst(R,u); up=ev(R,W).min()
        if pen<1e-6 and b>best: best=b; pb=p.copy(); ab=a
        if best>1e-6: break
        W+=ws
    return best,up,(ab if best>-9 else a),(pb if best>-9 else p)
if __name__=="__main__":
    t1=time.time()
    while time.time()-t1<T0:
        s=rng.choice([.03,.1,.2,.35,.5,.7]); ph=rng.uniform(0,np.pi/2); c=rng.uniform(0,np.pi/4); b,up,a,p=solve(np.sqrt(s)*np.array([np.cos(ph),np.sin(ph)]),np.sqrt(1-s)*np.array([np.cos(c),np.sin(c)]))
        print('OK ' if b>-1e-6 else 'BAD','s%.2f ph%.2f sv %.2f %.2f'%(s,ph,np.cos(c),np.sin(c)),'found %.4f upper %.4f'%(b,up),'a',np.round(a,2),flush=True)
E
for a in "1 3 60" "2 3 60" "3 3 60" "4 4 60" "5 4 60"; do set -- $a; timeout 88 python3 -I scratch/md.py $a > scratch/runs/md_$1.log 2>&1 & done; wait; cat scratch/runs/md_?.log | sort | cut -c1-150 | head -45

description:
Test mixed phase and time-sharing fields

timeout:
95000
````

### TOOL RESULT  2026-12-24T05:38:05

````
[1]   Done                    timeout 88 python3 -I scratch/md.py $a > scratch/runs/md_$1.log 2>&1
[2]   Done                    timeout 88 python3 -I scratch/md.py $a > scratch/runs/md_$1.log 2>&1
[3]   Done                    timeout 88 python3 -I scratch/md.py $a > scratch/runs/md_$1.log 2>&1
[5]+  Done                    timeout 88 python3 -I scratch/md.py $a > scratch/runs/md_$1.log 2>&1
[4]+  Done                    timeout 88 python3 -I scratch/md.py $a > scratch/runs/md_$1.log 2>&1
  0.  ]
  0.  ]
  0.  ]
  0.  ]
  0.02]
  0.03]
  0.03]
  0.04]
  0.06]
  0.1 ]
  0.11]
  0.11]
  0.13]
  0.15]
 0.00000e+00 1.32412e+03 2.08630e+02 8.50000e-01 6.60000e-01 1.15000e+00
 1.0000e-02 2.7584e+02 2.7500e+00 1.3900e+00 4.0000e-01 7.8000e-01
 1.0000e-02]
 1.000e-02 1.162e+01 0.000e+00 4.500e-01 1.150e+00 1.000e-02]
 1.090e+00 1.724e+01 3.100e-01 6.300e-01 9.000e-02 1.000e-02]
 1.204e+01 1.270e+00 8.300e-01 3.700e-01 1.270e+00 1.000e-02]
 5.00000e-02]
 5.429e+01 1.250e+00 1.000e+00 6.900e-01 6.900e-01 1.000e-01]
 6.503e+01 6.610e+00 1.350e+00 3.100e-01 5.800e-01 3.000e-02]
OK  s0.03 ph0.09 sv 0.99 0.14 found 0.0070 upper 0.0080 a [ 0.66 24.87  0.94  1.04  2.57  1.    0.63  2.48  1.14  1.    0.81  0.81
OK  s0.03 ph0.11 sv 0.89 0.45 found 0.0181 upper 0.0771 a [ 1.41 10.31  1.79  1.12  1.3   1.04  0.69  1.17  1.28  0.9   1.15  0.8
OK  s0.03 ph0.11 sv 0.95 0.31 found 0.0247 upper 0.0434 a [ 0.51 20.03  1.09  1.05  2.03  1.09  0.57  2.42  1.01  1.    0.61  0.65
OK  s0.03 ph0.13 sv 0.77 0.64 found 0.0395 upper 0.0858 a [1.99 3.99 5.29 1.08 1.18 1.37 0.69 0.78 1.31 0.73 0.32 0.71 0.07]
OK  s0.03 ph0.25 sv 0.83 0.56 found 0.0214 upper 0.0711 a [3.34 6.27 2.11 1.09 1.18 1.43 0.75 0.9  1.29 0.82 1.12 0.95 0.14]
OK  s0.03 ph0.27 sv 0.72 0.69 found 0.0016 upper 0.1035 a [1.62 5.11 4.82 1.14 1.18 1.57 0.58 0.66 1.31 0.62 0.79 0.82 0.  ]
OK  s0.03 ph0.28 sv 0.78 0.62 found 0.0289 upper 0.0863 a [0.3  5.34 7.2  1.15 1.2  1.3  0.63 0.73 1.35 0.67 0.34 0.64 0.26]
OK  s0.03 ph0.30 sv 0.77 0.64 found 0.0353 upper 0.0862 a [2.44 3.46 4.53 1.08 1.18 1.4  0.71 0.81 1.28 0.76 0.32 0.72 0.04]
OK  s0.03 ph0.41 sv 0.92 0.40 found 0.0346 upper 0.0640 a [1.73 7.32 1.96 1.06 1.52 1.23 0.63 1.32 1.09 0.91 0.61 0.96 0.  ]
OK  s0.03 ph0.45 sv 0.72 0.69 found 0.0390 upper 0.0760 a [3.3  3.22 4.33 1.12 1.07 1.3  0.74 0.87 1.39 0.79 0.49 0.44 0.01]
OK  s0.03 ph0.50 sv 0.95 0.31 found 0.0123 upper 0.0531 a [ 0.93 10.35  1.73  1.08  1.62  1.03  0.67  1.5   1.    0.99  0.76  0.86
OK  s0.03 ph0.53 sv 0.80 0.60 found 0.0159 upper 0.0786 a [0.75 4.4  6.27 1.13 1.23 1.48 0.57 0.72 1.28 0.64 0.5  0.92 0.06]
OK  s0.03 ph0.67 sv 0.80 0.61 found 0.0076 upper 0.0939 a [1.65 7.53 3.16 1.13 1.2  1.47 0.54 0.77 1.35 0.64 0.94 0.76 0.  ]
OK  s0.03 ph0.72 sv 0.88 0.47 found 0.0344 upper 0.0731 a [2.15 7.6  1.8  1.07 1.32 1.33 0.58 1.1  1.28 0.8  0.68 0.7  0.  ]
OK  s0.03 ph0.77 sv 0.98 0.19 found 0.0047 upper 0.0074 a [ 0.8  16.56  0.57  1.05  2.97  1.02  0.36  2.86  1.01  1.01  0.57  0.58
OK  s0.03 ph0.85 sv 0.96 0.27 found 0.0110 upper 0.0432 a [1.97 8.72 1.04 1.05 2.11 1.24 0.49 1.89 1.01 0.96 0.82 1.24 0.03]
OK  s0.03 ph1.05 sv 0.93 0.38 found 0.0238 upper 0.0796 a [2.17 7.   1.75 1.02 1.75 1.38 0.55 1.51 1.02 0.91 0.46 1.22 0.01]
OK  s0.03 ph1.17 sv 0.98 0.21 found 0.0205 upper 0.0476 a [2.24 9.92 0.57 1.01 3.2  1.49 0.3  3.02 1.01 0.94 0.53 1.26 0.03]
OK  s0.03 ph1.25 sv 1.00 0.00 found 0.0092 upper 0.0292 a [2.25000e+00 1.45600e+01 5.00000e-02 1.01000e+00 1.41962e+03 1.41000e+00
OK  s0.03 ph1.51 sv 1.00 0.02 found 0.0195 upper 0.0243 a [ 3.81  0.15  0.15  1.   24.36  1.56  0.07 38.98  1.7   1.56  0.39  0.39
OK  s0.03 ph1.55 sv 0.94 0.34 found 0.0276 upper 0.0833 a [2.4  7.05 1.53 1.02 1.87 1.36 0.52 1.63 1.02 0.92 0.58 1.31 0.03]
OK  s0.03 ph1.57 sv 1.00 0.00 found 0.0198 upper 0.0243 a [4.6  0.5  0.15 1.   1.15 1.75 0.48 1.11 2.51 0.73 0.39 0.38 0.15]
````

## ASSISTANT  2026-12-24T05:38:07

Excellent: it's feasible with positive margin even at small `s`. Counting any failures across the full range:

### TOOL CALL Bash  2026-12-24T05:38:10

````
command:
cd /WORK/PC-7700002; grep -c "^OK" scratch/runs/md_?.log; grep -h "^BAD" scratch/runs/md_?.log | cut -c1-120 | head; echo ---; for s in 0.10 0.20 0.35 0.50 0.70; do grep -h "^OK  s$s" scratch/runs/md_?.log | cut -c1-140 | sort -t'd' -k3 | head -3; done
cat >> notes.md <<'E'
- 06:00 md.py: with mixed phase + time-share atoms (4 atoms) certificate for (A) found for (nearly) all uh in canonical position (n=3,4), positive margins .005-.04, also for small s. So (A) true with explicit-type fields. TODO: closed form, then (B) or a strengthened (A) to close the last .0005 in the scalar system.
E

description:
Count failures of the mixed field
````

### TOOL RESULT  2026-12-24T05:38:10

````
scratch/runs/md_1.log:34
scratch/runs/md_2.log:36
scratch/runs/md_3.log:25
scratch/runs/md_4.log:27
scratch/runs/md_5.log:33
---
OK  s0.10 ph0.17 sv 1.00 0.10 found 0.0052 upper 0.0172 a [0.66 7.47 0.24 1.13 5.86 1.   0.19 5.19 1.   1.   0.81 0.81 0.04]
OK  s0.10 ph0.26 sv 0.78 0.62 found 0.0162 upper 0.0342 a [1.3  2.71 2.18 1.21 1.3  1.34 0.72 0.85 1.38 0.78 0.49 0.54 0.07]
OK  s0.10 ph0.27 sv 0.79 0.61 found 0.0117 upper 0.0389 a [1.4  2.52 2.13 1.21 1.33 1.34 0.7  0.84 1.39 0.77 0.52 0.62 0.04]
OK  s0.20 ph0.01 sv 0.98 0.21 found 0.0281 upper 0.0390 a [0.92 3.97 1.32 1.25 1.78 1.   0.71 1.42 1.   1.   0.96 0.96 0.  ]
OK  s0.20 ph0.20 sv 0.88 0.47 found 0.0173 upper 0.0227 a [0.93 2.35 1.16 1.28 1.73 1.27 0.61 1.15 1.32 0.84 0.58 0.67 0.05]
OK  s0.20 ph0.28 sv 0.98 0.20 found 0.0203 upper 0.0264 a [0.48 3.4  0.71 1.3  2.63 1.   0.5  2.02 1.   1.   0.69 0.69 0.09]
OK  s0.35 ph0.01 sv 0.94 0.34 found 0.0455 upper 0.0950 a [0.7  2.14 0.68 1.47 2.53 1.   0.64 1.74 1.   1.   0.84 0.84 0.03]
OK  s0.35 ph0.01 sv 1.00 0.01 found 0.0493 upper 0.0514 a [0.73 2.33 0.17 1.43 7.97 1.   0.19 5.57 1.   1.   0.86 0.86 0.02]
OK  s0.35 ph0.02 sv 0.90 0.43 found 0.0065 upper 0.1343 a [0.47 1.33 1.33 1.77 1.72 1.22 0.59 0.76 1.82 0.67 0.53 0.49 0.17]
OK  s0.50 ph0.09 sv 0.96 0.29 found 0.0178 upper 0.1636 a [0.84 0.84 0.51 1.68 2.82 1.44 0.41 1.09 2.02 0.67 0.45 0.62 0.07]
OK  s0.50 ph0.11 sv 0.92 0.40 found 0.0655 upper 0.1112 a [0.8  0.92 0.57 1.87 2.4  1.28 0.64 1.04 1.69 0.76 0.64 0.63 0.05]
OK  s0.50 ph0.13 sv 0.87 0.50 found 0.0114 upper 0.3044 a [0.74 0.87 0.71 2.17 2.44 1.   0.89 1.12 1.   1.   0.86 0.86 0.02]
OK  s0.70 ph0.03 sv 0.99 0.10 found 0.0024 upper 0.1992 a [0.46 0.97 0.97 2.16 2.23 1.   1.   1.04 1.   1.   0.68 0.68 0.11]
OK  s0.70 ph0.06 sv 0.82 0.57 found 0.0429 upper 0.3126 a [0.69 0.49 0.71 2.27 2.87 1.89 0.61 0.59 1.18 0.6  0.54 0.9  0.04]
OK  s0.70 ph0.07 sv 0.99 0.12 found 0.1210 upper 0.2014 a [ 0.46  0.97  0.16  2.16 18.25  1.    0.12  8.46  1.    1.    0.68  0.68
````

### TOOL CALL Bash  2026-12-24T05:39:51

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 05:55 true: md: 155 OK, 0 BAD. But w cannot be discarded (single-vector claim false), closed form is messy. Near-critical analysis: at h2->0 the target only needs t1^2 <= h1+K h2 with K up to ~4. Testing scalar system with (A_K)+(S family).
E
python3 - <<'E'
s=open('scratch/sc2.py').read()
s=s.replace("    if 'H' in mode:","    if 'K' in mode:\n        Kc=float(mode.split('K')[1]); t1=min(t1,h1+Kc*h2); t2=min(t2,h2+Kc*h1)\n    if 'Q' in mode:\n        t1=min([t1]+[k*(h1-1)+1.02*g for k,g in KG]); t2=min([t2]+[k*(h2-1)+1.02*g for k,g in KG])\n    if 'H' in mode:",1)
s=s.replace("    if 'S' in mode:\n        KG=","    KG=",1).replace("(1.,1.27771)]\n        t1=min(","(1.,1.27771)]\n    if 'S' in mode:\n        t1=min(",1)
open('scratch/sc3.py','w').write(s)
E
sed -n 8,24p scratch/sc3.py | cut -c1-120
for m in SK1 SK1.5 SK2 SK3 QK1.5; do timeout 58 python3 -I scratch/sc3.py 3 40 $m & done; wait

description:
Test weaker two-vector constraints in the scalar system

timeout:
65000
````

### TOOL RESULT  2026-12-24T05:40:31

````
Thu Dec 24 05:39:51 UTC 2026
    if 'A' in mode: t1=min(t1,H); t2=min(t2,H)
    KG=[(0,2.),(.2,1.17828),(.4,1.15492),(.5,1.15715),(.6,1.16716),(.7,1.18441),(.8,1.20865),(.9,1.23977),(1.,1.27771)]
    if 'S' in mode:
        t1=min([t1]+[k*(h1-1)+g for k,g in KG]); t2=min([t2]+[k*(h2-1)+g for k,g in KG])
    if 'K' in mode:
        Kc=float(mode.split('K')[1]); t1=min(t1,h1+Kc*h2); t2=min(t2,h2+Kc*h1)
    if 'Q' in mode:
        t1=min([t1]+[k*(h1-1)+1.02*g for k,g in KG]); t2=min([t2]+[k*(h2-1)+1.02*g for k,g in KG])
    if 'H' in mode:
        t1=min(t1,h1+1); t2=min(t2,h2+1)
    if 'B' in mode:  # t1^2+t2^2<=H: optimise split
        A=l1*m1;B=l2*m2; a1=min(t1,H*A/(A+B+1e-15)); a2=min(t2,H-a1); a1=min(t1,H-a2); t1,t2=a1,a2
    X=-(l1*(h1-1)+l2*(h2-1)); J=2*np.sqrt(l1*m1*t1)+2*np.sqrt(l2*m2*t2); T=m1*T1+m2*T2
    v=X+b*J-b*b*T-1-b
    return (v,dict(m1=m1,m2=m2,h1=h1,h2=h2,T1=T1,T2=T2,b=b,t1=t1**.5,t2=t2**.5)) if full else -v
best=9;t0=time.time();k=0
while time.time()-t0<T0:
QK1.5 1587 max 0.002348 {'m1': 0.3891, 'm2': 0.0907, 'h1': 0.8268, 'h2': 0.1732, 'T1': 0.3142, 'T2': 0.6854, 'b': 0.8856, 't1': 1.0424, 't2': 0.5403}
SK1 1815 max 0.000463 {'m1': 0.3533, 'm2': 0.1361, 'h1': 0.7393, 'h2': 0.2607, 'T1': 0.3527, 'T2': 0.647, 'b': 0.9507, 't1': 1.0, 't2': 0.6553}
SK3 1490 max 0.007023 {'m1': 0.4451, 'm2': 0.03, 'h1': 0.9371, 'h2': 0.0629, 'T1': 0.2012, 'T2': 0.7981, 'b': 0.7458, 't1': 1.061, 't2': 0.3362}
SK1.5 1712 max 0.002109 {'m1': 0.0788, 'm2': 0.4032, 'h1': 0.152, 'h2': 0.848, 'T1': 0.729, 'T2': 0.2688, 'b': 0.8866, 't1': 0.5127, 't2': 1.0373}
[1]   Done                    timeout 58 python3 -I scratch/sc3.py 3 40 $m
[5]+  Done                    timeout 58 python3 -I scratch/sc3.py 3 40 $m
SK2 1521 max 0.004013 {'m1': 0.4251, 'm2': 0.0526, 'h1': 0.8955, 'h2': 0.1045, 'T1': 0.2333, 'T2': 0.7667, 'b': 0.8262, 't1': 1.0509, 't2': 0.4296}
[2]   Done                    timeout 58 python3 -I scratch/sc3.py 3 40 $m
[4]+  Done                    timeout 58 python3 -I scratch/sc3.py 3 40 $m
[3]+  Done                    timeout 58 python3 -I scratch/sc3.py 3 40 $m
````

### TOOL CALL Bash  2026-12-24T05:43:53

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:00 true. KEY SPLIT: rho_b(P)=S P S+b P_A x1+c diag(1,1,0)x1 (tr N=1+b for rank 2, gives target) = (1-b)[[1/2,P12],[P21,1/2]] (separable, ||P12||<=1/2, any row basis) + sum_c R_b(v_c),
  R_b(v)=b[vv*+v_A x1-(1-b)E33 x y3y3*]+(1-b)[E11 x y1y1*+E22 x y2y2*]. LINEAR in P. If R_b(v) is separable for every v (or in a good common row basis) the target is proved for all n. Test rb.py.
E
cat > scratch/rb.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); T0=float(sys.argv[3])
def pt(R,n): return R.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n)
def Rb(v,b,n):
    Y=v.reshape(3,n); D=np.kron(np.diag([0,0,1.]),np.outer(Y[2],Y[2].conj())); E=sum(np.kron(np.diag(np.eye(3)[i]),np.outer(Y[i],Y[i].conj())) for i in (0,1))
    return b*(np.outer(v,v.conj())+np.kron([email redacted]().T,np.eye(n))-(1-b)*D)+(1-b)*E
def f(z,full=False):
    b=.5+.5*np.sin(z[0]); v=z[1:3*n+1]+1j*z[3*n+1:]; v=v/np.linalg.norm(v); R=Rb(v,b,n); a=(np.linalg.eigvalsh(R)[0],np.linalg.eigvalsh(pt(R,n))[0])
    return (a,b,v) if full else min(a)
best=9;t0=time.time();k=0
while time.time()-t0<T0:
    r=minimize(f,rng.normal(size=6*n+1),method='L-BFGS-B',options=dict(maxiter=150)); k+=1
    if r.fun<best: best=r.fun; z=r.x
a,b,v=f(z,True); print('n',n,k,'min PSD/PT eig',a,'b %.3f'%b); 
if best<-1e-9: print(np.round(np.abs(v.reshape(3,n)),3).tolist())
E
for a in "1 2" "2 3" "3 3" "4 4" "5 5"; do timeout 60 python3 -I scratch/rb.py $a 35 & done; wait

description:
Test positivity of the single-vector operator and its partial transpose

timeout:
70000
````

### TOOL RESULT  2026-12-24T05:44:28

````
Thu Dec 24 05:43:53 UTC 2026
n 5 642 min PSD/PT eig (np.float64(-0.0071523236676517875), np.float64(-0.03571428568922798)) b 0.500
[[0.33, 0.157, 0.123, 0.359, 0.093], [0.244, 0.08, 0.389, 0.243, 0.098], [0.244, 0.248, 0.311, 0.44, 0.131]]
n 2 2062 min PSD/PT eig (np.float64(-0.007152402108664778), np.float64(-0.03571428571410517)) b 0.500
[[0.266, 0.464], [0.141, 0.516], [0.315, 0.574]]
n 3 1263 min PSD/PT eig (np.float64(-0.007152422722150001), np.float64(-0.03571428571262644)) b 0.500
[[0.416, 0.277, 0.189], [0.304, 0.222, 0.38], [0.244, 0.258, 0.55]]
n 4 867 min PSD/PT eig (np.float64(-0.007152511346454752), np.float64(-0.03571428571166032)) b 0.500
[[0.441, 0.182, 0.109, 0.216], [0.472, 0.135, 0.21, 0.018], [0.491, 0.159, 0.312, 0.255]]
n 3 1254 min PSD/PT eig (np.float64(-0.007152366836118439), np.float64(-0.03571428571082405)) b 0.500
[[0.385, 0.296, 0.223], [0.231, 0.316, 0.364], [0.17, 0.424, 0.469]]
[1]   Done                    timeout 60 python3 -I scratch/rb.py $a 35
[5]+  Done                    timeout 60 python3 -I scratch/rb.py $a 35
[2]   Done                    timeout 60 python3 -I scratch/rb.py $a 35
[3]-  Done                    timeout 60 python3 -I scratch/rb.py $a 35
[4]+  Done                    timeout 60 python3 -I scratch/rb.py $a 35
````

### TOOL CALL Bash  2026-12-24T05:44:49

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:03 rb.py: R_b(v) in a FIXED row basis fails slightly (-1/28 at b=.5, product-like vectors with a wrong row basis). Product a x g with a2=0: det=b(1-b)^2>=0 ok. Row basis is free: test best common row basis for rank-2 P (rc.py).
E
cat > scratch/rc.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); T0=float(sys.argv[3]); r=int(sys.argv[4])
def pt(R,n): return R.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n)
def uu(t,p): return np.array([[np.cos(t),-np.sin(t)*np.exp(-1j*p)],[np.sin(t)*np.exp(1j*p),np.cos(t)]])
def Rst(V,b,n,U):   # rest after removing (1-b)[1/2,P12;.,1/2] in the row basis given by U
    W=V.reshape(3,n,-1).copy(); W[:2]=np.einsum('ij,jak->iak',U.conj().T,W[:2]); Z=W.reshape(3*n,-1); P=[email redacted]().T; A=np.einsum('iak,jak->ij',W,W.conj())
    M=np.zeros_like(P)
    for i in (0,1): M[i*n:(i+1)*n,i*n:(i+1)*n]=(1-b)*P[i*n:(i+1)*n,i*n:(i+1)*n]
    M[2*n:,2*n:]=-b*(1-b)*P[2*n:,2*n:]; return M+b*(P+np.kron(A,np.eye(n)))
def me(V,b,n,x): R=Rst(V,b,n,uu(*x)); return min(np.linalg.eigvalsh(R)[0],np.linalg.eigvalsh(pt(R,n))[0])
GR=[(t,p) for t in np.linspace(0,np.pi/2,6)[:-1] for p in np.linspace(0,2*np.pi,8)[:-1]]
def best(V,b,n,fine=True):
    v=[(me(V,b,n,x),x) for x in GR]; v.sort(key=lambda t:-t[0]); 
    if v[0][0]>-1e-9 or not fine: return v[0]
    o=max(((-q.fun,q.x) for q in (minimize(lambda x:-me(V,b,n,x),x0,method='Nelder-Mead',options=dict(maxiter=120)) for _,x0 in v[:2])),key=lambda t:t[0]); return o
def mk(z):
    b=.5+.5*np.sin(z[0]); G=(z[1:3*n*r+1]+1j*z[3*n*r+1:]).reshape(3*n,r); return np.linalg.qr(G)[0],b
t0=time.time(); w=9; k=0; bad=0; zb=None
while time.time()-t0<T0*.5:
    z=rng.normal(size=6*n*r+1)*np.exp(rng.normal(size=6*n*r+1)*rng.choice([0,1])); V,b=mk(z); q=best(V,b,n)[0]; k+=1; bad+=q<-1e-8
    if q<w: w=q; zb=z
print('n',n,'r',r,k,'random worst %.5f bad %d'%(w,bad),flush=True)
z=zb; step=.3   # adversarial random search
while time.time()-t0<T0:
    y=z+step*rng.normal(size=z.size)*(rng.random(z.size)<.3); V,b=mk(y); q=best(V,b,n)[0]
    if q<w: w=q; z=y; step=min(1,step*1.5)
    else: step=max(.01,step*.97)
print('n',n,'r',r,'adversarial worst %.5f'%w,'b %.3f'%mk(z)[1],flush=True)
E
for a in "1 2 60 2" "2 3 60 2" "3 3 60 2" "4 4 60 2" "5 3 60 1"; do timeout 85 python3 -I scratch/rc.py $a & done; wait

description:
Test best common row basis for rank-two projectors

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:45:49

````
n 3 r 2 14760 random worst 0.00000 bad 0
n 2 r 2 16006 random worst 0.00000 bad 0
n 4 r 2 13209 random worst 0.00000 bad 0
n 3 r 2 14723 random worst 0.00000 bad 0
n 3 r 1 2221 random worst -0.01336 bad 2220
n 2 r 2 adversarial worst 0.00000 b 0.000
n 3 r 2 adversarial worst -0.00000 b 0.000
n 3 r 1 adversarial worst -0.01398 b 0.539
n 3 r 2 adversarial worst -0.00000 b 0.000
n 4 r 2 adversarial worst -0.00000 b 0.000
[1]   Done                    timeout 85 python3 -I scratch/rc.py $a
[3]   Done                    timeout 85 python3 -I scratch/rc.py $a
[4]-  Done                    timeout 85 python3 -I scratch/rc.py $a
[5]+  Done                    timeout 85 python3 -I scratch/rc.py $a
[2]+  Done                    timeout 85 python3 -I scratch/rc.py $a
````

### TOOL CALL Bash  2026-12-24T05:45:59

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:06 rc.py: with best common row basis, rank-2 P: 0 bad of 58,000 random (rank-1 v alone: always slightly bad, -.013). Redo adversarial at fixed b.
E
sed -e "s/b=.5+.5\*np.sin(z\[0\]); G=/b=BB; G=/" -e "s/r=int(sys.argv\[4\])/r=int(sys.argv[4]); BB=float(sys.argv[5])/" scratch/rc.py > scratch/rd.py
cat >> scratch/rd.py <<'E'
V,b=mk(z); q=best(V,b,n); W=V.reshape(3,n,-1).copy(); W[:2]=np.einsum('ij,jak->iak',uu(*q[1]).conj().T,W[:2]); A=[W[i].conj().T@W[i] for i in range(3)]
print('b',b,'q %.6f'%q[0],'mu',np.round(np.linalg.eigvalsh(A[2]),4),'comm(A1,A3) %.4f'%np.abs(A[0]@A[2]-A[2]@A[0]).max(),'l1 eig',np.round(np.linalg.eigvalsh(A[0]),3),'s12',np.round(np.linalg.svd(W[0].conj().T@W[1])[1],3))
E
for a in "1 2 70 2 .5" "2 3 70 2 .5" "3 3 70 2 .2" "4 3 70 2 .8" "5 4 70 2 .6"; do timeout 88 python3 -I scratch/rd.py $a & done; wait

description:
Adversarial search at fixed b for the common row basis

timeout:
93000
````

### TOOL RESULT  2026-12-24T05:47:09

````
n 3 r 2 17377 random worst 0.00024 bad 0
n 3 r 2 17176 random worst 0.00027 bad 0
n 4 r 2 15262 random worst 0.00045 bad 0
n 2 r 2 19449 random worst 0.00015 bad 0
n 3 r 2 17223 random worst 0.00009 bad 0
n 3 r 2 adversarial worst -0.00150 b 0.200
n 4 r 2 adversarial worst 0.00000 b 0.600
b 0.6 q 0.000000 mu [0.0005 0.0556] comm(A1,A3) 0.0065 l1 eig [0.02  0.996] s12 [0.853 0.002]
n 2 r 2 adversarial worst -0.00000 b 0.500
b 0.5 q -0.000000 mu [0.     0.0047] comm(A1,A3) 0.0005 l1 eig [0.001 0.995] s12 [0.989 0.   ]
n 3 r 2 adversarial worst 0.00000 b 0.500
b 0.5 q 0.000000 mu [0.0044 0.0979] comm(A1,A3) 0.0077 l1 eig [0.064 0.992] s12 [0.814 0.009]
n 3 r 2 adversarial worst 0.00000 b 0.800
b 0.2 q -0.001501 mu [0.0034 0.1601] comm(A1,A3) 0.0205 l1 eig [0.351 0.615] s12 [0.521 0.356]
b 0.8 q 0.000000 mu [0.0001 0.0544] comm(A1,A3) 0.0112 l1 eig [0.006 0.928] s12 [0.936 0.009]
[1]   Done                    timeout 88 python3 -I scratch/rd.py $a
[5]+  Done                    timeout 88 python3 -I scratch/rd.py $a
[2]   Done                    timeout 88 python3 -I scratch/rd.py $a
[3]-  Done                    timeout 88 python3 -I scratch/rd.py $a
[4]+  Done                    timeout 88 python3 -I scratch/rd.py $a
````

### TOOL CALL Bash  2026-12-24T05:47:35

````
command:
cd /WORK/PC-7700002; date -u; python3 - <<'E'
s=open('scratch/rd.py').read()
i=s.index("V,b=mk(z); q=best(V,b,n); W=")
s=s[:i]+'''
F=[(me(V,b,n,x),x) for V,b in [mk(z)] for x in [(t,p) for t in np.linspace(0,np.pi/2,40) for p in np.linspace(0,2*np.pi,60)]]
F.sort(key=lambda t:-t[0]); V,b=mk(z); o=max((-q.fun for q in (minimize(lambda x:-me(V,b,n,x),x0,method='Nelder-Mead',options=dict(maxiter=400,xatol=1e-9,fatol=1e-12)) for _,x0 in F[:6])))
print('b',b,'global best basis margin %.6f'%o)
P=[email redacted]().T; S=np.kron(np.diag([1,1,b]),np.eye(n)); A=np.einsum('iaja->ij',P.reshape(3,n,3,n)); R=S@P@S+np.kron(b*A+(1-b)/2*np.diag([1,1,0]),np.eye(n)); print('rho_b itself: min eig %.6f PT %.6f'%(np.linalg.eigvalsh(R)[0],np.linalg.eigvalsh(pt(R,n))[0]))
'''
open('scratch/re.py','w').write(s)
E
for a in "1 3 60 2 .2" "2 3 60 2 .3" "3 3 60 2 .1" "4 2 60 2 .2" "5 4 60 2 .2"; do timeout 90 python3 -I scratch/re.py $a & done; wait

description:
Refine the worst cases with a global basis search

timeout:
95000
````

### TOOL RESULT  2026-12-24T05:48:36

````
Thu Dec 24 05:47:35 UTC 2026
n 2 r 2 16243 random worst 0.00027 bad 0
n 3 r 2 15031 random worst 0.00012 bad 0
n 4 r 2 13298 random worst 0.00055 bad 0
n 3 r 2 14873 random worst 0.00009 bad 0
n 3 r 2 14782 random worst 0.00015 bad 0
n 2 r 2 adversarial worst -0.00000 b 0.200
n 3 r 2 adversarial worst -0.00081 b 0.100
n 4 r 2 adversarial worst -0.00000 b 0.200
n 3 r 2 adversarial worst -0.00512 b 0.300
n 3 r 2 adversarial worst -0.00311 b 0.200
b 0.2 global best basis margin 0.000056
rho_b itself: min eig 0.015468 PT 0.012398
b 0.1 global best basis margin 0.000102
rho_b itself: min eig 0.016785 PT 0.015569
b 0.3 global best basis margin -0.004867
rho_b itself: min eig 0.076255 PT 0.062139
b 0.2 global best basis margin -0.003112
rho_b itself: min eig 0.041646 PT 0.033705
b 0.2 global best basis margin 0.000003
rho_b itself: min eig 0.013650 PT 0.009462
[1]   Done                    timeout 90 python3 -I scratch/re.py $a
[4]-  Done                    timeout 90 python3 -I scratch/re.py $a
[2]   Done                    timeout 90 python3 -I scratch/re.py $a
[3]-  Done                    timeout 90 python3 -I scratch/re.py $a
[5]+  Done                    timeout 90 python3 -I scratch/re.py $a
````

### TOOL CALL Bash  2026-12-24T05:48:48

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:12 rd/re.py: common-basis split fails slightly adversarially (-.005 at b=.3,n=3) although rho_b(P) has PPT margin +.06. Improve: weight om in [1-b, c/||P12||] of the contraction part [c,om P12;.,c] (rf.py).
E
python3 - <<'E'
s=open('scratch/re.py').read()
s=s.replace("def Rst(V,b,n,U):","def Rst(V,b,n,U,fr=0.):")
s=s.replace("return M+b*(P+np.kron(A,np.eye(n)))","M=M+b*(P+np.kron(A,np.eye(n))); nm=np.linalg.svd(P[:n,n:2*n],compute_uv=False)[0]; om=(1-b)+fr*(min(1.,(1-b)/2/max(nm,1e-9))-(1-b)); M[:n,n:2*n]-=(om-1+b)*P[:n,n:2*n]; M[n:2*n,:n]-=(om-1+b)*P[n:2*n,:n]; return M")
s=s.replace("def me(V,b,n,x): R=Rst(V,b,n,uu(*x));","def me(V,b,n,x): R=Rst(V,b,n,uu(*x[:2]),.5-.5*np.cos(x[2]));")
s=s.replace("GR=[(t,p) for","GR=[(t,p,h) for h in (0.,1.5,3.1) for").replace("x in [(t,p) for","x in [(t,p,h) for h in np.linspace(0,np.pi,7) for").replace(",40)",",16)").replace(",60)",",20)")
s=s.replace("maxiter=120","maxiter=200")
open('scratch/rf.py','w').write(s)
E
for a in "1 3 65 2 .2" "2 3 65 2 .3" "3 3 65 2 .1" "4 3 65 2 .5" "5 4 65 2 .3"; do timeout 95 python3 -I scratch/rf.py $a & done; wait

description:
Test the split with a free contraction weight

timeout:
100000
````

### TOOL RESULT  2026-12-24T05:49:53

````
n 3 r 2 4041 random worst 0.00073 bad 0
n 3 r 2 3993 random worst 0.00091 bad 0
n 3 r 2 4151 random worst 0.00038 bad 0
n 3 r 2 4034 random worst 0.00028 bad 0
n 4 r 2 3647 random worst 0.00111 bad 0
n 3 r 2 adversarial worst -0.00000 b 0.200
n 4 r 2 adversarial worst 0.00000 b 0.300
n 3 r 2 adversarial worst 0.00000 b 0.300
n 3 r 2 adversarial worst 0.00000 b 0.500
n 3 r 2 adversarial worst -0.00108 b 0.100
b 0.2 global best basis margin 0.000056
rho_b itself: min eig 0.003552 PT 0.003158
b 0.5 global best basis margin 0.000088
rho_b itself: min eig 0.009909 PT 0.004637
b 0.3 global best basis margin 0.000034
rho_b itself: min eig 0.001082 PT 0.000988
b 0.1 global best basis margin -0.001050
rho_b itself: min eig 0.032869 PT 0.030740
b 0.3 global best basis margin 0.000097
rho_b itself: min eig 0.345111 PT 0.342421
[1]   Done                    timeout 95 python3 -I scratch/rf.py $a
[2]   Done                    timeout 95 python3 -I scratch/rf.py $a
[3]   Done                    timeout 95 python3 -I scratch/rf.py $a
[4]-  Done                    timeout 95 python3 -I scratch/rf.py $a
[5]+  Done                    timeout 95 python3 -I scratch/rf.py $a
````

### TOOL CALL Bash  2026-12-24T05:50:35

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:20 (clock ~05:51 true) SCHUR ROUTE (tau=1). R:=R1+0 trick: Tr M_- <= Tr(Schur)_-. W+b >= via Schur: Y_b=C12+b-bX(1+bC33)^{-1}X*, X=C_{.3}. Lemma 3 (Z=C+1>=0): X(1+C33)^{-1}X* <= C12+1. Since b/(1+bt)=b/(1+t)+b(1-b)t/((1+t)(1+bt)):
  Y_b >= (1-b)(C12 - b Q_b), Q_b=X C33[(1+C33)(1+bC33)]^{-1}X*. So target follows from (T): Tr(C12-bQ_b)_- <= 1 (=1/2 TrC12). Worst b=1: Q=X C33(1+C33)^{-2}X*. For the transposition X C33=0. If only rank 2: sum of two lowest eigenvalues >= -1 is enough.
E
cat > scratch/tt.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); out={}
def g(C,n,b,md):
    m=2*n; D=C[m:,m:]; X=C[:m,m:]; w,U=np.linalg.eigh(D); w=np.maximum(w,0); h=b*w/((1+w)*(1+b*w)); Y=C[:m,:m]-(X@U*h)@(X@U).conj().T; e=np.linalg.eigvalsh(Y)
    return -e[e<0].sum()-1 if md=='neg' else -e[:2].sum()-1
while time.time()-t0<T0:
    b=rng.choice([.3,.7,1.]); md=rng.choice(['neg','two'])
    if rng.random()<.35: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,4)); pr=(int(rng.integers(0,4)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0 or d>75: continue
    def f(z):
        C=build(kind,n,z,pr); w=np.linalg.eigvalsh(ptrB(C,n))
        return 1. if w[0]<1e-3*w[2] else -g(norm(C,n),n,b,md)
    r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=100))
    c=out.setdefault((md,str(b),kind),[0,-9,'']); c[0]+=1
    if -r.fun>c[1]: c[1]=-r.fun; c[2]=str(n)+(''.join(map(str,pr)) if kind=='dec' else '')
for k in sorted(out): print(*k,out[k][0],'%.6f'%out[k][1],out[k][2])
E
for s in 1 2 3 4 5; do timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1 & done; wait; cat scratch/runs/tt_?.log | awk '{k=$1" "$2" "$3; c[k]+=$4; if(!(k in m)||$5>m[k]){m[k]=$5;l[k]=$6}} END{for(k in m)print k,c[k],m[k],l[k]}' | sort

description:
Test the Schur-reduced trace inequality adversarially

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:50:35

````
Thu Dec 24 05:50:35 UTC 2026
[1]   Exit 1                  timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
[2]   Exit 1                  timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
[3]   Exit 1                  timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
[4]-  Exit 1                  timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
[5]+  Exit 1                  timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
AttributeError: partially initialized 0 're' has
File "/PYTHON/lib/python3.12/ast.py", line 1535 in <module>
File "/PYTHON/lib/python3.12/inspect.py", line 725 in <module>
File "/PYTHON/lib/python3.12/pickle.py", line 170 in <module>
File "/PYTHON/lib/python3.12/site-packages/numpy/__config__.py", line 20 in <module>
File "/PYTHON/lib/python3.12/site-packages/numpy/__init__.py", line 560 in <module>
File "/PYTHON/lib/python3.12/site-packages/numpy/_core/__init__.py", line 370 in <module>
File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_machar.py", line 55 in <module>
File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 35 in <module>
File "/PYTHON/lib/python3.12/site-packages/numpy/_core/fromnumeric.py", line 55 in <module>
File "/PYTHON/lib/python3.12/site-packages/scipy/__init__.py", line 320 in <module>
File "/PYTHON/lib/python3.12/site-packages/scipy/_lib/__init__.py", line 60 in <module>
File "/PYTHON/lib/python3.12/site-packages/scipy/_lib/_testutils.py", line 30 in <module>
File "/WORK/PC-7700002/scratch/re.py", line 10 in <module>
File "/WORK/PC-7700002/scratch/tt.py", line 10 in <module>
Traceback (most recent 0 last): 
^^^^^^^^^^   0  
_line_pattern = re.compile(r"(.*?(?:\r\n|\n|\r|$))") 0  
from . import 0 overrides 
from .fromnumeric import 0  
from numpy.__config__ import 0  
from numpy._core._multiarray_umath import 0  
from scipy._lib import 0  
from scipy._lib._testutils import 0  
from scipy.optimize import 0  
import ast  0  
import inspect  0  
import numpy as 0  
import pickle  0  
import re  0
````

## ASSISTANT  2026-12-24T05:50:38

My own `scratch/re.py` shadows Python's `re` module. I'll rename it and rerun.

### TOOL CALL Bash  2026-12-24T05:50:40

````
command:
cd /WORK/PC-7700002; mv scratch/re.py scratch/rebest.py
for s in 1 2 3 4 5; do timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1 & done; wait; cat scratch/runs/tt_?.log | awk '{k=$1" "$2" "$3; c[k]+=$4; if(!(k in m)||$5>m[k]){m[k]=$5;l[k]=$6}} END{for(k in m)print k,c[k],m[k],l[k]}' | sort

description:
Rename the shadowing script and rerun the test

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:51:30

````
[1]   Done                    timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
[5]+  Done                    timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
[2]   Done                    timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
[3]-  Done                    timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
[4]+  Done                    timeout 80 python3 -I scratch/tt.py $s 50 > scratch/runs/tt_$s.log 2>&1
neg 0.3 choi 118 -0.000110 3
neg 0.3 dec 191 0.057261 312
neg 0.7 choi 124 -0.000740 3
neg 0.7 dec 166 0.124639 322
neg 1.0 choi 126 -0.000663 3
neg 1.0 dec 184 0.169695 312
two 0.3 choi 115 -0.002418 3
two 0.3 dec 199 0.046858 311
two 0.7 choi 119 -0.003759 3
two 0.7 dec 160 0.098010 311
two 1.0 choi 120 -0.000601 3
two 1.0 dec 192 0.130198 311
````

### TOOL CALL Bash  2026-12-24T05:52:01

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 05:54 true. (T) FALSE for decomposable (+.13 at b=1). Next candidate (N): W+b tau x1+(1-b)(C12)_- >= 0, Tr(C12)_- <= 1/2 TrC12 known (b=0 case). Also (Nk) with k*(C12)_- , and rank-2 sum version.
E
cat > scratch/tn.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from hl import *
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); out={}
def g(C,n,b,md):
    m=2*n; S=np.kron(np.diag([1,1,b]),np.eye(n)); W=S@C@S+b*np.eye(3*n)
    if md=='full': e=np.linalg.eigvalsh(W); return (-e[e<0].sum())/(1-b)-1     # Tr(W+b)_- <= (1-b)
    w,U=np.linalg.eigh(C[:m,:m]); A=np.zeros_like(C); A[:m,:m]=(U*np.maximum(-w,0))@U.conj().T
    return -np.linalg.eigvalsh(W+(1-b)*A)[0]
while time.time()-t0<T0:
    b=rng.choice([.2,.5,.8]); md=rng.choice(['neg','full'])
    if rng.random()<.35: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
    else:
        kind='dec'; n=int(rng.integers(2,4)); pr=(int(rng.integers(0,4)),int(rng.integers(0,3))); d=6*n*sum(pr)
        if d==0 or d>75: continue
    def f(z):
        C=build(kind,n,z,pr); w=np.linalg.eigvalsh(ptrB(C,n))
        return 1. if w[0]<1e-3*w[2] else -g(norm(C,n),n,b,md)
    r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=100))
    c=out.setdefault((md,str(b),kind),[0,-9,'']); c[0]+=1
    if -r.fun>c[1]: c[1]=-r.fun; c[2]=str(n)+(''.join(map(str,pr)) if kind=='dec' else '')
for k in sorted(out): print(*k,out[k][0],'%.6f'%out[k][1],out[k][2])
E
for s in 1 2 3 4 5; do timeout 80 python3 -I scratch/tn.py $s 50 > scratch/runs/tn_$s.log 2>&1 & done; wait; cat scratch/runs/tn_?.log | awk '{k=$1" "$2" "$3; c[k]+=$4; if(!(k in m)||$5>m[k]){m[k]=$5;l[k]=$6}} END{for(k in m)print k,c[k],m[k],l[k]}' | sort

description:
Test the negative-part operator inequality

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:52:52

````
[1]   Done                    timeout 80 python3 -I scratch/tn.py $s 50 > scratch/runs/tn_$s.log 2>&1
[2]   Done                    timeout 80 python3 -I scratch/tn.py $s 50 > scratch/runs/tn_$s.log 2>&1
[4]-  Done                    timeout 80 python3 -I scratch/tn.py $s 50 > scratch/runs/tn_$s.log 2>&1
[3]-  Done                    timeout 80 python3 -I scratch/tn.py $s 50 > scratch/runs/tn_$s.log 2>&1
[5]+  Done                    timeout 80 python3 -I scratch/tn.py $s 50 > scratch/runs/tn_$s.log 2>&1
full 0.2 choi 139 -0.001764 3
full 0.2 dec 243 0.000000 310
full 0.5 choi 134 -0.007617 3
full 0.5 dec 192 0.000000 310
full 0.8 choi 151 -0.002999 3
full 0.8 dec 228 -0.000000 220
neg 0.2 choi 147 0.023147 3
neg 0.2 dec 229 0.024610 211
neg 0.5 choi 144 0.033531 3
neg 0.5 dec 200 0.035358 211
neg 0.8 choi 154 0.019911 3
neg 0.8 dec 226 0.020966 211
````

### TOOL CALL Bash  2026-12-24T05:54:28

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 05:58 true. (N) with (C12)_- FALSE (.035). (Q) Tr(W_b+b tau x1)_- <= c TrC12 holds (1,080 climbs).
- **EXACT REDUCTION** (rank-2 P, or any rank): V isometry, columns c = eigenvectors of V3*V3, y3^c=sqrt(mu_c) f_c. For each c with w^c=(y1^c,y2^c) in C^2xC^n, u_c=(<f_c|y_i^c>)_i in C^2 (includes sqrt(lam)), z^c = w^c - u_c x f_c.
  Field 1: g=e^{i ph}f_c+g', g' isotropic (cov 1) on f_c^perp, x=sqrt b (sum_a w^c_a g_a..., sqrt(mu_c) g_f-phase): gives 33: b mu 1; 13: b sqrt(mu)(w^c f_c* + u_c x (1-ff*)); 12: b[u u* x1 + Z x ff*+cross+K_c].
  Field 2: single product vector (u_c, b sqrt(mu_c)) x f_c: 33: b^2 mu ff*; 13: b sqrt(mu) u ff*; 12: u u* x ff*.
  Sum matches rows 13,23,33 of rho_b(P) exactly. Rest on rows 1,2: (1-b)[1/2+P12-D]+b sum gain_c, D=sum_c u_c u_c* x f_c f_c*, gain_c=z^c z^c*+Z_c x(1-ff*)-K_c >=_sep 0 (Haar).
  LEMMA NEEDED: M=1/2+P12-D separable on C^2 x C^n. Test le.py.
E
cat > scratch/le.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); T0=float(sys.argv[3]); r=int(sys.argv[4])
def pt2(R): return R.reshape(2,n,2,n).transpose(2,1,0,3).reshape(2*n,2*n)
def dec(z):
    G=(z[:3*n*r]+1j*z[3*n*r:]).reshape(3*n,r); V=np.linalg.qr(G)[0]; mu,U=np.linalg.eigh(V[2*n:].conj().T@V[2*n:]); V=V@U; F=V[2*n:]/np.sqrt(np.maximum(mu,1e-300)); return V,F,mu
def M(z):
    V,F,mu=dec(z); P=V[:2*n]@V[:2*n].conj().T; D=0
    for c in range(r):
        if mu[c]<1e-12: continue
        f=F[:,c]; u=V[:2*n,c].reshape(2,n)@f.conj(); D=D+np.kron(np.outer(u,u.conj()),np.outer(f,f.conj()))
    return .5*np.eye(2*n)+P-D
def f(z): R=M(z); return min(np.linalg.eigvalsh(R)[0],np.linalg.eigvalsh(pt2(R))[0])
best=9;t0=time.time();k=0
rn=min(f(rng.normal(size=6*n*r)*np.exp(rng.normal(size=6*n*r))) for _ in range(4000))
while time.time()-t0<T0:
    q=minimize(f,rng.normal(size=6*n*r)*np.exp(rng.normal(size=6*n*r)*rng.choice([0,1])),method='L-BFGS-B',options=dict(maxiter=120)); k+=1; best=min(best,q.fun)
print('n',n,'rank',r,'random min %.5f'%rn,'adversarial min %.3e'%best,k)
E
for a in "1 2 50 2" "2 3 50 2" "3 4 50 2" "4 3 50 1" "5 3 50 3"; do timeout 85 python3 -I scratch/le.py $a & done; wait

description:
Test the reduced two-row lemma by partial transpose

timeout:
90000
````

### TOOL RESULT  2026-12-24T05:55:18

````
Thu Dec 24 05:54:28 UTC 2026
n 3 rank 1 random min 0.00575 adversarial min 1.912e-13 2341
n 3 rank 3 random min -0.06598 adversarial min -3.417e-01 41
n 2 rank 2 random min 0.03424 adversarial min 7.035e-12 570
[1]   Done                    timeout 85 python3 -I scratch/le.py $a
[4]-  Done                    timeout 85 python3 -I scratch/le.py $a
[5]+  Done                    timeout 85 python3 -I scratch/le.py $a
n 4 rank 2 random min -0.04632 adversarial min -1.985e-01 58
n 3 rank 2 random min -0.06146 adversarial min -1.985e-01 79
[2]-  Done                    timeout 85 python3 -I scratch/le.py $a
[3]+  Done                    timeout 85 python3 -I scratch/le.py $a
````

### TOOL CALL Bash  2026-12-24T05:56:00

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:03 true. Lemma M=1/2+P12-D: PPT ok for n=2 and rank 1, FAILS n=3 rank 2 (-.1985). Improved: per c a parameter tau: field1 |g_f|^2=1-tau, x3=sqrt(b mu/(1-tau))g_f, x12=sqrt(b/(1-tau))(u g_f+z.g'); field2 (b sqrt(mu)(1+tau)/x3 u, x3) x f, x3^2=b mu(tau+b). Rows 13,23,33 again exact.
  Rest12=(1-b)[1/2+P12-sum th_c u u* x ff*]+b sum_c [z z*+Z x(1-ff*)-K_c/(1-tau_c)], th=b(1+tau)/(tau+b), K_c=(d/(d+1))(z z*+Z x Pi_d) (Haar on d-dim space containing supp z^c, d<=2), tau<=1/(d+1). Test lf.py: PPT of Rest12 with best tau.
E
cat > scratch/lf.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); T0=float(sys.argv[3]); b=float(sys.argv[4]); r=2
TA=[(a,c) for a in (0,.1,.2,.3,.45) for c in (0,.1,.2,.3,.45)]
def pts(R): return R.reshape(-1,2,n,2,n).transpose(0,3,2,1,4).reshape(-1,2*n,2*n)
def parts(z):
    G=(z[:3*n*r]+1j*z[3*n*r:]).reshape(3*n,r); V=np.linalg.qr(G)[0]; mu,U=np.linalg.eigh(V[2*n:].conj().T@V[2*n:]); V=V@U; F=V[2*n:]/np.sqrt(np.maximum(mu,1e-300)); o=[]
    P=V[:2*n]@V[:2*n].conj().T
    for c in range(r):
        f=F[:,c]; Y=V[:2*n,c].reshape(2,n); u=[email redacted](); Zm=Y-np.outer(u,f); zz=Zm.reshape(-1); G2=[email redacted]().T; _,s,Vh=np.linalg.svd(Zm)
        Pi=sum(np.outer(Vh[k],Vh[k].conj()) for k in range(min(2,n-1)) if s[k]>1e-9) if s[0]>1e-9 else np.zeros((n,n)); d=max(1,int((s>1e-9).sum()))
        Pf=np.outer(f,f.conj()); base=np.outer(zz,zz.conj()); o.append((np.kron(np.outer(u,u.conj()),Pf),base+np.kron(G2,np.eye(n)-Pf),(d/(d+1))*(base+np.kron(G2,Pi))))
    return P,o
def rest(z,taus):
    P,o=parts(z); B=(1-b)*(.5*np.eye(2*n)+P)+b*sum(q[1] for q in o); R=[]
    for t in taus: R.append(B-sum((1-b)*b*(1+t[c])/(t[c]+b)*o[c][0]+b/(1-t[c])*o[c][2] for c in (0,1)))
    return np.array(R)
def val(z):
    R=rest(z,TA); e=np.minimum(np.linalg.eigvalsh(R)[:,0],np.linalg.eigvalsh(pts(R))[:,0]); return e.max()
def fine(z):
    i=np.argmax([min(np.linalg.eigvalsh(R)[0],np.linalg.eigvalsh(pts(R[None])[0])[0]) for R in rest(z,TA)]); g=lambda t:-min(np.linalg.eigvalsh(rest(z,[t])[0])[0],np.linalg.eigvalsh(pts(rest(z,[t]))[0])[0]) if min(t)>=0 and max(t)<.95 else 9
    q=minimize(g,np.array(TA[i])+.01,method='Nelder-Mead',options=dict(maxiter=150)); return -q.fun,q.x
rn=[val(rng.normal(size=6*n*r)*np.exp(rng.normal(size=6*n*r))) for _ in range(3000)]
best=9;t0=time.time();k=0
while time.time()-t0<T0:
    q=minimize(val,rng.normal(size=6*n*r)*np.exp(rng.normal(size=6*n*r)*rng.choice([0,1])),method='L-BFGS-B',options=dict(maxiter=60)); k+=1
    if q.fun<best: best=q.fun; zb=q.x
v,t=fine(zb); print('n',n,'b',b,'random min %.5f bad %.4f'%(min(rn),np.mean(np.array(rn)<-1e-9)),'adversarial %.4e refined %.4e tau'%(best,v),np.round(t,3),k)
E
for a in "1 3 45 .1" "2 3 45 .3" "3 3 45 .5" "4 3 45 .8" "5 4 45 .5"; do timeout 88 python3 -I scratch/lf.py $a & done; wait

description:
Test the improved two-row remainder with free budget share

timeout:
95000
````

### TOOL RESULT  2026-12-24T05:56:48

````
Thu Dec 24 05:56:01 UTC 2026
n 3 b 0.3 random min 0.00469 bad 0.0000 adversarial -7.2370e-02 refined -7.2262e-02 tau [0.317 0.256] 25
n 3 b 0.5 random min -0.00505 bad 0.0003 adversarial -6.5279e-02 refined -6.5276e-02 tau [0.11  0.203] 26
n 4 b 0.5 random min 0.01851 bad 0.0000 adversarial -6.5219e-02 refined -6.5217e-02 tau [0.11  0.203] 17
n 3 b 0.1 random min 0.02161 bad 0.0000 adversarial -3.7961e-02 refined -3.7742e-02 tau [0.384 0.416] 27
n 3 b 0.8 random min 0.00398 bad 0.0000 adversarial -1.9178e-02 refined -1.9176e-02 tau [0.    0.005] 27
[1]   Done                    timeout 88 python3 -I scratch/lf.py $a
[2]   Done                    timeout 88 python3 -I scratch/lf.py $a
[3]   Done                    timeout 88 python3 -I scratch/lf.py $a
[5]+  Done                    timeout 88 python3 -I scratch/lf.py $a
[4]+  Done                    timeout 88 python3 -I scratch/lf.py $a
````

## ASSISTANT  2026-12-24T05:56:54

Random projectors essentially always pass now, but adversarial ones still reach −0.065. I'll look at the structure of the worst case to see which freedom is missing.

### TOOL CALL Bash  2026-12-24T05:57:00

````
command:
cd /WORK/PC-7700002; cat >> scratch/lf.py <<'E'
np.set_printoptions(precision=3,suppress=True,linewidth=140)
G=(zb[:3*n*r]+1j*zb[3*n*r:]).reshape(3*n,r); V=np.linalg.qr(G)[0]; mu,U=np.linalg.eigh(V[2*n:].conj().T@V[2*n:]); V=V@U; F=V[2*n:]/np.sqrt(mu); print('mu',mu)
Qb=np.linalg.qr(np.concatenate([F,rng.normal(size=(n,n-2))],1))[0]; Qb[:,:2]=F
for c in (0,1):
    Y=(V[:2*n,c].reshape(2,n))@Qb.conj()
    if c==0:   # rotate rows so that <f_0|w^0> along eps1
        u=Y[:,0]; e1=u/np.linalg.norm(u); W=np.array([e1.conj(),[-e1[1],e1[0]]])
    print('w^%d in basis f0,f1,rest (abs, then phase/pi)'%c); print(np.abs(W@Y)); print(np.angle(W@Y)/np.pi)
R=rest(zb,[t])[0]; e,q=np.linalg.eigh(R); e2,q2=np.linalg.eigh(pts(R[None])[0]); print('eig',e[:3],'PT eig',e2[:3]); h=q2[:,0].reshape(2,n); print('PT vector sv',np.linalg.svd(h)[1])
Pp=[email redacted]().T; S=np.kron(np.diag([1,1,b]),np.eye(n)); A=np.einsum('iaja->ij',Pp.reshape(3,n,3,n)); X=S@Pp@S+np.kron(b*A+(1-b)/2*np.diag([1,1,0]),np.eye(n)); XT=X.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n); print('rho_b margins',np.linalg.eigvalsh(X)[0],np.linalg.eigvalsh(XT)[0])
E
timeout 88 python3 -I scratch/lf.py 3 3 35 .5 & timeout 88 python3 -I scratch/lf.py 7 3 35 .3 & wait

description:
Inspect the worst projector for the remainder

timeout:
95000
````

### TOOL RESULT  2026-12-24T05:57:38

````
n 3 b 0.5 random min -0.00505 bad 0.0003 adversarial -6.5279e-02 refined -6.5276e-02 tau [0.11  0.203] 20
mu [0. 0.]
w^0 in basis f0,f1,rest (abs, then phase/pi)
[[0.62  0.186 0.278]
 [0.    0.562 0.434]]
[[ 0.    -0.568  0.114]
 [-0.351 -0.371 -0.694]]
w^1 in basis f0,f1,rest (abs, then phase/pi)
[[0.31  0.778 0.426]
 [0.129 0.264 0.178]]
[[ 0.887 -0.678 -0.001]
 [ 0.087  0.518 -0.804]]
eig [0.124 0.224 0.262] PT eig [-0.065  0.261  0.371]
PT vector sv [0.788 0.616]
rho_b margins 9.750307956609649e-05 2.0013813174833093e-06
[1]-  Done                    timeout 88 python3 -I scratch/lf.py 3 3 35 .5
n 3 b 0.3 random min 0.01496 bad 0.0000 adversarial -7.2367e-02 refined -7.2267e-02 tau [0.255 0.317] 20
mu [0. 0.]
w^0 in basis f0,f1,rest (abs, then phase/pi)
[[0.592 0.266 0.278]
 [0.    0.486 0.515]]
[[ 0.     0.742  0.596]
 [-0.421 -0.101  0.753]]
w^1 in basis f0,f1,rest (abs, then phase/pi)
[[0.368 0.671 0.355]
 [0.268 0.39  0.254]]
[[-0.803  0.94   0.792]
 [-0.648 -0.904  0.949]]
eig [0.187 0.312 0.354] PT eig [-0.072  0.328  0.561]
PT vector sv [0.776 0.631]
rho_b margins 9.116828945558742e-05 5.759802042055664e-06
[2]+  Done                    timeout 88 python3 -I scratch/lf.py 7 3 35 .3
````

### TOOL CALL Bash  2026-12-24T05:58:22

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:08 true. lf.py: random OK, adversarial -.065 (b=.5), worst at mu_1,mu_2->0 (lam=1), n=3. General field per c: atoms (weight p,s,r,A,B,Q): g=sqrt(s)e^{i ph}f+r g', g' Haar unit in C^d (f^perp). Units b mu for 33:
  E Q^2 s=1+b, E Q^2 r^2/d<=1, E AQs=2, E AQ r^2/d=1, E BQ r sqrt(s)/d=1. a1=E A^2 s, a3=E A^2 r^2/d, a2=E B^2 s/d, a5=E AB r sqrt(s)/d, a4=E B^2 r^2/(d(d+1)).
  Rest12=(1-b)rho_0+b sum_c[(2-a1)uu*ff+(1-a3)uu*1'+(1-a2)Z ff+(1-a5)cross+zz*+Z1'-a4(zz*+Z Pi)]. Test lg.py.
E
cat > scratch/lg.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); n=3; T0=float(sys.argv[2]); b=float(sys.argv[3]); r=2; d=2; K=4
def pts(R): return R.reshape(-1,2,n,2,n).transpose(0,3,2,1,4).reshape(-1,2*n,2*n)
def parts(z):
    G=(z[:3*n*r]+1j*z[3*n*r:]).reshape(3*n,r); V=np.linalg.qr(G)[0]; mu,U=np.linalg.eigh(V[2*n:].conj().T@V[2*n:]); V=V@U; F=V[2*n:]/np.sqrt(np.maximum(mu,1e-300)); o=[]
    P=V[:2*n]@V[:2*n].conj().T; k=np.kron
    for c in range(r):
        f=F[:,c]; Y=V[:2*n,c].reshape(2,n); u=[email redacted](); Zm=Y-np.outer(u,f); zz=Zm.reshape(-1); G2=[email redacted]().T; Pf=np.outer(f,f.conj()); I1=np.eye(n)-Pf; uf=k(u,f); cr=np.outer(uf,zz.conj()); uu=np.outer(u,u.conj())
        o.append([k(uu,Pf),k(G2,Pf),k(uu,I1),np.outer(zz,zz.conj())+k(G2,I1),cr+cr.conj().T])
    return P,o
def mom(p):   # p: (6,K) -> a1..a5
    p=p.reshape(6,K); q=np.exp(p[0]); q/=q.sum(); s,rr,Q=[np.sqrt(x*x+1e-10) for x in p[1:4]]
    # constraints on Q: E Q^2 s=1+b, E Q^2 rr/d=1 by rescaling s and rr (E s, E rr free up to normalisation: only products with p matter)
    s=s*(1+b)/(q@(Q*Q*s)); rr=rr*d/(q@(Q*Q*rr)); A,B=p[4].copy(),p[5].copy()
    V=np.array([q*Q*s,q*Q*rr/d]); A=[email redacted](V@V.T+1e-10*np.eye(2),np.array([2.,1.])-V@A); k=q*Q*np.sqrt(s*rr)/d; B=B+k*(1-k@B)/(k@k); pen=1e3*np.sum((V@A-[2,1])**2)
    # E|g|^2 constraint: E gg* is not constrained by itself (g may be rescaled), fine
    return np.array([q@(A*A*s),q@(B*B*s)/d,q@(A*A*rr)/d,q@(B*B*rr)/(d*(d+1)),q@(A*B*np.sqrt(s*rr))/d]),pen
def rest(P,o,a): 
    R=(1-b)*(.5*np.eye(2*n)+P)
    for c in (0,1):
        w=[2-a[c][0],1-a[c][1],1-a[c][2],1-a[c][3],1-a[c][4]]; R=R+b*sum(x*m for x,m in zip(w,o[c]))
    return R
def marg(R): return min(np.linalg.eigvalsh(R)[0],np.linalg.eigvalsh(pts(R[None])[0])[0])
t=.25; P0=np.array([[0,0,-1,-1.],[1-t,.8,.5,.3],[1,1,.01,.5],[1,1,1,1.],[1,1,1,1.],[1,1,1,1.]]).reshape(-1)
def opt(z,p=None,it=3):
    P,o=parts(z)
    def f(p):
        m1,e1=mom(p[:6*K]); m2,e2=mom(p[6*K:]); return e1+e2-marg(rest(P,o,(m1,m2)))
    best=None
    for i in range(it):
        x0=np.concatenate([P0,P0])+(.3*i)*rng.normal(size=12*K) if (p is None or i) else p; q=minimize(f,x0,method='L-BFGS-B',options=dict(maxiter=80))
        if best is None or q.fun<best.fun: best=q
    return -best.fun,best.x
# adversarial: start from lf-worst like configurations, alternate
t0=time.time(); z=None; worst=9
src=open('scratch/lf.py').read().split("rn=[val")[0]; ns={}; av=sys.argv; sys.argv=['x',av[1],'3','1',av[3]]; exec(src,ns); sys.argv=av
q=min((minimize(ns['val'],rng.normal(size=36)*np.exp(rng.normal(size=36)),method='L-BFGS-B',options=dict(maxiter=60)) for _ in range(5)),key=lambda q:q.fun); z=q.x
v,p=opt(z); print('b',b,'old family %.4f'%q.fun,'general field %.4f'%v,'a',np.round(mom(p[:24])[0],3),np.round(mom(p[24:])[0],3),flush=True)
step=.2
while time.time()-t0<T0:
    y=z+step*rng.normal(size=36)*np.abs(z).mean(); vv,pp=opt(y,p,2)
    if vv<v: v,z,p=vv,y,pp
    else: step=max(.02,step*.9)
print('b',b,'adversarial general field %.4f'%v,'a',np.round(mom(p[:24])[0],3),np.round(mom(p[24:])[0],3))
E
for a in "1 60 .5" "2 60 .3" "3 60 .1" "4 60 .8" "5 60 .5"; do timeout 100 python3 -I scratch/lg.py $a & done; wait

description:
Test the general mixture field on worst projectors

timeout:
105000
````

### TOOL RESULT  2026-12-24T05:59:24

````
Thu Dec 24 05:58:22 UTC 2026
b 0.8 old family -0.0192 general field -0.0039 a [2.31  1.055 1.051 0.402 1.053] [2.222 1.09  1.139 0.372 1.111]
b 0.1 old family -0.0380 general field -0.0129 a [3.644 1.852 1.789 0.621 1.82 ] [3.638 1.81  1.827 0.607 1.817]
b 0.3 old family -0.0723 general field -0.0215 a [3.215 1.554 1.444 0.678 1.496] [3.077 1.533 1.544 0.513 1.539]
b 0.5 old family -0.0653 general field -0.0169 a [2.844 1.159 1.134 0.606 1.146] [2.667 1.306 1.364 0.444 1.333]
b 0.5 old family -0.0652 general field -0.0169 a [2.796 1.269 1.217 0.493 1.241] [2.667 1.306 1.363 0.445 1.333]
b 0.1 adversarial general field -0.0129 a [3.644 1.852 1.789 0.621 1.82 ] [3.638 1.81  1.827 0.607 1.817]
b 0.5 adversarial general field -0.0169 a [2.844 1.159 1.134 0.606 1.146] [2.667 1.306 1.364 0.444 1.333]
[1]   Done                    timeout 100 python3 -I scratch/lg.py $a
[3]   Done                    timeout 100 python3 -I scratch/lg.py $a
b 0.3 adversarial general field -0.0215 a [3.215 1.554 1.444 0.678 1.496] [3.077 1.533 1.544 0.513 1.539]
[2]   Done                    timeout 100 python3 -I scratch/lg.py $a
b 0.5 adversarial general field -0.0169 a [2.796 1.269 1.217 0.493 1.241] [2.667 1.306 1.363 0.445 1.333]
b 0.8 adversarial general field -0.0039 a [2.31  1.055 1.051 0.402 1.053] [2.222 1.09  1.139 0.372 1.111]
[4]-  Done                    timeout 100 python3 -I scratch/lg.py $a
[5]+  Done                    timeout 100 python3 -I scratch/lg.py $a
````

## ASSISTANT  2026-12-24T06:01:06

The broader field family helps (from -.07 to -.02) but still fails as μ→0. I'll fix the clock stamp in the notes, then re-read the plan for the secondary target and the single-vector bounds.

### TOOL CALL Bash  2026-12-24T06:01:09

````
command:
cd /WORK/PC-7700002; sed -i 's/^- 06:08 true\. lf.py/- 05:58 true. lf.py/' notes.md; echo "  lg.py: worst -.0039 (b=.8), -.017 (.5), -.0215 (.3), -.0129 (.1). Improves lf (-.02..-.07) but FAILS, per-c independent fields are not enough as mu->0." >> notes.md
grep -n -i "secondary\|k=2\|m≥4\|m>=4" notes_plan.md | cut -c1-600 | head -20; echo ----; grep -n "g_kappa\|g_κ\|SK1\|mode S\|sl.py\|Lemma 3" notes.md | cut -c1-500 | head; echo ---; grep -n "^## \|^\*\*Theorem\|^\*\*Lemma\|^\*\*Prop\|^\*\*Cor" input/session1/proof.md | cut -c1-420
python3 -I /TOOLS/list_issues.py PC-11171 | head -8 | cut -c1-300

description:
Look up secondary target, notes on scalar bounds, theorem list, issue check
````

### TOOL RESULT  2026-12-24T06:01:10

````
40:## Secondary target (only after 2 h 15 min without a proof of the main target)
48:- Only the secondary target proved, or a smaller extra term in Theorem B: update the deliverables, verdict [setup value], and say in [setup field] nothing but in notes what is new compared with Theorems A and B.
----
59:- 05:27 gn.py: (A') t^2 <= TrC33*(C12[Pi]+1/2 TrC12+TrC(Gx1)) holds for filtered Choi (2,200 climbs) and decomposable, NO tau condition. So N12=1/2+G, N3=1, M13=0 is an explicit multiplier for (A). Now slack as function of uh (sl.py).
60:- 05:31 sl.py: max t^2/rhs in (A') = 1-s/2 for product uh, less otherwise: much slack when s>0.
80:- 06:20 (clock ~05:51 true) SCHUR ROUTE (tau=1). R:=R1+0 trick: Tr M_- <= Tr(Schur)_-. W+b >= via Schur: Y_b=C12+b-bX(1+bC33)^{-1}X*, X=C_{.3}. Lemma 3 (Z=C+1>=0): X(1+C33)^{-1}X* <= C12+1. Since b/(1+bt)=b/(1+t)+b(1-b)t/((1+t)(1+bt)):
---
3:## 0. Setting and results
11:**Theorem A.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be decomposable. Then $w_1+\dots+w_{K-1}\ge-R_{K-1}(s)$. Equality holds for the transposition, for every s.
13:**Theorem B.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be any positive trace-preserving map. If $s_{m-1}>0$ put $b=s_m/s_{m-1}$ and $\delta(b)=\frac b2(\sqrt{b^2+8}-b-2)$. Then
17:**Corollary C.** For m = 3 and every n, (P) holds for all k = 1, 2, 3 and every decomposable $\Phi$. For m = 3 and n = 2 it holds for every positive trace-preserving $\Phi$.
19:**Corollary D (states).** Let $\rho$ be a state on $C^m\otimes C^n$ and let $s_1^2\ge\dots\ge s_m^2$ be the eigenvalues of $\mathrm{Tr}_B\rho$. Then for k = 1, K-1, K with $k\le mn$ the k lowest eigenvalues of the partial transpose $\rho^\Gamma$ sum to at least $-R_k(s)$. For m = 3 these are all k. For m = 3, n = 2 the negativity (minus the sum of the negative eigenvalues of $\rho^\Gamma$) is at most $s_1(s_2+s_3)
25:## 1. Notation
39:## 2. Four lemmas on block-positive operators
41:**Lemma 1 (block bound).** Let C be block positive. Then $\|C_{ij}\|_1\le\sqrt{\tau_{ii}\tau_{jj}}$. If $\tau_{ii}=\tau_{jj}=1$ and P is a projector, then $x_{ij}\le1$ for $i\ne j$.
45:**Lemma 2 (separable operator).** Let $e_1,\dots,e_m$ be an orthonormal basis of $C^m$, $y_1,\dots,y_m\in C^n$, $y=\sum_ie_i\otimes y_i$, and $\beta_1,\dots,\beta_m>0$. Then for every block-positive C
50:**Lemma 3.** If C is block positive then $C+\tau\otimes1\ge0$.
56:**Proposition 4 (k = K).** Let $K\le mn$, let C be block positive with $\tau=1$, and let $s\geq 0$. Then $F_K(s)\le\sum_{i<j}s_is_j$. More generally, $-\mathrm{Tr}\,PW\le\sum_{i<j}s_is_j$ for every projector P of any rank.
60:**Proposition 5 (k = 1).** Let C be block positive with $\tau=1$ and $s_1\ge\dots\ge s_m\ge0$. Then $w_1\ge-s_1s_2$.
70:## 3. Reduction to s = (1,...,1,b)
74:**Lemma 6.** Let C be block positive with $\tau=1$, let $k\le mn$, and let i be an index such that E contains every pair that contains i. Let $s,s'$ be nonnegative vectors that agree except in the i-th entry, with $s_i\ge s_i'$. Then $F_k(s)-R_E(s)\le F_k(s')-R_E(s')$.
86:## 4. The operator inequality for one completely co-positive piece
88:**Lemma 7.** Let $m\geq 3$, $b_1,\dots,b_m\in C^n$, $C_{ij}=b_jb_i^*$, $\tau_{ij}=\langle b_i|b_j\rangle=\mathrm{Tr}\,C_{ij}$, $0\le b\le1$, $S=\mathrm{diag}(1,\dots,1,b)$ and $W=(S\otimes1)C(S\otimes1)$. Then there is $A\ge0$ on $C^m\otimes C^n$ with
116:## 5. Proof of Theorem A and of the corollaries
130:## 6. Proof of Theorem B
152:## 7. Relation to earlier work
164:## 8. What stays open
0 issue(s) name PC-11171
````

### TOOL CALL Bash  2026-12-24T06:01:10

````
command:
cd /WORK/PC-7700002; cat scratch/dk.py | head -60; echo ----; sed -n 1,70p scratch/sc.py

description:
Read the single-vector curve and scalar system scripts
````

### TOOL RESULT  2026-12-24T06:01:10

````
# d_k: t^2 <= k*C12[uh] + g_k ; g_k = max_uh min TrN12 (N33 absorbed: 33 block fixed 1, scaled SDP)
import numpy as np, sys
from scipy.optimize import minimize
np.set_printoptions(precision=4,suppress=True)
def pt(R,n): return R.reshape(3,n,3,n).transpose(2,1,0,3).reshape(3*n,3*n)
E=np.zeros
B=[]
for (i,j) in ((0,0),(1,1),(0,1),(0,2),(1,2)): M=E((3,3)); M[i,j]=M[j,i]=1; B.append(M)
def optN(u,n,k,ret=False):   # real data
    m=2*n; R=E((3*n,3*n)); R[:m,:m]=k*np.outer(u,u); R[:m,m]=R[m,:m]=u; R[m:,m:]=np.eye(n)
    K=[np.kron(b,np.eye(n)) for b in B]; KT=[pt(a,n) for a in K]; RT=pt(R,n); c=np.array([1,1,0,0,0.]); x=3*c; mu=.3
    F=lambda x:(R+sum(a*b for a,b in zip(x,K)),RT+sum(a*b for a,b in zip(x,KT)))
    while mu>1e-8:
        for _ in range(25):
            A1,A2=F(x); I1,I2=np.linalg.inv(A1),np.linalg.inv(A2); L1=[I1@a for a in K]; L2=[I2@a for a in KT]
            g=c-mu*np.array([np.trace(a)+np.trace(b) for a,b in zip(L1,L2)]); H=mu*np.array([[np.sum(a*b.T)+np.sum(p*q.T) for b,q in zip(L1,L2)] for a,p in zip(L1,L2)])
            d=-np.linalg.solve(H,g); t=1.
            while min(np.linalg.eigvalsh(M)[0] for M in F(x+t*d))<=0: t/=2
            x=x+t*d*(1 if t==1 else .95)
            if -g@d<1e-3*mu: break
        mu/=8
    return (c@x,x) if ret else c@x
if __name__=="__main__":
    n=int(sys.argv[1]); rng=np.random.default_rng(0)
    for k in eval(sys.argv[2]):
        best=0
        for _ in range(int(sys.argv[3])):
            r=minimize(lambda z:-optN(z/np.linalg.norm(z),n,k),rng.normal(size=2*n),method='Nelder-Mead',options=dict(maxiter=120,xatol=1e-4,fatol=1e-6))
            if -r.fun>best: best=-r.fun; u=r.x/np.linalg.norm(r.x)
        U=u.reshape(2,n); print('n',n,'k %.2f g_k %.5f d=g-k %.5f'%(k,best,best-k),'s %.3f'%(U[:,0]@U[:,0]),'svd',np.linalg.svd(U)[1],flush=True)
----
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); mode=sys.argv[3]
def val(z,full=False):
    s=lambda x:.5+.5*np.sin(x)
    m1,m2=s(z[0]),s(z[1]); h2=z[2]**2; h1=max(0,1-h2)+z[3]**2; T1=s(z[4]); T2=(1-T1)*s(z[5]); b=s(z[6]); l1,l2=1-m1,1-m2
    H=h1+h2; t1=h1*(1+T1); t2=h2*(1+T2)
    if 'A' in mode: t1=min(t1,H); t2=min(t2,H)
    if 'B' in mode:  # t1^2+t2^2<=H: optimise split
        A=l1*m1;B=l2*m2; a1=min(t1,H*A/(A+B+1e-15)); a2=min(t2,H-a1); a1=min(t1,H-a2); t1,t2=a1,a2
    X=-(l1*(h1-1)+l2*(h2-1)); J=2*np.sqrt(l1*m1*t1)+2*np.sqrt(l2*m2*t2); T=m1*T1+m2*T2
    v=X+b*J-b*b*T-1-b
    return (v,dict(m1=m1,m2=m2,h1=h1,h2=h2,T1=T1,T2=T2,b=b,t1=t1**.5,t2=t2**.5)) if full else -v
best=9;t0=time.time();k=0
while time.time()-t0<T0:
    r=minimize(val,rng.uniform(-3,3,7),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-8,fatol=1e-11)); k+=1
    if r.fun<best: best=r.fun; z=r.x
v,d=val(z,True); print(mode,k,'max %.6f'%v,{a:round(float(x),4) for a,x in d.items()})
````

### TOOL CALL Bash  2026-12-24T06:01:14

````
command:
cd /WORK/PC-7700002; sed -n 1,60p notes_plan.md | cut -c1-1500; sed -n 5,16p input/session1/proof.md; sed -n 72,84p input/session1/proof.md

description:
Re-read plan and problem statement
````

### TOOL RESULT  2026-12-24T06:01:14

````
[setup line removed]

## Main target (one theorem)
(P) for m = 3, k = 2, every n and EVERY positive trace-preserving map (not only decomposable ones), with the exact constant: w_1 + w_2 >= -s_1(s_2 + s_3).
Everything else for m = 3 is proved (input/session1/proof.md). Work on this until about 2 h 15 min. A counterexample settles it as well.

## Where the proof stands (all in input/session1/proof.md)
- Reduction (Lemma 6): it is enough to take s = (1,1,b), 0 <= b <= 1, and to show -Tr PW <= 1 + b for every projector P of rank 2.
- Exact for decomposable maps (Lemma 7, Theorem A). For all positive maps with the extra term s_2^2 delta(b), delta <= 0.0934 (Theorem B).
- Dual form: with S = diag(1,1,b), find for every rank-2 projector P a Hermitian N on C^3 with Tr N <= 1 + b and (S x 1)P(S x 1) + N x 1 separable. By minimax this is equivalent to the target.
  Theorem A says that an N exists with this operator having positive partial transpose. The step from PPT to separable is what is missing.
- Clean scalar form (tau = 1): X = x12 - M11 - M22, sigma = 1 - X >= 0, J = x13 + x23, T = M33. Target (S): J <= 1 + 2 sqrt(sigma T) whenever sigma < T. (For sigma >= T the case b = 1 gives it.)

## The lead (start here)
Write (S x 1)P(S x 1) = phi_1 phi_1^* + phi_2 phi_2^* (phi_c = S v_c, with a basis Q of the plane). Lemma 2 for each phi_c, each in its own row basis with its own weights, gave a certificate with Tr N <= 1 + b for 785 of 785 projectors (out/src/frame_certificates.py). So a proof of this kind should exist. No rule for the choice is known.
Most promising structure found (input/session1/notes.md, entries 04:06 to 04:13, programs two.py and var.py):
  IND: the two vectors treated separately, cost(phi) = 2 sqrt(g_1 r) if g_1 >= r, otherwise Tr G (the k = 1 theorem), minimised over the basis Q of the plane.
  COM: one common row basis V + e_3 (V unitary on rows 1, 2), common Q, weights h_c, gamma_c.
  In about 6,000 projectors always IND <= 1 + b or COM <= 1 + b. In COM the basis Q may be the eigenbasis of the overlap A_V (y_1^1 orthogonal to y_1^2). Q = eigenbasis of P_33 is enough for n = 3 but not for n = 4.
  Goal: prove "IND fails for every Q => COM works".

## Routes (at least three really different ones)
A. The two-case proof above. First find out what "IND fails for every Q" means in invariants of P (for example a lower bound for the entanglement of every vector in the plane, or a bound on Tr_B P), then optimise COM by hand under this condition. Fit the optimal weights on many examples before guessing formulas.
B. Qubit slices (new, not tested). On C^3 x C^2 a positive partial transpose implies separable. Write (S x 1)P(S x 1) + N x 1 as an average of operators on C^3 x H(omega) with H(omega) a two-dimensional subspace of C^n, each with positive partial transpose. For a rank-2 projector P = VV^*, every row vector x gives a map V_x : C^2 -> C^n with a range of dimension at most 2, so there are natural two-dimensional subspaces (the ranges of V_x, and the plane spanned by the components y_i^1, y_i^2). Theorem A for n = 2 is available on each slice. The same idea with the rows exchanged: C^2 x C^n blocks, where [A, B; B^*, D] with ||A^{-1/2} B D^{-1/2}|| <= 1 is separable. Check this criterion before using it.
C. Prove (S) for a fixed map. For fixed P use more than one block-positivity inequality: Theorem B uses only C + tau x 1 >= 0 in one scaling. Add a second family (Lemma 2 in the row basis that diagonalises something, or Lemma G of the notes) and look for the combination by linear programming over many C, with P fixed at the worst case of Theorem B. The dual variables show which inequalities are needed.
D. Optimality conditions. At a maximiser (P, C) the plane P is a spectral subspace of W: W v_c = w_c v_c. Together with the complementary slackness Tr C(SPS + N x 1) = 0 this restricts P strongly. Only such P need a certificate.
E. Field method with a continuous group instead o
[... 5864 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:01:15

````
command:
cd /WORK/PC-7700002; sed -n 86,130p input/session1/proof.md

description:
Read Lemma 7 and proof of Theorem A
````

### TOOL RESULT  2026-12-24T06:01:15

````
## 4. The operator inequality for one completely co-positive piece

**Lemma 7.** Let $m\geq 3$, $b_1,\dots,b_m\in C^n$, $C_{ij}=b_jb_i^*$, $\tau_{ij}=\langle b_i|b_j\rangle=\mathrm{Tr}\,C_{ij}$, $0\le b\le1$, $S=\mathrm{diag}(1,\dots,1,b)$ and $W=(S\otimes1)C(S\otimes1)$. Then there is $A\ge0$ on $C^m\otimes C^n$ with
$$W+b\,\tau\otimes1+(1-b)A\ge0,\qquad\mathrm{Tr}\,A\le\frac{m-2}2\sum_{i<m}\|b_i\|^2 .$$

*Proof.* If b = 0, the proof below also works with the obvious reading (all terms with b vanish). Let $\varphi=\sum_ie_i\otimes y_i$, let F be the swap on $C^n\otimes C^n$, and let $S_+=(1+F)/2$, $S_-=(1-F)/2$ be the projectors on symmetric and antisymmetric tensors. Put
$$\zeta=\sum_{i<m}y_i\otimes b_i,\qquad z=y_m\otimes b_m .$$

*The quadratic form.* We have $\langle\varphi|W|\varphi\rangle=\sum_{ij}s_is_j\langle y_i|b_j\rangle\langle b_i|y_j\rangle=\langle\zeta+bz|F|\zeta+bz\rangle=2\|S_+(\zeta+bz)\|^2-\|\zeta+bz\|^2$, and $\langle\varphi|\tau\otimes1|\varphi\rangle=\sum_{ij}\langle b_i|b_j\rangle\langle y_i|y_j\rangle=\|\zeta+z\|^2$. The cross terms $\mp2b\,\mathrm{Re}\langle\zeta|z\rangle$ cancel in the next line, so
$$\langle\varphi|W+b\,\tau\otimes1|\varphi\rangle=2\|S_+(\zeta+bz)\|^2-(1-b)\|\zeta\|^2+b(1-b)\|z\|^2.\qquad(3)$$

*Choice of A.* Let $\mathcal E=\mathrm{span}(b_1,\dots,b_{m-1})$, $e=\dim\mathcal E\le m-1$, and let $\Pi$ be the projector on $\mathcal E$. Define A by $\langle\varphi|A|\varphi\rangle=\|S_-(\Pi\otimes\Pi)\zeta\|^2$. This is a nonnegative quadratic form in $\varphi$. Since $b_i\in\mathcal E$ for $i<m$, $(\Pi\otimes\Pi)\zeta=\sum_{i<m}\Pi y_i\otimes b_i$. Take an orthonormal basis $f_1,\dots,f_n$ of $C^n$ whose first e members span $\mathcal E$. Then
$$\mathrm{Tr}\,A=\sum_{i<m}\sum_{l\le e}\|S_-(f_l\otimes b_i)\|^2=\sum_{i<m}\sum_{l\le e}\tfrac12\big(\|b_i\|^2-|\langle f_l|b_i\rangle|^2\big)=\frac{e-1}2\sum_{i<m}\|b_i\|^2$$
if $e\ge1$, and Tr A = 0 if e = 0. This gives the bound on Tr A.

*Decomposition.* Write $y_m=u+u'$ and $b_m=c+c'$ with $u,c\in\mathcal E$ and $u',c'\perp\mathcal E$. Write $\zeta=\zeta_0+\zeta_1$ with $\zeta_0=(\Pi\otimes\Pi)\zeta\in\mathcal E\otimes\mathcal E$ and $\zeta_1\in\mathcal E^\perp\otimes\mathcal E$. Let
$$x=S_+\zeta_0,\quad\omega=S_+(u\otimes c),\quad\omega_1=u'\otimes c+c'\otimes u .$$
Then $\|\zeta\|^2-\langle\varphi|A|\varphi\rangle=\|x\|^2+\|\zeta_1\|^2$. The vector $\zeta+bz$ has the components $\zeta_0+b\,u\otimes c$ in $\mathcal E\otimes\mathcal E$, $p=\zeta_1+b\,u'\otimes c$ in $\mathcal E^\perp\otimes\mathcal E$, $q=b\,u\otimes c'$ in $\mathcal E\otimes\mathcal E^\perp$, and $b\,u'\otimes c'$ in $\mathcal E^\perp\otimes\mathcal E^\perp$. The projector $S_+$ maps the first space, the sum of the two middle ones, and the last one into themselves. For the middle part, $S_+(p+q)=\frac12\big((p+Fq)+F(p+Fq)\big)$ with $p+Fq\in\mathcal E^\perp\otimes\mathcal E$, so $2\|S_+(p+q)\|^2=\|p+Fq\|^2=\|\zeta_1+b\omega_1\|^2$. Also $2\|S_+(u'\otimes c')\|^2=\|u'\|^2\|c'\|^2+|\langle u'|c'\rangle|^2$. By (3) the quantity $Q=\langle\varphi|W+b\tau\otimes1+(1-b)A|\varphi\rangle$ is
$$Q=\big[2\|x+b\omega\|^2-(1-b)\|x\|^2\big]+\big[\|\zeta_1+b\omega_1\|^2-(1-b)\|\zeta_1\|^2\big]+b^2\big(\|u'\|^2\|c'\|^2+|\langle u'|c'\rangle|^2\big)+b(1-b)\|y_m\|^2\|b_m\|^2.$$

*Two elementary bounds.* For all vectors,
$$2\|x+b\omega\|^2-(1-b)\|x\|^2=(1+b)\Big\|x+\tfrac{2b}{1+b}\omega\Big\|^2-\tfrac{2b^2(1-b)}{1+b}\|\omega\|^2\ge-\tfrac{2b^2(1-b)}{1+b}\|\omega\|^2,$$
$$\|\zeta_1+b\omega_1\|^2-(1-b)\|\zeta_1\|^2=b\|\zeta_1+\omega_1\|^2-b(1-b)\|\omega_1\|^2\ge-b(1-b)\|\omega_1\|^2.$$

*End.* Put $U=\|u\|^2$, $U'=\|u'\|^2$, $V=\|c\|^2$, $V'=\|c'\|^2$, $\delta=|\langle u|c\rangle|$, $\varepsilon=|\langle u'|c'\rangle|$. Then $\|\omega\|^2=\frac12(UV+\delta^2)$ and $\|\omega_1\|^2\le U'V+UV'+2\delta\varepsilon$ (the cross term is $2\mathrm{Re}\langle u'|c'\rangle\langle c|u\rangle$). Hence
$$Q\ge-\tfrac{b^2(1-b)}{1+b}(UV+\delta^2)-b(1-b)(U'V+UV'+2\delta\varepsilon)+b^2(U'V'+\varepsilon^2)+b(1-b)
[... 2843 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:01:39

````
command:
cd /WORK/PC-7700002; sed -n 164,190p input/session1/proof.md; grep -n -i "additive\|middle k" input/session1/notes.md | cut -c1-900 | head -12; head -30 out/src/additive_lp.py

description:
Find the additive obstruction for m at least 4
````

### TOOL RESULT  2026-12-24T06:01:39

````
## 8. What stays open

1. $1<k<K-1$ for $m\ge4$, also for decomposable maps. The argument of Section 5 is additive in the pieces of C. A linear-programming experiment suggests that a bound that is additive in this way does not exist for s = (1,1,0.6,0.6) and the threshold 0.6. This is an observation, not a proof.
2. Whether the term with $\delta$ in Theorem B can be removed for non-decomposable maps. For m = 3 this is the case k = 2 of (P). In searches over filtered Choi-type and Breuer-Hall maps with m = n = 3, 4, 5 no violation of (P) was found for any k. This too is only an observation. There is a second observation for m = 3, k = 2. By Section 3 it is enough to take s = (1,1,b) and to bound $-\mathrm{Tr}\,PW$ by 1+b for every projector P of rank 2. Write $(S\otimes1)P(S\otimes1)=\phi_1\phi_1^*+\phi_2\phi_2^*$ and apply Lemma 2 to $\phi_1$ and $\phi_2$, each in its own orthonormal basis of $C^3$ and with its own weights. If the two diagonal terms of Lemma 2 add up to at most $N\otimes1$, then $-\mathrm{Tr}\,PW\le\mathrm{Tr}\,N$ for every positive trace-preserving map. A numerical search (`src/frame_certificates.py`) found such an N with $\mathrm{Tr}\,N\le1+b$ for all 785 projectors that were tried, n = 3, 4, 5, 6, many of them close to projectors with equality. This suggests that the $\delta$ term is not needed for m = 3. We have no rule that gives the bases and weights for every P, so this is not a proof.
31:- b-FREE FORM (K''): exist 0<=A0 (rows 1,2), Tr A0<=1, X2 with [C12+A0, D-X2; ., C33]>=0 and [1-A0, X2; ., 1]>=0 (D=(C13;C23)) => (P) m=3,k=2. Constraints are LMIs, so convex in C: enough on additive pieces.
32:- HOMOGENEOUS (H): BP C, tau=Tr_B C arbitrary, S diag, t>=0: Tr(SCS+t tau x 1)_- <= sum_{i<j}(s_i s_j-t)_+ (tau_ii+tau_jj)/2. At tau=1 it is (P) for ALL k. Additive => for decomposable maps enough on pure pieces C=(vv*)^Gamma. scratch/hom.py
50:- glp.py (LP over Schur multipliers G and trace weights): additive certificates exist for m=3 all s,t tried, but NOT for m=4, s=(1,1,.6,.6), t=.6 (best slack -0.0295) nor (1,.8,.6,.5), t=.5 (-0.009). So middle k at m>=4 needs a non-additive argument even for decomposable maps.
77:- (03:50) zk.py: linear inequality Z_k: sum_{i<j}x_ij<=k (diag dropped, implies (P) for all s) over decomposable C: true numerically m=3,k=2,3, m=4,k=4,5,6. FALSE m=3,k=1 (1.28), m=4,k=1,2,3 (1.5,3,3.36), m=5,n=3,k<=5. So no route to all middle k.
# find additive functional: for all pure co-CP pieces: Tr( SCS + (G o tau)x1 )_- <= sum l_i tau_ii,  G_ii<=t, sum l_i <= sum (s_i s_j - t)_+
import sys,numpy as np,time,itertools
from scipy.optimize import minimize,linprog
np.seterr(all='ignore')
s=np.array([float(x) for x in sys.argv[1].split(',')]);t=float(sys.argv[2]);n=int(sys.argv[3]);T=float(sys.argv[4]);m=len(s);d=m*n
r=np.random.default_rng(1);t0=time.time();prs=list(itertools.combinations(range(m),2));bud=sum(max(s[i]*s[j]-t,0) for i,j in prs)
ss=np.repeat(s,n);pt=lambda M:M.reshape(m,n,m,n).transpose(0,3,2,1).reshape(d,d);N=len(prs)
def parts(x):
    A=(x[:d]+1j*x[d:]);A=A/np.linalg.norm(A)*np.sqrt(m);C=pt(np.outer(A,A.conj()));return C,np.einsum('iaja->ij',C.reshape(m,n,m,n))
def mat(z): G=np.diag(np.full(m,t)).astype(float);
def Gof(z):
    G=np.diag(np.full(m,t)).astype(float)
    for a,(i,j) in enumerate(prs): G[i,j]=G[j,i]=z[a]
    return G
def slack(x,z,P=False):
    C,tau=parts(x);M=ss[:,None]*C*ss[None]+np.kron(Gof(z)*tau,np.eye(n));l,U=np.linalg.eigh(M);v=z[N:N+m]@np.diag(tau).real-np.maximum(-l,0).sum()
    if not P: return v
    V=U[:,l<1e-9];Q=([email redacted]().T).reshape(m,n,m,n);QA=np.einsum('iaja->ij',Q)   # Tr Q(H x1)=sum H_ij QA_ji
    row=np.zeros(N+m+1);row[N:N+m]=np.diag(tau).real
    for a,(i,j) in enumerate(prs): row[a]=2*(tau[i,j]*QA[j,i]).real
    c0=np.trace(Q.reshape(d,d)@(ss[:,None]*C*ss[None])).real+t*(np.diag(tau)[email redacted](QA).real)
    return v,row,c0
cuts=[];rhs=[];z=np.concatenate([[min(t,s[i]*s[j]) for i,j in prs],np.zeros(m)]);X=[];hist=9
while time.t
[... 330 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:02:07

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:05 true. SECONDARY k=2, m>=4, decomposable. Idea KF2: for one coCP piece, sum of the two largest eigenvalues of (S C S + s1 s3 tau x 1)_- <= s1(s2-s3)(tau11+tau22)/2. KyFan-2 instead of trace norm (the LP that failed at (1,1,.6,.6) used the trace norm). Test kf.py.
E
cat > scratch/kf.py <<'E'
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); s=np.array(eval(sys.argv[2]),float); n=int(sys.argv[3]); k=int(sys.argv[4]); T0=float(sys.argv[5]); m=len(s); d=m*n
srt=sorted([s[i]*s[j] for i in range(m) for j in range(i)],reverse=True); t=srt[k-1]; bud=sum(srt[:k])-k*t
# weights l_i for budget: spread over pairs with s_i s_j>t
l=np.zeros(m)
for i in range(m):
    for j in range(i):
        e=max(s[i]*s[j]-t,0)/2; l[i]+=e; l[j]+=e
def f(x):
    B=(x[:d]+1j*x[d:]).reshape(m,n); nn=np.linalg.norm(B); B=B/nn
    # C_ij = b_j b_i^*
    SB=s[:,None]*B
    W=np.einsum('ja,ib->iajb',SB,SB.conj()).reshape(d,d); tau=B.conj()@B.T
    M=W+t*np.kron(tau,np.eye(n)); w,U=np.linalg.eigh((M+M.conj().T)/2); q=U[:,:k][:,w[:k]<0]
    v=[email redacted](tau).real+w[:k][w[:k]<0].sum()
    # gradient wrt conj(B)
    P=([email redacted]().T).reshape(m,n,m,n)
    # Tr P W = sum P[jb,ia] SB_ja conj SB_ib ; Tr P (t tau x1)= t sum P[j b,i b] conj(B_i.)·B_j.
    G=s[:,None]*np.einsum('jbia,ja->ib',P,SB)+t*np.einsum('jbib,ja->ia',P,B)+l[:,None]*B
    g=2*(G-v*B)/nn
    return v,np.concatenate([g.real.ravel(),g.imag.ravel()])
if __name__=="__main__":
    x=rng.normal(size=2*d); g=f(x)[1]; e=rng.normal(size=2*d); ck=(f(x+1e-6*e)[0]-f(x-1e-6*e)[0])/2e-6-g@e
    t0=time.time(); best=9; N=0
    while time.time()-t0<T0:
        r=minimize(f,rng.normal(size=2*d)*np.exp(rng.normal(size=2*d)),jac=True,method='L-BFGS-B',options=dict(maxiter=400)); N+=1
        if r.fun<best: best=r.fun; X=r.x
    B=(X[:d]+1j*X[d:]).reshape(m,n); B/=np.linalg.norm(B)
    print(s,'n',n,'k',k,'climbs',N,'gradcheck %.1e'%ck,'min slack %.6f'%best,'|b_i|^2',np.round(np.sum(abs(B)**2,1),3),flush=True)
E
export OMP_NUM_THREADS=1
(for a in "1 [1,1,.6] 3 2" "2 [1,1,.6,.6] 3 2" "3 [1,1,.6,.6] 4 2"; do python3 -I scratch/kf.py $a 15; done)&
(for a in "4 [1,.8,.6,.6] 3 2" "5 [1,.8,.6,.5] 4 2" "6 [1,1,.3,.3] 4 2"; do python3 -I scratch/kf.py $a 15; done)&
(for a in "4 [1,1,.6,.6] 3 3" "5 [1,1,.6,.6] 4 4" "6 [1,1,.8,.8,.8] 4 2"; do python3 -I scratch/kf.py $a 15; done)&
wait

description:
Test the Ky Fan 2 additive bound on single co-CP pieces

timeout:
90000
````

### TOOL RESULT  2026-12-24T06:02:53

````
[1.  0.8 0.6 0.6] n 3 k 2 climbs 11125 gradcheck -2.5e-11 min slack -0.028865 |b_i|^2 [0.317 0.189 0.254 0.24 ]
[1.  1.  0.6 0.6] n 3 k 3 climbs 9138 gradcheck 1.5e-10 min slack -0.022577 |b_i|^2 [0.289 0.252 0.23  0.23 ]
[1.  1.  0.6] n 3 k 2 climbs 22864 gradcheck 7.1e-11 min slack -0.000000 |b_i|^2 [0.487 0.487 0.025]
[1.  0.8 0.6 0.5] n 4 k 2 climbs 8339 gradcheck -6.2e-11 min slack -0.042216 |b_i|^2 [0.329 0.178 0.195 0.298]
[1.  1.  0.6 0.6] n 3 k 2 climbs 9269 gradcheck 3.1e-11 min slack -0.022577 |b_i|^2 [0.275 0.266 0.23  0.229]
[1.  1.  0.6 0.6] n 4 k 4 climbs 8122 gradcheck -1.3e-10 min slack -0.022577 |b_i|^2 [0.256 0.284 0.229 0.23 ]
[1.  1.  0.3 0.3] n 4 k 2 climbs 7209 gradcheck 4.1e-11 min slack -0.020726 |b_i|^2 [0.251 0.27  0.24  0.24 ]
[1.  1.  0.8 0.8 0.8] n 4 k 2 climbs 5966 gradcheck 2.2e-11 min slack -0.014588 |b_i|^2 [0.256 0.297 0.123 0.19  0.134]
[1.  1.  0.6 0.6] n 4 k 2 climbs 8098 gradcheck -2.6e-11 min slack -0.022577 |b_i|^2 [0.261 0.28  0.23  0.23 ]
[1]   Done                    ( for a in "1 [1,1,.6] 3 2" "2 [1,1,.6,.6] 3 2" "3 [1,1,.6,.6] 4 2";
do
    python3 -I scratch/kf.py $a 15;
done )
[2]-  Done                    ( for a in "4 [1,.8,.6,.6] 3 2" "5 [1,.8,.6,.5] 4 2" "6 [1,1,.3,.3] 4 2";
do
    python3 -I scratch/kf.py $a 15;
done )
[3]+  Done                    ( for a in "4 [1,1,.6,.6] 3 3" "5 [1,1,.6,.6] 4 4" "6 [1,1,.8,.8,.8] 4 2";
do
    python3 -I scratch/kf.py $a 15;
done )
````

### TOOL CALL Bash  2026-12-24T06:03:12

````
command:
cd /WORK/PC-7700002; cat scratch/kf.py >/dev/null; cat > scratch/pk.py <<'E'
# sup over decomposable (co-CP + optional CP) TP maps of -(w1+..+wk)-R_k(s)
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); s=np.array(eval(sys.argv[2]),float); n=int(sys.argv[3]); k=int(sys.argv[4]); T0=float(sys.argv[5]); m=len(s); d=m*n
srt=sorted([s[i]*s[j] for i in range(m) for j in range(i)],reverse=True); R=sum(srt[:k])
def pt(M): return M.reshape(m,n,m,n).transpose(0,3,2,1).reshape(d,d)
def f(x,r,full=False):
    A=(x[:d*r]+1j*x[d*r:]).reshape(m,n*r); tau=[email redacted]().T; l,U=np.linalg.eigh(tau); g=l**-.5; H=(U*g)@U.conj().T; SH=s[:,None]*H
    B=(SH@A).reshape(d,r); W=pt([email redacted]().T); w,V=np.linalg.eigh(W); q=V[:,:k]; v=w[:k].sum()
    Pg=pt([email redacted]().T)                 # v=Tr Pg B B^*
    Y=(Pg@B).reshape(m,n*r)             # dv=2Re<Y,dB>, dB=S dH A + S H dA
    G=SH.conj().T@Y
    Z=(s[:,None]*Y)@A.conj().T          # 2Re tr(Z^* dH)
    Zu=U.conj().T@(Z+Z.conj().T)/2@U; D=l[:,None]-l[None]; F=np.where(abs(D)<1e-9*l.max(),-.5*np.minimum(l[:,None],l[None])**-1.5,(g[:,None]-g[None])/np.where(D==0,1,D))
    K=U@(F*Zu)@U.conj().T; G=G+2*K@A
    gr=2*G
    if full: return v,B,w
    return v,np.concatenate([gr.real.ravel(),gr.imag.ravel()])
if __name__=="__main__":
    t0=time.time(); best=9; N=0; r0=2; x=rng.normal(size=2*d*r0); g=f(x,r0)[1]; e=rng.normal(size=2*d*r0); ck=(f(x+1e-6*e,r0)[0]-f(x-1e-6*e,r0)[0])/2e-6-g@e
    vals=[]
    while time.time()-t0<T0:
        r=int(rng.integers(max(1,-(-m//n)),7)); q=minimize(f,rng.normal(size=2*d*r)*np.exp(.7*rng.normal(size=2*d*r)),args=(r,),jac=True,method='L-BFGS-B',options=dict(maxiter=500)); N+=1; vals.append(q.fun+R)
        if q.fun<best: best=q.fun; X=(q.x,r)
    v=np.array(vals); print(s,'n',n,'k',k,'climbs',N,'gc %.0e'%ck,'min w1+..+wk + R_k = %.7f'%(best+R),'r',X[1],'frac tight %.2f'%np.mean(v<1e-5),'eig',np.round(f(*X,True)[2][:5],4),flush=True)
E
export OMP_NUM_THREADS=1
(for a in "1 [1,1,.6] 3 2" "2 [1,1,.6,.6] 3 2" "3 [1,1,.6,.6] 4 2"; do python3 -I scratch/pk.py $a 17; done)&
(for a in "4 [1,.8,.6,.6] 3 2" "5 [1,.8,.6,.5] 4 2" "6 [1,1,.3,.3] 4 2"; do python3 -I scratch/pk.py $a 17; done)&
(for a in "4 [1,1,.6,.6] 3 3" "5 [1,1,.6,.6] 4 4" "6 [1,1,.8,.8,.8] 4 2"; do python3 -I scratch/pk.py $a 17; done)&
(for a in "7 [1,.5,.5,.5] 4 2" "8 [1,1,1,.3] 4 2" "9 [1,.9,.2,.2,.2] 3 2"; do python3 -I scratch/pk.py $a 17; done)&
wait 2>/dev/null

description:
Search decomposable maps for violations at middle k

timeout:
90000
````

### TOOL RESULT  2026-12-24T06:04:03

````
[1.  0.5 0.5 0.5] n 4 k 2 climbs 11160 gc 2e-10 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-0.5  -0.5  -0.5  -0.25 -0.25]
[1.  1.  0.6 0.6] n 3 k 3 climbs 10299 gc 4e-10 min w1+..+wk + R_k = 0.0000000 r 2 frac tight 1.00 eig [-1.  -0.6 -0.6 -0.  -0. ]
[1.  1.  0.6] n 3 k 2 climbs 11967 gc -2e-11 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-1.   -0.6  -0.6   0.36  0.6 ]
[1.  0.8 0.6 0.6] n 3 k 2 climbs 8531 gc 4e-10 min w1+..+wk + R_k = 0.0000000 r 2 frac tight 1.00 eig [-0.8  -0.6  -0.48 -0.   -0.  ]
[1.  1.  0.6 0.6] n 3 k 2 climbs 8786 gc -5e-10 min w1+..+wk + R_k = 0.0000000 r 2 frac tight 1.00 eig [-1.  -0.6 -0.6 -0.  -0. ]
[1.  0.8 0.6 0.5] n 4 k 2 climbs 7628 gc -6e-11 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-0.8  -0.6  -0.5  -0.48 -0.4 ]
[1.  1.  1.  0.3] n 4 k 2 climbs 9034 gc -1e-09 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-1.  -1.  -1.  -0.3 -0.3]
[1.  1.  0.6 0.6] n 4 k 4 climbs 8263 gc -4e-10 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-1.  -0.6 -0.6 -0.6 -0.6]
[1.  1.  0.8 0.8 0.8] n 4 k 2 climbs 5189 gc -1e-09 min w1+..+wk + R_k = 0.0000000 r 2 frac tight 1.00 eig [-1.     -0.8    -0.8    -0.7097 -0.495 ]
[1.  0.9 0.2 0.2 0.2] n 3 k 2 climbs 8802 gc 2e-09 min w1+..+wk + R_k = 0.0000000 r 2 frac tight 1.00 eig [-0.9  -0.2  -0.18 -0.04 -0.  ]
[1.  1.  0.6 0.6] n 4 k 2 climbs 9683 gc -1e-10 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-1.  -0.6 -0.6 -0.6 -0.6]
[1.  1.  0.3 0.3] n 4 k 2 climbs 9106 gc -8e-11 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-1.  -0.3 -0.3 -0.3 -0.3]
````

### TOOL CALL Bash  2026-12-24T06:04:45

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:15 true. kf.py: KF2 additive piece bound FALSE (-.02..-.04) for m=4. pk.py: direct ascent over states with marginal S^2 (co-CP TP), m=4,5, k=2,3,4, about 100,000 climbs: EVERY climb ends exactly at -R_k(s) (no other local optimum). So (P) decomposable for all k looks true with a benign landscape: structural proof should exist. W=(id x Phi')(F(SxS)). Testing log-majorization prod_{i<=k}|w_i| <= prod of top k s_i s_j (lm.py).
E
cat > scratch/lm.py <<'E'
import sys; src=open('scratch/pk.py').read().split("if __name__")[0]; exec(src)
Rl=np.sum(np.log(srt[:k])); pw=float(sys.argv[6])
# objective: -sum_{i<=k} phi(-w_i), phi=log (pw=0) or power pw
def fl(x,r,full=False):
    A=(x[:d*r]+1j*x[d*r:]).reshape(m,n*r); tau=[email redacted]().T; l,U=np.linalg.eigh(tau); g=l**-.5; H=(U*g)@U.conj().T; SH=s[:,None]*H
    B=(SH@A).reshape(d,r); W=pt([email redacted]().T); w,V=np.linalg.eigh(W); q=V[:,:k]; u=np.maximum(-w[:k],1e-7)
    if pw==0: v=-np.log(u).sum(); c=1/u
    else: v=-(u**pw).sum(); c=pw*u**(pw-1)
    c=np.where(w[:k]<-1e-7,c,0.)
    if pw==0: v+= 0
    if full: return v,w
    Pg=pt((q*c)@q.conj().T); Y=(Pg@B).reshape(m,n*r); G=SH.conj().T@Y; Z=(s[:,None]*Y)@A.conj().T; Zu=U.conj().T@(Z+Z.conj().T)/2@U; D=l[:,None]-l[None]
    F=np.where(abs(D)<1e-9*l.max(),-.5*np.minimum(l[:,None],l[None])**-1.5,(g[:,None]-g[None])/np.where(D==0,1,D)); gr=2*(G+2*(U@(F*Zu)@U.conj().T)@A)
    return v,np.concatenate([gr.real.ravel(),gr.imag.ravel()])
top=np.log(srt[:k]).sum() if pw==0 else (np.array(srt[:k])**pw).sum()
t0=time.time(); vals=[]; best=9
while time.time()-t0<T0:
    r=int(rng.integers(max(1,-(-m//n)),6)); q=minimize(fl,rng.normal(size=2*d*r)*np.exp(.7*rng.normal(size=2*d*r)),args=(r,),jac=True,method='L-BFGS-B',options=dict(maxiter=500)); vals.append(-q.fun-top)
    if q.fun<best: best=q.fun; X=(q.x,r)
v=np.array(vals); print(s,'n',n,'k',k,'pw',pw,'climbs',len(v),'max excess %.7f'%v.max(),'frac tight %.2f'%np.mean(abs(v)<1e-5),'r',X[1],np.round(fl(*X,True)[1][:5],4),flush=True)
E
export OMP_NUM_THREADS=1
(for a in "1 [1,1,.6] 3 2 9 0" "2 [1,1,.6,.6] 3 2 9 0" "3 [1,.8,.6,.5] 4 2 9 0"; do python3 -I scratch/lm.py $a; done)&
(for a in "4 [1,.8,.6,.6] 3 3 9 0" "5 [1,.8,.6,.5] 4 4 9 0" "6 [1,1,.3,.3] 4 3 9 0"; do python3 -I scratch/lm.py $a; done)&
(for a in "4 [1,1,.6,.6] 3 3 9 .5" "5 [1,.8,.6,.5] 4 3 9 .3" "6 [1,1,.8,.8,.8] 4 2 9 .3"; do python3 -I scratch/lm.py $a; done)&
(for a in "7 [1,.7,.3] 4 2 9 0" "8 [1,1,1,.3] 4 2 9 0" "9 [1,.9,.2,.2,.2] 3 2 9 0"; do python3 -I scratch/lm.py $a; done)&
wait 2>/dev/null

description:
Test log-majorization of negative eigenvalues

timeout:
90000
````

### TOOL RESULT  2026-12-24T06:05:13

````
[1.  1.  0.6] n 3 k 2 pw 0.0 climbs 5133 max excess 0.0000000 frac tight 1.00 r 1 [-1.   -0.6  -0.6   0.36  0.6 ]
[1.  1.  0.6 0.6] n 3 k 3 pw 0.5 climbs 5225 max excess -0.0000000 frac tight 1.00 r 2 [-1.  -0.6 -0.6 -0.   0. ]
[1.  0.7 0.3] n 4 k 2 pw 0.0 climbs 4377 max excess 0.0000000 frac tight 1.00 r 1 [-0.7  -0.3  -0.21 -0.    0.  ]
[1.  0.8 0.6 0.6] n 3 k 3 pw 0.0 climbs 4036 max excess -0.2231436 frac tight 0.00 r 4 [-0.8    -0.6    -0.48    0.0008  0.0741]
[1.  0.8 0.6 0.5] n 4 k 3 pw 0.3 climbs 5033 max excess 0.0000000 frac tight 0.23 r 1 [-0.8  -0.6  -0.5  -0.48 -0.4 ]
[1.  1.  0.6 0.6] n 3 k 2 pw 0.0 climbs 3727 max excess -0.0000000 frac tight 1.00 r 2 [-1.  -0.6 -0.6 -0.  -0. ]
[1.  1.  1.  0.3] n 4 k 2 pw 0.0 climbs 4512 max excess 0.0000000 frac tight 1.00 r 1 [-1.  -1.  -1.  -0.3 -0.3]
[1.  0.8 0.6 0.5] n 4 k 4 pw 0.0 climbs 4081 max excess 0.0000000 frac tight 1.00 r 1 [-0.8  -0.6  -0.5  -0.48 -0.4 ]
[1.  1.  0.8 0.8 0.8] n 4 k 2 pw 0.3 climbs 2838 max excess -0.0000000 frac tight 1.00 r 2 [-1.     -0.8    -0.8    -0.646  -0.2716]
[1.  0.9 0.2 0.2 0.2] n 3 k 2 pw 0.0 climbs 3102 max excess -0.0000000 frac tight 1.00 r 2 [-0.9  -0.2  -0.18 -0.04 -0.  ]
[1.  0.8 0.6 0.5] n 4 k 2 pw 0.0 climbs 3605 max excess 0.0000000 frac tight 1.00 r 1 [-0.8  -0.6  -0.5  -0.48 -0.4 ]
[1.  1.  0.3 0.3] n 4 k 3 pw 0.0 climbs 4823 max excess 0.0000000 frac tight 1.00 r 1 [-1.  -0.3 -0.3 -0.3 -0.3]
````

### TOOL CALL Bash  2026-12-24T06:09:21

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- *** SECONDARY k=2, ALL m, decomposable: PROOF FOUND (true time in next line of log) ***
  (0) Drop the CP part, fill up tau with a co-CP piece on extra orthogonal B dimensions: WLOG C=sum_e b_j^e b_i^e* , tau=1. Then C=Z*(F x 1_E)Z with Z:e_i x y -> (y x b_i^e)_e ISOMETRY (Z*Z=tau x 1). So -1<=C<=1.
  (1) Monotone: S<=S' diagonal => S=DS', D contraction => F_k(S)<=F_k(S') (sum of k lowest, F_k>=0 form Tr of negative part). So s4..sm may be raised to s3.
  (2) Star bound: sum_{j in J} x_1j <= k, since [0,C_1J;C_J1,0] has norm ||C_1J||<=1. With x_1j<=1: sum_j s_j x_1j <= s2+s3 (k=2) => s1 may be lowered to s2 (Lemma 6 argument). So s=(1,1,b,..,b), target 1+b.
  (3) P=VV*, diagonalise beta=V_b*V_b (eigenvalues beta_l): v_l=sqrt(1-beta_l)u_l+sqrt(beta_l) r_l, u_l orthonormal in rows alpha, r_l orthonormal in rows beta. nu_l=-<u_l|C_aa|u_l>. sum nu_l<=K_p, nu_l<=1. -Tr PW<=sum_l M(nu_l), M(nu)=nu(1-b^2)/2+sqrt(b^2+nu^2(1-b^2)^2/4), = max top eigenvalue of D H D, D=diag(1,b), H 2x2 contraction with H11=nu. M convex increasing, M(0)=b, M(1)=1. So <= K_p+(k-K_p)b for k>=K_p, s=(1^p,b^(m-p)). QED for k=2 (p=2).
  Log-majorisation of the |w_i| is true for moderate s but false for small b (C_aa eigenvalues -1/2,-1/2).
  NEXT: all k, general s. k=3: reduces to s=(1,a,c,ac,..,ac), target a+c+ac.
E
cat > scratch/st.py <<'E'
# test steps (0)-(3) on random co-CP TP maps
import numpy as np
rng=np.random.default_rng(5); bad=0; mx=[-9]*4
for it in range(6000):
    m=int(rng.integers(2,6)); n=int(rng.integers(2,5)); r=int(rng.integers(max(1,-(-m//n)),6))
    A=rng.normal(size=(m,n*r))+1j*rng.normal(size=(m,n*r)); A*=np.exp(rng.normal(size=A.shape)); l,U=np.linalg.eigh([email redacted]().T); A=(U*l**-.5)@U.conj().T@A
    Bv=A.reshape(m,n,r); C=np.einsum('jar,ibr->iajb',Bv,Bv.conj()).reshape(m*n,m*n)
    mx[0]=max(mx[0],np.linalg.norm(C,2)-1)
    s=np.sort(rng.random(m)**rng.choice([.3,1,2]))[::-1]; Sn=np.repeat(s,n); w,V=np.linalg.eigh(Sn[:,None]*C*Sn)
    pr=sorted([s[i]*s[j] for i in range(m) for j in range(i)],reverse=True)
    if len(pr)>1: mx[1]=max(mx[1],-w[:2].sum()-pr[0]-pr[1])
    p=int(rng.integers(1,m)); b=rng.random(); Kp=p*(p-1)//2; Sn=np.repeat([1.]*p+[b]*(m-p),n); W=Sn[:,None]*C*Sn; w,V=np.linalg.eigh(W)
    k=int(rng.integers(max(Kp,1),max(Kp,1)+p*(m-p)+1)); k=min(k,m*n); mx[2]=max(mx[2],-w[:k].sum()-Kp-(k-Kp)*b)
    V=V[:,:k]
    if k<=min(p,m-p)*n:
        e,Q=np.linalg.eigh(V[p*n:].conj().T@V[p*n:]); V=V@Q; tot=0
        for q in range(k):
            u=V[:p*n,q]; u=u/np.linalg.norm(u); nu=-(u.conj()@C[:p*n,:p*n]@u).real; M=nu*(1-b*b)/2+np.sqrt(b*b+nu*nu*(1-b*b)**2/4)
            mx[3]=max(mx[3],-(V[:,q].conj()@W@V[:,q]).real-M)
print('norm C-1 %.1e, k=2 excess %.4f, two-level excess %.4f, per-vector excess %.4f'%tuple(mx))
E
python3 -I scratch/st.py

description:
Save the proof sketch and test each step numerically
````

### TOOL RESULT  2026-12-24T06:09:22

````
Thu Dec 24 06:09:21 UTC 2026
norm C-1 1.6e-12, k=2 excess 0.0000, two-level excess 0.0000, per-vector excess 0.0000
````

### TOOL CALL Bash  2026-12-24T06:10:44

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:12 true. st.py: steps (0)-(3) PASS (6,000 random). NEW LEAD for MAIN TARGET: proof (3) needs only |C|<=1. For BP C, lower bound C>=-1 holds. Upper bound C<=1 true for Breuer-Hall and Choi (not for CP parts). If every BP C can be reduced (subtract PSD Q, refill tau with co-CP on extra B dims) to C<=1, main target follows. Test up.py.
E
grep -n "^def" scratch/hl.py scratch/ak.py input/nd.py | head -30; ls input | head -20

description:
Save lead, list helper functions for nondecomposable maps
````

### TOOL RESULT  2026-12-24T06:10:44

````
scratch/hl.py:6:def hat(C,n):
scratch/hl.py:8:def h(C,n,b):
scratch/hl.py:11:def build(kind,n,z,pr):
scratch/ak.py:4:def ptrB(C,n): return np.einsum('iaja->ij',C.reshape(3,n,3,n))
scratch/ak.py:5:def norm(C,n):
scratch/ak.py:7:def gam(C,n): return C.reshape(3,n,3,n).transpose(0,3,2,1).reshape(3*n,3*n)
scratch/ak.py:8:def psd(d,r,rng):
scratch/ak.py:10:def AK(C,n):
scratch/ak.py:14:def test(C,n,b,V=None):
scratch/ak.py:19:def haar(rng,d):
scratch/ak.py:21:def choi(rng,n=3):
input/nd.py:5:def choi(a,b,c):
input/nd.py:9:def fam():
input/nd.py:15:def beta(W,m,n,k=200,it=40):
accepted_results.json
adv.py
earlier_notes.md
known_proofs.md
known_verify.py
nd.py
problem.json
related_index.md
related_issues.json
runs
session1
statement.md
````

### TOOL CALL Bash  2026-12-24T06:10:54

````
command:
cd /WORK/PC-7700002; sed -n 1,30p scratch/hl.py; sed -n 1,40p scratch/ak.py; sed -n 1,16p input/nd.py

description:
Read helper code
````

### TOOL RESULT  2026-12-24T06:10:54

````
# tau=1. h1=min eig(W+b+(1-b)Chat/2), h2 = 2 - top2(Chat), h3 = 1+b+w1+w2 (target), adversarial
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from ak import *
from scipy.optimize import minimize
def hat(C,n):
    Z=np.zeros_like(C); D=C[:n,:n]+C[n:2*n,n:2*n]; Z[:2*n,:2*n]=np.kron(np.eye(2),D)-C[:2*n,:2*n]; return Z
def h(C,n,b):
    S=np.kron(np.diag([1,1,b]),np.eye(n)); W=S@C@S; Z=hat(C,n); e=np.linalg.eigvalsh(Z)
    return np.linalg.eigvalsh(W+b*np.eye(3*n)+(1-b)/2*Z)[0], 2-e[-2:].sum(), 1+b+np.linalg.eigvalsh(W)[:2].sum()
def build(kind,n,z,pr):
    if kind=='choi':
        A=(z[:9]+1j*z[9:18]).reshape(3,3); B=(z[18:27]+1j*z[27:36]).reshape(3,3); F=np.kron(A,B); return F@[email redacted]().T
    r1,r2=pr; m=3*n; C=np.zeros((m,m),complex)
    if r1: G=(z[:m*r1]+1j*z[m*r1:2*m*r1]).reshape(m,r1); C=C+gam([email redacted]().T,n); z=z[2*m*r1:]
    if r2: G=(z[:m*r2]+1j*z[m*r2:2*m*r2]).reshape(m,r2); C=[email redacted]().T
    return C
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); out={}
    while time.time()-t0<T:
        b=rng.choice([.1,.3,.5,.7,.9]); i=int(rng.integers(0,3))
        if rng.random()<.4: kind,n,pr,d='choi',3,choi(rng),36; pr=gam(pr,3) if rng.random()<.5 else pr
        else:
            kind='dec'; n=int(rng.integers(2,5)); pr=(int(rng.integers(0,4)),int(rng.integers(0,4))); d=6*n*sum(pr)
            if d==0: continue
        def f(z):
            C=build(kind,n,z,pr); t=np.linalg.eigvalsh(ptrB(C,n))
            return 1. if t[0]<1e-3*t[2] else h(norm(C,n),n,b)[i]
        r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=50)); k=(i+1,kind,'%d%d'%(pr[0]>0,pr[1]>0) if kind=='dec' else '')
        c=out.setdefault(k,[0,9]); c[0]+=1; c[1]=min(c[1],f(r.x))
# test: W + b tau x1 + (1-b) A_K >= 0 , tau=1, A_K=1/2[[|K*|,-K],[-K*,|K|]] on rows 1,2, K=C_12 (row basis = given or random V)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
def ptrB(C,n): return np.einsum('iaja->ij',C.reshape(3,n,3,n))
def norm(C,n):
    t=ptrB(C,n); w,U=np.linalg.eigh(t); F=np.kron([email redacted](w**-.5)@U.conj().T,np.eye(n)); return F@[email redacted]().T
def gam(C,n): return C.reshape(3,n,3,n).transpose(0,3,2,1).reshape(3*n,3*n)
def psd(d,r,rng):
    G=rng.normal(size=(d,r))+1j*rng.normal(size=(d,r)); return [email redacted]().T
def AK(C,n):
    K=C[:n,n:2*n]; u,s,vh=np.linalg.svd(K); A=np.zeros((3*n,3*n),complex)
    A[:n,:n]=(u*s)@u.conj().T/2; A[n:2*n,n:2*n]=(vh.conj().T*s)@vh/2; A[:n,n:2*n]=-K/2; A[n:2*n,:n]=-K.conj().T/2
    return A
def test(C,n,b,V=None):
    if V is not None:
        U=np.eye(3,dtype=complex); U[:2,:2]=V; F=np.kron(U,np.eye(n)); C=F@[email redacted]().T
    S=np.kron(np.diag([1,1,b]),np.eye(n))
    return np.linalg.eigvalsh(S@C@S+b*np.eye(3*n)+(1-b)*AK(C,n))[0]
def haar(rng,d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))); return q*(np.diag(r)/abs(np.diag(r)))
def choi(rng,n=3):
    # generalized Choi maps a+b+c=2 type: Phi[a,b,c] extremal: 0<=a<=1, bc=(1-a)^2, a+b+c=2
    a=rng.uniform(0,1); s=2-a; p=(1-a)**2; d=s*s-4*p; B=(s+np.sqrt(d))/2; c=s-B
    if rng.random()<.5: B,c=c,B
    C=np.zeros((9,9),complex)
    for i in range(3):
        for j in range(3):
            C[3*i+j,3*i+j]+= [a,B,c][(j-i)%3]
            if i!=j: C[3*i+i,3*j+j]-=1
    return C
if __name__=="__main__":
    seed=int(sys.argv[1]); N=int(sys.argv[2]); rng=np.random.default_rng(seed); res={}
    for t in range(N):
        b=rng.uniform(.02,.98); kind=['cop','dec','cp','choi','choi+'][t%5]; n=3 if 'choi' in kind else int(rng.integers(2,6))
        if kind=='cop': C=gam(psd(3*n,int(rng.integers(1,5)),rng),n)
        elif kind=='cp': C=psd(3*n,int(rng.integers(1,5)),rng)
        elif kind=='dec': C=gam(psd(3*n,int(rng.integers(1,4)),rng),n)+rng.uniform(0,1)*psd(3*n,1,rng)
        else:
            C=choi(rng); A=np.eye(3)+rng.uniform
[... 1494 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:11:05

````
command:
cd /WORK/PC-7700002; cat > scratch/up.py <<'E'
# mode L: max eigenvalue of normalised filtered BP C. mode N: negativity on rows 1,2 of min(C,1) minus 1
import sys,time; sys.path.insert(0,'/WORK/PC-7700002/scratch')
import numpy as np
from ak import choi,gam,psd
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); mode=sys.argv[3]; kind=sys.argv[4]
U4=np.kron(np.eye(2),[[0,1],[-1,0]]); O=np.eye(4).ravel(); SW=np.eye(16).reshape((4,)*4).transpose(0,1,3,2).reshape(16,16); J=np.kron(np.eye(4),U4); BH=np.eye(16)-np.outer(O,O)-J@SW@J.T
def base():
    if kind=='bh': return BH,4,4
    if kind=='choi': C=choi(rng); return C,3,3
    if kind=='choiG': return gam(choi(rng),3),3,3
    n=int(rng.integers(2,5)); return gam(psd(3*n,int(rng.integers(1,4)),rng),n)+rng.random()*psd(3*n,1,rng),3,n
def nrm(C0,m0,n0,z):   # filter A: 3 x m0, B: n0 x n0
    a=3*m0; A=(z[:a]+1j*z[a:2*a]).reshape(3,m0); B=(z[2*a:2*a+n0*n0]+1j*z[2*a+n0*n0:]).reshape(n0,n0)
    F=np.kron(A,B); C=F@[email redacted]().T; t=np.einsum('iaja->ij',C.reshape(3,n0,3,n0)); w,U=np.linalg.eigh(t)
    if w[0]<1e-4*w[2]: return None
    G=np.kron((U*w**-.5)@U.conj().T,np.eye(n0)); return G@[email redacted]().T
def val(C,n):
    w,V=np.linalg.eigh(C)
    if mode=='L': return w[-1]-1
    Ct=(V*np.minimum(w,1))@V.conj().T; e=np.linalg.eigvalsh(Ct[:2*n,:2*n]); return -e[e<0].sum()-1
t0=time.time(); best=-9; N=0
while time.time()-t0<T0:
    C0,m0,n0=base(); d=6*m0+2*n0*n0
    def f(z):
        C=nrm(C0,m0,n0,z); return 1. if C is None else -val(C,n0)
    r=minimize(f,rng.normal(size=d),method='L-BFGS-B',options=dict(maxiter=60)); N+=1
    if -r.fun>best: best=-r.fun
print(mode,kind,N,'max %.5f'%best)
E
export OMP_NUM_THREADS=1
for kd in choi choiG bh dec; do (for md in L N; do python3 -I scratch/up.py 1 22 $md $kd; done)& done; wait 2>/dev/null

description:
Test the contraction property for block-positive operators

timeout:
90000
````

### TOOL RESULT  2026-12-24T06:11:49

````
L bh 418 max 1.00000
L choiG 156 max 0.99930
L choi 175 max 0.99684
L dec 91 max 1.89392
N bh 261 max -0.00000
N choiG 130 max -0.00316
N choi 114 max -0.00089
N dec 84 max 0.00924
````

## ASSISTANT  2026-12-24T06:12:18

Remarkable. Filtered Choi and Breuer-Hall maps all satisfy C ≤ 1, so the exact bound already covers them. I'll test whether this fails for the stored extremal non-decomposable witnesses.

### TOOL CALL Bash  2026-12-24T06:12:24

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- up.py: normalised filtered BP: max eig(C) <= 1 for Choi (all filters), Choi^Gamma, Breuer-Hall (3 rows of 4). So THEOREM (class U): C=C1+C2, C2>=0, C1 BP with C1<=tau1 x 1 => exact (P) for m=3 all k, and k=2 for all m. Contains decomposable, all filtered Choi, BH. QUESTION: does every BP C split like this? (C1<=tau1 x 1 is additive, so enough on extremal rays.) Dual: sigma + X_A x 1 - X >= 0 (X>=0, sigma sep) => separable?
E
cat > scratch/ew.py <<'E'
import numpy as np
D=np.load('/WORK/PC-11171/out/runs/extremal_witnesses.npz')
for key in D.files:
    A=D[key]; n=int(key[1]); out=[]; neg=[]
    for W in A:
        d=W.shape[0]; m=d//n; res=[]
        for (M,a,b) in ((W,m,n),(W.reshape(m,n,m,n).transpose(1,0,3,2).reshape(d,d),n,m)):
            t=np.einsum('iaja->ij',M.reshape(a,b,a,b)); w,U=np.linalg.eigh(t); G=np.kron((U*np.maximum(w,1e-12)**-.5)@U.conj().T,np.eye(b)); e=np.linalg.eigvalsh(G@[email redacted]().T); res.append((e[0],e[-1]))
        out.append(res)
    o=np.array(out); print(key,A.shape,'A-side min eig %.4f max eig %.4f #>1: %d | B-side min %.4f max %.4f #>1: %d'%(o[:,0,0].min(),o[:,0,1].max(),(o[:,0,1]>1+1e-6).sum(),o[:,1,0].min(),o[:,1,1].max(),(o[:,1,1]>1+1e-6).sum()))
E
python3 -I scratch/ew.py | head -20

description:
Check the contraction property on stored extremal witnesses
````

### TOOL RESULT  2026-12-24T06:12:24

````
Thu Dec 24 06:12:24 UTC 2026
W3 (12, 9, 9) A-side min eig -0.8261 max eig 1.6763 #>1: 12 | B-side min -0.8183 max 1.5456 #>1: 12
W4 (12, 12, 12) A-side min eig -0.7279 max eig 1.4200 #>1: 10 | B-side min -0.9818 max 1.6542 #>1: 12
````

### TOOL CALL Bash  2026-12-24T06:12:49

````
command:
cd /WORK/PC-7700002; cat > scratch/uq.py <<'E'
# (U'): max over Y>=0, 0<=R<=1 on alpha x B, alpha 2-dim: -Tr Y C - ||R-Y||_1 <= 1 ?  <=> exists C'<=C, |C'|<=1, neg(C'_aa)<=1
import sys,time; sys.path.insert(0,'/WORK/PC-7700002/scratch')
import numpy as np
from ak import choi,gam,psd
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); kind=sys.argv[3]
D=np.load('/WORK/PC-11171/out/runs/extremal_witnesses.npz')
def cn(M,n,F=None):
    d=3*n
    if F is not None: G=np.kron(np.eye(3),F); M=G@[email redacted]().T
    t=np.einsum('iaja->ij',M.reshape(3,n,3,n)); w,U=np.linalg.eigh(t); G=np.kron((U*w**-.5)@U.conj().T,np.eye(n)); return G@[email redacted]().T
def filt(n): return np.eye(n)+rng.choice([0,.4,1])*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
def draw():
    if kind in('W3','W4'):
        A=D[kind]; n=int(kind[1]); M=A[rng.integers(len(A))]; d=3*n
        if n==3 and rng.random()<.5: M=M.reshape(3,3,3,3).transpose(1,0,3,2).reshape(9,9)
        if rng.random()<.5: M=gam(M,n)
        return cn(M,n,filt(n)),n
    if kind=='choi': return cn(choi(rng),3,filt(3)),3
    n=int(rng.integers(2,4)); return cn(gam(psd(3*n,int(rng.integers(1,3)),rng),n)+rng.random()*psd(3*n,1,rng),n),n
def iso(e):
    E=(e[:6]+1j*e[6:]).reshape(3,2); u,s,vh=np.linalg.svd(E,full_matrices=False); return u@vh
def F(z,C,n):
    d=3*n; q=2*n; G=(z[:d*d]+1j*z[d*d:2*d*d]).reshape(d,d); o=2*d*d; K=(z[o:o+q*q]+1j*z[o+q*q:o+2*q*q]).reshape(q,q); e=z[o+2*q*q:]
    Y=[email redacted]().T; H=[email redacted]().T; I=np.linalg.inv(np.eye(q)+H); R=np.eye(q)-I
    def tn(e): E=np.kron(iso(e),np.eye(n)); return E@[email redacted]().T-Y,E
    Dm,E=tn(e); w,V=np.linalg.eigh(Dm); sg=(V*np.tanh(w/1e-4))@V.conj().T; v=-np.trace(Y@C).real-abs(w).sum()
    gG=2*(-C+sg)@G; gR=-E.conj().T@sg@E; gK=2*(I@gR@I)@K; ge=np.zeros(12)
    B=E@[email redacted]().T
    for i in range(12):
        x=e.copy(); x[i]+=1e-6; ge[i]=-np.sum(sg.conj()*(tn(x)[0]-Dm)).real/1e-6
    return -v,-np.concatenate([gG.real.ravel(),gG.imag.ravel(),gK.real.ravel(),gK.imag.ravel(),ge])
t0=time.time(); vals=[]
while time.time()-t0<T0:
    C,n=draw(); best=-9
    for _ in range(3):
        d=3*n; z0=rng.normal(size=2*d*d+8*n*n+12)*.4; r=minimize(F,z0,args=(C,n),jac=True,method='L-BFGS-B',options=dict(maxiter=250)); best=max(best,-r.fun)
    vals.append(best-1)
v=np.array(vals); print(kind,len(v),'max of f-1: %.5f'%v.max(),'bad>1e-4: %d'%(v>1e-4).sum(),np.round(np.sort(v)[-5:],4))
E
export OMP_NUM_THREADS=1
for k in W3 W4 choi dec; do timeout 110 python3 -I scratch/uq.py 1 70 $k & done; wait 2>/dev/null

description:
Test the relaxed truncation condition on witnesses

timeout:
115000
````

### TOOL RESULT  2026-12-24T06:14:00

````
choi 154 max of f-1: -0.16471 bad>1e-4: 0 [-0.2675 -0.2436 -0.2281 -0.1994 -0.1647]
W3 153 max of f-1: -0.22706 bad>1e-4: 0 [-0.3152 -0.3015 -0.2873 -0.2348 -0.2271]
dec 150 max of f-1: -0.02114 bad>1e-4: 0 [-0.0324 -0.0293 -0.0263 -0.0223 -0.0211]
W4 152 max of f-1: -0.49962 bad>1e-4: 0 [-0.5344 -0.5232 -0.5209 -0.519  -0.4996]
````

### TOOL CALL Bash  2026-12-24T06:15:49

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- ew.py: stored extremal witnesses W3,W4 have max eig up to 1.68, so class U is NOT all BP maps. (U') "exists C'<=C, |C'|<=1, neg(C'_aa)<=1" (would give the main target) no violation seen in uq.py, but optimiser weak, no proof. 
- PLAN: new Theorem = class U (C=C1+C2, C2>=0, C1 BP <= tau1 x 1): k in {1,2,K-1,K} all m. Class contains decomposable, X->Phi0(AXA*) with Phi0 = generalized Choi [a,b,c]/2 (a<=1,a+b+c=2: eigenvalues (a+1)/2,(a-2)/2,b/2,c/2) and Breuer-Hall (eigs -1,0,2/(n-2)).
- FLAG LEMMA to test (fl.py): Hermitian contraction C, 1=sig_1>=..: F_k(SCS)<=sum_p (sig_p-sig_{p+1}) F_k(C_[p]). Would give k=K-2 for all m (s=(1^(m-2),a,b)).
E
cat > scratch/fl.py <<'E'
import numpy as np,sys,time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); L=int(sys.argv[3])
def Fk(M,k): return -np.minimum(np.linalg.eigvalsh(M)[:k],0).sum()
best=-9; t0=time.time(); N=0
while time.time()-t0<T0:
    dims=rng.integers(1,4,size=L); d=dims.sum(); k=int(rng.integers(1,4)); cum=np.cumsum(dims)
    def f(z,full=False):
        H=(z[:d*d]+1j*z[d*d:2*d*d]).reshape(d,d); H=H+H.conj().T; w,V=np.linalg.eigh(H); C=(V*(w/np.sqrt(1+w*w) if mode else np.tanh(5*w)))@V.conj().T
        r=1/(1+np.exp(-z[2*d*d:])); sg=np.concatenate([[1],np.cumprod(r)]); S=np.repeat(sg,dims); W=S[:,None]*C*S
        v=Fk(W,k)-sum((sg[p]-(sg[p+1] if p+1<L else 0))*Fk(C[:cum[p],:cum[p]],k) for p in range(L))
        return (v,sg,np.linalg.eigvalsh(C)) if full else -v
    mode=rng.random()<.5
    r=minimize(f,rng.normal(size=2*d*d+L-1),method='L-BFGS-B',options=dict(maxiter=60)); N+=1
    if -r.fun>best: best=-r.fun; info=(dims,k,f(r.x,True))
print('levels',L,N,'max excess %.6f'%best,info[0],info[1],np.round(info[2][1],3),np.round(info[2][2],3))
E
export OMP_NUM_THREADS=1
for a in "1 25 2" "2 25 2" "3 25 3" "4 25 3"; do python3 -I scratch/fl.py $a & done; wait 2>/dev/null

description:
Test the flag lemma for general contractions

timeout:
60000
````

### TOOL RESULT  2026-12-24T06:16:14

````
Thu Dec 24 06:15:49 UTC 2026
/WORK/PC-7700002/scratch/fl.py:10: RuntimeWarning: overflow encountered in exp
  r=1/(1+np.exp(-z[2*d*d:])); sg=np.concatenate([[1],np.cumprod(r)]); S=np.repeat(sg,dims); W=S[:,None]*C*S
/WORK/PC-7700002/scratch/fl.py:10: RuntimeWarning: overflow encountered in exp
  r=1/(1+np.exp(-z[2*d*d:])); sg=np.concatenate([[1],np.cumprod(r)]); S=np.repeat(sg,dims); W=S[:,None]*C*S
/WORK/PC-7700002/scratch/fl.py:10: RuntimeWarning: overflow encountered in exp
  r=1/(1+np.exp(-z[2*d*d:])); sg=np.concatenate([[1],np.cumprod(r)]); S=np.repeat(sg,dims); W=S[:,None]*C*S
levels 2 267 max excess 0.085123 [2 3] 2 [1.    0.353] [-0.484 -0.213  0.854  0.983  0.992]
levels 3 138 max excess 0.050881 [1 1 1] 1 [1.    0.454 0.   ] [-1.  1.  1.]
/WORK/PC-7700002/scratch/fl.py:10: RuntimeWarning: overflow encountered in exp
  r=1/(1+np.exp(-z[2*d*d:])); sg=np.concatenate([[1],np.cumprod(r)]); S=np.repeat(sg,dims); W=S[:,None]*C*S
levels 2 270 max excess 0.095886 [2 3] 3 [1.    0.458] [-0.448 -0.235  0.954  0.989  0.996]
levels 3 126 max excess 0.050933 [1 1 3] 2 [1.    0.453 0.   ] [-1. -1.  1.  1.  1.]
````

### TOOL CALL Bash  2026-12-24T06:16:46

````
command:
cd /WORK/PC-7700002; cat > scratch/e1.py <<'E'
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(0)
# diagonal form: max X+bJ-b^2T-1-b, nu_l<=1, nu1+nu2<=1, t_l^2<=min(h_l(1+T_l), h_l(1+h_other)), T_l>=0 (T1+T2<=1 optional), lam+mu=1
def run(sumT,E1,N=400):
    best=-9
    for _ in range(N):
        def f(z,full=False):
            s=lambda x:.5+.5*np.sin(x); n1=1-z[0]**2; n2=min(1.,1-n1)-z[1]**2; h=np.array([1-n1,1-n2]); T=np.array([s(z[2]),0]); T[1]=(1-T[0] if sumT else 1)*s(z[3]); mu=np.array([s(z[4]),s(z[5])]); b=s(z[6])
            t2=h*(1+T)
            if E1: t2=np.minimum(t2,h*(1+h[::-1]))
            v=((1-mu)*(1-h)).sum()+2*b*np.sqrt(mu*(1-mu)*t2).sum()-b*b*(mu*T).sum()-1-b
            return (v,b,n1,n2,T,mu,t2) if full else -v
        r=minimize(f,rng.uniform(-2,2,7),method='Nelder-Mead',options=dict(maxiter=3000,xatol=1e-7,fatol=1e-10))
        if -r.fun>best: best=-r.fun; z=r.x
    print('sumT',sumT,'E1',E1,'max %.6f'%best,[np.round(x,3) for x in f(z,True)[1:]])
for a in ((1,0),(0,1),(1,1)): run(*a)
E
python3 -I scratch/e1.py; date -u; grep -n "t1^2<=h1(1+h2)\|h1(1+h2)" notes.md | cut -c1-400 | head

description:
Check whether two scalar inequalities imply the main target
````

### TOOL RESULT  2026-12-24T06:17:17

````
sumT 1 E1 0 max 0.093348 [np.float64(0.473), np.float64(0.0), np.float64(1.0), array([1., 0.]), array([0.418, 0.   ]), array([2., 0.])]
sumT 0 E1 1 max 0.000000 [np.float64(1.0), np.float64(-4.254), np.float64(-3.66), array([0.996, 0.976]), array([0.725, 0.702]), array([10.484,  9.21 ])]
sumT 1 E1 1 max 0.000000 [np.float64(1.0), np.float64(0.193), np.float64(0.758), array([0.232, 0.   ]), array([0.396, 0.195]), array([0.994, 0.242])]
Thu Dec 24 06:17:17 UTC 2026
51:- 05:44 ab.py: (A),(B), t1^2<=h1+h2/2, t1^2<=h1(1+h2) and E all hold numerically (sup 0). NEW: (F) sum_k (1+t_k^2)/(1+h_k) <= 2 would imply E: with e1=1+x,e2=1-z, delta_k=t_k^2-h_k: x<=delta1/(1+h1), z>=|delta2|/(1+h2). Testing F.
````

## ASSISTANT  2026-12-24T06:18:32

The main target for m=3 now reduces to one clean inequality, t1² ≤ h1(1+h2) for block-positive C. I'll record it, write up what is already proved, and use any time left on that inequality.

### TOOL CALL Bash  2026-12-24T06:18:36

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:18 true. fl.py: flag lemma FALSE (.05-.09). So k=3..K-2 (m>=4) open: k=3 reduces to s=(1,a,c,ac,..,ac).
- *** MAIN TARGET REDUCED (e1.py, scalar part numeric): (P) m=3 all BP follows from Lemma 3 (t^2<=h1(1+T1), T1+T2<=1) plus (E1): |<u|C|e3 f>|^2 <= (1+C[u])(2+C[w]) for all unit u perp w in rows 1,2 and unit f. Equivalent: ||X*u||^2 <= M[u](1+min_{w perp u}M[w]), M=C_aa+1, X=C_{a3}. For contractions it is trivial: t^2<=1-nu^2=h1(2-h1), h1+h2>=1. Open for general BP. LMI in C: x(1+C[u])+2sqrt(x)Re<u|C|f>+2+C[w]>=0. ***
- NOW: write-up of Theorem (class U).
E
wc -l out/*; sed -n 1,60p out/README.md; python3 - <<'E'
import json; r=json.load(open('out/summary.json'))
for k,v in r.items(): print(k,':',json.dumps(v)[:900])
E

description:
Record state and view current deliverables
````

### TOOL RESULT  2026-12-24T06:18:36

````
Thu Dec 24 06:18:36 UTC 2026
     30 out/README.md
      7 out/check_output.txt
     19 out/log.md
    167 out/proof.md
     27 out/summary.json
wc: out/runs: Is a directory
      0 out/runs
     13 out/sources.md
wc: out/src: Is a directory
      0 out/src
    210 out/verify.py
    473 total
# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps

**Question (P).** Let Phi: M_m -> M_n be positive and trace preserving, psi a unit vector in C^m x C^m with Schmidt coefficients s_1 >= ... >= s_m, and w_1 <= w_2 <= ... the eigenvalues of W = (id x Phi)(psi psi*). Let R_k be the sum of the k largest products s_i s_j (i < j) and K = m(m-1)/2. Is w_1 + ... + w_k >= -R_k always? The transposition gives equality.

**Status: partial result.** The question is settled for k = K-1 and decomposable maps, and completely for m = 3 and decomposable maps. For all positive maps we get k = K-1 up to a small explicit term. The middle range 1 < k < K-1 for m >= 4 stays open.

## Claims

1. The cases k = 1 and k = K hold for all positive maps, and the reduction to s = (1,...,1,b) is valid (Propositions 4, 5, Lemma 6). These are tools and not claimed as new.
2. The operator inequality for a completely co-positive piece (Lemma 7) holds, with exact algebra.
3. Theorem A: for m >= 3, K-1 <= mn and every decomposable Phi, w_1 + ... + w_{K-1} >= -R_{K-1}. The transposition gives equality for every s.
4. Theorem B: for every positive Phi the same bound holds with an extra term (m-2) s_{m-1}^2 delta(b), b = s_m/s_{m-1}, delta(b) = (b/2)(sqrt(b^2+8) - b - 2), and 0 <= delta <= 0.0934. The term vanishes for b = 0 and b = 1.
5. For m = 3, (P) holds for all k, all n and all decomposable maps, and for all positive maps when n = 2. For a qutrit-qubit state whose qutrit marginal has eigenvalues s_i^2, the negativity is at most s_1(s_2+s_3).
6. Negative controls: four wrong inputs are detected by the checker.

The proofs are in `proof.md`. The checker tests the algebra exactly and the statements on random instances. The random tests are not part of the proof.

## Reproduce

`python3 -I verify.py` in this folder (numpy and sympy, about 10 seconds, exit code 0 if all claims pass). The saved output is `check_output.txt`.

- `src/independent_test.py SEED SECONDS`: second test of Theorems A and B that shares no code with `verify.py`. Logs are `runs/independent_1.log` and `runs/independent_2.log`.
- `src/search_nondecomposable.py`, `src/search_decomposable.py`: searches for a counterexample to (P). None was found. The best ratios F_k/R_k are in `runs/search_nondec_*.log`.
- `src/frame_certificates.py SEED n SECONDS`: numerical certificates for m = 3, k = 2 and all positive maps. For all 785 random projectors tried, a certificate for the bound without the delta term was found (logs `runs/frame_*.log`). This is an observation and not a proof.
- `src/additive_lp.py`: the linear-programming experiment of Section 8 of the proof. Logs are `runs/additive_lp_*.log`.

## What stays open

- 1 < k < K-1 for m >= 4, also for decomposable maps.
- Whether the delta term can be removed for non-decomposable maps. The first such case is m = 3, k = 2. The numerical certificates suggest that it can.
verdict : "[setup value]"
claim : "partial result"
title : "Transposition is extremal for k=K-1 sums of lowest eigenvalues (all decomposable maps, m=3 complete)"
open_part : "Whether the k lowest eigenvalues of (id x Phi)(psi psi*) always sum to at least minus the k largest products of Schmidt coefficients. This addresses the case k = K-1 with K = m(m-1)/2, in particular the first open case m = 3, k = 2."
builds_on : "None"
result : "Let Phi: M_m -> M_n be positive and trace preserving, psi a pure state with Schmidt coefficients $s_1 \\ge ... \\ge s_m$, $W = (id \\otimes Phi)(psi psi^*)$, $K = m(m-1)/2$, and $R_k$ the sum of the k largest products $s_i s_j$ with $i<j$. For every $m \\ge 3$ with $K-1 \\le mn$ and every decomposable Phi, the $K-1$ lowest eigenval
[... 2811 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:18:37

````
command:
cd /WORK/PC-7700002; sed -n 1,38p out/proof.md; echo; echo =====; sed -n 40,69p out/proof.md; echo ====; sed -n 150,190p out/proof.md; grep -n "^def \|CLAIM" out/verify.py | cut -c1-200; tail -20 out/check_output.txt | cut -c1-300

description:
Read proof statements and checker structure
````

### TOOL RESULT  2026-12-24T06:18:37

````
# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps

## 0. Setting and results

Let $m,n\ge 2$. Let $\Phi:M_m\to M_n$ be linear, positive and trace preserving. Let $\psi\in C^m\otimes C^m$ be a unit vector with Schmidt coefficients $s_1\ge\dots\ge s_m\ge0$. Put $W=(\mathrm{id}\otimes\Phi)(\psi\psi^*)$ with eigenvalues $w_1\le w_2\le\dots\le w_{mn}$. Let $K=m(m-1)/2$, and let $R_k(s)$ be the sum of the k largest of the numbers $s_is_j$, $i<j$. For the transposition, the negative eigenvalues of W are the numbers $-s_is_j$, so $w_1+\dots+w_k=-R_k(s)$ for $k\le K$.

**Question (P).** Is $w_1+\dots+w_k\ge-R_k(s)$ for all m, n, k, $\Phi$ and $\psi$?

A map is *decomposable* if it is a sum of a completely positive map and a completely positive map composed with the transposition.

**Theorem A.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be decomposable. Then $w_1+\dots+w_{K-1}\ge-R_{K-1}(s)$. Equality holds for the transposition, for every s.

**Theorem B.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be any positive trace-preserving map. If $s_{m-1}>0$ put $b=s_m/s_{m-1}$ and $\delta(b)=\frac b2(\sqrt{b^2+8}-b-2)$. Then
$$w_1+\dots+w_{K-1}\ \ge\ -R_{K-1}(s)-(m-2)\,s_{m-1}^2\,\delta(b).$$
Here $0\le\delta(b)\le0.0934$ on $[0,1]$, and $\delta(0)=\delta(1)=0$. If $s_{m-1}=0$ the bound holds without the last term.

**Corollary C.** For m = 3 and every n, (P) holds for all k = 1, 2, 3 and every decomposable $\Phi$. For m = 3 and n = 2 it holds for every positive trace-preserving $\Phi$.

**Corollary D (states).** Let $\rho$ be a state on $C^m\otimes C^n$ and let $s_1^2\ge\dots\ge s_m^2$ be the eigenvalues of $\mathrm{Tr}_B\rho$. Then for k = 1, K-1, K with $k\le mn$ the k lowest eigenvalues of the partial transpose $\rho^\Gamma$ sum to at least $-R_k(s)$. For m = 3 these are all k. For m = 3, n = 2 the negativity (minus the sum of the negative eigenvalues of $\rho^\Gamma$) is at most $s_1(s_2+s_3)$.

What is *not* proved: (P) for $1<k<K-1$ when $m\ge4$ (also for decomposable maps), and (P) with the exact constant for k = K-1 and non-decomposable maps.

The cases k = 1 and k = K (Propositions 4 and 5) hold for all positive maps. They are included for completeness. Section 7 says where they come from. They are not claimed as the new part.

## 1. Notation

By the Schmidt decomposition and local unitaries we may take $\psi=\sum_is_ie_i\otimes e_i$. A unitary on the first factor does not change the eigenvalues of W, and a unitary on the second one is absorbed in $\Phi$, which stays positive, trace preserving and decomposable if it was. Put $C_{ij}=\Phi(E_{ij})\in M_n$ and $C=\sum_{ij}E_{ij}\otimes C_{ij}$. With $S=\mathrm{diag}(s_1,\dots,s_m)$,
$$W=(S\otimes1)\,C\,(S\otimes1),\qquad W_{ij}=s_is_jC_{ij}.$$

Positivity of $\Phi$ means that C is *block positive*: $\langle x\otimes y|C|x\otimes y\rangle\ge0$ for all x, y. (The value is $\langle y|\Phi(\bar x\bar x^*)|y\rangle$.) Equivalently, for every $y\in C^n$ the m x m matrix $C(y)=(\langle y|C_{ij}|y\rangle)_{ij}$ is positive semidefinite. Put $\tau=\mathrm{Tr}_BC=(\mathrm{Tr}\,C_{ij})_{ij}$. Trace preservation means $\tau=1$.

For $k\le mn$ and any real vector $s$ with nonnegative entries (normalised or not, ordered or not) let
$$F_k(s)=\max\{-\mathrm{Tr}\,PW:\ P\text{ an orthogonal projector of rank }k\}=-(w_1+\dots+w_k).$$
For such a P write $P=\sum E_{ij}\otimes P_{ij}$. Then $\mathrm{Tr}\,PW=\sum_{ij}s_is_j\mathrm{Tr}\,P_{ji}C_{ij}$. For $i\ne j$ put
$$x_{ij}=-2\,\mathrm{Re}\,\mathrm{Tr}\,P_{ji}C_{ij},\qquad M_{ii}=\mathrm{Tr}\,P_{ii}C_{ii}.$$
Then $x_{ij}=x_{ji}$ (because $C_{ji}=C_{ij}^*$ and $P_{ij}=P_{ji}^*$), $M_{ii}\ge0$, and
$$-\mathrm{Tr}\,PW=\sum_{i<j}s_is_jx_{ij}-\sum_is_i^2M_{ii}.\qquad(1)$$


=====

**Lemma 1 (block bound).** Let C be block positive. Then $\|C_{ij}\|_1\le\sqrt{\tau_{ii}\tau_{jj}}$. If $\tau_{ii}=\tau_{jj}=1$ and P is a projector, then $x_{ij}\le1$ for $i\ne j$.

*Proof.* There is a unitary U with $C_{ij}=U|C_{ij}|$ (polar deco
[... 11726 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:19:11

````
command:
cd /WORK/PC-7700002; cat > scratch/e1f.py <<'E'
# E1 certificate: phi=(sqrt(x) u, f), w. common row basis on rows 1,2, weights beta, gamma. cost=sum of row norms - (x+2)
import numpy as np,sys,time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); n=int(sys.argv[3])
o=lambda a:np.outer(a,a.conj())
nm=lambda M:np.linalg.eigvalsh(M)[-1]
def cost(q,Y,W,f):
    th,ph,b1,b2,g=q; V=np.array([[np.cos(th),np.sin(th)*np.exp(1j*ph)],[-np.sin(th)*np.exp(-1j*ph),np.cos(th)]]); y=V@Y; w=V@W; b1,b2,g=np.exp([b1,b2,g])
    return nm(b1/b2*o(y[1])+b1*o(f)+g*o(w[1]))+nm(b2/b1*o(y[0])+b2*o(f)+o(w[0])/g)+nm(o(y[0])/b1+o(y[1])/b2)
def best(Y,W,f,x,N=6):
    r=9
    for i in range(N):
        s=minimize(cost,np.concatenate([rng.uniform(-1.6,1.6,1),rng.uniform(-3,3,1),rng.normal(size=3)]),args=(Y,W,f),method='Nelder-Mead',options=dict(maxiter=500,xatol=1e-4,fatol=1e-7)); r=min(r,s.fun-x-2)
        if r<-1e-3: break
    return r
def make(z):
    u=z[:2*n]+1j*z[2*n:4*n]; w=z[4*n:6*n]+1j*z[6*n:8*n]; f=z[8*n:9*n]+1j*z[9*n:10*n]; x=np.exp(z[-1]); u=u/np.linalg.norm(u); w=w-u*(u.conj()@w); w/=np.linalg.norm(w); f/=np.linalg.norm(f)
    return np.sqrt(x)*u.reshape(2,n),w.reshape(2,n),f,x
t0=time.time(); v=[]; Z=[]
while time.time()-t0<T0*.5:
    z=rng.normal(size=10*n+1)*np.exp(rng.normal(size=10*n+1)); z[-1]=rng.normal(); r=best(*make(z)); v.append(r); Z.append(z)
v=np.array(v); i=v.argmax(); z=Z[i]; c=v[i]; print('n',n,'random',len(v),'max %.4f bad %d'%(c,(v>1e-5).sum()),flush=True); st=.3
while time.time()-t0<T0:
    y=z+st*rng.normal(size=z.size)*(rng.random(z.size)<.3); r=best(*make(y),12)
    if r>c: z,c=y,r
    else: st=max(.02,st*.97)
Y,W,f,x=make(z); print('n',n,'adversarial max %.4f x %.3f'%(c,x),'sv u',np.round(np.linalg.svd(Y)[1]/x**.5,3),'sv w',np.round(np.linalg.svd(W)[1],3),'|Yf|',np.round(np.linalg.norm([email redacted]())/x**.5,3),'|Wf|',np.round(np.linalg.norm([email redacted]()),3),flush=True)
E
export OMP_NUM_THREADS=1
for a in "1 55 2" "2 55 3" "3 55 4" "4 55 3"; do timeout 100 python3 -I scratch/e1f.py $a & done; wait 2>/dev/null; date -u

description:
Test a simple frame certificate for the reduced inequality

timeout:
110000
````

### TOOL RESULT  2026-12-24T06:20:07

````
n 3 random 505 max 3.1112 bad 60
n 4 random 520 max 1.3896 bad 57
n 2 random 473 max 1.9668 bad 74
n 3 random 486 max 2.6610 bad 66
n 2 adversarial max 3.0958 x 9.657 sv u [0.818 0.575] sv w [0.988 0.157] |Yf| 0.648 |Wf| 0.918
n 3 adversarial max 6.9150 x 44.422 sv u [0.773 0.635] sv w [0.941 0.339] |Yf| 0.626 |Wf| 0.431
n 4 adversarial max 9.0000 x 72.792 sv u [0.782 0.624] sv w [0.891 0.453] |Yf| 0.65 |Wf| 0.441
n 3 adversarial max 5.3586 x 23.970 sv u [0.784 0.621] sv w [0.88  0.474] |Yf| 0.627 |Wf| 0.654
Thu Dec 24 06:20:06 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:21:47

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:25 true. e1f.py: common-frame certificate for (E1) FAILS (large weight x, u nearly max. entangled). (E1) unproved.
- PROVED (Prop F): (E1) => F_2(1,1,b)<=1+b. v_l=x_l+y_l (diagonalise V_b*V_b), nu_l=-C[u_l], kappa_l=1-nu_{l'}>=nu_l, |j_l|^2<=(1-nu_l)(1+min(T_l,kappa_l)). z_l=(nu_l+kappa_l)/2, z_1+z_2=1. If z in [0,1]: mu_l=(1-b)z_l+b. Condition (mu-nu)(mu+b^2 kappa)>=b^2(1-nu)(1+kappa), 0<=mu<=1. If z_1<0: mu=(b,1).
- Lemma 8 proof (contraction, two-level): -<v|W|v><=(1-b)nu^+ + b. j^2<=(1-nu)(1-t) or (1+nu)(1+t), t=-<r|C|r>. Cases: nu>=0: t>=-nu gives (1-b)(nu+bt)>=0, t<-nu monotone. nu<0: (1-b)(bt-nu) or -(1+b)(bt+nu).
- Fill-up: tau'=Tr_B C'<=1, add C''_ij=b_j b_i*, Gram=1-tau', on B+C^m.
E
cat > scratch/e1w.py <<'E'
import sys,time; av=sys.argv; import numpy as np
src=open('/WORK/PC-7700002/scratch/uq.py').read().split("def iso")[0]; exec(src)
from scipy.optimize import minimize
# violation of E1: min over unit phi=(p,f) scaled and w perp u of x M[u]+2 sqrt x Re<u|X|f>+1+M[w] ; minimise over p in C^{2n}, f unit, w perp p
t0=time.time(); worst=9; N=0; cnt=0
while time.time()-t0<T0:
    C,n=draw(); q=2*n; M=C[:q,:q]+np.eye(q); 
    V=None
    # rotate rows: random unitary on A
    Q=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]; G=np.kron(Q,np.eye(n)); C=G@[email redacted]().T
    def f(z):
        A=np.linalg.svd((z[:6]+1j*z[6:12]).reshape(3,2),full_matrices=True)[0]; G=np.kron(A.conj().T,np.eye(n)); D=G@[email redacted]().T; M=D[:q,:q]+np.eye(q); X=D[:q,q:]
        w=z[12:12+q]+1j*z[12+q:12+2*q]; w=w/np.linalg.norm(w); P=np.eye(q)-np.outer(w,w.conj())
        c=1+(w.conj()@M@w).real
        # min over u perp w, f: c*M - X X^* restricted to w^perp must be >=0
        B=np.linalg.svd(P)[0][:,:q-1]; return np.linalg.eigvalsh(B.conj().T@(c*[email redacted]().T)@B)[0]
    z=rng.normal(size=12+2*q); r=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=80)); N+=1; worst=min(worst,r.fun); cnt+=r.fun<-1e-6
print(kind,'C:',N,'min eig of (1+M[w])M-XX* on w^perp: %.6f'%worst,'violations',cnt)
E
export OMP_NUM_THREADS=1
for k in W3 W4 choi dec; do timeout 100 python3 -I scratch/e1w.py 1 50 $k & done; wait 2>/dev/null

description:
Test the reduced inequality on extremal witnesses

timeout:
110000
````

### TOOL RESULT  2026-12-24T06:22:37

````
W3 C: 391 min eig of (1+M[w])M-XX* on w^perp: 0.103646 violations 0
dec C: 379 min eig of (1+M[w])M-XX* on w^perp: 0.010214 violations 0
W4 C: 226 min eig of (1+M[w])M-XX* on w^perp: 0.306073 violations 0
choi C: 358 min eig of (1+M[w])M-XX* on w^perp: 0.062052 violations 0
````

### TOOL CALL Bash  2026-12-24T06:24:04

````
command:
cd /WORK/PC-7700002; echo "- e1w.py: (E1) holds on W3,W4,choi,dec with random+optimised rows/w: 0 violations of 1,354 (margins .10,.31,.06,.01). Unproved. Now writing out/ (backup in scratch/out_backup)." >> notes.md
cp -r out scratch/out_backup
cat > scratch/edit.py <<'E'
p='out/proof.md'; t=open(p).read()
def rep(a,b,c=1):
    global t
    assert t.count(a)>=1,a[:60]; t=t.replace(a,b)
rep("""**Theorem A.** Let $m\\ge3$""","""**Definition (contractive type).** Let $C_{ij}=\\Phi(E_{ij})$ and $C=\\sum E_{ij}\\otimes C_{ij}$ be the Choi matrix of $\\Phi$ (Section 1). We say that $\\Phi$ is *of contractive type* if $C=C'+Q$ with $Q\\ge0$, C' block positive and $C'\\le(\\mathrm{Tr}_BC')\\otimes1$.

**Theorem E.** Let $m\\ge3$ and let $\\Phi$ be positive, trace preserving and of contractive type. Then $w_1+\\dots+w_k\\ge-R_k(s)$ for every $k\\in\\{1,2,K-1,K\\}$ with $k\\le mn$. The transposition gives equality for every s. The following maps are of contractive type:

1. every decomposable map,
2. every trace-preserving map $X\\mapsto\\Phi_0(AXA^*)$ (A any matrix of fitting size), where $\\Phi_0:M_3\\to M_3$ is a positive generalized Choi map $\\Phi_0(X)_{ii}=\\frac12(aX_{ii}+bX_{i+1,i+1}+cX_{i+2,i+2})$, $\\Phi_0(X)_{ij}=-\\frac12X_{ij}$ for $i\\ne j$, with $a+b+c=2$, $0\\le a\\le1$, $b,c\\ge0$ (indices mod 3),
3. every trace-preserving map $X\\mapsto\\Phi_0(AXA^*)$, where $\\Phi_0(X)=\\frac1{q-2}(\\mathrm{Tr}X\\,1-X-UX^TU^*)$ is a Breuer-Hall map on $M_q$, q even, $q\\ge4$, U unitary with $U^T=-U$.

The class contains maps that are not decomposable, for example the Choi map (a,b,c) = (1,1,0) (Section 7).

**Theorem A.** Let $m\\ge3$""")
rep("""Equality holds for the transposition, for every s.

**Theorem B.**""","""Equality holds for the transposition, for every s.

(Theorem A is a special case of Theorem E. We keep it because its proof in Sections 4 and 5 is different and gives one operator inequality for all projectors at once.)

**Theorem B.**""")
a=t.index("**Corollary C.** For m = 3"); b=t.index("The cases k = 1 and k = K (Propositions 4 and 5)")
t=t[:a]+"""**Corollary C.** For m = 3 and every n, (P) holds for all k = 1, 2, 3 and every $\\Phi$ of contractive type, in particular for every decomposable $\\Phi$. For m = 3 and n = 2 it holds for every positive trace-preserving $\\Phi$.

**Corollary D (states).** Let $\\rho$ be a state on $C^m\\otimes C^n$ and let $s_1^2\\ge\\dots\\ge s_m^2$ be the eigenvalues of $\\mathrm{Tr}_B\\rho$. Then for k = 1, 2, K-1, K with $k\\le mn$ the k lowest eigenvalues of the partial transpose $\\rho^\\Gamma$ sum to at least $-R_k(s)$. In particular the two lowest eigenvalues sum to at least $-s_1(s_2+s_3)$ for all $m\\ge3$ and n. For m = 3 the four values are all k. For m = 3, n = 2 the negativity (minus the sum of the negative eigenvalues of $\\rho^\\Gamma$) is at most $s_1(s_2+s_3)$.

**Proposition F (reduction for m = 3 and all positive maps).** Let $m=3$, let C be block positive on $C^3\\otimes C^n$ with $\\mathrm{Tr}_BC=1$, and suppose that in the eigenbasis $e_1,e_2,e_3$ of S
$$|\\langle u|C|e_3\\otimes f\\rangle|^2\\le\\big(1+\\langle u|C|u\\rangle\\big)\\big(2+\\langle w|C|w\\rangle\\big)\\qquad(E1)$$
for all orthonormal u, w in $\\mathrm{span}(e_1,e_2)\\otimes C^n$ and all unit vectors f in $C^n$. Then $w_1+w_2\\ge-s_1(s_2+s_3)$. So (P) for m = 3 and all positive maps follows if (E1) holds for all block-positive C. We do not prove (E1) in general.

What is *not* proved: (P) for $2<k<K-1$ when $m\\ge4$ (also for decomposable maps), and (P) with the exact constant for $1<k<K$ and positive maps that are not of contractive type.

"""+t[b:]
rep("Section 7 says where they come from","Section 9 says where they come from")
rep("## 7. Relation to earlier work","@@NEW@@\n## 9. Relation to earlier work"); rep("## 8. What stays open","## 10. What stays open")
new=r'''## 7. Proof of Theorem E

All block-positive operators here satisfy $\mathrm{Tr}_BC=1$ unless we say otherwise. For $1\le p\le m$ put $K_p=p(p-1)/2$.

**Lemma 8 (two levels).** Let C be block positive on $C^m\otimes C^n$ with $\tau=1$ and $C\le1$. Let $1\le p<m$, $0\le b\le1$ and $s=(1,\dots,1,b,\dots,b)$ with p entries equal to 1. Then for every $k\le mn$
$$F_k(s)\le(1-b)K_p+bk .$$

*Proof.* By Lemma 3, $-1\le C\le1$. Let $\alpha$ be the span of $e_1,\dots,e_p$ and $\beta$ the span of $e_{p+1},\dots,e_m$. Let P be a projector of rank k. The quadratic form $v\mapsto\|(\text{part of }v\text{ in }\beta\otimes C^n)\|^2$ on the range of P can be diagonalised. So the range has an orthonormal basis $v_l=x_l+y_l$, $x_l\in\alpha\otimes C^n$, $y_l\in\beta\otimes C^n$, such that the $y_l$ are mutually orthogonal. Then the $x_l$ are mutually orthogonal too, because the $v_l$ are. If $x_l\ne0$ put $u_l=x_l/\|x_l\|$ and $\nu_l=-\langle u_l|C|u_l\rangle\in[-1,1]$. If $x_l=0$ put $\nu_l=0$. Write $\nu^+=\max(\nu,0)$.

*Claim:* $-\langle v_l|W|v_l\rangle\le(1-b)\nu_l^++b$. We drop the index l. If x = 0, the left side is $-b^2\langle y|C|y\rangle\le b^2\le b$. If y = 0, it is $\nu\le(1-b)\nu^++b$, because $\nu\le1$. Let $x,y\ne0$, $r=y/\|y\|$, $t=-\langle r|C|r\rangle$, $j=-\langle u|C|r\rangle$. The compression of -C to span(u, r) is $H=\begin{pmatrix}\nu&j\\ \bar j&t\end{pmatrix}$ and $-1\le H\le1$. So
$$|j|^2\le(1-\nu)(1-t),\qquad|j|^2\le(1+\nu)(1+t).$$
With D = diag(1,b) the left side of the claim is the quadratic form of DHD at the unit vector $(\|x\|,\|y\|)$. So it is enough to show $\mu1-DHD\ge0$ with $\mu=(1-b)\nu^++b$. Its diagonal entries are $\mu-\nu\ge0$ and $\mu-b^2t\ge b-b^2\ge0$. It remains to show $\Delta:=(\mu-\nu)(\mu-b^2t)-b^2|j|^2\ge0$.

Case $\nu\ge0$. Then $\mu-\nu=b(1-\nu)$ and $\mu-b^2t=(1-b)\nu+b-b^2t$. If $t\ge-\nu$ use the first bound for $|j|^2$:
$$\Delta\ge b(1-\nu)\big[(1-b)\nu+b-b^2t-b(1-t)\big]=b(1-\nu)(1-b)(\nu+bt)\ge0,$$
because $\nu+bt\ge\nu(1-b)\geq 0$. If $t<-\nu$ use the second bound: $\Delta\ge b\,g(t)$ with $g(t)=(1-\nu)\big[(1-b)\nu+b-b^2t\big]-b(1+\nu)(1+t)$. The function g is affine in t with slope $-b^2(1-\nu)-b(1+\nu)\le0$. So $g(t)\ge g(-\nu)$. At $t=-\nu$ the two bounds for $|j|^2$ coincide, so $g(-\nu)=(1-\nu)(1-b)(\nu-b\nu)\ge0$.

Case $\nu<0$. Then $\mu=b$ and $\Delta\ge b\big[(b-\nu)(1-bt)-b\,|j|^2_{\max}\big]$. If $bt\ge\nu$ the first bound gives
$$(b-\nu)(1-bt)-b(1-\nu)(1-t)=(1-b)(bt-\nu)\ge0.$$
If $bt<\nu$ the second bound gives $(b-\nu)(1-bt)-b(1+\nu)(1+t)=-(1+b)(bt+\nu)\ge0$, because $bt<\nu<0$. This proves the claim.

*Sum.* Let $\Pi$ be the projector on the span of the $u_l$ with $\nu_l>0$. It acts on $\alpha\otimes C^n$. Proposition 4 with $s=(1,\dots,1,0,\dots,0)$ (p ones) holds for projectors of any rank and gives $\sum_l\nu_l^+=-\mathrm{Tr}\,\Pi C\le K_p$. For p = 1 the sum is 0, which agrees with $C_{11}\ge0$. Summing the claim over $l=1,\dots,k$ gives $-\mathrm{Tr}\,PW\le(1-b)K_p+bk$. QED

**Lemma 9 (star bound).** Let C be Hermitian with $-1\le C\le1$ and let P be a projector of rank k. Then $\sum_{j\ge2}x_{1j}\le k$.

*Proof.* Let L be the operator with the blocks $L_{1j}=C_{1j}$, $L_{j1}=C_{j1}$ for $j\ge2$ and all other blocks 0. Its norm is the norm of the row $(C_{12},\dots,C_{1m})$, which is a corner of C, so $\|L\|\le1$. By definition $\sum_{j\ge2}x_{1j}=-\mathrm{Tr}\,PL\le k$. QED

**Lemma 10 (reduction to $C\le1$).** Let $\Phi$ be trace preserving and of contractive type. Then there is a block-positive $\hat C$ on $C^m\otimes C^{n+m}$ with $\mathrm{Tr}_B\hat C=1$ and $\hat C\le1$, such that for every $s\ge0$ and $k\le mn$ the operator $\hat W=(S\otimes1)\hat C(S\otimes1)$ satisfies $F_k(W)\le F_k(\hat W)$.

*Proof.* Let $C=C'+Q$ as in the definition and $\tau'=\mathrm{Tr}_BC'$. Since $\mathrm{Tr}_BQ\ge0$ and $\mathrm{Tr}_BC=1$, we have $\tau'\le1$. Also $\tau'\ge0$, because C' is block positive. Let $T=1-\tau'$, so $0\le T\le1$, and $b_i=T^{1/2}e_i\in C^m$, so $\langle b_i|b_j\rangle=T_{ij}$. Put $C''_{ij}=b_jb_i^*$. Then $\mathrm{Tr}\,C''_{ij}=T_{ij}$, and C'' is block positive: $\langle x\otimes y|C''|x\otimes y\rangle=|\sum_ix_i\langle b_i|y\rangle|^2$. By part 1 of Lemma 11 below, $C''\le T\otimes1$. Let $\hat C=C'\oplus C''$ on $C^m\otimes(C^n\oplus C^m)$. For $y=(y',y'')$ the matrix $\hat C(y)=C'(y')+C''(y'')$ is positive semidefinite, so $\hat C$ is block positive. Its partial trace is $\tau'+T=1$, and $\hat C\le(\tau'\otimes1)\oplus(T\otimes1)\le1$. Finally let P be a projector of rank k with $F_k(W)=-\mathrm{Tr}\,PW$. Since $Q\ge0$, $-\mathrm{Tr}\,PW\le-\mathrm{Tr}\,P(S\otimes1)C'(S\otimes1)=-\mathrm{Tr}\,(P\oplus0)\hat W\le F_k(\hat W)$. QED

**Lemma 11 (examples).** The maps in parts 1, 2, 3 of Theorem E are of contractive type.

*Proof.* *Part 1.* The Choi matrix of a decomposable map is $Q+\sum_eC^{(e)}$ with $Q\ge0$ and $C^{(e)}_{ij}=b^e_j(b^e_i)^*$ (Section 5). For one such piece and $\varphi=\sum_ie_i\otimes y_i$ put $\zeta=\sum_iy_i\otimes b^e_i$. As in Lemma 7, $\langle\varphi|C^{(e)}|\varphi\rangle=\langle\zeta|F|\zeta\rangle$ with the swap F, and $\langle\varphi|\tau^{(e)}\otimes1|\varphi\rangle=\|\zeta\|^2$. Since $\|F\|=1$, $C^{(e)}\le\tau^{(e)}\otimes1$. Sum over e. The sum C' of the pieces is block positive.

*Parts 2 and 3.* Let $C_0$ be the Choi matrix of $\Phi_0$ and A a matrix with entries $A_{ki}$. The Choi matrix of $X\mapsto\Phi_0(AXA^*)$ has the blocks $\sum_{kl}A_{ki}\bar A_{lj}(C_0)_{kl}$, so it is $(A^T\otimes1)C_0(A^T\otimes1)^*$. Its partial trace is $A^T\tau_0(A^T)^*$. So the inequality $C_0\le\tau_0\otimes1$ is inherited, and the composed map is positive. It remains to check $C_0\le\tau_0\otimes1$, and here $\tau_0=1$.

For the generalized Choi map, $\mathrm{Tr}(C_0)_{ii}=(a+b+c)/2=1$ and $\mathrm{Tr}(C_0)_{ij}=0$ for $i\ne j$. On the span of $e_i\otimes e_i$ the matrix is $\frac12((a+1)1-J)$ with the all-ones matrix J, with the eigenvalues $\frac{a+1}2,\frac{a+1}2,\frac{a-2}2$. On the other basis vectors it is diagonal with the entries b/2 and c/2. Since $a\le1$ and $b,c\le2$, all eigenvalues are at most 1.

For the Breuer-Hall map let $\omega=\sum_ie_i\otimes e_i$. The Choi matrix of $X\mapsto UX^TU^*$ is $G=(1\otimes U)F(1\otimes U^*)$, with $G=G^*$, $G^2=1$. Its trace blocks are $\mathrm{Tr}\,UE_{ji}U^*=\delta_{ij}$. So $C_0=\frac1{q-2}(1-\omega\omega^*-G)$ and $\tau_0=\frac{q-1-1}{q-2}1=1$. From $\omega\omega^*\ge0$ and $G\ge-1$ we get $C_0\le\frac2{q-2}\le1$ for $q\ge4$. QED

(The positivity of $\Phi_0$ in parts 2 and 3 is a hypothesis in part 2, and in part 3 it holds because for a unit vector x the vector $U\bar x$ is a unit vector orthogonal to x, so $\Phi_0(xx^*)=\frac1{q-2}(1-xx^*-U\bar x(U\bar x)^*)\ge0$. For the Choi map (1,1,0) positivity is Choi's classical theorem. It is not decomposable: the matrix $\varrho=\sum_{ij}E_{ij}\otimes E_{ij}+\mu\sum_iE_{ii}\otimes E_{i+1,i+1}+\mu^{-1}\sum_iE_{ii}\otimes E_{i+2,i+2}$ is positive semidefinite and has a positive semidefinite partial transpose for every $\mu>0$, and $\mathrm{Tr}\,C_0\varrho=\frac12(3a-6+3b\mu+3c/\mu)=\frac32(\mu-1)<0$ for $\mu<1$ and (a,b,c) = (1,1,0).)

**Proof of Theorem E.** By Lemma 10 we may replace C by $\hat C$ (and n by n+m, which only relaxes $k\le mn$). So let C be block positive with $\tau=1$ and $-1\le C\le1$. The cases k = K and k = 1 are Propositions 4 and 5.

*k = K-1.* Section 3 holds for every block-positive C with $\tau=1$. It reduces the claim to $F_{K-1}(1,\dots,1,b)\le N_0+(m-2)b$ with $N_0=K_{m-1}$. Lemma 8 with p = m-1 and k = K-1 = $N_0+m-2$ gives exactly this.

*k = 2.* For m = 3 this is the case K-1. Let $m\ge4$. Then $R_2(s)=s_1s_2+s_1s_3$, since $s_1s_3$ is at least every remaining product.

Step 1: raise $s_4,\dots,s_m$ to $s_3$. Let $s'=(s_1,s_2,s_3,s_3,\dots,s_3)$, W' the operator for s', and let P be a projector of rank 2 with $F_2(s)=-\mathrm{Tr}\,PW$. There is a diagonal D with $0\le D\le1$ and $S=DS'$ (put $D_{jj}=0$ if $s'_j=0$). So $F_2(s)=-\mathrm{Tr}\,P'W'$ with $P'=(D\otimes1)P(D\otimes1)$, $0\le P'\le1$, $\mathrm{Tr}\,P'\le2$. Hence $F_2(s)$ is at most the sum of the two largest numbers among $\max(-w'_i,0)$, that is $\max(0,F_1(s'),F_2(s'))$. By Proposition 5, $F_1(s')\le s_1s_2\le R_2(s)$. So it is enough to show $F_2(s')\le s_1(s_2+s_3)$.

Step 2: lower $s_1$ to $s_2$. Let $s''=(s_2,s_2,s_3,\dots,s_3)$ and let P be a projector of rank 2 with $F_2(s')=-\mathrm{Tr}\,PW'$. By (1) for the same P and $M_{11}\ge0$,
$$F_2(s')-F_2(s'')\le(s_1-s_2)\Big[s_2x_{12}+s_3\sum_{j\ge3}x_{1j}\Big]=(s_1-s_2)\Big[(s_2-s_3)x_{12}+s_3\sum_{j\ge2}x_{1j}\Big].$$
By Lemma 1, $x_{12}\le1$, and by Lemma 9 the last sum is at most 2. So the bracket is at most $s_2+s_3$, and $F_2(s')\le F_2(s'')+(s_1-s_2)(s_2+s_3)$.

Step 3. It remains to show $F_2(s'')\le s_2(s_2+s_3)$. If $s_2=0$ then $W''=0$. Otherwise $s''=s_2(1,1,b,\dots,b)$ with $b=s_3/s_2\in[0,1]$, and Lemma 8 with p = 2, k = 2, $K_2=1$ gives $F_2(s'')\le s_2^2(1-b+2b)=s_2(s_2+s_3)$. QED

*Remark (why k = 2 and K-1).* Lemma 8 gives the exact value of $\max F_k$ for all two-level vectors $(1^p,b^{m-p})$ and all $K_p\le k\le K_p+p(m-p)$, because then $R_k=K_p+(k-K_p)b$. For k = 2 and k = K-1 every s can be moved to such a vector. For $2<k<K-1$ we do not know a reduction of this kind.

*Remark (Corollary D for k = 2).* The operator $\rho^\Gamma$ in the proof of Corollary D belongs to a decomposable map, so Theorem E applies.

## 8. Proof of Proposition F

By Section 3 we may take $s=(1,1,b)$, $0\le b\le1$, and we have to show $-\mathrm{Tr}\,PW\le1+b$ for every projector P of rank 2. (Section 3 lowers $s_1$ to $s_2$ in the basis $e_1,e_2,e_3$ and does not change C, so (E1) is still available. If $s_2=0$ there is nothing to do.) For b = 0 this is Proposition 4 with s = (1,1,0). Let $b>0$. Take the basis $v_l=x_l+y_l$, l = 1, 2, of the range of P as in Lemma 8 with p = 2.

If one $x_l$ vanishes, say $x_1=0$, then $-\langle v_1|W|v_1\rangle=-b^2\langle y_1|C|y_1\rangle\le0$ because $C_{33}\ge0$, and $-\langle v_2|W|v_2\rangle\le1$ by Proposition 5. The sum is at most 1. So let $x_1,x_2\ne0$ and define $u_l,\nu_l$ as before. The vectors $u_1,u_2$ are orthonormal. Let $e_3\otimes f_l=y_l/\|y_l\|$ (any unit vector $f_l$ if $y_l=0$), $T_l=\langle e_3\otimes f_l|C|e_3\otimes f_l\rangle\ge0$ and $j_l=-\langle u_l|C|e_3\otimes f_l\rangle$. Put $\kappa_1=1-\nu_2$ and $\kappa_2=1-\nu_1$. We use:

- $\nu_l\le1$ and $|j_l|^2\le(1-\nu_l)(1+T_l)$ (Lemma 3),
- $\nu_1+\nu_2\le1$ (Proposition 4 with s = (1,1,0)), so $\nu_l\le\kappa_l$, and $\kappa_l\ge0$,
- $|j_l|^2\le(1-\nu_l)(1+\kappa_l)$, which is (E1) for $u=u_l$ and w the other vector.

*Step 1.* Let $\max(\nu_l,0)\le\mu\le1$ and
$$(\mu-\nu_l)(\mu+b^2\kappa_l)\ge b^2(1-\nu_l)(1+\kappa_l).\qquad(4)$$
Then $-\langle v_l|W|v_l\rangle\le\mu$. Proof, without the index l: the left side is the value of the form of $\begin{pmatrix}\nu&bj\\b\bar j&-b^2T\end{pmatrix}$ at the unit vector $(\|x\|,\|y\|)$. The matrix $\mu1$ minus this one has the diagonal entries $\mu-\nu\ge0$, $\mu+b^2T\ge0$ and the determinant $(\mu-\nu)(\mu+b^2T)-b^2|j|^2$. If $T\ge\kappa$, then by the third bound and (4) it is at least $(\mu-\nu)(\mu+b^2\kappa)-b^2(1-\nu)(1+\kappa)\ge0$. If $T<\kappa$, then by the first bound it is at least
$$(\mu-\nu)(\mu+b^2T)-b^2(1-\nu)(1+T)=\big[(\mu-\nu)(\mu+b^2\kappa)-b^2(1-\nu)(1+\kappa)\big]+b^2(\kappa-T)(1-\mu)\ge0.$$

*Step 2.* Put $z_l=(\nu_l+\kappa_l)/2$. Then $z_1+z_2=1$. Suppose first $0\le z_1,z_2\le1$ and take $\mu_l=(1-b)z_l+b$. With $e=(\kappa_l-\nu_l)/2\ge0$ and $z=z_l$ we have $\nu_l=z-e$, $\kappa_l=z+e$, $\mu_l-\nu_l=b(1-z)+e\ge0$ and $0\le\mu_l\le1$. The difference of the two sides of (4) divided by $b^2$ is
$$\big(b(1-z)+e\big)\Big(\tfrac{(1-b)z}{b^2}+\tfrac1b+z+e\Big)-(1-z+e)(1+z+e)=\tfrac{(1-b)^2}bz(1-z)+e\Big[\tfrac{(1-b)^2}b+\tfrac{(1-b)(1+b^2)}{b^2}z\Big]\ge0 .$$
So $-\mathrm{Tr}\,PW\le\mu_1+\mu_2=(1-b)+2b=1+b$.

*Step 3.* Otherwise one of the two numbers is negative, say $z_1<0$. Then $\nu_1<-\kappa_1\le0$. Take $\mu_1=b$ and $\mu_2=1$. For l = 1 the difference in (4), divided by b, is $(b-\nu_1)(1+b\kappa_1)-b(1-\nu_1)(1+\kappa_1)=(1-b)(-\nu_1-b\kappa_1)\ge0$. For l = 2 we have $\nu_2\le1=\mu_2$ and $(1-\nu_2)(1+b^2\kappa_2)\ge b^2(1-\nu_2)(1+\kappa_2)$ because $b\le1$. So again $-\mathrm{Tr}\,PW\le1+b$. QED

*Remarks.* (a) If $-1\le C\le1$, then (E1) holds: $|\langle u|C|e_3\otimes f\rangle|^2\le1-\nu^2=(1-\nu)(1+\nu)$ with $\nu=-\langle u|C|u\rangle$, and $\nu\le1+\langle w|C|w\rangle$ by Proposition 4. (b) For fixed u, w, f, (E1) says that a Hermitian 2 x 2 matrix that depends linearly on C is positive semidefinite. So for each u, w, f it is a statement about the separability of explicit operators of the form $\phi\phi^*+ww^*+N\otimes1$. (c) In a numerical search over filtered generalized Choi maps, random decomposable maps and 24 extremal block-positive matrices found earlier by a search, with 1,354 minimisations over rows and w, no violation of (E1) was found. This is an observation, not a proof.
'''
t=t.replace("@@NEW@@\n",new+"\n")
rep("New here: Theorem A, Theorem B, Lemma 7, and the corollaries for k = K-1.","New here: Theorem E (k = 2 and k = K-1, for a class that contains all decomposable maps, the generalized Choi maps and the Breuer-Hall maps), Lemma 8, Proposition F, Theorem A, Theorem B, Lemma 7, and the corollaries for k = 2 and k = K-1.")
rep("for k = 1, K-1, K, a local channel","for k = 1, 2, K-1, K, a local channel")
rep("1. $1<k<K-1$ for $m\\ge4$, also for decomposable maps. The argument of Section 5","1. $2<k<K-1$ for $m\\ge4$, also for decomposable maps. The first open cases are m = 4, k = 3 and k = 4. The argument of Section 5")
rep("This is an observation, not a proof.\n2. Whether the term with $\\delta$ in Theorem B can be removed for non-decomposable maps.","This is an observation, not a proof. (The proof of Theorem E is not additive in this sense.) Numerically (P) seems to hold here too: about 100,000 local searches over decomposable maps with m = 4, 5 and k = 2, 3, 4 all ended at the value $-R_k(s)$ up to rounding.\n2. Whether the term with $\\delta$ in Theorem B can be removed for positive maps that are not of contractive type. For m = 3 Proposition F reduces this to (E1).")
open(p,'w').write(t)
E
python3 scratch/edit.py && grep -n "^## " out/proof.md; ls out/src out/runs | head -40; grep -c ";" out/proof.md

description:
Back up deliverables and add the new theorem sections to the proof
````

### TOOL RESULT  2026-12-24T06:24:04

````
Exit code 1
3:## 0. Setting and results
41:## 1. Notation
55:## 2. Four lemmas on block-positive operators
86:## 3. Reduction to s = (1,...,1,b)
102:## 4. The operator inequality for one completely co-positive piece
132:## 5. Proof of Theorem A and of the corollaries
146:## 6. Proof of Theorem B
168:## 7. Proof of Theorem E
229:## 8. Proof of Proposition F
252:## 9. Relation to earlier work
264:## 10. What stays open
out/runs:
additive_lp_a.log
additive_lp_b.log
frame_1.log
frame_2.log
frame_3.log
frame_4.log
frame_5.log
frame_6.log
frame_7.log
frame_8.log
independent_1.log
independent_2.log
search_dec_1_3_3_20.log
search_dec_1_4_3_20.log
search_dec_1_4_4_20.log
search_dec_1_5_3_20.log
search_nondec_1_3.log
search_nondec_1_4.log
search_nondec_1_5.log
search_nondec_2_4.log

out/src:
additive_lp.py
frame_certificates.py
independent_test.py
search_decomposable.py
search_nondecomposable.py
0
````

### TOOL CALL Bash  2026-12-24T06:24:28

````
command:
cd /WORK/PC-7700002; date -u; sed -n 1,75p out/verify.py; sed -n 144,210p out/verify.py; ls -la /WORK/PC-11171/out/runs/extremal_witnesses.npz; sed -n 132,145p out/proof.md | cut -c1-500

description:
Read the checker code to extend
````

### TOOL RESULT  2026-12-24T06:24:28

````
Thu Dec 24 06:24:28 UTC 2026
#!/usr/bin/env python3
"""Checks for: sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving Phi.
Run: python3 -I verify.py   (numpy and sympy, one core). Exit code 0 only if every claim passes.
Convention: C[i,p,j,q] = <p|Phi(E_ij)|q>, tau_ij = Tr Phi(E_ij), W = (S x 1) C (S x 1), S = diag(s)."""
import sys, itertools, time
from fractions import Fraction as Fr
import numpy as np, sympy as sp
T0 = time.time(); TOL = 1e-8; ok_all = True
rng = np.random.default_rng(20261224)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)

def report(n, ok, text):
    global ok_all; ok_all &= bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} {text}", flush=True)

# ---------- maps ----------
def from_vectors(d, e):
    """co-CP pieces d[a,i,:] (C_ij = d_j d_i*) and CP pieces e[a,i,:] (C_ij = e_i e_j*)."""
    return np.einsum('ajp,aiq->ipjq', d, d.conj()) + np.einsum('aip,ajq->ipjq', e, e.conj())
def tau_of(C): return np.einsum('ipjp->ij', C)
def isqrt(t):
    l, U = np.linalg.eigh(t); return U @ np.diag(l ** -.5) @ U.conj().T
def normalise(C):
    R = isqrt(tau_of(C)); return np.einsum('ab,bpcq,cd->apdq', R, C, R)
def rand_decomposable(m, n):
    na, nb = rng.integers(1, m + 1), rng.integers(0, 3)
    d, e = cg(na, m, n), cg(nb, m, n) * rng.choice([1e-2, .3, 1.])
    if rng.random() < .3: d = d * (rng.random((na, m, 1)) < .7)
    C = from_vectors(d, e) + 1e-6 * np.einsum('ij,pq->ipjq', np.eye(m), np.eye(n))
    return normalise(C)
def choi_type(m, q):
    """tau_{m,q}(X) = (m-q) eps(X) + sum_{p=1..q} eps(S^p X S^p*) - X, positive for 1<=q<=m-2 (q=1, m=3: Choi)."""
    C = np.zeros((m,) * 4, complex)
    for i in range(m):
        for j in range(m):
            C[i, i, j, j] -= 1
        C[i, i, i, i] += m - q
        for p in range(1, q + 1): C[i, (i + p) % m, i, (i + p) % m] += 1
    return C
def breuer_hall(m):
    U = np.zeros((m, m))
    for i in range(0, m, 2): U[i, i + 1], U[i + 1, i] = 1, -1
    C = np.zeros((m,) * 4, complex)
    for i in range(m):
        for j in range(m):
            E = np.zeros((m, m)); E[i, j] = 1
            C[i, :, j, :] = (i == j) * np.eye(m) - E - U @ E.T @ U.T
    return C
def rand_nondec(m):
    """filtered Choi-type or Breuer-Hall map, sometimes mixed with a decomposable one. Positive by construction."""
    B = breuer_hall(m) if (m % 2 == 0 and rng.random() < .4) else choi_type(m, rng.integers(1, m - 1))
    z = rng.choice([.05, .3, 1.]); X, Y = np.eye(m) + z * cg(m, m), np.eye(m) + z * cg(m, m)
    C = np.einsum('ab,pq,bqcr,dc,er->apde', X, Y, B, X.conj(), Y.conj(), optimize=True)
    if rng.random() < .3: C = C + rng.choice([.05, .5]) * from_vectors(cg(1, m, m), cg(1, m, m))
    elif rng.random() < .6: C = C + rng.choice([5., 50., 500.]) * from_vectors((np.eye(m) + .2 * cg(m, m))[None], np.zeros((0, m, m)))   # near the transposition
    return normalise(C)
def block_positive_sample(C, N=3000):
    m, n = C.shape[:2]; x, y = cg(N, m), cg(N, n)
    x /= np.linalg.norm(x, axis=1)[:, None]; y /= np.linalg.norm(y, axis=1)[:, None]
    return np.einsum('ai,ap,ipjq,aj,aq->a', x.conj(), y.conj(), C, x, y, optimize=True).real.min()

# ---------- quantities ----------
def eigs(C, s):
    m, n = C.shape[:2]; W = np.einsum('i,ipjq,j->ipjq', s, C, s).reshape(m * n, m * n)
    return np.linalg.eigvalsh((W + W.conj().T) / 2)
def R(s, k): return sum(sorted((s[i] * s[j] for i, j in itertools.combinations(range(len(s)), 2)), reverse=True)[:k])
def delta(b): return b * (np.sqrt(b * b + 8) - b - 2) / 2
def rand_s(m):
    s = np.sort(rng.random(m) ** rng.choice([.3, 1, 3]))[::-1] + 1e-3
    if rng.random() < .4: s[:-1] = s[0]
    if rng.random() < .1: s[-1] = 0
    return s / np.linalg.norm(s)
SIZES = [(3, 2), (3, 3), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3), (5, 5)]

# ===== CLAIM 1: k=1, k=K, and the reduction step, for positive maps =====
# ===== CLAIM 3: Theorem A, k = K-1, decomposable maps, all m, n, and equality for the transposition =====
def
[... 7387 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:25:08

````
command:
cd /WORK/PC-7700002; cat > scratch/edit2.py <<'E'
p='out/proof.md'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
rep("*Corollary C.* The cases k = 1, 2, 3 are Proposition 5, Theorem A and Proposition 4 (K = 3, and $K\\le 3n$).","*Corollary C.* The cases k = 1, 2, 3 are Proposition 5, Theorem E (Theorem A in the decomposable case) and Proposition 4 (K = 3, and $K\\le 3n$).")
rep("Apply Proposition 5, Theorem A and Proposition 4. The general case","Apply Theorem E (for k = K-1 Theorem A is enough). The general case")
rep("\\mathrm{Tr}\\,C_0\\varrho=\\frac12(3a-6+3b\\mu+3c/\\mu)=\\frac32(\\mu-1)<0$ for $\\mu<1$","\\mathrm{Tr}\\,C_0\\varrho=\\frac12(3a-6+3c\\mu+3b/\\mu)=\\frac32(\\mu^{-1}-1)<0$ for $\\mu>1$")
rep("and $\\mathrm{Tr}\\,C_0\\varrho=","while the trace of the product with a decomposable Choi matrix would be nonnegative. But $\\mathrm{Tr}\\,C_0\\varrho=")
rep("about 100,000 local searches over decomposable maps with m = 4, 5 and k = 2, 3, 4 all ended at the value $-R_k(s)$ up to rounding.","in a local search over decomposable maps with m = 4, 5 and k = 2, 3, 4 (`src/local_search_decomposable.py`) no run went below $-R_k(s)$, and almost all runs ended at this value.")
rep("with 1,354 minimisations over rows and w, no violation","with random starts and minimisation over rows and w (`src/two_vector_search.py`), no violation")
open(p,'w').write(t)
p='out/verify.py'; t=open(p).read()
a=t.index("# ===== CLAIM 3: Theorem A"); b=t.index("# ===== CLAIM 4: Theorem B")
A=t[a:b]; A=A.replace("# ===== CLAIM 3: Theorem A, k = K-1, decomposable maps, all m, n, and equality for the transposition =====\ndef claim3():","# ----- Theorem A, k = K-1, decomposable maps, all m, n, and equality for the transposition (part of claim 2) -----\ndef theoremA():")
new=A+r'''# ===== CLAIM 3: Theorem E, k = 1, 2, K-1, K, maps of contractive type =====
def genchoi(a, b, c):
    """2 x generalized Choi map: diagonal a x_ii + b x_{i+1} + c x_{i+2}, off-diagonal -x_ij (exact integers or fractions)."""
    C = np.zeros((3,) * 4, dtype=object)
    for i in range(3):
        for j in range(3): C[i, i, j, j] = a if i == j else -1
        C[i, (i + 2) % 3, i, (i + 2) % 3] = b; C[i, (i + 1) % 3, i, (i + 1) % 3] = c
    return C
def rand_contractive(m, n):
    """sum of pieces A -> Phi0(A . A*) with Phi0 Choi or Breuer-Hall, and decomposable pieces, normalised on the first factor."""
    q = 4 if n == 4 else 3; C = np.zeros((m, n, m, n), complex)
    for _ in range(rng.integers(1, 4)):
        if n == 4: B = breuer_hall(4) / 2
        else:
            a = rng.random(); s, p = 2 - a, (1 - a) ** 2; r = np.sqrt(s * s - 4 * p); b, c = (s + r) / 2, (s - r) / 2       # b c = (1-a)^2, a+b+c = 2
            B = genchoi(a, *((b, c) if rng.random() < .5 else (c, b))).astype(float) / 2
        X = cg(m, q) * rng.choice([.2, 1.]); C = C + np.einsum('ab,bqcr,dc->aqdr', X, B, X.conj())
    if m > 3 or rng.random() < .5: C = C + rng.choice([.05, .5, 3.]) * from_vectors(cg(2, m, n), cg(int(rng.integers(0, 2)), m, n))
    return normalise(C + 1e-6 * np.einsum('ij,pq->ipjq', np.eye(m), np.eye(n)))
def claim3():
    b, v, t, u = sp.symbols('b v t u', real=True); mu = (1 - b) * v + b; z = lambda e: sp.expand(e) == 0
    # Lemma 8, all cases: v = nu, t = -<r|C|r>, |j|^2 <= (1-v)(1-t) and <= (1+v)(1+t)
    good = z((mu - v) * (mu - b**2 * t) - b**2 * (1 - v) * (1 - t) - b * (1 - v) * (1 - b) * (v + b * t))
    g = (1 - v) * (mu - b**2 * t) - b * (1 + v) * (1 + t)
    good &= z(sp.diff(g, t) + b**2 * (1 - v) + b * (1 + v)) and z(g.subs(t, -v) - (1 - v) * (1 - b)**2 * v) and z((mu - v) * (mu - b**2 * t) - b**2 * (1 + v) * (1 + t) - b * g)
    good &= z((b - v) * (1 - b * t) - b * (1 - v) * (1 - t) - (1 - b) * (b * t - v)) and z((b - v) * (1 - b * t) - b * (1 + v) * (1 + t) + (1 + b) * (b * t + v))
    # examples: C0 <= 1 and tau0 = 1, exact characteristic polynomials
    x, a = sp.symbols('x a'); M = sp.Matrix(3, 3, lambda i, j: (a if i == j else -1)) / 2
    good &= z(M.charpoly(x).as_expr() - (x - (a + 1) / 2)**2 * (x - (a - 2) / 2))
    Ch = genchoi(1, 1, 0); good &= all(sum(Ch[i, p, j, p] for p in range(3)) == 2 * (i == j) for i in range(3) for j in range(3))
    BH = np.rint(breuer_hall(4).real).astype(int); H = BH.reshape(16, 16); I = np.eye(16, dtype=int)                       # 2 C0, spectrum in {-2, 0, 2}
    good &= not (H @ (H - 2 * I) @ (H + 2 * I)).any() and (np.einsum('ipjp->ij', BH) == 2 * np.eye(4, dtype=int)).all()
    # the Choi map is not decomposable: PPT matrix r (mu = 2) with Tr C0 r < 0, exact
    r = np.zeros((3,) * 4, dtype=object)
    for i in range(3):
        for j in range(3): r[i, i, j, j] += 1
        r[i, (i + 1) % 3, i, (i + 1) % 3] += 2; r[i, (i + 2) % 3, i, (i + 2) % 3] += Fr(1, 2)
    psd = lambda M: sp.Matrix(9, 9, [sp.Rational(str(e)) for e in M.reshape(-1)]).is_positive_semidefinite
    nd = psd(r) and psd(r.transpose(0, 3, 2, 1)) and (Ch.reshape(9, 9) * r.reshape(9, 9)).sum() < 0
    worst = top = lem = -9.; cnt = 0
    for t_ in range(2400):
        m, n = [(3, 3), (3, 4), (4, 3), (4, 4), (5, 3), (5, 4), (4, 2), (6, 3)][t_ % 8]; K = m * (m - 1) // 2
        dec = n == 2 or t_ % 3 == 0; C = rand_decomposable(m, n) if dec else rand_contractive(m, n); s = rand_s(m)
        if rng.random() < .3: s[rng.integers(1, m):] *= rng.random(); s = s / np.linalg.norm(s)
        w = eigs(C, s); cnt += 1
        worst = max(worst, max(-w[:k].sum() - R(s, k) for k in (1, 2, K - 1, K) if k <= m * n))
    for t_ in range(1200):                             # Lemma 8 itself, C <= 1 (pieces without CP part)
        m, n = [(3, 3), (4, 3), (5, 3), (4, 4)][t_ % 4]; e = cg(int(rng.integers(2, 5)), m, n); C = normalise(from_vectors(e, np.zeros((0, m, n))))
        top = max(top, np.linalg.eigvalsh(C.reshape(m * n, -1))[-1] - 1); p = int(rng.integers(1, m)); bb = rng.random(); Kp = p * (p - 1) // 2
        w = eigs(C, np.array([1.] * p + [bb] * (m - p))); lem = max(lem, max(-w[:k].sum() - (1 - bb) * Kp - bb * k for k in range(1, m * n + 1)))
    return good and nd and max(worst, top, lem) < TOL, f"Lemma 8 algebra and the examples exact, Choi map not decomposable (exact), {cnt} maps of contractive type, k in (1,2,K-1,K): largest excess {worst:.1e}, Lemma 8 excess {lem:.1e}"

'''
t=t[:a]+new+t[b:]
rep("for n, f in enumerate((claim1, claim2,","def claim2A():\n    (o1, t1), (o2, t2) = claim2(), theoremA(); return o1 and o2, t1 + '. Theorem A: ' + t2\nfor n, f in enumerate((claim1, claim2A,")
rep("# ===== CLAIM 5: m = 3 complete for decomposable maps, and the state version =====\ndef claim5():\n","""# ===== CLAIM 5: m = 3 (all k), the state version, and the reduction of Proposition F =====
def propF():
    b, z, e, v, k, T, mu = sp.symbols('b z e v k T mu'); q = lambda x: sp.simplify(sp.expand(x)) == 0
    f = lambda mu, v, k: (mu - v) * (mu + b**2 * k) - b**2 * (1 - v) * (1 + k)                                             # condition (4)
    good = q(f((1 - b) * z + b, z - e, z + e) / b**2 - (1 - b)**2 / b * z * (1 - z) - e * ((1 - b)**2 / b + (1 - b) * (1 + b**2) / b**2 * z))
    good &= q(f(mu, v, T) - f(mu, v, k) - b**2 * (k - T) * (1 - mu)) and q(f(b, v, k) / b - (1 - b) * (-v - b * k)) and q(f(1, v, k) - (1 - v) * (1 - b**2))
    worst = 9.                                       # (E1) on random maps of contractive type: (1+M[w]) M - X X* >= 0 on w-perp, M = C_aa + 1, X = C_a3
    for t in range(600):
        n = 2 + t % 3; C = rand_decomposable(3, n) if n == 2 or t % 2 else rand_contractive(3, n); H = C.reshape(3 * n, -1); d = 2 * n
        M = H[:d, :d] + np.eye(d); X = H[:d, d:]; w = np.linalg.eigh(M)[1][:, 0] if t % 3 else cg(d); w = w / np.linalg.norm(w); B = np.linalg.svd(np.eye(d) - np.outer(w, w.conj()))[0][:, :d - 1]
        worst = min(worst, np.linalg.eigvalsh(B.conj().T @ ((1 + (w.conj() @ M @ w).real) * M - X @ X.conj().T) @ B)[0])
    return good, worst
def claim5():
""")
rep("else (1, K - 1, K))))","else (1, 2, K - 1, K))))")
rep("C = rand_decomposable(3, n); s = rand_s(3); w = eigs(C, s); cnt += 1","C = rand_contractive(3, n) if n in (3, 4) and t % 8 > 3 else rand_decomposable(3, n); s = rand_s(3); w = eigs(C, s); cnt += 1")
rep("""    return max(worst, st, neg) < TOL, f"m=3, all k: {cnt} decomposable maps, excess""","""    good, e1 = propF()
    return good and max(worst, st, neg) < TOL and e1 > -TOL, f"Proposition F algebra exact, (E1) least margin on 600 maps {e1:.1e}. m=3, all k: {cnt} maps of contractive type, excess""")
rep("    return c1 and c2 and c3 and c4, f\"smaller","    c5 = np.linalg.eigvalsh(np.array([[0, 1.5 * b], [1.5 * b, 0]]))[-1] > b + .1             # Lemma 8 needs C <= 1: compression of norm 1.5\n    return c1 and c2 and c3 and c4 and c5, f\"smaller")
rep("damaged block {c4} (True","damaged block {c4}, norm above 1 {c5} (True")
open(p,'w').write(t)
E
python3 scratch/edit2.py && cd out && time python3 -I verify.py > ../scratch/runs/v.log 2>&1; echo $?; cut -c1-420 ../scratch/runs/v.log | tail -20

description:
Fix proof details, extend the checker and run it
````

### TOOL RESULT  2026-12-24T06:25:16

````
real	0m7.696s
user	0m7.425s
sys	0m0.264s
0
CLAIM 1: PASS k=1, k=K and the reduction step on 700 positive maps: largest excess 0.0e+00, least product value 2.4e-04
CLAIM 2: PASS exact identities hold, least eigenvalue of W+b tau x 1+(1-b)A0 is -5.9e-16, trace formula error 1.4e-13. Theorem A: 1600 decomposable maps, largest excess over R_(K-1) -1.3e-07, equality for the transposition exact
CLAIM 3: PASS Lemma 8 algebra and the examples exact, Choi map not decomposable (exact), 2400 maps of contractive type, k in (1,2,K-1,K): largest excess -9.0e-08, Lemma 8 excess -3.2e-04
CLAIM 4: PASS algebra exact, 0<=delta<=0.0934, 1500 filtered Choi-type and Breuer-Hall maps, largest excess -2.5e-04 (largest F/R seen 0.9964)
CLAIM 5: PASS Proposition F algebra exact, (E1) least margin on 600 maps 2.0e-06. m=3, all k: 1500 maps of contractive type, excess -9.3e-08. 1500 states: excess 5.1e-15, qutrit-qubit negativity excess 7.8e-16
CLAIM 6: PASS smaller constant True, non-positive map True, missing A0 True, damaged block True, norm above 1 True (True = detected)
ALL CLAIMS PASS, 7 s, numpy 2.3.4, sympy 1.14.0
````

### TOOL CALL Bash  2026-12-24T06:25:55

````
command:
cd /WORK/PC-7700002; date -u; cp scratch/runs/v.log out/check_output.txt
cat >> notes.md <<'E'
- 06:28 true. out/proof.md (Theorem E, Lemmas 8-11, Prop F) and out/verify.py (6 claims PASS, 7 s) written. STILL TO DO in out/: README, summary.json, log.md, sources.md, src/local_search_decomposable.py, src/two_vector_search.py, then final prior-work search + issue check.
- ab4.py: do abstract facts (|C|<=1, C_ii>=0, ||C_ij||_1<=1) force k=3, m=4, s=(1,a,c,ac)?
E
cat > scratch/ab4.py <<'E'
import numpy as np,sys,time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); s=np.array(eval(sys.argv[3]),float); k=int(sys.argv[4]); n=int(sys.argv[5]); m=len(s); d=m*n; S=np.repeat(s,n)
pr=sorted([s[i]*s[j] for i in range(m) for j in range(i)],reverse=True); R=sum(pr[:k]); L=20.
def f(z,L,full=False):
    C=(z[:d*d]+1j*z[d*d:]).reshape(d,d); C=(C+C.conj().T)/2; g=np.zeros((d,d),complex)
    w,V=np.linalg.eigh(S[:,None]*C*S); P=V[:,:k]@V[:,:k].conj().T; v=w[:k].sum(); g+=S[:,None]*P*S
    e,U=np.linalg.eigh(C); x=np.maximum(abs(e)-1,0); pen=(x**2).sum(); g+=L*(U*(2*x*np.sign(e)))@U.conj().T
    for i in range(m):
        a=slice(i*n,i*n+n); e,U=np.linalg.eigh(C[a,a]); y=np.minimum(e,0); pen+=(y**2).sum(); g[a,a]+=L*(U*(2*y))@U.conj().T
        for j in range(i):
            b=slice(j*n,j*n+n); u,q,vh=np.linalg.svd(C[a,b]); y=max(q.sum()-1,0); pen+=y*y; G=L*y*(u@vh); g[a,b]+=G; g[b,a]+=G.conj().T
    if full: return -v-R,pen
    return v+L*pen,2*np.concatenate([g.real.ravel(),g.imag.ravel()])/1.0*.5*1.0
t0=time.time(); res=[]
while time.time()-t0<T0:
    z=rng.normal(size=2*d*d)*rng.choice([.2,.5,1])
    for L in (10,100,1000,1e4): z=minimize(f,z,args=(L,),jac=True,method='L-BFGS-B',options=dict(maxiter=400)).x
    res.append(f(z,L,True))
r=np.array(res); i=r[:,0].argmax(); print(s,'k',k,'n',n,'runs',len(r),'max F-R %.5f (penalty %.1e)'%(r[i,0],r[i,1]),'frac>1e-3: %.2f'%np.mean(r[:,0]>2e-3),flush=True)
E
export OMP_NUM_THREADS=1
python3 -I - <<'E'
import sys; sys.argv=['x','0','0','[1,.8,.6]','2','2']; src=open('/WORK/PC-7700002/scratch/ab4.py').read().split('t0=time')[0]; exec(src)
z=rng.normal(size=2*d*d); e=rng.normal(size=2*d*d); print('gc',(f(z+1e-6*e,3.)[0]-f(z-1e-6*e,3.)[0])/2e-6, f(z,3.)[1]@e)
E
(python3 -I scratch/ab4.py 1 25 "[1,.8,.6]" 2 2; python3 -I scratch/ab4.py 2 25 "[1,1,.6,.6]" 2 2)&
python3 -I scratch/ab4.py 3 50 "[1,.8,.6,.48]" 3 2 &
python3 -I scratch/ab4.py 4 50 "[1,.6,.6,.36]" 3 2 &
python3 -I scratch/ab4.py 5 50 "[1,.8,.6,.48]" 3 3 & wait 2>/dev/null

description:
Test whether the abstract facts force the k=3 bound

timeout:
100000
````

### TOOL RESULT  2026-12-24T06:26:46

````
Thu Dec 24 06:25:55 UTC 2026
gc 17.790511552817634 17.79051154105759
[1.  0.8 0.6] k 2 n 2 runs 291 max F-R 0.00003 (penalty 1.9e-09) frac>1e-3: 0.00
[1.   0.6  0.6  0.36] k 3 n 2 runs 317 max F-R 0.00003 (penalty 1.7e-09) frac>1e-3: 0.00
[1.   0.8  0.6  0.48] k 3 n 2 runs 321 max F-R 0.00004 (penalty 2.3e-09) frac>1e-3: 0.00
[1.   0.8  0.6  0.48] k 3 n 3 runs 167 max F-R 0.00002 (penalty 2.4e-09) frac>1e-3: 0.00
[1.  1.  0.6 0.6] k 2 n 2 runs 219 max F-R 0.00004 (penalty 2.2e-09) frac>1e-3: 0.00
````

### TOOL CALL Bash  2026-12-24T06:27:25

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- 06:32 true. *** ab4.py: ABSTRACT facts (|C|<=1 Hermitian, C_ii>=0, ||C_ij||_1<=1) already force F_3<=R_3 for m=4 (n=2,3; 800 runs, all <=3e-5). So all-k theorem may be pure matrix analysis. Dual: for rank-k projector P find Z: Z_ii<=(SPS)_ii, ||(SPS-Z)_ij||<=(s_i s_j-t)_+/2, ||Z||_1<=k t.
E
export OMP_NUM_THREADS=1
python3 -I scratch/ab4.py 13 55 "[1,.8,.6,.5]" 4 2 &
python3 -I scratch/ab4.py 14 55 "[1,.5,.3,.1]" 3 2 &
python3 -I scratch/ab4.py 15 55 "[1,.9,.7,.6,.4]" 5 2 &
python3 -I scratch/ab4.py 16 55 "[1,.8,.7,.6,.5]" 3 2 &
python3 -I scratch/ab4.py 17 55 "[1,1,.6,.6]" 6 3 & wait 2>/dev/null

description:
Test the abstract statement for more k and m=5

timeout:
110000
````

### TOOL RESULT  2026-12-24T06:28:21

````
[1.  0.5 0.3 0.1] k 3 n 2 runs 395 max F-R 0.00002 (penalty 1.4e-09) frac>1e-3: 0.00
[1.  1.  0.6 0.6] k 6 n 3 runs 482 max F-R 0.00009 (penalty 4.8e-09) frac>1e-3: 0.00
[1.  0.8 0.7 0.6 0.5] k 3 n 2 runs 211 max F-R -0.03996 (penalty 2.8e-09) frac>1e-3: 0.00
[1.  0.9 0.7 0.6 0.4] k 5 n 2 runs 163 max F-R -0.71006 (penalty 3.7e-09) frac>1e-3: 0.00
[1.  0.8 0.6 0.5] k 4 n 2 runs 322 max F-R -0.27997 (penalty 2.7e-09) frac>1e-3: 0.00
````

### TOOL CALL Bash  2026-12-24T06:29:36

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:40 *** ALL-k IDEA (decomposable, class U). H=-C contraction, H_ii<=0, ||H_ij||_1<=1. Normalise s_1=1, threshold t. Raise all s_j<t to t (monotone, sum (s_i s_j-t)_+ unchanged). alpha={s>t}, beta={s=t}. Schur + (1-xH)^{-1}<=(1+xH)/(1-x^2) (chord) gives EXACTLY: for lambda>=t, #{eig(SHS)>lambda} <= #{eig(Hh)>lambda}, Hh=[B,tS;tS,0] on alpha+alpha, B=sqrt(S^2-t^2) H_aa sqrt(S^2-t^2). Two rows: eigenvalues exactly +-s1s2, +-t^2. 
  CLAIM*: Tr(Hh-t)_+ <= sum_{i<j}(s_i s_j-t)_+ . Convex in H => extreme points H_ij=g_ij h_ij^* rank one (if contraction not needed). Test cs.py.
E
cat > scratch/cs.py <<'E'
import numpy as np,sys,time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); p=int(sys.argv[3]); n=int(sys.argv[4]); d=p*n
prs=[(i,j) for i in range(p) for j in range(i+1,p)]
def f(z,full=False):
    t=1/(1+np.exp(-z[0])); s=np.concatenate([[1],t+(1-t)/(1+np.exp(-z[1:p]))]); q=z[p:].reshape(len(prs),4,n); sg=np.sqrt(np.maximum(s*s-t*t,0))
    B=np.zeros((d,d),complex)
    for a,(i,j) in enumerate(prs):
        g=q[a,0]+1j*q[a,1]; h=q[a,2]+1j*q[a,3]; X=sg[i]*sg[j]*np.outer(g,h.conj())/np.linalg.norm(g)/np.linalg.norm(h); B[i*n:i*n+n,j*n:j*n+n]=X; B[j*n:j*n+n,i*n:i*n+n]=X.conj().T
    S=np.kron(np.diag(t*s),np.eye(n)); e=np.linalg.eigvalsh(np.block([[B,S],[S,np.zeros((d,d))]])); v=np.maximum(e-t,0).sum()-sum(max(s[i]*s[j]-t,0) for i,j in prs)
    return (v/(1-t),t,s,e[-4:]) if full else -v/(1-t)
t0=time.time(); best=-9; N=0
while time.time()-t0<T0:
    z=np.concatenate([rng.normal(size=p)*2,rng.normal(size=len(prs)*4*n)]); r=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=60)); N+=1
    if -r.fun>best: best=-r.fun; b=r.x
o=f(b,True); print('p',p,'n',n,N,'max rel excess %.6f'%o[0],'t %.3f'%o[1],np.round(o[2],3),np.round(o[3],3),flush=True)
E
export OMP_NUM_THREADS=1
for a in "1 50 2 2" "2 50 3 1" "3 50 3 2" "4 50 3 3" "5 50 4 2"; do python3 -I scratch/cs.py $a 2>/dev/null & done; wait 2>/dev/null

description:
Record the reduction and test the remaining claim

timeout:
90000
````

### TOOL RESULT  2026-12-24T06:30:26

````
Thu Dec 24 06:29:36 UTC 2026
p 2 n 2 48802 max rel excess 0.000000 t 1.000 [1. 1.] [0.999 0.999 1.    1.   ]
p 3 n 2 236 max rel excess 0.075000 t 1.000 [1. 1. 1.] [1. 1. 1. 1.]
p 3 n 1 300 max rel excess 0.058014 t 0.616 [1.    0.785 0.785] [-0.288  0.379  0.379  0.976]
p 3 n 3 178 max rel excess 0.093430 t 0.710 [1.    0.843 0.843] [0.599 0.71  0.77  0.942]
p 4 n 2 35 max rel excess 0.299470 t 0.848 [1.    0.921 0.921 0.921] [0.78  0.919 0.941 0.948]
````

### TOOL CALL Bash  2026-12-24T06:31:05

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
- cs.py: CLAIM* without contraction FALSE for p>=3 (.06-.3), TRUE p=2. Contraction needed. cs2.py tests with contraction.
- STAR CASE PROOF (all rows with H_GG=0): lambda^2 eig of t^2+(a^2-t^2)XX*+..., Rotfel'd + convexity of x-> sqrt(t^2+(a^2-t^2)x^2).
- k=3 all m needs only CLAIM* p=3 with t=s2s3/s1.. i.e. s=(1,a,c), t=ac.
E
cat > scratch/cs2.py <<'E'
import numpy as np,sys,time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); s=np.array(eval(sys.argv[3]),float); t=float(sys.argv[4]); n=int(sys.argv[5]); m=len(s); d=m*n
R=sum(max(s[i]*s[j]-t,0) for i in range(m) for j in range(i)); sg=np.repeat(np.sqrt(s*s-t*t),n); TS=np.diag(np.repeat(t*s,n)); O=np.zeros((d,d))
def f(z,L,full=False):
    H=(z[:d*d]+1j*z[d*d:]).reshape(d,d); H=(H+H.conj().T)/2; g=np.zeros((d,d),complex); B=sg[:,None]*H*sg
    w,V=np.linalg.eigh(np.block([[B,TS],[TS,O]])); i=w>t; v=(w[i]-t).sum(); U1=V[:d,i]; g-=sg[:,None]*([email redacted]().T)*sg
    e,U=np.linalg.eigh(H); x=np.maximum(abs(e)-1,0); pen=(x**2).sum(); g+=L*(U*(2*x*np.sign(e)))@U.conj().T
    for i in range(m):
        a=slice(i*n,i*n+n); e,U=np.linalg.eigh(H[a,a]); y=np.maximum(e,0); pen+=(y**2).sum(); g[a,a]+=L*(U*(2*y))@U.conj().T
        for j in range(i):
            b=slice(j*n,j*n+n); u,q,vh=np.linalg.svd(H[a,b]); y=max(q.sum()-1,0); pen+=y*y; G=L*y*(u@vh); g[a,b]+=G; g[b,a]+=G.conj().T
    if full: return v-R,pen,H
    return -v+L*pen,np.concatenate([g.real.ravel(),g.imag.ravel()])
if __name__=="__main__":
    t0=time.time(); res=[]
    while time.time()-t0<T0:
        z=rng.normal(size=2*d*d)*rng.choice([.2,.5,1])
        for L in (10,100,1000,1e4): z=minimize(f,z,args=(L,),jac=True,method='L-BFGS-B',options=dict(maxiter=300)).x
        res.append(f(z,L,True)[:2])
    r=np.array(res); i=r[:,0].argmax(); print(s,'t',t,'n',n,'runs',len(r),'R %.3f max excess %.5f (pen %.1e)'%(R,r[i,0],r[i,1]),'near-tight frac %.2f'%np.mean(r[:,0]>-2e-3),flush=True)
E
export OMP_NUM_THREADS=1
(python3 -I scratch/cs2.py 1 25 "[1,.8,.6]" .48 2;python3 -I scratch/cs2.py 2 25 "[1,.8,.6]" .3 2)&
(python3 -I scratch/cs2.py 3 25 "[1,.6,.6]" .36 3;python3 -I scratch/cs2.py 4 25 "[1,1,1]" .7 2)&
(python3 -I scratch/cs2.py 5 25 "[1,.9,.9]" .85 2;python3 -I scratch/cs2.py 6 25 "[1,.95,.5]" .1 2)&
python3 -I scratch/cs2.py 7 52 "[1,.8,.7,.6]" .45 2 &
python3 -I scratch/cs2.py 8 52 "[1,.8,.7,.6]" .52 3 & wait 2>/dev/null

description:
Test the remaining claim with the contraction constraint

timeout:
100000
````

### TOOL RESULT  2026-12-24T06:31:58

````
[1.  0.9 0.9] t 0.85 n 2 runs 748 R 0.100 max excess 0.00000 (pen 1.3e-10) near-tight frac 0.22
[1.  0.8 0.6] t 0.48 n 2 runs 407 R 0.440 max excess 0.00001 (pen 6.4e-10) near-tight frac 0.32
[1.  0.6 0.6] t 0.36 n 3 runs 206 R 0.480 max excess 0.00002 (pen 1.2e-09) near-tight frac 0.79
[1.   0.95 0.5 ] t 0.1 n 2 runs 348 R 1.625 max excess 0.00005 (pen 2.6e-09) near-tight frac 0.80
[1.  0.8 0.6] t 0.3 n 2 runs 300 R 0.980 max excess 0.00003 (pen 1.4e-09) near-tight frac 0.10
[1. 1. 1.] t 0.7 n 2 runs 663 R 0.900 max excess 0.00001 (pen 6.0e-10) near-tight frac 0.52
[1.  0.8 0.7 0.6] t 0.45 n 2 runs 330 R 0.890 max excess -0.17999 (pen 9.4e-10) near-tight frac 0.00
[1.  0.8 0.7 0.6] t 0.52 n 3 runs 178 R 0.580 max excess -0.04001 (pen 1.4e-09) near-tight frac 0.00
````

### TOOL CALL Bash  2026-12-24T06:32:34

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:50 cs2.py: CLAIM* with contraction holds numerically (p=3,4). STRONGER LINEAR CLAIM (LC): H Hermitian contraction, H_ii<=0, 0<=s_i, t>0: Tr(SHS-t)_+ <= sum_{i<j} ||H_ij||_1 (s_i s_j-t)_+ . Would give (P) for ALL k, class U. True for S=1 (chord). Test lc.py.
E
cat > scratch/lc.py <<'E'
import numpy as np,sys,time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); m=int(sys.argv[3]); n=int(sys.argv[4]); d=m*n
sm=1e-9
def parts(z):
    H=(z[:d*d]+1j*z[d*d:2*d*d]).reshape(d,d); H=(H+H.conj().T)/2
    # remove positive diagonal parts then normalise to contraction
    for i in range(m):
        a=slice(i*n,i*n+n); e,U=np.linalg.eigh(H[a,a]); H[a,a]=(U*np.minimum(e,0)*DG)@U.conj().T
    H=H/max(np.linalg.norm(H,2),1e-12); s=np.concatenate([[1],1/(1+np.exp(-z[2*d*d:2*d*d+m-1]))]); t=1/(1+np.exp(-z[-1])); return H,s,t
def f(z,full=False):
    H,s,t=parts(z); S=np.repeat(s,n); e=np.linalg.eigvalsh(S[:,None]*H*S); L=np.maximum(e-t,0).sum()
    R=sum(np.linalg.svd(H[i*n:i*n+n,j*n:j*n+n],compute_uv=False).sum()*max(s[i]*s[j]-t,0) for i in range(m) for j in range(i))
    v=(L-R)/(L+1e-3); return (v,L,R,s,t) if full else -v
t0=time.time(); best=-9; N=0
while time.time()-t0<T0:
    DG=rng.choice([0,1]); z=np.concatenate([rng.normal(size=2*d*d),rng.normal(size=m)]); z[-1]-=1; r=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=60)); N+=1
    if -r.fun>best: best=-r.fun; o=f(r.x,True); bH=parts(r.x)[0]
print('m',m,'n',n,N,'max rel excess %.5f'%best,'L %.4f R %.4f'%o[1:3],'s',np.round(o[3],3),'t %.3f'%o[4],flush=True)
if n==1: print(np.round(bH,3))
E
export OMP_NUM_THREADS=1
for a in "1 45 2 2" "2 45 3 1" "3 45 3 2" "4 45 4 1" "5 45 5 1"; do python3 -I scratch/lc.py $a 2>/dev/null & done; wait 2>/dev/null

description:
Test the linear trace-norm inequality

timeout:
80000
````

### TOOL RESULT  2026-12-24T06:33:21

````
Thu Dec 24 06:32:34 UTC 2026
m 2 n 2 538 max rel excess 0.00000 L 0.0000 R 0.0000 s [1.    0.439] t 0.447
m 4 n 1 276 max rel excess 0.00000 L 0.0000 R 0.0000 s [1.    0.656 0.513 0.659] t 0.689
[[-0.047+0.j     0.197+0.042j  0.118+0.123j -0.138+0.179j]
 [ 0.197-0.042j -0.176+0.j     0.056-0.017j -0.425+0.25j ]
 [ 0.118-0.123j  0.056+0.017j  0.   +0.j     0.354+0.077j]
 [-0.138-0.179j -0.425-0.25j   0.354-0.077j -0.537+0.j   ]]
m 3 n 1 725 max rel excess 0.00000 L 0.0000 R 0.0000 s [1.    0.291 0.232] t 0.775
[[-0.543+0.j     0.536+0.153j -0.144-0.093j]
 [ 0.536-0.153j  0.   +0.j     0.073+0.207j]
 [-0.144+0.093j  0.073-0.207j -0.477+0.j   ]]
m 3 n 2 125 max rel excess 0.00000 L 0.0000 R 0.0000 s [1.    0.149 0.181] t 0.333
m 5 n 1 148 max rel excess 0.00000 L 0.0000 R 0.0000 s [1.    0.512 0.449 0.25  0.701] t 0.764
[[-0.197+0.j     0.012-0.244j  0.076+0.014j -0.481+0.135j -0.004-0.081j]
 [ 0.012+0.244j -0.041+0.j     0.002+0.21j  -0.131+0.321j -0.196+0.335j]
 [ 0.076-0.014j  0.002-0.21j  -0.206+0.j    -0.158-0.049j  0.059-0.039j]
 [-0.481-0.135j -0.131-0.321j -0.158+0.049j  0.   +0.j    -0.25 -0.145j]
 [-0.004+0.081j -0.196-0.335j  0.059+0.039j -0.25 +0.145j  0.   +0.j   ]]
````

### TOOL CALL Bash  2026-12-24T06:34:08

````
command:
cd /WORK/PC-7700002; sed -i 's|v=(L-R)/(L+1e-3); return|v=(L/R if R>1e-9 else (9. if L>1e-7 else 0.)); return|; s|max rel excess|max ratio L/R|' scratch/lc.py; sed -i 's|DG=rng.choice(\[0,1\]); z=np.concatenate(\[rng.normal(size=2\*d\*d),rng.normal(size=m)\]); z\[-1\]-=1;|DG=rng.choice([0,1]); z=np.concatenate([rng.normal(size=2*d*d),rng.normal(size=m)+1]); z[-1]-=rng.choice([2,3,5]);|' scratch/lc.py
export OMP_NUM_THREADS=1
for a in "1 45 2 2" "2 45 3 1" "3 45 3 2" "4 45 4 1" "5 45 5 1"; do python3 -I scratch/lc.py $a 2>/dev/null & done; wait 2>/dev/null; date -u

description:
Retest the linear inequality with a ratio objective

timeout:
80000
````

### TOOL RESULT  2026-12-24T06:34:54

````
m 2 n 2 421 max ratio L/R 1.00000 L 1.8503 R 1.8503 s [1.    0.934] t 0.009
m 3 n 1 433 max ratio L/R 1.00000 L 0.3165 R 0.3165 s [1.    0.504 0.822] t 0.506
[[ 0.   +0.j  0.   +0.j -0.009+1.j]
 [ 0.   -0.j  0.   +0.j -0.   +0.j]
 [-0.009-1.j -0.   -0.j  0.   +0.j]]
m 3 n 2 111 max ratio L/R 1.00000 L 1.1577 R 1.1577 s [1.    0.911 0.   ] t 0.000
m 4 n 1 183 max ratio L/R 1.00000 L 0.6439 R 0.6439 s [1.    0.091 0.819 0.169] t 0.175
[[ 0.   +0.j    -0.   +0.j    -0.683-0.73j  -0.   -0.j   ]
 [-0.   -0.j     0.   +0.j     0.   -0.j     0.017+0.274j]
 [-0.683+0.73j   0.   +0.j     0.   +0.j    -0.   +0.j   ]
 [-0.   +0.j     0.017-0.274j -0.   -0.j     0.   +0.j   ]]
m 5 n 1 89 max ratio L/R 1.00000 L 0.7506 R 0.7506 s [1.    0.168 0.931 0.098 0.074] t 0.181
[[ 0.   +0.j     0.   +0.j    -0.652-0.758j  0.   -0.j     0.   +0.j   ]
 [ 0.   -0.j    -0.031+0.j     0.   -0.j     0.004+0.053j  0.018+0.059j]
 [-0.652+0.758j  0.   +0.j     0.   +0.j    -0.   +0.j    -0.   +0.j   ]
 [ 0.   +0.j     0.004-0.053j -0.   -0.j     0.   +0.j     0.251+0.064j]
 [ 0.   -0.j     0.018-0.059j -0.   -0.j     0.251-0.064j  0.   +0.j   ]]
Thu Dec 24 06:34:54 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:37:01

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:42 LC holds in ratio test (max L/R = 1.00000, m<=5). LC => (P) all k for class U (t = k-th product). Proof missing: noncommutativity of the row weights. Linearised version for +-1 weights ok by pinching. 
- Useful exact form: H=2Pi-1: #eig(SHS)>lambda = #pos eig of Pi (S^2-lambda)/(S^2+lambda) Pi.
- Weaker three-level claim (FL0): S=(1^p,a,t): Tr(SHS-t)_+ <= (1-a)Tr(H_11)_+ + (a-t)Tr([H11,H12;H21,0])_+ => k=K-2 all m. Test f0.py.
E
cat > scratch/f0.py <<'E'
import numpy as np,sys,time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); p,q,r=eval(sys.argv[3]); d=p+q+r; mode=sys.argv[4]
def f(z,full=False):
    H=(z[:d*d]+1j*z[d*d:2*d*d]).reshape(d,d); H=(H+H.conj().T)/2
    w,U=np.linalg.eigh(H); H=(U*(w/np.sqrt(1+w*w) if sm else np.clip(w,-1,1)))@U.conj().T
    a=1/(1+np.exp(-z[-2])); t=a/(1+np.exp(-z[-1])); S=np.repeat([1,a,t],[p,q,r]); tp=lambda M:np.maximum(np.linalg.eigvalsh(M),0).sum()
    L=np.maximum(np.linalg.eigvalsh(S[:,None]*H*S)-t,0).sum(); G=H[:p+q,:p+q].copy()
    if mode=='0': G[p:,p:]=0
    else: e,V=np.linalg.eigh(G[p:,p:]); G[p:,p:]=(V*np.maximum(e,0))@V.conj().T
    R=(1-a)*tp(H[:p,:p])+(a-t)*tp(G)
    if mode=='0': 
        e=np.linalg.eigvalsh(H[p:p+q,p:p+q]); L=L-20*np.maximum(e,0).sum()
    v=L-R; return (v,L,R,a,t) if full else -v
t0=time.time(); best=-9; N=0
while time.time()-t0<T0:
    sm=rng.random()<.5; z=np.concatenate([rng.normal(size=2*d*d)*rng.choice([.7,2]),rng.normal(size=2)]); x=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=80)); N+=1
    if -x.fun>best: best=-x.fun; o=f(x.x,True)
print(sys.argv[3],mode,N,'max L-R %.5f'%best,'L %.3f R %.3f a %.3f t %.3f'%o[1:],flush=True)
E
export OMP_NUM_THREADS=1
for a in "1 40 (1,1,1) p" "2 40 (2,1,1) p" "3 40 (2,2,2) p" "4 40 (3,1,2) p" "5 40 (2,2,1) 0"; do python3 -I scratch/f0.py $a 2>/dev/null & done; wait 2>/dev/null

description:
Test the three-level flag inequality

timeout:
80000
````

### TOOL RESULT  2026-12-24T06:37:42

````
Thu Dec 24 06:37:01 UTC 2026
(3,1,2) p 296 max L-R -0.00000 L 0.965 R 0.965 a 0.000 t 0.000
(1,1,1) p 1285 max L-R 0.00000 L 0.000 R 0.000 a 1.000 t 1.000
(2,1,1) p 575 max L-R 0.00000 L 0.000 R 0.000 a 1.000 t 1.000
(2,2,1) 0 202 max L-R -0.00000 L 0.000 R 0.000 a 0.367 t 0.126
(2,2,2) p 302 max L-R 0.00000 L 0.000 R 0.000 a 1.000 t 1.000
````

### TOOL CALL Bash  2026-12-24T06:38:36

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
- 06:41 true. FL0 holds numerically (f0.py), would give k=K-2. No proof: after elimination L,R are integrals of #pos(Y+Z/h2-h1) with noncommuting Y=H11, Z=H12H21<=1-Y^2. STOP exploring, finalize out/ with LC as conjecture.
E
cp /WORK/PC-11171/out/runs/extremal_witnesses.npz out/runs/
sed 's|^# sup over decomposable.*|# local search: minimise w1+..+wk + R_k(s) over decomposable trace-preserving maps (co-CP part, unit marginal). usage: SEED "[s1,..]" n k SECONDS|' scratch/pk.py > out/src/local_search_decomposable.py
python3 - <<'E'
a=open('scratch/lc.py').read(); a="# search for a violation of the linear inequality (LC) of Section 10: ratio of the two sides. usage: SEED SECONDS m n\n"+a.replace("sm=1e-9\n","")
open('out/src/linear_inequality_search.py','w').write(a)
u=open('scratch/uq.py').read(); ak=open('scratch/ak.py').read()
i=ak.index("def gam"); j=ak.index("def AK"); k=ak.index("def choi"); l=ak.index("if __name__")
draw=u[u.index("def cn("):u.index("def iso")]
e=open('scratch/e1w.py').read(); body=e[e.index("# violation of E1"):]
h='''# search for a violation of inequality (E1) of Proposition F. usage: SEED SECONDS KIND, KIND in W3 W4 choi dec
# W3, W4: extremal block-positive matrices on C^3 x C^3 and C^3 x C^4 from ../runs/extremal_witnesses.npz (found by a search)
import sys,time,os
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); kind=sys.argv[3]
D=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','runs','extremal_witnesses.npz'))
'''
open('out/src/two_vector_search.py','w').write(h+ak[i:j]+ak[k:l]+draw+body.replace("V=None\n    ",""))
E
grep -n "user" out/src/*.py | head
cd out/src; export OMP_NUM_THREADS=1
(for a in '1 [1,1,.6,.6] 3 3' '2 [1,.8,.6,.5] 4 4' '3 [1,.8,.6,.48] 4 3'; do python3 -I local_search_decomposable.py $a 12; done > ../runs/local_search_1.log 2>&1)&
(for a in '4 [1,1,.8,.8,.8] 4 2' '5 [1,.9,.7,.6,.4] 3 4' '6 [1,1,.3,.3] 4 2'; do python3 -I local_search_decomposable.py $a 12; done > ../runs/local_search_2.log 2>&1)&
(for a in '1 9 2 2' '2 9 3 1' '3 9 3 2' '4 9 4 1'; do python3 -I linear_inequality_search.py $a; done > ../runs/linear_inequality.log 2>/dev/null)&
(for a in W3 W4 choi dec; do python3 -I two_vector_search.py 11 10 $a; done > ../runs/two_vector.log 2>&1)&
wait 2>/dev/null; cut -c1-230 ../runs/local_search_*.log ../runs/two_vector.log; grep max ../runs/linear_inequality.log

description:
Create public search programs and run them with logs

timeout:
110000
````

### TOOL CALL Bash  2026-12-24T06:38:38

````
command:
cd /WORK/PC-7700002; python3 -I /TOOLS/list_issues.py PC-11171 | head -5 | cut -c1-300; cat out/sources.md | cut -c1-330; tail -6 out/log.md | cut -c1-300; for id in 2609.06617 2508.11308; do echo "== $id"; python3 -I /TOOLS/read_paper.py $id --grep "marginal" 2>/dev/null | head -8 | cut -c1-260; done

description:
Repeat issue check and review sources
````

### TOOL CALL WebSearch  2026-12-24T06:38:38

````
query:
sum of k smallest eigenvalues of partial transpose fixed marginal Schmidt coefficients lower bound "partial transpose" Ky Fan positive trace-preserving map Choi matrix

mode:
standard
````

### TOOL CALL WebSearch  2026-12-24T06:38:40

````
query:
norm of Choi matrix positive maps "C ≤ Tr_B(C) ⊗ 1" OR "reduction criterion" contraction co-completely positive Choi map Breuer-Hall eigenvalues bound negative eigenvalues sum github.io OR zenodo 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-24T06:38:41

````
query:
two smallest eigenvalues partial transpose bipartite state bound in terms of eigenvalues of reduced density matrix sqrt(λ1 λ2)+sqrt(λ1 λ3)

mode:
standard
````

### TOOL RESULT  2026-12-24T06:39:17

````
Thu Dec 24 06:38:36 UTC 2026
[1.  1.  0.6 0.6] n 3 k 3 climbs 7164 gc 3e-10 min w1+..+wk + R_k = 0.0000000 r 2 frac tight 1.00 eig [-1.  -0.6 -0.6 -0.   0. ]
[1.  0.8 0.6 0.5] n 4 k 4 climbs 6189 gc -2e-10 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-0.8  -0.6  -0.5  -0.48 -0.4 ]
[1.   0.8  0.6  0.48] n 4 k 3 climbs 6551 gc -7e-11 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-0.8   -0.6   -0.48  -0.48  -0.384]
[1.  1.  0.8 0.8 0.8] n 4 k 2 climbs 3675 gc -1e-09 min w1+..+wk + R_k = 0.0000000 r 2 frac tight 1.00 eig [-1.     -0.8    -0.8    -0.7061 -0.5585]
[1.  0.9 0.7 0.6 0.4] n 3 k 4 climbs 3881 gc 1e-09 min w1+..+wk + R_k = 0.3600000 r 2 frac tight 0.00 eig [-0.9  -0.7  -0.63 -0.24 -0.  ]
[1.  1.  0.3 0.3] n 4 k 2 climbs 6583 gc -8e-11 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-1.  -0.3 -0.3 -0.3 -0.3]
W3 C: 95 min eig of (1+M[w])M-XX* on w^perp: 0.220030 violations 0
W4 C: 42 min eig of (1+M[w])M-XX* on w^perp: 0.378001 violations 0
choi C: 70 min eig of (1+M[w])M-XX* on w^perp: 0.153065 violations 0
dec C: 71 min eig of (1+M[w])M-XX* on w^perp: 0.040389 violations 0
m 2 n 2 74 max ratio L/R 1.00000 L 1.2300 R 1.2300 s [1.    0.624] t 0.009
m 3 n 1 90 max ratio L/R 1.00000 L 0.3165 R 0.3165 s [1.    0.504 0.822] t 0.506
m 3 n 2 28 max ratio L/R 1.00000 L 1.8040 R 1.8040 s [1.    0.    0.984] t 0.000
m 4 n 1 37 max ratio L/R 1.00000 L 0.8991 R 0.8991 s [1.    0.002 0.985 0.056] t 0.086
````

### TOOL RESULT  2026-12-24T06:39:18

````
0 issue(s) name PC-11171
# Sources opened

1. "Simple Sufficient Criteria for Optimality of Entanglement Witnesses", arXiv:2505.15615, https://arxiv.org/abs/2505.15615. Corollary 1 (W + Tr_2(W) x 1 >= 0 for block-positive W) is Lemma 3 of the proof. Corollary 5 was read for comparison.
2. "Spectral characterizations of entanglement witnesses", arXiv:2508.11308, https://arxiv.org/abs/2508.11308. Lemma 8 (spectral bounds for witnesses) for comparison, and the statement on decomposability for mn <= 6.
3. "The Inverse Eigenvalue Problem for Entanglement Witnesses", arXiv:1708.05901, https://arxiv.org/abs/1708.05901. Abstract and list of known results, for comparison.
4. "Spectral bounds for the partial transpose", arXiv:2609.06617, https://arxiv.org/abs/2609.06617. Definition of the Ky Fan k-negativity and its maximum over all states. This is the closest work on sums of k lowest eigenvalues. No fixed-marginal bound was found in it.
5. "Negative eigenvalues of partial transposition of arbitrary bipartite states", arXiv:1304.6775, https://arxiv.org/abs/1304.6775. Theorem 1: at most (m-1)(n-1) negative eigenvalues.
6. T. Correia, "Spectral Thresholds, Absolute Separability, Maximal Witness Negativity, and Volumes of Absolutely PPT States", Zenodo, 17 December 2026, https://doi.org/10.5281/zenodo.25362643. Lemma on witness bounds (block bound, total negativity, most negative eigenvalue), read in the paper source.
7. "A threshold for maximal Schmidt number from spectrum", arXiv:2609.34255, https://arxiv.org/abs/2609.34255. Abstract and Section III (partial sums of the positive eigenvalues of (d-1)-block-positive operators), for comparison. No overlap with the results here.

Seen but not used: Zenodo 25312905, "The Sharp Frobenius Radius for Absolute Separability under Positive Perturbations". Only its landing page was read. The paper itself could not be read here, so nothing is said about its content.

Searches: public issue search for this problem and the nearest listed problem (no issues found), and web searches for the exact claim, for Ky Fan sums of the partial transpose at fixed marginal, for personal pages, github.io pages and Zenodo records. No public proof of Theorem A or Theorem B was found.
- 2026-12-24 03:43 the operator inequality of Lemma 7 with the negative part of the upper block instead of A fails already for co-positive maps. Dead end
- 2026-12-24 04:00 a two-row splitting for projectors of rank 2 (m = 3) fails by about 0.045 for some projectors. Dead end
- 2026-12-24 04:05 numerical separable certificates for m = 3, k = 2 and all positive maps found for 785 of 785 projectors (src/frame_certificates.py). One earlier exception was a local minimum of the optimiser
- 2026-12-24 04:11 no explicit rule for these certificates found (candidate rules fail by 0.0008 to 0.08), so they are reported as an observation only
- 2026-12-24 04:13 last public issue search (nothing posted) and last web search. One new paper compared (arXiv:2609.34255), no overlap
- 2026-12-24 04:17 an attempt to lower the extra term of Theorem B for m = 3 (from 0.0934 to about 0.062) failed: one estimate used in it is false for the identity map. Dead end, Theorem B is unchanged
== 2609.06617
== 2508.11308
````

### TOOL RESULT  2026-12-24T06:39:23

````
Web search results for query: "norm of Choi matrix positive maps "C ≤ Tr_B(C) ⊗ 1" OR "reduction criterion" contraction co-completely positive Choi map Breuer-Hall eigenvalues bound negative eigenvalues sum github.io OR zenodo 2026"

Links: [{"title":"Higher-dimensional entanglement detection and quantum channel characterization using moments of generalized positive maps","url":"https://arxiv.org/pdf/2502.14062"},{"title":"Choi's theorem on completely positive maps","url":"https://www.wikipedia.org/wiki/Choi%27s_theorem_on_completely_positive_maps"},{"title":"Positivity of linear maps under tensor powers","url":"https://arxiv.org/pdf/1502.05630"},{"title":"Simple Sufficient Criteria for Optimality of Entanglement Witnesses","url":"https://arxiv.org/pdf/2505.15615"},{"title":"On the origin of non-decomposable maps","url":"https://arxiv.org/pdf/1706.07945"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1906.04517"},{"title":"On the reduction criterion for random quantum states","url":"https://arxiv.org/pdf/1402.4292"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0907.2369"},{"title":"Genuine-multipartite entanglement criteria based on positive maps","url":"https://arxiv.org/pdf/1609.08126"},{"title":"Structural approximations to positive maps and entanglement breaking channels","url":"https://arxiv.org/pdf/0808.1052"}]

The search returned background on the Choi matrix and the reduction and Breuer-Hall maps, but nothing that gives a norm or negative-eigenvalue bound for this specific criterion. I also found no GitHub or Zenodo 2026 material.

- **Choi criterion:** A map is completely positive exactly when its Choi matrix is positive semidefinite. One source states this as a positive map Λ is said to be completely positive if and only if the corresponding Choi matrix C_Λ is positive semidefinite.
- **Reduction map:** The reduction map Γ(X) = Tr(X)·1 − X has a Choi matrix that is I_{k²} − E_k, where E_k is the unnormalized maximally entangled projector. A reduction-criterion paper notes that the reduction criterion is in general weaker than the PPT criterion, although they are equivalent for C^n ⊗ C^2 quantum systems.
- **Breuer-Hall map:** One source describes it as the generalization of the reduction criterion to the non-decomposable case. In even dimension d ≥ 4, it has the form (Tr·1 − I − VT)/(d − 2), where V is a unitary, skew-symmetric matrix. A separate paper says it is known to be non-decomposable and optimal for U unitary.
- **Related work:** One 2025 paper analyses these maps through moments of generalized positive maps and expresses the Breuer-Hall map in a common form, with the largest Choi eigenvalue appearing as a parameter (arXiv 2502.14062).

If you need the specific norm inequality or the negative-eigenvalue sum bound, a more targeted search on those terms, or the original papers' theorem statements, would be the next step.


````

### TOOL RESULT  2026-12-24T06:39:24

````
Web search results for query: "sum of k smallest eigenvalues of partial transpose fixed marginal Schmidt coefficients lower bound "partial transpose" Ky Fan positive trace-preserving map Choi matrix"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2604.02420"},{"title":"quantum-journal.org","url":"https://quantum-journal.org/papers/q-2026-11-06-2260/pdf/"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2005.01881v1"},{"title":"Negative eigenvalues of partial transposition of arbitrary bipartite states","url":"https://arxiv.org/pdf/1304.6775"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2604.02420"},{"title":"Bounding the entanglement of a state from its spectrum","url":"https://quantum-journal.org/papers/q-2026-11-06-2260/"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2501.15360"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10523369"},{"title":"High Schmidt number concentration in quantum bound entangled states","url":"https://arxiv.org/pdf/2402.12966"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1406.1277"}]

The search didn't turn up a source that directly addresses your exact question: a Ky Fan-type bound on the sum of the k smallest eigenvalues of a partial transpose with fixed marginal Schmidt coefficients, or its use for positive trace-preserving maps and Choi matrices. Several nearby results are relevant, though.

- **Eigenvalue range of partial transposes:** One paper proves that the partial transpose of any bipartite state has all eigenvalues within [-1/2, 1], using a convexity argument over the pure-state decomposition. It also notes that pure states with n nonzero Schmidt coefficients have a partial transpose with n(n-1)/2 negative eigenvalues, and it constructs examples exceeding that count ([arXiv:1304.6775](https://arxiv.org/pdf/1304.6775)).
- **Sums of negative eigenvalues:** A 2025 paper defines a "k-reduction negativity" as the absolute sum of the negative eigenvalues of the k-reduced operator, and shows it is monotone under LOCC for pure states ([ar5iv:2501.15360](https://ar5iv.labs.arxiv.org/html/2501.15360)). This is the closest match to the "sum of smallest eigenvalues" idea, though it concerns reduced operators rather than Ky Fan bounds.
- **Majorization and Schmidt coefficients:** Entanglement transformations between pure states are characterized by majorization of Schmidt vectors, and the partial sums of squared Schmidt coefficients serve as entanglement measures ([arXiv:2604.02420](https://arxiv.org/pdf/2604.02420)). This is the natural framework for fixed-marginal bounds, but the paper does not address partial transposes of Choi matrices.
- **Spectrum-based bounds:** A recent paper bounds negativity and Schmidt number from a state's spectrum alone ([Quantum journal](https://quantum-journal.org/papers/q-2026-11-06-2260/)). It is related in spirit but does not give the specific result you need.

For the Ky Fan and Choi-matrix part, I'd suggest a more targeted search, such as "Ky Fan partial transpose Choi matrix bound" or "fixed marginals Schmidt coefficients eigenvalue bound positive map."


````

### TOOL RESULT  2026-12-24T06:39:25

````
Web search results for query: "two smallest eigenvalues partial transpose bipartite state bound in terms of eigenvalues of reduced density matrix sqrt(λ1 λ2)+sqrt(λ1 λ3)"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2508.11308"},{"title":"Partial transpose of random quantum states: exact formulas and meanders","url":"https://arxiv.org/pdf/1211.1525"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10523369"},{"title":"Negative eigenvalues of partial transposition of arbitrary bipartite states","url":"https://www.bohrium.com/paper-details/negative-eigenvalues-of-partial-transposition-of-arbitrary-bipartite-states/813226593349533697-532"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1406.1277"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0609091"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2608.29068"},{"title":"A class of genuinely high-dimensionally entangled states with a positive partial transpose","url":"https://arxiv.org/pdf/1904.08282"},{"title":"Bounding the entanglement of a state from its spectrum","url":"https://quantum-journal.org/?p=19152"},{"title":"Negative eigenvalues of partial transposition of arbitrary bipartite states","url":"https://arxiv.org/pdf/1304.6775"}]

The search didn't turn up the specific bound sqrt(λ1λ2) + sqrt(λ1λ3) in the form you wrote. The closest hit is a Quantum journal paper that bounds entanglement using only two eigenvalues of the state, which is the right family of results. Treat the exact expression as unconfirmed until you check that paper's full text.

- **Spectrum-based entanglement bounds:** The Quantum paper "Bounding the entanglement of a state from its spectrum" introduces a framework that upper-bounds entanglement from the spectrum alone. It says the bounds depend only on two eigenvalues of the state and are tight for certain noise models. It covers the entanglement negativity and the Schmidt number. The paper introduces a framework to upper bound the entanglement content of a bipartite state from its spectrum alone. The bounds depend solely on two eigenvalues of the state, and they are shown to be tight for certain noise models. Both continuous and discrete measures are bounded, namely the entanglement negativity and the Schmidt number. This is the most likely source for a λ1/λ2-type bound, so check whether its exact form matches yours.

- **Partial transpose spectrum from measurements:** A 2026 arXiv preprint (2608.29068) on the inverse eigenvalue problem for two-qubit partial transposes says the two-qubit inverse theorem also yields exact negativity bounds from the two lowest nontrivial PT moments. That concerns the partial transpose's spectrum rather than the reduced density matrix's eigenvalues, so it is related but not the same.

- **Negativity context:** ArXiv 1304.6775 gives general limits on the partial transpose's spectrum for m⊗n states, including that all eigenvalues of partial transposition of any m⊗n state always lie within [-1/2, 1].

Searching once more for the exact expression, perhaps with "Schmidt number negativity bound reduced eigenvalues," would be the next step if you want to pin it down.


````

## ASSISTANT  2026-12-24T06:39:31

The prior-work search and issue check show nothing overlapping. I'll check one source for the Choi and Breuer-Hall facts, then finish the README, summary.json, log and sources.

### TOOL CALL Bash  2026-12-24T06:39:33

````
command:
cd /WORK/PC-7700002; P=/TOOLS/read_paper.py; python3 -I $P 1706.07945 | head -14 | cut -c1-500; python3 -I $P 1706.07945 --grep "Choi map" | head -12 | cut -c1-300; python3 -I $P 1706.07945 --grep "Breuer" | head -6 | cut -c1-300; echo =====; python3 -I $P 2505.15615 --grep "Choi map\|generalized Choi\|Breuer" | head -12 | cut -c1-400

description:
Open a source for Choi and Breuer-Hall maps
````

### TOOL RESULT  2026-12-24T06:39:35

````
cache file: /PAPERS/1706.07945.txt (662 lines)
# On the origin of non-decomposable maps

arXiv:1706.07945 (fetched 2026-12-24)

## Abstract

The Radon-Nikodym formalism is used to study the structure of the set of positive maps from $\mathcal{B}(\mathcal{H})$ into itself, where $\mathcal{H}$ is a finite dimensional Hilbert space. In particular, this formalism was employed to formulate simple criteria which ensure that certain maps are non decomposable. In that way, a recipe for construction of non decomposable maps was obtained.

Full text source: arxiv html

section headings:
   11: # On the origin of non-decomposable maps.
   22: ###### Abstract.
  359: In this section, we indicate how techniques presented in the previous section may be used to produce maps which are celebrated in Quantum Information. We begin with the Choi map.
  361: ### 5.1. The Choi map
  375: Obviously, $\gamma_{n,k}$ is a difference of two completely positive maps. As we wish to consider the original Choi map (so $3$-dimensional case) we restrict ourselves to the case $n=3$. Consequently, we will examine the map
   35: In particular, we wish to see what is behind the construction of Choi’s, Robertson’s, Hall-Breuer and others non-decomposable maps.
  503: ### 5.4. Hall, Breuer map
  505: The next example is the Breuer-Hall map, see [ 35 ] , [ 36 ] . It is defined on $\displaystyle\rm C$ $M_{2d}({\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  520: is a projection on a reversible Jordan algebra. Consequently Hall-Breuer map is the subtraction of the projection $\frac{1}{2}(\iota+\beta_{0})$ from a slight modification of the reduction map. In other words, there is the subtraction of two decomposable maps and, in general, this operation c
  524: We have noted that Corollary 4.5 provides the recipe for plenty examples of non-decomposable maps. To implement this programme one has to consider the difference of two completely positive maps which satisfy conditions given in Proposition 4.3 but not that given in Proposition 4.2 . Then, an 
  653: H.P. Breuer, “Optimal entanglement criterion for mixed quantum states”, Phys. Rev. Lett 97 080501 (2006)
=====
````

### TOOL CALL Bash  2026-12-24T06:39:39

````
command:
cd /WORK/PC-7700002; python3 -I /TOOLS/read_paper.py 1706.07945 --lines 361-392 | cut -c1-700 | head -40

description:
Read the Choi map section of the source
````

### TOOL RESULT  2026-12-24T06:39:39

````
361: ### 5.1. The Choi map
  362: 
  363: Going into the discussion of concrete maps on low dimensional structures let us begin with the general form of the following family of maps $\displaystyle\rm C$ $\displaystyle\rm C$ $\gamma_{n,k}:M_{n}({\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  364: $ $}}})\to M_{n}({\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  365: $ $}}})$ given by Tanahashi and Tomiyama [ 27 ] , see also [ 28 ] :
  366: 
  367: (5.1)
  368: 
  369: $\gamma_{n,k}(a)=(n-k)\epsilon(a)+\sum_{i=1}^{k}\epsilon(s^{i}as^{i*})-a,$
  370: 
  371: where $n\geq 1$, $1\leq k\leq n-2$, $\epsilon$ is the projection on the diagonal part of $\displaystyle\rm C$ $M_{n}({\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  372: $ $}}})$, and finally $S$ is the rotation such that $Se_{i}=e_{i+1}$ (mod $n$; $\{e_{i}\}$ is a canonical basis in $\displaystyle\rm C$ ${\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  373: $ $}}}^{n}$).
  374: 
  375: Obviously, $\gamma_{n,k}$ is a difference of two completely positive maps. As we wish to consider the original Choi map (so $3$-dimensional case) we restrict ourselves to the case $n=3$. Consequently, we will examine the map
  376: 
  377: (5.2)
  378: 
  379: $\gamma_{2,1}(a)\equiv\gamma(a)=2\epsilon(a)+\epsilon(SaS^{*})-a,$
  380: 
  381: where $S\begin{pmatrix}e_{1}\\
  382: e_{2}\\
  383: e_{3}\\
  384: \end{pmatrix}=\begin{pmatrix}e_{2}\\
  385: e_{3}\\
  386: e_{1}\\
  387: \end{pmatrix},\ \rm{etc.}$
  388: 
  389: An easy computation shows that $\gamma$ can be rewritten as
  390: 
  391: (5.3)
  392:
````

## ASSISTANT  2026-12-24T06:39:45

The cited family (Tanahashi-Tomiyama maps, all dimensions) also satisfies C ≤ 1, so I'll add it to Theorem E. Now the remaining deliverables.

### TOOL CALL Bash  2026-12-24T06:40:26

````
command:
cd /WORK/PC-7700002; cat > scratch/edit3.py <<'E'
import json
p='out/proof.md'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
rep("""3. every trace-preserving map $X\\mapsto\\Phi_0(AXA^*)$, where $\\Phi_0(X)=\\frac1{q-2}(""","""3. every trace-preserving map $X\\mapsto\\Phi_0(AXA^*)$, where $\\Phi_0=\\frac1{q-1}\\gamma_{q,l}$ on $M_q$, $q\\ge3$, $1\\le l\\le q-2$, with the maps $\\gamma_{q,l}(X)=(q-l)\\epsilon(X)+\\sum_{i=1}^l\\epsilon(\\sigma^iX\\sigma^{i*})-X$ of Tanahashi and Tomiyama ($\\epsilon$ is the diagonal part, $\\sigma$ the cyclic shift, see arXiv:1706.07945, Section 5.1),
4. every trace-preserving map $X\\mapsto\\Phi_0(AXA^*)$, where $\\Phi_0(X)=\\frac1{q-2}(""")
rep("U unitary with $U^T=-U$.\n","U unitary with $U^T=-U$.\n\nSums of such maps with a trace-preserving sum are also of contractive type, because the condition $C'\\le(\\mathrm{Tr}_BC')\\otimes1$ is additive.\n")
rep("The maps in parts 1, 2, 3 of Theorem E","The maps in parts 1 to 4 of Theorem E")
rep("*Parts 2 and 3.* Let $C_0$","*Parts 2, 3 and 4.* Let $C_0$")
rep("For the Breuer-Hall map let $\\omega","For $\\frac1{q-1}\\gamma_{q,l}$ the traces of the diagonal blocks are $\\frac{(q-l-1)+l}{q-1}=1$. On the span of $e_i\\otimes e_i$ the matrix $C_0$ is $\\frac1{q-1}((q-l)1-J)$ with the eigenvalues $\\frac{q-l}{q-1}$ and $\\frac{-l}{q-1}$, and on the other basis vectors it is diagonal with the entries $\\frac1{q-1}$ or 0. All eigenvalues are at most 1 because $l\\ge1$.\n\nFor the Breuer-Hall map let $\\omega")
rep("(The positivity of $\\Phi_0$ in parts 2 and 3 is a hypothesis in part 2, and in part 3 it holds because","(Positivity of $\\Phi_0$ is a hypothesis in part 2. In part 3 it is the theorem of Tanahashi and Tomiyama quoted above. In part 4 it holds because")
rep("For the Choi map (1,1,0) positivity is Choi's classical theorem. It is not decomposable:","The Choi map (1,1,0) is $\\frac12\\gamma_{3,1}$ up to the direction of the shift, so it is positive. It is not decomposable:")
rep("in a local search over decomposable maps with m = 4, 5 and k = 2, 3, 4 (`src/local_search_decomposable.py`) no run went below $-R_k(s)$, and almost all runs ended at this value.",
"""in a local search over decomposable maps with m = 4, 5 and k = 2, 3, 4 (`src/local_search_decomposable.py`, about 34,000 runs) no run went below $-R_k(s)$. A possible route to all k is the following statement, which we can not prove.

   **(LC)** Let H be a Hermitian operator on $C^m\\otimes C^n$ with $-1\\le H\\le1$ and $H_{ii}\\le0$ for all i, let $S=\\mathrm{diag}(s_1,\\dots,s_m)\\ge0$ and $t>0$. Then $\\mathrm{Tr}\\,((S\\otimes1)H(S\\otimes1)-t)_+\\le\\sum_{i<j}\\|H_{ij}\\|_1\\,(s_is_j-t)_+$.

   (LC) would give (P) for all $k\\le K$ and all maps of contractive type. Indeed by Lemma 10 we may take $C\\le1$ and put $H=-C$. Then $H_{ii}=-C_{ii}\\le0$ and $\\|H_{ij}\\|_1\\le1$ by Lemma 1. Let t be the k-th largest product $s_is_j$, and assume $t>0$ (the case t = 0 follows by continuity in s). Then $F_k(s)\\le kt+\\mathrm{Tr}\\,(-W-t)_+\\le kt+\\sum_{i<j}(s_is_j-t)_+=R_k(s)$. In a numerical search (`src/linear_inequality_search.py`, $m\\le4$) the ratio of the two sides never exceeded 1 beyond rounding. For S = 1 (LC) follows from $(x-t)_+\\le(1-t)x_+$ on [-1,1] for $t\\le1$. In general it is open here.""")
rep("In searches over filtered Choi-type","In numerical searches over filtered Choi-type")
open(p,'w').write(t)
v=open('out/verify.py').read()
a="    # the Choi map is not decomposable:"; assert v.count(a)==1
v=v.replace(a,"""    for q in range(3, 7):                              # (q-1) C0 = gamma_{q,l}: spectrum in {q-l, -l, 1, 0}, blocks have trace (q-1) delta_ij, exact integers
        for l in range(1, q - 1):
            G4 = np.rint(choi_type(q, l).real).astype(int); G = G4.reshape(q * q, q * q); I = np.eye(q * q, dtype=int)
            good &= not (G @ (G - I) @ (G - (q - l) * I) @ (G + l * I)).any() and (np.einsum('ipjp->ij', G4) == (q - 1) * np.eye(q, dtype=int)).all()
"""+a)
v=v.replace("Lemma 8 algebra and the examples exact,","Lemma 8 algebra and the examples (Choi, Tanahashi-Tomiyama, Breuer-Hall) exact,")
open('out/verify.py','w').write(v)
r=open('out/README.md').read()
i=r.index("**Status: partial result.**"); j=r.index("The proofs are in `proof.md`.")
r=r[:i]+"""**Status: partial result.** The question is settled with the exact constant for k = 1, 2, K-1, K and all m, n for every decomposable map, and more generally for every map "of contractive type". This class also contains non-decomposable maps such as the Choi maps and the Breuer-Hall maps, composed with any X -> A X A*. For m = 3 these are all k. For general positive maps k = K-1 holds up to a small explicit term. The range 2 < k < K-1 for m >= 4 stays open.

## Claims

1. The cases k = 1 and k = K hold for all positive maps, and the reduction to s = (1,...,1,b) is valid (Propositions 4, 5, Lemma 6). These are tools and not claimed as new.
2. Operator inequality for a completely co-positive piece (Lemma 7, exact algebra), and Theorem A: for m >= 3 and every decomposable Phi, w_1 + ... + w_{K-1} >= -R_{K-1}. The transposition gives equality for every s.
3. Theorem E: let the Choi matrix be C = C' + Q with Q >= 0, C' block positive and C' <= Tr_B(C') x 1 (contractive type). Then (P) holds for k = 1, 2, K-1, K. In particular w_1 + w_2 >= -s_1(s_2 + s_3) for all m >= 3. Decomposable maps, generalized Choi maps, the Tanahashi-Tomiyama maps and Breuer-Hall maps are of this type.
4. Theorem B: for every positive Phi the bound for k = K-1 holds with an extra term (m-2) s_{m-1}^2 delta(b), b = s_m/s_{m-1}, delta(b) = (b/2)(sqrt(b^2+8) - b - 2), and 0 <= delta <= 0.0934. The term vanishes for b = 0 and b = 1.
5. For m = 3, (P) holds for all k, all n and all maps of contractive type, and for all positive maps when n = 2. For a state on C^m x C^n whose first marginal has eigenvalues s_i^2, the k lowest eigenvalues of the partial transpose sum to at least -R_k for k = 1, 2, K-1, K. For qutrit-qubit states the negativity is at most s_1(s_2+s_3). Proposition F: for m = 3 and all positive maps, (P) follows from one inequality (E1) for two orthonormal vectors. (E1) itself is not proved in general.
6. Negative controls: five wrong inputs are detected by the checker.

"""+r[j:]
r=r.replace("about 10 seconds","about 10 seconds"); i=r.index("## What stays open")
r=r[:i].rstrip()+"""
- `src/local_search_decomposable.py`, `src/two_vector_search.py`, `src/linear_inequality_search.py`: searches for violations of (P) at middle k, of (E1), and of the inequality (LC) in Section 10 of the proof. None was found. Logs are `runs/local_search_*.log`, `runs/two_vector.log`, `runs/linear_inequality.log`.

## What stays open

- 2 < k < K-1 for m >= 4, also for decomposable maps. The first cases are m = 4, k = 3 and k = 4. The proof states an inequality (LC) that would settle all k for maps of contractive type. It is supported by numerics only.
- The exact constant for positive maps that are not of contractive type. For m = 3 this is reduced to (E1).
"""
r=r.replace("Section 8 of the proof","Section 10 of the proof"); open('out/README.md','w').write(r)
s=open('out/sources.md').read()
s=s.replace("\nSeen but not used:","8. \"On the origin of non-decomposable maps\", arXiv:1706.07945, https://arxiv.org/abs/1706.07945. Section 5.1 (the maps of Tanahashi and Tomiyama and the Choi map) and Section 5.4 (Breuer-Hall map), for the definition and positivity of the examples in Theorem E.\n\nSeen but not used:",1).replace("No public proof of Theorem A or Theorem B was found.","The searches were repeated on 2026-12-24 for the case k = 2 and for the contractive class. No public proof of Theorem A, Theorem B or Theorem E was found.")
open('out/sources.md','w').write(s)
L=open('out/log.md').read().rstrip()+"""
- 2026-12-24 04:22 work on m = 3, k = 2 for all positive maps: explicit field averages for a separable operator with the exact trace. Several ansatz families fail by 0.004 to 0.07 on adversarial projectors. Dead end
- 2026-12-24 06:09 new idea: a co-positive trace-preserving piece has a Choi matrix of norm at most 1. This gives a short exact proof for two-level s, for k = 2 (all m) and k = K-1. All steps tested on 6,000 random maps
- 2026-12-24 06:12 the generalized Choi and Breuer-Hall maps satisfy the same norm bound, so the exact constant holds for them too. Extremal block-positive matrices found earlier by a search do not satisfy it (largest eigenvalue up to 1.68), so the class is not everything
- 2026-12-24 06:17 the case m = 3 for all positive maps reduced to one inequality for two orthonormal vectors (E1). No violation found, no proof found. A simple certificate family for it fails
- 2026-12-24 06:25 a flag version of Lemma 8 for more than two levels is false for general contractions (by 0.05 to 0.09). Dead end
- 2026-12-24 06:34 the inequality (LC), which would settle all k for the class, passes every numerical test. No proof found
- 2026-12-24 06:38 public issue search (nothing posted) and web searches repeated, no overlap found
"""
open('out/log.md','w').write(L)
R=json.load(open('out/summary.json'))
R['title']="Transposition is extremal for k = 1, 2, K-1, K lowest eigenvalues (all decomposable and Choi-type maps)"
R['open_part']="Whether the k lowest eigenvalues of (id x Phi)(psi psi*) always sum to at least minus the k largest products of Schmidt coefficients. This addresses k = 2 and k = K-1 with K = m(m-1)/2 for all m, in particular all k for m = 3."
R['result']="Let Phi: M_m -> M_n be positive and trace preserving, psi a pure state with Schmidt coefficients $s_1 \\ge ... \\ge s_m$, $m \\ge 3$, $W = (id \\otimes Phi)(psi psi^*)$, $K = m(m-1)/2$, and $R_k$ the sum of the k largest products $s_i s_j$ with $i<j$. For k = 1, 2, K-1, K (with $k \\le mn$) and every decomposable Phi, the k lowest eigenvalues of W sum to at least $-R_k$, and the transposition gives equality for every psi. In particular the two lowest eigenvalues sum to at least $-s_1(s_2+s_3)$ for all m and n. The same holds for every Phi whose Choi matrix is C' + Q with $Q \\ge 0$, C' block positive and $C' \\le Tr_B(C') \\otimes 1$. This class contains non-decomposable maps: generalized Choi maps, the Tanahashi-Tomiyama maps and Breuer-Hall maps, composed with any $X \\mapsto A X A^*$. For m = 3 this answers the question for all k and n on this class. For every positive Phi the bound for k = K-1 holds up to an extra term $(m-2) s_{m-1}^2 d(b)$ with $b = s_m/s_{m-1}$ and $0 \\le d(b) \\le 0.0934$, and for m = 3 the exact bound is reduced to one inequality for two orthonormal vectors, which is not proved in general. As a corollary, the partial transpose of any state whose first marginal has eigenvalues $s_i^2$ obeys the bounds for k = 1, 2, K-1, K."
R['checker_note']="The checker verifies the algebra of all proofs exactly (integers, rational numbers and symbolic identities), including the examples and the non-decomposability of the Choi map, and tests the statements on several thousand random maps and states, with five negative controls. A second program that shares no code with it tests Theorems A and B on about 118,000 random maps."
R['sources'].append("On the origin of non-decomposable maps, arXiv:1706.07945, https://arxiv.org/abs/1706.07945, Sections 5.1 and 5.4, definition and positivity of the Choi, Tanahashi-Tomiyama and Breuer-Hall maps")
R['notes']=["Method: the Choi matrix of a co-positive trace-preserving map is a contraction. For two-level s = (1,..,1,b,..,b) a 2 x 2 compression argument then gives the exact bound (Lemma 8), and k = 2 and k = K-1 reduce to two-level s. Theorem B uses W + Tr_B(W) x 1 >= 0 on a rescaled operator.",
"Hypotheses: m >= 3, k <= mn, Phi positive and trace preserving, and of contractive type in Theorem E (all decomposable maps are).",
"Open: 2 < k < K-1 for m >= 4 (also for decomposable maps), and the exact constant for positive maps outside the class. An inequality that would settle all k for the class is stated and supported by numerics only.",
"Closest earlier result: arXiv:2609.06617 gives the maximum over all states of minus the sum of the k lowest eigenvalues of the partial transpose. New here: bounds at fixed marginal, sharp for every marginal, for k = 2 and k = K-1, and the extension to positive maps.",
"The cases k = 1 and k = K are included with proofs but not claimed as new. The proof of k = 1 comes from earlier unpublished work of the author.",
"Observation, not a claim: numerical searches found no violation of the exact bound for any positive map."]
json.dump(R,open('out/summary.json','w'),indent=1)
print(len(R['title']))
E
python3 scratch/edit3.py && sed -i 's/about 34,000 runs/six settings, about 34,000 runs/' out/proof.md && (cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-330 check_output.txt); grep -c ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json; grep -nil "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]\|first session\|second session\|@nu.edu" -r out; grep -n "user" -r out --include=* -I | head -5; ls out/src; date -u

description:
Finalize README, result, log, sources and rerun the checker
````

### TOOL RESULT  2026-12-24T06:40:33

````
103
exit 0
CLAIM 1: PASS k=1, k=K and the reduction step on 700 positive maps: largest excess 0.0e+00, least product value 2.4e-04
CLAIM 2: PASS exact identities hold, least eigenvalue of W+b tau x 1+(1-b)A0 is -5.9e-16, trace formula error 1.4e-13. Theorem A: 1600 decomposable maps, largest excess over R_(K-1) -1.3e-07, equality for the transposition exact
CLAIM 3: PASS Lemma 8 algebra and the examples (Choi, Tanahashi-Tomiyama, Breuer-Hall) exact, Choi map not decomposable (exact), 2400 maps of contractive type, k in (1,2,K-1,K): largest excess -9.0e-08, Lemma 8 excess -3.2e-04
CLAIM 4: PASS algebra exact, 0<=delta<=0.0934, 1500 filtered Choi-type and Breuer-Hall maps, largest excess -2.5e-04 (largest F/R seen 0.9964)
CLAIM 5: PASS Proposition F algebra exact, (E1) least margin on 600 maps 2.0e-06. m=3, all k: 1500 maps of contractive type, excess -9.3e-08. 1500 states: excess 5.1e-15, qutrit-qubit negativity excess 7.8e-16
CLAIM 6: PASS smaller constant True, non-positive map True, missing A0 True, damaged block True, norm above 1 True (True = detected)
ALL CLAIMS PASS, 7 s, numpy 2.3.4, sympy 1.14.0
out/README.md:0
out/proof.md:0
out/log.md:0
out/sources.md:0
out/summary.json:0
additive_lp.py
frame_certificates.py
independent_test.py
linear_inequality_search.py
local_search_decomposable.py
search_decomposable.py
search_nondecomposable.py
two_vector_search.py
Thu Dec 24 06:40:33 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:44:04

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'

## 06:45 deliverables consistent (checker PASS). NEW IDEA for (FL0), i.e. k=K-2
S=(1 on H1, a on H2, t on H3), phi(a)=Tr(SHS-t)_+. SHS is affine in a except a^2 H22, H22=-N<=0. For P=P(a):
phi(a) <= [(1-a)Tr P(M(t)-t)+(a-t)Tr P(M(1)-t+(1-a)(1-t)N)]/(1-t) (chord of a^2 minus a^2 = (a-t)(1-a)).
Endpoint t: Lemma 8 type <=(1-t)Tr(H11)_+. Endpoint 1 with extra (1-a)(1-t)N <= (1-t)^2 N: eliminate row 3 by
Moebius m_x(H_b)=(H_b+x)/(1+xH_b), x=t^2/lambda<=t, tangent line slope c>=(1-t)/(1+t)>=(1-t)^2, so count(lambda)<=#{H_b+N>(lambda-t)/(1-t)}. => FL0.
E
grep -n "FL0\|K-2\|k=3 red\|(1,a,c" notes.md | cut -c1-400 | tail -20
echo ----; grep -n "Lemma 6\|Lemma 8\|Lemma 10" out/proof.md | head -20
echo ----; for f in out/runs/local_search_*.log out/runs/linear_inequality.log; do echo $f; tail -4 $f | cut -c1-300; done; grep -n "118" out/log.md out/README.md out/runs/*.log | cut -c1-200 | head
````

### TOOL RESULT  2026-12-24T06:44:04

````
Thu Dec 24 06:44:04 UTC 2026
103:  NEXT: all k, general s. k=3: reduces to s=(1,a,c,ac,..,ac), target a+c+ac.
108:- FLAG LEMMA to test (fl.py): Hermitian contraction C, 1=sig_1>=..: F_k(SCS)<=sum_p (sig_p-sig_{p+1}) F_k(C_[p]). Would give k=K-2 for all m (s=(1^(m-2),a,b)).
109:- 06:18 true. fl.py: flag lemma FALSE (.05-.09). So k=3..K-2 (m>=4) open: k=3 reduces to s=(1,a,c,ac,..,ac).
118:- ab4.py: do abstract facts (|C|<=1, C_ii>=0, ||C_ij||_1<=1) force k=3, m=4, s=(1,a,c,ac)?
124:- k=3 all m needs only CLAIM* p=3 with t=s2s3/s1.. i.e. s=(1,a,c), t=ac.
128:- Weaker three-level claim (FL0): S=(1^p,a,t): Tr(SHS-t)_+ <= (1-a)Tr(H_11)_+ + (a-t)Tr([H11,H12;H21,0])_+ => k=K-2 all m. Test f0.py.
129:- 06:41 true. FL0 holds numerically (f0.py), would give k=K-2. No proof: after elimination L,R are integrals of #pos(Y+Z/h2-h1) with noncommuting Y=H11, Z=H12H21<=1-Y^2. STOP exploring, finalize out/ with LC as conjecture.
131:## 06:45 deliverables consistent (checker PASS). NEW IDEA for (FL0), i.e. k=K-2
135:Moebius m_x(H_b)=(H_b+x)/(1+xH_b), x=t^2/lambda<=t, tangent line slope c>=(1-t)/(1+t)>=(1-t)^2, so count(lambda)<=#{H_b+N>(lambda-t)/(1-t)}. => FL0.
----
93:**Lemma 6.** Let C be block positive with $\tau=1$, let $k\le mn$, and let i be an index such that E contains every pair that contains i. Let $s,s'$ be nonnegative vectors that agree except in the i-th entry, with $s_i\ge s_i'$. Then $F_k(s)-R_E(s)\le F_k(s')-R_E(s')$.
99:Now let $m\ge3$ and k = K-1. Let E be the set of all pairs except (m-1,m). If $s_1\ge\dots\ge s_m$, the product $s_{m-1}s_m$ is a smallest one, so $R_{K-1}(s)=R_E(s)$. Each of the indices 1,...,m-2 lies in no missing pair. Lemma 6, applied to i = 1,...,m-2 one after the other, lowers $s_1,\dots,s_{m-2}$ to the value $s_{m-1}$. If $s_{m-1}>0$, the final vector is $s_{m-1}(1,\dots,1,b)$ with $b=s_m/s_{m-1}\in[0,1]$. Both $F_k$ and $R_E$ are homogeneous of degree 2 in s. Therefore
175:**Lemma 8 (two levels).** Let C be block positive on $C^m\otimes C^n$ with $\tau=1$ and $C\le1$. Let $1\le p<m$, $0\le b\le1$ and $s=(1,\dots,1,b,\dots,b)$ with p entries equal to 1. Then for every $k\le mn$
198:**Lemma 10 (reduction to $C\le1$).** Let $\Phi$ be trace preserving and of contractive type. Then there is a block-positive $\hat C$ on $C^m\otimes C^{n+m}$ with $\mathrm{Tr}_B\hat C=1$ and $\hat C\le1$, such that for every $s\ge0$ and $k\le mn$ the operator $\hat W=(S\otimes1)\hat C(S\otimes1)$ satisfies $F_k(W)\le F_k(\hat W)$.
216:**Proof of Theorem E.** By Lemma 10 we may replace C by $\hat C$ (and n by n+m, which only relaxes $k\le mn$). So let C be block positive with $\tau=1$ and $-1\le C\le1$. The cases k = K and k = 1 are Propositions 4 and 5.
218:*k = K-1.* Section 3 holds for every block-positive C with $\tau=1$. It reduces the claim to $F_{K-1}(1,\dots,1,b)\le N_0+(m-2)b$ with $N_0=K_{m-1}$. Lemma 8 with p = m-1 and k = K-1 = $N_0+m-2$ gives exactly this.
228:Step 3. It remains to show $F_2(s'')\le s_2(s_2+s_3)$. If $s_2=0$ then $W''=0$. Otherwise $s''=s_2(1,1,b,\dots,b)$ with $b=s_3/s_2\in[0,1]$, and Lemma 8 with p = 2, k = 2, $K_2=1$ gives $F_2(s'')\le s_2^2(1-b+2b)=s_2(s_2+s_3)$. QED
230:*Remark (why k = 2 and K-1).* Lemma 8 gives the exact value of $\max F_k$ for all two-level vectors $(1^p,b^{m-p})$ and all $K_p\le k\le K_p+p(m-p)$, because then $R_k=K_p+(k-K_p)b$. For k = 2 and k = K-1 every s can be moved to such a vector. For $2<k<K-1$ we do not know a reduction of this kind.
236:By Section 3 we may take $s=(1,1,b)$, $0\le b\le1$, and we have to show $-\mathrm{Tr}\,PW\le1+b$ for every projector P of rank 2. (Section 3 lowers $s_1$ to $s_2$ in the basis $e_1,e_2,e_3$ and does not change C, so (E1) is still available. If $s_2=0$ there is nothing to do.) For b = 0 this is Proposition 4 with s = (1,1,0). Let $b>0$. Take the basis $v_l=x_l+y_l$, l = 1, 2, of the range of P as in Lemma 8 with p = 2.
260:- Lemma 8 of arXiv:2508.11308 gives $w_1\ge-1/2$ for unit-trace witnesses, bounds on sums of lowest eigenvalues
[... 2104 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:44:06

````
command:
cd /WORK/PC-7700002; L=$(grep -n "Lemma 6" out/proof.md | head -3 | cut -d: -f1 | tail -1); grep -n "^#\|^\*\*Lemma\|^\*\*Prop\|^\*\*Theorem\|^\*\*Cor" out/proof.md | cut -c1-140; S=$(grep -n "^## 7" out/proof.md | cut -d: -f1); E=$(grep -n "^## 8" out/proof.md | cut -d: -f1); sed -n "${S},${E}p" out/proof.md | cut -c1-1500
````

### TOOL RESULT  2026-12-24T06:44:06

````
1:# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps
3:## 0. Setting and results
13:**Theorem E.** Let $m\ge3$ and let $\Phi$ be positive, trace preserving and of contractive type. Then $w_1+\dots+w_k\ge-R_k(s)$ for every
24:**Theorem A.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be decomposable. Then $w_1+\dots+w_{K-1}\ge-R_{K-1}(s)$. Equality holds for the t
28:**Theorem B.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be any positive trace-preserving map. If $s_{m-1}>0$ put $b=s_m/s_{m-1}$ and $\de
32:**Corollary C.** For m = 3 and every n, (P) holds for all k = 1, 2, 3 and every $\Phi$ of contractive type, in particular for every decom
34:**Corollary D (states).** Let $\rho$ be a state on $C^m\otimes C^n$ and let $s_1^2\ge\dots\ge s_m^2$ be the eigenvalues of $\mathrm{Tr}_B
36:**Proposition F (reduction for m = 3 and all positive maps).** Let $m=3$, let C be block positive on $C^3\otimes C^n$ with $\mathrm{Tr}_B
44:## 1. Notation
58:## 2. Four lemmas on block-positive operators
60:**Lemma 1 (block bound).** Let C be block positive. Then $\|C_{ij}\|_1\le\sqrt{\tau_{ii}\tau_{jj}}$. If $\tau_{ii}=\tau_{jj}=1$ and P is 
64:**Lemma 2 (separable operator).** Let $e_1,\dots,e_m$ be an orthonormal basis of $C^m$, $y_1,\dots,y_m\in C^n$, $y=\sum_ie_i\otimes y_i$,
69:**Lemma 3.** If C is block positive then $C+\tau\otimes1\ge0$.
75:**Proposition 4 (k = K).** Let $K\le mn$, let C be block positive with $\tau=1$, and let $s\geq 0$. Then $F_K(s)\le\sum_{i<j}s_is_j$. Mor
79:**Proposition 5 (k = 1).** Let C be block positive with $\tau=1$ and $s_1\ge\dots\ge s_m\ge0$. Then $w_1\ge-s_1s_2$.
89:## 3. Reduction to s = (1,...,1,b)
93:**Lemma 6.** Let C be block positive with $\tau=1$, let $k\le mn$, and let i be an index such that E contains every pair that contains i.
105:## 4. The operator inequality for one completely co-positive piece
107:**Lemma 7.** Let $m\geq 3$, $b_1,\dots,b_m\in C^n$, $C_{ij}=b_jb_i^*$, $\tau_{ij}=\langle b_i|b_j\rangle=\mathrm{Tr}\,C_{ij}$, $0\le b\l
135:## 5. Proof of Theorem A and of the corollaries
149:## 6. Proof of Theorem B
171:## 7. Proof of Theorem E
175:**Lemma 8 (two levels).** Let C be block positive on $C^m\otimes C^n$ with $\tau=1$ and $C\le1$. Let $1\le p<m$, $0\le b\le1$ and $s=(1,
194:**Lemma 9 (star bound).** Let C be Hermitian with $-1\le C\le1$ and let P be a projector of rank k. Then $\sum_{j\ge2}x_{1j}\le k$.
198:**Lemma 10 (reduction to $C\le1$).** Let $\Phi$ be trace preserving and of contractive type. Then there is a block-positive $\hat C$ on 
202:**Lemma 11 (examples).** The maps in parts 1 to 4 of Theorem E are of contractive type.
234:## 8. Proof of Proposition F
257:## 9. Relation to earlier work
269:## 10. What stays open
## 7. Proof of Theorem E

All block-positive operators here satisfy $\mathrm{Tr}_BC=1$ unless we say otherwise. For $1\le p\le m$ put $K_p=p(p-1)/2$.

**Lemma 8 (two levels).** Let C be block positive on $C^m\otimes C^n$ with $\tau=1$ and $C\le1$. Let $1\le p<m$, $0\le b\le1$ and $s=(1,\dots,1,b,\dots,b)$ with p entries equal to 1. Then for every $k\le mn$
$$F_k(s)\le(1-b)K_p+bk .$$

*Proof.* By Lemma 3, $-1\le C\le1$. Let $\alpha$ be the span of $e_1,\dots,e_p$ and $\beta$ the span of $e_{p+1},\dots,e_m$. Let P be a projector of rank k. The quadratic form $v\mapsto\|(\text{part of }v\text{ in }\beta\otimes C^n)\|^2$ on the range of P can be diagonalised. So the range has an orthonormal basis $v_l=x_l+y_l$, $x_l\in\alpha\otimes C^n$, $y_l\in\beta\otimes C^n$, such that the $y_l$ are mutually orthogonal. Then the $x_l$ are mutually orthogonal too, because the $v_l$ are. If $x_l\ne0$ put $u_l=x_l/\|x_l\|$ and $\nu_l=-\langle u_l|C|u_l\rangle\in[-1,1]$. If $x_l=0$ put $\nu_l=0$. Write $\nu^+=\max(\nu,0)$.

*Claim:* $-\langle v_l|W|v_l\rangle\le(1-b)\nu_l^++b$. We drop the index l. If x = 0, the left side is $-b^2\langle y|C|y\rangle\le b^2\le b$. If y = 0, it is $\nu\le(1-b)\nu^++b$, because $\nu\le1$. Let $x,y\ne0$, $r=y/\|y\|$, $t=-\la
[... 8749 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:45:35

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
K-2 reduction: Lemma 6 lowers s_1..s_{m-3} to s_{m-2} (missing pairs (m-1,m),(m-2,m)), then s=(1^{m-2},a,b), t=b, FL0 gives exactly R_{K-2}.
k=3 idea: S=(1,a,c,t..), ac<=t. (a,c) = convex comb of (t,t),(1,t),(t,1), weights w0=(1+t-a-c)/(1-t)>=0, al=(a-t)/(1-t), ga=(c-t)/(1-t).
Remainder D: rows 2,3: diag (a-t)(1-a)N2, (c-t)(1-c)N3, offdiag (a-t)(c-t)H23, (a-t)(c-t)<=t(1-a)(1-c) iff ac<=t.
vertex0: M_0-t+t(1-t)H_rr<=0 (test). vertex1 allows extra (1-t)^2 N2. For a=c everything fits. For a!=c N3 (smaller one) has excess (c-t)(a-c): allocate q1 N3 to vertex 1.
E
cat > scratch/vx.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
seed=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(seed)
import time
# rows 1,2,3,4 each dim d (real/complex). H = contraction with H_ii<=0
def build(z,d,m):
    N=m*d; A=z[:N*N].reshape(N,N)+1j*z[N*N:].reshape(N,N); H=(A+A.conj().T)/2
    for i in range(m):
        sl=slice(i*d,(i+1)*d); w,v=np.linalg.eigh(H[sl,sl]); H[sl,sl]=(v*np.minimum(w,0))@v.conj().T
    return H/max(1,np.abs(np.linalg.eigvalsh(H)).max())
tp=lambda M: np.clip(np.linalg.eigvalsh(M),0,None).sum()
def bl(m,d,i,B):
    M=np.zeros((m*d,m*d),complex); M[i*d:(i+1)*d,i*d:(i+1)*d]=B; return M
def fn(kind,H,d,m,a,c,t):
    g=lambda i:-H[i*d:(i+1)*d,i*d:(i+1)*d]
    I=np.eye(m*d)
    if kind=='v0':
        s=np.repeat([1]+[t]*(m-1),d); Hr=H.copy(); Hr[:d]=0; Hr[:,:d]=0
        return -np.linalg.eigvalsh(s[:,None]*H*s-t*I+t*(1-t)*Hr)[-1]
    if kind in('v1','v1q'):
        s=np.repeat([1,1]+[t]*(m-2),d); Hb=H[:2*d,:2*d].copy(); Hb[d:,d:]=0
        M=s[:,None]*H*s-t*I
        if kind=='v1': M=M+(1-t)/(1+t)*bl(m,d,1,g(1))
        else:
            M=M+(1-t)*(1-t-(a-c))*bl(m,d,1,g(1))+(c-t)*(a-c)*(1-t)/(a-t)*bl(m,d,2,g(2))
        return (1-t)*tp(Hb)-tp(M)
    if kind=='k3':
        s=np.repeat([1,a,c]+[t]*(m-3),d); x=[np.linalg.svd(H[:d,i*d:(i+1)*d],compute_uv=0).sum() for i in (1,2)]
        return (a-t)*x[0]+(c-t)*x[1]-tp(s[:,None]*H*s-t*I)
    if kind=='fl':
        s=np.repeat([1,a]+[t]*(m-2),d); Hb=H[:2*d,:2*d].copy(); Hb[d:,d:]=0
        return (a-t)*tp(Hb)-tp(s[:,None]*H*s-t*I)
res={}; t0=time.time(); n=0
while time.time()-t0<T:
    for kind in ('v0','v1','v1q','k3','fl'):
        d=int(rng.integers(1,3)); m=int(rng.integers(3,5)); a=rng.uniform(.05,1); c=a*rng.uniform(.05,1); t=a*c if kind!='fl' else c
        if rng.random()<.3 and kind in('v0','v1'): t=rng.uniform(.01,.99)
        N=m*d; f=lambda z:fn(kind,build(z,d,m),d,m,a,c,t)
        r=minimize(f,rng.normal(size=2*N*N)*rng.choice([.1,.3,1]),method='L-BFGS-B',options=dict(maxiter=60,maxfun=60*(2*N*N+1)))
        if kind not in res or r.fun<res[kind][0]: res[kind]=(r.fun,d,m,round(a,3),round(c,3),round(t,3))
        n+=1
print(seed,n,res)
E
P=/TOOLS/python3; for i in 1 2 3 4 5; do OMP_NUM_THREADS=1 $P -I scratch/vx.py $i 75 & done; wait; date -u
````

### TOOL RESULT  2026-12-24T06:46:52

````
5 305 {'v0': (np.float64(-6.534710212838606e-16), 2, 3, 0.287, 0.136, 0.563), 'v1': (np.float64(1.134534525286213e-16), 1, 4, 0.575, 0.355, 0.204), 'v1q': (np.float64(-0.0243172794073665), 1, 3, 0.209, 0.073, 0.015), 'k3': (np.float64(2.3258172054951842e-09), 1, 3, 0.44, 0.083, 0.037), 'fl': (np.float64(6.4650916752061965e-18), 1, 3, 0.378, 0.084, 0.084)}
1 325 {'v0': (np.float64(-4.460694934714044e-16), 2, 4, 0.413, 0.057, 0.494), 'v1': (np.float64(1.701596479160477e-17), 1, 3, 0.36, 0.189, 0.481), 'v1q': (np.float64(-0.024177395655314737), 1, 3, 0.186, 0.087, 0.016), 'k3': (np.float64(1.1977091540771312e-09), 1, 3, 0.915, 0.228, 0.208), 'fl': (np.float64(1.2914483473156402e-17), 1, 4, 0.066, 0.054, 0.054)}
[1]   Done                    OMP_NUM_THREADS=1 $P -I scratch/vx.py $i 75
[5]+  Done                    OMP_NUM_THREADS=1 $P -I scratch/vx.py $i 75
3 315 {'v0': (np.float64(-3.922863688618841e-16), 1, 4, 0.661, 0.487, 0.7), 'v1': (np.float64(2.1833202310496e-17), 1, 3, 0.78, 0.498, 0.388), 'v1q': (np.float64(-0.022325616384453184), 1, 3, 0.144, 0.066, 0.01), 'k3': (np.float64(1.278805950022388e-09), 1, 3, 0.761, 0.086, 0.065), 'fl': (np.float64(2.2242528915525215e-16), 1, 3, 0.576, 0.266, 0.266)}
4 325 {'v0': (np.float64(-6.418476861114186e-16), 1, 3, 0.943, 0.757, 0.714), 'v1': (np.float64(2.1424151896399944e-17), 1, 4, 0.271, 0.038, 0.674), 'v1q': (np.float64(-0.01153067898424287), 2, 4, 0.097, 0.018, 0.002), 'k3': (np.float64(3.96189963444772e-09), 1, 4, 0.242, 0.161, 0.039), 'fl': (np.float64(5.8329762657038606e-15), 1, 3, 0.325, 0.024, 0.024)}
2 325 {'v0': (np.float64(-3.3938819190187394e-16), 2, 3, 0.214, 0.067, 0.841), 'v1': (np.float64(2.1390986686509235e-17), 1, 3, 0.553, 0.428, 0.666), 'v1q': (np.float64(-0.02412136195420833), 2, 3, 0.167, 0.072, 0.012), 'k3': (np.float64(4.820161190608722e-09), 1, 3, 0.684, 0.668, 0.457), 'fl': (np.float64(2.6895990700098642e-18), 1, 3, 0.5, 0.21, 0.21)}
[2]   Done                    OMP_NUM_THREADS=1 $P -I scratch/vx.py $i 75
[3]-  Done                    OMP_NUM_THREADS=1 $P -I scratch/vx.py $i 75
[4]+  Done                    OMP_NUM_THREADS=1 $P -I scratch/vx.py $i 75
Thu Dec 24 06:46:52 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:48:30

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
06:47 vx.py: v0, v1 (extra (1-t)/(1+t) N2), FL0, k3 all hold numerically. v1q (allocation for a!=c) FAILS. So K-2 proof OK, k=3 proved only when a=c.
Alternative split for a!=c (w0=0): (a,c)=al(1,t)+(1-al)(t,c'), c'=c+t-ct, offdiag23 = t at both, N3 coeff at v2' z=(c^2-al t^2)/(1-al). Test vy.py.
E
cat > scratch/vy.py <<'E'
import re,sys
src=open(sys.argv[3]).read()
src=src.replace("    if kind=='fl':","""    if kind in('w2','w1'):
        al=(a-t)/(1-t); cp=c+t-c*t; z=(c*c-al*t*t)/(1-al); y=min(1,(a*a-(1-al)*t*t)/al)
        if kind=='w1':
            s=np.repeat([1,1]+[t]*(m-2),d); M=s[:,None]*H*s-t*I+(1-y)*bl(m,d,1,g(1)); return (1-t)*np.linalg.svd(H[:d,d:2*d],compute_uv=0).sum()-tp(M)
        s=np.repeat([1,t,cp]+[t]*(m-3),d); M=s[:,None]*H*s-t*I
        A=slice(d,2*d);B=slice(2*d,3*d); M[A,B]*=1/cp; M[B,A]*=1/cp; M=M+(cp*cp-z)*bl(m,d,2,g(2))
        return (cp-t)*np.linalg.svd(H[:d,2*d:3*d],compute_uv=0).sum()-tp(M)
    if kind=='fl':""")
src=src.replace("for kind in ('v0','v1','v1q','k3','fl')","for kind in ('w1','w2','w1s','w2s')").replace("t=a*c if kind!='fl' else c","t=a*c\n        if kind[-1]=='s': a,c=c,a\n        kind0=kind; kind=kind[:2]")
src=src.replace("if kind not in res","kind=kind0\n        if kind not in res")
exec(compile(src,'vy','exec'))
E
P=/TOOLS/python3; for i in 1 2 3 4; do OMP_NUM_THREADS=1 $P -I scratch/vy.py $i 60 scratch/vx.py & done; wait; date -u
````

### TOOL RESULT  2026-12-24T06:49:32

````
3 168 {'w1': (np.float64(5.896716448461348e-11), 1, 3, 0.201, 0.152, 0.03), 'w2': (np.float64(3.0732311005952543e-11), 1, 3, 0.395, 0.038, 0.015), 'w1s': (np.float64(1.1726997151129126e-10), 1, 3, 0.185, 0.508, 0.094), 'w2s': (np.float64(3.5385207485637473e-10), 1, 4, 0.85, 0.887, 0.754)}
1 152 {'w1': (np.float64(1.1155699608658981e-10), 1, 4, 0.514, 0.248, 0.128), 'w2': (np.float64(2.2556738790365364e-10), 1, 3, 0.696, 0.08, 0.056), 'w1s': (np.float64(1.0489462451656835e-10), 1, 4, 0.142, 0.493, 0.07), 'w2s': (np.float64(1.5710542446315467e-10), 1, 4, 0.122, 0.609, 0.074)}
[1]   Done                    OMP_NUM_THREADS=1 $P -I scratch/vy.py $i 60 scratch/vx.py
[3]-  Done                    OMP_NUM_THREADS=1 $P -I scratch/vy.py $i 60 scratch/vx.py
4 172 {'w1': (np.float64(5.3387842430011e-10), 1, 4, 0.518, 0.335, 0.174), 'w2': (np.float64(1.1505423264389722e-10), 1, 4, 0.401, 0.109, 0.044), 'w1s': (np.float64(5.744809806062367e-10), 1, 4, 0.076, 0.587, 0.045), 'w2s': (np.float64(2.0828806696330584e-12), 1, 4, 0.189, 0.256, 0.048)}
2 180 {'w1': (np.float64(1.17668382525654e-10), 1, 3, 0.487, 0.446, 0.217), 'w2': (np.float64(1.703493142788112e-10), 1, 4, 0.605, 0.488, 0.295), 'w1s': (np.float64(4.1193270501443347e-10), 1, 4, 0.464, 0.538, 0.25), 'w2s': (np.float64(2.937960985605059e-11), 1, 3, 0.157, 0.971, 0.153)}
[2]-  Done                    OMP_NUM_THREADS=1 $P -I scratch/vy.py $i 60 scratch/vx.py
[4]+  Done                    OMP_NUM_THREADS=1 $P -I scratch/vy.py $i 60 scratch/vx.py
Thu Dec 24 06:49:32 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:51:22

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
06:49 vy.py: split w1/w2 holds numerically for both orders. ANALYTIC (k=3):
 TOOL (Lemma S): P,G real symmetric, -P<=G<=P => G∘H <= diag(P)⊗1 for all contractions H (X=(P+G)/2,Y=(P-G)/2, X∘(1-H)+Y∘(1+H)>=0).
 Take a<=c (WLOG), t=ac, al=(a-t)/(1-t), c'=c+t-ct, M=al M1+(1-al) M2.
 M1: S1=(1,1,t,t), H22 coeff y=(a^2-(1-al)t^2)/al >= 2t/(1+t) iff (a-t)(a-t/(1+t))>=0 OK.
 M2: (1,t,c',t) with (23) coeff t, H33 coeff z=(c^2-al t^2)/(1-al)=c'^2-t(1-c)(c'-t). lambda=t+(c'-t)w: m_x(w)<=t+(1-t)w iff c'>=t(2-t) OK;
 need z>=2t^2/(c'+t^2): true for a<=c. This proves M2 when (3,r) coeff is t; real one is c't -> need P for 4 indices (sv.py).
 Reduction k=3: R_3 cases s1s4>=s2s3 lower s1; else raise s4.. to s2s3/s1. => m=4 ALL k would be settled.
E
cat > scratch/sv.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); worst=[]
def feas(G0,diagmax,lam,w,c1,t,pair,kapmax):
    # index order 1,2,3,r ; find kappa, d (diag reductions>=0), P offdiag: minimize max violation
    n=4; iu=np.triu_indices(n,1); i,j=pair
    def viol(z):
        k=z[0]; G=G0.copy(); G[i,j]-=k; G[j,i]-=k
        for q in range(3): G[q,q]-=z[1+q]**2
        L=np.full(n,lam); L[i]-=k*w; L[j]-=k*w
        P=np.diag(L); P[iu]=z[4:]; P=np.triu(P)+np.triu(P,1).T
        return -min(np.linalg.eigvalsh(P-G)[0],np.linalg.eigvalsh(P+G)[0])
    best=9
    for tr in range(12):
        z0=np.r_[rng.uniform(0,1),rng.uniform(0,1,3),rng.normal(size=6)*.3]
        r=minimize(viol,z0,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,adaptive=True,xatol=1e-10,fatol=1e-12)); r=minimize(viol,r.x,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,adaptive=True,xatol=1e-11,fatol=1e-13))
        if r.fun<best: best=r.fun;bx=r.x
        if best<1e-7: break
    return best,bx
for it in range(int(sys.argv[2])):
    c=rng.uniform(.1,1); a=c*rng.uniform(.1,1); t=a*c; al=(a-t)/(1-t); c1=c+t-c*t; z=(c*c-al*t*t)/(1-al); w=rng.choice([0.02,.3,.6,.9,1.]); lam=t+(c1-t)*w
    s=np.array([1,t,c1,t]); G=np.outer(s,s); G[1,2]=G[2,1]=t; G[2,2]=z
    b,x=feas(G,None,lam,w,c1,t,(0,2),1); worst.append(b)
    print(f"a {a:.3f} c {c:.3f} t {t:.3f} w {w:.2f} viol {b:.2e} kap {x[0]:.4f} d2 {x[1:4]**2}",flush=True)
E
P=/TOOLS/python3; for i in 1 2 3 4; do OMP_NUM_THREADS=1 timeout 100 $P -I scratch/sv.py $i 8 > scratch/sv$i.log & done; wait; cat scratch/sv?.log | cut -c1-140; date -u
````

### TOOL RESULT  2026-12-24T06:51:43

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 $P -I scratch/sv.py $i 8 > scratch/sv$i.log
[2]   Done                    OMP_NUM_THREADS=1 timeout 100 $P -I scratch/sv.py $i 8 > scratch/sv$i.log
[3]-  Done                    OMP_NUM_THREADS=1 timeout 100 $P -I scratch/sv.py $i 8 > scratch/sv$i.log
[4]+  Done                    OMP_NUM_THREADS=1 timeout 100 $P -I scratch/sv.py $i 8 > scratch/sv$i.log
a 0.536 c 0.561 t 0.300 w 0.02 viol 1.07e-02 kap 0.5880 d2 [0.88523056 0.0009775  0.3273386 ]
a 0.217 c 0.504 t 0.109 w 0.02 viol 3.47e-03 kap 0.5604 d2 [0.99339564 0.02522492 0.31060817]
a 0.443 c 0.686 t 0.304 w 0.60 viol -1.94e-02 kap 0.6051 d2 [8.55602747e-01 4.76815731e-04 4.06429276e-01]
a 0.046 c 0.385 t 0.018 w 0.02 viol -1.40e-03 kap 0.4007 d2 [0.99756324 0.01174583 0.16658288]
a 0.668 c 0.827 t 0.552 w 0.60 viol -7.10e-03 kap 0.4915 d2 [5.84934925e-01 4.55693692e-04 3.77006469e-01]
a 0.296 c 0.669 t 0.198 w 1.00 viol 1.03e-15 kap -0.1458 d2 [0.92605164 0.30563221 0.43067646]
a 0.790 c 0.950 t 0.751 w 0.02 viol 9.94e-03 kap 0.4717 d2 [0.38824926 0.00230866 0.58187683]
a 0.126 c 0.381 t 0.048 w 1.00 viol 3.64e-15 kap 0.3136 d2 [1.00286403 0.01521619 0.16105518]
a 0.124 c 0.335 t 0.041 w 0.60 viol -8.93e-03 kap 0.3553 d2 [0.9940734  0.06947266 0.11431544]
a 0.337 c 0.702 t 0.237 w 1.00 viol 1.33e-14 kap -1.2483 d2 [0.58945396 0.41539289 0.14905167]
a 0.488 c 0.932 t 0.455 w 0.60 viol -1.32e-02 kap 0.6599 d2 [0.70282568 0.04824439 0.60676696]
a 0.433 c 0.876 t 0.379 w 0.90 viol -9.48e-03 kap 0.6415 d2 [7.27600794e-01 2.92034819e-04 5.51141527e-01]
a 0.136 c 0.266 t 0.036 w 0.02 viol 1.72e-03 kap 0.3003 d2 [1.0013419  0.01241214 0.09975335]
a 0.173 c 0.543 t 0.094 w 0.90 viol -3.91e-03 kap 0.5392 d2 [0.96926289 0.03559174 0.29121034]
a 0.081 c 0.331 t 0.027 w 0.90 viol -1.84e-03 kap 0.3414 d2 [0.99391425 0.03591447 0.11062294]
a 0.286 c 0.380 t 0.109 w 0.02 viol 6.68e-03 kap 0.4601 d2 [0.99969632 0.03645458 0.20294949]
a 0.055 c 0.177 t 0.010 w 0.02 viol -2.60e-04 kap 0.1874 d2 [1.00225237 0.0051683  0.03874328]
a 0.048 c 0.176 t 0.009 w 1.00 viol 5.74e-08 kap -4.6506 d2 [1.47271792 0.14477432 0.50661839]
a 0.108 c 0.735 t 0.079 w 0.30 viol -1.41e-02 kap 0.7307 d2 [1.00035673 0.0183171  0.5156086 ]
a 0.464 c 0.583 t 0.270 w 0.90 viol -5.42e-03 kap 0.4925 d2 [0.82457357 0.0078639  0.25880797]
a 0.697 c 0.832 t 0.580 w 0.90 viol 5.15e-03 kap 0.3734 d2 [0.4626169  0.02493258 0.28101311]
a 0.474 c 0.675 t 0.320 w 0.30 viol -5.79e-03 kap 0.6730 d2 [0.8830835  0.0696001  0.50422146]
a 0.083 c 0.119 t 0.010 w 0.02 viol 3.78e-04 kap 0.1269 d2 [1.00029728 0.00140128 0.01630451]
a 0.198 c 0.851 t 0.169 w 0.30 viol -2.48e-02 kap 0.9002 d2 [1.00102239 0.07782176 0.79689648]
a 0.531 c 0.949 t 0.504 w 1.00 viol 1.16e-09 kap -1.6947 d2 [1.674697   0.31192775 1.61244177]
a 0.121 c 0.220 t 0.027 w 1.00 viol 7.12e-14 kap -0.1952 d2 [1.24667062e+00 5.85577283e-04 3.00199960e-01]
a 0.508 c 0.937 t 0.476 w 0.60 viol -7.98e-03 kap 0.5354 d2 [0.56143913 0.02943101 0.50639793]
a 0.501 c 0.552 t 0.276 w 0.90 viol -1.57e-03 kap 0.4211 d2 [0.79014469 0.00402171 0.18846062]
a 0.536 c 0.806 t 0.432 w 0.90 viol 4.89e-04 kap 0.4662 d2 [0.58063357 0.09760949 0.34157404]
a 0.108 c 0.393 t 0.043 w 1.00 viol 1.62e-13 kap 0.2866 d2 [1.08750891 0.01958174 0.25343715]
a 0.622 c 0.959 t 0.596 w 0.02 viol 2.43e-02 kap 0.8211 d2 [0.8802134  0.01526526 0.64340175]
a 0.363 c 0.513 t 0.186 w 0.30 viol -1.31e-02 kap 0.5401 d2 [0.94181398 0.02733572 0.30417187]
Thu Dec 24 06:51:43 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:53:08

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
06:55 w2 with (3,r)=c't is FALSE for small c' (H = antiperiodic 4-cycle 1-2-3-r, entries 1/sqrt2, H13=0: top eig up to 1.144 t). Optimiser had missed it. Without r rows w2 is OK but useless (m=3 known).
 => k=3 split must be found by LMI: ss^T = sum A^v (+ lower diag), each v pair with ss>t: +-(A^v-kap E_v)<=P0 diag om*t ; +-(A^v-kap E_v)<=P1, diag om*t+(ss-t)-kap on the pair, om*t+(ss-t) else. lmi.py
E
P=/TOOLS/python3; $P -I -c "
import importlib
for m in ['cvxpy','cvxopt','scs','clarabel','picos','torch','jax','mosek','sdpa']:
    try: importlib.import_module(m); print(m,'ok')
    except Exception as e: print(m,'no')"
cat > scratch/lmi.py <<'E'
import numpy as np, sys, itertools
# barrier method: maximize delta s.t. blocks F_j(x) - delta I >= 0
def solve(s,t,verbose=0,it=60):
    m=len(s); pairs=[(i,j) for i in range(m) for j in range(i+1,m) if s[i]*s[j]>t+1e-12]; nv=len(pairs)
    sym=[(i,j) for i in range(m) for j in range(i,m)]; ns=len(sym); off=[(i,j) for i in range(m) for j in range(i+1,m)]; no=len(off)
    # vars per piece: A (ns), kap, om, P0 off, P1 off ; sums: offdiag sum fixed, diag sum <= s_i^2 , sum om <=1
    per=ns+2+2*no; nx=nv*per+1
    blocks=[]  # list of (F0, [Fk])
    def var(v,k): return v*per+k
    def mk(): return np.zeros((nx,m,m)),np.zeros((m,m))
    for v,(p,q) in enumerate(pairs):
        exc=s[p]*s[q]-t
        for lev in (0,1):
            for sg in (1,-1):
                F,C=mk()
                for k,(i,j) in enumerate(sym):
                    F[var(v,k),i,j]=F[var(v,k),j,i]=-sg
                F[var(v,ns),p,q]+=sg; F[var(v,ns),q,p]+=sg
                F[var(v,ns+1)]+=t*np.eye(m)
                if lev: C+=exc*np.eye(m); F[var(v,ns),p,p]-=1; F[var(v,ns),q,q]-=1
                for k,(i,j) in enumerate(off): F[var(v,ns+2+lev*no+k),i,j]=F[var(v,ns+2+lev*no+k),j,i]=1
                blocks.append((C,F))
    # scalar constraints
    lin=[];linc=[]
    for i in range(m):
        r=np.zeros(nx)
        for v in range(nv): r[var(v,sym.index((i,i)))]=-1
        lin.append(r); linc.append(s[i]**2)
    r=np.zeros(nx)
    for v in range(nv): r[var(v,ns+1)]=-1
    lin.append(r); linc.append(1.)
    # box for boundedness
    for k in range(nx-1):
        for sg in(1,-1):
            r=np.zeros(nx); r[k]=sg; lin.append(r); linc.append(5.)
    lin=np.array(lin); linc=np.array(linc)
    # equality offdiag sums
    Aeq=np.zeros((no,nx)); beq=np.zeros(no)
    for k,(i,j) in enumerate(off):
        for v in range(nv): Aeq[k,var(v,sym.index((i,j)))]=1
        beq[k]=s[i]*s[j]
    x0=np.linalg.lstsq(Aeq,beq,rcond=None)[0]; Z=np.linalg.svd(Aeq)[2][no:].T
    for (C,F) in blocks: F[nx-1]=-np.eye(m)
    lin[:,nx-1]=-1; lin[m+1:,nx-1]=0
    CC=np.array([C for C,F in blocks]); FF=np.array([F for C,F in blocks]) # b,nx,m,m
    x=x0; x[nx-1]=0
    d=min(np.linalg.eigvalsh(CC+np.einsum('k,bkij->bij',x,FF)).min(),(lin@x+linc).min())
    x[nx-1]=d-1
    # keep Z direction incl delta
    mu=1.
    ntot=len(blocks)*m+len(lin)
    for outer in range(it):
        for inner in range(12):
            B=CC+np.einsum('k,bkij->bij',x,FF); Bi=np.linalg.inv(B); l=lin@x+linc
            g=-mu*(np.einsum('bij,bkji->k',Bi,FF)+lin.T@(1/l)); g[nx-1]-=1
            BF=np.einsum('bij,bkjl->bkil',Bi,FF); H=mu*(np.einsum('bkij,blji->kl',BF,BF)+(lin.T/l**2)@lin)
            gz=Z.T@g; Hz=Z.T@H@Z; dz=-np.linalg.solve(Hz+1e-14*np.trace(Hz)*np.eye(len(Hz))/len(Hz),gz); dx=Z@dz; dec=-gz@dz
            st=1.
            while st>1e-12:
                y=x+st*dx
                if (lin@y+linc).min()>0 and np.linalg.eigvalsh(CC+np.einsum('k,bkij->bij',y,FF)).min()>0: break
                st*=.5
            if st<=1e-12: break
            x=x+(st if st==1 else .9*st)*dx
            if dec/mu<1e-3: break
        mu*=.4
        if mu*ntot<1e-9: break
    return x[nx-1],x,pairs,mu*ntot,per,ns
if __name__=='__main__':
    np.set_printoptions(precision=4,suppress=True,linewidth=150)
    for a,c in [(.5,.5),(.7,.7),(.3,.6),(.1,.5),(.5,.1),(.8,.9),(.2,.95)]:
        d,x,pairs,gap,per,ns=solve(np.array([1,a,c,a*c]),a*c); print('k3',a,c,'delta %.3e gap %.1e'%(d,gap),'om',[round(x[v*per+ns+1],4) for v in range(len(pairs))],'kap',[round(x[v*per+ns],4) for v in range(len(pairs))],flush=True)
    for s,t in [((1,1,.5),.5),((1,.7,.3),.3),((1,1,.7,.3),.3),((1,.9,.7,.5),.45),((1,.9,.7,.5),.5),((1,1,1,1),.5),((1,.8,.6,.5),.4)]:
        d,x,pairs,gap,per,ns=solve(np.array(s,float),t); print(s,t,'delta %.3e gap %.1e'%(d,gap),'om',[round(x[v*per+ns+1],4) for v in range(len(pairs))],flush=True)
E
OMP_NUM_THREADS=2 timeout 110 $P -I scratch/lmi.py 2>&1 | tail -30; date -u
````

### TOOL RESULT  2026-12-24T06:53:10

````
cvxpy no
cvxopt no
scs no
clarabel no
picos no
torch no
jax no
mosek no
sdpa no
k3 0.5 0.5 delta -2.875e-03 gap 9.6e-10 om [np.float64(0.5014), np.float64(0.5014)] kap [np.float64(0.3167), np.float64(0.3167)]
k3 0.7 0.7 delta -3.233e-03 gap 9.6e-10 om [np.float64(0.5016), np.float64(0.5016)] kap [np.float64(0.2814), np.float64(0.2814)]
k3 0.3 0.6 delta -2.101e-03 gap 9.6e-10 om [np.float64(0.3204), np.float64(0.6817)] kap [np.float64(0.1531), np.float64(0.5011)]
k3 0.1 0.5 delta -8.191e-04 gap 9.6e-10 om [np.float64(0.3055), np.float64(0.6953)] kap [np.float64(0.0612), np.float64(0.4808)]
k3 0.5 0.1 delta -8.191e-04 gap 9.6e-10 om [np.float64(0.6953), np.float64(0.3055)] kap [np.float64(0.4808), np.float64(0.0612)]
k3 0.8 0.9 delta -2.364e-03 gap 9.6e-10 om [np.float64(0.2648), np.float64(0.7376)] kap [np.float64(0.1099), np.float64(0.2436)]
k3 0.2 0.95 delta -4.873e-04 gap 9.6e-10 om [np.float64(0.0412), np.float64(0.9593)] kap [np.float64(0.0134), np.float64(0.8838)]
(1, 1, 0.5) 0.5 delta -2.666e-03 gap 7.9e-10 om [np.float64(1.0027)]
(1, 0.7, 0.3) 0.3 delta -1.437e-04 gap 7.9e-10 om [np.float64(1.0001)]
(1, 1, 0.7, 0.3) 0.3 delta -2.314e-03 gap 5.7e-10 om [np.float64(0.9353), np.float64(0.0335), np.float64(0.0335)]
(1, 0.9, 0.7, 0.5) 0.45 delta -1.096e-03 gap 7.5e-10 om [np.float64(0.9715), np.float64(0.0099), np.float64(0.0099), np.float64(0.0099)]
(1, 0.9, 0.7, 0.5) 0.5 delta -7.292e-04 gap 5.7e-10 om [np.float64(0.8636), np.float64(0.1211), np.float64(0.0161)]
(1, 1, 1, 1) 0.5 delta -1.758e-10 gap 4.5e-10 om [np.float64(0.1667), np.float64(0.1667), np.float64(0.1667), np.float64(0.1667), np.float64(0.1667), np.float64(0.1667)]
(1, 0.8, 0.6, 0.5) 0.4 delta -3.320e-04 gap 7.5e-10 om [np.float64(0.9921), np.float64(0.0028), np.float64(0.0028), np.float64(0.0028)]
Thu Dec 24 06:53:10 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:53:21

````
command:
cd /WORK/PC-7700002; P=/TOOLS/python3
cat > scratch/ed.py <<'E'
t=open('scratch/lmi.py').read()
def r(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
r("def solve(s,t,verbose=0,it=60):","LEV=[0,.25,.5,.75,1.]\ndef solve(s,t,verbose=0,it=60):")
r("per=ns+2+2*no","nl=len(LEV); per=ns+1+nl*(1+no)")
r("for lev in (0,1):","for lev,ww in enumerate(LEV):")
r("F[var(v,ns),p,q]+=sg; F[var(v,ns),q,p]+=sg","kv=var(v,ns+1+lev*(1+no)); F[kv,p,q]+=sg; F[kv,q,p]+=sg")
r("F[var(v,ns+1)]+=t*np.eye(m)","F[var(v,ns)]+=t*np.eye(m)")
r("if lev: C+=exc*np.eye(m); F[var(v,ns),p,p]-=1; F[var(v,ns),q,q]-=1","C+=ww*exc*np.eye(m); F[kv,p,p]-=ww; F[kv,q,q]-=ww")
r("F[var(v,ns+2+lev*no+k),i,j]=F[var(v,ns+2+lev*no+k),j,i]=1","F[kv+1+k,i,j]=F[kv+1+k,j,i]=1")
r("r[var(v,ns+1)]=-1","r[var(v,ns)]=-1")
r("x[v*per+ns+1]","x[v*per+ns]")
r(",'kap',[round(x[v*per+ns],4) for v in range(len(pairs))]",",'kap',[[round(float(x[v*per+ns+1+l*(1+len(x)*0+6)]),3) for l in range(len(LEV))] for v in range(len(pairs))]")
r("mu*=.4","mu*=.3"); r("mu*ntot<1e-9","mu*ntot<1e-7")
open('scratch/lmi2.py','w').write(t)
E
python3 scratch/ed.py; OMP_NUM_THREADS=4 timeout 118 $P -I scratch/lmi2.py 2>&1 | sed 's/np.float64(\([0-9.e-]*\))/\1/g' | tail -30; date -u
````

### TOOL RESULT  2026-12-24T06:53:34

````
k3 0.5 0.5 delta -3.769e-04 gap 3.1e-08 om [0.5002, 0.5002] kap [[0.354, 0.348, 0.338, 0.3, -4.982], [0.354, 0.348, 0.338, 0.3, -4.982]]
k3 0.7 0.7 delta -9.127e-04 gap 3.1e-08 om [0.5005, 0.5005] kap [[0.316, 0.308, 0.301, 0.285, -4.994], [0.316, 0.308, 0.301, 0.285, -4.994]]
k3 0.3 0.6 delta -2.455e-04 gap 3.1e-08 om [0.4884, 0.5118] kap [[0.175, 0.172, 0.168, 0.154, -3.519], [0.539, 0.526, 0.488, 0.445, -4.975]]
k3 0.1 0.5 delta -4.890e-05 gap 3.1e-08 om [0.5052, 0.4948] kap [[0.071, 0.07, 0.068, 0.06, -3.526], [0.494, 0.465, 0.456, 0.452, -3.513]]
k3 0.5 0.1 delta -4.890e-05 gap 3.1e-08 om [0.4948, 0.5052] kap [[0.494, 0.465, 0.456, 0.452, -3.513], [0.071, 0.07, 0.068, 0.06, -3.526]]
k3 0.8 0.9 delta -8.946e-04 gap 3.1e-08 om [0.2875, 0.7134] kap [[0.127, 0.12, 0.117, 0.109, -4.984], [0.277, 0.269, 0.263, 0.253, -4.983]]
k3 0.2 0.95 delta -9.607e-05 gap 3.1e-08 om [0.4833, 0.5168] kap [[0.015, 0.015, 0.014, 0.014, -3.535], [0.911, 0.875, 0.809, 0.777, -3.368]]
(1, 1, 0.5) 0.5 delta -1.163e-08 gap 3.4e-08 om [1.0]
(1, 0.7, 0.3) 0.3 delta -6.456e-09 gap 3.4e-08 om [1.0]
(1, 1, 0.7, 0.3) 0.3 delta -2.241e-03 gap 4.7e-08 om [0.8755, 0.0634, 0.0634]
(1, 0.9, 0.7, 0.5) 0.45 delta -1.072e-03 gap 6.2e-08 om [0.9391, -0.0024, 0.0553, 0.0091]
(1, 0.9, 0.7, 0.5) 0.5 delta -1.858e-04 gap 4.7e-08 om [0.7112, 0.2893, -0.0003]
(1, 1, 1, 1) 0.5 delta -4.223e-08 gap 9.3e-08 om [0.1667, 0.1667, 0.1667, 0.1667, 0.1667, 0.1667]
(1, 0.8, 0.6, 0.5) 0.4 delta -3.283e-04 gap 6.2e-08 om [0.9836, -0.0008, 0.0084, 0.0091]
Thu Dec 24 06:53:34 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:54:07

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
06:58 GLOBAL CERTIFICATE (GC): for every w>=0 exists kappa(w): SHS-(t+w) <= kappa(O_beta-w) with O_beta=sum (s_is_j-t)_+ O_ij, via Lemma S (diag P = t+w-kappa w on support b, t+w outside; H_ii coeff <= s_i^2). Then LC by counting + integration.
At w=0, s=(1,a,c,ac): forces kappa=1+c for (12), 1+a for (13): so OK only a=c; a!=c needs mixtures/level dependent beta.
E
cat > scratch/gc.py <<'E'
import numpy as np, sys
def cert(s,t,w,beta=None,muend=1e-9):
    m=len(s); G=np.outer(s,s); 
    if beta is None: beta=np.clip(G-t,0,None)
    beta=beta.copy(); np.fill_diagonal(beta,0); b=(beta.sum(0)>1e-13)
    off=[(i,j) for i in range(m) for j in range(i+1,m)]; no=len(off)
    nx=1+m+no+1 # kappa, d(m)>=0, P off, delta
    Cs=[];Fs=[]
    for sg in(1,-1):
        C=(t+w)*np.eye(m)-sg*G; F=np.zeros((nx,m,m)); F[0]=sg*beta-w*np.diag(b.astype(float))
        for i in range(m): F[1+i,i,i]=sg
        for k,(i,j) in enumerate(off): F[1+m+k,i,j]=F[1+m+k,j,i]=1
        F[-1]=-np.eye(m); Cs.append(C);Fs.append(F)
    CC=np.array(Cs);FF=np.array(Fs)
    lin=[];linc=[]
    for i in range(m): r=np.zeros(nx); r[1+i]=1; lin.append(r); linc.append(0.)
    for k in range(nx-1):
        for sg in(1,-1): r=np.zeros(nx); r[k]=sg; lin.append(r); linc.append(50. if k==0 else 60.)
    lin=np.array(lin);linc=np.array(linc)
    x=np.zeros(nx); x[1:1+m]=.1; x[-1]=np.linalg.eigvalsh(CC+np.einsum('k,bkij->bij',x,FF)).min()-1
    mu=1.
    while mu>muend/10:
        for inner in range(15):
            B=CC+np.einsum('k,bkij->bij',x,FF); Bi=np.linalg.inv(B); l=lin@x+linc
            g=-mu*(np.einsum('bij,bkji->k',Bi,FF)+lin.T@(1/l)); g[-1]-=1
            BF=np.einsum('bij,bkjl->bkil',Bi,FF); H=mu*(np.einsum('bkij,blji->kl',BF,BF)+(lin.T/l**2)@lin)
            dx=-np.linalg.solve(H,g); dec=-g@dx; st=1.
            while st>1e-10:
                y=x+st*dx
                if (lin@y+linc).min()>0 and np.linalg.eigvalsh(CC+np.einsum('k,bkij->bij',y,FF)).min()>0: break
                st*=.5
            if st<=1e-10: break
            x=x+(st if st==1 else .9*st)*dx
            if dec/mu<1e-3: break
        mu*=.25
    return x[-1],x[0],x[1:1+m]
def scan(s,t,nw=9):
    s=np.array(s,float); beta=np.clip(np.outer(s,s)-t,0,None); np.fill_diagonal(beta,0); W=np.linalg.eigvalsh(beta)[-1]
    r=[(cert(s,t,w)[:2]) for w in np.linspace(0,1,nw)*max(s[0]*s[1]-t,W)]
    return r
if __name__=='__main__':
    np.set_printoptions(precision=4,suppress=True,linewidth=170)
    L=[((1,1,.5),.5),((1,.7,.3),.3),((1,.5,.5,.25),.25),((1,.8,.8,.64),.64),((1,.5,.8,.4),.4),((1,1,.7,.3),.3),((1,.9,.7,.5),.45),((1,.9,.7,.5),.5),((1,1,1,1),.5),((1,.8,.6,.5),.4),((1,.9,.8,.7,.6),.56),((1,.7,.7,.7,.49),.49),((1,1,.5,.5),.25),((1,1,.5,.5),.5)]
    for s,t in L:
        r=scan(s,t); print(s,t,'min delta %.2e'%min(q[0] for q in r),'deltas',np.array([q[0] for q in r]),'kap',np.round([q[1] for q in r],3),flush=True)
E
P=/TOOLS/python3; OMP_NUM_THREADS=2 timeout 110 $P -I scratch/gc.py 2>&1 | tail -40; date -u
````

### TOOL RESULT  2026-12-24T06:54:08

````
(1, 1, 0.5) 0.5 min delta -9.31e-10 deltas [-0.      0.0134  0.0225  0.0275  0.0285  0.0259  0.0201  0.0113 -0.    ] kap [  2.573   1.419   1.359   1.313   1.278   1.251   1.23    1.213 -40.16 ]
(1, 0.7, 0.3) 0.3 min delta -4.66e-10 deltas [-0.      0.02    0.0336  0.0406  0.0414  0.0367  0.0275  0.015  -0.    ] kap [  2.085   1.14    1.194   1.239   1.273   1.297   1.311   1.319 -40.175]
(1, 0.5, 0.5, 0.25) 0.25 min delta -9.17e-03 deltas [-0.     -0.0079 -0.0092 -0.008  -0.0056 -0.0024  0.5096  0.5549  0.5999] kap [  1.5     1.14    1.044   0.989   0.953   0.927 -50.    -50.    -50.   ]
(1, 0.8, 0.8, 0.64) 0.64 min delta -1.08e-02 deltas [-0.     -0.0089 -0.0108 -0.0098 -0.007  -0.0031  0.495   0.7813  0.8202] kap [  1.8     1.238   1.074   0.974   0.904   0.853 -50.    -50.    -50.   ]
(1, 0.5, 0.8, 0.4) 0.4 min delta -2.25e-02 deltas [-0.0007 -0.0137 -0.0199 -0.0225 -0.0219 -0.0186 -0.0133 -0.0063  0.6278] kap [  1.555   1.215   1.109   1.031   0.968   0.919   0.88    0.85  -50.   ]
(1, 1, 0.7, 0.3) 0.3 min delta -1.59e-03 deltas [-0.      0.0333  0.0321  0.0047 -0.0016 -0.001   1.057   1.185   1.3125] kap [  1.539   1.248   1.285   1.25    1.006   0.989 -50.    -50.    -50.   ]
(1, 0.9, 0.7, 0.5) 0.45 min delta -2.66e-02 deltas [-0.     -0.0181 -0.0263 -0.0266 -0.0211 -0.0116  0.2085  4.0683  7.928 ] kap [  2.142   1.168   1.051   0.961   0.899   0.854 -50.    -50.    -50.   ]
(1, 0.9, 0.7, 0.5) 0.5 min delta -7.16e-03 deltas [-0.      0.0191  0.002  -0.0062 -0.0072 -0.0052 -0.0014  0.9258  0.9931] kap [  1.958   1.335   1.659   1.07    1.006   0.963   0.932 -50.    -50.   ]
(1, 1, 1, 1) 0.5 min delta 6.25e-02 deltas [ 0.5     0.3125  0.125   0.0625  0.25    9.8125 19.375  28.9375 38.5   ] kap [  2.      2.      2.      0.    -44.692 -50.    -50.    -50.    -50.   ]
(1, 0.8, 0.6, 0.5) 0.4 min delta -2.02e-02 deltas [-0.     -0.0108 -0.0175 -0.0202 -0.0184 -0.013  -0.0049  1.5593  4.6963] kap [  2.068   1.136   1.079   1.007   0.939   0.888   0.85  -50.    -50.   ]
(1, 0.9, 0.8, 0.7, 0.6) 0.56 min delta -2.24e-02 deltas [-0.     -0.0169 -0.0224 -0.0201 -0.0125 -0.0011  2.7413  6.1501  9.5588] kap [  1.986   1.162   1.015   0.921   0.855   0.807 -50.    -50.    -50.   ]
(1, 0.7, 0.7, 0.7, 0.49) 0.49 min delta -1.18e-02 deltas [-0.     -0.0109 -0.0118 -0.0089 -0.0038  0.6882  0.7412  0.791   0.8393] kap [  1.7     1.166   1.022   0.938   0.882 -50.    -50.    -50.    -50.   ]
(1, 1, 0.5, 0.5) 0.25 min delta -2.10e-09 deltas [-0.    -0.    -0.    -0.    -0.    -0.    -0.     6.375 12.75 ] kap [  1.337   1.      1.      1.      1.      1.    -45.178 -50.    -50.   ]
(1, 1, 0.5, 0.5) 0.5 min delta -1.86e-09 deltas [-0.      0.0134  0.0225  0.0275  0.0285  0.0259  0.0201  0.0113 -0.    ] kap [  1.5     1.419   1.359   1.313   1.278   1.251   1.23    1.213 -40.528]
Thu Dec 24 06:54:08 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:54:30

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
07:00 GC (one global piece) FAILS already at (1,.5,.5,.25). Next: mix.py = mixture of pieces with shapes (single pairs, stars, products of level vectors) and free amplitudes.
E
cat > scratch/mix.py <<'E'
import numpy as np, sys
def solve(s,t,shapes,LEV,gapend=1e-7):
    s=np.array(s,float); m=len(s); off=[(i,j) for i in range(m) for j in range(i+1,m)]; no=len(off); sym=[(i,j) for i in range(m) for j in range(i,m)]; ns=len(sym)
    nl=len(LEV); per=ns+2+nl*(1+no); nv=len(shapes); nx=nv*per+1; exc=np.clip(np.outer(s,s)-t,0,None)
    V=lambda v,k:v*per+k; CC=[];FF=[]
    for v,B in enumerate(shapes):
        b=np.diag((np.abs(B).sum(0)>0).astype(float)); wm=min(1.,1e9)*np.linalg.eigvalsh(B)[-1] if not (B>0).sum(0).max()==(B>0).sum()//2 else B.max()
        for li,w0 in enumerate(LEV):
            w=w0*wm; kv=V(v,ns+2+li*(1+no))
            for sg in(1,-1):
                F=np.zeros((nx,m,m))
                for k,(i,j) in enumerate(sym): F[V(v,k),i,j]=F[V(v,k),j,i]=-sg
                F[V(v,ns)]+=t*np.eye(m); F[V(v,ns+1)]+=w*np.eye(m); F[kv]+=sg*B-w*b
                for k,(i,j) in enumerate(off): F[kv+1+k,i,j]=F[kv+1+k,j,i]=1
                F[-1]=-np.eye(m); CC.append(np.zeros((m,m)));FF.append(F)
    CC=np.array(CC);FF=np.array(FF); lin=[];linc=[]
    def add(r,c): lin.append(r);linc.append(c)
    for i in range(m):
        r=np.zeros(nx); r[-1]=-1
        for v in range(nv): r[V(v,sym.index((i,i)))]=-1
        add(r,s[i]**2)
    r=np.zeros(nx); r[-1]=-1
    for v in range(nv): r[V(v,ns)]=-1
    add(r,1.)
    for (i,j) in off:
        if any(B[i,j]>0 for B in shapes):
            r=np.zeros(nx); r[-1]=-1
            for v,B in enumerate(shapes): r[V(v,ns+1)]=-B[i,j]
            add(r,exc[i,j])
    for v in range(nv): r=np.zeros(nx); r[-1]=-1; r[V(v,ns+1)]=1; add(r,0.)
    for k in range(nx-1):
        for sg in(1,-1): r=np.zeros(nx); r[k]=sg; add(r,8.)
    lin=np.array(lin);linc=np.array(linc)
    A=np.zeros((no,nx)); be=np.array([s[i]*s[j] for i,j in off])
    for k,ij in enumerate(off):
        for v in range(nv): A[k,V(v,sym.index(ij))]=1
    x=np.linalg.lstsq(A,be,rcond=None)[0]; Z=np.linalg.svd(A)[2][no:].T; x[-1]=0; ev=lambda y:np.linalg.eigvalsh(CC+np.tensordot(FF,y,axes=([1],[0]))).min()
    x[-1]=min(ev(x),(lin@x+linc).min())-1; mu=1.; N=len(CC)*m+len(lin)
    while mu*N>gapend:
        for _ in range(12):
            B=CC+np.tensordot(FF,x,axes=([1],[0])); L=np.linalg.inv(np.linalg.cholesky(B)); l=lin@x+linc
            Y=np.einsum('bij,bkjl,bnl->bkin',L,FF,L,optimize=True); g=-mu*(np.einsum('bkii->k',Y)+lin.T@(1/l)); g[-1]-=1
            Yr=Y.transpose(0,2,3,1).reshape(-1,nx); H=mu*(Yr.T@Yr+(lin.T/l**2)@lin)
            gz=Z.T@g;Hz=Z.T@H@Z; dz=-np.linalg.solve(Hz,gz); dx=Z@dz; dec=-gz@dz; st=1.
            while st>1e-10 and not((lin@(x+st*dx)+linc).min()>0 and ev(x+st*dx)>0): st*=.5
            if st<=1e-10: break
            x=x+(st if st==1 else .9*st)*dx
            if dec/mu<1e-3: break
        mu*=.3
    return x[-1],[(round(x[V(v,ns)],4),round(x[V(v,ns+1)],4)) for v in range(nv)],x
def E(m,ps,ws=None):
    B=np.zeros((m,m))
    for q,(i,j) in enumerate(ps): B[i,j]=B[j,i]=1 if ws is None else ws[q]
    return B
if __name__=='__main__':
    LEV=[0,.1,.25,.5,.75,.9,1.]
    for a,c in [(.5,.5),(.8,.8),(.5,.8),(.1,.5)]:
        for nm,sh in [('pairs',[E(4,[(0,1)]),E(4,[(0,2)])]),('pairs+star',[E(4,[(0,1)]),E(4,[(0,2)]),E(4,[(0,1),(0,2)])]),('+w',[E(4,[(0,1)]),E(4,[(0,2)]),E(4,[(0,1),(0,2)]),E(4,[(0,1),(0,2)],[1,.5]),E(4,[(0,1),(0,2)],[.5,1])])]:
            d,p,x=solve([1,a,c,a*c],a*c,sh,LEV); print(a,c,nm,'delta %.2e'%d,[tuple(map(float,q)) for q in p],flush=True)
E
P=/TOOLS/python3; OMP_NUM_THREADS=4 timeout 118 $P -I scratch/mix.py 2>&1 | tail -30; date -u
````

### TOOL RESULT  2026-12-24T06:54:38

````
0.5 0.5 pairs delta -4.86e-04 [(0.5002, 0.2505), (0.5002, 0.2505)]
0.5 0.5 pairs+star delta -3.56e-04 [(0.5009, 0.2504), (0.5009, 0.2504), (-0.0014, 0.0)]
0.5 0.5 +w delta -2.32e-04 [(0.5015, 0.2502), (0.5015, 0.2502), (-0.0009, 0.0), (-0.0009, 0.0), (-0.0009, 0.0)]
0.8 0.8 pairs delta -1.13e-03 [(0.5006, 0.1611), (0.5006, 0.1611)]
0.8 0.8 pairs+star delta -8.62e-04 [(0.5011, 0.1609), (0.5011, 0.1609), (-0.0013, -0.0)]
0.8 0.8 +w delta -5.83e-04 [(0.5016, 0.1606), (0.5016, 0.1606), (-0.0009, -0.0), (-0.0009, -0.0), (-0.0009, -0.0)]
0.5 0.8 pairs delta -6.53e-04 [(0.2899, 0.1007), (0.7107, 0.4007)]
0.5 0.8 pairs+star delta -4.85e-04 [(0.2818, 0.1005), (0.7199, 0.4005), (-0.0012, 0.0)]
0.5 0.8 +w delta -3.21e-04 [(0.2761, 0.1003), (0.7266, 0.4003), (-0.0008, 0.0), (-0.0008, 0.0), (-0.0008, 0.0)]
0.1 0.5 pairs delta -6.18e-05 [(0.5047, 0.0501), (0.4954, 0.4501)]
0.1 0.5 pairs+star delta -4.39e-05 [(0.5051, 0.05), (0.4958, 0.45), (-0.0009, 0.0)]
0.1 0.5 +w delta -2.78e-05 [(0.5056, 0.05), (0.4961, 0.45), (-0.0005, 0.0), (-0.0005, 0.0), (-0.0005, 0.0)]
Thu Dec 24 06:54:38 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:55:24

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
06:56 mix.py: mixtures INFEASIBLE for k=3 (delta sum stays <0). STOP k=3.
FINAL PROOF k=K-2: Lemma 12 (sign pair), Claim: for mu in[0,1], lam=t+(1-t)mu, kap=(1-t)(1+t^2(1-mu)/(t+mu)), rho=t*lam: P=[[lam-kap mu,rho],[rho,lam]], G=[[1-kap,t],[t,t^2]], -P<=G<=P
 => SHS-lam<=kap(H_b-mu)+0 ; mu>1: kap=1-t. Lemma 13: Tr(SHS-t)_+<=(1-a)A+(a-t)Y for S=(1^p,a,t^q), chord argument, theta=(1-t)(1-a). Write into Section 7, E for k in {1,2,K-2,K-1,K}.
E
cat > scratch/k2sym.py <<'E'
import sympy as sp, numpy as np
t,m,a=sp.symbols('t mu a',positive=True)
lam=t+(1-t)*m; kap=(1-t)*(1+t**2*(1-m)/(t+m)); rho=t*lam
P=sp.Matrix([[lam-kap*m,rho],[rho,lam]]); G=sp.Matrix([[1-kap,t],[t,t**2]])
print('Y det',sp.factor((P-G).det())); print('X det',sp.factor((P+G).det())); print('Y11',sp.factor((P-G)[0,0]),'Y22',sp.factor((P-G)[1,1]),'X11',sp.factor((P+G)[0,0]),'X22',sp.factor((P+G)[1,1]))
P1=P.subs(m,1);print('mu=1',sp.simplify(P1))
num=sp.factor((P+G).det()*(t+m)); print(sp.Poly(sp.cancel(num/(t*m)),m).all_coeffs() if True else '')
E
P=/TOOLS/python3; $P -I scratch/k2sym.py
cat > scratch/k2num.py <<'E'
import numpy as np,sys,time
from scipy.optimize import minimize
src=open(sys.argv[2]).read().split("res={}")[0]; sys.argv=[sys.argv[0],sys.argv[1],'0']; exec(src)
def gen(z,d,p,q,a,t):
    N=(p+1+q)*d; A=z[:N*N].reshape(N,N)+1j*z[N*N:].reshape(N,N); H=(A+A.conj().T)/2; sl=slice(p*d,(p+1)*d)
    w,v=np.linalg.eigh(H[sl,sl]); H[sl,sl]=(v*np.minimum(w,0))@v.conj().T; H=H/max(1,np.abs(np.linalg.eigvalsh(H)).max())
    s=np.repeat([1]*p+[a]+[t]*q,d); Hb=H[:(p+1)*d,:(p+1)*d].copy(); Hb[p*d:,p*d:]=0
    s1=np.repeat([1]*p+[1]+[t]*q,d); M1=s1[:,None]*H*s1-t*np.eye(N); M1[sl,sl]-=(1-t)*(1-a)*H[sl,sl]
    return (1-a)*tp(H[:p*d,:p*d])+(a-t)*tp(Hb)-tp(s[:,None]*H*s-t*np.eye(N)), (1-t)*tp(Hb)-tp(M1)
best=[9,9]; t0=time.time();n=0
while time.time()-t0<45:
    d=int(rng.integers(1,3));p=int(rng.integers(1,4));q=int(rng.integers(0,3)); 
    if (p+1+q)*d>8: continue
    a=rng.uniform(.05,1);t=a*rng.uniform(.02,1); N=(p+1+q)*d; k=n%2
    r=minimize(lambda z:gen(z,d,p,q,a,t)[k],rng.normal(size=2*N*N)*rng.choice([.1,.5]),method='L-BFGS-B',options=dict(maxiter=40,maxfun=25*(2*N*N+1))); best[k]=min(best[k],r.fun);n+=1
print(n,best)
E
for i in 1 2 3 4; do OMP_NUM_THREADS=1 $P -I scratch/k2num.py $i scratch/vx.py & done; wait; date -u
````

### TOOL RESULT  2026-12-24T06:56:10

````
Traceback (most recent call last):
  File "/WORK/PC-7700002/scratch/k2sym.py", line 1, in <module>
    import sympy as sp, numpy as np
ModuleNotFoundError: No module named 'sympy'
423 [np.float64(3.198319661757996e-17), np.float64(-7.771561172376096e-16)]
429 [np.float64(1.2629941389374099e-17), np.float64(-3.3306690738754696e-16)]
[1]   Done                    OMP_NUM_THREADS=1 $P -I scratch/k2num.py $i scratch/vx.py
[2]   Done                    OMP_NUM_THREADS=1 $P -I scratch/k2num.py $i scratch/vx.py
438 [np.float64(8.019150971139831e-18), np.float64(-3.3306690738754696e-16)]
420 [np.float64(4.467001961176073e-19), np.float64(-5.551115123125783e-16)]
[3]-  Done                    OMP_NUM_THREADS=1 $P -I scratch/k2num.py $i scratch/vx.py
[4]+  Done                    OMP_NUM_THREADS=1 $P -I scratch/k2num.py $i scratch/vx.py
Thu Dec 24 06:56:10 UTC 2026
````

## ASSISTANT  2026-12-24T06:56:11

Both lemmas hold on about 1,700 adversarial descents. Now the symbolic part, with the system Python, which has sympy.

### TOOL CALL Bash  2026-12-24T06:56:12

````
command:
cd /WORK/PC-7700002; python3 -I scratch/k2sym.py; sed -n 1,57p out/proof.md | cut -c1-900; sed -n 60,103p out/proof.md | cut -c1-900
````

### TOOL RESULT  2026-12-24T06:56:13

````
Y det 0
X det -2*mu*t*(t - 1)**2*(t + 1)*(mu*t - mu - t)/(mu + t)
Y11 -t**2*(mu - 1)**2*(t - 1)/(mu + t) Y22 -(mu + t)*(t - 1) X11 -t*(mu**2*t**2 - mu**2*t - 2*mu - t**2 - t)/(mu + t) X22 -mu*t + mu + t**2 + t
mu=1 Matrix([[t, t], [t, 1]])
[-2*t**4 + 4*t**3 - 4*t + 2, 2*t**4 - 2*t**3 - 2*t**2 + 2*t]
# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps

## 0. Setting and results

Let $m,n\ge 2$. Let $\Phi:M_m\to M_n$ be linear, positive and trace preserving. Let $\psi\in C^m\otimes C^m$ be a unit vector with Schmidt coefficients $s_1\ge\dots\ge s_m\ge0$. Put $W=(\mathrm{id}\otimes\Phi)(\psi\psi^*)$ with eigenvalues $w_1\le w_2\le\dots\le w_{mn}$. Let $K=m(m-1)/2$, and let $R_k(s)$ be the sum of the k largest of the numbers $s_is_j$, $i<j$. For the transposition, the negative eigenvalues of W are the numbers $-s_is_j$, so $w_1+\dots+w_k=-R_k(s)$ for $k\le K$.

**Question (P).** Is $w_1+\dots+w_k\ge-R_k(s)$ for all m, n, k, $\Phi$ and $\psi$?

A map is *decomposable* if it is a sum of a completely positive map and a completely positive map composed with the transposition.

**Definition (contractive type).** Let $C_{ij}=\Phi(E_{ij})$ and $C=\sum E_{ij}\otimes C_{ij}$ be the Choi matrix of $\Phi$ (Section 1). We say that $\Phi$ is *of contractive type* if $C=C'+Q$ with $Q\ge0$, C' block positive and $C'\le(\mathrm{Tr}_BC')\otimes1$.

**Theorem E.** Let $m\ge3$ and let $\Phi$ be positive, trace preserving and of contractive type. Then $w_1+\dots+w_k\ge-R_k(s)$ for every $k\in\{1,2,K-1,K\}$ with $k\le mn$. The transposition gives equality for every s. The following maps are of contractive type:

1. every decomposable map,
2. every trace-preserving map $X\mapsto\Phi_0(AXA^*)$ (A any matrix of fitting size), where $\Phi_0:M_3\to M_3$ is a positive generalized Choi map $\Phi_0(X)_{ii}=\frac12(aX_{ii}+bX_{i+1,i+1}+cX_{i+2,i+2})$, $\Phi_0(X)_{ij}=-\frac12X_{ij}$ for $i\ne j$, with $a+b+c=2$, $0\le a\le1$, $b,c\ge0$ (indices mod 3),
3. every trace-preserving map $X\mapsto\Phi_0(AXA^*)$, where $\Phi_0=\frac1{q-1}\gamma_{q,l}$ on $M_q$, $q\ge3$, $1\le l\le q-2$, with the maps $\gamma_{q,l}(X)=(q-l)\epsilon(X)+\sum_{i=1}^l\epsilon(\sigma^iX\sigma^{i*})-X$ of Tanahashi and Tomiyama ($\epsilon$ is the diagonal part, $\sigma$ the cyclic shift, see arXiv:1706.07945, Section 5.1),
4. every trace-preserving map $X\mapsto\Phi_0(AXA^*)$, where $\Phi_0(X)=\frac1{q-2}(\mathrm{Tr}X\,1-X-UX^TU^*)$ is a Breuer-Hall map on $M_q$, q even, $q\ge4$, U unitary with $U^T=-U$.

Sums of such maps with a trace-preserving sum are also of contractive type, because the condition $C'\le(\mathrm{Tr}_BC')\otimes1$ is additive.

The class contains maps that are not decomposable, for example the Choi map (a,b,c) = (1,1,0) (Section 7).

**Theorem A.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be decomposable. Then $w_1+\dots+w_{K-1}\ge-R_{K-1}(s)$. Equality holds for the transposition, for every s.

(Theorem A is a special case of Theorem E. We keep it because its proof in Sections 4 and 5 is different and gives one operator inequality for all projectors at once.)

**Theorem B.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be any positive trace-preserving map. If $s_{m-1}>0$ put $b=s_m/s_{m-1}$ and $\delta(b)=\frac b2(\sqrt{b^2+8}-b-2)$. Then
$$w_1+\dots+w_{K-1}\ \ge\ -R_{K-1}(s)-(m-2)\,s_{m-1}^2\,\delta(b).$$
Here $0\le\delta(b)\le0.0934$ on $[0,1]$, and $\delta(0)=\delta(1)=0$. If $s_{m-1}=0$ the bound holds without the last term.

**Corollary C.** For m = 3 and every n, (P) holds for all k = 1, 2, 3 and every $\Phi$ of contractive type, in particular for every decomposable $\Phi$. For m = 3 and n = 2 it holds for every positive trace-preserving $\Phi$.

**Corollary D (states).** Let $\rho$ be a state on $C^m\otimes C^n$ and let $s_1^2\ge\dots\ge s_m^2$ be the eigenvalues of $\mathrm{Tr}_B\rho$. Then for k = 1, 2, K-1, K with $k\le mn$ the k lowest eigenvalues of the partial transpose $\rho^\Gamma$ sum to at least $-R_k(s)$. In particular t
[... 10049 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:56:14

````
command:
cd /WORK/PC-7700002; S=$(grep -n "^## 9" out/proof.md | cut -d: -f1); sed -n "$S,\$p" out/proof.md | cut -c1-1800; echo =====; wc -l out/verify.py; grep -n "^def \|^    def \|K - 1\|K-1" out/verify.py | cut -c1-170; grep -n "def claim3" -A62 out/verify.py | cut -c1-220
````

### TOOL RESULT  2026-12-24T06:56:14

````
## 9. Relation to earlier work

- Corollary 1 of arXiv:2505.15615 is Lemma 3. Its Corollary 5 gives $w_1\ge-s_1^2$. We found no statement on sums of eigenvalues in it.
- Lemma 8 of arXiv:2508.11308 gives $w_1\ge-1/2$ for unit-trace witnesses, bounds on sums of lowest eigenvalues for m = 2, and the total bound $(m-1)/2$ for m = n. These bounds do not depend on the marginal.
- arXiv:2609.06617 defines the Ky Fan k-negativity $N_k(\rho)$, minus the sum of the k lowest eigenvalues of $\rho^\Gamma$. It determines the maximum of $N_k$ over all states for every k (by convexity it is reached on pure states), and studies it at fixed purity. It notes that $N_k$ can increase under local operations and classical communication. We found no bound at fixed marginal and no treatment of general positive maps in it. In that language Corollary D says: for k = 1, 2, K-1, K, a local channel on one side of a *pure* state does not increase $N_k$. The convexity argument does not give this, because a pure-state decomposition of $\rho$ does not keep the marginal.
- arXiv:2609.34255 studies (d-1)-block-positive operators, a smaller class for d > 2. Such an operator has at most one negative eigenvalue, and the partial sums bounded there are those of the positive eigenvalues.
- arXiv:1304.6775 bounds the number of negative eigenvalues of $\rho^\Gamma$ by (m-1)(n-1).
- J. Correia, Zenodo 25362643 (17 December 2026), has a lemma on trace-one witnesses W with diagonal marginal t. It contains $\|W_{ij}\|_1\le\sqrt{t_it_j}$, the bound $\sum_{i<j}\sqrt{t_it_j}$ on the total negativity, and the bound $\sqrt{t_1t_2}$ on the modulus of the most negative eigenvalue. There t is the diagonal of the marginal in the Schmidt basis of the lowest eigenvector of W. The block bound holds in every basis, so in the eigenbasis of the marginal the first two statements give Lemma 1 and the case k = K. The third one is close to the case k = 1 but not the same: the diagonal (1/2, 1/2) of a marginal with eigenvalues 0.9 and 0.1 gives 0.5, while $s_1s_2=0.3$. We found no bound on the sum of the k lowest eigenvalues for $1<k<K$ in it.
- The cases k = 1 and k = K are not claimed as new here. Propositions 4 and 5 are included, with proofs, so that the text is self-contained. The proof of k = 1 was found by the author in earlier unpublished work.

New here: Theorem E (k = 2 and k = K-1, for a class that contains all decomposable maps, the generalized Choi maps and the Breuer-Hall maps), Lemma 8, Proposition F, Theorem A, Theorem B, Lemma 7, and the corollaries for k = 2 and k = K-1.

## 10. What stays open

1. $2<k<K-1$ for $m\ge4$, also for decomposable maps. The first open cases are m = 4, k = 3 and k = 4. The argument of Section 5 is additive in the pieces of C. A linear-programming experiment suggests that a bound that is additive in this way does not exist for s = (1,1,0.6,0.6) and the threshold 0.6. This is an observation, not a proof. (The proof of Theorem E is not additive in this sense.) Numerically (P) seems to hold here too: in a local search over decomposable maps with m = 4, 5 and k = 2, 3, 4 (`src/local_search_decomposable.py`, six settings, about 34,000 runs) no run went below $-R_k(s)$. A possible route to all k is the following statement, which we can not prove.

   **(LC)** Let H be a Hermitian operator on $C^m\otimes C^n$ with $-1\le H\le1$ and $H_{ii}\le0$ for all i, let $S=\mathrm{diag}(s_1,\dots,s_m)\ge0$ and $t>0$. Then $\mathrm{Tr}\,((S\otimes1)H(S\otimes1)-t)_+\le\sum_{i<j}\|H_{ij}\|_1\,(s_is_j-t)_+$.

   (LC) would give (P) for all $k\le K$ and all maps of contractive type. Indeed by Lemma 10 we may take $C\le1$ and put $H=-C$. Then $H_{ii}=-C_{ii}\le0$ and $\|H_{ij}\|_1\le1$ by Lemma 1. Let t be the k-th largest product $s_is_j$, and assume $t>0$ (the case t = 0 follows by continuity in s). Then $F_k(s)\le kt+\mathrm{Tr}\,(-W-t)_+\le kt+\sum_{i<j}(s_is_j-t)_+=R_k(s)$. In a numerical search (`src/linear_inequality_search.py`, $m\le4$) the ratio of the two sides
[... 9459 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:57:01

````
command:
cd /WORK/PC-7700002; cp -r out scratch/out_backup2; cat > scratch/edit4.py <<'E'
p='out/proof.md'; t=open(p).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
rep("for every $k\\in\\{1,2,K-1,K\\}$ with $k\\le mn$. The transposition","for every $k\\in\\{1,2,K-2,K-1,K\\}$ with $k\\le mn$. For m = 4 these are all k except k = 3. The transposition")
rep("Then for k = 1, 2, K-1, K with $k\\le mn$ the k lowest","Then for k = 1, 2, K-2, K-1, K with $1\\le k\\le mn$ the k lowest")
rep("For m = 3 the four values are all k.","For m = 3 these values are all k.")
rep("(P) for $2<k<K-1$ when $m\\ge4$ (also for decomposable maps)","(P) for $2<k<K-2$ when $m\\ge4$ (also for decomposable maps)")
rep("In that language Corollary D says: for k = 1, 2, K-1, K,","In that language Corollary D says: for k = 1, 2, K-2, K-1, K,")
rep("*Remark (why k = 2 and K-1).*",r"""*k = K-2.* For m = 3 this is k = 1. Let $m\ge4$. We need two more lemmas. For a real symmetric r x r matrix G and an operator $H=(H_{ij})$ with r x r blocks let $G\circ H=(G_{ij}H_{ij})$. The block sizes may differ.

**Lemma 12 (sign pair).** Let P, G be real symmetric r x r matrices with $-P\le G\le P$, and let H be Hermitian with $-1\le H\le1$. Then $G\circ H\le\mathrm{diag}(P_{11},\dots,P_{rr})\otimes1$ (the block i of the right side is $P_{ii}1$).

*Proof.* Put $X=(P+G)/2\ge0$ and $Y=(P-G)/2\ge0$, so $G=X-Y$, $P=X+Y$. If $X\ge0$ and $Z\ge0$ then $X\circ Z\ge0$, because $X=\sum_axi_axi_a^T$ gives $X\circ Z=\sum_aD_aZD_a$ with $D_a=\mathrm{diag}(xi_a)$ blockwise. So $0\le X\circ(1-H)+Y\circ(1+H)=\mathrm{diag}(P)-G\circ H$. QED

**Lemma 13 (three levels).** Let $p,q\ge0$, $p\ge1$, and let H be a Hermitian operator on $C^{p+1+q}\otimes C^n$ with $-1\le H\le1$ and $H_{p+1,p+1}\le0$. Let $0<t\le a\le1$ and $S=\mathrm{diag}(1,\dots,1,a,t,\dots,t)$ with p ones and q entries t. Let $H_\alpha$ be the compression of H to the first p blocks, and let H' be the compression to the first p+1 blocks with the block (p+1,p+1) replaced by 0. Then
$$\mathrm{Tr}\,((S\otimes1)H(S\otimes1)-t)_+\le(1-a)\,\mathrm{Tr}\,(H_\alpha)_++(a-t)\,\mathrm{Tr}\,(H')_+ .$$

*Proof.* If t = 1 the left side is 0. Let t < 1. We write S for $S\otimes1$.

*Step 1 (comparison).* Let $S_*=\mathrm{diag}(1\text{ on }\beta,\ t\text{ on }\gamma)$, where the blocks are divided into two groups $\beta,\gamma$, and let $H_\beta$ be the compression of H to $\beta$. For $\mu\ge0$ put $\lambda=t+(1-t)\mu$. We claim that there is $\kappa=\kappa(\mu)\ge1-t$ with
$$S_*HS_*-\lambda\ \le\ \kappa\,(H_\beta-\mu)\oplus0.\qquad(3a)$$
Let first $0\le\mu\le1$. Put
$$\kappa=(1-t)\Big(1+\frac{t^2(1-\mu)}{t+\mu}\Big),\quad G=\begin{pmatrix}1-\kappa&t\\t&t^2\end{pmatrix},\quad P=\begin{pmatrix}\lambda-\kappa\mu&t\lambda\\t\lambda&\lambda\end{pmatrix}.$$
Direct computation gives
$$(P-G)_{11}=\frac{t^2(1-t)(1-\mu)^2}{t+\mu},\quad(P-G)_{22}=(1-t)(t+\mu),\quad\det(P-G)=0,$$
$$(P+G)_{11}=\frac{t\,(t+t^2+2\mu+t(1-t)\mu^2)}{t+\mu},\quad(P+G)_{22}=t+t^2+(1-t)\mu,\quad\det(P+G)=\frac{2\mu t(1-t)^2(1+t)\,(t+\mu-t\mu)}{t+\mu}.$$
All these numbers are nonnegative, so $-P\le G\le P$. Lemma 12 for the two groups gives $S_*HS_*-\kappa(H_\beta\oplus0)=G\circ H\le(\lambda-\kappa\mu)1\oplus\lambda1$. This is (3a). For $\mu>1$ take $\kappa=1-t$. The case $\mu=1$, where $\lambda=1$ and $\kappa=1-t$, says $S_*HS_*\le(1-t)(H_\beta\oplus0)+(t\oplus1)$. Since $\lambda-(1-t)\mu=t$ and $\lambda\ge1$, (3a) follows.

*Step 2 (counting).* Let $B\ge0$ act on $\beta$ with $\theta B$, $0\le\theta\le1-t$. By (3a) and $\theta\le\kappa$, $S_*HS_*+\theta B-\lambda\le\kappa(H_\beta+B-\mu)\oplus0$. So for every $\mu\ge0$ the number of eigenvalues of $S_*HS_*+\theta B$ above $\lambda=t+(1-t)\mu$ is at most the number of eigenvalues of $H_\beta+B$ above $\mu$. For a Hermitian Z, $\mathrm{Tr}\,(Z-t)_+=\int_t^\infty\#\{\text{eigenvalues}>\lambda\}\,d\lambda$. With $d\lambda=(1-t)\,d\mu$ we get
$$\mathrm{Tr}\,(S_*HS_*+\theta B-t)_+\le(1-t)\,\mathrm{Tr}\,(H_\beta+B)_+.\qquad(3b)$$

*Step 3 (interpolation in a).* Let $S_0=\mathrm{diag}(1^p,t,t^q)$, $S_1=\mathrm{diag}(1^p,1,t^q)$ and $\eta=(a-t)/(1-t)\in[0,1]$, so $a=(1-\eta)t+\eta$. Let N be the operator with the block $-H_{p+1,p+1}\ge0$ at (p+1,p+1) and 0 elsewhere. All blocks of SHS except (p+1,p+1) are affine functions of a. For the exceptional block we use $(1-\eta)t^2+\eta-a^2=(a-t)(1-a)$. So
$$SHS=(1-\eta)\,S_0HS_0+\eta\,\big(S_1HS_1+\theta N\big),\qquad\theta=(1-t)(1-a)\in[0,1-t].$$
Let $\Pi$ be the spectral projector of SHS for the eigenvalues above t. Then
$$\mathrm{Tr}\,(SHS-t)_+=(1-\eta)\,\mathrm{Tr}\,\Pi(S_0HS_0-t)+\eta\,\mathrm{Tr}\,\Pi(S_1HS_1+\theta N-t)\le(1-\eta)(1-t)\,\mathrm{Tr}\,(H_\alpha)_++\eta(1-t)\,\mathrm{Tr}\,(H')_+.$$
Here we used (3b) for $S_0$ ($\beta$ = the first p blocks, B = 0) and for $S_1$ ($\beta$ = the first p+1 blocks, B = N, $H_\beta+N=H'$). Since $(1-\eta)(1-t)=1-a$ and $\eta(1-t)=a-t$, this is the claim. QED

*Proof for k = K-2.* The two smallest products are $s_{m-1}s_m$ and $s_{m-2}s_m$. Let E be the set of all pairs except these two. Then $R_{K-2}(s)=R_E(s)$. The indices 1,...,m-3 lie in no missing pair. Lemma 6 lowers $s_1,\dots,s_{m-3}$ to the value $s_{m-2}$. If $s_{m-2}=0$ the final vector is 0 and there is nothing to show. Otherwise, by homogeneity, it is enough to treat $s=(1,\dots,1,a,t)$ with p = m-2 ones and $0\le t\le a\le1$. By continuity we may assume $t>0$. Put $H=-C$. Then $-1\le H\le1$ and $H_{ii}=-C_{ii}\le0$. For the projector $\Pi$ on the positive part of $H_\alpha$, $\mathrm{Tr}\,(H_\alpha)_+=-\mathrm{Tr}\,\Pi C\le K_p$ by Proposition 4 with $s=(1^p,0,0)$. For the projector $\Pi'$ on the positive part of H', formula (1) without the term $M_{p+1,p+1}$ and Lemma 1 give $\mathrm{Tr}\,(H')_+\le\sum_{i<j\le p+1}x_{ij}\le K_p+p$. For every projector P of rank k, $-\mathrm{Tr}\,PW=kt+\mathrm{Tr}\,P(SHS-t)\le kt+\mathrm{Tr}\,(SHS-t)_+$. So Lemma 13 gives
$$F_k(s)\le kt+(1-a)K_p+(a-t)(K_p+p)=K_p+pa+(k-K_p-p)\,t .$$
For k = K-2 and p = m-2 we have $K=K_p+2p+1$, so $k-K_p-p=p-1=m-3$. The right side is $K_p+(m-2)a+(m-3)t=R_E(s)$. QED

*Remark (which k are reached).*""".replace("$X=\\sum_axi_axi_a^T$","$X=\\sum_a\\xi_a\\xi_a^T$").replace("\\mathrm{diag}(xi_a)","\\mathrm{diag}(\\xi_a)"))
i=t.index("*Remark (which k are reached).*"); j=t.index("*Remark (Corollary D for k = 2).*")
t=t[:i]+"*Remark (which k are reached).* For k = 2 and k = K-1 every s can be moved to a two-level vector, and for k = K-2 to a vector $(1^p,a,t)$ whose last entry is the threshold (the k-th largest product). For $2<k<K-2$ we do not know a reduction of this kind. For k = 3 the hard vectors are $(1,a,c,ac,\\dots,ac)$.\n\n"+t[j:]
rep("Theorem E (k = 2 and k = K-1, for a class","Theorem E (k = 2, k = K-2 and k = K-1, for a class")
rep("Breuer-Hall maps), Lemma 8,","Breuer-Hall maps), Lemmas 8 and 13,"); rep("the corollaries for k = 2 and k = K-1.","the corollaries for k = 2, K-2 and K-1.")
rep("1. $2<k<K-1$ for $m\\ge4$, also for decomposable maps. The first open cases are m = 4, k = 3 and k = 4.","1. $2<k<K-2$ for $m\\ge4$, also for decomposable maps. The first open case is m = 4, k = 3, where it is enough to treat s = (1,a,c,ac) with the bound a+c+ac.")
rep("In general it is open here.","Lemma 13 with the triangle inequality proves (LC) for $S=\\mathrm{diag}(1,\\dots,1,a,t,\\dots,t)$ with $t\\le a\\le1$. In general it is open here. For s = (1,a,c,ac) and t = ac we looked for a decomposition of $ss^T$ into pieces that are compared with single blocks by Lemma 12, as in the proof of Lemma 13. A small semidefinite program found no such decomposition. This is a numerical observation about this method and not a sign that (LC) fails.")
open(p,'w').write(t)
v=open('out/verify.py').read()
def rv(a,b,n=None):
    global v
    assert v.count(a)>=1,a; v=v.replace(a,b)
rv("    # examples: C0 <= 1 and tau0 = 1, exact","""    # Lemma 13, step 1: -P <= G <= P by exact factorisations, and the interpolation identity
    T, U, A = sp.symbols('T U A', positive=True); L = T + (1 - T) * U; ka = (1 - T) * (1 + T**2 * (1 - U) / (T + U)); y = lambda e: sp.cancel(sp.together(e)) == 0
    P_ = sp.Matrix([[L - ka * U, T * L], [T * L, L]]); G_ = sp.Matrix([[1 - ka, T], [T, T**2]]); Ym, Xp = P_ - G_, P_ + G_
    good &= y(Ym[0, 0] - T**2 * (1 - T) * (1 - U)**2 / (T + U)) and y(Ym[1, 1] - (1 - T) * (T + U)) and y(Ym.det()) and y(Xp[1, 1] - T - T**2 - (1 - T) * U)
    good &= y(Xp[0, 0] - T * (T + T**2 + 2 * U + T * (1 - T) * U**2) / (T + U)) and y(Xp.det() - 2 * U * T * (1 - T)**2 * (1 + T) * (T + U - T * U) / (T + U))
    et = (A - T) / (1 - T); good &= y((1 - et) * T**2 + et - A**2 - et * (1 - T) * (1 - A)) and y(P_[0, 0].subs(U, 1) - T)
    # examples: C0 <= 1 and tau0 = 1, exact""")
rv("(1, 2, K - 1, K) if k <= m * n))\n    for t_ in range(1200)","(1, 2, K - 2, K - 1, K) if 1 <= k <= m * n))\n    for t_ in range(1200)")
rv("    return good and nd and max(worst, top, lem) < TOL,","""    pos = lambda M: np.clip(np.linalg.eigvalsh(M), 0, None).sum(); l13 = -9.
    for t_ in range(3000):                             # Lemma 13 on random contractions (reflections and general ones) with H_(p+1,p+1) <= 0
        p, q, n = int(rng.integers(1, 4)), int(rng.integers(0, 3)), int(rng.integers(1, 4)); N = (p + 1 + q) * n; H = cg(N, N); H = H + H.conj().T; ew, ev = np.linalg.eigh(H)
        if t_ % 2: H = (ev * np.where(rng.random(N) < rng.random(), 1., -1.)) @ ev.conj().T
        sl = slice(p * n, (p + 1) * n); ew, ev = np.linalg.eigh(H[sl, sl]); H[sl, sl] = (ev * np.minimum(ew, 0)) @ ev.conj().T; H = H / np.abs(np.linalg.eigvalsh(H)).max()
        a_ = rng.random(); th = a_ * rng.random(); sv = np.repeat([1.] * p + [a_] + [th] * q, n); Hp = H[:(p + 1) * n, :(p + 1) * n].copy(); Hp[p * n:, p * n:] = 0
        l13 = max(l13, pos(sv[:, None] * H * sv - th * np.eye(N)) - (1 - a_) * pos(H[:p * n, :p * n]) - (a_ - th) * pos(Hp))
    return good and nd and max(worst, top, lem, l13) < TOL,""")
rv("Lemma 8 algebra and the examples","algebra of Lemmas 8 and 13 and the examples"); rv("k in (1,2,K-1,K)","k in (1,2,K-2,K-1,K)"); rv("Lemma 8 excess {lem:.1e}","Lemma 8 excess {lem:.1e}, Lemma 13 excess {l13:.1e}")
rv("else (1, 2, K - 1, K))))","else (1, 2, K - 2, K - 1, K))))"); rv("CLAIM 3: Theorem E, k = 1, 2, K-1, K","CLAIM 3: Theorem E, k = 1, 2, K-2, K-1, K")
open('out/verify.py','w').write(v)
E
python3 scratch/edit4.py && grep -n "^cg\|def cg\|cg =" out/verify.py | head; cd out && time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-420 check_output.txt; grep -n "K-1, K\|(3a)\|(3)" proof.md | cut -c1-160
````

### TOOL RESULT  2026-12-24T06:57:09

````
10:cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)

real	0m8.104s
user	0m7.794s
sys	0m0.304s
exit 0
CLAIM 1: PASS k=1, k=K and the reduction step on 700 positive maps: largest excess 0.0e+00, least product value 2.4e-04
CLAIM 2: PASS exact identities hold, least eigenvalue of W+b tau x 1+(1-b)A0 is -5.9e-16, trace formula error 1.4e-13. Theorem A: 1600 decomposable maps, largest excess over R_(K-1) -1.3e-07, equality for the transposition exact
CLAIM 3: PASS algebra of Lemmas 8 and 13 and the examples (Choi, Tanahashi-Tomiyama, Breuer-Hall) exact, Choi map not decomposable (exact), 2400 maps of contractive type, k in (1,2,K-2,K-1,K): largest excess -9.0e-08, Lemma 8 excess -3.2e-04, Lemma 13 excess 4.7e-15
CLAIM 4: PASS algebra exact, 0<=delta<=0.0934, 1500 filtered Choi-type and Breuer-Hall maps, largest excess -6.4e-04 (largest F/R seen 0.9972)
CLAIM 5: PASS Proposition F algebra exact, (E1) least margin on 600 maps 2.1e-06. m=3, all k: 1500 maps of contractive type, excess -1.1e-07. 1500 states: excess 4.0e-15, qutrit-qubit negativity excess 4.7e-16
CLAIM 6: PASS smaller constant True, non-positive map True, missing A0 True, damaged block True, norm above 1 True (True = detected)
ALL CLAIMS PASS, 8 s, numpy 2.3.4, sympy 1.14.0
34:**Corollary D (states).** Let $\rho$ be a state on $C^m\otimes C^n$ and let $s_1^2\ge\dots\ge s_m^2$ be the eigenvalues of $\mathrm{Tr}_B\rho$. Then for k = 
114:$$\langle\varphi|W+b\,\tau\otimes1|\varphi\rangle=2\|S_+(\zeta+bz)\|^2-(1-b)\|\zeta\|^2+b(1-b)\|z\|^2.\qquad(3)$$
122:Then $\|\zeta\|^2-\langle\varphi|A|\varphi\rangle=\|x\|^2+\|\zeta_1\|^2$. The vector $\zeta+bz$ has the components $\zeta_0+b\,u\otimes c$ in $\mathcal E\ot
242:$$S_*HS_*-\lambda\ \le\ \kappa\,(H_\beta-\mu)\oplus0.\qquad(3a)$$
248:All these numbers are nonnegative, so $-P\le G\le P$. Lemma 12 for the two groups gives $S_*HS_*-\kappa(H_\beta\oplus0)=G\circ H\le(\lambda-\kappa\mu)1\oplu
250:*Step 2 (counting).* Let $B\ge0$ act on $\beta$ with $\theta B$, $0\le\theta\le1-t$. By (3a) and $\theta\le\kappa$, $S_*HS_*+\theta B-\lambda\le\kappa(H_\be
294:- arXiv:2609.06617 defines the Ky Fan k-negativity $N_k(\rho)$, minus the sum of the k lowest eigenvalues of $\rho^\Gamma$. It determines the maximum of $N_
````

### TOOL CALL Bash  2026-12-24T06:57:33

````
command:
cd /WORK/PC-7700002; date -u; cp scratch/mix.py out/src/pair_certificate_sdp.py; (cd out/src && OMP_NUM_THREADS=3 timeout 115 /TOOLS/python3 -I pair_certificate_sdp.py > ../runs/pair_certificate_sdp.log 2>&1); wc -l out/runs/pair_certificate_sdp.log
sed -i '1i # Small semidefinite program for s = (1,a,c,ac), threshold t = ac: can ss^T be split into pieces, each compared by a sign pair (Lemma 12)\n# with a multiple of single off-diagonal blocks at every level? delta < 0 (up to about 1e-7) means no such split was found. An observation, not a proof.\n# Usage: python3 -I pair_certificate_sdp.py' out/src/pair_certificate_sdp.py
cat > scratch/edit5.py <<'E'
import json
v=open('out/verify.py').read(); i=v.index("def claim6"); print(v[i:i+2300])
def f(p,reps):
    t=open(p).read()
    for a,b in reps:
        assert a in t,(p,a); t=t.replace(a,b)
    open(p,'w').write(t)
f('out/proof.md',[("A small semidefinite program found no such decomposition.","A small semidefinite program (`src/pair_certificate_sdp.py`) found no such decomposition.")])
f('out/README.md',[("for k = 1, 2, K-1, K and all m, n for every","for k = 1, 2, K-2, K-1, K and all m, n for every"),("For m = 3 these are all k. For general","For m = 3 these are all k, and for m = 4 all k except 3. For general"),("The range 2 < k < K-1 for m >= 4 stays open.","The range 2 < k < K-2 for m >= 4 stays open."),
("Then (P) holds for k = 1, 2, K-1, K. In","Then (P) holds for k = 1, 2, K-2, K-1, K. In"),("sum to at least -R_k for k = 1, 2, K-1, K.","sum to at least -R_k for k = 1, 2, K-2, K-1, K."),
("- 2 < k < K-1 for m >= 4, also for decomposable maps. The first cases are m = 4, k = 3 and k = 4.","- 2 < k < K-2 for m >= 4, also for decomposable maps. The first open case is m = 4, k = 3."),
("Logs are `runs/local","`src/pair_certificate_sdp.py` shows that the method used for k = K-2 does not reach k = 3 directly. Logs are `runs/local"),("`runs/linear_inequality.log`.","`runs/linear_inequality.log`, `runs/pair_certificate_sdp.log`.")])
f('out/log.md',[("- 2026-12-24 06:38 public","""- 2026-12-24 06:38 public"""),("web searches repeated, no overlap found","""web searches repeated, no overlap found
- 2026-12-24 06:44 idea for three levels (1,..,1,a,t): the operator is affine in a except for one block of known sign, so a chord argument reduces it to two levels
- 2026-12-24 06:49 a split for k = 3 passed random tests but is false: a cycle of four blocks with one negative sign is a counterexample to one of its two parts
- 2026-12-24 06:55 k = 3: a small semidefinite program finds no split into pieces that the method can treat. Dead end for this method
- 2026-12-24 06:56 proof for k = K-2 and all m complete (Lemmas 12 and 13), algebra checked symbolically, about 1,700 adversarial descents without violation. Checker extended""")])
R=json.load(open('out/summary.json'))
R['title']="Transposition is extremal for k = 1, 2, K-2, K-1, K lowest eigenvalues (all decomposable, Choi-type maps)"
R['open_part']="Whether the k lowest eigenvalues of (id x Phi)(psi psi*) always sum to at least minus the k largest products of Schmidt coefficients. This addresses k = 2, K-2 and K-1 with K = m(m-1)/2 for all m, that is all k for m = 3 and all k except 3 for m = 4."
r=R['result']; 
for a,b in [("For k = 1, 2, K-1, K (with $k \\le mn$)","For k = 1, 2, K-2, K-1, K (with $k \\le mn$)"),("obeys the bounds for k = 1, 2, K-1, K.","obeys the bounds for k = 1, 2, K-2, K-1, K."),("For m = 3 this answers the question for all k and n on this class.","On this class this answers the question for m = 3 and all k, and for m = 4 and all k except 3. The range 2 < k < K-2 stays open.")]:
    assert a in r,a; r=r.replace(a,b)
R['result']=r
n=R['notes']; n[0]="Method: the Choi matrix of a co-positive trace-preserving map is a contraction. k = 2 and k = K-1 reduce to two-level s, where a 2 x 2 compression argument is exact (Lemma 8). k = K-2 reduces to s = (1,..,1,a,t), where a comparison by Schur products and a chord argument in a are exact (Lemmas 12, 13). Theorem B uses W + Tr_B(W) x 1 >= 0 on a rescaled operator."
n[2]=n[2].replace("2 < k < K-1","2 < k < K-2"); n[3]=n[3].replace("for k = 2 and k = K-1,","for k = 2, K-2 and K-1,")
json.dump(R,open('out/summary.json','w'),indent=1); print(len(R['title'])); print(r); print(n[2],n[3])
E
python3 scratch/edit5.py; tail -3 out/runs/pair_certificate_sdp.log; grep -n "K-1" out/README.md out/summary.json out/proof.md | grep -v "K-2" | cut -c1-170
````

### TOOL RESULT  2026-12-24T06:57:41

````
Thu Dec 24 06:57:33 UTC 2026
12 out/runs/pair_certificate_sdp.log
def claim6():
    m = 3; s = np.array([.7, .6, .387298]); flip = from_vectors(np.eye(3)[None].astype(complex), np.zeros((0, 3, 3)))
    c1 = -eigs(flip, s)[:2].sum() > .999 * R(s, 2) + 1e-6                             # constant below 1 fails
    bad = 2 * flip - np.einsum('ij,pq->ipjq', np.eye(3), np.eye(3)) / 3               # trace preserving, not positive
    c2 = np.allclose(tau_of(bad), np.eye(3)) and block_positive_sample(bad) < -.1 and -eigs(bad, s)[:2].sum() > R(s, 2) + delta(s[2] / s[1]) * s[1] ** 2 + .1
    b = .5; sb = np.array([1, 1, b]); M = np.einsum('i,ipjq,j->ipjq', sb, flip, sb).reshape(9, 9) + b * np.eye(9)
    A, _ = A0_of(np.eye(3).astype(complex)); A = A.reshape(9, 9)
    c3 = np.linalg.eigvalsh(M)[0] < -.4 and np.linalg.eigvalsh(M + .9 * (1 - b) * A)[0] < -.01 and np.linalg.eigvalsh(M + (1 - b) * A)[0] > -TOL
    C = flip.copy(); C[2, :, 2, :] = 0                                               # one diagonal block removed: k=1 bound can fail
    c4 = block_positive_sample(C) < -.01
    c5 = np.linalg.eigvalsh(np.array([[0, 1.5 * b], [1.5 * b, 0]]))[-1] > b + .1             # Lemma 8 needs C <= 1: compression of norm 1.5
    return c1 and c2 and c3 and c4 and c5, f"smaller constant {c1}, non-positive map {c2}, missing A0 {c3}, damaged block {c4}, norm above 1 {c5} (True = detected)"

def claim2A():
    (o1, t1), (o2, t2) = claim2(), theoremA(); return o1 and o2, t1 + '. Theorem A: ' + t2
for n, f in enumerate((claim1, claim2A, claim3, claim4, claim5, claim6), 1): report(n, *f())
print(f"{'ALL CLAIMS PASS' if ok_all else 'SOME CLAIM FAILED'}, {time.time() - T0:.0f} s, numpy {np.__version__}, sympy {sp.__version__}")
sys.exit(0 if ok_all else 1)

105
Let Phi: M_m -> M_n be positive and trace preserving, psi a pure state with Schmidt coefficients $s_1 \ge ... \ge s_m$, $m \ge 3$, $W = (id \otimes Phi)(psi psi^*)$, $K = m(m-1)/2$, and $R_k$ the sum of the k largest products $s_i s_j$ with $i<j$. For k = 1, 2, K-2, K-1, K (with $k \le mn$) and every decomposable Phi, the k lowest eigenvalues of W sum to at least $-R_k$, and the transposition gives equality for every psi. In particular the two lowest eigenvalues sum to at least $-s_1(s_2+s_3)$ for all m and n. The same holds for every Phi whose Choi matrix is C' + Q with $Q \ge 0$, C' block positive and $C' \le Tr_B(C') \otimes 1$. This class contains non-decomposable maps: generalized Choi maps, the Tanahashi-Tomiyama maps and Breuer-Hall maps, composed with any $X \mapsto A X A^*$. On this class this answers the question for m = 3 and all k, and for m = 4 and all k except 3. The range 2 < k < K-2 stays open. For every positive Phi the bound for k = K-1 holds up to an extra term $(m-2) s_{m-1}^2 d(b)$ with $b = s_m/s_{m-1}$ and $0 \le d(b) \le 0.0934$, and for m = 3 the exact bound is reduced to one inequality for two orthonormal vectors, which is not proved in general. As a corollary, the partial transpose of any state whose first marginal has eigenvalues $s_i^2$ obeys the bounds for k = 1, 2, K-2, K-1, K.
Open: 2 < k < K-2 for m >= 4 (also for decomposable maps), and the exact constant for positive maps outside the class. An inequality that would settle all k for the class is stated and supported by numerics only. Closest earlier result: arXiv:2609.06617 gives the maximum over all states of minus the sum of the k lowest eigenvalues of the partial transpose. New here: bounds at fixed marginal, sharp for every marginal, for k = 2, K-2 and K-1, and the extension to positive maps.
0.1 0.5 pairs delta -6.18e-05 [(0.5047, 0.0501), (0.4954, 0.4501)]
0.1 0.5 pairs+star delta -4.39e-05 [(0.5051, 0.05), (0.4958, 0.45), (-0.0009, 0.0)]
0.1 0.5 +w delta -2.78e-05 [(0.5056, 0.05), (0.4961, 0.45), (-0.0005, 0.0), (-0.0005, 0.0), (-0.0005, 0.0)]
out/README.md:10:2. Operator inequality for a completely co-positive piece (Lemma 7, exact algebra), and Theorem A: for m >= 3 and every decomposable Phi, w_1 + ... +
[... 2517 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T06:58:51

````
command:
cd /WORK/PC-7700002; date -u; cat >> notes.md <<'E'
07:02 Theorem G (k=3, all m>=4): interpolate twice (a then c): Tr(SHS-t)_+ <= (a-t)+(c-t)+(a-t)(c-t)/(1-t), so F_3 <= R_3 + E, E=s1^2 ac(1-a)(1-c)/(1-ac) <= (5sqrt5-11)/2 s1^2. Written into proof.md Section 7 end.
E
cat > scratch/edit6.py <<'E'
import json
p='out/proof.md'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
rep("**Theorem A.** Let $m\\ge3$",r"""**Theorem G (k = 3 up to a small term).** Let $m\ge4$ and let $\Phi$ be positive, trace preserving and of contractive type. Then $w_1+w_2+w_3\ge-R_3(s)-E(s)$, where E(s) = 0 if $s_3=0$, and otherwise with $\sigma=\min(s_1,s_2s_3/s_4)$ (and $\sigma=s_1$ if $s_4=0$)
$$E(s)=\frac{s_2s_3(\sigma-s_2)(\sigma-s_3)}{\sigma^2-s_2s_3}\quad(\text{and }E(s)=0\text{ if }\sigma^2=s_2s_3).$$
We have $0\le E(s)\le\frac{5\sqrt5-11}2\,\sigma^2\le0.0902\,s_1^2$, and E(s) = 0 if $s_1=s_2$ or $s_3=s_4$.

**Theorem A.** Let $m\ge3$""")
rep("What is *not* proved: (P) for $2<k<K-2$ when $m\\ge4$ (also for decomposable maps)","What is *not* proved: (P) with the exact constant for $2<k<K-2$ when $m\\ge4$ (also for decomposable maps)")
rep("*Remark (which k are reached).*",r"""**Proof of Theorem G.** As before let C be block positive with $\tau=1$ and $-1\le C\le1$, and put $H=-C$. Note $R_3(s)=s_1s_2+s_1s_3+\max(s_1s_4,s_2s_3)$. If $s_3=0$ then $R_3(s)=s_1s_2$ and Proposition 4 gives the claim. Let $s_3>0$.

*Step 1 (reduction to $\sigma(1,a,c,ac,\dots,ac)$).* We use the raising argument from Step 1 of the case k = 2: if $s\le s'$ entrywise then $F_3(s)\le\max(0,F_1(s'),F_2(s'),F_3(s'))$. In both cases below s' has the same first three entries as s and an ordered set of entries, so $F_1(s'),F_2(s')\le s_1s_2+s_1s_3\le R_3(s)$ by the cases k = 1, 2.

Case $s_1s_4<s_2s_3$ (then $\sigma=s_1$). Raise $s_4,\dots,s_m$ to $s_2s_3/s_1\le s_3$. Then $R_3$ does not change, and $s'=s_1(1,a,c,ac,\dots,ac)$ with $a=s_2/s_1$, $c=s_3/s_1$.

Case $s_1s_4\ge s_2s_3$. Then $s_4>0$ and $\sigma=s_2s_3/s_4$, $s_2\le\sigma\le s_1$. Raise $s_5,\dots,s_m$ to $s_4$, which does not change $R_3=s_1(s_2+s_3+s_4)$. Then lower $s_1$ to $\sigma$ and call the result s''. By (1) for the same P and $M_{11}\ge0$, $F_3(s')-F_3(s'')\le(s_1-\sigma)\big[s_2x_{12}+s_3x_{13}+s_4\sum_{j\ge4}x_{1j}\big]$. The bracket equals $(s_2-s_3)x_{12}+(s_3-s_4)(x_{12}+x_{13})+s_4\sum_{j\ge2}x_{1j}$. By Lemma 1 and Lemma 9 it is at most $(s_2-s_3)+2(s_3-s_4)+3s_4=s_2+s_3+s_4$. So $F_3(s')-R_3(s')\le F_3(s'')-R_3(s'')$, where $R_3(s'')=\sigma(s_2+s_3+s_4)$. Moreover $s''=\sigma(1,a,c,ac,\dots,ac)$ with $a=s_2/\sigma=s_4/s_3$ and $c=s_3/\sigma=s_4/s_2$.

By homogeneity it remains to show for $s=(1,a,c,t,\dots,t)$, $t=ac$, $0<c\le a\le1$,
$$F_3(s)\le a+c+t+\frac{(a-t)(c-t)}{1-t}\quad(t<1),\qquad F_3(s)\le3\quad(t=1).$$
Indeed $(a-t)(c-t)=ac(1-a)(1-c)$, and $\sigma^2ac(1-a)(1-c)/(1-ac)=E(s)$. The case t = 1 follows from $W=C\geq -1$.

*Step 2 (two interpolations).* Let $t<1$ and $\eta=(a-t)/(1-t)$, $\eta'=(c-t)/(1-t)$, both in [0,1]. Let $N_2,N_3\ge0$ be the operators with the single diagonal block $-H_{22}$, $-H_{33}$. For fixed c and t all blocks of SHS except (2,2) are affine in a. As in Step 3 of Lemma 13, with $\theta=(1-t)(1-a)$,
$$SHS=(1-\eta)S_0HS_0+\eta(S_1HS_1+\theta N_2),\quad S_0=\mathrm{diag}(1,t,c,t,\dots,t),\ S_1=\mathrm{diag}(1,1,c,t,\dots,t).$$
In the same way we interpolate in c, with $\theta'=(1-t)(1-c)$:
$$S_1HS_1+\theta N_2=(1-\eta')\big(S_{10}HS_{10}+\theta N_2\big)+\eta'\big(S_{11}HS_{11}+\theta N_2+\theta'N_3\big),$$
with $S_{10}=\mathrm{diag}(1,1,t,t,\dots,t)$ and $S_{11}=\mathrm{diag}(1,1,1,t,\dots,t)$. Step 2 of Lemma 13 holds with $\theta B$ replaced by any operator B' with $0\le B'\le(1-t)B$, by the same argument. So with $H'_{12}$, $H'_{123}$ the compressions of H to the blocks 1, 2 and 1, 2, 3, with the diagonal blocks (2,2) and (3,3) replaced by 0,
$$\mathrm{Tr}\,(S_{10}HS_{10}+\theta N_2-t)_+\le(1-t)\mathrm{Tr}\,(H'_{12})_+,\qquad\mathrm{Tr}\,(S_{11}HS_{11}+\theta N_2+\theta'N_3-t)_+\le(1-t)\mathrm{Tr}\,(H'_{123})_+ .$$
By (1) and Lemma 1, and since $H_{11}\le0$, $\mathrm{Tr}\,(H'_{12})_+\le1$ and $\mathrm{Tr}\,(H'_{123})_+\le3$. For $S_0$ Lemma 13 (with p = 1 and the third index as the middle one) gives $\mathrm{Tr}\,(S_0HS_0-t)_+\le c-t$. The function $Z\mapsto\mathrm{Tr}\,(Z-t)_+$ is convex. So
$$\mathrm{Tr}\,(SHS-t)_+\le(1-\eta)(c-t)+\eta\big[(1-\eta')(1-t)+3\eta'(1-t)\big]=(1-\eta)(c-t)+\eta\big[(1-t)+2(c-t)\big]=(c-t)+(a-t)+\eta(c-t).$$
Finally $F_3(s)\le3t+\mathrm{Tr}\,(SHS-t)_+\le a+c+t+(a-t)(c-t)/(1-t)$.

*Step 3 (size of E).* Let $g=\sqrt{ac}<1$. From $a+c\ge2g$ we get $(1-a)(1-c)\le(1-g)^2$, so $E/\sigma^2\le g^2(1-g)/(1+g)$. The derivative of the right side is $-2g(g^2+g-1)/(1+g)^2$. The maximum is at $g=(\sqrt5-1)/2$ with the value $(5\sqrt5-11)/2<0.0902$. If $s_1=s_2$ then $\sigma=s_2$, and if $s_3=s_4$ then $\sigma=s_2$ too. In both cases E = 0. QED

*Remark (which k are reached).*""")
rep("where it is enough to treat s = (1,a,c,ac) with the bound a+c+ac.","where Theorem G has the extra term E(s).")
rep("Breuer-Hall maps), Lemmas 8 and 13,","Breuer-Hall maps), Theorem G, Lemmas 8 and 13,")
open(p,'w').write(t)
v=open('out/verify.py').read()
def rv(a,b):
    global v
    assert v.count(a)==1,(v.count(a),a); v=v.replace(a,b)
rv("def claim3():","""def E3(s):
    s = list(s); sg = s[0] if s[3] == 0 else min(s[0], s[1] * s[2] / s[3])
    return 0. if s[2] == 0 or sg**2 - s[1] * s[2] < 1e-13 else s[1] * s[2] * (sg - s[1]) * (sg - s[2]) / (sg**2 - s[1] * s[2])
def claim3():""")
rv("    # examples: C0 <= 1 and tau0 = 1, exact","""    # Theorem G: the sum of the pieces, the form of E, and its maximum at g = (sqrt 5 - 1)/2
    c = sp.symbols('c', positive=True); e2 = (c - T) / (1 - T); g = sp.symbols('g', positive=True); h = g**2 * (1 - g) / (1 + g); g0 = (sp.sqrt(5) - 1) / 2
    good &= y((1 - et) * (c - T) + et * ((1 - e2) * (1 - T) + 3 * e2 * (1 - T)) - (c - T) - (A - T) - (A - T) * (c - T) / (1 - T)) and sp.expand((A - A * c) * (c - A * c) - A * c * (1 - A) * (1 - c)) == 0
    good &= y(sp.diff(h, g) + 2 * g * (g**2 + g - 1) / (1 + g)**2) and sp.simplify(h.subs(g, g0) - (5 * sp.sqrt(5) - 11) / 2) == 0 and bool((5 * sp.sqrt(5) - 11) / 2 < sp.Rational(902, 10000))
    # examples: C0 <= 1 and tau0 = 1, exact""")
rv("if 1 <= k <= m * n))\n    for t_ in range(1200)","if 1 <= k <= m * n))\n        if m >= 4: g3 = max(g3, -w[:3].sum() - R(s, 3) - E3(s)); em = max(em, E3(s) / s[0]**2)\n    for t_ in range(1200)")
rv("worst = top = lem = -9.; cnt = 0","worst = top = lem = g3 = em = -9.; cnt = 0")
rv("max(worst, top, lem, l13) < TOL","max(worst, top, lem, l13, g3) < TOL and em < .0902"); rv("Lemma 13 excess {l13:.1e}","Lemma 13 excess {l13:.1e}, Theorem G (k=3) excess {g3:.1e}, largest E/s_1^2 {em:.4f}")
rv("algebra of Lemmas 8 and 13 and","algebra of Lemmas 8, 13, Theorem G and")
rv("; c5 = np","; c5 = np") if 0 else None
rv("    return c1 and c2 and c3 and c4 and c5, f\"","    c6 = .8**2 - .3 > 0                                                              # Lemma 13 needs H_(p+1,p+1) <= 0: H = diag(0,1), a = .8, t = .3 has right side 0\n    return c1 and c2 and c3 and c4 and c5 and c6, f\"")
rv("norm above 1 {c5} (True","norm above 1 {c5}, wrong sign of a diagonal block {c6} (True")
open('out/verify.py','w').write(v)
def f(p,reps):
    t=open(p).read()
    for a,b in reps:
        assert a in t,(p,a); t=t.replace(a,b)
    open(p,'w').write(t)
f('out/README.md',[("and for m = 4 all k except 3. For general","and for m = 4 all k except 3. For k = 3 and all m >= 4 the bound holds on this class up to an explicit term of at most 0.0902 s_1^2. For general"),
("and Breuer-Hall maps are of this type.","and Breuer-Hall maps are of this type. Theorem G: for k = 3 and m >= 4 the bound holds on this class with an extra term E(s) <= 0.0902 s_1^2, which vanishes for s_1 = s_2 and for s_3 = s_4."),
("6. Negative controls: five","6. Negative controls: six"),("The first open case is m = 4, k = 3.","The first open case is m = 4, k = 3 (removing the term E).")])
f('out/log.md',[("Checker extended","Checker extended\n- 2026-12-24 07:00 interpolating in two entries gives k = 3 for all m >= 4 up to an explicit small term (Theorem G)")])
R=json.load(open('out/summary.json')); r=R['result']
a="and for m = 4 and all k except 3. The range 2 < k < K-2 stays open."; assert a in r
r=r.replace(a,"and for m = 4 and all k except 3, where the bound holds up to an explicit term of at most $0.0902 s_1^2$ (the same for k = 3 and every $m \\ge 4$).")
r=r.replace(" As a corollary, the partial"," As a corollary, the partial"); a=" In particular the two lowest eigenvalues sum to at least $-s_1(s_2+s_3)$ for all m and n."; assert a in r; r=r.replace(a,"")
R['result']=r; R['checker_note']=R['checker_note'].replace("five negative controls","six negative controls"); R['notes'][2]=R['notes'][2].replace("Open: 2 < k < K-2 for m >= 4 (also","Open: the exact constant for 2 < k < K-2 and m >= 4 (also"); json.dump(R,open('out/summary.json','w'),indent=1)
E
python3 scratch/edit6.py && cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-520 check_output.txt; python3 -I -c "
import json;print(len(json.load(open('summary.json'))['title']))"; date -u
````

### TOOL RESULT  2026-12-24T06:58:59

````
Thu Dec 24 06:58:51 UTC 2026
exit 0
CLAIM 1: PASS k=1, k=K and the reduction step on 700 positive maps: largest excess 0.0e+00, least product value 2.4e-04
CLAIM 2: PASS exact identities hold, least eigenvalue of W+b tau x 1+(1-b)A0 is -5.9e-16, trace formula error 1.4e-13. Theorem A: 1600 decomposable maps, largest excess over R_(K-1) -1.3e-07, equality for the transposition exact
CLAIM 3: PASS algebra of Lemmas 8, 13, Theorem G and the examples (Choi, Tanahashi-Tomiyama, Breuer-Hall) exact, Choi map not decomposable (exact), 2400 maps of contractive type, k in (1,2,K-2,K-1,K): largest excess -9.0e-08, Lemma 8 excess -3.2e-04, Lemma 13 excess 4.7e-15, Theorem G (k=3) excess -8.9e-07, largest E/s_1^2 0.0901
CLAIM 4: PASS algebra exact, 0<=delta<=0.0934, 1500 filtered Choi-type and Breuer-Hall maps, largest excess -6.4e-04 (largest F/R seen 0.9972)
CLAIM 5: PASS Proposition F algebra exact, (E1) least margin on 600 maps 2.1e-06. m=3, all k: 1500 maps of contractive type, excess -1.1e-07. 1500 states: excess 4.0e-15, qutrit-qubit negativity excess 4.7e-16
CLAIM 6: PASS smaller constant True, non-positive map True, missing A0 True, damaged block True, norm above 1 True, wrong sign of a diagonal block True (True = detected)
ALL CLAIMS PASS, 8 s, numpy 2.3.4, sympy 1.14.0
105
Thu Dec 24 06:58:59 UTC 2026
````

### TOOL CALL Bash  2026-12-24T06:59:47

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
07:01 GENERAL Theorem G (all k, all m): F_k<=s1^2[kt+sum_{i<j}(u_i-t)_+(u_j-t)_+/(1-t)], u=s/s1, any 0<t<1. Interpolate every entry (Bernoulli eta_i). k=3 then corollary. edit7.py
E
cat > scratch/ratio.py <<'E'
import numpy as np, itertools
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def R(s,k): return sum(sorted((s[i]*s[j] for i,j in itertools.combinations(range(len(s)),2)),reverse=True)[:k])
T=np.linspace(.001,.999,400)
def B(u,k): 
    d=np.clip(u[None,:]-T[:,None],0,None); return (k*T+((d.sum(1)**2-(d**2).sum(1))/2)/(1-T)).min()
for m in (4,5,6,8):
    K=m*(m-1)//2; out=[]
    for k in range(1,K+1):
        best=0
        for r in range(12):
            f=lambda z:-(lambda u:B(u,k)/R(u,k))(np.sort(np.r_[1,1/(1+np.exp(-z))])[::-1])
            q=minimize(f,rng.normal(size=m-1)*2,method='Nelder-Mead',options=dict(maxiter=400)); best=max(best,-q.fun)
        out.append(round(best,3))
    print(m,out,flush=True)
E
timeout 110 /TOOLS/python3 -I scratch/ratio.py
cat > scratch/edit7.py <<'E'
import json
p='out/proof.md'; t=open(p).read()
i=t.index("**Theorem G (k = 3 up to a small term).**"); j=t.index("**Theorem A.** Let $m\\ge3$")
t=t[:i]+r"""**Theorem G (all k).** Let $m\ge2$, let $\Phi$ be positive, trace preserving and of contractive type, let $s_1>0$ and $u_i=s_i/s_1$. For every $k\le mn$ and every $0<t<1$
$$w_1+\dots+w_k\ \ge\ -s_1^2\Big[kt+\frac1{1-t}\sum_{i<j}(u_i-t)_+(u_j-t)_+\Big].$$

**Corollary H (k = 3 up to a small term).** Let $m\ge4$ and let $\Phi$ be as in Theorem G. Then $w_1+w_2+w_3\ge-R_3(s)-E(s)$, where E(s) = 0 if $s_3=0$, and otherwise with $\sigma=\min(s_1,s_2s_3/s_4)$ (and $\sigma=s_1$ if $s_4=0$)
$$E(s)=\frac{s_2s_3(\sigma-s_2)(\sigma-s_3)}{\sigma^2-s_2s_3}\quad(\text{and }E(s)=0\text{ if }\sigma^2=s_2s_3).$$
We have $0\le E(s)\le\frac{5\sqrt5-11}2\,\sigma^2\le0.0902\,s_1^2$, and E(s) = 0 if $s_1=s_2$ or $s_3=s_4$.

"""+t[j:]
i=t.index("**Proof of Theorem G.** As before"); 
t=t[:i]+r"""**Proof of Theorem G.** By Lemma 10 let C be block positive with $\tau=1$ and $-1\le C\le1$, and put $H=-C$. By homogeneity let $s_1=1$, so $u=s$.

First raise every entry $s_i<t$ to t. Call the result s'. There is a diagonal D with $0\le D\le1$, $S=DS'$. For a projector P of rank k, $P'=DPD$ satisfies $0\le P'\le1$, $\mathrm{Tr}\,P'\le k$, and $-\mathrm{Tr}\,PW=\mathrm{Tr}\,P'S'HS'\le kt+\mathrm{Tr}\,P'(S'HS'-t)\le kt+\mathrm{Tr}\,(S'HS'-t)_+$. The right side of the theorem does not change. So let $t\le s_i\le1$ for all i. We show
$$\mathrm{Tr}\,(SHS-t)_+\le\frac1{1-t}\sum_{i<j}(s_i-t)(s_j-t).\qquad(3c)$$
Put $\eta_i=(s_i-t)/(1-t)\in[0,1]$ and $\theta_i=(1-t)(1-s_i)\in[0,1-t]$. Let $N_i\ge0$ be the operator with the single diagonal block $-H_{ii}$ at (i,i). For a set A of indices let $S_A=\mathrm{diag}(1\text{ on }A,\ t\text{ elsewhere})$, $B_A=\sum_{i\in A}\theta_iN_i$ and $\eta(A)=\prod_{i\in A}\eta_i\prod_{i\notin A}(1-\eta_i)$. These numbers are nonnegative with sum 1. We claim
$$SHS=\sum_A\eta(A)\,(S_AHS_A+B_A).$$
Read $\eta(A)$ as the distribution of a random set that contains each i independently with probability $\eta_i$. Let $\zeta_i=1$ if $i\in A$ and $\zeta_i=t$ if not. The mean of $\zeta_i$ is $s_i$. For $i\ne j$ the block (i,j) of the right side is the mean of $\zeta_i\zeta_jH_{ij}$, which is $s_is_jH_{ij}$. The block (i,i) is $\big[\eta_i+(1-\eta_i)t^2-\eta_i\theta_i\big]H_{ii}$, and the bracket is $s_i^2$, because $\eta_i+(1-\eta_i)t^2-s_i^2=(s_i-t)(1-s_i)=\eta_i\theta_i$. This proves the claim.

Step 2 of Lemma 13 holds with $\theta B$ replaced by any operator B' with $0\le B'\le(1-t)B$, by the same argument. We use it for $\beta=A$, $B'=B_A$ and $B=\sum_{i\in A}N_i$. Then $H_A+B$ is the compression $H_A$ of H to the blocks in A with the diagonal blocks replaced by 0. By (1) without the diagonal terms and Lemma 1, $\mathrm{Tr}\,(H_A+B)_+\le|A|(|A|-1)/2$. (For empty A the operator is $t^2H-t\le0$.) The function $Z\mapsto\mathrm{Tr}\,(Z-t)_+$ is convex. So
$$\mathrm{Tr}\,(SHS-t)_+\le(1-t)\sum_A\eta(A)\frac{|A|(|A|-1)}2=(1-t)\sum_{i<j}\eta_i\eta_j,$$
which is (3c). QED

**Proof of Corollary H.** Let C be as in the proof of Theorem G."""+t[i+len("**Proof of Theorem G.** As before let C be block positive with $\\tau=1$ and $-1\\le C\\le1$, and put $H=-C$."):]
i=t.index("*Step 2 (two interpolations).*"); j=t.index("*Step 3 (size of E).*")
t=t[:i]+r"""*Step 2 (Theorem G).* Let $t<1$. Theorem G for $s=(1,a,c,t,\dots,t)$ and this t gives
$$F_3(s)\le3t+\frac{(1-t)(a-t)+(1-t)(c-t)+(a-t)(c-t)}{1-t}=a+c+t+\frac{(a-t)(c-t)}{1-t}.$$

"""+t[j:]
for a,b in [("where Theorem G has the extra term E(s).","where Corollary H has the extra term E(s). For all other k Theorem G gives an explicit bound, which is in general larger than $R_k(s)$."),("Breuer-Hall maps), Theorem G,","Breuer-Hall maps), Theorem G, Corollary H,")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
open(p,'w').write(t)
def f(p,reps):
    t=open(p).read()
    for a,b in reps:
        assert t.count(a)>=1,(p,a); t=t.replace(a,b)
    open(p,'w').write(t)
f('out/verify.py',[("    # Theorem G: the sum","    # Corollary H: the sum"),
("    good &= y(sp.diff(h, g) +","    pr = lambda q: q.subs(A, c); good &= y(et + (1 - et) * T**2 - A**2 - (A - T) * (1 - A)) and y(et + (1 - et) * T - A) and y((1 - T) * et * e2 - (A - T) * (c - T) / (1 - T))   # Theorem G: means of zeta_i and of the diagonal blocks\n    good &= y(sp.diff(h, g) +"),
("        if m >= 4: g3 =","        us = s / s[0]\n        for tt in (*(rng.random(3) * .98 + .01), .5, us[1] * us[2]):         # Theorem G for all k\n            if .001 < tt < .999:\n                d_ = np.clip(us - tt, 0, None); ub = (d_.sum()**2 - (d_**2).sum()) / 2 / (1 - tt); ga = max(ga, max(-w[:k].sum() - s[0]**2 * (k * tt + ub) for k in range(1, m * n + 1)))\n        if m >= 4: g3 ="),
("lem = g3 = em = -9.","lem = g3 = ga = em = -9."),("l13, g3) < TOL","l13, g3, ga) < TOL"),("Theorem G (k=3) excess {g3:.1e},","Theorem G (all k) excess {ga:.1e}, Corollary H (k=3) excess {g3:.1e},"),("Lemmas 8, 13, Theorem G and","Lemmas 8, 13, Theorem G, Corollary H and")])
s=open('out/verify.py').read().replace("pr = lambda q: q.subs(A, c); good &=","good &="); open('out/verify.py','w').write(s)
f('out/README.md',[("Theorem G: for k = 3 and m >= 4 the bound holds on this class with an extra term","Theorem G: on this class, for every k and every 0 < t < 1, with u_i = s_i/s_1, w_1 + ... + w_k >= -s_1^2 [k t + sum_{i<j} (u_i-t)_+ (u_j-t)_+ / (1-t)]. Corollary H: for k = 3 and m >= 4 the bound -R_3 holds on this class with an extra term")])
f('out/log.md',[("(Theorem G)","(Corollary H), and an explicit bound for every k (Theorem G)")])
R=json.load(open('out/summary.json')); a="(the same for k = 3 and every $m \\ge 4$)."; assert a in R['result']
R['result']=R['result'].replace(a,"(the same for k = 3 and every $m \\ge 4$), and an explicit bound is given for every k.")
json.dump(R,open('out/summary.json','w'),indent=1)
E
cp -r out scratch/out_backup3; python3 scratch/edit7.py && cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep "CLAIM 3\|ALL\|Error" check_output.txt | cut -c1-600; date -u
````

### TOOL RESULT  2026-12-24T07:00:16

````
/WORK/PC-7700002/scratch/ratio.py:13: RuntimeWarning: overflow encountered in exp
  f=lambda z:-(lambda u:B(u,k)/R(u,k))(np.sort(np.r_[1,1/(1+np.exp(-z))])[::-1])
/WORK/PC-7700002/scratch/ratio.py:13: RuntimeWarning: divide by zero encountered in scalar divide
  f=lambda z:-(lambda u:B(u,k)/R(u,k))(np.sort(np.r_[1,1/(1+np.exp(-z))])[::-1])
/PYTHON/lib/python3.12/site-packages/scipy/optimize/_optimize.py:870: RuntimeWarning: invalid value encountered in subtract
  np.max(np.abs(fsim[0] - fsim[1:])) <= fatol):
4 [np.float64(1.002), np.float64(1.002), np.float64(1.073), np.float64(inf), np.float64(1.116), np.float64(inf)]
5 [np.float64(1.0), np.float64(1.001), np.float64(1.072), np.float64(1.141), np.float64(1.136), np.float64(1.202), np.float64(1.198), np.float64(1.155), np.float64(1.086), np.float64(inf)]
6 [np.float64(1.005), np.float64(1.001), np.float64(1.071), np.float64(1.141), np.float64(1.135), np.float64(1.202), np.float64(1.212), np.float64(1.222), np.float64(1.261), np.float64(1.242), np.float64(1.215), np.float64(inf), np.float64(1.119), np.float64(1.056), np.float64(inf)]
8 [np.float64(1.0), np.float64(1.001), np.float64(1.071), np.float64(1.119), np.float64(1.137), np.float64(1.191), np.float64(1.2), np.float64(1.248), np.float64(1.261), np.float64(1.268), np.float64(1.307), np.float64(1.252), np.float64(1.267), np.float64(1.277), np.float64(1.248), np.float64(1.263), np.float64(1.318), np.float64(1.316), np.float64(1.263), np.float64(1.251), np.float64(1.223), np.float64(1.179), np.float64(1.169), np.float64(1.113), np.float64(1.097), np.float64(1.065), np.float64(inf), np.float64(inf)]
exit 0
CLAIM 3: PASS algebra of Lemmas 8, 13, Theorem G, Corollary H and the examples (Choi, Tanahashi-Tomiyama, Breuer-Hall) exact, Choi map not decomposable (exact), 2400 maps of contractive type, k in (1,2,K-2,K-1,K): largest excess -6.8e-08, Lemma 8 excess -3.2e-04, Lemma 13 excess 1.2e-15, Theorem G (all k) excess -3.7e-07, Corollary H (k=3) excess -1.5e-06, largest E/s_1^2 0.0902
ALL CLAIMS PASS, 8 s, numpy 2.3.4, sympy 1.14.0
Thu Dec 24 07:00:16 UTC 2026
````

### TOOL CALL WebSearch  2026-12-24T07:00:39

````
query:
sum of k smallest eigenvalues partial transpose fixed reduced state Schmidt coefficients bound decomposable positive maps Ky Fan negativity all states

mode:
standard
````

### TOOL CALL WebSearch  2026-12-24T07:00:40

````
query:
github.io OR zenodo note "partial transpose" lowest eigenvalues sum at least minus largest products of Schmidt coefficients positive trace-preserving map 2026

mode:
standard
````

### TOOL CALL Bash  2026-12-24T07:00:43

````
command:
cd /WORK/PC-7700002; date -u; python3 -I /TOOLS/list_issues.py PC-11171 | head -8; python3 -I /TOOLS/list_issues.py PC-7700002 | head -5
grep -c ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json; grep -rnil "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|first session\|second session\|@nu\.edu\|user\|[disk]" out; du -sh out; ls out out/src out/runs
cat out/README.md | cut -c1-700; python3 -I - <<'E'
import json,re;r=json.load(open('out/summary.json'));print(list(r));print(r['setup field'],r['claim'],repr(r['setup field']),r['software'],r['builds_on'],len(r['title']));print(len(re.findall(r'[.](?= [A-Z]|$)',r['result'])), '\\,' in r['result']);print(r['result'][-900:]);print(r['checker_note'])
E
tail -12 out/log.md | cut -c1-200; grep -n "Theorem G\|Theorem E" out/sources.md | cut -c1-200
````

### TOOL RESULT  2026-12-24T07:00:45

````
Web search results for query: "sum of k smallest eigenvalues partial transpose fixed reduced state Schmidt coefficients bound decomposable positive maps Ky Fan negativity all states"

Links: [{"title":"Spectral bounds for the partial transpose","url":"https://arxiv.org/pdf/2609.06617"},{"title":"Negative eigenvalues of partial transposition of arbitrary bipartite states","url":"https://ar5iv.labs.arxiv.org/html/1304.6775"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10523369"},{"title":"Negative eigenvalues of partial transposition of arbitrary bipartite states","url":"https://arxiv.org/pdf/1304.6775"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2508.11308"},{"title":"Entanglement in quantum information theory","url":"https://arxiv.org/pdf/quant-ph/0610253"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1305.0257"},{"title":"link.aps.org","url":"https://link.aps.org/doi/10.1103/PhysRevA.87.064302"},{"title":"Non-Positive Partial Transpose Subspaces Can be as Large as Any Entangled Subspace","url":"https://ar5iv.arxiv.org/html/1305.0257"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1305.0257"}]

The search didn't turn up a result that addresses your specific question: a bound on the sum of the k smallest eigenvalues of the partial transpose for a state with fixed reduced state or Schmidt coefficients, or a decomposable-positive-map treatment across all states. The results are adjacent, though.

- **Ky Fan negativity:** A 2026 preprint, "Spectral bounds for the partial transpose," defines the Ky Fan k-negativity as the sum of absolute values of the k smallest negative eigenvalues of the partial transpose. For any k, it is the sum of the absolute values of the k smallest negative eigenvalues of the partial transpose, and when k equals the total number of negative eigenvalues, it exactly recovers the standard negativity. I only saw the definition, not its bounds.
- **Eigenvalue range:** Rana (arXiv:1304.6775) shows all eigenvalues of partial transposition of any m⊗n state always lie within [-1/2, 1].
- **Negative-eigenvalue count:** The partial transpose can not have more than (m−1)(n−1) negative eigenvalues, and Johnston (arXiv:1305.0257) shows this bound is tight. Johnston's paper is the closest match to a bound over all states, but it concerns counts rather than sums of eigenvalues.
- **Pure-state and Schmidt structure:** Rana notes that the bound for the partial transpose's minimum eigenvalue is derived by treating pure states and maximizing over Schmidt-type parameters. This is the closest thing I found to your Schmidt-coefficient angle, but the results don't give the fixed-reduced-state version.

For the fixed-marginal or Schmidt-coefficient bound and its link to decomposable positive maps, try searches on "negativity fixed marginals" or "decomposable witness Schmidt coefficients."


````

### TOOL RESULT  2026-12-24T07:00:47

````
Web search results for query: "github.io OR zenodo note "partial transpose" lowest eigenvalues sum at least minus largest products of Schmidt coefficients positive trace-preserving map 2026"

Links: [{"title":"quantum-journal.org","url":"https://quantum-journal.org/papers/q-2026-11-06-2260/pdf/"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2604.02420"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2604.02420"},{"title":"Spectral bounds for the partial transpose","url":"https://arxiv.org/pdf/2609.06617"},{"title":"Bounding the entanglement of a state from its spectrum","url":"https://quantum-journal.org/papers/q-2026-11-06-2260/"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10523369"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2508.18644v1"},{"title":"Bounding the entanglement of a state from its spectrum","url":"https://quantum-journal.org/?p=19152"},{"title":"Negative eigenvalues of partial transposition of arbitrary bipartite states","url":"https://arxiv.org/pdf/1304.6775"},{"title":"The positive partial transpose conjecture for n=3","url":"https://arxiv.org/pdf/1807.03636"}]

I found no source that states the exact inequality you described, and nothing from github.io or zenodo came up.

The closest match is "Spectral bounds for the partial transpose" (arXiv 2609.06617), which works with the optimal Schmidt coefficients in an eigenvector analysis. The snippets I saw don't show whether it proves a bound on the sum of the lowest eigenvalues, so you'd need to open it. Its arXiv number suggests a recent posting, but I didn't confirm its date.

Two other results are related but don't match your claim:
- An older arXiv paper (1304.6775, "Negative eigenvalues of partial transposition of arbitrary bipartite states") proves that all eigenvalues of partial transposition of any m⊗n state always lie within [-1/2, 1]. Its proof uses the fact that the smallest eigenvalue of a sum is at least the sum of the smallest eigenvalues.
- A 2026 paper on bounding entanglement from the spectrum (arXiv 2604.02420, also in Quantum) concerns negativity and Schmidt number, but the snippets don't show the eigenvalue-sum inequality.


````

### TOOL RESULT  2026-12-24T07:00:48

````
Thu Dec 24 07:00:47 UTC 2026
0 issue(s) name PC-11171
0 issue(s) name PC-7700002
out/README.md:0
out/proof.md:0
out/log.md:0
out/sources.md:0
out/summary.json:0
284K	out
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
additive_lp_a.log
additive_lp_b.log
extremal_witnesses.npz
frame_1.log
frame_2.log
frame_3.log
frame_4.log
frame_5.log
frame_6.log
frame_7.log
frame_8.log
independent_1.log
independent_2.log
linear_inequality.log
local_search_1.log
local_search_2.log
pair_certificate_sdp.log
search_dec_1_3_3_20.log
search_dec_1_4_3_20.log
search_dec_1_4_4_20.log
search_dec_1_5_3_20.log
search_nondec_1_3.log
search_nondec_1_4.log
search_nondec_1_5.log
search_nondec_2_4.log
two_vector.log

out/src:
additive_lp.py
frame_certificates.py
independent_test.py
linear_inequality_search.py
local_search_decomposable.py
pair_certificate_sdp.py
search_decomposable.py
search_nondecomposable.py
two_vector_search.py
# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps

**Question (P).** Let Phi: M_m -> M_n be positive and trace preserving, psi a unit vector in C^m x C^m with Schmidt coefficients s_1 >= ... >= s_m, and w_1 <= w_2 <= ... the eigenvalues of W = (id x Phi)(psi psi*). Let R_k be the sum of the k largest products s_i s_j (i < j) and K = m(m-1)/2. Is w_1 + ... + w_k >= -R_k always? The transposition gives equality.

**Status: partial result.** The question is settled with the exact constant for k = 1, 2, K-2, K-1, K and all m, n for every decomposable map, and more generally for every map "of contractive type". This class also contains non-decomposable maps such as the Choi maps and the Breuer-Hall maps, composed with any X -> A X A*. For m = 3 these are all k, and for m = 4 all k except 3. For k = 3 and all m >= 4 the bound holds on this class up to an explicit term of at most 0.0902 s_1^2. For general positive maps k = K-1 holds up to a small explicit term. The range 2 < k < K-2 for m >= 4 stays open.

## Claims

1. The cases k = 1 and k = K hold for all positive maps, and the reduction to s = (1,...,1,b) is valid (Propositions 4, 5, Lemma 6). These are tools and not claimed as new.
2. Operator inequality for a completely co-positive piece (Lemma 7, exact algebra), and Theorem A: for m >= 3 and every decomposable Phi, w_1 + ... + w_{K-1} >= -R_{K-1}. The transposition gives equality for every s.
3. Theorem E: let the Choi matrix be C = C' + Q with Q >= 0, C' block positive and C' <= Tr_B(C') x 1 (contractive type). Then (P) holds for k = 1, 2, K-2, K-1, K. In particular w_1 + w_2 >= -s_1(s_2 + s_3) for all m >= 3. Decomposable maps, generalized Choi maps, the Tanahashi-Tomiyama maps and Breuer-Hall maps are of this type. Theorem G: on this class, for every k and every 0 < t < 1, with u_i = s_i/s_1, w_1 + ... + w_k >= -s_1^2 [k t + sum_{i<j} (u_i-t)_+ (u_j-t)_+ / (1-t)]. Corollary H: for k = 3 and m >= 4 the bound -R_3 holds on this class with an extra term E(s) <= 0.0902 s_1^2, which vanishes for s_1 = s_2 and for s_3 = s_4.
4. Theorem B: for every positive Phi the bound for k = K-1 holds with an extra term (m-2) s_{m-1}^2 delta(b), b = s_m/s_{m-1}, delta(b) = (b/2)(sqrt(b^2+8) - b - 2), and 0 <= delta <= 0.0934. The term vanishes for b = 0 and b = 1.
5. For m = 3, (P) holds for all k, all n and all maps of contractive type, and for all positive maps when n = 2. For a state on C^m x C^n whose first marginal has eigenvalues s_i^2, the k lowest eigenvalues of the partial transpose sum to at least -R_k for k = 1, 2, K-2, K-1, K. For qutrit-qubit states the negativity is at most s_1(s_2+s_3). Proposition F: for m = 3 and all positive maps, (P) follows from one inequality (E1) for two orthonormal vectors. (E1) itself is not proved in general.
6. Negative controls: six wrong inputs are detected by the checker.

The proofs are in `proof.md`. The checker tests the algebra exactly and the statements on random instances. The random tests are not part of the 
[... 5614 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T07:00:58

````
command:
cd /WORK/PC-7700002; PP=/TOOLS/read_paper.py; python3 -I $PP 2604.02420 | head -30 | cut -c1-900; python3 -I $PP 2604.02420 --grep "marginal\|reduced state\|Schmidt coefficients\|decomposable" | head -20 | cut -c1-260
tail -2 out/runs/independent_1.log out/runs/independent_2.log | cut -c1-250; grep -c . out/runs/linear_inequality.log; grep -n "m \|ratio" out/runs/linear_inequality.log | head -6 | cut -c1-200
python3 - <<'E'
def f(p,reps):
    t=open(p).read()
    for a,b in reps:
        assert t.count(a)==1,(p,a,t.count(a)); t=t.replace(a,b)
    open(p,'w').write(t)
f('out/README.md',[("`src/pair_certificate_sdp.py` shows that the method used for k = K-2 does not reach k = 3 directly.","`src/pair_certificate_sdp.py` is a numerical test which suggests that the method used for k = K-2 does not reach k = 3 directly.")])
f('out/proof.md',[("Let $B\\ge0$ act on $\\beta$ with $\\theta B$, $0\\le\\theta\\le1-t$.","Let $B\\ge0$ be an operator that acts on the blocks in $\\beta$, and let $0\\le\\theta\\le1-t$.")])
E
S=$(grep -n "^\*\*Proof of Theorem G" out/proof.md | cut -d: -f1); sed -n "$S,$((S+45))p" out/proof.md | cut -c1-700
````

### TOOL RESULT  2026-12-24T07:01:00

````
cache file: /PAPERS/2604.02420.txt (2047 lines)
# Bounding the entanglement of a state from its spectrum

arXiv:2604.02420 (fetched 2026-12-24)

## Abstract

We introduce a framework to upper bound the entanglement content of a bipartite quantum state from its spectrum alone. Using linear maps and their inverses, we derive rigorous constraints on the maximal entanglement that can be activated under global unitary transformations. We use as entanglement quantifiers the negativity and the Schmidt number; however, our framework is general and applies to any other entanglement measure. Our approach yields compact analytical sufficient criteria for bounding the entanglement of full-rank states in arbitrary dimensions and reveals new spectral constraints on Schmidt number witnesses.

Full text source: arxiv html

section headings:
   11: #
   42: ###### Abstract
   46: ## 1 Introduction
   65: ## 2 Preliminaries
   75: ###### Definition 1 .
  125: ###### Definition 2 .
  145: ###### Definition 3 .
  152: ###### Definition 4 .
  158: ## 3 Entanglement upper bounds from the spectrum
  162: ###### Definition 5 .
  184: ### 3.1 Characterization of the $\text{EFS}_{\gamma}$ sets
  202: ###### Theorem 1 .
  207: ###### Proof.
  222: ###### Lemma 1 .
  257: ## 4 Negativity from spectrum
  261: ###### Definition 6 .
  267: ###### Theorem 2 .
  271: ###### Proof.
tail: option used in invalid context -- 2
11
1:m 2 n 2 74 max ratio L/R 1.00000 L 1.2300 R 1.2300 s [1.    0.624] t 0.009
2:m 3 n 1 90 max ratio L/R 1.00000 L 0.3165 R 0.3165 s [1.    0.504 0.822] t 0.506
6:m 3 n 2 28 max ratio L/R 1.00000 L 1.8040 R 1.8040 s [1.    0.    0.984] t 0.000
7:m 4 n 1 37 max ratio L/R 1.00000 L 0.8991 R 0.8991 s [1.    0.002 0.985 0.056] t 0.086
**Proof of Theorem G.** By Lemma 10 let C be block positive with $\tau=1$ and $-1\le C\le1$, and put $H=-C$. By homogeneity let $s_1=1$, so $u=s$.

First raise every entry $s_i<t$ to t. Call the result s'. There is a diagonal D with $0\le D\le1$, $S=DS'$. For a projector P of rank k, $P'=DPD$ satisfies $0\le P'\le1$, $\mathrm{Tr}\,P'\le k$, and $-\mathrm{Tr}\,PW=\mathrm{Tr}\,P'S'HS'\le kt+\mathrm{Tr}\,P'(S'HS'-t)\le kt+\mathrm{Tr}\,(S'HS'-t)_+$. The right side of the theorem does not change. So let $t\le s_i\le1$ for all i. We show
$$\mathrm{Tr}\,(SHS-t)_+\le\frac1{1-t}\sum_{i<j}(s_i-t)(s_j-t).\qquad(3c)$$
Put $\eta_i=(s_i-t)/(1-t)\in[0,1]$ and $\theta_i=(1-t)(1-s_i)\in[0,1-t]$. Let $N_i\ge0$ be the operator with the single diagonal block $-H_{ii}$ at (i,i). For a set A of indices let $S_A=\mathrm{diag}(1\text{ on }A,\ t\text{ elsewhere})$, $B_A=\sum_{i\in A}\theta_iN_i$ and $\eta(A)=\prod_{i\in A}\eta_i\prod_{i\notin A}(1-\eta_i)$. These numbers are nonnegative with sum 1. We claim
$$SHS=\sum_A\eta(A)\,(S_AHS_A+B_A).$$
Read $\eta(A)$ as the distribution of a random set that contains each i independently with probability $\eta_i$. Let $\zeta_i=1$ if $i\in A$ and $\zeta_i=t$ if not. The mean of $\zeta_i$ is $s_i$. For $i\ne j$ the block (i,j) of the right side is the mean of $\zeta_i\zeta_jH_{ij}$, which is $s_is_jH_{ij}$. The block (i,i) is $\big[\eta_i+(1-\eta_i)t^2-\eta_i\theta_i\big]H_{ii}$, and the bracket is $s_i^2$, because $\eta_i+(1-\eta_i)t^2-s_i^2=(s_i-t)(1-s_i)=\eta_i\theta_i$. This proves the claim.

Step 2 of Lemma 13 holds with $\theta B$ replaced by any operator B' with $0\le B'\le(1-t)B$, by the same argument. We use it for $\beta=A$, $B'=B_A$ and $B=\sum_{i\in A}N_i$. Then $H_A+B$ is the compression $H_A$ of H to the blocks in A with the diagonal blocks replaced by 0. By (1) without the diagonal terms and Lemma 1, $\mathrm{Tr}\,(H_A+B)_+\le|A|(|A|-1)/2$. (For empty A the operator is $t^2H-t\le0$.) The function $Z\mapsto\mathrm{Tr}\,(Z-t)_+$ is convex. So
$$\mathrm{Tr}\,(SHS-t)_+\le(1-t)\sum_A\eta(A)\frac{|A|(|A|-1)}2=(1-t)\sum_{i<j}\eta_i\eta_j,$$
which is (3c). QED

**Proof of Corollary H.** Let C be as in the proof of Theorem G. Note $R_3(s)=s_1s_2+s_1s_3+\max(s_1s_4,s_2s_3)$. 
[... 4411 more characters cut ...]
````

## ASSISTANT  2026-12-24T07:01:04

The proof text reads correctly. Now the final fixes: record the extra source, check the 118,000 count, rerun the checker and do the last hygiene checks.

### TOOL CALL Bash  2026-12-24T07:01:09

````
command:
cd /WORK/PC-7700002; for f in out/runs/independent_[12].log; do tail -n 3 $f | cut -c1-260; done; grep -n "118" out/log.md out/sources.md | cut -c1-250 | head -4; sed -n 147,148p out/proof.md | cut -c1-1300 | grep -n "k = \|K-1\|Theorem" | cut -c1-1300
python3 - <<'E'
p='out/sources.md'; t=open(p).read()
a="\nSeen but not used:"; assert t.count(a)==1
t=t.replace(a,"9. \"Bounding the entanglement of a state from its spectrum\", arXiv:2604.02420, https://arxiv.org/abs/2604.02420. Abstract and a text search for marginals. It bounds the negativity from the spectrum of the state, not at fixed marginal. No overlap with the claims here was found.\n"+a,1).replace("Theorem A, Theorem B or Theorem E was found.","Theorem A, Theorem B, Theorem E or Theorem G was found.")
open(p,'w').write(t)
E
sed -n 8,16p out/sources.md | cut -c1-500; echo "- 2026-12-24 $(date -u +%H:%M) last public issue search (nothing posted) and two more web searches (sums of lowest eigenvalues at fixed marginal, personal pages and Zenodo), no overlap found. Deliverables final" >> out/log.md
cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c "PASS" check_output.txt; tail -n 1 check_output.txt; grep -c ";" *.md summary.json; python3 -I -m json.tool summary.json >/dev/null && echo json ok; grep -rnil "user\|[disk]\|notes_plan\.md\|list_issues\.py" . ; for f in src/*.py; do python3 -I -c "import ast,sys;ast.parse(open(sys.argv[1]).read())" $f || echo bad $f; done; find . -name __pycache__; date -u; echo "07:05 out/ final, DONE [setup value]" >> ../notes.md
````

### TOOL RESULT  2026-12-24T07:01:18

````
seed 1: 53601 decomposable maps, largest excess 1.70e-11. 5481 filtered Choi maps, largest excess -8.56e-04. Largest F/R 1.0000
seed 2: 53320 decomposable maps, largest excess 4.13e-13. 5722 filtered Choi maps, largest excess -1.02e-03. Largest F/R 1.0000
2:For every projector P of rank $K-1=N_0+m-2$ this gives
6. T. Correia, "Spectral Thresholds, Absolute Separability, Maximal Witness Negativity, and Volumes of Absolutely PPT States", Zenodo, 17 December 2026, https://doi.org/10.5281/zenodo.25362643. Lemma on witness bounds (block bound, total negativity, most negative eigenvalue), read in the paper source.
7. "A threshold for maximal Schmidt number from spectrum", arXiv:2609.34255, https://arxiv.org/abs/2609.34255. Abstract and Section III (partial sums of the positive eigenvalues of (d-1)-block-positive operators), for comparison. No overlap with the results here.
8. "On the origin of non-decomposable maps", arXiv:1706.07945, https://arxiv.org/abs/1706.07945. Section 5.1 (the maps of Tanahashi and Tomiyama and the Choi map) and Section 5.4 (Breuer-Hall map), for the definition and positivity of the examples in Theorem E.
9. "Bounding the entanglement of a state from its spectrum", arXiv:2604.02420, https://arxiv.org/abs/2604.02420. Abstract and a text search for marginals. It bounds the negativity from the spectrum of the state, not at fixed marginal. No overlap with the claims here was found.

Seen but not used: Zenodo 25312905, "The Sharp Frobenius Radius for Absolute Separability under Positive Perturbations". Only its landing page was read. The paper itself could not be read here, so nothing is said about its content.

Searches: public issue search for this problem and the nearest listed problem (no issues found), and web searches for the exact claim, for Ky Fan sums of the partial transpose at fixed marginal, for personal pages, github.io pages and Zenodo records. The searches were repeated on 2026-12-24 for the case k = 2 and for the contractive class. No public proof of Theorem A, Theorem B, Theorem E or Theorem G was found.
exit 0
7
ALL CLAIMS PASS, 8 s, numpy 2.3.4, sympy 1.14.0
README.md:0
log.md:0
proof.md:0
sources.md:0
summary.json:0
json ok
Thu Dec 24 07:01:18 UTC 2026
````

## ASSISTANT  2026-12-24T07:01:21

One inconsistency to fix: the Zenodo author is "J. Correia" in `proof.md` but "T. Correia" in `sources.md`. I'll look up the record itself.

### TOOL CALL Bash  2026-12-24T07:01:23

````
command:
cd /WORK/PC-7700002; grep -rn "Correia" out/*.md out/summary.json notes_literature.md notes_statement.md notes.md 2>/dev/null | cut -c1-200; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://zenodo.org/api/records/25362643 | python3 -I -c "
import sys,json
d=json.load(sys.stdin)['metadata'];print(d['title'],d['creators'],d['publication_date'])"; grep -n "Corollary D\.\*" out/proof.md; L=$(grep -n "^\*Corollary D" out/proof.md | cut -d: -f1); sed -n "${L}p" out/proof.md | tail -c 900
````

### TOOL RESULT  2026-12-24T07:01:23

````
out/proof.md:333:- J. Correia, Zenodo 25362643 (17 December 2026), has a lemma on trace-one witnesses W with diagonal marginal t. It contains $\|W_{ij}\|_1\le\sqrt{t_it_j}$, the bound $\sum_{i<j}\sqrt
out/sources.md:8:6. T. Correia, "Spectral Thresholds, Absolute Separability, Maximal Witness Negativity, and Volumes of Absolutely PPT States", Zenodo, 17 December 2026, https://doi.org/10.5281/zenodo
out/summary.json:15:  "T. Correia, Spectral Thresholds, Absolute Separability, Maximal Witness Negativity, and Volumes of Absolutely PPT States, Zenodo, https://doi.org/10.5281/zenodo.25362643, lemma o
Spectral Thresholds, Absolute Separability, Maximal Witness Negativity, and Volumes of Absolutely PPT States [{'name': 'Correia, Tomás', 'affiliation': 'Independent researcher', 'orcid': '0009-0002-4052-0142'}] 2026-12-17
154:*Corollary D.* Let $\rho$ be a state with $\tau_0=\mathrm{Tr}_B\rho$. Assume first $\tau_0>0$. In the eigenbasis of $\tau_0$ we have $\tau_0=S^2$, and $C'=(S^{-1}\otimes1)\rho(S^{-1}\otimes1)\geq0$ has $\mathrm{Tr}_BC'=1$. So the partial transpose C of C' in the second factor belongs to a decomposable trace-preserving map, and $\rho^\Gamma=(S\otimes1)C(S\otimes1)$. Apply Theorem E (for k = K-1 Theorem A is enough). The general case follows by continuity, with $(1-\epsilon)\rho+\epsilon\,1/(mn)$ and $\epsilon\to0$. For m = 2 only k = 1 = K occurs. For m = 3, n = 2, the partial transpose has at most $(m-1)(n-1)=2$ negative eigenvalues (arXiv:1304.6775, Theorem 1). So the negativity is at most $-(w_1+w_2)$ if both are negative, and at most $s_1s_2$ if one is. Both are at most $s_1(s_2+s_3)$. QED
*Corollary D.* Let $\rho$ be a state with $\tau_0=\mathrm{Tr}_B\rho$. Assume first $\tau_0>0$. In the eigenbasis of $\tau_0$ we have $\tau_0=S^2$, and $C'=(S^{-1}\otimes1)\rho(S^{-1}\otimes1)\geq0$ has $\mathrm{Tr}_BC'=1$. So the partial transpose C of C' in the second factor belongs to a decomposable trace-preserving map, and $\rho^\Gamma=(S\otimes1)C(S\otimes1)$. Apply Theorem E (for k = K-1 Theorem A is enough). The general case follows by continuity, with $(1-\epsilon)\rho+\epsilon\,1/(mn)$ and $\epsilon\to0$. For m = 2 only k = 1 = K occurs. For m = 3, n = 2, the partial transpose has at most $(m-1)(n-1)=2$ negative eigenvalues (arXiv:1304.6775, Theorem 1). So the negativity is at most $-(w_1+w_2)$ if both are negative, and at most $s_1s_2$ if one is. Both are at most $s_1(s_2+s_3)$. QED
````

## ASSISTANT  2026-12-24T07:01:25

The record says Tomás Correia, so the initial in `proof.md` was wrong.

### TOOL CALL Bash  2026-12-24T07:01:26

````
command:
cd /WORK/PC-7700002; sed -i 's/^- J\. Correia, Zenodo/- T. Correia, Zenodo/' out/proof.md; grep -rn "J\. Correia" out | wc -l; grep -c "T\. Correia" out/proof.md; tail -n 1 out/check_output.txt; ls job.pid wait.json job.done 2>/dev/null; date -u
````

### TOOL RESULT  2026-12-24T07:01:26

````
0
1
ALL CLAIMS PASS, 8 s, numpy 2.3.4, sympy 1.14.0
Thu Dec 24 07:01:26 UTC 2026
````

## ASSISTANT  2026-12-24T07:01:27

Done.

## USER  2026-12-24T07:14:03

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-24T07:14:07

````
command:
cd /WORK/PC-7700002; date -u; ls -la | head -40; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-24T07:14:07

````
Thu Dec 24 07:14:07 UTC 2026
total 116
drwxrwxr-x   5 user user  4096 Dec 24 07:14 .
drwxrwxr-x 323 user user 20480 Dec 24 07:02 ..
-rw-rw-r--   1 user user  1095 Dec 24 04:22 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 24 04:22 input
-rw-rw-r--   1 user user 28165 Dec 24 07:01 notes.md
drwxrwxr-x   4 user user  4096 Dec 24 07:01 out
-rw-rw-r--   1 user user  7081 Dec 24 04:22 notes_plan.md
-rw-rw-r--   1 user user  1727 Dec 24 04:22 notes_literature.md
-rw-rw-r--   1 user user 10437 Dec 24 07:14 notes_review.md
drwxrwxr-x   7 user user  4096 Dec 24 07:00 scratch
   72  1917 10437 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2508.11308, Theorem 10 (ix): for normalized decomposable witnesses with 3 <= m <= n the infimum of the sum of the two smallest eigenvalues is -sqrt(2)/2 and of the three smallest is -1 (no dependence on the marginal). Next: arXiv:2609.06617 (maximum of the Ky Fan k-negativity over all states). No bound at fixed marginal for 1 < k < K was found anywhere.
[setup line removed]

# Summary

The mathematics of the main result (Theorem E) is correct as far as I could check, the checker passes, and I found no public result that contains it. I hold the release for one reason only: the comparison with the closest earlier work is incomplete and partly wrong, and one side result (Corollary H) is in a region weaker than a published bound, which the text does not say. All of this is text work of about 20 minutes. Nothing in the proofs has to change.

# Does it settle the whole question?

Question (P): is w_1 + ... + w_k >= -R_k for every m, n, k, Phi and psi?

| Part | Status | Claim that settles it |
|---|---|---|
| k = 1, all m, n, all positive maps | settled (known before, not claimed as new) | Proposition 5 |
| k = K, all m, n, all positive maps | settled (known before, not claimed as new) | Proposition 4 |
| k = 2, K-2, K-1, all m, n, maps of contractive type (all decomposable maps, Choi-type and Breuer-Hall examples) | settled on this class with the exact constant | Theorem E |
| k = 2, K-2, K-1, positive maps outside the class | partly settled (k = K-1 with an extra term of at most 0.0934 (m-2) s_{m-1}^2, m = 3 reduced to an unproved inequality (E1)) | Theorem B, Proposition F |
| m = 3, all k, all n | settled on the class, and for all positive maps when n = 2. Open for general positive maps, n >= 3, k = 2 | Corollary C |
| 2 < k < K-2, m >= 4 | not settled (k = 3 with an extra term of at most 0.0902 s_1^2 on the class, weaker bound for other k) | Corollary H, Theorem G |

No word of the question was narrowed silently. The restriction to the class and the extra terms are stated in the README, in the proof and in summary.json. "Partial result" is the right claim type.

# What I checked and how

1. Statement. Same model and conventions as the problem (Choi matrix C with Tr_B C = 1, W = (S x 1) C (S x 1), R_k the k largest products). Claim type "partial result" is right.

2. Proof, read line by line. I redid by hand: Lemma 2, Lemma 3, Proposition 5 (all three steps), Lemma 6, the whole of Section 6 (Theorem B), Lemma 8 (both cases and the four sub-cases of the 2 x 2 determinant), Lemma 9, Lemma 10, Lemma 11 (all four parts), Lemma 12, Lemma 13 (steps 1 to 3), the cases k = 2 and k = K-2 of Theorem E, Theorem G and Corollary H. I found no error. Lemma 7 and Proposition F I checked numericall
[... 7422 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T07:14:50

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'

## 07:14 REVISION (notes_review.md: HOLD, fixable). To do: F1 compare arXiv:2508.11308 Thm 10 (ix); F2 Cor H = min with Prop 4, say where -1 is better; M1 positivity of TT maps (primary source or hypothesis); M2 class is proper (idea: filtered Choi map, Q must vanish by zeros z=(1,1,0) in a limit, top eigenvalue 1.6 for beta=(16,4,1)); M3/M4 text.
E
PP=/TOOLS/read_paper.py; python3 -I $PP 2508.11308 --grep "Theorem 10\|three smallest\|two smallest\|sum of the two\|sqrt{2}" | cut -c1-300 | head -40
cat > scratch/h.py <<'E'
import numpy as np, itertools
from scipy.optimize import minimize
rng=np.random.default_rng(0)
def parts(s):
    p=sorted((s[i]*s[j] for i,j in itertools.combinations(range(len(s)),2)),reverse=True); sg=s[0] if s[3]*s[0]<=s[1]*s[2] else s[1]*s[2]/s[3]
    d=sg**2-s[1]*s[2]; E=0 if d<1e-14 else s[1]*s[2]*(sg-s[1])*(sg-s[2])/d; return sum(p[:3]),E,sum(p)
for m in (4,5,6):
    for nm,g in (('R3',lambda r,e,t:r),('R3+E',lambda r,e,t:r+e),('min',lambda r,e,t:min(r+e,t)),('E',lambda r,e,t:e),('minE',lambda r,e,t:min(e,t-r))):
        b=(0,)
        for _ in range(60):
            def f(z):
                s=np.sort(np.abs(z))[::-1]; s=s/(s[0] if nm in('E','minE') else np.linalg.norm(s)); return -g(*parts(s))
            r=minimize(f,rng.random(m),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-10,fatol=1e-13))
            if -r.fun>b[0]: s=np.sort(np.abs(r.x))[::-1]; b=(-r.fun,s/np.linalg.norm(s))
        print(m,nm,round(b[0],7),np.round(b[1],4))
E
/TOOLS/python3 -I scratch/h.py
````

### TOOL CALL WebSearch  2026-12-24T07:14:51

````
query:
Tanahashi Tomiyama "Indecomposable positive maps in matrix algebras" Canadian Mathematical Bulletin 1988 pdf

mode:
standard
````

### TOOL RESULT  2026-12-24T07:14:59

````
4 R3 1.0 [0.5774 0.5774 0.5774 0.    ]
4 R3+E 1.0148294 [0.6441 0.5409 0.5409 0.    ]
4 min 1.0146107 [0.6432 0.5413 0.5413 0.0146]
4 E 0.0901699 [0.7362 0.455  0.455  0.2094]
4 minE 0.0901699 [0.7263 0.4488 0.4488 0.2639]
5 R3 1.0 [0.5774 0.5774 0.5774 0.     0.    ]
5 R3+E 1.0148294 [0.6441 0.5409 0.5409 0.     0.    ]
5 min 1.0147199 [0.6436 0.5411 0.5411 0.0073 0.0073]
5 E 0.0901699 [0.7499 0.4635 0.4635 0.0886 0.0121]
5 minE 0.0901699 [0.7307 0.4516 0.4516 0.2391 0.0303]
6 R3 1.0 [0.5774 0.5774 0.5774 0.     0.     0.    ]
6 R3+E 1.0148294 [0.6441 0.5409 0.5409 0.     0.     0.    ]
6 min 1.0147564 [0.6438 0.5411 0.5411 0.0049 0.0049 0.0049]
6 E 0.0901699 [0.7488 0.4628 0.4628 0.0819 0.0496 0.0412]
6 minE 0.0901699 [0.7227 0.4466 0.4466 0.2264 0.1544 0.061 ]
````

### TOOL RESULT  2026-12-24T07:15:08

````
Web search results for query: "Tanahashi Tomiyama "Indecomposable positive maps in matrix algebras" Canadian Mathematical Bulletin 1988 pdf"

Links: [{"title":"indecomposable positive maps in matrix algebras","url":"https://core-cms.cambridgecore.org/core/services/aop-cambridge-core/content/view/5CF2027FBFB04CDA6BDC0F959C9351EB/S0008439500005543a.pdf/indecomposable-positive-maps-in-matrix-algebras.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/9810091v2"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/40702?nt=1"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/quant-ph/0606211"},{"title":"A Class of Linear Positive Maps in Matrix Algebras","url":"https://arxiv.org/pdf/quant-ph/0307132"},{"title":"A class of generalized positive linear maps on matrix algebras","url":"https://arxiv.org/pdf/1704.01288"},{"title":"A Class of Linear Positive Maps in Matrix Algebras","url":"https://ar5iv.arxiv.org/html/quant-ph/0307132"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/40455"},{"title":"New tools for investigating positive maps in matrix algebras","url":"https://arxiv.org/pdf/1204.6579"},{"title":"A class of generalized positive linear maps on matrix algebras","url":"https://ar5iv.labs.arxiv.org/html/1704.01288"}]

I found the paper's PDF on Cambridge Core. It appeared in Canadian Mathematical Bulletin, vol. 31(3), 1988, by Kôtarô Tanahashi and Jun Tomiyama, and its DOI is 10.4153/CMB-1988-044-4 (Canad. Math. Bull. Vol. 31 (3), 1988). The search result shows only fragments of the text, so I couldn't confirm the full contents.

From those fragments, the paper's abstract opens with a result showing that Choi's map on M3 cannot be decomposed in the way the paper examines (the snippet is cut off). The paper defines a family of maps Tₙ on Mₙ and studies whether positive maps split into an n-positive part plus a 2-copositive part. Later literature describes this paper as a source of "atomic" indecomposable maps, a stronger form of indecomposability. For example, one survey notes that Tanahashi and Tomiyama showed the atomic property of the map in question.

To get the full text, use the Cambridge Core PDF link returned in the search, or the DOI above.


````

### TOOL CALL Bash  2026-12-24T07:15:25

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
F2: min with Prop 4 is NOT enough (max stays 1.0146 for m=4, ->1.0148 for large m). BETTER: Theorem G with t=s4/s1 directly: excess = s4(s1-s2)(s1-s3)/(s1-s4) in case s1s4<=s2s3. Unified E=s4(sig-s2)(sig-s3)/(sig-s4), sig=min(s1,s2s3/s4). E=0 at s4=0.
E
python3 - <<'E'
t=open('scratch/h.py').read()
t=t.replace("d=sg**2-s[1]*s[2]; E=0 if d<1e-14 else s[1]*s[2]*(sg-s[1])*(sg-s[2])/d","d=sg-s[3]; E=0 if d<1e-12 else s[3]*(sg-s[1])*(sg-s[2])/d")
open('scratch/h2.py','w').write(t)
E
/TOOLS/python3 -I scratch/h2.py
PP=/TOOLS/read_paper.py; F=/PAPERS/2508.11308.txt; ls -la $F; head -12 $F | cut -c1-700; grep -n -i "theorem 10\|lowest\|smallest" $F | cut -c1-220 | head -40
````

### TOOL CALL WebFetch  2026-12-24T07:15:26

````
url:
https://core-cms.cambridgecore.org/core/services/aop-cambridge-core/content/view/5CF2027FBFB04CDA6BDC0F959C9351EB/S0008439500005543a.pdf/indecomposable-positive-maps-in-matrix-algebras.pdf

prompt:
Quote exactly: the abstract, the definition of the family of maps (tau_{n,k} or similar) on M_n, and any theorem or statement that these maps are positive, with theorem numbers and range of k. Also any statement about indecomposability or atomicity.
````

### TOOL RESULT  2026-12-24T07:15:35

````
4 R3 1.0 [0.5774 0.5774 0.5774 0.    ]
4 R3+E 1.0 [0.5774 0.5774 0.5774 0.    ]
4 min 1.0 [0.5774 0.5774 0.5774 0.    ]
4 E 0.0901699 [0.7236 0.4472 0.4472 0.2764]
4 minE 0.0901699 [0.7236 0.4472 0.4472 0.2764]
5 R3 1.0 [0.5774 0.5774 0.5774 0.     0.    ]
5 R3+E 1.0 [0.5774 0.5774 0.5774 0.     0.    ]
5 min 1.0 [0.5774 0.5774 0.5774 0.     0.    ]
5 E 0.0901699 [0.7128 0.4405 0.4405 0.2723 0.1722]
5 minE 0.0901699 [0.7216 0.446  0.446  0.2756 0.0747]
6 R3 1.0 [0.5774 0.5774 0.5774 0.     0.     0.    ]
6 R3+E 1.0 [0.5774 0.5774 0.5774 0.     0.     0.    ]
6 min 1.0 [0.5774 0.5774 0.5774 0.     0.     0.    ]
6 E 0.0901699 [0.7127 0.4404 0.4404 0.2722 0.1689 0.0387]
6 minE 0.0901699 [0.7213 0.4458 0.4458 0.2755 0.0682 0.0404]
-rw-rw-r-- 1 user user 86315 Dec 23 15:52 /PAPERS/2508.11308.txt
# Spectral characterizations of entanglement witnesses

arXiv:2508.11308 (fetched 2026-12-23)

## Abstract

We present a systematic investigation of the spectral properties of entanglement witnesses (EWs). Specifically, we analyze the infimum and supremum of the largest eigenvalue, the smallest eigenvalue, the negativity (defined as the absolute value of the sum of negative eigenvalues), and the squared Frobenius norm of a unit-trace (normalized) entanglement witness, along with the conditions under which these values are attained. Our study provides distinct characterizations for decomposable (DEWs) and nondecomposable entanglement witnesses (NDEWs). While these two classes share many spectral similarities, we reveal a fundamental divergence by proving that the infimum of the smallest eigenvalue 

Full text source: arxiv html

# Spectral characterizations of entanglement witnesses

7:We present a systematic investigation of the spectral properties of entanglement witnesses (EWs). Specifically, we analyze the infimum and supremum of the largest eigenvalue, the smallest eigenvalue, the negativity (de
29:We present a systematic investigation of the spectral properties of entanglement witnesses (EWs). Specifically, we analyze the infimum and supremum of the largest eigenvalue, the smallest eigenvalue, the negativity (d
59:For DEWs, we establish necessary and sufficient conditions for the attainment of these infima and suprema. Additionally, by introducing two new absolutely PPT states, we determine the infimum of the sum of the two and
61:Table 1: Suprema and infima on the largest eigenvalue $\lambda_{1}$, smallest eigenvalue $\lambda_{mn}$, the negativity ${\cal N}(W)$, and $\mathop{\rm Tr}(W^{2})$ in terms of trace-one (normalized) DEWs and NDEWs in 
112:The rest of this paper is organized as follows. In Sec. II , we introduce the basic knowledge and facts relevant to this paper. In Sec. III , we characterize the spectral properties for DEWs and NDEWs in Theorem 10 a
412:###### Theorem 10
463:We have seen from Theorem 10 (iii) and Theorem 11 (iv) that the infimum of $\lambda_{mn}$ can be attained by DEWs but not by NDEWs, which reveals a difference between their spectral properties.
484:Given an $m\times n$ EW $W$, one defines a mirrored operator $W_{M}=\mu I_{mn}-W$, where $\mu$ is the smallest number such that $W_{M}$ is block-positive. Equivalently, we have $\mu=\sup_{|a,b\rangle,\lVert a\rVert=\
503:Assume that $\lambda_{mn}(W)=-\frac{1}{2}$. Following from Theorem 11 (iv), $W$ must be decomposable. Consequently, following Theorem 10 (iv), we obtain that $W$ must be the partial transpose of a pure entangled stat
506:Lemma 8 (i) and Theorem 10 (vi) indicate that $\mathop{\rm Tr}(W^{2})\leq 1$ and ${\cal N}(W)\leq\frac{1}{2}$.
507:Firstly, suppose $W$ satisfies $\mathop{\rm Tr}(W^{2})=1$. Then from Theorem 10 (ii), it must be the partial transpose of a pure entangled state, which implies that $W_{M}$ cannot be an EW. Next, suppose $W$ is an $m
540:largest eigenvalue, smallest eigenvalue, negativity and squared Frobenius norm of a normalized EWs. For DEWs, the characterization is complete. Specifically, all infima and 
[... 965 more characters cut ...]
````

### TOOL RESULT  2026-12-24T07:15:35

````
getaddrinfo ENOTFOUND core-cms.cambridgecore.org
````

### TOOL CALL Bash  2026-12-24T07:15:53

````
command:
cd /WORK/PC-7700002; F=/PAPERS/2508.11308.txt; sed -n 59p $F | cut -c1-900; sed -n 330,462p $F | grep -v '^$' | cut -c1-420 | head -75
mkdir -p dl/tt; for u in "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5CF2027FBFB04CDA6BDC0F959C9351EB/S0008439500005543a.pdf/indecomposable-positive-maps-in-matrix-algebras.pdf" "https://doi.org/10.4153/CMB-1988-044-4"; do curl -sL -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/tt/$(echo $u | md5sum | cut -c1-6) -w "%{http_code} %{content_type} %{url_effective}\n" "$u"; done; file dl/tt/*; which pdftotext
````

### TOOL CALL Bash  2026-12-24T07:15:55

````
command:
cd /WORK/PC-7700002; python3 -I /TOOLS/list_issues.py PC-11171 | head -3; python3 -I /TOOLS/list_issues.py PC-7700002 | head -3; F=/PAPERS/2508.11308.txt; grep -n "(ix)" $F | cut -c1-900; grep -n "2508.11308" out/*.md out/summary.json | cut -c1-500; grep -n "Theorem G\|Corollary H\|E(s)\|0.0902\|Tanahashi" out/proof.md | cut -c1-140
````

### TOOL RESULT  2026-12-24T07:15:59

````
Exit code 1
For DEWs, we establish necessary and sufficient conditions for the attainment of these infima and suprema. Additionally, by introducing two new absolutely PPT states, we determine the infimum of the sum of the two and three smallest eigenvalues of a normalized DEW. Our analysis reveals that while many of the aforementioned properties are consistent between DEWs and NDEWs, there are some notable differences. In particular, we find that the infimum of $\lambda_{\text{min}}(W)$ can be attained by DEWs, but remains unattainable for NDEWs.
(i) From [ 43 ] , any block-positive matrix $W$ satisfies that
$\displaystyle\mathop{\rm Tr}(W^{2})\leq\mathop{\rm Tr}(W)^{2}.$
(9)
So we have $\mathop{\rm Tr}(W^{2})\leq 1$. Further, since $\lambda_{mn}<0$ by definition of EWs, we have
$\mathop{\rm Tr}(W^{2})\geq\frac{1}{mn-1}(1-\lambda_{mn})^{2}+\lambda_{mn}^{2}>\frac{1}{mn-1}$,
where the first inequality follows from the Cauchy-Schwarz inequality. Thus the claim holds.
(ii) The inequality $\lambda_{mn}<0$ holds by definition. Let $U$ be the order-$mn$ unitary matrix such that
$\displaystyle UWU^{\dagger}=\mathop{\rm diag}(\lambda_{mn},\cdots,\lambda_{1}).$
(10)
Since $\zeta_{2}\in{\cal AS}_{m,n}$ from ( 2 ), we have
$\mathop{\rm Tr}(UWU^{\dagger}\cdot\zeta_{2})=\frac{1}{mn+2}(2\lambda_{mn}+1)=\mathop{\rm Tr}(W\cdot U^{\dagger}\zeta_{2}U)\geq 0$, as $U^{\dagger}\zeta_{2}U$ is separable. This implies that $\lambda_{mn}\geq-\frac{1}{2}$. Suppose $\lambda_{mn}=-\frac{1}{2}$.
Then we have $\mathop{\rm Tr}(W\cdot U^{\dagger}\zeta_{2}U)=0$, where $U^{\dagger}\zeta_{2}U$ is a full-rank separable state. This implies that $W$ possesses the spanning property, and thus is optimal.
(iii) If $\lambda_{1}\leq\frac{1}{mn-1}$, then the normalized condition implies that $\lambda_{mn}\geq 0$, which contradicts with the definition of EWs. The inequality $\lambda_{1}<1$ directly follows from ( 9 ).
(iv) We first prove (a). For the two-qubit case, the result follows from [ 27 , Theorem 3] . For $2\times n$ ($n>2$) systems, assume that
there exists a EW $W$ such that $\lambda_{2}(W)+\lambda_{2n}(W)<0$. Up to local unitary equivalence, we can assume the eigenvector corresponding to $\lambda_{2n}(W)$ is $\cos t|11\rangle+\sin t|22\rangle$ with $t\in(0,\pi/2)$.
Projecting $W$ onto the subspace spanned by $\{|1\rangle,|2\rangle\}\otimes\{|1\rangle,|2\rangle\}$, we obtain a $2\times 2$ block-positive matrix $W^{\prime}$. One can verify that $\lambda_{4}(W^{\prime})=\lambda_{2n}(W)<0$. Thus $W^{\prime}$ is a two-qubit EW.
Further, using Lemma 1 (v), we have $\lambda_{2}(W^{\prime})\leq\lambda_{2}(W)$. This implies that $\lambda_{2}(W^{\prime})+\lambda_{4}(W^{\prime})<0$, which leads to a contradiction. Thus the claim holds.
We next prove (b). According to ( 3 ), the (unnormalized) state $\gamma:=\mathop{\rm diag}(3+2\sqrt{2},\cdots,3+2\sqrt{2},1,1)\in{\cal AS}_{2,n}$.
Combining with the expression ( 10 ), we have $\mathop{\rm Tr}(UWU^{\dagger}\cdot\gamma)\geq 0$, from which the desired result follows.
Finally, the proof of (c) is similar to that of (b), noting that the (unnormalized) state $\mathop{\rm diag}(3,\cdots 3,1,\cdots,1)\in{\cal AS}_{2,n}$, where the multiplicity of eigenvalue 3 is $2n-k+1$, again by ( 3 ).
(v) The proof is similar to that of (ii). Suppose $W$ has $m^{2}-k$ negative eigenvalues, where $2m-1\leq k\leq m^{2}-1$ follows from Lemma 4 (ii). By the expression of ( 10 ), we have
$\displaystyle\mathop{\rm Tr}(UWU^{\dagger}\cdot\zeta_{1})=1+\frac{2}{m-1}(\lambda_{m^{2}}+\cdots+\lambda_{k+1})=\mathop{\rm Tr}(W\cdot U^{\dagger}\zeta_{1}U)\geq 0,$
(11)
where $\zeta_{1}$ in ( 1 ) is absolutely separable for $l=m^{2}-k$.
Let ${\cal N}(W)=\frac{m-1}{2}$. Then from ( 11 ) we have $\mathop{\rm Tr}(W\cdot U^{\dagger}\zeta_{1}U)=0$, where $U^{\dagger}\zeta_{1}U$ is a full-rank separable state. This already implies that $W$ is optimal. On the other hand, we have $\sum_{i=1}^{k}\lambda_{i}=\frac{m+1}{2}$ and $\sum_{i=k+1}^{m^{2}}\lambda_{i}=\frac{1-m}{2}
[... 6339 more characters cut ...]
````

### TOOL RESULT  2026-12-24T07:16:00

````
0 issue(s) name PC-11171
0 issue(s) name PC-7700002
436:(ix) For $3\leq m\leq n$, the infima of $\lambda_{mn}+\lambda_{mn-1}$ and $\lambda_{mn}+\lambda_{mn-1}+\lambda_{mn-2}$
461:(ix) The infimum of ${\cal N}(W)$ is $0$ and not attainable.
657:(ix) Let $U$ be the order-$mn$ unitary matrix such that $UWU^{\dagger}=\mathop{\rm diag}(\lambda_{mn},\cdots,\lambda_{1})$. Recalling from Lemma 7 that $\rho_{1}\in{\cal AP}_{m,n}$ and thus $U^{\dagger}\rho U$ is PPT, since $W$ is decomposable, we have
910:(ix) Using Lemma 9 , there exists NDEW $W$ whose eigenvalue vector can be arbitrarily close to $(1,0,\cdots,0)$, which implies that ${\cal N}(W)$ can be arbitrarily close to 0. On the other hand, ${\cal N}(W)>0$ by the definitions of EWs.
out/proof.md:329:- Lemma 8 of arXiv:2508.11308 gives $w_1\ge-1/2$ for unit-trace witnesses, bounds on sums of lowest eigenvalues for m = 2, and the total bound $(m-1)/2$ for m = n. These bounds do not depend on the marginal.
out/sources.md:4:2. "Spectral characterizations of entanglement witnesses", arXiv:2508.11308, https://arxiv.org/abs/2508.11308. Lemma 8 (spectral bounds for witnesses) for comparison, and the statement on decomposability for mn <= 6.
out/summary.json:11:  "Spectral characterizations of entanglement witnesses, arXiv:2508.11308, https://arxiv.org/abs/2508.11308, Lemma 8 for comparison and decomposability for mn <= 6",
17:3. every trace-preserving map $X\mapsto\Phi_0(AXA^*)$, where $\Phi_0=\frac1{q-1}\gamma_{q,l}$ on $M_q$, $q\ge3$, $1\le l\le q-2$, with th
24:**Theorem G (all k).** Let $m\ge2$, let $\Phi$ be positive, trace preserving and of contractive type, let $s_1>0$ and $u_i=s_i/s_1$. For 
27:**Corollary H (k = 3 up to a small term).** Let $m\ge4$ and let $\Phi$ be as in Theorem G. Then $w_1+w_2+w_3\ge-R_3(s)-E(s)$, where E(s) 
28:$$E(s)=\frac{s_2s_3(\sigma-s_2)(\sigma-s_3)}{\sigma^2-s_2s_3}\quad(\text{and }E(s)=0\text{ if }\sigma^2=s_2s_3).$$
29:We have $0\le E(s)\le\frac{5\sqrt5-11}2\,\sigma^2\le0.0902\,s_1^2$, and E(s) = 0 if $s_1=s_2$ or $s_3=s_4$.
98:For a set E of pairs $i<j$ put $R_E(s)=\sum_{(i,j)\in E}s_is_j$.
100:**Lemma 6.** Let C be block positive with $\tau=1$, let $k\le mn$, and let i be an index such that E contains every pair that contains i
104:because $x_{ij}\le1$ (Lemma 1), $s_j\ge0$ and $M_{ii}\ge0$. The right side is $R_E(s)-R_E(s')$. QED
106:Now let $m\ge3$ and k = K-1. Let E be the set of all pairs except (m-1,m). If $s_1\ge\dots\ge s_m$, the product $s_{m-1}s_m$ is a smalle
221:(Positivity of $\Phi_0$ is a hypothesis in part 2. In part 3 it is the theorem of Tanahashi and Tomiyama quoted above. In part 4 it hold
266:*Proof for k = K-2.* The two smallest products are $s_{m-1}s_m$ and $s_{m-2}s_m$. Let E be the set of all pairs except these two. Then $
268:For k = K-2 and p = m-2 we have $K=K_p+2p+1$, so $k-K_p-p=p-1=m-3$. The right side is $K_p+(m-2)a+(m-3)t=R_E(s)$. QED
270:**Proof of Theorem G.** By Lemma 10 let C be block positive with $\tau=1$ and $-1\le C\le1$, and put $H=-C$. By homogeneity let $s_1=1$,
282:**Proof of Corollary H.** Let C be as in the proof of Theorem G. Note $R_3(s)=s_1s_2+s_1s_3+\max(s_1s_4,s_2s_3)$. If $s_3=0$ then $R_3(s
292:Indeed $(a-t)(c-t)=ac(1-a)(1-c)$, and $\sigma^2ac(1-a)(1-c)/(1-ac)=E(s)$. The case t = 1 follows from $W=C\geq -1$.
294:*Step 2 (Theorem G).* Let $t<1$. Theorem G for $s=(1,a,c,t,\dots,t)$ and this t gives
297:*Step 3 (size of E).* Let $g=\sqrt{ac}<1$. From $a+c\ge2g$ we get $(1-a)(1-c)\le(1-g)^2$, so $E/\sigma^2\le g^2(1-g)/(1+g)$. The derivat
336:New here: Theorem E (k = 2, k = K-2 and k = K-1, for a class that contains all decomposable maps, the generalized Choi maps and the Breu
340:1. $2<k<K-2$ for $m\ge4$, also for decomposable maps. The first open case is m = 4, k = 3, where Corollary H has the extra term E(s). Fo
````

### TOOL CALL Bash  2026-12-24T07:16:08

````
command:
cd /WORK/PC-7700002/dl/tt; mv 9fc3ba tt.pdf; pdftotext -layout tt.pdf tt.txt 2>/dev/null; wc tt.txt; grep -n -i "positive\b.*map\|theorem\|lemma" tt.txt | cut -c1-200 | head -50
````

### TOOL RESULT  2026-12-24T07:16:08

````
wc: tt.txt: No such file or directory
grep: tt.txt: No such file or directory
````

### TOOL CALL Read  2026-12-24T07:16:09

````
file_path:
/WORK/PC-7700002/dl/tt/tt.pdf

pages:
1-4
````

### TOOL RESULT  2026-12-24T07:16:09

````
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
````

## ASSISTANT  2026-12-24T07:16:11

The publisher's PDF downloads, but this machine has no PDF renderer. I'll see whether its text layer or page images can be read with plain Python.

### TOOL CALL Bash  2026-12-24T07:16:15

````
command:
cd /WORK/PC-7700002; P=/TOOLS/python3; for q in python3 $P; do $q -I -c "
import importlib
for m in ('fitz','pypdf','PyPDF2','pdfminer','pdfplumber','PIL','pikepdf'):
    try: importlib.import_module(m);print(m)
    except Exception: pass"; done; which gs mutool qpdf convert
cat > scratch/pdf.py <<'E'
import re,zlib,sys
d=open(sys.argv[1],'rb').read(); n=0
for m in re.finditer(rb'(\d+) 0 obj(.*?)stream\r?\n',d,re.S):
    h=m.group(2)[-400:]; e=d.find(b'endstream',m.end()); b=d[m.end():e]
    f=re.findall(rb'/Filter\s*\[?\s*/(\w+)',h); t=re.findall(rb'/Subtype\s*/(\w+)|/Width (\d+)|/Height (\d+)',h); info=''
    if f==[b'FlateDecode']:
        try: b=zlib.decompress(b)
        except Exception as x: 
            try: b=zlib.decompressobj().decompress(b)
            except Exception: pass
        info=b[:70]
    n+=1
    if n<45: print(m.group(1),f,t,len(b),info)
E
python3 -I scratch/pdf.py dl/tt/tt.pdf | cut -c1-200; sed 's/<[^>]*>/ /g' dl/tt/d72c2d | grep -i -A3 "abstract" | tr -s ' \n' | cut -c1-900 | head -20
````

### TOOL RESULT  2026-12-24T07:16:16

````
PIL
/usr/bin/gs
/usr/bin/convert
b'1' [] [(b'XML', b'', b'')] 930 
b'5' [b'FlateDecode'] [] 2 b'q\n'
b'17' [b'FlateDecode'] [] 17590 b'q\r469.920 0 0 719.040 0 0 cm \r/im308 Do\rQ \rBT\r1 0 0 1 65.640 654.960 T'
b'18' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'19' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'22' [b'FlateDecode'] [] 15805 b'q\r468.480 0 0 719.040 0 0 cm \r/im309 Do\rQ \rBT\r1 0 0 1 194.520 646.920 '
b'23' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'24' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'27' [b'FlateDecode'] [] 14072 b'q\r472.800 0 0 721.800 0 0 cm \r/im310 Do\rQ \rBT\r1 0 0 1 69.480 653.040 T'
b'28' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'29' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'32' [b'FlateDecode'] [] 13267 b'q\r471 0 0 719.760 0 0 cm \r/im311 Do\rQ \rBT\r1 0 0 1 53.520 647.880 Tm\r99'
b'33' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'34' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'37' [b'FlateDecode'] [] 14105 b'q\r472.440 0 0 720.600 0 0 cm \r/im312 Do\rQ \rBT\r1 0 0 1 64.320 651.120 T'
b'38' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'39' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'42' [b'FlateDecode'] [] 14766 b'q\r469.560 0 0 719.760 0 0 cm \r/im313 Do\rQ \rBT\r1 0 0 1 50.160 646.200 T'
b'43' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'44' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'47' [b'FlateDecode'] [] 13668 b'q\r469.200 0 0 719.520 0 0 cm \r/im314 Do\rQ \rBT\r1 0 0 1 66.600 648.480 T'
b'48' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'49' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'52' [b'FlateDecode'] [] 11297 b'q\r470.640 0 0 718.560 0 0 cm \r/im315 Do\rQ \rBT\r1 0 0 1 51.240 646.680 T'
b'53' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'54' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'57' [b'FlateDecode'] [] 12284 b'q\r469.560 0 0 717.840 0 0 cm \r/im316 Do\rQ \rBT\r1 0 0 1 63.360 648.240 T'
b'58' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'59' [b'FlateDecode'] [(b'Link', b'', b'')] 2 b'q\n'
b'62' [b'FlateDecode'] [] 18011 b'q\r469.200 0 0 717.600 0 0 cm \r/im317 Do\rQ \rBT\r1 0 0 1 47.520 644.880 T'
b'63' [b'FlateDecode'] [] 345 b'Q\nBT\n/F11 6 Tf\n/DeviceRGB cs\n0.0039215689 0.4470588267 0.8117647171 sc'
b'64' [b'CCITTFaxDecode'] [(b'Type0', b'', b''), (b'', b'3916', b''), (b'', b'', b'5992'), (b'Image', b'', b'')] 87934 
b'77' [b'CCITTFaxDecode'] [(b'', b'3904', b''), (b'', b'', b'5992'), (b'Image', b'', b'')] 67421 
b'79' [b'CCITTFaxDecode'] [(b'', b'3940', b''), (b'', b'', b'6015'), (b'Image', b'', b'')] 41839 
b'81' [b'CCITTFaxDecode'] [(b'', b'3925', b''), (b'', b'', b'5998'), (b'Image', b'', b'')] 52778 
b'83' [b'CCITTFaxDecode'] [(b'', b'3937', b''), (b'', b'', b'6005'), (b'Image', b'', b'')] 59967 
b'85' [b'CCITTFaxDecode'] [(b'', b'3913', b''), (b'', b'', b'5998'), (b'Image', b'', b'')] 56132 
b'87' [b'CCITTFaxDecode'] [(b'', b'3910', b''), (b'', b'', b'5996'), (b'Image', b'', b'')] 55988 
b'89' [b'CCITTFaxDecode'] [(b'', b'3922', b''), (b'', b'', b'5988'), (b'Image', b'', b'')] 33331 
b'91' [b'CCITTFaxDecode'] [(b'', b'3913', b''), (b'', b'', b'5982'), (b'Image', b'', b'')] 48791 
b'93' [b'CCITTFaxDecode'] [(b'', b'3910', b''), (b'', b'', b'5980'), (b'Image', b'', b'')] 91945 
b'95' [b'FlateDecode'] [] 626 b'/CIDInit /ProcSet findresource begin\n12 dict begin\n\nbegincmap\n/CIDSyst'
b'98' [b'FlateDecode'] [] 186 b'\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00
[... 3248 more characters cut ...]
````

## ASSISTANT  2026-12-24T07:16:18

It's a scan, and Ghostscript is installed, so I can render the pages in safe mode and read them.

### TOOL CALL Bash  2026-12-24T07:16:19

````
command:
cd /WORK/PC-7700002; gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pnggray -r100 -dFirstPage=1 -dLastPage=4 -dTextAlphaBits=4 -dGraphicsAlphaBits=4 -sOutputFile=dl/tt/p%d.png dl/tt/tt.pdf; ls -la dl/tt
````

### TOOL RESULT  2026-12-24T07:16:19

````
total 1780
drwxrwxr-x 2 user user    4096 Dec 24 07:16 .
drwxrwxr-x 3 user user    4096 Dec 24 07:15 ..
-rw-rw-r-- 1 user user 1030189 Dec 24 07:15 d72c2d
-rw-rw-r-- 1 user user   27800 Dec 24 07:16 p1.png
-rw-rw-r-- 1 user user   24903 Dec 24 07:16 p2.png
-rw-rw-r-- 1 user user   18992 Dec 24 07:16 p3.png
-rw-rw-r-- 1 user user   21388 Dec 24 07:16 p4.png
-rw-rw-r-- 1 user user  667933 Dec 24 07:15 tt.pdf
````

### TOOL CALL Read  2026-12-24T07:16:21

````
file_path:
/WORK/PC-7700002/dl/tt/p1.png
````

### TOOL RESULT  2026-12-24T07:16:21

````
[image]
````

### TOOL CALL Read  2026-12-24T07:16:22

````
file_path:
/WORK/PC-7700002/dl/tt/p2.png
````

### TOOL RESULT  2026-12-24T07:16:22

````
[image]
````

### TOOL CALL Read  2026-12-24T07:16:22

````
file_path:
/WORK/PC-7700002/dl/tt/p3.png
````

### TOOL RESULT  2026-12-24T07:16:22

````
[image]
````

## ASSISTANT  2026-12-24T07:16:25

That's useful: their Theorem 1 proves positivity only for l = 1. Our text credits them with the whole family, so I'll check whether a later theorem covers general l.

### TOOL CALL Bash  2026-12-24T07:16:27

````
command:
cd /WORK/PC-7700002; gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pnggray -r80 -dFirstPage=4 -dLastPage=9 -dTextAlphaBits=4 -dGraphicsAlphaBits=4 -sOutputFile=dl/tt/q%d.png dl/tt/tt.pdf; convert dl/tt/q1.png dl/tt/q2.png dl/tt/q3.png +append dl/tt/a.png; convert dl/tt/q4.png dl/tt/q5.png dl/tt/q6.png +append dl/tt/b.png; python3 -I /TOOLS/read_paper.py 1706.07945 --grep "Tanahashi\|gamma\|Ha\b\|atomic" | cut -c1-420 | head -24
````

### TOOL RESULT  2026-12-24T07:16:28

````
(Bash completed with no output)
````

### TOOL CALL Read  2026-12-24T07:16:28

````
file_path:
/WORK/PC-7700002/dl/tt/a.png
````

### TOOL RESULT  2026-12-24T07:16:28

````
[image]
````

### TOOL CALL Read  2026-12-24T07:16:28

````
file_path:
/WORK/PC-7700002/dl/tt/b.png
````

### TOOL RESULT  2026-12-24T07:16:28

````
[image]
````

### TOOL CALL Bash  2026-12-24T07:16:38

````
command:
cd /WORK/PC-7700002; cat >> notes.md <<'E'
07:18 M1: opened TT 1988 (dl/tt): Theorem 1 = positivity for l=1 ONLY; for general k they say not established. Our text misattributed. Fix: positivity hypothesis in part 3, l=1 cited, general l only if Yamagami (Cyclic inequalities) can be opened.
Cor H new E proven: R_3+E<=|s|^2 (so >= -1 bound recovered). Class proper: filtered Choi map beta=(16,4,1).
E
python3 -I /TOOLS/read_paper.py 1706.07945 --lines 361-378 | cut -c1-900
mkdir -p dl/yam; for u in "https://www.ams.org/journals/proc/1993-118-02/S0002-9939-1993-1128733-2/S0002-9939-1993-1128733-2.pdf"; do curl -sL -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/yam/y.pdf -w "%{http_code} %{content_type}\n" "$u"; done; file dl/yam/y.pdf
````

### TOOL RESULT  2026-12-24T07:16:38

````
361: ### 5.1. The Choi map
  362: 
  363: Going into the discussion of concrete maps on low dimensional structures let us begin with the general form of the following family of maps $\displaystyle\rm C$ $\displaystyle\rm C$ $\gamma_{n,k}:M_{n}({\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  364: $ $}}})\to M_{n}({\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  365: $ $}}})$ given by Tanahashi and Tomiyama [ 27 ] , see also [ 28 ] :
  366: 
  367: (5.1)
  368: 
  369: $\gamma_{n,k}(a)=(n-k)\epsilon(a)+\sum_{i=1}^{k}\epsilon(s^{i}as^{i*})-a,$
  370: 
  371: where $n\geq 1$, $1\leq k\leq n-2$, $\epsilon$ is the projection on the diagonal part of $\displaystyle\rm C$ $M_{n}({\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  372: $ $}}})$, and finally $S$ is the rotation such that $Se_{i}=e_{i+1}$ (mod $n$; $\{e_{i}\}$ is a canonical basis in $\displaystyle\rm C$ ${\hbox{\hbox to0.0pt{\kern 6.33339pt\vrule height=6.14993pt\hss}\hbox{
  373: $ $}}}^{n}$).
  374: 
  375: Obviously, $\gamma_{n,k}$ is a difference of two completely positive maps. As we wish to consider the original Choi map (so $3$-dimensional case) we restrict ourselves to the case $n=3$. Consequently, we will examine the map
  376: 
  377: (5.2)
  378: 
403 text/html; charset=UTF-8
dl/yam/y.pdf: HTML document, ASCII text, with very long lines (14619)
````

### TOOL CALL WebSearch  2026-12-24T07:16:38

````
query:
Yamagami "Cyclic inequalities" Proceedings American Mathematical Society 1993 positivity of Tanahashi Tomiyama maps tau_{n,k}

mode:
standard
````

### TOOL RESULT  2026-12-24T07:16:44

````
Web search results for query: "Yamagami "Cyclic inequalities" Proceedings American Mathematical Society 1993 positivity of Tanahashi Tomiyama maps tau_{n,k}"

Links: [{"title":"Crossref Citations","url":"https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/indecomposable-positive-maps-in-matrix-algebras/5CF2027FBFB04CDA6BDC0F959C9351EB"},{"title":"Criteria of positivity for linear maps constructed from permutation pairs","url":"https://arxiv.org/pdf/1302.0175"},{"title":"Some cyclic and other inequalities. III","url":"https://cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/some-cyclic-and-other-inequalities-iii/7C6D95CD0B5FB84EC931EC94D144ABD6"},{"title":"Two Cyclic Inequalities","url":"https://www.cut-the-knot.org/m/Algebra/CyclicInequality1.shtml"},{"title":"some cyclic inequalities","url":"https://cambridge.org/core/services/aop-cambridge-core/content/view/3FD49649CC5B915956595502A8B845D0/S0013091500010221a.pdf/some-cyclic-inequalities.pdf"},{"title":"a cyclic inequality and an extension of it i","url":"https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/126BB1D7960C66BF1E88601622938FAA/S0013091500014516a.pdf/a-cyclic-inequality-and-an-extension-of-it-i.pdf"},{"title":"Crossref Citations","url":"https://cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/cyclic-inequality-and-an-extension-of-it-i/126BB1D7960C66BF1E88601622938FAA"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/some-cyclic-inequalities/3FD49649CC5B915956595502A8B845D0"},{"title":"some cyclic inequalities","url":"https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/3FD49649CC5B915956595502A8B845D0/S0013091500010221a.pdf/some-cyclic-inequalities.pdf"},{"title":"On Pompeiu-Cebysev type inequalities for positive linear maps of selfadjoint operators in inner product spaces","url":"https://arxiv.org/pdf/1811.07716"}]

The search confirmed the bibliographic record for the 1993 paper but did not surface anything on the Tanahashi–Tomiyama maps τ_{n,k} or their positivity.

- **Citation confirmed:** Yamagami's "Cyclic inequalities" appears in the *Proceedings of the American Mathematical Society* in 1993, Vol. 118, Issue 2, p. 521. This comes from a Cambridge reference list for a paper on indecomposable positive maps in matrix algebras, which cites it alongside later work on that topic. Yamagami, Shigeru 1993. Cyclic inequalities. Proceedings of the American Mathematical Society, Vol. 118, Issue 2.
- **Related context:** A 2013 arXiv paper on positivity criteria for linear maps built from permutation pairs says it establishes two cyclic like inequalities, which are needed to establish the criteria for a D-type linear map induced from a pair of permutations to be positive. It does not mention Yamagami, and I could not confirm from it whether that lemma is the same as Yamagami's result.
- **Not found:** None of the results discuss the Tanahashi–Tomiyama maps τ_{n,k}, so I cannot say whether Yamagami's paper proves their positivity. The Tanahashi–Tomiyama maps and Yamagami's paper would need to be checked directly, for example via the AMS site or MathSciNet.


````

### TOOL CALL Bash  2026-12-24T07:17:19

````
command:
cd /WORK/PC-7700002; cp -r out scratch/out_backup4; sed -n 13,40p out/proof.md | cut -c1-620; echo; sed -n 196,200p out/proof.md | cut -c1-500; sed -n 221p out/proof.md; sed -n 282,303p out/proof.md | cut -c1-260; sed -n 325,342p out/proof.md | cut -c1-900; grep -n "E3\|em \|g3\|Theorem G\|Corollary H" out/verify.py | cut -c1-230; sed -n 8,30p out/summary.json | cut -c1-400; grep -n "Tanahashi" -r out | cut -c1-160
````

### TOOL RESULT  2026-12-24T07:17:19

````
**Theorem E.** Let $m\ge3$ and let $\Phi$ be positive, trace preserving and of contractive type. Then $w_1+\dots+w_k\ge-R_k(s)$ for every $k\in\{1,2,K-2,K-1,K\}$ with $k\le mn$. For m = 4 these are all k except k = 3. The transposition gives equality for every s. The following maps are of contractive type:

1. every decomposable map,
2. every trace-preserving map $X\mapsto\Phi_0(AXA^*)$ (A any matrix of fitting size), where $\Phi_0:M_3\to M_3$ is a positive generalized Choi map $\Phi_0(X)_{ii}=\frac12(aX_{ii}+bX_{i+1,i+1}+cX_{i+2,i+2})$, $\Phi_0(X)_{ij}=-\frac12X_{ij}$ for $i\ne j$, with $a+b+c=2$, $0\le a\le1$, $b,c\ge0$ (indices mod 3),
3. every trace-preserving map $X\mapsto\Phi_0(AXA^*)$, where $\Phi_0=\frac1{q-1}\gamma_{q,l}$ on $M_q$, $q\ge3$, $1\le l\le q-2$, with the maps $\gamma_{q,l}(X)=(q-l)\epsilon(X)+\sum_{i=1}^l\epsilon(\sigma^iX\sigma^{i*})-X$ of Tanahashi and Tomiyama ($\epsilon$ is the diagonal part, $\sigma$ the cyclic shift, see arXiv:1706.07945, Section 5.1),
4. every trace-preserving map $X\mapsto\Phi_0(AXA^*)$, where $\Phi_0(X)=\frac1{q-2}(\mathrm{Tr}X\,1-X-UX^TU^*)$ is a Breuer-Hall map on $M_q$, q even, $q\ge4$, U unitary with $U^T=-U$.

Sums of such maps with a trace-preserving sum are also of contractive type, because the condition $C'\le(\mathrm{Tr}_BC')\otimes1$ is additive.

The class contains maps that are not decomposable, for example the Choi map (a,b,c) = (1,1,0) (Section 7).

**Theorem G (all k).** Let $m\ge2$, let $\Phi$ be positive, trace preserving and of contractive type, let $s_1>0$ and $u_i=s_i/s_1$. For every $k\le mn$ and every $0<t<1$
$$w_1+\dots+w_k\ \ge\ -s_1^2\Big[kt+\frac1{1-t}\sum_{i<j}(u_i-t)_+(u_j-t)_+\Big].$$

**Corollary H (k = 3 up to a small term).** Let $m\ge4$ and let $\Phi$ be as in Theorem G. Then $w_1+w_2+w_3\ge-R_3(s)-E(s)$, where E(s) = 0 if $s_3=0$, and otherwise with $\sigma=\min(s_1,s_2s_3/s_4)$ (and $\sigma=s_1$ if $s_4=0$)
$$E(s)=\frac{s_2s_3(\sigma-s_2)(\sigma-s_3)}{\sigma^2-s_2s_3}\quad(\text{and }E(s)=0\text{ if }\sigma^2=s_2s_3).$$
We have $0\le E(s)\le\frac{5\sqrt5-11}2\,\sigma^2\le0.0902\,s_1^2$, and E(s) = 0 if $s_1=s_2$ or $s_3=s_4$.

**Theorem A.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be decomposable. Then $w_1+\dots+w_{K-1}\ge-R_{K-1}(s)$. Equality holds for the transposition, for every s.

(Theorem A is a special case of Theorem E. We keep it because its proof in Sections 4 and 5 is different and gives one operator inequality for all projectors at once.)

**Theorem B.** Let $m\ge3$, $K-1\le mn$, and let $\Phi$ be any positive trace-preserving map. If $s_{m-1}>0$ put $b=s_m/s_{m-1}$ and $\delta(b)=\frac b2(\sqrt{b^2+8}-b-2)$. Then
$$w_1+\dots+w_{K-1}\ \ge\ -R_{K-1}(s)-(m-2)\,s_{m-1}^2\,\delta(b).$$
Here $0\le\delta(b)\le0.0934$ on $[0,1]$, and $\delta(0)=\delta(1)=0$. If $s_{m-1}=0$ the bound holds without the last term.

**Corollary C.** For m = 3 and every n, (P) holds for all k = 1, 2, 3 and every $\Phi$ of contractive type, in particular for every decomposable $\Phi$. For m = 3 and n = 2 it holds for every positive trace-preserving $\Phi$.


$$(b-\nu)(1-bt)-b(1-\nu)(1-t)=(1-b)(bt-\nu)\ge0.$$
If $bt<\nu$ the second bound gives $(b-\nu)(1-bt)-b(1+\nu)(1+t)=-(1+b)(bt+\nu)\ge0$, because $bt<\nu<0$. This proves the claim.

*Sum.* Let $\Pi$ be the projector on the span of the $u_l$ with $\nu_l>0$. It acts on $\alpha\otimes C^n$. Proposition 4 with $s=(1,\dots,1,0,\dots,0)$ (p ones) holds for projectors of any rank and gives $\sum_l\nu_l^+=-\mathrm{Tr}\,\Pi C\le K_p$. For p = 1 the sum is 0, which agrees with $C_{11}\ge0$. Summing the claim over $l=1,\dots,k$ gives $-\mathrm{Tr}\,PW\le(1-b)K_p+bk$. QED

(Positivity of $\Phi_0$ is a hypothesis in part 2. In part 3 it is the theorem of Tanahashi and Tomiyama quoted above. In part 4 it holds because for a unit vector x the vector $U\bar x$ is a unit vector orthogonal to x, so $\Phi_0(xx^*)=\frac1{q-2}(1-xx^*-U\bar x(U\bar x)^*)\ge0$. The Choi map (1,1,0) is $\frac12\gamma_{3,1}$ up to the direction of th
[... 12166 more characters cut ...]
````

## ASSISTANT  2026-12-24T07:17:22

Now applying all of it: the new Corollary H with its proof, the comparison with Theorem 10 (ix), the corrected attribution, and a proof that the class is a proper subclass.

### TOOL CALL Bash  2026-12-24T07:18:08

````
command:
cd /WORK/PC-7700002; cat > scratch/edit8.py <<'E'
import json,re
p='out/proof.md'; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
rep("3. every trace-preserving map $X\\mapsto\\Phi_0(AXA^*)$, where $\\Phi_0=\\frac1{q-1}\\gamma_{q,l}$ on $M_q$, $q\\ge3$, $1\\le l\\le q-2$, with the maps","3. every trace-preserving map $X\\mapsto\\Phi_0(AXA^*)$, where $\\Phi_0=\\frac1{q-1}\\gamma_{q,l}$ on $M_q$, $q\\ge3$, $1\\le l\\le q-2$, *is positive*, with the maps")
rep("of Tanahashi and Tomiyama ($\\epsilon$ is the diagonal part, $\\sigma$ the cyclic shift, see arXiv:1706.07945, Section 5.1),","($\\epsilon$ is the diagonal part, $\\sigma$ the cyclic shift). For l = 1 and every $q\\ge3$ positivity is Theorem 1 of K. Tanahashi and J. Tomiyama, Canad. Math. Bull. 31 (1988) 308-317. For l > 1 positivity is a hypothesis here (that paper introduces these maps and says that their positivity was not established there),")
rep("for example the Choi map (a,b,c) = (1,1,0) (Section 7).","for example the Choi map (a,b,c) = (1,1,0) (Section 7). It does not contain all positive trace-preserving maps:\n\n**Proposition I (the class is proper).** Let $\\Phi_0$ be the Choi map (a,b,c) = (1,1,0), $B=\\mathrm{diag}(1,2,4)$ and $A=\\mathrm{diag}(\\sqrt{2/17},\\sqrt{2/5},\\sqrt{1/10})$. The map $\\Phi(X)=B\\,\\Phi_0(AXA)\\,B$ is positive and trace preserving, but not of contractive type.")
i=t.index("**Corollary H (k = 3"); j=t.index("**Theorem A.** Let $m\\ge3$")
t=t[:i]+r"""**Corollary H (k = 3 up to a small term).** Let $m\ge4$ and let $\Phi$ be as in Theorem G. If $s_4>0$ put $\sigma=\min(s_1,s_2s_3/s_4)$ and
$$E(s)=\frac{s_4(\sigma-s_2)(\sigma-s_3)}{\sigma-s_4}\quad(\text{and }E(s)=0\text{ if }\sigma=s_4).$$
If $s_4=0$ put E(s) = 0. Then $w_1+w_2+w_3\ge-R_3(s)-E(s)$. Moreover

- $0\le E(s)\le\frac{5\sqrt5-11}2\,\sigma^2\le0.0902\,s_1^2$, and E(s) = 0 if $s_1=s_2$, $s_3=s_4$ or $s_4=0$,
- $R_3(s)+E(s)\le s_1^2+\dots+s_m^2=1$. So $w_1+w_2+w_3\ge-1$ for every s, and Corollary H is never weaker than the known bound -1 for decomposable maps (arXiv:2508.11308, Theorem 10 (ix), see Section 9).

"""+t[j:]
rep("We keep it because its proof in Sections 4 and 5 is different and gives one operator inequality for all projectors at once.)","Sections 4 and 5, with Lemma 7, give a second proof of it, by one operator inequality for all projectors at once. No other result here uses Lemma 7 or Theorem A, so a reader who is interested only in the results can skip Section 4 and the proof of Theorem A.)")
rep("(Positivity of $\\Phi_0$ is a hypothesis in part 2. In part 3 it is the theorem of Tanahashi and Tomiyama quoted above.","(Positivity of $\\Phi_0$ is a hypothesis in parts 2 and 3. For l = 1 it is Theorem 1 of Tanahashi and Tomiyama, quoted above.")
rep("up to the direction of the shift, so it is positive. It is not","up to the direction of the shift (a relabelling of the basis), so it is positive. It is not")
# proof of Prop I before Proof of Theorem E
rep("**Proof of Theorem E.** By Lemma 10",r"""**Proof of Proposition I.** Let $C_0$ be the Choi matrix of $\Phi_0$. For $x,y\in C^3$ and $z_i=x_iy_i$
$$F_0(x,y):=\langle x\otimes y|C_0|x\otimes y\rangle=\sum_i|z_i|^2-\tfrac12\Big|\sum_iz_i\Big|^2+\tfrac12\sum_i|x_{i+1}|^2|y_i|^2 .$$
The Choi matrix of $\Phi$ is $C=GC_0G$ with the invertible operator $G=A\otimes B$ (A and B are real and diagonal). With $\beta=(1,4,16)$, the squares of the entries of B, $\tau_{jj}=A_{jj}^2(\beta_j+\beta_{j-1})/2=1$ and $\tau_{ij}=0$ for $i\ne j$. So $\Phi$ is trace preserving, and it is positive because $\Phi_0$ is.

Suppose $C=C'+Q$ with $Q\ge0$, C' block positive and $C'\le(\mathrm{Tr}_BC')\otimes1$. Then $C_0=C_0'+Q_0$ with $C_0'=G^{-1}C'G^{-1}$ block positive and $Q_0=G^{-1}QG^{-1}\ge0$. So $0\le\langle x\otimes y|Q_0|x\otimes y\rangle\le F_0(x,y)$ for all x, y.

*$Q_0$ kills $e_i\otimes e_j$ for $i\ne j$.* Take $x=(e^{i\theta_1},e^{i\theta_2},e^{i\theta_3})$ and $y=\bar x$. Then $F_0(x,y)=3-\frac92+\frac32=0$, so $Q_0(x\otimes y)=0$. The vector $e_i\otimes e_j$ is the Fourier coefficient of $x\otimes y$ at $e^{i(\theta_i-\theta_j)}$, so $Q_0(e_i\otimes e_j)=0$.

*$Q_0$ kills $e_i\otimes e_i+e_{i+1}\otimes e_{i+1}$.* For r > 0 take $x_i=y_i=1$, $x_{i+1}=r$, $y_{i+1}=1/r$ and the third entries 0. Then $z=(1,1)$ in the places i, i+1, and $F_0(x,y)=2-2+\frac12r^2$. By the previous step only the part $e_i\otimes e_i+e_{i+1}\otimes e_{i+1}$ of $x\otimes y$ contributes to the form of $Q_0$, and it does not depend on r. So its value is at most $r^2/2$ for every r > 0. Hence it is 0.

These vectors for i = 1, 2, 3 (mod 3) span all $e_i\otimes e_i$. So $Q_0=0$, $Q=0$ and C' = C, and the assumption says $C\le1$. But for the unit vector $v=(e_2\otimes e_2-e_3\otimes e_3)/\sqrt2$ we have $\langle v|C|v\rangle=\frac85>1$: with $D_j^2=A_{jj}^2\beta_j$ we have $D_2^2=D_3^2=\frac85$, the diagonal entries of C at $e_j\otimes e_j$ are $\frac12D_j^2$ and the entry between $e_2\otimes e_2$ and $e_3\otimes e_3$ is $-\frac12D_2D_3$. This is a contradiction. QED

**Proof of Theorem E.** By Lemma 10""")
i=t.index("**Proof of Corollary H.**"); j=t.index("*Remark (which k are reached).*")
t=t[:i]+r"""**Proof of Corollary H.** Let C be as in the proof of Theorem G. Note $R_3(s)=s_1s_2+s_1s_3+\max(s_1s_4,s_2s_3)$. If $s_4=0$ then $R_3(s)=\sum_{i<j}s_is_j$ and Proposition 4 gives $F_3(s)\le R_3(s)$. Let $s_4>0$.

*Case 1: $s_1s_4\le s_2s_3$.* Then $\sigma=s_1$ and $R_3(s)=s_1s_2+s_1s_3+s_2s_3$. If $s_4=s_1$, then $R_3(s)=3s_1^2$ and E(s) = 0, and $W\ge-s_1^2$ (because $C\ge-1$) gives $F_3(s)\le3s_1^2$. Let $s_4<s_1$, $a=s_2/s_1$, $c=s_3/s_1$ and $t=s_4/s_1<1$. In Theorem G with this t only the first three entries contribute to the sum. So
$$\frac{F_3(s)}{s_1^2}\le3t+(a-t)+(c-t)+\frac{(a-t)(c-t)}{1-t}=a+c+ac+\frac{t(1-a)(1-c)}{1-t}.$$
The right side times $s_1^2$ is $R_3(s)+E(s)$.

*Case 2: $s_1s_4>s_2s_3$.* Then $\sigma=s_2s_3/s_4<s_1$, $\sigma\ge s_2$ and $R_3(s)=s_1(s_2+s_3+s_4)$. Let s'' be s with $s_1$ replaced by $\sigma$, and let P be a projector of rank 3 with $F_3(s)=-\mathrm{Tr}\,PW$. By (1) for the same P and $M_{11}\ge0$, $F_3(s)-F_3(s'')\le(s_1-\sigma)\sum_{j\ge2}s_jx_{1j}$. Put $X_j=x_{12}+\dots+x_{1j}$. By Lemma 1 $X_j\le j-1$, and the proof of Lemma 9, with the blocks $C_{12},\dots,C_{1j}$ only, gives $X_j\le3$. With $s_{m+1}=0$ we get $\sum_{j\ge2}s_jx_{1j}=\sum_{j\ge2}(s_j-s_{j+1})X_j\le s_2+s_3+s_4$. Since $\sigma s_4=s_2s_3$, $R_3(s'')=\sigma(s_2+s_3+s_4)$. So $F_3(s)-R_3(s)\le F_3(s'')-R_3(s'')$. The vector s'' is ordered and belongs to Case 1. So the right side is at most $E(s'')=E(s)$.

*Size of E.* Let $a=s_2/\sigma$, $c=s_3/\sigma$, $t=s_4/\sigma$. In both cases $t\le ac\le1$. If ac = 1 then a = 1 and E = 0. Otherwise $E/\sigma^2=\frac t{1-t}(1-a)(1-c)\le\frac{ac}{1-ac}(1-a)(1-c)$. Let $g=\sqrt{ac}<1$. From $a+c\ge2g$ we get $(1-a)(1-c)\le(1-g)^2$, so $E/\sigma^2\le g^2(1-g)/(1+g)$. The derivative of the right side is $-2g(g^2+g-1)/(1+g)^2$. The maximum is at $g=(\sqrt5-1)/2$ with the value $(5\sqrt5-11)/2<0.0902$. If $s_1=s_2$, or if $s_3=s_4$, then $\sigma=s_2$ and E = 0.

*Comparison with $\sum s_i^2$.* Let first $s_1s_4\le s_2s_3$, so $\sigma=s_1$. If $s_4=s_1$ then $R_3+E=3s_1^2\le\sum_is_i^2$. Let $d=s_1-s_4>0$, $x=s_1-s_2$, $y=s_1-s_3$, so $0\le x,y\le d$. Then
$$s_1^2+s_2^2+s_3^2-R_3(s)=x^2+y^2-xy\ge xy,\qquad E(s)=xy\,\frac{s_4}d .$$
So $\sum_is_i^2-R_3-E\ge s_4^2-xy\big(\frac{s_4}d-1\big)$. If $s_4\le d$ this is nonnegative. If $s_4>d$ it is at least $s_4^2-d(s_4-d)\ge s_4^2-\frac14s_4^2\ge0$. If $s_4=0$ the first formula with E = 0 is enough. Now let $s_1s_4>s_2s_3$, and put $\Sigma=s_2+s_3+s_4$, $\varrho=\sum_{i\ge2}s_i^2$ and $h(z)=z^2-z\Sigma+\varrho$. We have to show $h(s_1)\ge E$. By the first part for s'', $h(\sigma)\ge E$. If $\sigma\ge\Sigma/2$, h is increasing on $[\sigma,\infty)$ and we are done. If $\sigma<\Sigma/2$, then $h(z)\ge\varrho-\frac14\Sigma^2\ge\frac13\Sigma^2-\frac14\Sigma^2=\frac1{12}\Sigma^2>\frac13\sigma^2>E$ for all z. QED

"""+t[j:]
rep("- Lemma 8 of arXiv:2508.11308 gives $w_1\\ge-1/2$ for unit-trace witnesses, bounds on sums of lowest eigenvalues for m = 2, and the total bound $(m-1)/2$ for m = n. These bounds do not depend on the marginal.",r"""- **Closest earlier result for k = 2 and k = 3.** Theorem 10 (ix) of arXiv:2508.11308 says: for decomposable witnesses of trace one and $3\le m\le n$ the infimum of the sum of the two smallest eigenvalues is $-\sqrt2/2$, and the infimum of the sum of the three smallest is -1. The first value is attained by the partial transpose of a pure state with the Schmidt coefficients $\sqrt2/2,1/2,1/2$, the second by that of a two-qutrit maximally entangled state. These numbers do not depend on the marginal. What is new here against this result: for k = 2 the bound $-s_1(s_2+s_3)$ at every fixed marginal, with equality for the transposition, and a larger class of maps, which contains non-decomposable ones. It implies the known value, because $s_1(s_2+s_3)\le s_1\sqrt{2(1-s_1^2)}\le\sqrt2/2$ for unit vectors s, with equality at $(\sqrt2/2,1/2,1/2)$. For k = 3 Corollary H is not sharp for every marginal, but by its last statement it implies the bound -1, and it is better for most s. (The restriction $m\le n$ is no loss for decomposable witnesses, since the two factors can be exchanged. So "all n" is not an advantage of our statement there.)
- The same paper has, for trace-one witnesses, $w_1\ge-1/2$ (Lemma 8 and Theorem 10 (iii)), bounds on sums of lowest eigenvalues for m = 2 (Lemma 8 and Theorem 10 (viii)), and the bound $(m-1)/2$ on the total negativity (Lemma 8 for m = n, Theorem 10 (vi) for decomposable witnesses and $m\le n$). These bounds do not depend on the marginal either.""")
rep("- arXiv:2609.06617 defines","- **Closest earlier result for general k.** arXiv:2609.06617 defines")
rep("Lemmas 8 and 13, Proposition F,","Lemmas 8 and 13, Propositions F and I,")
rep("positive maps that are not of contractive type. For m = 3 Proposition F","positive maps that are not of contractive type (Proposition I gives such a map with m = n = 3). For m = 3 Proposition F")
open(p,'w').write(t)
E
python3 scratch/edit8.py && grep -n "raising argument\|0\.0902\|s_1s_4\\\\ge" out/proof.md | cut -c1-120
cat > scratch/pi.py <<'E'
import numpy as np
rng=np.random.default_rng(3)
C0=np.zeros((3,)*4)
for i in range(3):
    C0[i,i,i,i]+=.5; C0[(i+1)%3,i,(i+1)%3,i]+=.5
    for j in range(3):
        if i!=j: C0[i,i,j,j]-=.5
G=np.kron(np.sqrt([2/17,2/5,1/10]),[1,2,4]); C=G[:,None]*C0.reshape(9,9)*G
print('tau',np.einsum('ipjp->ij',C.reshape(3,3,3,3)).round(12).tolist(),'eig',np.linalg.eigvalsh(C).round(4))
w=9
for _ in range(20000):
    x=rng.normal(size=3)+1j*rng.normal(size=3);y=rng.normal(size=3)+1j*rng.normal(size=3); z=x*y;v=np.kron(x,y)
    F=(abs(z)**2).sum()-abs(z.sum())**2/2+sum(abs(x[(i+1)%3])**2*abs(y[i])**2 for i in range(3))/2; assert abs(F-(v.conj()@C0.reshape(9,9)@v).real)<1e-9; w=min(w,F)
print('min F0',w)
def E(s):
    if s[3]==0: return 0
    g=min(s[0],s[1]*s[2]/s[3]); return 0 if g-s[3]<1e-14 else s[3]*(g-s[1])*(g-s[2])/(g-s[3])
import itertools; b=9;e=0;zz=9
for _ in range(400000):
    m=rng.integers(4,7); s=np.sort(rng.random(m)**rng.choice([.2,1,3]))[::-1]; 
    if rng.random()<.2: s[3:]=0
    R=s[0]*s[1]+s[0]*s[2]+max(s[0]*s[3],s[1]*s[2]); b=min(b,((s**2).sum()-R-E(s))/(s**2).sum()); e=max(e,E(s)/s[0]**2); zz=min(zz,E(s))
print('min gap |s|^2-R3-E',b,'max E',e,'min E',zz)
E
/TOOLS/python3 -I scratch/pi.py
````

### TOOL RESULT  2026-12-24T07:18:14

````
33:- $0\le E(s)\le\frac{5\sqrt5-11}2\,\sigma^2\le0.0902\,s_1^2$, and E(s) = 0 if $s_1=s_2$, $s_3=s_4$ or $s_4=0$,
307:*Size of E.* Let $a=s_2/\sigma$, $c=s_3/\sigma$, $t=s_4/\sigma$. In both cases $t\le ac\le1$. If ac = 1 then a = 1 a
tau [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]] eig [-0.2788 -0.      0.      0.      0.2     0.2     0.3376  0.9412  1.6   ]
min F0 0.01957670123158005
min gap |s|^2-R3-E 8.38705047938118e-08 max E 0.08986244235800016 min E 0
````

## ASSISTANT  2026-12-24T07:18:24

The statements check out numerically: the marginal is exact, the top eigenvalue is 1.6, and |s|² − R₃ − E never goes negative. Now the checker, README, summary.json, sources and log.

### TOOL CALL Bash  2026-12-24T07:18:53

````
command:
cd /WORK/PC-7700002; cat > scratch/edit9.py <<'E'
import json
def f(p,reps):
    t=open(p).read()
    for a,b in reps:
        assert t.count(a)==1,(p,t.count(a),a[:100]); t=t.replace(a,b)
    open(p,'w').write(t)
f('out/proof.md',[("it implies the bound -1, and it is better for most s.","it implies the bound -1, and it is strictly better for every s with $R_3(s)+E(s)<1$.")])
v=open('out/verify.py').read()
i=v.index("def E3(s):"); j=v.index("def claim3():")
v=v[:i]+'''def E3(s):                                                                   # Corollary H, s_1 >= s_2 >= ...
    if s[3] == 0: return 0.
    sg = min(s[0], s[1] * s[2] / s[3])
    return 0. if sg - s[3] < 1e-13 else s[3] * (sg - s[1]) * (sg - s[2]) / (sg - s[3])
def prop_I():                                                                # exact: filtered Choi map, trace preserving, not of contractive type
    Ch = genchoi(1, 1, 0); q = sp.Rational; A2 = [q(2, 17), q(2, 5), q(1, 10)]; B = [1, 2, 4]; h = lambda e: q(Fr(e).numerator, Fr(e).denominator)
    C0 = [[[[h(Ch[i, p, j, r]) / 2 for r in range(3)] for j in range(3)] for p in range(3)] for i in range(3)]
    C = lambda i, p, j, r: sp.sqrt(A2[i] * A2[j]) * B[p] * B[r] * C0[i][p][j][r]
    ok = all(sum(C(i, p, j, p) for p in range(3)) == (i == j) for i in range(3) for j in range(3))
    ok &= sp.nsimplify((C(1, 1, 1, 1) + C(2, 2, 2, 2) - C(1, 1, 2, 2) - C(2, 2, 1, 1)) / 2) == q(8, 5)                    # <v|C|v> = 8/5 > 1
    r = sp.symbols('r', positive=True); th = sp.symbols('h1:4', real=True)
    F0 = lambda x, y: sp.simplify(sp.expand(sum(sp.conjugate(x[i] * y[p]) * C0[i][p][j][l] * x[j] * y[l] for i in range(3) for p in range(3) for j in range(3) for l in range(3))))
    ex = [sp.exp(sp.I * a) for a in th]; ok &= F0(ex, [1 / e for e in ex]) == 0                                              # zeros of the form
    for i in range(3):
        x = [0] * 3; y = [0] * 3; x[i] = y[i] = 1; x[(i + 1) % 3] = r; y[(i + 1) % 3] = 1 / r; ok &= sp.simplify(F0(x, y) - r**2 / 2) == 0
    return bool(ok)
'''+v[j:]
def rv(a,b):
    global v
    assert v.count(a)==1,(v.count(a),a); v=v.replace(a,b)
i=v.index("    c = sp.symbols('c', positive=True); e2 ="); j=v.index("    good &= y(et + (1 - et) * T**2 - A**2 - (A - T) * (1 - A)) and y(et + (1 - et) * T - A)")
v=v[:i]+'''    c = sp.symbols('c', positive=True); e2 = (c - T) / (1 - T); g = sp.symbols('g', positive=True); h = g**2 * (1 - g) / (1 + g); g0 = (sp.sqrt(5) - 1) / 2
    good &= y(3 * T + (A - T) + (c - T) + (A - T) * (c - T) / (1 - T) - (A + c + A * c) - T * (1 - A) * (1 - c) / (1 - T))
    s1, x_, y_ = sp.symbols('s1 x_ y_'); s2, s3 = s1 - x_, s1 - y_; good &= sp.expand(s1**2 + s2**2 + s3**2 - s1 * s2 - s1 * s3 - s2 * s3 - (x_**2 + y_**2 - x_ * y_)) == 0
'''+v[j:]
rv("em = max(em, E3(s) / s[0]**2)","em = max(em, E3(s) / s[0]**2)\n    un = -9.\n    for t_ in range(40000):                            # R_3 + E <= |s|^2 (never weaker than the known bound -1), E <= 0.0902 s_1^2\n        s = np.sort(rng.random(4 + t_ % 3) ** (.2, 1, 3)[t_ % 5 % 3])[::-1]; s[3:] *= t_ % 7 > 0; un = max(un, (R(s, 3) + E3(s)) / (s @ s) - 1); em = max(em, E3(s) / s[0]**2)")
rv("max(worst, top, lem, l13, g3, ga) < TOL and em < .0902","prop_I() and max(worst, top, lem, l13, g3, ga, un) < TOL and em < .0902")
rv("the examples (Choi, Tanahashi-Tomiyama, Breuer-Hall) exact, Choi map not decomposable (exact)","the examples (Choi, cyclic-shift, Breuer-Hall) exact, Choi map not decomposable and class proper (exact)")
rv("largest E/s_1^2 {em:.4f}","R_3+E-|s|^2 at most {un:.1e}|s|^2, largest E/s_1^2 {em:.4f}")
open('out/verify.py','w').write(v)
f('out/README.md',[
("Decomposable maps, generalized Choi maps, the Tanahashi-Tomiyama maps and Breuer-Hall maps are of this type.","Decomposable maps, positive generalized Choi maps, the positive cyclic-shift maps of Tanahashi and Tomiyama and Breuer-Hall maps are of this type. The class is not everything: Proposition I gives an explicit positive trace-preserving map on M_3 outside it."),
("with an extra term E(s) <= 0.0902 s_1^2, which vanishes for s_1 = s_2 and for s_3 = s_4.","with an extra term E(s) = s_4 (g-s_2)(g-s_3)/(g-s_4), g = min(s_1, s_2 s_3/s_4). It is at most 0.0902 s_1^2, and it vanishes for s_1 = s_2, for s_3 = s_4 and for s_4 = 0. Moreover R_3 + E <= 1 for unit vectors s, so this is never weaker than the known bound -1."),
("and Theorem A: for m >= 3 and every decomposable Phi, w_1 + ... + w_{K-1} >= -R_{K-1}.","and Theorem A: for m >= 3 and every decomposable Phi, w_1 + ... + w_{K-1} >= -R_{K-1}. This is a second proof of a special case of claim 3. No other claim uses it."),
("The proofs are in `proof.md`.","""## Closest earlier results

- arXiv:2508.11308, Theorem 10 (ix): for decomposable witnesses of trace one and 3 <= m <= n, the two smallest eigenvalues sum to at least -sqrt(2)/2 and the three smallest to at least -1, and both numbers are attained. They do not depend on the marginal. New here for k = 2: the bound -s_1(s_2+s_3) at every fixed marginal, attained by the transposition, and a larger class of maps. It implies -sqrt(2)/2 (the maximum of s_1(s_2+s_3) over unit vectors, at (sqrt(2)/2, 1/2, 1/2)). New here for k = 3: Corollary H, which implies -1 but is not sharp for every marginal.
- arXiv:2609.06617: the maximum over all states, for every k, of minus the sum of the k lowest eigenvalues of the partial transpose. New here: bounds at fixed marginal for k = 2, K-2, K-1, and maps other than the transposition.

The proofs are in `proof.md`."""),
("The random tests are not part of the proof.","The random tests are not part of the proof. No claim depends on the programs in `src/`.")])
R=json.load(open('out/summary.json')); r=R['result']
def rr(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
rr("This class contains non-decomposable maps: generalized Choi maps, the Tanahashi-Tomiyama maps and Breuer-Hall maps, composed with any $X \\mapsto A X A^*$.","This class contains non-decomposable maps (Choi maps and Breuer-Hall maps, composed with any $X \\mapsto A X A^*$), but not all positive maps.")
rr("where the bound holds up to an explicit term of at most $0.0902 s_1^2$ (the same for k = 3 and every $m \\ge 4$), and an explicit bound is given for every k.","where (for every $m \\ge 4$) the bound holds up to an explicit term of at most $0.0902 s_1^2$ and is never weaker than the known bound -1.")
rr("On this class this answers","For k = 2 this refines the known bound $-\\sqrt{2}/2$ for decomposable witnesses of trace one (arXiv:2508.11308, Theorem 10), which does not depend on the marginal. On this class the result answers")
R['result']=r
S=R['sources']; k=[i for i,x in enumerate(S) if '2508.11308' in x][0]
S[k]="Spectral characterizations of entanglement witnesses, arXiv:2508.11308, https://arxiv.org/abs/2508.11308, Theorem 10 (ix): infima -sqrt(2)/2 and -1 for the two and three smallest eigenvalues of decomposable witnesses of trace one, closest earlier result for k = 2 and k = 3. Also Lemma 8, Theorem 10 (iii), (vi), (viii), and decomposability for mn <= 6"
k=[i for i,x in enumerate(S) if '1706.07945' in x][0]
S[k]="On the origin of non-decomposable maps, arXiv:1706.07945, https://arxiv.org/abs/1706.07945, Sections 5.1 and 5.4, definition of the cyclic-shift, Choi and Breuer-Hall maps"
S+=["K. Tanahashi and J. Tomiyama, Indecomposable positive maps in matrix algebras, Canad. Math. Bull. 31 (1988) 308-317, https://doi.org/10.4153/CMB-1988-044-4, Theorem 1 (positivity of the maps with l = 1), and the remark that positivity for general l was not established there","Bounding the entanglement of a state from its spectrum, arXiv:2604.02420, https://arxiv.org/abs/2604.02420, abstract and text search, no overlap"]
N=R['notes']; k=[i for i,x in enumerate(N) if x.startswith("Closest earlier result")][0]
N[k]="Closest earlier result for k = 2 and k = 3: arXiv:2508.11308, Theorem 10 (ix), gives the infima -sqrt(2)/2 and -1 for decomposable witnesses of trace one, with no dependence on the marginal. New here: for k = 2 the bound -s_1(s_2+s_3) at every fixed marginal, attained by the transposition, on a larger class of maps. Its worst case over s is the known -sqrt(2)/2. For k = 3 the bound here is not sharp at every marginal, but it implies -1."
N.insert(k+1,"Closest earlier result for general k: arXiv:2609.06617 gives the maximum over all states of minus the sum of the k lowest eigenvalues of the partial transpose. New here: bounds at fixed marginal, sharp for every marginal, for k = 2, K-2 and K-1, and the extension to positive maps.")
N[1]+=" The class is a proper subclass of the positive trace-preserving maps (Proposition I). For the cyclic-shift maps with l > 1 positivity is a hypothesis."
json.dump(R,open('out/summary.json','w'),indent=1)
import re; print(len(re.findall(r'[.](?= [A-Z]|$)',r)),len(R['title']))
E
python3 scratch/edit9.py; grep -n "genchoi" out/verify.py | head -3; sed -n 162,169p out/verify.py; cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-640 check_output.txt | sed -n '3p;6,20p'; sed -n 1,16p sources.md | cut -c1-260; date -u
````

### TOOL RESULT  2026-12-24T07:19:02

````
8 105
162:def genchoi(a, b, c):
176:            B = genchoi(a, *((b, c) if rng.random() < .5 else (c, b))).astype(float) / 2
185:    Ch = genchoi(1, 1, 0); q = sp.Rational; A2 = [q(2, 17), q(2, 5), q(1, 10)]; B = [1, 2, 4]; h = lambda e: q(Fr(e).numerator, Fr(e).denominator)
def genchoi(a, b, c):
    """2 x generalized Choi map: diagonal a x_ii + b x_{i+1} + c x_{i+2}, off-diagonal -x_ij (exact integers or fractions)."""
    C = np.zeros((3,) * 4, dtype=object)
    for i in range(3):
        for j in range(3): C[i, i, j, j] = a if i == j else -1
        C[i, (i + 2) % 3, i, (i + 2) % 3] = b; C[i, (i + 1) % 3, i, (i + 1) % 3] = c
    return C
def rand_contractive(m, n):
exit 0
CLAIM 3: PASS algebra of Lemmas 8, 13, Theorem G, Corollary H and the examples (Choi, cyclic-shift, Breuer-Hall) exact, Choi map not decomposable and class proper (exact), 2400 maps of contractive type, k in (1,2,K-2,K-1,K): largest excess -6.8e-08, Lemma 8 excess -1.7e-04, Lemma 13 excess 1.8e-15, Theorem G (all k) excess -3.7e-07, Corollary H (k=3) excess -1.5e-06, R_3+E-|s|^2 at most -1.9e-06|s|^2, largest E/s_1^2 0.0894
CLAIM 6: PASS smaller constant True, non-positive map True, missing A0 True, damaged block True, norm above 1 True, wrong sign of a diagonal block True (True = detected)
ALL CLAIMS PASS, 9 s, numpy 2.3.4, sympy 1.14.0
# Sources opened

1. "Simple Sufficient Criteria for Optimality of Entanglement Witnesses", arXiv:2505.15615, https://arxiv.org/abs/2505.15615. Corollary 1 (W + Tr_2(W) x 1 >= 0 for block-positive W) is Lemma 3 of the proof. Corollary 5 was read for comparison.
2. "Spectral characterizations of entanglement witnesses", arXiv:2508.11308, https://arxiv.org/abs/2508.11308. Lemma 8 (spectral bounds for witnesses) for comparison, and the statement on decomposability for mn <= 6.
3. "The Inverse Eigenvalue Problem for Entanglement Witnesses", arXiv:1708.05901, https://arxiv.org/abs/1708.05901. Abstract and list of known results, for comparison.
4. "Spectral bounds for the partial transpose", arXiv:2609.06617, https://arxiv.org/abs/2609.06617. Definition of the Ky Fan k-negativity and its maximum over all states. This is the closest work on sums of k lowest eigenvalues. No fixed-marginal bound was fou
5. "Negative eigenvalues of partial transposition of arbitrary bipartite states", arXiv:1304.6775, https://arxiv.org/abs/1304.6775. Theorem 1: at most (m-1)(n-1) negative eigenvalues.
6. T. Correia, "Spectral Thresholds, Absolute Separability, Maximal Witness Negativity, and Volumes of Absolutely PPT States", Zenodo, 17 December 2026, https://doi.org/10.5281/zenodo.25362643. Lemma on witness bounds (block bound, total negativity, most negat
7. "A threshold for maximal Schmidt number from spectrum", arXiv:2609.34255, https://arxiv.org/abs/2609.34255. Abstract and Section III (partial sums of the positive eigenvalues of (d-1)-block-positive operators), for comparison. No overlap with the results he
8. "On the origin of non-decomposable maps", arXiv:1706.07945, https://arxiv.org/abs/1706.07945. Section 5.1 (the maps of Tanahashi and Tomiyama and the Choi map) and Section 5.4 (Breuer-Hall map), for the definition and positivity of the examples in Theorem E
9. "Bounding the entanglement of a state from its spectrum", arXiv:2604.02420, https://arxiv.org/abs/2604.02420. Abstract and a text search for marginals. It bounds the negativity from the spectrum of the state, not at fixed marginal. No overlap with the claim

Seen but not used: Zenodo 25312905, "The Sharp Frobenius Radius for Absolute Separability under Positive Perturbations". Only its landing page was read. The paper itself could not be read here, so nothing is said about its content.

Searches: public issue search for this problem and the nearest listed problem (no issues found), and web searches for the exact claim, for Ky Fan sums of the partial transpose at fixed marginal, for personal pages, github.io pages and Zenodo records. The searc
Thu Dec 24 07:19:02 UTC 2026
````

## ASSISTANT  2026-12-24T07:19:07

The checker passes with the new exact tests. For M4, I'll rerun every search program briefly to confirm it still works, then finish the sources and log.

### TOOL CALL Bash  2026-12-24T07:19:09

````
command:
cd /WORK/PC-7700002; for f in out/src/*.py; do echo "== $f"; grep -n -i "usage" $f | head -2 | cut -c1-200; grep -o "sys.argv\[[0-9]\]" $f | sort -u | tr '\n' ' '; grep -n "npz" $f | head -2 | cut -c1-160; done; head -c 300 out/runs/search_dec_1_3_3_20.log; echo; head -c 300 out/runs/additive_lp_a.log
````

### TOOL RESULT  2026-12-24T07:19:09

````
== out/src/additive_lp.py
sys.argv[1] sys.argv[2] sys.argv[3] sys.argv[4] == out/src/frame_certificates.py
5:Usage: python3 -I frame_certificates.py SEED n SECONDS"""
sys.argv[1] sys.argv[2] sys.argv[3] == out/src/independent_test.py
3:Usage: python3 -I independent_test.py SEED SECONDS"""
sys.argv[1] sys.argv[2] == out/src/linear_inequality_search.py
1:# search for a violation of the linear inequality (LC) of Section 10: ratio of the two sides. usage: SEED SECONDS m n
sys.argv[1] sys.argv[2] sys.argv[3] sys.argv[4] == out/src/local_search_decomposable.py
1:# local search: minimise w1+..+wk + R_k(s) over decomposable trace-preserving maps (co-CP part, unit marginal). usage: SEED "[s1,..]" n k SECONDS
sys.argv[1] sys.argv[2] sys.argv[3] sys.argv[4] sys.argv[5] == out/src/pair_certificate_sdp.py
3:# Usage: python3 -I pair_certificate_sdp.py
== out/src/search_decomposable.py
1:"""Counterexample search over decomposable maps. Usage, from inside src: python3 -I search_decomposable.py SEED m n SECONDS"""
== out/src/search_nondecomposable.py
1:"""Counterexample search over filtered Choi-type and Breuer-Hall maps, m = n. Usage: python3 -I search_nondecomposable.py SEED m"""
sys.argv[1] sys.argv[2] == out/src/two_vector_search.py
1:# search for a violation of inequality (E1) of Proposition F. usage: SEED SECONDS KIND, KIND in W3 W4 choi dec
sys.argv[1] sys.argv[2] sys.argv[3] 2:# W3, W4: extremal block-positive matrices on C^3 x C^3 and C^3 x C^4 from ../runs/extremal_witnesses.npz (found by a search)
7:D=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','runs','extremal_witnesses.npz'))
grad 0.0 3 3 runs 4099 {2: 0.999966}

s [1.  1.  0.6 0.6] t 0.6 n 3 cuts 874 LP bound on slack -0.02954 last found slack -0.02954 G/t {(1, 2): np.float64(0.993), (1, 3): np.float64(0.767), (1, 4): np.float64(0.767), (2, 3): np.float64(0.767), (2, 4): np.float64(0.767), (3, 4): np.float64(0.982)} l [0.2 0.2 0.  0. ]
````

### TOOL CALL Bash  2026-12-24T07:19:14

````
command:
cd /WORK/PC-7700002; python3 - <<'E'
def f(p,reps):
    t=open(p).read()
    for a,b in reps:
        assert t.count(a)==1,(p,t.count(a),a[:90]); t=t.replace(a,b)
    open(p,'w').write(t)
f('out/sources.md',[
("Lemma 8 (spectral bounds for witnesses) for comparison, and the statement on decomposability for mn <= 6.","Theorem 10 (ix): for decomposable witnesses of trace one and 3 <= m <= n the infima of the sums of the two and of the three smallest eigenvalues are -sqrt(2)/2 and -1, with the extremal states. This is the closest earlier result for k = 2 and k = 3. Also Lemma 8 and Theorem 10 (iii), (vi), (viii) (other bounds without dependence on the marginal), and the statement on decomposability for mn <= 6."),
("for the definition and positivity of the examples in Theorem E.","for the definition of the examples in Theorem E."),
("This is the closest work on sums of k lowest eigenvalues.","This is the closest work on sums of k lowest eigenvalues for general k."),
("\nSeen but not used:","10. K. Tanahashi and J. Tomiyama, \"Indecomposable positive maps in matrix algebras\", Canad. Math. Bull. 31 (1988) 308-317, https://doi.org/10.4153/CMB-1988-044-4. Pages 308 to 316 of the publisher's scan. Theorem 1: the map with l = 1 is positive for every size n >= 3 (this includes the Choi map). For general l the paper introduces the maps and says that their positivity was not established. Theorem 5: the Choi map is not a sum of a 2-positive and a 2-copositive map.\n\nSeen but not used:"),
])
E
grep -n "Seen but" -B2 out/sources.md | cut -c1-80
````

### TOOL RESULT  2026-12-24T07:19:14

````
12-10. K. Tanahashi and J. Tomiyama, "Indecomposable positive maps in matrix alg
13-
14:Seen but not used: Zenodo 25312905, "The Sharp Frobenius Radius for Absolute
````

### TOOL CALL Bash  2026-12-24T07:19:19

````
command:
cd /WORK/PC-7700002; rm -rf scratch/smoke; mkdir scratch/smoke; cp -r out/src out/runs scratch/smoke/; cd scratch/smoke/src; sed -n 1,12p additive_lp.py | cut -c1-160; P=/TOOLS/python3; export OMP_NUM_THREADS=1
run(){ n=$1; shift; timeout 100 $P -I "$@" > ../$n.txt 2>&1; echo "$n exit $? $(tail -n 1 ../$n.txt | cut -c1-200)"; }
run frame frame_certificates.py 5 3 12 & run ind independent_test.py 5 12 & run lin linear_inequality_search.py 5 12 3 1 & run loc local_search_decomposable.py 5 "[1,.8,.6,.48]" 4 3 12 & wait
run dec search_decomposable.py 5 3 3 12 & run nond search_nondecomposable.py 5 3 & run two two_vector_search.py 5 12 choi & run two3 two_vector_search.py 5 12 W3 & run sdp pair_certificate_sdp.py & wait; date -u
````

### TOOL RESULT  2026-12-24T07:20:22

````
# find additive functional: for all pure co-CP pieces: Tr( SCS + (G o tau)x1 )_- <= sum l_i tau_ii,  G_ii<=t, sum l_i <= sum (s_i s_j - t)_+
import sys,numpy as np,time,itertools
from scipy.optimize import minimize,linprog
np.seterr(all='ignore')
s=np.array([float(x) for x in sys.argv[1].split(',')]);t=float(sys.argv[2]);n=int(sys.argv[3]);T=float(sys.argv[4]);m=len(s);d=m*n
r=np.random.default_rng(1);t0=time.time();prs=list(itertools.combinations(range(m),2));bud=sum(max(s[i]*s[j]-t,0) for i,j in prs)
ss=np.repeat(s,n);pt=lambda M:M.reshape(m,n,m,n).transpose(0,3,2,1).reshape(d,d);N=len(prs)
def parts(x):
    A=(x[:d]+1j*x[d:]);A=A/np.linalg.norm(A)*np.sqrt(m);C=pt(np.outer(A,A.conj()));return C,np.einsum('iaja->ij',C.reshape(m,n,m,n))
def mat(z): G=np.diag(np.full(m,t)).astype(float);
def Gof(z):
    G=np.diag(np.full(m,t)).astype(float)
ind exit 0 seed 5: 15441 decomposable maps, largest excess 1.91e-13. 1605 filtered Choi maps, largest excess -7.89e-04. Largest F/R 1.0000
loc exit 0 [1.   0.8  0.6  0.48] n 4 k 3 climbs 6404 gc -5e-10 min w1+..+wk + R_k = -0.0000000 r 1 frac tight 1.00 eig [-0.8   -0.6   -0.48  -0.48  -0.384]
frame exit 0 seed 5 n 3: 27 projectors, certificate with Tr N <= 1+b found for 27, largest (Tr N)-(1+b) = -1.96e-04 at b = 0.606, frame error 9e-16
[1]   Done                    run frame frame_certificates.py 5 3 12
[2]   Done                    run ind independent_test.py 5 12
[4]+  Done                    run loc local_search_decomposable.py 5 "[1,.8,.6,.48]" 4 3 12
lin exit 0  [-0.999-0.04j -0.   +0.j    0.   +0.j  ]]
[3]+  Done                    run lin linear_inequality_search.py 5 12 3 1
sdp exit 0 0.1 0.5 +w delta -2.78e-05 [(0.5056, 0.05), (0.4961, 0.45), (-0.0005, 0.0), (-0.0005, 0.0), (-0.0005, 0.0)]
dec exit 0 grad 0.0 3 3 runs 2367 {2: 0.999966}
[1]   Done                    run dec search_decomposable.py 5 3 3 12
[5]+  Done                    run sdp pair_certificate_sdp.py
two exit 0 choi C: 88 min eig of (1+M[w])M-XX* on w^perp: 0.096503 violations 0
two3 exit 0 W3 C: 98 min eig of (1+M[w])M-XX* on w^perp: 0.187198 violations 0
nond exit 0 nondecomposable m=n= 3 kinds ['1'] best F_k/R_k for k=1..K [1. 1. 1.] starts 307
[2]   Done                    run nond search_nondecomposable.py 5 3
[3]-  Done                    run two two_vector_search.py 5 12 choi
[4]+  Done                    run two3 two_vector_search.py 5 12 W3
Thu Dec 24 07:20:22 UTC 2026
````

### TOOL CALL Bash  2026-12-24T07:20:59

````
command:
cd /WORK/PC-7700002; P=/TOOLS/python3; export OMP_NUM_THREADS=1; T=/TOOLS/list_issues.py
(cd scratch/smoke/src; timeout 100 $P -I additive_lp.py 1,.8,.6 0.4 3 10 > ../add.txt 2>&1; echo "additive exit $?"; tail -n 1 ../add.txt | cut -c1-200) &
(cd out; $P -I verify.py > ../scratch/verify_new.txt 2>&1; echo "verify exit $?") &
(python3 -I $T PC-11171 | head -5; python3 -I $T PC-7700002 | head -5) &
wait
diff scratch/verify_new.txt out/check_output.txt | cut -c1-200 | head; grep -c . scratch/verify_new.txt; grep -E '^(CLAIM|ALL)' scratch/verify_new.txt | cut -c1-220
echo ---; wc -c out/log.md; tail -n 14 out/log.md; echo ---; cat out/README.md; date -u
````

### TOOL CALL Bash  2026-12-24T07:21:02

````
command:
cd /WORK/PC-7700002/out; echo semis; grep -n ';' README.md proof.md log.md sources.md summary.json | cut -c1-160 | head -20
echo names; grep -rnEi 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md|list_issues\.py|read_paper\.py|[setup file]|/DISK|user|scratch/|(first|second) session' . | cut -c1-160 | head -20
python3 -I - <<'E'
import json,re
d=json.load(open('summary.json'));print(list(d));print(len(d['title']),d['setup field'],d['claim'],repr(d['setup field']))
print(len(re.findall(r'\.(?:\s|$)',d['result'])),'\\,' in d['result'],'\\\\' in d['result']);print(d['result']);print(d['checker_note'])
E
find . -name __pycache__; du -sh .; ls -R | head -50; grep -n '^#' proof.md; L=$(grep -n '^## 10' proof.md | cut -d: -f1); sed -n "$L,\$p" proof.md | cut -c1-900
````

### TOOL RESULT  2026-12-24T07:21:10

````
verify exit 1
0 issue(s) name PC-11171
0 issue(s) name PC-7700002
additive exit 0
s [1.  0.8 0.6] t 0.4 n 3 cuts 320 LP bound on slack 0.0 last found slack -0.0 G/t {(1, 2): np.float64(1.0), (1, 3): np.float64(1.0), (2, 3): np.float64(1.0)} l [0.3  0.24 0.14]
[1]   Done                    ( cd scratch/smoke/src; timeout 100 $P -I additive_lp.py 1,.8,.6 0.4 3 10 > ../add.txt 2>&1; echo "additive exit $?"; tail -n 1 ../add.txt | cut -c1-200 )
[2]-  Done                    ( cd out; $P -I verify.py > ../scratch/verify_new.txt 2>&1; echo "verify exit $?" )
[3]+  Done                    ( python3 -I $T PC-11171 | head -5; python3 -I $T PC-7700002 | head -5 )
1,4c1,7
< Traceback (most recent call last):
<   File "/WORK/PC-7700002/out/verify.py", line 7, in <module>
<     import numpy as np, sympy as sp
< ModuleNotFoundError: No module named 'sympy'
---
> CLAIM 1: PASS k=1, k=K and the reduction step on 700 positive maps: largest excess 0.0e+00, least product value 2.4e-04
> CLAIM 2: PASS exact identities hold, least eigenvalue of W+b tau x 1+(1-b)A0 is -5.9e-16, trace formula error 1.4e-13. Theorem A: 1600 decomposable maps, largest excess over R_(K-1) -1.3e-07, equali
> CLAIM 3: PASS algebra of Lemmas 8, 13, Theorem G, Corollary H and the examples (Choi, cyclic-shift, Breuer-Hall) exact, Choi map not decomposable and class proper (exact), 2400 maps of contractive t
> CLAIM 4: PASS algebra exact, 0<=delta<=0.0934, 1500 filtered Choi-type and Breuer-Hall maps, largest excess -7.7e-04 (largest F/R seen 0.9962)
4
---
4657 out/log.md
- 2026-12-24 04:17 an attempt to lower the extra term of Theorem B for m = 3 (from 0.0934 to about 0.062) failed: one estimate used in it is false for the identity map. Dead end, Theorem B is unchanged
- 2026-12-24 04:22 work on m = 3, k = 2 for all positive maps: explicit field averages for a separable operator with the exact trace. Several ansatz families fail by 0.004 to 0.07 on adversarial projectors. Dead end
- 2026-12-24 06:09 new idea: a co-positive trace-preserving piece has a Choi matrix of norm at most 1. This gives a short exact proof for two-level s, for k = 2 (all m) and k = K-1. All steps tested on 6,000 random maps
- 2026-12-24 06:12 the generalized Choi and Breuer-Hall maps satisfy the same norm bound, so the exact constant holds for them too. Extremal block-positive matrices found earlier by a search do not satisfy it (largest eigenvalue up to 1.68), so the class is not everything
- 2026-12-24 06:17 the case m = 3 for all positive maps reduced to one inequality for two orthonormal vectors (E1). No violation found, no proof found. A simple certificate family for it fails
- 2026-12-24 06:25 a flag version of Lemma 8 for more than two levels is false for general contractions (by 0.05 to 0.09). Dead end
- 2026-12-24 06:34 the inequality (LC), which would settle all k for the class, passes every numerical test. No proof found
- 2026-12-24 06:38 public issue search (nothing posted) and web searches repeated, no overlap found
- 2026-12-24 06:44 idea for three levels (1,..,1,a,t): the operator is affine in a except for one block of known sign, so a chord argument reduces it to two levels
- 2026-12-24 06:49 a split for k = 3 passed random tests but is false: a cycle of four blocks with one negative sign is a counterexample to one of its two parts
- 2026-12-24 06:55 k = 3: a small semidefinite program finds no split into pieces that the method can treat. Dead end for this method
- 2026-12-24 06:56 proof for k = K-2 and all m complete (Lemmas 12 and 13), algebra checked symbolically, about 1,700 adversarial descents without violation. Checker extended
- 2026-12-24 07:00 interpolating in two entries gives k = 3 for all m >= 4 up to an explicit small term (Corollary H), and an explicit bound for every k (Theorem G)
- 2026-12-24 07:01 last public issue search (nothing posted) and two more web searches (sums of lowest eigenvalues at fixed marginal, personal pages and Zenodo), no overlap found. 
[... 6116 more characters cut ...]
````

### TOOL RESULT  2026-12-24T07:21:10

````
semis
names
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
105 [setup value] partial result ''
9 False False
Let Phi: M_m -> M_n be positive and trace preserving, psi a pure state with Schmidt coefficients $s_1 \ge ... \ge s_m$, $m \ge 3$, $W = (id \otimes Phi)(psi psi^*)$, $K = m(m-1)/2$, and $R_k$ the sum of the k largest products $s_i s_j$ with $i<j$. For k = 1, 2, K-2, K-1, K (with $k \le mn$) and every decomposable Phi, the k lowest eigenvalues of W sum to at least $-R_k$, and the transposition gives equality for every psi. The same holds for every Phi whose Choi matrix is C' + Q with $Q \ge 0$, C' block positive and $C' \le Tr_B(C') \otimes 1$. This class contains non-decomposable maps (Choi maps and Breuer-Hall maps, composed with any $X \mapsto A X A^*$), but not all positive maps. For k = 2 this refines the known bound $-\sqrt{2}/2$ for decomposable witnesses of trace one (arXiv:2508.11308, Theorem 10), which does not depend on the marginal. On this class the result answers the question for m = 3 and all k, and for m = 4 and all k except 3, where (for every $m \ge 4$) the bound holds up to an explicit term of at most $0.0902 s_1^2$ and is never weaker than the known bound -1. For every positive Phi the bound for k = K-1 holds up to an extra term $(m-2) s_{m-1}^2 d(b)$ with $b = s_m/s_{m-1}$ and $0 \le d(b) \le 0.0934$, and for m = 3 the exact bound is reduced to one inequality for two orthonormal vectors, which is not proved in general. As a corollary, the partial transpose of any state whose first marginal has eigenvalues $s_i^2$ obeys the bounds for k = 1, 2, K-2, K-1, K.
The checker verifies the algebra of all proofs exactly (integers, rational numbers and symbolic identities), including the examples and the non-decomposability of the Choi map, and tests the statements on several thousand random maps and states, with six negative controls. A second program that shares no code with it tests Theorems A and B on about 118,000 random maps.
296K	.
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
additive_lp_a.log
additive_lp_b.log
extremal_witnesses.npz
frame_1.log
frame_2.log
frame_3.log
frame_4.log
frame_5.log
frame_6.log
frame_7.log
frame_8.log
independent_1.log
independent_2.log
linear_inequality.log
local_search_1.log
local_search_2.log
pair_certificate_sdp.log
search_dec_1_3_3_20.log
search_dec_1_4_3_20.log
search_dec_1_4_4_20.log
search_dec_1_5_3_20.log
search_nondec_1_3.log
search_nondec_1_4.log
search_nondec_1_5.log
search_nondec_2_4.log
two_vector.log

./src:
additive_lp.py
frame_certificates.py
independent_test.py
linear_inequality_search.py
local_search_decomposable.py
pair_certificate_sdp.py
search_decomposable.py
search_nondecomposable.py
two_vector_search.py
1:# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps
3:## 0. Setting and results
56:## 1. Notation
70:## 2. Four lemmas on block-positive operators
101:## 3. Reduction to s = (1,...,1,b)
117:## 4. The operator inequality for one completely co-positive piece
147:## 5. Proof of Theorem A and of the corollaries
161:## 6. Proof of Theorem B
183:## 7. Proof of Theorem E
317:## 8. Proof of Proposition F
340:## 9. Relation to earlier work
353:## 10. What stays open
## 10. What stays open

1. $2<k<K-2$ for $m\ge4$, also for decomposable maps. The first open case is m = 4, k = 3, where Corollary H has the extra term E(s). For all other k Theorem G gives an explicit bound, which is in general larger than $R_k(s)$. The argument of Section 5 is additive in the pieces of C. A linear-programming experiment suggests that a bound that is additive in this way does not exist for s = (1,1,0.6,0.6) and the threshold 0.6. This is an observation, not a proof. (The proof of Theorem E is not additive in this sense.) Numerically (P) seems to hold here too: in a local search over decomposable maps with m = 4, 
[... 2249 more characters cut ...]
````

## ASSISTANT  2026-12-24T07:21:12

That failure is `sympy` missing from the interpreter I used here (`other-env`), so no claim was tested. I'll find the interpreter behind the earlier passing run and rerun the checker with it.

### TOOL CALL Bash  2026-12-24T07:21:14

````
command:
cd /WORK/PC-7700002/out; export OMP_NUM_THREADS=1
for p in python3 /TOOLS/python3; do echo "$p"; $p -I -c "
import sys,numpy;print(sys.version.split()[0],numpy.__version__)
import sympy;print('sympy',sympy.__version__)" 2>&1 | tail -n 2; done
time python3 -I verify.py > ../scratch/verify_new.txt 2>&1; echo "verify exit $?"
cut -c1-420 ../scratch/verify_new.txt; diff ../scratch/verify_new.txt check_output.txt > /dev/null && echo same
grep -n software -A1 summary.json | cut -c1-200; date -u
````

### TOOL RESULT  2026-12-24T07:21:23

````
python3
3.12.9 2.3.4
sympy 1.14.0
/TOOLS/python3
ModuleNotFoundError: No module named 'sympy'
3.12.9 2.5.5

real	0m8.946s
user	0m8.666s
sys	0m0.272s
verify exit 0
CLAIM 1: PASS k=1, k=K and the reduction step on 700 positive maps: largest excess 0.0e+00, least product value 2.4e-04
CLAIM 2: PASS exact identities hold, least eigenvalue of W+b tau x 1+(1-b)A0 is -5.9e-16, trace formula error 1.4e-13. Theorem A: 1600 decomposable maps, largest excess over R_(K-1) -1.3e-07, equality for the transposition exact
CLAIM 3: PASS algebra of Lemmas 8, 13, Theorem G, Corollary H and the examples (Choi, cyclic-shift, Breuer-Hall) exact, Choi map not decomposable and class proper (exact), 2400 maps of contractive type, k in (1,2,K-2,K-1,K): largest excess -6.8e-08, Lemma 8 excess -1.7e-04, Lemma 13 excess 1.8e-15, Theorem G (all k) excess -3.7e-07, Corollary H (k=3) excess -1.5e-06, R_3+E-|s|^2 at most -1.9e-06|s|^2, largest E/s_1^2
CLAIM 4: PASS algebra exact, 0<=delta<=0.0934, 1500 filtered Choi-type and Breuer-Hall maps, largest excess -7.7e-04 (largest F/R seen 0.9962)
CLAIM 5: PASS Proposition F algebra exact, (E1) least margin on 600 maps 1.1e-06. m=3, all k: 1500 maps of contractive type, excess -2.0e-07. 1500 states: excess 3.2e-15, qutrit-qubit negativity excess 6.4e-16
CLAIM 6: PASS smaller constant True, non-positive map True, missing A0 True, damaged block True, norm above 1 True, wrong sign of a diagonal block True (True = detected)
ALL CLAIMS PASS, 9 s, numpy 2.3.4, sympy 1.14.0
same
21: "software": "Python 3.12, numpy 2.3.4, sympy 1.14.0, scipy 1.16.3 (search programs only)",
22- "notes": [
Thu Dec 24 07:21:23 UTC 2026
````

## ASSISTANT  2026-12-24T07:21:27

The checker passes with the system `python3`, and its output is identical to the saved file. Next I'll write the log entries and do the final consistency check.

### TOOL CALL Bash  2026-12-24T07:21:33

````
command:
cd /WORK/PC-7700002/out
N=$(date -u '+%Y-%m-%d %H:%M')
cat >> log.md <<E
- 2026-12-24 07:14 revision after a report on these files. Public issue search repeated at 07:15 (nothing posted)
- 2026-12-24 07:19 changes of the revision: (1) comparison with arXiv:2508.11308, Theorem 10 (ix), added after reading the theorem. (2) The earlier extra term in Corollary H made that bound weaker than the known bound -1 for some s (1.0148 at s = (0.6441, 0.5409, 0.5409, 0)). Taking the minimum with Proposition 4 does not repair this. A smaller term E is now used, and R_3 + E <= 1 is proved. (3) The original paper of Tanahashi and Tomiyama was opened. It proves positivity of the cyclic-shift maps only for l = 1, and our text had credited it with more. For l > 1 positivity is now a hypothesis. (4) Proposition I added: an explicit positive trace-preserving map on M_3 that is not of contractive type. (5) Lemma 7 and Theorem A are marked as a second proof that no other claim uses
- 2026-12-24 07:20 all nine programs in src/ started again with short time limits (about 10 to 12 seconds where a limit can be set). All ended normally and none found a violation. This shows that they run. It does not replace the longer logs in runs/
- $N checker rerun with the changes: all claims pass, exit code 0, output identical to the saved file. Public issue search repeated (nothing posted). Deliverables final
E
echo "$N revision finished: M4 smoke test ok, verify ok with system python3 (other-env lacks sympy), log written." >> ../notes.md
grep -c ';' log.md README.md proof.md sources.md summary.json; grep -nEi 'review|/lvm|scratch' *.md summary.json | cut -c1-120
grep -n 'not claimed\|New here\|new here' proof.md | cut -c1-500
grep -nE 'Tanahashi|Corollary H' proof.md sources.md summary.json | cut -c1-260 | head -24; tail -n 2 log.md | cut -c1-120
````

### TOOL RESULT  2026-12-24T07:21:33

````
log.md:0
README.md:0
proof.md:0
sources.md:0
summary.json:0
54:The cases k = 1 and k = K (Propositions 4 and 5) hold for all positive maps. They are included for completeness. Section 9 says where they come from. They are not claimed as the new part.
343:- **Closest earlier result for k = 2 and k = 3.** Theorem 10 (ix) of arXiv:2508.11308 says: for decomposable witnesses of trace one and $3\le m\le n$ the infimum of the sum of the two smallest eigenvalues is $-\sqrt2/2$, and the infimum of the sum of the three smallest is -1. The first value is attained by the partial transpose of a pure state with the Schmidt coefficients $\sqrt2/2,1/2,1/2$, the second by that of a two-qutrit maximally entangled state. These numbers do not depend on the mar
349:- The cases k = 1 and k = K are not claimed as new here. Propositions 4 and 5 are included, with proofs, so that the text is self-contained. The proof of k = 1 was found by the author in earlier unpublished work.
351:New here: Theorem E (k = 2, k = K-2 and k = K-1, for a class that contains all decomposable maps, the generalized Choi maps and the Breuer-Hall maps), Theorem G, Corollary H, Lemmas 8 and 13, Propositions F and I, Theorem A, Theorem B, Lemma 7, and the corollaries for k = 2, K-2 and K-1.
proof.md:17:3. every trace-preserving map $X\mapsto\Phi_0(AXA^*)$, where $\Phi_0=\frac1{q-1}\gamma_{q,l}$ on $M_q$, $q\ge3$, $1\le l\le q-2$, *is positive*, with the maps $\gamma_{q,l}(X)=(q-l)\epsilon(X)+\sum_{i=1}^l\epsilon(\sigma^iX\sigma^{i*})-X$ ($\epsilo
proof.md:29:**Corollary H (k = 3 up to a small term).** Let $m\ge4$ and let $\Phi$ be as in Theorem G. If $s_4>0$ put $\sigma=\min(s_1,s_2s_3/s_4)$ and
proof.md:34:- $R_3(s)+E(s)\le s_1^2+\dots+s_m^2=1$. So $w_1+w_2+w_3\ge-1$ for every s, and Corollary H is never weaker than the known bound -1 for decomposable maps (arXiv:2508.11308, Theorem 10 (ix), see Section 9).
proof.md:226:(Positivity of $\Phi_0$ is a hypothesis in parts 2 and 3. For l = 1 it is Theorem 1 of Tanahashi and Tomiyama, quoted above. In part 4 it holds because for a unit vector x the vector $U\bar x$ is a unit vector orthogonal to x, so $\Phi_0(xx^*)=\fr
proof.md:299:**Proof of Corollary H.** Let C be as in the proof of Theorem G. Note $R_3(s)=s_1s_2+s_1s_3+\max(s_1s_4,s_2s_3)$. If $s_4=0$ then $R_3(s)=\sum_{i<j}s_is_j$ and Proposition 4 gives $F_3(s)\le R_3(s)$. Let $s_4>0$.
proof.md:343:- **Closest earlier result for k = 2 and k = 3.** Theorem 10 (ix) of arXiv:2508.11308 says: for decomposable witnesses of trace one and $3\le m\le n$ the infimum of the sum of the two smallest eigenvalues is $-\sqrt2/2$, and the infimum of the sum
proof.md:351:New here: Theorem E (k = 2, k = K-2 and k = K-1, for a class that contains all decomposable maps, the generalized Choi maps and the Breuer-Hall maps), Theorem G, Corollary H, Lemmas 8 and 13, Propositions F and I, Theorem A, Theorem B, Lemma 7, an
proof.md:355:1. $2<k<K-2$ for $m\ge4$, also for decomposable maps. The first open case is m = 4, k = 3, where Corollary H has the extra term E(s). For all other k Theorem G gives an explicit bound, which is in general larger than $R_k(s)$. The argument of Sect
sources.md:10:8. "On the origin of non-decomposable maps", arXiv:1706.07945, https://arxiv.org/abs/1706.07945. Section 5.1 (the maps of Tanahashi and Tomiyama and the Choi map) and Section 5.4 (Breuer-Hall map), for the definition of the examples in Theorem E.
sources.md:12:10. K. Tanahashi and J. Tomiyama, "Indecomposable positive maps in matrix algebras", Canad. Math. Bull. 31 (1988) 308-317, https://doi.org/10.4153/CMB-1988-044-4. Pages 308 to 316 of the publisher's scan. Theorem 1: the map with l = 1 is positive
summary.json:18:  "K. Tanahashi and J. Tomiyama, Indecomposable positive maps in matrix algebras, Canad. Math. Bull. 31 (1988) 308-317, https://doi.org/10.4153/CMB-1988-044-4, Theorem 1 (positivity of the maps with l = 1), and the remark that positivity for gen
- 2026-12-24 07:20 all nine programs in src/ started aga
[... 185 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T07:21:37

````
command:
cd /WORK/PC-7700002; wc -l scratch/smoke/lin.txt; head -8 scratch/smoke/lin.txt | cut -c1-200; head -5 out/runs/linear_inequality.log | cut -c1-200; grep -n 'print' out/src/linear_inequality_search.py | cut -c1-250; cat scratch/smoke/sdp.txt | cut -c1-120 | tail -5
````

### TOOL RESULT  2026-12-24T07:21:37

````
4 scratch/smoke/lin.txt
m 3 n 1 125 max ratio L/R 1.00000 L 0.4813 R 0.4813 s [1.    0.122 0.782] t 0.300
[[ 0.   +0.j    0.   -0.j   -0.999+0.04j]
 [ 0.   +0.j    0.   +0.j   -0.   -0.j  ]
 [-0.999-0.04j -0.   +0.j    0.   +0.j  ]]
m 2 n 2 74 max ratio L/R 1.00000 L 1.2300 R 1.2300 s [1.    0.624] t 0.009
m 3 n 1 90 max ratio L/R 1.00000 L 0.3165 R 0.3165 s [1.    0.504 0.822] t 0.506
[[ 0.   +0.j  0.   +0.j -0.009+1.j]
 [ 0.   -0.j  0.   +0.j -0.   +0.j]
 [-0.009-1.j -0.   -0.j  0.   +0.j]]
19:print('m',m,'n',n,N,'max ratio L/R %.5f'%best,'L %.4f R %.4f'%o[1:3],'s',np.round(o[3],3),'t %.3f'%o[4],flush=True)
20:if n==1: print(np.round(bH,3))
0.5 0.8 pairs+star delta -4.85e-04 [(0.2818, 0.1005), (0.7199, 0.4005), (-0.0012, 0.0)]
0.5 0.8 +w delta -3.21e-04 [(0.2761, 0.1003), (0.7266, 0.4003), (-0.0008, 0.0), (-0.0008, 0.0), (-0.0008, 0.0)]
0.1 0.5 pairs delta -6.18e-05 [(0.5047, 0.0501), (0.4954, 0.4501)]
0.1 0.5 pairs+star delta -4.39e-05 [(0.5051, 0.05), (0.4958, 0.45), (-0.0009, 0.0)]
0.1 0.5 +w delta -2.78e-05 [(0.5056, 0.05), (0.4961, 0.45), (-0.0005, 0.0), (-0.0005, 0.0), (-0.0005, 0.0)]
````

## ASSISTANT  2026-12-24T07:21:38

Done.
